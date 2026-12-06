#!/usr/bin/env python3
"""Buduje media/scena5/spec_scena5_flash480.json z docs/produkcja/wideo/KARTY_UJEC_scena5.md (na razie UJ7-01; kolejne ujecia dopisywac)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
STYLE = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background. '
         'Polish power grid dispatch control room (PSE), Warsaw, present day, afternoon: cool working light of the room '
         'plus warm streaks of afternoon sunlight from the windows on the right falling on the floor. ')
ROOM = ('Control room exactly as in the room reference: on the far front wall a large video wall showing a CALM GREEN map '
        'of POLAND with thin white grid lines (the map stays green the whole clip, no orange or red points); rows of '
        'console desks facing the video wall, each with two monitors, a keyboard and a black desk phone; black swivel office '
        'chairs on wheels; a row of large windows on the RIGHT; ceiling with air-conditioning panels; light technical floor. '
        'A glass door in the near wall on the right foreground stays CLOSED the whole clip. ')
MARTA = ('Marta (38) exactly as in her reference, seen from behind in three-quarter view: dark brown hair pinned low in a '
         'loose bun with a few loose strands, loose dark graphite zip-up jacket with a stand-up collar, dark T-shirt under '
         'it, dark straight trousers; she wears BLACK over-ear headphones with a boom microphone on the RIGHT side of her face. ')
STATIC = 'STATIC CAMERA: the camera does not move, zoom, pan or tilt at all. '
# ECHO-122: sala prawie pelna (wlasciciel: "a" -- jak uwaga do sc. 2, ECHO-114); obok Marty wolne miejsca (zblizenia w UJ7-02..15)
EXTRAS = ('The room is ALMOST FULL: operators sit at nearly every desk in all rows, men and women of different ages in '
          'shirts, sweaters and light jackets, all seated and working calmly, the farther ones slightly out of focus; only '
          'the desks directly to the left and right of Marta are empty. NONE of the operators has dark hair in a low bun or '
          'a dark graphite jacket, so there is only ONE Marta. ')
PHYS = ('PHYSICAL RULE: desks, chairs, walls and the door are solid; nobody stands up, walks, enters or leaves; nobody '
        'passes through furniture or another person. Every person has exactly ONE head, two arms and two legs. ')
END = ('No cut inside the clip, no transition. No background music, no on-screen text, no readable letters or numbers '
       'anywhere on monitors or the video wall, no logos.')
P, M = '../referencje/postacie/', '../referencje/miejsca/'
clips = [
 {'id': 'UJ7-01', 'duration_s': 4, 'images': [P + 'MARTA_38_tyl.jpg', M + 'M02_PSE_SALA_PL_popoludnie.jpg'],
  'body': 'Wide shot of the room from standing eye height from the side of the glass door, like the room reference. '
  + STATIC + ROOM + MARTA +
  'Marta sits at a desk in the SECOND row in the RIGHT half of the frame, facing her two monitors and the video wall, '
  'her RIGHT hand resting on the mouse. ' + EXTRAS +
  'Second by second: 0-1.5 s everyone works calmly; Marta looks at her LEFT monitor. 1.5-3.0 s she slowly moves her gaze '
  'from the left monitor to the RIGHT monitor with a slight turn of her head (the outline of her cheek becomes visible). '
  '3.0-4.0 s she becomes still, as if she started listening to something in her headphones; her right hand stays on the '
  'mouse. Nobody speaks, no visible mouths move. ' + PHYS},
]
out = []
for c in clips:
    d = {'model': 'dreamina-seedance-2-5-flash-261115', 'style': 'ANIME', 'resolution': '480p', 'ratio': '16:9',
         'return_last_frame': False, 'watermark': False, 'id': c['id'],
         'scene': f"Scena 05, ujecie {c['id']} (KARTY_UJEC_scena5.md)", 'duration_s': c['duration_s'],
         'generate_audio': bool(c.get('speaks')), 'prompt_en': {'ANIME': STYLE + c['body'] + ' ' + END},
         'references': {'images': c['images']}}
    out.append(d)
json.dump({'version': 1, 'project': 'ZERO', 'comment': 'Scena 05 (PSE, popoludnie): zbuduj_spec_scena5.py z KARTY_UJEC_scena5.md',
           'clips': out}, open(os.path.join(H, 'spec_scena5_flash480.json'), 'w'), ensure_ascii=False, indent=1)
print(len(out), 'klipow,', sum(c['duration_s'] for c in out), 's')
