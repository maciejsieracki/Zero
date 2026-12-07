#!/usr/bin/env python3
"""Bezplatne latki lokalne (runda 6c), bez generowania obrazu. Uzycie (z media/scena5/klatki):
  python3 -I latka_lokalna_S6_r6c.py 0910  -> UJ7-09-10_start_v8 z v7: oparcie u dolnej krawedzi zastapione rozmytym
                                              odbiciem tla z gory (rozmyta krawedz biurka/podlogi)
  python3 -I latka_lokalna_S6_r6c.py ref   -> S6-stanowisko_ref_v6 z v5: zmiekczenie dodanego operatora za monitorami
Poza maska obraz bitowo identyczny z baza."""
import sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

def maska(size, poly, feather):
    m = Image.new('L', size, 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    er = m.filter(ImageFilter.MinFilter(2 * feather + 1)).filter(ImageFilter.GaussianBlur(feather / 1.5))
    return Image.fromarray(np.minimum(np.asarray(m), np.asarray(er)))

def zapisz(B, R, poly, wyj, opis):
    R.save(wyj + '.jpg', format='PNG')   # bezstratnie (PNG z rozszerzeniem .jpg, jak pozostale klatki)
    A, N = np.asarray(B.convert('RGB'), int), np.asarray(Image.open(wyj + '.jpg').convert('RGB'), int)
    M = np.asarray(maska(B.size, poly, 0)) > 0
    d = np.abs(A - N).max(2)
    json.dump({'opis': opis, 'maska': poly, 'poza_maska_max_roznica': int(d[~M].max())}, open(wyj + '.meta.json', 'w'), indent=1)
    print(wyj, 'poza maska max', int(d[~M].max()))

if sys.argv[1] == '0910':
    B = Image.open('odrzucone/UJ7-09-10_start_v7.jpg'); R = B.convert('RGB'); a = np.asarray(R).copy()
    y0 = 872; h = 960 - y0
    src = a[y0 - h:y0][::-1]                        # odbicie lustrzane pasa nad oparciem
    f = Image.fromarray(a.copy()); fa = np.asarray(f).copy(); fa[y0:960] = src
    F = Image.fromarray(fa).filter(ImageFilter.GaussianBlur(9))
    poly = [(120, 868), (566, 868), (532, 960), (120, 960)]
    R2 = Image.composite(F, R, maska(B.size, poly, 8))
    zapisz(B, R2, poly, 'UJ7-09-10_start_v8', 'oparcie krzesla u dolnej krawedzi (x 165-500) zastapione rozmytym tlem')
elif sys.argv[1] == 'ref':
    B = Image.open('odrzucone/S6-stanowisko_ref_v5.jpg'); R = B.convert('RGB')
    poly = [(1262, 322), (1380, 322), (1380, 404), (1262, 404)]   # glowa i ramiona nad monitorami
    F = R.filter(ImageFilter.GaussianBlur(2.2))
    R2 = Image.composite(F, R, maska(B.size, poly, 6))
    zapisz(B, R2, poly, 'S6-stanowisko_ref_v6', 'zmiekczenie ostrosci dodanego operatora za monitorami (rozmycie 2,2 px)')
