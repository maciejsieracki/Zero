#!/usr/bin/env python3
"""ETAP 0 (ZERO-E01-S6-WIDEO-007, ECHO-180): kontrola czasow kwestii sceny 6 w FAKTYCZNYCH plikach audio.
Dla kazdej kwestii: (1) plik zrodlowy przetworzony tak samo jak w zloz_audio_S6_podglad.py (wyciecie, filtr, wzmocnienie
do celu LUFS); (2) polozenie w miksie S6_audio_podglad_v2.mp3 z korelacji (FFT, +-1 s wokol zapisu); (3) poczatek i koniec
mowy = pierwsza/ostatnia ramka 10 ms RMS >= -35 dBFS w przetworzonej kwestii; (4) segmenty mowy (przerwy >= 0,15 s);
(5) porownanie z oknami z kart (sek. 4) i z JSON podgladu. Bez kosztu, bez sieci.
Uzycie (z katalogu repozytorium): python3 media/scena5/montaz/kontrola_czasow_S6.py  -> S6_kontrola_czasow.json"""
import json, os, subprocess, sys
import numpy as np
sys.path.insert(0, 'media/scena5/montaz'); sys.path.insert(0, 'narzedzia')
import zloz_audio_S6_podglad as A

SR = 48000; THR = -35.0; FR = 0.01
MIX = 'media/scena5/montaz/S6_audio_podglad_v2.mp3'
OUTJ = 'media/scena5/montaz/S6_kontrola_czasow.json'
# okna z kart (KARTY_UJEC_scena5.md sek. 4, stan przed kontrola): id -> (ujecie, K od, K do)
KARTA = {'E01-S05-001': ('UJ7-02', 1.50, 8.36), 'E01-S05-002': ('UJ7-03', 1.50, 4.46), 'E01-S05-003': ('UJ7-05', 1.50, 3.24),
         'E01-S05-004': ('UJ7-06', 1.50, 4.70), 'E01-S05-005': ('UJ7-07', 1.50, 2.68), 'E01-S05-006': ('UJ7-08', 1.50, 7.44),
         'E01-S05-007': ('UJ7-09/10', 4.50, 6.22), 'E01-S05-008': ('UJ7-11', 1.50, 5.76), 'E01-S05-009': ('UJ7-12', 1.50, 5.50)}

def pcm(p):
    return np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), np.float32)

def env_db(x):
    n = int(SR * FR); m = len(x) // n
    return 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n).astype(np.float64) ** 2).mean(1)) + 1e-9)

def segments(db, gap=0.15):
    on = db >= THR; segs = []; i = 0; m = len(on)
    while i < m:
        if on[i]:
            j = i
            while j < m and on[j]: j += 1
            segs.append([i * FR, j * FR]); i = j
        else: i += 1
    out = []
    for s in segs:
        if out and s[0] - out[-1][1] < gap: out[-1][1] = s[1]
        else: out.append(s)
    return [[round(a, 2), round(b, 2)] for a, b in out if b - a >= 0.03]

def main():
    mix = pcm(MIX)
    prev = {e['id']: e for e in json.load(open(MIX.replace('.mp3', '.json')))['zdarzenia'] if e['rodzaj'] == 'kwestia'}
    rows = []
    for k, who, rodz, src, cut, on, u, (w0, w1), txt in A.KW:
        d = A.Z.dur(src); fi = 0.03 if cut else 0.01
        raw = os.path.join(A.TMP, k + '_raw.wav'); A.render(src, raw, cut, d, A.FILT[rodz], fi=fi)
        g = A.CEL[rodz] - A.lufs(raw)
        p = os.path.join(A.TMP, k + '.wav'); A.render(src, p, cut, d, A.FILT[rodz], gain=g, fi=fi)
        x = pcm(p); st0 = prev[k]['start_pliku_s']
        a = int(max(0, (st0 - 1.0)) * SR); seg = mix[a:a + len(x) + 2 * SR]
        L = len(seg) + len(x); nfft = 1 << (L - 1).bit_length()
        c = np.fft.irfft(np.fft.rfft(seg, nfft) * np.conj(np.fft.rfft(x, nfft)), nfft)[:len(seg) - len(x) + 1]
        lag = int(np.argmax(c)); st = (a + lag) / SR
        corr = float(c[lag] / (np.linalg.norm(x) * np.linalg.norm(seg[lag:lag + len(x)]) + 1e-12))
        db = env_db(x); idx = np.where(db >= THR)[0]
        on_f, off_f = float(idx[0] * FR), float((idx[-1] + 1) * FR)
        s0, s1 = st + on_f, st + off_f
        ku, k0, k1 = KARTA[k]
        base = A.START[ku] - A.INN[ku]
        c0, c1 = base + k0, base + k1
        rows.append(dict(id=k, postac=who, ujecie=u, tekst=txt, plik=os.path.basename(src), wyciecie_s=cut,
                         start_pliku_w_miksie_zmierzony_s=round(st, 3), start_pliku_json_s=st0, korelacja=round(corr, 3),
                         mowa_w_pliku_s=[round(on_f, 2), round(off_f, 2)], szczyt_dbfs=round(float(db.max()), 1),
                         mowa_S_zmierzona=[round(s0, 2), round(s1, 2)], mowa_K_zmierzona=[round(s0 - base, 2), round(s1 - base, 2)],
                         okno_karty_K=[k0, k1], okno_karty_S=[round(c0, 2), round(c1, 2)],
                         json_mowa_S=[prev[k]['mowa_od_s'], prev[k]['mowa_do_s']],
                         roznica_start_ms=round((s0 - c0) * 1000), roznica_koniec_ms=round((s1 - c1) * 1000),
                         segmenty_K=[[round(a_ + st - base, 2), round(b_ + st - base, 2)] for a_, b_ in segments(db)],
                         wycinek_K=[A.INN[ku], round(A.INN[ku] + [b - a_ for uu, L_, a_, b in A.CLIPS if uu == ku][0], 2)],
                         dlugosc_klipu_s=[L_ for uu, L_, a_, b in A.CLIPS if uu == ku][0]))
        r = rows[-1]
        r['ok_40ms'] = bool(abs(r['roznica_start_ms']) <= 40 and abs(r['roznica_koniec_ms']) <= 40)
        r['mowa_w_wycinku'] = bool(r['wycinek_K'][0] <= r['mowa_K_zmierzona'][0] and r['mowa_K_zmierzona'][1] <= r['wycinek_K'][1])
        print(k, u, 'K', r['mowa_K_zmierzona'], 'karta', [k0, k1], 'd', r['roznica_start_ms'], r['roznica_koniec_ms'],
              'corr', r['korelacja'], 'segm', r['segmenty_K'])
    json.dump(dict(opis='Kontrola czasow kwestii sceny 6 (ETAP 0, ECHO-180); prog -35 dBFS RMS 10 ms na kwestii przetworzonej jak w miksie; '
                        'polozenie z korelacji z S6_audio_podglad_v2.mp3', prog_dbfs=THR, ramka_s=FR, kwestie=rows),
              open(OUTJ, 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
