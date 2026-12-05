#!/usr/bin/env python3
"""R03: postacie E01 z czterech stron (przod = *_sylwetka/glowny z R01, tyl, profil lewy, profil prawy) - polecenie
wlasciciela 2026-12-05 (ECHO-104). Buduje docs/produkcja/referencje/R03_postacie_4_strony_spec.json:
wszystkie zadania R01 (istniejace pliki sa pomijane przez zero_gen) + 3 nowe widoki na kazdy wariant postaci.
Wariant zablokowany w R01 (blokada != None) nie dostaje nowych widokow."""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__))
R01 = json.load(open(os.path.join(H, 'R01_postacie_E01_anime_spec.json')))
VIEWS = {
 'tyl': 'View: full-body standing view from directly BEHIND, the character turned with the back to the camera, the '
        'whole figure visible from head to toe including the shoes, centered, arms relaxed at the sides with empty hands; '
        'the back of the head, the hairstyle from behind and the back of the outfit are clearly visible; the face is not visible.',
 'profil_lewo': 'View: full-body standing view in exact side profile, the character facing the LEFT side of the image '
        '(the viewer\'s left), the whole figure visible from head to toe including the shoes, centered, arms relaxed '
        'with empty hands, calm neutral expression with the mouth closed.',
 'profil_prawo': 'View: full-body standing view in exact side profile, the character facing the RIGHT side of the image '
        '(the viewer\'s right), the whole figure visible from head to toe including the shoes, centered, arms relaxed '
        'with empty hands, calm neutral expression with the mouth closed.',
}
new = []
for t in R01:
    if not t['id'].endswith('_sylwetka') or t.get('blokada'):
        continue
    base = t['id'][:-len('_sylwetka')]
    for v, vtxt in VIEWS.items():
        p = re.sub(r'View: .*?\. Character:', vtxt + ' Character:', t['prompt_en'], count=1, flags=re.S)
        if base.startswith('MICHAL') and v == 'tyl':
            p = p.replace('no second dinosaur, ', '')
            p = p.replace('Character:', 'ON THE BACK of the yellow sweater, centered between the shoulder blades, there is '
                          'the SAME small cartoon green dinosaur wearing round glasses as on the front, the same size and '
                          'style (a matching patch). Character:', 1)
        new.append({'id': f'{base}_{v}', 'osoba': t.get('osoba'), 'wariant_wieku': t.get('wariant_wieku'), 'rola': v,
                    'prompt_en': p, 'size': t['size'], 'reference_ids': [base + '_glowny', t['id']],
                    'out_path': f'media/referencje/postacie/{base}_{v}.jpg',
                    'status_zrodla': 'R03 (ECHO-104): widok z R01 ' + t['id'] + ' (tozsamosc i stroj z obrazu glownego i sylwetki).',
                    'etap': 3, 'blokada': None})
out = [dict(t, out_path=t['out_path'].replace('media/referencje/', '')) for t in R01 + new]  # out-root = media/referencje
json.dump(out, open(os.path.join(H, 'R03_postacie_4_strony_spec.json'), 'w'), indent=1, ensure_ascii=False)
print('nowe widoki:', len(new), '| razem zadan:', len(out))
