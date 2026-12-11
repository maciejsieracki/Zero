#!/usr/bin/env python3
"""S7-01 (v11, 0 USD): UJ8-07_lokalny_v1 (W3 bez biurka) - na prawo od drzwi (x>=798) wygladzony pas sciany po retuszu mebla byl rozmyty i bez listwy.
Poprawka: (1) faktura sciany: szum dwuskalowy tylko w jasnosci (odch. ok. 1,6 i 1,8 DN, wartosc dobrana do ziarna sciany z lewej strony drzwi), z miekka maska na pas;
(2) listwa przyscienna: ostre odtworzenie gornej krawedzi (maska nieostrosci 1,6 px) w pasie listwy; (3) drobne ziarno jak w reszcie klatki. Reszta klatki bez zmian (te same klatki, ten sam czas).
Wejscie wideo/UJ8-07_lokalny_v1.mp4, wyjscie wideo/UJ8-07_v11.mp4."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from scipy import ndimage as ndi
import retusz_v10_lib as L
L.PODGLAD = 'media/E01_sc7/podglad_v11'
src = 'media/E01_sc7/wideo/UJ8-07_lokalny_v1.mp4'; out = 'media/E01_sc7/wideo/UJ8-07_v11.mp4'
v = L.read(src); H, W = L.H, L.W
rng = np.random.default_rng(7)
f0 = v[118].astype(np.float32)
src_t = f0[130:380, 668:700]; hp = src_t - cv2.GaussianBlur(src_t, (0, 0), 4)
n1 = ndi.gaussian_filter(rng.normal(0, 1, (H, W)).astype(np.float32), 1.0); n2 = ndi.gaussian_filter(rng.normal(0, 1, (H, W)).astype(np.float32), 3.0)
T = (n1 / n1.std() * 1.6 + n2 / n2.std() * 1.8)[..., None] * np.array([1.0, 0.95, 0.9], np.float32)   # tylko jasnosc (monochromatyczne, lekko cieple)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# gorna krawedz listwy: y = 392+ (x-702)*0.36 (pomiar: (702,398)-(796,432)); pas sciany nad nia
bb = 396 + 0.36 * (xx - 702)
wall = ((xx >= 796) & (yy >= 80) & (yy < bb - 2)).astype(np.float32)
wall = ndi.gaussian_filter(wall, 2.0)[..., None]
band = ((xx >= 796) & (yy >= bb - 6) & (yy < bb + 34)).astype(np.float32)
band = ndi.gaussian_filter(band, 1.5)[..., None]
res = []
for i in range(len(v)):
    f = v[i].astype(np.float32)
    ft = f + T * wall
    bl = cv2.GaussianBlur(ft, (0, 0), 1.6); sh = ft + 1.2 * (ft - bl)
    ft = ft * (1 - band) + sh * band
    res.append(np.clip(ft, 0, 255).astype(np.uint8))
res = np.stack(res)
L.write(res, out)
L.meta(out, src, 'S7-01', 'UJ8-07: faktura sciany i ostra listwa przy drzwiach (usuniety rozmyty pas)', 'media/E01_sc7/montaz/retusz_S7-01_UJ8-07_v11.py')
L.prepost('S7-01', v, res, [10, 60, 118], 'UJ8-07')
cv2.imwrite('/tmp/claude-0/s2/s01b.png', cv2.cvtColor(cv2.resize(np.concatenate([v[10][300:480, 620:854], res[10][300:480, 620:854]], 1), None, fx=2.2, fy=2.2), cv2.COLOR_RGB2BGR))
