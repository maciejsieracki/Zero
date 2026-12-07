#!/usr/bin/env python3
"""Bezplatna latka lokalna, runda 2 tematu ZERO-E01-T10-KLATKI-009 (ocena Evaluatora: FAIL T10-04_start_v2).
T10-04_start_v3 z v2: szara smuga po przedniej krawedzi usunietej klawiatury (x ok. 600-745, y ok. 693-716) zamalowana
gradientem blatu z pikseli tuz nad nia (y 680-690, srednia kolumnowa wygladzona w poziomie) + szum o odchyleniu
zmierzonym w tym pasie. Maska omija kartki i dlonie. Poza maska piksele identyczne z v2; zapis bezstratny (PNG w .jpg).
Uzycie (z media/wstawkaT10): python3 -I klatki/latka_lokalna_T10_r2.py"""
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
K = 'klatki/'
BAZA, WYJ = 'T10-04_start_v2.jpg', 'T10-04_start_v3'
POLY = [(600, 699), (746, 689), (749, 704), (704, 708), (696, 706), (689, 703), (680, 711), (640, 716), (624, 718),
        (602, 719), (598, 716)]
REF_Y = (680, 690)

def _P(p):
    import os
    return p if os.path.exists(p) else os.path.join(os.path.dirname(p), 'odrzucone', os.path.basename(p))

B = Image.open(_P(K + BAZA)); R = np.asarray(B.convert('RGB'), float)
m = Image.new('L', B.size, 0); ImageDraw.Draw(m).polygon(POLY, fill=255)
M = np.asarray(m) > 0
alfa = np.asarray(m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)), float) / 255
alfa = np.where(M, np.maximum(alfa, 0), 0)[..., None]       # wtapianie tylko do wewnatrz maski
x0, x1 = 590, 749                                            # bez dloni (x >= 750)
pas = R[REF_Y[0]:REF_Y[1], x0:x1]                            # blat tuz nad smuga
kol = pas.mean(0)                                            # srednia kolumnowa (x, 3)
k = np.ones(15) / 15
gl = np.stack([np.convolve(np.pad(kol[:, c], 7, mode='edge'), k, 'valid') for c in range(3)], 1)
szum_sd = float((pas - gl[None]).std())
rng = np.random.default_rng(10)
F = R.copy()
ys = np.arange(R.shape[0])
for xi, x in enumerate(range(x0, x1)):
    F[:, x] = gl[xi] + rng.normal(0, szum_sd, (R.shape[0], 1))
F = np.clip(F, 0, 255)
N = R * (1 - alfa) + F * alfa
N = np.where(M[..., None], N, R)
out = Image.fromarray(np.round(N).astype('uint8'))
out.save(K + WYJ + '.jpg', format='PNG')
A, Bn = R.astype(int), np.asarray(Image.open(K + WYJ + '.jpg').convert('RGB'), int)
d = np.abs(A - Bn).max(2)
L = np.asarray(Image.open(K + WYJ + '.jpg').convert('L'), int); L0 = np.asarray(B.convert('L'), int)
json.dump({'temat': 'ZERO-E01-T10-KLATKI-009', 'runda': 2, 'baza': 'odrzucone/' + BAZA, 'format': 'PNG',
           'metoda': 'latka lokalna bez generowania: gradient blatu z y 680-690 + szum', 'maska': POLY,
           'szum_sd': round(szum_sd, 2), 'poza_maska_max_roznica': int(d[~M].max()),
           'w_masce_px_zmienione_gt8': int((d[M] > 8).sum())}, open(K + WYJ + '.meta.json', 'w'), indent=1, ensure_ascii=False)
print(WYJ, 'poza maska max', int(d[~M].max()), 'szum_sd', round(szum_sd, 2))
