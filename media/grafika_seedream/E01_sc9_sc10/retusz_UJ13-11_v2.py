#!/usr/bin/env python3
"""Retusz lokalny 0 USD UJ13-11 START: usuniecie odbicia ekranu na szybie.
Uzycie (z korzenia repo): python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_UJ13-11_v2.py
Metoda: odbicie = rownolegloboczny, gladki dodatek koloru r(x). Wartosc r na brzegu = skok koloru wewnatrz/na zewnatrz
(mediany po ~10 px po obu stronach krawedzi), wnetrze: wypelnienie harmoniczne. Odejmowane z miekka maska; detale tla zostaja."""
import sys, json, hashlib
import numpy as np, cv2
from PIL import Image
D = 'media/grafika_seedream/E01_sc9_sc10/'
IN = D + 'E01_SC09_UJ13-11_start_v2.png'
OUT = D + 'E01_SC09_UJ13-11_start_v2_lokalny_v2.png'
MASK = OUT[:-4] + '_maska.png'
META = OUT[:-4] + '.meta.json'
SIG = float(sys.argv[1]) if len(sys.argv) > 1 else 5.0
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
a = np.array(Image.open(IN).convert('RGB')).astype(np.float32)
H, W = a.shape[:2]
P = np.array([(1472, 924), (1722, 959), (1680, 1124), (1437, 1076)], np.float32)   # TL TR BR BL odbicia
def med(img, x, y, r=5):
    xi, yi = int(round(x)), int(round(y))
    return np.median(img[yi - r:yi + r + 1, xi - r:xi + r + 1].reshape(-1, 3), 0)
OFF = 10
cen = P.mean(0)
bpts, bval = [], []
for k in range(4):
    p0, p1 = P[k], P[(k + 1) % 4]
    for t in np.linspace(0.08, 0.92, 24):
        q = p0 + (p1 - p0) * t
        n = np.array([-(p1 - p0)[1], (p1 - p0)[0]]); n /= np.linalg.norm(n)
        if np.dot(cen - q, n) < 0: n = -n
        vin = med(a, *(q + n * OFF)); vout = med(a, *(q - n * OFF))
        bpts.append(q); bval.append(vin - vout)
bpts = np.array(bpts); bval = np.array(bval)
# odporne wygladzenie: mediana wartosci po calym obwodzie (r prawie stale) + lokalna zmiennosc
rmed = np.median(bval, 0)
print('r mediana (RGB):', rmed, 'rozrzut:', bval.std(0), file=sys.stderr)
LAM = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
# wartosc brzegowa: mieszanka mediany i lokalnej (silnie odporne: przyciecie do mediana +- 1.0*std)
sd = bval.std(0) + 1e-3
bv = np.clip(bval, rmed - sd, rmed + sd)
bv = LAM * bv + (1 - LAM) * rmed
# pole r: wypelnienie harmoniczne wnetrza z wartosci brzegowych (rozdzielczosc 1/2)
y0, y1, x0, x1 = 880, 1170, 1400, 1760
S = 2
h, w_ = (y1 - y0) // S, (x1 - x0) // S
poly = ((P - [x0, y0]) / S).astype(np.int32)
inside = np.zeros((h, w_), np.uint8); cv2.fillPoly(inside, [poly], 1); inside = inside > 0
bd = np.zeros((h, w_), bool); bd_val = np.zeros((h, w_, 3), np.float32)
edge = cv2.polylines(np.zeros((h, w_), np.uint8), [poly], True, 1, 3) > 0
# przypisz kazdemu pikselowi brzegu wartosc najblizszego punktu probki
ys_, xs_ = np.where(edge)
pp = (bpts - [x0, y0]) / S
d = ((xs_[:, None] - pp[None, :, 0]) ** 2 + (ys_[:, None] - pp[None, :, 1]) ** 2)
nn = d.argmin(1)
bd_val[ys_, xs_] = bv[nn]; bd[ys_, xs_] = True
field = np.where(bd[..., None], bd_val, rmed[None, None, :]).astype(np.float32)
free = inside & ~bd
for it in range(4000):
    n = cv2.blur(field, (3, 3))
    field[free] = n[free]
r = np.zeros((H, W, 3), np.float32)
rf = cv2.resize(field, (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC)
r[y0:y1, x0:x1] = rf
# miekki wskaznik: wielokat, rozszerzony o 2 px, rozmyty tak jak krawedz odbicia
ind = np.zeros((H, W), np.uint8); cv2.fillPoly(ind, [P.astype(np.int32)], 255)
ind = cv2.dilate(ind, np.ones((3, 3), np.uint8), iterations=1).astype(np.float32) / 255
SB = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
indb = cv2.GaussianBlur(ind, (0, 0), SB)
out = a - r * indb[..., None]
# przebieg 2: jasna listwa wzdluz gornej krawedzi (obwodka odbicia), szerokosc RD px do wnetrza
RD = 14
nrm = np.array([-(P[1] - P[0])[1], (P[1] - P[0])[0]]); nrm /= np.linalg.norm(nrm)
if np.dot(cen - P[0], nrm) < 0: nrm = -nrm
rim_poly = np.array([P[0], P[1], P[1] + nrm * RD, P[0] + nrm * RD], np.int32)
rimv = []
for t in np.linspace(0.08, 0.92, 24):
    q = P[0] + (P[1] - P[0]) * t
    rimv.append(med(out, *(q + nrm * (RD * 0.5))) - 0.5 * (med(out, *(q + nrm * (RD + 8))) + med(out, *(q - nrm * 8))))
rimv = np.clip(np.median(np.array(rimv), 0), 0, None)
print('listwa (RGB):', rimv, file=sys.stderr)
rim = np.zeros((H, W), np.uint8); cv2.fillPoly(rim, [rim_poly], 255)
rimb = cv2.GaussianBlur(rim.astype(np.float32) / 255, (0, 0), 3)
indb = np.maximum(indb, rimb)
out = np.clip(out - rimv[None, None, :] * rimb[..., None], 0, 255)
# maska zapisana: obszar, w ktorym wolno zmieniac (wskaznik > 0.002), rozszerzona dla pewnosci
mk = cv2.dilate((indb > 0.002).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2) > 0
res8 = np.where(mk[..., None], np.round(out).astype(np.uint8), a.astype(np.uint8))
Image.fromarray(res8).save(OUT)
mask8 = np.where(mk, np.maximum(np.round(indb * 255), 1), 0).astype(np.uint8)
Image.fromarray(mask8).save(MASK)
o = np.array(Image.open(OUT)); i0 = np.array(Image.open(IN))
ch = (o != i0).any(2)
ys, xs = np.where(mask8 > 0)
meta = dict(klatka='UJ13-11_start_v2_lokalny_v2', koszt_usd=0, generacja=False, narzedzia='opencv, numpy, PIL',
 skrypt=D + 'retusz_UJ13-11_v2.py', opis='odbicie ekranu usuniete: odjecie gladkiego dodatku koloru r(x) (skok na krawedziach + wypelnienie harmoniczne), detale tla zachowane, miekkie brzegi maski',
 parametry=dict(sigma_krawedzi=SB, lam=LAM, offset_probki_px=OFF, wielokat_odbicia=P.astype(int).tolist(), r_mediana_rgb=[round(float(v), 2) for v in rmed]),
 wejscie=D + 'E01_SC09_UJ13-11_start_v2.png', wejscie_sha256=sha(IN),
 wyjscie=OUT, wyjscie_sha256=sha(OUT), maska=MASK, maska_sha256=sha(MASK),
 bbox_x0y0x1y1=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1],
 piksele_maski=int((mask8 > 0).sum()), piksele_zmienione=int(ch.sum()), zmienione_poza_maska=int((ch & (mask8 == 0)).sum()),
 rozmiar=[W, H])
json.dump(meta, open(META, 'w'), indent=2)
print(json.dumps(meta, indent=1))
