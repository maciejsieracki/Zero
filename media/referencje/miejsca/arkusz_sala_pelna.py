#!/usr/bin/env python3
"""Arkusz przed/po dla referencji sali PSE (ECHO-167): w kazdym wierszu oryginal (lewo) i wersja _v2 (prawo).
Uzycie (z katalogu media/referencje/miejsca): python3 -I arkusz_sala_pelna.py
Wynik: REF_sala_pelna_przed_po.jpg (duze biale podpisy na czarnym pasku)."""
from PIL import Image, ImageDraw, ImageFont
NAZWY = ['M02_PSE_SALA_glowny', 'M02_PSE_SALA_wariant_swiatla', 'M02_PSE_SALA_widok_N', 'M02_PSE_SALA_widok_E',
         'M02_PSE_SALA_widok_S', 'M02_PSE_SALA_widok_W', 'M02_PSE_SALA_PL_glowny', 'M02_PSE_SALA_PL_popoludnie',
         'M02_PSE_SALA_PL_mapa_czerwona', 'M02_PSE_SALA_PL_mapa_czerwona_v1_mapa_pomaranczowa',
         'M02_PSE_SALA_PL_mapa_pomaranczowa', 'M02_PSE_SALA_PL_zero_day', 'M02_PSE_SALA_PL_zero_day_v1_mapa_pomaranczowa',
         'M02_PSE_SALA_PL_widok_N', 'M02_PSE_SALA_PL_widok_E', 'M02_PSE_SALA_PL_widok_S', 'M02_PSE_SALA_PL_widok_W']
W, H, PAS, ODST = 1280, 720, 64, 12
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
TYT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 48)
GORA = 100
ark = Image.new('RGB', (2 * W + ODST, GORA + len(NAZWY) * (PAS + H + ODST)), 'black')
d = ImageDraw.Draw(ark)
d.text((20, 22), 'Sala PSE - PRZED (oryginal) | PO (_v2: pelna obsada, jedno wolne krzeslo)', fill='white', font=TYT)
for i, n in enumerate(NAZWY):
    y = GORA + i * (PAS + H + ODST)
    krotko = n.replace('M02_PSE_SALA_', '')
    for j, (plik, podpis) in enumerate([(n + '.jpg', 'PRZED  ' + krotko), (n + '_v2.jpg', 'PO  ' + krotko + '_v2')]):
        x = j * (W + ODST)
        d.text((x + 16, y + 12), podpis, fill='white', font=FONT)
        ark.paste(Image.open(plik).convert('RGB').resize((W, H)), (x, y + PAS))
ark.save('REF_sala_pelna_przed_po.jpg', quality=85)
print('REF_sala_pelna_przed_po.jpg', ark.size)
