#!/usr/bin/env python3
"""Fala 3, partia B, runda 3b (SEEDREAM-sc9-sc10-FALA3-KLATKI-B): UJ11-11 v3 (3/3, ostatnia) wg poprawki Evaluatora z EVAL r2: zlew z biala miska pod oknem po prawej jak w K1, bez kuchenki, ciasny plan od pasa, rozmyte tlo.
Metoda jak r3: lokalny wycinek K1 (tym razem z oknem i zlewem, bez kuchenki), twarz z referencji, exactly ONE. Jedna proba, plik nowy (_v3). Limit 0,15 USD, razem 7 USD. Po wywolaniu STOP.
Uzycie:
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala3_klatki_b_r3b.py                       (dry-run)
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala3_klatki_b_r3b.py --generuj --limit-usd 0.15
Autoryzacja: stala `Bearer proxy-injected`.
"""
import base64, hashlib, json, os, re, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
RP = TU + 'ref_pochodne/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
TEMAT = 'SEEDREAM-sc9-sc10-FALA3-KLATKI-B'
RUNDA = 'F3B-r3b'
B10 = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_RUNDY = 0.15
LIMIT_LACZNY = 7.0
LIMIT_SLOW = 650
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008, 'nazwa': '5.5'}
MP = 'media/referencje/postacie/'
K1 = TU + 'E01_SC10_BAZA_kuchnia_wieczor_KA_v2.png'
K3 = TU + 'E01_SC10_BAZA_kuchnia_noc_KA_v2.png'
AP = [MP + 'AGA_P3_19_glowny.jpg', MP + 'AGA_P3_19_3_4_lewo.jpg']
VP = [MP + 'VERA_P3_49_glowny.jpg', MP + 'VERA_P3_49_3_4_prawo.jpg']
DP = [MP + 'DABROWSKI_P3_55_glowny.jpg', MP + 'DABROWSKI_P3_55_3_4_lewo.jpg']
NEG_DOP = {
    'UJ11-11': ', stove on the right, stove, oven, burners, wide view, sharp background, second spoon, spoon in hand, oval table, second Aga, mirrored copy of a person, reflection of a person, extra plate, extra pot',
    'UJ11-22': ', stove, hands in frame, wide shot, full room view, sharp background, standing, second Vera, mirrored copy of a person, reflection of a person',
    'UJ11-15': ', Vera looking at Aga, Vera raising the mug, mug at the lips, Vera drinking, Vera looking up, second Vera, second Aga, mirrored copy of a person, reflection of a person, extra plate, extra pot, extra chair',
    'UJ11-17': ', second Vera, second head, figure in the background, dark silhouette, stranger, reflection of a person, mirrored copy of a person, wide shot, full room view, table in frame',
    'UJ11-21': ', hand reaching for the tap, hand on the tap, stranger hand, grey sleeve at the frame edge, extra arm, second Marek, second person, figure at the edge, brown shape at the edge, wide shot, standing sideways',
    'UJ11-23': ', Vera looking into the camera, frontal face, eyes toward the viewer, second Vera, mirrored copy of a person, reflection of a person, wide shot, extra chair at the frame edge',
}

LENS = {
    'UJ11-11': ('85mm lens look, shallow depth of field, tight medium shot cut at Aga\'s waist, camera close to the table at sitting height', 'medium shot'),
    'UJ11-22': ('100mm lens look, very shallow depth of field, tight head-and-shoulders close-up, camera slightly above eye level', 'close-up'),
    'UJ11-15': ('35mm lens look, medium two-shot, camera low at table-top height, static', 'medium two-shot'),
    'UJ11-17': ('100mm lens look, very shallow depth of field, tight close-up at eye level', 'close-up'),
    'UJ11-21': ('100mm lens look, very shallow depth of field, tight close-up at eye level', 'close-up'),
    'UJ11-23': ('50mm lens look, medium shot from the knees up, static camera', 'medium shot'),
}
CHAIRS = ('The table has exactly THREE complete wooden chairs as in image 1; the BACK chair is the one in front of the tall wooden dresser. ')
ROOM = {
    'UJ11-11': ('THE KITCHEN: image 1 is a crop of the real kitchen and it IS the framing of this shot: keep its crop exactly: the edge of the cream refrigerator at the far left, the round red wall hanging, the small picture, the open doorway, the tall dresser, the ROUND wooden table with its chairs, and on the RIGHT the sink counter under the window with a white basin and a tap, the net curtain and the dark curtain, its colours and warm lamp light; '
                'Sink under the window with a white basin on the right counter, exactly as in image 1; no stove, no oven and no burners anywhere in frame. The room continues beyond its edges, nothing is added or moved. On the round table, exactly ONE cream pot on a trivet in the centre with exactly ONE ladle standing in it, exactly ONE dish towel, exactly ONE white mug at the back place, and Aga\'s EMPTY deep plate at the left place with one spoon lying beside the plate. No second pot. '
                'CAMERA: {lens}; Aga fills the left half of the frame; the wall, refrigerator, dresser and sink behind her are softly out of focus. '),
    'UJ11-22': ('THE KITCHEN: image 1 is a tight crop of the night kitchen and gives only the colours and the light: yellowish wall, dark dresser, dim warm lamp glow; the background behind Vera is strongly out of focus, only warm blurred shapes and a soft glow of the ceiling lamp. '
                'No stove, no table, no hands in the frame. '
                'CAMERA: {lens}. '),
    'UJ11-15': ('THE KITCHEN: image 1 is a crop of the real kitchen and it IS the framing of this shot: keep its crop, the round wooden table with its three complete wooden chairs (Aga on the LEFT chair, Vera on the BACK chair in front of the dresser), the dresser and the doorway, its colours and warm lamp light; '
                'the room continues beyond its edges. No stove in the frame, no second pot: on the table exactly ONE cream pot with exactly ONE ladle on a trivet in the centre, exactly ONE plate of soup in front of Aga, exactly ONE white mug in front of Vera, exactly ONE folded dish towel. '
                'CAMERA: {lens}. '),
    'UJ11-17': ('THE KITCHEN: image 1 is a very tight crop of the real night kitchen and it IS the framing of this shot: only the tall dark dresser and the wall behind the chair, its dim warm light and dark colours; '
                'the room continues beyond its edges, nothing is added; no table, no other chair, nobody else. '
                'CAMERA: {lens}; behind Vera only the dresser in the dim night light, strongly out of focus. '),
    'UJ11-21': ('THE KITCHEN: image 1 is a tight crop of the real night kitchen and it IS the framing of this shot: keep its crop, the sink counter, the BLACK window with scattered city lights, the net curtain and the dark side curtain, its dim warm light; '
                'the room continues beyond its edges, nothing is added; nobody else and no other hands in the frame. '
                'CAMERA: {lens}; behind Marek the black window with city lights and the tap behind his shoulder, softly out of focus. '),
    'UJ11-23': ('THE KITCHEN: image 1 is a crop of the real night kitchen and it IS the framing of this shot: keep its crop, the BARE round wooden table, the back chair and the dresser, its dim warm light and dark colours; '
                'the room continues beyond its edges, nothing is added; nothing on the table. ' + CHAIRS +
                'Vera sits ONLY on the back chair; no additional chair at the frame edge. '
                'CAMERA: {lens}. '),
}
SHOT3 = {
    'UJ11-11': 'SHOT (START FRAME): tight medium shot cut at Aga\'s waist, camera close, Aga alone in the left half of the frame, at the round table, seated on the left chair, looking down into the pot. Her RIGHT hand holds the handle of the ladle that stands inside the pot, ready to ladle; her left hand rests on the table; no spoon in her hand; her plate is still empty.',
    'UJ11-22': 'SHOT (START FRAME): tight head-and-shoulders close-up of Vera alone, face filling about 40% of the frame height, seated, shoulders square to the camera, head upright, eyes looking slightly frame-RIGHT (past the camera, at Marek, off-frame), a still face.',
    'UJ11-15': 'SHOT (START FRAME): medium two-shot at the table. Frame-LEFT: Aga on the left chair, in profile, looking frame-RIGHT at her mother, exactly ONE spoon in her RIGHT hand above her full plate of soup. Frame-RIGHT: Vera on the back chair, a 3/4 view, her head bowed, her eyes cast DOWN at the mug and NOT looking at Aga, both hands flat around the white mug that STANDS on the table, the mug never lifted. The cream pot with exactly ONE ladle stands on the trivet in the centre, exactly ONE dish towel folded next to it.',
    'UJ11-17': 'SHOT (START FRAME): tight close-up of Vera alone, seated, a 3/4 view, her face turned to frame-RIGHT, eyes looking at the right edge of the frame (at Marek\'s back, off-frame) and NOT at the viewer, calm dry eyes, a single head.',
    'UJ11-21': 'SHOT (START FRAME): tight close-up of Marek alone, head and shoulders, standing with his back against the sink counter (leaning on it, facing the room), a 3/4 view, his face turned to frame-LEFT, looking at Vera off-frame, quiet and honest; he does not reach for the tap and no hand is visible.',
    'UJ11-23': 'SHOT (START FRAME): medium shot of Vera alone from the knees up, seated on the back chair in front of the dresser, both hands flat on the bare table top, her head turned in clear 3/4 to frame-RIGHT, eyes directed at the right edge of the frame (at Marek, off-frame), NOT at the camera. The back chair is complete, pushed in.',
}
CHARS15 = ("CHARACTERS: Aga, Vera's grown-up daughter, a young woman (same face as images 2-3): soft jaw, large dark-brown eyes, small straight nose; "
           "dark-brown chin-length bob with a side parting; loose taupe crew-neck sweater, blue jeans, white sneakers. "
           "And Vera, a middle-aged woman (same face as images 4-5): tall, angular face, high cheekbones, pale blue-grey eyes, firm thin mouth, fair skin, bare natural face; "
           "light-blond hair with grey strands pinned up in a neat low bun; black tailored blazer over a cream blouse with a round neckline, black trousers, black flats.")
# id, wersja, wycinek (zrodlo, box x0,y0,x1,y1), refs twarzy, opis postaci
F = [
    ('UJ11-11', 3, (K1, (780, 380, 2480, 1336)), AP, 'Aga'),
    ('UJ11-22', 2, (K3, (1500, 440, 2200, 834)), VP, 'Vera'),
    ('UJ11-15', 3, (K1, (1290, 560, 2150, 1044)), AP + VP, 'Aga+Vera'),
    ('UJ11-17', 3, (K3, (1560, 470, 2160, 808)), VP, 'Vera'),
    ('UJ11-21', 3, (K3, (1900, 470, 2480, 796)), DP, 'Marek'),
    ('UJ11-23', 3, (K3, (1400, 500, 2240, 972)), VP, 'Vera'),
]
F = [f for f in F if f[0] == 'UJ11-11']
ZLECENIA = []
for uj, wer, (src, box), faces, kto in F:
    ZLECENIA.append({'id': uj, 'wer': wer, 'plik': TU + f'E01_SC10_{uj}_start_v{wer}.png', 'src': src, 'box': box,
                     'wycinek': RP + f'{uj}_wycinek_{"K1" if src == K1 else "K3"}_r3b.png', 'face': faces, 'kto': kto, 'model': M55})
for z in ZLECENIA:
    z['refs'] = [z['wycinek']] + z['face']


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def wytnij(z):
    """Lokalny wycinek K1/K3 -> 2560x1440 (Lanczos), 0 USD."""
    from PIL import Image
    im = Image.open(os.path.join(REPO, z['src'])).convert('RGB')
    x0, y0, x1, y1 = z['box']
    c = im.crop(z['box']).resize((2560, 1440), Image.LANCZOS)
    c.save(os.path.join(REPO, z['wycinek']))
    return (x1 - x0, y1 - y0)


def z_briefu(uj):
    t = open(os.path.join(REPO, B10), encoding='utf-8').read()
    m = re.search(r'^#### Blok \d+ — [^\n]*?' + re.escape(uj) + r'(?![\w-])[^\n]*$', t, re.M)
    e = t.find('\n#### ', m.end())
    seg = t[m.start():e if e > 0 else len(t)]
    p = re.search(r'```text\n(.*?)\n```', seg, re.S).group(1).strip()
    n = re.search(r'Negative prompt:\n```text\n(.*?)\n```', seg, re.S).group(1).strip()
    return p, n


def buduj(z):
    p, n = z_briefu(z['id'])
    uj = z['id']
    ws = 'K1 (evening)' if z['src'] == K1 else 'K3 (night)'
    # prefiks obrazow
    if z['kto'] == 'Aga+Vera':
        pref = ('IMAGES: 1 = crop of the base kitchen ' + ws + ', the exact framing of this shot (keep it); 3 faces follow: 2-3 = Aga (identity: face, hair, not their pose), 4-5 = Vera (identity: face, hair, not their pose); ')
    else:
        pref = ('IMAGES: 1 = crop of the base kitchen ' + ws + ', the exact framing of this shot (keep it); 2-3 = ' + z['kto'] + ' (identity: face, hair, not their pose or framing); ')
    p = re.sub(r'^STYLE: ', 'STYLE: ', p)
    p = p.replace('the same drawing style as the attached STYL frames and the attached input images', 'the same drawing style as image 1')
    p = p.replace('1920x1080 pixels, RGB, ', '')
    p = p.replace('the attached Marek P3 images', 'images 2-3').replace('the attached Vera images', 'images 2-3').replace('the attached Aga images', 'images 2-3')
    p = p.replace('the attached Vera P3 images', 'images 2-3').replace('the attached Aga P3 images', 'images 2-3')
    if uj == 'UJ11-15':   # krotsze opisy postaci (twarze z referencji), bo dwoje postaci przekracza limit slow
        a = p.index('CHARACTERS: ')
        b = p.index(' SHOT')
        p = p[:a] + CHARS15 + p[b:]
    # SHOT wg poprawek r3
    a0 = p.index('SHOT (START FRAME): ')
    b0 = p.index(' RULES:', a0)
    p = p[:a0] + SHOT3[uj] + p[b0:]
    # blok kuchnia + kamera
    i = p.index('THE KITCHEN (')
    j = p.index('CHARACTERS: ', i)
    p = p[:i] + ROOM[uj].format(lens=LENS[uj][0]) + p[j:]
    # jawnie jedna postac
    nazwa = {'Vera': 'Vera', 'Aga': 'Aga', 'Marek': 'Marek'}.get(z['kto'])
    if nazwa:
        p = p.replace('RULES: EXACTLY ONE person in the whole frame, appearing ONCE;',
                      f'RULES: exactly ONE {nazwa} in the whole frame, a single figure, no second copy of her/him, no reflection, nobody in the background, the {LENS[uj][1]} fills the frame;')
        if nazwa == 'Marek':
            p = p.replace('her/him', 'him')
        else:
            p = p.replace('her/him', 'her')
    else:
        p = p.replace('RULES: EXACTLY TWO people in the whole frame, each appearing ONCE;',
                      'RULES: exactly ONE Aga and exactly ONE Vera, exactly TWO people in the whole frame, no third figure, no second copy of either, no reflection;')
    p = p.replace('CAMERA KA, LOW: the same direction as the wide KA view, at table-top height, close to the table: the round table across the frame, the doorway and the dresser behind it. ', '')
    zlozone = pref + p + ' AVOID (must not appear): ' + n + NEG_DOP[uj] + '.'
    z['negatyw_tekst'] = n
    return zlozone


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
        rozm = wytnij(z)
        pr = buduj(z)
        k = koszt(z)
        suma += k
        print(f'== {z["id"]}  {z["model"]["nazwa"]}  wyjscie {z["plik"]}')
        print(f'   wycinek {z["wycinek"]} z {os.path.basename(z["src"])} box {z["box"]} ({rozm[0]}x{rozm[1]}, proporcja {rozm[0]/rozm[1]:.3f}) -> 2560x1440')
        for i, r in enumerate(z['refs'], 1):
            ex = os.path.exists(os.path.join(REPO, r))
            print(f'   ref {i}: {r}  {"istnieje " + sha(r)[:12] if ex else "BRAK"}')
        print(f'   prompt: {len(pr.split())} slow (limit {LIMIT_SLOW}); negatyw z briefu {len(z["negatyw_tekst"].split())} slow, pelny w prompcie: {("AVOID (must not appear): " + z["negatyw_tekst"]) in pr}; koszt {k:.3f} USD; size {SIZE}')
    rj, wyd = rejestr()
    print(f'Suma planowana {suma:.3f} USD (limit rundy {LIMIT_RUNDY}); rejestr dotad {wyd:.3f} USD; po rundzie {wyd + suma:.3f} z {LIMIT_LACZNY}')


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
    if lim <= 0 or lim > LIMIT_RUNDY + 1e-9:
        print('ODMOWA: --generuj wymaga --limit-usd N (0 < N <= 0.15). Nic nie wyslano.')
        return 2
    rj, wyd = rejestr()
    suma = sum(koszt(z) for z in zl)
    uzyte = sum(w['usd'] for w in rj['wpisy'] if w.get('runda') == RUNDA)
    if uzyte + suma > lim + 1e-9 or wyd + suma > LIMIT_LACZNY + 1e-9:
        print(f'ODMOWA: szacunek {suma:.3f} (runda dotad {uzyte:.3f}, rejestr {wyd:.3f}) przekracza limit {lim}. Nic nie wyslano.')
        return 3
    for z in zl:
        wytnij(z)
        pr = buduj(z)
        if len(pr.split()) > LIMIT_SLOW:
            print(f'ODMOWA: prompt {z["id"]} ma {len(pr.split())} slow. Nic nie wyslano.')
            return 2
        brak = [r for r in z['refs'] if not os.path.exists(os.path.join(REPO, r))]
        if brak:
            print(f'ODMOWA: brak referencji {brak} ({z["id"]}). Nic nie wyslano.')
            return 2
        if os.path.exists(os.path.join(REPO, z['plik'])):
            print(f'ODMOWA: {z["plik"]} juz istnieje (nie nadpisuje). Nic nie wyslano.')
            return 2
        if any(w.get('id') == z['id'] + f'_START_v{z["wer"]}' and w.get('status') == 'ok' for w in rj['wpisy']):
            print(f'ODMOWA: {z["id"]} ma juz wpis tej wersji w rejestrze. Nic nie wyslano.')
            return 2
    import urllib.request
    bledy = 0
    wydane = 0.0
    for z in zl:
        if uzyte + wydane + koszt(z) > lim + 1e-9:
            print(f'STOP: limit rundy {lim} (wydane {uzyte + wydane:.3f}); {z["id"]} i dalsze pominiete.')
            break
        pr = buduj(z)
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
        wid = z['id'] + f'_START_v{z["wer"]}'
        try:   # jedna proba na klatke, bez ponawiania
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            dane = base64.b64decode(r['data'][0]['b64_json'])
            if dane[:4] != b'\x89PNG':
                raise ValueError('odpowiedz nie jest PNG')
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
            print(f'BLAD {z["id"]}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            rj['wpisy'].append({'id': wid, 'model': z['model']['model'], 'temat': TEMAT, 'runda': RUNDA, 'status': 'blad',
                                'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                                'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                                'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
            with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
                json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
            bledy += 1
            if bledy >= 3:
                print('PRZERWANO: 3 bledy.')
                return 5
            continue
        with open(os.path.join(REPO, z['plik']), 'xb') as f:
            f.write(dane)
        k = koszt(z)
        wydane += k
        wpis = {'id': wid, 'model': z['model']['model'], 'temat': TEMAT, 'runda': RUNDA, 'tryb': 'od_nowa_z_wycinkiem_r3', 'status': 'ok',
                'sha256': sha(z['plik']), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': z['plik'],
                'wejscia': len(z['refs']), 'uwaga': 'kwota wg cennika (obraz + wejscia), nie wg rachunku dostawcy'}
        rj['wpisy'].append(wpis)
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'czas': wpis['czas'], 'id': wid, 'runda': RUNDA, 'model': z['model']['model'], 'size': SIZE,
                                'refs': [{'plik': r2, 'sha256': sha(r2)} for r2 in z['refs']], 'wycinek_box': list(z['box']),
                                'slowa': len(pr.split()), 'negatyw_dopisany': True,
                                'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k,
                                'usage': r.get('usage'), 'sek': round(time.time() - t0, 1), 'plik': z['plik'],
                                'sha256': wpis['sha256']}, ensure_ascii=False) + '\n')
        print(z['plik'], wpis['sha256'][:16], f'{k:.3f} USD (razem {wydane:.3f})', flush=True)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, AttributeError) as e:
        print(f'ODMOWA: {e}. Nic nie wyslano.')
        sys.exit(2)
