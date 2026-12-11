#!/usr/bin/env python3
"""Retusz lokalny 0 USD (ECHO-297/298): UJ13-02 v2, UJ13-04 v1, UJ13-11 v2.
Uzycie z korzenia repo: python3 -I media/grafika_seedream/E01_sc9_sc10/retusz_sc9_G1.py
Wejscia nie sa ruszane; wyjscia *_lokalny.png + maska + meta.json. Zmiana tylko w masce."""
import cv2, numpy as np, json, hashlib, os
D = 'media/grafika_seedream/E01_sc9_sc10/'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
rng = np.random.default_rng(13)
def grain(shape, s=2.0): return cv2.GaussianBlur(rng.normal(0, 1, shape).astype(np.float32), (0, 0), 0.8) * s

def uj02(img):
    M = np.zeros(img.shape[:2], np.uint8); out = img.astype(np.float32).copy()
    for x0, x1, y0, y1 in [(488, 670, 322, 354), (1955, 2125, 322, 354)]:
        pad = 10
        L = img[y0:y1, x0-pad:x0].astype(np.float32).mean(1)
        R = img[y0:y1, x1:x1+pad].astype(np.float32).mean(1)
        if x0 > 1000: R = L   # prawy brzeg: ramka/pasek przewijania, wartosc tylko z lewej strony
        t = np.linspace(0, 1, x1-x0).reshape(1, -1, 1)
        fill = L[:, None, :]*(1-t) + R[:, None, :]*t
        fill = cv2.GaussianBlur(fill, (0, 0), sigmaX=1, sigmaY=4)
        out[y0:y1, x0:x1] = fill + grain((y1-y0, x1-x0, 3), 1.2)
        M[y0:y1, x0:x1] = 255
    return out, M

def feather(poly, shape, sig):
    m = np.zeros(shape[:2], np.uint8); cv2.fillPoly(m, [np.array(poly, np.int32)], 255)
    a = cv2.GaussianBlur(m.astype(np.float32)/255, (0, 0), sig)
    return a, (a > 0.004)

def uj04(img):
    poly = [(1836,290),(1920,200),(2020,100),(2080,0),(2560,0),(2560,600),(2460,624),(2260,570),(2040,500),(1880,370)]
    a, sup = feather(poly, img.shape, 10)
    f = img.astype(np.float32)
    bl = cv2.GaussianBlur(f, (0, 0), 16)
    mean = f[sup].mean(0)
    soft = bl*0.8 + mean*0.2          # mniejszy kontrast, brak ostrych krawedzi
    out = f*(1-a[..., None]) + soft*a[..., None]
    return out, (sup*255).astype(np.uint8)

def uj11(img):
    poly = [(1410,905),(1750,935),(1715,1150),(1410,1112)]
    a, sup = feather(poly, img.shape, 24)
    f = img.astype(np.float32)
    bl = cv2.GaussianBlur(f, (0, 0), 28)
    # gradient: odbicie zanika ku prawej gorze (spadek poswiaty)
    h, w = a.shape; yy, xx = np.mgrid[0:h, 0:w]
    g = np.clip(1 - ((xx-1420)/380.0)*0.35 - ((1150-yy)/260.0)*-0.0, 0.55, 1)
    soft = bl*0.9 + f.mean((0, 1))*0.0
    # lekko sciagnij nasycenie niebieskiego w masce
    gray = soft.mean(2, keepdims=True)
    soft = soft*0.75 + gray*0.25
    aa = a*g
    out = f*(1-aa[..., None]) + soft*aa[..., None]
    return out, (sup*255).astype(np.uint8)

jobs = [('UJ13-02_start_v2', uj02), ('UJ13-04_start_v1', uj04), ('UJ13-11_start_v2', uj11)]
note = {'UJ13-02_start_v2': 'wyczyszczone rozmyte kropki przyciskow okna u gory ekranu (2 pasy), wypelnienie interpolacja poziomia z sasiednich kolumn + ziarno',
        'UJ13-04_start_v1': 'prawy gorny ostry stos kartek (mozliwa kolizja z plikiem B, UJ13-05) rozmyty i obnizony kontrast; reszta kadru bez zmian',
        'UJ13-11_start_v2': 'odbicie ekranu (jednolity niebieski prostokat) zmiekczone: rozmycie, gradient zaniku, mniejsze nasycenie'}
for name, fn in jobs:
    IN = D+f'E01_SC09_{name}.png'
    img = cv2.imread(IN, cv2.IMREAD_COLOR)
    out, M = fn(img)
    out = np.clip(out, 0, 255).round().astype(np.uint8)
    out[M == 0] = img[M == 0]
    OUT = D+f'E01_SC09_{name}_lokalny.png'
    MASK = D+f'E01_SC09_{name}_lokalny_maska.png'
    cv2.imwrite(OUT, out); cv2.imwrite(MASK, M)
    chk = cv2.imread(OUT, cv2.IMREAD_COLOR)
    diff = np.any(chk != img, 2)
    ys, xs = np.where(M > 0)
    meta = {'klatka': name, 'koszt_usd': 0, 'generacja': False, 'narzedzia': 'opencv, numpy',
            'skrypt': D+'retusz_sc9_G1.py', 'opis': note[name],
            'wejscie': IN, 'wejscie_sha256': sha(IN), 'wyjscie': OUT, 'wyjscie_sha256': sha(OUT),
            'maska': MASK, 'maska_sha256': sha(MASK),
            'bbox_x0y0x1y1': [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1],
            'piksele_maski': int((M > 0).sum()), 'piksele_zmienione': int(diff.sum()),
            'zmienione_poza_maska': int((diff & (M == 0)).sum()), 'rozmiar': [img.shape[1], img.shape[0]]}
    json.dump(meta, open(D+f'E01_SC09_{name}_lokalny.meta.json', 'w'), ensure_ascii=False, indent=2)
    print(name, meta['bbox_x0y0x1y1'], meta['piksele_maski'], meta['piksele_zmienione'], meta['zmienione_poza_maska'])
