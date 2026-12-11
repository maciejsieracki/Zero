#!/usr/bin/env python3
"""Retusz lokalny UJ8-07 v2 (0 USD, bez API, ECHO-349 P1=A): biurko przy drzwiach to STALY mebel, wiec zamiast go usuwac (v1) robimy je
stalym przez cale ujecie. Oryginal UJ8-07 ma blad ciaglosci: od klatki 0 szary stolik na prawym brzegu, ok. kl. 66-84 (2,75-3,5 s) przenika
w szare biurko z szufladami i lampka, ktore wsuwa sie od krawedzi (stan koncowy stabilny od ok. kl. 96).
Metoda: kamera statyczna (drzwi i okno nieruchome), postacie nie wchodza w maske. Plyta = mediana klatek 104-116 (biurko w stanie koncowym,
stabilne), wklejona we wszystkie klatki w masce x>=725, y>=150 (krawedz miekka tylko wewnatrz maski: lewa i gorna); gain per klatka z pierscienia
na drzwiach (poza maska), ziarno z drzwi (sigma per klatka). Oryginalu i v1 nie nadpisuje.
Kontrola: 0 pikseli zmienionych poza maska liczone na klatkach RGB przed kodowaniem.
Uzycie: python3 -I media/E01_sc7/montaz/retusz_UJ8-07_v2.py"""
import hashlib, json, os, subprocess, sys, tempfile
import cv2, numpy as np
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True,
                      cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
W = os.path.join(ROOT, 'media/E01_sc7/wideo')
SRC, OUT = f'{W}/UJ8-07.mp4', f'{W}/UJ8-07_lokalny_v2.mp4'
MASKA = f'{W}/UJ8-07_lokalny_v2_maska.png'
for p in (OUT, MASKA):
    if os.path.exists(p):
        sys.exit(f'{p} istnieje - nie nadpisuje')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
X0, Y0, FEATHER = 725, 150, 18
PL = (104, 117)                                     # klatki plyty (biurko w stanie koncowym)
RING = (690, 722, 180, 430)                         # pierscien kalibracji (drzwi, poza maska)
HP = (700, 740, 200, 400)                           # obszar ziarna (drzwi)
cap = cv2.VideoCapture(SRC); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    fr.append(f)
N, H, Wd = len(fr), *fr[0].shape[:2]
plate = np.median(np.stack(fr[PL[0]:PL[1]]), 0).astype(np.float32)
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
res, zm_out, zm_in = [], 0, 0
for i, f in enumerate(fr):
    g = np.clip(f[ry0:ry1, rx0:rx1].reshape(-1, 3).astype(np.float32).mean(0) / ring0, 0.85, 1.15)
    s = np.sqrt(max(sigma(f) ** 2 - sig_plate ** 2, 0.0))
    nz = rng.normal(0, s, (H, Wd, 1)).astype(np.float32) + rng.normal(0, s * 0.3, (H, Wd, 3)).astype(np.float32)
    cand = np.clip(plate * g + nz, 0, 255)
    out = f.astype(np.float32) * (1 - alfa[..., None]) + cand * alfa[..., None]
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
json.dump({'id': 'UJ8-07', 'typ': 'retusz lokalny v2 (0 USD, bez generacji): biurko przy drzwiach stale przez cale ujecie (ECHO-349 P1=A)',
           'zrodlo': 'UJ8-07.mp4', 'zrodlo_sha256': sha(SRC), 'wynik': os.path.basename(OUT), 'wynik_sha256': sha(OUT),
           'maska': {'plik': os.path.basename(MASKA), 'plik_sha256': sha(MASKA), 'wsparcie': f'x>={X0}, y>={Y0}',
                     'liczba_pikseli_wsparcia': int(support.sum()), 'krawedz': f'miekka {FEATHER} px, tylko wewnatrz wsparcia'},
           'metoda': {'plyta': f'mediana klatek {PL[0]}-{PL[1]-1} (biurko z szufladami i lampka, stan koncowy)', 'gain_per_klatka': 'pierscien na drzwiach, 0,85-1,15',
                      'ziarno': 'gaussowskie, sigma per klatka z drzwi', 'sigma_plate': round(sig_plate, 3)},
           'klatek': N, 'zmienione_piksele_poza_maska': zm_out, 'koszt_USD': 0, 'audio': False,
           'skrypt': 'media/E01_sc7/montaz/retusz_UJ8-07_v2.py',
           'uwaga': 'niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)'},
          open(OUT[:-4] + '.meta.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('OK', OUT, N, 'kl.; poza maska', zm_out)
