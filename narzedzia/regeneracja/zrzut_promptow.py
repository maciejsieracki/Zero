#!/usr/bin/env python3
"""Zrzut dosłownych poleceń (promptów) i wejść dla PRZYJĘTYCH klipów scen E01 -> docs/produkcja/wideo/regeneracja/PROMPTY_sceny_N.md
Przyjęty klip = plik wideo/<ID>.mp4 bez dopisku wersji (_v1, _v2...) i spoza wideo/odrzucone.
Źródło polecenia: wideo/<ID>.meta.json (dokładnie to, co wysłano) albo, gdy go brak, spec_sceny (ostatnia wersja w pliku)."""
import json, os, re, glob, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'docs/produkcja/wideo/regeneracja')
SCENY = {0: 'spec_scena0_flash480.json', 1: 'spec_scena1_flash480.json', 2: 'spec_scena2_flash480.json',
         3: 'spec_scena3_flash480.json', 4: 'spec_scena4_flash480.json'}
def przyjete(wd):
    ids = []
    for p in sorted(glob.glob(os.path.join(wd, '*.mp4'))):
        b = os.path.basename(p)[:-4]
        if re.search(r'_v\d', b) or b.endswith('_z_glosem'):
            continue
        ids.append(b)
    return ids
for n, specf in SCENY.items():
    sd = os.path.join(ROOT, 'media', f'scena{n}')
    spec = json.load(open(os.path.join(sd, specf)))
    clips = {c['id']: c for c in spec['clips']}
    ids = przyjete(os.path.join(sd, 'wideo'))
    L = [f'# Scena {n} — dosłowne polecenia przyjętych klipów (do ponownego generowania)', '',
         f'Wygenerowane skryptem `narzedzia/regeneracja/zrzut_promptow.py` z `media/scena{n}/`. Nie edytować ręcznie — '
         'poprawki wprowadzać w specyfikacji/skrypcie budującym, potem uruchomić zrzut ponownie.', '',
         'Kolejność i wycinki montażu, poprawki i zasady: `REGENERACJA_sceny_' + str(n) + '.md`.', '']
    for i in ids:
        mp = os.path.join(sd, 'wideo', i + '.meta.json')
        c = clips.get(i)
        L.append(f'## {i}')
        if os.path.exists(mp):
            m = json.load(open(mp))
            txt = next((x.get('text') for x in m.get('params', {}).get('content', []) if x.get('type') == 'text'), '')
            imgs = [x.get('role', 'reference_image') for x in m.get('params', {}).get('content', []) if x.get('type') != 'text']
            L += [f'- Źródło: `wideo/{i}.meta.json` (dokładnie wysłane polecenie)',
                  f'- Model: {m.get("model")}, tryb: {m.get("mode")}, czas: {m.get("duration")} s, rozdzielczość: {m.get("resolution")}, styl: {m.get("style")}',
                  f'- Obrazy wejściowe (role): {", ".join(imgs) or "brak"}']
            if c:
                for k in ('first_frame', 'last_frame', 'references', 'images'):
                    if c.get(k): L.append(f'- {k}: `{c[k]}`')
        elif c:
            txt = c.get('prompt_en', '')
            if isinstance(txt, dict): txt = txt.get(c.get('style', 'ANIME'), next(iter(txt.values()), ''))
            L += [f'- Źródło: `{specf}` (brak pliku meta — wersja polecenia zapisana w specyfikacji; sprawdzić z kartą ujęcia)',
                  f'- Model: {c.get("model")}, czas: {c.get("duration_s")} s, rozdzielczość: {c.get("resolution")}, styl: {c.get("style")}']
            for k in ('first_frame', 'last_frame', 'references', 'images'):
                if c.get(k): L.append(f'- {k}: `{c[k]}`')
        else:
            txt = ''
            L.append('- BRAK polecenia w specyfikacji i pliku meta (klip spoza specyfikacji — opis w REGENERACJA_sceny_N.md)')
        L += ['', '```text', (txt or '').strip(), '```', '']
    open(os.path.join(OUT, f'PROMPTY_sceny_{n}.md'), 'w', encoding='utf-8').write('\n'.join(L))
    print(n, ids)
