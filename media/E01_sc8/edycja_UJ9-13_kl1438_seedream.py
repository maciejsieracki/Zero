#!/usr/bin/env python3
"""ECHO-384/386/388, etap 4: JEDNA edycja Seedream 5.5 klatki startowej UJ9-13 (kl1438): operator przy lewym biurku znika,
krzeslo puste i odsuniete jak w UJ9-14 START; reszta klatki bez zmian. Wejscie 1 = kl1438 (obraz edytowany), wejscie 2 = UJ9-14 START (uklad stanowiska).
Domyslnie DRY-RUN (bez sieci, bez zapisu, bez rejestru). Platne wywolanie tylko z --generuj, max 2 proby, limit 0,20 USD, wpis w rejestrze wydatkow.
Uzycie (z korzenia repo):  python3 -I media/E01_sc8/edycja_UJ9-13_kl1438_seedream.py [--prompt] [--generuj]"""
import base64, hashlib, io, json, os, sys, time
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
TEMAT = 'SEEDREAM-sc8-UJ9-13-KL1438-EDYCJA'
KAT = 'media/E01_sc8/klatki_koncowka/'
WE = KAT + 'UJ9-13_v8_kl1438_pierwsza_Marta.png'
SHA_WE = 'c61c2af90f488e1e20a9d84f37da3eda88a954488b69ab3a751f445003abc33c'
REF = 'media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-14_START_5.5_r1_lokalny.png'
SHA_REF = '8346eb207cfdb3456005c54d1f7619fd44dfddec2f65121990f3de752f476370'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
MODEL = 'dola-seedream-5-5-261028'
SIZE = '2560x1440'
CENA = {'obraz': 0.035, 'wejscie': 0.008}
LIMIT, MAX_PROB = 0.20, 2
PROMPT = (
 'Edit the FIRST image and return it as the same picture: modern Japanese anime background art, hand-painted, same colours, lighting, sun beams and line work. '
 'KEEP EXACTLY UNCHANGED: the camera angle and composition, the woman in the dark jacket at the right (face, hair, jacket, pose, hands, position), '
 'the big map screen, the windows, all monitors and their screens on every desk, all desks and their worktops, keyboards, papers, the black telephone at the left end of the left desk and the telephones at the far left, '
 'the cables in the floor channel, the people far in the back rows, the floor and the light. '
 'ONE CHANGE ONLY: remove the seated man in the light grey shirt at the centre-left desk completely: his head, torso, arms and legs. '
 'In his place the black office chair stands EMPTY, nobody sits in it, pushed back from the desk and turned slightly, like the empty black office chairs in the SECOND image. '
 'Behind where he sat, the two monitors, the desk worktop and its edge continue unbroken, one continuous straight desk surface; the keyboard and the paper stay on the desk; nothing new is added. '
 'The SECOND image is a reference ONLY for how an empty, pulled-out black chair at this kind of desk looks; do NOT copy its camera, its room view, its woman or its composition. '
 'There is exactly one foreground person: the woman. '
 'AVOID (must not appear): any person seated at the centre-left desk, a ghost, a shadow or an outline of the operator, a hand or an arm on the desk, '
 'cut-off or doubled monitors, a broken or doubled desk edge, blur patches, new objects, text, letters, watermark, changed face or jacket of the woman.')
DOP_R2 = (' FRAMING LOCK: the output must have exactly the same field of view and scale as the FIRST image, it is the same camera shot, do not zoom in, do not crop, do not re-frame. '
 'The woman stays small as in the first image: her head is only about one eighth of the picture width, its centre at 65 percent from the left and her head top at 10 percent from the top; '
 'her body is cut off by the bottom edge at the thighs. The centre-left desk with its two monitors stays at 30 to 55 percent from the left. Her face and hair stay as drawn in the first image.')
def sha(p): return hashlib.sha256(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
def main(a):
    rjp = os.path.join(REPO, REJESTR); rj = json.load(open(rjp, encoding='utf-8'))
    wpisy = [w for w in rj['wpisy'] if w.get('temat') == TEMAT]
    wydano = round(sum(w.get('usd', 0) for w in wpisy), 6)
    runda = len(wpisy) + 1
    k = round(CENA['obraz'] + CENA['wejscie'] * 2, 6)
    wpis = f'UJ9-13_START_kl1438_gen_r{runda}'
    plik = KAT + wpis + '.png'
    PR = PROMPT + (DOP_R2 if runda == 2 else '')
    print(f'== {wpis}: model opisowy Seedream 5.5, size {SIZE}, 2 wejscia, {len(PR.split())} slow, {k:.3f} USD, wydano w tym temacie {wydano:.3f}, proba {runda}/{MAX_PROB}, limit {LIMIT:.2f}')
    PR = PROMPT + (DOP_R2 if runda == 2 else '')
    if '--prompt' in a: print(PR)
    for p, h in ((WE, SHA_WE), (REF, SHA_REF)):
        if sha(p) != h: print('ODMOWA: SHA wejscia niezgodny', p); return 2
    print('SHA wejscia i referencji zgodne.')
    if runda > MAX_PROB: print('STOP: wyczerpane proby (max 2)'); return 4
    if wydano + k > LIMIT + 1e-9: print('ODMOWA: przekroczenie limitu 0,20 USD'); return 2
    if os.path.exists(os.path.join(REPO, plik)): print('ODMOWA: plik juz istnieje'); return 2
    if '--generuj' not in a: print('DRY-RUN: bez wywolania, bez sieci, bez zapisu'); return 0
    import urllib.request
    from PIL import Image
    def kod(r):
        im = Image.open(os.path.join(REPO, r)).convert('RGB')
        if runda == 2 and im.width < 1920: im = im.resize((1920, 1080), Image.LANCZOS)  # proba 2: wejscie 854x480 powiekszone, zeby model widzial wiecej szczegolow
        im.thumbnail((1920, 1920))
        b = io.BytesIO(); im.save(b, 'JPEG', quality=95)
        return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    body = {'model': MODEL, 'prompt': PR, 'size': SIZE, 'response_format': 'b64_json', 'watermark': False, 'output_format': 'png', 'image': [kod(WE), kod(REF)]}
    req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'Authorization': AUTH})
    t0 = time.time()
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
        dane = base64.b64decode(r['data'][0]['b64_json'])
        if dane[:4] != b'\x89PNG': raise ValueError('odpowiedz nie jest PNG')
    except Exception as e:
        info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
        print(f'PRZERWANO: {type(e).__name__} {info}')
        rj['wpisy'].append({'id': wpis, 'model': MODEL, 'temat': TEMAT, 'runda': runda, 'status': 'blad', 'blad': type(e).__name__,
                            'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None, 'uwaga': 'koszt nieznany; 0 USD w sumie rejestru'})
        json.dump(rj, open(rjp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return 5
    with open(os.path.join(REPO, plik), 'xb') as f: f.write(dane)
    w = {'id': wpis, 'model': MODEL, 'temat': TEMAT, 'tryb': 'edycja_obrazu', 'status': 'ok', 'runda': runda, 'sha256': sha(plik),
         'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': plik, 'wejscia': 2, 'uwaga': 'ECHO-384/386/388 etap 4; kwota wg cennika, nie wg rachunku dostawcy'}
    rj['wpisy'].append(w)
    with open(rjp, 'w', encoding='utf-8') as f: json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
    meta = {'wejscie': WE, 'sha256_wejscia': SHA_WE, 'referencja_ukladu': REF, 'sha256_referencji': SHA_REF, 'wynik': plik, 'sha256_wyniku': w['sha256'],
            'metoda': 'edycja Seedream 5.5, obraz wejsciowy kl1438 + referencja ukladu UJ9-14 START', 'size': SIZE, 'koszt_usd': k, 'runda': runda,
            'prompt_sha256': hashlib.sha256(PR.encode()).hexdigest(), 'slowa_promptu': len(PR.split()), 'usage': r.get('usage'), 'sek': round(time.time() - t0, 1),
            'skrypt': 'media/E01_sc8/edycja_UJ9-13_kl1438_seedream.py', 'status_oceny': 'oczekuje na EVAL/FC; brak odbioru w bramka_klatek.py'}
    json.dump(meta, open(os.path.join(REPO, plik[:-4] + '.meta.json'), 'x', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(plik, w['sha256'][:16], f'{k:.3f} USD'); return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
