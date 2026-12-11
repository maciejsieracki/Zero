#!/usr/bin/env python3
"""Retusze lokalne klatek kuchni sc. 7 wg EVAL_KLATKI_KUCHNIA_SC7.md pkt 1 i 3 (0 USD, bez sieci, nie nadpisuje).
(1) KUCHNIA_W4_gen_r1 -> _lokalny_v1: przod kuchenki z bialego na ciemnoszary (BG-006), krzesele z W1 r2 dolozone przy scianie W1 (prawy skraj).
(3) KUCHNIA_UJ8-28_START_gen_r1 -> _lokalny_v1: bez plytek (zamalowane tlem z W1 r2), polka z deskami z W1 r2, garnek na lodowce z W1 r2.
Uzycie: python3 -I media/E01_sc7/pokoje/klatki_kuchnia_lokalny_r2.py [w4|uj28]"""
import os, sys, json, hashlib, cv2, numpy as np
TU = os.path.join(os.path.dirname(os.path.abspath(__file__)), '')
W1 = cv2.imread(TU + 'KUCHNIA_W1_gen_r2.png')

def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def wytnij(img, rect, margin=0):
    """GrabCut obiektu w prostokacie rect=(x,y,w,h); zwraca maske 0/255."""
    m = np.zeros(img.shape[:2], np.uint8); bg = np.zeros((1, 65)); fg = np.zeros((1, 65))
    cv2.grabCut(img, m, rect, bg, fg, 6, cv2.GC_INIT_WITH_RECT)
    return np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)

def wklej(dst, obj, mask, x, y, feather=2):
    h, w = obj.shape[:2]
    a = cv2.GaussianBlur(mask, (0, 0), feather).astype(np.float32)[..., None] / 255
    roi = dst[y:y + h, x:x + w].astype(np.float32)
    dst[y:y + h, x:x + w] = (roi * (1 - a) + obj.astype(np.float32) * a).astype(np.uint8)

def cien(dst, cx, cy, rx, ry, sila=0.35):
    m = np.zeros(dst.shape[:2], np.float32); cv2.ellipse(m, (cx, cy), (rx, ry), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 9) * sila
    dst[:] = (dst.astype(np.float32) * (1 - m[..., None])).astype(np.uint8)

def w4():
    SRC = TU + 'KUCHNIA_W4_gen_r1.png'; OUT = TU + 'KUCHNIA_W4_gen_r1_lokalny_v1.png'
    if os.path.exists(OUT): sys.exit(OUT + ' istnieje - nie nadpisuje')
    a = cv2.imread(SRC); r = a.copy()
    # (a) przod kuchenki: biale/kremowe pixele w obrysie przodu -> ciemnoszary, zachowujac cieniowanie
    x0, y0, x1, y1 = 828, 893, 1176, 1205
    roi = a[y0:y1, x0:x1].astype(np.float32)
    hsv = cv2.cvtColor(a[y0:y1, x0:x1], cv2.COLOR_BGR2HSV).astype(np.float32)
    jas = roi.mean(2)
    biale = ((jas > 118) & (hsv[..., 1] < 115)).astype(np.float32)
    biale = cv2.GaussianBlur(biale, (0, 0), 1.2)
    szary = np.clip(jas[..., None] * 0.30 + np.array([10, 10, 10], np.float32), 0, 255) * np.ones((1, 1, 3), np.float32)
    szary = szary * np.array([1.0, 1.0, 1.0], np.float32)
    r[y0:y1, x0:x1] = (roi * (1 - biale[..., None]) + szary * biale[..., None]).astype(np.uint8)
    # (b) krzesele z W1 r2 (x 955-1210, y 855-1270) -> prawy skraj W4, pod gobelinem, przy scianie W1
    cx0, cy0, cw, ch = 950, 850, 270, 430
    obj = W1[cy0:cy0 + ch, cx0:cx0 + cw]
    mk = wytnij(W1, (cx0, cy0, cw, ch))[cy0:cy0 + ch, cx0:cx0 + cw]; mk = cv2.morphologyEx(mk, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    sx, sy = 0.70, 0.90
    nw, nh = int(cw * sx), int(ch * sy)
    o2 = cv2.resize(obj, (nw, nh), interpolation=cv2.INTER_AREA); m2 = cv2.resize(mk, (nw, nh), interpolation=cv2.INTER_AREA)
    # skos plaszczyzny sciany W1 w W4: wiersze przesuniete w dol wraz z x (nachylenie listwy ok. 0.33)
    S = 0.30; pad = int(S * nw) + 2
    o3 = np.zeros((nh + pad, nw, 3), np.uint8); m3 = np.zeros((nh + pad, nw), np.uint8)
    for x in range(nw):
        dy = int(S * x); o3[dy:dy + nh, x] = o2[:, x]; m3[dy:dy + nh, x] = m2[:, x]
    px, py = 1995, 1275 - (nh + pad) + 25            # stopy przy podlodze, pod gobelinem
    cien(r, px + nw // 2 + 10, 1262, int(nw * 0.55), 14, 0.33)
    wklej(r, o3, m3, px, py)
    cv2.imwrite(OUT, r)
    d = dict(id='KUCHNIA_W4_gen_r1_lokalny_v1', typ='retusz lokalny (0 USD, bez generacji)', zrodlo='KUCHNIA_W4_gen_r1.png', zrodlo_sha256=sha(SRC), wynik_sha256=sha(OUT), koszt_USD=0,
             skrypt='media/E01_sc7/pokoje/klatki_kuchnia_lokalny_r2.py', opis='W4: przod kuchenki ciemnoszary (BG-006); krzesele dzieciece z KUCHNIA_W1_gen_r2 dolozone przy scianie W1 (prawy skraj)',
             uwaga='niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)')
    json.dump(d, open(OUT[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False); print('OK', OUT)

def uj28():
    SRC = TU + 'KUCHNIA_UJ8-28_START_gen_r1.png'; OUT = TU + 'KUCHNIA_UJ8-28_START_gen_r1_lokalny_v1.png'
    if os.path.exists(OUT): sys.exit(OUT + ' istnieje - nie nadpisuje')
    a = cv2.imread(SRC); r = a.copy()
    # (a) tlo za plytkami: lewa sciana z W1 r2 (ta sama geometria kadru) x 0-228, y 330-935 z miekkim brzegiem
    x1, y0, y1 = 228, 330, 935
    patch = W1[y0:y1, 0:x1].astype(np.float32); base = r[y0:y1, 0:x1].astype(np.float32)
    al = np.ones((y1 - y0, x1), np.float32)
    al[:, x1 - 14:] *= np.linspace(1, 0, 14)[None, :]; al[:14] *= np.linspace(0, 1, 14)[:, None]; al[-60:] *= np.linspace(1, 0, 60)[:, None]
    r[y0:y1, 0:x1] = (base * (1 - al[..., None]) + patch * al[..., None]).astype(np.uint8)
    # prawy koniec polki (miska, wspornik) wystaje poza x 228: pas x 220-300, y 470-640
    X0, X1, Y0, Y1 = 216, 300, 470, 640
    p2 = W1[Y0:Y1, X0:X1].astype(np.float32); b2 = r[Y0:Y1, X0:X1].astype(np.float32)
    a2 = np.ones((Y1 - Y0, X1 - X0), np.float32)
    a2[:, :10] *= np.linspace(0, 1, 10)[None, :]; a2[:, -16:] *= np.linspace(1, 0, 16)[None, :]; a2[:8] *= np.linspace(0, 1, 8)[:, None]; a2[-14:] *= np.linspace(1, 0, 14)[:, None]
    r[Y0:Y1, X0:X1] = (b2 * (1 - a2[..., None]) + p2 * a2[..., None]).astype(np.uint8)
    # (b) resztka plytek za garnkiem (x 226-390, y 836-866): inpainting tlem
    mk = np.zeros(r.shape[:2], np.uint8); mk[836:866, 224:392] = 255
    mk[860:866, 228:376] = 0
    r = cv2.inpaint(r, mk, 6, cv2.INPAINT_TELEA)
    # (c) garnek z W1 r2 (x 452-536, y 474-545) -> wierzch lodowki po prawej stronie kosza (miejsce lewe zaslania glowa Very)
    gx, gy, gw, gh = 450, 470, 90, 76
    obj = W1[gy:gy + gh, gx:gx + gw]; m = wytnij(W1, (gx + 3, gy + 3, gw - 8, gh - 6))[gy:gy + gh, gx:gx + gw]
    sc = 0.80; nw, nh = int(gw * sc), int(gh * sc)
    o2 = cv2.resize(obj, (nw, nh), interpolation=cv2.INTER_AREA); m2 = cv2.resize(m, (nw, nh), interpolation=cv2.INTER_AREA)
    wklej(r, o2, m2, 714, 541 - nh + 4)
    cv2.imwrite(OUT, r)
    d = dict(id='KUCHNIA_UJ8-28_START_gen_r1_lokalny_v1', typ='retusz lokalny (0 USD, bez generacji)', zrodlo='KUCHNIA_UJ8-28_START_gen_r1.png', zrodlo_sha256=sha(SRC), wynik_sha256=sha(OUT), koszt_USD=0,
             skrypt='media/E01_sc7/pokoje/klatki_kuchnia_lokalny_r2.py',
             opis='UJ8-28: bez plytek na W4, polka z deskami i miska z KUCHNIA_W1_gen_r2, garnek na lodowce (z prawej strony kosza, bo lewe miejsce zaslania glowa Very)',
             uwaga='niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)')
    json.dump(d, open(OUT[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False); print('OK', OUT)


def w2():
    """KUCHNIA_W2_gen_r2 -> _lokalny_v1: resztka plytek (pas ok. 2 rzedow za zlewem) zamalowana kolorem sciany (0 USD)."""
    SRC = TU + 'KUCHNIA_W2_gen_r2.png'; OUT = TU + 'KUCHNIA_W2_gen_r2_lokalny_v1.png'
    if os.path.exists(OUT): sys.exit(OUT + ' istnieje - nie nadpisuje')
    a = cv2.imread(SRC); r = a.copy().astype(np.float32)
    kol = np.median(a[788:812, 1814:1836].reshape(-1, 3), 0).astype(np.float32)
    m = np.zeros(a.shape[:2], np.float32)
    for x0, x1 in ((1218, 1449), (1488, 1578), (1668, 1727), (1766, 1798)):
        m[790:815, x0:x1] = 1
    m = cv2.GaussianBlur(m, (0, 0), 3)
    # delikatna tekstura sciany zamiast plaskiego koloru
    sz = np.random.RandomState(7).normal(0, 2.0, a.shape[:2]).astype(np.float32)[..., None]
    r = r * (1 - m[..., None]) + (kol + sz) * m[..., None]
    cv2.imwrite(OUT, np.clip(r, 0, 255).astype(np.uint8))
    d = dict(id='KUCHNIA_W2_gen_r2_lokalny_v1', typ='retusz lokalny (0 USD, bez generacji)', zrodlo='KUCHNIA_W2_gen_r2.png', zrodlo_sha256=sha(SRC), wynik_sha256=sha(OUT), koszt_USD=0,
             skrypt='media/E01_sc7/pokoje/klatki_kuchnia_lokalny_r2.py', opis='W2 r2: zamalowany waski pas plytek za zlewem (plytek NIE MA w kuchni, BG-006/EVAL)',
             uwaga='niezatwierdzone do czasu niezaleznego EVAL i FC (ECHO-314)')
    json.dump(d, open(OUT[:-4] + '.meta.json', 'w'), indent=1, ensure_ascii=False); print('OK', OUT)

if __name__ == '__main__':
    for c in (sys.argv[1:] or ['w4', 'uj28', 'w2']): {'w4': w4, 'uj28': uj28, 'w2': w2}[c]()
