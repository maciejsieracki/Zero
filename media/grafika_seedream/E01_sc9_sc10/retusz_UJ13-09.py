#!/usr/bin/env python3
"""Retusz lokalny 0 USD UJ13-09 START: abazur lampki w rozmytym tle ze stozkowego na kopulkowy.
Uzycie (z korzenia repo): python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_UJ13-09.py
Kciuk NIE jest ruszany (przesuniecie wymaga nowej generacji, patrz RAPORT_RETUSZ_UJ13-09.md)."""
import json, hashlib
import numpy as np, cv2
from PIL import Image
D = 'media/grafika_seedream/E01_sc9_sc10/'
IN = D + 'E01_SC09_UJ13-09_start_flash_v1.png'
OUT = D + 'E01_SC09_UJ13-09_start_flash_v1_lokalny.png'
MASK = OUT[:-4] + '_maska.png'
META = OUT[:-4] + '.meta.json'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
a = np.array(Image.open(IN).convert('RGB')).astype(np.float32)
H, W = a.shape[:2]
# klin miedzy stara (stozkowa) a nowa (wypukla) lewa krawedzia abazura
poly = np.array([(1853, 96), (1836, 64), (1840, 30), (1860, 8), (1888, 0), (1968, 0), (1940, 22), (1900, 54), (1868, 84)], np.int32)
m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [poly], 255)
mb = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 2.5)
# kolor korpusu abazura: mediana wiersza wewnatrz abazura
fill = np.zeros((H, W, 3), np.float32)
for y in range(0, 100):
    fill[y] = np.median(a[y, 2000:2050].reshape(-1, 3), 0)
out = a * (1 - mb[..., None]) + fill * mb[..., None]
mk = cv2.dilate((mb > 0.002).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2) > 0
res8 = np.where(mk[..., None], np.round(out).astype(np.uint8), a.astype(np.uint8))
Image.fromarray(res8).save(OUT)
mask8 = np.where(mk, np.maximum(np.round(mb * 255), 1), 0).astype(np.uint8)
Image.fromarray(mask8).save(MASK)
o = np.array(Image.open(OUT)); i0 = np.array(Image.open(IN))
ch = (o != i0).any(2)
ys, xs = np.where(mask8 > 0)
meta = dict(klatka='UJ13-09_start_flash_v1_lokalny', koszt_usd=0, generacja=False, narzedzia='opencv, numpy, PIL',
 skrypt=D + 'retusz_UJ13-09.py', opis='abazur lampki w tle: wypukla lewa krawedz (kopulka) zamiast stozkowej; kciuk nietkniety (wymaga nowej generacji)',
 wejscie=D + 'E01_SC09_UJ13-09_start_flash_v1.png', wejscie_sha256=sha(IN),
 wyjscie=OUT, wyjscie_sha256=sha(OUT), maska=MASK, maska_sha256=sha(MASK),
 bbox_x0y0x1y1=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1],
 piksele_maski=int((mask8 > 0).sum()), piksele_zmienione=int(ch.sum()), zmienione_poza_maska=int((ch & (mask8 == 0)).sum()),
 rozmiar=[W, H])
json.dump(meta, open(META, 'w'), indent=2)
print(json.dumps(meta, indent=1))
