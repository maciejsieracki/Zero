#!/usr/bin/env python3
"""ECHO-366/367 (P18 = A): LAB W3 runda r3 (ostatnia z 3), jedno wywolanie platne, limit 0,10 USD. Wzor: klatki_scian_LAB_gen.py (stale i wpis rejestru te same).
Uzycie: python3 -I klatki_scian_LAB_W3_r3_gen.py [--prompt] [--generuj]   Domyslnie dry-run (bez sieci). Autoryzacja: stala `Bearer proxy-injected`."""
import base64, hashlib, importlib.util, json, os, sys, time
AQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'klatki_scian_LAB_gen.py')
sp = importlib.util.spec_from_file_location('klatki_gen', AQ); G = importlib.util.module_from_spec(sp); sp.loader.exec_module(G)
REPO, TU, PODGLAD = G.REPO, G.TU, G.PODGLAD
WPIS = 'LAB_W3_gen_r3'; LIMIT_R3 = 0.10
REFS = [TU + 'LAB_W3_gen_r2.png', TU + 'LAB_W4_gen_r1_lokalny_v1.png']
PROMPT = (G.PLAN + G.STYL.replace('cream plaster walls with a muted olive-green lower band', 'cream plaster walls') +
 'CAMERA LOOKS AT WALL W3 (south wall), standing in the room near the north wall. '
 'Image 1 shows this wall W3: keep the door, its handle side, the window on the left, the floor and the light exactly as in image 1. '
 'Image 2 shows wall W4 with its GREY laboratory counter: use it only for the colour and shape of the counter end. '
 'LEFT EDGE: a narrow strip of the east wall W2 (one window with a sill, olive-green lower band under the sill). '
 'W3 CONTAINS (IS): one plain wooden door with a handle on its right side seen from the room and hinges on its left side, set a little to the left of the centre of the frame, '
 'a small light switch beside it, plain cream plaster all the way down to a dark skirting board, bare empty floor in front of the door. '
 'RIGHT EDGE: the corner of W3 and W4. Between the door and the corner the W3 wall is plain cream plaster. '
 'A narrow strip of the west wall W4 is visible at the right edge: cream plaster down to the skirting, and in front of it the END of the long GREY laboratory counter '
 '(pale grey worktop, grey drawer and cabinet fronts, grey metal backsplash), exactly the grey of image 2, cut by the right edge of the frame. '
 'The counter end stands against W4, NOT against W3: no furniture touches the door wall. '
 'W3 DOES NOT HAVE (NOT): no desk, no table, no brown furniture, no wooden desk, no wooden cabinets, no chalkboard, no lamp on this wall, no chairs, no people. '
 'The strip of W4 and the counter end contain no brown or wooden parts at all, no lamp and no papers. ')
NEGA = G.NEG + ', brown desk, wooden desk, brown cabinets, wooden furniture, desk lamp, table, chairs, seated people, blackboard, chalkboard, furniture near the door'
def main(a):
    pr = PROMPT + ' AVOID (must not appear): ' + NEGA + '.'
    k = round(G.M55['obraz'] + G.M55['wejscie'] * len(REFS), 6)
    rjp = os.path.join(REPO, G.REJESTR); rj = json.load(open(rjp, encoding='utf-8'))
    wpisy = [w for w in rj['wpisy'] if w.get('temat') == G.TEMAT]
    wydano = round(sum(w.get('usd', 0) for w in wpisy), 6)
    print(f'== W3 r3/3 refs {len(REFS)} prompt {len(pr.split())} slow; koszt {k} USD (limit {LIMIT_R3}); wydano dotad {wydano}/{G.LIMIT_LACZNY}')
    if '--prompt' in a: print(pr)
    if k > LIMIT_R3 + 1e-9 or wydano + k > G.LIMIT_LACZNY + 1e-9: print('ODMOWA: limit'); return 2
    if len(pr.split()) > G.LIMIT_SLOW: print('ODMOWA slowa'); return 2
    if any(w['id'] == WPIS for w in rj['wpisy']): print('ODMOWA: r3 juz wykonana'); return 2
    for r in REFS:
        if not os.path.exists(os.path.join(REPO, r)): print('ODMOWA: brak referencji', r); return 2
    if '--generuj' not in a: print('DRY-RUN: bez wywolania'); return 0
    plik = TU + WPIS + '.png'; prev = PODGLAD + WPIS + '.png'; out = os.path.join(REPO, plik)
    if os.path.exists(out): print('ODMOWA: plik istnieje'); return 2
    import urllib.request
    img = [('data:image/png;base64,' + base64.b64encode(open(os.path.join(REPO, r), 'rb').read()).decode()) for r in REFS]
    body = {'model': G.M55['model'], 'prompt': pr, 'size': G.SIZE, 'response_format': 'b64_json', 'watermark': False, 'output_format': 'png', 'image': img}
    req = urllib.request.Request(G.ENDPOINT, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'Authorization': G.AUTH})
    t0 = time.time()
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
        dane = base64.b64decode(r['data'][0]['b64_json'])
        if dane[:4] != b'\x89PNG': raise ValueError('odpowiedz nie jest PNG')
    except Exception as e:
        info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
        print(f'PRZERWANO: {type(e).__name__} {info}')
        rj['wpisy'].append({'id': WPIS, 'model': G.M55['model'], 'temat': G.TEMAT, 'runda': 3, 'status': 'blad', 'blad': type(e).__name__, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'),
                            'usd': 0.0, 'plik': None, 'uwaga': 'koszt nieznany; 0 USD w sumie rejestru'})
        json.dump(rj, open(rjp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        return 5
    with open(out, 'xb') as f: f.write(dane)
    with open(os.path.join(REPO, prev), 'xb') as f: f.write(dane)
    h = hashlib.sha256(dane).hexdigest()
    w = {'id': WPIS, 'model': G.M55['model'], 'temat': G.TEMAT, 'tryb': 'od_nowa_z_referencjami', 'status': 'ok', 'runda': 3, 'sha256': h, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'),
         'usd': k, 'plik': plik, 'wejscia': len(REFS), 'uwaga': 'ECHO-366/367 r3 po EVAL; kwota wg cennika, nie wg rachunku dostawcy'}
    rj['wpisy'].append(w)
    with open(rjp, 'w', encoding='utf-8') as f: json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
    with open(os.path.join(REPO, G.LOG), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'czas': w['czas'], 'id': WPIS, 'model': G.M55['model'], 'size': G.SIZE, 'refs': REFS, 'slowa': len(pr.split()), 'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(),
                            'usd': k, 'usage': r.get('usage'), 'sek': round(time.time() - t0, 1), 'plik': plik, 'sha256': h}, ensure_ascii=False) + '\n')
    print(plik, h[:16], f'{k:.3f} USD')
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
