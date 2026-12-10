#!/usr/bin/env python3
"""Fala 2, partia A (zlecenie SEEDREAM-sc9-sc10-FALA2-KLATKI-A, RUNDA 3 z 3, OSTATNIA): UJ10-04, UJ11-06, UJ11-02 (z pomocnicza klatka kadru), UJ10-07.
Zmieniona metoda (sam opis slowny zawiodl): UJ10-04 jawne przypisanie kolorow i telefonow osobom 1-13; UJ11-06 referencja kadru = przyblizony wycinek K1 (0 USD, PIL);
UJ11-02 najpierw pomocnicza klatka ukladu (Marek za biurkiem w 3/4, jedna kartka), potem klatka docelowa z nia jako obraz 1; UJ10-07 5.5, widok z boku, telefon jako waski profil.
Kazda klatka = jedno wywolanie, jedna proba (_v3), pliki v1/v2 nietkniete. Wyniki to KANDYDACI do osobnych Evaluatorow, nie przyjecia.
Negatyw z briefu nieskracany, tylko DOPISYWANY. Limit rundy 0,40 USD lacznie z pomocnicza klatka; razem 7 USD (ECHO-254).
Uzycie:
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala2_klatki_a_r3.py --przygotuj                       (0 USD: wycinek K1 dla UJ11-06)
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala2_klatki_a_r3.py                                   (dry-run, domyslnie)
  python3 -I media/grafika_seedream/E01_sc9_sc10/fala2_klatki_a_r3.py --generuj --limit-usd 0.40 [--tylko ID,ID]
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
LIMIT_RUNDY = 0.40
RUNDA = 'F2A-r3'
WER = 'v3'
LIMIT_LACZNY = 7.0
LIMIT_SLOW = 650
FLASH = {'model': 'dola-seedream-5-0-flash-260915', 'obraz': 0.018, 'wejscie': 0.0, 'nazwa': 'Flash'}
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008, 'nazwa': '5.5'}
MM = 'media/referencje/miejsca/'
MP = 'media/referencje/postacie/'
K1 = TU + 'E01_SC10_BAZA_kuchnia_wieczor_KA_v2.png'
K1_BLIZEJ = TU + 'ref_pochodne/E01_SC10_REF_K1_kadr_blizej_UJ11-06.png'
REF_BIURKO = TU + 'ref_pochodne/E01_SC10_UJ11-02_REF_kadr_v3.png'
UJ10_06 = TU + 'E01_T07_UJ10-06_start_v2.png'
S5 = 'media/blokP1/referencje/zatwierdzone_klatki_S5/E01_S05_gabinet_K1_od_drzwi.jpg'

# id, plik v3, brief, blok-uj, model, refs, prefiks, wid (None = id_START_v3)
F = [
    ('UJ10-04', 'E01_T07_UJ10-04_start_v3.png', B9, 'UJ10-04', M55, [MM + 'M11_SZPITAL_WEJSCIE_KOLEJKA_widok_N.jpg'],
     'IMAGES: 1 = M11 hospital entrance, straight-on facade (keep the place, light and drawing style; the queue is NOT in the image, add it as described). ', None),
    ('UJ11-06', 'E01_SC10_UJ11-06_start_v3.png', B10, 'UJ11-06', M55,
     [K1_BLIZEJ, MP + 'AGA_P3_19_glowny.jpg', MP + 'AGA_P3_19_3_4_lewo.jpg', MP + 'VERA_P3_49_glowny.jpg', MP + 'VERA_P3_49_3_4_prawo.jpg'],
     'IMAGES: 1 = the kitchen K1 in the CLOSER framing wanted for this shot (keep this exact distance, room, layout, colours and light; people about 1.4 times larger than in the wide view); 2-3 = Aga (identity: face, hair); 4-5 = Vera (identity: face, hair). ', None),
    ('UJ11-02_REF', 'ref_pochodne/E01_SC10_UJ11-02_REF_kadr_v3.png', None, 'UJ11-02_REF', M55,
     [S5, MP + 'DABROWSKI_P3_55_glowny.jpg', MP + 'DABROWSKI_P3_55_3_4_lewo.jpg', MP + 'DOKTORANTKA_P3_27_glowny.jpg'],
     'IMAGES: 1 = approved frame of the office seen from the door (office layout, window, desk, lamp, green chair, blackboard, bookshelves); 2-3 = Marek (identity: face, hair); 4 = the doctoral student (identity: face, hair). ', 'UJ11-02_REF_v3'),
    ('UJ11-02', 'E01_SC10_UJ11-02_start_v3.png', B10, 'UJ11-02', M55,
     [REF_BIURKO, MM + 'M04_UW_GABINET_DABROWSKIEGO_glowny.jpg', MP + 'DABROWSKI_P3_55_glowny.jpg', MP + 'DABROWSKI_P3_55_3_4_lewo.jpg', MP + 'DOKTORANTKA_P3_27_glowny.jpg'],
     'IMAGES: 1 = LAYOUT frame of this scene: copy the desk, the ONE sheet, Marek (behind the desk, 3/4 view, hands on the desk, BUT his eyes on the sheet, not at the camera), the doctoral student (left of him, leaning, ONLY her LEFT hand on the desk, eyes open on the sheet) and the faded colours; 2 = M04 office (room); 3-4 = Marek (identity); 5 = the doctoral student (identity). ', None),
    ('UJ10-07', 'E01_T07_UJ10-07_start_v3.png', B9, 'UJ10-07', M55, [UJ10_06, MP + 'KAROLINA_19_glowny.jpg', MP + 'KAROLINA_19_3_4_prawo.jpg'],
     'IMAGES: 1 = the phone (its look only: rose-copper metal frame, light-blue back, no logo; do NOT copy the front view or its viewing angle); 2-3 = Karolina (skin tone and sleeves only; NO face, NO hair). ', None),
]
DOMYSLNE = [x[0] for x in F]
ZLECENIA = [{'id': a, 'plik': TU + b, 'brief': c, 'uj': d, 'model': e, 'refs': f, 'prefiks': g, 'wid': h or (a + '_START_' + WER)} for a, b, c, d, e, f, g, h in F]

STYLE_ANIME = ('STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art, natural semi-realistic proportions, muted natural colours, painted illustration look; '
               'the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, the picture fills the whole frame from edge to edge. ')
NEG_BAZA = ('text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, head bow, open mouth, looking at camera, motion blur, '
            'kiss, hand on her shoulder, readable paper, two sheets, stack of loose papers, papers on the floor, Marek in profile, Marek at the end of the desk, both hands of the doctoral student on the desk, closed eyes, vivid saturated colours')
POMOC_02 = (STYLE_ANIME + 'TIME AND LIGHT: Warsaw, about 15 years ago, daytime: daylight from the office window and a warm desk lamp; colour grade clearly faded and desaturated, washed-out muted colours, like a memory. '
            'LOCATION: exactly the office of image 1, seen straight on from the door, static camera, the whole room visible: window ahead, wooden desk across the room in front of the window with a desk lamp and binders, green office chair behind the desk, blackboard at the left, bookshelves at the right. '
            'CHARACTERS: Marek, a grey-haired middle-aged man (same face as the Marek images): short neat grey hair, clean-shaven, navy V-neck sweater over a cream collared shirt, grey-brown trousers. '
            'And the doctoral student, a young woman (same face as image 4): ash-blond shoulder-length hair, cream linen blouse with a band collar, sleeves rolled up, black trousers. '
            'SHOT: both people are in the RIGHT half of the frame. Marek sits BEHIND the desk on the green chair, his body turned in a 3/4 view toward the camera (not in profile, not at the end of the desk), both his hands resting on the desk, his eyes on the paper. '
            'The doctoral student stands at the desk on the frame-LEFT side of him, leaning slightly over it, ONLY her LEFT hand resting on the desktop, her right arm hanging at her side, her eyes OPEN and looking down at the sheet. '
            'On the desk lies exactly ONE sheet of paper with plain unmarked texture between them, and nothing else loose: no other papers on the desk, none on the floor. '
            'RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; mouths closed; five fingers on each visible hand; upright posture; no text anywhere. ')

POPR = {
    'UJ10-04': {
        'zam': [('Everyone stands side-on or with the back to the camera, facing frame-LEFT toward the entrance;',
                 'Every person is in profile or seen from behind, head turned toward frame-LEFT toward the entrance, no one looks at the camera;'),
                ('Ordinary muted clothes (grey, navy, beige, brown jackets and coats), different ages, NO face masks; nobody in an olive-green jacket, nobody in a yellow sweater; the 4th and the 9th person look at a phone held in the RIGHT hand, screen dark.',
                 'CLOTHING, person by person from the entrance toward frame-right: 1 charcoal-grey jacket, black trousers; 2 navy coat, grey trousers; 3 black coat, dark-grey trousers; 4 beige jacket, dark-brown trousers, PHONE; '
                 '5 brown coat, black trousers; 6 light-grey jacket, navy trousers; 7 black coat, blue jeans; 8 cream-beige coat, grey trousers; 9 white-haired older man, dark-grey coat, PHONE; 10 brown jacket, black trousers; '
                 '11 navy jacket, grey trousers; 12 black coat, brown trousers; 13 grey coat, black trousers. NO green, olive or khaki clothing on anyone; no yellow; NO face masks. '
                 'Exactly TWO phones in the whole image: person 4 and person 9, each held in the RIGHT hand in front of the chest, screen dark; every other person holds nothing, hands in pockets or hanging down.')],
        'neg': 'green jacket, khaki, green clothing, face toward camera, a phone in anyone except person 4 and person 9'},
    'UJ11-06': {
        'zam': [('medium two-shot.', "medium two-shot at the closer framing of image 1: Aga's head is about one tenth of the frame height, her whole mouth clearly visible."),
                ("CAMERA KA, CLOSER AND LOWER: the same direction as the wide KA view, moved forward into the kitchen: the refrigerator and the counter at the left, the doorway in the middle, the round table with its back chair and the dresser at the right; people and furniture about one and a half times larger than in the wide view.",
                 "CAMERA: exactly the framing of image 1 (refrigerator and counter at the left, doorway in the middle, round table with its back chair and the dresser at the right)."),
                ("Frame-LEFT: Aga stands side-on to the camera at the open refrigerator, its door swung open to the left on its left hinges, her RIGHT hand on the door handle, her eyes on the inside of the refrigerator, her face in clear profile with her whole mouth visible.",
                 "Frame-LEFT: Aga stands in front of the refrigerator, whose door is hinged on its LEFT edge and swung wide open (about 90 degrees) toward frame-LEFT, its handle on the right edge of the door; it never opens toward frame-right. Her RIGHT hand rests on the open door; her body and her face in clear profile are turned toward frame-RIGHT, toward Vera, her eyes on Vera, her whole mouth visible."),
                ('Exactly ONE folded dish towel lies on the counter next to the stove.', "Exactly ONE folded dish towel and the pot's lid, lying flat, on the counter next to the stove.")],
        'neg': 'fridge door hinged on the right, fridge door opening toward frame-right, fridge door closed, Aga looking away from Vera'},
    'UJ11-02': {
        'zam': [('Marek sits behind the desk on the green chair, facing the camera in a 3/4 view, in the right part of the gap;',
                 'Marek sits BEHIND the desk on the green chair, his body turned in a 3/4 view toward the camera (as in image 1), in the right part of the gap;'),
                ("her LEFT palm on the desktop, too close to him; both look down at exactly ONE sheet of paper on the desk;",
                 "ONLY her LEFT hand rests on the desktop, her right arm hangs at her side; her eyes are open and look down at the sheet; both look down at exactly ONE sheet of paper on the desk, no other loose sheets, no stack, nothing on the floor;"),
                ('colour grade slightly faded and desaturated, like the other flashback scenes of this series.',
                 'colour grade clearly faded and desaturated, washed-out muted colours, like a memory.')],
        'neg': 'two sheets, stack of loose papers, papers on the floor, Marek in profile, Marek at the end of the desk, both hands of the doctoral student on the desk, closed eyes, vivid saturated colours'},
    'UJ10-07': {
        'zam': [("close shot of two hands from the side and slightly from below (from Karolina's front-right): the phone held upright in BOTH hands at lap height; its screen is turned away from the camera at a steep angle so that only its bright glow on the thumbs and fingers is visible, NOT its content; the LEFT hand holds the left side and back of the phone, the RIGHT hand the right side; both thumbs raised just above the lower part of the screen.",
                 "low side view of two hands, the camera at the SIDE of the hands and slightly BELOW them, looking up and across (NOT from above, NOT from behind the hands): the phone is held upright in BOTH hands at lap height and seen almost exactly EDGE-ON, as a narrow vertical slab only about one eighth of the frame wide: the thin rose-copper side edge with just a sliver of the light-blue back; its glass screen faces frame-RIGHT, away from the camera, and is never visible. "
                 "Both thumbs lie on the screen side of the slab (frame-right of it) and their tips and nails are bathed in a cool-white glow; the four other fingers of each hand wrap around the back of the phone (frame-left of the slab) and are hidden behind it."),
                ('dark screen with a thin bezel, rose-copper', 'very slim, rose-copper'),
                ('ten fingers in total, no third hand', 'only two thumbs and the fingertips are visible, the other four fingers of each hand hidden behind the phone, no extra finger below it, no third hand'),
                ('the only strong light is the glow of the phone screen;', 'the only strong light is a cool-white glow on the thumbs and fingertips, spilling from the screen side of the phone;')],
        'neg': 'visible screen, large flat blue surface, view from above, translucent fingers, extra finger below phone'},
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
    if z['brief'] is None:   # pomocnicza klatka: pelny prompt wlasny
        n = NEG_BAZA
        z['negatyw_tekst'] = n
        z['skrot_kuchni'] = 0
        return z['prefiks'] + POMOC_02 + ' AVOID (must not appear): ' + n + '.'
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
                    if len(pr.split()) > LIMIT_SLOW - 10 and 'CAMERA: exactly the framing of image 1' in p:   # poziom 5: kadr daje referencja 1, bez osobnego zdania CAMERA
                        i = p.index('CAMERA: exactly the framing of image 1')
                        j = p.index('CHARACTERS: ')
                        p = p[:i] + p[j:]
                        p = p.replace(' The floor along the back wall is clear.', '')
                        pref[0] = pref[0].replace('keep this exact distance, room, layout, colours and light; people about 1.4 times larger than in the wide view', 'keep exactly its distance, room, layout, colours, light')
                        pr = zloz(p)
                        krok = 5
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
    """0 USD: przyblizony wycinek K1 (kadr blizej) jako referencja kadru dla UJ11-06; nic nie jest wysylane."""
    from PIL import Image
    out = os.path.join(REPO, K1_BLIZEJ)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out):
        print('juz istnieje', K1_BLIZEJ, sha(K1_BLIZEJ)[:16])
        return
    im = Image.open(os.path.join(REPO, K1))
    im.crop((330, 330, 2230, 1397)).resize((2560, 1438), Image.LANCZOS).save(out)
    print(K1_BLIZEJ, sha(K1_BLIZEJ)[:16])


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
        print('ODMOWA: --generuj wymaga --limit-usd N (0 < N <= 0.40). Nic nie wyslano.')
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
        if any(w.get('id') == z['wid'] and w.get('temat') == TEMAT and w.get('status') == 'ok' for w in rj['wpisy']):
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
        wid = z['wid']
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
