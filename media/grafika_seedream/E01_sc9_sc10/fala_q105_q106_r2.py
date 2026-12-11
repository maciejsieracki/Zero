#!/usr/bin/env python3
"""Q105 = B i Q106 = B, proba 2 (ECHO-276, ECHO-277). Dwa wywolania Seedream 5.5 z referencjami, po jednej probie, nowe pliki:
  A = NOWA referencja pokoju Very (baza pod B1/B2) z pustym pasem podlogi ok. 1 m przed prawa kwatera okna; od zera, nie edycja v3b.
      Temat FALA1-BAZY (licznik B1 3/3 zostaje; to nowe wejscie, nie reset). B1 ani B2 NIE sa tu generowane.
  B = UJ11-08a START bezposrednio z UJ8-30 jako referencji (bez bazy K2), plus K1 v2, K3 v2 i twarz Agi wg karty. Temat FALA0 (pierwsza proba UJ11-08a).
Limit lacznie 0,25 USD, razem 7 USD (ECHO-254). Blok negatywny z briefu obowiazkowy, <= 650 slow.
Uzycie:
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala_q105_q106_r2.py                               (dry-run)
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala_q105_q106_r2.py --generuj --limit-usd 0.20 --tylko A,B
Autoryzacja: stala `Bearer proxy-injected`.
"""
import base64, hashlib, json, os, re, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
RUNDA = 'Q105-Q106-r2'
B9 = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md'
B10 = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_RUNDY = 0.20
LIMIT_LACZNY = 7.0
LIMIT_SLOW = 650
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}
MM = 'media/referencje/miejsca/'
MP = 'media/referencje/postacie/'
HD = 'media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png'
WP = TU + 'ref_pochodne/M17_widok_W_pas_pusty.png'   # lokalnie zmodyfikowana referencja (0 USD)

A_NEG_DOP = ', plant table, floor lamp, armchair, chest, wooden box, furniture in the free floor strip, desk reaching the curtain, laptop screen dark'
A_TEKST = (
 'IMAGES: 1 = the room of Very in night light, already edited: its right part is EMPTY on purpose (bare wall, bare floor, no table, no lamp, no chest, no armchair) and the desk ends in the middle of the window; keep this emptiness exactly and keep the window with the night view and the white tower, curtain, bookshelf, chair, door, colours, light and drawing style; '
 '2 = same room (only for the view outside the window and the style). '
 'STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. '
 'FORMAT: one single still image, landscape 16:9 widescreen, full frame, no black bars, no borders, no panel frames, no speech bubbles. '
 'TIME AND LIGHT: present day, Oslo, late evening, night outside: the room is dark in cool, muted navy-grey tones; the ONLY warm light is the black desk lamp on its arm (a warm pool of light on the desk); the laptop screen gives a cool glow; outside the window small warm city lights over dark water and hills. Cold, quiet palette. '
 'TASK: paint this same room from the same camera at the door side as in image 1, finished as a clean detailed anime background, with the empty right side kept empty. '
 'THE ROOM: a large window of three panes across the far wall; dark-grey curtain at the RIGHT end of the window. The wooden desk stands under the window in front of the LEFT and MIDDLE panes only; its right end is at the middle of the window. '
 'In front of the RIGHT window pane, between the right end of the desk and the curtain, the floor is completely EMPTY: a clearly visible free strip of dark navy carpet about 1 m wide, with bare wall and window behind it; the whole right part of the room up to the right wall is bare wall and bare carpet. NO table, NO plant, NO floor lamp, NO chest, NO armchair or sofa anywhere in the foreground. '
 'Dark wooden chair with a backrest in front of the desk (whoever sits faces the window); at the LEFT end of the window a bookshelf with books and a stack of books on the floor beside it; ONE dark wooden door with a black lever handle at the LEFT edge of the frame, fully CLOSED (no gap, no light from a corridor); dark navy carpet. '
 'ON THE DESK (exact counts): ONE black laptop left of centre, open, screen ON (cool glow, content unreadable); ONE black desk lamp on an arm behind the laptop near the glass, switched on; THREE stacks of A4 printouts: one LEFT of the laptop, stack A immediately RIGHT of the laptop, one RIGHT of the lamp; ONE flat loose bundle of about a dozen blank sheets between stack A and the lamp base; ONE black smartphone, logo-free, SCREEN UP, on the desk in front of stack A near the front edge. No other loose sheets, no cups, no other objects. '
 'NO people. No text, letters, numbers or logos anywhere; paper and screen show only plain unreadable grey shapes.')

ZLECENIA = [
    {'id': 'A', 'wpis': 'B1_v5_zmodyfikowana_ref', 'temat': 'SEEDREAM-sc9-sc10-FALA1-BAZY', 'tryb': 'zmodyfikowana_ref_widok_W_pusty_pas_Q106_proba2', 'model': M55,
     'refs': [WP, MM + 'M17_OSLO_MIESZKANIE_VERY_glowny.jpg'],
     'out': TU + 'E01_SC09_BAZA_widok_od_drzwi_v5_pas.png', 'blok': ('B9', 'Blok B1')},
    {'id': 'B', 'wpis': 'UJ11-08a_START_v2', 'temat': 'SEEDREAM-sc9-sc10-FALA0', 'tryb': 'UJ8-30_i_twarz_Agi_kuchnia_slownie_proba2', 'model': M55,
     'refs': [HD, MP + 'AGA_P3_19_glowny.jpg', MP + 'AGA_P3_19_3_4_prawo.jpg'],
     'out': TU + 'E01_SC10_UJ11-08a_start_v2.png', 'blok': ('B10', 'Blok 8 ')},
]

B_POCZATEK = ('IMAGES: 1 = scene-7 frame UJ8-30 (camera KC, MEDIUM shot: copy its framing, scale and angle exactly, with the stove with the pot and kettle, the shelf, the counter with drawers, the ONE refrigerator, the red wall hanging and the picture; the blond woman, her clothes and the high chair in it are NOT copied); '
              '2-3 = Aga, face references. ')
B_PODST = [
    ('the same drawing style as the attached STYL frames and the attached input images', 'the same drawing style as the attached input images'),
    ('THE KITCHEN (the same kitchen as in the attached base image K2 from this chat and in the attached kitchen image M10_mirrored.png, already mirrored — use as is; layout fixed for the whole scene)',
     'THE KITCHEN (the same kitchen as in image 1; layout fixed for the whole scene)'),
    ('exactly the framing of the attached base image K2:', 'exactly the framing of image 1:'),
    ('exactly the kitchen of the attached base image K2.', 'exactly the kitchen and framing of image 1.'),
    ('(the same young woman as in the attached Aga P3 images, same face)', '(same face as images 2-3)'),
]
B_KUCHNIA = ('THE KITCHEN (the same kitchen as in image 1, layout fixed): at the LEFT an electric stove with coil hotplates, exactly ONE cream pot and a black kettle on it; above it a small wall shelf with a cutting board and a bowl; next to the stove a wooden counter with drawers; further back a cream refrigerator, its handle on the RIGHT edge of the door, hinges on the left edge; on the back wall a round red woven wall hanging and a small framed landscape picture; the wooden floor along the back wall is clear. '
             'CAMERA KC: from the table side looking toward the stove, exactly the framing of image 1: MEDIUM shot, the dining table barely visible or out of frame, no second refrigerator, the stove with the pot and the kettle at the frame-left, the ONE refrigerator in the middle, the wall hanging and the picture at the frame-right; the passage to the corridor is NOT in the frame. ')
B_NEG_DOP = ', blond woman, black sweater, second refrigerator, two refrigerators, wide room view, wide angle, table with plate, table in the foreground'


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def z_briefu(brief, naglowek):
    t = open(os.path.join(REPO, B9 if brief == 'B9' else B10), encoding='utf-8').read()
    i = t.index('#### ' + naglowek)
    seg = t[i:i + 14000]
    p = re.search(r'```text\n(.*?)\n```', seg, re.S).group(1).strip()
    n = re.search(r'Negative prompt:\n```text\n(.*?)\n```', seg, re.S).group(1).strip()
    return p, n


def buduj(z):
    brief, nagl = z['blok']
    p, n = z_briefu(brief, nagl)
    if z['id'] == 'A':
        n = n + A_NEG_DOP
        pelny = A_TEKST
    else:
        for a, b in B_PODST:
            if p.count(a) != 1:
                raise ValueError(f'fragment do podstawienia nie wystepuje dokladnie raz: {a[:60]}')
            p = p.replace(a, b)
        i = p.index('THE KITCHEN (')
        j = p.index('CAMERA KC:')
        k2 = p.index('CHARACTERS:')
        p = p[:i] + B_KUCHNIA + p[k2:]
        n = n + B_NEG_DOP
        pelny = B_POCZATEK + p
    z['negatyw_tekst'] = n
    return pelny + ' AVOID (must not appear): ' + n + '.'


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
        print(f'== {z["id"]}  wyjscie {z["out"]}  wpis rejestru {z["wpis"]}')
        for i, r in enumerate(z['refs'], 1):
            ex = os.path.exists(os.path.join(REPO, r))
            print(f'   ref {i}: {r}  {"istnieje " + sha(r)[:16] if ex else "BRAK"}')
        print(f'   prompt: {len(pr.split())} slow (limit {LIMIT_SLOW}); negatyw {len(z["negatyw_tekst"].split())} slow, w prompcie: {"AVOID (must not appear): " + z["negatyw_tekst"] in pr}; koszt {k:.3f} USD; size {SIZE}')
    rj, wyd = rejestr()
    print(f'Suma planowana {suma:.3f} USD (limit {LIMIT_RUNDY}); rejestr dotad {wyd:.3f}; po wywolaniach {wyd + suma:.3f} z {LIMIT_LACZNY}')
    if '--prompt' in sys.argv:
        for z in zl:
            print('\n--- PROMPT', z['id'], '---\n' + buduj(z))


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
        print('ODMOWA: --generuj wymaga --limit-usd N (0 < N <= 0.20) i --tylko ID[,ID]. Nic nie wyslano.')
        return 2
    import urllib.request
    for z in zl:
        rj, wyd = rejestr()
        k = koszt(z)
        uzyte = sum(w['usd'] for w in rj['wpisy'] if w.get('runda') == RUNDA)
        if uzyte + k > lim + 1e-9 or uzyte + k > LIMIT_RUNDY + 1e-9 or wyd + k > LIMIT_LACZNY + 1e-9:
            print(f'ODMOWA: {z["id"]}: koszt {k:.3f} (runda dotad {uzyte:.3f}, rejestr {wyd:.3f}) przekracza limit. Zatrzymano.')
            return 3
        pr = buduj(z)
        if len(pr.split()) > LIMIT_SLOW or ('AVOID (must not appear): ' + z['negatyw_tekst']) not in pr:
            print(f'ODMOWA: prompt {z["id"]} ma {len(pr.split())} slow albo bez negatywu. Zatrzymano.')
            return 2
        brak = [r for r in z['refs'] if not os.path.exists(os.path.join(REPO, r))]
        if brak:
            print(f'ODMOWA: brak referencji {brak}. Zatrzymano.')
            return 2
        out = os.path.join(REPO, z['out'])
        if os.path.exists(out) or any(w.get('id') == z['wpis'] for w in rj['wpisy']):
            print(f'ODMOWA: {z["id"]} juz istnieje albo ma wpis w rejestrze (nie nadpisuje, jedna proba). Zatrzymano.')
            return 2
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
        try:   # jedna proba na obraz, bez ponawiania
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            dane = base64.b64decode(r['data'][0]['b64_json'])
            if dane[:4] != b'\x89PNG':
                raise ValueError('odpowiedz nie jest PNG')
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
            print(f'PRZERWANO na {z["id"]}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            rj['wpisy'].append({'id': z['wpis'], 'model': z['model']['model'], 'temat': z['temat'], 'runda': RUNDA, 'status': 'blad',
                                'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                                'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                                'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
            with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
                json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
            return 5
        with open(out, 'xb') as f:
            f.write(dane)
        wpis = {'id': z['wpis'], 'model': z['model']['model'], 'temat': z['temat'], 'runda': RUNDA, 'tryb': z['tryb'], 'status': 'ok',
                'sha256': sha(z['out']), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': z['out'],
                'wejscia': len(z['refs']), 'uwaga': 'kwota wg cennika (obraz + wejscia), nie wg rachunku dostawcy'}
        rj['wpisy'].append(wpis)
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'czas': wpis['czas'], 'id': z['wpis'], 'runda': RUNDA, 'model': z['model']['model'], 'size': SIZE,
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
