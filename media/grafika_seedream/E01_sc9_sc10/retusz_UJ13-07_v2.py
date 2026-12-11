#!/usr/bin/env python3
"""Retusz lokalny 0 USD UJ13-07 START (v2): kciuk przeniesiony nad dolny przycisk. Best-effort, do oceny Evaluatora.
Uzycie (z korzenia repo): python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_UJ13-07_v2.py
Wejscie: _lokalny (abazur juz poprawiony). Maska = suma maski abazura i maski kciuka, liczona wzgledem oryginalu v1.
Metoda: (1) stary kciuk (powyzej luku dloni) usuniety przez inpainting tla, (2) nowy kciuk dorysowany w 4x supersamplingu
(zwezajaca sie kapsula, gradient skory, obrys, paznokiec, miekki cien na ekranie)."""
import json, hashlib, sys
import numpy as np, cv2
from PIL import Image
D = 'media/grafika_seedream/E01_sc9_sc10/'
SRC = D + 'E01_SC09_UJ13-07_start_flash_v1.png'
IN = D + 'E01_SC09_UJ13-07_start_flash_v1_lokalny.png'
LAMPMASK = D + 'E01_SC09_UJ13-07_start_flash_v1_lokalny_maska.png'
OUT = D + 'E01_SC09_UJ13-07_start_flash_v1_lokalny_v2.png'
MASK = OUT[:-4] + '_maska.png'
META = OUT[:-4] + '.meta.json'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
a = np.array(Image.open(IN).convert('RGB')).astype(np.float32)
H, W = a.shape[:2]
OX, OY = 600, 380
def C(pts): return np.array([(x + OX, y + OY) for x, y in pts], np.float32)
# --- (1) usuniecie starego kciuka
above = C([(40, 30), (500, 30), (500, 336), (405, 335), (315, 405), (250, 425), (180, 435), (120, 440), (80, 452), (40, 470)])
Ab = np.zeros((H, W), np.uint8); cv2.fillPoly(Ab, [above.astype(np.int32)], 255)
skin = ((a[..., 0] > 95) & (a[..., 0] - a[..., 2] > 18)).astype(np.uint8) * 255
skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
reg = np.zeros((H, W), np.uint8); reg[380:880, 600:1100] = 255
th = cv2.bitwise_and(cv2.bitwise_and(skin, Ab), reg)
# zostaw tylko najwieksza skladowa (stary kciuk)
n_, lab, st, _ = cv2.connectedComponentsWithStats(th)
big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); th = (lab == big).astype(np.uint8) * 255
R = cv2.dilate(th, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)))
R = cv2.bitwise_and(R, Ab)
yy_, xx_ = np.mgrid[0:H, 0:W]
bl = np.where(yy_ < 500, 1046 + (500 - yy_) * 0.12, 1046 - (yy_ - 500) * 0.15)
R[xx_ >= bl - 1] = 0
loose = (((a[..., 0] - a[..., 2]) > 6) & (a[..., 0] > 38)).astype(np.uint8) * 255
loose = cv2.bitwise_and(cv2.bitwise_and(loose, Ab), reg)
loose[xx_ >= bl + 10] = 0
R = cv2.bitwise_or(R, cv2.dilate(loose, np.ones((5, 5), np.uint8)))
R = cv2.bitwise_and(R, Ab)
R = cv2.GaussianBlur(R, (0, 0), 1.2)
Rb = (R > 8).astype(np.uint8) * 255
y0, y1, x0, x1 = 380, 900, 600, 1100
sub = np.clip(a[y0:y1, x0:x1], 0, 255).astype(np.uint8)
wall = np.median(a[430:470, 700:800].reshape(-1, 3), 0)
sk = (((a[..., 0] - a[..., 2]) > 6) & (a[..., 0] > 38))[y0:y1, x0:x1] & (Rb[y0:y1, x0:x1] == 0)
sk = cv2.dilate(sk.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
sk &= (cv2.dilate(Rb[y0:y1, x0:x1], np.ones((25, 25), np.uint8)) > 0) & (xx_[y0:y1, x0:x1] < bl[y0:y1, x0:x1] + 10)
sub = sub.copy(); sub[sk] = np.round(wall).astype(np.uint8)    # brzeg skory nie rzutuje cieplej poswiaty na tlo
inp = cv2.inpaint(sub, Rb[y0:y1, x0:x1], 12, cv2.INPAINT_TELEA).astype(np.float32)
free = Rb[y0:y1, x0:x1] > 0
for _ in range(1500):                      # relaksacja harmoniczna: gladkie tlo bez smug
    nb = cv2.blur(inp, (3, 3)); inp[free] = nb[free]
rng = np.random.default_rng(7)
inp += rng.normal(0, 1.2, inp.shape[:2])[..., None]
al = (R[y0:y1, x0:x1].astype(np.float32) / 255)[..., None]
out = a.copy()
out[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - al) + inp * al
cutl = C([(405, 335), (360, 372), (315, 405), (250, 425), (180, 435), (120, 440), (80, 452)])
ov = np.zeros((H, W), np.uint8); cv2.polylines(ov, [np.round(cutl).astype(np.int32)], False, 255, 3, cv2.LINE_AA)
ovf = (cv2.GaussianBlur(ov, (0, 0), 0.7).astype(np.float32) / 255)[..., None]
out = out * (1 - 0.85 * ovf) + np.array([44, 28, 28], np.float32) * 0.85 * ovf
# --- (2) nowy kciuk (supersampling 4x w oknie)
S = 4
wx0, wy0, wx1, wy1 = 760, 900, 1300, 1200
w, h = (wx1 - wx0) * S, (wy1 - wy0) * S
def T(p): return ((np.array(p, np.float32) - [wx0, wy0]) * S)
cl = np.array([(790, 1150), (990, 1095), (1120, 1032), (1212, 980)], np.float32)
# krzywa Beziera 3 stopnia
t = np.linspace(0, 1, 200)[:, None]
bz = ((1 - t) ** 3) * cl[0] + 3 * ((1 - t) ** 2) * t * cl[1] + 3 * (1 - t) * t ** 2 * cl[2] + t ** 3 * cl[3]
tg = np.gradient(bz, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True)
nm = np.stack([-tg[:, 1], tg[:, 0]], 1)          # normalna (w dol obrazu gdy styczna idzie w prawo-gore: znak sprawdzony nizej)
if nm[100, 1] < 0: nm = -nm                       # nm wskazuje "w dol"
hw = np.linspace(72, 56, 200)[:, None]            # polszerokosc: podstawa -> koniec
up = bz - nm * hw; dn = bz + nm * hw
# zaokraglony koniec
ang = np.arctan2(-tg[-1, 1], tg[-1, 0]); cap = []
for th in np.linspace(0, np.pi, 24):
    v = np.array([np.cos(th), np.sin(th)])
    d = tg[-1] * v[1] + (-nm[-1]) * v[0]
    cap.append(bz[-1] + d * hw[-1, 0])
poly = np.vstack([up, np.array(cap), dn[::-1]])
shape = np.zeros((h, w), np.uint8); cv2.fillPoly(shape, [np.round(np.array([T(p) for p in poly])).astype(np.int32)], 255)
shape_f = cv2.resize(shape, (wx1 - wx0, wy1 - wy0), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
# kolor: gradient od gory (jasniej, swiatlo lampki z gory/prawej) do dolu (ciemniej), ciemniejsza podstawa przy dloni
yy, xx = np.mgrid[wy0:wy1, wx0:wx1].astype(np.float32)
# odleglosc znakowana od osi (do cieniowania) przez najblizszy punkt osi
pts = np.stack([xx.ravel(), yy.ravel()], 1)
idx = ((pts[:, None, :] - bz[None, ::4, :]) ** 2).sum(2).argmin(1) * 4
side = ((pts - bz[idx]) * nm[idx]).sum(1).reshape(yy.shape)     # >0: dol (ciemniejsza strona), <0: gora
sh = np.clip(0.5 + side / (2 * 72), 0, 1)
gx = np.clip((xx - 880) / 170, 0, 1)[..., None]
lit = np.array([126, 96, 95], np.float32) * (1 - gx) + np.array([170, 120, 106], np.float32) * gx
dark = np.array([118, 90, 90], np.float32) * (1 - gx) + np.array([134, 97, 93], np.float32) * gx
col = lit * (1 - sh[..., None]) + dark * sh[..., None]
# paznokiec
tip = bz[-1]; tdir = tg[-1]; nrm = nm[-1]
nail_c = tip - tdir * 6
nail = np.zeros((h, w), np.uint8)
ell = (T(nail_c), (int(52 * S * 2 * 0.5 * 1.0), int(34 * S * 2 * 0.5 * 1.7)), 0)
ang_deg = float(np.degrees(np.arctan2(tdir[1], tdir[0])))
cv2.ellipse(nail, (tuple(T(nail_c - tdir * 4)), (int(78 * S), int(64 * S)), ang_deg), 255, -1, cv2.LINE_AA)
nail_f = cv2.resize(nail, (wx1 - wx0, wy1 - wy0), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 * shape_f
nail_col = np.array([205, 158, 145], np.float32)
col = col * (1 - 0.8 * nail_f[..., None]) + nail_col * 0.8 * nail_f[..., None]
# obrys: ciemna linia wzdluz brzegu ksztaltu, zanikajaca ku podstawie (x < 930)
edge = cv2.morphologyEx(shape_f, cv2.MORPH_GRADIENT, np.ones((5, 5), np.uint8))
edge = cv2.GaussianBlur(edge, (0, 0), 0.8)
fade = np.clip((xx - 930) / 50, 0, 1)
line = np.clip(edge * 1.6, 0, 1) * fade
ncont = cv2.morphologyEx(nail_f, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)); ncont = np.clip(cv2.GaussianBlur(ncont, (0, 0), 0.7) * 1.3, 0, 1) * 0.55
ink = np.array([44, 28, 28], np.float32)
# cien na ekranie pod kciukiem (miekki, tylko na ciemnym ekranie)
sd = np.roll(np.roll(shape_f, 14, 0), -6, 1); sd = cv2.GaussianBlur(sd, (0, 0), 9)
base = out[wy0:wy1, wx0:wx1]
scr = (base.mean(2) < 70).astype(np.float32)[..., None]
base = base * (1 - 0.42 * sd[..., None] * (1 - shape_f)[..., None] * scr)
comp = base * (1 - shape_f[..., None]) + col * shape_f[..., None]
comp = comp * (1 - line[..., None] * 0.9) + ink * line[..., None] * 0.9
comp = comp * (1 - ncont[..., None]) + ink * ncont[..., None]
# podstawa kciuka zlewa sie ze skora dloni: na lewym koncu miekkie przejscie koloru (alfa)
lead = np.clip((xx - 800) / 60, 0, 1)
shape_a = shape_f * lead
final = base * (1 - shape_a[..., None]) + comp * shape_a[..., None]
final = final * 1.0
out[wy0:wy1, wx0:wx1] = np.where((shape_a > 0.001)[..., None] | (sd > 0.001)[..., None], final, base)
# --- zapis, maska
res = np.clip(np.round(out), 0, 255).astype(np.uint8)
orig = np.array(Image.open(SRC).convert('RGB'))
lamp = np.array(Image.open(LAMPMASK)) > 0
ch_new = (res != np.array(Image.open(IN).convert('RGB'))).any(2)
thumb_mk = cv2.dilate(ch_new.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2) > 0
mk = thumb_mk | lamp
res = np.where(mk[..., None], res, orig)
Image.fromarray(res).save(OUT)
soft = np.maximum(np.maximum(R.astype(np.float32) / 255, shape_f.max() * 0), 0)
mask8 = np.where(mk, 255, 0).astype(np.uint8)
Image.fromarray(mask8).save(MASK)
o = np.array(Image.open(OUT)); ch = (o != orig).any(2)
ys, xs = np.where(mask8 > 0)
meta = dict(klatka='UJ13-07_start_flash_v1_lokalny_v2', koszt_usd=0, generacja=False, narzedzia='opencv, numpy, PIL',
 skrypt=D + 'retusz_UJ13-07_v2.py', opis='kciuk usuniety z lewej krawedzi (inpainting tla) i dorysowany nad dolnym przyciskiem; abazur jak w _lokalny; best-effort, do oceny Evaluatora',
 wejscie=SRC, wejscie_sha256=sha(SRC), wejscie_posrednie=IN, wejscie_posrednie_sha256=sha(IN),
 wyjscie=OUT, wyjscie_sha256=sha(OUT), maska=MASK, maska_sha256=sha(MASK),
 bbox_x0y0x1y1=[int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1],
 piksele_maski=int((mask8 > 0).sum()), piksele_zmienione=int(ch.sum()), zmienione_poza_maska=int((ch & (mask8 == 0)).sum()),
 rozmiar=[W, H])
json.dump(meta, open(META, 'w'), indent=2)
print(json.dumps({k: meta[k] for k in ('bbox_x0y0x1y1', 'piksele_zmienione', 'zmienione_poza_maska')}))
