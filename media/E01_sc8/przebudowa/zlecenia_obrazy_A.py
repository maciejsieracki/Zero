#!/usr/bin/env python3
"""ECHO-392, ETAP A obrazow przebudowy sceny 8: klatki G2, G3, G4, G5, G5k (nowe widoki sali wg rzutu v2).
Osobny skrypt obok zlecenia_seedream_G.py (tamten nie jest zmieniany ani luzowany: korzysta z jego stalych i kontroli promptu).
Zgoda: ZGODA_LIMIT_SC8_OBRAZY_V1.json (limit lacznie 1,50 USD dla wszystkich obrazow przebudowy, max 3 rundy na obraz,
jedno wywolanie naraz, dry-run przed kazdym wywolaniem, wpis do rejestru wydatkow). BEZ klipow wideo.
Reguly: ECHO-388 (start z samych referencji tylko przy zmianie widoku, z uzasadnieniem), ECHO-259/260/263/360/366.

Uzycie (z korzenia repo; domyslnie DRY-RUN: zero sieci, zero zapisu):
  python3 -I media/E01_sc8/przebudowa/zlecenia_obrazy_A.py --id G2 [--prompt] [--zal ID=sciezka]
  python3 -I media/E01_sc8/przebudowa/zlecenia_obrazy_A.py --id G2 --generuj [--zal ID=sciezka]   PLATNE, jedno wywolanie
"""
import base64, hashlib, importlib.util, json, os, re, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
spec = importlib.util.spec_from_file_location('G', os.path.join(REPO, 'media/grafika_seedream/E01_sc7_sc8/zlecenia_seedream_G.py'))
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)

REJESTR = G.REJESTR
ZGODA = 'media/E01_sc8/przebudowa/ZGODA_LIMIT_SC8_OBRAZY_V1.json'
TEMAT = 'SEEDREAM-sc8-PRZEBUDOWA-OBRAZY-A'
PREFIKS_TEMATU = 'SEEDREAM-sc8-PRZEBUDOWA'   # wszystkie obrazy przebudowy dziela jeden limit
KAT = 'media/E01_sc8/przebudowa/obrazy_A/'
LOG_WYJATKOW = KAT + 'WYJATKI_KONTYNUACJI_A.jsonl'
MAX_RUND = 3

N95 = 'media/E01_sc8/przebudowa/klatki/UJ9-01_n95_ostatnia_klatka_film_3s667.png'
R8 = 'media/scena5/klatki/S6-stanowisko_ref_v6.jpg'
UJ915 = 'media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png'
TOMEK = 'media/referencje/postacie/TOMEK_35_sc2_B_12s.png'
DWOJKA = 'media/referencje/postacie/MARTA_TOMEK_sc2_I_43s.png'

STYLE = ('STYLE: modern Japanese anime and manga, clean line art, soft cel shading, hand-painted feature-film anime backgrounds, '
         'semi-realistic proportions, muted natural colours, painted look, the same drawing style as the attached images. '
         'FORMAT: one still image, 16:9 landscape, full frame, no bars, no borders.')
LIGHT = ('LIGHT: present day, afternoon; cool working light plus warm sun streaks from the windows; '
         'the wall screen shows ONE calm green map of Poland.')
MARTA = ('Marta, a woman of about 38: focused intelligent face, alert brown eyes; dark-brown hair in a LOW loose bun with a few '
         'strands at the face; dark-graphite loose zip jacket with a stand collar over a dark T-shirt; dark straight trousers; dark shoes')
TOMEK_OPIS = ('Tomek, a man of about 35: slightly tired everyday face, soft jaw, warm hazel eyes; short tousled brown hair; '
              'light-blue collared shirt, sleeves rolled to the elbows, top button open; navy trousers; brown shoes; empty hands')
RULES = ('RULES: draw the named people exactly once each, no extra named person, no reflection of a person; all mouths closed; '
         "five fingers on each visible hand, no extra hands or limbs; nobody bows; frame-left and frame-right are the viewer's; "
         'furniture is solid; no readable text, letters, numbers or logos; static camera; exactly ONE desk telephone on '
         "Marta's desk, no mobile phone anywhere.")
AVOID_WSP = ('text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, '
             'film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, second woman, extra chair, '
             'bowing, mobile phone, smartphone, second telephone on her desk, L-shaped desk, desk standing sideways to the rows, '
             'desks facing away from the wall screen, tower or large building in the window')

# widok E (okna za Marta): wspolny opis sali dla zblizen i planu sredniego
SALA_E = ('ROOM: the same dispatch room seen looking EAST: behind Marta the whole east wall is a row of tall windows with thin '
          'muntins and warm afternoon sun, only green treetops and sky behind the glass; all desks stand in straight PARALLEL rows '
          'facing the front wall (left, partly out of frame), the rows behind her run away to the right, softly out of focus; every desk in view has a seated working operator, small and soft; each desk has '
          'two monitors, a keyboard and ONE black desk telephone.')
SALA_N = ('ROOM (image 1 wins over words): the same dispatch room as in image 1, looking NORTH from the back of the room: the front '
          'wall screen with its ONE green map and a grey cabinet at its left; ALL desks in straight PARALLEL rows facing the screen, none L-shaped, none sideways; tall windows with afternoon '
          'sun on the RIGHT side wall; a central aisle with cable trays on the left; every desk in view has a seated operator, softly '
          'out of focus, except the empty desk beside Marta.')
AVOID_SZEROKI = ('text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, '
                 'film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, second woman, extra chair, '
                 'bowing, mobile phone, second telephone, L-shaped desk, standing operators, headset on her head')

KLATKI = {
 'G2': dict(
    cid='UJ9-N2', zal=None,
    zmiana='zmiana widoku: plan ogolny od strony drzwi na polnoc zmienia sie na plan sredni z przejscia srodkowego na wschod (okna za Marta)',
    refs=[('R1', N95, 'frame of this same dispatch room seen from the back of the room: ONLY the furniture, the straight parallel rows of desks, '
                      'her desk, the black office chairs, the black desk telephone and the over-ear headset, not its camera or poses'),
          ('R2', UJ915, 'accepted frame of Marta in profile in front of the window wall: her face, hair and graphite jacket, and the look of '
                        'the window wall and the softly blurred rows of desks; keep this camera direction'),
          ('R3', R8, 'model of the black desk telephone with a spiral cord and handset lying along its left side: ONLY the telephone model, with its handset '
                     'taken out of the cradle in this new picture, not its camera, desk or the mobile phones')],
    ref_zal=None,
    prompt=lambda: '\n'.join([
        G.TRYB_ZDANIE + ' Draw ONE new picture.',
        'IMAGES: {IMAGES}',
        STYLE, LIGHT, SALA_E,
        'CHARACTERS (the same as in the attached references): ' + MARTA + '.',
        'CAMERA: static, seated eye height, in the central aisle about three metres west of Marta, looking east. SHOT: medium shot of Marta '
        'seated at her desk in the fourth row, seen in clean profile from her LEFT side, facing frame-LEFT toward her two monitors, which '
        'stand on the desk in front of her at the left of the frame. Her desk holds exactly ONE telephone: the black desk telephone '
        'whose base stands beside her keyboard on the side nearest the camera and whose cradle is EMPTY, because its handset is in her '
        'hand: she holds it with her LEFT hand at her left ear, elbow on the desk, and the spiral cord runs unbroken from the handset '
        'down to that base. No second base or handset stands on her desk top. She listens, eyes lowered and attentive, mouth closed. An over-ear headset lies on the '
        'desk beside the keyboard, NOT on her head. Her black office chair is under her; she is the only foreground person.',
        RULES,
        'Avoid: ' + AVOID_WSP + ', headset on her head, handset on its cradle, Tomek, standing operator.']))
 ,
 'G3': dict(
    cid='UJ9-N3', zal='G2',
    zmiana='zmiana widoku: plan sredni (przejscie srodkowe) zmienia sie na zblizenie twarzy z poblizu na wschod, tlo okien rozmyte',
    refs=[('R1', UJ915, 'accepted frame of Marta in profile in front of the window wall: her face, hair and graphite jacket, the very soft '
                        'blurred window wall and desk rows; keep this camera direction and closeness'),
          ('R2', R8, 'model of the black desk telephone with a spiral cord and a handset: ONLY the handset and cord model, not its camera, '
                     'desk or the mobile phones')],
    ref_zal=('R3', 'previous frame of this phone call from a wider view: the same woman, the same black handset held in her left hand at her '
                   'left ear, the same room; use it for continuity only, not its framing'),
    prompt=lambda: '\n'.join([
        G.TRYB_ZDANIE + ' Draw ONE new picture.',
        'IMAGES: {IMAGES}',
        STYLE, LIGHT,
        'ROOM: the same dispatch room seen looking EAST: behind Marta a row of tall windows with thin muntins and warm afternoon sun, '
        'only green treetops and sky behind the glass, and softly out of focus rows of desks with seated operators; the background is '
        'strongly blurred.',
        'CHARACTERS (the same as in the attached references): ' + MARTA + '.',
        'CAMERA: static, eye height, about one and a half metres west of Marta, looking east. SHOT: close-up from the shoulders up of '
        'Marta in clean profile facing frame-LEFT, listening on the telephone: the black desk handset is held by her LEFT hand at her '
        'left ear, five fingers visible, the spiral cord hanging down out of the frame; eyes lowered and focused, a slight tension in '
        'the brow, lips together. The edge of one monitor may appear at the far left. Marta is the only person in the foreground.',
        RULES,
        'Avoid: ' + AVOID_WSP + ', headset on her head, hand over the face, handset in front of her mouth, Tomek.']))
 ,
 'G4': dict(
    cid='UJ9-N4', zal='G2',
    zmiana='zmiana widoku: po zblizeniu twarzy powrot do planu sredniego z przejscia srodkowego na wschod (ten sam kadr co G2), poza po rozmowie',
    refs=[('R1', UJ915, 'accepted frame of Marta in profile in front of the window wall: her face, hair and graphite jacket and the look of '
                        'the window wall and the blurred rows of desks; keep this camera direction'),
          ('R2', R8, 'model of the black desk telephone with a spiral cord and a handset lying along its left side: ONLY the telephone model, '
                     'not its camera, desk or the mobile phones')],
    ref_zal=('R3', 'previous medium shot of the same call: keep exactly its camera, framing, room, desk, monitors, telephone position, '
                   'headset on the desk and the woman; change only what is named below'),
    prompt=lambda: '\n'.join([
        G.TRYB_ZDANIE + ' Draw ONE new picture.',
        'IMAGES: {IMAGES}',
        STYLE, LIGHT, SALA_E,
        'CHARACTERS (the same as in the attached references): ' + MARTA + '.',
        'CAMERA: static, seated eye height, in the central aisle about three metres west of Marta, looking east, the same framing as '
        'image 3. SHOT: medium shot of Marta seated at her desk in the fourth row, in clean profile facing frame-LEFT, the call is '
        'ending: she has lowered the handset away from her ear and holds it in her LEFT hand a little above the black telephone, the '
        'spiral cord hanging from it, ready to put it down. The cradle on the left side of the telephone is EMPTY, with no handset in '
        'it. Her eyes are on the telephone, serious and thoughtful, a very small nod, lips together. The over-ear headset lies on the '
        'desk beside the keyboard. One continuous straight desk top, two monitors in front of her. Marta is the only foreground person.',
        RULES,
        'Avoid: ' + AVOID_WSP + ', headset on her head, handset already in the cradle, handset at her ear, Tomek.']))
 ,
 'G5': dict(
    cid='UJ9-N5', zal=None,
    zmiana='zmiana widoku: po planie srednim od wschodu (N4) powrot do planu ogolnego od drzwi na polnoc; Marta po rozmowie, nowy stan (bez sluchawek, sluchawka aparatu na widelkach)',
    refs=[('R1', N95, 'the current version of this shot: keep its camera, room, light, desks, background operators and props exactly; change '
                      'only what is named below'),
          ('R2', TOMEK, 'accepted earlier frame of Tomek: face, hair, light-blue shirt only, not its camera'),
          ('R3', UJ915, 'accepted frame of Marta: her face, hair and graphite jacket only, not its camera'),
          ('R4', R8, 'model of the black desk telephone with a spiral cord: ONLY the telephone model, not its camera, desk or the mobile phones')],
    ref_zal=None,
    prompt=lambda: '\n'.join([
        G.TRYB_ZDANIE + ' Draw ONE new picture.',
        'IMAGES: {IMAGES}',
        STYLE, LIGHT, SALA_N,
        'CHARACTERS (the same as in the attached references): ' + MARTA + '. ' + TOMEK_OPIS + '.',
        'CAMERA: static, standing eye height at the back of the room near the glass doors, looking toward the front wall. SHOT: wide shot of '
        'the whole dispatch room, the same view as image 1, whose room, light, desks, operators and props stay exactly as they are. '
        'Changes only: Marta sits at her desk in the fourth row from the wall screen, in the RIGHT half of the frame, seen from behind and '
        'the side, turned toward her two monitors, her hands on the desk, NO headset on her head; the over-ear headset lies on her desk; '
        'the black desk telephone stands on her desk at the left of her keyboard with its handset resting in the cradle. Immediately to '
        'her LEFT is the desk of the absent colleague with its black chair pulled back about half a metre, nobody in it. Tomek stands '
        'in front of the wall screen in the LEFT half of the frame, facing frame-RIGHT toward Marta, hands at his sides. Marta and Tomek '
        'are the only two named people; all others are seated operators.',
        RULES,
        'Avoid: ' + AVOID_SZEROKI + ', handset at her ear, Marta standing, Tomek near Marta, person in the central aisle.']))
 ,
 'G5k': dict(
    cid='UJ9-N5-koniec', zal='G5',
    zmiana='klatka koncowa klipu N5 (tryb klatek): ten sam widok co G5, zmienia sie poza (Marta wstaje, Tomek podchodzi)',
    refs=[('R1', DWOJKA, 'accepted frame of the two of them from another scene, standing close and looking at each other: ONLY their faces, '
                         'hair, clothes and the way they face each other, not its camera or room'),
          ('R2', 'media/referencje/postacie/MARTA_38_sc2_H_37s.png', 'accepted frame of Marta standing: her figure, face, hair and graphite '
                         'jacket only, not its camera or background')],
    ref_zal=('R3', 'the first frame of this same shot: keep exactly its camera, room, light, desks, rows, background operators and props, '
                   'her desk with the telephone and the headset; change only the poses named below'),
    prompt=lambda: '\n'.join([
        G.TRYB_ZDANIE + ' Draw ONE new picture.',
        'IMAGES: {IMAGES}',
        STYLE, LIGHT, SALA_N,
        'CHARACTERS (the same as in the attached references): ' + MARTA + '. ' + TOMEK_OPIS + '.',
        'CAMERA: static, standing eye height at the back of the room near the glass doors, looking toward the front wall, exactly the same '
        'view as image 3. SHOT: wide shot of the whole dispatch room. Marta now STANDS at her desk in the fourth row, in the RIGHT half of '
        'the frame, seen from behind and the side, her head turned toward frame-LEFT; her black office chair, pushed back from the desk, '
        'stays clearly visible right beside her on her right, one hand resting on its back; the telephone on her desk has its handset in the cradle and the over-ear '
        'headset lies on the desk. Tomek has walked down the central aisle and stands close, only one step away, about one '
        'metre to the frame-LEFT of Marta, at the left end of the empty desk, facing frame-RIGHT toward her, arms relaxed at his sides, calm and attentive; the two look at '
        'each other. The area in front of the wall screen is now empty. Everybody else is a seated operator.',
        RULES,
        'Avoid: ' + AVOID_SZEROKI + ', Marta sitting, Tomek at the wall screen, Tomek touching Marta.']),
    ref_zal_r3=('R3', 'a nearly correct picture of this same shot, to be corrected: keep exactly its camera, room, light, desks, rows, '
                      'background operators and props, the poses of both people and their distance'),
    prompt_r3=lambda: '\n'.join([
        G.TRYB_ZDANIE + ' Draw ONE new picture.',
        'IMAGES: {IMAGES}',
        STYLE, LIGHT, SALA_N,
        'CHARACTERS (the same as in the attached references): ' + MARTA + '. ' + TOMEK_OPIS + '.',
        'CAMERA: static, standing eye height at the back of the room near the glass doors, looking toward the front wall, exactly the same '
        'view as image 3. SHOT: wide shot of the whole dispatch room. Image 3 already shows the right poses: keep them. Marta STANDS at her '
        'desk in the fourth row, in the RIGHT half of the frame, seen from behind and the side, her head turned toward frame-LEFT; Tomek '
        'stands in the central aisle at the left end of the empty desk, about one metre to the frame-LEFT of Marta, facing her, arms '
        'relaxed, and the two look at each other; the area in front of the wall screen is empty. ONE change only: Marta\'s black office '
        'chair, the same kind as the other chairs, pushed back from her desk, now stands clearly visible right beside her on her right, '
        'one of her hands resting on its back. Everything else stays as in image 3: the telephone with its handset in the cradle and the '
        'over-ear headset on her desk, the empty desk with its chair, the seated operators.',
        RULES,
        'Avoid: ' + AVOID_SZEROKI + ', Marta sitting, Tomek at the wall screen, Tomek touching Marta, missing chair.']))
}


def sha(p):
    h = hashlib.sha256()
    with open(os.path.join(REPO, p), 'rb') as f:
        h.update(f.read())
    return h.hexdigest()


def arg(a, n):
    return a[a.index(n) + 1] if n in a and a.index(n) + 1 < len(a) else None


def wpisy_tematu(rj, prefiks):
    return [w for w in rj.get('wpisy', []) if str(w.get('temat') or '').startswith(prefiks)]


def zbuduj(fid, zal_plik, runda=1):
    k = KLATKI[fid]
    refs = [(i, p, r) for i, p, r in k['refs']]
    rz = k['ref_zal_r3'] if (runda == 3 and 'ref_zal_r3' in k) else k['ref_zal']
    if k['ref_zal']:
        if not zal_plik:
            return None, [f'{fid}: wymaga --zal {k["zal"]}=<plik> (klatka zalezna od {k["zal"]})']
        refs.append((rz[0], zal_plik, rz[1]))
    img = 'IMAGES: ' + ' '.join(f'{n}) {r}.' for n, (_, _, r) in enumerate(refs, 1))
    p = (k['prompt_r3'] if (runda == 3 and 'prompt_r3' in k) else k['prompt'])().replace('IMAGES: {IMAGES}', img)
    return dict(id=fid, klatka=fid, refs=refs, prompt=p), []


def kontrola(z):
    b, p, i = [], z['prompt'], z['id']
    if not p.startswith(G.TRYB_ZDANIE):
        b.append('prompt bez zdania o trybie')
    for wz in G.ZAKAZANE_W_PROMPCIE:
        m = re.search(wz, p)
        if m:
            b.append(f'zakazany wzorzec "{m.group(0)}"')
    if G.PL.search(p):
        b.append('polskie znaki w prompcie')
    m = re.search(r'\bUJ\d-\d\d|\bM\d\d\b|\bREF_|\bK[0-4]\b|\bECHO-|\bG\d\b|\bW[1-4]\b', p)
    if m:
        b.append(f'identyfikator wewnetrzny "{m.group(0)}"')
    if re.search(r'\b\d+[- ]?(?:years?[- ]old|yo)\b|\baged?\s+\d', p):
        b.append('wiek liczba (ECHO-223)')
    if G.slowa(p) > G.LIMIT_SLOW:
        b.append(f'{G.slowa(p)} slow > {G.LIMIT_SLOW}')
    if len(z['refs']) > G.MODELE['5.5']['limit_referencji']:
        b.append('za duzo obrazow wejsciowych')
    w = re.search(r'IMAGES:(.*?)\n', p)
    nm = len(re.findall(r'(?:^|\s)(\d+)\) ', w.group(1))) if w else 0
    if nm != len(z['refs']):
        b.append(f'IMAGES wymienia {nm} obrazow, zlecenie ma {len(z["refs"])}')
    for _, pl, _ in z['refs']:
        if not os.path.isfile(os.path.join(REPO, pl)):
            b.append(f'brak pliku {pl}')
    if 'dark straight trousers' in p and 'dark shoes' not in p:
        b.append('Marta bez butow')
    for s in ('Palace of Culture', 'smartphone'):
        if s in p.split('Avoid:')[0]:
            b.append(f'"{s}" poza Avoid')
    if 'Avoid:' not in p or 'RULES:' not in p:
        b.append('brak RULES/Avoid')
    return b


def main(a):
    fid = arg(a, '--id')
    if fid not in KLATKI:
        print('ODMOWA: --id musi byc jednym z', ', '.join(KLATKI)); return 2
    k = KLATKI[fid]
    zal = arg(a, '--zal')
    zal_plik = None
    if zal:
        zid, zal_plik = zal.split('=', 1)
        if zid != k['zal']:
            print(f'ODMOWA: --zal oczekuje {k["zal"]}=plik'); return 2
        if not os.path.isfile(os.path.join(REPO, zal_plik)):
            print('ODMOWA: plik zalezny nie istnieje'); return 2
    rj0 = json.load(open(os.path.join(REPO, REJESTR), encoding='utf-8'))
    runda0 = len([w for w in wpisy_tematu(rj0, PREFIKS_TEMATU) if w.get('klatka') == fid]) + 1
    z, bl = zbuduj(fid, zal_plik, runda0)
    if bl:
        print('ODMOWA:', '; '.join(bl)); return 2
    bl = kontrola(z)
    zg = json.load(open(os.path.join(REPO, ZGODA), encoding='utf-8'))
    limit = float(zg['limit_usd'])
    rj = json.load(open(os.path.join(REPO, REJESTR), encoding='utf-8'))
    wydano_temat = round(sum(float(w.get('usd', 0)) for w in wpisy_tematu(rj, PREFIKS_TEMATU)), 6)
    proby = [w for w in wpisy_tematu(rj, PREFIKS_TEMATU) if w.get('klatka') == fid]
    runda = len(proby) + 1
    koszt = G.koszt(len(z['refs']), '5.5')
    nazwa = f'{fid}_START_r{runda}' if fid != 'G5k' else f'G5k_KONIEC_r{runda}'
    plik = KAT + nazwa + '.png'
    print(f'== {nazwa}: {len(z["refs"])} wejsc, {G.slowa(z["prompt"])} slow, koszt {koszt:.3f} USD, runda {runda}/{MAX_RUND}, '
          f'wydano na obrazy przebudowy {wydano_temat:.3f} z {limit:.2f} USD')
    for n, (i, p, r) in enumerate(z['refs'], 1):
        print(f'  wejscie {n}: {p} sha {sha(p)[:16]}')
    if '--prompt' in a:
        print(z['prompt'])
    if bl:
        print(f'BLEDY KOMPLETNOSCI ({len(bl)}):'); [print(' -', x) for x in bl]; return 2
    print('Kontrola kompletnosci promptu: 0 bledow.')
    if runda > MAX_RUND:
        print(f'STOP: wyczerpane {MAX_RUND} rundy na obraz'); return 4
    if wydano_temat + koszt > limit + 1e-9:
        print('ODMOWA: przekroczenie limitu zgody'); return 3
    if os.path.exists(os.path.join(REPO, plik)):
        print('ODMOWA: plik juz istnieje (nie nadpisuje)'); return 2
    sys.path.insert(0, os.path.join(REPO, 'media', 'E01_wspolne'))
    import bramka_kontynuacji as BK
    pk, wyj = BK.klip(k['cid'], None, k['zmiana'])
    if pk:
        print('ODMOWA (ECHO-388):', ' | '.join(pk)); return 2
    print('ECHO-388: zmiana widoku z uzasadnieniem:', k['zmiana'])
    if '--generuj' not in a:
        print('DRY-RUN: bez wywolania, bez sieci, bez zapisu, 0 USD'); return 0
    BK.zapisz_wyjatki([wyj], os.path.join(REPO, LOG_WYJATKOW))
    import urllib.request
    img = []
    for _, p, _ in z['refs']:
        mime = 'png' if p.endswith('.png') else 'jpeg'
        img.append(f'data:image/{mime};base64,' + base64.b64encode(open(os.path.join(REPO, p), 'rb').read()).decode())
    m = G.MODELE['5.5']
    body = {'model': m['model'], 'prompt': z['prompt'], 'size': G.SIZE, 'response_format': 'b64_json', 'watermark': False,
            'output_format': 'png', 'image': img}
    req = urllib.request.Request(m['endpoint'], data=json.dumps(body).encode(),
                                 headers={'Content-Type': 'application/json', 'Authorization': G.AUTH})
    t0 = time.time()
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
        dane = base64.b64decode(r['data'][0]['b64_json'])
        if dane[:4] != b'\x89PNG':
            raise ValueError('odpowiedz nie jest PNG')
    except Exception as e:
        info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
        print(f'PRZERWANO: {type(e).__name__} {getattr(e, "code", "")} {info}')
        rj['wpisy'].append({'id': nazwa, 'klatka': fid, 'model': 'Seedream 5.5', 'temat': TEMAT, 'tryb': 'obraz_z_referencji',
                            'status': 'blad', 'runda': runda, 'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                            'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                            'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
        json.dump(rj, open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        return 5
    os.makedirs(os.path.join(REPO, KAT), exist_ok=True)
    with open(os.path.join(REPO, plik), 'xb') as f:
        f.write(dane)
    from PIL import Image
    pod = KAT + 'PODGLAD_' + nazwa + '.png'
    im = Image.open(os.path.join(REPO, plik)).convert('RGB')
    im.thumbnail((1280, 720))
    im.save(os.path.join(REPO, pod), 'PNG')
    w = {'id': nazwa, 'klatka': fid, 'model': 'Seedream 5.5', 'temat': TEMAT, 'tryb': 'obraz_z_referencji', 'status': 'ok',
         'runda': runda, 'sha256': sha(plik), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': koszt, 'plik': plik,
         'wejscia': len(z['refs']), 'uwaga': 'ECHO-392 etap A; kwota wg cennika, nie wg rachunku dostawcy'}
    rj['wpisy'].append(w)
    with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
        json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
    meta = {'klatka': fid, 'plik': plik, 'sha256': w['sha256'], 'podglad': pod, 'runda': runda, 'koszt_usd': koszt,
            'size': G.SIZE, 'wejscia': [{'rola': i, 'plik': p, 'sha256': sha(p)} for i, p, _ in z['refs']],
            'zmiana_widoku': k['zmiana'], 'prompt': z['prompt'], 'prompt_sha256': hashlib.sha256(z['prompt'].encode()).hexdigest(),
            'slowa_promptu': G.slowa(z['prompt']), 'usage': r.get('usage'), 'sek': round(time.time() - t0, 1),
            'skrypt': 'media/E01_sc8/przebudowa/zlecenia_obrazy_A.py', 'zgoda': ZGODA,
            'status_oceny': 'oczekuje na niezalezna ocene (Evaluator, FC); wlasna ocena operatora nie jest werdyktem'}
    json.dump(meta, open(os.path.join(REPO, plik[:-4] + '.meta.json'), 'x', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(plik, w['sha256'], f'{koszt:.3f} USD, runda {runda}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
