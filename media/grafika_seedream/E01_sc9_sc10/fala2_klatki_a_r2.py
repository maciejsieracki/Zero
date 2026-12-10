#!/usr/bin/env python3
"""Fala 2, partia A (zlecenie SEEDREAM-sc9-sc10-FALA2-KLATKI-A, RUNDA 2 z 3): poprawki 11 klatek (5 po EVAL r1 FAIL, 6 odrzuconych przez Operatora) i warunkowo UJ10-07.
Kazda klatka = jedno wywolanie, jedna proba (_v2), pliki v1 nietkniete. Wyniki to KANDYDACI do osobnych Evaluatorow, nie przyjecia.
Poprawki promptow: sekcje "Poprawka promptu" z EVAL_FALA2A_<ID>_r1.md (UJ13-02, UJ10-04, UJ11-05, -06, -09) oraz OCENA_FALA2_KLATKI_A_r1.md (pozostale); slownik POPR nizej. Negatyw z briefu nieskracany, tylko DOPISYWANY.
Prompt i negatyw (nieskracany) pochodza ze starych briefow (BRIEF_GRAFIKI_E01_sc9_T7.md, BRIEF_GRAFIKI_E01_sc10_P3.md).
Model: 5.5 dla klatek z referencjami (ECHO-258), Flash tylko UJ10-06 (inwentarz: Flash na kadrze z filmu sc. 2). Limit rundy 0,90 USD, razem 7 USD (ECHO-254).
Uzycie:
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala2_klatki_a_r2.py                                 (dry-run, domyslnie; --przygotuj nie jest potrzebne, kadry telefonu juz sa)
    python3 -I media/grafika_seedream/E01_sc9_sc10/fala2_klatki_a_r2.py --generuj --limit-usd 0.90 [--tylko ID,ID]
Autoryzacja: stala `Bearer proxy-injected`.
"""
import base64, hashlib, json, os, re, subprocess, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
TEMAT = 'SEEDREAM-sc9-sc10-FALA2-KLATKI-A'
B9 = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md'
B10 = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_RUNDY = 0.90
RUNDA = 'F2A-r2'
WER = 'v2'
LIMIT_LACZNY = 7.0
LIMIT_SLOW = 650
FLASH = {'model': 'dola-seedream-5-0-flash-260915', 'obraz': 0.018, 'wejscie': 0.0, 'nazwa': 'Flash'}
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008, 'nazwa': '5.5'}
MM = 'media/referencje/miejsca/'
MP = 'media/referencje/postacie/'
K1 = TU + 'E01_SC10_BAZA_kuchnia_wieczor_KA_v2.png'
M10 = 'media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png'
BT1 = TU + 'E01_T07_BAZA_stacja2_v1.png'
BT2 = TU + 'E01_T07_BAZA_stacja3_v1.png'
BT3 = TU + 'E01_T07_BAZA_apteka_stojak_v1.png'
S5 = 'media/blokP1/referencje/zatwierdzone_klatki_S5/E01_S05_gabinet_K1_od_drzwi.jpg'
FILM = 'media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4'
TEL40 = TU + 'ref_pochodne/E01_T07_REF_telefon_sc2_40s.png'
TEL47 = TU + 'ref_pochodne/E01_T07_REF_telefon_sc2_47s.png'

KIT = 'IMAGES: 1 = base image K1 (keep its room, layout, colours, light); 2 = M10_mirrored (camera direction); '
VER = '(identity: face, hair); '
AGA = '(identity: face, hair); '

# id, plik v2, brief, blok-uj, model, refs, prefiks  (kolejnosc jak w zleceniu rundy 2; UJ10-07 tylko --tylko UJ10-07, jesli UJ10-06 v2 = kandydat)
F = [
    ('UJ13-02', 'E01_SC09_UJ13-02_start_v2.png', B9, 'UJ13-02', M55, [MM + 'M17_OSLO_MIESZKANIE_VERY_glowny.jpg'],
     'IMAGES: 1 = M17 Oslo room (the look of the laptop, the cold night light and the drawing style; the picture itself is a close-up of the laptop screen). '),
    ('UJ10-04', 'E01_T07_UJ10-04_start_v2.png', B9, 'UJ10-04', M55, [MM + 'M11_SZPITAL_WEJSCIE_KOLEJKA_widok_N.jpg'],
     'IMAGES: 1 = M11 hospital entrance, straight-on facade (keep the place, light and drawing style; the queue is NOT in the image, add it as described). '),
    ('UJ11-05', 'E01_SC10_UJ11-05_start_v2.png', B10, 'UJ11-05', M55, [K1, M10, MP + 'VERA_P3_49_glowny.jpg', MP + 'VERA_P3_49_3_4_prawo.jpg'],
     KIT + '3-4 = Vera ' + VER),
    ('UJ11-06', 'E01_SC10_UJ11-06_start_v2.png', B10, 'UJ11-06', M55,
     [K1, M10, MP + 'AGA_P3_19_glowny.jpg', MP + 'AGA_P3_19_3_4_lewo.jpg', MP + 'VERA_P3_49_glowny.jpg', MP + 'VERA_P3_49_3_4_prawo.jpg'],
     KIT + '3-4 = Aga ' + AGA + '5-6 = Vera ' + VER),
    ('UJ11-09', 'E01_SC10_UJ11-09_start_v2.png', B10, 'UJ11-09', M55, [K1, M10, MP + 'AGA_P3_19_glowny.jpg', MP + 'AGA_P3_19_3_4_lewo.jpg'],
     'IMAGES: 1 = base image K1 (colours, light and furniture style of the kitchen, to be used only as a strongly blurred backdrop); 2 = M10_mirrored (camera direction); 3-4 = Aga ' + AGA),
    ('UJ10-05', 'E01_T07_UJ10-05_start_v2.png', B9, 'UJ10-05', M55, [BT3],
     'IMAGES: 1 = BT3 pharmacy with the empty display stand behind the left pane (keep the place; the queue is NOT in the image, add it as described). '),
    ('UJ10-06', 'E01_T07_UJ10-06_start_v2.png', B9, 'UJ10-06', FLASH, [TEL40, TEL47],
     'IMAGES: 1 and 2 = crops showing ONLY the look of the phone (rose-copper metal frame, dark screen, light-blue back); take nothing else from them: NO people, NO hands, NO street, NO ledge. '),
    ('UJ11-03', 'E01_SC10_UJ11-03_start_v2.png', B10, 'UJ11-03', M55,
     [MM + 'M03_UW_KORYTARZ_WYDZIALU_widok_W.jpg', MP + 'VERA_P3_49_glowny.jpg', MP + 'VERA_P3_49_3_4_prawo.jpg'],
     'IMAGES: 1 = M03 corridor (windows, light); 2-3 = Vera ' + VER),
    ('UJ11-04', 'E01_SC10_UJ11-04_start_v2.png', B10, 'UJ11-04', M55, [MM + 'M03_UW_KORYTARZ_WYDZIALU_glowny.jpg', MP + 'VERA_P3_49_tyl.jpg'],
     'IMAGES: 1 = M03 university corridor (keep its architecture, windows, doors and light); 2 = Vera from behind (outfit, hair, silhouette). '),
    ('UJ11-07', 'E01_SC10_UJ11-07_start_v2.png', B10, 'UJ11-07', M55, [K1, M10, MP + 'VERA_P3_49_glowny.jpg', MP + 'VERA_P3_49_3_4_prawo.jpg'],
     'IMAGES: 1 = base image K1 (colours, light and furniture style of the kitchen, to be used only as a strongly blurred backdrop); 2 = M10_mirrored (camera direction); 3-4 = Vera ' + VER),
    ('UJ11-10', 'E01_SC10_UJ11-10_start_v2.png', B10, 'UJ11-10', M55, [K1, M10, MP + 'VERA_P3_49_glowny.jpg', MP + 'VERA_P3_49_3_4_prawo.jpg'],
     'IMAGES: 1 = base image K1 (colours, light and furniture style of the kitchen, to be used only as a strongly blurred backdrop); 2 = M10_mirrored (camera direction); 3-4 = Vera ' + VER),
    ('UJ10-07', 'E01_T07_UJ10-07_start_v1.png', B9, 'UJ10-07', FLASH,
     [TU + 'E01_T07_UJ10-06_start_v2.png', MP + 'KAROLINA_19_glowny.jpg', MP + 'KAROLINA_19_3_4_prawo.jpg'],
     'IMAGES: 1 = the phone (its look only: rose-copper metal frame, light-blue back, thin bezel, no logo); 2-3 = Karolina (skin tone and sleeves only; NO face, NO hair). '),
]
DOMYSLNE = [x[0] for x in F if x[0] != 'UJ10-07']   # bez --tylko: 11 klatek; UJ10-07 tylko jawnie
ZLECENIA = [{'id': a, 'plik': TU + b, 'brief': c, 'uj': d, 'model': e, 'refs': f, 'prefiks': g} for a, b, c, d, e, f, g in F]

# Poprawki promptow runda 2: 'zam' = zamiany tekstu (musza trafic), 'neg' = DOPISEK do negatywu (negatyw z briefu zostaje w calosci), 'tlo' = zastepuje blok kuchni (dla zblizen)
BG_BLUR = ('BACKGROUND (only a backdrop, the kitchen of image 1 strongly out of focus, almost abstract): warm yellow wall, a tall wooden dresser and the window with a dark-blue evening sky '
           'behind her; the kitchen is NOT shown as a room: no stove, no refrigerator, no doorway, no second chair visible. ')
POPR = {
    'UJ13-02': {
        'zam': [('On the screen a news-portal page WITHOUT any letters: at the top a wide EMPTY headline band (plain light colour), below it grey unreadable blocks and one empty photo rectangle (no picture content); no logo, no numbers, no letters, no icons, no cursor. Slight cool screen glow.',
                 'The screen shows a full-screen news page with NO browser window: no tab bar, no address bar, no toolbar, no window buttons, no icons of any kind. Only a plain light-grey headline band, soft grey blocks and one empty photo rectangle. Screen brightness subdued, cool blue-grey, not pure white. No letters, no numbers, no logo, no cursor.')],
        'neg': 'browser tabs, address bar, toolbar, window buttons, favicon, pseudo-text, scribbles'},
    'UJ10-04': {
        'zam': [('Everyone stands side-on or with the back to the camera, facing frame-LEFT toward the entrance;',
                 'Every person is in profile or seen from behind, head turned toward frame-LEFT toward the entrance; no one looks at the camera. Clothing only grey, navy, black, beige, brown; NO green, olive or khaki anywhere. Phones: exactly the 4th and 9th person, in the RIGHT hand. Everyone stands side-on or with the back to the camera;')],
        'neg': 'green jacket, khaki, face toward camera'},
    'UJ11-05': {
        'zam': [('Vera sits on the back chair of the round table, in front of the dresser, facing the camera, both hands',
                 'Vera sits ONLY on the back chair in front of the dresser, at the far side of the table, her body square to the camera, facing it; the left chair on the doorway side stays EMPTY; both hands'),
                ('exactly ONE spoon beside it at the left place', 'exactly ONE spoon beside it (no fork, no knife) at the left place')],
        'neg': 'fork, knife, person on the left chair'},
    'UJ11-06': {
        'zam': [('medium two-shot.', "medium two-shot, the camera one step closer than the wide view: Aga's head about one tenth of the frame height, her whole mouth clearly visible."),
                ('its door swung open to the left on its left hinges', 'its door hinged on the LEFT edge, swung open toward frame-LEFT, its handle on the right edge of the door; it never opens toward frame-right;'),
                ('Exactly ONE folded dish towel lies on the counter next to the stove.', "Exactly ONE folded dish towel and the pot's lid, lying flat, on the counter next to the stove.")],
        'neg': 'fridge door hinged on the right'},
    'UJ11-09': {
        'tlo': BG_BLUR + 'Behind her on the back wall the red round wall hanging stays visible. ',
        'zam': [('close-up of Aga from the chest up, seated on the left chair,',
                 'tight close-up: Aga\'s head and chest fill the frame, the background strongly blurred; NO feet, shoes or legs of anyone visible, nothing under the table; Aga seated on the left table chair (doorway side),'),
                ],
        'neg': 'white sneakers under table, second pair of legs, feet'},
    'UJ10-05': {
        'zam': [('RULES: EXACTLY 6 people in the whole frame, each appears ONCE;',
                 'RULES: EXACTLY 6 people in the whole frame (the door person, the grey coat, two more, and the phone person at the RIGHT edge as the LAST; no 7th person, nobody behind the 6th), each appears ONCE; clothing only grey, navy, black, beige, brown, NO green, olive, khaki or yellow anywhere;')],
        'neg': 'seventh person, green jacket, khaki, yellow coat'},
    'UJ10-06': {
        'zam': [('at the top an empty status bar and an empty name bar,',
                 'at the top a plain EMPTY light band with nothing in it (no clock, no digits, no signal, wifi or battery icons) and an empty name bar,')],
        'neg': 'status bar icons, clock digits, time, battery icon, signal bars, wifi icon, home indicator text'},
    'UJ11-03': {
        'zam': [('looking frame-RIGHT (toward the door gap, off-frame), stone-faced,',
                 'looking frame-RIGHT past the edge of the frame, stone-faced,'),
                ('the foreground is open air.',
                 'the foreground is open air. The corridor behind her is EMPTY: no other person, no figure, nobody at any door, no reflection of a person; the ajar door is only a thin strip of warm light at the far right edge.')],
        'neg': 'second woman, second person in the background, person at a door, reflection of a person'},
    'UJ11-04': {
        'zam': [('medium shot from behind, static camera in the corridor about 3 m behind Vera at eye level: Vera stands with her back to the camera (seen from the knees up) next to the ajar door, the gap at her right; exactly ONE dark leather briefcase in her LEFT hand;',
                 'wide-medium shot from behind, static camera about 3 m behind Vera at eye level: her whole figure from head to feet is visible and takes about half of the frame height, with clear floor between the camera and her feet; she stands with her back to the camera next to the ajar door, the gap at her right (frame-right); exactly ONE dark leather briefcase hangs in her LEFT hand, the hand on the frame-LEFT side of her body; her right hand (frame-right side) is empty;')],
        'neg': 'briefcase in the right hand, briefcase on the frame-right side, close-up, cropped legs'},
    'UJ11-07': {
        'tlo': BG_BLUR,
        'zam': [('close-up of Vera from the chest up, seated on the back chair,',
                 'tight close-up: Vera\'s head and shoulders fill the frame (her head about one third of the frame height), from the chest up, seated on the back chair,')],
        'neg': 'kettle on the counter, stove, refrigerator, wide shot, room overview, second Vera, high chair'},
    'UJ11-10': {
        'tlo': BG_BLUR,
        'zam': [('close-up of Vera, seated on the back chair,',
                 'tight close-up: Vera\'s head and shoulders fill the frame, seated on the back chair,'),
                ('a closed, guarded face.', 'a closed, guarded face. Vera is the ONLY figure anywhere in the image: no second Vera, no reflection, no portrait or figure in the background.')],
        'neg': 'second Vera, reflection of a person, high chair, small child chair, figure in the background, wide shot'},
    'UJ10-07': {'zam': [], 'neg': ''},
}

PROPS_09 = (' PROPS (stove side, shown if any of it is in frame, otherwise only softly out of focus in the background): exactly ONE cream pot with exactly ONE ladle standing in it on the stove; '
            'exactly ONE folded dish towel on the counter next to the stove; the pot\'s lid lying on the counter beside the stove.')
KUCH_SKROT = ('THE KITCHEN (exactly the kitchen of image 1, layout fixed): at the LEFT the electric stove with exactly ONE cream pot and a black kettle, the pot\'s lid lying on the counter beside it; a cream refrigerator with its handle on the RIGHT edge and its hinges on the left; '
              'on the back wall an open doorway to a short hallway whose far door is CLOSED, then a tall wooden dresser; on the right wall the window with a net curtain and dark side curtains; at the RIGHT the round wooden table with exactly THREE complete wooden chairs '
              '(left chair on the doorway side, back chair in front of the dresser, front-right chair nearest the sink). The floor along the back wall is clear. ')


VERA_SKROT = ('Vera, a middle-aged woman (the same woman as in the Vera images, same face): tall, angular face, high cheekbones, pale blue-grey eyes, firm thin mouth, fair skin, bare natural face; '
              'light-blond hair with grey strands pinned up in a neat low bun; black tailored blazer over a cream blouse with a round neckline, black trousers, black flats. ')
AGA_SKROT = ('Aga, Vera\'s grown-up daughter, a young woman (the same young woman as in the Aga images, same face): soft jaw, large dark-brown eyes, small straight nose; '
             'dark-brown chin-length bob with a side parting; loose taupe crew-neck sweater, blue jeans, white sneakers. ')


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def z_briefu(brief, uj):
    t = open(os.path.join(REPO, brief), encoding='utf-8').read()
    m = re.search(r'^#### Blok \d+ — [^\n]*?' + re.escape(uj) + r'(?![\w-])[^\n]*$', t, re.M)
    seg = t[m.start():m.start() + 12000]
    p = re.search(r'```text\n(.*?)\n```', seg, re.S).group(1).strip()
    n = re.search(r'Negative prompt:\n```text\n(.*?)\n```', seg, re.S).group(1).strip()
    return p, n


def adaptuj(p):
    p = p.replace('the same drawing style as the attached STYL frames and the attached input images', 'the same drawing style as the attached input images')
    p = p.replace('the attached base image K1 from this chat', 'image 1 (base image K1)')
    p = p.replace('the attached kitchen image M10_mirrored.png, already mirrored — use as is', 'image 2 (M10_mirrored), already mirrored — use as is')
    p = p.replace('the attached kitchen image M10_mirrored.png', 'image 2')
    p = p.replace('the attached Marek P3 images', 'the attached Marek images')
    return p


def buduj(z, skrot=None):
    p, n = z_briefu(z['brief'], z['uj'])
    p = adaptuj(p)
    uzyto_skrot = False
    if z['uj'] == 'UJ11-09':
        p = p.replace(' RULES:', PROPS_09 + ' RULES:', 1)
    pp = POPR.get(z['uj'], {})
    for a, b in pp.get('zam', []):
        if p.count(a) != 1:
            raise ValueError(f'poprawka {z["uj"]}: fragment nie wystepuje dokladnie raz: {a[:50]}')
        p = p.replace(a, b)
    if pp.get('tlo'):
        i = p.index('THE KITCHEN (')
        j = p.index('CHARACTERS: ')
        p = p[:i] + pp['tlo'] + p[j:]
    if pp.get('neg'):
        n = n + ', ' + pp['neg']
    pref = [z['prefiks']]
    zloz = lambda t: pref[0] + t + ' AVOID (must not appear): ' + n + '.'
    pr = zloz(p)
    krok = 0
    if len(pr.split()) > LIMIT_SLOW - 10 and 'THE KITCHEN (' in p:   # poziom 1: krotszy opis kuchni (K1 jest referencja)
        i = p.index('THE KITCHEN (')
        j = p.index('CAMERA', i)
        p = p[:i] + KUCH_SKROT + p[j:]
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
                if len(pr.split()) > LIMIT_SLOW - 10:   # poziom 4: opisy postaci tylko wlosy i ubior (twarz z referencji)
                    i = p.index('CHARACTERS: ')
                    j = p.index(' SHOT', i)
                    ch = 'CHARACTERS: '
                    if 'Aga, Vera' in p[i:j]:
                        ch += 'Aga, a young woman (same face as the Aga images): dark-brown chin-length bob with a side parting; loose taupe crew-neck sweater, blue jeans, white sneakers. '
                    if 'Vera, a middle-aged' in p[i:j]:
                        ch += 'Vera, a middle-aged woman (same face as the Vera images): light-blond hair with grey strands in a neat low bun; black tailored blazer over a cream blouse, black trousers, black flats.'
                    p = p[:i] + ch.rstrip() + p[j:]
                    pr = zloz(p)
                    krok = 4
    z['negatyw_tekst'] = n
    z['skrot_kuchni'] = krok
    return pr


def koszt(z):
    m = z['model']
    return round(m['obraz'] + m['wejscie'] * len(z['refs']), 6)


def wer(z):
    return re.search(r'_(v\d+)\.png$', z['plik']).group(1)


def rejestr():
    with open(os.path.join(REPO, REJESTR), encoding='utf-8') as f:
        r = json.load(f)
    return r, round(sum(w.get('usd', 0) for w in r['wpisy']), 6)


def arg(a, n):
    return a[a.index(n) + 1] if n in a and a.index(n) + 1 < len(a) else None


def przygotuj():
    """Kadry telefonu z filmu sc. 2 (0 USD): tylko wycinki z telefonem, bez postaci."""
    from PIL import Image
    os.makedirs(os.path.join(REPO, TU, 'ref_pochodne'), exist_ok=True)
    for t, box, out in ((40, (630, 418, 770, 468), TEL40), (47, (485, 205, 580, 270), TEL47)):
        tmp = os.path.join(REPO, TU, 'ref_pochodne', f'_kadr_{t}.png')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(t), '-i', os.path.join(REPO, FILM), '-frames:v', '1', tmp], check=True)
        im = Image.open(tmp).crop(box)
        im = im.resize((im.width * 6, im.height * 6), Image.LANCZOS)
        im.save(os.path.join(REPO, out))
        os.remove(tmp)
        print(out, sha(out)[:16])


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
    if '--przygotuj' in a:
        przygotuj()
        return 0
    tylko = [x for x in (arg(a, '--tylko') or '').split(',') if x]
    zl = [z for z in ZLECENIA if (z['id'] in tylko if tylko else z['id'] in DOMYSLNE)]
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
    uzyte = sum(w['usd'] for w in rj['wpisy'] if w.get('temat') == TEMAT and w.get('runda') == RUNDA)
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
        if any(w.get('id') == z['id'] + '_START_' + wer(z) and w.get('temat') == TEMAT and w.get('status') == 'ok' for w in rj['wpisy']):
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
        wid = z['id'] + '_START_' + wer(z)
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
        wpis = {'id': wid, 'model': z['model']['model'], 'temat': TEMAT, 'runda': RUNDA, 'tryb': 'od_nowa', 'status': 'ok',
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
