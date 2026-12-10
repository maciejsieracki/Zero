#!/usr/bin/env python3
"""Fala 0, RUNDA 2 (zlecenie SEEDREAM-sc9-sc10-FALA0): K1 v2, K2 v2, K3 v2 (Seedream 5.5), po jednej probie, nowe pliki _v2.
Blok negatywny z briefu jest OBOWIAZKOWY w prompcie (brak = odmowa). Limit rundy 0,25 USD, fala 0 lacznie 0,60 USD.
Uzycie: python3 -I media/grafika_seedream/E01_sc9_sc10/fala0_r2.py [--generuj --limit-usd 0.25 --tylko K1]
Autoryzacja: stala `Bearer proxy-injected`.
"""
import base64, hashlib, json, os, re, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
TEMAT = 'SEEDREAM-sc9-sc10-FALA0'
BRIEF = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_FALI = 0.60      # zlecenie
LIMIT_RUNDY = 0.25
LIMIT_LACZNY = 7.0     # ECHO-254
LIMIT_SLOW = 650       # jak w zlecenia_seedream_G.py
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}
FLASH = {'model': 'dola-seedream-5-0-flash-260915', 'obraz': 0.018, 'wejscie': 0.0}
M10 = 'media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png'
HD = 'media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_'
K1_OUT = TU + 'E01_SC10_BAZA_kuchnia_wieczor_KA_v1.png'
K3_OUT = TU + 'E01_SC10_BAZA_kuchnia_noc_KA_v1.png'

# RUNDA 2: K1 v2, K2 v2 (bez K1 v1 i bez K1 v2 jako referencji), K3 v2 (wejscie K1 v2 tylko gdy K1 v2 = kandydat).
# Opisy zalacznikow skrocone, powtorzenia w briefie przyciete, zeby blok negatywny z briefu miescil sie w 650 slowach.
# Nie dodaje sie zadnych detali wygladu spoza karty i arkusza (ECHO-245).
STYL_A = ('the same drawing style as the attached STYL frames and the attached input images', 'the same drawing style as the attached input images')
K1V2 = TU + 'E01_SC10_BAZA_kuchnia_wieczor_KA_v2.png'
ZLECENIA = [
    {'id': 'K1', 'blok': 'Blok K1', 'model': M55, 'refs': [M10, HD + 'UJ8-22_start_1920x1080.png'],
     'zalaczniki': 'IMAGES: 1 = M10_mirrored.png (kitchen, mirrored); 2 = scene-7 frame UJ8-22 (room, colour, light only).',
     'podst': [STYL_A,
               ('the same kitchen as in the attached scene-7 frames UJ8-22, UJ8-26 and UJ8-30;', 'the same kitchen as image 2;'),
               ('TASK: redraw the attached kitchen image M10_mirrored.png (already mirrored — use as is) as the evening version of the same kitchen, the same camera, furniture, materials and drawing style; match the stove wall, shelf, refrigerator, wall hanging and picture to the attached scene-7 frames UJ8-22, UJ8-26 and UJ8-30 (use those frames only for the room). Evening light. The floor along the back wall between the refrigerator and the doorway is clear wooden floor.',
                'TASK: redraw image 1 as its evening version, the same camera, furniture and style; match the stove wall, shelf, refrigerator, wall hanging and picture to image 2. The back wall between the refrigerator and the doorway has bare wooden floor in front of it, nothing standing there.'),
               ('Along the back wall, between the refrigerator and the doorway, the wooden floor is clear and open. ', ''),
               ('(the attached kitchen image M10_mirrored.png, already mirrored — use as is; ', '('),
               ('the same direction and height as the attached kitchen image M10_mirrored.png: ', 'the same direction and height as image 1: '),
               ('RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer\'s left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.',
                'RULES: an empty scene; the space near the camera is clear; frame-left / frame-right are the viewer\'s left and right; signs and labels show plain unmarked texture; static camera, crisp focus.')],
     'out': K1V2},
    {'id': 'K2', 'blok': 'Blok K2', 'model': M55, 'refs': [M10, HD + 'UJ8-30_start_1920x1080.png'],
     'poczatek': 'CAMERA KC, from the table side looking toward the stove, exactly the framing of image 2 (scene-7 frame UJ8-30): the stove with the pot and the kettle at the frame-left, the shelf above it, the counter with drawers, the refrigerator in the middle, the red wall hanging and the small landscape picture at the frame-right. ',
     'zalaczniki': 'IMAGES: 1 = M10_mirrored.png (kitchen, mirrored, room only; its camera is NOT used); 2 = scene-7 frame UJ8-30 (the camera and framing to copy).',
     'podst': [STYL_A,
               ('the same kitchen as in the attached scene-7 frames UJ8-22 and UJ8-30, and as in the attached base image K1 from this chat;', 'the same kitchen as images 1 and 2;'),
               ('the same framing family as the attached scene-7 frames UJ8-22 and UJ8-30:', 'the framing of image 2:'),
               ('TASK: the same kitchen and the same evening light as the attached base image K1, seen from camera KC with the framing of the attached scene-7 frames UJ8-22 and UJ8-30 (use those frames only for the room).',
                'TASK: the same kitchen in evening light, seen from camera KC with the framing of image 2.'),
               ('(the attached kitchen image M10_mirrored.png, already mirrored — use as is; ', '('),
               ('RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer\'s left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.',
                'RULES: an empty scene; the space near the camera is clear; frame-left / frame-right are the viewer\'s left and right; signs and labels show plain unmarked texture; static camera, crisp focus.')],
     'out': TU + 'E01_SC10_BAZA_kuchnia_wieczor_KC_v2.png'},
    {'id': 'K3', 'blok': 'Blok K3', 'model': M55, 'refs': [K1V2, M10, HD + 'UJ8-26_start_1920x1080.png'],
     'zalaczniki': 'IMAGES: 1 = base image K1 v2 (the same kitchen, evening); 2 = M10_mirrored.png (mirrored); 3 = scene-7 frame UJ8-26 (room, colour, light only).',
     'podst': [STYL_A,
               ('the kitchen ceiling lamp dimmed to a low warm glow; the window is black with scattered city lights;', 'the kitchen ceiling lamp is a small dim glow, the room is much darker than in image 1, deep shadows in the corners; the window is black with scattered city lights;'),
               ('the same kitchen as in the attached base image K1 from this chat;', 'the same kitchen as in image 1;'),
               ('(the attached kitchen image M10_mirrored.png, already mirrored — use as is; ', '('),
               ('the same direction and height as the attached kitchen image M10_mirrored.png: ', 'the same direction and height as image 2: '),
               ('as the attached base image K1, now late at night: the ceiling lamp dimmed, the window black with scattered city lights.',
                'as image 1, now late at night: the lamp only a small dim glow, the room clearly darker, the window black with scattered city lights. Folded cloths lie on the dresser shelves as in image 2.'),
               ('RULES: an empty scene: the whole frame shows only the place and its objects; the space near the camera is clear; sides given as frame-left / frame-right (the viewer\'s left and right); solid furniture and doors; papers, book spines, signs and labels show plain unmarked texture; static camera, crisp focus.',
                'RULES: an empty scene; the space near the camera is clear; frame-left / frame-right are the viewer\'s left and right; signs and labels show plain unmarked texture; static camera, crisp focus.')],
     'dodaj_negatyw': 'bright lamp, strong light, daylight',
     'out': TU + 'E01_SC10_BAZA_kuchnia_noc_KA_v2.png'},
]


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def prompt_z_briefu(blok):
    t = open(os.path.join(REPO, BRIEF), encoding='utf-8').read()
    i = t.index('#### ' + blok + ' ') if ('#### ' + blok + ' ') in t else t.index('#### ' + blok)
    seg = t[i:i + 14000]
    p = re.search(r'Prompt — (?:obraz bazowy|klatka startowa):\n```text\n(.*?)\n```', seg, re.S).group(1)
    n = re.search(r'Negative prompt:\n```text\n(.*?)\n```', seg, re.S).group(1)
    return p.strip(), n.strip()


def buduj(z):
    p, n = prompt_z_briefu(z['blok'])
    for a, b in z['podst']:
        if p.count(a) != 1:
            raise ValueError(f'{z["id"]}: fragment do podstawienia nie wystepuje dokladnie raz: {a[:60]}')
        p = p.replace(a, b)
    pelny = z['zalaczniki'] + ' ' + z.get('poczatek', '') + p
    if z.get('dodaj_negatyw'):
        n = n + ', ' + z['dodaj_negatyw']
    z['negatyw_dopisany'] = True
    z['negatyw_tekst'] = n
    return pelny + ' AVOID (must not appear): ' + n + '.'


def koszt(z):
    m = z['model']
    return round(m['obraz'] + m['wejscie'] * len(z['refs']), 6)


def rejestr():
    with open(os.path.join(REPO, REJESTR), encoding='utf-8') as f:
        r = json.load(f)
    return r, round(sum(w.get('usd', 0) for w in r['wpisy']), 6)


def arg(a, n):
    return a[a.index(n) + 1] if n in a and a.index(n) + 1 < len(a) else None


def dry(zl):
    suma = 0
    for z in zl:
        pr = buduj(z)
        k = koszt(z)
        suma += k
        print(f'== {z["id"]}  model {z["model"]["model"]}  wyjscie {z["out"]}')
        for i, r in enumerate(z['refs'], 1):
            ex = os.path.exists(os.path.join(REPO, r))
            print(f'   ref {i}: {r}  {"istnieje" if ex else "OCZEKUJE (wynik wczesniejszej bazy)"}  {sha(r)[:16] if ex else ""}')
        print(f'   prompt: {len(pr.split())} slow (limit {LIMIT_SLOW}), {len(pr)} znakow, negatyw z briefu dopisany: {z["negatyw_dopisany"]}; koszt {k:.3f} USD; size {SIZE}')
    rj, wyd = rejestr()
    print(f'Suma planowana {suma:.3f} USD (limit fali {LIMIT_FALI}); rejestr dotad {wyd:.3f} USD; po fali {wyd + suma:.3f} z {LIMIT_LACZNY}')
    return suma


def main(a):
    tylko = [x for x in (arg(a, '--tylko') or '').split(',') if x]
    zl = [z for z in ZLECENIA if not tylko or z['id'] in tylko]
    if '--generuj' not in a:
        dry(zl)
        return 0
    try:
        lim = float(arg(a, '--limit-usd') or 0)
    except ValueError:
        lim = 0
    if lim <= 0 or not tylko or lim > LIMIT_RUNDY + 1e-9:
        print('ODMOWA: --generuj wymaga --limit-usd N (0 < N <= 0.25) i --tylko ID[,ID]. Nic nie wyslano.')
        return 2
    rj, wyd = rejestr()
    suma = sum(koszt(z) for z in zl)
    uzyte = sum(w['usd'] for w in rj['wpisy'] if w.get('temat') == TEMAT)
    r2 = sum(w['usd'] for w in rj['wpisy'] if w.get('temat') == TEMAT and str(w.get('id', '')).endswith('_v2'))
    if r2 + suma > LIMIT_RUNDY + 1e-9 or suma > lim + 1e-9 or uzyte + suma > LIMIT_FALI + 1e-9 or wyd + suma > LIMIT_LACZNY + 1e-9:
        print(f'ODMOWA: szacunek {suma:.3f} (fala dotad {uzyte:.3f}, rejestr {wyd:.3f}) przekracza limit. Nic nie wyslano.')
        return 3
    import urllib.request
    for z in zl:
        pr = buduj(z)
        if len(pr.split()) > LIMIT_SLOW:
            print(f'ODMOWA: prompt {z["id"]} ma {len(pr.split())} slow. Nic nie wyslano.')
            return 2
        brak = [r for r in z['refs'] if not os.path.exists(os.path.join(REPO, r))]
        if brak:
            print(f'ODMOWA: brak referencji {brak} (poprzednia baza nie powstala). Zatrzymano.')
            return 2
        out = os.path.join(REPO, z['out'])
        if os.path.exists(out):
            print(f'ODMOWA: {z["out"]} juz istnieje (nie nadpisuje). Zatrzymano.')
            return 2
        if any(w.get('id') == z['id'] + '_v2' and w.get('temat') == TEMAT for w in rj['wpisy']):
            print(f'ODMOWA: {z["id"]} ma juz wpis w rejestrze fali 0; ponowienie platne tylko jawnie. Zatrzymano.')
            return 2
        img = []
        for r in z['refs']:
            with open(os.path.join(REPO, r), 'rb') as f:
                raw = f.read()
            mime = 'png' if raw[:4] == b'\x89PNG' else 'jpeg'
            img.append(f'data:image/{mime};base64,' + base64.b64encode(raw).decode())
        body = {'model': z['model']['model'], 'prompt': pr, 'size': SIZE, 'response_format': 'b64_json',
                'watermark': False, 'output_format': 'png', 'image': img}
        req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': AUTH})
        t0 = time.time()
        try:   # jedna proba na obraz, bez ponawiania
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            dane = base64.b64decode(r['data'][0]['b64_json'])
            if dane[:4] != b'\x89PNG':
                raise ValueError('odpowiedz nie jest PNG')
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
            print(f'PRZERWANO na {z["id"]}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            rj['wpisy'].append({'id': z['id'] + '_v2', 'model': z['model']['model'], 'temat': TEMAT, 'status': 'blad',
                                'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                                'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                                'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
            with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
                json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
            return 5
        with open(out, 'xb') as f:
            f.write(dane)
        k = koszt(z)
        wpis = {'id': z['id'] + '_v2', 'model': z['model']['model'], 'temat': TEMAT, 'tryb': 'od_nowa', 'status': 'ok',
                'sha256': sha(z['out']), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': z['out'],
                'wejscia': len(z['refs']), 'uwaga': 'kwota wg cennika (obraz + wejscia), nie wg rachunku dostawcy'}
        rj['wpisy'].append(wpis)
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'czas': wpis['czas'], 'id': z['id'] + '_v2', 'runda': 2, 'model': z['model']['model'], 'size': SIZE,
                                'refs': [{'plik': r2, 'sha256': sha(r2)} for r2 in z['refs']], 'slowa': len(pr.split()), 'negatyw_dopisany': z['negatyw_dopisany'],
                                'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k,
                                'usage': r.get('usage'), 'sek': round(time.time() - t0, 1), 'plik': z['out'],
                                'sha256': wpis['sha256']}, ensure_ascii=False) + '\n')
        print(z['out'], wpis['sha256'], f'{k:.3f} USD')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except ValueError as e:
        print(f'ODMOWA: {e}. Nic nie wyslano.')
        sys.exit(2)
