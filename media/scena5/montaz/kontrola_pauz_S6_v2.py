#!/usr/bin/env python3
"""Pauzy w rozmowie sceny 6 v2 zmierzone z GOTOWYCH plikow (obwiednia RMS 10 ms, progi -35 i -45 dBFS): koniec kwestii A =
ostatnia ramka >= prog w [koniec_A - 0,6; koniec_A + 0,4], poczatek B = pierwsza ramka >= prog w [start_B - 0,4; start_B + 0,6]
(oczekiwane czasy z S6_os_v2.json tylko jako okna szukania). Uzycie: python3 kontrola_pauz_S6_v2.py PLIK [PLIK...]"""
import json, subprocess, sys
import numpy as np
P = [('001 Marcin', 12.28, '002 Marta', 13.20), ('003 Marta', 27.74, '004 Karolina', 28.57), ('004 Karolina', 31.54, '005 Marta', 32.56),
     ('005 Marta', 33.71, '006 Karolina', 34.65), ('006 Karolina', 40.53, '007 Marta (cisza CS-05, wyjatek)', 44.65),
     ('007 Marta', 46.71, '008 Karolina', 47.36), ('008 Karolina', 51.59, '009 Marta', 52.56)]
res = {}
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '1', '-ar', '48000', '-f', 'f32le', '-']), np.float32)
    m = len(x) // 480; db = 20 * np.log10(np.sqrt((x[:m * 480].reshape(m, 480).astype(np.float64) ** 2).mean(1)) + 1e-9); t = np.arange(m) * 0.01
    rows = []
    for thr in (-35, -45):
        for a, ea, b, sb in P:
            w = np.where((t >= ea - 0.6) & (t <= ea + 0.4) & (db >= thr))[0]
            v = np.where((t >= sb - 0.4) & (t <= sb + 0.6) & (db >= thr))[0]
            e = round(float(t[w[-1]] + 0.01), 2) if len(w) else None; s = round(float(t[v[0]]), 2) if len(v) else None
            rows.append(dict(prog_dB=thr, para=f'{a} -> {b}', koniec_A=e, start_B=s, pauza_s=None if e is None or s is None else round(s - e, 2)))
    res[f] = rows
    for r in rows: print(f.split('/')[-1], r)
json.dump(res, open('media/scena5/montaz/S6_v2_kontrola_pauz.json', 'w'), ensure_ascii=False, indent=1)
