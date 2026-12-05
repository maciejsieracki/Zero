#!/usr/bin/env python3
"""R04: miejsca E01 dla sekwencji 11-23 (Scena 7 - Scena 15) + stany miejsc juz istniejacych (ECHO-104).
Kazde nowe miejsce: obraz glowny + 4 widoki (N/E/S/W - etykiety planu, nie kompas). Stany = edycja obrazu glownego.
Opisy: A05 (KL-04c, KL-04d, KL-07, KL-08, KL-11 O1-O9, REF-PSE, REF-SZP, REF-NS-10). out-root = media/referencje."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
STY = ('Anime background reference image. Style: modern Japanese anime and manga style, clean line art, soft cel shading, '
       'detailed hand-painted anime background art in the manner of a feature-film anime, no film grain, no photographic '
       'look, 16:9 widescreen composition. ')
NO = ('Do NOT include: people, human figures, faces or silhouettes of people; animals; any text, letters, numbers, readable '
      'signs, writing on boards or screens, posters with writing, logos or watermarks; speech bubbles, panel borders or frames.')
VIEW = ('Use the reference image as the master image of this exact place: keep exactly the same architecture, materials, '
        'furniture, colours, time of day, light and drawing style, and do not redesign anything. Show the same place from its '
        '{s} side (north, east, south and west are only working labels of the place plan, not compass directions): the camera '
        'stands {cam}. ')
# id, sceny, opis glowny, {strona: kamera}
M = [
 ('M13_SZPITAL_SALA_WIDEOKONFERENCJI', 'Scena 7',
  'Wide establishing view of a dim hospital meeting room in the evening: a long conference table with one open laptop, two '
  'large wall screens glowing pale blue-white (empty, no faces, no text) as the main light source, and on the opposite wall a '
  'large glass window onto a brightly lit hospital corridor with cold fluorescent light. Dark navy walls, cold palette. '
  'Camera in the corner by the door at eye height, looking diagonally across the table so that both the screens and the glass '
  'window are visible.',
  {'N': 'at the door end of the table facing the two wall screens', 'E': 'by the screens facing the large glass window onto the corridor',
   'S': 'by the glass window looking back across the table toward the door', 'W': 'at the side of the table facing the side wall with the door'}),
 ('M14_SZPITAL_OIT_NOC', 'Scena 12',
  'Wide establishing view of a night intensive-care room: one bed with a raised head section and side rails, head against the '
  'wall, empty and neatly made; a bedside monitor on the right side of the bed showing a single green heart trace and no '
  'numbers; an IV stand; one plain chair beside the bed; dimmed greenish-grey night light, one small lamp. Camera at the foot '
  'of the bed at chair height, looking toward the head of the bed.',
  {'N': 'at the foot of the bed facing the head of the bed', 'E': 'beside the monitor facing across the bed toward the chair',
   'S': 'at the head of the bed looking toward the door at the foot end', 'W': 'beside the chair facing across the bed toward the monitor'}),
 ('M15_SALON_MARTY', 'Scena 9',
  'Wide establishing view of a modest Warsaw living room in the evening: a sofa and an armchair facing a television in the '
  'corner (the screen dark grey, nothing readable), a warm table lamp beside the sofa, a low coffee table with an empty plate '
  'and a fork, curtained dark window. Warm lamp light mixed with a cool bluish glow from the television, slightly desaturated. '
  'Camera behind and to the side of the armchair so the television, the sofa and the armchair are all visible.',
  {'N': 'behind the sofa facing the television corner', 'E': 'beside the television facing the sofa and the armchair',
   'S': 'by the window looking back toward the room door', 'W': 'by the door facing the window and the armchair'}),
 ('M16_POKOJ_KAROLINY', 'Scena 10, Scena 14',
  'Wide establishing view of a small student bedroom in the afternoon: a window with a wide sill and free floor space under it, '
  'soft natural daylight from the window; one upholstered armchair in the corner; a bed and a desk only at the edge of the frame; '
  'pale walls. Camera by the door at eye height looking toward the window and the armchair in the corner.',
  {'N': 'by the door facing the window', 'E': 'under the window facing the armchair in the corner',
   'S': 'by the window looking back toward the door', 'W': 'by the armchair facing the desk and the bed'}),
 ('M17_OSLO_MIESZKANIE_VERY', 'Scena 8',
  'Wide establishing view of a sparse, ascetic apartment in Oslo at night: a desk with a laptop and neat stacks of printouts, '
  'a single desk lamp as the main light, a large window onto calm night-time Oslo with distant lights, bare walls, no '
  'decorations, cold blue-grey palette. Camera from the room entrance looking toward the desk and the window.',
  {'N': 'by the entrance facing the desk and the window', 'E': 'at the desk facing the bare side wall',
   'S': 'at the window looking back into the room toward the entrance', 'W': 'beside the desk facing the window and the city'}),
 ('M18_OSLO_GABINET_UNIWERSYTET', 'Blok P4',
  'Wide establishing view of a small university office in Oslo on a rainy day: a tidy desk with a laptop, bookshelves, a '
  'window with steady rain streaming down the glass, cool steel-grey daylight. Camera by the door looking toward the desk '
  'and the rainy window.',
  {'N': 'by the door facing the desk and the window', 'E': 'beside the desk facing the bookshelves',
   'S': 'at the window looking back toward the door', 'W': 'by the bookshelves facing the window'}),
 ('M19_OSLO_LAB_NOCNY', 'Blok P4',
  'Wide establishing view of a dark university laboratory at night: one workstation lit by a single work lamp, a blank '
  'whiteboard beside it, benches with equipment fading into darkness, cold palette. Camera at the end of the bench aisle '
  'looking toward the lit workstation.',
  {'N': 'at the end of the aisle facing the lit workstation', 'E': 'at the workstation facing the whiteboard',
   'S': 'at the workstation looking back down the dark aisle', 'W': 'beside the benches facing the dark windows'}),
 ('M20_GENEWA_SALA_KONFERENCYJNA_WHO', 'Scena 14',
  'Wide establishing view of a bare, bright press-conference hall: a lectern with a microphone and a glass of water on a low '
  'stage, a plain pale-blue backdrop without any logo, rows of empty chairs for journalists, cameras on tripods at the back. '
  'Clean even light. Camera from the middle of the chair rows facing the lectern.',
  {'N': 'between the chair rows facing the lectern', 'E': 'at the side wall facing across the chairs',
   'S': 'beside the lectern looking toward the chairs and the cameras', 'W': 'at the opposite side wall facing across the chairs'}),
 ('M21_OSLO_HOTEL', 'Scena 14',
  'Wide establishing view of an anonymous hotel room in Oslo at night: a neatly made bed, a television on a low cabinet '
  'showing a dark world map with orange zones (no labels), no personal belongings, cold light from the screen on the '
  'bedspread, a curtained window. Camera by the door looking toward the bed and the television.',
  {'N': 'by the door facing the bed and the television', 'E': 'beside the bed facing the television',
   'S': 'at the window looking back toward the door', 'W': 'beside the television facing the bed'}),
 ('M22_ESA_DARMSTADT_KONTROLA', 'Scena 14',
  'Wide establishing view of a spaceflight control room: rows of consoles with screens, one central console with a single '
  'screen glowing with an illegible status line, large dark wall displays with abstract orbit lines, cool dark interior where '
  'screens are the main light source, no logos. Camera from the back row looking toward the central console.',
  {'N': 'from the back row facing the central console and the wall displays', 'E': 'at the side aisle facing across the console rows',
   'S': 'beside the wall displays looking back over the consoles', 'W': 'at the opposite side aisle facing across the console rows'}),
 ('M23_LABORATORIUM_AGI', 'Scena 14',
  'Wide establishing view of a small modern laboratory: one white bench with a computer screen showing two aligned abstract '
  'genetic sequences as coloured bars (no letters), a stool, pipettes and racks, cold white light, the screen as a soft light '
  'source. Camera from the doorway looking toward the bench and the screen.',
  {'N': 'from the doorway facing the bench and the screen', 'E': 'beside the bench facing the shelves',
   'S': 'at the bench looking back toward the doorway', 'W': 'beside the stool facing the window'}),
 ('M24_BALTYK_GAZOWIEC_LNG', 'Scena 15',
  'Very wide view of a dark-hulled LNG carrier ship at dawn on a flat steel-grey Baltic sea with low mist over the water, four '
  'large white spherical tank domes on deck, a long wake behind it, cold dawn light, nobody visible on deck. Camera high '
  'above the sea at a distance, three-quarter view from the bow.',
  {'N': 'high above the sea ahead of the bow, the ship coming toward the camera', 'E': 'on the deck level beside the tank domes looking along the deck toward the bow',
   'S': 'high above the sea behind the stern, the wake in the foreground', 'W': 'at sea level beside the hull, the dark hull filling half of the frame'}),
]
# stany (edycje istniejacego obrazu): id, zrodlo (id istniejacy lub nowy glowny), sceny, opis zmiany
ST = [
 ('M02_PSE_SALA_PL_popoludnie', 'M02_PSE_SALA_PL_glowny', 'Scena 5, Scena 6', 'Change only the light: late afternoon, warm low sun from the windows, longer shadows. The wall map of Poland stays green.'),
 ('M02_PSE_SALA_PL_mapa_pomaranczowa', 'M02_PSE_SALA_PL_glowny', 'Scena 5, Scena 6', 'Change only the big wall screen: the same map of Poland now shows several ORANGE points and a few orange lines among the green network, no red, no text.'),
 ('M02_PSE_SALA_PL_mapa_czerwona', 'M02_PSE_SALA_PL_glowny', 'Scena 11', 'Change only the big wall screen: the same map of Poland is now mostly ORANGE with a few RED points, no text.'),
 ('M02_PSE_SALA_PL_zero_day', 'M02_PSE_SALA_PL_glowny', 'Scena 14', 'The same control room almost deserted: at most three occupied-looking consoles (chairs pulled out, no people), abandoned mugs, one overturned office chair; the wall map of Poland is nearly all ORANGE with many RED points; dimmer light. No people, no text.'),
 ('M06_SZPITAL_KORYTARZ_ODDZIALU_swit_pusty', 'M06_SZPITAL_KORYTARZ_ODDZIALU_glowny', 'Scena 13', 'The same corridor at first grey dawn light through the windows, completely empty, empty chairs along the wall, quiet, no trolleys.'),
 ('M01_NOWY_SWIAT_zero_day', 'M01_NOWY_SWIAT_MUREK_glowny', 'Scena 14', 'The same street completely empty: no pedestrians, no tram, no bicycles, cafe chairs stacked, long calm morning shadows, and only one small dog without a leash far away on the pavement. No people.'),
 ('M16_POKOJ_KAROLINY_zero_day', 'M16_POKOJ_KAROLINY_glowny', 'Scena 14', 'The same room darker and colder, dim light; on the armchair lies a pale yellow cable-knit sweater with a small cartoon green dinosaur in round glasses, the only warm colour in the frame; a smartphone lying face up on the floor under the window, screen dark.'),
]
tasks = []
for mid, sc, desc, views in M:
    g = mid + '_glowny'
    tasks.append({'id': g, 'prompt_en': STY + desc + ' Light and colour as described. ' + NO, 'size': '2560x1440',
                  'reference_ids': [], 'out_path': f'miejsca/{g}.jpg', 'grupa': mid, 'sekwencje': sc})
    for s, cam in views.items():
        name = {'N': 'north', 'E': 'east', 'S': 'south', 'W': 'west'}[s]
        tasks.append({'id': f'{mid}_widok_{s}', 'prompt_en': STY + VIEW.format(s=name, cam=cam) + NO, 'size': '2560x1440',
                      'reference_ids': [g], 'out_path': f'miejsca/{mid}_widok_{s}.jpg', 'grupa': mid, 'sekwencje': sc})
EXIST = {'M02_PSE_SALA_PL_glowny', 'M06_SZPITAL_KORYTARZ_ODDZIALU_glowny', 'M01_NOWY_SWIAT_MUREK_glowny'}
for e in sorted(EXIST):  # istniejace obrazy (pomijane) jako wejscia stanow
    tasks.insert(0, {'id': e, 'prompt_en': 'istniejacy obraz (nie generowac ponownie)', 'size': '2560x1440', 'reference_ids': [],
                     'out_path': f'miejsca/{e.replace("M02_PSE_SALA_PL_glowny", "M02_PSE_SALA_PL_glowny")}.jpg', 'grupa': 'istniejace'})
for sid, src, sc, change in ST:
    tasks.append({'id': sid, 'prompt_en': STY + 'Use the reference image as the master image of this exact place, the same '
                  'camera angle, architecture and drawing style. ' + change + ' ' + NO, 'size': '2560x1440',
                  'reference_ids': [src], 'out_path': f'miejsca/{sid}.jpg', 'grupa': 'stany', 'sekwencje': sc})
json.dump(tasks, open(os.path.join(H, 'R04_miejsca_E01_sc11-23_spec.json'), 'w'), indent=1, ensure_ascii=False)
print('zadan:', len(tasks))
