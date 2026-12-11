#!/usr/bin/env python3
"""ECHO-366/367 (P18 = A): klatki referencyjne scian laboratorium sceny 7, BEZ postaci. Seedream 5.5, jedna sciana na wywolanie.
Uzycie: python3 -I klatki_scian_LAB_gen.py --tylko W4 [--runda N] [--prompt] [--generuj]
Domyslnie dry-run (bez sieci). Limit laczny 0,36 USD, max 3 rundy na klatke (ECHO-280). Autoryzacja: stala `Bearer proxy-injected`."""
import base64, hashlib, json, os, sys, time
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/E01_sc7/pokoje/'
PODGLAD = TU + 'podglad/'
PRZ = 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan_klatki_scian.jsonl'
TEMAT = 'SEEDREAM-sc7-KLATKI-SCIAN-LAB'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_LACZNY = 0.36
MAX_RUND = 3
LIMIT_SLOW = 650
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}
R19 = PRZ + 'UJ8-19_START_5.5_r2_lokalny.png'
R11 = PRZ + 'UJ8-11_START_5.5_r2.png'

PLAN = ('ROOM PLAN (top view, north at the top, one rectangular university laboratory at night, walls numbered clockwise): '
        'W1 north wall = green chalkboard with a wooden frame and a ledge, two wooden chairs in front of it; '
        'W2 east wall = two large windows onto a night city, a small wooden table with a desk lamp in front of the windows; '
        'W3 south wall = one plain wooden door, nothing else; '
        'W4 west wall = one continuous grey laboratory counter with drawers, grey cabinets, a desk lamp and loose papers on it. ')
STYL = ('STYLE: modern Japanese anime background art, hand-painted, soft shading, the same drawing style, colours and lighting as the attached input image; '
        'night, warm lamp light, cream plaster walls with a muted olive-green lower band, dark grey-brown floor. '
        'FORMAT: one single still image, landscape 16:9, full frame, no black bars. '
        'FRAMING: a wide establishing view from the far side of the room, camera at standing eye height; the named main wall fills the centre of the frame, '
        'and the frame also catches a narrow strip of the neighbouring wall on the left edge and a narrow strip of the neighbouring wall on the right edge so the corners are visible. '
        'The room is EMPTY: no people at all. ')
NEG = ('any person, figure, silhouette, face, hands, text, letters, numbers, watermark, extra furniture, extra doors, extra windows, extra chalkboards, '
       'black bars, collage, split screen')

ZLEC = {
 'W4': {'refs': [R19], 'tekst': PLAN + STYL +
  'CAMERA LOOKS AT WALL W4 (west wall), standing in the room near the east wall; on the left edge a strip of the south wall W3 (plain plaster, no door in the strip), '
  'on the right edge a strip of the north wall W1 (plain plaster). '
  'W4 CONTAINS (IS): one grey laboratory counter running continuously along the whole wall, pale grey worktop, grey drawer units and grey cabinets under it, '
  'a bent-arm desk lamp with a warm glow standing on the counter, a few loose sheets of paper next to the lamp, a plain plaster wall above the counter with a small wall socket strip; '
  'the counter is one unbroken piece with no gap. '
  'W4 DOES NOT HAVE (NOT): no door, no window, no chalkboard, no wooden desk, no chairs, no brown cabinets. '
  'The chalkboard and the chairs of the attached image belong to another wall and must not appear here; take from the attached image only the drawing style, the lamp design and the paper. ',
  'neg_extra': 'door, window, chalkboard, blackboard, brown cabinets, wooden desk, chairs'},
 'W2': {'refs': [R19], 'tekst': PLAN + STYL +
  'CAMERA LOOKS AT WALL W2 (east wall), standing in the room near the west wall; on the left edge a strip of the north wall W1 (plain plaster), '
  'on the right edge a strip of the south wall W3 (plain plaster, the side of one plain wooden door may show at the very corner). '
  'W2 CONTAINS (IS): two large multi-pane windows side by side with a wide window sill, a dark night city outside with a few warm lit windows, '
  'in front of the windows a small plain wooden table with a desk lamp with a warm glow and a few loose papers on it; plain cream plaster with an olive-green lower band. '
  'W2 DOES NOT HAVE (NOT): no door in the middle of the wall, no chalkboard, no grey counter, no cabinets. ',
  'neg_extra': 'door in the middle, chalkboard, grey counter, cabinets'},
 'W3': {'refs': [R11], 'tekst': PLAN + STYL +
  'CAMERA LOOKS AT WALL W3 (south wall), standing in the room near the north wall; on the left edge a strip of the east wall W2 (window and sill), '
  'on the right edge a strip of the west wall W4 (the end of the grey counter with a lamp). '
  'W3 CONTAINS (IS): one plain wooden door with a handle, set a little to the left of the centre of the frame, a light switch on the wall beside it, plain plaster and a dark skirting board, bare floor. '
  'W3 DOES NOT HAVE (NOT): no desk, no table, no chalkboard, no lamp on this wall, no cabinets, no windows on this wall, no chairs, no people. '
  'The attached image shows this same wall W3 with two seated people: repaint that wall exactly (same door, same switch, same window strip on the left, same desk-edge and lamp strip on the right) but REMOVE both people and both chairs; the floor in front of the door is empty. The door is the dominant feature of the frame; there is no chalkboard anywhere in this image. ',
  'neg_extra': 'desk in the centre, table, chalkboard, blackboard, cabinets, chairs, seated people'},
}
def sha(p): return hashlib.sha256(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
def buduj(z): return z['tekst'] + ' AVOID (must not appear): ' + NEG + ', ' + z['neg_extra'] + '.'
def koszt(z): return round(M55['obraz'] + M55['wejscie'] * len(z['refs']), 6)
def main(a):
    if '--tylko' not in a: print('ODMOWA: podaj --tylko W4|W2|W3 (jedna sciana naraz)'); return 2
    i = a[a.index('--tylko') + 1]
    if i not in ZLEC: print('ODMOWA: nieznana sciana'); return 2
    z = ZLEC[i]; pr = buduj(z); k = koszt(z)
    rjp = os.path.join(REPO, REJESTR)
    rj = json.load(open(rjp, encoding='utf-8'))
    wpisy = [w for w in rj['wpisy'] if w.get('temat') == TEMAT]
    wydano = round(sum(w.get('usd', 0) for w in wpisy), 6)
    zrobione = sum(1 for w in wpisy if w['id'].startswith(f'LAB_{i}_gen_') and w.get('status') == 'ok' or w['id'].startswith(f'LAB_{i}_gen_') and w.get('status') == 'blad')
    runda = int(a[a.index('--runda') + 1]) if '--runda' in a else zrobione + 1
    wpis = f'LAB_{i}_gen_r{runda}'
    plik = TU + wpis + '.png'; prev = PODGLAD + wpis + '.png'
    print(f'== {i} {plik} refs {len(z["refs"])} prompt {len(pr.split())} slow; koszt {k} USD; wydano dotad {wydano}; runda {runda}/{MAX_RUND}')
    if '--prompt' in a: print(pr)
    if runda > MAX_RUND: print('STOP (ECHO-280): wyczerpane rundy'); return 4
    if wydano + k > LIMIT_LACZNY + 1e-9: print('ODMOWA: przekroczenie limitu lacznego'); return 2
    if len(pr.split()) > LIMIT_SLOW: print('ODMOWA slowa'); return 2
    for r in z['refs']:
        if not os.path.exists(os.path.join(REPO, r)): print('ODMOWA: brak referencji', r); return 2
    if '--generuj' not in a: print('DRY-RUN: bez wywolania'); return 0
    out = os.path.join(REPO, plik)
    if os.path.exists(out) or any(w['id'] == wpis for w in rj['wpisy']): print('ODMOWA: juz istnieje'); return 2
    import urllib.request
    img = [('data:image/png;base64,' + base64.b64encode(open(os.path.join(REPO, r), 'rb').read()).decode()) for r in z['refs']]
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
        json.dump(rj, open(rjp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        return 5
    with open(out, 'xb') as f: f.write(dane)
    with open(os.path.join(REPO, prev), 'xb') as f: f.write(dane)
    w = {'id': wpis, 'model': M55['model'], 'temat': TEMAT, 'tryb': 'od_nowa_z_referencjami', 'status': 'ok', 'runda': runda, 'sha256': sha(plik),
         'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': plik, 'wejscia': len(z['refs']), 'uwaga': 'ECHO-366/367; kwota wg cennika, nie wg rachunku dostawcy'}
    rj['wpisy'].append(w)
    with open(rjp, 'w', encoding='utf-8') as f: json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
    with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'czas': w['czas'], 'id': wpis, 'model': M55['model'], 'size': SIZE, 'refs': z['refs'], 'slowa': len(pr.split()),
                            'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k, 'usage': r.get('usage'), 'sek': round(time.time() - t0, 1),
                            'plik': plik, 'sha256': w['sha256']}, ensure_ascii=False) + '\n')
    print(plik, w['sha256'][:16], f'{k:.3f} USD')
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
