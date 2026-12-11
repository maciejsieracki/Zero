#!/usr/bin/env python3
"""Audio sceny 8 v8_lokalny (0 USD, lokalny ffmpeg + numpy; v1-v7 nietkniete). Wejscie: stemy v7 (mowa, tlo, efekty, muzyka; mono, 48 kHz).
Poprawki po EVAL1 v7_lokalny (PWN):
 (1) S06-004 (UJ9-07): mowa o 14 kl. (0,5833 s) WCZESNIEJ, obraz bez zmian. Zlecenie/diagnoza mowily "przytnij 14 kl. z poczatku UJ9-07", ale mowa jest o 0,55-0,62 s POZNIEJ niz usta,
     wiec przyciecie obrazu z poczatku klipu przyspieszyloby usta i POGORSZYLO rozjazd (ok. 1,1 s); odpowiada mu tylko przyspieszenie mowy (zmierzone w v8, patrz raport);
 (2) S06-006 (UJ9-10): CALA kwestia (frazy 1-3, z naturalnymi pauzami 0,25/0,13 s - bez skracania, poprawka pkt 2 EVAL1) o +1,00 s pozniej (wg diagnozy: audio o +1,0 s);
     zeby frazy 2-3 nadal trafialy w usta, obraz wydluzony o 24 kl. (wstawka Tomka przed oknem ust nr 4); do stemow tla/muzyki/efektow wstawiona sekunda cichego tla
     (zapetlone ok. -46 dB, crossfade 120 ms) przed cue muzyki 52,28 s;
 (3) poziom sceny -20,5 LUFS, TP <= -1 dBTP (wzmocnienie + limiter z podgladem 5 ms, bez clippingu).
Uzycie: python3 -I media/E01_sc8/montaz/zloz_audio_sc8_v8_lokalny.py <katalog_wyjscia>   (wyjscie: audio_v8_lokalny.flac + stem_mowa_v8_lokalny.flac + raport JSON)"""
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
XF = f(0.12)
def sklej(parts):   # parts: lista (a, b) w s; kazdy kolejny kawalek z pre-rollem XF (crossfade rownomocny); dlugosc = suma (b - a)
    out = x_ = None
    for (src, a, b) in parts:
        if out is None: out = src[f(a):f(b)].copy(); continue
        pre = src[f(a) - XF:f(a)]; body = src[f(a):f(b)]
        t = np.linspace(0, np.pi / 2, XF, dtype=np.float32)
        out[-XF:] = out[-XF:] * np.cos(t) + pre * np.sin(t)
        out = np.concatenate([out, body])
    return out
S004 = (33.80, 36.30, -14 / 24); INS = 1.0; T_INS = 52.20
def lista(src):   # stemy tla/muzyki/efektow
    return sklej([(src, 0, T_INS), (src, 51.55, 52.15), (src, 51.55, 51.95), (src, T_INS, n / SR)])
def lista_mowa(src):   # mowa: S06-004 przesuniete (jak v7), potem cisza 1,0 s wstawiona w przerwie przed kwestia 006 (bez crossfade: cisza na zlaczeniu)
    a, b, d = S004; m = src.copy(); seg = src[f(a):f(b)].copy(); k = f(0.008)
    seg[:k] *= np.linspace(0, 1, k); seg[-k:] *= np.linspace(1, 0, k)
    m[f(a):f(b)] = 0; i = f(a + d); m[i:i + len(seg)] += seg
    assert np.abs(m[f(46.5):f(47.10)]).max() < 5e-3 and np.abs(np.abs(m).max() - np.abs(src).max()) < 1e-4
    return np.concatenate([m[:f(47.10)], np.zeros(f(INS), np.float32), m[f(47.10):]])
mowa7 = lista_mowa(mowa); tlo = lista(tlo); ef = lista(ef); muz = lista(muz)
assert len(mowa7) == len(tlo) == len(ef) == len(muz), (len(mowa7), len(tlo), len(ef), len(muz))
assert abs(len(mowa7) / SR - (n / SR + INS)) < 2 / SR
ZM = [(S004[0], S004[1], 'mowa 004 o 14 kl. wczesniej', S004[2]), (47.10, 47.10, 'wstawka ciszy w mowie (+1,00 s calej kwestii 006)', INS)]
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
wr(OUT + '/audio_v8_lokalny.flac', y, 2); wr(OUT + '/stem_mowa_v8_lokalny.flac', mowa7 * 10 ** (gain / 20))
json.dump(dict(przed_lufs=I0, przed_tp=TP0, gain_dB=gain, limiter_max_redukcja_dB=gr, po_lufs=I, po_tp=TP, operacje=[dict(od=a, do=b, opis=o, dlugosc_s=round(d, 4)) for a, b, o, d in ZM], dlugosc_s=len(mowa7) / SR),
          open(OUT + '/audio_v8_lokalny.json', 'w'), indent=1)
