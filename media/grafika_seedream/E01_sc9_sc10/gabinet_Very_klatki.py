#!/usr/bin/env python3
"""Gabinet Very, sc. 10: klatki UJ11-26...44 START (19) + UJ11-35 KONIEC (1) = 20 klatek (ECHO-300: nowe klatki bez pliku generujemy
eksperymentalnie na Seedream 5 Flash, ok. 0,018 USD/klatka; klatka, ktora nie wyjdzie, idzie na 5.5 i liczy sie do rund, ECHO-280: maks. 3).
Referencje: cztery zaakceptowane bazy BV1 v5, BV2 v5, BV3 v7, BV4 v5 (FC_BV1_BV4_V5.md) + wycinki tych baz (lokalnie, 0 USD, tylko w pamieci)
+ wyglad postaci z paczek referencji (VERA_P3_49_*, AGA_P3_19_*), ECHO-259/260 (ponowne uzycie). Bez tekstu w obrazie; Vera mowi po polsku (ECHO-319).
Bramki: SHA czterech baz = FC, 3 rundy 5.5 na klatke, limit kosztu, KONIEC tylko po przyjetym STARCIE tej pary (meta: id, SHA, status inny niz KANDYDAT), brak nadpisywania, prompt <= 650 slow.
Bramka kompletnosci ECHO-263 (4 frazy opisu slownego lab pakietu A) jest GLOBALNA i dotyczy laboratorium sc. 7-8; tutaj nie jest zmieniana ani omijana.
Uzycie (z korzenia repo):
  python3 -I media/grafika_seedream/E01_sc9_sc10/gabinet_Very_klatki.py                         DRY-RUN (domyslnie; 0 USD, zero polaczen sieciowych)
  python3 -I ... --generuj --tylko UJ11-26_START --limit-usd 0.10                               Flash, 1 klatka (pilot, nie liczy sie do rund)
  python3 -I ... --generuj --tylko UJ11-26_START --model 5.5 --runda 1 --limit-usd 0.10         5.5, runda 1 z 3
  python3 -I ... --generuj --tylko UJ11-35_KONIEC --przyjeta UJ11-35_START=PLIK --limit-usd 0.10
Autoryzacja: stala `Bearer proxy-injected` (klucz wstrzykuje proxy).
"""
import base64, hashlib, io, json, os, re, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
RP = TU + 'ref_pochodne/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
FC_BV = TU + 'FC_BV1_BV4_V5.md'
TEMAT = 'SEEDREAM-sc10-GABINET-KLATKI'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_SLOW = 650
MAX_RUND = 3            # rundy 5.5 na klatke (ECHO-280); proba Flash to pilot i sie nie liczy (ECHO-300)
MAX_FLASH = 1           # jeden pilot Flash na klatke
LIMIT_WYWOLANIA = 0.50  # twardy sufit --limit-usd na jedno uruchomienie
FLASH = {'model': 'dola-seedream-5-0-flash-260915', 'obraz': 0.018, 'wejscie': 0.0, 'nazwa': 'Flash', 'limit_ref': 10}
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008, 'nazwa': '5.5', 'limit_ref': 10}

BV = {   # klucz: (plik, prefiks SHA-256 z FC_BV1_BV4_V5.md)
    'BV1': (TU + 'E01_SC10_BV1_gabinet_Very_przed_r2_lokalny_v5.png', '37609002'),
    'BV2': (TU + 'E01_SC10_BV2_gabinet_Very_w_trakcie_r1_lokalny_v5.png', 'f6e3f5bb'),
    'BV3': (TU + 'E01_SC10_BV3_gabinet_Very_drzwi_r2_lokalny_v7.png', '24643678'),
    'BV4': (TU + 'E01_SC10_BV4_gabinet_Very_z_boku_r2_lokalny_v5.png', 'c59362fb'),
}
MP = 'media/referencje/postacie/'
VERA = [MP + 'VERA_P3_49_glowny.jpg', MP + 'VERA_P3_49_3_4_prawo.jpg']
AGA = [MP + 'AGA_P3_19_glowny.jpg', MP + 'AGA_P3_19_3_4_lewo.jpg']

STYLE = ('STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a '
         'feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as image 1. '
         'FORMAT: one single still image, landscape 16:9 widescreen, full frame, no black bars, no borders, no panel frames. '
         'TIME AND LIGHT: Warsaw, about 15 years ago, a few weeks later, daytime: cold, empty, even light from the ceiling fixture and the bright corridor, '
         'colour grade slightly faded. ')
VERA_T = ('Vera, a middle-aged woman (same face as the Vera face images): tall, angular face, high cheekbones, pale blue-grey eyes, firm thin mouth, fair skin, '
          'bare natural face; light-blond hair with grey strands pinned up in a neat low bun; black tailored blazer over a cream blouse with a round neckline, '
          'black trousers, black flat shoes. ')
AGA_T = ("Aga, Vera's grown-up daughter, a young woman (same face as the Aga face images): soft jaw, large dark-brown eyes, small straight nose; "
         'dark-brown chin-length bob with a side parting; loose taupe crew-neck sweater, blue jeans, white sneakers. ')
NEG = ('text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, '
       'extra limbs, duplicated person, extra person, mirrored copy of a person, reflection of a person, bowing, head bow, open mouth, looking at camera, '
       'motion blur, window, curtains, sunbeams, readable book titles, faces in photos, third box, second suitcase, extra chair, tears, closed door')

ROOM_PRZED = ('the left wall with a tall dark-brown bookshelf full of books and exactly THREE framed pictures with soft unreadable content, exactly ONE open '
              'cardboard box (box A) half full of books at the left end of the desk, exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase '
              'on the floor under the left wall')
ROOM_TRAKCIE = ('the left wall with a half-empty bookshelf, exactly ONE framed picture and two lighter rectangles where frames hung, exactly ONE open cardboard '
                'box (box A) with books at the left end of the desk, exactly ONE taped-shut cardboard box (box B) and exactly ONE closed suitcase on the floor under the left wall')
DRZWI = ('the door in the right wall is fully OPEN inward, its leaf flat against the wall; behind it a bright empty corridor, softly out of focus; '
         'exactly ONE plain wooden slat-back chair with a woven seat at the right end of the desk')

# id, rodzaj, baza (klucz BV), wycinek (klucz BV, box 16:9) lub None, postacie, wersja pokoju, kadr/aparat, SHOT
F = [
    ('UJ11-26', 'START', 'BV1', None, ['Vera'], ROOM_PRZED + '; ' + DRZWI,
     'medium shot from the knees up, static camera at eye level',
     'Vera alone, standing in 3/4 view at the left end of the desk next to the bookshelf, her body turned slightly frame-left, her RIGHT hand on the spine of one book on the shelf at chest height, her LEFT hand hanging relaxed, head turned toward the shelf; calm and methodical; her lips are closed.'),
    ('UJ11-27', 'START', 'BV1', (240, 260, 1520, 980), ['hands'], 'the left wall with exactly THREE framed pictures with soft unreadable content, the edge of the bookshelf, the edge of the open cardboard box (box A) with books',
     'tight insert close-up along the wall, static camera, slightly from the side',
     'only the two hands of an adult woman in black blazer sleeves with cream blouse cuffs lift one framed picture off its nail on the wall; the BACK of the frame (plain brown backing board) faces the camera; two other frames stay on the wall; no face, no head, no body in the frame; exactly TWO hands, five fingers each.'),
    ('UJ11-28', 'START', 'BV3', None, ['Aga'], DRZWI + '; the desk with the open cardboard box (box A) at frame-left',
     'full-length shot, static camera inside the room at eye level, looking at the door',
     'Aga alone, standing in the open doorway on the threshold, facing into the room, arms hanging along her body, hands empty, not touching the door; her head turned toward frame-left; calm, watching; her lips are closed.'),
    ('UJ11-29', 'START', 'BV3', (1380, 100, 2560, 764), ['Aga'], DRZWI,
     'medium close-up from the waist up, static camera at eye level',
     'Aga alone in the doorway, from the waist up, 3/4 view, her face turned toward frame-left, looking toward frame-left; behind her the door frame and the bright corridor out of focus; her hands out of frame; her lips are closed.'),
    ('UJ11-30', 'START', 'BV2', (700, 300, 1980, 1020), ['Vera'], ROOM_TRAKCIE,
     'close-up from the side, static camera slightly above eye level',
     'Vera alone, seen from the side in 3/4 view, looking down into the open cardboard box (box A) on the desk, exactly ONE book in her RIGHT hand just above the box, her LEFT hand resting on the desk edge; her hands at the bottom of the frame; her lips are closed.'),
    ('UJ11-31', 'START', 'BV3', (1560, 250, 2300, 666), ['Aga'], DRZWI,
     'close-up from the chest up, static camera at eye level, closer than a waist shot',
     'Aga alone in the doorway, from the chest up, 3/4 view, face turned toward frame-left; the door frame and corridor behind her out of focus; her lips are closed.'),
    ('UJ11-32', 'START', 'BV2', (600, 100, 2000, 888), ['Vera'], ROOM_TRAKCIE,
     'medium shot at the desk from a higher angle, static camera',
     'Vera alone, from the waist up, standing at the left end of the desk, looking down into the open cardboard box (box A); exactly ONE book in her RIGHT hand held above the box; her LEFT hand on the desk; her lips are closed.'),
    ('UJ11-33', 'START', 'BV3', (1650, 300, 2250, 637), ['Aga'], DRZWI,
     'big close-up of the face, static camera at eye level',
     'Aga alone in the doorway, face filling about 60 percent of the frame height, 3/4 view, face turned toward frame-left, lips pressed together and closed; the corridor behind her only a soft bright blur.'),
    ('UJ11-34', 'START', 'BV2', (150, 150, 1070, 668), ['Vera'], 'the wall with exactly ONE framed picture and two lighter rectangles where frames hung, the edge of the half-empty bookshelf',
     'close-up, static camera at eye level',
     'Vera alone, from the shoulders up, 3/4 view turned more toward the camera than in a side view, her face turned toward frame-right, looking at her daughter off-frame; her hands out of frame and still; honest calm face; her lips are closed.'),
    ('UJ11-35', 'START', 'BV4', None, ['Aga', 'Vera'], ROOM_TRAKCIE + '; ' + DRZWI,
     'wide shot of the whole office, static camera in the back-right of the room as in image 1',
     'Frame-left: Vera standing next to the open box A at the left end of the desk, turned toward frame-right, looking at Aga. Frame-right: Aga standing in the open doorway at the right edge of the frame, full length, arms along her body, looking toward frame-left; clear floor between the door and the chair; both lips closed.'),
    ('UJ11-35', 'KONIEC', 'BV4', None, ['Aga', 'Vera'], ROOM_TRAKCIE + '; ' + DRZWI,
     'wide shot of the whole office, static camera exactly as in image 1',
     'Frame-left: Vera standing next to the open box A at the left end of the desk, looking at Aga. Frame-right: Aga SITTING on the wooden chair at the right end of the desk, turned toward frame-left, hands on her knees, looking at her mother; the chair pulled slightly back from the desk; both lips closed.'),
    ('UJ11-36', 'START', 'BV4', (1300, 640, 2300, 1202), ['Aga', 'Vera'], 'the open door and the bright corridor behind, the desk end softly out of focus; exactly ONE plain wooden slat-back chair',
     'medium two-shot from slightly below eye level, static camera, Aga seated large in the foreground at frame-right, Vera standing at the left edge of the frame',
     'Frame-right: Aga SEATED on the wooden slat-back chair, 3/4 view, hands on her knees, looking toward frame-left and slightly up at her mother, lips closed. '
     'Frame-left edge: Vera STANDING, shown from the waist up and cut by the left frame edge, in the black tailored blazer over the cream blouse, her light-blond grey-streaked hair in the low bun, looking down at Aga, lips closed. '
     'The two are two DIFFERENT women with different faces and different clothes: the standing blond woman in black is Vera (older, taller, angular face), the seated dark-haired young woman in the taupe sweater is Aga; nobody else.'),
    ('UJ11-37', 'START', 'BV2', (300, 300, 1400, 919), ['Vera'], ROOM_TRAKCIE,
     'medium close-up from the waist up, static camera from a lower angle',
     'Vera alone, standing, from the waist up, 3/4 view, looking toward frame-right and slightly down (at her seated daughter off-frame); her hands lowered; calm; her lips are closed.'),
    ('UJ11-38', 'START', 'BV3', (1350, 400, 2000, 766), ['Aga'], 'the open door frame and the bright corridor behind her, only a soft blur',
     'big close-up of the face, static camera, different size than a chest close-up',
     'Aga alone, seated, face filling about 60 percent of the frame height, 3/4 view, looking toward frame-left and slightly up; waiting expression; her lips are closed.'),
    ('UJ11-39', 'START', 'BV2', (400, 200, 1900, 1044), ['Vera'], ROOM_TRAKCIE,
     'medium shot from the waist up, static camera at eye level',
     'Vera alone, standing at the left end of the desk next to the open box A, both hands resting flat on the desk top, 3/4 view, looking toward frame-right at her daughter off-frame; her lips are closed.'),
    ('UJ11-40', 'START', 'BV4', (1000, 500, 2100, 1119), ['Aga', 'Vera'], ROOM_TRAKCIE,
     'medium two-shot from the side, from the waist up, static camera at eye level',
     'Frame-left: Vera standing at the desk, looking down at the box, her hands near the box. Frame-right: Aga SEATED on the wooden chair, looking at her mother. The desk lies between them. Nobody is close to the camera; both lips closed.'),
    ('UJ11-41', 'START', 'BV3', (1250, 350, 2150, 856), ['Aga'], 'the open door frame and the bright corridor behind her, only a soft blur',
     'close-up from the chest up, static camera at eye level',
     'Aga alone, seated, 3/4 view, looking toward frame-left and slightly up, steady gaze; her lips are closed.'),
    ('UJ11-42', 'START', 'BV2', (200, 250, 1200, 813), ['Vera'], 'the wall with exactly ONE framed picture and two lighter rectangles, the edge of the half-empty bookshelf',
     'close-up, static camera at eye level',
     'Vera alone, from the shoulders up, 3/4 view, looking toward frame-right at her daughter off-frame, silent; her hands out of frame; her lips are closed.'),
    ('UJ11-43', 'START', 'BV4', (900, 350, 2100, 1025), ['Aga', 'Vera'], ROOM_TRAKCIE,
     'medium two-shot from the side, from a higher camera angle than a waist-level shot, static',
     'Frame-left: Vera standing turned toward the open box A, both hands resting on the box edge. Frame-right: Aga SEATED on the wooden chair, looking at her mother. Both motionless; nobody close to the camera; both lips closed.'),
    ('UJ11-44', 'START', 'BV4', None, ['Aga', 'Vera'], ROOM_TRAKCIE + '; ' + DRZWI + '; exactly TWO boxes and ONE suitcase in the whole room',
     'wide shot of the whole office, static camera as in image 1',
     'Frame-left: Vera standing at the shelf end of the desk next to box A, her RIGHT hand reaching toward a book on the shelf, her LEFT hand on the box. Frame-right: Aga SEATED on the wooden chair, watching her mother; the door open; both lips closed.'),
]
JAWNE_ROLE = {'UJ11-36'}   # dwie postacie: prompt wprost mowi, ktory obraz to ktora kobieta (poprawka UJ11-36, ECHO-306/307)
POTRZEBNE_BV2 = {'UJ11-44'}   # druga baza (BV2) jako wzorzec pustej polki


def _sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def klucz(f):
    return f'{f[0]}_{f[1]}'


def wycinek_bajty(bv, box):
    """Lokalny wycinek bazy -> 2560x1440 PNG w pamieci (0 USD, nic nie zapisuje)."""
    from PIL import Image
    im = Image.open(os.path.join(REPO, BV[bv][0])).convert('RGB')
    c = im.crop(box).resize((2560, 1440), Image.LANCZOS)
    b = io.BytesIO()
    c.save(b, 'PNG')
    return b.getvalue()


def refy(f, przyjeta=None):
    """Lista referencji: (rola, sciezka|None, wycinek|None). Kolejnosc: wycinek, baza, [start przyjety], [BV2], twarze."""
    uj, rodzaj, bv, box, kto, *_ = f
    r = []
    if box:
        r.append(('crop of the base room (the exact framing: keep walls, furniture, finish)', None, (bv, box)))
    r.append(('full base room ' + bv + ' (accepted master of this office: layout, finish, boxes, suitcase, door)', BV[bv][0], None))
    if rodzaj == 'KONIEC':
        r.append(('accepted START frame of this shot (same room, same people, same outfits)', przyjeta or '<OCZEKUJE: przyjety START>', None))
    if uj in POTRZEBNE_BV2:
        r.append(('full base room BV2 (half-empty shelf state)', BV['BV2'][0], None))
    if 'Aga' in kto:
        r.append(('Aga face images (identity only, not their pose)', AGA[0], None))
        r.append(('Aga face', AGA[1], None))
    if 'Vera' in kto:
        r.append(('Vera face images (identity only, not their pose)', VERA[0], None))
        r.append(('Vera face', VERA[1], None))
    return r


def prompt(f, przyjeta=None):
    uj, rodzaj, bv, box, kto, room, lens, shot = f
    R = refy(f, przyjeta)
    cz = []
    for i, (rola, _, _) in enumerate(R, 1):
        cz.append(f'{i} = {rola}')
    imgs = 'IMAGES: ' + '; '.join(cz) + '. '
    if uj in JAWNE_ROLE:
        ia = [i for i, (rola, p, _) in enumerate(R, 1) if p and 'AGA_P3' in p]
        iv = [i for i, (rola, p, _) in enumerate(R, 1) if p and 'VERA_P3' in p]
        imgs += (f'IDENTITY: images {ia[0]}-{ia[-1]} show Aga, the SEATED young woman with dark-brown hair; images {iv[0]}-{iv[-1]} show Vera, the STANDING older woman '
                 'with light-blond hair, black blazer; the two are different people and must not share a face. ')
    ludzie = [k for k in kto if k in ('Aga', 'Vera')]
    chars = ''
    if 'Aga' in ludzie:
        chars += AGA_T
    if 'Vera' in ludzie:
        chars += VERA_T
    if ludzie:
        chars = 'CHARACTERS: ' + chars
    if ludzie == ['Aga'] or ludzie == ['Vera']:
        rules = (f'RULES: exactly ONE person in the whole frame, {ludzie[0]}, a single figure, no second copy, no reflection, nobody in the background; ')
    elif ludzie:
        rules = 'RULES: exactly TWO people in the whole frame, exactly ONE Aga and exactly ONE Vera, each appearing once, no third figure, no second copy, no reflection; '
    else:
        rules = 'RULES: exactly TWO hands and no other part of any person in the whole frame; '
    rules += ('no readable text, letters, numbers, logos or captions anywhere (book spines, backs of frames and boxes show plain unmarked texture); '
              'every visible person has the lips closed; five fingers on every hand; the room is exactly the room of the images (layout, wall colour, finish, door, desk, chair, boxes, suitcase unchanged); static camera, crisp focus.')
    p = (imgs + STYLE + 'LOCATION: Vera\'s university office, the same room as the images: ' + room + '. ' + chars +
         'SHOT (' + ('START' if rodzaj == 'START' else 'END') + ' FRAME): ' + lens + '. ' + shot + ' ' + rules)
    neg = NEG
    if 'Aga' in ludzie and 'Vera' not in ludzie:
        neg += ', Vera, second woman'
    if 'Vera' in ludzie and 'Aga' not in ludzie:
        neg += ', Aga, second woman'
    if uj in JAWNE_ROLE:
        neg += ', two identical faces, two women in grey sweaters, dark-haired standing woman, blond seated woman'
    if not ludzie:
        neg += ', face, head, body, third hand'
    return p + ' AVOID (must not appear): ' + neg + '.', neg


def koszt(f, model):
    return round(model['obraz'] + model['wejscie'] * len(refy(f)), 6)


def kosztorys():
    fl = sum(koszt(f, FLASH) for f in F)
    m55 = [koszt(f, M55) for f in F]
    return {'flash_1x': round(fl, 3), 'flash_3x': round(3 * fl, 3), 'm55_1x': round(sum(m55), 3),
            'maks_flash_pilot_plus_3x55': round(fl + 3 * sum(m55), 3)}


def arg(a, n):
    return a[a.index(n) + 1] if n in a and a.index(n) + 1 < len(a) else None


def bramki_baz():
    """Sciezka i SHA-256 czterech baz = FC; brak lub zmiana -> lista bledow."""
    bl = []
    try:
        fc = open(os.path.join(REPO, FC_BV), encoding='utf-8').read()
    except OSError:
        return [f'brak {FC_BV}']
    if 'ZAAKCEPTOWANE' not in fc:
        bl.append('FC_BV1_BV4_V5.md bez werdyktu ZAAKCEPTOWANE')
    for k, (p, pref) in BV.items():
        if not os.path.exists(os.path.join(REPO, p)):
            bl.append(f'brak bazy {k}: {p}')
        elif not sha(p).startswith(pref):
            bl.append(f'SHA bazy {k} rozni sie od FC ({pref})')
        elif pref not in fc:
            bl.append(f'prefiks SHA {k} nie wystepuje w FC')
    for p in VERA + AGA:
        if not os.path.exists(os.path.join(REPO, p)):
            bl.append(f'brak referencji postaci {p}')
    return bl


def kontrola_promptu(f):
    p, _ = prompt(f)
    b = []
    n = len(p.split())
    if n > LIMIT_SLOW:
        b.append(f'{n} slow > {LIMIT_SLOW}')
    for fr in ('exactly', 'lips closed', 'no readable text', 'AVOID (must not appear):'):   # 4 frazy gabinetu (nie ECHO-263 lab; tego nie luzujemy)
        if fr not in p:
            b.append(f'brak frazy "{fr}"')
    if re.search(r'[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]', p):
        b.append('polskie znaki w prompcie')
    if re.search(r'\b\d{1,2}[- ]?(years?[- ]old|year-old)', p) or re.search(r'\baged \d', p):
        b.append('wiek liczba (ECHO-223)')
    return b


def wyjscie(f, model, runda):
    kind = 'start' if f[1] == 'START' else 'koniec'
    if model is FLASH:
        return f'{TU}E01_SC10_{f[0]}_{kind}_flash_v1.png'
    return f'{TU}E01_SC10_{f[0]}_{kind}_r{runda}.png'   # poprawka 5.5: sufiks _rN (oryginalu Flash nie nadpisuje)


def licz_wpisy(rj, fid, prefiks):
    return sum(1 for w in rj['wpisy'] if w.get('temat') == TEMAT and str(w.get('id', '')).startswith(f'{fid}_{prefiks}') and w.get('status') == 'ok')


def przyjety_start(sciezka, klucz_startu):
    """Bramka KONIEC (U2): START tej samej pary ma plik, meta z tym samym id i SHA oraz status przyjecia (nie KANDYDAT). Lista bledow."""
    if not sciezka:
        return ['brak --przyjeta']
    pelna = os.path.join(REPO, sciezka)
    if not os.path.isfile(pelna):
        return [f'brak pliku {sciezka}']
    mp = os.path.join(REPO, os.path.splitext(sciezka)[0] + '.meta.json')
    try:
        with open(mp, encoding='utf-8') as fh:
            m = json.load(fh)
    except (OSError, ValueError):
        return ['brak lub uszkodzony plik meta przy starcie']
    bl = []
    if m.get('id') != klucz_startu:
        bl.append(f'meta nalezy do {m.get("id")}, a nie do {klucz_startu}')
    if m.get('sha256') != sha(sciezka):
        bl.append('SHA pliku rozni sie od meta')
    st = str(m.get('status', ''))
    if not st.strip() or st.upper().startswith('KANDYDAT'):
        bl.append('status startu to KANDYDAT lub pusty (brak zapisu przyjecia przez Evaluatora i FC)')
    return bl


def rejestr():
    with open(os.path.join(REPO, REJESTR), encoding='utf-8') as f:
        return json.load(f)


def main(a):
    gen = '--generuj' in a
    tylko = [x for x in (arg(a, '--tylko') or '').split(',') if x]
    nazwy = [klucz(f) for f in F]
    for t in tylko:
        if t not in nazwy:
            print(f'ODMOWA: nieznany ID {t} (dozwolone: {", ".join(nazwy)}). Nic nie wyslano.')
            return 2
    model = M55 if arg(a, '--model') == '5.5' else FLASH
    if arg(a, '--model') not in (None, 'flash', '5.5'):
        print('ODMOWA: --model flash|5.5. Nic nie wyslano.')
        return 2
    runda = int(arg(a, '--runda') or 1)
    if model is M55 and not 1 <= runda <= MAX_RUND:
        print('ODMOWA: runda 5.5 poza 1..3 (ECHO-280). Nic nie wyslano.')
        return 2
    prz = {}
    for x in a:
        if re.match(r'^UJ11-\d\d_START=', x):
            prz[x.split('=', 1)[0]] = x.split('=', 1)[1]
    sel = [f for f in F if not tylko or klucz(f) in tylko]
    bl = bramki_baz()
    for b in bl:
        print('BLOKADA:', b)
    suma = 0.0
    for f in sel:
        pr, neg = prompt(f, prz.get(f[0] + '_START') if f[1] == 'KONIEC' else None)
        k = koszt(f, model)
        suma += k
        print(f'== {klucz(f)}  {model["nazwa"]}  wyjscie {wyjscie(f, model, runda)}  (baza {f[2]}, postacie {",".join(f[4])})')
        for i, (rola, p, c) in enumerate(refy(f, prz.get(f[0] + '_START')), 1):
            if c:
                print(f'   ref {i}: wycinek {c[0]} {c[1]} (w pamieci, 0 USD)')
            else:
                ex = (not p.startswith('<')) and os.path.exists(os.path.join(REPO, p))
                print(f'   ref {i}: {p}  {"istnieje " + sha(p)[:12] if ex else "OCZEKUJE"}')
        print(f'   prompt: {len(pr.split())} slow (limit {LIMIT_SLOW}); negatyw w prompcie: {("AVOID (must not appear): " + neg) in pr}; koszt {k:.3f} USD; size {SIZE}')
        for b in kontrola_promptu(f):
            print('   BLAD PROMPTU:', b)
            bl.append(f'{klucz(f)}: {b}')
    print(f'Suma planowana ({model["nazwa"]}): {suma:.3f} USD. Kosztorys pelny: {kosztorys()}')
    if not gen:
        print('DRY-RUN: nic nie wyslano, zadnych polaczen sieciowych.' + (' BLEDY/BLOKADY: ' + str(len(bl)) if bl else ''))
        return 3 if bl else 0
    if len(tylko) != 1:
        print('ODMOWA: --generuj wymaga dokladnie jednego --tylko ID (jedna klatka na wywolanie). Nic nie wyslano.')
        return 2
    try:
        lim = float(arg(a, '--limit-usd') or 0)
    except ValueError:
        lim = 0
    if lim <= 0 or lim > LIMIT_WYWOLANIA or suma > lim + 1e-9:
        print(f'ODMOWA: --generuj wymaga --limit-usd N, szacunek <= N <= {LIMIT_WYWOLANIA}. Nic nie wyslano.')
        return 2
    if bl:
        print('ODMOWA: otwarte blokady (patrz wyzej). Nic nie wyslano.')
        return 2
    f = sel[0]
    fid = klucz(f)
    pst = prz.get(f[0] + '_START') if f[1] == 'KONIEC' else None
    if f[1] == 'KONIEC':
        bs = przyjety_start(pst, f[0] + '_START')
        if bs:
            print('ODMOWA: KONIEC wymaga --przyjeta UJ11-35_START=PLIK przyjetego STARTU tej pary (ECHO-314): ' + '; '.join(bs) + '. Nic nie wyslano.')
            return 2
    rj = rejestr()
    if model is M55:
        ile = licz_wpisy(rj, fid, '5.5_r')
        if ile >= MAX_RUND or runda != ile + 1:
            print(f'ODMOWA: {fid} ma {ile}/3 rund 5.5; wymagana runda {ile + 1} (STOP po 3/3, licznika nie zerujemy). Nic nie wyslano.')
            return 2
        wid = f'{fid}_5.5_r{runda}'
    else:
        if licz_wpisy(rj, fid, 'flash') >= MAX_FLASH:
            print(f'ODMOWA: {fid} ma juz pilot Flash; dalej tylko 5.5 (ECHO-300). Nic nie wyslano.')
            return 2
        wid = f'{fid}_flash_v1'
    pr, neg = prompt(f, pst)
    if len(pr.split()) > LIMIT_SLOW:
        print('ODMOWA: prompt za dlugi. Nic nie wyslano.')
        return 2
    out = wyjscie(f, model, runda)
    if os.path.exists(os.path.join(REPO, out)):
        print(f'ODMOWA: {out} juz istnieje (nie nadpisuje). Nic nie wyslano.')
        return 2
    if any(w.get('id') == wid and w.get('temat') == TEMAT for w in rj['wpisy']):
        print(f'ODMOWA: {wid} ma wpis w rejestrze (w tym blad; ponowienie wymaga decyzji operatora). Nic nie wyslano.')
        return 2
    R = refy(f, pst)
    if len(R) > model['limit_ref']:
        print('ODMOWA: za duzo referencji. Nic nie wyslano.')
        return 2
    img, meta_ref = [], []
    for rola, p, c in R:
        if c:
            raw = wycinek_bajty(*c)
            meta_ref.append({'wycinek': f'{c[0]} {list(c[1])}', 'sha256': _sha_bytes(raw)})
        else:
            if p.startswith('<') or not os.path.exists(os.path.join(REPO, p)):
                print(f'ODMOWA: brak referencji {p}. Nic nie wyslano.')
                return 2
            with open(os.path.join(REPO, p), 'rb') as fh:
                raw = fh.read()
            meta_ref.append({'plik': p, 'sha256': _sha_bytes(raw)})
        mime = 'png' if raw[:4] == b'\x89PNG' else 'jpeg'
        img.append(f'data:image/{mime};base64,' + base64.b64encode(raw).decode())
    import urllib.request   # import sieciowy dopiero tu: dry-run go nie widzi
    body = {'model': model['model'], 'prompt': pr, 'size': SIZE, 'response_format': 'b64_json', 'watermark': False, 'output_format': 'png', 'image': img}
    req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'Authorization': AUTH})
    t0 = time.time()
    try:   # jedna proba, bez ponawiania
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
        dane = base64.b64decode(r['data'][0]['b64_json'])
        if dane[:4] != b'\x89PNG':
            raise ValueError('odpowiedz nie jest PNG')
    except Exception as e:
        info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
        print(f'PRZERWANO na {fid}: {type(e).__name__} {getattr(e, "code", "")} {info}')
        rj['wpisy'].append({'id': wid, 'model': model['model'], 'temat': TEMAT, 'status': 'blad', 'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                            'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None, 'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as fh:
            json.dump(rj, fh, ensure_ascii=False, indent=1); fh.write('\n')
        return 5
    with open(os.path.join(REPO, out), 'xb') as fh:
        fh.write(dane)
    k = koszt(f, model)
    h = sha(out)
    czas = time.strftime('%Y-%m-%d %H:%M:%S')
    rj['wpisy'].append({'id': wid, 'model': model['model'], 'temat': TEMAT, 'tryb': 'od_nowa', 'status': 'ok', 'runda': ('pilot_flash' if model is FLASH else runda),
                        'sha256': h, 'czas': czas, 'usd': k, 'plik': out, 'wejscia': len(R), 'uwaga': 'kwota wg cennika, nie wg rachunku dostawcy'})
    with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as fh:
        json.dump(rj, fh, ensure_ascii=False, indent=1); fh.write('\n')
    meta = {'id': fid, 'plik': out, 'sha256': h, 'model': model['model'], 'size': SIZE, 'czas': czas, 'refs': meta_ref, 'slowa': len(pr.split()),
            'prompt': pr, 'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k, 'usage': r.get('usage'),
            'status': 'KANDYDAT: czeka na niezalezna ocene Evaluatora (zdjecie przed raportem), potem FC; nie przyjety'}
    with open(os.path.join(REPO, out[:-4] + '.meta.json'), 'w', encoding='utf-8') as fh:
        json.dump(meta, fh, ensure_ascii=False, indent=1); fh.write('\n')
    with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as fh:
        fh.write(json.dumps({'czas': czas, 'id': wid, 'runda': 'GABINET', 'model': model['model'], 'size': SIZE, 'refs': meta_ref, 'slowa': meta['slowa'],
                             'prompt_sha256': meta['prompt_sha256'], 'usd': k, 'usage': r.get('usage'), 'sek': round(time.time() - t0, 1), 'plik': out, 'sha256': h}, ensure_ascii=False) + '\n')
    print(out, h, f'{k:.3f} USD')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except (ValueError, AttributeError) as e:
        print(f'ODMOWA: {e}. Nic nie wyslano.')
        sys.exit(2)
