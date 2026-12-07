#!/usr/bin/env python3
"""Buduje media/scena5/spec_S6_flash480.json (scena 6, PSE popoludnie, Marta i Karolina; UJ7-01..UJ7-15, 14 klipow)
z docs/produkcja/wideo/KARTY_UJEC_scena5.md sek. 4 PO korekcie ETAP 0 (ZERO-E01-S6-WIDEO-007, ECHO-180; [E0]).
Tryb jak sceny 2 i 5 (blok P1): Seedance 2.5 Flash, 480p, image-to-video z klatki startowej (first_frame, ratio adaptive).
Klatki startowe: zestaw finalny S6_klatki_FINAL_v2 (S6-stanowisko_ref_v6 to referencja, nie ujecie - nie jest klipem).
Kwestie Marty: generate_audio=True i tekst w {} w oknie mowy (jak P1); dzwiek z generatora NIE trafia do montazu.
Ujecia z glosem Marcina/Karoliny i bez mowy: generate_audio=False, usta zamkniete caly klip."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
K = 'klatki/'
STYLE = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background. '
         'Polish power grid dispatch control room (PSE), Warsaw, present day, afternoon: cool working light of the room '
         'plus warm streaks of afternoon sunlight from the large windows. ')
FIRST = ('The first frame is given as an image: keep EXACTLY that room, camera position, framing, light, furniture, '
         'people and props for the whole clip; continue from it naturally. ')
STATIC = 'STATIC CAMERA: the camera does not move, zoom, pan or tilt at all. '
MARTA = ('Marta (38) as in the first frame: dark brown hair pinned low in a loose bun with a few loose strands, loose dark '
         'graphite zip-up jacket with a stand-up collar, dark T-shirt under it. ')
ROOM = ('In the background the room stays exactly as in the first frame: ONE large video wall with a CALM GREEN map of '
        'POLAND (it stays green, no orange or red points), the row of large windows, rows of console desks with two monitors '
        'each, every operator in the background stays SEATED at his or her desk and works calmly; NOBODY stands up, walks, '
        'enters or leaves; the glass door stays CLOSED. ')
PHONE = ('The black smartphone stays in her RIGHT hand pressed to her RIGHT ear (the far side of her head from the camera, '
         'exactly as in the first frame), screen towards her cheek; it never changes hand or ear; her hand never covers her '
         'mouth. ')
HEADSET = ('She wears the black headset exactly as in the first frame; the microphone boom stays where it is in the first '
           'frame, next to the corner of her mouth, and never covers her mouth. ')
ONE = ('EXACTLY ONE person in the foreground (Marta), she appears ONCE; nobody close to the camera, no shoulder or head in '
       'the foreground. ')
SOLID = ('PHYSICAL RULE: the chair, desk, keyboard and phones are solid, her hands never pass through them. Every person has '
         'exactly ONE head, two arms and two legs, five fingers on each hand. ')
CLOSED = ('MOUTH RULE: Marta does NOT speak in this clip; her lips stay closed and still for the WHOLE clip (she only listens). ')
LIP = ('LIP-SYNC RULE: her mouth moves ONLY inside the speaking window; before and after it, and in the pauses named above, '
       'her lips are closed and still; the line fills exactly its window. Dialogue in Polish. ')
EMO = 'No tears, no trembling lips, no melodramatic gestures. '
END = ('No cut inside the clip, no transition. No background music, no on-screen text, no readable letters or numbers '
       'anywhere on monitors, keys, phones or the video wall, no logos.')

clips = [
 {'id': 'UJ7-01', 'duration_s': 4, 'ff': 'UJ7-01_start_v5.jpg',
  'body': 'Wide shot of the control room from the side of the glass door. ' + STATIC +
  'Marta sits at her desk seen from behind in three-quarter view, black headset on her head, her RIGHT hand on the mouse. '
  'The room is almost full: operators sit at nearly every desk, all SEATED, working calmly. Second by second: 0-1.5 s '
  'everyone works calmly; Marta looks at her LEFT monitor. 1.5-3.0 s she slowly moves her gaze to the RIGHT monitor with a '
  'slight turn of her head. 3.55-4.0 s her head lifts very slightly as if she hears something in her headphones; her right '
  'hand stops on the mouse. Nobody speaks, no visible mouths move. The glass door on the right stays CLOSED, nobody passes '
  'the door. ' + ROOM},
 {'id': 'UJ7-02', 'duration_s': 12, 'ff': 'UJ7-02_start_v6.jpg',
  'body': 'Medium shot from the front-left side, Marta in three-quarter profile looking LEFT at her monitors. ' + STATIC + MARTA +
  HEADSET + 'She LISTENS to a colleague on the radio in her headphones. Second by second: 0-1.5 s she looks at the right '
  'monitor; 1.5-3.0 s she listens, eyebrows very slightly drawn together; 3.0-5.5 s both hands on the keyboard, she types '
  'a few words, eyes on the left monitor; at about 4.5 s ONE small nod; 5.5-8.3 s she stops typing, hands stay on the '
  'keyboard, jaw set; at about 7.5 s she holds her breath for half a second; 8.3-8.9 s she moves her gaze to the right '
  'monitor (a load chart); 8.9-12.0 s she looks at the chart, still. ' + CLOSED + ROOM + ONE + SOLID},
 {'id': 'UJ7-03', 'duration_s': 9, 'ff': 'UJ7-03_start_v3.jpg', 'speaks': True,
  'body': 'Medium close-up from chest up, slightly from below. ' + STATIC + MARTA + HEADSET +
  'Second by second: 0-1.3 s she looks at the right monitor, still, lips closed; 1.3 s she raises her eyes straight ahead. '
  'Speaking window 1.50 to 4.32: firmly and matter-of-factly she says into the headset microphone in Polish {Daj mi pół '
  'godziny. Sprawdzę obciążenie na odcinku.} - eyebrows slightly up on the first sentence, a short pause with closed lips '
  'from 2.37 to 3.08, from 3.08 her eyes go to the monitor. 4.4-5.5 s a short breath out through the nose, lips closed. '
  '5.5-6.0 s with her RIGHT hand she presses a button on the headset; 6.0-7.5 s with BOTH hands she takes the headset off '
  'her head (bun and hair unchanged); 7.5-8.3 s she lowers it and lays it on the desk to the left in front of the keyboard, '
  'it touches the desk at 8.3 s; 8.3-9.0 s hands on the desk, she looks at the monitor. Her hands do not move to the '
  'headset before 5.5 s. ' + LIP + ROOM + ONE + SOLID},
 {'id': 'UJ7-04', 'duration_s': 4, 'ff': 'UJ7-04_start_v3.jpg',
  'body': 'Top-down detail of the desk, nearly vertical. ' + STATIC +
  'On the desk exactly as in the first frame: the headset lying on the left, the black smartphone in the middle, the beige '
  'phone face down in the upper left corner, the mouse on the right. Second by second: 0-0.2 s the black smartphone screen '
  'is dark; at 0.2 s its screen lights up with an incoming call screen (plain light background and one round icon, NO '
  'letters) and it starts to vibrate; 0.2-2.2 s it vibrates IN PLACE, it does not slide across the desk; 2.2-3.0 s ONE '
  'RIGHT hand enters from the lower right edge and picks up the phone (thumb on the screen); 3.0-4.0 s the hand lifts the '
  'phone up and out of the frame. The headset and the beige phone never move and never light up. Only ONE hand ever '
  'appears. No face, no body. ' + SOLID},
 {'id': 'UJ7-05', 'duration_s': 5, 'ff': 'UJ7-05_start_v4.jpg', 'speaks': True,
  'body': 'Close-up from the shoulders, three-quarter view, she looks LEFT. ' + STATIC + MARTA + PHONE +
  'No headset on her head. Second by second: 0-0.5 s still, lips closed; 0.5-1.3 s a smile starts in her eyes and in the '
  'corners of her mouth, her shoulders relax slightly; speaking window 1.50 to 3.19: softly and warmly, quieter than at '
  'work, she says into the phone in Polish {Hej. Co tam?} - "Hej" drawn out from 1.50 to 2.18, lips closed in the pause '
  '2.18-2.70, "Co tam?" 2.70-3.19 with eyebrows slightly up, small soft mouth movements; 3.19-5.0 she listens with a '
  'warm half-smile, lips closed, head tilted slightly towards the phone. ' + LIP + EMO + ROOM + ONE + SOLID},
 {'id': 'UJ7-06', 'duration_s': 7, 'ff': 'UJ7-06_start_v3.jpg',
  'body': 'Medium close-up from chest up, from the side-front, slightly higher. ' + MARTA + PHONE +
  'She LISTENS to her daughter on the phone. Second by second: 0-1.5 s she listens, eyebrows slightly raised (curious); '
  '1.5-3.4 s her eyes soften and leave the monitors, a half-smile, a tiny nod; 3.5-5.0 s she slowly swivels on her office '
  'chair about 30 degrees away from the monitors towards the camera - the whole chair and her torso turn IN PLACE, the '
  'chair does not roll away; the phone stays at her right ear; her LEFT hand drops to her knee; 5.0-7.0 s she sits still, '
  'looking ahead just to the left of the lens, curious half-smile. ' + STATIC + CLOSED + ROOM + ONE + SOLID},
 {'id': 'UJ7-07', 'duration_s': 5, 'ff': 'UJ7-07_start_v4.jpg', 'speaks': True,
  'body': 'Close-up of the face almost frontal, slightly from below. ' + STATIC + MARTA + PHONE +
  'Second by second: 0-1.2 s she listens, lips closed; 1.2 s her eyebrows go up, head slightly tilted; speaking window 1.50 '
  'to 2.66: briefly, with curiosity, she says in Polish {Tej w Zachęcie?}; 2.66-5.0 she listens with a half-smile, lips '
  'closed. ' + LIP + EMO + ROOM + ONE + SOLID},
 {'id': 'UJ7-08', 'duration_s': 10, 'ff': 'UJ7-08_start_v6.jpg',
  'body': 'Medium close-up from chest up, three-quarter view looking LEFT, slightly higher. ' + STATIC + MARTA + PHONE +
  'She LISTENS to her daughter on the phone; small but alive reactions. Second by second: at about 1.7 s a barely visible '
  'nod; 3.5-4.9 s her eyes narrow slightly, as if she pictures a painting; 5.4-6.5 s calm, a half-smile; 6.56-7.0 s the '
  'half-smile slowly fades; 7.0-7.4 s her eyes stop moving, breath held; 7.4-10.0 s she freezes: eyes fixed on one point, '
  'face still. ' + CLOSED + EMO + ROOM + ONE + SOLID},
 {'id': 'UJ7-09-10', 'duration_s': 8, 'ff': 'UJ7-09-10_start_v8.jpg', 'speaks': True,
  'body': 'Big close-up of the face, frontal, background fully out of focus. CAMERA LOCKED: no movement, no push-in, no zoom. '
  + MARTA + PHONE + 'Second by second: 0-4.0 s silence: she does not move, breath held, eyes fixed on one point, eyebrows '
  'relaxed, lips closed; ONE slow blink at about 2.5 s; 4.0-4.4 s a slow quiet breath in, her gaze comes back from far '
  'away, inner ends of the eyebrows slightly up; speaking window 4.50 to 6.16: quietly, lower and closer, with SMALL lip '
  'movements, she says into the phone in Polish {I co? Przypomina?} - "I co?" 4.50-4.91, lips closed in the pause '
  '4.91-5.48, "Przypomina?" 5.48-6.16 with a barely visible sad (not happy) half-smile; 6.16-8.0 she waits, lips '
  'closed. ' + LIP + EMO + ONE + SOLID},
 {'id': 'UJ7-11', 'duration_s': 9, 'ff': 'UJ7-11_start_v5.jpg',
  'body': 'Medium close-up from chest up, three-quarter view looking LEFT, level. ' + STATIC + MARTA + PHONE +
  'She LISTENS to her daughter on the phone, focused. Second by second: 1.5-3.5 s she listens, the half-smile disappears; '
  'at about 3.0 s a barely visible swallow; 3.5-4.3 s still; at 4.35 s her eyes come back to the here and now; at about '
  '5.0 s the inner ends of her eyebrows go slightly up and together (caught off guard); 5.3-5.8 s her eyes drop for half '
  'a second, 5.8-6.3 s they come back ahead, her jaw sets; the fingers of her right hand tighten slightly on the phone; '
  '6.3-9.0 s composed, still. ' + CLOSED + EMO + ROOM + ONE + SOLID},
 {'id': 'UJ7-12', 'duration_s': 9, 'ff': 'UJ7-12_start_v4.jpg', 'speaks': True,
  'body': 'Close-up from the shoulders, three-quarter view looking LEFT, level. ' + STATIC + MARTA +
  'The black smartphone is in her RIGHT hand at her RIGHT ear (the far side from the camera, exactly as in the first '
  'frame) until 6.5 s; it never changes hand; her hand never covers her mouth. Second by second: 0-1.4 s she looks ahead, '
  'small breath in at 1.1 s; speaking window 1.50 to 5.48: quietly, warmly, closing the conversation, small lip movements, '
  'she says into the phone in Polish {Tak. Idź oglądać wystawę. Dobranoc kochanie.} - "Tak." 1.50-2.04, lips closed '
  '2.04-2.44, "Idź oglądać wystawę." 2.44-3.69 with a light reassuring smile, lips closed in the pause 3.69-4.44 (the '
  'smile weakens), "Dobranoc kochanie" 4.44-5.48 slower, her eyelids lower a little on the last word; 5.5-6.5 s lips '
  'closed, the mask drops, the smile fades; 6.5-7.3 s with her RIGHT hand she lowers the phone from her ear to chest '
  'height, screen towards her; 7.3-8.0 s her right thumb touches the screen (ends the call); 8.0-9.0 s she holds the '
  'phone at her chest, empty face, eyes ahead. She does NOT lower the phone before 6.5 s. ' + LIP + EMO + ROOM + ONE + SOLID},
 {'id': 'UJ7-13', 'duration_s': 4, 'ff': 'UJ7-13_start_v3.jpg',
  'body': 'Medium shot from the waist up, almost frontal, slightly higher. CAMERA LOCKED: no movement. ' + MARTA +
  'The black smartphone stays in her hand at chest height exactly as in the first frame. Second by second: 0-2.0 s she '
  'looks ahead at one point, still; at about 2.0 s a small swallow; 2.5-3.8 s a slow breath in and out, shoulders rise '
  'and fall; 3.8-4.0 s still; eyes dry. ' + CLOSED + EMO + ROOM + ONE + SOLID},
 {'id': 'UJ7-14', 'duration_s': 5, 'ff': 'UJ7-14_start_v3.jpg',
  'body': 'Top-down detail of the desk, nearly vertical, the same desk as in the first frame. ' + STATIC +
  'Second by second: 0-1.0 s ONE RIGHT hand enters from the lower right edge holding the black smartphone and lays it '
  'SCREEN DOWN on the empty spot in the middle of the desk, touching the desk at 0.8 s; 1.0-1.6 s the same hand picks up '
  'the beige phone from the upper left corner and turns it screen up, lifting it above the desk; 1.6-2.2 s the LEFT hand '
  'enters from below, the beige phone is held with both hands above the desk, a thumb unlocks it; 2.2-4.2 s both thumbs '
  'type a short message calmly, a short hesitation of the thumbs at about 3.8 s; 4.2-4.5 s a thumb taps send; 4.5-5.0 s '
  'the phone is held still in both hands. The phone screen is blurred and unreadable. The headset lies still on the left. '
  'Only Marta\'s two hands, no face. Exactly TWO smartphones in the whole clip. ' + SOLID},
 {'id': 'UJ7-15', 'duration_s': 5, 'ff': 'UJ7-15_start_v3.jpg',
  'body': 'Wider medium shot from the side-front: the chair and the desk with the monitors are visible. The camera may pull '
  'back VERY slowly, without changing the framing type. ' + MARTA +
  'She sits turned away from the monitors holding the beige phone in both hands at chest height; the headset and the '
  'black smartphone lie on the desk and stay there. Second by second: 0-1.0 s she looks down at the phone; 1.0-2.0 s with '
  'her RIGHT hand she slides the beige phone into the right pocket of her jacket (the phone stays in the pocket, it does '
  'not vanish), her left hand drops to the desk; 2.0-3.2 s she swivels on her chair back to face the monitors (to the '
  'left of the frame), the chair turns IN PLACE; 3.2 s both hands on the keyboard, she straightens her back; from 3.5 s '
  'she types calmly; her eyes regain professional focus. She does NOT put the headset back on. ' + CLOSED + ROOM + ONE + SOLID},
]

out = []
for c in clips:
    out.append({'model': 'dreamina-seedance-2-5-flash-261115', 'style': 'ANIME', 'resolution': '480p', 'ratio': 'adaptive',
                'return_last_frame': False, 'watermark': False, 'id': c['id'],
                'scene': f"Scena 06, ujecie {c['id']} (KARTY_UJEC_scena5.md po korekcie E0)", 'duration_s': c['duration_s'],
                'generate_audio': bool(c.get('speaks')),
                'prompt_en': {'ANIME': STYLE + FIRST + c['body'] + ' ' + END},
                'first_frame': K + c['ff']})
for o in out:
    assert os.path.exists(os.path.join(H, o['first_frame'])), o['first_frame']
json.dump({'version': 1, 'project': 'ZERO', 'comment': 'Scena 06 (PSE popoludnie, Marta i Karolina): zbuduj_spec_S6.py z '
           'KARTY_UJEC_scena5.md po korekcie ETAP 0 (ECHO-180)', 'clips': out},
          open(os.path.join(H, 'spec_S6_flash480.json'), 'w'), ensure_ascii=False, indent=1)
print(len(out), 'klipow,', sum(c['duration_s'] for c in out), 's')
