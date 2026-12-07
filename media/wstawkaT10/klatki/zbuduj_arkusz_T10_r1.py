#!/usr/bin/env python3
"""Plansza T10_klatki_FINAL_v2_do_akceptacji.jpg (runda 3, ECHO-182) (temat ZERO-E01-T10-KLATKI-009): 4 klatki startowe wstawki T-10,
pod kazda CZARNY pasek z duzym BIALYM podpisem: nazwa pliku, wersja, status. Uzycie (z media/wstawkaT10):
  python3 -I klatki/zbuduj_arkusz_T10_r1.py"""
from PIL import Image, ImageDraw, ImageFont
import glob
K = 'klatki/'
L = [('T10-01_start', 'UJ6-01 plan szeroki', 'v1 - bez zmian (2 kartki)'),
     ('T10-02_start_v2', 'UJ6-02 plan średni', 'v2 - ZMIENIONA: 2 kartki'),
     ('T10-03_start', 'UJ6-03 zbliżenie', 'v1 - bez zmian (biurko poza kadrem)'),
     ('T10-04_start_v4', 'UJ6-04 druga kamera', 'v4 - ZMIENIONA: 2 kartki')]
fp = (glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf', recursive=True) +
      glob.glob('/usr/share/fonts/**/LiberationSans-Bold.ttf', recursive=True))[0]
F, F2 = ImageFont.truetype(fp, 40), ImageFont.truetype(fp, 34)
W, H, BAR, M, COLS = 960, 540, 168, 14, 2
rows = (len(L) + COLS - 1) // COLS
ark = Image.new('RGB', (COLS * W + (COLS + 1) * M, rows * (H + BAR) + (rows + 1) * M), 'black')
d = ImageDraw.Draw(ark)
for n, (f, uj, st) in enumerate(L):
    x = M + (n % COLS) * (W + M); y = M + (n // COLS) * (H + BAR + M)
    ark.paste(Image.open(K + f + '.jpg').convert('RGB').resize((W, H), Image.LANCZOS), (x, y))
    d.text((x + 14, y + H + 10), f'{n + 1}. {f}.jpg', font=F, fill='white')
    d.text((x + 14, y + H + 64), uj, font=F2, fill='white')
    d.text((x + 14, y + H + 110), st, font=F2, fill='white')
ark.save(K + 'T10_klatki_FINAL_v2_do_akceptacji.jpg', quality=90)   # runda 3: nowa nazwa, poprzednie plansze bez zmian
print(ark.size)
