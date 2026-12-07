#!/usr/bin/env python3
"""Arkusz akceptacji klatek startowych SCENY 6: klatki/S6_klatki_do_akceptacji.jpg (kolejnosc ujec, duze biale podpisy
na czarnym pasku). Uzycie (z katalogu media/scena5): python3 klatki/zbuduj_arkusz_S6.py [v2]
(v2: aktualne wersje - _v2 gdy istnieje, dopisek v2 w podpisie; zapis S6_klatki_do_akceptacji_v2.jpg)
(v3: najnowsza wersja - _v3, potem _v2, potem bez dopisku; zapis S6_klatki_do_akceptacji_v3.jpg; ECHO-158)
(v4: najnowsza wersja do _v4, numer wersji w kazdym podpisie, v1 = bez dopisku; zapis S6_klatki_do_akceptacji_v4.jpg; ECHO-160)
(v5: jak v4, zapis S6_klatki_do_akceptacji_v5.jpg; ECHO-164 Q01)"""
from PIL import Image, ImageDraw, ImageFont
import os, sys
V5 = 'v5' in sys.argv[1:]
V4 = 'v4' in sys.argv[1:] or V5
V3 = 'v3' in sys.argv[1:]
V2 = 'v2' in sys.argv[1:] or V3
K = 'klatki/'
L = [('S6-stanowisko_ref', 'REF stanowisko Marty'),
     ('UJ7-01_start', 'UJ7-01 Sala PSE, plan ogólny'),
     ('UJ7-02_start', 'UJ7-02 Marcin przez radio'),
     ('UJ7-03_start', 'UJ7-03 Daj mi pół godziny'),
     ('UJ7-04_start', 'UJ7-04 Telefon na biurku'),
     ('UJ7-05_start', 'UJ7-05 Hej. Co tam?'),
     ('UJ7-06_start', 'UJ7-06 Mamo, byliśmy…'),
     ('UJ7-07_start', 'UJ7-07 Tej w Zachęcie?'),
     ('UJ7-08_start', 'UJ7-08 Obraz z wodospadem'),
     ('UJ7-09-10_start', 'UJ7-09/10 I co? Przypomina?'),
     ('UJ7-11_start', 'UJ7-11 Mamo, wszystko dobrze?'),
     ('UJ7-12_start', 'UJ7-12 Dobranoc kochanie'),
     ('UJ7-13_start', 'UJ7-13 Chwila, która zostaje'),
     ('UJ7-14_start', 'UJ7-14 Prywatny telefon'),
     ('UJ7-15_start', 'UJ7-15 Chowa telefon')]
W, H, BAR, COLS = 854, 480, 70, 3
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
rows = (len(L) + COLS - 1) // COLS
s = Image.new('RGB', (COLS * W, rows * (H + BAR)), 'black')
d = ImageDraw.Draw(s)
for n, (f, t) in enumerate(L):
    x, y = (n % COLS) * W, (n // COLS) * (H + BAR)
    p = K + f + '.jpg'
    if V4:
        for v in ('_v4', '_v3', '_v2', ''):
            if os.path.exists(K + f + v + '.jpg'):
                p, t = K + f + v + '.jpg', t.replace(' ', ' ' + (v[1:] or 'v1') + ' ', 1); break
    elif V3 and os.path.exists(K + f + '_v3.jpg'):
        p, t = K + f + '_v3.jpg', t.replace(' ', ' v3 ', 1)
    elif V2 and os.path.exists(K + f + '_v2.jpg'):
        p, t = K + f + '_v2.jpg', t.replace(' ', ' v2 ', 1)
    elif V2 and not os.path.exists(p):
        p = K + 'odrzucone/' + f + '.jpg'
    if os.path.exists(p):
        s.paste(Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS), (x, y + BAR))
    d.rectangle([x, y, x + W, y + BAR], fill='black')
    d.text((x + 14, y + 12), t, font=FONT, fill='white')
OUT = K + ('S6_klatki_do_akceptacji_v5.jpg' if V5 else 'S6_klatki_do_akceptacji_v4.jpg' if V4 else 'S6_klatki_do_akceptacji_v3.jpg' if V3 else 'S6_klatki_do_akceptacji_v2.jpg' if V2 else 'S6_klatki_do_akceptacji.jpg')
s.save(OUT, quality=88)
print('zapisano', OUT, s.size)
