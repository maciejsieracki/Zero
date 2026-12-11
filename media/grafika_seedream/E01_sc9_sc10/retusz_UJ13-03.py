#!/usr/bin/env python3
"""Retusz lokalny 0 USD klatki UJ13-03 v2: usuniecie ciemnych nog i buta za krzeslem.
Uzycie (z korzenia repo): python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_UJ13-03.py [--debug KATALOG]
Tlo odtwarzane z pikseli sasiednich (lewa i prawa kolumna czystej sciany/podlogi),
krzeslo chronione maska koloru (drewno), zmiana tylko wewnatrz maski M."""
import sys, json, hashlib, os
import numpy as np, cv2
from PIL import Image

D = 'media/grafika_seedream/E01_sc9_sc10/'
IN = D + 'E01_SC09_UJ13-03_start_v2.png'
OUT = D + 'E01_SC09_UJ13-03_start_v2_lokalny.png'
META = OUT[:-4] + '.meta.json'

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

a = np.array(Image.open(IN).convert('RGB'))
f = a.astype(np.float32)
H, W = a.shape[:2]
g = cv2.GaussianBlur(f, (0, 0), 1.5)
lum = g.mean(2)
rg = g[..., 0] - g[..., 1]
xs = np.arange(W)[None, :].repeat(H, 0)
ys = np.arange(H)[:, None].repeat(W, 1)

def poly(pts):
    z = np.zeros((H, W), np.uint8)
    cv2.fillPoly(z, [np.array(pts, np.int32)], 1)
    return z > 0

# --- lewa przednia noga krzesla: pas wyznaczony z profilu koloru drewna (R > G), chroniony w calosci
wood = ((rg > 1.4) & (rg < 4.5))
seatb = poly([(928, 1004), (1036, 1004), (1036, 1076), (930, 1076)])  # zawezane nizej do krawedzi siedziska      # siedzisko (lewy koniec), chronione
posts = (poly([(1131, 895), (1180, 895), (1184, 1012), (1131, 1012)]) |    # slupki oparcia
         poly([(1198, 895), (1232, 895), (1232, 1012), (1198, 1012)]) |
         poly([(1292, 895), (1320, 895), (1306, 1012), (1280, 1012)]))
dleg = poly([(962, 870), (1006, 870), (1006, 936), (962, 936)])             # noga biurka (zostaje)
legc = poly([(930, 1070), (964, 1070), (962, 1200), (948, 1300), (946, 1392), (920, 1392), (922, 1300), (926, 1200)])

# --- gorna czesc (uda za oparciem): ciemne piksele nad krawedzia siedziska
top = poly([(845, 990), (852, 960), (900, 932), (1000, 922), (1140, 920), (1290, 925), (1295, 1040), (925, 1040)])
dark = lum < 35
seat_y = np.full(W, 1008)
for x in range(925, 1296):
    col = rg[985:1040, x]
    idx = np.where(col > 1.2)[0]
    if len(idx):
        seat_y[x] = 985 + idx[0]
seat_y = np.array([np.median(seat_y[max(0, i - 10):i + 11]) for i in range(W)]).astype(int)
# krawedz siedziska = prosta dopasowana do wykrytych punktow (odporna na wystajace resztki sylwetki)
xx_f = np.arange(940, 1125)
cf = np.polyfit(xx_f, seat_y[940:1125], 1)
for _ in range(3):
    r = seat_y[940:1125] - np.polyval(cf, xx_f)
    ok = np.abs(r) < max(3.0, 1.5 * r.std())
    cf = np.polyfit(xx_f[ok], seat_y[940:1125][ok], 1)
seat_y = np.where(np.arange(W) < 1131, np.polyval(cf, np.arange(W)).round().astype(int), seat_y)
print('seat_y fit', cf, seat_y[940], seat_y[1100], file=sys.stderr)
above_seat = ys < seat_y[xs]
seatb = seatb & (ys >= seat_y[xs])
post = cv2.dilate(((rg > 1.4) & (rg < 4.5) & (lum < 45)).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
prot = posts | dleg | seatb
dark_t = dark | ((lum < 44) & (rg < 1.7) & (ys > seat_y[xs] - 16))
m_top = top & dark_t & above_seat & ~prot & (ys > 915)
m_top = cv2.morphologyEx(m_top.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
m_top |= top & (ys >= seat_y[xs] - 14) & (ys < seat_y[xs]) & (xs < 1131) & (xs > 944)
m_top &= top & ~prot & (ys < seat_y[xs] + 2) & (ys > 915)

# --- nogi, but, cien: lewy pas i przestrzen miedzy nogami krzesla
A = poly([(838, 1000), (968, 1000), (968, 1392), (795, 1392), (795, 1300), (838, 1290)])
B = poly([(962, 1070), (1038, 1070), (1038, 1352), (962, 1352)])
skin = rg > 4.5
m_A = A & ~legc & ~seatb & (dark | skin | (lum < 40)) & (xs < 968) & (ys > 1000)
m_B = B & ~legc & (dark | skin) & ((rg < 1.0) | (ys > 1100)) 
M0 = (m_top | m_A | m_B).astype(np.uint8)
M0 = cv2.morphologyEx(M0, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
M0 = cv2.morphologyEx(M0, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
M0 = (M0 > 0) & ~legc & ~seatb & ~posts & ~dleg
# usun drobne wyspy
n, lab, st, _ = cv2.connectedComponentsWithStats(M0.astype(np.uint8), 8)
keep = np.zeros_like(M0)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] >= 150:
        keep |= lab == i
M0 = keep
# otoczka (poszerzenie 12 px, miekkie przejscie 10 px) na krawedzie sylwetki, bez wchodzenia na krzeslo
M = (cv2.dilate(M0.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))) > 0) & ~legc & ~seatb & ~posts & ~dleg

# --- tlo z pikseli sasiednich: lewa kolumna (x 745-790), skos linii podloga/sciana, prawa kolumna dla sciany
Lc = np.zeros((H, 3), np.float32); have = np.zeros(H, bool)
for y in range(H):
    c = np.where(M[y])[0]
    if len(c) and c.min() > 30:
        Lc[y] = f[y, c.min() - 18:c.min() - 6].mean(0); have[y] = True
    elif 860 <= y < 930:
        Lc[y] = f[y, 812:834].mean(0); have[y] = True
ry = np.where(have)[0]
for k in range(3):
    Lc[:, k] = np.interp(np.arange(H), ry, Lc[ry, k])
Rc = f[:, 1318:1349].mean(1)
def smooth1(v, s):
    return cv2.GaussianBlur(v.reshape(-1, 1, 3), (1, 0), sigmaX=0.1, sigmaY=s).reshape(-1, 3)
Lc = smooth1(Lc, 5); Rc = smooth1(Rc, 4)
slope = 0.15
shear = slope * np.maximum(xs - 840, 0) * np.clip((1260 - ys) / 80.0, 0, 1)
yy = np.clip((ys + shear).round().astype(int), 0, H - 1)
bgL = Lc[yy]
# gora (uda za oparciem): sciana ze stalego pasa nad sylwetka (y 900-918), profil poziomy z interpolacja przez noge biurka i slupki
valid = ~(dleg | posts)[909] & (lum[909] > 38)
P = np.zeros((W, 3), np.float32)
band = f[900:918].mean(0)
xv = np.where(valid[:W] & (np.arange(W) >= 1010) & (np.arange(W) < 1296))[0]
for k in range(3):
    P[:, k] = np.interp(np.arange(W), xv, band[xv, k])
P = cv2.GaussianBlur(P.reshape(1, W, 3), (0, 0), sigmaX=10, sigmaY=0.1).reshape(W, 3)
lL = Lc.mean(1)
ratio = np.clip(lL / max(lL[909], 1.0), 0.6, 1.2)[:, None]
wP = np.clip((xs - 930) / 100.0, 0, 1)[..., None]
bgT = Lc[ys] * (1 - wP) + (P[xs] * (1 + (ratio[ys] - 1) * (1 - wP))) * wP
fy = np.clip((1040 - ys) / 30.0, 0, 1)
bg = bgL * (1 - fy[..., None]) + bgT * fy[..., None]

# noga biurka za osoba: dokonczona do podlogi profilem z widocznego fragmentu nad krawedzia
prof = f[905:930, 962:1009].mean(0)                       # (47,3)
prof = cv2.GaussianBlur(prof.reshape(1, -1, 3), (0, 1), sigmaX=1.5).reshape(-1, 3) if False else prof
fl = np.clip((1128 - ys) / 14.0, 0, 1) * (ys >= 930) * (xs >= 962) * (xs < 1009)
ext = prof[np.clip(xs - 962, 0, 46)]
bg = bg * (1 - fl[..., None]) + ext * fl[..., None]
# przestrzen miedzy nogami krzesla: przy prawej krawedzi tlo dopasowane do sasiedniej podlogi (x 1042-1056)
R2 = smooth1(f[:, 1042:1057].mean(1), 5)
wB = 0.15 + 0.85 * np.clip((xs - 962) / 40.0, 0, 1) * np.clip((ys - 1100) / 15.0, 0, 1) * (xs >= 960) * (xs < 1060)
bg = bg * (1 - wB[..., None]) + R2[ys] * wB[..., None]
rng = np.random.default_rng(13)
nz = cv2.GaussianBlur(rng.normal(0, 1.0, bg.shape).astype(np.float32), (0, 0), 0.8)
nz = nz / nz.std() * 1.0
bg = bg + nz

# miekka krawedz tylko wewnatrz M
dist = cv2.distanceTransform(M.astype(np.uint8), cv2.DIST_L2, 3)
alpha = np.clip(dist / 10.0, 0, 1) * M
res = f * (1 - alpha[..., None]) + bg * alpha[..., None]
# zmiekczenie ostrego lewego konca siedziska (kadr jest nieostry): pas E dolaczony do maski
E = (poly([(922, 1002), (944, 1002), (944, 1072), (922, 1072)]) |
     ((ys >= seat_y[xs] - 4) & (ys <= seat_y[xs] + 5) & (xs >= 930) & (xs < 1131))) & ~legc & ~posts
M = M | E
blur = cv2.GaussianBlur(res, (0, 0), 2.5)
res = np.where(E[..., None], blur, res)
out = np.clip(res + 0.5, 0, 255).astype(np.uint8)
out[~M] = a[~M]          # twardo: poza maska nic sie nie zmienia

if len(sys.argv) > 2 and sys.argv[1] == '--debug':
    dbg = sys.argv[2]
    os.makedirs(dbg, exist_ok=True)
    ov = a.copy(); ov[M0] = (255, 0, 0); ov[M & ~M0] = (255, 160, 0)
    Image.fromarray(ov).crop((700, 850, 1400, 1440)).save(dbg + '/maska.png')
    Image.fromarray(out).save(dbg + '/out.png')
    sys.exit(0)

Image.fromarray(out).save(OUT, optimize=True)
chk = np.array(Image.open(OUT).convert('RGB'))
diff = np.any(chk != a, axis=2)
changed = int(diff.sum())
outside = int((diff & ~M).sum())
yy_, xx_ = np.where(M)
meta = {
    'zadanie': 'UJ13-03 v2: usuniecie ciemnych nog i buta za krzesłem (retusz lokalny, 0 USD, bez generacji)',
    'wejscie': IN, 'wejscie_sha256': sha(IN),
    'wyjscie': OUT, 'wyjscie_sha256': sha(OUT),
    'skrypt': D + 'retusz_UJ13-03.py',
    'bbox_maski_xyxy': [int(xx_.min()), int(yy_.min()), int(xx_.max()) + 1, int(yy_.max()) + 1],
    'piksele_maski': int(M.sum()),
    'piksele_zmienione_razem': changed,
    'piksele_zmienione_w_pasie_zmiekczenia_krawedzi_siedziska': int((diff & E).sum()),
    'piksele_zmienione_poza_maska': outside,
    'obraz_px': [W, H],
    'metoda': 'tlo z kolumn sasiednich (lewa i prawa czysta sciana/podloga), skos linii podloga/sciana 0,15, ziarno 1,0; krzeslo chronione maska koloru; krawedz miekka tylko wewnatrz maski',
}
json.dump(meta, open(META, 'w'), ensure_ascii=False, indent=2)
print(json.dumps(meta, ensure_ascii=False, indent=2))
