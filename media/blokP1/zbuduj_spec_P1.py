#!/usr/bin/env python3
"""Buduje media/blokP1/spec_P1_flash480.json z docs/produkcja/wideo/KARTY_UJEC_P1.md (na razie UJ3-01; kolejne ujecia dopisywac)."""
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
P, M = '../referencje/postacie/', '../referencje/miejsca/'
clips = [
 {'id': 'UJ3-01', 'duration_s': 4, 'images': [P + 'VERA_P1_24_tyl.jpg', M + 'M03_UW_KORYTARZ_WYDZIALU_glowny.jpg'],
  'body': 'Wide shot of the corridor, camera low at eye height, looking along the corridor; the camera slowly travels '
  'forward behind Vera (gentle follow, no shake). ' + CORR + VERA + EXTRAS +
  'Second by second: 0-1.0 s the middle of the corridor is empty, then Vera enters the frame from the LOWER LEFT edge with '
  'her back to the camera and walks calmly (she does not run) along the middle of the corridor. 1.0-3.0 s she keeps walking, '
  'holding an unfolded paper city map with BOTH hands in front of her; she raises her eyes and looks around once to the left '
  '(windows) and once to the right (doors). 3.0-4.0 s she slows down, seen from the waist up from behind and in three-quarter '
  'view, standing in the LEFT half of the frame, the map in both hands, the backpack on both shoulders. Nobody speaks. ' + PHYS},
]
out = []
for c in clips:
    out.append({'model': 'dreamina-seedance-2-5-flash-261115', 'style': 'ANIME', 'resolution': '480p', 'ratio': '16:9',
                'return_last_frame': False, 'watermark': False, 'id': c['id'],
                'scene': f"Blok P1, ujecie {c['id']} (KARTY_UJEC_P1.md)", 'duration_s': c['duration_s'],
                'generate_audio': bool(c.get('speaks')), 'prompt_en': {'ANIME': STYLE + c['body'] + ' ' + END},
                'references': {'images': c['images']}})
json.dump({'version': 1, 'project': 'ZERO', 'comment': 'Blok P1 (Vera, UW, przeszlosc): zbuduj_spec_P1.py z KARTY_UJEC_P1.md',
           'clips': out}, open(os.path.join(H, 'spec_P1_flash480.json'), 'w'), ensure_ascii=False, indent=1)
print(len(out), 'klipow,', sum(c['duration_s'] for c in out), 's')
