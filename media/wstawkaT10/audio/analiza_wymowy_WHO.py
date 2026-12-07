#!/usr/bin/env python3
"""Kontrola wymowy poczatku "WHO" (ECHO-189): polskie "w" = /v/ - spolgloska szczelinowa dzwieczna (szum tarcia 3-8 kHz),
"l/u" = /w/ - polsamogloska bez tarcia (energia prawie tylko < 3 kHz). Dla ramek 10 ms od poczatku slowa (czas z STT):
udzial energii 3-8 kHz w calkowitej. Uzycie: analiza_wymowy_WHO.py plik.mp3 start_slowa_s [plik2 start2 ...]"""
import subprocess, sys
import numpy as np
SR = 22050
def run(p, t0):
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']), np.float32)
    i = int((t0 - 0.06) * SR); out = []
    for k in range(int(sys.argv[0] and 40)):
        s = x[i + k * 220:i + k * 220 + 441] * np.hanning(441); f = np.abs(np.fft.rfft(s)) ** 2; fr = np.fft.rfftfreq(441, 1 / SR)
        out.append((round(t0 - 0.06 + k * 0.01, 2), round(float(f[(fr > 3000) & (fr < 8000)].sum() / (f.sum() + 1e-12)), 3), round(float(10 * np.log10(f.sum() + 1e-12)), 1)))
    return out
a = sys.argv[1:]
for p, t in zip(a[::2], a[1::2]):
    print(p.split('/')[-1], ' '.join(f'{tt}:{r}({e})' for tt, r, e in run(p, float(t))))
