#!/usr/bin/env python3
"""Tabela czasow v11b -> v12 (ECHO-370): wszystko od 88,2083 s (v11b) przesuniete o -1,2917 s (31 kl.), rowno w obrazie i w dzwieku.
Uzycie: python3 -I media/E01_sc7/montaz/czasy_v12.py  (zapisuje media/E01_sc7/montaz/czasy_v12.csv)"""
import json
FPS = 24; B = 2117 / FPS; CUT = 31 / FPS
MON = 'media/E01_sc7/montaz/'
o = json.load(open('media/audio_scen/E01/E01_SCENA07_os_v6.json', encoding='utf-8'))
OFF = {t['id']: t for t in json.load(open(MON + 'offsety_kwestii_v7.json', encoding='utf-8'))['offsety']}
def nowy(t): return t if t < B - 1e-6 else t - CUT
rows = []
for u in o['ujecia']:
    s, k = u['start_s'], u['koniec_s']
    if u['ujecie'] == 'UJ8-18': rows.append(('ujecie', 'UJ8-18 (od zblizenia na Marka)', s, s, k))
    else: rows.append(('ujecie', u['ujecie'], s, nowy(s), nowy(k)))
    if u['ujecie'] == 'UJ8-18': rows[-1] = ('ujecie', 'UJ8-18 (od zblizenia na Marka)', s + 0, s, nowy(k))
for k in o['kwestie']:
    off = OFF.get(k['id'], {}).get('offset_s', 0.0)
    od, do = k['mowa_od_s'] + off, k['mowa_do_s'] + off
    rows.append(('kwestia', k['id'] + ' ' + k['postac'], od, nowy(od), nowy(do)))
for t, opis in ((88.281, 'drzwi: klik klamki'), (88.8, 'drzwi: zatrzask'), (89.6, 'drzwi: zamkniecie'), (89.92, 'muzyka: wejscie 3. odcinka'),
                (95.9167, 'ciecie lab/kuchnia'), (138.333, 'smiech Agi: start')):
    rows.append(('zdarzenie', opis, t, nowy(t), None))
with open(MON + 'czasy_v12.csv', 'w', encoding='utf-8') as f:
    f.write('typ;nazwa;v11b_od_s;v12_od_s;v12_do_s;v11b_klatka;v12_klatka\n')
    for typ, n, a, b, c in rows:
        f.write(f"{typ};{n};{a:.3f};{b:.3f};{'' if c is None else format(c, '.3f')};{round(a * FPS)};{round(b * FPS)}\n")
print(open(MON + 'czasy_v12.csv', encoding='utf-8').read())
