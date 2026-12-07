#!/usr/bin/env python3
"""Arkusz S6_klatki_FINAL_v2_do_akceptacji.jpg (runda 6, pelna obsada). Uzycie: python3 -I klatki/zbuduj_arkusz_S6_r6.py (z media/scena5)."""
from PIL import Image, ImageDraw, ImageFont
import glob
K = 'klatki/'
L = [('S6-stanowisko_ref_v2', 'bez zmian - NIEZGODNA'), ('UJ7-01_start_v3', 'ZMIENIONA'), ('UJ7-02_start_v3', 'bez zmian - NIEZGODNA'),
     ('UJ7-03_start_v4', 'ZMIENIONA'), ('UJ7-04_start_v3', 'bez zmian'), ('UJ7-05_start_v4', 'bez zmian'),
     ('UJ7-06_start_v3', 'bez zmian'), ('UJ7-07_start_v3', 'bez zmian'), ('UJ7-08_start_v5', 'ZMIENIONA'),
     ('UJ7-09-10_start_v6', 'ZMIENIONA'), ('UJ7-11_start_v4', 'ZMIENIONA'), ('UJ7-12_start_v4', 'bez zmian'),
     ('UJ7-13_start_v3', 'bez zmian'), ('UJ7-14_start_v3', 'bez zmian'), ('UJ7-15_start_v3', 'bez zmian')]
fp = (glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf', recursive=True) +
      glob.glob('/usr/share/fonts/**/LiberationSans-Bold.ttf', recursive=True))[0]
F = ImageFont.truetype(fp, 34)
W, H, BAR, M, COLS = 800, 450, 100, 12, 3
rows = (len(L) + COLS - 1) // COLS
ark = Image.new('RGB', (COLS * W + (COLS + 1) * M, rows * (H + BAR) + (rows + 1) * M), 'black')
d = ImageDraw.Draw(ark)
for n, (f, st) in enumerate(L):
    x = M + (n % COLS) * (W + M); y = M + (n // COLS) * (H + BAR + M)
    ark.paste(Image.open(K + f + '.jpg').convert('RGB').resize((W, H)), (x, y))
    nazwa = f'{n + 1}. ' + f.replace('_start', '')
    d.text((x + 12, y + H + 6), nazwa, font=F, fill='white')
    d.text((x + 12, y + H + 50), st, font=F, fill='white')
ark.save(K + 'S6_klatki_FINAL_v2_do_akceptacji.jpg', quality=88)
print(ark.size)
