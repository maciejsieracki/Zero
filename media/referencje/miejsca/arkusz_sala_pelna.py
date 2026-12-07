#!/usr/bin/env python3
"""Arkusz przed/po (pliki przeniesione do odrzucone/ sa szukane tam - funkcja sciezka()).
final: REF_sala_pelna_FINAL_do_akceptacji.jpg - 15 obrazow (bez zero_day), oryginal | wersja finalna (FINAL).
 dla referencji sali PSE (ECHO-167): w kazdym wierszu oryginal (lewo) i wersja _v2 (prawo).
Uzycie (z katalogu media/referencje/miejsca): python3 -I arkusz_sala_pelna.py [r2|r3|final]
Wynik: REF_sala_pelna_przed_po.jpg albo (r2) REF_sala_pelna_przed_po_r2.jpg - oryginal | wersja koncowa rundy 2
(_v3; PL_mapa_czerwona = wzor _v2), bez wariantow zero_day (ECHO-175). r3: REF_sala_pelna_przed_po_r3.jpg - preferuje _v4, potem _v3, _v2. Duze biale podpisy na czarnym pasku."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
NAZWY = ['M02_PSE_SALA_glowny', 'M02_PSE_SALA_wariant_swiatla', 'M02_PSE_SALA_widok_N', 'M02_PSE_SALA_widok_E',
         'M02_PSE_SALA_widok_S', 'M02_PSE_SALA_widok_W', 'M02_PSE_SALA_PL_glowny', 'M02_PSE_SALA_PL_popoludnie',
         'M02_PSE_SALA_PL_mapa_czerwona', 'M02_PSE_SALA_PL_mapa_czerwona_v1_mapa_pomaranczowa',
         'M02_PSE_SALA_PL_mapa_pomaranczowa', 'M02_PSE_SALA_PL_zero_day', 'M02_PSE_SALA_PL_zero_day_v1_mapa_pomaranczowa',
         'M02_PSE_SALA_PL_widok_N', 'M02_PSE_SALA_PL_widok_E', 'M02_PSE_SALA_PL_widok_S', 'M02_PSE_SALA_PL_widok_W']
FIN = len(sys.argv) > 1 and sys.argv[1] == 'final'
R3 = len(sys.argv) > 1 and sys.argv[1] == 'r3'
# wersje finalne po rundzie 4 (ocena r3 + _v5)
FINAL = {'M02_PSE_SALA_widok_N': '_v3', 'M02_PSE_SALA_PL_widok_N': '_v3', 'M02_PSE_SALA_widok_E': '_v3',
         'M02_PSE_SALA_PL_widok_E': '_v3', 'M02_PSE_SALA_widok_S': '_v4', 'M02_PSE_SALA_widok_W': '_v4',
         'M02_PSE_SALA_PL_widok_W': '_v4', 'M02_PSE_SALA_PL_widok_S': '_v5', 'M02_PSE_SALA_PL_mapa_czerwona': '_v5'}
# runda 5: pozostale 6 wariantow kamery glowny -> _v6 (domyslnie)
def sciezka(f): return f if os.path.exists(f) or not os.path.exists(os.path.join('odrzucone', f)) else os.path.join('odrzucone', f)
def jest(f): return os.path.exists(sciezka(f))
R2 = len(sys.argv) > 1 and sys.argv[1] in ('r2', 'r3', 'final')
if R2:
    NAZWY = [n for n in NAZWY if 'zero_day' not in n]
W, H, PAS, ODST = 1280, 720, 64, 12
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
TYT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 48)
GORA = 100
ark = Image.new('RGB', (2 * W + ODST, GORA + len(NAZWY) * (PAS + H + ODST)), 'black')
d = ImageDraw.Draw(ark)
d.text((20, 22), 'Sala PSE - ORYGINAL | FINAL do akceptacji (15 obrazow, bez zero_day)' if FIN else 'Sala PSE runda 3 - PRZED (oryginal) | PO (_v4, inaczej _v3/_v2; wolne tylko krzeslo Marty)' if R3 else
       ('Sala PSE runda 2 - PRZED (oryginal) | PO (_v3; N/E/S/W: zero wolnych)' if R2 else
        'Sala PSE - PRZED (oryginal) | PO (_v2: pelna obsada, jedno wolne krzeslo)'), fill='white', font=TYT)
for i, n in enumerate(NAZWY):
    y = GORA + i * (PAS + H + ODST)
    krotko = n.replace('M02_PSE_SALA_', '')
    sx = next((v for v in (['_v4'] if R3 else []) + (['_v3'] if R2 else []) if jest(n + v + '.jpg')), '_v2')
    if FIN: sx = FINAL.get(n, '_v6')
    for j, (plik, podpis) in enumerate([(n + '.jpg', ('ORYGINAL  ' if FIN else 'PRZED  ') + krotko), (sciezka(n + sx + '.jpg'), ('FINAL  ' if FIN else 'PO  ') + krotko + sx)]):
        x = j * (W + ODST)
        d.text((x + 16, y + 12), podpis, fill='white', font=FONT)
        ark.paste(Image.open(plik).convert('RGB').resize((W, H)), (x, y + PAS))
wyj = 'REF_sala_pelna_FINAL_do_akceptacji.jpg' if FIN else 'REF_sala_pelna_przed_po_r3.jpg' if R3 else 'REF_sala_pelna_przed_po_r2.jpg' if R2 else 'REF_sala_pelna_przed_po.jpg'
ark.save(wyj, quality=85)
print(wyj, ark.size)
