#!/usr/bin/env python3
"""Retusz lokalny LAB_W3_gen_r3 v2 (0 USD, bez sieci; wejscie = LAB_W3_gen_r3_lokalny_v1.png, v1 nietkniete). Wg EVAL_MONTAZ_SC7_V11 pkt 2 (W3: dociagnac sciane do pilastra, ciagla listwa, usunac plame):
(1) pas styku sciana/pilaster (x 2226-2250, y 868-1190): twarda ciemna krawedz ze szczelina zastapiona gladkim przejsciem po wierszach (kolor sciany -> kolor jasnego pasa pilastra) i jedna cienka krawedzia pilastra;
(2) plama cienia na podlodze przy podstawie pilastra (x 2236-2280, y 1184-1240): podloga z lewej (przesuniecie 70 px) + Poisson;
(3) listwa: segment listwy sciany doprowadzony do pilastra bez luki (wydluzenie do x 2246 po wierszach listwy), uskok do listwy pilastra zamkniety pionowym brzegiem w kolorze listwy.
Wyjscie: LAB_W3_gen_r3_lokalny_v2.png + meta. Uzycie: python3 -I media/E01_sc7/pokoje/klatki_scian_LAB_W3_r3_lokalny_v2.py"""
import os, sys, json, hashlib, cv2, numpy as np
TU = os.path.join(os.path.dirname(os.path.abspath(__file__)), '')
SRC = TU + 'LAB_W3_gen_r3_lokalny_v1.png'; OUT = TU + 'LAB_W3_gen_r3_lokalny_v2.png'
if os.path.exists(OUT): sys.exit(OUT + ' istnieje - nie nadpisuje')
a = cv2.imread(SRC); H, W = a.shape[:2]
r = a.astype(np.float32).copy()
# (1) styk sciana/pilaster
x0, x1 = 2226, 2250
for y in range(846, 1190):
    L_ = r[y, x0 - 4:x0].mean(0); R_ = r[y, x1:x1 + 4].mean(0)
    t = np.linspace(0, 1, x1 - x0)[:, None]; t = t * t * (3 - 2 * t)
    al = float(np.clip((y - 850) / 40.0, 0, 1))
    r[y, x0:x1] = r[y, x0:x1] * (1 - al) + (L_ * (1 - t) + R_ * t) * al
for y in range(846, 1190):
    r[y, 2244:2247] *= 1 - 0.12 * float(np.clip((y - 850) / 40.0, 0, 1))                      # jedna cienka krawedz pilastra
# (2) plama na podlodze
b = np.clip(r, 0, 255).astype(np.uint8)
DX = 70
src = b.copy(); src[1180:1244, 2232:2284] = b[1180:1244, 2232 - DX:2284 - DX]
m = np.zeros((H, W), np.uint8); m[1190:1240, 2240:2278] = 255
b = cv2.seamlessClone(src, b, m, (2259, 1215), cv2.NORMAL_CLONE)
# (3) listwa: wiersze listwy sciany (ok. y 1156-1190) przedluzone do x 2246
ys0, ys1 = 1156, 1190
strip = b[ys0:ys1, 2205:2225].astype(np.float32).mean(1)            # profil pionowy listwy
for x in range(2225, 2247):
    b[ys0:ys1, x] = np.clip(strip, 0, 255).astype(np.uint8)
# uskok: pionowy brzeg listwy miedzy y 1190 i 1240 po stronie pilastra (kolor listwy pilastra)
col = b[1250:1262, 2262:2275].reshape(-1, 3).mean(0)
for x in range(2244, 2250):
    b[1190:1244, x] = np.clip(col * 0.92, 0, 255).astype(np.uint8)
cv2.imwrite(OUT, b)
d = dict(id='LAB_W3_gen_r3_lokalny_v2', typ='retusz lokalny (0 USD, bez generacji)', zrodlo='LAB_W3_gen_r3_lokalny_v1.png', zrodlo_sha256=hashlib.sha256(open(SRC, 'rb').read()).hexdigest(),
         wynik_sha256=hashlib.sha256(open(OUT, 'rb').read()).hexdigest(), koszt_USD=0, skrypt='media/E01_sc7/pokoje/klatki_scian_LAB_W3_r3_lokalny_v2.py',
         opis='W3: gladki styk sciana/pilaster zamiast twardej krawedzi ze szczelina, bez plamy na podlodze, listwa bez luki',
         uwaga='niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)')
json.dump(d, open(OUT[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False)
print('OK', OUT)
