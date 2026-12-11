#!/usr/bin/env python3
"""Retusz lokalny UJ8-07 (0 USD, bez API, ECHO-342): usuniecie szarego mebla (stolik -> biurko z szufladami) i lampki przy drzwiach.
Nowy plik wideo/UJ8-07_lokalny_v1.mp4 (+ .meta.json, _maska.png); oryginalu nie nadpisuje.
Metoda: kamera statyczna (drzwi nieruchome), mebel narasta od krawedzi kadru, postacie nie wchodza w maske. Tlo = mediana klatek 0-3
(mebel to tylko rog blatu i noga) z wypelnieniem rogu przez ekstrapolacje kolumny sciany/listwy/podlogi ze skosem perspektywy listwy;
gain per klatka z pierscienia na drzwiach (poza maska i poza halo lampki), ziarno z drzwi (sigma per klatka), miekka krawedz TYLKO wewnatrz maski.
Kontrola: 0 pikseli zmienionych poza maska liczone na klatkach RGB przed kodowaniem.
Uzycie: python3 -I media/E01_sc7/montaz/retusz_UJ8-07_v1.py"""
import hashlib, json, os, subprocess, sys, tempfile
import cv2, numpy as np
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
SRC, OUT = f'{W}/UJ8-07.mp4', f'{W}/UJ8-07_lokalny_v1.mp4'
MASKA = f'{W}/UJ8-07_lokalny_v1_maska.png'
for p in (OUT, MASKA):
    if os.path.exists(p):
        sys.exit(f'{p} istnieje - nie nadpisuje')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
X0, Y0, FEATHER = 725, 150, 18                      # maska: x>=725, y>=150 (mebel + lampka + halo na scianie), krawedz miekka wewnatrz
BOX = (806, 286, 854, 462)                          # skazone tlo na klatkach 0-3 (rog blatu + noga)
SRC_COLS = (806, 813)                               # czysta sciana tuz za framuga
RING = (690, 722, 180, 430)                         # pierscien kalibracji (drzwi, poza maska)
HP = (700, 740, 200, 400)                           # obszar ziarna (drzwi)
SKOS = 0.24                                         # nachylenie listwy w perspektywie (px/px)
cap = cv2.VideoCapture(SRC); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(f)
N, H, Wd = len(fr), *fr[0].shape[:2]
plate = np.median(np.stack(fr[:4]), 0).astype(np.float32)
x0, y0, x1, y1 = BOX
col = plate[y0 - 60:y1 + 60, SRC_COLS[0]:SRC_COLS[1], :].mean(1)            # (h, 3) profil pionowy sciany/listwy/podlogi
yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
src_y = yy - SKOS * (xx - 809.0) - (y0 - 60)
fill = np.stack([cv2.remap(col[:, c].reshape(-1, 1).repeat(2, 1), np.zeros_like(xx), src_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for c in range(3)], -1)
# miekkie zszycie wypelnienia z plate na lewej/gornej/dolnej krawedzi BOX
a = np.ones((y1 - y0, x1 - x0), np.float32)
ramp = np.minimum(np.minimum((xx - x0) / 16.0, (yy - y0) / 16.0), np.minimum((y1 - 1 - yy) / 16.0, 1.0)).clip(0, 1)
plate[y0:y1, x0:x1] = plate[y0:y1, x0:x1] * (1 - ramp[..., None]) + fill * ramp[..., None]
# alfa maski (miekka tylko od strony lewej i gornej, wewnatrz wsparcia)
yg, xg = np.mgrid[0:H, 0:Wd].astype(np.float32)
t = np.minimum((xg - X0 + 1) / FEATHER, (yg - Y0 + 1) / FEATHER).clip(0, 1)
alfa = (t * t * (3 - 2 * t)).astype(np.float32)
alfa[:, :X0] = 0; alfa[:Y0, :] = 0
support = alfa > 0
rx0, rx1, ry0, ry1 = RING
ring0 = plate[ry0:ry1, rx0:rx1].reshape(-1, 3).mean(0)
hx0, hx1, hy0, hy1 = HP
def sigma(img):
    g = img.astype(np.float32)[hy0:hy1, hx0:hx1]
    return float((g - cv2.GaussianBlur(g, (0, 0), 1.5)).std())
sig_plate = sigma(plate)
rng = np.random.default_rng(7)
res, zm_out, zm_in, gains = [], 0, 0, []
for i, f in enumerate(fr):
    g = f[ry0:ry1, rx0:rx1].reshape(-1, 3).astype(np.float32).mean(0) / ring0
    g = np.clip(g, 0.85, 1.15); gains.append(g.tolist())
    s = np.sqrt(max(sigma(f) ** 2 - sig_plate ** 2, 0.0))
    nz = rng.normal(0, s, (H, Wd, 1)).astype(np.float32) * np.array([1.0, 1.0, 1.0]) + rng.normal(0, s * 0.3, (H, Wd, 3)).astype(np.float32)
    cand = np.clip(plate * g + nz, 0, 255)
    out = (f.astype(np.float32) * (1 - alfa[..., None]) + cand * alfa[..., None])
    out = np.where(support[..., None], np.rint(out).astype(np.uint8), f)
    zm_out += int((np.any(out != f, -1) & ~support).sum())
    zm_in += int(np.any(out != f, -1).sum())
    res.append(out)
assert zm_out == 0, zm_out
with tempfile.TemporaryDirectory() as td:
    for i, o in enumerate(res):
        cv2.imwrite(f'{td}/{i:04d}.png', o)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', f'{td}/%04d.png', '-vf', 'format=yuv420p', '-r', '24', '-an',
                        '-c:v', 'libx264', '-crf', '14', '-preset', 'slow', '-movflags', '+faststart', OUT], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
cv2.imwrite(MASKA, (alfa * 255).astype(np.uint8))
json.dump({'id': 'UJ8-07', 'typ': 'retusz lokalny (0 USD, bez generacji): usuniecie szarego mebla i lampki przy drzwiach (ECHO-342)',
           'zrodlo': 'UJ8-07.mp4', 'zrodlo_sha256': sha(SRC), 'wynik': os.path.basename(OUT), 'wynik_sha256': sha(OUT),
           'maska': {'plik': os.path.basename(MASKA), 'plik_sha256': sha(MASKA), 'wsparcie': f'x>={X0}, y>={Y0} (do krawedzi kadru 854x480)',
                     'liczba_pikseli_wsparcia': int(support.sum()), 'krawedz': f'miekka {FEATHER} px, tylko wewnatrz wsparcia (lewa i gorna)'},
           'metoda': {'tlo': 'mediana klatek 0-3 + wypelnienie rogu (kolumny 806-813, skos listwy 0,24)', 'wypelniony_rog_bbox': list(BOX),
                      'gain_per_klatka': 'pierscien na drzwiach x690-722,y180-430, zakres 0,85-1,15', 'ziarno': 'gaussowskie, sigma per klatka z drzwi',
                      'sigma_plate': round(sig_plate, 3)},
           'klatek': N, 'zmienione_piksele_poza_maska': zm_out, 'zmienione_piksele_w_masce_suma_po_klatkach': zm_in,
           'kontrola': '0 pikseli zmienionych poza maska liczone na klatkach RGB przed kodowaniem (kodowanie crf 14 zmienia caly obraz minimalnie)',
           'koszt_USD': 0, 'audio': False, 'skrypt': 'media/E01_sc7/montaz/retusz_UJ8-07_v1.py',
           'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'},
          open(OUT[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('OK', OUT, N, 'kl.; poza maska', zm_out)
