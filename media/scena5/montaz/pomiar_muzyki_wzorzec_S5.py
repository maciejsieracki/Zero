#!/usr/bin/env python3
"""Pomiar poziomu muzyki w gotowym filmie: regresja (najmniejsze kwadraty) skladowej muzyki (film z muzyka - film bez muzyki)
wzgledem pliku muzyki (i ewentualnej doklejki), w oknach (po fade-in 2 s) przed pierwsza kwestia / pod dialogiem / po ostatniej. Wynik w dB.
Uzycie: python3 pomiar_muzyki_wzorzec_S5.py Z_MUZYKA BEZ_MUZYKI MUZYKA PIERWSZA OSTATNIA [DOKLEJKA_ZRODLO:SCENA]"""
import subprocess, sys, json
import numpy as np
SR = 48000
def dec(p):
    return np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a:0', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), np.float32).astype(np.float64)
def main():
    zm, bez, mus, p1, p2 = sys.argv[1:6]; p1, p2 = float(p1), float(p2)
    a, b, m = dec(zm), dec(bez), dec(mus); n = min(len(a), len(b)); r = a[:n] - b[:n]
    M = np.zeros(n); k = min(n, len(m)); M[:k] = m[:k]; regs = [M]
    if len(sys.argv) > 6:
        zr, sc = (float(v) for v in sys.argv[6].split(':')); i0, j0 = int(zr * SR), int(sc * SR)
        D = np.zeros(n); seg = m[i0:i0 + n - j0]; D[j0:j0 + len(seg)] = seg; regs.append(D)
    out = {}
    for name, (t0, t1) in {'przed_pierwsza': (2.1, p1 - 0.6), 'pod_dialogiem': (p1 + 0.2, p2 - 0.2), 'po_ostatniej': (p2 + 0.6, n / SR - 2.2)}.items():
        i, j = int(t0 * SR), int(t1 * SR)
        if j - i < SR // 2: out[name] = None; continue
        X = np.stack([x[i:j] for x in regs], 1); g = np.linalg.lstsq(X, r[i:j], rcond=None)[0]
        out[name] = dict(okno_s=[round(t0, 2), round(t1, 2)], wzmocnienie_dB=[round(20 * np.log10(abs(x) + 1e-12), 2) for x in g])
    print(json.dumps(out, ensure_ascii=False))
main()
