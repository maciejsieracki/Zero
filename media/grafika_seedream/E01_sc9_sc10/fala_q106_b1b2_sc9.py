#!/usr/bin/env python3
"""Fala Q106 / sc. 9 (ECHO-277, Q106 = B; ECHO-276, Q105 = B). Seedream 5.5, jedna proba na obraz, nowe pliki (bez nadpisywania).
Zlecenia (--tylko ID[,ID]):
  B2     baza B2 (widok z naroznika) z v5 jako master pokoju (B1 = E01_SC09_BAZA_widok_od_drzwi_v5_pas.png, bez nowego wywolania)
  08a    UJ11-08a START v3 (proba 3/3), pierwsza ref = KC v3, UJ8-30 tylko do kadru, twarz Agi
  01 03 05 06 08 10s 10e   klatki sc. 9 odblokowane baza v5 (UJ13-xx; 10s = start, 10e = koniec)
Zasady: prompt <= 650 slow, negatyw w prompcie, limit rund 3 na zdjecie (liczone z rejestru, bez resetu), koszt do rejestru wydatkow i logu.
Uzycie: python3 -I media/grafika_seedream/E01_sc9_sc10/fala_q106_b1b2_sc9.py [--prompt] [--tylko B2,08a] [--generuj]
Autoryzacja: stala `Bearer proxy-injected`."""
import base64, hashlib, json, os, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc9_sc10/'
REJESTR = 'media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json'
LOG = TU + 'log_wywolan.jsonl'
RUNDA = 'Q106-B1B2-sc9'
ENDPOINT = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
AUTH = 'Bearer proxy-injected'
SIZE = '2560x1440'
LIMIT_SLOW = 650
LIMIT_RUNDY_ZDJECIA = 3
M55 = {'model': 'dola-seedream-5-5-261028', 'obraz': 0.035, 'wejscie': 0.008}
MP = 'media/referencje/postacie/'
P = TU + 'ref_pochodne/'
V5 = TU + 'E01_SC09_BAZA_widok_od_drzwi_v5_pas.png'
B2V2 = TU + 'E01_SC09_BAZA_widok_z_naroznika_v2.png'
KC3 = TU + 'E01_SC10_BAZA_kuchnia_wieczor_KC_v3.png'
UJ830 = 'media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png'

NEG = ('text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, '
       'duplicated person, extra person, bowing, reflection of a person in the window, second woman, open door, light from a corridor, readable screen, icons, symbols')
NEG_PUSTY = ', plant table, plant, floor lamp, armchair, chest, sofa, furniture in the right part of the room, laptop screen dark'

STYL = ('STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, no photographic look; the same drawing style as the attached input images. '
        'FORMAT: one single still image, landscape 16:9 widescreen, full frame, no black bars, no borders, no panel frames, no speech bubbles. '
        'TIME AND LIGHT: present day, Oslo, late evening, night outside: the room is dark in cool, muted navy-grey tones; the ONLY warm light is the black desk lamp on its arm (a warm pool of light on the desk); the laptop screen gives a cool glow; outside the window small warm city lights over dark water and hills. Cold, quiet palette. ')
POKOJ = ('THE ROOM (exactly as in image 1; layout fixed): a large window of three panes with the night city over water, dark hills and the white illuminated tower; a dark-grey curtain at the right end of the window; a wooden desk lengthwise under the window; a dark wooden chair with a backrest at the desk; a bookshelf with books at the left end of the window and a stack of books on the floor; '
         'ONE dark wooden door with a black lever handle, fully CLOSED, in the wall opposite the window, with a light switch on the wall; dark navy carpet. The right part of the room is EMPTY: bare wall and bare carpet, NO table, NO plant, NO floor lamp, NO chest, NO armchair. ')
BIURKO = ('ON THE DESK (exact counts, as in image 1): ONE black laptop, open, screen ON (content unreadable); ONE black desk lamp on an arm, switched on; THREE stacks of A4 printouts: one LEFT of the laptop, stack A immediately RIGHT of the laptop, one RIGHT of the lamp; on stack A ONE stapled printout; ONE flat loose bundle B of about a dozen blank sheets between stack A and the lamp base; ONE black smartphone, no logo, {tel}, near the front edge of the desk. No other objects. ')
VERA = ('CHARACTER: exactly ONE Vera, a woman of 64 (same face as the Vera reference images): slim face with fine wrinkles, pale grey-blue eyes, light eyebrows; short, tousled grey hair with light-blond streaks; a dark-graphite loose short-sleeve knit T-shirt over a black long-sleeve top; dark straight trousers; flat black shoes; no jewellery, no glasses, no make-up. ')
RULES = ('RULES: EXACTLY ONE person in the whole frame, she appears ONCE; nobody else; no reflection of a person in the window glass or on the laptop screen; nobody close to the camera. Mouth CLOSED, lips together. Five fingers on each visible hand. Sides are FRAME-left / FRAME-right. Furniture is solid. '
         'No text, letters, numbers, logos, icons or captions anywhere (laptop screen, printouts and phone are unreadable plain shapes). Static camera, no motion blur.')

T_B2 = (STYL + 'IMAGES: 1 = the master of this exact room (same window, desk, objects, colours, light, drawing style; do not redesign anything); 2 = ONLY a guide for the camera angle; the flat grey patches in image 2 only mask removed furniture: paint plain wall and plain carpet there, copy no furniture from image 2. '
        'TASK: paint the same room from a NEW VIEW. CAMERA: inside the room, in the corner next to the bookshelf at the LEFT end of the window, at seated eye height, looking diagonally into the room: the window wall runs from the LEFT edge of the frame into the depth, the desk under it, the empty chair in front of the desk right of centre; in the background at frame-RIGHT the wall with the CLOSED dark wooden door. Nothing in the foreground (no window frame, glass, sill, curtain or furniture close to the lens). '
        + POKOJ + BIURKO.format(tel='SCREEN UP') + 'NO people. No text, letters, numbers or logos anywhere.')

T_08A = ('IMAGES: 1 = the kitchen, the model of the room: use its walls, fittings, colours and light; 2 = framing only: copy its MEDIUM-shot framing, scale and camera angle (stove with pot and kettle at the frame-left, shelf above it, counter with drawers, the refrigerator in the middle, red wall hanging and framed picture at the frame-right); the blond woman, her clothes and the high chair of image 2 are NOT copied; 3-4 = Aga, face references. '
         'STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. '
         'FORMAT: one single still image, landscape 16:9 widescreen, full frame edge to edge. TIME AND LIGHT: Warsaw, about 15 years ago, evening: warm light from the kitchen ceiling lamp; colour grade slightly faded and desaturated, like the other flashback scenes. '
         'THE KITCHEN (as in image 1, layout fixed): at the LEFT an electric stove with coil hotplates, switched off, with exactly ONE cream pot with ONE ladle standing in it and a black kettle; above it a small wall shelf with a cutting board and a bowl; the left wall is PLAIN and smooth, only the shelf, NO window on it; next to the stove a wooden counter with drawers, on it ONE folded dish towel and the pot lid; '
         'further back ONE single-door cream refrigerator, hinges on the LEFT edge, handle on the RIGHT edge, NO freezer door, no upper compartment, one door only; on the back wall a round red woven wall hanging and a small framed landscape picture; the window with a curtain exists only at the far RIGHT edge of the room, outside this frame; wooden floor. '
         'CHARACTER: exactly ONE Aga, a young woman, a first-year university student (same face as images 3-4): soft jaw, large dark-brown eyes under straight dark eyebrows, small straight nose, calm lips, fair skin; dark-brown chin-length bob with a side parting; a loose taupe crew-neck sweater, blue jeans, white sneakers. '
         'SHOT (START FRAME): medium shot as in image 2. Aga stands in front of the open refrigerator in the middle of the frame; its single door is swung open to the LEFT toward the counter; her RIGHT hand on the door handle, about to close it. '
         'RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; mouth closed; five fingers on each visible hand; upright posture; no high chair, no table, no text, no letters, no icons; static camera, crisp focus.')
NEG_08A = ('text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, looking at camera, motion blur, child high chair, second pot, flame, '
           'two-door refrigerator, freezer compartment, freezer door, window above the stove, window on the left wall, refrigerator door opening to the right, blond woman, black sweater, icons')


def Z(i, wpis, plik, refs, tekst, neg, tryb, temat='SEEDREAM-sc9-sc10-FALA2-KLATKI-Q106', klucz=None, runda=RUNDA):
    return {'id': i, 'wpis': wpis, 'plik': plik, 'refs': refs, 'tekst': tekst, 'neg': neg, 'tryb': tryb, 'temat': temat,
            'klucz': klucz or wpis.rsplit('_v', 1)[0] + '_', 'runda': runda, 'model': M55}


ZLECENIA = {
    'B2': Z('B2', 'B2_v2_baza_v5', TU + 'E01_SC09_BAZA_widok_z_naroznika_v2.png', [V5, P + 'B2v1_bez_mebli.png'], T_B2, NEG + NEG_PUSTY,
            'master_v5_plus_kat_B2v1_bez_mebli', temat='SEEDREAM-sc9-sc10-FALA1-BAZY', klucz='B2_'),
    '08a': Z('08a', 'UJ11-08a_START_v3', TU + 'E01_SC10_UJ11-08a_start_v3.png', [KC3, UJ830, MP + 'AGA_P3_19_glowny.jpg', MP + 'AGA_P3_19_3_4_prawo.jpg'], T_08A, NEG_08A,
             'KC_v3_pierwsza_UJ8-30_kadr_twarz_Agi_proba3', temat='SEEDREAM-sc9-sc10-FALA0', klucz='UJ11-08a_START_', runda='UJ11-08a-3z3'),
}
try:
    exec(open(os.path.join(REPO, TU, 'fala_q106_klatki_sc9.py'), encoding='utf-8').read())   # definicje klatek UJ13 (po obejrzeniu B2 v2)
except FileNotFoundError:
    pass


def sha(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def rejestr():
    with open(os.path.join(REPO, REJESTR), encoding='utf-8') as f:
        r = json.load(f)
    return r, round(sum(w.get('usd', 0) for w in r['wpisy']), 6)


def poprzednie(z, rj):
    return sum(1 for w in rj['wpisy'] if w['id'].startswith(z['klucz']) and w.get('status') == 'ok')


def buduj(z):
    return z['tekst'] + ' AVOID (must not appear): ' + z['neg'] + '.'


def koszt(z):
    return round(z['model']['obraz'] + z['model']['wejscie'] * len(z['refs']), 6)


def arg(a, n):
    return a[a.index(n) + 1] if n in a and a.index(n) + 1 < len(a) else None


def main(a):
    ids = [x for x in (arg(a, '--tylko') or '').split(',') if x] or list(ZLECENIA)
    zl = [ZLECENIA[i] for i in ids]
    rj, wyd = rejestr()
    if '--generuj' not in a:
        for z in zl:
            pr = buduj(z)
            print(f'== {z["id"]} -> {z["plik"]}  wpis {z["wpis"]}  runda w tym zdjeciu: {poprzednie(z, rj) + 1}/{LIMIT_RUNDY_ZDJECIA}  koszt {koszt(z):.3f} USD')
            for i, r in enumerate(z['refs'], 1):
                print(f'   ref {i}: {r} {"OK " + sha(r)[:12] if os.path.exists(os.path.join(REPO, r)) else "BRAK"}')
            print(f'   prompt {len(pr.split())} slow (limit {LIMIT_SLOW}); negatyw w prompcie: {"AVOID (must not appear): " + z["neg"] in pr}')
            if '--prompt' in a:
                print(pr)
        print(f'rejestr dotad {wyd:.3f} USD')
        return 0
    import urllib.request
    for z in zl:
        rj, wyd = rejestr()
        pr = buduj(z)
        n = poprzednie(z, rj)
        if n >= LIMIT_RUNDY_ZDJECIA:
            print(f'STOP {z["id"]}: limit rund {LIMIT_RUNDY_ZDJECIA} wyczerpany ({n}); zglosic w raporcie.')
            continue
        if len(pr.split()) > LIMIT_SLOW:
            print(f'ODMOWA {z["id"]}: {len(pr.split())} slow.')
            return 2
        brak = [r for r in z['refs'] if not os.path.exists(os.path.join(REPO, r))]
        out = os.path.join(REPO, z['plik'])
        if brak or os.path.exists(out) or any(w['id'] == z['wpis'] for w in rj['wpisy']):
            print(f'ODMOWA {z["id"]}: brak refs {brak} albo plik/wpis juz istnieje.')
            return 2
        k = koszt(z)
        img = []
        for r in z['refs']:
            raw = open(os.path.join(REPO, r), 'rb').read()
            img.append(('data:image/png;base64,' if raw[:4] == b'\x89PNG' else 'data:image/jpeg;base64,') + base64.b64encode(raw).decode())
        body = {'model': z['model']['model'], 'prompt': pr, 'size': SIZE, 'response_format': 'b64_json', 'watermark': False, 'output_format': 'png', 'image': img}
        req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'Authorization': AUTH})
        t0 = time.time()
        try:
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            dane = base64.b64decode(r['data'][0]['b64_json'])
            if dane[:4] != b'\x89PNG':
                raise ValueError('odpowiedz nie jest PNG')
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:300] if hasattr(e, 'read') else str(e)[:300]
            print(f'PRZERWANO {z["id"]}: {type(e).__name__} {info}')
            rj['wpisy'].append({'id': z['wpis'], 'model': z['model']['model'], 'temat': z['temat'], 'runda': z['runda'], 'status': 'blad',
                                'blad': type(e).__name__, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                                'uwaga': 'koszt nieznany; 0 USD w sumie rejestru'})
            json.dump(rj, open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            return 5
        with open(out, 'xb') as f:
            f.write(dane)
        wpis = {'id': z['wpis'], 'model': z['model']['model'], 'temat': z['temat'], 'runda': z['runda'], 'tryb': z['tryb'], 'status': 'ok',
                'sha256': sha(z['plik']), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': k, 'plik': z['plik'], 'wejscia': len(z['refs']),
                'uwaga': f'proba {n + 1}/{LIMIT_RUNDY_ZDJECIA} tego zdjecia; kwota wg cennika (obraz + wejscia)'}
        rj['wpisy'].append(wpis)
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1); f.write('\n')
        with open(os.path.join(REPO, LOG), 'a', encoding='utf-8') as f:
            f.write(json.dumps({'czas': wpis['czas'], 'id': z['wpis'], 'runda': z['runda'], 'model': z['model']['model'], 'size': SIZE,
                                'refs': [{'plik': r2, 'sha256': sha(r2)} for r2 in z['refs']], 'slowa': len(pr.split()), 'negatyw_dopisany': True,
                                'prompt_sha256': hashlib.sha256(pr.encode()).hexdigest(), 'usd': k, 'usage': r.get('usage'),
                                'sek': round(time.time() - t0, 1), 'plik': z['plik'], 'sha256': wpis['sha256']}, ensure_ascii=False) + '\n')
        print(z['plik'], wpis['sha256'][:16], f'{k:.3f} USD', f'proba {n + 1}/{LIMIT_RUNDY_ZDJECIA}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
