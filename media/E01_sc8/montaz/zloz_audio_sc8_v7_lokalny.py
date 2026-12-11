#!/usr/bin/env python3
"""Audio sceny 8 v7_lokalny (0 USD, lokalny ffmpeg + numpy; v1-v7 nietkniete). Wejscie: stemy v7 (mowa, tlo, efekty, muzyka; mono, 48 kHz).
Zmiany tylko w stemie mowy + poziom:
 (1) S06-004 (UJ9-07): mowa o 14 kl. (0,5833 s) WCZESNIEJ - ruch ust w klipie zaczyna sie ok. 33,48 s, mowa byla od 34,03 s (diagnoza: +0,62 s);
     obraz nietkniety, dlugosc sceny bez zmian (sklejka bez zmian); efekty/tlo/muzyka bez zmian;
 (2) S06-006 (UJ9-10): fraza 1 ("Ares IV ... godzin.") o +1,00 s PozniEJ (usta Marty w 2. oknie zaczynaja sie ok. 48,3 s); fraza 2 o +0,71 s, fraza 3 o +0,22 s
     (frazy 2 i 3 maja usta w oknie 50,8-51,4 i 52,6-53,5 s - wiec NIE przesuwane o pelna sekunde; pauzy miedzy frazami 0,2 s);
 (3) poziom sceny do -20,5 LUFS (zintegrowany, ebur128), TP <= -1 dBTP: wzmocnienie + limiter szczytow z podgladem (lookahead 5 ms) bez clippingu.
Uzycie: python3 -I media/E01_sc8/montaz/zloz_audio_sc8_v7_lokalny.py <katalog_wyjscia>   (wyjscie: audio_v7_lokalny.flac + stem_mowa_v7_lokalny.flac + raport JSON)"""
import json, os, subprocess, sys
import numpy as np
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d, uniform_filter1d
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
os.chdir(ROOT)
SR = 48000; A = 'media/audio_scen/E01/E01_SCENA08_'
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
CEL_LUFS, CEL_TP = -20.5, -1.0
def rd(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).copy()
def wr(p, x, ch=1):
    d = x if ch == 1 else np.stack([x, x], 1)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', '-c:a', 'flac', '-sample_fmt', 's32', p],
                   input=d.astype(np.float32).tobytes(), check=True)
def ebur(x):   # stereo (dual mono) jak film: I [LUFS], TP [dBTP]
    d = np.stack([x, x], 1).astype(np.float32).tobytes()
    r = subprocess.run(['ffmpeg', '-v', 'info', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       input=d, capture_output=True).stderr.decode()
    I = float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0]); TP = float(r.split('True peak:')[1].split('Peak:')[1].split('dBFS')[0])
    return I, TP
mowa = rd(A + 'stem_mowa_v7.flac'); tlo = rd(A + 'stem_tlo_v7.flac'); ef = rd(A + 'stem_efekty_v7.flac'); muz = rd(A + 'stem_muzyka_v7.flac')
n = len(mowa); f = lambda t: int(round(t * SR))
def przesun(x, a, b, d):   # [a,b) s przesuniete o d s (reszta stemu bez zmian poza zerowaniem starego miejsca)
    seg = x[f(a):f(b)].copy(); return seg, a + d
def fade(seg, ms=8):
    k = f(ms / 1000); seg = seg.copy(); seg[:k] *= np.linspace(0, 1, k); seg[-k:] *= np.linspace(1, 0, k); return seg
# wiersze: (od, do, przesuniecie) - granice w srodku przerw miedzy frazami
ZM = [(33.80, 36.30, -14 / 24),                       # S06-004
      (47.10, 50.55, +1.00), (50.55, 52.16, +0.71), (52.16, 53.60, +0.22)]   # S06-006: frazy 1,2,3
seg = [(fade(mowa[f(a):f(b)]), a + d) for a, b, d in ZM]
nm = mowa.copy()
for a, b, d in ZM: nm[f(a):f(b)] = 0
for s, t in seg:
    i = f(t); nm[i:i + len(s)] += s
mowa7 = nm
assert abs(np.abs(mowa7).max() - np.abs(mowa).max()) < 1e-4
mix0 = mowa7 + tlo + ef + muz
I0, TP0 = ebur(mix0)
def limiter(x, ceil_db, look=0.005):
    c = 10 ** (ceil_db / 20); xo = np.abs(resample_poly(x, 4, 1))   # szczyt prawdziwy (4x)
    need = np.minimum(1.0, c / np.maximum(xo, 1e-9)); need = need.reshape(-1, 4).min(axis=1)
    w = int(look * SR); g = minimum_filter1d(need, 2 * w + 1)
    g = uniform_filter1d(g, 2 * w + 1)    # wygladzenie okna: nie przekracza min w oknie
    return x * g.astype(np.float32), float(20 * np.log10(g.min()))
gain = CEL_LUFS - I0; ceil = CEL_TP - 0.3
for it in range(8):
    y, gr = limiter(mix0 * 10 ** (gain / 20), ceil)
    I, TP = ebur(y)
    if abs(I - CEL_LUFS) < 0.05 and TP <= CEL_TP: break
    gain += CEL_LUFS - I
print(f'przed: {I0:.2f} LUFS, TP {TP0:.2f}; gain {gain:.2f} dB; limiter max redukcja {gr:.2f} dB; po: {I:.2f} LUFS, TP {TP:.2f}')
wr(OUT + '/audio_v7_lokalny.flac', y, 2); wr(OUT + '/stem_mowa_v7_lokalny.flac', mowa7 * 10 ** (gain / 20))
json.dump(dict(przed_lufs=I0, przed_tp=TP0, gain_dB=gain, limiter_max_redukcja_dB=gr, po_lufs=I, po_tp=TP, przesuniecia=[dict(od=a, do=b, przesuniecie_s=round(d, 4)) for a, b, d in ZM]),
          open(OUT + '/audio_v7_lokalny.json', 'w'), indent=1)
