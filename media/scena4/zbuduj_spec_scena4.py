#!/usr/bin/env python3
"""Buduje media/scena4/spec_scena4_flash480.json z KARTY_UJEC_scena4.md (na razie klipy probne UJ5-07 i UJ5-08)."""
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
END = ('No cut inside the clip, no transition. No background music, no on-screen text, no readable letters or numbers '
       'anywhere, no logos.')
K, R, P = 'klatki/', 'referencje/', '../referencje/postacie/'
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
 {'id': 'UJ5-08', 'duration_s': 4,
  'images': [P + 'AGA_dzis34_3_4_prawo.jpg', P + 'JOANNA_40plus_3_4_lewo.jpg', R + 'PACJENT_45_wysypka_3_4_prawo.jpg',
             R + 'M07_SZPITAL_SALA_PACJENTA_widok_N_lustro.jpg'],
  'audio': ['ref_audio/aga_S04-005.mp3'],
  'body': 'Image 1 is Aga, Image 2 is Joanna, Image 3 is the patient, Image 4 is the exact hospital room (keep its door '
  'on the left, chair, window on the right, walls and light). ' + AGA + JOANNA + PAC + 'MEDIUM SHOT across the bed from '
  'the foot of the bed, straight on: Aga stands on the LEFT side of the frame at the left side of the bed, facing right '
  'and slightly down, wearing LIGHT BLUE nitrile gloves, hands lowered; Joanna stands on the RIGHT side of the frame at '
  'the right side of the bed, facing left; the patient lies in the middle, his head and the rash on his neck clearly '
  'visible. ' + STATIC + 'Timeline: 0-1.50 s Aga looks at the patient\'s neck, nobody speaks. Speaking window 1.50 to '
  '3.10 Aga (voice of Audio 1), calm, professional, not taking her eyes off his neck, says {Kiedy pojawiła się '
  'wysypka?} From 3.10 to the end her mouth is closed. Joanna looks at Aga, ready to answer, mouth closed the whole '
  'clip. Nobody touches the patient. Nobody changes place. LIP-SYNC RULE: the mouth moves ONLY inside the speaking '
  'window; before and after it the mouth is closed and still; the line fills exactly its window. Dialogue in Polish. '
  + PHYS + THREE},
]
out = []
for c in clips:
    d = {'model': 'dreamina-seedance-2-5-flash-261115', 'style': 'ANIME', 'resolution': '480p', 'ratio': '16:9',
         'return_last_frame': False, 'watermark': False, 'id': c['id'],
         'scene': f"Scena 04, ujecie {c['id']} (KARTY_UJEC_scena4.md)", 'duration_s': c['duration_s'],
         'generate_audio': bool(c.get('audio')), 'prompt_en': {'ANIME': STYLE + c['body'] + ' ' + END}}
    if 'first_frame' in c:
        d['ratio'] = 'adaptive'; d['first_frame'] = c['first_frame']; d['last_frame'] = c['last_frame']
    else:
        d['references'] = {'images': c['images']}
        if c.get('audio'): d['references']['audio'] = c['audio']
    out.append(d)
json.dump({'version': 1, 'project': 'ZERO', 'comment': 'Scena 04 (szpital): zbuduj_spec_scena4.py z KARTY_UJEC_scena4.md',
           'clips': out}, open(os.path.join(H, 'spec_scena4_flash480.json'), 'w'), ensure_ascii=False, indent=1)
print(len(out), 'klipow,', sum(c['duration_s'] for c in out), 's')
