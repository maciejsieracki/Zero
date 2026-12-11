#!/usr/bin/env python3
"""Obrazy wzorcowe gabinetu Very BV1-BV4 (ECHO-228, Q43 = B). Seedream 5.5, referencje najpierw.
Prompty z briefu BRIEF_GRAFIKI_E01_sc10_P3.md sek. 8 + ciaglosc pokoju z zatwierdzonych klatek gabinetu sc. 5 (sciany, listwy, podloga, drzwi, biurko, krzeslo).
Wyniki to KANDYDACI do niezaleznego Evaluatora, nie przyjecia. Pliki z numerem rundy (_rN), nigdy nie nadpisuje. Limit 3 rund na obraz (ECHO-280).
Uzycie:
  python3 -I media/grafika_seedream/E01_sc9_sc10/bv_gabinet_Very.py                                  (dry-run, 0 USD, nic nie wysyla)
  python3 -I media/grafika_seedream/E01_sc9_sc10/bv_gabinet_Very.py --generuj --tylko BV1 --runda 1 --limit-usd 0.10 [--bv1 PLIK]
Autoryzacja: stala `Bearer proxy-injected`.
"""
import base64, hashlib, json, os, re, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
TEMAT = 'SEEDREAM-sc9-sc10-BV1-4'
BRIEF = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_SLOW = 650
MAX_RUND = 3
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}
S5K1 = 'media/blokP1/referencje/zatwierdzone_klatki_S5/E01_S05_gabinet_K1_od_drzwi.jpg'
S5K2 = 'media/blokP1/referencje/zatwierdzone_klatki_S5/E01_S05_gabinet_K2_z_boku.jpg'
NAZWY = {'BV1': 'przed', 'BV2': 'w_trakcie', 'BV3': 'drzwi', 'BV4': 'z_boku'}

# Ciaglosc z zatwierdzonymi klatkami gabinetu sc. 5 (ten sam budynek wydzialu): bez okna, wiec tylko wykonczenie pokoju.
POKOJ = ('ROOM FINISH (same building and same finish as image 1): warm pale cream plaster walls, dark-brown wooden trim under the ceiling and a dark-brown skirting board, '
         'worn polished wooden plank floor, suspended acoustic ceiling tiles with a fluorescent strip light, the door is a dark-brown wooden door with a small frosted-glass panel and a dark metal lever handle in a dark-brown frame; '
         'the desk is a heavy dark-brown wooden desk with a drawer pedestal, the chair is the plain wooden slat-back chair with a woven seat. There is NO window anywhere in the room: even cold light from the ceiling fixture and the bright corridor only, no sunbeams, no sun patches on the floor. ')

DOPISY = {
    'BV1': ' The back wall is completely plain pale cream plaster with nothing on it.',
}
NEG_DOP = ', window, curtains, blackboard, green chair, sunbeams, sun patches, people, extra door, glowing window, wall colour other than pale cream'

ZLECENIA = {
    'BV1': {'refs': [S5K1, S5K2], 'poczatek': 'IMAGES: 1 and 2 = approved office of this university building (take ONLY the room finish: wall colour, trim, floor, ceiling, door, desk and chair style, and the drawing style; do NOT copy its layout, window, blackboard, bookshelf position or green chair; this new room has no window). '},
    'BV2': {'refs': ['<BV1>', S5K1], 'poczatek': 'IMAGES: 1 = BV1, the master of this room (keep the same camera, room, wall colour, furniture, door, boxes, suitcase, desk and light; change only what the task names); 2 = approved office of the same building (room finish only). '},
    'BV3': {'refs': ['<BV1>', S5K1], 'poczatek': 'IMAGES: 1 = BV1, the master of this room (keep the same room, wall colour, finish, furniture, boxes, suitcase and light; only the camera moves as the task says); 2 = approved office of the same building (room finish and door style only). '},
    'BV4': {'refs': ['<BV1>', S5K2], 'poczatek': 'IMAGES: 1 = BV1, the master of this room (keep the same room, wall colour, finish, furniture, boxes, suitcase and light; only the camera moves as the task says); 2 = approved office of the same building seen from the side (finish and door style only). '},
}


# Poprawki rund 2-3: (ID, runda) -> (refs, poczatek, dopisek zadania). Runda 2+ to edycja poprzedniej wersji (jej plik = obraz 1).
POPRAWKI = {
    ('BV1', 2): ([TU + 'E01_SC10_BV1_gabinet_Very_przed_r1.png', S5K1],
                 'IMAGES: 1 = previous version of this office (keep EVERYTHING exactly the same: camera, framing, walls, shelf, three photographs, desk, chair, box A on the desk, door, light, colours); 2 = approved office of the same building (room finish only). ',
                 ' CHANGE ONLY THIS: under the left wall there must be exactly ONE taped-shut cardboard box (the one in the front, nearest the camera) and exactly ONE closed suitcase next to it; REMOVE the second cardboard box that stands behind the suitcase against the left wall; that part of the floor and wall base becomes empty bare floor.', None),
    ('BV3', 2): ([TU + 'E01_SC10_BV2_gabinet_Very_w_trakcie_r1.png', S5K2],
                 'IMAGES: 1 = the SAME office (same furniture, finish, boxes, suitcase, wall state with ONE frame and lighter rectangles, half-empty shelf, same light) but you must draw it from a DIFFERENT camera position: do NOT repeat the framing of image 1; 2 = approved office of the same building (room finish and door style only). ',
                 None,
                 'TASK: NEW camera, turned about 90 degrees to the right compared with image 1: the camera stands inside the room near the LEFT end of the desk, at eye level, and looks to the RIGHT along the desk straight at the door in the right wall. The door now faces the camera in the middle of the frame: fully OPEN inward, its leaf resting flat against the wall beside the doorway; through the doorway, about 0.9 m wide, a bright, empty university corridor, softly out of focus. The desk runs from the near left foreground towards the door, box A at its near end, the empty wooden chair at its far end close to the door; the plain pale cream back wall fills the frame-left side. The left wall with the shelf is behind the camera and not visible. An empty office, ready for the scene.'),
    ('BV4', 2): ([TU + 'E01_SC10_BV2_gabinet_Very_w_trakcie_r1.png', S5K2],
                 'IMAGES: 1 = the SAME office (same furniture, finish, boxes, suitcase, wall state with ONE frame and lighter rectangles, half-empty shelf, same light) but you must draw it from a DIFFERENT camera position: do NOT repeat the framing of image 1; 2 = approved office of the same building seen from the side (room finish and door style only). ',
                 None,
                 'TASK: NEW camera, a diagonal view: the camera stands in the back-right part of the room, close to the right wall behind the right end of the desk, at eye level, wide lens, looking diagonally across the room towards the front-left corner. In the frame: at frame-LEFT the left wall with the bookshelf and the pale frames wall, the open box A at the left end of the desk, box B and the suitcase on the floor under the left wall; the desk in the middle seen from its end, the empty wooden chair at its right end in the middle-right; at the frame-RIGHT edge the open door in the right wall, its leaf flat against the wall; clear floor from the door to the chair. An empty office, ready for the scene.'),
}


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def prompt_z_briefu(blok):
    t = open(os.path.join(REPO, BRIEF), encoding='utf-8').read()
    i = t.index('#### Blok ' + blok + ' ')
    seg = t[i:i + 9000]
    p = re.search(r'Prompt — obraz wzorcowy:\n```text\n(.*?)\n```', seg, re.S).group(1)
    n = re.search(r'Negative prompt:\n```text\n(.*?)\n```', seg, re.S).group(1)
    return p.strip(), n.strip()


def buduj(bid, runda=1):
    p, n = prompt_z_briefu(bid)
    p = p.replace('the same drawing style as the attached STYL frames and the attached input images', 'the same drawing style as the attached input images')
    p = p.replace('the back wall is a plain, pale, smooth wall.', 'the back wall is a plain, pale cream, smooth wall.')
    k = p.index('TASK: ')
    if (bid, runda) not in POPRAWKI:   # edycja: wykonczenie pokoju niesie obraz 1
        p = p[:k] + POKOJ + p[k:]
    if bid == 'BV1':
        p = p.replace('the plain pale back wall.', 'the plain pale cream back wall with nothing on it.')
    n = n + NEG_DOP
    if (bid, runda) in POPRAWKI:
        dop, task = POPRAWKI[(bid, runda)][2], POPRAWKI[(bid, runda)][3]
        if task:
            a0, b0 = p.index('TASK: '), p.index(' RULES: ')
            p = p[:a0] + task + p[b0:]
        else:
            p = p.replace(' RULES: ', dop + ' RULES: ', 1)
            n = n + ', third cardboard box, two cardboard boxes under the left wall'
    pr = ZLECENIA[bid]['poczatek'] + p + ' AVOID (must not appear): ' + n + '.'
    return pr, n


def koszt(bid):
    return round(M55['obraz'] + M55['wejscie'] * len(ZLECENIA[bid]['refs']), 6)


def ustaw_runde(bid, runda):
    if (bid, runda) in POPRAWKI:
        ZLECENIA[bid]['refs'] = list(POPRAWKI[(bid, runda)][0])
        ZLECENIA[bid]['poczatek'] = POPRAWKI[(bid, runda)][1]


def arg(a, n):
    return a[a.index(n) + 1] if n in a and a.index(n) + 1 < len(a) else None


def wyjscie(bid, r):
    return f'{TU}E01_SC10_{bid}_gabinet_Very_{NAZWY[bid]}_r{r}.png'


def rejestr():
    with open(os.path.join(REPO, REJESTR), encoding='utf-8') as f:
        r = json.load(f)
    return r


def main(a):
    tylko = [x for x in (arg(a, '--tylko') or '').split(',') if x] or list(ZLECENIA)
    runda = int(arg(a, '--runda') or 1)
    bv1 = arg(a, '--bv1')
    if runda < 1 or runda > MAX_RUND:
        print('ODMOWA: runda poza 1..3 (ECHO-280). Nic nie wyslano.')
        return 2
    for b in tylko:
        if b not in ZLECENIA:
            print(f'ODMOWA: nieznany ID {b}. Nic nie wyslano.')
            return 2
        ustaw_runde(b, runda)
        if b != 'BV1' and bv1 and (b, runda) not in POPRAWKI:
            ZLECENIA[b]['refs'][0] = bv1
    gen = '--generuj' in a
    suma = 0
    for b in tylko:
        pr, n = buduj(b, runda)
        k = koszt(b)
        suma += k
        print(f'== {b}  wyjscie {wyjscie(b, runda)}')
        for i, r in enumerate(ZLECENIA[b]['refs'], 1):
            ex = os.path.exists(os.path.join(REPO, r))
            print(f'   ref {i}: {r}  {"istnieje " + sha(r)[:16] if ex else "OCZEKUJE (wynik BV1: --bv1 PLIK)"}')
        print(f'   prompt: {len(pr.split())} slow (limit {LIMIT_SLOW}); negatyw w prompcie: {"AVOID (must not appear): " + n in pr}; koszt {k:.3f} USD; size {SIZE}')
    if not gen:
        print(f'DRY-RUN: nic nie wyslano. Suma planowana {suma:.3f} USD.')
        return 0
    try:
        lim = float(arg(a, '--limit-usd') or 0)
    except ValueError:
        lim = 0
    if lim <= 0 or suma > lim + 1e-9 or not arg(a, '--tylko'):
        print('ODMOWA: --generuj wymaga --tylko ID i --limit-usd N >= szacunku. Nic nie wyslano.')
        return 2
    import urllib.request
    rj = rejestr()
    for b in tylko:
        pr, n = buduj(b, runda)
        if len(pr.split()) > LIMIT_SLOW:
            print(f'ODMOWA: prompt {b} ma {len(pr.split())} slow. Nic nie wyslano.')
            return 2
        z = ZLECENIA[b]
        brak = [r for r in z['refs'] if r.startswith('<') or not os.path.exists(os.path.join(REPO, r))]
        if brak:
            print(f'ODMOWA: brak referencji {brak}. Zatrzymano.')
            return 2
        out = wyjscie(b, runda)
        if os.path.exists(os.path.join(REPO, out)):
            print(f'ODMOWA: {out} juz istnieje (nie nadpisuje). Zatrzymano.')
            return 2
        wid = f'{b}_r{runda}'
        if any(w.get('id') == wid and w.get('temat') == TEMAT for w in rj['wpisy']):
            print(f'ODMOWA: {wid} ma juz wpis w rejestrze. Zatrzymano.')
            return 2
        img = []
        for r in z['refs']:
            with open(os.path.join(REPO, r), 'rb') as f:
                raw = f.read()
            mime = 'png' if raw[:4] == b'\x89PNG' else 'jpeg'
            img.append(f'data:image/{mime};base64,' + base64.b64encode(raw).decode())
        body = {'model': M55['model'], 'prompt': pr, 'size': SIZE, 'response_format': 'b64_json',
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
            print(f'PRZERWANO na {b}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            rj['wpisy'].append({'id': wid, 'model': M55['model'], 'temat': TEMAT, 'status': 'blad',
                                'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                                'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                                'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
            with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
                json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
            return 5
        with open(os.path.join(REPO, out), 'xb') as f:
            f.write(dane)
        k = koszt(b)
        h = sha(out)
        wpis = {'id': wid, 'model': M55['model'], 'temat': TEMAT, 'tryb': 'od_nowa', 'status': 'ok', 'runda': runda,
                'sha256': h, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': out,
                'wejscia': len(z['refs']), 'uwaga': 'kwota wg cennika (obraz + wejscia), nie wg rachunku dostawcy'}
        rj['wpisy'].append(wpis)
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        meta = {'id': b, 'runda': runda, 'plik': out, 'sha256': h, 'model': M55['model'], 'size': SIZE, 'czas': wpis['czas'],
                'refs': [{'plik': r2, 'sha256': sha(r2)} for r2 in z['refs']], 'slowa': len(pr.split()),
                'prompt': pr, 'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k, 'usage': r.get('usage'),
                'status': 'KANDYDAT: czeka na niezalezna ocene Evaluatora, nie przyjety'}
        with open(os.path.join(REPO, out[:-4] + '.meta.json'), 'w', encoding='utf-8') as f:
            json.dump(meta, f, ensure_ascii=False, indent=1); f.write('\n')
        with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'czas': wpis['czas'], 'id': wid, 'runda': 'BV', 'model': M55['model'], 'size': SIZE,
                                'refs': meta['refs'], 'slowa': meta['slowa'], 'negatyw_dopisany': True,
                                'prompt_sha256': meta['prompt_sha256'], 'usd': k, 'usage': r.get('usage'),
                                'sek': round(time.time() - t0, 1), 'plik': out, 'sha256': h}, ensure_ascii=False) + '\n')
        print(out, h, f'{k:.3f} USD')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, AttributeError) as e:
        print(f'ODMOWA: {e}. Nic nie wyslano.')
        sys.exit(2)
