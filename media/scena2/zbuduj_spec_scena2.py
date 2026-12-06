#!/usr/bin/env python3
"""Buduje media/scena2/spec_scena2_flash480.json z kart ujec (docs/produkcja/wideo/KARTY_UJEC_sceny_2.md).
Wersja 3 (ECHO-103): mapa Polski na referencjach (M02_PSE_SALA_PL_*), os akcji (Tomek zawsze z LEWEJ kadru,
Marta z PRAWEJ), jawne przypisanie glosow, zapas 1 s przed pierwsza kwestia (przycinany w montazu),
szafa z referencji 'glowny', ciaglosc rekwizytow (plecak, kawa, tablet, raport), stroj zgodny z referencja."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
P = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background. '
     'Interior of the large modern power-grid control room (PSE national dispatch centre) in Warsaw, Poland, an ordinary '
     'Wednesday morning, desks with monitors, a few operators working quietly in the background (none of them looks like '
     'Marta or Tomek), a huge wall screen showing a calm GREEN power-grid map of POLAND (the outline of Poland, never Japan, '
     'never islands, no text), it stays green and calm the whole time. The location image shows the exact room from this '
     'camera side: keep EXACTLY the same architecture, desks, monitors, windows, ceiling, glass door and wall screen, do not '
     'invent other rooms. SCREEN DIRECTION: Tomek is always on the LEFT side of the frame and looks to the right; Marta is '
     'always on the RIGHT side of the frame and looks to the left (when they face each other). ')
MT = ('Marta (about 38, exactly as in her reference image: dark brown hair loosely tied back, dark charcoal zip-up jacket, '
      'dark top) ')
TM = 'Tomek (about 35, exactly as in his reference image: light blue shirt with rolled-up sleeves, dark trousers) '
LIP = ('LIP-SYNC RULE: a person\'s mouth moves ONLY inside the speaking windows given above, the movement starts at the '
       'window start and stops at the window end; before and after the window the mouth is closed and still; the line is '
       'spoken at a calm natural pace so that it fills exactly its window, never shorter and never longer. The listener '
       'keeps the mouth closed. Dialogue in Polish. ')
SIL = 'Nobody speaks, all mouths stay closed. '
END = 'No cut inside the clip. No background music, no on-screen text, no readable letters on screens or papers, no logos.'
R = '../referencje/'
M, T = R + 'postacie/MARTA_38_glowny.jpg', R + 'postacie/TOMEK_35_glowny.jpg'
ML, TR = R + 'postacie/MARTA_38_3_4_lewo.jpg', R + 'postacie/TOMEK_35_3_4_prawo.jpg'
L = lambda v: R + 'miejsca/M02_PSE_SALA_PL_' + v + '.jpg'
AM, AT = 'ref_audio/marta_ref.mp3', 'ref_audio/tomek_ref.mp3'
# (id, czas w scenie, zapas_s, generowane_s, obrazy, glosy, opis)
S = [
 ('S2-A', '0-10.0', 0, 10, [M, T, L('glowny')], [],
  MT + 'is Image 1, ' + TM + 'is Image 2. Opening WIDE shot: the camera starts high above the desks and slowly descends '
  'and pushes in toward the room during the whole clip, the green map of Poland on the wall screen clearly visible. '
  'Tomek stands at the left among the desks holding a few printed pages. The glass door on the RIGHT side of the room is '
  'CLOSED at the start. DOOR ACTION (must be clearly visible): at about 5.5 s Marta appears behind the closed glass door, '
  'carrying a takeaway coffee cup in her right hand and a tablet in her left hand, a small backpack on one shoulder; at '
  'about 6.0 s she pushes the door handle with her left elbow and OPENS the glass door; she walks in SLOWLY, calmly, '
  'already glancing at the tablet; at about 7.5 s she turns and CLOSES the glass door behind her with her elbow, the door '
  'is fully shut again by 8.0 s; then she walks slowly into the room. At about 9 s Tomek turns his head toward her. '
  'She never runs. ' + SIL),
 ('S2-B', '10.0-14.17', 0, 5, [T, TR, L('widok_W')], [AT],
  TM + 'is Image 1 and Image 2. MEDIUM CLOSE-UP of Tomek standing by the desks on the LEFT third of the frame, camera '
  'slightly below his eye level, slow gentle push-in during the whole clip, the green wall screen out of focus behind '
  'him. He looks to the RIGHT toward Marta (off-screen) and nods once at 0.2 s. Timeline: from 0 to 0.50 nobody speaks. '
  'Speaking window 0.50 to 3.97 Tomek (voice of Audio 1), casual and friendly, says {Dobry. Rogowiec znowu dał znać o '
  'sobie.} From 3.97 to the end his mouth is closed, he keeps looking to the right. ' + LIP),
 ('S2-C', '14.17-18.62', 1.0, 6, [M, ML, L('widok_N')], [AM],
  MT + 'is Image 1 and Image 2. MEDIUM SHOT of Marta on the RIGHT side of the frame at her desk, seen from the front '
  'left; the camera slowly pushes in from medium shot to medium close-up. START STATE: Marta stands right next to her '
  'own office chair (the chair is pulled out from the desk and stays in place, it does not roll), takeaway coffee cup in '
  'her RIGHT hand, tablet in her LEFT hand, small backpack on her right shoulder. STAGING second by second: 0.0-0.4 s '
  'she puts the coffee cup down on the desk with her right hand; 0.4-0.9 s she slips the backpack off her shoulder with '
  'the right hand and hangs it on the back of the chair; 0.9-1.6 s she sits down calmly on that chair, tablet held in '
  'both hands in front of her; from 1.6 s to the end she sits still, eyes on the tablet, coffee on the desk, backpack on '
  'the chair back. Her eyes stay on the tablet the whole time. Timeline: from 0 to 1.20 nobody speaks, mouth closed. '
  'Speaking window 1.20 to 5.25 Marta (voice of Audio 1), calm and matter-of-fact, not looking up from the tablet, says '
  '{Wiem. Widziałam wieczorem. Mamy Marcina na miejscu?} From 5.25 to the end her mouth is closed. ' + LIP + 'NEVER: no door of any kind is opened or closed in this clip, nobody runs, nobody enters or leaves the frame unless written above, no props appear or disappear, no extra hands. '
),
 ('S2-D', '18.62-23.3', 1.0, 6, [T, M, L('widok_E')], [AT],
  TM + 'is Image 1, ' + MT + 'is Image 2. TWO-SHOT from the side: Tomek stands on the LEFT next to the desk holding a '
  'few printed pages, Marta sits on the RIGHT on her office chair at her desk looking at her tablet held in both hands '
  '(coffee cup on the desk, her backpack hanging on the back of the empty office chair right next to her, as in the previous shot); slow lateral camera dolly along the desk, '
  'sunlight from the big windows behind. Both stay in place the whole clip (nobody stands up, nobody walks). Timeline: '
  'from 0 to 1.20 nobody speaks. Speaking window 1.20 to 2.51 Tomek (voice of Audio 1; Marta does NOT speak in this '
  'clip), short, says {Od siódmej.} After that nobody speaks; at about 3.5 s Marta nods slightly without looking up; '
  'both mouths closed until the end. ' + LIP + 'NEVER: no door of any kind is opened or closed in this clip, nobody runs, nobody enters or leaves the frame unless written above, no props appear or disappear, no extra hands. '
),
 ('S2-E', '23.3-26.1', 1.0, 4, [M, ML, L('widok_W')], [AM],
  MT + 'is Image 1 and Image 2. CLOSE-UP of Marta\'s face, three-quarter from the left, on the RIGHT of the frame, '
  'seated, soft light of the monitor on her face, very slow push-in. STAGING: 0-0.9 s eyes down on the tablet; at 0.9 s '
  'she raises her eyes and looks to the LEFT toward Tomek (off-screen) and keeps looking at him while speaking; after '
  'the line she lowers her eyes back to the tablet. Timeline: from 0 to 1.20 nobody speaks. Speaking window 1.20 to '
  '3.31 Marta (voice of Audio 1) says {To czekamy na raport. Co innego?} From 3.31 to the end her mouth is closed. ' + LIP + 'NEVER: no door of any kind is opened or closed in this clip, nobody runs, nobody enters or leaves the frame unless written above, no props appear or disappear, no extra hands. '
),
 ('S2-F', '26.1-29.2', 1.0, 5, [T, TR, L('widok_N')], [AT],
  TM + 'is Image 1 and Image 2. MEDIUM SHOT of Tomek from a low angle (camera at desk height, looking slightly up), '
  'Tomek standing on the LEFT of the frame looking to the RIGHT, holding a few printed pages in one hand, the green wall '
  'screen with the map of Poland and the ceiling behind him; static camera. STAGING: 0-1.2 s still, looking right; at '
  'about 1.1 s a light shrug and a small smile; he does not walk. The map stays GREEN the whole time. Timeline: from 0 '
  'to 1.23 nobody speaks. Speaking window 1.23 to 3.63 Tomek (voice of Audio 1), relaxed, says {Nic pilnego. Normalna '
  'środa.} From 3.63 to the end his mouth is closed. ' + LIP + 'NEVER: no door of any kind is opened or closed in this clip, nobody runs, nobody enters or leaves the frame unless written above, no props appear or disappear, no extra hands. '
),
 ('S2-G', '29.2-34.0', 0, 5, [M, L('glowny')], [],
  'INSERT, top-down close shot of Marta\'s desk: a few printed reports, her takeaway coffee cup, her tablet lying on '
  'the desk, and between them a flat YELLOW HARDCOVER FOLDER lying flat, half covered by papers. START STATE: only the '
  'desk and these objects, no hands. STAGING: 0-3.5 s slow push-in toward the yellow folder, nothing moves; at 3.5 s '
  'ONE hand of Marta (Image 1, dark charcoal jacket sleeve) enters from the RIGHT edge; 3.5-4.2 s it slides the papers '
  'aside; 4.2-5.0 s it picks up the yellow folder and lifts it slightly. Coffee cup and tablet stay where they are. The '
  'folder has no text, no label. Only one hand in the frame. ' + SIL
),
 ('S2-H', '34.0-38.7', 0, 5, [M, T, L('glowny')], [],
  MT + 'is Image 1, ' + TM + 'is Image 2. MEDIUM SHOT, the camera follows Marta from the side (tracking shot). The tall '
  'grey metal cabinet by the wall is exactly the one from the location image; it has ONE hinged door that is CLOSED at '
  'the start. START STATE: Marta stands by her desk, without the backpack, holding the yellow hardcover folder in her '
  'RIGHT hand. STAGING second by second: 0-0.9 s she walks calmly (not fast) to the cabinet; 0.9-1.5 s with her LEFT '
  'hand she pulls the cabinet door OPEN (it swings open toward her); 1.5-2.4 s she puts the yellow folder on a shelf '
  'inside; 2.4-3.6 s she pushes the cabinet door CLOSED with her left hand, the door is fully shut at 3.6 s and stays '
  'shut; at about 4.0 s Tomek steps into the frame from the LEFT and hands her a few printed pages (a report); she takes '
  'them with her right hand at 4.4 s with a short nod. Nobody speaks, all mouths stay closed. No other door is opened. ' + SIL
),
 ('S2-I', '38.7-46.3', 1.0, 9, [M, T, L('widok_S')], [AM],
  MT + 'is Image 1, ' + TM + 'is Image 2. Near the glass exit door of the control room; the glass door stays CLOSED for '
  'the whole clip and nobody touches it, nobody goes through it. START STATE: Tomek stands by the closed glass door on '
  'the LEFT with empty hands; Marta walks toward him from the right holding the printed report in her right hand (no '
  'backpack, no tablet, no coffee). STAGING: 0-1.0 s Marta walks slowly toward Tomek; at 1.0 s she stops beside him, on '
  'the RIGHT, and turns her head to him; the camera settles into a MEDIUM TWO-SHOT FROM THE SIDE: Tomek on the LEFT, '
  'Marta on the RIGHT, facing each other, both visible from the knees up; both then stand still. EXACTLY TWO people in '
  'the foreground (Tomek and Marta, each appears ONCE); nobody close to the camera, no shoulder or head in the '
  'foreground, no third person near them; operators only far in the background, small. Timeline: from 0 to 1.30 nobody speaks. '
  'Speaking window 1.30 to 8.01 Marta (voice of Audio 1), casually, as if in passing, says {Słuchaj — ta koleżanka Agi '
  'Bryk ze studiów, Marta, ma na imię jak ja, dzwoniła ostatnio?} Tomek listens with his mouth closed the whole time, '
  'slightly puzzled. From 8.01 to the end both mouths closed. ' + LIP
),
 ('S2-J', '46.3-51.2', 1.0, 6, [T, M, L('widok_S')], [AT, AM],
  TM + 'is Image 1, ' + MT + 'is Image 2. By the glass exit door: MEDIUM CLOSE TWO-SHOT FROM THE SIDE, a bit closer than '
  'the previous shot, static camera: Tomek on the LEFT, Marta on the RIGHT, facing each other. EXACTLY TWO people in '
  'the foreground (each appears ONCE); nobody close to the camera, no shoulder or head in the foreground. The glass exit door '
  'stays CLOSED for the whole clip, nobody touches it and nobody goes through it. Marta holds the printed report. '
  'Timeline: from 0 to 1.18 nobody speaks. Speaking window 1.18 to 1.90 Tomek (Image 1, voice of Audio 1), not '
  'understanding, says {Co?} Speaking window 2.57 to 5.37 Marta (Image 2, voice of Audio 2), waving it off with a small '
  'smile, says {Nieważne, za dużo na głowie. Idę do sali.} STAGING: at about 5.0 s she starts to turn away; at about 5.6 '
  's she walks calmly (not fast) out of the frame to the RIGHT, back INTO the control room (NOT through the door); Tomek '
  'stays by the closed door alone, mouth closed, until the end. ' + LIP
),
 ('S2-L', '51.2-61.0', 0, 10, [], [],
  # v3: tryb klatek (pierwsza + ostatnia), kamera statyczna; v1/v2 przechodzily przez biurka (odrzucone/)
  'The first frame and the last frame are given as images: keep EXACTLY that room, camera and furniture. STATIC CAMERA: '
  'the camera does not move, zoom or pan at all. START (first frame): Marta (dark brown hair tied back, dark charcoal '
  'zip-up jacket) stands on the free floor on the right, just inside the glass door, holding the printed report; her own '
  'office chair is empty and pushed in under the desk at the right end of the front desk row, to her left; her black '
  'backpack hangs on the back of the neighbouring chair just to the right of hers, exactly as in the first frame. STAGING second by second: 0-4.0 s she walks slowly and calmly (not fast) to the LEFT, a few '
  'steps on the empty floor in FRONT of the desk row (the camera side of the desks), straight toward her chair, passing '
  'behind the empty chair in the right foreground; 4.0-5.0 s she stops behind her chair and pulls it out from under the '
  'desk with her right hand; 5.0-6.0 s she sits down on it; 6.0-10 s she puts the report on the desk and works at her '
  'monitors, seated, exactly as in the last frame. PHYSICAL RULE: desks and chairs are solid; she walks only on free '
  'floor; her body and legs NEVER pass through, overlap or clip into any desk, chair or monitor; she never goes behind '
  'or between the desks of the row; no furniture moves except her own chair. Nobody else walks, no door opens. ' + SIL
),
]
clips = []
for cid, czas, zapas, dur, imgs, aud, body in S:
    c = {'model': 'dreamina-seedance-2-5-flash-261115', 'style': 'ANIME', 'resolution': '480p', 'ratio': '16:9',
         'return_last_frame': False, 'watermark': False, 'id': cid,
         'scene': f'Scena 02, ujecie {cid[3:]} ({czas} s w scenie; w montazu pominac pierwsze {zapas} s klipu)',
         'duration_s': dur, 'generate_audio': bool(aud), 'prompt_en': {'ANIME': P + body + END},
         'references': {'images': imgs}}
    if cid == 'S2-L':  # tryb klatek: bez referencji obrazow, ratio adaptive
        c.pop('references'); c['ratio'] = 'adaptive'; c['prompt_en'] = {'ANIME': P.split(' The location image')[0] + ' ' + body + END}
        c['first_frame'] = 'klatki/S2-L_v3_pierwsza_klatka.jpg'; c['last_frame'] = 'klatki/S2-L_v3_ostatnia_klatka.jpg'
    if aud:
        c['references']['audio'] = aud
    clips.append(c)
json.dump({'version': 1, 'project': 'ZERO',
           'comment': 'Scena 02 v3 (ECHO-103): zbudowane przez zbuduj_spec_scena2.py z kart ujec KARTY_UJEC_sceny_2.md. '
                      'Czas lokalny = czas sceny - start ujecia + zapas.', 'clips': clips},
          open(os.path.join(H, 'spec_scena2_flash480.json'), 'w'), indent=1, ensure_ascii=False)
print('ok', len(clips))
