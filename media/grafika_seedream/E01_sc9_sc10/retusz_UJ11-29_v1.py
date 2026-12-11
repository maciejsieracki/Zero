#!/usr/bin/env python3
"""Retusz lokalny 0 USD (ECHO-309/316) klatki UJ11-29: usuniecie szaro-bezowej walizki z blatu (walizki Very nie ma na blacie w BV3).
Bez generatora, bez nadpisywania oryginalu. Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_UJ11-29_v1.py
Metoda (gladka maska, bez bramki kolorow):
 - maska = sylwetka walizki (wielokat, +5 px) + cien walizki na scianie/blacie (wielokat), minus pudlo A (wielokat, twarda krawedz), miekki brzeg 2,5 px;
 - sciana: pionowy pas czystej sciany nad walizka (y 590-658, lustrzane kafelkowanie w pionie) - zachowuje linie naroza x=1103;
 - blat: srednia pasa czystego blatu na prawo od cienia (x 1236-1272) wzdluz skosu 0,0627 (kierunek krawedzi blatu) + ziarno z lustrzanego kafla;
 - krawedz sciana/blat: prosta wg pomiaru (prawa: 801,2+0,0627*(x-1103); lewa od naroza: nachylenie 0,186), miekkosc 1,2 px.
Postac (Aga) i reszta klatki poza maska bez zmian: wynik = oryginal tam, gdzie alfa maski = 0."""
import json, hashlib, os, sys
import numpy as np, cv2
from PIL import Image

D = 'media/grafika_seedream/E01_sc9_sc10/'
IN = D + 'E01_SC10_UJ11-29_start_flash_v1.png'
OUT = D + 'E01_SC10_UJ11-29_start_flash_v1_lokalny_v1.png'
MASK = OUT[:-4] + '_maska.png'
META = OUT[:-4] + '.meta.json'
BV3 = D + 'E01_SC10_BV3_gabinet_Very_drzwi_r2_lokalny_v7.png'

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

src = np.array(Image.open(IN).convert('RGB'))
f = src.astype(np.float32)
H, W = src.shape[:2]

def poly(pts):
    z = np.zeros((H, W), np.uint8)
    cv2.fillPoly(z, [np.array(pts, np.int32)], 255)
    return z

# --- sylwetka walizki (z siatki powiekszenia), dylatacja 5 px
SUIT = [(962, 716), (962, 696), (968, 686), (985, 681), (1020, 680), (1027, 672), (1030, 664), (1068, 662), (1077, 667), (1078, 676),
        (1100, 678), (1108, 676), (1145, 676), (1160, 680), (1172, 686), (1178, 696), (1181, 720), (1182, 800), (1180, 848),
        (1182, 862), (1172, 874), (1140, 876), (1105, 878), (1075, 874), (1062, 870), (962, 870)]
suit = cv2.dilate(poly(SUIT), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
# --- cien walizki na scianie (prawa sciana) i na blacie
SHAD = [(1170, 712), (1200, 712), (1232, 760), (1240, 800), (1244, 812), (1244, 878), (1170, 891)]
shad = poly(SHAD)
# --- pudlo A (chronione, twarda krawedz); wspolrzedne wg powiekszenia
BOX = [(900, 716), (1038, 724), (1038, 763), (1059, 745), (1077, 798), (1047, 819), (1063, 819), (1063, 930), (900, 930)]
box = poly(BOX)
m_bin = ((suit | shad) > 0) & (box == 0)
alpha = cv2.GaussianBlur(m_bin.astype(np.float32), (0, 0), 2.5)
alpha = np.clip(alpha * 1.6, 0, 1)
alpha[box > 0] = 0

ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)

# --- krawedz sciana/blat
CX = 1103.0
edge = np.where(xs >= CX, 801.2 + 0.0627 * (xs - CX), 801.2 + 0.186 * (CX - xs))
blat_w = np.clip((ys - edge) / 1.2 + 0.5, 0, 1)   # 0 = sciana, 1 = blat

# --- wypelnienie sciany: pionowy pas y 570-658 (lustrzane kafelkowanie)
Y0, Y1 = 590, 658
n = Y1 - Y0
d = ys - Y1                                  # odleglosc w dol od dolu pasa
per = 2 * n
r = np.mod(d - 1, per)                       # 0..per-1
ysrc = np.where(r < n, Y1 - 1 - r, Y0 + (r - n))
ysrc = np.where(ys <= Y1, ys, ysrc).astype(np.float32)
wall = cv2.remap(f, xs, ysrc, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

# --- wypelnienie blatu: niska czestotliwosc = srednia po pasie czystego blatu x 1236-1272 wzdluz skosu krawedzi (S), z obcieciem przed
#     przednia krawedzia blatu; ziarno = wysokie czestotliwosci jednego lustrzanego kafla pasa
XB, XW = 1236, 54
S = 0.0627
def yfront(x):
    return 924.5 - 0.23 * (x - 1090)
def samp(xsrc):
    ysr = np.minimum(ys + S * (xsrc - xs), yfront(xsrc) - 12).astype(np.float32)
    return cv2.remap(f, xsrc.astype(np.float32), ysr, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
low = np.zeros_like(f); cnt = 0
for xc in range(XB, XB + 38, 2):
    low += samp(np.full_like(xs, xc)); cnt += 1
low /= cnt
dx = XB - xs
rr = np.mod(dx - 1, 2 * XW)
xsrc = np.where(rr < XW, XB + rr, XB + 2 * XW - 1 - rr)
xsrc = np.where(xs >= XB, xs, xsrc)
tile = samp(xsrc)
hf = tile - cv2.GaussianBlur(tile, (0, 0), 5)
rng = np.random.default_rng(7)
sd = float(hf[830:870, 1236:1290].std())
nz = cv2.GaussianBlur(rng.normal(0, 1, size=low.shape[:2]).astype(np.float32), (0, 0), 0.8)
blat = low + (0.5 * sd * nz)[..., None] * np.array([1.0, 0.9, 0.8], np.float32)
# zlaczenie tonu z oryginalem tuz pod maska: przesuniecie Delta(x) liczone z pasa 3-9 px pod dolem maski, rampa od krawedzi blatu do dolu maski
yb = np.minimum(896, yfront(np.arange(W)) - 12).astype(int)
delta = np.zeros((W, 3), np.float32)
for x in range(1050, 1250):
    y0 = yb[x] + 3; y1 = yb[x] + 9
    delta[x] = f[y0:y1, x].mean(0) - blat[y0:y1, x].mean(0)
for c_ in range(3):
    delta[:, c_] = cv2.GaussianBlur(delta[:, c_].reshape(1, -1), (0, 0), 6).ravel()
ybot = yb[None, :].astype(np.float32).repeat(H, 0)
wy = np.clip((ys - (edge + 30)) / np.maximum(ybot - (edge + 30), 1), 0, 1)
wy = wy * wy * (3 - 2 * wy)
blat = blat + wy[..., None] * delta[None, :, :]
fill = wall * (1 - blat_w[..., None]) + blat * blat_w[..., None]
res = f * (1 - alpha[..., None]) + fill * alpha[..., None]
res = np.clip(res + 0.5, 0, 255).astype(np.uint8)
res[alpha <= 0.004] = src[alpha <= 0.004]

# --- zapis (nie nadpisuj niczego cudzego; wlasne pliki _lokalny_v1 mozna odtworzyc)
Image.fromarray(res).save(OUT)
mask_u8 = np.where(alpha > 0.004, 255, 0).astype(np.uint8)
Image.fromarray(mask_u8).save(MASK)

# --- meta
def lab(a):
    return cv2.cvtColor(a.astype(np.float32) / 255, cv2.COLOR_RGB2Lab)
LR, LS = lab(res), lab(src)
chg = np.abs(res.astype(np.int16) - src.astype(np.int16)).sum(2) > 0
mk = mask_u8 > 0
yy, xx = np.where(mk)
def rm(L, r):
    x0, y0, x1, y1 = r
    return L[y0:y1, x0:x1].reshape(-1, 3).mean(0)
# dE76: wypelnienie vs czyste sasiedztwo (tego samego typu: sciana prawa, sciana lewa nad walizka, blat)
zones = {
    'sciana_prawa_wypelnienie_vs_czysta_x1250-1300_y740-790': ((1120, 740, 1170, 790), (1250, 740, 1300, 790)),
    'sciana_lewa_wypelnienie_vs_czysta_y600-650': ((1066, 740, 1098, 790), (1066, 600, 1098, 650)),
    'blat_wypelnienie_vs_czysty_x1250-1300_y830-870': ((1110, 825, 1170, 865), (1250, 830, 1300, 870)),
}
de = {k: round(float(np.linalg.norm(rm(LR, a) - rm(LR, b))), 2) for k, (a, b) in zones.items()}
# dE76 do bazy BV3 (zaakceptowana, inny kadr: tylko kolor typowej sciany prawej i blatu)
bv = np.array(Image.open(BV3).convert('RGB')); LB = lab(bv)
de_bv = {'sciana_prawa_klatka_wynik_vs_BV3 (x1120-1170,y740-790 vs x1400-1500,y200-300)': round(float(np.linalg.norm(rm(LR, (1120, 740, 1170, 790)) - rm(LB, (1400, 200, 1500, 300)))), 2)}
meta = {
    'zadanie': 'UJ11-29: usuniecie szaro-bezowej walizki z blatu (retusz lokalny, 0 USD, bez generacji); wypelnienie sciana i krawedzia blatu',
    'status': 'KANDYDAT: czeka na niezalezna ocene Evaluatora, potem FC; nie przyjety',
    'koszt_usd': 0, 'generacja': False, 'narzedzia': 'opencv, numpy, PIL',
    'skrypt': D + 'retusz_UJ11-29_v1.py',
    'wejscie': IN, 'wejscie_sha256': sha(IN),
    'baza_odniesienia': BV3, 'baza_odniesienia_sha256': sha(BV3),
    'wyjscie': OUT, 'wyjscie_sha256': sha(OUT),
    'maska': MASK, 'maska_sha256': sha(MASK),
    'maska_kodowanie': '255 = wnetrze maski (alfa > 0,004; brzeg miekki 2,5 px tylko wewnatrz); 0 = bez zmian',
    'bbox_maski_x0y0x1y1': [int(xx.min()), int(yy.min()), int(xx.max()) + 1, int(yy.max()) + 1],
    'piksele_maski': int(mk.sum()), 'piksele_poza_maska_0': int((~mk).sum()),
    'piksele_zmienione_razem': int(chg.sum()), 'zmienione_poza_maska': int((chg & ~mk).sum()),
    'dE76_wypelnienie_vs_sasiedztwo': de, 'dE76_vs_BV3': de_bv,
    'rundy_retuszu': int(os.environ.get('RUNDA', '2')),
    'metoda': 'sciana: pionowy pas czystej sciany y570-658 lustrzanie; blat: srednia pasa czystego blatu x1236-1272 wzdluz skosu 0,0627 + ziarno lustrzanego kafla; krawedz sciana/blat prosta; pudlo A wylaczone twardym wielokatem; Aga nietknieta',
    'obraz_px': [W, H],
}
json.dump(meta, open(META, 'w'), indent=2, ensure_ascii=False)
print(json.dumps({k: meta[k] for k in ('bbox_maski_x0y0x1y1', 'piksele_maski', 'zmienione_poza_maska', 'dE76_wypelnienie_vs_sasiedztwo', 'dE76_vs_BV3')}, ensure_ascii=False, indent=1))
