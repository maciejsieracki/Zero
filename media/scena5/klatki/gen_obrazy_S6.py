#!/usr/bin/env python3
"""Klatki startowe SCENY 6 (dawniej scena 5; Centrum PSE, popoludnie, tylko Marta), Seedream 5.5 (edycja z obrazami wejsciowymi).
Karty: docs/produkcja/wideo/KARTY_UJEC_scena5.md (UJ7-01...UJ7-15, UJ7-09/10 jako jedno ujecie).
Uzycie (z katalogu media/scena5): ARK_API_KEY=proxy-injected python3 -I klatki/gen_obrazy_S6.py ID [ID...]
Kazdy obraz: klatki/<ID>.jpg + klatki/<ID>.meta.json (prompt, wejscia, usage); kazde wywolanie dopisywane do
klatki/S6_koszt_log.json (ok. 0,04 USD za obraz). Limit wlasciciela: 1,00 USD lacznie -> skrypt odmawia po 25 obrazach."""
import base64, json, os, sys, time, urllib.request, urllib.error
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
# runda 1: limit 1,00 USD (wydano 0,60); runda poprawek v2 (ECHO-155): limit 0,60 USD -> lacznie 1,20 USD
# runda v3 (ECHO-158): 3 klatki (UJ7-04, UJ7-14, UJ7-12) x 0,04 = 0,12 USD; wydano 1,08 -> limit lacznie 1,20 USD (ECHO-158)
# runda v4 pelna sala (ECHO-160): 13 klatek x 0,04 = 0,52 USD; wydano 1,20 -> limit lacznie 1,72 USD (ECHO-160)
# ECHO-164 Q01: ponowne wygenerowanie 3 NIEUDANYCH klatek pelnej sali (UJ7-05, UJ7-06, UJ7-09-10) x 0,04 = 0,12 USD;
# wydano 1,72; zgoda maks. 0,16 -> limit lacznie 1,88 USD (ECHO-164 Q01)
USD_ZA_OBRAZ, LIMIT_USD = 0.04, 1.88
LOG = 'klatki/S6_koszt_log.json'
P, M, K = '../referencje/postacie/', '../referencje/miejsca/', 'klatki/'
SALA_POP = M + 'M02_PSE_SALA_PL_popoludnie.jpg'
SALA_E = M + 'M02_PSE_SALA_PL_widok_E.jpg'
GL, L34, PROF, TYL = (P + 'MARTA_38_glowny.jpg', P + 'MARTA_38_3_4_lewo.jpg', P + 'MARTA_38_profil_lewo.jpg',
                      P + 'MARTA_38_tyl.jpg')
SC3_BIURKO = K + 'S6_ref_sc3_marta_przy_biurku.jpg'      # klatka 24 s z E01_SCENA02 (Marta przy biurku, juz w filmie)
SC3_TWARZ = K + 'S6_ref_sc3_marta_zblizenie.jpg'         # klatka 26 s z E01_SCENA02 (zblizenie Marty, juz w filmie)
STAN = K + 'S6-stanowisko_ref.jpg'

ANIME = ('Modern Japanese anime style, clean line art, soft cel shading, detailed hand-painted anime background, the same style '
         'as the input images. Present day, afternoon: cool working light of the control room plus warm streaks of afternoon '
         'sunlight from the large windows, exactly like the room input image. No text, letters, numbers, logos or captions '
         'anywhere: monitors show only soft abstract blurred shapes and curves, phone screens show nothing readable. ')
MAPA = ('The big wall screen far in the background shows a calm GREEN map of Poland with thin white grid lines (no red, no '
        'orange). ')
MARTA = ('Marta (38, the same woman as in the Marta input images, same face): dark brown hair pinned up in a low loose bun with a '
         'few loose strands framing the face, brown eyes, a dark graphite loose zip-up jacket with a stand-up collar over a '
         'dark T-shirt, dark straight trousers. Her mouth is CLOSED, lips together. ')
HEADSET = ('She wears a black over-ear headset with a thin black boom microphone on her RIGHT side (the side of her face farther '
           'from the camera); the microphone tip ends near the right corner of her mouth and does NOT cover her lips. ')
BEZ_SL = 'She does NOT wear a headset now (it lies on the desk, out of frame). '
TEL_UCHO = ('She holds a black smartphone in her RIGHT hand against her RIGHT ear (the ear farther from the camera): only her '
            'fingers and the edge of the phone are visible behind her cheek; her mouth and the cheek near the camera are fully '
            'visible, not covered by the hand or the phone. ')
OBROT = ('She sits on her swivel chair turned about 30 degrees away from the monitors, towards the camera; she looks ahead, just '
         'past the camera on the LEFT side of the lens (not into the lens). ')
ZASADY = ('EXACTLY ONE person in the image (Marta), she appears only once; nobody close to the camera, no shoulder or head in '
          'the foreground. Her hands are anatomically correct with five fingers. The chair, desk, keyboard and phones are solid. ')
TLO_E = ('Background, softly out of focus: the same dispatch room as the room input image (view towards the large windows with '
         'warm afternoon sun, rows of operator desks with monitors, ceiling cable trays), the edge of the big wall screen with '
         'the green map of Poland at the far LEFT. Nobody else in the background near her. ')

J = {
 # ---- referencja stanowiska (sek. 5 pkt 2) ----
 'S6-stanowisko_ref': ([SALA_E, SALA_POP, SC3_BIURKO], '1708x960',
   'An empty operator workstation in the same power-grid dispatch control room as Image 1 and Image 2, seen from the front-left '
   'side at seated eye height, close view, the same kind of desk and camera angle as Image 3 but WITHOUT any person. The desk '
   'stands in the RIGHT half of the frame, its long side running from the left edge towards the right. On the desk: two '
   'monitors on the left part of the desk, their screens angled towards the operator seat on the right (left monitor: soft '
   'abstract overview shapes; right monitor: one abstract load curve, no labels, no numbers); a black keyboard in front of the '
   'seat, a black mouse to the right of the keyboard; a black smartphone lying SCREEN-UP (dark screen) on the desk to the RIGHT '
   'of the keyboard; a smartphone in a LIGHT BEIGE case lying SCREEN-DOWN to the LEFT of the keyboard; a black desk landline '
   'telephone standing in the back-left corner of the desk. An empty black swivel office chair on wheels in front of the desk, '
   'pushed slightly back, nobody on it. Behind, out of focus: the large windows with warm afternoon sunlight, more desk rows, '
   'and at the far LEFT the big wall screen. ' + MAPA + 'NO people anywhere in the image. ' + ANIME),

 # ---- UJ7-01: plan ogolny od szklanych drzwi ----
 'UJ7-01_start': ([SALA_POP, TYL, GL], '1708x960',
   'Keep EXACTLY the room, camera position, lens, framing and light of Image 1 (wide shot of the dispatch room from the height '
   'of a standing person, from the glass doors; the big wall screen in the middle of the far wall, the windows on the right, '
   'the CLOSED glass door at the right edge of the foreground). Add people: the room is almost full - operators sit at nearly '
   'every desk, small and softly out of focus in the depth, all of them with short hair or light shirts, none of them in a dark '
   'jacket, none with a bun, all calmly working, nobody standing or walking. Marta sits at a desk in the middle distance in the '
   'RIGHT half of the frame, seen from behind in three-quarter view (like Image 2), facing her two monitors and the wall '
   'screen, her right hand on the mouse, looking at her LEFT monitor; the desks right next to her are empty. ' + MARTA +
   'She wears a black over-ear headset (seen from behind: the headband over her hair, the ear cups on both ears). ' + MAPA +
   'Only ONE Marta; the glass door stays closed; nobody near the camera. ' + ANIME),

 # ---- UJ7-02: plan sredni od pasa, z przodu-lewej ----
 'UJ7-02_start': ([SALA_E, GL, L34, PROF, STAN], '1708x960',
   'Medium shot (from the waist up) of Marta seated at her workstation (the same desk, monitors, keyboard, phones and chair '
   'as Image 5), camera at seated eye level from her front-left, horizontal, static. Marta is in the RIGHT half of the frame, '
   'in three-quarter profile, looking to the LEFT of the frame at her right-hand monitor (the monitors are at the left part of '
   'the frame, screens angled towards her). ' + MARTA + HEADSET + 'Her right hand rests on the mouse, her left hand lies flat '
   'on the desk. Calm, focused, listening. On the desk: the black smartphone screen-up right of the keyboard, the beige-case '
   'phone screen-down left of the keyboard, the black landline in the back-left corner. ' + TLO_E + ZASADY + ANIME),

 # ---- UJ7-03: plan zblizony od piersi, bardziej z przodu, lekko z dolu ----
 'UJ7-03_start': ([SALA_E, GL, L34, SC3_TWARZ, STAN], '1708x960',
   'Medium close-up (from the chest up) of Marta at her workstation, camera more frontal than a side view and slightly LOW, '
   'looking a little up at her, static. Marta is in the RIGHT half of the frame, her face in three-quarter view turned to the '
   'LEFT of the frame, eyes on her right-hand monitor (only the edge of a monitor visible at the left of the frame). ' + MARTA +
   HEADSET + 'Both hands rest on the keyboard at the bottom edge of the frame. Calm, still, focused. ' + TLO_E + ZASADY + ANIME),

 # ---- UJ7-04: detal blatu z gory ----
 'UJ7-04_start': ([STAN], '1708x960',
   'Top-down detail shot of the desk surface of the workstation in the input image, camera almost vertical, looking straight '
   'down, static. In the frame: the lower edge of the black keyboard along the TOP edge of the frame; a black smartphone lying '
   'SCREEN-UP in the centre-right of the frame, its screen completely dark black (switched off); a black over-ear headset with a '
   'thin boom microphone lying on the desk on the LEFT; the smartphone in the light beige case lying SCREEN-DOWN in the top-left '
   'corner. Matte dark grey desk surface with a soft warm streak of afternoon sunlight. NO desk landline telephone, NO hands, '
   'NO people, nothing else on the desk. ' + ANIME),

 # ---- UJ7-05: zblizenie od ramion, 3/4 w lewo ----
 'UJ7-05_start': ([SALA_E, GL, L34, SC3_TWARZ, STAN], '1708x960',
   'Close-up (from the shoulders up) of Marta at her workstation, camera at eye level, static, three-quarter view. Marta is in '
   'the RIGHT half of the frame, facing her monitors, looking to the LEFT of the frame. ' + MARTA + BEZ_SL + TEL_UCHO +
   'Soft, calm face, about to smile, mouth closed. ' + TLO_E + ZASADY + ANIME),

 # ---- UJ7-06: plan zblizony od piersi, z boku-przodu, troche wyzej ----
 'UJ7-06_start': ([SALA_E, GL, L34, SC3_BIURKO, STAN], '1708x960',
   'Medium close-up (from the chest up) of Marta at her workstation, camera from her front-side, a little HIGHER than eye level, '
   'static. Marta is in the RIGHT half of the frame, in three-quarter view, still facing her monitors, looking to the LEFT of the '
   'frame. ' + MARTA + BEZ_SL + TEL_UCHO + 'Her left hand rests on the desk. Listening with slightly raised eyebrows, mouth '
   'closed. Part of the desk and the edge of a monitor visible at the left. ' + TLO_E + ZASADY + ANIME),

 # ---- UJ7-07: zblizenie twarzy prawie en face, z lekko nizszej pozycji ----
 'UJ7-07_start': ([SALA_E, GL, L34, SC3_TWARZ], '1708x960',
   'Close-up of Marta\'s face and shoulders, almost frontal (very slightly from the left), camera a little LOWER than her eyes, '
   'static. Marta is in the RIGHT half of the frame. ' + OBROT + MARTA + BEZ_SL + TEL_UCHO +
   'Listening, a faint soft half-smile with the mouth closed. ' + TLO_E + ZASADY + ANIME),

 # ---- UJ7-08: plan zblizony od piersi, 3/4 w lewo, z lekko wyzszej pozycji ----
 'UJ7-08_start': ([SALA_E, GL, L34, SC3_BIURKO, STAN], '1708x960',
   'Medium close-up (from the chest up) of Marta, three-quarter view turned to the LEFT of the frame, camera slightly HIGHER '
   'than her eyes, static. Marta is in the RIGHT half of the frame. ' + OBROT + MARTA + BEZ_SL + TEL_UCHO +
   'Her left hand rests on her knee, out of frame. Calm listening face with a faint half-smile, mouth closed. ' + TLO_E +
   ZASADY + ANIME),

 # ---- UJ7-09/10: duze zblizenie, en face ----
 'UJ7-09-10_start': ([SALA_E, GL, SC3_TWARZ], '1708x960',
   'Extreme close-up of Marta\'s face (from the chin to the forehead with a little margin), frontal (en face), camera locked, '
   'static. Her face is in the RIGHT half of the frame; the left half is the completely out-of-focus room (soft warm and cool '
   'blurred light, no people). ' + MARTA + BEZ_SL + 'A black smartphone is held to her RIGHT ear: only the edge of the phone '
   'and two fingertips are visible behind her cheek at the frame edge; her mouth fully visible. Still face, eyes fixed on one '
   'point just left of the lens, relaxed eyebrows, holding her breath, mouth closed, no tears. EXACTLY ONE person. ' + ANIME),

 # ---- UJ7-11: plan zblizony od piersi, 3/4 w lewo, poziomo ----
 'UJ7-11_start': ([SALA_E, GL, L34, SC3_BIURKO, STAN], '1708x960',
   'Medium close-up (from the chest up) of Marta, three-quarter view turned to the LEFT of the frame, camera at eye level, '
   'horizontal, static. Marta is in the RIGHT half of the frame. ' + OBROT + MARTA + BEZ_SL + TEL_UCHO +
   'Focused, quiet eyes, neutral face, mouth closed. ' + TLO_E + ZASADY + ANIME),

 # ---- UJ7-12: zblizenie od ramion, 3/4 w lewo, poziomo ----
 'UJ7-12_start': ([SALA_E, GL, L34, SC3_TWARZ], '1708x960',
   'Close-up (from the shoulders up) of Marta, three-quarter view turned to the LEFT of the frame, camera at eye level, static. '
   'Marta is in the RIGHT half of the frame. ' + OBROT + MARTA + BEZ_SL + TEL_UCHO +
   'Looking ahead, calm, gentle, mouth closed. ' + TLO_E + ZASADY + ANIME),

 # ---- UJ7-13: plan sredni od pasa, prawie en face, z lekko wyzszej pozycji ----
 'UJ7-13_start': ([SALA_E, GL, L34, STAN], '1708x960',
   'Medium shot (from the waist up) of Marta seated on her swivel chair at her workstation, almost frontal, camera slightly '
   'HIGHER than her eyes, locked, static. Marta is in the RIGHT half of the frame. ' + OBROT + MARTA + BEZ_SL +
   'She holds the black smartphone in her RIGHT hand at chest height, the screen turned towards her (dark, nothing readable); '
   'her LEFT hand rests on her knee. Her gaze is fixed on one point ahead, still, mouth closed, no tears. The desk with the '
   'monitors at the left of the frame. ' + TLO_E + ZASADY + ANIME),

 # ---- UJ7-14: ten sam detal blatu, bez czarnego telefonu ----
 'UJ7-14_start': ([K + 'odrzucone/UJ7-04_start.jpg'], '1708x960',
   'Edit the image: keep EXACTLY the same top-down desk detail, camera, light, keyboard edge, headset on the left and the '
   'beige-case smartphone lying screen-down in the top-left corner. The ONLY change: the black smartphone in the centre-right '
   'is REMOVED - that place on the desk is now empty bare desk surface. No hands, no people, no new objects, no text. ' + ANIME),

 # ---- UJ7-15: plan sredni szeroki z boku-przodu ----
 'UJ7-15_start': ([SALA_E, GL, L34, SC3_BIURKO, STAN], '1708x960',
   'Medium-wide shot from Marta\'s front-side (like a wider version of a side medium shot): we see her whole swivel chair, the '
   'desk with the two monitors, keyboard and desk landline; camera at seated eye level, static. Marta sits in the RIGHT half of '
   'the frame; the monitors are at the left part of the frame and the big wall screen far in the depth at the LEFT. She sits '
   'turned about 30 degrees away from the monitors, towards the camera, and looks DOWN at a smartphone in a LIGHT BEIGE case '
   'that she holds in BOTH hands at chest height (screen towards her, nothing readable). ' + MARTA + 'She does NOT wear a '
   'headset: the black headset lies on the desk left of the keyboard; the black smartphone lies SCREEN-DOWN on the desk right of '
   'the keyboard; the black landline stands in the back-left corner of the desk. ' + MAPA + TLO_E + ZASADY + ANIME),
}

# ===== RUNDA POPRAWEK v2 (ECHO-155): OCENA_klatek_S6_runda1.md + DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md =====
# Rozstrzygniecia: mikrofon zostaje od strony KAMERY; jeden telefon stacjonarny przy PRAWYM monitorze; telefon przy uchu
# ekranem do policzka; kanon tla = UJ7-11 (jeden telebim z LEWEJ kadru, okna w glebi/z prawej); bez calego widok_E;
# strony opisywane w ukladzie KADRU. Telefon w PRAWEJ rece przy PRAWYM (dalszym) uchu jest POPRAWNY - nie zmieniac.
KAN = K + 'odrzucone/UJ7-11_start.jpg'   # oryginal przeniesiony do odrzucone/ po rundzie v2
TLO_KAN = ('The room background must match the LAST input image (UJ7-11): exactly ONE big wall screen with the green map of '
           'Poland, only at the far LEFT of the frame; behind Marta in the centre and on the RIGHT of the frame a row of large '
           'bright windows with warm afternoon light and blurred rows of desks; NO second map screen, no green glowing panel. ')
TEL_V2 = ('Keep the black phone exactly where it is: in her hand pressed to her ear on the LEFT side of her face in the frame '
          '(her right ear, the far side). Turn the phone so its SCREEN faces her cheek: the camera sees only the plain black back '
          'and edge of the phone, no screen, no home button. ')
NIE = 'Mouth closed, lips together, five fingers on each visible hand, no tears, no readable text anywhere. EXACTLY ONE person. '
J.update({
 'UJ7-02_start_v2': ([K + 'odrzucone/UJ7-02_start.jpg', GL, KAN], '1708x960',
   'Edit the FIRST image: keep Marta, her pose, face, headset (with the microphone boom exactly as it is, on the side facing '
   'the camera, ending beside the corner of her mouth, not covering the lips), hands, monitors, keyboard, desk telephone and '
   'light identical. 1) Move the black smartphone from the front edge of the desk to the far side of the keyboard, right '
   'next to the mouse (further into the desk, away from the camera), lying screen up, screen dark. The beige-case phone stays '
   'exactly where it is, face down. 2) Remove the glowing green panel in the glass wall at the right edge of the frame: only '
   'plain glass with blurred desks behind it. ' + NIE + ANIME),
 'UJ7-03_start_v2': ([K + 'odrzucone/UJ7-03_start.jpg', GL, KAN], '1708x960',
   'Edit the FIRST image: keep Marta, her face, headset (microphone boom stays exactly as it is, on the side facing the camera, '
   'not covering the lips), both hands, keyboard, desk telephone and light identical. Replace the big map screen behind her '
   '(the RIGHT half of the background) with a row of large bright windows with warm afternoon light and blurred rows of desks, '
   'like the room in the last input image. The ONLY map screen is the one partly visible at the far LEFT edge. ' + NIE + ANIME),
 'UJ7-04_start_v2': ([K + 'odrzucone/UJ7-04_start.jpg'], '1708x960',
   'Edit the image, top-down view of the front part of the desk, same light. Keep the black smartphone (screen up, dark), the '
   'black headset with its thin microphone boom on the LEFT and the beige-case phone lying face down in the top-left corner '
   'exactly where and how they are. 1) Remove BOTH monitors at the bottom of the frame: the plain matte grey desk surface '
   'continues down to the bottom edge; no monitors anywhere in the frame. 2) At the TOP of the frame only the lower strip of '
   'the black keyboard, and every keycap is completely BLANK: no letters, no numbers, no arrows, no symbols, no logos. 3) '
   'Replace the pale grey slab in the top-right corner with a black computer mouse on the bare desk. No hands, no people, no '
   'desk telephone, no text. ' + ANIME),
 'UJ7-05_start_v2': ([K + 'odrzucone/UJ7-05_start.jpg', GL, KAN], '1708x960',
   'Edit the FIRST image: keep Marta, her face and warm soft expression, her hand and the phone position identical, close-up, '
   'she is in the RIGHT half of the frame looking to the LEFT. Replace the map screen behind her head on the RIGHT of the '
   'background with blurred bright windows and blurred desks; the ONLY map screen is at the far LEFT edge. ' + TEL_V2 + TLO_KAN +
   'No headset on her head. ' + NIE + ANIME),
 'UJ7-07_start_v2': ([K + 'odrzucone/UJ7-07_start.jpg', GL, KAN], '1708x960',
   'Using the FIRST image (same Marta, same phone side and hand) and the second image for the frontal face: close-up of her '
   'face and shoulders, ALMOST EN FACE, camera slightly to the left and slightly BELOW her eye line; she has turned her chair '
   'about 30 degrees away from the monitors toward the camera and looks just past the lens on the left. Her face is in the '
   'RIGHT half of the frame. The black phone in her hand pressed to her ear on the LEFT side of her face in the frame (her '
   'right ear), the SCREEN toward her cheek: the camera sees the plain black back of the phone, her fingers behind it, her '
   'mouth fully visible. Gentle half-smile, mouth closed. Background softly out of focus: bright windows and desks behind '
   'her; at most a soft green blur at the far LEFT edge, NO map screen behind her. No headset. ' + NIE + ANIME),
 'UJ7-08_start_v2': ([K + 'odrzucone/UJ7-08_start.jpg', GL, KAN], '1708x960',
   'Using the FIRST image (keep Marta, the phone in her hand at her ear on the LEFT side of her face in the frame, the desk, '
   'monitors, beige-case phone face down, light): reframe to a medium close-up from the CHEST up, camera slightly ABOVE her '
   'eye line, three-quarter view; her chair and torso are now turned about 30 degrees away from the monitors toward the '
   'camera, she looks ahead just past the lens on the left. Marta in the RIGHT half of the frame, monitors at the LEFT. On her '
   'desk exactly ONE desk telephone, next to the right monitor; no desk telephone at the left edge. Any door in the wall on '
   'the right is a closed GLASS door. Phone SCREEN toward her cheek (camera sees the black back). Calm still face with a '
   'faint half-smile. ' + TLO_KAN + NIE + ANIME),
 'UJ7-09-10_start_v2': ([K + 'odrzucone/UJ7-09-10_start.jpg', GL, KAN], '1708x960',
   'Using the FIRST image (same face, phone at the same side): extreme close-up of her face, EN FACE, from the chin to just '
   'above the forehead, camera locked at eye level, the face in the RIGHT half of the frame. The black phone at her ear on the '
   'LEFT side of her face in the frame (her right ear): only the black back and edge of the phone and two or three fingertips '
   'of her hand visible beside the left edge of her face, never in front of the mouth. The LEFT half of the frame is a '
   'completely out-of-focus background: soft warm window light and grey blur only, NO green map, no recognisable screens. Still '
   'face, relaxed brows, gaze fixed on one point just left of the lens. ' + NIE + ANIME),
 'UJ7-11_start_v2': ([K + 'odrzucone/UJ7-11_start.jpg', K + 'odrzucone/UJ7-08_start.jpg'], '1708x960',
   'Edit the FIRST image: keep Marta, her face, hand, the phone at her ear and the whole room identical. 1) Add the private '
   'smartphone in a LIGHT BEIGE case lying FACE DOWN (back side up, camera lenses visible) on the desk to the LEFT of the '
   'keyboard near the front edge of the desk, the same phone and place as in the second image. 2) Remove the thin dark object '
   'lying behind and to the right of the mouse; the desk there is empty. 3) Turn the phone at her ear so its SCREEN faces her '
   'cheek: the camera sees the plain black back and edge, no home button. ' + NIE + ANIME),
 'UJ7-12_start_v2': ([K + 'odrzucone/UJ7-12_start.jpg', GL, KAN], '1708x960',
   'Edit the FIRST image: keep Marta, her face, her hand and the phone at her ear exactly (on the LEFT side of her face in the '
   'frame). Change the background so the room matches the LAST input image: the single green map screen of Poland only in the '
   'far LEFT part of the background, the row of large bright windows with warm afternoon light behind her in the centre and on '
   'the RIGHT; on the right edge only blurred desks, no map. ' + TEL_V2 + NIE + ANIME),
 'UJ7-13_start_v2': ([K + 'odrzucone/UJ7-13_start.jpg', K + 'odrzucone/UJ7-08_start.jpg', KAN], '1708x960',
   'Edit the FIRST image: keep Marta, face, pose, both hands, chair and the room identical. 1) Remove the desk telephone at '
   'the LEFT edge of the frame: exactly ONE desk telephone stays, the one next to the right monitor. 2) Replace the plain white '
   'rectangle on the desk with the private smartphone in a LIGHT BEIGE case lying face down, camera lenses visible (as in the '
   'second image). 3) Add the black over-ear headset with a thin microphone boom lying on the desk to the left of the keyboard. '
   '4) Lower the black phone in her hand slightly to the middle of her chest, screen toward her. 5) The door in the wall on the '
   'right is a closed GLASS door. ' + NIE + ANIME),
 'UJ7-14_start_v2': ([K + 'UJ7-04_start_v2.jpg'], '1708x960',
   'Edit the image: remove ONLY the black smartphone; the desk surface where it lay is empty and clean. Everything else '
   'identical: blank keycaps without any letters, no monitors, the mouse in the top-right corner, the headset with microphone '
   'on the left, the beige phone face down in the top-left corner. No hands, no people, no text. ' + ANIME),
 'UJ7-15_start_v2': ([K + 'odrzucone/UJ7-15_start.jpg', K + 'odrzucone/UJ7-04_start.jpg', KAN], '1708x960',
   'Edit the FIRST image: keep Marta, her hands, the beige phone in her hands, the room and the light identical. 1) Turn the '
   'black smartphone lying on the desk FACE DOWN: the camera sees its plain black back with the camera lenses, same place. '
   '2) Give the headset lying on the desk the same thin microphone boom as the headset in the second image. 3) Remove the dark '
   'tilted panel to the left of the left monitor. 4) The door in the wall on the right is a closed GLASS door. ' + NIE + ANIME),
})

# ===== RUNDA v3 (ECHO-158): OCENA_klatek_S6_runda2.md - tylko UJ7-04, UJ7-14 (z UJ7-04_v3), UJ7-12 =====
def _v2(f):   # baza v2: po rundzie v3 przeniesiona do odrzucone/
    return K + 'odrzucone/' + f if os.path.exists(K + 'odrzucone/' + f) else K + f
J.update({
 'UJ7-04_start_v3': ([_v2('UJ7-04_start_v2.jpg')], '1708x960',
   'Edit the image: top-down view of the front part of the desk, same camera, same light, same warm streak of sunlight. Keep '
   'EXACTLY as they are: the black smartphone in the centre-right (screen up, screen completely dark), the black headset with '
   'its thin microphone boom on the LEFT, the light beige smartphone lying face down in the top-left corner, the black mouse '
   'on the right. Changes: 1) Move the keyboard up so it is almost entirely OUT OF FRAME above the top edge: only a thin strip '
   'of its plain black plastic casing (the lower rim of the keyboard body) is visible along the TOP edge of the frame; no keys '
   'are visible at all. If any keycap remains visible it is completely BLANK plain dark grey: blank keycaps, no letters, no '
   'numbers, no symbols, no logos, no arrows, no printed marks of any kind. 2) Remove the pale grey slab in the top-right '
   'corner: that corner is now the bare matte grey desk surface, the same as the rest of the desk. No monitors, no hands, no '
   'people, no desk telephone, no new objects, no text anywhere. ' + ANIME),
 'UJ7-14_start_v3': ([K + 'UJ7-04_start_v3.jpg'], '1708x960',
   'Edit the image: remove ONLY the black smartphone in the centre-right; the desk surface where it lay is now empty, clean '
   'bare matte grey desk with the same light. Everything else pixel-identical: the keyboard edge at the top, the headset with '
   'microphone on the left, the beige phone face down in the top-left corner, the mouse, the empty top-right corner. No hands, '
   'no people, no new objects, no text, no letters. ' + ANIME),
 'UJ7-12_start_v3': ([_v2('UJ7-12_start_v2.jpg'), GL, L34], '1708x960',
   'Using the FIRST image (same room, same light, same Marta, same phone hand and ear) and the second and third images for her '
   'face: reframe to a CLOSE-UP from the shoulders up - her head and shoulders fill the frame (the top of her bun near the top '
   'edge, the frame cuts just below her shoulders), camera at her eye level, horizontal, static, three-quarter view, she '
   'looks to the LEFT of the frame, just past the camera. Her face is in the RIGHT half of the frame. ' + MARTA +
   'She holds the black smartphone in her RIGHT hand against her RIGHT ear, which is on the LEFT side of her face in the '
   'frame (the far side from the camera); the SCREEN faces her cheek: the camera sees only the plain black back and edge of '
   'the phone and her fingers, no screen, no home button; her mouth and the near cheek are fully visible. No headset. '
   'Background strongly out of focus (shallow depth of field): the single big wall screen with the green map of Poland only at '
   'the far LEFT of the frame, a row of large bright windows with warm afternoon light behind her in the centre and on the '
   'RIGHT, blurred desks. The desk and monitors are out of frame (if a bit of desk shows at the bottom-left corner, a light '
   'beige smartphone lies face down on it). Expression: warm, calm and tender, a faint gentle closed-mouth half-smile, relaxed '
   'brows with no crease between them, soft eyes, dry eyes. ' + NIE + ANIME),
})

# ===== RUNDA PELNA SALA (ECHO-160): zmiana WYLACZNIE tla - kazde biurko zajete, jedno wolne tylko w UJ7-01 =====
def _st(f):   # baza: obecna wersja (po rundzie przeniesiona do odrzucone/)
    return K + 'odrzucone/' + f if os.path.exists(K + 'odrzucone/' + f) else K + f
GEST = K + 'UJ7-01_start_v2.jpg'   # wzor gestosci sali
OPER = ('a different seated control-room operator working at the monitors (wearing a headset or holding a desk phone '
        'receiver; varied men and women of different ages, short or light-coloured hair or grey hair, muted office clothes: '
        'light shirts, pale blouses, grey or beige sweaters, NOT a dark graphite zip-up jacket, NO dark low bun)')
TLO_PELNE = ('Edit ONLY the background: every desk visible in the room behind her is occupied by ' + OPER + ', all seated, '
             'facing their monitors, calmly working; no empty chairs at visible desks in the background. Use the SECOND input '
             'image only as a reference for how full the room is (density of people), not for the composition. ')
ZOST = ('Keep the woman in the foreground (Marta), her desk, all props on it, her pose, hands, face, expression, hair, '
        'clothes, the camera angle, framing and lighting EXACTLY the same as in the FIRST image. ')
ZAK = ('Nobody standing or walking, nobody close to the camera, nobody in front of Marta or overlapping her; no one in the '
       'background resembles her. Exactly ONE big wall screen with the green map of Poland, only at the far LEFT of the frame '
       '(if visible); any glass door stays CLOSED with nobody in the doorway; exactly ONE desk landline telephone on her desk, '
       'next to the right monitor (if her desk is visible). No readable text, letters or numbers anywhere. ')
def _bg(base, extra=''):
    return ([_st(base), GEST], '1708x960', TLO_PELNE + ZOST + extra + ZAK + ANIME)
J.update({
 'UJ7-01_start_v2': ([_st('UJ7-01_start.jpg')], '1708x960',
   'Edit ONLY the people in the room: keep the room, camera position, lens, framing, light, the big wall screen with the '
   'green map in the middle of the far wall, the windows on the right, every desk and chair, and Marta (the woman with the '
   'headset seated in the middle distance in the right half of the frame, her pose, clothes, hair, desk and monitors) EXACTLY '
   'the same. Make the room FULL: every desk in the room is occupied by ' + OPER + ', each seated at their own desk facing '
   'the monitors, small and softly out of focus in the depth. This includes the desk right next to Marta on her left (the '
   'two monitors with the empty chair) and the desk on the right edge of the frame. EXACTLY ONE desk stays free: the desk in '
   'the left foreground with the coffee mug and papers - its chair is empty and pushed back. Nobody standing or walking, '
   'nobody in the doorway, the glass door at the right edge stays CLOSED. No one resembles Marta: she is the only person '
   'with a dark graphite zip-up jacket and a dark low bun. Exactly one big wall screen. No readable text. ' + ANIME),
 'S6-stanowisko_ref_v2': ([_st('S6-stanowisko_ref.jpg'), GEST], '1708x960',
   'Edit ONLY the background: every desk visible in the background of the room is occupied by ' + OPER + ', all seated, '
   'calmly working, small and softly out of focus. Use the SECOND input image only as a reference for how full the room is. '
   'Keep the foreground workstation EXACTLY the same: the desk, both monitors, keyboard, mouse, both smartphones, the desk '
   'landline, and the black swivel chair in front of it stays EMPTY (this is Marta\'s seat - nobody sits on it, nobody near '
   'it). Same camera angle, framing and light. Nobody standing or walking, nobody close to the camera. Exactly ONE big wall '
   'screen with the green map at the far LEFT. No readable text. ' + ANIME),
 'UJ7-02_start_v3': _bg('UJ7-02_start_v2.jpg', 'The headset and its microphone boom stay exactly as they are. '),
 'UJ7-03_start_v3': _bg('UJ7-03_start_v2.jpg', 'The headset and its microphone boom stay exactly as they are. '),
 'UJ7-05_start_v3': _bg('UJ7-05_start_v2.jpg', 'The phone at her ear and her hand stay exactly as they are. '),
 'UJ7-06_start_v2': _bg('UJ7-06_start.jpg', 'The phone at her ear and her hand stay exactly as they are. '),
 'UJ7-07_start_v3': _bg('UJ7-07_start_v2.jpg', 'The phone at her ear, her hand and her faint half-smile stay exactly as they are. '),
 'UJ7-08_start_v3': _bg('UJ7-08_start_v2.jpg', 'The phone at her ear and her hand stay exactly as they are. '),
 'UJ7-09-10_start_v3': _bg('UJ7-09-10_start_v2.jpg', 'Extreme close-up: the background stays completely OUT OF FOCUS - only '
   'soft blurred silhouettes of seated people at the blurred desks, no sharp faces. The phone at her ear and her fingers stay '
   'exactly as they are. '),
 'UJ7-11_start_v3': _bg('UJ7-11_start_v2.jpg', 'The phone at her ear and her hand stay exactly as they are. '),
 'UJ7-12_start_v4': _bg('UJ7-12_start_v3.jpg', 'The phone at her ear, her hand and her gentle expression stay exactly as they are. '),
 'UJ7-13_start_v3': _bg('UJ7-13_start_v2.jpg', 'The smartphone in her hand and her hands stay exactly as they are. '),
 'UJ7-15_start_v3': _bg('UJ7-15_start_v2.jpg', 'The beige phone in her hands, the headset and black phone on the desk stay '
   'exactly as they are. '),
})

# ===== RUNDA ECHO-164 Q01: OCENA_klatek_S6_runda4_pelna_sala.md - tylko 3 NIEUDANE =====
J.update({
 'UJ7-05_start_v4': ([_st('UJ7-05_start_v2.jpg'), GEST], '1708x960',
   'Edit ONLY the background of the FIRST image: every desk visible in the room behind her is occupied by ' + OPER + ', all '
   'seated, facing their monitors, calmly working, softly out of focus (shallow depth of field); no empty chairs at visible '
   'desks in the background. Use the SECOND input image only as a reference for how full the room is (density of people), '
   'not for the composition. Keep EXACTLY the same as in the FIRST image: the CLOSE-UP framing from the shoulders up (her head '
   'and shoulders fill the right half of the frame, the top of her head near the top edge), the camera angle and distance, '
   'her face, hair with the low loose bun clearly visible at the back of her head, her dark graphite jacket, the light. She '
   'holds the black smartphone in her RIGHT hand against her RIGHT ear, the SCREEN faces her cheek, only her fingers and the '
   'back of the phone are visible; her mouth and the near cheek are fully visible. Expression: warm and calm, a faint gentle '
   'closed-mouth half-smile beginning in her eyes, mouth closed. Exactly ONE monitor of hers in the bottom-left foreground (as '
   'in the first image); at most ONE desk landline telephone, only right next to that monitor if it is in frame; NO second '
   'telephone, NO other device in the bottom-left corner. ' + ZAK + 'EXACTLY ONE person in the foreground. ' + ANIME),
 'UJ7-06_start_v3': ([_st('UJ7-06_start_v2.jpg')], '1708x960',
   'Edit the image: remove the STANDING man in the light shirt behind the monitors to the left of Marta (his head and torso '
   'above the row of monitors); in his place show the blurred window light and one operator SEATED at a desk, head at the '
   'same height as the other seated operators nearby. Any other person in the background whose head is higher than the seated '
   'operators is also SEATED at a desk. Nobody stands or walks. Everything else pixel-identical: Marta, her pose, face, '
   'expression, hand and the phone at her ear, the chair, the desk, the monitors, the single desk landline telephone, the '
   'single big wall screen at the far left, the framing and the light. No readable text. ' + ANIME),
 'UJ7-09-10_start_v4': ([_st('UJ7-09-10_start_v2.jpg'), GEST], '1708x960',
   'Edit ONLY the background of the FIRST image: keep Marta, her face, expression, eyes, hair, jacket, her hand, fingers and '
   'the phone at her ear pixel-identical, the same extreme close-up framing, front view, the same light. The background stays '
   'COMPLETELY OUT OF FOCUS with very strong bokeh: only soft blurred silhouettes of several SEATED people at blurred desks and '
   'monitors (the room is full, use the SECOND image only as a reference for how many people) and the soft warm light of the '
   'large windows. No recognisable faces, no headsets, no sharp edges in the background. NO green map, NO map shape, NO wall '
   'screen visible at all, no readable screen. Nobody standing or walking. Mouth closed. No readable text. ' + ANIME),
})

def wydane():
    try: return json.load(open(LOG))
    except Exception: return []

def gen(i):
    log = wydane()
    if (len(log) + 1) * USD_ZA_OBRAZ > LIMIT_USD + 1e-9:
        print(i, 'ODMOWA: przekroczylbym limit', LIMIT_USD, 'USD (wydano', round(len(log) * USD_ZA_OBRAZ, 2), ')'); return
    ins, size, prompt = J[i]
    imgs = ['data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode() for p in ins]
    body = {'model': MODEL, 'prompt': prompt, 'size': size, 'response_format': 'b64_json', 'watermark': False,
            'image': imgs[0] if len(imgs) == 1 else imgs}
    req = urllib.request.Request(BASE, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json',
          'Authorization': 'Bearer ' + os.environ.get('ARK_API_KEY', 'proxy-injected')})
    try:
        r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    except urllib.error.HTTPError as e:
        print(i, 'HTTP', e.code, e.read().decode()[:400]); return
    out = K + i
    open(out + '.jpg', 'wb').write(base64.b64decode(r['data'][0]['b64_json']))
    json.dump({'prompt': prompt, 'size': size, 'inputs': ins, 'usage': r.get('usage')}, open(out + '.meta.json', 'w'), indent=1)
    n = (r.get('usage') or {}).get('generated_images', 1)
    for _ in range(n):
        log.append({'id': i, 'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': USD_ZA_OBRAZ})
    json.dump(log, open(LOG, 'w'), indent=1)
    print(i, 'OK', r.get('usage'), 'lacznie USD', round(len(log) * USD_ZA_OBRAZ, 2))

if __name__ == '__main__':
    for i in sys.argv[1:]: gen(i)
