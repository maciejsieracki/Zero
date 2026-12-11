#!/usr/bin/env python3
"""S7-09 (v10, 0 USD): UJ8-21 - kadry szerokie z Markiem przy stole (kl. 0-59 i 94-117) przyblizone x1,5 na Marka (okno 569x320, prawy brzeg, y 60-380);
zblizenie Very (kl. 60-93) bez zmian. Czas i synchron bez zmian (te same klatki, tylko kadrowanie). Skalowanie Lanczos + delikatne wyostrzenie.
Wejscie wideo/UJ8-21_lokalny_v1.mp4, wyjscie wideo/UJ8-21_v10.mp4. Uzycie: python3 -I media/E01_sc7/montaz/retusz_S7-09_UJ8-21.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
import retusz_v10_lib as L
src = 'media/E01_sc7/wideo/UJ8-21_lokalny_v1.mp4'; out = 'media/E01_sc7/wideo/UJ8-21_v10.mp4'
v = L.read(src); res = v.copy()
CW, CH, X0, Y0 = 569, 320, 285, 60
for i in list(range(0, 60)) + list(range(94, len(v))):
    c = v[i][Y0:Y0 + CH, X0:X0 + CW]
    z = cv2.resize(c, (L.W, L.H), interpolation=cv2.INTER_LANCZOS4)
    b = cv2.GaussianBlur(z, (0, 0), 1.0)
    res[i] = cv2.addWeighted(z, 1.35, b, -0.35, 0)
L.write(res, out)
L.meta(out, src, 'S7-09', 'zblizenie x1,5 na Marka w kadrach szerokich (kl. 0-59, 94-117); synchron zachowany', 'media/E01_sc7/montaz/retusz_S7-09_UJ8-21.py')
L.prepost('S7-09', v, res, [0, 30, 100], 'UJ8-21')
