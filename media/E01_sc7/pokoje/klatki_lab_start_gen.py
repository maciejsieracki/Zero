#!/usr/bin/env python3
"""ECHO-372/376: klatki startowe lab sc. 7 dla klipow 0:56 (UJ8-12 START) i 1:14 (UJ8-16 START). Seedream 5.5, jedno wywolanie na raz.
Uzycie: python3 -I media/E01_sc7/pokoje/klatki_lab_start_gen.py --tylko UJ8-12|UJ8-16 [--runda N] [--prompt] [--generuj]
Domyslnie dry-run (bez sieci). Limit laczny 0,30 USD (ECHO-376), max 3 rundy na klatke (ECHO-280). Autoryzacja: stala `Bearer proxy-injected`.
Wzor: klatki_kuchnia_gen.py."""
import base64, hashlib, io, json, os, sys, time
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/E01_sc7/pokoje/'
PODGLAD = TU + 'podglad/'
PRZ = 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan_klatki_lab_start.jsonl'
TEMAT = 'SEEDREAM-sc7-KLATKI-LAB-START'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_LACZNY = 0.30
MAX_RUND = 3
LIMIT_SLOW = 650
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}
PP = 'media/referencje/postacie/'
VERA, MAREK = PP + 'VERA_P2_35_glowny.jpg', PP + 'DABROWSKI_P2_41_glowny.jpg'
W1 = PRZ + 'UJ8-19_START_5.5_r2_lokalny_szare_v1.png'
W2 = TU + 'LAB_W2_gen_r1_lokalny_v1.png'
W3 = TU + 'LAB_W3_gen_r3_lokalny_v2.png'

STYL = ('STYLE: modern Japanese anime, hand-painted, soft shading, the same drawing style, colours, materials and warm night lamp lighting as the attached input images: '
        'night in a university laboratory, cream plaster walls, dark grey-brown floor. FORMAT: one single still image, landscape 16:9, full frame, no black bars. ')
VERA_T = ('VERA, an adult woman, light blond hair to the shoulders loosely pinned up at the back with a few strands by the face, dark navy almost black long-sleeved round-neck blouse, dark graphite trousers, black flat shoes, no apron, no jewellery; draw her face exactly as in the character reference image. ')
MAREK_T = ('MAREK, an adult man, short dark brown slightly tousled hair, clean-shaven, grey-olive collared shirt with a chest pocket and sleeves rolled to the elbows, black trousers, dark grey shoes; draw his face exactly as in the character reference image. ')
NEG_L = ('more than the named people, a second Vera, text, letters, numbers, watermark, door, desk, counter, table near a door, brown desk, wooden desk, lamp on a desk, extra windows, black bars, collage, split screen')

ZLEC = {
 'UJ8-12': {'refs': [VERA, W1], 'tekst': STYL +
  'FIRST FRAME OF A SIX-SECOND CLIP: a close-up of VERA from the chest up, seated, her body turned three-quarters to the right, looking to the right at someone who is out of frame, serious and quiet, lips closed, about to speak softly. '
  'She fills the left and centre of the frame; her head is large in the frame. ' + VERA_T +
  'WHAT IS BEHIND HER (this is the whole background, nothing else): plain cream plaster wall of the laboratory, softly out of focus, with a slightly darker plaster tone toward the left edge; '
  'at the right edge of the frame only the left part of the north wall chalkboard with its wooden frame and ledge, dark green, with a few white and yellow chalk lines and arrows, exactly as the board in the second attached image. '
  'The camera stands in the corner of the room by the windows beside the right end of the board and looks at Vera with the board at the right. '
  'BEHIND VERA THERE IS ONLY THE CHALKBOARD AND PLAIN WALL: no door, no desk, no counter, no cabinets, no lamp, no windows, no shelves, no furniture, no other person. EXACTLY ONE person. ',
  'neg_extra': NEG_L + ', cabinets, shelves, window, doorframe, a second person, Marek'},
 'UJ8-16': {'refs': [MAREK, VERA, W1, W2, W3], 'tekst': STYL +
  'FIRST FRAME OF A SEVEN-SECOND CLIP, medium-wide shot, camera locked off at standing eye height in the south-east corner looking north-west. ' + MAREK_T + VERA_T +
  'EXACTLY TWO people, each appears ONCE, nobody close to the camera. '
  'MAREK stands in the middle-left of the frame on the floor in front of the chalkboard wall, body turned to the right in three-quarter view, looking down at a stack of loose papers that he squares with both hands in front of his waist, calm and businesslike. '
  'VERA sits farther away at the back on a wooden chair near the window wall, small and slightly out of focus, her hands in her lap, looking at him. '
  'ROOM (copy exactly from the attached wall images): on the LEFT the north wall with the dark green chalkboard with a wooden frame, a ledge and a chalk schematic, two wooden chairs in front of it; '
  'in the BACK the east wall with two large windows onto the night city and a small wooden table with a desk lamp and papers under them; '
  'on the RIGHT, at the corner, the south wall with ONE plain wooden door and bare cream plaster beside it, the floor in front of the door is completely EMPTY. '
  'The grey laboratory counter with a lamp is on the west wall, which is behind the camera and is not in the picture. '
  'THERE IS NO DESK, NO COUNTER AND NO TABLE NEAR THE DOOR AND NO FURNITURE ON THE DOOR WALL. ',
  'neg_extra': NEG_L + ', furniture touching the door wall, grey counter, cabinets with drawers'},
}
def sha(p): return hashlib.sha256(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
def main(a):
    if '--tylko' not in a: print('ODMOWA: podaj --tylko UJ8-12|UJ8-16'); return 2
    i = a[a.index('--tylko') + 1]
    if i not in ZLEC: print('ODMOWA: nieznana klatka'); return 2
    z = ZLEC[i]; pr = z['tekst'] + ' AVOID (must not appear): ' + z['neg_extra'] + '.'
    rjp = os.path.join(REPO, REJESTR); rj = json.load(open(rjp, encoding='utf-8'))
    pref = f'LAB_{i}_START_gen_'
    wpisy = [w for w in rj['wpisy'] if w.get('temat') == TEMAT]
    wydano = round(sum(w.get('usd', 0) for w in wpisy), 6)
    zrobione = sum(1 for w in wpisy if w['id'].startswith(pref) and w.get('status') in ('ok', 'blad'))
    runda = int(a[a.index('--runda') + 1]) if '--runda' in a else zrobione + 1
    wpis = f'{pref}r{runda}'; plik = TU + wpis + '.png'; prev = PODGLAD + wpis + '.png'
    refs = [os.environ.get('LABSTART_' + i.replace('-', '') + '_R' + str(n + 1)) or r for n, r in enumerate(z['refs'])]
    k = round(M55['obraz'] + M55['wejscie'] * len(refs), 6)
    print(f'== {i} {plik} refs {len(refs)} prompt {len(pr.split())} slow; koszt {k} USD; wydano dotad {wydano}/{LIMIT_LACZNY}; runda {runda}/{MAX_RUND}')
    if '--prompt' in a: print(pr); print('REFS:', refs)
    if runda > MAX_RUND: print('STOP (ECHO-280): wyczerpane rundy'); return 4
    if wydano + k > LIMIT_LACZNY + 1e-9: print('ODMOWA: przekroczenie limitu lacznego'); return 2
    if len(pr.split()) > LIMIT_SLOW: print('ODMOWA slowa'); return 2
    for r in refs:
        if not os.path.exists(os.path.join(REPO, r)): print('ODMOWA: brak referencji', r); return 2
    if '--generuj' not in a: print('DRY-RUN: bez wywolania'); return 0
    out = os.path.join(REPO, plik)
    if os.path.exists(out) or any(w['id'] == wpis for w in rj['wpisy']): print('ODMOWA: juz istnieje'); return 2
    import urllib.request
    from PIL import Image
    def kod(r):
        im = Image.open(os.path.join(REPO, r)).convert('RGB'); im.thumbnail((1920, 1920))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=92)
        return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    body = {'model': M55['model'], 'prompt': pr, 'size': SIZE, 'response_format': 'b64_json', 'watermark': False, 'output_format': 'png', 'image': [kod(r) for r in refs]}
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
         'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': plik, 'wejscia': len(refs), 'uwaga': 'ECHO-372/376; kwota wg cennika, nie wg rachunku dostawcy'}
    rj['wpisy'].append(w)
    with open(rjp, 'w', encoding='utf-8') as f: json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
    with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'czas': w['czas'], 'id': wpis, 'model': M55['model'], 'size': SIZE, 'refs': refs, 'slowa': len(pr.split()),
                            'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k, 'usage': r.get('usage'), 'sek': round(time.time() - t0, 1),
                            'plik': plik, 'sha256': w['sha256']}, ensure_ascii=False) + '\n')
    print(plik, w['sha256'][:16], f'{k:.3f} USD')
    return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
