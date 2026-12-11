#!/usr/bin/env python3
"""S7-09 (v11, 0 USD): UJ8-21 - przyblizenie x1,5 konczy sie na kl. 58 klipu (= kl. 2456 filmu); kl. 59 (2457) to juz zblizenie Very, wiec nie jest skalowana (usuniety skok skali).
Reszta jak v10 (kl. 0-58 i 94-117 przyblizone, 59-93 bez zmian). Wejscie wideo/UJ8-21_lokalny_v1.mp4, wyjscie wideo/UJ8-21_v11.mp4."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
import retusz_v10_lib as L
L.PODGLAD = 'media/E01_sc7/podglad_v11'
src = 'media/E01_sc7/wideo/UJ8-21_lokalny_v1.mp4'; out = 'media/E01_sc7/wideo/UJ8-21_v11.mp4'
v = L.read(src); res = v.copy()
CW, CH, X0, Y0 = 569, 320, 285, 60
for i in list(range(0, 59)) + list(range(94, len(v))):
    c = v[i][Y0:Y0 + CH, X0:X0 + CW]
    z = cv2.resize(c, (L.W, L.H), interpolation=cv2.INTER_LANCZOS4)
    b = cv2.GaussianBlur(z, (0, 0), 1.0)
    res[i] = cv2.addWeighted(z, 1.35, b, -0.35, 0)
# pomiar skoku: roznica sasiednich klatek na granicy
d = lambda a, b: float(np.abs(a.astype(np.float32) - b.astype(np.float32)).mean())
old = L.read('media/E01_sc7/wideo/UJ8-21_v10.mp4')
print('v10 diff 58-59,59-60,60-61:', d(old[58], old[59]), d(old[59], old[60]), d(old[60], old[61]))
print('v11 diff 58-59,59-60,60-61:', d(res[58], res[59]), d(res[59], res[60]), d(res[60], res[61]))
L.write(res, out)
L.meta(out, src, 'S7-09', 'zblizenie x1,5 na Marka tylko kl. 0-58 i 94-117 (koniec na kl. 2456 filmu); kl. 59 bez skali', 'media/E01_sc7/montaz/retusz_S7-09_UJ8-21_v11.py')
L.prepost('S7-09', old, res, [57, 58, 59, 60], 'UJ8-21')
