#!/usr/bin/env python3
"""Lokalnie (0 USD): zmodyfikowana referencja widok_W z pustym pasem podlogi ok. 1 m (orientacyjnie).
Usuwa stolik z roslina, lampe stojaca, skrzynie oraz prawy koniec biurka; wypelnia sciana/okno/podloga.
Uzycie: python3 -I przygotuj_widok_W_pas.py"""
import os
import numpy as np
from PIL import Image, ImageFilter
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
src = os.path.join(REPO, 'media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_W.jpg')
out = os.path.join(REPO, 'media/grafika_seedream/E01_sc9_sc10/ref_pochodne/M17_widok_W_pas_pusty.png')
a = np.array(Image.open(src).convert('RGB')).astype(np.float32)
H, W, _ = a.shape
rng = np.random.default_rng(7)

def stretch(y0, y1, sx0, sx1, dx0, dx1, g0=1.0, g1=1.0):
    strip = a[y0:y1, sx0:sx1].mean(axis=1, keepdims=True)   # usredniony wiersz
    g = np.linspace(g0, g1, dx1 - dx0)[None, :, None]
    a[y0:y1, dx0:dx1] = strip * g + rng.normal(0, 2.0, (y1 - y0, dx1 - dx0, 3))

# 1) prawa sciana: stolik, roslina, lampa, skrzynia (x 1995..2290)
stretch(560, 840, 2248, 2286, 1995, 2290, 0.72, 1.0)
stretch(840, 1125, 2248, 2286, 1908, 2290, 0.72, 1.0)
stretch(1125, 1225, 2248, 2286, 1895, 2290, 0.72, 1.0)
# podloga w tym rejonie: ciemny granat
floor = a[1390:1430, 1000:1100].mean(axis=(0, 1))
a[1225:1440, 1895:2290] = floor + rng.normal(0, 2.0, (215, 395, 3))
# 2) prawy koniec biurka (prawa strona krzesla)
stretch(930, 1000, 1718, 1796, 1445, 1722, 0.85, 1.0)      # parapet/okno
stretch(1000, 1300, 1718, 1796, 1527, 1722, 0.85, 1.0)     # sciana
a[1300:1440, 1527:1722] = floor + rng.normal(0, 2.0, (140, 195, 3))
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
# lagodzenie szwow
blur = im.filter(ImageFilter.GaussianBlur(6))
m = np.zeros((H, W), np.float32)
for (x0, y0, x1, y1) in [(1895, 560, 2290, 1440), (1445, 930, 1722, 1440)]:
    m[y0:y1, x0:x1] = 1
m = np.array(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(np.float32)[..., None] / 255
res = np.array(im).astype(np.float32) * (1 - m * 0.5) + np.array(blur).astype(np.float32) * m * 0.5
Image.fromarray(np.clip(res, 0, 255).astype(np.uint8)).save(out)
print(out)
