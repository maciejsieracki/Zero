#!/usr/bin/env python3
"""ZERO-E01-MIKS-011: poziom czesci pliku montazowego muzyki sceny 4 wzgledem plikow zrodlowych (regresja, numpy).
Korytarz: montaz v2 [2; 27] s vs TM-01 szpital_Aga_v1 (ta sama os). Sala: montaz v2 [30; 41] s vs TM-03 smyczki OIT
przesuniete o 3,667 s (petla A zrodla 25,0 s = scena 28,667 s)."""
import subprocess, json
import numpy as np
SR = 48000
def dec(p): return np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), np.float32).astype(np.float64)
m = dec('media/muzyka/E01/E01_M_scena04_montaz_korytarz_sala_v2.mp3')
k = dec('media/muzyka/E01/E01_M_scena04_TM01_szpital_Aga_v1.mp3')
s = dec('media/muzyka/E01/E01_M_scena16_TM03_smyczki_OIT_v1.mp3')
out = {}
for name, (t0, t1, src, off) in {'korytarz': (2.0, 27.0, k, 0.0), 'sala': (30.0, 41.0, s, -3.6667)}.items():
    best = None
    for d in range(-200, 201):  # dostrojenie przesuniecia +-200 probek
        i, j = int(t0 * SR), int(t1 * SR); a = int((t0 + off) * SR) + d
        x = src[a:a + (j - i)]; y = m[i:j]
        g = np.dot(x, y) / np.dot(x, x); R2 = 1 - np.sum((y - g * x) ** 2) / np.sum(y ** 2)
        if best is None or R2 > best[1]: best = (g, R2, d)
    out[name] = dict(okno_sceny_s=[t0, t1], wzmocnienie_dB=round(20 * np.log10(abs(best[0])), 2), R2=round(float(best[1]), 4), przesuniecie_probek=best[2])
json.dump(out, open('media/miks_kontrola/pomiar_montazu_muzyki_sc4.json', 'w'), ensure_ascii=False, indent=1); print(out)
