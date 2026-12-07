#!/usr/bin/env python3
"""Buduje media/blokP1/spec_P1_flash480.json z docs/produkcja/wideo/KARTY_UJEC_P1.md (UJ3-01..UJ3-20; UJ3-02_v2 = ponowne z plecakiem i mapa od 0 s)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
STYLE = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background. '
         'Flashback: University of Warsaw, about 15 years ago, daytime; colour slightly warmer than Oslo and cooler than '
         'present-day Warsaw, gently faded like a memory. ')
CORR = ('University faculty corridor exactly as in the corridor reference: a long corridor with WINDOWS along the whole LEFT '
        'wall and radiators under them, wooden office doors along the RIGHT wall, free floor without any furniture. ')
VERA = ('Vera (24) exactly as in her reference: long straight light blonde hair worn loose, olive-grey knitted sweater, dark '
        'trousers, flat dark shoes; a LARGE dark backpack on BOTH shoulders. ')
EXTRAS = ('Far in the background two or three students walk in both directions along the RIGHT half of the corridor, small and '
          'out of focus; NONE of them has light blonde hair, so there is only ONE Vera. ')
PHYS = ('PHYSICAL RULE: walls, doors and radiators are solid; nobody passes through a wall, a door or another person; feet '
        'always on the floor. Every person has exactly ONE head, two arms and two legs. ')
END = ('No cut inside the clip, no transition. No background music, no on-screen text, no readable letters or numbers on '
       'doors, signs or the map, no logos.')
STUD = ('The student (about 20) exactly as in her reference: brown hair in a ponytail with a fringe, light grey sweater with a '
        'white collar, blue jeans; a folder and notebooks under her RIGHT arm. ')
STATIC = 'STATIC CAMERA: the camera does not move, zoom, pan or tilt at all. '
LIP = ('LIP-SYNC RULE: the mouth moves ONLY inside the speaking window; before and after it the mouth is closed and still; '
       'the line fills exactly its window. Dialogue in Polish. ')
P, M = '../referencje/postacie/', '../referencje/miejsca/'
R, K = 'referencje/', 'klatki/'
DAB = ('Dabrowski (30) exactly as in his reference: short messy dark brown hair, a few days of stubble, an oversized '
       'brown sweatshirt, dark trousers. ')
VERA_NB = VERA.replace('a LARGE dark backpack on BOTH shoulders. ', '')
ROOM = ('The office: window on the far wall, the desk in front of it, the green swivel chair behind the desk with ONLY '
        'the window behind it, the small wooden guest chair at the front of the desk on the door side, blackboard and '
        'bookshelves on the side walls; the door stays where it is. ')

def drzwi_blok(zawias, klamka, kierunek, kto_reka, czas, koniec):
    """ECHO-137 / INSTRUKCJA §19: pelny opis otwierania drzwi + lista zakazow."""
    return (f'DOOR RULES (very important): there is exactly ONE single swing door in ONE door frame, with ONE leaf and ONE '
            f'lever handle. The hinges are on the {zawias} edge of the door, the handle on the {klamka} edge. The door opens '
            f'{kierunek}. The doorway keeps EXACTLY the same width, height and position for the whole clip and the camera '
            f'does not move. HOW IT OPENS: {kto_reka}; the rigid leaf ROTATES on its hinges around the vertical line of its '
            f'{zawias} edge like a real swing door: first a narrow gap appears on the {klamka} side, the gap grows, and the '
            f'visible width of the leaf gets NARROWER as it turns (perspective), until {koniec}. Timing: {czas}. '
            'FORBIDDEN: the door does NOT slide sideways (it is not a sliding door), does not fold, does not split into two '
            'leaves; there is NO second door, NO second leaf, NO second handle and NO second door frame anywhere in the frame '
            'or in the room behind; the doorway does NOT get wider and does NOT become a double door; the door frame and the '
            'wall do not move; the leaf never passes through the wall, the frame or a person, is never transparent, never '
            'disappears and never appears from nowhere; the hinges never change side; the handle never changes side or jumps; '
            'the framing never widens. ')
clips = [
 {'id': 'UJ3-01', 'duration_s': 4, 'images': [P + 'VERA_P1_24_tyl.jpg', M + 'M03_UW_KORYTARZ_WYDZIALU_glowny.jpg'],
  'body': 'Wide shot of the corridor, camera low at eye height, looking along the corridor; the camera slowly travels '
  'forward behind Vera (gentle follow, no shake). ' + CORR + VERA + EXTRAS +
  'Second by second: 0-1.0 s the middle of the corridor is empty, then Vera enters the frame from the LOWER LEFT edge with '
  'her back to the camera and walks calmly (she does not run) along the middle of the corridor. 1.0-3.0 s she keeps walking, '
  'holding an unfolded paper city map with BOTH hands in front of her; she raises her eyes and looks around once to the left '
  '(windows) and once to the right (doors). 3.0-4.0 s she slows down, seen from the waist up from behind and in three-quarter '
  'view, standing in the LEFT half of the frame, the map in both hands, the backpack on both shoulders. Nobody speaks. ' + PHYS},
 {'id': 'UJ3-02_v2', 'duration_s': 9, 'speaks': True,
  'images': [R + 'VERA_P1_24_plecak.jpg', P + 'VERA_P1_24_3_4_prawo.jpg', P + 'STUDENTKA_P1_20_3_4_lewo.jpg', M + 'M03_UW_KORYTARZ_WYDZIALU_widok_E.jpg'],
  'body': 'Medium two-shot from the side: the camera stands by the window wall and looks at the wall with the wooden doors '
  '(like the corridor reference). ' + STATIC + CORR + VERA + STUD +
  'From the very FIRST frame Vera stands in the LEFT half of the frame in profile facing RIGHT, the LARGE dark backpack on '
  'both shoulders, and holds the UNFOLDED paper map with both hands in front of her chest; the map and the backpack are '
  'visible from 0.0 s to the end. '
  'Second by second: 0-1.2 s the student walks along the corridor from the RIGHT edge towards the middle, in three-quarter '
  'view facing left. At 1.2 s Vera lifts her RIGHT hand slightly (excuse me) and the student slows down. At 1.5 s the '
  'student stops about one metre from Vera, facing her, on the RIGHT. Speaking window 2.00 to 6.09: Vera, shy and polite, '
  'with a foreign accent, says in Polish {Przepraszam... gabinet profesora Dąbrowskiego? Numer...}; she looks once at the '
  'student and once at the map and points with a finger at the map on the last word. The student listens, mouth closed. '
  '6.1-9.0 s both stand still facing each other; the student tilts her head, thinking, mouth closed; Vera mouth closed. '
  'The student never speaks. Nobody else in the foreground. Vera never leaves the frame. ' + LIP + PHYS +
  'EXACTLY TWO people: Vera and the student, each appears ONCE.'},
 {'id': 'UJ3-02_v3', 'duration_s': 9, 'speaks': True, 'first_frame': K + 'UJ3-02_start_v2.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that corridor, camera, framing, light and Vera (backpack on '
  'both shoulders, unfolded paper map in both hands) for the whole clip. ' + STATIC + CORR + VERA + STUD +
  'Second by second: 0-1.2 s the student walks along the corridor from the RIGHT edge towards the middle, in three-quarter '
  'view facing left. At 1.2 s Vera lifts her eyes and her RIGHT hand slightly (excuse me) and the student slows down. At '
  '1.5 s the student stops about one metre from Vera, facing her, on the RIGHT. 1.5-2.0 s Vera TURNS THE MAP AROUND so '
  'that its printed side faces the student and holds it out towards her with both hands at chest height. Speaking window '
  '2.00 to 6.09: Vera, shy and polite, with a foreign accent, says in Polish {Przepraszam... gabinet profesora '
  'Dąbrowskiego? Numer...}; she looks at the student; at the word "Numer" she points with her RIGHT index finger at a '
  'spot on the map that faces the student. The student listens, mouth closed. 6.1-9.0 s the student LEANS slightly '
  'towards the map and looks down at the spot under Vera\'s finger for about two seconds, reading it, then raises her '
  'eyes to Vera with a small nod of understanding; mouths closed. The student never speaks. Nobody else in the '
  'foreground. Vera never leaves the frame. ' + LIP + PHYS + 'EXACTLY TWO people: Vera and the student, each appears ONCE.'},
 {'id': 'UJ3-03', 'duration_s': 6, 'speaks': True,
  'images': [P + 'STUDENTKA_P1_20_3_4_lewo.jpg', P + 'STUDENTKA_P1_20_glowny.jpg', M + 'M03_UW_KORYTARZ_WYDZIALU_widok_W.jpg'],
  'body': 'Medium close shot of the STUDENT ALONE, front three-quarter view, she looks to the LEFT of the frame (at Vera, who '
  'is off-screen on the left). Behind her the corridor wall with the windows, slightly out of focus. ' + STATIC + STUD +
  'Second by second: 0-1.3 s she stands and thinks, mouth closed. Speaking window 1.50 to 4.13: friendly and helpful she '
  'says in Polish {Drugie piętro, w lewo, ostatnie drzwi.}; at about 1.6 s she raises her LEFT hand and points up and to '
  'the left of the frame, at the words "w lewo" she waves her hand to the left, at the words "ostatnie drzwi" her hand points forward. '
  '4.2-5.0 s she lowers her hand. 5.0-6.0 s a small smile, she stands still, mouth closed. ' + LIP + PHYS +
  'EXACTLY ONE person in the frame: the student. No shoulder, head or arm of anybody else in the foreground.'},
 {'id': 'UJ3-04', 'duration_s': 7, 'speaks': True,
  'images': [R + 'VERA_P1_24_plecak.jpg', P + 'VERA_P1_24_3_4_prawo.jpg', M + 'M03_UW_KORYTARZ_WYDZIALU_widok_E.jpg'],
  'body': 'Close shot of VERA ALONE from the chest up, three-quarter view, she looks to the RIGHT of the frame; behind her '
  'the corridor wall with wooden doors, out of focus. ' + STATIC + VERA +
  'From the first frame she holds the UNFOLDED paper map with both hands at chest height (the edge of the map at the '
  'bottom of the frame); the backpack straps are visible on her shoulders. Second by second: 0-1.3 s she looks to the '
  'right and nods once. Speaking window 1.50 to 2.50: neutral and polite, she says in Polish {Dziękuję bardzo.} '
  '2.5-4.3 s a short polite smile, mouth closed. 4.3-5.0 s her eyes follow somebody walking away to the right (nobody '
  'else is visible). 5.0-6.5 s looking down at the map she folds it in half with both hands. 6.5-7.0 s she holds the '
  'folded map in her LEFT hand. ' + LIP + PHYS + 'EXACTLY ONE person in the frame: Vera.'},
 {'id': 'UJ3-05', 'duration_s': 5,
  'images': [R + 'VERA_P1_24_plecak.jpg', P + 'VERA_P1_24_profil_prawo.jpg', M + 'M03_UW_KORYTARZ_WYDZIALU_widok_E.jpg'],
  'body': 'Wide shot of the corridor wall with the wooden office doors, seen straight on as in the corridor reference; the '
  'LAST door on the RIGHT is the office. All doors stay CLOSED for the whole clip. ' + STATIC + VERA +
  'Second by second: 0-0.5 s Vera enters the frame from the LEFT edge and walks calmly along the door wall on the free '
  'floor about one metre from the wall, the folded map in her LEFT hand. 0.5-2.8 s she passes the first doors and stops '
  'in front of the LAST door on the right. 2.8-3.3 s she turns to face the door (her back partly to the camera) and '
  'takes a breath. 3.5-4.3 s she knocks three times with the knuckles of her RIGHT hand on the door at face height '
  '(at about 3.6, 3.9 and 4.2 s). 4.3-5.0 s she lowers her hand and waits; the door stays closed. Nobody speaks. ' + PHYS +
  'EXACTLY ONE person: Vera. Nobody else in the corridor.'},
 {'id': 'UJ3-06-07', 'duration_s': 10, 'speaks': True,
  'images': [P + 'DABROWSKI_P1_30_glowny.jpg', M + 'M03_UW_KORYTARZ_WYDZIALU_widok_E.jpg', R + 'M04_gabinet_K1_od_drzwi.jpg'],
  'body': 'Point of view of Vera standing in the corridor: a medium close shot straight on at a closed wooden office door '
  '(the door and, once it opens, the man from the waist up). ' + STATIC + DAB +
  'The door handle is on the LEFT side of the door, the hinges on the right; the door opens INTO the office, away from '
  'the camera. Second by second: 0-1.0 s the door is closed, nothing happens. 1.0-1.3 s the handle goes down. 1.3-2.2 s '
  'the door swings open INTO the office, the leaf moves away from the camera to the right; Dabrowski stands in the '
  'doorway facing the camera: his RIGHT hand on the inner door handle, a white coffee mug in his LEFT hand at chest '
  'height. Behind him the office (window, bookshelves) out of focus. 2.2-3.3 s he looks straight into the camera, '
  'eyebrows up, as if he forgot somebody was coming - one still second. 3.3-4.0 s his face becomes polite and neutral. '
  'Speaking window 4.00 to 4.80: he says once in Polish {Vera Strand?} 4.8-10.0 s he waits for the answer, mouth closed, '
  'eyebrows slightly raised. He does not drink, does not step into the corridor. ' + LIP + PHYS +
  'EXACTLY ONE person visible: Dabrowski. Vera is NOT in the frame (no shoulder in the foreground).'},
 {'id': 'UJ3-08', 'duration_s': 12, 'speaks': True,
  'images': [R + 'VERA_P1_24_plecak.jpg', P + 'DABROWSKI_P1_30_3_4_lewo.jpg', M + 'M03_UW_KORYTARZ_WYDZIALU_widok_E.jpg'],
  'body': 'Medium two-shot from the side: the camera stands in the corridor, perpendicular to the door wall. ' + STATIC +
  VERA + DAB + 'Vera stands in the corridor in the LEFT half of the frame, facing RIGHT, upright, the folded map in her '
  'lowered LEFT hand. Dabrowski stands in the open office doorway in the RIGHT half of the frame, facing LEFT, the white '
  'coffee mug in his LEFT hand, his RIGHT hand on the edge of the open door. Second by second: 0-1.3 s they look at each '
  'other. Speaking window 1.50 to 10.21: Vera, stiff and formal, arms along her body, says in Polish {Tak. Przyjechałam na... stypendium doktoranckie. '
  'Departament wirusologii. Pan profesor... pan jest opiekunem naukowym?} '
  'with one small gesture of her RIGHT hand at the words "Departament wirusologii"; natural short pauses inside. Dabrowski listens, '
  'mouth closed. 10.3-12.0 s Vera finishes and waits; he looks at her. Vera does not enter the office; he does not close '
  'the door. ' + LIP + PHYS + 'EXACTLY TWO people, each appears ONCE, nobody close to the camera.'},
 {'id': 'UJ3-09', 'duration_s': 7, 'speaks': True,
  'images': [P + 'DABROWSKI_P1_30_3_4_lewo.jpg', R + 'M04_gabinet_K1_od_drzwi.jpg'],
  'body': 'Close shot of DABROWSKI ALONE from the chest up, three-quarter view, he looks to the LEFT of the frame (at Vera, '
  'off-screen); behind him the inside of the office, out of focus. ' + STATIC + DAB +
  'He stands in the doorway. Second by second: 0-2.0 s he looks at her in silence, assessing; at 0.5-1.5 s he passes the '
  'white coffee mug from his LEFT hand to his RIGHT hand. Speaking window 2.00 to 5.55: dry, slightly amused, he says in '
  'Polish {Doktorem. Jeszcze nie profesorem. Wejdź.}; at the word "Wejdź" a small nod towards the inside of the office. 5.6-6.4 s '
  'with his LEFT hand he pushes the door wider open into the office. 6.4-7.0 s he takes one step back and to the right, '
  'making way, and stays in the frame, the mug in his RIGHT hand. ' + LIP + PHYS + 'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-10', 'duration_s': 6, 'first_frame': K + 'UJ3-10_start.jpg', 'last_frame': K + 'UJ3-10_koniec.jpg',
  'body': 'The first frame and the last frame are given as images: keep EXACTLY that office, camera, framing, furniture and '
  'light; the clip must end exactly on the last frame. ' + STATIC + ROOM + VERA + DAB +
  'Second by second: 0-1.2 s Vera takes one step over the threshold into the office; at the same time Dabrowski walks '
  'slowly on the free floor towards the window end of the desk. 1.2-2.4 s Vera turns to the door and with her RIGHT hand '
  'on the handle closes it behind her - the door is fully closed at 2.4 s; the folded map stays in her LEFT hand. '
  'Dabrowski walks AROUND the end of the desk (never through it) and stands behind the desk next to the green chair. '
  '2.4-3.5 s Vera takes two calm steps towards the desk on the free floor and stops by the wooden guest chair. 3.0-3.5 s '
  'Dabrowski puts the mug down on the corner of the desk. 3.5-6.0 s Vera slowly looks around: bookshelves, the '
  'blackboard, the desk; a small smile of recognition. Nobody speaks. ' + PHYS +
  'Nobody walks through the desk, a chair or a pile of books. EXACTLY TWO people, each appears ONCE.'},
 {'id': 'UJ3-11', 'duration_s': 8, 'speaks': True,
  'images': [P + 'DABROWSKI_P1_30_3_4_lewo.jpg', R + 'M04_gabinet_K1_od_drzwi.jpg'],
  'body': 'Medium shot of DABROWSKI ALONE standing behind his desk, front three-quarter view, he looks to the LEFT of the '
  'frame (at Vera, off-screen); behind him ONLY the window (camera K1 from the door side, as in the office reference). '
  + STATIC + DAB + 'A white mug stands on the right corner of the desk, messy papers and folders on the desk top. '
  'Second by second: 0.3-2.3 s with both hands he slides the papers and folders from the LEFT half of the desk top to '
  'the right side, making room; he does not touch the mug. Speaking window 2.50 to 5.25: calm, he says in Polish '
  '{Czytałem propozycję. Ciekawe podejście.} standing upright, his right hand resting on the pile of folders. '
  '5.3-8.0 s he looks at her, mouth closed. ' + LIP + PHYS + 'EXACTLY ONE person: Dabrowski. Nobody in the foreground.'},
 {'id': 'UJ3-12', 'duration_s': 5, 'speaks': True,
  'images': [R + 'VERA_P1_24_plecak.jpg', P + 'VERA_P1_24_3_4_prawo.jpg', R + 'M04_gabinet_z_boku.jpg'],
  'body': 'Close shot of VERA ALONE from the chest up, three-quarter view, she looks to the RIGHT of the frame (at '
  'Dabrowski, off-screen); behind her the office wall with the blackboard and the door, out of focus. ' + STATIC + VERA +
  'Second by second: 0-1.3 s she looks, serious. Speaking window 1.50 to 2.76: short and serious she says in Polish '
  '{Dziękuję.} (one short word, her mouth moves only about 1.3 s). 2.8-5.0 s she keeps looking, mouth closed, a barely '
  'visible nod. ' + LIP + PHYS + 'EXACTLY ONE person: Vera.'},
 {'id': 'UJ3-13', 'duration_s': 12, 'speaks': True,
  'images': [P + 'DABROWSKI_P1_30_3_4_lewo.jpg', P + 'DABROWSKI_P1_30_profil_lewo.jpg', R + 'M04_gabinet_K1_od_drzwi.jpg'],
  'body': 'Medium shot of DABROWSKI ALONE behind his desk from a LOWER camera position than before (camera at desk height, '
  'slightly from the left), he is in three-quarter profile looking to the LEFT; behind him the window. ' + STATIC + DAB +
  'Second by second: 0-1.3 s he leans forward and puts both palms flat on the desk top. Speaking window 1.50 to 11.06: '
  'direct and matter-of-fact he says in Polish {Mówię „ciekawe”, bo jest niekonwencjonalne, nie dlatego, że '
  'jest łatwe do obrony. W Polsce recenzenci są konserwatywni. Będziesz musiała uzasadniać każdy krok.} with one calm gesture of his '
  'RIGHT hand at the word "konserwatywni". 11.1-12.0 s silent, looking left. He does not sit down and does not take the mug. '
  + LIP + PHYS + 'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-14', 'duration_s': 6, 'speaks': True,
  'images': [R + 'VERA_P1_24_plecak.jpg', P + 'VERA_P1_24_3_4_prawo.jpg', R + 'M04_gabinet_z_boku.jpg'],
  'body': 'Close-up of VERA ALONE, head and shoulders (closer than a chest shot), three-quarter view, she looks to the RIGHT '
  'of the frame; behind her the office wall, out of focus. ' + STATIC + VERA +
  'Second by second: 0-1.3 s she listens, calm. Speaking window 1.50 to 2.91: calmly, without defending herself, she '
  'says in Polish {Rozumiem.} 3.0-6.0 s she looks with quiet confidence, mouth closed. ' + LIP + PHYS +
  'EXACTLY ONE person: Vera.'},
 {'id': 'UJ3-15', 'duration_s': 7, 'speaks': True,
  'images': [P + 'DABROWSKI_P1_30_3_4_lewo.jpg', R + 'M04_gabinet_K1_od_drzwi.jpg'],
  'body': 'Close shot of DABROWSKI ALONE from the chest up, three-quarter view, he looks to the LEFT of the frame; behind '
  'him the window, out of focus. ' + STATIC + DAB +
  'Second by second: 0-2.0 s he looks at her attentively. Speaking window 2.00 to 4.80: he says in Polish {Po polsku '
  'mówisz dobrze jak na pierwsze tygodnie.} 4.9-7.0 s he looks at her with a faint shadow of a smile, mouth closed. ' + LIP + PHYS +
  'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-16', 'duration_s': 9, 'speaks': True, 'first_frame': K + 'UJ3-10_koniec.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that office, camera, framing, furniture, light and both '
  'people in their places for the whole clip. ' + STATIC + ROOM + VERA + DAB +
  'Vera stands on the LEFT in front of the desk (door side), facing RIGHT, the folded map in her LEFT hand; Dabrowski '
  'stands on the RIGHT behind the desk (window side), facing LEFT. Nobody walks. Second by second: 0-1.3 s they look at '
  'each other. Speaking window 1.50 to 7.40: Vera, modest and quiet, slightly shy in front of the professor, eyes '
  'lowered now and then, says in Polish {Uczyłam się rok przed przyjazdem. Słowniki, kursy. Wiedziałam, że tu jadę.} softly, not '
  'firmly. Dabrowski listens, mouth closed, he puts his hands on the desk top. 7.5-9.0 s silence, both stand. Vera\'s '
  'feet stay in front of the desk and his feet behind the desk for the whole clip. ' + LIP + PHYS +
  'EXACTLY TWO people, each appears ONCE.'},
 {'id': 'UJ3-17', 'duration_s': 4,
  'images': [P + 'DABROWSKI_P1_30_glowny.jpg', P + 'DABROWSKI_P1_30_3_4_lewo.jpg', R + 'M04_gabinet_K1_od_drzwi.jpg'],
  'body': 'Close-up of DABROWSKI ALONE, almost frontal, looking slightly to the LEFT; behind him the window, out of focus. '
  + STATIC + DAB + 'Second by second: 0-1.5 s he looks. 1.5-2.5 s he nods once, slowly. 2.5-4.0 s interest in his face, '
  'not judgement. His mouth stays closed for the whole clip; nobody speaks. ' + PHYS + 'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-17_v2', 'duration_s': 4, 'first_frame': K + 'UJ3-17_start.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that close-up, the camera, the framing, the light and the '
  'background - behind him ONLY the window, out of focus, no bookshelves - for the whole clip. ' + STATIC + DAB +
  'Second by second: 0-1.5 s he looks slightly to the LEFT. 1.5-2.5 s he nods once, slowly. 2.5-4.0 s interest in his '
  'face, not judgement. His mouth stays closed for the whole clip; nobody speaks. ' + PHYS + 'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-06-07_v2', 'duration_s': 10, 'speaks': True, 'first_frame': K + 'UJ3-06-07_start_v2.jpg', 'last_frame': K + 'UJ3-06-07_koniec_v4.jpg',
  'body': 'The first frame and the last frame are given as images: keep EXACTLY that corridor wall, door frame, camera, '
  'framing and light; the clip must end exactly on the last frame. ' + STATIC + DAB +
  drzwi_blok('LEFT', 'RIGHT', 'INTO the office, AWAY from the camera', 'from inside the office Dabrowski pulls the inner lever down with his RIGHT hand and pulls the door towards himself into the room, his LEFT hand holds a white coffee mug at chest height', 'handle down 1.0-1.3 s, rotation 1.3-2.4 s, stopped at 2.4 s', 'at 2.4 s the leaf stands open at about 85 degrees, seen almost edge-on as a NARROW strip just inside the room behind the LEFT side of the door frame, exactly as in the last frame') +
  'Second by second: 0-1.0 s the door is closed, nothing happens. 1.0-2.4 s the door opens as described. At 2.4 s Dabrowski stands in the middle of the doorway facing the camera, seen from the waist up, the mug in his LEFT hand, his RIGHT hand lowered. '
  '2.4-3.3 s he looks straight into the camera, eyebrows up, as if he forgot somebody was coming - one still second. '
  '3.3-4.0 s his face becomes polite and neutral. Speaking window 4.00 to 4.80: he says once in Polish {Vera Strand?} '
  '4.8-10.0 s he waits, mouth closed, eyebrows slightly raised, exactly as in the last frame. He does not drink, does not '
  'step into the corridor. ' + LIP + PHYS + 'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-09_v2', 'duration_s': 7, 'speaks': True, 'first_frame': K + 'UJ3-09_start_v2.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that close shot, the camera, the framing, the light and the '
  'office background for the whole clip. ' + STATIC + DAB + 'NO door leaf enters the frame at any time; nothing appears '
  'at the edges of the frame. He holds the white coffee mug in his LEFT hand the whole clip. Second by second: 0-2.0 s he '
  'looks at her in silence, assessing. Speaking window 2.00 to 5.55: dry, slightly amused, he says in Polish {Doktorem. '
  'Jeszcze nie profesorem. Wejdź.}; at the word "Wejdź" a small nod towards the inside of the office. 5.6-7.0 s he '
  'takes one small step back and to the right, making way, and stays in the frame, mouth closed. ' + LIP + PHYS +
  'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-08_v2', 'duration_s': 12, 'speaks': True, 'first_frame': K + 'UJ3-08_start_v3.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that corridor, door wall, the ONE narrow door frame, the '
  'office seen through it, the camera, the framing and the light for the whole clip. ' + STATIC + VERA + DAB +
  'DOOR (very important): the office door is ALREADY OPEN INTO THE OFFICE at 90 degrees and does NOT move in this clip: its '
  'single leaf is hinged on the LEFT jamb and stands INSIDE the room behind the left jamb, seen edge-on as a narrow strip; the right side of the doorway is free, exactly as in the first frame. There is '
  'NO door leaf in the corridor, NO second door, NO second leaf, NO second door frame, NO cork board or notice board; the '
  'doorway never gets wider, never doubles, never moves; nobody touches the door. '
  'Dabrowski stands on the threshold turned to the LEFT, the white coffee mug in his LEFT hand, his RIGHT arm down. Vera '
  'stands in the corridor in the LEFT half of the frame facing RIGHT, the folded map in her lowered LEFT hand. Second by '
  'second: 0-1.3 s they look at each other. Speaking window 1.50 to 10.21: Vera, stiff and formal, arms along her body, '
  'says in Polish {Tak. Przyjechałam na... stypendium doktoranckie. Departament wirusologii. Pan profesor... pan jest '
  'opiekunem naukowym?} with one small gesture of her RIGHT hand at the words "Departament wirusologii"; natural short '
  'pauses inside. Dabrowski listens, mouth closed. 10.3-12.0 s Vera finishes and waits; he looks at her. Vera does not '
  'enter the office; he does not drink. ' + LIP + PHYS + 'EXACTLY TWO people, each appears ONCE, nobody close to the camera.'},
 {'id': 'UJ3-16_v2', 'duration_s': 9, 'speaks': True, 'first_frame': K + 'UJ3-16_start_v2.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that office, camera, framing, furniture, light and both '
  'people in their places for the whole clip. ' + STATIC + ROOM + VERA + DAB +
  'Vera STANDS on the LEFT in front of the desk next to the EMPTY wooden guest chair (pushed in, it stays there the whole '
  'clip), facing RIGHT, the backpack on her shoulders, the folded map in her LEFT hand. Dabrowski SITS on the green chair '
  'behind the desk on the RIGHT, facing LEFT, looking slightly UP at her; he does not stand up. Nobody walks. Second by '
  'second: 0-1.3 s they look at each other. Speaking window 1.50 to 7.40: Vera, modest and quiet, slightly shy in front of '
  'the professor, eyes lowered now and then, says in Polish {Uczyłam się rok przed przyjazdem. Słowniki, kursy. '
  'Wiedziałam, że tu jadę.} softly, not firmly. Dabrowski listens, mouth closed, forearms on the desk. 7.5-9.0 s silence. '
  + LIP + PHYS + 'EXACTLY TWO people, each appears ONCE.'},
 {'id': 'UJ3-13_v2', 'duration_s': 12, 'speaks': True, 'first_frame': K + 'UJ3-13_start.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that office, camera, framing, window and light for the whole '
  'clip. ' + STATIC + DAB + 'VERA STANDS for the whole conversation in front of the desk (she sits down only later, in UJ3-19); Dabrowski SITS behind the desk, so he looks at her SLIGHTLY UPWARDS, never down at the desk. ' +
  'Dabrowski SITS on the green chair behind the desk the whole clip, forearms on the desk top; he does NOT stand up. '
  'Second by second: 0-1.3 s he looks to the LEFT and slightly up at Vera. Speaking window 1.50 to 11.06: direct and '
  'matter-of-fact he says in Polish {Mówię „ciekawe”, bo jest niekonwencjonalne, nie dlatego, że jest łatwe do obrony. W '
  'Polsce recenzenci są konserwatywni. Będziesz musiała uzasadniać każdy krok.} with one calm gesture of his RIGHT hand at '
  'the word "konserwatywni". 11.1-12.0 s silent, looking left and slightly up. He does not take the mug. ' + LIP + PHYS +
  'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-15_v2', 'duration_s': 7, 'speaks': True, 'first_frame': K + 'UJ3-15_start_v2.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that close shot, camera, framing, window background and '
  'light, no bookshelves, for the whole clip. ' + STATIC + DAB + 'VERA STANDS for the whole conversation in front of the desk (she sits down only later, in UJ3-19); Dabrowski SITS behind the desk, so he looks at her SLIGHTLY UPWARDS, never down at the desk. ' +
  'Second by second: 0-2.0 s he looks at her attentively, to the LEFT and slightly upwards. Speaking window 2.00 to 4.80: he '
  'says in Polish {Po polsku mówisz dobrze jak na pierwsze tygodnie.} 4.9-7.0 s he looks at her with a faint shadow of a '
  'smile, mouth closed. ' + LIP + PHYS + 'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-17_v3', 'duration_s': 4, 'first_frame': K + 'UJ3-15_start_v2.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that close-up, the camera, the framing, the light and the '
  'background - behind him ONLY the window, out of focus, no bookshelves - for the whole clip. ' + STATIC + DAB + 'VERA STANDS for the whole conversation in front of the desk (she sits down only later, in UJ3-19); Dabrowski SITS behind the desk, so he looks at her SLIGHTLY UPWARDS, never down at the desk. ' +
  'Second by second: 0-1.5 s he looks to the LEFT and slightly upwards. 1.5-2.5 s he nods once, slowly. 2.5-4.0 s interest in his '
  'face, not judgement. His mouth stays closed for the whole clip; nobody speaks. ' + PHYS + 'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-18_v2', 'duration_s': 6, 'speaks': True, 'first_frame': K + 'UJ3-18_start_v4.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that office, camera, framing, furniture and light for the '
  'whole clip. ' + STATIC + DAB + 'NO door and NO door frame anywhere in the frame for the whole clip. ' +
  'THE WOODEN GUEST CHAIR (very important): it stands EMPTY at the near side of the desk for the whole clip, complete and '
  'in the same place; it never disappears, never moves by itself. VERA STANDS next to it, seen from behind, still, '
  'listening, the backpack on her shoulders and the map in her LEFT hand; she does NOT sit in this clip and does not '
  'walk out of the frame. Dabrowski stands behind the desk in front of the window, looking at her at eye height. Second by '
  'second: 0-1.3 s he stands. Speaking window 1.50 to 3.47: calm and decided, like a professor to his PhD student, he says '
  'in Polish {W takim razie — zaczynamy.} with a small open-hand gesture towards the guest chair, inviting her to sit. '
  '3.6-4.4 s with his RIGHT hand he pulls the green chair out from the desk. 4.4-5.4 s he sits down on it. 5.4-6.0 s he '
  'pulls himself closer to the desk. Vera does not speak. The green chair never passes through the desk. ' + LIP + PHYS +
  'EXACTLY TWO people, each appears ONCE.'},
 {'id': 'UJ3-18', 'duration_s': 6, 'speaks': True,
  'images': [P + 'DABROWSKI_P1_30_3_4_lewo.jpg', R + 'M04_gabinet_K1_od_drzwi.jpg'],
  'body': 'Medium wide shot of DABROWSKI ALONE behind his desk (camera K1 from the door side, wider than before so the '
  'green swivel chair is visible); behind him ONLY the window. ' + STATIC + DAB +
  'He stands behind the desk; the green swivel chair is pushed in behind the desk at his side, in front of the window. '
  'Second by second: 0-1.3 s he stands. Speaking window 1.50 to 3.47: calm and decided, like a professor to his PhD '
  'student, he says in Polish {W takim razie — zaczynamy.} 3.6-4.4 s with his RIGHT hand he pulls the green chair out '
  'from the desk. 4.4-5.4 s he sits down on it. 5.4-6.0 s he pulls himself closer to the desk. He does not sit before '
  'speaking; the chair never passes through the desk. ' + LIP + PHYS + 'EXACTLY ONE person: Dabrowski.'},
 {'id': 'UJ3-19', 'duration_s': 6, 'first_frame': K + 'UJ3-19_start.jpg', 'last_frame': K + 'UJ3-19_koniec.jpg',
  'body': 'The first frame and the last frame are given as images: keep EXACTLY that office, camera, framing, furniture and '
  'light; the clip must end exactly on the last frame. ' + STATIC + ROOM + VERA_NB + DAB +
  'Dabrowski sits behind the desk on the green chair the whole clip, looks at Vera, mouth closed. Second by second: '
  '0-1.5 s Vera slides the backpack off her shoulders and puts it on the floor on the LEFT side of the guest chair, and '
  'puts the folded map on top of the backpack. 1.5-2.5 s with her RIGHT hand she pulls the wooden guest chair out from '
  'the desk. 2.5-3.5 s she sits down on it. 3.5-5.0 s she leans to the left and takes a notebook out of the top pocket '
  'of the backpack. 5.0-6.0 s she puts the notebook on the desk in front of her. Nobody speaks. She never sits with the '
  'backpack on; the chair never passes through the desk. ' + PHYS + 'EXACTLY TWO people, each appears ONCE.'},
 {'id': 'UJ3-20', 'duration_s': 5, 'first_frame': K + 'UJ3-19_koniec.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that office, camera, framing, furniture, light and both '
  'people sitting in their places for the whole clip. ' + STATIC + ROOM + VERA_NB + DAB +
  'Vera sits on the guest chair on the LEFT, Dabrowski on the green chair on the RIGHT, the desk between them; the '
  'backpack stays on the floor. Second by second: 0-2.0 s Dabrowski takes a few sheets of paper from the pile on his '
  'side and spreads them in the middle of the desk. 1.0-5.0 s Vera opens her notebook and starts writing with a pen. '
  'Quiet work, nobody speaks, all mouths closed. The door stays closed, the mug stays on the desk. ' + PHYS +
  'EXACTLY TWO people, each appears ONCE.'},
 # ECHO-140: UJ3-16 - mapa zlozona w LEWEJ (dalszej) rece opuszczonej w dol, Vera nie czyta z kartki
 {'id': 'UJ3-16_v3', 'duration_s': 9, 'speaks': True, 'first_frame': K + 'UJ3-16_start_v4.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that office, camera, framing, furniture, light and both '
  'people in their places for the whole clip. ' + STATIC + ROOM + VERA + DAB +
  'Vera STANDS on the LEFT in front of the desk next to the EMPTY wooden armchair with armrests (pushed in, it stays there '
  'the whole clip), facing RIGHT, the backpack on her shoulders. The FOLDED map is in her LEFT hand - the arm on the FAR '
  'side of her body - hanging relaxed DOWN at her thigh for the WHOLE clip; she never lifts it, never unfolds it, never '
  'looks at it, never moves it to the other hand. Her RIGHT hand (nearest to the camera) is EMPTY and hangs relaxed down. '
  'She looks at Dabrowski, NOT at any paper. Dabrowski SITS on the green chair behind the desk on the RIGHT, facing LEFT, '
  'looking slightly UP at her; he does not stand up. Nobody walks. Second by second: 0-1.3 s they look at each other. '
  'Speaking window 1.50 to 7.40: Vera, modest and quiet, slightly shy in front of the professor, looking at him and '
  'lowering her eyes to the floor only briefly now and then, says in Polish {Uczyłam się rok przed przyjazdem. Słowniki, '
  'kursy. Wiedziałam, że tu jadę.} softly, not firmly. Dabrowski listens, mouth closed, forearms on the desk. '
  '7.5-9.0 s silence. ' + LIP + PHYS + 'EXACTLY TWO people, each appears ONCE.'},
 # ECHO-139: krzeslo goscia = drewniany fotelik z DWOMA podlokietnikami (jak w UJ3-18), Vera siada MIEDZY nimi
 {'id': 'UJ3-19_v2', 'duration_s': 6, 'first_frame': K + 'UJ3-19_start_v2.jpg', 'last_frame': K + 'UJ3-19_koniec_v2.jpg',
  'body': 'The first frame and the last frame are given as images: keep EXACTLY that office, camera, framing, furniture and '
  'light; the clip must end exactly on the last frame. ' + STATIC + ROOM + VERA_NB + DAB +
  'The guest chair is a small wooden ARMCHAIR with a slatted back and TWO solid wooden ARMRESTS, one on each side; the '
  'armrests are part of the chair for the WHOLE clip - they never disappear, never change shape, never bend, and nothing '
  'passes through them. Dabrowski sits behind the desk on the green chair the whole clip, looks at Vera, mouth closed. '
  'Second by second: 0-1.5 s Vera slides the backpack off her shoulders and puts it on the floor on the LEFT side of the '
  'armchair, and puts the folded map on top of the backpack. 1.5-2.5 s with her RIGHT hand she takes the armchair by its '
  'back and SLIDES it along the floor - a slow, continuous, visible movement - turning it to face the desk and moving it '
  'AWAY from the desk to make room in front of the seat. 2.5-3.5 s she steps in front of the seat and sits down on the seat '
  'BETWEEN the two armrests - her hips go down between the armrests, the left armrest stays at her left side and the '
  'right armrest at her right side. 3.5-4.3 s sitting, she holds both armrests and SCOOTS the armchair CLOSER to the desk '
  'in small visible steps - a continuous slide along the floor, the chair legs stay on the floor. 4.3-5.3 s she leans OVER '
  'the left armrest and takes a notebook out of the top pocket of the backpack. 5.3-6.0 s she puts the notebook on the '
  'desk in front of her. The armchair moves ONLY when her hands push or pull it, and ONLY by continuous sliding: it never '
  'jumps, never teleports, never changes place between two frames. Nobody speaks. She never sits with the backpack on; '
  'her body, the backpack and the map never pass through the armrests; the chair never passes through the desk. ' + PHYS + 'EXACTLY TWO people, each appears ONCE.'},
 {'id': 'UJ3-20_v2', 'duration_s': 5, 'first_frame': K + 'UJ3-19_koniec_v2.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that office, camera, framing, furniture, light and both '
  'people sitting in their places for the whole clip. ' + STATIC + ROOM + VERA_NB + DAB +
  'Vera sits on the wooden ARMCHAIR on the LEFT, between its TWO armrests; both armrests stay visible and whole for the '
  'whole clip, never disappear and nothing passes through them. Dabrowski sits on the green chair on the RIGHT, the desk '
  'between them; the backpack with the map on top stays on the floor. Second by second: 0-2.0 s Dabrowski takes a few '
  'sheets of paper from the pile on his side and spreads them in the middle of the desk. 1.0-5.0 s Vera opens her '
  'notebook and starts writing with a pen. Quiet work, nobody speaks, all mouths closed. The door stays closed, the mug '
  'stays on the desk. ' + PHYS + 'EXACTLY TWO people, each appears ONCE.'},
]
# ECHO-142: drzwi na korytarzu z matowa szybka, klamka (DZWIGNIA) po prawej, bez tablicy korkowej; klamka nigdy nie zmienia ksztaltu
DRZWI_KORYTARZ = ('All office doors in the corridor are the SAME plain dark brown wooden doors with ONE small frosted glass '
  'window in the upper part, hinges on the LEFT edge and a dark metal LEVER handle (a horizontal bar) on the RIGHT edge; '
  'NO cork board, NO papers, NO stickers, NO signs on any door. ')
KLAMKA = ('The door handle is a dark metal LEVER handle (a straight horizontal bar) on BOTH sides of the door for the WHOLE '
  'clip; it NEVER turns into a round knob, never changes shape, size or colour, and stays on the same edge of the leaf. ')
def _klon(src, nowe_id, **zm):
    c = dict(next(x for x in clips if x['id'] == src)); c['id'] = nowe_id; c.pop('images', None) if 'first_frame' in zm else None
    dop = zm.pop('dopisek', ''); c.update(zm); c['body'] = c['body'] + ' ' + dop; clips.append(c)
_klon('UJ3-01', 'UJ3-01_v2', first_frame=K + 'UJ3-01_start_v3.jpg',
      dopisek='The first frame is given as an image: keep EXACTLY that corridor, its doors, windows and light. ' + DRZWI_KORYTARZ)
_klon('UJ3-04', 'UJ3-04_v2', first_frame=K + 'UJ3-04_start_v4.jpg',
      dopisek='The first frame is given as an image: keep EXACTLY that framing, Vera and the doors behind her. ' + DRZWI_KORYTARZ)
_klon('UJ3-05', 'UJ3-05_v2', first_frame=K + 'UJ3-05_start_v2.jpg', last_frame=K + 'UJ3-05_koniec_v2.jpg',
      dopisek='The first and the last frame are given as images: keep EXACTLY that corridor, the FOUR identical doors and the '
      'light; the clip ends exactly on the last frame. ' + DRZWI_KORYTARZ + 'Vera knocks on the FIRST door from the RIGHT '
      '(the fourth, last door) - she walks past the other three doors. In her LEFT hand the FOLDED map hangs down. ' + KLAMKA)
_klon('UJ3-06-07_v2', 'UJ3-06-07_v3', first_frame=K + 'UJ3-06-07_start_v3.jpg', last_frame=K + 'UJ3-06-07_koniec_v5.jpg',
      dopisek='The door leaf has ONE small frosted glass window in its upper part, which moves together with the leaf. ' + KLAMKA)

out = []
for c in clips:
    out.append({'model': 'dreamina-seedance-2-5-flash-261115', 'style': 'ANIME', 'resolution': '480p', 'ratio': '16:9',
                'return_last_frame': False, 'watermark': False, 'id': c['id'],
                'scene': f"Blok P1, ujecie {c['id']} (KARTY_UJEC_P1.md)", 'duration_s': c['duration_s'],
                'generate_audio': bool(c.get('speaks')), 'prompt_en': {'ANIME': STYLE + c['body'] + ' ' + END},
                **({'references': {'images': c['images']}} if 'images' in c else {}),
                **({k: c[k] for k in ('first_frame', 'last_frame') if k in c}),
                **({'ratio': 'adaptive'} if 'first_frame' in c else {})})

json.dump({'version': 1, 'project': 'ZERO', 'comment': 'Blok P1 (Vera, UW, przeszlosc): zbuduj_spec_P1.py z KARTY_UJEC_P1.md',
           'clips': out}, open(os.path.join(H, 'spec_P1_flash480.json'), 'w'), ensure_ascii=False, indent=1)
print(len(out), 'klipow,', sum(c['duration_s'] for c in out), 's')
