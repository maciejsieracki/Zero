#!/usr/bin/env python3
"""Klatki startowe SCENY 6 (dawniej scena 5; Centrum PSE, popoludnie, tylko Marta), Seedream 5.5 (edycja z obrazami wejsciowymi).
Karty: docs/produkcja/wideo/KARTY_UJEC_scena5.md (UJ7-01...UJ7-15, UJ7-09/10 jako jedno ujecie).
Uzycie (z katalogu media/scena5): ARK_API_KEY=proxy-injected python3 -I klatki/gen_obrazy_S6.py ID [ID...]
Kazdy obraz: klatki/<ID>.jpg + klatki/<ID>.meta.json (prompt, wejscia, usage); kazde wywolanie dopisywane do
klatki/S6_koszt_log.json (ok. 0,04 USD za obraz). Limit wlasciciela: 1,00 USD lacznie -> skrypt odmawia po 25 obrazach."""
import base64, json, os, sys, time, urllib.request, urllib.error
BASE = 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations'
MODEL = 'dola-seedream-5-5-261028'
USD_ZA_OBRAZ, LIMIT_USD = 0.04, 1.00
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
 'UJ7-14_start': ([K + 'UJ7-04_start.jpg'], '1708x960',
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
