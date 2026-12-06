#!/usr/bin/env python3
"""Buduje media/scena3/spec_scena3_flash480.json z kart ujec docs/produkcja/wideo/KARTY_UJEC_scena3.md.
Tryb klatek (pierwsza / pierwsza+ostatnia klatka z Seedream, kamera statyczna) wszedzie, gdzie sie da;
tryb referencji tylko w UJ3-03 i UJ3-08 (twarz Very)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
STYLE = ('Modern Japanese anime style, clean line art, soft cel shading. Oslo, a windowless BSL-4 biosafety laboratory: '
         'white tiled walls, stainless steel, cold white fluorescent light, black depth; no warm light. ')
VERA = ('Vera (64, tall, angular face, short silver-grey hair, exactly as in the reference) wears a white one-piece '
        'protective coverall with a white hood and a large fully transparent visor (her face is visible through it), '
        'white gloves, a pocket on the right thigh. ')
ONE = ('EXACTLY ONE person in the whole clip, she appears ONCE; nobody close to the camera; no second figure and no '
       'reflection of a person in the glass. ')
NOONE = 'No people, no hands, no reflections of people. '
FR = ('The first frame is given as an image: keep EXACTLY that room, camera, framing, furniture and light. ')
FRL = ('The first frame and the last frame are given as images: keep EXACTLY that room, camera, framing, furniture and '
       'light; the clip must end exactly on the last frame. ')
STATIC = 'STATIC CAMERA: the camera does not move, zoom, pan or tilt at all. '
PHYS = ('PHYSICAL RULE: the cabinet, walls and objects are solid; she walks only on the free floor; her body never '
        'passes through, overlaps or clips into the cabinet, the glass or the wall; feet always on the floor. ')
SIL = 'Nobody speaks, mouth closed the whole clip. '
END = ('No cut inside the clip, no transition, no dissolve. No background music, no on-screen text, no readable '
       'letters or numbers anywhere, no logos.')
K = 'klatki/'
R = 'referencje/'
# (id, sekundy, tryb, obrazy/klatki, opis)
S = [
 ('UJ3-01', 4, ('ff', K + 'UJ3-01_start.jpg'), None,
  FR + STATIC + VERA + 'She stands still in front of the glass front of the safety cabinet, seen from behind, facing '
  'the cabinet, arms along her body. 0-4.0 s nothing happens: she stands motionless (only slow breathing), she does '
  'not turn, the small vial stays on the work surface, the red LED of the security camera on the right wall glows '
  'steadily. ' + ONE + SIL),
 ('UJ3-02', 4, ('ff', K + 'UJ3-02_fiolka.jpg'), None,
  FR + STATIC + 'Insert: the small clear glass vial with a silver cap and colorless liquid stands on the steel work '
  'surface inside the cabinet. 0-4.0 s nothing happens, the liquid is still, light even, no flicker. ' + NOONE),
 ('UJ3-03', 8, ('ref', [R + '03_VERA64_kombinezon_profil_lewo.jpg', R + '02_VERA64_kombinezon_glowny.jpg',
                        R + '05_M05_glowny_v3_pelny_kadr.jpg']), None,
  'Image 1 and Image 2 show Vera, Image 3 shows the laboratory. ' + VERA + 'MEDIUM SHOT from the waist up, camera at eye '
  'level from the side: Vera on the RIGHT half of the frame in strict PROFILE, looking to the LEFT at the small glass '
  'vial inside the glass safety cabinet, which fills the LEFT half of the frame; behind her the black depth of the room. '
  + STATIC + 'Second by second: 0-3.0 s she stands still and looks at the vial, calm, without hesitation; 3.0-4.0 s '
  'one slow breath (shoulders rise and fall slightly); 4.0-8.0 s still again, calm. Her face is visible through the '
  'transparent visor. She does not touch the cabinet, she does not move closer, the framing never changes into a '
  'close-up. ' + ONE + SIL),
 ('UJ3-04', 4, ('ff', K + 'UJ3-04_sciana.jpg'), None,
  FR + STATIC + 'Close-up of the tiled wall with pinned printed sheets and one hand-drawn growth curve. 0-4.0 s '
  'nothing happens, the papers do not move. No readable letters or numbers, no words appear. ' + NOONE),
 ('UJ3-05', 9, ('ffl', K + 'UJ3-01_start.jpg', K + 'UJ3-05_koniec.jpg'), None,
  FRL + STATIC + VERA + 'START (first frame): she stands in front of the glass safety cabinet, back to us; the small '
  'security camera with the red LED hangs on the RIGHT wall at about two meters. Second by second: 0-1.0 s she stands '
  'still; 1.0-1.8 s she turns to her RIGHT in place and looks up at the security camera; 1.8-3.8 s she walks calmly '
  '(not fast), about four steps on the free floor diagonally to the right, and stops right under the camera, about '
  'half a meter from the right wall, facing the wall; 3.8-4.6 s with her RIGHT hand she takes one small square yellow '
  'sticky note out of the pocket on her right thigh; 4.6-5.0 s she raises her right arm; 5.0-5.8 s she sticks the '
  'yellow note flat over the camera lens, the red LED disappears under it; 5.8-6.8 s she presses the note down with '
  'her fingertips along its edges, carefully, without hurry; 6.8-7.4 s she lowers her right arm; 7.4-9.0 s she stands '
  'still under the camera looking at the covered lens, exactly as in the last frame. Her left arm stays along her '
  'body. She never climbs on anything and never jumps. Before 5.0 s the lens is uncovered; exactly one note. '
  + PHYS + ONE + SIL),
 ('UJ3-06', 4, ('ff', K + 'UJ3-06_kamera.jpg'), None,
  FR + STATIC + 'Close-up of the security camera on the wall, its lens covered by one yellow sticky note, no red light '
  'visible. 0-4.0 s nothing happens, the note does not move or fall. ' + NOONE),
 ('UJ3-07', 4, ('ffl', K + 'UJ3-07_start.jpg', K + 'UJ3-10_start.jpg'), None,
  FRL + STATIC + VERA + 'START (first frame): the room is empty, the glass safety cabinet with the small vial on the '
  'left, free floor on the right. Second by second: 0-0.4 s empty; 0.4-2.2 s Vera enters the frame from the RIGHT '
  'edge and walks calmly to the LEFT, two or three steps on the free floor, and stops in front of the glass front of '
  'the cabinet, facing it; 2.2-3.0 s she bends forward slightly over the cabinet; 3.0-4.0 s she slides both gloved '
  'hands into the opening under the glass front up to the wrists and stays still, eyes on the vial, exactly as in the '
  'last frame. She does not lift the glass and does not touch the vial yet. ' + PHYS + ONE + SIL),
 ('UJ3-08', 4, ('ref', [R + '04_VERA64_kombinezon_3_4_lewo.jpg', R + '02_VERA64_kombinezon_glowny.jpg']), None,
  'Image 1 and Image 2 show Vera. ' + VERA + 'CLOSE-UP of her face behind the transparent visor, three-quarter view, '
  'her face turned to the LEFT and slightly DOWN (she looks at the vial below, out of frame); behind her the bright '
  'glass of the safety cabinet, softly out of focus; cold white light. ' + STATIC + 'Her hands are out of frame and do '
  'not move. Timeline: 0-1.50 s still, looking down, mouth closed. Speaking window 1.50 to 2.88 s: she WHISPERS one '
  'very short line to herself, a very small movement of the lips only, head still, no gestures, says {Już po '
  'wszystkim.} From 2.88 s to the end mouth closed, still. The mouth moves ONLY inside the window. The visor stays '
  'clear, no fog. The framing stays a close-up the whole clip. ' + ONE),
 ('UJ3-09', 5, ('ff', K + 'UJ3-09_dlonie.jpg'), None,
  FR + STATIC + 'Close-up inside the cabinet: two hands in white protective gloves come in from the lower right edge '
  'under the glass front, resting on both sides of the small glass vial with silver cap. Second by second: 0-0.5 s no '
  'movement; 0.5-1.2 s the LEFT hand holds the vial, the RIGHT hand unscrews the silver cap with two short turns; '
  '1.2-1.8 s the right hand puts the cap down on the steel surface to the right of the vial; 1.8-3.0 s a short, '
  'precise, neutral movement of the fingers near the open vial (the left hand keeps holding it so that the liquid '
  'level is not visible); 3.0-4.0 s the right hand takes the cap and screws it back on; 4.0-4.6 s the left hand puts '
  'the vial back on exactly the same spot; 4.6-5.0 s both hands rest still next to the vial. Exactly two hands; no '
  'syringe, pipette or other objects; no liquid spills; hands never pass through the glass or the surface; no face. '
  'No label on the vial.'),
 ('UJ3-10', 6, ('ffl', K + 'UJ3-10_start.jpg', K + 'UJ3-10_koniec.jpg'), None,
  FRL + STATIC + VERA + 'START (first frame): Vera stands bent forward in front of the glass safety cabinet, both '
  'gloved hands in the opening under the glass. Second by second: 0-0.3 s no movement; 0.3-0.8 s she pulls both hands '
  'out of the opening and straightens up; 0.8-1.3 s she turns to her LEFT (west, toward the airlock), away from the cabinet; 1.3-2.8 s she walks '
  'calmly (not fast) to the LEFT on the free floor and leaves the frame through the LEFT edge, her whole body is out '
  'of the frame by 2.8 s; 2.8-6.0 s the frame is empty: the cabinet and the small empty vial on its spot, nothing '
  'moves, exactly as in the last frame. She never comes back. No door is visible or opened. ' + PHYS + ONE + SIL),
]
clips = []
for cid, dur, mode, _, body in S:
    c = {'model': 'dreamina-seedance-2-5-flash-261115', 'style': 'ANIME', 'resolution': '480p', 'ratio': '16:9',
         'return_last_frame': False, 'watermark': False, 'id': cid,
         'scene': f'Scena 03, ujecie {cid} (karty KARTY_UJEC_scena3.md)', 'duration_s': dur, 'generate_audio': False,
         'prompt_en': {'ANIME': STYLE + body + ' ' + END}}
    if mode[0] == 'ref':
        c['references'] = {'images': mode[1]}
    else:
        c['ratio'] = 'adaptive'
        c['first_frame'] = mode[1]
        if mode[0] == 'ffl':
            c['last_frame'] = mode[2]
    clips.append(c)
spec = {'version': 1, 'project': 'ZERO', 'comment': 'Scena 03 (Oslo, BSL-4): zbudowane przez zbuduj_spec_scena3.py z '
        'KARTY_UJEC_scena3.md. Tryb klatek z media/scena3/klatki, referencje z media/scena3/referencje.', 'clips': clips}
json.dump(spec, open(os.path.join(H, 'spec_scena3_flash480.json'), 'w'), ensure_ascii=False, indent=1)
print(len(clips), 'klipow,', sum(c['duration_s'] for c in clips), 's')
