#!/usr/bin/env python3
# Lokalna obrobka montazowa klatek T-7 (0 USD, bez generatora). Uruchamiac: python3 -I montaz_T7.py
import os, numpy as np, cv2
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
def load(n): return Image.open(os.path.join(SRC, n)).convert("RGB")
def save(im, n): im.save(os.path.join(HERE, n.replace(".png", "") + "_montaz.png"))
rng = np.random.default_rng(7)

# UJ10-04 v3: przyciecie prawej krawedzi do x=2510, skala 2560x1440 (14. osoba od x~2513)
im = load("E01_T07_UJ10-04_start_v3.png")
c = im.crop((0, 0, 2510, 1440))
c = c.resize((2560, int(round(1440 * 2560 / 2510 / 1)) ), Image.LANCZOS)
# zachowaj proporcje: przytnij gore/dol do 1440 (srodek)
h = c.size[1]; t = (h - 1440) // 2
c = c.crop((0, t, 2560, t + 1440))
save(c, "E01_T07_UJ10-04_start_v3.png")

# UJ10-07 v3: chlodny grading lewej strony (x<1300), potem kadr na prawy kciuk 1280x720 od x=1280, upscale 2x (do 2560x1440)
im = load("E01_T07_UJ10-07_start_v3.png")
g = np.asarray(im).astype(np.float32)
w = np.clip((1300 - np.arange(g.shape[1])) / 500.0, 0, 1)[None, :, None]
g = g * (1 - w) + g * np.array([0.88, 0.98, 1.12], np.float32) * w
im = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8))
X0, Y0 = 1280, 520
c = im.crop((X0, Y0, X0 + 1280, Y0 + 720)).resize((2560, 1440), Image.LANCZOS)
save(c, "E01_T07_UJ10-07_start_v3.png")

# UJ10-03 v1: retusz plamy na podlodze (prawy dol)
im = load("E01_T07_UJ10-03_start_v1.png"); a = np.asarray(im).copy()
pts = np.array([(330,130),(470,118),(600,125),(860,150),(860,290),(260,290),(235,250),(205,225),(270,185),(285,170),(350,155)]) + (1700, 1150)
pts[:, 0] = np.where(pts[:, 0] >= 2555, 2560, pts[:, 0])
m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [pts.astype(np.int32)], 255)
m = cv2.dilate(m, np.ones((19, 19), np.uint8))
# wypelnienie gladkim gradientem: inpaint na zmniejszonej kopii, potem powrot + ziarno
s = 8
small = cv2.resize(a, (a.shape[1]//s, a.shape[0]//s), interpolation=cv2.INTER_AREA)
ms = cv2.resize(m, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)
fill = cv2.inpaint(small, ms, 25, cv2.INPAINT_NS)
fill = cv2.resize(fill, (a.shape[1], a.shape[0]), interpolation=cv2.INTER_CUBIC)
fill = cv2.GaussianBlur(fill, (0, 0), 6).astype(np.float32)
grain = rng.normal(0, 1.6, a.shape[:2])[..., None]
fill = fill + grain
al = cv2.GaussianBlur(m, (0, 0), 7).astype(np.float32)[..., None] / 255.0
out = a.astype(np.float32) * (1 - al) + fill * al
save(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), "E01_T07_UJ10-03_start_v1.png")

# UJ10-06 v2: usuniecie ikon paska stanu i linii home pod nakladke 18:23 (puste miejsce na ekranie)
im = load("E01_T07_UJ10-06_start_v2.png"); a = np.asarray(im).copy()
m = np.zeros(a.shape[:2], np.uint8)
cv2.rectangle(m, (1425, 205), (1550, 240), 255, -1)   # sygnal, Wi-Fi, bateria
cv2.rectangle(m, (1175, 1192), (1375, 1212), 255, -1) # linia home
fill = cv2.inpaint(a, m, 6, cv2.INPAINT_TELEA)
save(Image.fromarray(fill), "E01_T07_UJ10-06_start_v2.png")
# UJ10-05 v2: bez obrobki (wg EVAL/FC brak wymogu montazowego)
