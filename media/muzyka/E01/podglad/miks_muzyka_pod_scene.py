#!/usr/bin/env python3
"""Muzyka pod scene wg zasady glosnosci ECHO-173 (caly serial; zastepuje poziomy ECHO-165 100/50/100).

Zasada ECHO-173: muzyka 50% (-6,0 dB wzgledem pelnej) od poczatku sceny do pierwszej kwestii; od poczatku pierwszej
do konca ostatniej kwestii stale 30% (-10,5 dB wzgledem pelnej); po ostatniej kwestii znow 50% do konca sceny.
Poziomy sa parametrami (--przed-db / --srodek-db / --po-db, dB wzgledem pelnej); stara zasada ECHO-165 (100/50/100):
--przed-db 0 --srodek-db -6.02 --po-db 0.
Rampa w dol (0,5 s) konczy sie dokladnie na starcie pierwszej kwestii; rampa w gore (0,5 s) zaczyna sie
dokladnie na koncu ostatniej. Fade-in na poczatku i fade-out na koncu sceny jak w podgladach v1 (2 s).
Pelna glosnosc = wzmocnienie muzyki bez dialogu z podgladow v1 (-12,7 dB wzgledem pliku muzyki, zmierzone
regresja: podglad v1 - sciezka sceny vs plik muzyki; to szczyt muzyki ok. -14 dBFS).

Obraz bez zmian (-c:v copy); sciezka sceny bez zmian (tylko dodana muzyka); AAC 192k.
Gdy --scena nie ma obrazu (sam plik audio), wynik to mp3 (np. podglad sceny 6 przed wideo): od ECHO-173 domyslnie
320k, bo LAME 192k sciszal caly miks (dialog i muzyke) o ok. 0,27 dB (podglad sceny 6 v1: -14,17 zamiast -13,9).
Dodatkowo mierzy wynik i zapisuje JSON obok podgladu (poziomy krotkoterminowe LUFS, roznica pelna/srodek,
wzmocnienia odczytane z gotowego pliku, przesuniecie dialogu wzgledem pliku sceny, true peak).

Przyklad (z katalogu repozytorium):
  python3 -I media/muzyka/E01/podglad/miks_muzyka_pod_scene.py \
    --scena media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina.mp4 \
    --muzyka media/muzyka/E01/E01_M_scena02_TM01_terazniejszosc_v1.mp3 \
    --pierwsza 19.785 --ostatnia 70.641 \
    --wyjscie media/muzyka/E01/podglad/E01_SCENA02_z_muzyka_podglad_v2.mp4
Opcja --doklejka ZRODLO_OD:SCENA_OD dokleja fragment tego samego utworu (od ZRODLO_OD s pliku) w chwili SCENA_OD
sceny, sumowany z wybrzmieniem oryginalu (fragment zaczyna sie od ciszy przed fraza, wiec bez szwu).
"""
import argparse, json, os, re, subprocess, tempfile
import numpy as np


def dekoduj(path, sr, ch=2):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:a:0', '-ac', str(ch), '-ar', str(sr),
                                   '-f', 'f32le', '-'])
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64).reshape(-1, ch)


def info(path):
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries',
                                   'stream=sample_rate', '-of', 'csv=p=0', path]).decode().strip()
    return int(out)


def ma_obraz(path):
    return bool(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries',
                                         'stream=index', '-of', 'csv=p=0', path]).decode().strip())


def zapisz_wav(path, x, sr):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', str(x.shape[1]), '-i', '-',
                    '-c:a', 'pcm_f32le', path], input=x.astype(np.float32).tobytes(), check=True)


def obwiednia(n, sr, pierwsza, ostatnia, pelna_db, rampa, fade_in, fade_out, przed_db=-6.0, srodek_db=-10.5, po_db=-6.0):
    """Wzmocnienie liniowe muzyki w czasie: przed -> rampa -> srodek -> rampa -> po (dB wzgledem pelnej),
    plus fade in/out sceny. Domyslnie ECHO-173: 50% (-6,0) / 30% (-10,5) / 50% (-6,0)."""
    t = np.arange(n) / sr
    pelna = 10 ** (pelna_db / 20)
    gp, gs, go = (10 ** (x / 20) for x in (przed_db, srodek_db, po_db))
    a, b = pierwsza - rampa, pierwsza          # rampa w dol konczy sie na starcie pierwszej kwestii
    c, d = ostatnia, ostatnia + rampa          # rampa w gore zaczyna sie na koncu ostatniej kwestii
    duck = np.full(n, gp)
    duck[t >= c] = go
    duck[(t >= b) & (t < c)] = gs
    m = (t >= a) & (t < b); duck[m] = gp + (gs - gp) * (t[m] - a) / rampa
    m = (t >= c) & (t < d); duck[m] = gs + (go - gs) * (t[m] - c) / rampa
    dlug = n / sr
    fade = np.clip(t / fade_in, 0, 1) * np.clip((dlug - t) / fade_out, 0, 1)
    return pelna * duck * fade


def krotkoterminowe(wav):
    """Seria krotkoterminowych LUFS (okno 3 s, co 0,1 s) z ffmpeg ebur128: lista (t_konca_okna, S)."""
    log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', wav, '-af', 'ebur128=framelog=info', '-f', 'null',
                          '-'], capture_output=True, text=True).stderr
    return [(float(t), float(s)) for t, s in re.findall(r't:\s*([\d.]+)\s+TARGET.*?S:\s*(-?[\d.]+|-inf)', log)
            if s != '-inf']


def calosc(path):
    log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-map', '0:a:0', '-af',
                          'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', log)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', log)[-1])


def mediana_S(seria, od, do):
    """Mediana S z okien 3 s lezacych w calosci w [od, do]."""
    v = [s for t, s in seria if t - 3.0 >= od - 1e-6 and t <= do + 1e-6]
    return (round(float(np.median(v)), 1), len(v)) if v else (None, 0)


def przesuniecie(a, b, maxlag):
    """Opoznienie a wzgledem b w probkach (a[t] ~ b[t-lag]) i wspolczynnik korelacji."""
    n = len(a) + len(b)
    c = np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n)
    c = np.concatenate([c[-maxlag:], c[:maxlag + 1]])
    k = int(np.argmax(np.abs(c)))
    return k - maxlag, float(c[k] / np.sqrt(np.dot(a, a) * np.dot(b, b)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scena', required=True)
    ap.add_argument('--muzyka', required=True)
    ap.add_argument('--wyjscie', required=True)
    ap.add_argument('--pierwsza', type=float, required=True, help='start mowy pierwszej kwestii [s sceny]')
    ap.add_argument('--ostatnia', type=float, required=True, help='koniec mowy ostatniej kwestii [s sceny]')
    ap.add_argument('--pelna-db', type=float, default=-12.7, help='wzmocnienie muzyki przy 100%% (pelna) [dB wzgl. pliku]')
    ap.add_argument('--przed-db', type=float, default=-6.0, help='poziom przed pierwsza kwestia [dB wzgl. pelnej]; ECHO-173: -6,0 (50%%)')
    ap.add_argument('--srodek-db', type=float, default=-10.5, help='poziom pod dialogiem [dB wzgl. pelnej]; ECHO-173: -10,5 (30%%)')
    ap.add_argument('--po-db', type=float, default=-6.0, help='poziom po ostatniej kwestii [dB wzgl. pelnej]; ECHO-173: -6,0 (50%%)')
    ap.add_argument('--rampa', type=float, default=0.5)
    ap.add_argument('--fade-in', type=float, default=2.0)
    ap.add_argument('--fade-out', type=float, default=2.0)
    ap.add_argument('--mp3-kbps', type=int, default=320,
                    help='bitrate mp3 dla sceny bez obrazu; 192k (LAME) sciszal caly miks o ok. 0,27 dB (zmierzone, ECHO-173)')
    ap.add_argument('--doklejka', default=None, help='ZRODLO_OD:SCENA_OD [s]')
    ap.add_argument('--zrodlo-kwestii', default='', help='opis skad czasy kwestii (do JSON)')
    a = ap.parse_args()

    sr = info(a.scena)
    s = dekoduj(a.scena, sr)
    n = len(s)
    m_raw = dekoduj(a.muzyka, sr)
    m = np.zeros((n, 2)); k = min(n, len(m_raw)); m[:k] = m_raw[:k]
    dokl = None
    if a.doklejka:
        zr, sc = (float(v) for v in a.doklejka.split(':'))
        i0, j0 = int(round(zr * sr)), int(round(sc * sr))
        seg = m_raw[i0:i0 + (n - j0)].copy()
        f = min(len(seg), int(0.02 * sr)); seg[:f] *= np.linspace(0, 1, f)[:, None]   # 20 ms (fragment zaczyna sie cisza)
        m[j0:j0 + len(seg)] += seg
        dokl = {'zrodlo_od_s': zr, 'scena_od_s': sc, 'dlugosc_s': round(len(seg) / sr, 2),
                'opis': 'fragment tego samego utworu sumowany z wybrzmieniem oryginalu; zaczyna sie od ciszy przed fraza'}
    # zgodnosc: nakladki podmieniajace obwiednia() starym podpisem (8 argumentow, np. media/blokP1/montaz/
    # miks_muzyka_S5_v3.py) dzialaja jak dotad — wtedy poziomy ustala nakladka, a JSON ma stare nazwy pol
    stara_obwiednia = obwiednia.__code__.co_argcount < 11
    if stara_obwiednia:
        g = obwiednia(n, sr, a.pierwsza, a.ostatnia, a.pelna_db, a.rampa, a.fade_in, a.fade_out)
    else:
        g = obwiednia(n, sr, a.pierwsza, a.ostatnia, a.pelna_db, a.rampa, a.fade_in, a.fade_out,
                      a.przed_db, a.srodek_db, a.po_db)
    stem = m * g[:, None]
    stem_bez_duck = m * (10 ** (a.pelna_db / 20) * np.clip(np.arange(n) / sr / a.fade_in, 0, 1)
                         * np.clip((n / sr - np.arange(n) / sr) / a.fade_out, 0, 1))[:, None]
    mix = s + stem

    with tempfile.TemporaryDirectory() as tmp:
        w_mix, w_stem, w_full = (os.path.join(tmp, x) for x in ('mix.wav', 'stem.wav', 'full.wav'))
        zapisz_wav(w_mix, mix, sr); zapisz_wav(w_stem, stem, sr); zapisz_wav(w_full, stem_bez_duck, sr)
        if ma_obraz(a.scena):
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.scena, '-i', w_mix, '-map', '0:v:0', '-map', '1:a:0',
                            '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', a.wyjscie], check=True)
        else:  # scena tylko audio (np. podglad audio przed wideo) -> mp3 (domyslnie 320k, patrz --mp3-kbps)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w_mix, '-c:a', 'libmp3lame', '-b:a', '%dk' % a.mp3_kbps, a.wyjscie],
                           check=True)
        S_stem = krotkoterminowe(w_stem); S_full = krotkoterminowe(w_full)

    p, o, r = a.pierwsza, a.ostatnia, a.rampa
    dl = n / sr
    okna = {'przed_pierwsza': (a.fade_in, p - r), 'srodek': (p, o), 'po_ostatniej': (o + r, dl - a.fade_out)}
    poziomy = {}
    for nazwa, (od, do) in okna.items():
        med, ile = mediana_S(S_stem, od, do)
        poziomy[nazwa] = {'okno_s': [round(od, 3), round(do, 3)], 'muzyka_S_LUFS_mediana': med, 'okien_3s': ile}
    med_full, _ = mediana_S(S_full, p, o)
    poziomy['srodek']['ta_sama_muzyka_przy_100proc_S_LUFS_mediana'] = med_full
    poziomy['srodek']['roznica_100_vs_50_dB' if stara_obwiednia else 'roznica_pelna_vs_srodek_dB'] = round(
        med_full - poziomy['srodek']['muzyka_S_LUFS_mediana'], 2)

    # kontrola gotowego pliku: dekodowanie, przesuniecie wzgledem sceny, wzmocnienie muzyki odczytane regresja
    v = dekoduj(a.wyjscie, sr)[:n].mean(1); sm = s.mean(1)[:len(v)]; mm = m.mean(1)[:len(v)]
    w = slice(int(p * sr), int(o * sr))
    lag, rho = przesuniecie(v[w], sm[w], int(0.05 * sr))
    zmierzone = {}
    for nazwa, (od, do) in okna.items():
        ww = slice(int(od * sr), int(do * sr))
        X = np.stack([sm[ww], mm[ww]], 1)
        coef = np.linalg.lstsq(X, v[ww], rcond=None)[0]
        zmierzone[nazwa] = round(20 * np.log10(abs(coef[1])), 2)
    wzgl_pelnej = {k: round(v_ - a.pelna_db, 2) for k, v_ in zmierzone.items()}
    cel = {'przed_pierwsza': a.przed_db, 'srodek': a.srodek_db, 'po_ostatniej': a.po_db}
    I, tp = calosc(a.wyjscie)
    raport = {
        'zasada': ('ECHO-173: 50% (-6,0 dB) do pierwszej kwestii, 30% (-10,5 dB) od poczatku pierwszej do konca ostatniej, '
                   '50% po ostatniej (wzgledem pelnej glosnosci sceny z ECHO-165)'
                   if (a.przed_db, a.srodek_db, a.po_db) == (-6.0, -10.5, -6.0) and not stara_obwiednia else
                   'poziomy wg podmienionej obwiedni (nakladka)' if stara_obwiednia else
                   'poziomy wg parametrow: przed %+.2f / srodek %+.2f / po %+.2f dB wzgledem pelnej' % (a.przed_db, a.srodek_db, a.po_db)),
        'scena': a.scena, 'muzyka': a.muzyka, 'podglad': a.wyjscie, 'czestotliwosc_Hz': sr, 'dlugosc_s': round(dl, 3),
        'kwestie': {'pierwsza_start_s': p, 'ostatnia_koniec_s': o, 'zrodlo': a.zrodlo_kwestii},
        'obwiednia': {'pelna_dB_wzgledem_pliku_muzyki': a.pelna_db,
                      **({'srodek_dB': round(a.pelna_db - 20 * np.log10(2), 2)} if stara_obwiednia else
                         {'poziomy_dB_wzgledem_pelnej': {'przed': a.przed_db, 'srodek': a.srodek_db, 'po': a.po_db},
                          'przed_dB': round(a.pelna_db + a.przed_db, 2), 'srodek_dB': round(a.pelna_db + a.srodek_db, 2),
                          'po_dB': round(a.pelna_db + a.po_db, 2)}),
                      'fade_in_s': [0, a.fade_in], 'rampa_w_dol_s': [round(p - r, 3), p], 'rampa_w_gore_s': [o, round(o + r, 3)],
                      'fade_out_s': [round(dl - a.fade_out, 3), round(dl, 3)], 'doklejka': dokl},
        'poziomy_muzyki_krotkoterminowe': poziomy,
        'wzmocnienie_muzyki_odczytane_z_podgladu_dB': zmierzone,
        'roznica_odczytana_dB': {'przed_minus_srodek': round(zmierzone['przed_pierwsza'] - zmierzone['srodek'], 2),
                                 'po_minus_srodek': round(zmierzone['po_ostatniej'] - zmierzone['srodek'], 2)},
        'dialog_wzgledem_pliku_sceny': {'przesuniecie_probek': lag, 'przesuniecie_ms': round(1000 * lag / sr, 2),
                                        'korelacja': round(rho, 4), 'okno_s': [p, o]},
        'calosc': {'zintegrowana_LUFS': I, 'true_peak_dBTP': tp, 'rozmiar_MB': round(os.path.getsize(a.wyjscie) / 1e6, 2)},
    }
    if not stara_obwiednia:
        raport['wzmocnienie_odczytane_wzgledem_pelnej_dB'] = wzgl_pelnej
        raport['odchylka_od_celu_dB'] = {k: round(wzgl_pelnej[k] - cel[k], 2) for k in cel}
    jp = os.path.splitext(a.wyjscie)[0] + '.json'
    json.dump(raport, open(jp, 'w'), ensure_ascii=False, indent=1)
    print(json.dumps(raport, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
