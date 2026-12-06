#!/usr/bin/env python3
"""Buduje media/scena4/spec_scena4_flash480.json z KARTY_UJEC_scena4.md (UJ5-07, UJ5-08 w trybie klatek; korytarz UJ5-01..06b w trybie referencji)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
STYLE = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background. '
         'Warsaw hospital, infectious diseases ward, present day, morning: cold white fluorescent light plus bright '
         'morning daylight from the window. ')
AGA = ('Aga (34): dark brown straight chin-length bob, long white doctor\'s coat to the knees with side pockets, muted pink '
       'top, navy trousers, black flat shoes, stethoscope around the neck, ID badge on the chest pocket without readable text. ')
JOANNA = ('Joanna (nurse, 40+): dark brown hair in a low bun with a few loose strands, light blue nurse tunic with a round '
          'collar and buttons, short sleeves, light blue trousers, white clogs; hands clasped in front of her. ')
PAC = ('The patient (about 45): grey tousled hair, grey stubble, flushed cheeks, tired half-closed eyes, cream-white '
       'hospital gown tied at the neck, a SYMMETRICAL rash of small raised dull-red spots along BOTH sides of his neck '
       'exactly as in his reference; he lies on his back in the bed, never sits up, never speaks, mouth closed. ')
ROOM = ('Hospital room: door on the LEFT wall, bed with light blue sheets in the middle with its head at the far wall, '
        'blue chair at the head of the bed on the left, window on the RIGHT wall. No monitor visible. ')
STATIC = 'STATIC CAMERA: the camera does not move, zoom, pan or tilt at all. '
PHYS = ('PHYSICAL RULE: the bed, chair, door and walls are solid; people walk only on the free floor; nobody passes '
        'through, overlaps or clips into the bed, the chair, the door or another person; feet always on the floor. ')
THREE = 'EXACTLY THREE people: Aga, Joanna and the patient in the bed, each appears ONCE, nobody close to the camera. '
CORR = ('Hospital ward corridor in Warsaw, present day, morning: long corridor, doors along one wall, windows along the '
        'other, cold white fluorescent light plus bright morning daylight from the windows; nobody in the corridor except '
        'the people named below. SCREEN DIRECTION: in side views Aga always walks from LEFT to RIGHT and Pawel with the '
        'students from RIGHT to LEFT. ')
PAWEL = ('Pawel (38): tousled dark brown hair, a few days of stubble, green V-neck surgical scrub top with short sleeves, '
         'green scrub trousers, black shoes, nothing in his hands. ')
STUD = ('Three medical students exactly as in their reference: two young women with LONG hair tied in ponytails and one '
        'young man with short fair hair, all in short hip-length white coats over light grey clothes, carrying notebooks; '
        'they are silent. ')
ONE = 'Every person has exactly ONE head, two arms and two legs; no duplicated people or body parts. '
LIP = ('LIP-SYNC RULE: the mouth moves ONLY inside the speaking window; before and after it the mouth is closed and '
       'still; the line fills exactly its window. Dialogue in Polish. ')
END = ('No cut inside the clip, no transition. No background music, no on-screen text, no readable letters or numbers '
       'anywhere, no logos.')
K, R, P = 'klatki/', 'referencje/', '../referencje/postacie/'
M6 = '../referencje/miejsca/M06_SZPITAL_KORYTARZ_ODDZIALU_'
clips = [
 {'id': 'UJ5-07', 'duration_s': 7, 'first_frame': K + 'UJ5-07_start.jpg', 'last_frame': K + 'UJ5-07_koniec.jpg',
  'body': 'The first frame and the last frame are given as images: keep EXACTLY that room, camera, framing, furniture '
  'and light; the clip must end exactly on the last frame. ' + STATIC + ROOM + AGA + JOANNA + PAC +
  'Second by second: 0-1.0 s Aga stands just inside the closed door on the left holding a few white papers in her LEFT '
  'hand and looks at the patient; Joanna, right of the bed by the window, looks at Aga. 1.0-2.6 s Aga walks three calm '
  'steps on the free floor between the door wall and the LEFT side of the bed and stops beside the bed (she does not '
  'touch the bed). 2.6-3.8 s with both hands she folds the papers in half and slides them into the LEFT side pocket of '
  'her coat. 3.8-6.0 s from her RIGHT coat pocket she takes a pair of LIGHT BLUE nitrile gloves and puts them on, first '
  'the left hand, then the right hand. 6.0-7.0 s she leans forward very slightly and looks at the patient\'s neck, calm '
  'clinical focus, exactly as in the last frame. Joanna stands still the whole clip, she does not walk. The patient lies '
  'still and breathes. The door stays closed. Nobody speaks, all mouths closed. ' + PHYS + THREE},
 {'id': 'UJ5-08', 'duration_s': 4, 'first_frame': K + 'UJ5-08_start.jpg', 'speaks': True,
  'body': 'The first frame is given as an image: keep EXACTLY that room, camera, framing, furniture, light, the FULL-LENGTH '
  'bed and the three people in their places for the whole clip. ' + STATIC + ROOM + AGA + JOANNA + PAC + ONE +
  'Aga wears LIGHT BLUE nitrile gloves, stands at the LEFT side of the bed by the patient\'s head and looks down at his '
  'neck. Timeline: 0-1.50 s Aga looks at the patient\'s neck, nobody speaks. Speaking window 1.50 to 3.10: Aga, calm and '
  'professional, not taking her eyes off his neck, says in Polish {Kiedy pojawiła się wysypka?} From 3.10 to the end her '
  'mouth is closed. Joanna looks at Aga, ready to answer, mouth closed the whole clip. The patient lies still, eyes half '
  'closed, mouth closed. Nobody touches the patient. Nobody changes place. ' + LIP + PHYS + THREE},
 {'id': 'UJ5-09', 'duration_s': 10, 'first_frame': K + 'UJ5-09_start.jpg', 'speaks': True,
  'body': 'The first frame is given as an image: keep EXACTLY that room, camera, framing, furniture, light, the FULL-LENGTH '
  'bed and the three people in their places for the whole clip. ' + STATIC + ROOM + AGA + JOANNA + PAC + ONE +
  'Aga (LEFT side of the bed, light blue gloves) and Joanna (RIGHT side of the bed, by the window) stand facing each '
  'other across the bed and stay exactly where they are; nobody walks, nobody changes side. Second by second: 0-1.50 s '
  'Joanna looks at Aga with a serious face, hands clasped, nobody speaks; Aga turns her head to look at Joanna. Speaking '
  'window 1.50 to 8.20: JOANNA calmly and factually says in Polish {Wczoraj wieczór. Doktor Bryk — mamy podobny przypadek '
  'w sali ósmej. I jeden na izbie przyjęć od rana.} around 4-5 s she glances briefly to the LEFT towards the door and '
  'back to Aga. Aga listens, mouth closed the whole clip. 8.20-10.0 s silence, both look at each other, mouths closed. '
  'The patient lies still, eyes half closed, mouth closed. Nobody touches the patient. ' + LIP + PHYS + THREE},
 {'id': 'UJ5-10', 'duration_s': 4, 'first_frame': K + 'UJ5-10_start.jpg', 'speaks': True,
  'body': 'The first frame is given as an image: keep EXACTLY that room, camera, framing, furniture, light, the FULL-LENGTH '
  'bed and the three people in their places for the whole clip. ' + STATIC + ROOM + AGA + JOANNA + PAC + ONE +
  'Aga (LEFT side of the bed, light blue gloves) and Joanna (RIGHT side of the bed, by the window) stay exactly where they '
  'are; nobody walks, nobody changes side. Second by second: 0-0.50 s Aga lowers her eyes from Joanna to the patient\'s '
  'neck and leans slightly over him, not touching him. Speaking window 0.50 to 1.90: AGA, calm and clinical, eyes on his '
  'neck, asks in Polish {Wszyscy mężczyźni?} (two words, her mouth moves only about 1.4 s). 1.90-4.0 s silence, Aga '
  'keeps looking at his neck, mouth closed. Joanna looks at Aga, mouth closed the whole clip. The patient lies still, '
  'eyes half closed, mouth closed. Nobody touches the patient. ' + LIP + PHYS + THREE},
 {'id': 'UJ5-11', 'duration_s': 5, 'first_frame': K + 'UJ5-11_start.jpg', 'speaks': True,
  'body': 'The first frame is given as an image: keep EXACTLY that room, camera, framing, furniture, light, the FULL-LENGTH '
  'bed and the three people in their places for the whole clip. ' + STATIC + ROOM + AGA + JOANNA + PAC + ONE +
  'Aga (LEFT side of the bed, light blue gloves) stays leaning over the patient; Joanna (RIGHT side, by the window) stays '
  'where she is; nobody walks, nobody changes side. Second by second: Speaking window 0.30 to 0.90: JOANNA answers '
  'immediately, quietly and gravely, one short word in Polish {Tak.} (her mouth moves only about 0.6 s); after that her '
  'mouth stays closed and she watches Aga. 1.0-4.5 s Aga, mouth closed, slowly runs the extended index finger of her '
  'RIGHT gloved hand along the rash on the side of the patient\'s neck, from below the ear downwards, gently, without '
  'pressing. 4.5-5.0 s Aga takes her hand away from his neck. The patient lies still, eyes half closed, mouth closed, '
  'breathing calmly. ' + LIP + PHYS + THREE},
 {'id': 'UJ5-13', 'duration_s': 6, 'first_frame': K + 'UJ5-09_start.jpg', 'speaks': True,
  'body': 'The first frame is given as an image: keep EXACTLY that room, camera, framing, furniture, light, the FULL-LENGTH '
  'bed and the three people in their places for the whole clip. ' + STATIC + ROOM + AGA + JOANNA + PAC + ONE +
  'Aga (LEFT side of the bed, light blue gloves, standing straight, hands lowered) and Joanna (RIGHT side, by the window) '
  'stay on their sides of the bed, facing each other; nobody walks, nobody changes side. Speaking window 0.30 to 4.80: '
  'AGA, calm and firm, looking at Joanna, no gestures, says in Polish {Zgłoś do nadzoru epidemicznego. I zbierz wymazy od '
  'wszystkich trzech.} Joanna listens, mouth closed. 5.0-5.6 s Joanna nods ONCE, mouth closed; she does NOT nod before '
  '5.0 s. 5.6-6.0 s both stand still, mouths closed. The patient lies still, eyes half closed, mouth closed. Nobody touches '
  'the patient. ' + LIP + PHYS + THREE},
 {'id': 'UJ5-14', 'duration_s': 7, 'first_frame': K + 'UJ5-14_start.jpg', 'speaks': True,
  'body': 'The first frame is given as an image: keep EXACTLY that room, camera, framing, furniture, light, the FULL-LENGTH '
  'bed, the door on the LEFT wall and the people for the whole clip. ' + STATIC + ROOM + AGA + JOANNA + PAC + ONE +
  'Joanna stays standing at the RIGHT side of the bed by the window for the whole clip and never walks. Second by second: '
  'Speaking window 0.30 to 1.15: JOANNA answers at once, matter-of-fact, in Polish {Już zleciłam.} Aga gives one short '
  'nod. 1.2-4.5 s Aga turns and walks with a calm, quick step on the FREE FLOOR along the left side of the bed towards the '
  'door on the LEFT wall, never through the bed or the chair, feet always on the floor. Speaking window 1.90 to 4.30: '
  'JOANNA, now uneasy, following Aga with her eyes, asks in Polish {Pani doktor, myśli pani, że to poważne?} 4.5-7.0 s Aga '
  'stops at the CLOSED door, her right gloved hand on the door handle, her back half turned to the camera, '
  'mouth closed; the door stays closed; silence, Joanna looks at Aga, mouth closed. Aga never speaks in this clip. The '
  'patient lies still, eyes half closed, mouth closed. ' + LIP + PHYS + THREE},
 {'id': 'UJ5-10_11', 'duration_s': 10, 'first_frame': K + 'UJ5-09_start.jpg', 'speaks': True,
  'body': 'The first frame is given as an image: keep EXACTLY that room, camera, framing, furniture, light, the FULL-LENGTH '
  'bed and the three people in their places for the whole clip. ' + STATIC + ROOM + AGA + JOANNA + PAC + ONE +
  'Aga (LEFT side of the bed, light blue gloves) and Joanna (RIGHT side, by the window) stay on their sides of the bed; '
  'nobody walks, nobody changes side. Second by second: 0-0.50 s Aga lowers her eyes from Joanna to the patient\'s neck. '
  'Speaking window 0.50 to 1.90: AGA, calm and clinical, eyes on his neck, asks in Polish {Wszyscy mężczyźni?} (two words, '
  'mouth moves only about 1.4 s). Speaking window 2.40 to 3.00: JOANNA answers at once, quietly and gravely, one short word '
  'in Polish {Tak.} (mouth moves only about 0.6 s). 3.2-7.5 s Aga, mouth closed, leans over the patient and slowly runs '
  'the extended index finger of her RIGHT gloved hand along the rash on the side of his neck, from below the ear '
  'downwards, gently, without pressing; Joanna watches, mouth closed. 7.5-10.0 s Aga takes her hand away, straightens up '
  'and raises her eyes to Joanna; both mouths closed. The patient lies still, eyes half closed, mouth closed, breathing '
  'calmly. ' + LIP + PHYS + THREE},
 {'id': 'UJ5-15a', 'duration_s': 5, 'first_frame': K + 'UJ5-15_start.jpg', 'last_frame': K + 'UJ5-15_cel_drzwi_otwarte.jpg',
  'speaks': True,
  'body': 'The first frame and the last frame are given as images: keep EXACTLY that room, camera, framing, furniture '
  'and light; the clip must end exactly on the last frame. ' + STATIC + ROOM + AGA + JOANNA + PAC + ONE +
  'Joanna stays standing at the RIGHT side of the bed by the window for the whole clip and never walks. THE DOOR: its '
  'hinges are on the LEFT door-frame post (nearer the camera); its only handle is on its RIGHT edge; it opens INTO the '
  'room, the door leaf swinging from the left post towards the camera until it lies against the left wall, exactly as in '
  'the last frame; the opening appears on the RIGHT side, next to Aga. The handle never appears on any other edge. '
  'Second by second: Speaking window 0.30 to 3.00: AGA, standing at the closed door with her hand on the handle, turns her '
  'head over her shoulder towards Joanna and says quietly and honestly in Polish {Nie wiem jeszcze. Dlatego pytam.} '
  '(short pause between the two sentences); Joanna listens, mouth closed. 3.0-3.4 s Aga puts her LEFT gloved hand on the '
  'handle. 3.4-4.4 s with her LEFT hand she presses the handle and pulls the door open towards herself and the camera; '
  'she steps back half a step to let the door leaf swing past, the leaf swings to the left against the left wall. '
  '4.4-5.0 s she steps into the open doorway towards the bright corridor, seen from behind, her left hand on the edge of '
  'the door, ending exactly on the last frame. The patient lies still, eyes half closed, mouth closed. ' + LIP + PHYS + THREE},
 {'id': 'UJ5-15b', 'duration_s': 4, 'first_frame': K + 'UJ5-15b_start.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that room, camera, framing, furniture, light and the open '
  'door for the whole clip. ' + STATIC + ROOM + AGA + JOANNA + PAC + ONE +
  'Joanna stays standing at the RIGHT side of the bed by the window and never walks. THE DOOR: hinges on the LEFT '
  'door-frame post, the leaf now open against the left wall, the handle on its free edge; it can only swing back the '
  'same way it opened. Second by second: 0-1.2 s Aga lets go of the door and walks out through the doorway into the '
  'bright corridor and out of sight to the right behind the wall; she never walks through the wall. 1.2-2.6 s the door '
  'swings back by itself on its door closer from the left wall to the door frame (the same hinge on the LEFT post) and '
  'shuts; nobody touches it. 2.6-4.0 s the door is closed; in the room only Joanna and the patient; Joanna looks at the '
  'closed door, mouth closed. The patient lies still, eyes half closed, mouth closed. Nobody speaks. ' + PHYS +
  'EXACTLY THREE people while Aga is visible, then EXACTLY TWO (Joanna and the patient); nobody else enters.'},
 {'id': 'UJ5-16', 'duration_s': 6, 'first_frame': K + 'UJ5-16_start.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that camera, framing, wall, door, chair, bed end, light and '
  'Aga for the whole clip. ' + STATIC + AGA + ONE +
  'The head end of the bed at the RIGHT edge of the picture with the patient lying still on his back, head on the pillow, eyes half closed, and the blue plastic chair standing against '
  'the wall beside it stay EXACTLY in place for the whole clip; nothing disappears, nothing moves. '
  'THE DOOR, seen frontally: a single hinged door, its two hinges on its LEFT edge, its only lever handle on its RIGHT '
  'edge (one lever on each side of the door at the same place). It is a normal swing door on hinges, NOT a sliding door: '
  'it rotates around the vertical line of its LEFT edge and nothing else; the left edge never moves. It opens INTO the '
  'room, towards the camera. There is NO door closer: the door moves ONLY when Aga moves it with her hand. '
  'Second by second: 0-0.6 s Aga stands with her back to the camera, her LEFT gloved hand on the handle. 0.6-1.6 s with '
  'her LEFT hand she presses the lever and pulls the door open towards herself; the door rotates on its LEFT hinges '
  'into the room, the opening grows on the RIGHT side. 1.6-2.8 s she walks through the opening into the bright corridor. '
  '2.8-3.4 s standing just outside in the corridor she turns back to face the door and takes the outer lever handle on '
  'the RIGHT edge of the door with her RIGHT gloved hand. 3.4-4.6 s with her RIGHT hand she pulls the door shut behind '
  'her; the door rotates back on its LEFT hinges; we see her right hand and arm and part of her face in the narrowing gap '
  'until the door closes completely; she never comes back into the room. 4.6-6.0 s the door is closed and still, nobody '
  'in the frame except the patient, nobody else enters. Nobody speaks. ' + PHYS + 'EXACTLY TWO people (Aga and the patient in the bed), then only the patient; nobody else.'},
 {'id': 'UJ5-15', 'duration_s': 8, 'first_frame': K + 'UJ5-15_start.jpg', 'speaks': True,
  'body': 'The first frame is given as an image: keep EXACTLY that room, camera, framing, furniture, light, the FULL-LENGTH '
  'bed, the door on the LEFT wall and the people for the whole clip. ' + STATIC + ROOM + AGA + JOANNA + PAC + ONE +
  'Joanna stays standing at the RIGHT side of the bed by the window for the whole clip and never walks. Aga stands at the '
  'CLOSED door on the LEFT wall with her right gloved hand on the handle. Second by second: Speaking window 0.30 to 3.00: '
  'AGA turns her head over her shoulder towards Joanna and says quietly and honestly in Polish {Nie wiem jeszcze. Dlatego '
  'pytam.} (short pause between the two sentences); Joanna listens, mouth closed. THE DOOR, DESCRIBED EXACTLY AS SEEN ON SCREEN: in the first frame the door is '
  'a closed grey panel on the left wall; its LEFT edge (nearer the camera) is the hinge side and NEVER moves; its RIGHT edge '
  '(further from the camera) carries the ONLY handle, and Aga\'s RIGHT gloved hand is on that handle. There is NO handle on '
  'the left edge at any moment. RULE: the handle stays on the RIGHT edge of the door for the whole clip and never jumps '
  'to the left; Aga uses ONLY her RIGHT hand on the door and never moves her hand to the left part of the door. '
  'The door opens OUTWARDS, AWAY from the camera, into the corridor behind the wall: on screen the RIGHT edge of the door, '
  'together with the handle and Aga\'s right hand, moves DEEPER INTO THE PICTURE, away from us, behind the wall; the door '
  'panel gets narrower (seen more edge-on) as it opens; a growing gap of bright corridor light appears at the RIGHT side '
  'of the door frame, between the right door-frame post and the moving right edge of the door. The door panel NEVER comes '
  'into the room, NEVER swings towards the camera and NEVER covers the left wall. Timeline: 3.2-4.2 s Aga presses the '
  'handle with her RIGHT hand and pushes the door away from her into the corridor, her right arm extending forwards; '
  '4.2-5.4 s still holding the handle with her RIGHT hand she follows the door and steps through the gap on the RIGHT '
  'side of the frame into the bright corridor until she is out of sight behind the wall. 5.4-6.6 s the door swings back '
  'by itself on its door closer (its right edge comes back from the corridor) and shuts; nobody holds it, Aga is not '
  'visible. 6.6 s the door '
  'is closed. 6.6-8.0 s silence: in the room only Joanna and the patient; Joanna looks at the closed door, mouth closed. '
  'The patient lies still, eyes half closed, mouth closed. ' + LIP + PHYS +
  'EXACTLY THREE people while Aga is in the room, then EXACTLY TWO (Joanna and the patient) after she leaves; nobody else '
  'enters.'},
 {'id': 'UJ5-01', 'duration_s': 4,
  'images': [P + 'AGA_dzis34_tyl.jpg', M6 + 'glowny.jpg'],
  'body': 'Image 1 is Aga seen from behind, Image 2 is the exact hospital ward corridor (keep its walls, doors, windows, '
  'floor, light and the trolley and chairs standing by the RIGHT wall). ' + CORR + AGA + ONE + 'WIDE SHOT from behind '
  'at eye level, looking down the corridor; the camera follows Aga slowly at her own pace, always about 3 m behind her, '
  'never overtaking her. 0-1.5 s Aga walks with a calm, confident step (not running) along the middle of the corridor, '
  'a little left of centre, away from the trolley, her back to the camera, head slightly bowed over a few white papers '
  'held in her LEFT hand at chest height. 1.5-2.0 s with her RIGHT hand she turns over the top page. 2.0-4.0 s she walks '
  'on, reading. Far in the background (about 15 m away), out of focus, one person in light grey clothes crosses the '
  'corridor from right to left. Nobody in a green outfit, nobody else in a long white coat. Nobody speaks. '
  'EXACTLY TWO people: Aga and the one distant blurred passer-by, each appears ONCE. ' + PHYS},
 {'id': 'UJ5-02_rozmowa', 'duration_s': 10, 'first_frame': K + 'UJ5-02_start.jpg', 'last_frame': K + 'UJ5-02_koniec.jpg',
  'speaks': True,
  'body': 'The first frame and the last frame are given as images: keep EXACTLY that corridor, camera, framing and light; '
  'the clip must end exactly on the last frame. ' + STATIC + CORR + AGA + PAWEL + STUD + ONE + 'Natural, relaxed '
  'married couple meeting for a moment at work, nothing theatrical. Second by second: 0-2.3 s Aga (left) walks to the '
  'right reading her papers, Pawel (right) walks to the left towards her with a small warm smile; they meet and STOP on '
  'the free floor in the centre, about 0.8 m apart, facing each other. 1.5-5.5 s the three students do NOT stop: they '
  'keep walking to the left in a row along the window side, pass BEHIND the couple without touching anybody and leave '
  'the frame at the LEFT edge, so that from 5.5 s only Aga and Pawel are in the corridor. Speaking window 2.60 to 5.73: '
  'Pawel, looking at Aga, matter-of-fact and warm, says in Polish {Obiad odpada. Mam operację o czternastej i raport '
  'po.} Aga listens, mouth closed, lowers the papers a little and looks up at him. Speaking window 6.30 to 8.38: Aga, '
  'calm, with a soft smile, says in Polish {Wiem. Jest zupa w termosie.} Pawel listens, mouth closed, smiling. 8.4-10.0 s '
  'both stand still, smiling at each other, mouths closed, exactly as in the last frame. Nobody else speaks. ' + LIP +
  PHYS + 'At most FIVE people at the start (Aga, Pawel, three students), each appears ONCE; at the end EXACTLY TWO.'},
 {'id': 'UJ5-04_pocalunek', 'duration_s': 6, 'first_frame': K + 'UJ5-04_start.jpg', 'speaks': True,
  'body': 'The first frame is given as an image: keep EXACTLY that corridor, framing, light and both people. ' + STATIC +
  CORR + AGA + PAWEL + ONE + 'MEDIUM TWO-SHOT from the waist up, Aga on the LEFT, Pawel on the RIGHT, standing close. '
  'Natural, tender, everyday gesture of a married couple, nothing theatrical. Second by second: 0-0.8 s they look at each '
  'other. Speaking window 0.80 to 2.21: Pawel, warm, says in Polish {Kochana jesteś.} - two short words, the mouth moves '
  'only about 1.4 s. 2.3-3.9 s Pawel steps half a step closer so their bodies almost touch, wraps ONE arm tenderly '
  'around her shoulders, his hand warmly holding her far shoulder and drawing her gently against his chest (an '
  'affectionate half-hug, close, NOT stiff, NOT at arm\'s length), leans down and kisses her on the FOREHEAD (a short, '
  'light kiss); she leans into him, closes her eyes for a moment and smiles; by 3.9 s he straightens up and his hand '
  'slides off her shoulder, they stay close. Speaking window 4.30 to 5.05: Aga, with a warm '
  'smile, looking up at him, says in Polish {Ty też.} - two very short words, the mouth moves only about 0.7 s. '
  '5.1-6.0 s both smile, mouths closed. Nobody else in the frame. ' + LIP + PHYS + 'EXACTLY TWO people, each appears ONCE.'},
 {'id': 'UJ5-05_rozejscie', 'duration_s': 5, 'first_frame': K + 'UJ5-02_koniec.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that corridor, camera, framing and light. ' + STATIC + CORR +
  AGA + PAWEL + ONE + 'Natural parting of a married couple at work. Second by second: 0-0.8 s they stand facing each '
  'other and exchange a last short smile, Pawel gives a small nod. 0.8-4.5 s Pawel turns to his left and walks away to '
  'the LEFT along the corridor at a normal pace (towards where his students went) and leaves the frame at the LEFT edge; '
  'at the same time Aga turns to her right and walks away to the RIGHT, raising her papers to read again, and leaves the '
  'frame at the RIGHT edge. 4.5-5.0 s the corridor is empty. Nobody looks back, nobody speaks, all mouths closed. ' + PHYS
  + 'EXACTLY TWO people, each appears ONCE, nobody else.'},
 {'id': 'UJ5-06b', 'duration_s': 6,
  'images': [P + 'AGA_dzis34_tyl.jpg', M6 + 'widok_N.jpg'],
  'body': 'Image 1 is Aga seen from behind, Image 2 is the exact hospital ward corridor (windows on the LEFT, doors on '
  'the RIGHT; keep its walls, doors, floor and light). ' + CORR + AGA + ONE + 'MEDIUM-WIDE SHOT, STATIC CAMERA in the '
  'corridor; the first door in the RIGHT wall stands about one third of the frame width from the right edge; it is a '
  'plain door with the handle on its LEFT edge and hinges on its RIGHT edge, and it is CLOSED in the first frame. The '
  'corridor is empty apart from Aga. ' + STATIC + 'Second by second: 0-0.8 s Aga, her back three-quarters to the camera, '
  'walks along the right wall on the free floor the last 1.5 m to the door, the white papers lowered in her LEFT hand, and '
  'turns to face the door. 0.8-1.2 s with her RIGHT hand she presses the handle. 1.2-2.3 s she pushes the door - it '
  'swings INWARDS into the room, away from the camera. 2.3-3.5 s she steps through the doorway with two calm steps and '
  'disappears into the room. 3.5-4.0 s the door stands open, behind it only the bright wall of the room, nobody visible. '
  '4.0-5.0 s the door swings back and CLOSES (closed from inside, her hand not visible). 5.0-6.0 s the door is closed, '
  'the corridor is empty. The door never opens towards the corridor; no other door opens; nobody comes out; no room '
  'number, no signs. Nobody speaks. ' + PHYS + 'EXACTLY ONE person: Aga, appearing ONCE.'},
 {'id': 'UJ5-06c', 'duration_s': 7, 'first_frame': K + 'UJ5-06c_start.jpg',
  'body': 'The first frame is given as an image: keep EXACTLY that corridor wall, door, handrail, camera, framing, light and '
  'Aga for the whole clip. ' + STATIC + AGA + 'She wears NO gloves. ' + ONE +
  'THE DOOR, seen frontally from the corridor: a single plain grey hinged door without a window, its two hinges on its RIGHT '
  'edge, its only lever handle on its LEFT edge (one lever on each side of the door at the same place). It is a normal swing '
  'door on hinges, NOT a sliding door: it rotates around the vertical line of its RIGHT edge and nothing else; the right edge '
  'never moves. It opens INTO the room, AWAY from the camera. There is NO door closer: the door moves ONLY when Aga moves it '
  'with her hand. Behind the door only a bright pale room wall is visible, no bed, no people. '
  'Second by second: 0-0.7 s Aga stands with her back to the camera, her RIGHT hand on the lever (hand over the lever, from '
  'above), white papers lowered in her LEFT hand. 0.7-1.8 s with her RIGHT hand she presses the lever down and pushes the door '
  'away from herself; the door rotates on its RIGHT hinges into the room, the opening grows on the LEFT side. 1.8-3.0 s she '
  'walks calmly through the opening into the room (two steps), her right hand leaves the lever. 3.0-3.8 s just inside the room '
  'she turns back to face the corridor and the camera; while turning she passes the papers from her LEFT hand to her RIGHT hand. '
  '3.8-4.3 s with her LEFT hand she takes the inner lever on the room side of the door (her hand over the lever); her hand never '
  'touches the corridor-side lever. 4.3-5.6 s with her LEFT hand she pushes the door shut towards the corridor; the door '
  'rotates back on its RIGHT hinges, and in the narrowing gap her face and her left hand on the inner lever are visible until '
  'the door closes. 5.6-7.0 s the door is closed and still, the corridor is empty, nobody in the frame. Nobody else ever '
  'enters or leaves; no other door; nobody speaks. ' + PHYS + 'EXACTLY ONE person: Aga, appearing ONCE.'},
]
out = []
for c in clips:
    d = {'model': 'dreamina-seedance-2-5-flash-261115', 'style': 'ANIME', 'resolution': '480p', 'ratio': '16:9',
         'return_last_frame': False, 'watermark': False, 'id': c['id'],
         'scene': f"Scena 04, ujecie {c['id']} (KARTY_UJEC_scena4.md)", 'duration_s': c['duration_s'],
         'generate_audio': bool(c.get('audio') or c.get('speaks')), 'prompt_en': {'ANIME': STYLE + c['body'] + ' ' + END}}
    if 'first_frame' in c:
        d['ratio'] = 'adaptive'; d['first_frame'] = c['first_frame']; 
        if 'last_frame' in c: d['last_frame'] = c['last_frame']
    else:
        d['references'] = {'images': c['images']}
        if c.get('audio'): d['references']['audio'] = c['audio']
    out.append(d)
json.dump({'version': 1, 'project': 'ZERO', 'comment': 'Scena 04 (szpital): zbuduj_spec_scena4.py z KARTY_UJEC_scena4.md',
           'clips': out}, open(os.path.join(H, 'spec_scena4_flash480.json'), 'w'), ensure_ascii=False, indent=1)
print(len(out), 'klipow,', sum(c['duration_s'] for c in out), 's')
