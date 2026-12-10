#!/usr/bin/env python3
"""Fala 1, RUNDA 2 (zlecenie SEEDREAM-sc9-sc10-FALA1-BAZY): B1 v2, potem B2 v2 (Seedream 5.5), po jednej probie, pliki _v2, nie nadpisuje v1.
Blok negatywny z briefu jest OBOWIAZKOWY w prompcie. Limit rundy 0,20 USD, razem 7 USD (ECHO-254). B2 tylko na kandydacie B1.
Uzycie: python3 -I media/grafika_seedream/E01_sc9_sc10/fala1_bazy_r2.py [--generuj --limit-usd 0.20 --tylko B1]
Autoryzacja: stala `Bearer proxy-injected`.
"""
import base64, hashlib, json, os, re, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
TEMAT = 'SEEDREAM-sc9-sc10-FALA1-BAZY'
BRIEF = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_RUNDY = 0.20
LIMIT_LACZNY = 7.0
LIMIT_SLOW = 650
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}
MM = 'media/referencje/miejsca/'
B1_OUT = TU + 'E01_SC09_BAZA_widok_od_drzwi_v2.png'

# Poczatek promptu: zalaczniki i kamera (lekcja: kadr kamery na poczatku). Bez detali wygladu spoza briefu (ECHO-245).
B2_OUT = TU + 'E01_SC09_BAZA_widok_z_naroznika_v2.png'
ZLECENIA = [
    {'id': 'B1', 'wer': 'v2', 'blok': 'Blok B1', 'refs': [MM + 'M17_OSLO_MIESZKANIE_VERY_widok_W.jpg', MM + 'M17_OSLO_MIESZKANIE_VERY_glowny.jpg'],
     'poczatek': 'IMAGES: 1 = M17 widok_W (the room, camera and framing to keep); 2 = M17 glowny (only the view outside the window). CAMERA: exactly as in image 1, at the door side looking at the window. ',
     'out': B1_OUT},
    {'id': 'B2', 'wer': 'v2', 'blok': 'Blok B2', 'refs': [B1_OUT, MM + 'M17_OSLO_MIESZKANIE_VERY_widok_S.jpg'],
     'poczatek': 'IMAGES: 1 = base image B1 v2 (master of this room); 2 = M17 widok_S (ONLY a guide for the camera angle). ',
     'out': B2_OUT},
]

# Poprawki wg EVAL_FALA1_B1_r1.md i EVAL_FALA1_B2_r1.md (zamiany tekstu z briefu; kazda musi trafic).
B1_ZAMIANY = [
    ('(2) move the small table with the potted plant and the floor lamp about 1 m to the RIGHT, into the corner, so that there is a free strip of carpet about 1 m wide in front of the RIGHT window pane, between the right end of the desk and the curtain;',
     '(2) REMOVE the small table with the potted plant and the floor lamp from under the curtain and put them in the far RIGHT corner of the room behind the chest and armchair; between the right end of the desk and the curtain leave EMPTY carpet and bare wall about 1 m wide;'),
    ('on top of stack A exactly ONE stapled printout with a title page (blank, only unreadable grey lines);',
     'the stapled printout lies ON TOP of stack A (not at the front edge of the desk), its title page plain blank white with no marks;'),
    ('between stack A and the base of the lamp exactly ONE flat loose bundle B of about a dozen A4 sheets;',
     'bundle B (exactly ONE flat loose bundle of about a dozen A4 sheets) lies between stack A and the base of the lamp;'),
    ('on the desk in front of stack A near the front edge.', 'on the desk in front of stack A near the front edge, not in front of the laptop.'),
]
B1_NEG_DOP = ', plant table under the curtain'

B2_SKROT = ('THE ROOM (as in image 1): the large three-pane window with the night city and the same white illuminated tower; dark-grey curtain at the RIGHT end of the window; the desk lengthwise under the window is exactly as long as the window and ends at the right window pane; between its right end and the curtain a clearly visible EMPTY floor strip about 1 m wide; dark wooden chair in front of the desk; bookshelf with books at the LEFT end of the window and a stack of books on the floor beside the bookshelf; small table with a potted plant and a floor lamp with a white shade (switched off) in the far right corner; a chest against the right wall and an armchair; dark navy carpet; ONE dark wooden door with a black lever handle, CLOSED, no light from a corridor. ')


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def prompt_z_briefu(blok):
    t = open(os.path.join(REPO, BRIEF), encoding='utf-8').read()
    i = t.index('#### ' + blok + ' ')
    seg = t[i:i + 9000]
    p = re.search(r'Dołącz:.*?\n\n```text\n(.*?)\n```', seg, re.S).group(1)
    n = re.search(r'Negative prompt:\n```text\n(.*?)\n```', seg, re.S).group(1)
    return p.strip(), n.strip()


def buduj(z):
    p, n = prompt_z_briefu(z['blok'])
    if z['id'] == 'B1':
        for st, nw in B1_ZAMIANY:
            assert st in p, 'brak fragmentu briefu: ' + st[:50]
            p = p.replace(st, nw)
        n = n + B1_NEG_DOP
    else:
        i = p.index('THE ROOM (')
        j = p.index('ON THE DESK (exact counts)')
        p = p[:i] + B2_SKROT + p[j:]
        for st, nw in B1_ZAMIANY[1:]:
            if st in p:
                p = p.replace(st, nw)
    z['negatyw_tekst'] = n
    return z['poczatek'] + p + ' AVOID (must not appear): ' + n + '.'


def koszt(z):
    return round(M55['obraz'] + M55['wejscie'] * len(z['refs']), 6)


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
        print(f'== {z["id"]}  wyjscie {z["out"]}')
        for i, r in enumerate(z['refs'], 1):
            ex = os.path.exists(os.path.join(REPO, r))
            print(f'   ref {i}: {r}  {"istnieje" if ex else "OCZEKUJE (wynik B1)"}  {sha(r)[:16] if ex else ""}')
        print(f'   prompt: {len(pr.split())} slow (limit {LIMIT_SLOW}), negatyw {len(z["negatyw_tekst"].split())} slow w prompcie: {"AVOID (must not appear): " + z["negatyw_tekst"] in pr}; koszt {k:.3f} USD; size {SIZE}')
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
    if lim <= 0 or not tylko or lim > LIMIT_RUNDY + 1e-9:
        print('ODMOWA: --generuj wymaga --limit-usd N (0 < N <= 0.40) i --tylko ID[,ID]. Nic nie wyslano.')
        return 2
    rj, wyd = rejestr()
    suma = sum(koszt(z) for z in zl)
    uzyte = sum(w['usd'] for w in rj['wpisy'] if w.get('temat') == TEMAT and str(w.get('id', '')).endswith('_v2'))
    if uzyte + suma > LIMIT_RUNDY + 1e-9 or suma > lim + 1e-9 or wyd + suma > LIMIT_LACZNY + 1e-9:
        print(f'ODMOWA: szacunek {suma:.3f} (runda dotad {uzyte:.3f}, rejestr {wyd:.3f}) przekracza limit. Nic nie wyslano.')
        return 3
    import urllib.request
    for z in zl:
        pr = buduj(z)
        if len(pr.split()) > LIMIT_SLOW:
            print(f'ODMOWA: prompt {z["id"]} ma {len(pr.split())} slow. Nic nie wyslano.')
            return 2
        brak = [r for r in z['refs'] if not os.path.exists(os.path.join(REPO, r))]
        if brak:
            print(f'ODMOWA: brak referencji {brak}. Zatrzymano.')
            return 2
        out = os.path.join(REPO, z['out'])
        if os.path.exists(out):
            print(f'ODMOWA: {z["out"]} juz istnieje (nie nadpisuje). Zatrzymano.')
            return 2
        if any(w.get('id') == z['id'] + '_' + z['wer'] and w.get('temat') == TEMAT for w in rj['wpisy']):
            print(f'ODMOWA: {z["id"]} ma juz wpis w rejestrze tej rundy. Zatrzymano.')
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
            print(f'PRZERWANO na {z["id"]}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            rj['wpisy'].append({'id': z['id'] + '_' + z['wer'], 'model': M55['model'], 'temat': TEMAT, 'status': 'blad',
                                'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                                'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                                'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
            with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
                json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
            return 5
        with open(out, 'xb') as f:
            f.write(dane)
        k = koszt(z)
        wpis = {'id': z['id'] + '_' + z['wer'], 'model': M55['model'], 'temat': TEMAT, 'tryb': 'od_nowa', 'status': 'ok',
                'sha256': sha(z['out']), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': z['out'],
                'wejscia': len(z['refs']), 'uwaga': 'kwota wg cennika (obraz + wejscia), nie wg rachunku dostawcy'}
        rj['wpisy'].append(wpis)
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'czas': wpis['czas'], 'id': z['id'] + '_' + z['wer'], 'runda': 'F1r2', 'model': M55['model'], 'size': SIZE,
                                'refs': [{'plik': r2, 'sha256': sha(r2)} for r2 in z['refs']], 'slowa': len(pr.split()), 'negatyw_dopisany': True,
                                'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k,
                                'usage': r.get('usage'), 'sek': round(time.time() - t0, 1), 'plik': z['out'],
                                'sha256': wpis['sha256']}, ensure_ascii=False) + '\n')
        print(z['out'], wpis['sha256'], f'{k:.3f} USD')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, AttributeError) as e:
        print(f'ODMOWA: {e}. Nic nie wyslano.')
        sys.exit(2)
