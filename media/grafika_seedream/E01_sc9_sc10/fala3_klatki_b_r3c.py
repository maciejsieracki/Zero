#!/usr/bin/env python3
"""Fala 3, partia B, runda 3c (SEEDREAM-sc9-sc10-FALA3-KLATKI-B): UJ11-14 v3 (3/3, ostatnia) wg poprawki Evaluatora z EVAL_FALA3B_UJ11-14_r2.md (ECHO-275, Q108 = B):
wiek jak w referencji (ok. 49, gladsza skora, mniej zmarszczek), bez rosliny na parapecie. Metoda jak r2: wycinek K1 + referencje VERA_P3_49; jedna Vera, wzrok w dol, usta zamkniete, rozmyte tlo.
Jedna proba, plik nowy (_v3). Limit 0,10 USD, razem 7 USD. Po wywolaniu STOP.
Uzycie:
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala3_klatki_b_r3c.py   (dry-run)
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala3_klatki_b_r3c.py --generuj --limit-usd 0.10
Autoryzacja: stala `Bearer proxy-injected`.
"""
import base64, hashlib, json, os, re, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
RP = TU + 'ref_pochodne/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
TEMAT = 'SEEDREAM-sc9-sc10-FALA3-KLATKI-B'
RUNDA = 'F3B-r3c'
B10 = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_RUNDY = 0.10
LIMIT_LACZNY = 7.0
LIMIT_SLOW = 650
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008, 'nazwa': '5.5'}
MP = 'media/referencje/postacie/'
K1 = TU + 'E01_SC10_BAZA_kuchnia_wieczor_KA_v2.png'
K3 = TU + 'E01_SC10_BAZA_kuchnia_noc_KA_v2.png'
AP = [MP + 'AGA_P3_19_glowny.jpg', MP + 'AGA_P3_19_3_4_lewo.jpg']
VP = [MP + 'VERA_P3_49_glowny.jpg', MP + 'VERA_P3_49_3_4_prawo.jpg']
DP = [MP + 'DABROWSKI_P3_55_glowny.jpg', MP + 'DABROWSKI_P3_55_3_4_lewo.jpg']
DOPISEK_NEG = ', wrinkles, deep nasolabial folds, visible neck tendons, aged, old woman, hollow cheeks, plant, potted plant, flowers, greenery on the windowsill, second Vera, second Aga, second Marek, mirrored copy of a person, reflection of a person, wide shot, full room view, extra plate, extra pot, extra chair'

LENS = {
    'UJ11-12': ('85mm lens look, shallow depth of field, close-up from slightly above eye level (looking slightly down on Vera)', 'close-up'),
    'UJ11-13': ('50mm lens look, medium close shot from the waist up, camera slightly below eye level', 'medium close'),
    'UJ11-14': ('100mm lens look, very shallow depth of field, extreme close-up of the face, eye level', 'extreme close-up'),
    'UJ11-15': ('35mm lens look, medium two-shot with the camera low at table-top height, static', 'medium two-shot'),
    'UJ11-17': ('85mm lens look, shallow depth of field, close-up at eye level', 'close-up'),
    'UJ11-19': ('50mm lens look, medium close shot from the waist up, camera lower than eye level', 'medium close'),
    'UJ11-21': ('85mm lens look, shallow depth of field, close-up at eye level', 'close-up'),
    'UJ11-23': ('35mm lens look, medium shot from the knees up, static camera', 'medium'),
}
CHAIRS = ('The table has exactly THREE complete wooden chairs as in image 1; the BACK chair is the one in front of the tall wooden dresser, the other chairs stay empty. ')
ROOM = {
    'UJ11-12': ('THE KITCHEN: image 1 is a tight crop of the real kitchen and it IS the framing of this shot: keep its crop, its dresser, window with net curtain, round wooden table and back chair, its colours and warm lamp light; '
                'the room continues beyond its edges, nothing is added. No stove, no pot, no plate, no fork: the table top is bare except for exactly ONE white mug held by Vera. ' + CHAIRS +
                'CAMERA: {lens}; behind Vera the dresser and the window, softly out of focus. '),
    'UJ11-13': ('THE KITCHEN: image 1 is a tight crop of the real kitchen and it IS the framing of this shot: keep its crop, its back wall with the picture, the light switch and the open doorway to the hallway (far door CLOSED), the round wooden table and chairs, its colours and warm lamp light; '
                'the room continues beyond its edges, nothing is added. No stove and no pot in the frame. On the table in front of Aga exactly ONE plate of soup, nothing else. ' + CHAIRS.replace('the other chairs stay empty', 'Aga sits on the LEFT chair, the other chairs stay empty') +
                'CAMERA: {lens}; behind Aga the back wall with the doorway, softly out of focus. '),
    'UJ11-14': ('THE KITCHEN: image 1 is a tight crop of the real kitchen and it IS the framing of this shot: keep its dresser and window with net curtain, its colours and warm lamp light; '
                'nothing else is added; no other furniture, no dishes in the frame; no plant on the windowsill, only what image 1 shows. '
                'CAMERA: {lens}; behind Vera only the dresser and the window, softly out of focus. '),
    'UJ11-15': ('THE KITCHEN: image 1 is a crop of the real kitchen and it IS the framing of this shot: keep its crop, the round wooden table with its three complete wooden chairs (Aga on the LEFT chair, Vera on the BACK chair in front of the dresser, the front-right chair stays empty), the dresser and the doorway, its colours and warm lamp light; '
                'the room continues beyond its edges. No stove in the frame, no second pot, no other dishes: on the table exactly ONE cream pot with exactly ONE ladle on a trivet in the centre, exactly ONE plate of soup in front of Aga, exactly ONE white mug in front of Vera, exactly ONE folded dish towel. '
                'CAMERA: {lens}. '),
    'UJ11-17': ('THE KITCHEN: image 1 is a tight crop of the real night kitchen and it IS the framing of this shot: keep its crop, its dresser, the round wooden table (bare) and the back chair, its dim warm light and dark colours; '
                'the room continues beyond its edges, nothing is added. ' + CHAIRS +
                'CAMERA: {lens}; behind Vera the dresser in the dim night light, softly out of focus. '),
    'UJ11-19': ('THE KITCHEN: image 1 is a tight crop of the real night kitchen and it IS the framing of this shot: keep its crop, its dresser, the BARE round wooden table, the left chair and the back chair, its dim warm light and dark colours; '
                'the room continues beyond its edges, nothing is added; nothing on the table. ' + CHAIRS +
                'CAMERA: {lens}; behind Vera the dresser, softly out of focus. '),
    'UJ11-21': ('THE KITCHEN: image 1 is a tight crop of the real night kitchen and it IS the framing of this shot: keep its crop, the sink counter, the tap, the BLACK window with scattered city lights, the net curtain and the dark side curtain, its dim warm light; '
                'the room continues beyond its edges, nothing is added. '
                'CAMERA: {lens}; behind Marek the black window with city lights, softly out of focus. '),
    'UJ11-23': ('THE KITCHEN: image 1 is a crop of the real night kitchen and it IS the framing of this shot: keep its crop, the BARE round wooden table, the left chair at frame-left with clear floor beyond it, the back chair and the dresser, its dim warm light and dark colours; '
                'the room continues beyond its edges, nothing is added; nothing on the table. ' + CHAIRS +
                'The left chair stays EMPTY and Vera sits ONLY on the back chair; no additional chair at the frame edge. '
                'CAMERA: {lens}. '),
}
CHARS15 = ("CHARACTERS: Aga, Vera's grown-up daughter, a young woman (same face as images 2-3): soft jaw, large dark-brown eyes, small straight nose; "
           "dark-brown chin-length bob with a side parting; loose taupe crew-neck sweater, blue jeans, white sneakers. "
           "And Vera, a middle-aged woman (same face as images 4-5): tall, angular face, high cheekbones, pale blue-grey eyes, firm thin mouth, fair skin, bare natural face; "
           "light-blond hair with grey strands pinned up in a neat low bun; black tailored blazer over a cream blouse with a round neckline, black trousers, black flats.")
# id, wycinek (zrodlo, box x0,y0,x1,y1), refs twarzy, opis postaci w prefiksie
F = [
    ('UJ11-12', (K1, (1400, 520, 2280, 1015)), VP, 'Vera'),
    ('UJ11-13', (K1, (940, 460, 1900, 1000)), AP, 'Aga'),
    ('UJ11-14', (K1, (1500, 470, 2220, 875)), VP, 'Vera'),
    ('UJ11-15', (K1, (1232, 520, 2240, 1087)), AP + VP, 'Aga+Vera'),
    ('UJ11-17', (K3, (1400, 500, 2280, 995)), VP, 'Vera'),
    ('UJ11-19', (K3, (1290, 560, 2250, 1100)), VP, 'Vera'),
    ('UJ11-21', (K3, (1840, 430, 2544, 826)), DP, 'Marek'),
    ('UJ11-23', (K3, (1200, 560, 2208, 1127)), VP, 'Vera'),
]
F = [f for f in F if f[0] == 'UJ11-14']
ZLECENIA = []
for uj, (src, box), faces, kto in F:
    ZLECENIA.append({'id': uj, 'plik': TU + f'E01_SC10_{uj}_start_v3.png', 'src': src, 'box': box,
                     'wycinek': RP + f'{uj}_wycinek_{"K1" if src == K1 else "K3"}_r3c.png', 'face': faces, 'kto': kto, 'model': M55})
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
    # blok kuchnia + kamera
    i = p.index('THE KITCHEN (')
    j = p.index('CHARACTERS: ', i)
    p = p[:i] + ROOM[uj].format(lens=LENS[uj][0]) + p[j:]
    p = p.replace('fine lines at the eyes, ', '')
    p = p.replace('Vera, a middle-aged woman', 'Vera, a woman of about 49, same age as the reference, smoother skin, fewer wrinkles, a relaxed youthful-for-her-age face, full cheeks')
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
    zlozone = pref + p + ' AVOID (must not appear): ' + n + DOPISEK_NEG + '.'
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
        print('ODMOWA: --generuj wymaga --limit-usd N (0 < N <= 0.10). Nic nie wyslano.')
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
        if any(w.get('id') == z['id'] + '_START_v3' and w.get('status') == 'ok' for w in rj['wpisy']):
            print(f'ODMOWA: {z["id"]} ma juz wpis v2 w rejestrze. Nic nie wyslano.')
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
        wid = z['id'] + '_START_v3'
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
        wpis = {'id': wid, 'model': z['model']['model'], 'temat': TEMAT, 'runda': RUNDA, 'tryb': 'od_nowa_z_wycinkiem', 'status': 'ok',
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
