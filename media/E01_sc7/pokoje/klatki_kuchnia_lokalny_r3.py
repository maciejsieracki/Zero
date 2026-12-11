#!/usr/bin/env python3
"""Retusze lokalne klatek kuchni sc. 7 wg EVAL_KLATKI_KUCHNIA_SC7_R2.md i FC (0 USD, bez sieci, nie nadpisuje).
(1) KUCHNIA_W4_gen_r1_lokalny_v1 -> _lokalny_v2: plytki za blatem przy lodowce zamalowane tlem sciany, jasny pasek miedzy kuchenka a blatem
    przyciemniony, front kuchenki cieplo-ciemnoszary (jak W1 r2, bez niebieskawego odcienia).
(2) KUCHNIA_UJ8-28_START_gen_r1_lokalny_v1 -> _lokalny_v2: front (drzwi piekarnika) kuchenki z bialego na ciemnoszary jak W4.
Uzycie: python3 -I media/E01_sc7/pokoje/klatki_kuchnia_lokalny_r3.py [w4|uj28]"""
import os, sys, json, hashlib, cv2, numpy as np
TU = os.path.join(os.path.dirname(os.path.abspath(__file__)), '')
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
TINT = np.array([0.77, 0.85, 1.0], np.float32)  # BGR: cieplo-neutralny charcoal (jak front kuchenki w W1 r2: RGB ok. 55,46,42)

def ciemny(lum, k):
    return np.clip(lum[..., None] * k * TINT, 0, 255)

def w4():
    SRC = TU + 'KUCHNIA_W4_gen_r1_lokalny_v1.png'; OUT = TU + 'KUCHNIA_W4_gen_r1_lokalny_v2.png'
    if os.path.exists(OUT): sys.exit(OUT + ' istnieje - nie nadpisuje')
    a = cv2.imread(SRC); r = a.astype(np.float32)
    # (a) front kuchenki: piksele neutralne/ciemne (poza galkami, raczka, wnetrzem piekarnika) -> cieplo-ciemnoszary
    x0, y0, x1, y1 = 868, 940, 1176, 1205
    roi = a[y0:y1, x0:x1].astype(np.float32); lum = roi.mean(2)
    spread = roi.max(2) - roi.min(2)
    m = ((spread < 12) & (lum > 40) & (lum < 110)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 1.0)
    r[y0:y1, x0:x1] = roi * (1 - m[..., None]) + ciemny(lum, 0.88) * m[..., None]
    # (b) jasny pasek miedzy kuchenka a blatem (x 1168-1206, y 800-848) -> ciemnoszary, ze zachowaniem cieniowania
    sx0, sy0, sx1, sy1 = 1168, 802, 1208, 850
    roi = a[sy0:sy1, sx0:sx1].astype(np.float32); lum = roi.mean(2)
    jasne = ((lum > 120) & ((roi.max(2) - roi.min(2)) < 70)).astype(np.float32)
    jasne = cv2.GaussianBlur(jasne, (0, 0), 1.2)
    r[sy0:sy1, sx0:sx1] = roi * (1 - jasne[..., None]) + ciemny(lum, 0.30) * jasne[..., None]
    # (c) plytki za blatem przy lodowce: kolumnowe przedluzenie sciany znad plytek + subtelny cien kontaktowy; kubek zachowany
    tx0, tx1, ty0, ty1 = 1431, 1541, 728, 803
    mug = np.zeros(a.shape[:2], np.uint8); cv2.grabCut(a, mug, (1440, 764, 58, 40), np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_RECT)
    mug = np.where((mug == 1) | (mug == 3), 255, 0).astype(np.uint8)
    top = r[716:726, tx0:tx1].mean(0)  # (W,3) kolor sciany tuz nad plytkami
    top[:18] = top[18]  # raczki lyzek przy sloiku nie sa sciana
    top = cv2.GaussianBlur(top[None], (0, 0), 3)[0]
    fill = np.repeat(top[None], ty1 - ty0, 0)
    rng = np.random.RandomState(3); fill += rng.normal(0, 1.6, (ty1 - ty0, tx1 - tx0, 1))
    g = np.linspace(0, 1, ty1 - ty0)[:, None, None] ** 2.2
    fill = fill * (1 - 0.16 * g)
    al = np.ones((ty1 - ty0, tx1 - tx0), np.float32)
    al[:8] *= np.linspace(0, 1, 8)[:, None]; al[:, :6] *= np.linspace(0, 1, 6)[None, :]; al[:, -2:] *= np.linspace(1, 0.4, 2)[None, :]
    mg = cv2.GaussianBlur(cv2.dilate(mug, np.ones((3, 3), np.uint8))[ty0:ty1, tx0:tx1], (0, 0), 0.8).astype(np.float32) / 255
    al = al * (1 - mg)
    r[ty0:ty1, tx0:tx1] = r[ty0:ty1, tx0:tx1] * (1 - al[..., None]) + fill * al[..., None]
    cv2.imwrite(OUT, np.clip(r, 0, 255).astype(np.uint8))
    d = dict(id='KUCHNIA_W4_gen_r1_lokalny_v2', typ='retusz lokalny (0 USD, bez generacji)', zrodlo='KUCHNIA_W4_gen_r1_lokalny_v1.png', zrodlo_sha256=sha(SRC), wynik_sha256=sha(OUT), koszt_USD=0,
             skrypt='media/E01_sc7/pokoje/klatki_kuchnia_lokalny_r3.py', opis='W4 v2: plytki za blatem zamalowane tlem sciany, jasny pasek miedzy kuchenka a blatem przyciemniony, front kuchenki cieplo-ciemnoszary (BG-006)',
             uwaga='niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)')
    json.dump(d, open(OUT[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False); print('OK', OUT)

def uj28():
    SRC = TU + 'KUCHNIA_UJ8-28_START_gen_r1_lokalny_v1.png'; OUT = TU + 'KUCHNIA_UJ8-28_START_gen_r1_lokalny_v2.png'
    if os.path.exists(OUT): sys.exit(OUT + ' istnieje - nie nadpisuje')
    a = cv2.imread(SRC); r = a.astype(np.float32)
    # front kuchenki (drzwi piekarnika, rama, dolna szuflada): jasne/kremowe piksele -> ciemnoszary; mosiezna raczka (nasycona) zostaje
    x0, y0, x1, y1 = 330, 1080, 490, 1440
    roi = a[y0:y1, x0:x1].astype(np.float32); lum = roi.mean(2)
    sat = roi.max(2) - roi.min(2)
    m = ((lum > 95) & (sat < 75)).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 1.0)
    r[y0:y1, x0:x1] = roi * (1 - m[..., None]) + ciemny(lum, 0.36) * m[..., None]
    cv2.imwrite(OUT, np.clip(r, 0, 255).astype(np.uint8))
    d = dict(id='KUCHNIA_UJ8-28_START_gen_r1_lokalny_v2', typ='retusz lokalny (0 USD, bez generacji)', zrodlo='KUCHNIA_UJ8-28_START_gen_r1_lokalny_v1.png', zrodlo_sha256=sha(SRC), wynik_sha256=sha(OUT), koszt_USD=0,
             skrypt='media/E01_sc7/pokoje/klatki_kuchnia_lokalny_r3.py', opis='UJ8-28 v2: front kuchenki z bialego na ciemnoszary jak W4 v2 (BG-006)',
             uwaga='niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)')
    json.dump(d, open(OUT[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False); print('OK', OUT)

if __name__ == '__main__':
    for c in (sys.argv[1:] or ['w4', 'uj28']): {'w4': w4, 'uj28': uj28}[c]()
