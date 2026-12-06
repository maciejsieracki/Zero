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
 {'id': 'UJ5-02_03', 'duration_s': 9, 'speaks': True,
  'images': [P + 'PAWEL_38_profil_lewo.jpg', P + 'AGA_dzis34_profil_prawo.jpg', R + 'STUDENCI_3_glowny.jpg',
             M6 + 'widok_W.jpg'],
  'audio': ['ref_audio/pawel_S04-001.mp3'],
  'body': 'Image 1 is Pawel, Image 2 is Aga, Image 3 is the three medical students, Image 4 is the exact hospital ward '
  'corridor seen across towards the window wall (keep its walls, windows, floor and light). ' + CORR + PAWEL + AGA +
  STUD + ONE + 'MEDIUM-WIDE SHOT, STATIC CAMERA standing by the door wall and looking across the corridor at the window '
  'wall: everybody is fully visible from head to feet and walks ACROSS the frame. Aga walks from LEFT to RIGHT on the far '
  'lane, about 4.5 m from the camera, close to the windows; Pawel and the students walk from RIGHT to LEFT on the near '
  'lane, about 3 m from the camera. ' + STATIC + 'Second by second: 0-1.0 s Aga enters at the LEFT edge reading the white '
  'papers in her LEFT hand, Pawel enters at the RIGHT edge, hands empty. 1.0-2.0 s the three students enter behind Pawel '
  'in a row, 1-2 m behind him, carrying notebooks. 2.0-3.0 s Pawel and Aga approach the centre; Aga does not look up from '
  'her papers, Pawel looks ahead. About 3.0 s they pass each other in the centre on their separate lanes (Pawel on the '
  'near lane briefly hides part of Aga) - nobody stops, nobody touches anybody. 3.0-3.5 s Pawel turns his head slightly '
  'to his right, over his shoulder, towards Aga, without looking her in the eyes, still walking left. Speaking window '
  '3.50 to 6.63: Pawel (voice of Audio 1), matter-of-fact and warm, everyday, says while walking {Obiad odpada. Mam '
  'operację o czternastej i raport po.} Aga keeps walking right reading her papers, mouth closed; 3.5-5.5 s the students '
  'pass Aga on their lane, silent. 6.6-9.0 s Pawel reaches the LEFT edge, Aga the RIGHT edge; nobody turns back, nobody '
  'changes direction. Only Pawel speaks; Aga and the students keep their mouths closed the whole clip. ' + LIP + PHYS +
  'EXACTLY FIVE people: Aga, Pawel and the three students, each appears ONCE, nobody closer than 3 m to the camera.'},
 {'id': 'UJ5-04', 'duration_s': 6, 'speaks': True,
  'images': [P + 'AGA_dzis34_3_4_lewo.jpg', P + 'PAWEL_38_tyl.jpg', R + 'STUDENCI_3_glowny.jpg', M6 + 'widok_E.jpg'],
  'audio': ['ref_audio/aga_S04-002.mp3'],
  'body': 'Image 1 is Aga, Image 2 is Pawel seen from behind, Image 3 is the three medical students, Image 4 is the exact '
  'hospital ward corridor (doors and chairs on the LEFT, windows on the RIGHT; keep its walls, floor and light). ' + CORR
  + AGA + PAWEL + STUD + ONE + 'MEDIUM SHOT of Aga from the front, from the waist up, about 2.5 m from the camera, a '
  'little right of centre; the camera moves backwards at her walking pace, so she stays the same size. Far behind her '
  '(8-12 m), small and getting smaller, Pawel and the three students walk AWAY with their backs to the camera. 0-1.3 s '
  'Aga walks towards the camera reading the white papers in her LEFT hand, she does not turn round. Speaking window 1.50 '
  'to 3.58: Aga (voice of Audio 1), calm and warm, without looking up from the papers and without looking back, says '
  '{Wiem. Jest zupa w termosie.} 3.6-6.0 s she walks on and turns over a page with her RIGHT hand, mouth closed. Pawel '
  'and the students never turn round and never speak. No thermos visible anywhere. Nobody walks between Aga and the '
  'camera. ' + LIP + PHYS + 'EXACTLY FIVE people: Aga in the foreground, Pawel and three students small in the far '
  'background, each appears ONCE.'},
 {'id': 'UJ5-05', 'duration_s': 5, 'speaks': True,
  'images': [P + 'PAWEL_38_3_4_prawo.jpg', R + 'STUDENCI_3_glowny.jpg', M6 + 'widok_N.jpg'],
  'audio': ['ref_audio/pawel_S04-003.mp3'],
  'body': 'Image 1 is Pawel, Image 2 is the three medical students, Image 3 is the exact hospital ward corridor (windows '
  'on the LEFT, doors on the RIGHT; keep its walls, floor and light). ' + CORR + PAWEL + STUD + ONE + 'MEDIUM SHOT of '
  'Pawel from the front, from the waist up, in focus; the camera moves backwards at his walking pace. 1.5-2 m behind him '
  'the three students walk, out of focus. Aga is NOT in the frame, no shoulder in the foreground. 0-1.2 s Pawel walks '
  'towards the camera, arms by his sides, looking ahead. 1.2-1.5 s he turns his head slightly to his right, over his '
  'shoulder (his body keeps facing forward, he does not stop). Speaking window 1.50 to 2.91: Pawel (voice of Audio 1), '
  'warm, in passing, says {Kochana jesteś.} - two short words, the mouth moves only about 1.4 s. 3.0-5.0 s his head turns '
  'back to the front, he walks on with a slight smile, mouth closed. The students keep their mouths closed. ' + LIP +
  PHYS + 'EXACTLY FOUR people: Pawel and the three students, each appears ONCE, nobody close to the camera.'},
 {'id': 'UJ5-06', 'duration_s': 5, 'speaks': True,
  'images': [P + 'AGA_dzis34_profil_prawo.jpg', M6 + 'widok_W.jpg'],
  'audio': ['ref_audio/aga_S04-004.mp3'],
  'body': 'Image 1 is Aga, Image 2 is the exact hospital ward corridor window wall (background, out of focus, bright). '
  + CORR + AGA + ONE + 'CLOSE SHOT of Aga from the chest up, from the side, three-quarter profile facing RIGHT; the '
  'camera tracks sideways together with her, so she stays in the centre of the frame while the blurred window wall '
  'slides past behind her from right to left. 0-1.3 s she walks reading the white papers held in her LEFT hand at chest '
  'height. Speaking window 1.50 to 2.24: Aga (voice of Audio 1), calm, with a little warm smile, without lifting her head '
  'and without looking back, says {Ty też.} - two very short words, the mouth moves only about 0.7 s. 2.3-3.5 s mouth '
  'closed, she lowers the papers to her waist. 3.5-5.0 s she looks up, ahead and slightly to the right (towards the door '
  'of the patient\'s room ahead of her). No cut, no zoom. ' + LIP + PHYS + 'EXACTLY ONE person: Aga, nobody else.'},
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
