#!/usr/bin/env python3 -I
"""Retusz lokalny v2 klatki UJ9-13 kl.1438 (ECHO-386, BG-016: ostatni lokalny). 0 USD, bez sieci, bez inpaintu.
Usuwa TYLKO operatora (glowa, tulow, reka, nogi); krzeslo zostaje (puste, odsuniete).
Tlo za monitorem: odbicie lustrzane rzedow sasiednich + interpolacja wierszowa; blat: jedna linia krawedzi (analityczna, z antyaliasingiem);
klawiatura przedluzona kopia klawiszy (bez ostrego konca). Pozostala czesc klatki nietknieta (0 px poza maska).
Uruchom z korzenia repo: python3 -I media/E01_sc8/retusz_UJ9-13_kl1438_v2.py   (nie nadpisuje istniejacych plikow)"""
import sys, os, json, hashlib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

D = "media/E01_sc8/klatki_koncowka/"
SRC = D + "UJ9-13_v8_kl1438_pierwsza_Marta.png"
SRC_SHA = "c61c2af90f488e1e20a9d84f37da3eda88a954488b69ab3a751f445003abc33c"
VER = "v2"
OUT = D + f"UJ9-13_START_kl1438_lokalny_{VER}.png"
MASK_OUT = D + f"UJ9-13_START_kl1438_lokalny_{VER}.maska.png"
META = D + f"UJ9-13_START_kl1438_lokalny_{VER}.meta.json"
PODGLAD = D + f"PODGLAD_UJ9-13_kl1438_przed_po_{VER}.png"
for p in (OUT, MASK_OUT, META, PODGLAD):
    if os.path.exists(p): sys.exit("istnieje, nie nadpisuje: " + p)
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
assert sha(SRC) == SRC_SHA

orig = Image.open(SRC).convert("RGB"); W, H = orig.size
O = np.asarray(orig).astype(np.float64)

# --- maska: operator (glowa, barki, reka, tulow) bez krzesla; plus lewa noga pod blatem
U = [(428,226),(433,218),(441,214),(453,213),(463,216),(470,223),(472,234),(471,246),(468,254),(475,258),(484,266),(490,273),(491,281),
     (484,281),(476,283),(464,285),(455,287),(448,291),(444,300),(443,312),(443,330),(442,338),
     (398,338),(394,336),(392,333),(388,331),(388,317),(389,314),(389,304),(394,297),(403,294),(409,288),(414,281),(420,276),(427,270),(432,262),(433,256),(429,250),(427,240)]
L = [(376,352),(405,349),(409,380),(406,412),(405,428),(404,433),(403,445),(397,449),(386,449),(375,445),(369,436),(371,429),(380,420),(377,390)]
mk = Image.new("L", (W*4, H*4), 0); d = ImageDraw.Draw(mk)
S2 = [(423,336),(437,336),(437,350),(433,364),(424,362)]
R = [(415,358),(431,358),(437,372),(435,395),(438,420),(437,439),(425,442),(412,439),(412,422),(416,405),(414,380)]
for P in (U, L, S2, R): d.polygon([(x*4, y*4) for x, y in P], fill=255)
mask = np.asarray(mk.resize((W, H), Image.LANCZOS)) > 127
mask = ndi.binary_fill_holes(mask)
yy, xx = np.mgrid[0:H, 0:W]

def mean(x0, x1, y0, y1): return O[y0:y1, x0:x1].reshape(-1, 3).mean(0)
F = O.copy()

# 1) tlo za operatorem (wiersze 210-296): interpolacja wierszowa lewa<->prawa kotwica z wierszy sasiednich, wygladzona pionowo (tylko wewnatrz maski)
upper = mask & (yy < 297) & ~((xx < 405) & (yy > 288))
fb = O.copy()
for y in range(205, 297):
    xs = np.nonzero(upper[y])[0]
    if len(xs) == 0: continue
    xl, xr = xs.min(), xs.max()
    a = O[y, max(xl-4, 0):xl-1].mean(0); b = O[y, xr+2:xr+5].mean(0)
    for x in xs:
        t = (x-xl)/max(xr-xl, 1); fb[y, x] = a*(1-t) + b*t
# prawa kotwica tylko dla czesci na prawo od monitora: replikacja prawej kotwicy (monitor zakrywa lewa)
for y in range(205, 297):
    xs = np.nonzero(upper[y])[0]
    if len(xs) == 0: continue
    xr = xs.max(); b = O[y, xr+2:xr+5].mean(0)
    if y >= 222:
        for x in xs: fb[y, x] = b
w = upper.astype(float)
sm = np.stack([ndi.gaussian_filter1d(fb[..., c]*w, 2.0, axis=0) for c in range(3)], -1)
sw = ndi.gaussian_filter1d(w, 2.0, axis=0)
fbs = sm/np.maximum(sw[..., None], 1e-6)
F[upper] = fbs[upper]
# 2) monitor: lustro wierszy sasiednich wzgledem lewej krawedzi maski, prawa ramka x 449-452
for y in range(221, 297):
    xs = np.nonzero(mask[y, 395:470])[0]
    if len(xs) == 0: continue
    xv = 395 + xs.min()
    lim = 449 if y < 284 else 2*xv - 385
    for x in range(xv, min(lim, 470)):
        if not mask[y, x]: continue
        s = 2*xv - 1 - x
        if s < 380: s = 380
        F[y, x] = O[y, s]
bez = mean(367, 371, 235, 270)
for y in range(221, 284):
    for x in range(449, 453):
        if mask[y, x]: F[y, x] = bez if y > 224 else F[y, 440]
# 3) blat: jedna linia krawedzi (nachylenie -0.11), powierzchnia, sciana czolowa, cien pod blatem; smuga slonca zanika w prawo
ye = lambda x: 325.6 - 0.083*(x-388)
Cb = mean(376, 380, 286, 292); Cs = mean(397, 400, 310, 320); Clit = mean(381, 386, 320, 324)
Cface = mean(376, 380, 328, 333); Cdark = mean(368, 372, 338, 342)
desk = mask & (yy >= 286) & (xx >= 388)
for y, x in zip(*np.nonzero(desk)):
    e = ye(x); yc = y + 0.5
    if y < 297 and x > 405: pass
    t = np.clip((yc - 291)/(e - 3 - 291), 0, 1)
    surf = Cb*(1-t) + Cs*t
    fx = np.clip(1 - (x-392)/34.0, 0, 1)
    strip = np.clip((yc - (e-8.0))/1.0, 0, 1) * fx
    surf = surf*(1-strip) + Clit*strip
    w1 = np.clip((yc - e)/1.0 + 0.5, 0, 1)          # krawedz: jedna linia z antyaliasingiem
    face = Cface
    w2 = np.clip((yc - (e + 7.6))/1.0 + 0.5, 0, 1)
    col = surf*(1-w1) + face*w1
    below = O[341:344, 366:372].reshape(-1, 3).mean(0)
    cd = Cdark*(1-np.clip((yc-(e+7.6))/(338-(e+7.6)),0,1)) + below*np.clip((yc-(e+7.6))/(338-(e+7.6)),0,1)
    col = col*(1-w2) + cd*w2
    if y < 296 and x <= 440:
        pass
    ramp = np.clip((yc - 288)/9.0, 0, 1)
    if x >= 405: ramp = ramp*ramp*(3-2*ramp)
    shade = 1.0 - 0.2*np.clip((x-396)/47.0, 0, 1)
    col = col*shade
    F[y, x] = F[y, x]*(1-ramp) + col*ramp if y < 297 else col
# 4) klawiatura: przedluzenie kopia klawiszy (przesuniecie 12 px) i skosny koniec z cienka ciemna krawedzia (perspektywa), bez ostrego prostokata
for y in range(291, 318):
    xend = 405.5 - (y-291)*0.2
    for x in range(389, 410):
        if not mask[y, x]: continue
        cov = np.clip(xend - x, 0, 1)                 # pokrycie klawiatura (1 = wewnatrz)
        edge = np.clip(1.0 - abs(x + 0.5 - xend)/1.5, 0, 1)
        col = O[y, x-12]*cov + F[y, x]*(1-cov)
        F[y, x] = col*(1-0.7*edge) + np.array([34., 30., 34.])*0.7*edge
# 5) noga pod blatem: interpolacja wierszowa lewa<->prawa (podloga/cien pod blatem), pionowo wygladzona
lg = mask & (yy >= 340)
fl = O.copy()
for y in range(340, 452):
    xs = np.nonzero(lg[y])[0]
    if len(xs) == 0: continue
    runs = np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1)
    for run in runs:
        xl, xr = run.min(), run.max()
        a = O[y, xl-6:xl-1].mean(0); b = O[y, xr+2:xr+6].mean(0)
        for x in run:
            t = (x-xl)/max(xr-xl, 1); fl[y, x] = a*(1-t) + b*t
w = lg.astype(float)
sm = np.stack([ndi.gaussian_filter1d(fl[..., c]*w, 2.5, axis=0) for c in range(3)], -1)
sw = ndi.gaussian_filter1d(w, 2.5, axis=0)
F[lg] = (sm/np.maximum(sw[..., None], 1e-6))[lg]
# tekstura blatu: delikatna zmiennosc nisko-czestotliwosciowa (bez plaskiego prostokata)
rng0 = np.random.default_rng(5)
low = ndi.gaussian_filter(rng0.normal(0, 1, (H, W)), 5.0); low = low/low.std()*4.5
surf_m = desk & (yy < 322)
F[surf_m] = F[surf_m] + low[surf_m][:, None]*np.array([1.0, 1.0, 1.1])
# 6) ziarno jak w tle
rng = np.random.default_rng(11)
F = F + rng.normal(0, 1.1, F.shape)

inner = ndi.binary_erosion(mask, iterations=1)
alpha = np.where(inner, 1.0, np.where(mask, 0.6, 0.0))
res = O*(1-alpha[..., None]) + F*alpha[..., None]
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
           "metoda": "retusz lokalny v2 bez inpaintu: usuniety tylko operator; krzeslo zostaje puste i odsuniete; tlo za monitorem z odbicia i interpolacji sasiednich wierszy; krawedz blatu jedna linia; klawiatura przedluzona kopia klawiszy; 0 USD, bez sieci",
           "skrypt": "media/E01_sc8/retusz_UJ9-13_kl1438_v2.py", "wersja": VER, "koszt_usd": 0.0,
           "podglad": PODGLAD}, open(META, "w"), indent=1, ensure_ascii=False)
print(OUT, sha(OUT), "poza maska:", poza)
