#!/usr/bin/env python3
"""Kontrola detektora mowy z pomiar_poziomow_sc0-6.py: poziom mowy T-10 v7 liczony po frazach z osi montazu
(media/wstawkaT10/montaz/T10_os_v7.json, bloki 400 ms o srodku >= 0,2 s wewnatrz frazy) zamiast detektora energii."""
import json
src = open('media/miks_kontrola/pomiar_poziomow_sc0-6.py').read().replace('\nmain()\n', '\n')
g = {'__name__': 'm'}; exec(src, g); np = g['np']
fr = json.load(open('media/wstawkaT10/montaz/T10_os_v7.json'))['frazy_mowy_s']
I, TP, L, Ms = g['ebur']('media/wstawkaT10/montaz/T10_v7_bez_muzyki.mp4'); tc = Ms[:, 0] - 0.2
m = np.zeros(len(tc), bool)
for a, b, *_ in fr: m |= (tc >= a + 0.2) & (tc <= b - 0.2)
print('T10 frazy z osi:', len(fr), 'blokow', int(m.sum()), 'mowa LUFS', g['gated'](Ms[m, 1]))
