#!/usr/bin/env python3
"""Buduje media/E01_sc9/spec_sc9_flash480.json: SCENA 9 w filmie (dawna 8, Oslo, mieszkanie Very, ujecia UJ13-01...12).

Wzor: media/E01_sc7/zbuduj_spec_sc7.py (nie zmieniany). Zrodla (temat SC9-WIDEO-PRZYG, 0 USD):
  karta   docs/produkcja/wideo/KARTY_UJEC_scena8.md  (naglowki sek. 4 = dlugosc, sek. 6 = plan/generowanie/koszt)
  audio   media/audio_scen/E01/E01_SCENA09_dialog_v1.flac (57,000 s, cisza cyfrowa, 0 kwestii) + os klucz `sc9`
          w E01_SCENA10_dialog_os_v4.json
  klatki  media/grafika_seedream/E01_sc9_sc10/SC9_STAN.md + autobot/DECYZJE.md (ECHO-312), bramka: bramka_sc9.py
UWAGA numeracja: KARTY_UJEC_scena8.md = scena 9 w filmie. Wstawka T-7 (UJ10, KARTY_UJEC_wstawka_T7.md) NIE nalezy do tej
specyfikacji (osobny wsad, bez numeru sceny).

Parametry jak sc. 7: Seedance 2.5 Flash, 480p, ratio 'adaptive' (klatki 2560x1440 = 16:9), 24 kl./s,
generate_audio=false ZAWSZE (sc. 9 nie ma mowy; przelacznika testu dzwieku z generatora tu nie ma). Dzwiek skladany osobno w montazu.

Uzycie (z katalogu repozytorium):
  python3 -I media/E01_sc9/zbuduj_spec_sc9.py            # buduje spec + kontrole; ZADNYCH zadan sieciowych
  python3 -I media/E01_sc9/zbuduj_spec_sc9.py --generuj UJ13-05 --limit-usd 0.40
        # PLATNE: tylko z jawna flaga --generuj, jawnymi ID, tylko klipy z odbiorem klatek i w limicie kwoty
Klucz API nigdy w pliku: naglowek 'Authorization: Bearer proxy-injected' (proxy podstawia klucz)."""
import hashlib, json, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(H, '..', '..'))
sys.path.insert(0, H)
import bramka_sc9 as BR9  # noqa: E402

KARTA = BR9.KARTA
AUDIO = 'media/audio_scen/E01/E01_SCENA09_dialog_v1.flac'
AUDIO_SHA = '5f29bf7ff9ead0df4ae34dfbc48bb2f5be9d5f8181c26c22eb0570fb7478ff9f'   # = sha256 zapisany w karcie (nagl.)
OS = 'media/audio_scen/E01/E01_SCENA10_dialog_os_v4.json'
OUT = 'spec_sc9_flash480.json'
MODEL = 'dreamina-seedance-2-5-flash-261115'
USD_S = 0.0675   # Seedance 2.5 Flash 480p, KARTY_UJEC_scena8.md sek. 6; zob. SC7_KOSZTORYS_WIDEO.md
FPS = 24
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks'
GR = '../grafika_seedream/E01_sc9_sc10/'

# ---------------------------------------------------------------- stale fragmenty promptu ----------------------------
STYLE = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background. '
         'Oslo, present day, night. ')
FIRST = ('The first frame is given as an image: keep EXACTLY that room, camera position, framing, light, person and props '
         'for the whole clip; continue from it naturally. ')
LAST = 'The last frame is also given as an image: the clip ends exactly on that frame. '
STATIC = 'STATIC CAMERA: the camera does not move, zoom, pan or tilt at all. '
PALETTE = ('Cold dim grey-blue night palette, one warm pool of light from the black desk lamp, cool glow of the laptop screen, '
           'small warm city lights outside; no rain. ')
VERA = ('Vera (short grey hair with light blonde strands, dark graphite knit T-shirt over a black long-sleeved top, dark '
        'trousers) exactly as in the first frame. ')
DOOR = 'The only wooden door of the room stays CLOSED. '
ONE = ('EXACTLY ONE person in the whole frame, she appears ONCE, nobody else, no second pair of hands, no reflection of a '
       'person in the window glass or in the laptop screen. ')
NOONE = 'NO person in the frame, no hands, no shadow or reflection of a person. '
HAND1 = 'Only ONE hand of ONE person is ever in the frame; no face, no second hand. '
MOUTH = 'MOUTH RULE: nobody speaks in this clip; her lips stay closed and still for the WHOLE clip. '
MOUTH0 = 'Nobody speaks in this clip. '
SOLID = ('PHYSICAL RULE: hands, paper, phone, chair and desk are solid and never pass through each other; every hand has '
         'exactly five fingers. ')
EMO = 'No tears, no trembling lips, no melodramatic gestures. '
END = ('No cut inside the clip, no transition. No background music, no on-screen text, no readable letters or numbers '
       'anywhere (screen, paper, phone), no logos, no subtitles.')

# gen = "Generowac [s]" (sek. 6 karty); mont = montaz in-out [s klipu] (plan sek. 6: razem 57 s = audio 57,000 s)
C = []


def clip(uid, gen, mont, body, koniec=False, nakladki=(), dzwiek=()):
    C.append(dict(id=uid, gen=gen, mont=mont, body=body, koniec=koniec, nakladki=list(nakladki), dzwiek=list(dzwiek)))


clip('UJ13-01', 4, (0.0, 4.0),
     'Medium-wide shot from the corner by the bookshelf, camera at eye height, looking diagonally into the room: the window '
     'frame-LEFT, Vera frame-RIGHT seated on the dark wooden chair in three-quarter profile, facing frame-LEFT toward the '
     'laptop and the window; the closed door at the frame-right edge behind her. ' + STATIC + PALETTE + VERA + ONE + DOOR +
     'Second by second: 0-3.0 s she reads the laptop screen: her eyes move in small horizontal steps, one rare slow blink, '
     'both hands rest on the desk exactly as in the first frame, her body does not move; 3.0-4.0 s her gaze drops one line '
     'lower on the screen. She does not stand up, does not lean closer and does not touch the phone. ' + MOUTH + SOLID,
     dzwiek=[('tlo pokoju + odlegle miasto', 0.0, 4.0), ('klik touchpada, TYLKO jesli palec widocznie klika', 1.5, 1.6)])
clip('UJ13-02', 4, (0.0, 4.0),
     'Close-up of a laptop screen straight on, the screen flat and parallel to the frame, filling about 80% of the frame; '
     'the desk lamp at the frame-right edge, the dark window at the frame-left edge. ' + STATIC + PALETTE + NOONE + MOUTH0 +
     'Second by second: 0-4.0 s nothing moves. The page on the screen stays exactly as in the first frame (a wide empty '
     'header bar, grey blocks, an empty picture box); the page does not scroll, there is no cursor, only a faint flicker of '
     'the screen glow and a slight shimmer of the lamp light. The grey bars stay blank bars: no letters.',
     nakladki=[('TE01', 'TAJEMNICZA CHOROBA MĘŻCZYZN -- TRZECI PRZYPADEK W BERLINIE.', 0.0, 4.0)],
     dzwiek=[('tlo pokoju + odlegle miasto', 0.0, 4.0)])
clip('UJ13-03', 6, (0.0, 6.0),
     'Close-up of Vera\'s face from the shoulders up, three-quarter view, looking frame-LEFT at the laptop screen (off '
     'screen at the frame-left); shallow depth of field, the dark room softly out of focus behind her. ' + STATIC + PALETTE +
     VERA + ONE + 'Cool screen glow and warm lamp light both come from the frame-LEFT. Second by second: 0-3.0 s she reads: '
     'her eyes follow lines, brows slightly drawn together, one slow blink, head still; 3.0-4.5 s her eyes stop moving and '
     'fix on one point, eyelids narrow slightly, lips pressed into a straight line; 4.5-6.0 s one long inhale and a slow '
     'exhale, shoulders barely rise, expression unchanged: calm, not fear. No hand near her face. ' + MOUTH + EMO,
     dzwiek=[('tlo pokoju + odlegle miasto', 0.0, 6.0), ('oddech ledwo slyszalny (opcjonalnie)', 4.5, 6.0)])
clip('UJ13-04', 6, (0.0, 6.0),
     'Insert shot from above at about 60 degrees onto the desk: the title page of a stapled printout fills about two thirds '
     'of the frame, warm lamp light from the frame-left, other papers soft and out of focus around it, a corner of the '
     'laptop at the frame-bottom-left. ' + STATIC + PALETTE + NOONE + MOUTH0 + 'Second by second: 0-6.0 s nothing moves; '
     'only a very faint shimmer of the lamp light. The whole page stays in sharp focus, the focus does not shift; the blurred '
     'grey lines and thin rules on the page stay unreadable exactly as in the first frame. No hands, no moving paper.',
     nakladki=[('TE02', 'prof. Marek Dąbrowski', 0.0, 3.0), ('TE03', 'V. Strand (dane własne, niepublikowane).', 3.0, 6.0)],
     dzwiek=[('cisza pokoju', 0.0, 6.0)])
clip('UJ13-05', 5, (0.0, 4.0),
     'Low side view of the desk from Vera\'s side (about 35 degrees), wider than the previous insert: the first frame shows '
     'the stack with the stapled printout (paperclip) on top at the frame-centre-left and a flat pile of loose sheets at '
     'the frame-right (that flat pile is "pile B"), the laptop at the frame-left edge, the lamp above. ' + STATIC + PALETTE +
     HAND1 + 'No face in the frame. Second by second: 0-0.5 s one hand (hers) enters the frame from the bottom edge; '
     '0.5-1.5 s with the fingertips it takes the stapled printout by its right edge and slides it flat across the desk to the '
     'free spot in front of pile B; 1.5-3.0 s the same hand lifts pile B a few centimetres and lays it flat ON TOP of the '
     'printout, so that the printout is completely covered; 3.0-3.5 s the fingers square the edge of the pile; 3.5-5.0 s '
     'the hand withdraws out of the bottom edge and the papers lie still. Paper never passes through paper or through the '
     'hand; the printout never comes back on top. ' + MOUTH0 + SOLID,
     dzwiek=[('szelest papieru: zsuniecie', 0.5, 1.5), ('szelest papieru: polozenie pliku', 2.7, 2.9),
             ('tlo pokoju + odlegle miasto', 0.0, 4.0)])
clip('UJ13-06', 4, (0.0, 3.0),
     'Medium shot of Vera from the chest up plus the desk, as in the first frame: the window frame-LEFT, Vera frame-RIGHT in '
     'three-quarter profile facing frame-LEFT, the edge of the bookcase at the frame-left. ' + STATIC + PALETTE + VERA + ONE +
     DOOR + 'Second by second: 0-0.6 s her gaze moves from the laptop screen down to the phone; 0.6-1.4 s the hand that '
     'rests on the black phone takes it off the desk; 1.4-2.2 s she lifts it about 15 cm above the desk, elbow resting on '
     'the desk, the screen turned toward her (the camera sees the back of the phone); the screen lights up: a warm-cold '
     'glow on her hand and chin; 2.2-4.0 s she looks down at the screen, holds her breath, stillness. The other hand stays '
     'on the paper. She does not hold the phone to her ear, does not dial and does not type; the screen is not visible to '
     'the camera. ' + MOUTH + SOLID,
     dzwiek=[('podniesienie telefonu z blatu', 0.8, 1.0), ('tlo pokoju + odlegle miasto', 0.0, 3.0)])
clip('UJ13-07', 4, (0.0, 4.0),
     'Close-up of a smartphone held in one hand, the screen straight to the camera, filling about 60% of the frame; fingers '
     'on the edge of the phone, the thumb near the lower edge of the screen; behind it the desk out of focus and the warm '
     'lamp at the frame-right. ' + STATIC + PALETTE + HAND1 + MOUTH0 + 'Second by second: 0-4.0 s the hand holds the phone '
     'completely still (elbow resting); the screen stays exactly as in the first frame: a small round contact photo at the '
     'top, a blank bar, a round button at the bottom; nothing scrolls or animates, the photo does not change, no text, time '
     'or icons appear. At most a faint tremor of light.' + ' ' + SOLID,
     nakladki=[('TE04', 'Aga', 0.0, 4.0)], dzwiek=[('cisza pokoju', 0.0, 4.0)])
clip('UJ13-08', 5, (0.0, 5.0),
     'Close-up of Vera\'s face, three-quarter view from slightly below, tighter than the previous face shot; she looks DOWN '
     'and slightly frame-LEFT at a phone below the lower edge of the frame; the warm glow of the screen from below on her '
     'face, cold light from the frame-left. ' + STATIC + PALETTE + VERA + ONE + 'Second by second: 0-3.0 s her gaze stays on '
     'the photo with small movements of the eyes, one quiet slow inhale; around 1.5-2.0 s a barely visible softening around '
     'the eyes, immediately controlled; 3.0-5.0 s one slow blink, breath held for about 1 s, the face returns to calm. The '
     'phone does not enter the frame, no hand near her face. ' + MOUTH + EMO + 'No sigh, no broad smile.',
     dzwiek=[('wdech ledwo slyszalny (opcjonalnie)', 0.3, 1.2), ('cisza pokoju', 0.0, 5.0)])
clip('UJ13-09', 7, (0.0, 7.0),
     'Close-up of a hand holding a smartphone low above the desk (about 15 cm), seen from the side and slightly from above; '
     'the desk surface under the hand and the lamp at the frame-right are visible, so that both the thumb above the screen '
     'and the spot where the phone will be put down are in ONE frame. ' + STATIC + PALETTE + HAND1 + MOUTH0 + 'In the first '
     'frame the thumb already hovers above the round button at the bottom of the screen. Second by second: 0-0.5 s the thumb '
     'lifts slightly; 0.5-3.0 s it hovers about 1 cm above the round button and STOPS: it never touches the screen, the other '
     'fingers stay rigid, no tremor; 3.0-3.4 s the thumb withdraws to the edge of the phone; 3.4-4.6 s the wrist turns and '
     'the phone is turned screen DOWN and laid flat on the desk (it touches the desk at about 4.5 s), the glow of the screen '
     'disappears; 4.6-7.0 s the hand stays still with the fingertips on the back of the phone, then lies beside it: one long '
     'second of stillness. The screen does not react, no call starts; the phone ends face down and dark; no text on the '
     'screen. ' + SOLID,
     dzwiek=[('stuk telefonu o blat', 4.45, 4.6), ('cisza pokoju', 0.0, 7.0)])
clip('UJ13-10', 5, (0.0, 4.0),
     'Wide shot from the door side looking at the desk and the window, as in the first frame: the desk under the window, the '
     'dark chair, the bookcase at the frame-left, the curtain at the frame-right; Vera seen full-length, about one third of '
     'the frame height, from behind. ' + STATIC + LAST + PALETTE + VERA + ONE + DOOR + 'Second by second: 0-1.0 s Vera stands '
     'up in one smooth movement and with her legs and one hand on the backrest pushes the chair back about 30 cm over the '
     'carpet; 1.0-1.5 s she stands between the desk and the pushed-back chair, the hand leaves the backrest; 1.5-3.5 s two '
     'calm steps frame-RIGHT along the front edge of the desk over the free floor, she passes the right end of the desk '
     'without touching it; 3.5-4.3 s she turns to face the window and stops on the free floor in front of the right window '
     'pane (the curtain may slightly cover her); 4.3-5.0 s she stands motionless, head slightly raised, looking out. The clip '
     'ends exactly on the last frame: the chair pushed back and empty, Vera at the window. She never passes through the '
     'desk, chair or curtain, does not open the window or the door and does not take the phone; the chair does not vanish or '
     'move by itself; her reflection in the glass is not a second person. ' + MOUTH0 + SOLID, koniec=True,
     dzwiek=[('przesuniecie krzesla po wykladzinie (bez krokow)', 0.3, 0.9), ('tlo pokoju + odlegle miasto', 0.0, 4.0)])
clip('UJ13-11', 4, (0.0, 3.0),
     'View through the right window pane at the night city, from the eye height of a standing person, NO person in the '
     'frame: the lit white tower, the hills, rows of lights and the water; the curtain at the frame-right edge. ' + STATIC +
     PALETTE + NOONE + MOUTH0 + 'Second by second: 0-4.0 s calm: the lights on the water shimmer gently, single windows '
     'glow; nothing moves in the foreground, no traffic, no rain, no people. A very faint warm reflection of the desk lamp on '
     'the glass; no reflection of any face or silhouette; no neon signs, no letters.',
     dzwiek=[('odlegle miasto nieco wyrazniej niz w pokoju', 0.0, 3.0)])
clip('UJ13-12', 7, (0.0, 7.0),
     'Close-up of Vera in profile from the shoulders up, facing frame-LEFT toward the window glass; the camera at her side '
     'looking along the glass; behind her the dark right wall and the curtain, out of focus. ' + STATIC + PALETTE + VERA +
     ONE + 'Cold city-light reflections on her face from the frame-LEFT. Second by second: 0-3.0 s complete stillness, eyes '
     'open, her gaze far beyond the glass, light reflections in her eyes, very slow breathing; 3.0-6.0 s one slow blink '
     '(at about 4.0 s), a barely visible swallow (at about 5.0 s), a slow exhale; 6.0-7.0 s the last frame without any change '
     'of expression: a stone-calm face. Her face is not reflected in the glass as a second person. ' + MOUTH + EMO,
     dzwiek=[('cisza pokoju', 0.0, 7.0)])


# ---------------------------------------------------------------- kontrole niezaleznie od wlasnego JSON ---------------
def _txt(p):
    with open(os.path.join(REPO, p), encoding='utf-8') as f:
        return f.read()


def num(s):
    return float(s.replace(',', '.'))


def karta_naglowki():
    """Ujecia z naglowkow sek. 4 karty ('### UJ13-xx — ... — N s')."""
    sek4 = _txt(KARTA).split('## 4. Karty ujęć', 1)[1].split('\n## 5.', 1)[0]
    return {m.group(1): int(m.group(2)) for m in re.finditer(r'^### (UJ13-\d+) — .*? — (\d+) s', sek4, re.M)}


def karta_sek6():
    """Tabela sek. 6: id -> (w planie, generowac)."""
    sek6 = _txt(KARTA).split('## 6. Długości i koszt', 1)[1].split('\n## 7.', 1)[0]
    rows = {}
    for ln in sek6.splitlines():
        m = re.match(r'\| (UJ13-\d+) \| (\d+) \| (\d+) \|', ln)
        if m:
            rows[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    return rows


def sha256_pliku(p):
    h = hashlib.sha256()
    with open(os.path.join(REPO, p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def kontrole():
    err = []
    nag, t6 = karta_naglowki(), karta_sek6()
    ids = [c['id'] for c in C]
    if sorted(ids) != sorted(nag):
        err.append(f'ujecia spec != naglowki sek. 4 karty: {sorted(set(ids) ^ set(nag))}')
    if sorted(ids) != sorted(t6):
        err.append(f'ujecia spec != tabela sek. 6: {sorted(set(ids) ^ set(t6))}')
    fr = 1.0 / FPS
    for c in C:
        i = c['id']
        plan, gen = t6.get(i, (None, None))
        if c['gen'] != gen or nag.get(i) != gen:
            err.append(f'{i}: generowac spec {c["gen"]} / sek. 6 {gen} / naglowek {nag.get(i)}')
        dl = c['mont'][1] - c['mont'][0]
        if abs(dl - (plan or 0)) > fr:
            err.append(f'{i}: montaz {c["mont"]} ({dl} s) != plan sek. 6 ({plan} s)')
        if c['mont'][0] < 0 or c['mont'][1] > c['gen'] + 1e-6:
            err.append(f'{i}: montaz {c["mont"]} poza klipem {c["gen"]} s')
        if not (4 <= c['gen'] <= 30) or c['gen'] != int(c['gen']):
            err.append(f'{i}: dlugosc generacji {c["gen"]} spoza 4-30 s calkowitych')
    s_plan = sum(v[0] for v in t6.values())
    s_mont = sum(c['mont'][1] - c['mont'][0] for c in C)
    os_ = json.loads(_txt(OS))
    dl_os = os_['sc9']['dlugosc_s']
    if abs(s_mont - dl_os) > fr or abs(s_plan - dl_os) > fr:
        err.append(f'suma: montaz {s_mont} / plan {s_plan} / audio (os v4 sc9) {dl_os}')
    if os_['sc9'].get('kwestie') != 0:
        err.append(f'os audio sc9: kwestie {os_["sc9"].get("kwestie")} != 0 (sc. 9 bez mowy)')
    if not os.path.isfile(os.path.join(REPO, AUDIO)):
        err.append(f'brak pliku audio {AUDIO}')
    elif sha256_pliku(AUDIO) != AUDIO_SHA:
        err.append(f'SHA {AUDIO} != {AUDIO_SHA}')
    elif AUDIO_SHA not in _txt(KARTA):
        err.append('SHA audio sc. 9 nie wystepuje w karcie')
    wiek = re.compile(r'\b\d+\s*(?:-|\s)?(?:year|yr)s?[- ]?(?:old)?\b|\bage[d]? \d+', re.I)
    zakaz = re.compile(r'norwegian|english', re.I)
    for c in C:
        p = prompt(c)
        if wiek.search(p):
            err.append(f'{c["id"]}: liczbowy wiek w prompcie (ECHO-223)')
        if len(p.split()) > 650:
            err.append(f'{c["id"]}: prompt {len(p.split())} slow > 650')
        if zakaz.search(p.replace('subtitles', '')):
            err.append(f'{c["id"]}: jezyk mowy w prompcie (ECHO-319: sc. 9 bez mowy)')
        if 'MOUTH RULE' not in p and 'Nobody speaks' not in p:
            err.append(f'{c["id"]}: brak reguly ust')
        if c['id'] not in ('UJ13-02', 'UJ13-04', 'UJ13-05', 'UJ13-07', 'UJ13-09', 'UJ13-11') and 'EXACTLY ONE person' not in p:
            err.append(f'{c["id"]}: brak liczby osob')
    for (uid, rola) in BR9.ODBIORY9:
        if uid not in ids:
            err.append(f'ODBIORY9 zna {uid}, brak klipu')
    return err, s_mont, s_plan


def prompt(c):
    return STYLE + FIRST + c['body'] + ' ' + END


def klatka(uid, rola):
    ok, w = BR9.odbior(uid, rola)
    if ok:
        return {'status': 'PRZYJĘTA', 'plik': os.path.relpath(os.path.join(REPO, w['plik']), H),
                'sha256': w['sha256'], 'zrodlo_odbioru': BR9.STAN + ' + ' + BR9.DECYZJE + ' ' + ', '.join((BR9.ZAMKNIECIE,) + w['echo']),
                'zrodlo_sha': w['zrodlo'], 'uwaga': w.get('zrodlo_uwaga', '')}
    return {'status': 'OCZEKUJE', 'plik': None, 'powod': w}


def buduj():
    klipy, t0 = [], 0.0
    for c in C:
        st = klatka(c['id'], 'start')
        ko = klatka(c['id'], 'koniec') if c['koniec'] else None
        dl = c['mont'][1] - c['mont'][0]
        k = {
            'model': MODEL, 'style': 'ANIME', 'resolution': '480p', 'ratio': 'adaptive', 'proporcje': '16:9', 'fps': FPS,
            'return_last_frame': False, 'watermark': False, 'id': c['id'],
            'scene': f"Scena 9 (dawna 8, Oslo), ujecie {c['id']} (KARTY_UJEC_scena8.md sek. 4 i 6)",
            'duration_s': c['gen'], 'generate_audio': False,
            'montaz_karta': {'in_s': c['mont'][0], 'out_s': c['mont'][1], 'w_montazu_s': round(dl, 4),
                             'start_w_scenie_s': round(t0, 4), 'koniec_w_scenie_s': round(t0 + dl, 4)},
            'okna_ust_s': [], 'kwestie': [], 'tekst_kwestii': [],
            'nakladki_montaz': [{'id': i, 'tekst': t, 'od_s_klipu': a, 'do_s_klipu': b} for i, t, a, b in c['nakladki']],
            'dzwiek_zdarzenia': [{'co': co, 'od_s_klipu': a, 'do_s_klipu': b,
                                  'w_scenie_od_s': round(t0 + a - c['mont'][0], 3)} for co, a, b in c['dzwiek']
                                 if c['mont'][0] <= a <= c['mont'][1]],
            'tryb_klatek': 'pierwsza + ostatnia' if c['koniec'] else 'pierwsza',
            'START': st, 'KONIEC': ko if ko else {'status': 'nie dotyczy', 'plik': None},
            'first_frame': st['plik'], 'last_frame': ko['plik'] if ko else None,
            'prompt_en': {'ANIME': prompt(c)}, 'slow_promptu': len(prompt(c).split()),
        }
        pw = BR9.bramka(k)
        k['bramka_powody'] = pw
        k['gotowy_do_generacji'] = not pw
        klipy.append(k)
        t0 += dl
    return klipy


# Regeneracja _rN: wynik do wideo/<ID>_rN.*, oryginalu NIE ruszamy; dopisek do promptu tylko przy --sufiks.
DOPISEK_R = {
    'UJ13-06': ('Vera lifts exactly ONE phone from the desk; no second phone remains on the desk at any moment. The lifted '
                'phone shows its BACK side to the camera, its screen facing Vera, and her hand does not cover the other '
                'phone area or any second phone.'),
}


def sufiks_ok(sufiks):
    return sufiks is None or re.fullmatch(r'_r[1-9]', sufiks) is not None


def tekst_klipu(k, sufiks=None):
    t = k['prompt_en']['ANIME']
    if sufiks and k['id'] in DOPISEK_R:
        t += ' ' + DOPISEK_R[k['id']]
    return t


def generuj(spec, ids, limit, sufiks=None):
    """PLATNE. Wywolywane wylacznie z flaga --generuj. Klucz: proxy (Bearer proxy-injected). generate_audio zawsze false."""
    if not sufiks_ok(sufiks):
        sys.exit(f'--sufiks musi miec postac _r1.._r9, jest {sufiks!r} - odmowa')
    if not ids:
        sys.exit('--generuj wymaga jawnych ID ujec (np. UJ13-05); bez ID zadne zadanie nie startuje')
    wyb = [k for k in spec['clips'] if k['id'] in ids]
    if len(wyb) != len(ids):
        sys.exit(f'nieznane ID: {sorted(set(ids) - {k["id"] for k in wyb})}')
    odm = [p for k in wyb for p in BR9.bramka(k)]   # liczone od nowa (SC9_STAN, ECHO, SHA pliku, karta)
    if odm:
        print('ODMOWA bramki (przed jakimkolwiek zadaniem):')
        for p in odm:
            print(' -', p)
        sys.exit(2)
    if sufiks:   # nigdy nie nadpisujemy: istniejacy wynik _rN = odmowa przed siecia
        for k in wyb:
            for rozsz in ('.mp4', '.task.json'):
                f = os.path.join(H, 'wideo', k['id'].replace('/', '-') + sufiks + rozsz)
                if os.path.exists(f):
                    sys.exit(f'{os.path.basename(f)} juz istnieje - odmowa (bez nadpisywania)')
    koszt = sum(k['duration_s'] for k in wyb) * USD_S
    if koszt > limit + 1e-9:
        sys.exit(f'koszt {koszt:.2f} USD > limit {limit:.2f} USD - odmowa')
    import base64, time, urllib.request   # moduly sieciowe dopiero po bramce i limicie
    os.makedirs(os.path.join(H, 'wideo'), exist_ok=True)
    hdr = {'Authorization': 'Bearer proxy-injected', 'Content-Type': 'application/json'}

    def img(p, role):
        b = base64.b64encode(open(os.path.join(H, p), 'rb').read()).decode()
        return {'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + b}, 'role': role}

    for k in wyb:
        content = [{'type': 'text', 'text': tekst_klipu(k, sufiks)}, img(k['first_frame'], 'first_frame')]
        if k['last_frame']:
            content.append(img(k['last_frame'], 'last_frame'))
        body = {'model': k['model'], 'content': content, 'resolution': k['resolution'], 'ratio': k['ratio'],
                'duration': k['duration_s'], 'generate_audio': False, 'watermark': False}
        print(k['id'], 'BRAMKA OK -> zadanie POST', BASE, flush=True)
        req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers=hdr, method='POST')
        tid = json.load(urllib.request.urlopen(req, timeout=120))['id']
        print(k['id'], 'zadanie', tid, flush=True)
        while True:
            time.sleep(15)
            r = json.load(urllib.request.urlopen(urllib.request.Request(BASE + '/' + tid, headers=hdr), timeout=60))
            if r.get('status') in ('succeeded', 'failed', 'cancelled', 'expired'):
                break
        nazwa = k['id'].replace('/', '-') + (sufiks or '')
        with open(os.path.join(H, 'wideo', nazwa + '.task.json'), 'w') as f:
            json.dump(r, f, ensure_ascii=False, indent=1)
        if r.get('status') != 'succeeded':
            sys.exit(f'{k["id"]}: {r.get("status")}')
        urllib.request.urlretrieve(r['content']['video_url'], os.path.join(H, 'wideo', nazwa + '.mp4'))
        print(k['id'], 'OK', flush=True)


def main():
    a = sys.argv[1:]
    err, s_mont, s_plan = kontrole()
    if err:
        print('KONTROLE: BLAD'); [print(' -', e) for e in err]
        sys.exit(1)
    klipy = buduj()
    gen = sum(k['duration_s'] for k in klipy)
    spec = {'version': 1, 'project': 'ZERO',
            'comment': 'Scena 9 (dawna 8, Oslo, UJ13): zbuduj_spec_sc9.py z KARTY_UJEC_scena8.md (sek. 4, 6), audio '
                       'E01_SCENA09_dialog_v1 (cisza, 0 kwestii), klatki wg SC9_STAN.md + ECHO-312; bez mowy, okna ust: brak',
            'zrodla': {'karta': KARTA, 'audio_dialog': AUDIO, 'os_audio': OS + ' (klucz sc9)', 'stan_klatek': BR9.STAN},
            'audio': {'dialog_plik': AUDIO, 'dialog_sha256': AUDIO_SHA, 'dialog_dlugosc_s': 57.0, 'kwestie': 0,
                      'okna_ust': 'brak w kazdym ujeciu (usta zamkniete)',
                      'muzyka': 'brak pliku sc. 9 (Q18 B vs MUZYKA_E01_opis_scen: do decyzji, SC9_PYTANIA)',
                      'tlo': 'brak stemu tla sc. 9 (do wygenerowania/montazu)'},
            'kontrola': {'klipy_spec': len(klipy), 'ujecia_karta_sek4': len(karta_naglowki()), 'wiersze_sek6': len(karta_sek6()),
                         'suma_montazu_s': round(s_mont, 4), 'suma_planu_karta_s': s_plan, 'dlugosc_audio_s': 57.0,
                         'generowanie_s': gen, 'koszt_usd': round(gen * USD_S, 4), 'stawka_usd_s': USD_S},
            'clips': klipy}
    with open(os.path.join(H, OUT), 'w', encoding='utf-8') as f:
        json.dump(spec, f, ensure_ascii=False, indent=1)
    przyj = sum(1 for k in klipy if k['gotowy_do_generacji'])
    print(f'{len(klipy)} klipow, generowanie {gen} s, montaz {s_mont:.4f} s (audio 57,000 s), koszt {gen * USD_S:.4f} USD; '
          f'gotowe do generacji (bramka: odbior + SHA + karta): {przyj}')
    if '--generuj' in a:
        i = a.index('--generuj')
        ids = []
        for x in a[i + 1:]:
            if x.startswith('--'):
                break
            ids.append(x)
        if '--limit-usd' not in a:
            sys.exit('--generuj wymaga --limit-usd KWOTA (zgoda wlasciciela)')
        suf = a[a.index('--sufiks') + 1] if '--sufiks' in a else None
        generuj(spec, ids, float(a[a.index('--limit-usd') + 1]), suf)
    else:
        print('bez flagi --generuj: zadnych zadan sieciowych')


if __name__ == '__main__':
    main()
