#!/usr/bin/env python3
"""ECHO-372: klatki referencyjne scian kuchni sceny 7 (W1, W2, W4, BEZ postaci) i klatki startowe UJ8-24, UJ8-28. Seedream 5.5, jedno wywolanie na raz.
Uzycie: python3 -I klatki_kuchnia_gen.py --tylko W1|W2|W4|UJ8-24|UJ8-28 [--runda N] [--prompt] [--generuj]
Domyslnie dry-run (bez sieci). Limit laczny 0,50 USD, max 3 rundy na klatke (ECHO-280). Autoryzacja: stala `Bearer proxy-injected`.
Wzor: klatki_scian_LAB_gen.py."""
import base64, hashlib, io, json, os, sys, time
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/E01_sc7/pokoje/'
PODGLAD = TU + 'podglad/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan_klatki_kuchnia.jsonl'
TEMAT = 'SEEDREAM-sc7-KLATKI-KUCHNIA'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_LACZNY = 0.50
MAX_RUND = 3
LIMIT_SLOW = 650
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}
M10 = 'media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png'
CROP = {w: PODGLAD + f'KUCHNIA_{w}.png' for w in ('W1', 'W2', 'W4')}
PP = 'media/referencje/postacie/'
VERA, MAREK, AGA = PP + 'VERA_P2_35_glowny.jpg', PP + 'DABROWSKI_P2_41_glowny.jpg', PP + 'AGA_P2_mala_glowny.png'
DOMYSLNE = {'W1': TU + 'KUCHNIA_W1_gen_r2.png', 'W2': TU + 'KUCHNIA_W2_gen_r1.png', 'W4': TU + 'KUCHNIA_W4_gen_r1.png'}  # wersje podane do oceny
def wallf(w, r): return TU + f'KUCHNIA_{w}_gen_r{r}.png'

PLAN = ('ROOM PLAN (top view, one rectangular old apartment kitchen in daylight, walls numbered clockwise starting from the back wall): '
        'W1 back wall = a wooden doorway frame (frame only, no door leaf) with a closed door far inside a short corridor, a tall wooden hutch with open shelves of folded linen, '
        'a cream vintage fridge with a brass handle at the corner with W4 (wicker basket and a pot on top), a round red wall hanging, a framed landscape picture, a light switch, an empty wooden child high chair with a green seat standing against the wall; '
        'W2 right wall = one window with a white sheer curtain and a dark brown drape, a white sink with a wooden cabinet under it, a steel waste bin, a round wooden table with exactly three wooden chairs in front of the wall; '
        'W4 left wall = a wooden shelf with cutting boards high up, a wooden drawer cabinet with a worktop (cutting boards, a crock of wooden spoons, a mug), an electric stove with spiral burners, a black kettle and a pot with a lid; '
        'W3 is behind the camera and is never shown. ')
STYL = ('STYLE: modern Japanese anime background art, hand-painted, soft shading, the same drawing style, colours, materials and lighting as the attached input images: '
        'warm ochre plaster walls, wooden parquet floor with a striped rug, round ceiling lamp, daylight from the window. '
        'FORMAT: one single still image, landscape 16:9, full frame, no black bars. '
        'FRAMING: a wide establishing view from the far side of the room, camera at standing eye height, locked off; the named main wall fills the centre of the frame, '
        'and the frame also catches a narrow strip of the neighbouring wall on the left edge and a narrow strip of the neighbouring wall on the right edge so the corners are visible. '
        'The room is EMPTY: no people at all. ')
NEG = ('any person, figure, silhouette, face, hands, text, letters, numbers, watermark, extra furniture, extra doors, extra windows, gas stove, range hood, wall cabinets, wall tiles, '
       'black bars, collage, split screen')

POSTACIE = ('CHARACTERS (draw exactly as in the attached character reference images, anime style matching the room): '
            'VERA, an adult woman, light blond hair to the shoulders loosely pinned up at the back with a few strands by the face, dark navy almost black long-sleeved blouse with a round neckline and sleeves pushed up slightly, dark graphite straight trousers, black flat shoes, no apron, no jewellery. '
            'MAREK, an adult man taller than Vera, short dark brown slightly tousled hair, clean-shaven, grey-olive collared shirt with a chest pocket and sleeves rolled to the elbows, black trousers, dark grey shoes. '
            'AGA, a small child with childlike proportions, straight dark brown chin-length bob with a side parting and nothing in the hair, large dark brown eyes, plain dusty-pink sweater, loose slate-blue trousers, white sneakers, no text, no bows. ')
KADR_SC = ('LOCKED-OFF CAMERA at standing eye height looks at wall W1 (back wall: doorway, hutch, fridge at the W4 corner); '
           'the left edge shows wall W4 with the stove, the kettle and the pot, the right edge shows wall W2 with the window and the sink; the table with three chairs is in the lower right. '
           'Use the attached wall reference images as the exact room: same layout, same furniture, same positions. ')
NEG_L = ('more than the named people, a second Vera, shoulder or head in the foreground, text, letters, watermark, gas stove, range hood, wall cabinets, '
         'door leaf in the doorway, extra windows, extra chairs, black bars, collage, split screen')

ZLEC = {
 'W1': {'refs': [M10, CROP['W1']], 'tekst': STYL +
  'CAMERA LOOKS AT WALL W1 (back wall), standing near the front wall. Reproduce the layout of the FIRST attached image exactly, only as a slightly wider and more distant view of the same room. '
  'LEFT TO RIGHT ALONG THE BACK WALL W1: (1) at the far left the cream vintage fridge with a brass handle standing in the corner, a wicker basket and a small pot on top of it; '
  '(2) right of the fridge a round red wall hanging, then a framed landscape picture, then a light switch; (3) in the middle a wooden doorway frame, frame only, with a closed wooden door far inside a short corridor; '
  '(4) right of the doorway the tall wooden hutch with open shelves of folded linen and drawers, standing against the wall at the corner with the right wall; '
  '(5) in front of the wall between fridge and doorway an empty wooden child high chair with a green seat. '
  'LEFT EDGE strip = left wall W4: only the edge of the worktop with the stove, a black kettle and a pot with a lid, and a cutting-board shelf high on the wall. '
  'RIGHT EDGE strip = right wall W2: only the window curtain edge with white sheer and dark brown drape and the corner of the window. '
  'The fridge is on the LEFT, the hutch is on the RIGHT, the window is on the right wall only. '
  'W1 DOES NOT HAVE (NOT): no door leaf in the doorway, no window on the back wall, no stove on the back wall, no table, no chairs except the high chair, no sink in the frame. Parquet floor with a striped rug. The room is EMPTY: no people. ',
  'neg_extra': 'round table, dining chairs, sink, hutch on the left, fridge on the right, window on the back wall'},
 'W2': {'refs': [M10, CROP['W2']], 'tekst': STYL +
  'CAMERA LOOKS AT WALL W2 (right wall), standing near the opposite left wall. Use the attached images as the exact room: same furniture, same colours, same style, only a wider and more distant view. '
  'LEFT TO RIGHT ALONG THE RIGHT WALL W2: (1) at the left end plain ochre plaster up to the corner with the back wall, NO hutch and NO cupboard on this wall; '
  '(2) one window with a white sheer curtain on its left and a dark brown drape on its right, daylight, a view of old apartment buildings and rooftops; '
  '(3) under the window a white sink with a steel tap on a wooden cabinet, a crock of wooden spoons and a soap bottle beside it; the wall above the worktop and around the sink is plain painted ochre plaster, NO wall tiles and NO tile backsplash anywhere; (4) at the right end a steel waste bin. '
  'IN FRONT OF THE WALL on the parquet: a round wooden table with a plate, a mug and a few sheets of paper, and exactly three wooden chairs around it, a patterned rug beside it. '
  'LEFT EDGE strip = back wall W1: only a very narrow strip of plain ochre plaster, nothing standing in front of it. RIGHT EDGE strip = front wall W3: plain ochre plaster only, nothing on it. '
  'W2 DOES NOT HAVE (NOT): no door, no fridge, no stove, no picture, no high chair, no second window. The room is EMPTY: no people. ',
  'neg_extra': 'door, fridge, stove, four chairs, second window, hutch, tall wooden cupboard, linen shelves, tiles, tiled backsplash'},
 'W4': {'refs': [M10, CROP['W4']], 'tekst': STYL +
  'CAMERA LOOKS AT WALL W4 (left wall), standing near the opposite right wall. Use the attached images as the exact room: same furniture, same colours, same style, only a wider and more distant view. '
  'LEFT TO RIGHT ALONG THE LEFT WALL W4: (1) at the left end a grey-black electric stove with spiral burners and a white oven door, a black kettle and a pot with a lid on the burners; '
  '(2) right of it a wooden drawer cabinet with a wooden worktop carrying cutting boards, a crock of wooden spoons and a mug; high on the wall above them a wooden shelf with cutting boards and a bowl; '
  '(3) at the right end, in the corner with the back wall, the cream vintage fridge with a brass handle, a wicker basket and a small pot on top. '
  'LEFT EDGE strip = front wall W3: plain ochre plaster only, nothing on it. RIGHT EDGE strip = back wall W1: only the round red wall hanging, the framed landscape picture and the edge of the wooden doorway frame. '
  'W4 DOES NOT HAVE (NOT): no window, no door, no gas stove, no range hood, no wall cabinets, no wall tiles, no hutch, no table. The room is EMPTY: no people. ',
  'neg_extra': 'window, door, hutch, table, chairs'},
 'UJ8-24': {'refs': [VERA, AGA, 'W1', 'W4', 'W2'], 'ludzie': True, 'tekst': STYL.split(' FRAMING:')[0] + ' ' + KADR_SC + POSTACIE +
  'EXACTLY TWO people, each appears ONCE, nobody close to the camera. FIRST FRAME OF A FOUR-SECOND CLIP: '
  'Vera stands at the stove at the left, in profile facing left, bent slightly over the pot, stirring with a wooden spoon in her RIGHT hand; the top of her head is level with the top of the fridge, she is not taller than that and her feet are on the floor in front of the stove; '
  'a little steam over the pot; the pot lid lies on the worktop. '
  'AGA stands small in the corridor at the threshold of the doorway, just left of the middle of the doorway, full body visible, one foot at the threshold, looking toward her mother, about to run; she is much smaller than the doorway. '
  'The high chair is empty against the wall, the table has papers and a mug, nobody else, Marek is not in the room. The closed door at the far end of the corridor stays closed. ',
  'neg_extra': NEG_L},
 'UJ8-28': {'refs': [VERA, MAREK, AGA, 'W1', 'W4', 'W2'], 'ludzie': True, 'tekst': STYL.split(' FRAMING:')[0] + ' ' + KADR_SC + POSTACIE +
  'EXACTLY THREE people, each appears ONCE, nobody close to the camera, no shoulder or head in the foreground. FIRST FRAME OF A SEVEN-SECOND CLIP: '
  'VERA stands at the stove at the far left, fully in frame, in profile facing left, stirring the pot with a wooden spoon in her RIGHT hand, the lid lies on the worktop, a little steam; she does not look at the others. '
  'MAREK stands in the middle of the kitchen on the parquet in front of the doorway, leaning forward slightly toward AGA, both of his hands reaching out to take her gently under the arms, looking down at her with a warm face. '
  'AGA stands in front of him facing him, looking up at him, her head at the height of his waist, hands at her sides. '
  'Marek and Aga are separate bodies with nothing overlapping, clear floor around them; the high chair is empty against the wall; the table at the lower right has papers and a mug. ',
  'neg_extra': NEG_L},
}
def sha(p): return hashlib.sha256(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
def refy(i, runda):
    """zamienia 'W1'/'W2'/'W4' na wlasna klatke sciany (ostatnia przyjeta runda z rejestru, tu: podana w KUCHNIA_SCIANA_<w>)"""
    out = []
    for r in ZLEC[i]['refs']:
        if r in ('W1', 'W2', 'W4'):
            p = os.environ.get('KUCHNIA_SCIANA_' + r) or DOMYSLNE[r]
            out.append(p)
        else: out.append(r)
    return out
def buduj(z):
    neg = z['neg_extra'] if z.get('ludzie') else NEG + ', ' + z['neg_extra']
    return z['tekst'] + ' AVOID (must not appear): ' + neg + '.'
def main(a):
    if '--tylko' not in a: print('ODMOWA: podaj --tylko W1|W2|W4|UJ8-24|UJ8-28'); return 2
    i = a[a.index('--tylko') + 1]
    if i not in ZLEC: print('ODMOWA: nieznana klatka'); return 2
    z = ZLEC[i]; pr = buduj(z)
    rjp = os.path.join(REPO, REJESTR)
    rj = json.load(open(rjp, encoding='utf-8'))
    pref = f'KUCHNIA_{i}_gen_' if i.startswith('W') else f'KUCHNIA_{i}_START_gen_'
    wpisy = [w for w in rj['wpisy'] if w.get('temat') == TEMAT]
    wydano = round(sum(w.get('usd', 0) for w in wpisy), 6)
    zrobione = sum(1 for w in wpisy if w['id'].startswith(pref) and w.get('status') in ('ok', 'blad'))
    runda = int(a[a.index('--runda') + 1]) if '--runda' in a else zrobione + 1
    wpis = f'{pref}r{runda}'
    plik = TU + wpis + '.png'; prev = PODGLAD + wpis + '.png'
    refs = refy(i, runda)
    k = round(M55['obraz'] + M55['wejscie'] * len(refs), 6)
    print(f'== {i} {plik} refs {len(refs)} prompt {len(pr.split())} slow; koszt {k} USD; wydano dotad {wydano}; runda {runda}/{MAX_RUND}')
    if '--prompt' in a: print(pr); print('REFS:', refs)
    if runda > MAX_RUND: print('STOP (ECHO-280): wyczerpane rundy'); return 4
    if wydano + k > LIMIT_LACZNY + 1e-9: print('ODMOWA: przekroczenie limitu lacznego'); return 2
    if len(pr.split()) > LIMIT_SLOW: print('ODMOWA slowa'); return 2
    for r in refs:
        if not r or not os.path.exists(os.path.join(REPO, r)): print('ODMOWA: brak referencji', r); return 2
    if '--generuj' not in a: print('DRY-RUN: bez wywolania'); return 0
    out = os.path.join(REPO, plik)
    if os.path.exists(out) or any(w['id'] == wpis for w in rj['wpisy']): print('ODMOWA: juz istnieje'); return 2
    import urllib.request
    from PIL import Image
    def kod(r):
        im = Image.open(os.path.join(REPO, r)).convert('RGB'); im.thumbnail((1920, 1920))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=92)
        return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    img = [kod(r) for r in refs]
    body = {'model': M55['model'], 'prompt': pr, 'size': SIZE, 'response_format': 'b64_json', 'watermark': False, 'output_format': 'png', 'image': img}
    req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'Authorization': AUTH})
    t0 = time.time()
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
        dane = base64.b64decode(r['data'][0]['b64_json'])
        if dane[:4] != b'\x89PNG': raise ValueError('odpowiedz nie jest PNG')
    except Exception as e:
        info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
        print(f'PRZERWANO {i}: {type(e).__name__} {info}')
        rj['wpisy'].append({'id': wpis, 'model': M55['model'], 'temat': TEMAT, 'runda': runda, 'status': 'blad', 'blad': type(e).__name__,
                            'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None, 'uwaga': 'koszt nieznany; 0 USD w sumie rejestru'})
        with open(rjp, 'w', encoding='utf-8') as f: json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        return 5
    with open(out, 'xb') as f: f.write(dane)
    with open(os.path.join(REPO, prev), 'xb') as f: f.write(dane)
    w = {'id': wpis, 'model': M55['model'], 'temat': TEMAT, 'tryb': 'od_nowa_z_referencjami', 'status': 'ok', 'runda': runda, 'sha256': sha(plik),
         'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': plik, 'wejscia': len(refs), 'uwaga': 'ECHO-372; kwota wg cennika, nie wg rachunku dostawcy'}
    rj['wpisy'].append(w)
    with open(rjp, 'w', encoding='utf-8') as f: json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
    with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'czas': w['czas'], 'id': wpis, 'model': M55['model'], 'size': SIZE, 'refs': refs, 'slowa': len(pr.split()),
                            'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k, 'usage': r.get('usage'), 'sek': round(time.time() - t0, 1),
                            'plik': plik, 'sha256': w['sha256']}, ensure_ascii=False) + '\n')
    print(plik, w['sha256'][:16], f'{k:.3f} USD')
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
