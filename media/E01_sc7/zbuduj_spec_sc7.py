#!/usr/bin/env python3
"""Buduje media/E01_sc7/spec_sc7_flash480.json: SCENA 7 w filmie (dawny blok P2, ujecia UJ8-xx, laboratorium UW i kuchnia).

Zrodla (zlecenie WIDEO-sc7-sc8-PRZYG-01, ECHO-251):
  karty   docs/produkcja/wideo/KARTY_UJEC_P2.md  (A0.1, A0.4 = dlugosci i okna ust, sek. 4 = ruch, sek. 6 = koszt)
  os      media/audio_scen/E01/E01_SCENA07_os_v6.json  (mix v6, 147,792 s)
  klatki  media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md + FC w media/grafika_api/
UWAGA numeracja: sc7 = dawny blok P2 (UJ8). KARTY_UJEC_scena7.md to INNA scena (11 w filmie) - nie uzywac.

Parametry jak sceny 0-6: Seedance 2.5 Flash, 480p, kadr 16:9 (ratio 'adaptive' w trybie klatek = proporcje klatki
1920x1080), 24 kl./s, generate_audio=false (test ECHO-218 tylko przelacznikiem --audio-echo218, wymaga zgody wlasciciela).

Uzycie (z katalogu repozytorium):
  python3 -I media/E01_sc7/zbuduj_spec_sc7.py            # buduje spec + kontrole; ZADNYCH zadan sieciowych
  python3 -I media/E01_sc7/zbuduj_spec_sc7.py --generuj UJ8-22 --limit-usd 0.50
        # PLATNE: tylko z jawna flaga --generuj, tylko klipy z klatkami PRZYJETA, tylko w limicie kwoty
Klucz API nigdy w pliku: naglowek 'Authorization: Bearer proxy-injected' (proxy podstawia klucz)."""
import json, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(H, '..', '..'))
KARTA = 'docs/produkcja/wideo/KARTY_UJEC_P2.md'
OS = 'media/audio_scen/E01/E01_SCENA07_os_v6.json'
STATUS = 'media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md'
OUT = 'spec_sc7_flash480.json'
MODEL = 'dreamina-seedance-2-5-flash-261115'
USD_S = 0.0675   # Seedance 2.5 Flash 480p, KARTY_UJEC_P2.md sek. 6; INSTRUKCJA_unikanie_bledow_generowania_wideo.md w. 65
FPS = 24
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks'
G = '../grafika_wyniki/E01_sc7_sc8/'

# ---------------------------------------------------------------- klatki i bramka (WIDEO-SHA-KLATEK) ----------------
# Odbior klatki wylacznie z STATUS sek. A i EVAL/FC sesji weryfikacyjnej (nie z MANIFEST dostawcy); lista odbiorow, SHA
# i blokady karty (A0.2) w jednym miejscu: media/E01_wspolne/bramka_klatek.py.
# UJ8-10 START: eksport v2 PRZYJĘTA (FC GRAF-API-014 r3, SHA eed8e95e…b474; wpis ODBIORY po BRAMKA-ODBIORY-SYNC)
sys.path.insert(0, os.path.join(H, '..', 'E01_wspolne'))
import bramka_klatek as BR  # noqa: E402
import bramka_kontynuacji as BK  # noqa: E402
PREF = 'UJ8'
PRZYJETE = {k: (os.path.relpath(os.path.join(REPO, w['plik']), H), w['opis'])
            for k, w in BR.ODBIORY.items() if k[0].startswith(PREF + '-')}


def klatka(uid, rola):
    ok, w = BR.odbior(uid, rola)
    if ok:
        return {'status': 'PRZYJĘTA', 'plik': os.path.relpath(os.path.join(REPO, w['plik']), H), 'zrodlo_statusu': w['opis'],
                'sha_odbioru': w['sha'], 'zrodlo_sha': w['zrodlo']}
    return {'status': 'OCZEKUJE', 'plik': None,
            'placeholder': f"E01_SC07_{uid.replace('/', '-')}_{rola}_<wersja po przyjęciu>.png",
            'zrodlo_statusu': 'STATUS_WERYFIKACJI_2026-12-10.md / FC: ' + w}


# ---------------------------------------------------------------- stale fragmenty promptu (z kart sek. 1-2, A0.1) ---
STYLE = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background. Warsaw, '
         'about 29 years ago. Colour temperature in between: warmer than Oslo, cooler than present-day Warsaw. ')
# [SC7-WIDEO-07] opis sali zalezy od stanowiska kamery (K1/K1b: okien w kadrze nie ma; K2: okna widac; K3 i K4 wg klatek 01S/19S i 11S/15S)
LAB_COMMON = ('University laboratory at night, warm desk lamps, no ceiling lights: a green chalkboard with a schematic of '
              'abstract boxes and arrows in white and yellow chalk (abstract boxes and arrows, no letters, no numbers); the '
              'drawing on the board stays exactly as in the first frame, nothing is added to it except a stroke named below. '
              'The only wooden door (handle on its right side, hinges on its left) stays CLOSED. ')
LAB_K1 = (LAB_COMMON + 'Camera in the window corner: the windows are BEHIND the camera and NOT visible; visible are the board at the '
          'right edge of the frame, the closed door at the left, a lab bench with drawers, a lamp and loose sheets along the back '
          'wall, two wooden chairs. ')
LAB_K1B = (LAB_COMMON + 'Camera as in the window corner but closer to the door: the closed door stands at the frame-LEFT edge close '
           'to the camera in a plain wall (hinges on its left); NO windows in the frame (they are behind the camera); the board '
           'at the right edge; at the back a lab bench with a lamp and cabinets; two wooden chairs on the floor. ')
LAB_K2 = (LAB_COMMON + 'Camera in the bench corner: the board at the left edge, two large windows with the night city lights on '
          'the far wall, the closed door at the back right, a lab bench with drawers, a lamp and loose sheets, a small wooden '
          'table with a lamp in front of the windows. ')
LAB_K3 = (LAB_COMMON + 'Straight-on view of the board: a desk lamp on the lab bench at the left, one window at the right, two '
          'empty wooden chairs below the board. ')
LAB_K4 = (LAB_COMMON + 'Camera at the board facing the opposite wall: the closed door in the centre, a window at the left edge '
          'with a small wooden table with a lamp and one sheet in front of it, the lab bench with loose sheets and a lamp at the '
          'right edge. ')
KITCHEN = ('Home kitchen in daylight, warm domestic light, exactly the layout of the kitchen image and of the first frame: an '
           'electric stove with spiral burners, a black kettle and a pot (lid lying on the counter) in the left foreground, a '
           'wooden shelf with chopping boards on the left wall, a cream fridge with a brass handle at the back left, an EMPTY '
           'wooden high chair with a green seat by the back wall, a framed landscape picture and a round red wall tapestry on '
           'the back wall, a doorless opening in a wooden frame to a small hallway (the door at the far end of the hallway stays '
           'CLOSED), a tall wooden dresser with open shelves of linen right of the opening, a window with a white sheer curtain '
           'and a dark brown drape (daylight, rooftops outside) and a sink with a cupboard on the right wall, a rug on the '
           'parquet in the middle of the floor, a round wooden table with three chairs on the right. Small props (pot, plate, '
           'cup, sheets of paper) exactly as in the first frame. ')
FIRST = ('The first frame is given as an image: keep EXACTLY that room, camera position, framing, light, people and props '
         'for the whole clip; continue from it naturally. ')
LAST = 'The last frame is also given as an image: the clip ends exactly on that frame. '
STATIC = 'STATIC CAMERA: the camera does not move, zoom, pan or tilt at all. '
VERA = ('Vera, a woman in her mid-thirties, as in the first frame: shoulder-length light blonde hair loosely pinned up at the '
        'back with a few strands by her face, a navy almost black long-sleeved top with a round neckline and slightly '
        'pushed-up sleeves, dark graphite straight trousers, black FLAT shoes; no apron, no jewellery. ')
MAREK = ('Marek, a man in his early forties, as in the first frame: short dark brown slightly tousled hair, clean-shaven, a '
         'grey-olive collared shirt with a chest pocket and sleeves rolled to the elbows, black trousers, dark grey shoes. ')
AGA = ('Aga, a young child, exactly as in the first frame: childlike proportions (big head, about four heads tall), dark '
       'brown straight chin-length bob with a slight side parting, nothing in her hair (no bows, no clips), big dark brown '
       'eyes, a plain dusty-pink sweater, loose slate-blue trousers, white sneakers, no text on clothes. ')
AXIS_LAB = ('Screen direction: Vera is on the frame-LEFT side and looks frame-right; Marek is on the frame-RIGHT side and '
            'looks frame-left. ')
AXIS_KIT = ('Screen direction: Vera at the stove on the frame-LEFT side; Marek at the table and the opening on the frame-RIGHT '
            'side. ')
SOLID = ('PHYSICAL RULE: chairs, tables, bench, stove, high chair and door are solid; nobody passes through furniture or '
         'another person. Every person has exactly ONE head, two arms, two legs and five fingers on each hand. No bowing. ')
CLOSED = 'MOUTH RULE: nobody speaks in this clip; every mouth stays closed and still for the WHOLE clip. '
EMO = 'No tears, no trembling lips, no melodramatic gestures. '
END = ('No cut inside the clip, no transition. No background music, no on-screen text, no readable letters or numbers '
       'anywhere (chalkboard, papers, printout), no logos.')


def n_people(n):
    w = {1: 'ONE person', 2: 'TWO people', 3: 'THREE people'}[n]
    return (f'EXACTLY {w} in the frame, each appears ONCE, nobody close to the camera, no shoulder or head in the '
            f'foreground. ')


def lip(who):
    return (f'LIP-SYNC RULE: {who} moves the lips ONLY inside the speaking window(s) given above; before and after it and in '
            f'the listed pauses the lips are closed and still; everybody else keeps the lips closed the whole clip. '
            f'Polish dialogue (the voice is added in editing). ')


# ---------------------------------------------------------------- klipy (A0.4 + sek. 4 karty) ------------------------
# gen = "Generować [s]" (A0.4 / sek. 6); mont = "Montaż in–out [s klipu]" (A0.4); okna = A0.4 "Okno ust — jest (sygnał)";
# koniec = TRYB KLATEK (pierwsza + ostatnia klatka) wg naglowka karty; tekst kwestii tylko do przelacznika ECHO-218.
C = []


def clip(uid, gen, mont, body, okna=(), koniec=False, kwestie=()):
    C.append(dict(id=uid, gen=gen, mont=mont, body=body, okna=list(okna), koniec=koniec, kwestie=list(kwestie)))


clip('UJ8-01', 4, (0.0, 4.0), 'Static insert facing the chalkboard straight on (as in the first frame): the board in the middle, '
     'the desk lamp at the left, a window at the right, two empty wooden chairs below the board. ' + STATIC +
     LAB_K3 + 'NO people, no hands, no shadows of people. 0-4.0 s the schematic is completely still: white and yellow chalk '
     'lines side by side (state A of the board), warm lamp light from the left, night behind the window. Nothing moves. ' + CLOSED)
clip('UJ8-02', 4, (0.0, 4.0), 'Wide shot from the corner by the windows at the right end of the chalkboard, camera at eye '
     'height, looking diagonally into the room. ' + STATIC + LAB_K1 + VERA + MAREK + AXIS_LAB + n_people(2) +
     'Vera frame-LEFT and nearer (about 3 m from the camera), Marek frame-RIGHT and farther; both about 0.5 m in front of '
     'the board facing it (three-quarter to the camera); two empty chairs stand behind them. Marek holds WHITE chalk in his '
     'RIGHT hand, Vera holds YELLOW chalk in her lowered RIGHT hand. Second by second: 0-1.5 s Marek draws a short arrow '
     'between two boxes with his right hand; 1.5-3.0 s Vera raises her right hand and adds a small yellow correction mark '
     'next to his arrow while Marek watches; 3.0-4.0 s Marek nods once, both look at the board, hands lowered. Nobody sits '
     'down. ' + CLOSED + SOLID)
clip('UJ8-03', 14, (0.0, 12.125), 'Medium shot of Vera from the waist up, three-quarter view, looking frame-RIGHT at the '
     'board and at Marek (off screen right); the board at the right edge of the frame. ' + STATIC + LAB_K1 + VERA +
     n_people(1) + 'Yellow chalk in her RIGHT hand. Second by second: 0-1.3 s she looks at the schematic, raises her right '
     'hand and points the tip of the chalk at one box (she does not write); the gesture ends before she speaks. Speaking '
     'window 1.50-10.93 s: she speaks calmly and precisely, her gaze moves from the schematic to Marek (off screen right) '
     'and back; around the middle she moves the chalk to a second box without writing; a short breath mid-sentence. '
     '11.0-14.0 s she lowers her hand, looks right at Marek and waits, lips closed. ' + lip('Vera') + SOLID,
     okna=[('VERA', 1.50, 10.93, [])], kwestie=['E01-P2-001'])
clip('UJ8-04', 10, (0.0, 8.792), 'Close-up of Marek from the chest up, three-quarter view, looking frame-LEFT and up at '
     'the board; Vera off screen left; background: the windows at night, out of focus. ' + STATIC + LAB_K2 + MAREK +
     n_people(1) + 'White chalk in his lowered right hand below the frame. Second by second: 0-1.9 s silent, his eyes move '
     'over the schematic, brows slightly drawn together. Speaking window 2.00-8.43 s (pause with closed lips 2.90-3.35 s): '
     'he admits she is right without irony, brows lift on the first words, the corner of his mouth softens, he reads the '
     'identifier calmly. 8.6-10.0 s a quiet breath out, eyes still on the board, lips closed. ' + lip('Marek') + SOLID,
     okna=[('MAREK', 2.00, 8.43, [(2.90, 3.35)])], kwestie=['E01-P2-002'])
clip('UJ8-05/06', 7, (1.0, 7.0), 'Close two-shot from a lower position (camera at chest height) from the window corner: '
     'Vera frame-LEFT and nearer, Marek frame-RIGHT and farther, shoulder to shoulder in front of the board, facing it '
     '(three-quarter to the camera). ' + STATIC + LAB_K1 + VERA + MAREK + AXIS_LAB + n_people(2) +
     'Both hold chalk in their RIGHT hands (Vera yellow, Marek white) and look at the schematic. Second by second: 0-1.3 s '
     'they look at the schematic, Vera takes a short breath. Speaking window of VERA 1.50-3.21 s: she speaks fast and '
     'lively and breaks off mid-word; Marek keeps his lips closed. Speaking window of MAREK 3.30-5.25 s (pause with closed '
     'lips 4.59-4.92 s): he continues at once, eyes on the board, and points the chalk at the schematic without writing; '
     'Vera keeps her lips closed and nods. 5.5-7.0 s both look at the board, not at each other, lips closed. They do not '
     'turn to each other. ' + lip('each speaker') + SOLID,
     okna=[('VERA', 1.50, 3.21, []), ('MAREK', 3.30, 5.25, [(4.59, 4.92)])], kwestie=['E01-P2-003', 'E01-P2-004'])
clip('UJ8-07', 5, (0.0, 5.0), 'Wide shot from the corner by the bench at the left end of the chalkboard (mirror of the '
     'window-corner wide shot): Marek frame-RIGHT and nearer, Vera frame-LEFT and farther; the board at the left edge; '
     'both chairs and the floor visible. ' + STATIC + LAST + LAB_K2 + VERA + MAREK + AXIS_LAB + n_people(2) +
     'Two wooden chairs stand about 1.5 m in front of the board, seats facing the board. Second by second: 0.2-0.8 s both '
     'put their chalk down on the board ledge with the right hand; 0.8-1.8 s Vera steps back to her chair, touches the '
     'backrest with her left hand and sits down; 1.5-3.0 s Marek steps back to his chair and sits next to her, shoulders '
     'almost touching; the chairs stay where they are, nobody moves them; 3.0-5.0 s they sit relaxed facing the board, '
     'neutral faces. Nobody sits beside or through a chair, nobody sits with the back to the board. ' + CLOSED + SOLID,
     koniec=True)
clip('UJ8-08', 5, (0.0, 3.75), 'Medium shot of Marek seated, three-quarter view, from the bench corner, looking frame-LEFT '
     'and up at the schematic (NOT at Vera); Vera farther from the camera at the left edge, out of focus, looking at him - '
     'or out of frame in a tighter framing. ' + STATIC + LAB_K2 + MAREK + VERA + AXIS_LAB +
     'Nobody close to the camera, Vera never in the foreground. Second by second: 0-1.3 s he looks at the schematic. '
     'Speaking window 1.49-3.37 s: he speaks thoughtfully, brows slightly raised on the last word. 3.5-5.0 s he keeps '
     'looking at the board, lips closed. He does not turn to her. ' + lip('Marek') + SOLID,
     okna=[('MAREK', 1.49, 3.37, [])], kwestie=['E01-P2-005'])
clip('UJ8-09', 5, (0.9167, 2.0833), 'Close-up of Vera seated, from the chest up, three-quarter view from the window '
     'corner, looking frame-RIGHT at Marek (off screen). ' + STATIC + LAB_K1 + VERA + n_people(1) +
     'Second by second: 0-1.1 s she moves her eyes from the board to Marek (to the right). Speaking window 1.28-1.83 s: one '
     'short word, calm; the mouth moves only about 0.6 s. 2.1-5.0 s she waits, lips closed, a briefly held breath. ' +
     lip('Vera') + SOLID, okna=[('VERA', 1.28, 1.83, [])], kwestie=['E01-P2-006'])
clip('UJ8-10', 11, (1.0833, 8.0), 'Close-up of Marek from the chest up from the bench corner, tighter and lower than the '
     'previous shot of him, looking frame-LEFT and up at the board, not at Vera; Vera off screen. ' + STATIC + LAB_K2 + MAREK +
     n_people(1) + 'Second by second: 0-1.3 s he looks at the board. Speaking window 1.50-6.74 s: he speaks quietly and '
     'sincerely, a short pause after the first clause, a hint of warmth in the corner of his mouth near the end. '
     '6.8-11.0 s he breathes out, falls silent, keeps looking at the board, lips closed. ' + lip('Marek') + SOLID,
     okna=[('MAREK', 1.50, 6.74, [])], kwestie=['E01-P2-007'])
clip('UJ8-11', 4, (0.0, 4.0), 'Close two-shot of the two seated people, straight on, camera at the board looking at the '
     'opposite wall: Vera frame-LEFT, Marek frame-RIGHT; background: the far wall with the CLOSED door. ' + STATIC + LAB_K4 +
     VERA + MAREK + n_people(2) + 'Second by second: 0-4.0 s Vera looks right at Marek, soft eyes, lips closed; Marek looks '
     'at the board (just above the lens), neutral face; nothing moves. The door in the background does not open. ' +
     CLOSED + SOLID)
clip('UJ8-12', 6, (0.0, 4.3333), 'Close-up of Vera from the window corner, closer than the previous close-up of her, '
     'looking frame-RIGHT at Marek (off screen). ' + STATIC + LAB_K1 + VERA + n_people(1) +
     'Second by second: 0-1.3 s she breathes in and looks at him. Speaking window 1.51-4.02 s: she speaks quietly and '
     'seriously, a micro-pause in the middle. 4.1-6.0 s she holds his gaze, lips closed. ' + lip('Vera') + EMO + SOLID,
     okna=[('VERA', 1.51, 4.02, [])], kwestie=['E01-P2-008'])
clip('UJ8-13', 6, (1.0833, 6.0), 'Close-up of Marek from the bench corner, looking at the board; Vera off screen left. ' +
     STATIC + LAB_K2 + MAREK + n_people(1) + 'Second by second: 0-1.3 s he looks at the board. Speaking window 1.50-2.39 s: '
     'he speaks quietly and warmly. 2.4-3.8 s silence, lips closed. 3.8-5.2 s he slowly turns his face frame-LEFT, towards '
     'Vera (the turn comes AFTER the line). 5.2-6.0 s he looks at her, lips closed. ' + lip('Marek') + SOLID,
     okna=[('MAREK', 1.50, 2.39, [])], kwestie=['E01-P2-009'])
clip('UJ8-14', 4, (0.0, 4.0), 'Close two-shot, tighter than the earlier straight-on two-shot, camera at the board: faces '
     'close, Vera frame-LEFT looking right, Marek frame-RIGHT looking left. ' + STATIC + LAB_K4 + VERA + MAREK + n_people(2) +
     '0-4.0 s they look into each other\'s eyes, barely visible breathing, no smile, no touch, no movement towards each '
     'other, no kiss. ' + CLOSED + EMO + SOLID)
clip('UJ8-15', 5, (0.0, 5.0), 'Medium shot, wider than the previous two-shot, camera at the board looking at the opposite '
     'wall: both chairs visible, a small wooden table with a lamp and one sheet in the left foreground, the end of the lab bench '
     'with loose sheets at the right edge of the frame. ' + STATIC +
     LAST + LAB_K4 + VERA + MAREK + n_people(2) + 'Second by second: 0-0.6 s Marek looks away from Vera, down; 0.6-1.8 s he '
     'stands up (hands on his knees), his chair stays in place; 1.8-3.5 s two calm steps frame-RIGHT over the free floor, '
     'past his chair, to the bench; 3.5-5.0 s he stands sideways to the camera at the bench and starts gathering the '
     'sheets with both hands (paper rustle about 3.46-4.22 s), then his hands rest still on the sheets. Vera stays seated '
     'and looks down. The door in the background stays closed. ' + CLOSED + SOLID, koniec=True)
clip('UJ8-16', 7, (0.0, 7.0), 'Medium shot of Marek at the bench from the bench corner: he faces the bench (face '
     'three-quarter from front-right, eyes down on the sheets); Vera farther away at the left edge, seated, out of focus, '
     'looking at him. ' + STATIC + LAB_K2 + MAREK + VERA + n_people(2) + 'Second by second: 0-1.1 s he squares the sheets into '
     'a stack with both hands. Speaking window 1.30-4.53 s (pause with closed lips 2.30-2.63 s): he speaks matter-of-factly '
     'without looking at Vera, his hands only lightly straighten the stack, no walking. 4.7-7.0 s he taps the stack on the '
     'bench and takes it in both hands. Vera keeps her lips closed. ' + lip('Marek') + SOLID,
     okna=[('MAREK', 1.30, 4.53, [(2.30, 2.63)])], kwestie=['E01-P2-010'])
clip('UJ8-17', 7, (1.0833, 7.0), 'Medium shot of Vera (not a close-up) seated on her chair in the left foreground, from the '
     'window corner close to the door; in the background right Marek at the bench (small, out of focus, his back to us); the '
     'CLOSED door stands at the frame-LEFT edge close to the camera. ' + STATIC + LAST + LAB_K1B + VERA + MAREK + n_people(2) + 'Second by second: 0-1.3 s she looks right '
     'at Marek. Speaking window 1.51-3.75 s: she speaks calmly, the last word quieter; 3.3-3.5 s she briefly looks down '
     'while still speaking; 3.5-4.9 s she stands up (the chair stays in place), finishing the line (lips move until 3.75 s), '
     'and steps sideways away from the chair; 4.9-7.0 s she walks calmly (does not run) into the depth with her back to the '
     'camera, straight towards the door over the free floor between the chairs and the small table by the window; she does '
     'NOT reach the door. The door does not open in this clip. ' + lip('Vera') + SOLID,
     okna=[('VERA', 1.51, 3.75, [])], koniec=True, kwestie=['E01-P2-011'])
clip('UJ8-18', 5, (0.0, 5.0), 'Medium shot from the window corner close to the door (as in the first frame): the closed door at the '
     'frame-LEFT edge close to the camera in a plain wall, hinges on its left; the board at the right edge; at the back the lab '
     'bench with a lamp and cabinets, and Marek at the bench on the frame-RIGHT side with his back to us, sheets in his LEFT '
     'hand; Vera in front of the door with her back to the camera; two empty chairs on the floor. ' + STATIC + LAB_K1B + VERA +
     MAREK + AXIS_LAB + n_people(2) + 'Start: Vera with her back to the camera about 1.5 m in front of the closed door. DOOR '
     '(one leaf, one handle, one frame; the opening keeps a constant width; the camera does not move): hinges on the frame-LEFT '
     'edge of the leaf, handle on its right edge; the leaf swings INTO the room, a rigid leaf rotating around the vertical line '
     'of its hinge edge, NOT a sliding door; a narrow gap opens first on the handle side and grows while the visible width of '
     'the leaf shrinks in perspective. Second by second: 0-0.6 s Vera reaches the door; Marek turns his head over his left '
     'shoulder and watches her; 0.6-0.8 s Vera puts her RIGHT hand on the handle, gripping the lever from above; 0.8-1.3 s she '
     'presses the handle and pulls the door towards herself; 1.3-2.1 s she passes through the opening into the dark corridor; '
     '2.1-2.7 s from the corridor she pulls the door shut with her LEFT hand on the OUTER lever (her hand never touches the '
     'room-side lever) - fully closed at 2.7 s; 2.7-5.0 s Marek still looks at the closed door, then slowly returns his eyes '
     'to the sheets, stack in his LEFT hand. FORBIDDEN: the door does not slide sideways, fold or split into two leaves; no '
     'second door, leaf, handle or frame anywhere; the opening does not widen or double; frame and wall do not move; the leaf '
     'does not pass through the wall, the frame or a person, is not transparent, does not vanish or appear; the door does not '
     'stay open; nobody passes through a closed door; Marek does not move from his place. ' + CLOSED + SOLID)
clip('UJ8-19', 4, (0.0, 4.0), 'Static insert facing the chalkboard straight on (as in the first frame), the same framing as the '
     'first insert of the board, state B of the board (with the white arrow and the small yellow correction mark); the desk lamp '
     'at the left, a window at the right, two empty wooden chairs below the board. ' + STATIC + LAB_K3 +
     'NO people, no hands, no shadows. 0-4.0 s completely still. ' + CLOSED)
clip('UJ8-20', 4, (0.0, 4.0), 'Wide shot of the kitchen like the kitchen image. ' + STATIC + KITCHEN + VERA + MAREK +
     AXIS_KIT + n_people(2) + 'Vera frame-LEFT at the stove, Marek frame-RIGHT on the back chair at the table (in front of '
     'the dresser), facing the camera. The high chair is EMPTY. No child in the frame. Second by second: 0-4.0 s Vera stands '
     'sideways at the stove and stirs the pot with a wooden spoon in her RIGHT hand; Marek reads a few loose sheets held in '
     'his LEFT hand, his right hand on the table; at about 2.4 s he turns a page. Nobody speaks. ' + CLOSED + SOLID)
clip('UJ8-21', 6, (0.0, 4.9167), 'Medium shot of Marek at the table from the window and sink side, three-quarter view, '
     'eyes down on the sheets (he does not look up); background: the dresser and the opening. Vera off screen left. ' +
     STATIC + KITCHEN + MAREK + n_people(1) + 'Second by second: 0-1.1 s he reads. Speaking window 1.27-4.56 s (quiet '
     'fade 2.25-2.53 s, closing the lips there is optional): he speaks casually, a short pause after the first word, eyes on '
     'the page. 4.6-6.0 s he waits for the answer and keeps reading, lips closed. ' + lip('Marek') + SOLID,
     okna=[('MAREK', 1.27, 4.56, [(2.25, 2.53)])], kwestie=['E01-P2-012'])
clip('UJ8-22', 6, (1.0, 4.7083), 'Medium shot of Vera at the stove from the table side, three-quarter view, eyes down on '
     'the pot; she does not turn around. Marek off screen. ' + STATIC + KITCHEN + VERA + n_people(1) +
     'Second by second: 0-1.3 s she stirs. Speaking window 1.50-4.28 s: she answers at once, from memory, a hint of warmth '
     'in the corner of her mouth, still stirring (only the hand circles with the spoon). 4.4-6.0 s she stirs, lips closed. '
     + lip('Vera') + SOLID, okna=[('VERA', 1.50, 4.28, [])], kwestie=['E01-P2-013'])
clip('UJ8-23', 7, (1.0, 7.0), 'Medium-wide shot of the kitchen (tighter than the wide shot): the table, the back chair and '
     'the opening; Vera on the left at the stove in the background, stirring. No over-the-shoulder framing. ' + STATIC +
     LAST + KITCHEN + MAREK + VERA + n_people(2) + 'Second by second: 0-1.3 s Marek reads, seated. Speaking window '
     '1.51-3.59 s with a short pause 2.72-2.98 s: he says both phrases SEATED, lips closed in the pause. 3.6-4.3 s with his '
     'LEFT hand he puts the sheets down on the table; 3.9-5.3 s he stands up pushing his chair back (towards the dresser); '
     '5.3-6.3 s he walks calmly (does not run) behind the left chair to the opening; 6.3-6.8 s he passes through the '
     'opening and turns left into the hallway, disappears; 6.8-7.0 s the opening is empty. Vera keeps stirring in the '
     'background. The hallway door does not open. ' + lip('Marek') + SOLID,
     okna=[('MAREK', 1.51, 3.59, [(2.72, 2.98)])], koniec=True, kwestie=['E01-P2-014'])
clip('UJ8-24', 4, (0.0, 4.0), 'Wide shot of the kitchen like the kitchen image; Vera frame-LEFT at the stove. ' + STATIC +
     LAST + KITCHEN + VERA + AGA + n_people(2) + 'Second by second: 0-0.5 s from the hallway (from behind the left edge of '
     'the opening) the child runs in; 0.5-2.6 s she runs lightly over the free floor across the middle of the kitchen (over '
     'the rug) diagonally to the left towards the stove, past the high chair without touching it; 1.5-2.5 s Vera turns her '
     'head to the right with a gentle smile, the spoon above the pot; 2.6-4.0 s the child stops on Vera\'s right side, half '
     'a step from the stove, and looks up. Marek is not in the frame. The child never touches the stove, table, chairs or '
     'high chair; the hallway door stays closed. ' + CLOSED + SOLID, koniec=True)
# Jezyk kwestii kuchni P2-015/016/017: polski, bez napisow i bez norweskiego (ECHO-318; scenariusz zmieniony).
clip('UJ8-25', 7, (0.0, 5.1667), 'Close two-shot from the table side, framing as in the first frame: Vera from the chest up '
     'frame-LEFT at the stove, wooden spoon in her RIGHT hand; the child frame-RIGHT, lower, looking up at her mother. ' + STATIC + KITCHEN + VERA + AGA +
     n_people(2) + 'Second by second: 0-1.3 s the child stands, catches her breath, looks up. Speaking window of AGA '
     '1.51-5.15 s: she speaks eagerly, eyes wide, brows up (no grabbing of clothes); Vera looks down at her with a half '
     'smile, lips closed. 5.2-7.0 s the child waits, shifting from foot to foot. The child does not touch the stove or the '
     'pot. ' + lip('the child') + SOLID, okna=[('AGA', 1.51, 5.15, [])], kwestie=['E01-P2-015'])
clip('UJ8-26', 5, (0.9167, 5.0), 'Close-up of Vera from the table side, looking frame-RIGHT and down (at the child off '
     'screen below the right edge); the wooden spoon is raised in her RIGHT hand beside her face. ' + STATIC + KITCHEN + VERA + n_people(1) +
     'Second by second: 0-1.1 s she looks at the child. Speaking window 1.31-3.54 s (pause with closed lips 1.97-2.21 s): '
     'she answers at once, without hesitation, brows slightly up on the first word. 3.7-5.0 s her eyes move right and up, '
     'following the child who turns towards the opening. ' + lip('Vera') + SOLID,
     okna=[('VERA', 1.31, 3.54, [(1.97, 2.21)])], kwestie=['E01-P2-016'])
clip('UJ8-27', 5, (0.0, 5.0), 'Medium-wide shot of the middle of the kitchen and the opening; Vera on the left in the '
     'background at the stove. ' + STATIC + LAST + KITCHEN + MAREK + AGA + VERA + n_people(3) +
     'Second by second: 0-1.0 s Marek enters through the opening (from the left side of the hallway) with a thick printout '
     'in his RIGHT hand; 0.3-1.3 s the child runs from Vera to him over the rug and stops in front of him. Speaking window '
     'of AGA 1.51-4.17 s (pauses with closed lips 1.67-1.88 s and 2.77-3.11 s): she calls and asks, her face in profile '
     'turned to her father. 2.0-2.8 s Marek puts the printout down with his RIGHT hand on the edge of the table next to '
     'the opening; 2.8-5.0 s he smiles more widely and bends towards her; Vera in the background with the spoon, watching. '
     'Marek and Vera keep their lips closed. The hallway door stays closed. ' + lip('the child') + SOLID,
     okna=[('AGA', 1.51, 4.17, [(1.67, 1.88), (2.77, 3.11)])], koniec=True, kwestie=['E01-P2-017'])
clip('UJ8-28', 7, (0.0, 7.0), 'Close two-shot of Marek and the child from the window side; background: the opening and the '
     'fridge; Vera off screen. ' + STATIC + KITCHEN + MAREK + AGA + n_people(2) + 'Second by second: 0.3-1.8 s Marek takes '
     'the child under the arms with both hands and lifts her, seats her on his LEFT forearm, his right hand on her back; '
     'she puts her arms around his neck; 1.8-2.2 s calm. Speaking window of MAREK 2.31-4.15 s (pause with closed lips '
     '3.17-3.43 s): he speaks warmly, looking at her. 4.2-7.0 s the child laughs, squints, head slightly back; Marek keeps '
     'his lips closed and smiles. The child is always supported, never floats, never passes through his arms. The child\'s '
     'lips stay closed until 4.2 s. ' + lip('Marek') + SOLID,
     okna=[('MAREK', 2.31, 4.15, [(3.17, 3.43)])], kwestie=['E01-P2-018'])
clip('UJ8-29', 4, (0.0, 4.0), 'Wide shot of the kitchen (the key frame of the scene): Vera frame-LEFT at the stove with the '
     'spoon in her RIGHT hand; Marek with the child in his arms in the background, between the table and the high chair, '
     'in front of the opening. ' + STATIC + KITCHEN + VERA + MAREK + AGA + n_people(3) +
     '0-4.0 s the child laughs in his arms (fading), Marek smiles and rocks her lightly; Vera stands still and watches them '
     'with a calm half smile. Nobody walks, nobody speaks. ' + SOLID)
clip('UJ8-30', 4, (0.0, 4.0), 'Medium shot of Vera from the table side (wider than her close-up), the spoon lowered in her '
     'RIGHT hand by her hip; she looks frame-RIGHT (at Marek and the child off screen). ' + STATIC + KITCHEN + VERA +
     n_people(1) + 'Second by second: 0-1.0 s she watches, soft eyes; 1.0-3.0 s the half smile slowly fades into calm; '
     '3.0-4.0 s her gaze stays, calm breathing, lips closed. ' + CLOSED + EMO + SOLID)

# ---------------------------------------------------------------- kontrole niezaleznie od wlasnego JSON ---------------
def num(s):
    return float(s.replace(',', '.').replace('−', '-'))


def karta_a04():
    """Wiersze tabeli A0.4 karty: id -> (montaz in, out, w montazu, generowac). Czytane z pliku karty."""
    t = open(os.path.join(REPO, KARTA), encoding='utf-8').read()
    sek = re.split(r'\n#{2,3} ', t.split('### A0.4', 1)[1], maxsplit=1)[0]
    rows = {}
    for ln in sek.splitlines():
        m = re.match(r'\| (UJ8-[0-9/]+) \|', ln)
        if not m:
            continue
        k = [x.strip() for x in ln.strip().strip('|').split('|')]
        a, b = k[7].split('–')
        rows[m.group(1)] = (num(a), num(b), num(k[9]), int(k[10]))
    return rows


def karta_naglowki():
    """Ujecia z naglowkow sek. 4 karty ('### UJ8-xx — ... — N s')."""
    t = open(os.path.join(REPO, KARTA), encoding='utf-8').read()
    sek4 = t.split('## 4. Karty ujęć', 1)[1].split('\n## 5.', 1)[0]
    out = {}
    for m in re.finditer(r'^### (UJ8-[0-9/]+) — .*? — (\d+) s', sek4, re.M):
        out[m.group(1)] = int(m.group(2))
    return out


def status_fail():
    """ID z wierszem FAIL w STATUS sek. D (wpisy historyczne; o wejsciu decyduje biezacy odbior, patrz kontrole)."""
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
                # Decyduje biezacy odbior (bramka: wiersz SC7_ZAMKNIECIE A/PWN/PASS + plik + pelny SHA-256), nie sam
                # stary wiersz "FAIL" w STATUS sek. D (dotyczy zastapionej wersji). FAIL blokuje, gdy klatka nie ma
                # waznego odbioru, albo gdy jej odbior pochodzi ze STATUS (bez SC7_ZAMKNIECIE), czyli ten sam wiersz.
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
            'scene': f"Scena 7 (dawny blok P2), ujecie {c['id']} (KARTY_UJEC_P2.md A0.4 + sek. 4)",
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


# Regeneracja _rN (zlecenie regen UJ8-04/UJ8-25): wynik do wideo/<ID>_rN.*, oryginalu NIE ruszamy; dopisek do promptu
# tylko przy --sufiks (reszta karty bez zmian). Bramka klatek/SHA/blokady karty dziala jak zawsze.
DOPISEK_R = {
    'UJ8-04': ('SINGLE CONTINUOUS SHOT from the first to the last frame, NO CUT, never another room: the camera stays in the '
               'same bench corner and the same laboratory (night windows behind him, the same board) for all 10 seconds. '
               'Marek keeps speaking the WHOLE speaking window 2.00-8.43 s: his lips move continuously through the whole '
               'window (pausing only 2.90-3.35 s), with mouth shapes of fluent speech until 8.43 s.'),
    'UJ8-25': ('SINGLE CONTINUOUS SHOT from the first to the last frame, NO CUT, never another kitchen: the camera stays at '
               'the same table side and the same kitchen (same rug, same chairs, Vera in the same dark graphite trousers) '
               'for all 7 seconds. Aga keeps speaking the WHOLE speaking window 1.51-5.15 s: her lips move continuously '
               'from 1.51 s to 5.15 s, with mouth shapes of fluent speech.'),
    'UJ8-02': ('The chalk leaves a THIN, CONTINUOUS, HAND-DRAWN line; only a little fine chalk dust falls straight down '
               'from the underside of the line; NO spray, NO cloud, NO mist, NO smoke trail, NO puff. The board stays '
               'unchanged from the first frame: NO new board, no other board, and no further walls revealed.'),
    'UJ8-03': ('Vera holds the chalk STILL at her side or against the board and does NOT write: she adds no mark, no '
               'stroke and no letter. The board stays EXACTLY as in the first frame (the yellow check mark is already '
               'there) and NO yellow X appears anywhere on it.'),
    'UJ8-18': ('REPLACEMENT VARIANT, overriding the door actions above: the door leaf is NEVER shown moving. Keep the '
               'framing tight on Marek at the bench looking towards the exit; Vera leaves the frame towards the frame-LEFT '
               'edge and is out of sight by 1.3 s. The door is either out of frame or fully CLOSED the whole time, handle '
               'on its RIGHT edge, hinges on its LEFT edge. If any part of the leaf is seen moving, it is one rigid leaf '
               'rotating around the LEFT hinge edge into the room, its handle edge swinging towards the frame-LEFT. '
               'Marek stays at his place and keeps looking towards the exit.'),
    'UJ8-29': ('Vera looks at the child held in Marek\'s arms with a warm, soft smile that she KEEPS until the end '
               'of the clip (relief and tenderness); the smile does not fade into seriousness.'),
    'UJ8-30': ('Vera looks at the child held in Marek\'s arms with a warm, soft smile that she KEEPS until the end '
               'of the clip (relief and tenderness); the smile does not fade into seriousness, it stays on her face '
               'in the last second as well.'),
}


# Runda 3 (_r3): dopisek ZASTEPUJE dopisek _r2 (nie sumuje sie z nim).
DOPISEK_R3 = {
    'UJ8-03': ('Vera holds the chalk perfectly STILL in her hand, lowered along her body or held against her chest, and '
               'she does NOT raise her hand to the board. NO new stroke, no mark, no check mark, no X, no yellow shape '
               'and no rectangle appears on the board: the board looks in every frame exactly like the START frame.'),
    'UJ8-30': ('Vera looks at the child held by her father with a warm, soft smile that appears in the first second and '
               'stays on her face until the very last frame: it does not fade and she does not turn serious; her eyes are '
               'moist with relief and tenderness, not grief. Keep her clothing and framing from the START frame.'),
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
            'comment': 'Scena 7 (dawny blok P2, UJ8): zbuduj_spec_sc7.py z KARTY_UJEC_P2.md (A0.4, sek. 4) i osi '
                       'E01_SCENA07_os_v6.json; klatki wg STATUS_WERYFIKACJI_2026-12-10.md',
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
        if '--limit-usd' not in a:
            sys.exit('--generuj wymaga --limit-usd KWOTA (zgoda wlasciciela)')
        suf = a[a.index('--sufiks') + 1] if '--sufiks' in a else None
        generuj(spec, ids, float(a[a.index('--limit-usd') + 1]), '--audio-echo218' in a, suf)
    else:
        print('bez flagi --generuj: zadnych zadan sieciowych')


if __name__ == '__main__':
    main()
