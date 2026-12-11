#!/usr/bin/env python3
"""Lokalnie (0 USD): referencje pochodne dla fali Q106 sc. 9.
 - B2v1_bez_mebli.png: kat kamery B2 (naroznik) z usunietym stolikiem z roslina, lampa stojaca i fotelem (orientacyjne wypelnienie),
 - wycinki z v5 / B2 jako referencje kadru dla ujec UJ13-03, -05, -06, -08.
Uzycie: python3 -I przygotuj_sc9_q106.py"""
import os
import numpy as np
from PIL import Image, ImageFilter
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
TU = os.path.join(REPO, 'media/grafika_seedream/E01_sc9_sc10/')
OUT = TU + 'ref_pochodne/'
rng = np.random.default_rng(11)
im = Image.open(TU + 'E01_SC09_BAZA_widok_z_naroznika_v1.png').convert('RGB')
a = np.array(im).astype(np.float32)

def stretch(y0, y1, sx0, sx1, dx0, dx1, g0=1.0, g1=1.0):
    strip = a[y0:y1, sx0:sx1].mean(axis=1, keepdims=True)
    g = np.linspace(g0, g1, dx1 - dx0)[None, :, None]
    a[y0:y1, dx0:dx1] = strip * g + rng.normal(0, 2.0, (y1 - y0, dx1 - dx0, 3))
# stolik + roslina + lampa stojaca (sciana miedzy oknem a drzwiami)
stretch(480, 915, 1500, 1560, 1280, 1480, 0.95, 1.0)
stretch(915, 1010, 1500, 1560, 1280, 1378, 0.95, 1.0)
# fotel przy prawej scianie (sciana nad listwa, potem wykladzina)
stretch(820, 1085, 2100, 2135, 2135, 2560, 1.0, 1.0)
stretch(1085, 1130, 2100, 2135, 2135, 2560, 1.0, 1.0)
car = a[1250:1400, 1700:2000].mean(axis=(0, 1))
a[1130:1440, 2135:2560] = car + rng.normal(0, 2.0, (310, 425, 3))
res = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
blur = res.filter(ImageFilter.GaussianBlur(6))
m = np.zeros(a.shape[:2], np.float32)
for (x0, y0, x1, y1) in [(1280, 480, 1480, 1010), (2135, 820, 2560, 1440)]:
    m[y0:y1, x0:x1] = 1
m = np.array(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(np.float32)[..., None] / 255
res = Image.fromarray(np.clip(np.array(res).astype(np.float32) * (1 - 0.5 * m) + np.array(blur).astype(np.float32) * 0.5 * m, 0, 255).astype(np.uint8))
res.save(OUT + 'B2v1_bez_mebli.png')

def crop(src, box, name):
    Image.open(TU + src).convert('RGB').crop(box).resize((1920, 1080), Image.LANCZOS).save(OUT + name)
V5 = 'E01_SC09_BAZA_widok_od_drzwi_v5_pas.png'
# UJ13-05: blat od strony Very (dolny kat), kadr z v5
crop(V5, (700, 830, 1700, 1392), 'UJ13-05_wycinek_v5.png')
print('ok')
