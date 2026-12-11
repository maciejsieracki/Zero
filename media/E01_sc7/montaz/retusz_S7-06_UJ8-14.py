#!/usr/bin/env python3
"""S7-06 (v10, 0 USD): UJ8-14 - tablica nie moze wylaniac sie za Markiem (kanon: za Marta/Markiem w tym ujeciu tylko sciana, tablica jest za ich plecami).
Plyta = klatka 0 (kamera statyczna, pomiar). W prostokacie R (tablica + listwa swietlowki) piksele, ktore sie zmienily wzgledem klatki 0
(tablica, listwa), zastapione klatka 0; glowa Marka jest nieruchoma (D~0), wiec zostaje oryginalem. Gladka maska (rozmycie), ziarno dolozone.
Wejscie: wideo/UJ8-14_biurko_v9.mp4 (szare biurko zostaje, ECHO-358). Wyjscie: wideo/UJ8-14_v10.mp4 + .meta.json + podglad_v10/S7-06_*.png
Uzycie (z korzenia repo): python3 -I media/E01_sc7/montaz/retusz_S7-06_UJ8-14.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import retusz_v10_lib as L
src = 'media/E01_sc7/wideo/UJ8-14_biurko_v9.mp4'; out = 'media/E01_sc7/wideo/UJ8-14_v10.mp4'
v = L.read(src); f0 = v[0].astype(np.float32)
x0, x1, y0, y1 = 556, 735, 12, 232
R = np.zeros(v.shape[1:3], np.float32); R[y0:y1, x0:x1] = 1
res = []; rng = np.random.default_rng(7)
for i in range(len(v)):
    f = v[i].astype(np.float32)
    d = np.abs(f - f0).max(-1) > 9
    d = ndi.binary_closing(ndi.binary_dilation(d & (R > 0), iterations=3), iterations=4)
    d = ndi.binary_fill_holes(d)
    m = ndi.gaussian_filter(d.astype(np.float32), 2.0) * ndi.gaussian_filter(R, 3.0)
    m = np.clip(m * 1.0, 0, 1)[..., None]
    plate = f0 + rng.normal(0, 2.0, f0.shape).astype(np.float32)
    res.append(np.clip(f * (1 - m) + plate * m, 0, 255).astype(np.uint8))
res = np.stack(res)
L.write(res, out)
L.meta(out, src, 'S7-06', 'tablica za Markiem usunieta (plyta = klatka 0)', 'media/E01_sc7/montaz/retusz_S7-06_UJ8-14.py')
L.prepost('S7-06', v, res, [0, 14, 18, 40, 95], 'UJ8-14')
