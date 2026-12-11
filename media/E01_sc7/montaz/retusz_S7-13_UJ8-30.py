#!/usr/bin/env python3
"""S7-13 (v10, 0 USD): UJ8-30 - jedno ujecie zamiast wstawki z UJ8-26 z przenikaniem (w czesci B usta w ruchu).
Materialem jest UJ8-26 kl. 0-29 (usta zamkniete, lagodny usmiech) (kl. 30 otwiera usta, wiec bez niej) rozciagniete na 96 klatek (4 s): mieszanie sasiednich klatek (ruch minimalny),
plus powolny najazd x1,00 -> x1,07 (kadr na srodek, wygladzone przyspieszenie). Brak mowy w tym materiale, wiec nic nie rozjezdza sie z dzwiekiem.
Wejscie wideo/UJ8-26_v10.mp4 (po S7-11), wyjscie wideo/UJ8-30_v10.mp4. Uzycie: python3 -I media/E01_sc7/montaz/retusz_S7-13_UJ8-30.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
import retusz_v10_lib as L
src = 'media/E01_sc7/wideo/UJ8-26_v10.mp4'; out = 'media/E01_sc7/wideo/UJ8-30_v10.mp4'
old = L.read('media/E01_sc7/wideo/UJ8-30_lokalny_v1.mp4')   # tylko do podgladu przed/po
v = L.read(src)[:30].astype(np.float32); N = 96; res = []
for i in range(N):
    t = i * 29 / (N - 1); a = int(np.floor(t)); b = min(a + 1, 29); w = t - a
    f = v[a] * (1 - w) + v[b] * w
    u = i / (N - 1); s = 1 + 0.07 * (u * u * (3 - 2 * u))
    cw, ch = L.W / s, L.H / s; x0, y0 = (L.W - cw) / 2, (L.H - ch) / 2
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    res.append(np.clip(cv2.warpAffine(f, M, (L.W, L.H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), 0, 255).astype(np.uint8))
res = np.stack(res)
L.write(res, out)
L.meta(out, src, 'S7-13', 'UJ8-30 jako jedno ujecie z UJ8-26 kl. 0-29 (zwolnione ok. x3,3, najazd x1,07), bez wstawki z ruchem ust', 'media/E01_sc7/montaz/retusz_S7-13_UJ8-30.py')
L.prepost('S7-13', old, res, [0, 20, 40, 70, 95], 'UJ8-30')
