#!/usr/bin/env python3
"""Buduje media/E01_sc8/spec_sc8_flash480.json: SCENA 8 w filmie (dawna scena 6, ujecia UJ9-xx, Centrum PSE, T−9).

Zrodla (zlecenie WIDEO-sc7-sc8-PRZYG-01, ECHO-251):
  karty   docs/produkcja/wideo/KARTY_UJEC_scena6.md  (A0.1, A0.4 = dlugosci i okna ust, A0.5 = telefon biurkowy,
          sek. 4 = ruch, sek. 6 = koszt)
  os      media/audio_scen/E01/E01_SCENA08_os_v3.json  (mix v3, 88,833 s)
  klatki  media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md + FC w media/grafika_api/
UWAGA numeracja: sc8 = dawna scena 6 (UJ9). KARTY_UJEC_scena8.md to INNA scena (9 w filmie) - nie uzywac.

Parametry jak sceny 0-6: Seedance 2.5 Flash, 480p, kadr 16:9 (ratio 'adaptive' w trybie klatek = proporcje klatki
1920x1080), 24 kl./s, generate_audio=false (test ECHO-218 tylko przelacznikiem --audio-echo218, wymaga zgody wlasciciela).

Uzycie (z katalogu repozytorium):
  python3 -I media/E01_sc8/zbuduj_spec_sc8.py            # buduje spec + kontrole; ZADNYCH zadan sieciowych
  python3 -I media/E01_sc8/zbuduj_spec_sc8.py --generuj UJ9-15 --limit-usd 0.30
        # PLATNE: tylko z jawna flaga --generuj, tylko klipy z klatkami PRZYJETA, tylko w limicie kwoty
  ... --generuj UJ9-07 --sufiks _r2 --limit-usd 0.60   # regeneracja do wideo/UJ9-07_r2.mp4 (bez nadpisania)
Klucz API nigdy w pliku: naglowek 'Authorization: Bearer proxy-injected' (proxy podstawia klucz)."""
import json, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(H, '..', '..'))
KARTA = 'docs/produkcja/wideo/KARTY_UJEC_scena6.md'
OS = 'media/audio_scen/E01/E01_SCENA08_os_v3.json'
STATUS = 'media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md'
OUT = 'spec_sc8_flash480.json'
MODEL = 'dreamina-seedance-2-5-flash-261115'
USD_S = 0.0675   # Seedance 2.5 Flash 480p, KARTY_UJEC_scena6.md sek. 6; INSTRUKCJA_unikanie_bledow_generowania_wideo.md w. 65
FPS = 24
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks'
G = '../grafika_wyniki/E01_sc7_sc8/'

# ---------------------------------------------------------------- klatki i bramka (WIDEO-SHA-KLATEK) ----------------
# Odbior klatki wylacznie z STATUS sek. A i EVAL/FC sesji weryfikacyjnej (nie z MANIFEST dostawcy); lista odbiorow, SHA
# i blokady karty (A0.2) w jednym miejscu: media/E01_wspolne/bramka_klatek.py.
sys.path.insert(0, os.path.join(H, '..', 'E01_wspolne'))
import bramka_klatek as BR  # noqa: E402
import bramka_kontynuacji as BK  # noqa: E402
PREF = 'UJ9'
PRZYJETE = {k: (os.path.relpath(os.path.join(REPO, w['plik']), H), w['opis'])
            for k, w in BR.ODBIORY.items() if k[0].startswith(PREF + '-')}


def klatka(uid, rola):
    ok, w = BR.odbior(uid, rola)
    if ok:
        return {'status': 'PRZYJĘTA', 'plik': os.path.relpath(os.path.join(REPO, w['plik']), H), 'zrodlo_statusu': w['opis'],
                'sha_odbioru': w['sha'], 'zrodlo_sha': w['zrodlo']}
    return {'status': 'OCZEKUJE', 'plik': None,
            'placeholder': f"E01_SC08_{uid.replace('/', '-')}_{rola}_<wersja po przyjęciu>.png",
            'zrodlo_statusu': 'STATUS_WERYFIKACJI_2026-12-10.md / FC: ' + w}


# ---------------------------------------------------------------- stale fragmenty promptu (karta sek. 1-2, A0.1, A0.5)
STYLE = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background. Polish '
         'power grid dispatch control room (PSE), Warsaw, present day, afternoon: cool working light of the room plus warm '
         'streaks of afternoon sunlight from the large windows. ')
FIRST = ('The first frame is given as an image: keep EXACTLY that room, camera position, framing, light, people and props '
         'for the whole clip; continue from it naturally. ')
LAST = 'The last frame is also given as an image: the clip ends exactly on that frame. '
STATIC = 'STATIC CAMERA: the camera does not move, zoom, pan or tilt at all. '
ROOM = ('The room stays exactly as in the first frame (never mirrored): ONE large video wall with a CALM GREEN map of POLAND '
        '(it stays green, no orange or red points), the grey two-door metal cabinet left of the video wall stays CLOSED, the '
        'row of large windows on the right, rows of console desks with two monitors and ONE black desk phone each; every '
        'desk in view is occupied by a SEATED operator working calmly, except the empty desk directly to the left of '
        'Marta\'s desk (its empty chair stands about 0.5 m out from the desk, facing it, and nobody moves it); nobody in the '
        'background stands up, walks, enters or leaves; nobody in the background looks like Marta, Tomek or the duty '
        'officer; the glass door stays CLOSED. ')
# Krotsze warianty ROOM i PHONE dla UJ9-03 i UJ9-04 (pelne wersje dawaly 721 i 709 slow, limit 650: BG-522/503).
# Tresc ta sama co w ROOM/PHONE, bez powtorzen opisu, ktory niesie klatka START (zasada: prompt = ruch).
ROOM_S = ('The room stays exactly as in the first frame (never mirrored): ONE large video wall with a CALM GREEN map of POLAND '
          '(no orange or red points), the grey cabinet CLOSED, large windows on the right, rows of '
          'console desks; every desk in view is occupied by a SEATED operator working calmly, except the empty desk directly '
          'to the left of Marta\'s desk (its empty chair stays 0.5 m out, nobody moves it); nobody in the background '
          'stands up, walks, enters or leaves; the glass door stays CLOSED. ')
PHONE_S = ('The desk phone of the empty desk: black office phone, handset lying along its LEFT side on the hook, black COILED '
           'cord, small green line light; it stands at the LEFT end of the empty desk. Marta\'s own desk phone is never '
           'touched. The phones do not ring. ')
MARTA = ('Marta as in the first frame: dark brown hair pinned LOW in a loose bun with a few loose strands framing the face, a '
         'loose dark graphite zip-up jacket with a stand-up collar, dark T-shirt under it, dark straight trousers, dark '
         'shoes. ')
TOMEK = ('Tomek as in the first frame: short slightly tousled brown hair, light blue collared shirt with sleeves rolled to '
         'the elbows and the top button open, navy trousers, brown shoes, empty hands. ')
DYZ = ('The duty officer as in the first frame: long dark brown hair in a HIGH PONYTAIL with a few strands by the face, a '
       'cream-white collared blouse, dark high-waisted trousers, black flat shoes (she is NOT Marta: no low bun, no '
       'graphite jacket). ')
PHONE = ('The desk phone of the empty desk: black office phone with a low slanted body, the handset lying along its LEFT '
         'side on the hook, keypad on the right and a small grey display WITHOUT readable characters, a black COILED cord, '
         'a small green line light; it stands at the LEFT end of the empty desk next to its left monitor. Marta\'s own desk '
         'phone next to her RIGHT monitor is never touched. The phones do not ring. ')
HANDSET = ('The handset stays in her RIGHT hand at her RIGHT ear (the far side of her head from the camera): only her fingers '
           'and the edge of the handset are visible behind her cheek; the coiled cord hangs down to the phone; her mouth and '
           'the near cheek stay fully visible. ')
AXIS = ('Screen direction: Marta is on the frame-RIGHT side and faces frame-left; Tomek on the frame-LEFT side faces '
        'frame-right. ')
SOLID = ('PHYSICAL RULE: desks, chairs, the cabinet and the desk phones are solid; every person walks around them, nobody '
         'passes through furniture or another person. Every person has exactly ONE head, two arms, two legs and five '
         'fingers on each hand. No bowing. ')
CLOSED = 'MOUTH RULE: nobody speaks in this clip; every mouth stays closed and still for the WHOLE clip. '
EMO = 'No tears, no trembling lips, no melodramatic gestures. '
END = ('No cut inside the clip, no transition. No background music, no on-screen text, no readable letters or numbers '
       'anywhere on monitors, keys, phones, the cabinet or the video wall, no logos.')


def n_people(n):
    w = {1: 'ONE person', 2: 'TWO people', 3: 'THREE people'}[n]
    return (f'EXACTLY {w} in the foreground, each appears ONCE, nobody close to the camera, no shoulder or head in the '
            f'foreground. ')


def lip(who):
    return (f'LIP-SYNC RULE: {who} moves the lips ONLY inside the speaking window given above; before and after it and in '
            f'the listed pauses the lips are closed and still; everybody else keeps the lips closed the whole clip. '
            f'Polish dialogue (the voice is added in editing). ')


C = []


def clip(uid, gen, mont, body, okna=(), koniec=False, kwestie=()):
    C.append(dict(id=uid, gen=gen, mont=mont, body=body, okna=list(okna), koniec=koniec, kwestie=list(kwestie)))


clip('UJ9-01', 4, (0.0, 4.0), 'Wide shot of the room from standing eye height from the side of the glass door towards the '
     'front wall with the video wall; a very slow push-in of a few percent is allowed, without changing the shot size. ' +
     ROOM + MARTA + TOMEK + PHONE + n_people(2) + 'Marta sits at her desk in the 4th row from the video wall, in the RIGHT '
     'half of the frame, seen from behind in three-quarter view, a black pen in her RIGHT hand. Tomek stands on the free '
     'floor in front of the video wall in the LEFT half of the frame, side-on to the video wall, facing right towards '
     'Marta, empty hands. The empty desk with its phone (handset on the hook) is directly to Marta\'s left. Second by '
     'second: 0-1.2 s Marta looks at her left monitor and taps the pen lightly on the desk; 1.2-2.2 s Tomek raises his '
     'RIGHT hand and calmly points at part of the map; Marta looks up at the video wall; 2.2-3.0 s Marta nods once, Tomek '
     'lowers his hand; 3.0-4.0 s Marta looks back at her monitor, Tomek looks at the video wall. ' + CLOSED + SOLID)
clip('UJ9-02', 8, (0.0, 8.0), 'Medium shot from the waist up of the DUTY OFFICER alone at her desk in the last row, '
     'three-quarter view, looking frame-LEFT towards the front of the room (towards Marta off screen); background: the '
     'back wall with a long interior window, out of focus, NO glass door in the frame. ' + STATIC + DYZ + n_people(1) +
     'She stands next to her chair. Second by second: 0-1.0 s she stands and takes a breath; 1.0-1.4 s she raises her RIGHT '
     'hand to shoulder height (a "hey, you" gesture) and keeps it up. Speaking window 1.50-5.03 s (pause with closed lips '
     '3.92-4.38 s): she calls loudly and clearly across the room without shouting. 5.2-6.0 s she lowers her hand; '
     '6.0-8.0 s she keeps looking left, waits, lips closed, nods slightly as if Marta gave a sign. She does not pick up '
     'any phone and does not walk. ' + lip('the duty officer') + SOLID,
     okna=[('DYZURNA', 1.50, 5.03, [(3.92, 4.38)])], kwestie=['E01-S06-001'])
clip('UJ9-03', 7, (0.0, 7.0), 'Wide medium shot from behind-right: the camera stands in the aisle between Marta\'s row and '
     'the row behind it, about 2.5 m behind her chair, at standing eye height; Marta at her desk in the RIGHT half of the '
     'frame, seen three-quarter from behind; the empty neighbouring desk (same console, to her LEFT) in the centre-left of '
     'the frame with its phone at its LEFT end; the video wall with the green map high in the background left, windows on '
     'the right. ' + STATIC + LAST + ROOM_S + MARTA + PHONE_S + n_people(1) + 'The green line light of the empty desk\'s phone '
     'blinks. Second by second: 0-1.0 s she looks at her monitor; 1.0-2.0 s she turns her head over her RIGHT shoulder to '
     'the right towards the back of the room, brows slightly up (her face in profile to the camera); 2.0-2.5 s one short '
     'nod; 2.5-3.0 s her RIGHT hand with the pen goes down to the desk; at 3.00 s the pen touches the desk to the right of '
     'the keyboard; 3.3-3.8 s both hands on the desk edge, weight forward; 3.80-4.73 s she stands up and her chair rolls '
     'back about 0.5 m from the push of her calves and stays pushed back, it does not fall; 4.8-6.2 s she takes TWO calm '
     'steps frame-LEFT along the edge of the console to the empty desk, passing behind the backrest of its empty chair on '
     'the camera side without touching it; 6.2-7.0 s she stands facing that phone, looks at the blinking light, her RIGHT '
     'hand rises above the handset (she does not pick it up yet). She does not run. ' + CLOSED + SOLID, koniec=True)
clip('UJ9-04', 5, (0.0, 5.0), 'Medium shot from the waist up of MARTA alone, standing at the empty desk next to hers. The '
     'camera stands in the central aisle at the left end of the console at eye height, looking along the console towards '
     'the windows: the empty desk with the black desk phone at the LEFT edge of the frame (lower left), Marta in the RIGHT '
     'half, face three-quarter to the LEFT (towards the phone and monitors); in the background right her pushed-back empty '
     'chair, rows of desks with operators and the sunny windows, out of focus. ' + STATIC + ROOM_S + MARTA + PHONE_S +
     n_people(1) + 'Start: she stands facing the desk about 0.3 m from its edge, handset on the hook, the green line light '
     'on, her RIGHT hand just above the handset, left arm along her body. Second by second: 0.09-0.23 s her fingers close '
     'around the handset; 0.43 s the handset leaves the hook; 0.5-1.2 s she brings it to her RIGHT ear; 1.2-1.49 s still. '
     'Speaking window 1.49-2.72 s: she speaks professionally, evenly, without warmth; no hand movement during speech. '
     '3.0-5.0 s she listens, eyes on one point of the neighbouring monitor, left arm along her body. ' + HANDSET +
     lip('Marta') + SOLID, okna=[('MARTA', 1.49, 2.72, [])], kwestie=['E01-S06-002'])
clip('UJ9-05', 9, (0.0, 9.0), 'Close-up from the shoulders of MARTA alone, three-quarter to the LEFT, level, from the same '
     'side as the previous shot but closer and more from the front; background: rows of desks with operators and the '
     'windows, completely out of focus. CAMERA LOCKED: no movement, no push-in, no cut. ' + MARTA + HANDSET + n_people(1) +
     'Second by second: 0-3.0 s she listens, face still; 3.0-4.0 s her brows draw together very slightly and smooth out; '
     '4.0-5.0 s eyes still, breath held; 5.0-6.0 s a slow quiet breath out; 6.0-9.0 s professional neutrality. The handset '
     'never changes hand. ' + CLOSED + EMO)
clip('UJ9-06', 11, (0.0, 11.0), 'Extreme close-up of her face from a slightly lower position, almost frontal (slightly from '
     'the left), in the RIGHT half of the frame; background completely out of focus (room, windows). ' + STATIC + MARTA +
     HANDSET + n_people(1) + 'Second by second: 0-1.2 s she listens; 1.2-1.5 s she holds her breath. Speaking window '
     '1.51-1.94 s: one quiet word. 2.1-11.0 s she keeps listening, lips closed; at about 6.5 s one slow blink. ' +
     lip('Marta') + EMO, okna=[('MARTA', 1.51, 1.94, [])], kwestie=['E01-S06-003'])
clip('UJ9-07', 6, (0.0, 6.0), 'Close shot from the chest up from the side, from a second position in the central aisle '
     '(camera lower and closer to the desk, more in profile than the earlier medium shot), so that the phone body on the '
     'desk is in the frame at the LOWER LEFT edge; Marta in the RIGHT half, three-quarter to the LEFT. ' + STATIC + MARTA +
     PHONE + n_people(1) + 'Start: the handset at her right ear, the phone body on the desk with an empty hook, the coiled '
     'cord from the phone to the handset. Second by second: 0-1.2 s she listens; 1.2-1.5 s a short breath in. Speaking '
     'window 1.51-3.48 s (pause with closed lips 2.20-2.60 s): calm, professional; a small nod after the first word. '
     '3.6-3.7 s a short breath out through the nose; 3.7-4.6 s with her RIGHT hand she moves the handset away from her ear '
     'and down to the phone (the coiled cord shortens); 4.6-4.8 s she lowers it onto the hook; at 4.80 s the handset lands '
     'on the hook (visibly, it does not vanish); 4.9-6.0 s her right hand rests on the handset a moment, her eyes drop for '
     'a split second and come back. No hand movement with the handset before 3.48 s. ' + lip('Marta') + SOLID,
     okna=[('MARTA', 1.51, 3.48, [(2.20, 2.60)])], kwestie=['E01-S06-004'])
clip('UJ9-08', 5, (0.0, 5.0), 'Wide medium two-shot: the camera stands in the central aisle (the one with cable channels) '
     'about 4 m behind Marta\'s console at eye height, looking towards the front wall; the video wall with the green map in '
     'the background; Marta in the RIGHT half, standing at the empty desk, seen from the side three-quarter from behind; '
     'Tomek at first in the central aisle at the left end of the 3rd row (about 3 m in front of Marta), centre-left, in '
     'the depth. ' + STATIC + LAST + ROOM + MARTA + TOMEK + AXIS + n_people(2) + 'The handset is on the hook. Second by '
     'second: 0-1.0 s Marta stands still facing the phone, eyes on one point, shallow breathing; Tomek looks at her, brows '
     'slightly drawn; 1.0-3.8 s Tomek walks calmly along the central aisle towards the camera, about 2.5-3 m, four normal '
     'steps; 3.8-4.3 s he turns towards Marta and stops about 1 m to her left; 4.0-4.5 s Marta turns her head and shoulders '
     'to the left towards him; 4.5-5.0 s they stand and look at each other. Marta does not touch the phone. ' + CLOSED +
     SOLID, koniec=True)
clip('UJ9-09', 4, (0.0, 2.4167), 'Close two-shot from the chest up, from the side, tight: Tomek in the LEFT half facing '
     'right, Marta in the RIGHT half facing left; behind Marta the edge of the empty desk with the black phone (handset on '
     'the hook); background: rows of desks and the video wall, out of focus. ' + STATIC + MARTA + TOMEK + AXIS +
     n_people(2) + 'Second by second: 0-1.2 s Tomek leans his torso slightly towards Marta. Speaking window of TOMEK '
     '1.47-2.10 s: one quiet word. 2.3-4.0 s he waits. Marta keeps her lips closed the whole clip. ' + lip('Tomek') +
     SOLID, okna=[('TOMEK', 1.47, 2.10, [])], kwestie=['E01-S06-005'])
clip('UJ9-10', 8, (1.0833, 8.0), 'Close-up from the shoulders of MARTA alone, three-quarter to the LEFT (towards Tomek off '
     'screen left), level; the camera stands in the central aisle to the right of Tomek; background: a row of desks and '
     'the windows with warm light, out of focus. No shoulder of Tomek in the foreground. ' + STATIC + MARTA + n_people(1) +
     'She stands turned left, arms along her body. Second by second: 0-1.2 s she looks at Tomek; 1.2-1.5 s a quiet breath '
     'in. Speaking window 1.50-7.65 s (pauses with closed lips 4.73-5.00 s and 6.38-6.80 s): she speaks very calmly; on '
     'the words about no contact the corner of her mouth tightens and her right hand clenches minimally; the last short '
     'phrase 6.80-7.65 s quieter. 7.7-8.0 s lips closed, eyes on Tomek. No hand to the face. ' + lip('Marta') + EMO,
     okna=[('MARTA', 1.50, 7.65, [(4.73, 5.00), (6.38, 6.80)])], kwestie=['E01-S06-006'])
clip('UJ9-11/12', 7, (1.0, 5.5833), 'Close-up from the shoulders of TOMEK alone, three-quarter to the RIGHT (towards Marta '
     'off screen right); background: the central aisle and the edge of the video wall with the green map, out of focus. '
     'No shoulder of Marta in the foreground. ' + STATIC + TOMEK + n_people(1) + 'He stands turned right, hands loose. '
     'Second by second: 0-1.0 s he looks; 1.0-3.0 s he looks at Marta, lips closed; 2.8-3.0 s a short breath in. Speaking '
     'window 3.00-5.26 s (pause with closed lips 4.09-4.43 s): he speaks gently; at about 4.0 s his RIGHT hand makes half a '
     'gesture and drops before 5.26 s. 5.3-7.0 s he waits. He does not walk away. ' + lip('Tomek'),
     okna=[('TOMEK', 3.00, 5.26, [(4.09, 4.43)])], kwestie=['E01-S06-007'])
clip('UJ9-13', 6, (1.0833, 6.0), 'Close shot from the chest up (wider than her close-up), three-quarter to the LEFT, from a '
     'slightly higher position, from the same side as her close-up; RIGHT half of the frame; background: the console and '
     'the windows, out of focus. ' + STATIC + MARTA + n_people(1) + 'Second by second: 0-1.2 s she looks at Tomek, '
     'shoulders slightly raised, fingers clenched; 1.2-1.5 s held breath. Speaking window 1.47-3.50 s (pause with closed '
     'lips 2.13-2.42 s): very calmly, too calmly. 3.7-4.2 s her eyes slide to the side; 4.2-6.0 s she calmly turns to the '
     'RIGHT (away from Tomek, along the console towards her own desk) and takes the first step; at the end she is seen '
     'three-quarter from behind at the right edge of the frame. She does not turn before 3.50 s. Tomek does not enter the '
     'frame. ' + lip('Marta') + EMO + SOLID, okna=[('MARTA', 1.47, 3.50, [(2.13, 2.42)])], kwestie=['E01-S06-008'])
clip('UJ9-14', 6, (0.0, 6.0), 'The same set-up as the shot in which she stood up: from behind-right, about 2.5 m behind '
     'her chair. ' + STATIC + LAST + ROOM + MARTA + PHONE + n_people(1) + 'Tomek is NOT in the frame. Start: she stands at '
     'the empty desk already turned RIGHT towards her own pushed-back chair, the pen lies on her desk to the right of the '
     'keyboard. Second by second: 0-1.0 s she stands and looks at her chair; 1.0-2.3 s two calm steps frame-RIGHT along '
     'the console, behind the backrest of the neighbour\'s empty chair (without touching it); 2.3-2.9 s she stops at her '
     'pushed-back chair (on its left side) and holds the backrest with her left hand; 3.00-3.93 s she sits down, the chair '
     'takes her weight; 3.9-4.6 s she pulls herself with the chair to the desk with her feet and puts her hands on the '
     'keyboard; 4.6-6.0 s she looks at the monitor, neutral face, straight back, hands still (she does not type). She '
     'does not sit on the neighbour\'s chair. ' + CLOSED + SOLID, koniec=True)
clip('UJ9-15', 4, (0.0, 4.0), 'Close-up of her face at the monitor, from the front-left (from the side of the monitors), '
     'RIGHT half of the frame, three-quarter to the LEFT, lightly lit by the screen; background out of focus. CAMERA '
     'LOCKED. ' + MARTA + n_people(1) + 'Second by second: 0-1.0 s still; 1.0-2.2 s her eyes work over the screen; '
     '2.2-2.8 s only her eyes move further LEFT and slightly up, above the monitors (towards the cabinet on the front wall) '
     '- the head does not move, breath held for half a second; 2.8-4.0 s her gaze holds that point. She never looks to '
     'the right. ' + CLOSED + EMO)
clip('UJ9-16', 4, (1.5, 2.5), 'Close shot of the cabinet: a grey two-door metal cabinet with two vertical handles in the '
     'middle, both doors closed, by the wall next to the video wall (the edge of the green map at the right edge of the '
     'frame, out of focus); slightly from below, from the side of Marta\'s desk. ' + STATIC + 'NO people. The whole clip: '
     'the cabinet stays closed and still, nobody touches it, no folder visible; the doors never open; no stickers, labels '
     'or numbers on the cabinet. ' + CLOSED)
clip('UJ9-17', 4, (0.0, 4.0), 'The same framing as the close-up of her face at the monitor: from the front-left, RIGHT half '
     'of the frame, three-quarter to the LEFT, lit by the screen. ' + STATIC + MARTA + n_people(1) + 'Start: her eyes still '
     'up and to the left. Second by second: 0-1.0 s still, a shadow in her eyes; 1.0-2.0 s her gaze returns to the monitor, '
     'the eyes regain professional focus; 2.0-3.0 s brows minimally drawn, lips pressed, breathing steady; from about '
     '2.5 s her fingers start typing on the keyboard (hands at the bottom edge of the frame); 3.0-4.0 s she works. ' +
     CLOSED + EMO)

# ---------------------------------------------------------------- kontrole niezaleznie od wlasnego JSON ---------------
def num(s):
    return float(s.replace(',', '.').replace('−', '-'))


def karta_a04():
    """Wiersze tabeli A0.4 karty: id -> (montaz in, out, w montazu, generowac). Czytane z pliku karty."""
    t = open(os.path.join(REPO, KARTA), encoding='utf-8').read()
    sek = re.split(r'\n#{2,3} ', t.split('### A0.4', 1)[1], maxsplit=1)[0]
    rows = {}
    for ln in sek.splitlines():
        m = re.match(r'\| (UJ9-[0-9/]+) \|', ln)
        if not m:
            continue
        k = [x.strip() for x in ln.strip().strip('|').split('|')]
        a, b = k[7].split('–')
        rows[m.group(1)] = (num(a), num(b), num(k[9]), int(k[10]))
    return rows


def karta_naglowki():
    """Ujecia z naglowkow sek. 4 karty ('### UJ9-xx — ... — N s')."""
    t = open(os.path.join(REPO, KARTA), encoding='utf-8').read()
    sek4 = t.split('## 4. Karty ujęć', 1)[1].split('\n## 5.', 1)[0]
    out = {}
    for m in re.finditer(r'^### (UJ9-[0-9/]+) — .*? — (\d+) s', sek4, re.M):
        out[m.group(1)] = int(m.group(2))
    return out


def status_fail():
    """Klatki z FAIL w STATUS (sek. D) - nie moga byc wejsciem."""
    t = open(os.path.join(REPO, STATUS), encoding='utf-8').read()
    return set(re.findall(r'^\| (UJ[89]-[0-9-]+) \| \d/5 FAIL', t, re.M))


def kontrole():
    err = []
    os_ = json.load(open(os.path.join(REPO, OS), encoding='utf-8'))
    a04, nag = karta_a04(), karta_naglowki()
    ids = [c['id'] for c in C]
    osi = [u['ujecie'] for u in os_['ujecia']]
    if ids != osi:
        err.append(f'kolejnosc/zestaw ujec spec != os: {ids} vs {osi}')
    if sorted(ids) != sorted(nag):
        err.append(f'ujecia spec != naglowki sek. 4 karty: {sorted(set(ids) ^ set(nag))}')
    if sorted(ids) != sorted(a04):
        err.append(f'ujecia spec != tabela A0.4: {sorted(set(ids) ^ set(a04))}')
    fr = 1.0 / FPS
    for c, u in zip(C, os_['ujecia']):
        i = c['id']
        if i in a04:
            ka, kb, kw, kg = a04[i]
            if c['gen'] != kg or nag.get(i) != kg:
                err.append(f'{i}: generowac spec {c["gen"]} / A0.4 {kg} / naglowek {nag.get(i)}')
            if abs(c['mont'][0] - ka) > fr or abs(c['mont'][1] - kb) > fr or abs((kb - ka) - kw) > 0.002:
                err.append(f'{i}: montaz spec {c["mont"]} vs A0.4 {ka}-{kb} ({kw})')
        if u['dlugosc_klipu_karta_s'] != c['gen']:
            err.append(f'{i}: dlugosc klipu os {u["dlugosc_klipu_karta_s"]} != karta {c["gen"]}')
        if abs(u['in_s'] - c['mont'][0]) > fr or abs(u['out_s'] - c['mont'][1]) > fr:
            err.append(f'{i}: in/out os {u["in_s"]}-{u["out_s"]} != karta {c["mont"]}')
        if u['out_s'] > c['gen'] + 1e-6:
            err.append(f'{i}: out {u["out_s"]} poza klipem {c["gen"]} s')
    s_karta = sum(v[2] for v in a04.values())
    s_os = sum(u['out_s'] - u['in_s'] for u in os_['ujecia'])
    if abs(s_karta - os_['dlugosc_s']) > fr or abs(s_os - os_['dlugosc_s']) > fr:
        err.append(f'suma: karta {s_karta:.4f} / os (in-out) {s_os:.4f} / os dlugosc {os_["dlugosc_s"]}')
    fail = status_fail()
    for c in C:
        for rola in ('start', 'koniec'):
            if (c['id'], rola) in PRZYJETE:
                # Decyduje biezacy odbior (bramka: wiersz SC8_ZAMKNIECIE PASS/PWN/CLEAR + plik + pelny SHA-256), nie sam
                # stary wiersz "FAIL" w STATUS sek. D (dotyczy zastapionej wersji). FAIL blokuje, gdy klatka nie ma
                # waznego odbioru, albo gdy jej odbior pochodzi ze STATUS (bez SC8_ZAMKNIECIE), czyli ten sam wiersz.
                ok, w = BR.odbior(c['id'], rola)
                if not ok:
                    err.append(f'{c["id"]} {rola}: brak waznego odbioru ({w})' +
                               (' + FAIL w STATUS' if c['id'] in fail else ''))
                elif c['id'] in fail and not w.get('zamkniecie'):
                    err.append(f'{c["id"]} {rola}: klatka z FAIL wskazana jako wejscie')
                if not os.path.isfile(os.path.join(H, PRZYJETE[(c['id'], rola)][0])):
                    err.append(f'{c["id"]} {rola}: brak pliku przyjetej klatki')
    wiek = re.compile(r'(child|girl|Aga)[^.]{0,60}\b\d+\s*(?:-|\s)?(?:year|yr)|\b\d+\s*(?:-|\s)?years?[- ]old', re.I)
    for c in C:
        if wiek.search(c['body']):
            err.append(f'{c["id"]}: liczbowy wiek w prompcie (ECHO-223)')
    return err, os_, a04, nag, s_karta, s_os


def prompt(c):
    return STYLE + FIRST + c['body'] + ' ' + END


def buduj(os_):
    teksty = {k['id']: k['tekst_scenariusza'] for k in os_['kwestie']}
    klipy = []
    for c, u in zip(C, os_['ujecia']):
        st, ko = klatka(c['id'], 'start'), (klatka(c['id'], 'koniec') if c['koniec'] else None)
        klipy.append({
            'model': MODEL, 'style': 'ANIME', 'resolution': '480p', 'ratio': 'adaptive', 'proporcje': '16:9', 'fps': FPS,
            'return_last_frame': False, 'watermark': False, 'id': c['id'],
            'scene': f"Scena 8 (dawna scena 6), ujecie {c['id']} (KARTY_UJEC_scena6.md A0.4, A0.5 + sek. 4)",
            'duration_s': c['gen'], 'generate_audio': False,
            'montaz_karta': {'in_s': c['mont'][0], 'out_s': c['mont'][1], 'w_montazu_s': round(c['mont'][1] - c['mont'][0], 4)},
            'okna_ust_s': [{'kto': k, 'od': a, 'do': b, 'pauzy': [list(p) for p in pz]} for k, a, b, pz in c['okna']],
            'kwestie': c['kwestie'],
            'tekst_kwestii_ECHO218': [teksty[k] for k in c['kwestie']],
            'tryb_klatek': 'pierwsza + ostatnia' if c['koniec'] else 'pierwsza',
            'START': st, 'KONIEC': ko if ko else {'status': 'nie dotyczy', 'plik': None},
            'first_frame': st['plik'], 'last_frame': ko['plik'] if ko else None,
            'prompt_en': {'ANIME': prompt(c)},
        })
        pw = BR.bramka(klipy[-1], KARTA, PREF)
        klipy[-1]['bramka_powody'] = pw
        klipy[-1]['gotowy_do_generacji'] = not pw
    return klipy


# Regeneracja _rN (zlecenie regen UJ9-07): wynik do wideo/<ID>_rN.*, oryginalu NIE ruszamy; dopisek do promptu
# tylko przy --sufiks (reszta karty bez zmian). Bramka klatek/SHA/blokady karty dziala jak zawsze.
DOPISEK_R = {
    'UJ9-07': ('SINGLE CONTINUOUS SHOT from the first to the last frame, NO CUT, never another room: the camera stays '
               'in the same position in the same control room for all 6 seconds. Marta keeps speaking the WHOLE '
               'speaking window 1.51-3.48 s: her lips move continuously through the whole window (pausing only '
               '2.20-2.60 s), with mouth shapes of fluent speech until 3.48 s, and the lips close only at 3.48 s.'),
    'UJ9-10': ('SINGLE CONTINUOUS SHOT from the first to the last frame, NO CUT, never another room: the camera stays '
               'in the same position in the same control room for the whole clip. Marta\'s lips start moving at the '
               'very beginning of the speaking window 1.50 s (the first words, no late start) and move continuously '
               'through the whole window 1.50-7.65 s (pausing only 4.73-5.00 s and 6.38-6.80 s), with mouth shapes of '
               'fluent speech; the lips close only at 7.65 s.'),
}


# Runda 3 (_r3): dopisek ZASTEPUJE dopisek _r2 (nie sumuje sie z nim).
DOPISEK_R3 = {
    'UJ9-10': ('SINGLE CONTINUOUS SHOT from the first to the last frame, NO CUT, never another room: the camera stays '
               'in the same position in the same control room. Marta starts speaking immediately at 0.4 s: her lips move '
               'continuously through the whole first phrase until about 4.7 s, then rhythmically in the pauses and '
               'sentences until about 7.6 s, with mouth shapes of fluent speech; the lips close only at the end.'),
}


def sufiks_ok(sufiks):
    return sufiks is None or re.fullmatch(r'_r[1-9]', sufiks) is not None


def tekst_klipu(k, sufiks=None):
    t = k['prompt_en']['ANIME']
    if sufiks == '_r3' and k['id'] in DOPISEK_R3:
        t += ' ' + DOPISEK_R3[k['id']]
    elif sufiks and k['id'] in DOPISEK_R:
        t += ' ' + DOPISEK_R[k['id']]
    return t


def generuj(spec, ids, limit, audio218, sufiks=None):
    """PLATNE. Wywolywane wylacznie z flaga --generuj. Klucz: proxy (Bearer proxy-injected)."""
    if not sufiks_ok(sufiks):
        sys.exit(f'--sufiks musi miec postac _r1.._r9, jest {sufiks!r} - odmowa')
    wyb = [k for k in spec['clips'] if k['id'] in ids]
    if len(wyb) != len(ids):
        sys.exit(f'nieznane ID: {sorted(set(ids) - {k["id"] for k in wyb})}')
    odm = [p for k in wyb for p in BR.bramka(k, KARTA, PREF)]   # liczone od nowa (STATUS, EVAL/FC, SHA pliku, karta)
    odm += BK.bramka([(k['id'], k.get('first_frame')) for k in wyb], BK.argument_zmiany(sys.argv), baza=H) if not odm else []   # ECHO-388: kontynuacja; --zmiana-sceny-widoku "uzasadnienie"
    if odm:
        print('ODMOWA bramki (przed jakimkolwiek zadaniem)' + (' [takze z --audio-echo218]' if audio218 else '') + ':')
        for p in odm:
            print(' -', p)
        sys.exit(2)
    if sufiks:   # nigdy nie nadpisujemy: istniejacy wynik _rN = odmowa przed siecia
        for k in wyb:
            for rozsz in ('.mp4', '.task.json'):
                f = os.path.join(H, 'wideo', k['id'].replace('/', '-') + sufiks + rozsz)
                if os.path.exists(f):
                    sys.exit(f'{os.path.basename(f)} juz istnieje - odmowa (bez nadpisywania)')
    import base64, time, urllib.request   # moduly sieciowe dopiero po bramce
    koszt = sum(k['duration_s'] for k in wyb) * USD_S
    if koszt > limit + 1e-9:
        sys.exit(f'koszt {koszt:.2f} USD > limit {limit:.2f} USD - odmowa')
    os.makedirs(os.path.join(H, 'wideo'), exist_ok=True)
    hdr = {'Authorization': 'Bearer proxy-injected', 'Content-Type': 'application/json'}

    def img(p, role):
        b = base64.b64encode(open(os.path.join(H, p), 'rb').read()).decode()
        return {'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + b}, 'role': role}

    for k in wyb:
        tekst = tekst_klipu(k, sufiks)
        if audio218 and k['tekst_kwestii_ECHO218']:
            tekst = tekst.replace(' ' + END, ' Spoken lines in the speaking windows, in Polish: ' +
                                  ' '.join('{%s}' % t for t in k['tekst_kwestii_ECHO218']) + ' ' + END)
        content = [{'type': 'text', 'text': tekst}, img(k['first_frame'], 'first_frame')]
        if k['last_frame']:
            content.append(img(k['last_frame'], 'last_frame'))
        body = {'model': k['model'], 'content': content, 'resolution': k['resolution'], 'ratio': k['ratio'],
                'duration': k['duration_s'], 'generate_audio': bool(audio218 and k['kwestie']),
                'watermark': False}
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
        json.dump(r, open(os.path.join(H, 'wideo', nazwa + '.task.json'), 'w'), ensure_ascii=False, indent=1)
        if r.get('status') != 'succeeded':
            sys.exit(f'{k["id"]}: {r.get("status")}')
        urllib.request.urlretrieve(r['content']['video_url'], os.path.join(H, 'wideo', nazwa + '.mp4'))
        print(k['id'], 'OK', flush=True)


def main():
    a = sys.argv[1:]
    err, os_, a04, nag, s_karta, s_os = kontrole()
    if err:
        print('KONTROLE: BLAD'); [print(' -', e) for e in err]
        sys.exit(1)
    klipy = buduj(os_)
    gen = sum(k['duration_s'] for k in klipy)
    spec = {'version': 1, 'project': 'ZERO',
            'comment': 'Scena 8 (dawna scena 6, UJ9): zbuduj_spec_sc8.py z KARTY_UJEC_scena6.md (A0.4, A0.5, sek. 4) i osi '
                       'E01_SCENA08_os_v3.json; klatki wg STATUS_WERYFIKACJI_2026-12-10.md',
            'ECHO391_blokada': ('Prompty UJ9-02..14 w tym pliku opisuja stan SPRZED ECHO-391 (dyzurna, stojaca Marta, puste '
                                'stanowisko, biurko w L). UJ9-02 wypada. Nie generowac, dopoki nie przepisane wg karty A0.6 '
                                'i planu przebudowy (N1-N7).'),
            'zrodla': {'karta': KARTA, 'os_audio': OS, 'status_klatek': STATUS},
            'kontrola': {'klipy_spec': len(klipy), 'ujecia_karta_sek4': len(nag), 'wiersze_A04': len(a04),
                         'ujecia_os': len(os_['ujecia']), 'suma_montazu_karta_s': round(s_karta, 4),
                         'suma_montazu_os_s': round(s_os, 4), 'dlugosc_osi_s': os_['dlugosc_s'],
                         'generowanie_s': gen, 'koszt_usd': round(gen * USD_S, 3), 'stawka_usd_s': USD_S},
            'clips': klipy}
    json.dump(spec, open(os.path.join(H, OUT), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    przyj = sum(1 for k in klipy if k['gotowy_do_generacji'])
    print(f'{len(klipy)} klipow, generowanie {gen} s, montaz {s_os:.4f} s (os {os_["dlugosc_s"]} s), '
          f'koszt {gen * USD_S:.2f} USD; gotowe do generacji (bramka: odbior + SHA + karta): {przyj}')
    if '--generuj' in a:
        i = a.index('--generuj')
        ids = []
        for x in a[i + 1:]:
            if x.startswith('--'):
                break
            ids.append(x)
        if any(re.fullmatch(r'UJ9-(0[2-9]|1[0-4])([_-].*)?', x) for x in ids):
            sys.exit('ECHO-391: UJ9-02..14 zablokowane (prompty sprzed przebudowy); przepisz wg karty A0.6')
        if '--limit-usd' not in a:
            sys.exit('--generuj wymaga --limit-usd KWOTA (zgoda wlasciciela)')
        suf = a[a.index('--sufiks') + 1] if '--sufiks' in a else None
        generuj(spec, ids, float(a[a.index('--limit-usd') + 1]), '--audio-echo218' in a, suf)
    else:
        print('bez flagi --generuj: zadnych zadan sieciowych')


if __name__ == '__main__':
    main()
