#!/usr/bin/env python3
"""Retusz lokalny LAB_W3_gen_r3 (0 USD, bez sieci, bez nadpisywania): usuniecie szarego segmentu blatu przy narozniku sciany drzwi (kanon ECHO-358/369: przy drzwiach NIE MA biurka ani szafek).
Metoda: zrodlo = ta sama klatka przesunieta o 520 px w prawo (czysta sciana + listwa + podloga z lewej strony), pas pilastra dopelniony odbiciem pasa nad blatem,
potem klonowanie Poissona (cv2.seamlessClone, NORMAL) - szew jasnosci wyrownany rownaniem Poissona. Wyjscie: pokoje/LAB_W3_gen_r3_lokalny_v1.png (+ meta). 
Uzycie: python3 -I media/E01_sc7/pokoje/klatki_scian_LAB_W3_r3_lokalny.py"""
import os, sys, json, hashlib, cv2, numpy as np
TU = os.path.join(os.path.dirname(os.path.abspath(__file__)), '')
SRC = TU + 'LAB_W3_gen_r3.png'; OUT = TU + 'LAB_W3_gen_r3_lokalny_v1.png'
if os.path.exists(OUT): sys.exit(OUT + ' istnieje - nie nadpisuje')
a = cv2.imread(SRC); H, W = a.shape[:2]
OX, OY = 1700, 780
def P(pts): return np.array([(x + OX, y + OY) for x, y in pts], np.int32)
S = a.copy()
DX = 520
S[:, 1760:2238] = a[:, 1760 - DX:2238 - DX]          # sciana + listwa + podloga z lewej strony (czyste); lewa krawedz pilastra przesunieta na x 2238 na calej wysokosci
mask = np.zeros((H, W), np.uint8)
poly = P([(88, 92), (300, 46), (537, 60), (537, 535), (300, 528), (205, 520), (120, 424), (88, 388)])
cv2.fillPoly(mask, [poly], 255)
mask[120:842, 2208:2238] = 255                         # pas pilastra nad blatem -> sciana (jedna prosta krawedz pilastra)
mask = cv2.dilate(mask, np.ones((9, 9), np.uint8))
ys, xs = np.where(mask > 0); c = (int((xs.min() + xs.max()) // 2), int((ys.min() + ys.max()) // 2))
res = cv2.seamlessClone(S, a, mask, c, cv2.NORMAL_CLONE)
# cien blatu na pilastrze (x 2250-2278, y 866-1232): wyrownanie jasnosci i barwy do pasa nad blatem (y 800-834), gladko w pionie, miekko w poziomie
lab = cv2.cvtColor(res, cv2.COLOR_BGR2LAB).astype(np.float32)
ref = lab[800:834, 2250:2278].reshape(-1, 3).mean(0)
rows = np.arange(866, 1232)
cur = cv2.GaussianBlur(lab[866:1232, 2250:2278].mean(1, keepdims=True), (0, 0), 6)   # (366,1,3)
gain = (ref - cur[:, 0, :])                                                        # przesuniecie L,a,b na wiersz
ww = np.zeros((H, W), np.float32); ww[868:1230, 2250:2278] = 1.0
ww = cv2.GaussianBlur(ww, (0, 0), 4)
add = np.zeros((H, W, 3), np.float32); add[866:1232, 2250:2278, :] = gain[:, None, :]
lab = lab + add * ww[..., None] * 0.9
res = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
cv2.imwrite(OUT, res)
d = dict(id='LAB_W3_gen_r3_lokalny_v1', typ='retusz lokalny (0 USD, bez generacji)', zrodlo='LAB_W3_gen_r3.png', zrodlo_sha256=hashlib.sha256(open(SRC, 'rb').read()).hexdigest(),
         wynik_sha256=hashlib.sha256(open(OUT, 'rb').read()).hexdigest(), koszt_USD=0, skrypt='media/E01_sc7/pokoje/klatki_scian_LAB_W3_r3_lokalny.py',
         opis='usuniety szary segment blatu/szafki w narozniku sciany drzwi; sciana, listwa, podloga i pilaster dopelnione, klonowanie Poissona',
         uwaga='niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)')
json.dump(d, open(OUT[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False)
print('OK', OUT)
