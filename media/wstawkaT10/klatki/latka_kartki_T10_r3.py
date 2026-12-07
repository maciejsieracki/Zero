#!/usr/bin/env python3
"""Runda 3 tematu ZERO-E01-T10-KLATKI-009 (ECHO-182: na biurku wszedzie DOKLADNIE 2 kartki).
Sklejanie wynikow edycji wycinka (gen_obrazy_T10_r1.py gen T10-02-kartki / T10-04-kartki) z baza:
maska = obszar kartek na blacie MINUS piksele dloni i rekawow (skora albo ciemny braz w bazie LUB w wyniku, poszerzone
o 2 px) -> dlonie i rekawy zostaja z bazy. Kolor dopasowany w pasie wokol maski, rozmycie wg sasiedztwa,
wtapianie tylko do wewnatrz maski. Opcjonalne zamalowania gradientem blatu (interpolacja pionowa miedzy wierszem
nad i pod prostokatem). Poza maska piksele identyczne z baza; zapis bezstratny (PNG w .jpg).
Uzycie (z media/wstawkaT10): python3 -I klatki/latka_kartki_T10_r3.py 02|04 plik_wyniku"""
import json, os, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter
K = 'klatki/'
J = {
 '02': dict(baza='T10-02_start.jpg', wyj='T10-02_start_v2', wc=(420, 560, 1290, 800),
            poly=[(734, 672), (1172, 672), (1172, 716), (734, 716)], sas=(1180, 690, 1280, 715), zamaluj=[]),
 '04': dict(baza='T10-04_start_v3.jpg', wyj='T10-04_start_v4', wc=(480, 560, 1120, 860),
            poly=[(596, 696), (760, 696), (1000, 730), (1000, 805), (596, 805)], sas=(600, 640, 700, 690),
            zamaluj=[], poziomo=[(682, 699, 706, 711)]),   # resztka malej kartki za lewa dlonia (x 684-702, y 701-711)
}

def _P(p):
    return p if os.path.exists(p) else os.path.join(os.path.dirname(p), 'odrzucone', os.path.basename(p))

def cialo(a):   # skora albo ciemny rekaw
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    skora = (r > 150) & (r - b > 35) & (r > g + 8)
    rekaw = (r < 120) & (g < 100) & (b < 100) & (r >= b + 8)   # brazowy rekaw; szare kontury kartek nie
    return skora | rekaw

def _lapvar(a):
    a = a.astype(float); return np.var(a[1:-1, 1:-1] * 4 - a[:-2, 1:-1] - a[2:, 1:-1] - a[1:-1, :-2] - a[1:-1, 2:])

def main(k, wynik):
    c = J[k]; wc = c['wc']
    B = Image.open(_P(K + c['baza'])); R = B.convert('RGB'); o = np.asarray(R, float)
    G = R.copy(); G.paste(Image.open(wynik).convert('RGB').resize((wc[2] - wc[0], wc[3] - wc[1]), Image.LANCZOS), wc[:2])
    g = np.asarray(G, float)
    m = Image.new('L', R.size, 0); ImageDraw.Draw(m).polygon(c['poly'], fill=255)
    ciało = cialo(o) | cialo(g)
    ciało = np.asarray(Image.fromarray((ciało * 255).astype('uint8')).filter(ImageFilter.MaxFilter(5))) > 0
    M = (np.asarray(m) > 0) & ~ciało
    # kolor: gladkie pole korekty (baza - wynik) z pasa 24 px wokol maski (poza maska i cialem), rozlane do wnetrza
    # maski splotem znormalizowanym (sigma 12 px); bez skalowania kontrastu (kontury kartek zostaja ostre)
    dil = np.asarray(Image.fromarray((M * 255).astype('uint8')).filter(ImageFilter.MaxFilter(49))) > 0
    ref = np.zeros(M.shape, bool); ref[wc[1]:wc[3], wc[0]:wc[2]] = True; ref &= dil & ~M & ~ciało
    w = ref.astype(float)
    def _bl(a): return cv2.GaussianBlur(a.astype(np.float64), (0, 0), 12)
    wb = _bl(w) + 1e-6
    for ch in range(3):
        D = _bl((o[..., ch] - g[..., ch]) * w) / wb
        g[..., ch] = g[..., ch] + D
    Q = Image.fromarray(np.clip(g, 0, 255).astype('uint8')); rr = 0.0   # bez rozmycia: kartki i blat sa ostre jak w bazie
    Mi = Image.fromarray((M * 255).astype('uint8'))
    al = np.minimum(np.asarray(Mi, float), np.asarray(Mi.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0)), float)) / 255
    N = o * (1 - al[..., None]) + np.asarray(Q, float) * al[..., None]
    Mz = M.copy()
    for (zx0, zy0, zx1, zy1) in c['zamaluj']:   # interpolacja pionowa blatu, z pominieciem ciala
        for x in range(zx0, zx1):
            top, bot = N[zy0 - 1, x], N[zy1, x]
            for y in range(zy0, zy1):
                if ciało[y, x]: continue
                t = (y - zy0 + 1) / (zy1 - zy0 + 1); N[y, x] = top * (1 - t) + bot * t; Mz[y, x] = True
    for (zx0, zy0, zx1, zy1) in c.get('poziomo', []):   # interpolacja pozioma blatu miedzy kolumna zx0-1 i zx1
        for y in range(zy0, zy1):
            l, r_ = N[y, zx0 - 1].copy(), N[y, zx1].copy()
            for x in range(zx0, zx1):
                if ciało[y, x]: continue
                t = (x - zx0 + 1) / (zx1 - zx0 + 1); N[y, x] = l * (1 - t) + r_ * t; Mz[y, x] = True
    N = np.where(Mz[..., None], N, o)
    Image.fromarray(np.round(N).astype('uint8')).save(K + c['wyj'] + '.jpg', format='PNG')
    A, Bn = o.astype(int), np.asarray(Image.open(K + c['wyj'] + '.jpg').convert('RGB'), int)
    d = np.abs(A - Bn).max(2)
    json.dump({'temat': 'ZERO-E01-T10-KLATKI-009', 'runda': 3, 'decyzja': 'ECHO-182 (dokladnie 2 kartki)',
               'baza': 'odrzucone/' + c['baza'], 'format': B.format, 'metoda': 'latka lokalna: wycinek -> edycja -> '
               'wklejenie maska (bez dloni i rekawow)', 'wynik_edycji': os.path.basename(wynik), 'wycinek': wc,
               'maska_obszar': c['poly'], 'zamalowania': c['zamaluj'], 'zamalowania_poziomo': c.get('poziomo', []), 'rozmycie_px': rr,
               'poza_maska_max_roznica': int(d[~Mz].max()), 'px_w_masce': int(Mz.sum())},
              open(K + c['wyj'] + '.meta.json', 'w'), indent=1, ensure_ascii=False)
    print(c['wyj'], 'poza maska max', int(d[~Mz].max()), 'rozmycie', rr, 'px', int(Mz.sum()))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
