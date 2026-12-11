#!/usr/bin/env python3
"""P0 (ECHO-279/280): prompty 45 klatek sc. 7-8 do wlasnej generacji Seedream 5.5 (0 USD, bez sieci).

Z tego pliku powstaje PROMPTY_P0_sc7_sc8.json (czyta go zlecenia_seedream_G.py). Lekcje pilotow 6/6 FAIL (FC 712f243):
- ZADNEGO wadliwego obrazu jako wejscia: rysunek od nowa, pokoj z lokalnego wycinka kadru (ref_pochodne/WYC_*), nie z pelnej bazy;
- liczba osob i rekwizytow: "exactly ONE ..." / "EXACTLY N people";
- referencja obrazowa przewaza nad opisem slownym: wycinek dobrany do kamery klatki, slowa tylko tam, gdzie obraz sie z nimi nie kloci;
- odleglosci slowami, bez pikseli; prompt <= 650 slow (limit w kodzie), tu cel <= 600.
Wejscia zalezne (klucz 'ZAL:<ID>') to przyjety obraz klatki poprzedniej: dopiero po przyjeciu (--przyjeta ID=plik).
Uzycie z katalogu glownego repo:  python3 -I media/grafika_seedream/E01_sc7_sc8/prompty_P0_sc7_sc8.py   (zapis JSON)
"""
import json, os, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc7_sc8/'
OUT = TU + 'PROMPTY_P0_sc7_sc8.json'
MI, PO, RP = 'media/referencje/miejsca/', 'media/referencje/postacie/', TU + 'ref_pochodne/'
W = 'media/grafika_wyniki/E01_sc7_sc8/'
LAYOUT = 'room crop: use only its camera angle, wall layout and furniture positions; it holds no people'

REF = {   # id -> (plik, rola EN)
    'K1_TAB': (RP + 'WYC_K1_tablica_krzesla.png', 'laboratory crop from the camera corner by the windows (blackboard at the right, chairs, bench, closed door): ' + LAYOUT),
    'K1_POKOJ': (RP + 'WYC_K1_pokoj_drzwi_tablica.png', 'laboratory room crop, the layout authority, wins over wording: brown door with dark frame at the left, bench with lamp at the back, blackboard at the right, two chairs; windows are behind this camera; no people'),
    'K1_POKOJ_BK': (RP + 'WYC_K1_pokoj_drzwi_tablica_bez_krzesel.png', 'laboratory room crop, the layout authority, wins over wording: brown door with dark frame in the plain wall at the left, blackboard at the right; no chair, no people'),
    'K1_BLAT': (RP + 'WYC_K1_blat.png', 'laboratory bench crop: brown drawer cabinets under a light-grey worktop, one lamp; look of the bench only'),
    'K1_DRZWI': (RP + 'WYC_K1_drzwi_blat.png', 'laboratory crop of the door wall and the bench: ' + LAYOUT),
    'K2_SZ': (RP + 'WYC_K2_szeroki.png', 'laboratory crop from the corner by the bench (blackboard at the left, windows, lamp table, door): ' + LAYOUT),
    'K2_BK': (RP + 'WYC_K2_bez_krzesel_bez_kredy.png', 'laboratory crop of the window wall, lamp table and ONE brown door, the layout authority for the back wall; it holds no chairs, no ledge, no chalk: draw those from the words'),
    'K2_OKNA': (RP + 'WYC_K2_okna.png', 'laboratory window wall crop: two windows with ONE narrow pillar, lamp table; background look only'),
    'K2_OKNO_FILAR': (RP + 'WYC_K2_okno_filar.png', 'laboratory window wall, upper part only: two night windows, ONE narrow pillar, plain wall; no furniture, no lamp, no door, no city silhouettes; background look only'),
    'UJ810_OKNA': (RP + 'WYC_UJ8-10_okna.png', 'accepted frame, window part only: take ONLY the proportion of the narrow pillar to the windows'),
    'K2_DB': (RP + 'WYC_K2_drzwi_blat.png', 'laboratory crop of the door wall and the bench at the right (lamp table, chairs, ONE brown door): ' + LAYOUT),
    'K4_POKOJ': (RP + 'WYC_K4_pokoj.png', 'laboratory crop looking at the door wall (windows at the left, lamp table, chairs, bench at the right): ' + LAYOUT),
    'K4_DRZWI_BK': (RP + 'WYC_K4_okno_drzwi_bez_krzesel.png', 'laboratory crop: edge of the window, plain wall and the door, cut above the chairs, so it shows NO chairs and no furniture at all: ' + LAYOUT),
    'K4_DRZWI': (RP + 'WYC_K4_okno_drzwi.png', 'laboratory crop: edge of the window, plain wall and the door: ' + LAYOUT),
    'M09_GLOWNY': (MI + 'M09_UW_LABORATORIUM_TABLICA_glowny.jpg', 'laboratory room as seen from the middle, the layout authority, wins over wording: blackboard on the back wall, two chairs under it, windows ONLY on the right of that wall, bench with lamp at the left; copy its left-right layout, not its chalk sticks'),
    'M09_TAB_A': (RP + 'WYC_M09_tablica_A.png', 'blackboard in state A with its wooden frame and ledge: copy the chalk schematic and the frame; no people'),
    'M09_BLAT': (RP + 'WYC_M09_blat.png', 'laboratory bench with drawers and one lamp: look of the bench only'),
    'TAB_B_POLE': (RP + 'WYC_TABLICA_B_pole.png', 'blackboard face in state B, cropped above its ledge: copy ONLY the chalk schematic (including the short white arrow and the yellow check mark); it shows no ledge, no chalk sticks, no door and no windows'),
    'TABLICA_B': (MI + 'M09_UW_LABORATORIUM_tablica_B_v3.jpg', 'blackboard in state B: copy only the chalk schematic, NOT its chalk sticks on the ledge'),
    'M10_FULL': (RP + 'M10_mirrored.png', 'the kitchen, already mirrored: layout and look; stove at the left, round table at the right; it holds no people'),
    'M10_BL': (RP + 'WYC_M10_kuchnia_blizej.png', 'kitchen crop (stove, fridge, high chair, doorway, dresser, table): ' + LAYOUT),
    'M10_SP': (RP + 'WYC_M10_stol_przejscie.png', 'kitchen crop (table, doorway without a door, dresser, fridge): ' + LAYOUT),
    'M10_OKNO': (RP + 'WYC_M10_okno_zaslony.png', 'window wall crop, the authority for curtains and wall colour: a white sheer curtain at the LEFT of the window AND a thick dark-brown drape at its RIGHT on one wooden rod; no people'),
    'M10_SP2': (RP + 'WYC_M10_stol_przejscie.png', 'kitchen crop (table, doorway without a door, dresser): layout only; no people'),
    'M10_OKNO2': (RP + 'WYC_M10_okno_bez_plytek.png', 'window wall: white sheer curtain at the LEFT, thick dark-brown drape at the RIGHT; no people'),
    'M10_KUCH': (RP + 'WYC_M10_kuchenka_blat_lodowka.png', 'stove wall: dark grey stove, wooden counter with drawers, gold container and basket on the fridge, bare plaster; no people'),
    'M10_PODLOGA': (RP + 'WYC_M10_podloga_parkiet.png', 'floor crop, the authority for the floor: honey-brown wooden parquet boards and a small woven rug; no people'),
    'UJ830_LOD': (RP + 'WYC_UJ8-30_lodowka.png', 'accepted kitchen frame, fridge side only: look of fridge, basket, rug and high chair'),
    'SALA_POP': (RP + 'WYC_SALA_popoludnie_v6.png', 'dispatch room crop (wall screen with green map, grey cabinet, rows of desks with seated operators): ' + LAYOUT.replace('holds no people', 'shows background operators only')),
    'SALA_POP_BD': (RP + 'WYC_SALA_popoludnie_v6_bez_drzwi.png', 'dispatch room crop without the glass door (wall screen with green map, grey cabinet, rows of desks with seated operators): ' + LAYOUT.replace('holds no people', 'shows background operators only')),
    'SALA_S_BD': (RP + 'WYC_SALA_widok_S_v5_bez_drzwi.png', 'back wall of the dispatch room with its long interior window, no door: layout only; ignore the number of operators in it'),
    'SALA_N': (RP + 'WYC_SALA_widok_N_v3.png', 'dispatch room crop looking down the central aisle to the wall screen: layout only'),
    'SALA_S': (RP + 'WYC_SALA_widok_S_v5.png', 'back wall of the dispatch room: layout only'),
    'M02_V6': (MI + 'M02_PSE_SALA_PL_glowny_v6.jpg', 'dispatch room and its grey two-door cabinet: look only, not its camera'),
    'UJ701_ST': (RP + 'WYC_UJ7-01_stanowisko.png', 'accepted frame, desks with monitors and the black desk telephone: look of the desks and the telephone only'),
    'UJ915': ('media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png', 'accepted frame of Marta: her face, hair and jacket only, not its camera'),
    'MARTA': ('media/scena5/klatki/UJ7-05_start_v4.jpg', 'accepted earlier frame of Marta in three-quarter view: face, hair, graphite jacket, black desk telephone; not its camera'),
    'TOMEK': (PO + 'TOMEK_35_sc2_B_12s.png', 'accepted earlier frame of Tomek: face, hair, light-blue shirt only'),
    'KRZESLO_UJ811': (RP + 'WYC_UJ8-11_krzesla.png', 'chair crop: wooden chair design only'),
    'VERA': (PO + 'VERA_P2_35_glowny.jpg', 'Vera reference: face, hair and clothes only'),
    'MAREK': (PO + 'DABROWSKI_P2_41_glowny.jpg', 'Marek reference: face, hair and clothes only'),
    'AGA_A': (PO + 'AGA_P2_mala_glowny.png', 'Aga reference A: face, hair and clothes only'),
    'AGA_B': (PO + 'AGA_P2_mala_sylwetka.png', 'Aga reference B: body proportions (large head, about four heads tall) and clothes'),
    'DYZ': (PO + 'DYZURNA_30_3_4_lewo.jpg', 'duty-officer reference, three-quarter view: face, high ponytail, cream blouse only'),
    'S2H': ('media/scena2/wideo/S2-H_klatka_3.5s.png', 'earlier-scene frame: ONLY the model of the grey two-door metal cabinet, not its camera'),
}

STYLE = ('STYLE: modern Japanese anime and manga, clean line art, soft cel shading, hand-painted feature-film anime backgrounds, '
         'semi-realistic proportions, muted natural colours, painted look, the same drawing style as the attached images. '
         'FORMAT: one still image, 16:9 landscape, full frame, no bars, no borders.')
LIGHT = {
    'lab': 'LIGHT: Warsaw about 29 years ago, late evening; only warm desk lamps, no ceiling lights; dark windows with night city lights; '
           'faded warm-neutral palette (beige, faded gold, olive, matte brown).',
    'lab_K1_bw': 'LIGHT: Warsaw about 29 years ago, late evening; only warm desk lamps, no ceiling lights; no window visible in the frame; '
                 'faded warm-neutral palette (beige, faded gold, olive, matte brown).',
    'lab_K3': 'LIGHT: Warsaw about 29 years ago, late evening; only warm desk lamps, no ceiling lights; the dark window glass appears only at the far right edge of the board wall; '
              'faded warm-neutral palette (beige, faded gold, olive, matte brown).',
    'lab_13': 'LIGHT: Warsaw about 29 years ago, late evening; only one warm desk lamp light on him from the frame-right, no ceiling lamp and no ceiling lights; window glass plain dark night, no city silhouettes, no buildings, at most two or three tiny far lit dots; faded warm-neutral palette (beige, faded gold, olive, matte brown).',
    'lab_B': 'LIGHT: Warsaw about 29 years ago, late evening; only warm desk lamps, no ceiling lights; window glass dark night with a few tiny far lit windows, no skyline; '
             'faded warm-neutral palette (beige, faded gold, olive, matte brown).',
    'sala_nomap': 'LIGHT: present day, afternoon; cool working light plus warm sun streaks.',
    'kit': 'LIGHT: Warsaw about 29 years ago, another day; warm ceiling lamp light plus daylight in the window; faded warm palette.',
    'sala': 'LIGHT: present day, afternoon; cool working light plus warm sun streaks from the windows; the wall screen shows ONE calm green map of Poland.',
}
ROOM = {
    'lab': ('ROOM (words override the pictures): exactly ONE green blackboard with an abstract schematic of rectangles and arrows in white and '
            'yellow chalk, no letters; exactly ONE white and ONE yellow chalk stick in the whole room; exactly TWO plain wooden chairs about one and a half '
            'metres in front of the board, seats facing it; the long laboratory bench with drawers stands ONLY along the west wall, about one and a half '
            'metres from the chairs to the bench; exactly ONE loose pile of paper sheets on the bench; two tall windows with ONE narrow wall pillar '
            'between them; ONE plain wooden door, lever handle on the right of the leaf seen from inside, hinges on the left, closed.'),
    'lab_K1': ('ROOM: exactly ONE green blackboard with an abstract schematic of rectangles and arrows in white and '
               'yellow chalk, no letters; exactly ONE white and ONE yellow chalk stick in the whole room; exactly TWO plain wooden chairs about one and a half '
               'metres in front of the board, seats facing it; the long laboratory bench with drawers stands ONLY along the west wall, about one and a half '
               'metres from the chairs to the bench; exactly ONE pile of papers on the bench; '
               'the left wall is plain with exactly ONE closed door, leaf and frame in polished brown wood, never white; the back wall has only the bench and its lamp.'),
    'lab_K1_17k': ('ROOM (image 1 wins over words): ONE green blackboard at the right; exactly ONE white and ONE yellow chalk stick in the whole room, on its ledge beside ONE sponge; '
                   'exactly TWO plain wooden chairs about one and a half metres in front of the board, seats facing it; the bench with ONE lamp stands ONLY along the west wall, about one and a half metres from the chairs to the bench; '
                   'ONE single neat stack of papers on it; the wall behind the bench is plain and smooth, no window; exactly ONE closed door at frame-left, brown wood with a dark frame.'),
    'lab_K1_09r3': ('ROOM (image 1 wins over words; no-chair frame): exactly ONE green blackboard at the right edge of the frame with an abstract schematic of rectangles and arrows in white and yellow chalk, no letters; '
                    'exactly ONE white and ONE yellow chalk stick in the whole room, on its ledge beside ONE sponge, nothing else on the ledge; behind the person only a plain wall with exactly ONE closed door at frame-LEFT, '
                    'leaf and frame in polished brown wood with a dark frame, never white; no window, no bench, no furniture and no chair in the frame.'),
    'lab_K1_18': ('ROOM (image 1 wins over words): ONE green blackboard at the right in state B; exactly ONE white and ONE yellow chalk stick in the whole room, on its ledge beside ONE sponge, nothing else on the ledge; '
                  'exactly TWO plain wooden chairs about one and a half metres in front of the board, seats facing it; the bench with ONE lamp stands ONLY along the west wall, about one and a half metres from the chairs to the bench; '
                  'ONE single neat stack of papers on it; the wall behind the bench is plain and smooth, no window; exactly ONE closed door at frame-left, brown wood with a dark frame.'),
    'lab_K3': ('ROOM (image 1 wins over words): exactly ONE green blackboard; windows ONLY on the right side of the blackboard wall, none at its left; the door is outside the frame; '
               'exactly ONE white and ONE yellow chalk stick in the whole room; exactly TWO plain wooden chairs stand side by side in the middle about one and a half metres in front of the board, seats facing it; '
               'the long bench with its lamp stands ONLY along the west wall, at the left, about one and a half metres from the chairs to the bench.'),
    'lab_K2': ('ROOM (the room crop wins over words about the layout): ONE green blackboard at the LEFT edge, abstract schematic in white and yellow chalk, no letters; '
               'exactly ONE white and ONE yellow chalk stick in the whole room, on its ledge unless held, plus ONE sponge; exactly TWO plain wooden chairs about one and a half '
               'metres in front of the board, seats facing it; the laboratory bench with drawers and ONE lamp stands ONLY along the west wall, the right-hand wall in this view, '
               'about one and a half metres from the chairs to the bench, ONE loose pile of paper on it; two tall windows with ONE narrow pillar in the back wall, a small lamp table under them; '
               'ONE closed brown door in the right-hand wall beyond the bench, lever handle on the right of the leaf, hinges on the left.'),
    'lab_K2_04': ('ROOM (the window crop wins): only the two night windows with ONE narrow pillar are visible behind Marek; everything else is outside this frame: ONE green blackboard at the LEFT edge; '
                  'exactly ONE white and ONE yellow chalk stick in the whole room: the white one only in Marek\'s hand far below the lower frame edge, the yellow one on the ledge beside ONE sponge, both outside the frame; '
                  'exactly TWO plain wooden chairs about one and a half metres in front of the board, seats facing it, outside the frame; '
                  'the bench stands ONLY along the west wall, about one and a half metres from the chairs to the bench, outside the frame.'),
    'lab_K2_ruce': ('ROOM (the room crop wins): ONE green blackboard at the LEFT edge, schematic in white and yellow chalk, no letters; '
                    'exactly ONE white and ONE yellow chalk stick in the whole room, both only in the two people\'s hands, none on the ledge, which holds only ONE sponge; '
                    'exactly TWO plain wooden chairs about one and a half metres in front of the board, seats facing it; the bench with ONE lamp stands ONLY along the west wall, '
                    'the right-hand wall, about one and a half metres from the chairs to the bench; two tall windows with ONE narrow pillar in the back wall; ONE closed brown door in the right-hand wall.'),
    'lab_K2_08': ('ROOM (the room crop wins): ONE green blackboard at the LEFT edge, schematic in white and yellow chalk, no letters; '
                  'exactly ONE white and ONE yellow chalk stick in the whole room, lying on the ledge beside ONE sponge, nothing else on the ledge; '
                  'exactly TWO plain wooden chairs about one and a half metres in front of the board, seats facing it, side by side, both occupied; the bench with ONE lamp stands ONLY along the west wall, '
                  'the right-hand wall, about one and a half metres from the chairs to the bench; two tall windows with ONE narrow pillar in the back wall, a small lamp table under them; ONE closed brown door.'),
    'lab_K2_13': ('ROOM (the window crop wins over words about the layout): the frame shows only the window wall: two tall night windows with ONE narrow pillar and plain wall; '
                  'elsewhere in the room, outside this frame: ONE green blackboard with a schematic in white and yellow chalk, exactly ONE white and ONE yellow chalk stick in the whole room, on its ledge, plus ONE sponge; '
                  'exactly TWO plain wooden chairs about one and a half metres in front of the board, seats facing it; the laboratory bench stands ONLY along the west wall, about one and a half metres from the chairs to the bench; '
                  'none of this is visible behind Marek.'),
    'lab_K4': ('ROOM (the room crop wins over words about the layout): the blackboard is behind the camera; exactly ONE white and ONE yellow chalk stick in the whole room, none in view; '
               'exactly TWO plain wooden chairs about one and a half metres in front of the board, seats facing it, side by side at the plain back wall right of the door, as the crop shows; '
               'the laboratory bench with drawers and ONE lamp stands ONLY along the west wall, the right-hand wall in this view, about one and a half metres from the chairs to the bench, '
               'ONE loose pile of paper on it; two tall windows with ONE narrow pillar in the left-hand wall, a small lamp table under them; '
               'the plain back wall has ONE closed brown door, lever handle on the right of the leaf, hinges on the left, and no window.'),
    'lab_K4_15k': ('ROOM (the room crop wins over words about the layout): the blackboard stands just outside the frame, only its near edge with the wooden frame and ledge cuts into the LOWER-LEFT corner of the frame, as in the accepted start frame, and holds exactly ONE white and ONE yellow chalk stick, the only chalk in the room; '
                   'exactly TWO plain wooden chairs about one and a half metres in front of the board, seats facing it, side by side at the plain back wall right of the door, as the crop shows; '
                   'the laboratory bench with drawers and ONE lamp stands ONLY along the west wall, the right-hand wall in this view, about one and a half metres from the chairs to the bench, '
                   'ONE loose pile of paper on it; two tall windows with ONE narrow pillar in the left-hand wall, a small lamp table under them; '
                   'the plain back wall has ONE closed brown door, lever handle on the right of the leaf, hinges on the left, and no window.'),
    'lab_K4_11': ('ROOM (the room crop wins): blackboard behind the camera; ONE white and ONE yellow chalk stick in the whole room, none in view; '
                  'exactly TWO plain wooden chairs about one and a half metres in front of the board, seats facing it: the only chairs in the room are the two the characters sit on; '
                  'the wall and floor right of Marek are empty up to the bench end; '
                  'the bench with ONE lamp stands ONLY along the west wall, about one and a half metres from the chairs to the bench; '
                  'windows in the left-hand wall; ONE closed brown door in the back wall.'),
    'lab_K2_18': ('ROOM (the room crop wins): the blackboard is outside this frame, no chalk in view; exactly ONE yellow chalk, exactly ONE white chalk: ONE white and ONE yellow chalk stick in the whole room; '
                  'exactly TWO plain wooden chairs about one and a half metres in front of the board, seats facing it; two chairs in total in the room; '
                  'the bench with ONE lamp stands ONLY along the west wall, the right-hand wall here, about one and a half metres from the chairs to the bench; '
                  'two tall windows with ONE narrow pillar at the left of the door; ONE closed brown door in the middle of the back wall.'),
    'kit': ('ROOM: a small old kitchen; electric stove with black spiral coil burners at the left, ONE pot WITH lid and ONE black enamel kettle; no range hood, no wall cabinets, no gas burners; a wooden counter, a cream fridge, a green child high chair '
            '(always EMPTY and untouched), a doorway without a door, a wooden dresser, a window with a net curtain and a sink at the right, and a round table '
            'with three chairs; the far hallway door stays closed.'),
    'kit_28': ('ROOM: a small old kitchen, mustard-yellow plaster walls; the WHOLE floor honey-brown wooden parquet with a small woven rug; '
               'bare plaster behind the stove and fridge; under the window only bare mustard wall and the sink counter; tiles only a narrow strip directly behind the sink; ONE framed picture in the room, above the high chair, none beside the window; '
               'window at the right: white sheer curtain at its left AND thick dark-brown drape at its right; dark grey electric stove, black spiral burners, ONE lidded pot, ONE black kettle; '
               'wooden counter with drawers between the stove and the cream fridge; gold container and wicker basket on the fridge; EMPTY green high chair; doorway without a door.'),
    'sala': ('ROOM: a dispatch room; the front wall has ONE wall screen with a green map of Poland, at its left a grey two-door metal cabinet and a plant, and a black speaker panel on each side of the screen; '
             'rows of desks facing the screen, each with two monitors, a keyboard and a black desk telephone; every desk in view has a seated '
             'working operator, softly out of focus, nobody else stands; a central aisle with cable trays; large windows in the right-hand wall with afternoon sun; '
             'the glass doors are closed.'),
    'sala_bd': ('ROOM: a dispatch room; the front wall has ONE wall screen with a green map of Poland, at its left a grey two-door metal cabinet and a plant, and a black speaker panel on each side of the screen; '
                'rows of desks facing the screen, each with two monitors, a keyboard and a black desk telephone; every desk in view has a seated '
                'working operator, softly out of focus; a central aisle with cable trays; large windows in the right-hand wall with afternoon sun; no door in view.'),
    'sala_ng': ('ROOM (the attached image wins over words): a dispatch room; the front wall has ONE wall screen with a green map of Poland, at its left a grey two-door metal cabinet and a plant, and a black speaker panel on each side of the screen; '
                'rows of desks facing the screen, each with two monitors, a keyboard and a black desk telephone; every desk in view has a seated '
                'working operator, softly out of focus; a central aisle with cable trays; large windows in the right-hand wall with warm afternoon light and plain sky, no recognizable building.'),
    'sala_zajete': ('ROOM (image 1 wins over words): the same dispatch room as in image 1, with the front wall screen and its ONE green map and the closed glass doors at the right; '
                    'every desk in view has a seated working operator, softly out of focus, except the one empty console beside Marta.'),
    'sala_blur': 'ROOM: a dispatch room, seen only as soft blurred wall and window light behind her: no screen, no map, no other desk in view.',
    'sala_blizej': ('ROOM (image 1 wins over words): the same dispatch room as in image 1: the wall screen with ONE green map, the grey cabinet and plant at its left, speaker panels, '
                    'rows of desks with seated operators softly out of focus, a central aisle with cable trays, large windows at the right with warm sun, no glass doors, no recognizable building outside.'),
    'sala_back': ('ROOM: a dispatch room seen toward its plain back wall with ONE long interior window; rows of desks, each with two monitors, a keyboard and a black desk telephone; '
                  'the wall screen, the large exterior windows and the glass doors are outside the frame.'),
    'sala_szafa': ('ROOM: a dispatch room; along its front wall stands ONE grey two-door metal cabinet, at the left of the wall screen with the green map of Poland; a potted plant at the left of the cabinet; '
                   'the room around it is only a soft blur; the glass doors are closed.'),
}
CAM = {
    'K1': 'CAMERA: static, standing eye height, in the corner by the windows at the RIGHT end of the blackboard, looking diagonally into the room; the blackboard runs along the RIGHT edge of the frame; the far bench wall meets the blackboard wall in the far corner; the closed door is in the wall at frame-LEFT, nearer the camera than its middle.',
    'K1b': 'CAMERA: static, standing eye height, in the corner at the RIGHT end of the blackboard, looking diagonally into the room; the blackboard runs along the RIGHT edge of the frame; the windows are BEHIND the camera; the closed door is in the plain wall at frame-LEFT, nearer the camera than its middle.',
    'K2': 'CAMERA: static, standing eye height, in the corner by the bench at the LEFT end of the blackboard, looking diagonally into the room; the blackboard runs along the LEFT edge of the frame; windows behind, then the door; the bench only at the right.',
    'K3': 'CAMERA: static, straight on to the board at board-centre height, in the middle of the room.',
    'K4': 'CAMERA: static, standing at the blackboard with its back to the board, looking toward the south wall with the closed door; windows at the LEFT of the frame, the end of the bench at the RIGHT.',
    'KA': 'CAMERA: static, wide view of the whole kitchen, the stove fully in frame at the left, nobody near the camera.',
    'KAb': 'CAMERA (nearer): static, the same direction as the wide kitchen view but nearer: round table, back chair, doorway and dresser, the stove at the left edge.',
    'KB28': 'CAMERA: static, chest height, level and straight, close two-shot: the two people fill the middle, stove edge at the far left, window at the right edge, a corner of the round table at the lower right.',
    'KB': 'CAMERA: static, from the window and sink side, turned about forty-five degrees to the right of the main view, looking at the table and the doorway; dresser and doorway behind.',
}
VERA = ('Vera, a woman of about 35: tall, angular face, high cheekbones, pale blue-grey eyes, thin straight eyebrows, no make-up; shoulder-length '
        'light-blond hair loosely pinned back; navy almost black long-sleeve top with round neckline; dark-graphite straight trousers; black flat shoes; '
        'no apron, no jewellery.')
MAREK = ('Marek, a man of about 41: angular face, strong straight dark brows, dark-brown eyes, clean-shaven; short tousled dark-brown hair; grey-olive '
         'collared shirt with chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, no glasses.')
AGA = ('Aga, a young child with child proportions (large head, the whole figure about four heads tall): round cheeks, big dark-brown eyes, soft brows, '
       'fair skin; dark-brown chin-length bob with a slight side parting; plain dusty-pink sweater with round neckline; loose slate-blue trousers; '
       'white sneakers; no bows, no clips, no print.')
MARTA = ('Marta, a woman of about 38: focused intelligent face, alert brown eyes; dark-brown hair in a LOW loose bun with a few strands at the face; '
         'dark-graphite loose zip jacket with a stand collar over a dark T-shirt; dark straight trousers; dark shoes.')
TOMEK = ('Tomek, a man of about 35: slightly tired everyday face, soft jaw, warm hazel eyes; short tousled brown hair; light-blue collared shirt, '
         'sleeves rolled to the elbows, top button open; navy trousers; brown shoes; empty hands.')
DYZ = ('the duty officer, a woman of about 30: pleasant attentive face, small nose, dark eyes, soft eyebrows; long dark-brown hair in a HIGH ponytail '
       'with a few strands at the face; cream-white collared blouse; dark high-waisted trousers; black flat shoes.')
PERS = {'V': VERA, 'M': MAREK, 'A': AGA, 'T': MARTA, 'O': TOMEK, 'D': DYZ}
NAZWY = {'V': 'Vera', 'M': 'Marek', 'A': 'Aga', 'T': 'Marta', 'O': 'Tomek', 'D': 'the duty officer'}
REFOS = {'VERA': 'V', 'MAREK': 'M', 'AGA_A': 'A', 'MARTA': 'T', 'UJ915': 'T', 'TOMEK': 'O', 'DYZ': 'D'}
LICZ = ['ZERO', 'ONE', 'TWO', 'THREE']
AVOID = ('text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, film grain, '
         'extra fingers, extra hands, extra limbs, duplicated person, extra person, extra chair, bowing')
AVOID_KIT = 'range hood, gas stove, steel kettle, wall cabinets'
ROLA_ZAL_SAMA = 'the accepted start frame of this same shot: keep its camera, framing, room, light and props exactly; only the poses named below change'
ROLA_ZAL_INNA = 'the accepted earlier frame of this scene: keep its room, light, props and the look of the people; not its camera'


def zal_rola(idz, sama):
    return ROLA_ZAL_SAMA if sama else ROLA_ZAL_INNA


# klatka: (id, paczka, pokoj, swiatlo, kamera, refs, osoby, tlo_osob, shot, avoid+, zal, opcje)
F = []


def f(id_, pacz, room, cam, refs, osoby, shot, avoid='', zal=(), sama=False, **kw):
    F.append(dict(id=id_, paczka=pacz, room=room, cam=cam, refs=list(refs), osoby=osoby, shot=shot, avoid=avoid, zal=list(zal), sama=sama, **kw))


# ---------------- A: laboratorium K1/K3 ----------------
f('UJ8-01_START', 'A', 'lab', 'K3', ['M09_GLOWNY', 'M09_TAB_A'], '',
  'SHOT: close shot of the green blackboard filling most of the frame in its dark-brown wooden frame, seen straight on; on all four sides the outer edge '
  'of the wooden frame meets the ochre plaster wall in one clean warm brown line, with no light, cream or grey hairline; the wall shows as a band around '
  'the board. Board state A: the chalk schematic exactly as in the attached crop; the space between the two central rectangles is clean dark green. On the '
  'continuous wooden ledge along the bottom lie exactly ONE white chalk stick and exactly ONE yellow chalk stick and ONE sponge at the far RIGHT; nothing else, no grey chalk, no grey or green stick, no white block. '
  'Room layout as in image 1: the windows are only on the RIGHT of the blackboard wall, never at its left; no door in the frame; exactly TWO wooden chairs stand side by side under the board in the middle, never three. An empty quiet room: no people, no hands. '
  'Warm lamp light falls from the frame-left and fades toward the frame-right edge.',
  'people, hands, shadow of a person, third chalk stick, grey chalk, grey stick, green stick, white block, third chair, door, window at the left',
  light='lab_K3', roomk='lab_K3', uwaga='KONFLIKT ZRODEL z G (rysunek "linia w linie jak v3") zamkniety: rysunek stanu A z przyjetej M09 (wycinek), bez obrazu GPT (ECHO-258)')
f('UJ8-02_START', 'A', 'lab', 'K1b', ['K1_POKOJ', 'M09_TAB_A', 'VERA', 'MAREK'], 'VM',
  'SHOT: wide shot at standing eye height; image 1 wins over any wording about the layout. Vera stands frame-LEFT, nearer the camera, about half a metre from the board, '
  'opposite the gap between the two central rectangles, her RIGHT hand with the yellow chalk lowered. Marek stands frame-RIGHT, '
  'farther away, also about half a metre from the board, his RIGHT hand with the white chalk raised at the board. Both face the board, '
  'three-quarter view. The two wooden chairs stand EMPTY behind the two people; no chair is nearer to the camera than the people. '
  'Windows are only behind the camera, never in frame. Both chalk sticks are only in their hands; the chalk ledge is empty. Board state A (no short white arrow between the two central rectangles yet).', 'chairs nearer than the people, chalk on the ledge, window in frame, second door',
  uwaga='tablica w stanie A (G w. 307 i blok 2), wiec wycinek M09 a nie TABLICA_B z planu; plan wskazuje TABLICA_B: patrz raport (sprzecznosc zrodel); r3 = ostatnia proba (EVAL_UJ8-02_START_r2)')
f('UJ8-03_START', 'A', 'lab', 'K1b', ['K1_POKOJ', 'K1_DRZWI', 'TABLICA_B', 'VERA'], 'V',
  'SHOT: medium shot of Vera alone from the waist up, three-quarter view, looking frame-RIGHT toward the blackboard. The blackboard runs along the RIGHT '
  'edge of the frame, in state B: the same chalk schematic as the attached board crop, with a short white arrow and a small yellow check mark between '
  'two central rectangles. She holds exactly ONE yellow chalk stick in her RIGHT hand, lowered. Exactly one white chalk stick exists in the whole room, none loose on the ledge; the ledge holds no chalk. '
  'Behind her at frame-LEFT the door leaf and frame in polished brown wood, never white, as in the attached door crops. Two wooden chairs are visible. Calm, '
  'precise, focused face, mouth closed. Nobody else is in the frame.', 'second chalk stick, extra white chalk on the ledge, Marek, shoe on the floor, white door',
  uwaga='przeklad UJ8-03 (SEEDREAM-UJ8-03-PRZEKLAD): z FIX zostaje tylko usuniecie drugiej bialej kredy; zadnego wymogu kredy Marka, Vera sama; r2: dodane ref drzwi K1 i brazowe drzwi (EVAL_UJ8-03_START_r1)')
f('UJ8-05-06_START', 'A', 'lab', 'K1b', ['K1_POKOJ', 'TABLICA_B', 'VERA', 'MAREK'], 'VM',
  'SHOT: close two-shot from a lower camera at chest height. Vera frame-LEFT, nearer; Marek frame-RIGHT, farther; they stand shoulder to shoulder '
  'facing the blackboard, three-quarter view toward the camera, both looking at the schematic (state B: short white arrow and yellow check '
  'between two central rectangles), not at each other. Vera holds the yellow chalk in her RIGHT hand; Marek holds ONE white chalk stick in his RIGHT hand, no second white chalk. TWO identical '
  'wooden chairs stand side by side, one slightly behind the other, both clearly visible between the characters and the bench, as in image 1; never one chair. Windows are behind the camera and NOT visible; the left wall of the frame is a plain wall with the ONE closed door nearer the camera. '
  'Focused faces, mouths closed.',
  'extra door, second door, window in frame, second white chalk, view from above')
f('UJ8-09_START', 'A', 'lab', 'K1b', ['K1_POKOJ_BK', 'VERA'], 'V',
  'SHOT: close-up of Vera alone, framed from the chest up, three-quarter view, looking frame-RIGHT toward Marek, who is outside the frame. Her head is in the middle of the frame and her navy top '
  'with the round neckline fills the lower half of the picture. Calm, curious face, mouth closed. Behind her the plain wall: the brown door at frame-LEFT, and at the RIGHT edge of the frame the edge of the blackboard (state B) with its ledge, '
  'where lie ONE white and ONE yellow chalk stick and ONE sponge. Only Vera is in the frame, nobody else: no legs, no shoes, no silhouette of Marek. There is NO chair in the frame: no chair at all, no chair back, no seat, no shadow of one. '
  'No window in the frame; the background is softly out of focus.',
  'chair, two chairs, second chair, empty chair, chair back, window, bench, Marek, legs, shoes, trousers, headless figure, second person, shadow of a chair',
  light='lab_K1_bw', roomk='lab_K1_09r3',
  uwaga='r3 (ostatnia, 3/3): ECHO-286 (decyzja wlasciciela 2026-12-11, odp. A), wyjatek od ECHO-263 tylko dla tej klatki: kadr od piersi bez krzesel i mebli, ref K1 bez krzesel (WYC_K1_pokoj_drzwi_tablica_bez_krzesel.png); wariant z PROPOZYCJA_UJ8-09_START_r3_bez_krzesel.json; r2: krzeslo w tle (EVAL_UJ8-09_START_r2)')
f('UJ8-12_START', 'A', 'lab', 'K1', ['K1_BLAT', 'VERA'], 'V',
  'SHOT: close-up of Vera alone, head and shoulders, seated, three-quarter view, looking frame-RIGHT at Marek, who is outside the frame; quiet, serious '
  'face, mouth closed, the whole mouth clearly visible. The BENCH behind her: one continuous run of brown wooden drawer cabinets with small metal pulls '
  'under a light-grey worktop, reaching down to the bottom edge of the frame; on the worktop exactly ONE desk lamp and exactly ONE loose pile of '
  'blank paper sheets, with plain worktop and plain wall between them; the whole bench softly out of focus. Blackboard edge at the right with ONE white '
  'and ONE yellow chalk stick on its ledge.', 'second lamp, second pile of paper, seam in the wall, Marek', warunek='UJ8-12',
  uwaga='plan: od nowa dopiero po nieudanej edycji lokalnej 0 USD (ECHO-279 plan); kod wymaga --po-edycji-lokalnej UJ8-12_START')
f('UJ8-17_START', 'A', 'lab', 'K1b', ['K1_POKOJ', 'TABLICA_B', 'VERA', 'MAREK'], 'VM',
  'SHOT: medium shot of Vera seated on her wooden chair, looking frame-RIGHT toward Marek. In the background on the right Marek stands small and softly '
  'out of focus at the laboratory bench with his back to the camera, holding the pile of papers. Solid plain wall behind the bench, no window, no sky, no city. Exactly ONE door in the whole room, at frame-left, CLOSED; the far wall behind Marek has NO door. '
  'The other wooden chair stands EMPTY about one and a half metres from the board. The blackboard at the right edge is in state B (short '
  'white arrow and yellow check between the central rectangles); exactly ONE white and ONE yellow chalk on the ledge, nothing else. Calm face, mouth closed.', 'three windows, window, night cityscape, second chalk, door open, second door, door in the far wall, window in frame',
  light='lab_K1_bw',
  uwaga='G w. 319 "dwa okna" dotyczy starego obrazu; w K1 okna sa za kamera, wygrywa przyjeta ref K1 (ECHO-263); r2: jedne drzwi z lewej; KARTA UJ8-17 pisze drzwi "w glebi na srodku", ale baza K1 i EVAL: z lewej (patrz raport)')
f('UJ8-17_KONIEC', 'A', 'lab', 'K1b', ['VERA', 'MAREK'], 'VM',
  'SHOT (END FRAME): image 1 wins over any wording: copy its room, framing, camera position and distance, lamp light and props exactly; only the poses change. '
  'Vera is no longer seated: seen from behind, she walks calmly away from the camera toward the CLOSED door, about one and a half metres in front of it, not touching it. '
  'Her chair stands EMPTY exactly where it stood in image 1, the second chair in its place too. '
  'Marek is still small and soft at the bench in the background on the right, back to the camera, holding papers. '
  'Trousers of both people are one even dark colour, no stripes, no lighter side bands.',
  'window, night cityscape, door open, face of Vera toward the camera, wider framing, camera farther away, second door, second chalk, two separate sheets, striped trousers',
  zal=['UJ8-17_START'], sama=True, zal_pierwsze=True, light='lab_K1_bw', roomk='lab_K1_17k',
  uwaga='r2 wg EVAL_UJ8-17_KONIEC_r1: pierwszy ref = przyjety START r3 (--przyjeta UJ8-17_START=...r3.png); kadr jak START; sciana gladka bez okien; stos kartek; spodnie jednolite')
f('UJ8-19_START', 'A', 'lab', 'K3', ['TAB_B_POLE'], '',
  'SHOT: exactly the same close shot of the green blackboard as the attached accepted start frame of this insert (same framing, same wall band, same frame, '
  'same light, same windows at the right), but in board state B: the schematic now HAS one short extra white chalk arrow between the two central rectangles and one small yellow '
  'check mark next to it. The chalk ledge holds exactly TWO chalk sticks, one white and one yellow, and one sponge at its far right; ignore any sticks in the first image. '
  'No door visible anywhere in this shot; the right edge shows only the window wall, as in the accepted start frame, with the same window panes and no door leaf, no door frame and no handle. '
  'No people, no hands.',
  'people, hands, door, door leaf, door frame, door handle, brown door, extra window split, third chalk stick, many chalk pieces', zal=['UJ8-01_START'], sama=True,
  uwaga='r2 wg EVAL_UJ8-19_START_r1: bez drzwi (okna jak w UJ8-01), kreda 1+1; ref tablicy = lokalny wycinek WYC_TABLICA_B_pole (nad polka, bez kredy i drzwi)')
# ---------------- B: laboratorium K2/K4 ----------------
f('UJ8-04_START', 'B', 'lab', 'K2', ['UJ810_OKNA', 'K2_OKNA', 'MAREK'], 'M',
  'SHOT: very tight close-up of Marek alone, only his head and the top of his shoulders; the lower frame edge cuts across the upper chest, just below the collar, so no arm, no hand and no chalk can be in the frame. '
  'Three-quarter view, looking frame-LEFT and slightly up; eyebrows slightly drawn together; mouth closed, the whole mouth clearly visible. '
  'BACKGROUND: of image 2 use ONLY the two night windows and the narrow pillar; ignore its lamp table, lamp, door and floor. '
  'The two tall night windows are close together, both equally wide; the wall pillar between them is narrow, each window about three times as wide as the '
  'pillar, as in the attached accepted frame crop; each window has exactly ONE vertical centre bar and horizontal bars continuous across it; behind both '
  'shoulders and in the gaps of his hair only dark night glass or the narrow pillar; windows, pillar and sill are softly and evenly out of focus. '
  'Nothing else is in the frame.',
  'second vertical bar, beige outline around the head, door, chair, grey chair back, bench, shoes, floor, lamp table, blackboard, blackboard ledge, any chalk, hand, arm, wide shot',
  roomk='lab_K2_04', uwaga='r3 wg EVAL_UJ8-04_START_r2: ciasniejszy kadr (glowa i bark, kadr konczy sie nad piersia), dlon z krega i listwa poza kadrem, w tle tylko okna; cztery frazy ECHO-263 zachowane (opis poza kadrem), bramka nietknieta')
f('UJ8-07_START', 'B', 'lab', 'K2', ['K2_SZ', 'TABLICA_B', 'VERA', 'MAREK'], 'VM',
  'SHOT (START FRAME): wide shot. Marek stands right at the blackboard, which runs along the LEFT edge of the frame, beside Vera, shoulders almost touching: '
  'Marek frame-RIGHT, nearer the camera; Vera frame-LEFT, a little farther. Both face the BOARD, three-quarter view from behind, '
  'faces turned to it; neither looks at the camera or the windows. Marek holds the WHITE chalk in his RIGHT hand, Vera the YELLOW chalk in her RIGHT hand. '
  'The ledge under the board holds only ONE sponge: no chalk, no chalk pieces, no check mark. The two EMPTY wooden chairs '
  'and the floor in front of the board are fully visible, about one and a half metres from the board, seats facing it. '
  'Board state B. Relaxed.', 'Marek at the windows, facing the camera, swapped chalk, chalk on the ledge, check mark on the ledge, chairs moved, third chair',
  roomk='lab_K2_ruce')
f('UJ8-07_KONIEC', 'B', 'lab', 'K2', ['VERA', 'MAREK'], 'VM',
  'SHOT (END FRAME): both now sit side by side on the two wooden chairs facing the blackboard, shoulders almost touching: Vera on the chair farther from the '
  'camera (frame-LEFT), Marek on the chair nearer the camera (frame-RIGHT). The chairs have NOT moved: exactly TWO chairs in the whole room, both occupied; the two chairs from the start frame are the ones they sit on, same positions; no empty chair anywhere, none in the foreground. Both pairs of shoes stay fully inside the frame, with a little more floor visible at the bottom edge, same camera position. Both chalk sticks (one white, one yellow) lie on the '
  'chalk ledge with one sponge and no other chalk. Neutral, relaxed faces, mouths closed, looking at the board.', 'chairs moved, person beside a chair, third chair, empty chair, chair in the foreground, cropped feet, extra chalk', zal=['UJ8-07_START'], sama=True)
f('UJ8-08_START', 'B', 'lab', 'K2', ['K2_BK', 'UJ810_OKNA', 'VERA', 'MAREK', 'KRZESLO_UJ811'], 'VM',
  'SHOT: medium shot of Marek seated on his wooden chair in the foreground, three-quarter view, looking frame-LEFT and up at the schematic (NOT at Vera), '
  'both hands on his knees, mouth closed. Vera sits on the chair immediately frame-LEFT of his, farther from the camera, softly out of focus, her face turned toward Marek, her eyes on his face, '
  'NOT at the camera; seats about half a metre apart. Exactly TWO chairs, side by side, both occupied: wooden chairs, square dark-wood legs, no metal tube frame. Board state B: short '
  'white arrow and yellow check between the two central rectangles. The ledge holds only ONE white chalk, ONE yellow chalk and ONE sponge.',
  'high heels, board in state A, chairs against the window wall, third chair, empty chair, chair in the foreground, Vera looking at the camera, extra chalk, second sponge',
  roomk='lab_K2_08', uwaga='r3 wg EVAL_UJ8-08_START_r2: nowy wycinek K2_BK (WYC_K2_bez_krzesel_bez_kredy: bez krzesel i bez kredy na polce), dwa krzesla obok siebie oba zajete, polka 1 biala + 1 zolta + 1 gabka, Vera patrzy na Marka')
f('UJ8-11_START', 'B', 'lab', 'K4', ['K4_DRZWI_BK', 'VERA', 'MAREK'], 'VM',
  'SHOT: close two-shot, straight on, of the two seated on plain wooden chairs facing the camera. Vera frame-LEFT looks frame-RIGHT at Marek with soft eyes, '
  'lips together in a calm straight line. Marek frame-RIGHT looks at the blackboard just above the lens, '
  'neutral face, mouth closed. THE DOOR is in the LEFT half of the frame behind Vera: ONE dark-brown wooden door in a matching frame, to the '
  'right of the window, with a strip of plain wall between window and door frame; hinge edge about a quarter of the frame width from the left edge, partly hidden behind Vera, '
  'lever handle in the gap between the two heads; closed. Behind Marek, the whole right half is plain warm painted wall. '
  'The only chairs in the room are the two the characters sit on; the wall and floor right of Marek are empty up to the bench end.',
  'door in the right half, patched lips, second door, window in the right half, blackboard, third chair, fourth chair',
  roomk='lab_K4_11', uwaga='r2: wycinek K4 bez krzesel (WYC_K4_okno_drzwi_bez_krzesel), fraza o dwoch krzeslach (EVAL_UJ8-11_START_r1)')
f('UJ8-13_START', 'B', 'lab', 'K2', ['K2_OKNO_FILAR', 'MAREK'], 'M',
  'SHOT: tight close-up of Marek alone from the chest up, seated, three-quarter view, looking frame-LEFT and up at the blackboard, which is outside the frame on the left. Quiet, '
  'warm face, mouth closed. The frame is tight: behind him only the window wall, two night windows with ONE narrow pillar between them, and plain wall, as in image 1; '
  'the glass is plain dark night; no floor and no furniture are visible. His chair is the ONLY chair visible: no chair back and no shadow of a chair in the frame. '
  'Nothing stands behind him: no legs, no feet, no person behind the table, no chairs behind him, no ceiling lamp, no city silhouettes.',
  'second chair, chair back, Vera, shadow of a chair, legs, feet, person behind the table, chairs behind him, ceiling lamp, city silhouettes, buildings, table, lamp table, floor',
  light='lab_13', roomk='lab_K2_13',
  uwaga='G: drobna/DU-3; plan: od nowa; r2: nowy wycinek K2_OKNO_FILAR (okna bez mebli), ciasniejszy kadr (EVAL_UJ8-13_START_r1)')
f('UJ8-15_START', 'B', 'lab', 'K4', ['K4_POKOJ', 'VERA', 'MAREK'], 'VM',
  'SHOT (START FRAME): medium shot, wider than a two-shot: both seated on the two wooden chairs facing the camera, Vera frame-LEFT, Marek frame-RIGHT, '
  'still looking at each other; the seats are about half a metre apart; both chairs fully visible. At the LEFT, in front of the windows, a small wooden '
  'table with ONE desk lamp and a few sheets. At the RIGHT edge the end of the laboratory bench with exactly ONE loose pile of paper sheets. The door '
  'behind them is closed.', 'chairs far apart, no table, no lamp table',
  uwaga='G: drobna (stolik); plan: od nowa')
f('UJ8-15_KONIEC', 'B', 'lab', 'K4', ['VERA', 'MAREK'], 'VM',
  'SHOT (END FRAME): Marek now stands at the laboratory bench at the RIGHT edge of the frame, side-on to the camera, both hands on the pile of papers; Vera '
  'still sits on her chair frame-LEFT, looking down; Marek\'s chair stands EMPTY in the same place. The door is closed. '
  'FOREGROUND, kept on purpose exactly as in the accepted start frame (image 3): in the LOWER-LEFT corner of the frame the near edge of the green blackboard with its wooden frame and ledge cuts into the picture, with ONE white and ONE yellow chalk stick on the ledge; nothing else of the board is visible.',
  'Marek sitting, board edge removed, extra chalk, second white chalk', zal=['UJ8-15_START'], sama=True, roomk='lab_K4_15k',
  uwaga='r2 wg EVAL_UJ8-15_START_r1 uwaga 1: swiadome utrzymanie krawedzi tablicy z kreda w lewym dolnym rogu; poprawiony sprzeczny zapis tablica za kamera tylko w KONIEC')
f('UJ8-16_START', 'B', 'lab', 'K2', ['K2_DB', 'VERA', 'MAREK'], 'VM',
  'SHOT: medium shot of Marek standing at the laboratory bench along the west wall, turned toward it, his face in three-quarter view from the front-right, '
  'eyes down at the papers, squaring exactly ONE pile of paper sheets with both hands; his mouth is closed and clearly visible. Vera sits on her chair '
  'farther from the camera at the LEFT edge of the frame, softly out of focus, looking at him; she wears black FLAT shoes. Vera sits on one of the two chairs, the other is EMPTY, '
  'neither stands against the board. Matter-of-fact face.', 'high heels, chairs against the board, third chair, extra chalk',
  uwaga='pierwsza do proby w paczce B (plan)')
f('UJ8-18_START', 'B', 'lab', 'K1b', ['VERA', 'MAREK'], 'VM',
  'SHOT (START FRAME): image 1 wins over any wording: copy its room, framing, camera position and distance, lamp light and props exactly; '
  'image 2 only for the blackboard, ledge and chairs. '
  'Vera stands still about one and a half metres from the CLOSED door, seen from behind, her face turned toward the door and NOT toward the camera, hand not on the handle. '
  'Both chairs EMPTY as in image 1. '
  'Marek stands small at the bench in the background on the right, back to the camera, pile of papers in his LEFT hand; his head is turned over his LEFT shoulder toward Vera, '
  'face in profile or hidden, eyes NOT toward the camera. Trousers one even dark colour, no stripes.',
  'Marek facing the camera, window, night cityscape, door open, Vera facing the camera, wider framing, second door, second chalk, chalk pieces on the ledge, sink, striped trousers',
  zal=['UJ8-17_KONIEC', 'UJ8-17_START'], sama=True, zal_pierwsze=True, light='lab_K1_bw', roomk='lab_K1_18',
  zal_role={'UJ8-17_KONIEC': 'the accepted end frame of the previous shot, the start of this one: keep its camera, framing, room, light, props and poses; only the named head turn changes',
            'UJ8-17_START': 'the same room earlier: its blackboard, ledge and chairs only'},
  uwaga='r3 (ostatnia) wg EVAL_UJ8-18_START_r2 i FC_PACZKA_B_r1: kamera K1b jak przyjete UJ8-17 (refy ciaglosci --przyjeta UJ8-17_KONIEC=...r2.png i UJ8-17_START=...r3.png, zal_pierwsze); tekst karty UJ8-18 (K2, drzwi w glebi na srodku, okna) kloci sie z przyjetymi obrazami K1b (drzwi z lewej, sciana gladka bez okien): wygrywa obraz, patrz raport')
for _z in F:   # paczka B: uklad pokoju i swiatlo wg baz K2/K4 (okna i drzwi tylko tam, gdzie je ma baza)
    if _z['paczka'] == 'B':
        _z.setdefault('light', 'lab_B')
        _z.setdefault('roomk', 'lab_K2' if _z['cam'] == 'K2' else 'lab_K4')
# ---------------- C: kuchnia ----------------
f('UJ8-21_START', 'C', 'kit', 'KB', ['M10_SP', 'MAREK', 'UJ830_LOD'], 'M',
  'SHOT: medium shot, three-quarter view of Marek alone, seated on the BACK chair of the round table, between the table and the dresser, the dresser '
  'right behind his back; the chair on the doorway side (frame-left) is EMPTY. He looks down at exactly THREE loose blank sheets of paper held in his LEFT '
  'hand; his mouth is closed and fully visible. Behind him the dresser and the doorway without a door; the back wall from the left: fridge, empty high '
  'chair, doorway. Absent-minded, relaxed face. Vera is not in the frame. Top-left corner shows only plain wall and ceiling above the stove: no cabinet, no hood, no shelf.', 'child at the table, Vera, chair against the dresser wall, text on the sheets, extra sheet on the table, hood over the stove, gas burners, cabinet or hood edge at frame top-left, extra sheet on the table')
f('UJ8-23_START', 'C', 'kit', 'KAb', ['M10_BL', 'MAREK', 'VERA', 'UJ830_LOD'], 'MV',
  'SHOT (START FRAME): medium-wide shot. Marek sits on the back chair of the table, in front of the dresser, body toward the camera, reading exactly THREE loose '
  'blank sheets held in his LEFT hand, all THREE sheets clearly visible and separate (not two), his right hand flat on the table, his eyes on the sheets; his face is turned toward the camera so that his whole '
  'mouth is clearly visible; mouth closed. The back chair under him is complete: seat, backrest and four legs on the floor. Vera stands at the stove at the '
  'frame-LEFT edge, side-on, stirring with exactly ONE wooden spoon in her RIGHT hand, mouth closed. The doorway is empty. The fridge nameplate is plain '
  'smooth metal without marks.', 'ghost leg under the table, text, marks on the fridge, only two sheets, frying pan, extra lid, gas burners',
  uwaga='G: drobna/DU-3; plan: od nowa (start lancucha 23 > 24 > 29)')
f('UJ8-23_KONIEC', 'C', 'kit', 'KAb', ['VERA'], 'V',
  'SHOT (END FRAME): Marek has left the kitchen. Vera stands at the stove at the frame-LEFT edge exactly as in the start frame, stirring with ONE wooden spoon in '
  'her RIGHT hand. Exactly THREE loose blank sheets lie on the table next to the plate, three sheets fanned apart with visible gaps. The back chair of the table stands complete, sharp and EMPTY, with '
  'seat, backrest and four legs on the floor, pushed back from the table toward the dresser by about half a seat width. Under the table clean wooden boards, '
  'the four table legs and the soft shadow of the table top. The doorway is empty. Keep the wooden wall shelf with two cutting boards and a bowl at the upper left, as in the start frame. '
  'The pot with its lid stands on the same burner as in the start frame. The back chair is clearly pulled back from the table, a full seat width, toward the dresser, farther than in the start frame.', 'ghost leg under the table, smear, Marek, chair against the table, missing shelf, pot on another burner',
  zal=['UJ8-23_START'], sama=True)
f('UJ8-24_START', 'C', 'kit', 'KA', ['M10_FULL', 'VERA', 'UJ830_LOD'], 'V',
  'SHOT (START FRAME): wide shot of the kitchen: Vera stands frame-LEFT at the stove stirring with exactly ONE wooden spoon in her RIGHT hand, mouth closed. The '
  'back chair of the round table, in front of the dresser, stands complete and EMPTY, with backrest, seat and four legs on the floor, pushed back from '
  'the table toward the dresser by about half a seat width. On the table exactly THREE loose blank sheets, a plate on a placemat and a mug with cutlery. '
  'The doorway is empty. Vera is the only person in the kitchen.', 'Aga, Marek, chair without legs',
  uwaga='G: drobna/DU-3; plan: od nowa')
f('UJ8-24_KONIEC', 'C', 'kit', 'KA', ['AGA_A', 'VERA'], 'AV',
  'SHOT (END FRAME): the small girl Aga now stands on Vera\'s frame-RIGHT side, half a step from the stove, looking up at her; Vera holds ONE wooden spoon in her '
  'RIGHT hand above the pot; Vera turns her head and looks down at Aga with a gentle smile. Aga does not touch the stove or the pot. The high chair is still EMPTY; Marek\'s chair is '
  'pushed back and EMPTY; the three sheets lie on the table. Mouths closed.', 'Aga touching the stove, Marek', zal=['UJ8-24_START'], sama=True)
f('UJ8-27_START', 'C', 'kit', 'KA', ['M10_FULL', 'AGA_A', 'AGA_B', 'VERA'], 'AV',
  'SHOT (START FRAME): medium-wide shot of the middle of the kitchen and the doorway. Vera stands frame-LEFT at the stove with the wooden spoon in her RIGHT hand. '
  'Aga stands next to her on her frame-RIGHT side, her whole figure about four heads tall with a larger head, looking UP at Vera. The doorway is EMPTY; '
  'Marek\'s back chair is pushed back toward the dresser and EMPTY, with no trace of a chair under the table. On the round table: a plate on a placemat, a mug '
  'with cutlery (no pencils) and exactly THREE loose blank sheets. Floor and shadow under the table are continuous. Mouths closed.',
  'Aga taller than four heads, chair trace under the table, bow, hair clip',
  uwaga='G: drobna/DU-3; plan: od nowa')
f('UJ8-27_KONIEC', 'C', 'kit', 'KA', ['MAREK', 'AGA_A'], 'MAV',
  'SHOT (END FRAME): Marek stands one step inside the doorway, bending toward Aga and smiling; Aga stands in front of him, her face in profile turned up to him; '
  'exactly ONE thick printout lies at the table edge nearest the doorway; on the round table also exactly THREE loose blank sheets, all clearly visible, a plate on a placemat '
  'and a mug with cutlery; Vera in the background frame-LEFT at the stove, holding ONE wooden spoon in her RIGHT hand, looks at Aga and Marek; the pot on the stove WITH its lid; '
  'the black kettle stands in the foreground as in the start frame.', 'second printout, Marek smiling with open mouth, Vera looking into the camera, two spoons, pot without lid, printout in the middle of the table, only two loose sheets, small kettle behind the pot',
  zal=['UJ8-27_START'], sama=True)
f('UJ8-28_START', 'C', 'kit', 'KB28', ['M10_SP2', 'M10_OKNO2', 'M10_KUCH', 'M10_PODLOGA', 'MAREK', 'AGA_A'], 'MA',
  'SHOT: close two-shot, waist up, level camera as in the wide kitchen view. Marek bends toward Aga, who stands in front of him looking up at him; his hands are about to take her under the arms; '
  'behind them the fridge, the doorway and the high chair; at the far left the dark grey stove and the counter. '
  'On the round table in the lower-right corner: a placemat with a plate, a mug with cutlery, exactly 3 loose sheets plus the thick printout at the edge nearest the doorway. Warm faces, mouths closed.',
  'radiator, heater, tall tile panel, Vera, Aga in the high chair, tiled floor, tiles behind the stove, second picture, picture beside the window, stove touching the fridge, silver stove, empty table, full-length figures, tilted camera, wide shot',
  roomk='kit_28', uwaga='ECHO-285: runda 6; r5 PASS-WITH-NOTES: kaloryfer pod oknem, wysoki pas plytek, 4-5 kartek, kadr pelna postac, pochylona perspektywa; refy bez zmian (wycinek okna bez kaloryfera i bez szerokiego pasa plytek)')
f('UJ8-29_START', 'C', 'kit', 'KA', ['M10_FULL', 'MAREK', 'AGA_A', 'VERA'], 'MAV',
  'SHOT: wide shot of the kitchen. Vera stands frame-LEFT at the stove, standing still, NOT stirring: her RIGHT hand holds exactly ONE wooden spoon: it '
  'hangs straight down at her side, tip pointing to the floor, forearm relaxed; her left hand is empty; she looks at them with a calm half-smile. In the back, between the table and the EMPTY '
  'high chair, in front of the doorway, Marek holds Aga in his arms: she sits on his LEFT forearm, his right hand on her back, her arms around his neck. '
  'Aga laughs happily with squinted eyes (her laughing mouth is the only open mouth allowed); Marek smiles with his mouth closed. On the table exactly THREE '
  'loose blank sheets, a plate on a placemat and a mug with cutlery, and exactly ONE thick printout on the edge of the table by the doorway. Marek\'s back chair '
  'is pushed back and EMPTY. The pot lid lies on the counter next to the stove.', 'Vera stirring, Aga on the floor', zal=['UJ8-24_START'],
  zal_role={'UJ8-24_START': 'the accepted earlier frame of this scene: room, light and props only, not Vera\'s pose'})
# ---------------- D: sala, Marta ----------------
SC = ' Marta is the only person in the foreground group; every other person is a seated working operator, small and soft.'
f('UJ9-03_START', 'D', 'sala', None, ['SALA_POP_BD', 'UJ701_ST', 'UJ915'], 'T',
  'CAMERA: static, standing eye height in the gap between Marta\'s fourth row and the fifth row, about two and a half metres behind her chair; the fifth row stays '
  'behind the camera. SHOT (START FRAME): medium-wide shot from behind and slightly to the right. Marta sits in the RIGHT half of the frame, three-quarter view '
  'from behind, on a swivel chair pulled in to her desk, her head right in front of her pair of monitors, the keyboard before her, a black pen in her RIGHT '
  'hand above the desk, her own black telephone to her RIGHT. Immediately to her LEFT in the same console stands the EMPTY desk of an absent colleague with its '
  'empty chair pulled back about half a metre, and a black desk telephone at its left end, handset on the hook, small green line light glowing; the desk is bare, '
  'no sheet of paper. Beyond it the central aisle with cable trays; in the depth at the upper left the wall screen with the green map; windows with afternoon '
  'sun at the right. Focused, neutral face, mouth closed.' + SC, 'Marta in front of the wrong monitors, telephone on her left, paper on the empty desk, glass door in the frame')
f('UJ9-03_KONIEC', 'D', 'sala', None, ['UJ915', 'UJ701_ST'], 'T',
  'SHOT (END FRAME, same camera, framing and light as the attached start frame): Marta\'s swivel chair is pushed back about half a metre from her desk and EMPTY; '
  'her desk holds ONE keyboard only (no second keyboard), her own telephone at its right end, and the black pen lies on it to the right of the keyboard. '
  'Marta STANDS right at the LEFT END of the empty neighbouring desk, to the LEFT of its pulled-back empty chair with a gap of air between her and the chair, '
  'close beside the black desk telephone that stands on that left end, three-quarter view from behind. She faces the telephone: her head is turned to the LEFT '
  'and slightly down, her eyes on the handset and its small green line light, NOT toward the monitors on the right. Her RIGHT hand is raised and hovers about ten '
  'centimetres above the handset, which still lies on the hook; her left arm hangs at her side. The neighbouring desk top is completely bare: no sheet of paper, '
  'no note, no second keyboard, only its black telephone, with no paper under the telephone and none on the join of the two consoles.' + SC,
  'handset lifted, sitting, looking at the monitors, paper on the desk, second keyboard', zal=['UJ9-03_START'], sama=True)
f('UJ9-04_START', 'D', 'sala', None, ['MARTA', 'UJ915'], 'T',
  'CAMERA: static, eye height in the central aisle at the left end of the desk, much closer than in image 1 but from the same side. '
  'SHOT: medium shot from the waist up of Marta alone, the same pose, framing and distance as image 2, standing at THE SAME DESK as in image 1. '
  'DESK: the black desk telephone stands at the lower LEFT of the frame on the near LEFT END of that one long desk, exactly as in image 1: handset on the hook along the LEFT side of the base, coiled cord beside it, small green line light. '
  'The desk top runs on from the telephone as ONE flat continuous surface, with the keyboard and two monitors standing on it behind the telephone, as in image 1. '
  'NO separate table, box or lower slab under the telephone; NO second telephone. '
  'MARTA: in the RIGHT half beside the left end of the desk, three-quarter view turned frame-LEFT toward the telephone; her RIGHT hand flat and relaxed directly ABOVE the handset, about ten centimetres over it, '
  'palm down, five natural fingers, NOT in front of the handset; left arm at her side; mouth closed.' + SC,
  'separate small table under the telephone, box under the telephone, lower slab, second telephone, glass door, glass partition, handset in the hand, hand in front of the handset, landmark tower in the window',
  zal=['UJ9-03_KONIEC', 'UJ9-04_START'], zal_pierwsze=True, roomk='sala_blizej',
  zal_role={'UJ9-03_KONIEC': 'the accepted wide frame of this same room and desk (Marta at its left end): authority for the desk, the telephone, the room and the light; not its camera or pose',
            'UJ9-04_START': 'the current close version of this shot: keep Marta (face, hair, jacket, pose, hand above the handset), camera height and framing; NOT its desk or the table under its telephone'},
  uwaga='r3 (ostatnia, 3/3), wariant B (ECHO-346): telefon na tym samym biurku co w planie ogolnym UJ9-03 (lewy koniec jednego biurka, blat ciagly z klawiatura i dwoma monitorami), nie na osobnym stoliku; Marta, poza i kadr jak w r2')
f('UJ9-05_START', 'D', 'sala', None, ['MARTA', 'UJ915'], 'T',
  'SHOT: close-up from the shoulders up of Marta alone, three-quarter view turned frame-LEFT, level camera, from the same side as the last attached image, closer and '
  'more frontal; the room behind her completely out of focus (anonymous windows). She holds the handset of the black desk telephone in her RIGHT hand at her RIGHT '
  'ear, the ear farther from the camera: her fingers are joined to her hand and to the raised forearm, and only the fingers and the edge of the handset show behind '
  'her cheek; the coiled black cord hangs down continuously toward the desk. Her mouth and the nearer cheek are fully visible. She listens, still, professional face, '
  'dry eyes, mouth closed.', 'detached fingertips, broken cord, landmark tower', zal=['UJ9-04_START'])
f('UJ9-06_START', 'D', 'sala', None, ['MARTA', 'UJ915'], 'T',
  'SHOT: big close-up of Marta\'s face from the chin to the forehead with a little margin, the same shot as image 1, with ONE group of changes only. FACE ANGLE: her face is almost FRONTAL, '
  'turned at most a quarter of the way toward frame-LEFT, so her nose points almost at the lens and both eyes and both cheeks are visible at nearly equal width; slightly lower camera; her face in the RIGHT half of the frame. '
  'SKIN: smooth, even skin of a woman of about 38, with no forehead lines, no frown lines, no crow\'s feet and no deep lines at the mouth, as in the faces of images 4 and 5. '
  'HANDSET: the black corded desk-telephone handset with a coiled spiral cord, the same as in image 3, is pressed to her right ear in her RIGHT hand and stays BEHIND her cheek and ear: '
  'only a narrow edge of it and a short bit of the cord show at the frame-left edge of her face, and it covers none of her face. The background stays one uniformly blurred wall or window light, as in image 1: '
  'no readable map, no wall screen, no second telephone, no empty chairs. Her mouth is fully visible and closed. Listening, eyes fixed, professional face.',
  'wall screen, map, second telephone, chair, smartphone, mobile phone, wrinkles, forehead lines, crow\'s feet, profile view, side view, handset in front of the cheek',
  zal=['UJ9-06_START', 'UJ9-04_START', 'UJ9-05_START'], zal_pierwsze=True, roomk='sala_blur', light='sala_nomap',
  zal_role={'UJ9-06_START': 'the current version of this close-up: keep its blurred background, warm window light, hair in a low bun, graphite jacket collar and the look of her eyes exactly; change only what is named below',
            'UJ9-04_START': 'the accepted earlier frame of this scene: the look of her face and her skin; not its camera',
            'UJ9-05_START': 'the accepted earlier frame of this scene: the black coiled handset, for the handset only; the background stays plain'},
  uwaga='r3 (ostatnia, 3/3), FC_SC8_r2 / EVAL_UJ9-06_START_r2: wyraznie 3/4 zamiast prawie en face, sluchawka cala przed policzkiem, zmarszczki mocniejsze niz w UJ9-04; obraz obowiazujacy r2 jako pierwszy ref, zmiana tylko tych trzech cech')
f('UJ9-07_START', 'D', 'sala', None, ['MARTA', 'UJ915'], 'T',
  'CAMERA: static, chest-up from the side, lower and closer to the desk than in image 1, from the same side. '
  'SHOT: Marta in the RIGHT half, three-quarter view turned frame-LEFT, holds the BLACK handset at her RIGHT ear with her RIGHT hand, the coiled cord running from the handset down to the base; her hand is joined to her wrist; '
  'the same pose, framing and distance as image 2. '
  'DESK: the black desk telephone (low slanted body, small display with a green light) stands at the lower LEFT edge of the frame on the near LEFT END of THE SAME long desk as in image 1, hook EMPTY. '
  'The desk top runs on from the telephone as ONE flat continuous surface, with the keyboard and two monitors standing on it behind the telephone, as in image 1. '
  'NO separate table, box or lower slab under the telephone; NO second telephone. '
  'Behind her as in image 1: the whole LEFT wall solid grey panelling with the cabinet and plant, no glass, no window; windows only at the RIGHT. Mouth visible and closed, calm face.' + SC,
  'separate small table under the telephone, box under the telephone, lower slab, grey handset, hook at the top, cord from the lower left, floating hand, glass partition, glass wall, second green map, second screen, reflection of a map',
  zal=['UJ9-03_KONIEC', 'UJ9-07_START'], zal_pierwsze=True, roomk='sala_blizej',
  zal_role={'UJ9-03_KONIEC': 'the accepted wide frame of this same room and desk (Marta at its left end): authority for the desk, the telephone, the room and the light; not its camera or pose',
            'UJ9-07_START': 'the current close version of this shot: keep Marta (face, hair, jacket, pose, handset at her right ear, spiral cord), camera height and framing; NOT its desk or the table under its telephone'},
  uwaga='r3 (ostatnia, 3/3), wariant B (ECHO-346): telefon na tym samym biurku co w planie ogolnym UJ9-03 (lewy koniec jednego biurka, blat ciagly z klawiatura i dwoma monitorami), nie na osobnym stoliku; Marta, poza i kadr jak w r2 (lokalny)')
f('UJ9-10_START', 'D', 'sala', None, ['MARTA', 'UJ915'], 'T',
  'SHOT: close-up from the shoulders up of Marta alone, three-quarter view turned frame-LEFT toward Tomek, who stands outside the frame on the left; level camera from the '
  'central aisle; behind her the console, the working operators and the windows with warm afternoon light, an anonymous city, all out of focus. Her arms hang at her '
  'sides, below the frame. Very calm face, dry eyes, mouth closed, both hands away from the face.', 'landmark tower, recognizable building, skyscraper, hands at the face, Tomek, glass door, door frame, glass panel, glass partition',
  zal=['UJ9-04_START'], roomk='sala_ng', warunek='DU2', uwaga='DU-2 domyslnie nie: kod wymaga --potwierdz-du2 UJ9-10_START; nowa klatka vs eksport 1920x1080 do potwierdzenia')
f('UJ9-13_START', 'D', 'sala', None, ['MARTA', 'UJ915'], 'T',
  'SHOT: the same shot as image 1 (Marta in this same room; its room, light, wall screen, cabinet, windows, her face, hair, jacket, pose and clenched fists win over any wording), '
  'with TWO changes only. CAMERA: a CLEARLY HIGHER camera, the lens well above her head height, looking DOWN at her at about twenty-five degrees, so the top of her head and her shoulders are seen clearly from above and the floor and desk tops show around her; '
  'still a waist-up shot. SHOULDERS: her shoulders are visibly lifted and tense, drawn up toward her ears, her neck short; both arms hang straight down along her sides, NOT crossed, '
  'both hands beside her hips are clenched into tight fists, knuckles whitened. Marta stands in the RIGHT half of the frame, three-quarter view turned frame-LEFT toward Tomek, who is outside the frame; she looks at him. '
  'The room is as in image 2: behind her the console, the working operators and the windows, softly out of focus. Too-calm, colourless face, dry eyes, mouth closed. '
  'The window shows only blurred trees and sky, no recognizable building.', 'arms crossed, crossed arms, hands folded on stomach, hands clasped, hands relaxed, drooping shoulders, low relaxed shoulders, eye-level camera, tears, smile, glass door, door frame, glass panel, glass partition, glass wall, narrow vertical niche with a turquoise frame, landmark tower, recognizable building, skyscraper, Tomek, hands at the face',
  zal=['UJ9-13_START', 'UJ9-10_START'], roomk='sala_ng', zal_pierwsze=True,
  zal_role={'UJ9-13_START': 'the current version of this shot: keep its room, light, her face, hair, jacket, three-quarter pose, arms along her sides and tight fists exactly; change only what is named below',
            'UJ9-10_START': 'the accepted earlier frame of this scene: its room, light, wall screen, cabinet and windows; not its camera'},
  uwaga='r3 (ostatnia, 3/3), FC_SC8_r2 / EVAL_UJ9-13_START_r2: kamera tylko minimalnie wyzej, ramiona slabo uniesione; obraz obowiazujacy r2 jako pierwszy ref, UJ9-10 START r1 jako drugi, zmiana tylko wysokosci kamery i ramion')
f('UJ9-14_START', 'D', 'sala', None, ['UJ915', 'UJ701_ST'], 'T',
  'SHOT (START FRAME): the same camera, framing and light as the last two attached images (medium-wide shot from behind and slightly to the right of Marta\'s desk). Marta\'s swivel '
  'chair is pushed back about half a metre and EMPTY; the black pen lies on her desk to the right of the keyboard; Marta stands in front of the empty neighbouring desk near the '
  'centre of the frame, to the LEFT of its pulled-back empty chair, already turned frame-RIGHT toward her own chair, her arms at her sides; the handset lies on the hook. '
  'Tomek stays outside the frame. Neutral, professional face, mouth closed.' + SC, 'Tomek in the frame', zal=['UJ9-03_START', 'UJ9-03_KONIEC'])
f('UJ9-14_KONIEC', 'D', 'sala', None, ['UJ915'], 'T',
  'SHOT (END FRAME): Marta sits at her OWN desk, the RIGHT one of the two, on her swivel chair pulled in close to the desk, facing her monitors, both hands resting on the keyboard; '
  'the black pen lies on this desk to the right of the keyboard and her telephone stands by its right monitor. The LEFT neighbouring desk, the one with the telephone with the '
  'green lamp, stays EMPTY (the only empty desk in view), its chair still pulled back about half a metre, its handset on the hook. Neutral, professional face, back straight, '
  'mouth closed. The windows on the right are plain panes of glass with thin frames and no door.' + SC, 'Tomek, Marta at the left desk, glass door, door frame, door handles in the windows', zal=['UJ9-14_START'], sama=True)
# ---------------- E: sala, Tomek, dyzurna, szafa ----------------
f('UJ9-01_START', 'E', 'sala', None, ['SALA_POP', 'UJ701_ST', 'UJ915', 'TOMEK'], 'TO',
  'CAMERA: static, standing eye height at the closed glass doors (right foreground), looking toward the front wall. SHOT: wide shot of the whole dispatch room, the same view as image 1, whose room, light, '
  'desks, people and the empty console beside Marta stay exactly as they are. ONE change only: the two desks nearest the camera, at the lower LEFT and at the RIGHT edge beside the glass doors, '
  'each have a seated operator in a plain shirt, seen from behind or in profile, hands on the keyboard, small and soft. Marta sits at her '
  'desk in the fourth row from the wall screen, in the RIGHT half of the frame, seen from behind, a black pen in her RIGHT hand, her left hand on the desk edge; an over-ear '
  'headset, a black smartphone and a mouse lie on HER desk and on no other. Immediately to her LEFT stands the EMPTY desk of the absent '
  'colleague, its chair pulled back about half a metre, its telephone handset on the hook. Tomek stands in '
  'front of the wall screen in the LEFT half of the frame, facing frame-RIGHT toward Marta, hands at his sides. '
  'Marta and Tomek are the only two named people; every other person is a seated operator.', 'pen in the left hand, loose cable, standing operators, empty desk at the lower left, empty desk at the right edge, headset on another desk',
  zal=['UJ9-01_START'], zal_pierwsze=True, roomk='sala_zajete', light='sala',
  zal_role={'UJ9-01_START': 'the current version of this shot: keep its camera, room, light, people and props exactly; change only what is named below'},
  uwaga='r3 (ostatnia, 3/3), FC_SC8_r2 / EVAL_UJ9-01_START_r2: dwa biurka na 1. planie puste (karta: zajete), sluchawki na pustym biurku zamiast na biurku Marty; obraz obowiazujacy r2 jako pierwszy ref, zmiana tylko tych dwoch biurek i sluchawek')
f('UJ9-02_START', 'E', 'sala', None, ['SALA_S_BD', 'DYZ'], 'D',
  'CAMERA: static, standing eye level close in front of the last row, looking toward the back wall; the other rows, Marta\'s console among them, lie behind the camera. SHOT: the same shot as image 1 (everything else stays exactly as in image 1), with THREE changes only. '
  'Tight medium shot from the waist up, the duty officer large in the frame, alone in the foreground, at her own desk in the last row. She stands, body three-quarter '
  'toward the camera. HEAD: turned only a quarter of the way toward frame-LEFT, so her face stays in three-quarter view with both eyes, the far cheek and the far ear side visible, NEVER a profile; her eyes look frame-LEFT toward the front of the room. '
  'BLOUSE: warm cream colour as in image 3, NOT pure white, with LONG sleeves hanging to the wrists and buttoned there, NOT rolled up. Arms relaxed along her sides, nothing in her hands; calm attentive face, mouth closed. Her '
  'own desk with her monitor, a blank keyboard and one black telephone fills the lower part of the frame; her chair is pushed in, below the frame. BACKGROUND: the frame shows ONLY her desk and, at the desks right behind it, exactly TWO '
  'seated operators, each at his or her own desk, monitor and chair, one at each side of her, facing the camera, hands on keyboard or mouse, eyes on the monitors, softly out of '
  'focus, one in a grey sweater, one in a white shirt. No other desk, no other chair and no empty workstation anywhere in the frame; '
  'The back wall behind them with one long interior window, soft; no exterior window, no glass door and no wall screen in the frame.',
  'empty chair, empty desk, empty workstation, wide shot, full-length figure, striped shoulders, logo on a monitor, handset in her hand, glass door in the frame, third operator, rolled sleeves, pure white blouse, profile view, side view',
  uwaga='r3 (ostatnia, 3/3), FC_SC8_r2 / EVAL_UJ9-02_START_r2: glowa blizej profilu niz 3/4, rekawy podwiniete, bluzka biala zamiast kremowej; obraz obowiazujacy r2 jako pierwszy ref, zmiana tylko tych trzech cech; wariant dyzurnej: DYZURNA_30_3_4_lewo (ECHO-270)', dyzurna=True, roomk='sala_back', light='sala_nomap', zal=['UJ9-02_START'], zal_pierwsze=True,
  zal_role={'UJ9-02_START': 'the current version of this shot: keep its camera, framing, desk, the two seated operators, back wall and light exactly; change only what is named below'})
f('UJ9-08_START', 'E', 'sala', None, ['TOMEK', 'UJ915'], 'TO',
  'CAMERA: exactly the camera of image 3 and no other: static, standing eye height behind Marta\'s console, looking diagonally toward the wall screen in the upper left; '
  'the same framing, the windows at the right. The right edge of the frame is only the row of windows and desks, '
  'as in image 3: NO glass door, NO door leaf, NO door frame, NO card reader and NO door handle anywhere.'
  ' SHOT (START FRAME): medium-wide two-shot. Marta stands exactly as at the end of image 3: '
  'at the left end of the empty neighbouring desk beside her own, three-quarter view from behind, head turned left and slightly down toward its black desk telephone, handset on the hook, hands at her sides. '
  'In the LEFT third of the frame, in the central aisle beside the floor cable trays, at the left end of the third row of desks, '
  'stands Tomek, about three metres from Marta, full figure, turned toward her and looking at her, eyebrows slightly drawn, arms at '
  'his sides, mouth closed. Behind him are third-row desks and seated operators; the wall screen is far beyond them, '
  'never directly behind his back. Marta and Tomek are the only two named people; the operators are seated.',
  'Tomek next to Marta, Tomek in front of the screen, Tomek under the screen, Tomek by the cabinet, glass door, door leaf, door frame, door handle, card reader, glass wall on the right, side view of Marta, Marta at another desk, wide shot from the door',
  zal=['UJ9-03_KONIEC'], sama=True, roomk='sala_bd')
f('UJ9-08_KONIEC', 'E', 'sala', None, ['TOMEK', 'UJ915'], 'TO',
  'CAMERA: exactly the camera of image 3: static, standing eye height behind Marta\'s console, looking diagonally toward the wall screen in the upper left; the same framing and room. '
  'Image 3 is the start frame and serves ONLY as the camera and the room: in it Tomek is still far away by the cabinet; in this frame he has now walked up and stands right at the left edge of Marta\'s desk, about one metre from her, large in the frame. '
  'SHOT (END FRAME): medium-wide two-shot. Marta stays exactly where she stood in image 3, at the black desk telephone, handset on the hook, feet in the same place; only her head and upper body have turned frame-LEFT toward Tomek, '
  'her face in three-quarter view looking at him, hands at her sides, mouth closed.'
  'In the central aisle, directly beside the left edge of her desk, at the height of her shoulder, stands Tomek, full figure, larger than in image 3, much closer to the camera; '
  'he faces frame-RIGHT, looking at her, eyebrows slightly drawn, arms at his sides, mouth closed. Behind him the seated operator at the left desk, as in image 3. '
  'Marta and Tomek are the only two named people.',
  'Tomek by the cabinet, Tomek far from Marta, Tomek at the left edge of the frame, Marta moved to the right, glass door, door frame, handset lifted, hands touching, third named person, missing operator, changed monitors',
  zal=['UJ9-08_START'], sama=True)
f('UJ9-09_START', 'E', 'sala', None, ['TOMEK', 'UJ915'], 'TO',
  'SHOT: tight chest-up two-shot from the side: Tomek in the LEFT half of the frame facing frame-RIGHT, leaning slightly toward Marta, eyebrows slightly raised; Marta in the RIGHT '
  'half facing frame-LEFT, looking at him with a neutral face; behind Marta the edge of the empty desk with the black desk telephone, handset on the hook; further back the '
  'rows of desks and the wall screen, softly out of focus. Mouths closed.', 'third named person', zal=['UJ9-08_KONIEC'])
f('UJ9-11-12_START', 'E', 'sala', None, ['TOMEK'], 'O',
  'SHOT: close-up from the shoulders up of Tomek alone, three-quarter view turned frame-RIGHT toward Marta, who stands outside the frame on the right; behind him the central '
  'aisle and the edge of the wall screen with the green map, softly out of focus. Eyebrows drawn together, eyes searching her face, mouth closed. Tomek is the only person in '
  'the foreground.', 'Marta in the frame', zal=['UJ9-08_KONIEC'])
f('UJ9-16_START', 'E', 'sala', None, ['S2H', 'M02_V6', 'SALA_POP_BD'], '',
  'CAMERA: static, at the eye height of a seated person, at the front-RIGHT of the cabinet, looking slightly up at it. SHOT: close shot of the grey two-door metal cabinet filling '
  'the centre of the frame, seen from the front-RIGHT: a narrow strip of its RIGHT side panel is visible along its right edge, its left side panel stays hidden behind the front; '
  'the top edge slopes gently down toward frame-LEFT. The cabinet has two vertical handles, a small box on top and a plain smooth nameplate; the doors are closed; no folder. It is the '
  'ONLY cabinet in the frame and it stands against the wall with the wall screen: the screen lies to the RIGHT of the cabinet, so along the frame-RIGHT edge runs a soft out-of-focus, '
  'wide vertical strip of the calm GREEN map. The potted plant stands at frame-LEFT right next to the cabinet; behind it only plain wall and soft blur, no second cabinet. '
  'A quiet empty corner of the room: no people, no desks in view.',
  'people, folder, text on the nameplate, left side of the cabinet, glass door, second cabinet, small cabinet in the background, green map at the left edge, desks',
  roomk='sala_szafa')


def zloz(z):
    refs = z['refs']
    lens = []
    for i, k in enumerate(refs, 1):
        lens.append(f'{i}) {REF[k][1]}.')
    n_zal = len(z['zal'])
    zal_l = []
    if z.get('zal_pierwsze'):   # przyjety obraz klatki poprzedniej jako PIERWSZY ref (obraz wazniejszy niz opis)
        lens = [f'{i + n_zal}) {REF[k][1]}.' for i, k in enumerate(refs, 1)]
        for j, idz in enumerate(z['zal']):
            zal_l.append(f'{j + 1}) {z.get("zal_role", {}).get(idz) or zal_rola(idz, z["sama"])}.')
        images = 'IMAGES: ' + ' '.join(zal_l + lens)
    else:
        for j, idz in enumerate(z['zal']):
            zal_l.append(f'{len(refs) + j + 1}) {z.get("zal_role", {}).get(idz) or zal_rola(idz, z["sama"])}.')
        images = 'IMAGES: ' + ' '.join(lens + zal_l)
    osoby = z['osoby']
    nm = len(osoby)
    if z['room'] == 'sala' and nm:
        rules = (f'RULES: draw the named people exactly once each ({", ".join(NAZWY[c] for c in osoby)}), '
                 'no extra named person and no reflection of a person; ')
    else:
        rules = f'RULES: EXACTLY {LICZ[nm]} {"person" if nm == 1 else "people"} in the whole frame, each ONCE; no extra person, no reflection, nobody near the camera; '
    rules += ('all mouths closed unless stated; five fingers on each visible hand, no extra hands or limbs; nobody bows; frame-left and frame-right are the viewer\'s '
              'left and right; furniture is solid; no readable text, letters, numbers or logos anywhere; static camera.')
    parts = ['MODE: new picture from this text; attached images are references, not drafts. Draw ONE new picture.', images, STYLE, LIGHT[z.get('light', z['room'])], ROOM[z.get('roomk') or ('lab_K1' if z['cam'] == 'K1b' else z['room'])]]
    cam = CAM.get(z['cam'], '') if z['cam'] else ''
    if cam:
        parts.append(cam)
    if osoby:
        parts.append('CHARACTERS (the same as in the attached references): ' + ' '.join(PERS[c] for c in osoby))
    parts += [z['shot'], rules, 'Avoid: ' + AVOID + (', ' + AVOID_KIT if z['room'] == 'kit' else '') + (', ' + z['avoid'] if z['avoid'] else '') + '.']
    return '\n'.join(parts)


def main():
    out = []
    for kol, z in enumerate(F, 1):
        p = zloz(z)
        out.append({'id': z['id'], 'klatka': z['id'].replace('_', ' ').replace('-05-06', '-05/06').replace('-11-12', '-11/12'), 'paczka': z['paczka'], 'kolejnosc_w_paczce': kol,
                    'zal': z['zal'], 'zal_pierwsze': bool(z.get('zal_pierwsze')), 'warunek': z.get('warunek'), 'refs': z['refs'], 'uwaga': z.get('uwaga'), 'prompt': p, 'slowa': len(p.split()),
                    'osoby': z['osoby'], 'dyzurna': bool(z.get('dyzurna'))})
    d = {'temat': 'SEEDREAM-PRZEJECIE-P0', 'zrodlo': 'autobot/zlecenia/PLAN-sc7-sc8-PRZEJECIE.md (495974e); ECHO-279, ECHO-280',
         'zasady': ['ECHO-257: Seedream 5.5 (Flash tylko test ECHO-281)', 'ECHO-258: FIX z G; bez obrazu wadliwego jako wejscia; odleglosci slowami',
                    'ECHO-259: komplet referencji przyjety (ECHO-263), bramka referencji w kodzie',
                    'ECHO-260: referencje uzywane ponownie, nic nowego nie generujemy; wycinki lokalne 0 USD',
                    'ECHO-263: opis slowny lab (4 frazy) w kazdym prompcie lab', 'ECHO-264: za oknem sali anonimowe miasto, bez Palacu',
                    'ECHO-280: bez limitu USD, maks. 3 rundy na zdjecie, STOP po przekroczeniu'],
         'limit_slow': 650, 'size': '2560x1440',
         'dyzurna': {'wybrany_wariant': 'DYZURNA_30_3_4_lewo', 'plik': PO + 'DYZURNA_30_3_4_lewo.jpg', 'decyzja': 'ECHO-270 (7 wariantow akceptowanych, wybor techniczny Operatora/Evaluatora)',
                     'uzasadnienie': 'UJ9-02 wymaga widoku 3/4 ze wzrokiem kadr-LEWO; ten wariant ma ja skierowana w lewo, widoczny wysoki kucyk, kolnierz i bialy kolor bluzki '
                                     '(oglad obrazow); inwentarz par. 4 P6 wskazuje glowny, potem 3_4_lewo; glowny jest frontalny, wiec zostaje poza wejsciem. '
                                     'Wybor potwierdza Evaluator przed platna generacja UJ9-02 (paczka E).'},
         'przeklad_UJ8-03': {'temat': 'SEEDREAM-UJ8-03-PRZEKLAD', 'tresc': 'z FIX zostaje tylko: usunac druga biala krede, schemat tablicy jak w stanie B z przyjetej tablicy, geometria K1 slowami; '
                             'ZADNEGO wymogu kredy Marka (Vera sama w kadrze, Marek poza kadrem); jedna zolta kreda w prawej rece Very',
                             'zrodla': 'STATUS_WERYFIKACJI_2026-12-10.md:308; autobot/DECYZJE.md:1682; autobot/REJESTR_TEMATOW.md:190'},
         'referencje': {k: {'plik': v[0], 'rola': v[1]} for k, v in REF.items()}, 'klatki': out}
    with open(os.path.join(REPO, OUT), 'w', encoding='utf-8') as fh:
        json.dump(d, fh, ensure_ascii=False, indent=1)
        fh.write('\n')
    mx = max(out, key=lambda x: x['slowa'])
    print(len(out), 'klatek; max slow', mx['slowa'], mx['id'], '; sr', sum(x['slowa'] for x in out) // len(out))
    for x in out:
        if x['slowa'] > 600:
            print('  >600:', x['id'], x['slowa'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
