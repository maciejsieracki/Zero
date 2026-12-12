#!/usr/bin/env python3 -I
"""Retusz lokalny klatki UJ9-13 kl.1438 (v8): usuniecie operatora i krzesla przy lewym biurku (ECHO-386). 0 USD, bez sieci.
Uruchom z korzenia repo: python3 -I media/E01_sc8/retusz_UJ9-13_kl1438.py [wersja]   (nie nadpisuje istniejacych plikow)"""
import sys, os, json, hashlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

D = "media/E01_sc8/klatki_koncowka/"
SRC = D + "UJ9-13_v8_kl1438_pierwsza_Marta.png"
SRC_SHA = "c61c2af90f488e1e20a9d84f37da3eda88a954488b69ab3a751f445003abc33c"
VER = sys.argv[1] if len(sys.argv) > 1 else "v1"
OUT = D + f"UJ9-13_START_kl1438_lokalny_{VER}.png"
MASK_OUT = D + f"UJ9-13_START_kl1438_lokalny_{VER}.maska.png"
META = D + f"UJ9-13_START_kl1438_lokalny_{VER}.meta.json"
PODGLAD = D + f"PODGLAD_UJ9-13_kl1438_przed_po_{VER}.png"
for p in (OUT, MASK_OUT, META, PODGLAD):
    if os.path.exists(p): sys.exit("istnieje, nie nadpisuje: " + p)

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
assert sha(SRC) == SRC_SHA

# obrys operatora + krzesla (wspolrzedne natywne 854x480); prawa krawedz idzie po konturze Marty (+2 px zapasu po stronie operatora)
P = [(424,232),(428,219),(434,215),(446,214),(462,217),(468,230),(467,246),(472,256),(490,270),
     (490,283),(488,300),(486,308),(485,317),(484,333),(485,343),(483,358),(482.5,367),(481,383),(476,408),(470,430),(474,437),(480,444),(488,451),(488,474),
     (392,474),(366,440),(368,432),(375,412),(376,390),(376,365),(386,350),(394,343),(397,332),(398,320),(396,316),(394,303),(399,296),(412,289),(418,278),(428,268),(429,256),(424,244)]

orig = Image.open(SRC).convert("RGB")
W, H = orig.size
O = np.asarray(orig).astype(np.float64)

mk = Image.new("L", (W*4, H*4), 0)
ImageDraw.Draw(mk).polygon([(x*4, y*4) for x, y in P], fill=255)
mask = np.asarray(mk.resize((W, H), Image.LANCZOS)) > 127
# bez dziur, bez wyjscia poza obszar roboczy
mask = ndi.binary_fill_holes(mask)

# --- warstwa bazowa: inpaint (tlo pod glowa, za biurkiem)
base = cv2.inpaint(np.asarray(orig), (ndi.binary_dilation(mask, iterations=1)*255).astype(np.uint8), 6, cv2.INPAINT_TELEA).astype(np.float64)

S = 4
X0, Y0, X1, Y1 = 360, 205, 500, 480
cw, chh = (X1-X0)*S, (Y1-Y0)*S
canvas = Image.fromarray(np.clip(base[Y0:Y1, X0:X1], 0, 255).astype(np.uint8)).resize((cw, chh), Image.BICUBIC)
dr = ImageDraw.Draw(canvas)
def T(pts): return [((x-X0)*S, (y-Y0)*S) for x, y in pts]
def poly(pts, col): dr.polygon(T(pts), fill=tuple(int(c) for c in col))

def samp(x, y, r=1):
    return O[int(y)-r:int(y)+r+1, int(x)-r:int(x)+r+1].reshape(-1, 3).mean(0)

# 1) pustka pod blatem i podloga: profil pionowy brany z kolumn tuz przy lewym brzegu maski, rozciagniety poziomo
prof = {}
for y in range(338, 478):
    xs = np.nonzero(mask[y])[0]
    if len(xs) == 0: continue
    xL = int(xs.min())
    prof[y] = (xL, O[y, xL-8:xL-1].mean(0))
ys = sorted(prof)
cc = ndi.gaussian_filter1d(np.array([prof[y][1] for y in ys]), 1.5, axis=0)
for i, y in enumerate(ys):
    xL = prof[y][0]
    if y < 346: continue
    dr.rectangle([(xL-2-X0)*S, (y-Y0)*S, (492-X0)*S, (y-Y0+1)*S], fill=tuple(int(c) for c in cc[i]))

# 2) blat: powierzchnia (lewy brzeg = kolor przy maski, w prawo przechodzi w szary blat), krawedz czolowa
gray_front = np.array([153., 137., 138.]); gray_rear = np.array([122., 116., 124.])
for y in range(293, 332):
    t_y = np.clip((y-297)/(326-297), 0, 1)
    g = gray_rear*(1-t_y) + gray_front*t_y
    xs = np.nonzero(mask[y])[0]
    xL = int(xs.min()) if len(xs) else 396
    left = O[y, xL-4:xL-1].mean(0)
    keyb = 305 <= y <= 319
    for x in range(xL-1, 493):
        t = np.clip((x-xL)/30.0, 0, 1)
        col = g if keyb else left*(1-t) + g*t
        if y > 321 - (x-388)*0.1 + 9: continue
        if y < 297 - (x-396)*0.04: continue
        dr.rectangle([(x-X0)*S, (y-Y0)*S, (x-X0+1)*S-1, (y-Y0+1)*S-1], fill=tuple(int(c) for c in col))
# profil krawedzi czolowej z kolumny x=388 (replikacja wzdluz nachylenia -0.1 px/px)
for x in range(396, 493):
    dy = -(x-388)*0.1
    for y in range(326, 346):
        sy = y - dy
        y0i = int(np.floor(sy)); f = sy - y0i
        col = O[y0i, 388]*(1-f) + O[y0i+1, 388]*f
        dr.rectangle([(x-X0)*S, (y-Y0)*S, (x-X0+1)*S-1, (y-Y0+1)*S-1], fill=tuple(int(c) for c in col))
# koniec klawiatury (reka zasloniala prawy koniec)
poly([(392,306),(398,305),(398,318),(392,319)], samp(385, 312, 1))

# 3) monitor: przedluzenie ekranu i ramka
for y in range(226, 281):
    col = O[y, 424:427].mean(0)
    dr.rectangle([(427-X0)*S, (y-Y0)*S, (443-X0)*S, (y-Y0+1)*S], fill=tuple(int(c) for c in col))
bez = samp(373, 240, 1)
poly([(443,224),(447,224),(447,285),(443,285)], bez)
poly([(427,222),(447,222),(447,226),(427,226)], samp(400, 223, 1))
poly([(427,281),(447,281),(447,285),(427,285)], samp(400, 283, 1))

canvas = canvas.filter(ImageFilter.GaussianBlur(1.6))
small = np.asarray(canvas.resize((X1-X0, Y1-Y0), Image.LANCZOS)).astype(np.float64)
new = O.copy()
region = base.copy()
region[Y0:Y1, X0:X1] = small
# ziarno
rng = np.random.default_rng(7)
region += rng.normal(0, 1.6, region.shape)

# kompozyt: tylko wewnatrz maski, miekkie przejscie 1 px do wewnatrz
inner = ndi.binary_erosion(mask, iterations=2)
alpha = np.clip(ndi.gaussian_filter(inner.astype(float), 1.0), 0, 1)
alpha = np.where(mask, np.maximum(alpha, 0.0), 0.0)
alpha = np.where(mask & ~inner, np.clip(alpha, 0.35, 1.0), alpha)
alpha = np.where(mask, np.maximum(alpha, 0.35), 0.0)
res = O*(1-alpha[..., None]) + region*alpha[..., None]
res = np.clip(np.rint(res), 0, 255).astype(np.uint8)
res[~mask] = np.asarray(orig)[~mask]
Image.fromarray(res).save(OUT)
Image.fromarray((mask*255).astype(np.uint8)).save(MASK_OUT)
diff = np.any(res != np.asarray(orig), axis=2)
poza = int((diff & ~mask).sum())
cmp_ = Image.new("RGB", (W*2, H)); cmp_.paste(orig, (0, 0)); cmp_.paste(Image.fromarray(res), (W, 0)); cmp_.save(PODGLAD)
json.dump({"wejscie": SRC, "sha256_wejscia": SRC_SHA, "wynik": OUT, "sha256_wyniku": sha(OUT),
           "maska": MASK_OUT, "sha256_maski": sha(MASK_OUT), "rozmiar": [W, H],
           "pikseli_w_masce": int(mask.sum()), "pikseli_zmienionych": int(diff.sum()), "pikseli_zmienionych_poza_maska": poza,
           "metoda": "retusz lokalny: obrys operatora i krzesla (wielokat), inpaint tla + malowanie blatu, ramki monitora, pustki pod blatem i podlogi; 0 USD, bez sieci",
           "skrypt": "media/E01_sc8/retusz_UJ9-13_kl1438.py", "wersja": VER, "koszt_usd": 0.0,
           "podglad": PODGLAD}, open(META, "w"), indent=1, ensure_ascii=False)
print(OUT, sha(OUT), "poza maska:", poza)
