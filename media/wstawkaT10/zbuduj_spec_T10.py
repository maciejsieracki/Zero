#!/usr/bin/env python3
"""Buduje media/wstawkaT10/spec_T10_flash480.json (wstawka T-10, studio informacyjne; UJ6-01..UJ6-04, 4 klipy)
z kart docs/produkcja/wideo/KARTY_UJEC_wstawka_T10.md sek. 4 PO kontroli czasow ETAP 0 (ZERO-E01-T10-WIDEO-010, ECHO-180,
docs/produkcja/wideo/KONTROLA_czasow_T10.md): os audio T10_audio 4/12/7/5 s; UJ6-03 generowane 8 s (zapas 0,5 s przed mowa,
wycinek 7 s w montazu). Okna mowy = fazy pliku 104 zmierzone przy -35 dBFS. Tryb jak scena 6: Seedance Flash 480p,
image-to-video z zaakceptowanej klatki startowej (ECHO-187). Kwestie prezenterki: generate_audio=True i tekst w {} w oknie
mowy (dzwiek z generatora NIE trafia do montazu). Dokladnie 2 kartki na biurku (ECHO-182); zero tekstu w obrazie (pasek w montazu)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
K = 'klatki/'
STYLE = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background. '
         'Television news studio, present day: dark studio with black walls and a lighting truss, cool professional studio '
         'lighting, a large blue abstract video wall of triangles and thin white lines behind the white-topped navy blue anchor desk. ')
FIRST = ('The first frame is given as an image: keep EXACTLY that studio, camera position, framing, light, furniture, '
         'person and props for the whole clip; continue from it naturally. ')
STATIC = 'STATIC CAMERA: the camera does not move, zoom, pan or tilt at all. '
ANCHOR = ('The news presenter (35-40) exactly as in the first frame: shoulder-length layered auburn brown hair, green-brown '
          'eyes, dark chocolate-brown blouse with a V-neck collar; no jacket, no jewelry, no microphone, no earpiece. ')
PAPERS = ('On the white desk in front of her lie EXACTLY TWO white sheets of paper, exactly as in the first frame; their print '
          'is blank and unreadable; there are always exactly two sheets, never one, never three. ')
ONE = ('EXACTLY ONE person in the whole studio (the presenter), she appears ONCE; nobody else, no camera operator, nobody '
       'enters or leaves. She stays SEATED the whole clip and never stands up. ')
SOLID = ('PHYSICAL RULE: the desk and the sheets are solid, her hands never pass through them. She has exactly ONE head, two '
         'arms, five fingers on each hand. ')
CALM = ('Calm, professional, controlled news-reading tone: no smile, no fear, no frown; head almost still, no gestures, '
        'no touching her face or hair. ')
CLOSED = 'MOUTH RULE: she does NOT speak in this clip; her lips stay closed and still for the WHOLE clip. '
LIP = ('LIP-SYNC RULE: her mouth moves ONLY inside the speaking window; before and after it, and in the pauses named above, '
       'her lips are closed and still; the line fills exactly its window. Dialogue in Polish. ')
END = ('No cut inside the clip, no transition. No background music. No on-screen text, no letters, no numbers, no logos, '
       'no captions, no subtitles, no news ticker, no lower third, no channel bug anywhere; the video wall shows only the '
       'abstract blue triangles and never changes.')

clips = [
 {'id': 'UJ6-01', 'duration_s': 4, 'ff': 'T10-01_start.jpg',
  'body': 'Wide shot of the news studio, straight on at the anchor desk. ' + STATIC + ANCHOR + PAPERS +
  'Both her hands rest on the two sheets. Second by second: 0-1.5 s she glances down at the sheets, still, a slight '
  'breath; 1.5-2.5 s she lifts her eyes and looks straight into the camera, straightening her back a little; 2.5-4.0 s '
  'she sits still, polite neutral expression, ready to read the news. ' + CLOSED + ONE + SOLID},
 {'id': 'UJ6-02', 'duration_s': 12, 'ff': 'T10-02_start_v2.jpg', 'speaks': True,
  'body': 'Medium shot from the waist up, straight on, she looks into the lens. ' + STATIC + ANCHOR + PAPERS +
  'Her hands lie flat on the sheets the whole clip, without gestures, she never moves the sheets. Second by second: '
  '0-0.45 s she looks into the lens, lips closed. Speaking window 0.50 to 11.25: she reads the news into the camera in '
  'Polish, calmly, like any other report: {Światowa Organizacja Zdrowia zwołała dziś nadzwyczajne posiedzenie w Genewie.} '
  '0.50-4.75; lips closed in the pause 4.75-5.29; {Temat:} 5.29-5.68; lips closed in the pause 5.68-6.38; '
  '{niezidentyfikowane zachorowania wśród mężczyzn w Niemczech, Francji} 6.38-9.72; a tiny pause 9.72-9.97; '
  '{i Skandynawii.} 9.97-11.25; 11.25-12.0 lips closed, she keeps looking into the lens. ' + CALM + LIP + ONE + SOLID},
 {'id': 'UJ6-03', 'duration_s': 8, 'ff': 'T10-03_start.jpg', 'speaks': True,
  'body': 'Close-up of the face and shoulders, straight on, background: the out-of-focus blue video wall. ' + STATIC + ANCHOR +
  'Hands and desk stay out of frame. Second by second: 0-0.95 s she looks into the lens, lips closed, expression unchanged. '
  'Speaking window 1.00 to 6.55: she continues in the same calm tone, in Polish: {Rzecznik Wu Ha O zapewnił, że sytuacja '
  'jest monitorowana i nie ma podstaw do niepokoju.} 6.6-7.4 s ONE slight, slow nod (end of the report), lips closed; '
  '7.4-8.0 s she looks into the lens, still, lips closed. ' + CALM + LIP + ONE},
 {'id': 'UJ6-04', 'duration_s': 5, 'ff': 'T10-04_start_v4.jpg',
  'body': 'Medium shot from the second studio camera, front-left of the desk, she is seen in three-quarter view. ' + STATIC +
  ANCHOR + PAPERS + 'She moves on to the next topic. Second by second: 0-1.0 s she sits still, looking ahead exactly as in '
  'the first frame, hands on the sheets; 1.0-2.2 s with one hand she turns over the top sheet and lays it face down on '
  'the desk right next to the other one - there are still EXACTLY TWO sheets; 2.2-2.4 s the hand rests on the desk; '
  '2.4-3.4 s she calmly turns her head towards this camera until she looks straight into the lens; 3.4-5.0 s she looks '
  'into the lens, calm, composed, an ordinary everyday expression. She never turns the sheet and her head at the same time, '
  'she never lifts the sheets up. ' + CLOSED + ONE + SOLID},
]

out = []
for c in clips:
    out.append({'model': 'dreamina-seedance-2-5-flash-261115', 'style': 'ANIME', 'resolution': '480p', 'ratio': 'adaptive',
                'return_last_frame': False, 'watermark': False, 'id': c['id'],
                'scene': f"Wstawka T-10, ujecie {c['id']} (KARTY_UJEC_wstawka_T10.md po kontroli E0)", 'duration_s': c['duration_s'],
                'generate_audio': bool(c.get('speaks')),
                'prompt_en': {'ANIME': STYLE + FIRST + c['body'] + ' ' + END},
                'first_frame': K + c['ff']})
for o in out:
    assert os.path.exists(os.path.join(H, o['first_frame'])), o['first_frame']
json.dump({'version': 1, 'project': 'ZERO', 'comment': 'Wstawka T-10 (studio informacyjne): zbuduj_spec_T10.py, po kontroli '
           'czasow ETAP 0 (ECHO-180)', 'clips': out},
          open(os.path.join(H, 'spec_T10_flash480.json'), 'w'), ensure_ascii=False, indent=1)
print(len(out), 'klipow,', sum(c['duration_s'] for c in out), 's')
