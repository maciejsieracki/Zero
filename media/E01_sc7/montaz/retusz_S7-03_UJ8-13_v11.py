#!/usr/bin/env python3
"""S7-03 (v11, 0 USD): UJ8-13 - tablica (prawy koniec, lewy brzeg kadru) miala wykres z osiami; zmazany (kreda = jasne cienkie kreski, tlo = mediana 31 px) i zastapiony schematem z UJ8-07_lokalny_v1 kl. 118
(ten sam prawy koniec tablicy, kamera K2) przez PRZYBLIZONA homografie: czworokat tablicy UJ8-07 [(0,0),(205,38),(212,297),(0,392)] -> UJ8-13 [(0,-20),(141,-26),(146,272),(0,302)]
(gora tablicy poza kadrem, wiec skrocenie szacunkowe). Wejscie wideo/UJ8-13_biurko_v9.mp4 (bez biurka w tym kadrze), wyjscie wideo/UJ8-13_v11.mp4.
UJ8-12: NIE nakladano (widoczny lewy koniec tablicy, ktorego UJ8-07 nie pokazuje; tresc: prostokat i zolte strzalki zgodne ze schematem W1). UJ8-16: patrz raport (czeka na platny klip)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from scipy import ndimage as ndi
import retusz_v10_lib as L
L.PODGLAD = 'media/E01_sc7/podglad_v11'
W_ = 'media/E01_sc7/wideo/'
src = W_ + 'UJ8-13_biurko_v9.mp4'; out = W_ + 'UJ8-13_v11.mp4'
v = L.read(src); a07 = L.read(W_ + 'UJ8-07_lokalny_v1.mp4')[118]
H, W = L.H, L.W
rng = np.random.default_rng(13)
def chalk_alpha(f, thr=7.0, gain=34.0):
    lum = f.astype(np.float32).mean(-1)
    return np.clip((lum - ndi.median_filter(lum, size=15) - thr) / gain, 0, 1)
S = np.float32([(0, 0), (205, 38), (212, 297), (0, 392)]); T = np.float32([(0, -20), (141, -26), (146, 272), (0, 302)])
M = cv2.getPerspectiveTransform(S, T)
yy, xx = np.mgrid[0:H, 0:W]
board07 = (xx < 200) & (yy > 8) & (yy < (392 - (392 - 297) * xx / 212.0) - 6)
alp07 = chalk_alpha(a07) * board07 * (np.arange(H)[:, None] < 410)
alw = cv2.warpPerspective(alp07.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC)
colw = cv2.warpPerspective(a07.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC)
boardT = np.zeros((H, W), np.float32); cv2.fillPoly(boardT, [np.int32([(0, 0), (134, 0), (139, 262), (0, 290)])], 1.0)
boardT = ndi.gaussian_filter(boardT, 1.2)
alw = np.clip(alw, 0, 1) * boardT * 0.9
f0 = v[30]
reg = np.zeros((H, W), bool); reg[0:276, 0:138] = True
al = chalk_alpha(f0, 5.0, 25.0) > 0.05
sk = ndi.binary_dilation(al & reg, iterations=3)
sk &= ~((yy > 262) & (xx < 150))                         # polka z kreda i gabka zostaja
med = np.stack([ndi.median_filter(f0[..., c], size=31) for c in range(3)], -1).astype(np.float32)
m = ndi.gaussian_filter(sk.astype(np.float32), 1.0)[..., None]
res = []
for i in range(len(v)):
    f = v[i].astype(np.float32)
    base = f * (1 - m) + (med + rng.normal(0, 2.0, med.shape).astype(np.float32)) * m
    r = base * (1 - alw[..., None]) + np.clip(colw, 0, 255) * alw[..., None]
    res.append(np.clip(r, 0, 255).astype(np.uint8))
res = np.stack(res)
L.write(res, out)
L.meta(out, src, 'S7-03', 'UJ8-13: schemat z UJ8-07 (przyblizona homografia) zamiast wykresu z osiami na tablicy', 'media/E01_sc7/montaz/retusz_S7-03_UJ8-13_v11.py')
L.prepost('S7-03', v, res, [0, 60, 117], 'UJ8-13')
import cv2 as c2
c2.imwrite('/tmp/claude-0/s2/s13.png', c2.cvtColor(np.concatenate([v[60][:330, :260], res[60][:330, :260]], 1), c2.COLOR_RGB2BGR))
