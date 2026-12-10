#!/usr/bin/env python3
"""Fala 3, partia B (zlecenie SEEDREAM-sc9-sc10-FALA3-KLATKI-B, runda 1): 15 klatek sc. 10 (UJ11-08b KONIEC, UJ11-11...24 START) o spelnionych zaleznosciach
(K1 v2, K3 v2, UJ11-08b START v1 jako kandydaci-referencje). Pominiete: B1, B2, K2, BV1-BV4, FA, UJ11-06, UJ11-08a (K2), klatki sc. 9 zalezne od B1/B2.
Kazda klatka = jedno wywolanie, jedna proba (_v1), pliki nowe (tryb 'xb'). Wyniki to KANDYDACI do osobnych Evaluatorow, nie przyjecia.
Prompt i negatyw (nieskracany, tylko dopisywany) z BRIEF_GRAFIKI_E01_sc10_P3.md. Model 5.5 z referencjami (ECHO-257/258; wniosek z fali 2A: Flash zawodzil w edycji z referencjami). Limit rundy 1,20 USD, razem 7 USD (ECHO-254).
Uzycie:
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala3_klatki_b.py                                 (dry-run, domyslnie)
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala3_klatki_b.py --generuj --limit-usd 1.20 [--tylko ID,ID]
Autoryzacja: stala `Bearer proxy-injected`.
"""
import base64, hashlib, json, os, re, subprocess, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
TEMAT = 'SEEDREAM-sc9-sc10-FALA3-KLATKI-B'
RUNDA = 'F3B-r1'
B9 = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md'
B10 = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_RUNDY = 1.20
LIMIT_LACZNY = 7.0
LIMIT_SLOW = 650
FLASH = {'model': 'dola-seedream-5-0-flash-260915', 'obraz': 0.018, 'wejscie': 0.0, 'nazwa': 'Flash'}
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008, 'nazwa': '5.5'}
MM = 'media/referencje/miejsca/'
MP = 'media/referencje/postacie/'
K1 = TU + 'E01_SC10_BAZA_kuchnia_wieczor_KA_v2.png'
K3 = TU + 'E01_SC10_BAZA_kuchnia_noc_KA_v2.png'
M10 = 'media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png'
S08B = TU + 'E01_SC10_UJ11-08b_start_v1.png'

KIT = 'IMAGES: 1 = base image K1 (keep its room, layout, colours, light); 2 = M10_mirrored (camera direction); '
KIT3 = 'IMAGES: 1 = base image K3 (night kitchen: keep its room, layout, colours, dim light, black window); 2 = M10_mirrored (camera direction); '
VER = '(identity: face, hair); '
AGA = '(identity: face, hair); '
MAR = '(identity: face, hair, navy V-neck sweater); '
AP = [MP + 'AGA_P3_19_glowny.jpg', MP + 'AGA_P3_19_3_4_lewo.jpg']
VP = [MP + 'VERA_P3_49_glowny.jpg', MP + 'VERA_P3_49_3_4_prawo.jpg']
DP = [MP + 'DABROWSKI_P3_55_glowny.jpg', MP + 'DABROWSKI_P3_55_3_4_lewo.jpg']
FRIDGE = ' The refrigerator (only if in frame) is CLOSED, hinges on its frame-left edge, handle on its frame-right edge.'
BLUR = ' The background is only the softly blurred kitchen of image 1, same colours and objects, nothing added.'
NOICON = ' The kitchen walls and objects carry no writing, no symbols, no icons.'

# id, plik, uj, rodzaj, model, refs, prefiks, dodatek (dopisek POZYTYWNY po opisie klatki)
F = [
    ('UJ11-08b_KONIEC', 'E01_SC10_UJ11-08b_koniec_v1.png', 'UJ11-08b', 'koniec', M55, [S08B] + AP,
     'IMAGES: 1 = approved start frame UJ11-08b (the same camera, framing, kitchen, light and clothes; change only what the SHOT says); 2-3 = Aga ' + AGA, FRIDGE),
    ('UJ11-11', 'E01_SC10_UJ11-11_start_v1.png', 'UJ11-11', 'start', M55, [K1, M10] + AP, KIT + '3-4 = Aga ' + AGA, FRIDGE + BLUR),
    ('UJ11-12', 'E01_SC10_UJ11-12_start_v1.png', 'UJ11-12', 'start', M55, [K1, M10] + VP, KIT + '3-4 = Vera ' + VER, BLUR),
    ('UJ11-13', 'E01_SC10_UJ11-13_start_v1.png', 'UJ11-13', 'start', M55, [K1, M10] + AP, KIT + '3-4 = Aga ' + AGA, BLUR),
    ('UJ11-14', 'E01_SC10_UJ11-14_start_v1.png', 'UJ11-14', 'start', M55, [K1, M10] + VP, KIT + '3-4 = Vera ' + VER, BLUR),
    ('UJ11-15', 'E01_SC10_UJ11-15_start_v1.png', 'UJ11-15', 'start', M55, [K1, M10] + AP + VP, KIT + '3-4 = Aga ' + AGA + '5-6 = Vera ' + VER, FRIDGE),
    ('UJ11-16', 'E01_SC10_UJ11-16_start_v1.png', 'UJ11-16', 'start', M55, [K3, M10] + VP + DP, KIT3 + '3-4 = Vera ' + VER + '5-6 = Marek ' + MAR, FRIDGE),
    ('UJ11-17', 'E01_SC10_UJ11-17_start_v1.png', 'UJ11-17', 'start', M55, [K3, M10] + VP, KIT3 + '3-4 = Vera ' + VER, BLUR.replace('image 1', 'image 1 (K3)')),
    ('UJ11-18', 'E01_SC10_UJ11-18_start_v1.png', 'UJ11-18', 'start', M55, [K3, M10] + DP + [MP + 'DABROWSKI_P3_55_tyl.jpg'], KIT3 + '3-5 = Marek ' + MAR, ''),
    ('UJ11-19', 'E01_SC10_UJ11-19_start_v1.png', 'UJ11-19', 'start', M55, [K3, M10] + VP, KIT3 + '3-4 = Vera ' + VER, BLUR.replace('image 1', 'image 1 (K3)')),
    ('UJ11-20', 'E01_SC10_UJ11-20_start_v1.png', 'UJ11-20', 'start', M55, [K3, M10] + DP, KIT3 + '3-4 = Marek ' + MAR, ''),
    ('UJ11-21', 'E01_SC10_UJ11-21_start_v1.png', 'UJ11-21', 'start', M55, [K3, M10] + DP, KIT3 + '3-4 = Marek ' + MAR, BLUR.replace('image 1', 'image 1 (K3)')),
    ('UJ11-22', 'E01_SC10_UJ11-22_start_v1.png', 'UJ11-22', 'start', M55, [K3, M10] + VP, KIT3 + '3-4 = Vera ' + VER, BLUR.replace('image 1', 'image 1 (K3)')),
    ('UJ11-23', 'E01_SC10_UJ11-23_start_v1.png', 'UJ11-23', 'start', M55, [K3, M10] + VP, KIT3 + '3-4 = Vera ' + VER, FRIDGE),
    ('UJ11-24', 'E01_SC10_UJ11-24_start_v1.png', 'UJ11-24', 'start', M55, [K3, M10] + DP, KIT3 + '3-4 = Marek ' + MAR, ''),
]
ZLECENIA = [{'id': a, 'plik': TU + b, 'brief': B10, 'uj': c, 'rodzaj': d, 'model': e, 'refs': f, 'prefiks': g, 'dodatek': h} for a, b, c, d, e, f, g, h in F]

PROPS_09 = (' PROPS (stove side, shown if any of it is in frame, otherwise only softly out of focus in the background): exactly ONE cream pot with exactly ONE ladle standing in it on the stove; '
            'exactly ONE folded dish towel on the counter next to the stove; the pot\'s lid lying on the counter beside the stove.')
KUCH_SKROT = ('THE KITCHEN (exactly the kitchen of image 1, layout fixed): at the LEFT the electric stove with exactly ONE cream pot and a black kettle, the pot\'s lid lying on the counter beside it; a cream refrigerator with its handle on the RIGHT edge and its hinges on the left; '
              'on the back wall an open doorway to a short hallway whose far door is CLOSED, then a tall wooden dresser; on the right wall the window with a net curtain and dark side curtains; at the RIGHT the round wooden table with exactly THREE complete wooden chairs '
              '(left chair on the doorway side, back chair in front of the dresser, front-right chair nearest the sink). The floor along the back wall is clear. ')


KUCH_SKROT3 = ('THE KITCHEN (exactly the kitchen of image 1, layout fixed, at night): at the LEFT the electric stove with exactly ONE cream pot with its lid ON and a black kettle; a cream refrigerator with its handle on the RIGHT edge and its hinges on the left; '
               'on the back wall an open doorway to a short hallway whose far door is CLOSED, then a tall wooden dresser; on the right wall the sink under the BLACK window with a net curtain and dark side curtains; at the RIGHT the round wooden table with exactly THREE complete wooden chairs '
               '(left chair on the doorway side, back chair in front of the dresser, front-right chair nearest the sink). The floor along the back wall is clear. ')
MAREK_SKROT = ('Marek, a grey-haired middle-aged man (the same man as in the Marek images, same face): angular face, strong brow line, dark-brown eyes, clean-shaven; '
               'short neat grey hair; navy V-neck sweater over a cream collared shirt, grey-brown trousers, dark-brown shoes. ')
VERA_SKROT = ('Vera, a middle-aged woman (the same woman as in the Vera images, same face): tall, angular face, high cheekbones, pale blue-grey eyes, firm thin mouth, fair skin, bare natural face; '
              'light-blond hair with grey strands pinned up in a neat low bun; black tailored blazer over a cream blouse with a round neckline, black trousers, black flats. ')
AGA_SKROT = ('Aga, Vera\'s grown-up daughter, a young woman (the same young woman as in the Aga images, same face): soft jaw, large dark-brown eyes, small straight nose; '
             'dark-brown chin-length bob with a side parting; loose taupe crew-neck sweater, blue jeans, white sneakers. ')


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def z_briefu(brief, uj, rodzaj='start'):
    t = open(os.path.join(REPO, brief), encoding='utf-8').read()
    m = re.search(r'^#### Blok \d+ — [^\n]*?' + re.escape(uj) + r'(?![\w-])[^\n]*$', t, re.M)
    e = t.find('\n#### ', m.end())
    seg = t[m.start():e if e > 0 else len(t)]
    if rodzaj == 'koniec':
        seg = seg[seg.index('Prompt — klatka końcowa'):]
    p = re.search(r'```text\n(.*?)\n```', seg, re.S).group(1).strip()
    n = re.search(r'Negative prompt:\n```text\n(.*?)\n```', seg, re.S).group(1).strip()
    return p, n


def adaptuj(p):
    p = p.replace('the same drawing style as the attached STYL frames and the attached input images', 'the same drawing style as the attached input images')
    p = p.replace('the attached base image K1 from this chat', 'image 1 (base image K1)')
    p = p.replace('the attached base image K3 from this chat', 'image 1 (base image K3)')
    p = p.replace('the attached Marek P3 images', 'the attached Marek images')
    p = p.replace('the attached Aga P3 images', 'the attached Aga images').replace('the attached Vera P3 images', 'the attached Vera images')
    p = p.replace('the same direction and height as the attached start frame E01_SC10_UJ11-08b_start.png', 'the same direction and height as image 1')
    p = p.replace('the attached start frame E01_SC10_UJ11-08b_start.png', 'image 1 (the start frame)')
    p = p.replace('the attached kitchen image M10_mirrored.png, already mirrored — use as is', 'image 2 (M10_mirrored), already mirrored — use as is')
    p = p.replace('the attached kitchen image M10_mirrored.png', 'image 2')
    p = p.replace('exactly as the attached base image K3', 'exactly as image 1 (K3)').replace('exactly as the attached base image K1', 'exactly as image 1 (K1)')
    p = p.replace('the attached Marek P3 images', 'the attached Marek images')
    return p


def buduj(z, skrot=None):
    p, n = z_briefu(z['brief'], z['uj'], z['rodzaj'])
    p = adaptuj(p)
    uzyto_skrot = False
    if z.get('dodatek'):
        p = p.replace(' RULES:', z['dodatek'] + ' RULES:', 1)
    pref = [z['prefiks']]
    zloz = lambda t: pref[0] + t + ' AVOID (must not appear): ' + n + '.'
    pr = zloz(p)
    krok = 0
    if len(pr.split()) > LIMIT_SLOW - 10 and 'THE KITCHEN (' in p:   # poziom 1: krotszy opis kuchni (K1 jest referencja)
        i = p.index('THE KITCHEN (')
        j = p.index('CAMERA', i)
        p = p[:i] + (KUCH_SKROT3 if z['prefiks'].startswith(KIT3[:30]) else KUCH_SKROT) + p[j:]
        pr = zloz(p)
        krok = 1
        if len(pr.split()) > LIMIT_SLOW - 10:   # poziom 2: krotsze opisy postaci i zasady (twarze z referencji)
            i = p.index('CHARACTERS: ')
            j = p.index(' SHOT', i)
            ch = 'CHARACTERS: '
            if "Aga, Vera's grown-up daughter" in p[i:j]:
                ch += AGA_SKROT
            if 'Vera, a middle-aged woman' in p[i:j]:
                ch += ('And ' if ch.endswith('sneakers. ') else '') + VERA_SKROT
            if 'Marek, a grey-haired' in p[i:j]:
                ch += ('And ' if ch.endswith('flats. ') else '') + MAREK_SKROT
            p = p[:i] + ch.rstrip() + p[j:]
            p = p.replace('the same direction as the wide KA view, moved forward into the kitchen: the refrigerator and the counter at the left, the doorway in the middle, the round table with its back chair and the dresser at the right; people and furniture about one and a half times larger than in the wide view.',
                          'moved forward from the wide KA view: refrigerator and counter at the left, doorway in the middle, round table with its back chair and the dresser at the right; people and furniture about 1.5 times larger than in the wide view.')
            k = p.index(' RULES:')
            l = p.index('static camera, crisp focus.', k) + len('static camera, crisp focus.')
            osoby = 'TWO people' if 'EXACTLY TWO people' in p[k:l] else 'ONE person'
            p = p[:k] + ' RULES: EXACTLY ' + osoby + ' in the whole frame, each appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; solid furniture and doors; plain unmarked texture on papers and labels; sides given as frame-left / frame-right; static camera, crisp focus.' + p[l:]
            pr = zloz(p)
            krok = 2
            if len(pr.split()) > LIMIT_SLOW - 10:   # poziom 3: krotszy blok STYLE i FORMAT (styl daje referencja)
                a = p.index('STYLE: ')
                b = p.index(' TIME AND LIGHT:')
                p = p[:a] + 'STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, the picture fills the whole frame from edge to edge.' + p[b:]
                p = p.replace('colour grade slightly faded and desaturated, like the other flashback scenes of this series', 'slightly faded, desaturated flashback colour grade')
                pref[0] = pref[0].replace(' (keep its room, layout, colours, light)', '').replace(' (camera direction)', '').replace('(identity: face, hair)', '(identity)')
                pr = zloz(p)
                krok = 3
    z['negatyw_tekst'] = n
    z['skrot_kuchni'] = krok
    return pr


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
        print(f'== {z["id"]}  {z["model"]["nazwa"]}  wyjscie {z["plik"]}')
        for i, r in enumerate(z['refs'], 1):
            ex = os.path.exists(os.path.join(REPO, r))
            print(f'   ref {i}: {r}  {"istnieje " + sha(r)[:12] if ex else "BRAK"}')
        print(f'   prompt: {len(pr.split())} slow (limit {LIMIT_SLOW}); negatyw {len(z["negatyw_tekst"].split())} slow, pelny w prompcie: {("AVOID (must not appear): " + z["negatyw_tekst"]) in pr}; skrot kuchni: {z["skrot_kuchni"]}; koszt {k:.3f} USD; size {SIZE}')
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
        print('ODMOWA: --generuj wymaga --limit-usd N (0 < N <= 1.20). Nic nie wyslano.')
        return 2
    rj, wyd = rejestr()
    suma = sum(koszt(z) for z in zl)
    uzyte = sum(w['usd'] for w in rj['wpisy'] if w.get('temat') == TEMAT)
    if uzyte + suma > lim + 1e-9 or wyd + suma > LIMIT_LACZNY + 1e-9:
        print(f'ODMOWA: szacunek {suma:.3f} (runda dotad {uzyte:.3f}, rejestr {wyd:.3f}) przekracza limit {lim}. Nic nie wyslano.')
        return 3
    # walidacja wszystkich przed pierwszym wywolaniem
    for z in zl:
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
        if any(w.get('id') == (z['id'] + ('' if z['rodzaj'] == 'koniec' else '_START') + '_v1') and w.get('temat') == TEMAT and w.get('status') == 'ok' for w in rj['wpisy']):
            print(f'ODMOWA: {z["id"]} ma juz wpis w rejestrze tej rundy. Nic nie wyslano.')
            return 2
    import urllib.request
    bledy = 0
    wydane = 0.0
    for z in zl:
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
        wid = z['id'] + ('' if z['rodzaj'] == 'koniec' else '_START') + '_v1'
        try:   # jedna proba na klatke, bez ponawiania
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            dane = base64.b64decode(r['data'][0]['b64_json'])
            if dane[:4] != b'\x89PNG':
                raise ValueError('odpowiedz nie jest PNG')
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
            print(f'BLAD {z["id"]}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            rj['wpisy'].append({'id': wid, 'model': z['model']['model'], 'temat': TEMAT, 'status': 'blad',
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
        wpis = {'id': wid, 'model': z['model']['model'], 'temat': TEMAT, 'tryb': 'od_nowa', 'status': 'ok',
                'sha256': sha(z['plik']), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': z['plik'],
                'wejscia': len(z['refs']), 'uwaga': 'kwota wg cennika (obraz + wejscia), nie wg rachunku dostawcy'}
        rj['wpisy'].append(wpis)
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'czas': wpis['czas'], 'id': wid, 'runda': RUNDA, 'model': z['model']['model'], 'size': SIZE,
                                'refs': [{'plik': r2, 'sha256': sha(r2)} for r2 in z['refs']], 'slowa': len(pr.split()), 'negatyw_dopisany': True,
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
