#!/usr/bin/env python3
"""Scena 4 (ECHO-178): sciezka muzyki korytarz (TM-01) -> sala pacjenta (TM-03 smyczki OIT), bez generowania.

1. Ciecie na pierwsze ujecie z wnetrza sali: wykryte w obrazie (ffmpeg select=gt(scene,0.25): ciecia 4,0 / 18,04 /
   22,67 / 28,67 / 35,67 / 66,5 s) i sprawdzone na klatkach: klatka 687 (28,625 s) = drzwi od korytarza,
   klatka 688 (28,6667 s) = ogolny sali (Aga, lozko, Joanna). Ciecie = 688/24 s.
2. Plik wynikowy (--wyjscie, mp3 320k) = muzyka przy 100% (pelnej) obu czesci, BEZ obwiedni ECHO-173 i bez fade
   in/out sceny (dokłada je miks_muzyka_pod_scene.py z --pelna-db 0):
   - korytarz: TM-01 sceny 4 (E01_M_scena04_TM01_szpital_Aga_v1.mp3) od 0 s, pelna -13,6 dB wzgl. pliku (jak v1),
     wygaszenie cos^2 --wygaszenie s konczace sie dokladnie na cieciu (po cieciu zero);
   - sala: TM-03 smyczki OIT (E01_M_scena16_TM03_smyczki_OIT_v1.mp3), plateau zrodla od 25,0 s (po stopniu ok. 24 s),
     petla: zrodlo 25,0-42,0 s, przenikanie rownej mocy 4 s (zrodlo 38-42 -> 31,5-35,5), dalej zrodlo do ok. 62,35 s
     (przed wlasnym wygaszeniem zrodla od 63 s); wejscie na cieciu sin^2 --wejscie s;
     pelna sali = taka, by mediana S-LUFS sali przy 100% byla --sala-ponizej dB ponizej korytarza przy 100%.
"""
import argparse, json, os, re, subprocess, tempfile
import numpy as np

SR = 48000


def dek(p, ch=2):
    r = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a:0', '-ac', str(ch), '-ar', str(SR),
                                 '-f', 'f32le', '-'])
    return np.frombuffer(r, np.float32).astype(np.float64).reshape(-1, ch)


def s_lufs(x):
    """Seria krotkoterminowych LUFS (t konca okna 3 s, S)."""
    with tempfile.TemporaryDirectory() as tmp:
        w = os.path.join(tmp, 'a.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                        '-c:a', 'pcm_f32le', w], input=x.astype(np.float32).tobytes(), check=True)
        log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', w, '-af', 'ebur128=framelog=info', '-f', 'null',
                              '-'], capture_output=True, text=True).stderr
    return [(float(t), float(s)) for t, s in re.findall(r't:\s*([\d.]+)\s+TARGET.*?S:\s*(-?[\d.]+|-inf)', log) if s != '-inf']


def med(seria, od, do):
    v = [s for t, s in seria if t - 3.0 >= od - 1e-6 and t <= do + 1e-6]
    return round(float(np.median(v)), 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scena', default='media/E01_ADAM_sceny_finalne/E01_SCENA04_ADAM_Szpital_Aga.mp4')
    ap.add_argument('--korytarz', default='media/muzyka/E01/E01_M_scena04_TM01_szpital_Aga_v1.mp3')
    ap.add_argument('--sala', default='media/muzyka/E01/E01_M_scena16_TM03_smyczki_OIT_v1.mp3')
    ap.add_argument('--wyjscie', default='media/muzyka/E01/E01_M_scena04_montaz_korytarz_sala_v2.mp3')
    ap.add_argument('--ciecie-klatka', type=int, default=688)
    ap.add_argument('--fps', type=float, default=24.0)
    ap.add_argument('--pelna-korytarz-db', type=float, default=-13.6)
    ap.add_argument('--sala-ponizej', type=float, default=6.0)
    ap.add_argument('--wygaszenie', type=float, default=1.25)
    ap.add_argument('--wejscie', type=float, default=1.0)
    ap.add_argument('--kontrola-npy', default=None, help='opcjonalnie: zapisz surowe skladowe (TM-01, petla sali) do kontroli')
    ap.add_argument('--petla', default='25.0:42.0:31.5:4.0', help='start_A:koniec_A:start_B:przenikanie [s zrodla]')
    a = ap.parse_args()

    n = len(dek(a.scena))
    c = a.ciecie_klatka / a.fps
    ic = int(round(c * SR))
    t = np.arange(n) / SR

    # korytarz
    k_raw = dek(a.korytarz); k = np.zeros((n, 2)); m = min(n, len(k_raw)); k[:m] = k_raw[:m]
    g_k = np.ones(n) * 10 ** (a.pelna_korytarz_db / 20)
    w0 = c - a.wygaszenie
    sel = (t >= w0) & (t < c); g_k[sel] *= np.cos(0.5 * np.pi * (t[sel] - w0) / a.wygaszenie) ** 2
    g_k[ic:] = 0.0
    korytarz = k * g_k[:, None]

    # sala: petla z przenikaniem rownej mocy
    src = dek(a.sala)
    a0, a1, b0, X = (float(v) for v in a.petla.split(':'))
    L = n - ic
    A = src[int(a0 * SR):int(a1 * SR)].copy(); nx = int(X * SR)
    B = src[int(b0 * SR):int(b0 * SR) + (L - len(A) + nx)].copy()
    assert len(B) == L - len(A) + nx, 'zrodlo za krotkie'
    fi = np.linspace(0, 1, nx)
    A[-nx:] *= np.cos(0.5 * np.pi * fi)[:, None]; B[:nx] *= np.sin(0.5 * np.pi * fi)[:, None]
    petla = np.zeros((L, 2)); petla[:len(A)] += A; petla[len(A) - nx:] += B
    nwe = int(a.wejscie * SR); petla[:nwe] *= (np.sin(0.5 * np.pi * np.linspace(0, 1, nwe)) ** 2)[:, None]
    sala_unit = np.zeros((n, 2)); sala_unit[ic:] = petla

    # pelna sali: S-LUFS sali przy 100% = korytarz przy 100% - sala_ponizej (mediany S w oknach bez przejsc)
    Sk = s_lufs(k * 10 ** (a.pelna_korytarz_db / 20)); Ss = s_lufs(sala_unit)
    med_k = med(Sk, 6.52, w0); med_s_unit = med(Ss, c + a.wejscie, n / SR - 2.0)
    pelna_sala = round(med_k - a.sala_ponizej - med_s_unit, 2)
    sala = sala_unit * 10 ** (pelna_sala / 20)
    out = korytarz + sala
    with tempfile.TemporaryDirectory() as tmp:
        w = os.path.join(tmp, 'm.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                        '-c:a', 'pcm_f32le', w], input=out.astype(np.float32).tobytes(), check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-c:a', 'libmp3lame', '-b:a', '320k', a.wyjscie], check=True)
    # do kontroli: surowe (jednostkowe) skladowe w czasie sceny
    if a.kontrola_npy:
        np.save(a.kontrola_npy, np.stack([k.mean(1), sala_unit.mean(1)], 0).astype(np.float32))

    dec = dek(a.wyjscie)[:n]
    lag = int(np.argmax([np.dot(dec[ic:ic + SR * 10, 0], out[ic + d:ic + d + SR * 10, 0]) for d in range(-50, 51)])) - 50
    Sout = s_lufs(dec)
    raport = {
        'plik': os.path.basename(a.wyjscie), 'decyzja': 'ECHO-178 + doprecyzowanie wlasciciela (istniejacy material, 0 kredytow)',
        'scena': a.scena, 'dlugosc_s': round(n / SR, 3), 'czestotliwosc_Hz': SR, 'kredyty': 0,
        'ciecie_na_sale': {'klatka': a.ciecie_klatka, 'czas_s': round(c, 4), 'probka_48k': ic,
                           'wykrycie': 'ffmpeg select=gt(scene,0.25): ciecia 4,0/18,04/22,67/28,67/35,67/66,5 s; klatka 687 = drzwi '
                                       'od korytarza (UJ 22,7-28,7), klatka 688 = ogolny sali (Aga, lozko, pacjent, Joanna)'},
        'korytarz': {'zrodlo': a.korytarz, 'pelna_dB_wzgl_pliku': a.pelna_korytarz_db,
                     'wygaszenie_cos2_s': [round(w0, 4), round(c, 4)], 'po_cieciu': 'zero (twarde)'},
        'sala': {'zrodlo': a.sala, 'pelna_dB_wzgl_pliku': pelna_sala, 'wejscie_sin2_s': [round(c, 4), round(c + a.wejscie, 4)],
                 'petla_zrodla_s': {'A': [a0, a1], 'B_od': b0, 'B_do': round(b0 + len(B) / SR, 2), 'przenikanie_rownej_mocy_s': X,
                                    'przenikanie_w_scenie_s': [round(c + a1 - a0 - X, 2), round(c + a1 - a0, 2)]},
                 'zasada_poziomu': 'S-LUFS sali przy 100%% = korytarz przy 100%% - %.1f dB' % a.sala_ponizej,
                 'S_LUFS_przy_100proc_mediana': {'korytarz_6.52_do_wygaszenia': med_k,
                                                 'sala_po_wejsciu_do_konca-2s': round(med_s_unit + pelna_sala, 2)}},
        'kontrola_pliku_mp3': {'przesuniecie_probek_wzgl_miksu_float': lag,
                               'S_LUFS_mediana_korytarz': med(Sout, 6.52, w0),
                               'S_LUFS_mediana_sala': med(Sout, c + a.wejscie, n / SR - 2.0)},
        'uzycie': 'miks_muzyka_pod_scene.py --muzyka ten_plik --pelna-db 0 (obwiednia ECHO-173 i fade sceny w miksie)',
    }
    json.dump(raport, open(os.path.splitext(a.wyjscie)[0] + '.json', 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(raport, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
