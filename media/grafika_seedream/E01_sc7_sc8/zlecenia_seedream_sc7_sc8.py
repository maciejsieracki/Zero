#!/usr/bin/env python3
"""Zlecenia Seedream 5.5 dla wadliwych klatek E01 sc7-sc8 (temat KLATKI-sc7-sc8-SEEDREAM-PRZYG, ECHO-253), runda 2.

Uzycie (z katalogu glownego repo):
  python3 -I media/grafika_seedream/E01_sc7_sc8/zlecenia_seedream_sc7_sc8.py            DRY-RUN (domyslnie, 0 zadan sieciowych)
  python3 -I media/grafika_seedream/E01_sc7_sc8/zlecenia_seedream_sc7_sc8.py --zapisz   DRY-RUN + zapis ZLECENIA_sc7_sc8.json
  python3 -I ... --generuj --fix-z F --limit-usd N --tylko ID[,ID]                      PLATNE (wymaga zgody Q96)
  python3 -I ... --generuj --pilot [--model 5.0-flash] --limit-usd N --tylko ID[,ID,ID] PILOT: FIX z C/D, najwyzej 3 klatki,
                                                                                        wyniki/pilot/<klatka>_<model>_v1.png

Zasady:
- Zrodlo kazdego punktu FIX/negatywu: plik, linia i kotwica; dry-run sprawdza, ze kotwica stoi w tej linii, a tekst
  zrodla jest zapisany doslownie w JSON (`tekst_zrodla`). Prompt jest po angielsku (`tekst_en`, przeklad punktu;
  instrukcje procesu, np. o maskach i paczce, nie ida do promptu - decyzja orkiestratora po EVAL 052a084, pkt 4).
- Referencje: tylko pliki z zapisanym odbiorem (plik i linia odbioru w REFERENCJE).
- Bez --generuj skrypt nie importuje modulow sieciowych; hak audytu liczy proby polaczen (wynik: 0).
- --generuj: kod 2 bez --limit-usd albo --tylko, bez --fix-z F (poza --pilot), przy blokadzie D6, albo gdy rejestr wydatkow + koszt > 7 USD (ECHO-254).
- Naglowek autoryzacji jest stala: `Authorization: Bearer proxy-injected` (klucz wstrzykuje proxy).
"""
import hashlib, json, os, re, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc7_sc8/'
JSON_OUT = TU + 'ZLECENIA_sc7_sc8.json'
REJESTR = TU + 'REJESTR_WYDATKOW_SEEDREAM.json'
LIMIT_LACZNY_USD = 7.0   # ECHO-254 (autobot/DECYZJE.md, decyzje po EVAL 052a084, pkt 5)
AUTH = 'Bearer proxy-injected'
W = 'media/grafika_wyniki/E01_sc7_sc8/'
A = 'media/grafika_api/'
ST = A + 'STATUS_WERYFIKACJI_2026-12-10.md'
INW = A + 'INWENTARZ_KLATEK_sc7_sc8.md'
FCb, FCc, FCd = ('docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_%s.md' % x for x in 'bcd')
EVd = 'docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_P01_d_r1.md'
BR = 'media/E01_wspolne/bramka_klatek.py'
DEC = 'autobot/DECYZJE.md'
CENA_ZR = 'docs/research/ZERO-RESEARCH-010-klatki-alternatywy/EVAL_r1.md'

# --- Parametry API Seedream 5.5 (zrodla w repo: plik i linia) ---
API = {
    'endpoint': 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations',
    'endpoint_zrodlo': 'media/scena5/klatki/gen_obrazy_S6_r6c.py:12; narzedzia/zero_gen/seedance_client.py:33',
    'model': 'dola-seedream-5-5-261028',
    'model_zrodlo': 'media/scena5/klatki/gen_obrazy_S6_r6c.py:13; narzedzia/zero_gen/seedream_client.py:48',
    'wiele_obrazow': 'pole "image" = lista data-URL w kolejnosci (seedream_client.py:114-125)',
    'size': '2560x1440',
    'size_zrodlo': '16:9; zakres pikseli [1280x720, 2880x2880] seedream_client.py:21-22,61-62; README zero_gen:271-273',
    'limit_referencji': 10,
    'limit_zrodlo': 'narzedzia/zero_gen/seedream_client.py:14 i :57; README zero_gen:190-191; ' + CENA_ZR + ':11',
    'negatyw': 'API nie ma pola negative (seedream_client.py:114-125); negatyw dopisany na koncu promptu jako "Avoid:"',
    'cena_usd_obraz_2k': 0.035, 'cena_usd_wejscie': 0.008,
    'cena_zrodlo': CENA_ZR + ':11 (0,035 USD za obraz 2K, 0,008 USD za obraz wejsciowy)',
    'klucz': 'Authorization: ' + AUTH,
}

# --- Modele (przelacznik --model, domyslnie 5.5). Ceny: CENA_ZR w. 11 (decyzja orkiestratora, dodatek do rundy 2).
ZEST = 'docs/research/ZERO-RESEARCH-010-klatki-alternatywy/zestawienie.md'
MODELE = {
    '5.5': {'model': 'dola-seedream-5-5-261028', 'model_zrodlo': API['model_zrodlo'], 'endpoint': API['endpoint'],
            'potwierdzony': True, 'usd_obraz': 0.035, 'usd_wejscie': 0.008, 'limit_referencji': 10,
            'cena_zrodlo': CENA_ZR + ':11 (0,035 USD za obraz 2K, 0,008 USD za obraz wejsciowy)'},
    '5.0-flash': {'model': 'dola-seedream-5-0-flash-260915',
                  'model_zrodlo': DEC + ':1662-1664 (wlasciciel z konsoli BytePlus, "Seedream 5.0 Flash aktywowany"); '
                                  + ZEST + ':127; cennik https://docs.byteplus.com/en/docs/modelark/model-pricing (odczyt 2026-12-10)',
                  'endpoint': API['endpoint'],
                  'endpoint_zrodlo': 'ZALOZENIE: ten sam endpoint co dla 5.5 (' + ZEST + ':127 "ten sam host i klucz")',
                  'potwierdzony': True, 'usd_obraz': 0.018, 'usd_wejscie': 0.0, 'limit_referencji': 10,
                  'cena_zrodlo': CENA_ZR + ':11 (Flash 0,018 USD za obraz, do 10 referencji); wejscia bez oplaty: cennik '
                                 'https://docs.byteplus.com/en/docs/modelark/model-pricing (odczyt 2026-12-10) i ECHO-257 '
                                 '(' + DEC + ':1661)'},
}
MODEL = '5.5'

# --- Referencje z odbiorem: (sciezka, sha_z_odbioru lub None, [(plik, linia, kotwica)]) ---
ZATW = 'media/referencje/postacie/AGA_P2_mala_zatwierdzenie.md'
REFERENCJE = {
    'UJ8-10_START': (W + 'eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png',
                     'eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474',
                     [(A + '2026-12-10_weryfikacja_UJ8-10_eksport/FC_r3.md', 9, 'eed8e95ee368'), (ST, 25, 'GRAF-API-014 r3')]),
    'UJ8-22_START': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png', 'a6eba878…1470', [(BR, 22, 'UJ8-22')]),
    'UJ8-25_START': (W + 'poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png', '18ef01cd…', [(BR, 25, 'UJ8-25')]),
    'UJ8-26_START': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png', 'a4c39a0c…630b', [(BR, 28, 'UJ8-26')]),
    'UJ8-30_START': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png', '4e9895fa…f920', [(BR, 31, 'UJ8-30')]),
    'UJ9-15_START': (W + 'poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png', '67fca974…87486e', [(BR, 34, 'UJ9-15')]),
    'AGA_A': ('media/referencje/postacie/AGA_P2_mala_glowny.png', None, [(ZATW, 5, 'AGA_P2_mala_glowny.png'), (DEC, 1272, '341bb68')]),
    'AGA_B': ('media/referencje/postacie/AGA_P2_mala_sylwetka.png', None, [(ZATW, 6, 'AGA_P2_mala_sylwetka.png'), (DEC, 1272, '341bb68')]),
    'SALA_PSE': ('media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg', None,
                 [(DEC, 926, 'REF_sala_pelna_FINAL_do_akceptacji')]),
    'M09': ('media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg', None,
            [(ST, 128, 'M09'), (DEC, 1643, 'M09 i UJ7-01_start_v5')]),
    'UJ7-01_v5': ('media/scena5/klatki/UJ7-01_start_v5.jpg', None,
                  [(A + '2026-12-10_weryfikacja_UJ8-11v2_UJ9-01v2/FC.md', 25, 'UJ7-01_start_v5'), (ST, 72, 'UJ7-01_start_v5'),
                   (DEC, 1643, 'M09 i UJ7-01_start_v5')]),
    'VERA_P2': ('media/referencje/postacie/VERA_P2_35_glowny.jpg', None,
                [('docs/produkcja/grafika/FC_GRAF_sc7_D2_BRIEF.md', 39, 'referencje Very i Marka'), (DEC, 1644, 'Very i Marka')]),
    'MAREK_P2': ('media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg', None,
                 [('docs/produkcja/grafika/FC_GRAF_sc7_D2_BRIEF.md', 39, 'referencje Very i Marka'), (DEC, 1644, 'Very i Marka')]),
}
LOK = {'lab': ['UJ8-10_START', 'M09', 'VERA_P2', 'MAREK_P2'],
       'kuchnia': ['UJ8-22_START', 'UJ8-25_START', 'UJ8-26_START', 'UJ8-30_START', 'VERA_P2', 'MAREK_P2'],
       'sala': ['UJ9-15_START', 'SALA_PSE', 'UJ7-01_v5']}
AGA2 = ['AGA_B', 'AGA_A']   # wzorzec B i A jak w STATUS w. 95; A-D razem przekroczylyby limit 10 obrazow

# --- Przeklady EN punktow zrodla (klucz plik:linia). None = punkt tylko odsylajacy albo czysto procesowy (poza promptem).
EN = {
 f'{ST}:11': 'visible mask edges, halo or a strip of old background along outlines',
 f'{ST}:14': 'bows, hair clips',
 f'{ST}:101': 'Regenerate the whole frame: no light grey-cream line on the left edge of the blackboard frame '
             '(column x=75, y 241-431, 548-722, 855-954).',
 f'{ST}:56': 'Vera on the LEFT of the frame within arm\'s reach of the blackboard: about 0.5 m from its surface (now 1.0-1.1 m), '
             'opposite the gap between the two middle rectangles, so that her hand with the chalk reaches the board. The chairs stay behind her.',
 f'{ST}:57': 'Camera K1 geography: the camera stands in the corner by the window at the RIGHT end of the blackboard and looks DIAGONALLY '
             'into the room (two vanishing points). The long worktop with drawers runs along the far wall, which meets the blackboard wall '
             'in the far corner. The only wooden door, closed, is in the wall on the LEFT of the frame, opposite the blackboard, closer to '
             'the camera than the middle of that wall; handle on the right, hinges on the left. Now the door and the worktop are on swapped walls.',
 f'{ST}:58': 'a door on the wall that meets the blackboard, a worktop opposite the blackboard, a second door',
 f'{ST}:141': 'Remove the second white chalk from the shelf (x 1518-1571, y 785-815), Marek has his own chalk in UJ8-05/06 (another frame); do not draw chalk in his hand in this frame. Door and worktop on separate '
              'walls as in the K1 layout. The diagram on the blackboard the same as in UJ8-02.',
 f'{ST}:83': 'Remove the visible edit traces: light outline left by the old pillar near the left shoulder, vertical streaks, the "ghost" '
             'of the old post in the left window, frame remnants near the right shoulder, wall showing through the gap in the hair tuft.',
 f'{ST}:84': 'Pillar-to-window width ratio in EVERY window 0.27-0.36 (now the right window has 0.41-0.45).',
 f'{ST}:126': 'Room layout from camera K1 as in UJ8-02: the long worktop with drawers, lamp and sheets on the far wall, which meets the '
              'blackboard wall in the far corner. The only door (handle on the right, hinges on the left) in the wall on the LEFT of the '
              'frame, parallel to the blackboard, closer to the camera than its middle. Now the door and the worktop are on swapped walls.',
 f'{ST}:127': 'Two empty chairs about 1.5 m in front of the blackboard, seats facing it, behind the characters (now about 3 m).',
 f'{ST}:128': None,
 f'{ST}:142': 'Vera\'s chair right next to Marek\'s chair (about 0.5 m between seat centres, a narrow gap), both about 1.5 m from the '
              'blackboard. Blackboard in state B: a white arrow and a yellow check mark. Vera in flat shoes, not pumps.',
 f'{ST}:143': 'Remove Marek\'s empty chair (x 1185-1490, y 620-1040) together with its shadow. Marek sits outside the frame.',
 f'{ST}:65': 'Neutral, horizontal closed mouth of Vera, drawn as part of the image, with no remains of the old lip '
             '(x 587, y 433 and x 575, y 438).',
 f'{ST}:66': 'Door: hinge-side jamb at x 450, handle-side jamb at x 860, handle at x 800 at height y 510 (now 470 / 935 / 850 at y 473, '
             'about 45 px too far right and the handle too high). Door leaf width about 410 px.',
 f'{ST}:67': 'Everything else stays as in image 1.',
 f'{ST}:144': 'Remove the empty chair back of Vera\'s chair near the blackboard (x 225-350, y 930-1080) and paint the wall in.',
 f'{ST}:145': 'Add a small table with a lamp in front of the windows in the left part of the frame (x 0-540, y 480-900), as in M09. '
              'Chair spacing as in UJ8-14.',
 f'{ST}:146': 'Chairs about 1.5 m from the blackboard wall (now 0.3-0.4 m). Vera in flat shoes. Marek\'s mouth about 40 px wide (now about 30 px).',
 f'{ST}:147': 'Two windows on the east wall instead of three. Blackboard in state B (check mark and arrow, no pseudo-letters). '
              'Marek\'s chair next to Vera\'s chair, chairs about 1.5 m from the blackboard.',
 f'{ST}:148': 'Remove the brown stepped patch covering Vera\'s hip and leg (x 1565-1675, y 500-700). The small table in the same place '
              'as in UJ8-16. Chairs about 1.5 m from the blackboard.',
 f'{ST}:111': 'Marek sits on the BACK chair in front of the sideboard. The chair on the passage side is empty. The fridge-to-passage wall '
              'in proportion about 0.8 (now about 1.5, the wall is stretched). The child\'s high chair to the RIGHT of the wall hanging. '
              'Recommendation (for the clip with speech): Marek\'s mouth at least about 40 px wide.',
 f'{ST}:116': 'Marek looks at the sheets lying to the side, in the right part of the frame at chest height (now he looks straight down at '
              'the tabletop). Clean the small plate on the fridge (x 422-447, y 263-270) of sign-like marks.',
 f'{FCb}:42': 'Under the tabletop: no semi-transparent ghost leg (x 1160, native 1672x941) and no smudge (x 1280-1325, y 655-735, '
              'native 1672x941). The seat of the back chair complete.',
 f'{FCb}:43': 'The chair pulled out towards the sideboard, not pushed in.',
 f'{FCb}:44': 'END frame: no Marek, 3 sheets on the table, the back chair complete and sharp, pulled out by half a seat towards the sideboard.',
 f'{FCb}:47': 'The chair whose back shows above the table (x 1200-1276, native 1672x941) gets a seat and legs under the tabletop.',
 f'{FCb}:48': 'The chair pulled out, not pushed in.',
 f'{FCb}:49': 'A complete empty chair with 4 legs, pulled out.',
 f'{ST}:91': 'Aga as a young child exactly like reference B: a BIGGER head relative to the body, whole figure about 4 heads tall '
             '(now about 5.2, after pose correction 4.8-5.0), the bottom of the sweater about 2.4 head-heights below the top of the head. Same face, hair, clothes and '
             'pose, looking up at Vera.',
 f'{ST}:92': 'On the round table a plate on a placemat with a fork, next to three sheets and a mug with pencils.',
 f'{ST}:93': 'Under the table frame (right side of the frame, x 1313-1440, y 812-822): no trace of a removed chair. Floor and shadow '
             'continuous, no grey specks, no stepped edge, no light strip at the right table leg.',
 f'{ST}:94': 'a changed camera, a changed Vera, bows, hair clips, text',
 f'{FCc}:37': 'Lower Vera\'s right hand with the spoon along her hip.',
 f'{FCc}:38': 'On the table add 3 blank loose sheets, a plate on a placemat and a mug with cutlery.',
 f'{FCc}:39': 'Keep the printout on the edge of the table on the passage side.',
 f'{FCc}:40': 'Do not change anything else.',
 f'{ST}:74': 'Move the black pen from Marta\'s LEFT hand to her RIGHT hand. Her right forearm comes out from behind the torso, the pen '
             'above the sheet. Left hand on the desk edge or on the keyboard.',
 f'{ST}:75': 'Desk x 1095-1140, y 720-745: remove the cable ending in mid-air and the dark smudge left by the removed phone. Clean desk; '
             'cable hidden behind the monitor base, or none.',
 f'{ST}:76': 'Marta\'s headphones, smartphone and mouse visible.',
 f'{FCd}:24': 'All operators facing the camera.',
 f'{FCd}:25': 'In front of the empty chair a part of the duty officer\'s desk with her monitor; the grey-haired operator at a different desk.',
 f'{FCd}:26': 'Remove the chair back at x 37-130 (native 1672x941).',
 f'{FCd}:27': 'Repaint the area x 620-800, y 530-630 (native 1672x941).',
 f'{FCd}:28': 'Full 16:9 frame (1920x1080 proportions).',
 f'{ST}:149': 'Marta with her chair straight in front of her own monitors (centre of the monitor pair x 1140; now her head is at x 1630). '
              'Her phone on her RIGHT, as in UJ9-01. Remove the sheet of paper from the empty desk (x 475-590).',
 f'{FCd}:33': None,
 f'{EVd}:30': 'Rows of desks facing the wall screen (operators turned to the left of the frame), a free strip by the windows, '
              'monitor bezels without signs.',
 f'{FCd}:37': None,
 f'{EVd}:34': 'Show the fingers of the right hand connected to the hand behind the cheek and a part of the raised right forearm at the left edge.',
 f'{FCd}:41': None,
 f'{EVd}:41': 'Big close-up of the face (chin to forehead), background evenly blurred wall/window without the wall screen, phone and '
              'chairs; the handset only as an edge behind the right cheek.',
 f'{FCd}:50': 'After D6: the phone like in UJ9-04 (empty recess on the right, smooth light-grey handset); full 16:9 frame.',
 f'{FCd}:55': 'Full 16:9 frame (1920x1080 proportions).',
 f'{EVd}:50': 'Full 16:9 frame, Marta turned slightly to the right; wait for D6.',
 f'{FCd}:68': 'The same cabinet seen from the front-right, from the eye height of a seated person, slightly from below:',
 f'{FCd}:69': 'a narrow strip of the right side visible, the left side not visible;',
 f'{FCd}:70': 'the top edge slopes slightly down to the left;',
 f'{FCd}:71': 'the plant on the left, a blurred edge of the green map at the right edge.',
}

NEG_ALL = [(ST, 11, 'Retusz maską')]
NEG_AGA = [(ST, 14, 'Mała Aga')]
# --- Klatki w zestawie generacji: etykieta z inwentarza, obraz, lokacja, FIX [(plik, linia, kotwica)], negatyw, nadpisanie ref.
K = [
 ('UJ8-01 START', 'poprawki_paczka_01/E01_SC07_UJ8-01_start_v3.png', 'lab', [(ST, 101, 'Pełna regeneracja klatki')], [], None),
 ('UJ8-02 START', 'poprawki_paczka_02/E01_SC07_UJ8-02_start_v2.png', 'lab',
  [(ST, 56, 'Vera po LEWEJ'), (ST, 57, 'Geografia kamery K1')], [(ST, 58, 'Nie robić')], None),
 ('UJ8-03 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-03_start.png', 'lab', [(ST, 141, 'drugą białą kredę')], [], None),
 ('UJ8-04 START', 'poprawki_paczka_01/uj8_04_v2/E01_SC07_UJ8-04_start_v2.png', 'lab',
  [(ST, 83, 'Widoczne ślady maski'), (ST, 84, 'Proporcja filar/okno')], [], None),
 ('UJ8-05/06 START', 'poprawki_paczka_02/uj8_05_06_v2/E01_SC07_UJ8-05-06_start_v2.png', 'lab',
  [(ST, 126, 'Układ sali z kamery K1'), (ST, 127, 'Dwa puste krzesła'), (ST, 128, 'Nie robić')], [], None),
 ('UJ8-08 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-08_start.png', 'lab', [(ST, 142, 'Krzesło Very tuż obok')], [], None),
 ('UJ8-09 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-09_start_1920x1080.png', 'lab', [(ST, 143, 'Usunąć puste krzesło Marka')], [], None),
 ('UJ8-11 START', 'poprawki_paczka_01/uj8_11_v2/E01_SC07_UJ8-11_start_v2.png', 'lab',
  [(ST, 65, 'Pełna regeneracja'), (ST, 66, 'Drzwi: futryna'), (ST, 67, 'co w v2 jest TRUE')], [], None),
 ('UJ8-13 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-13_start.png', 'lab', [(ST, 144, 'puste oparcie krzesła Very')], [], None),
 ('UJ8-15 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-15_start.png', 'lab', [(ST, 145, 'Dodać stolik z lampką')], [], None),
 ('UJ8-16 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-16_start.png', 'lab', [(ST, 146, 'Krzesła ok. 1,5 m od ściany')], [], None),
 ('UJ8-17 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-17_start.png', 'lab', [(ST, 147, 'dwa okna zamiast trzech')], [], None),
 ('UJ8-18 START', 'paczka_02_16_do_weryfikacji/E01_SC07_UJ8-18_start.png', 'lab', [(ST, 148, 'brązową, schodkową łatę')], [], None),
 ('UJ8-21 START', 'poprawki_paczka_02/E01_SC07_UJ8-21_start_v2.png', 'kuchnia', [(ST, 111, 'Marek ma siedzieć na TYLNYM')], [], None),
 ('UJ8-23 START', 'poprawki_paczka_01/E01_SC07_UJ8-23_start_v2.png', 'kuchnia', [(ST, 116, 'Marek patrzy na kartki')], [], None),
 ('UJ8-23 KONIEC', 'paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_koniec.png', 'kuchnia',
  [(FCb, 42, 'noga-duch'), (FCb, 43, 'Krzesło stoi dosunięte'), (FCb, 44, 'KONIEC od nowa')], [], None),
 ('UJ8-24 START', 'paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png', 'kuchnia',
  [(FCb, 47, 'oparcie wystaje nad stołem'), (FCb, 48, 'Krzesło jest dosunięte'), (FCb, 49, 'pełne, puste krzesło z 4 nogami')], [], None),
 ('UJ8-27 START', 'klatki_d2_do_weryfikacji/uj8_27_r8/E01_SC07_UJ8-27_start_r8.png', 'kuchnia',
  [(ST, 91, 'Aga jako young child'), (ST, 92, 'talerz na podkładce'), (ST, 93, 'bez śladu usuniętego krzesła')],
  [(ST, 94, 'Nie robić')] + NEG_AGA, LOK['kuchnia'] + AGA2),
 ('UJ8-29 START', 'paczka_01_21_do_weryfikacji/E01_SC07_UJ8-29_start.png', 'kuchnia',
  [(FCc, 37, 'opuścić prawą rękę Very'), (FCc, 38, '3 puste luźne kartki'), (FCc, 39, 'wydruk zostawić'), (FCc, 40, 'reszty nie zmieniać')],
  NEG_AGA, LOK['kuchnia'] + AGA2),
 ('UJ9-01 START', 'poprawki_paczka_02/uj9_01_v2/E01_SC08_UJ9-01_start_v2.png', 'sala',
  [(ST, 74, 'Czarny długopis'), (ST, 75, 'usunąć przewód'), (ST, 76, 'Słuchawki, smartfon i mysz')], [], None),
 ('UJ9-02 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-02_start.png', 'sala',
  [(FCd, 24, 'wszyscy operatorzy przodem'), (FCd, 25, 'fragment biurka dyżurnej'), (FCd, 26, 'usunąć oparcie'),
   (FCd, 27, 'przemalować'), (FCd, 28, 'eksport 1920')], [], None),
 ('UJ9-03 START', 'paczka_02_16_do_weryfikacji/E01_SC08_UJ9-03_start_1920x1080.png', 'sala', [(ST, 149, 'Marta z krzesłem na wprost')], [], None),
 ('UJ9-04 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-04_start.png', 'sala',
  [(FCd, 33, 'jak u Evaluatora'), (EVd, 30, 'rzędy biurek przodem do telebimu')], [], None),
 ('UJ9-05 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-05_start.png', 'sala',
  [(FCd, 37, 'jak u Evaluatora'), (EVd, 34, 'pokaż palce prawej dłoni')], [], None),
 ('UJ9-06 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-06_start.png', 'sala',
  [(FCd, 41, 'jak u Evaluatora'), (EVd, 41, 'duże zbliżenie twarzy')], [], None),
 ('UJ9-07 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-07_start.png', 'sala', [(FCd, 50, 'aparat jak w UJ9-04')], [], None),
 ('UJ9-10 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-10_start.png', 'sala',
  [(FCd, 55, 'eksport 1920'), (EVd, 50, 'Marta lekko w prawo')], [], None),
 ('UJ9-16 START', 'paczka_01_21_do_weryfikacji/E01_SC08_UJ9-16_start.png', 'sala',
  [(FCd, 68, 'ta sama szafa z przodu-prawej'), (FCd, 69, 'wąski pas prawego boku'), (FCd, 70, 'górna krawędź lekko opada w lewo'),
   (FCd, 71, 'roślina z lewej')], [], None),
]
# --- Poza Seedream (decyzje orkiestratora po EVAL 052a084, DECYZJE w. 1646-1647) ---
POZA_SEEDREAM = {
    'UJ8-14 START': ((DEC, 1646, 'UJ8-14 i UJ8-20'), 'brak FIX obrazu, obraz dobry (WAIT procesowy, STATUS w. 33); odbior przez sesje weryfikacyjna'),
    'UJ8-20 START': ((DEC, 1646, 'UJ8-14 i UJ8-20'), 'brak FIX obrazu, obraz dobry (WAIT procesowy, STATUS w. 106-105); odbior przez sesje weryfikacyjna'),
    'UJ8-12 START': ((DEC, 1647, 'UJ9-17, UJ8-12'), 'FIX pikselowy pod maske (FC_FIX_UJ8-12_korekta.md); zostaje przy edycji lokalnej'),
    'UJ9-17 START': ((DEC, 1647, 'UJ9-17, UJ8-12'), 'FIX pikselowy pod maske (FC R3 w. 34-38); zostaje przy edycji lokalnej'),
}
# Blokada D6 (FC P01-d: HELD). Zdjecie blokady = wpis w BLOKADY_ZDJETE z przypisem do zrodla (plik:linia).
BLOKADY = {'UJ9-04 START': (FCd, 31, 'HELD'), 'UJ9-05 START': (FCd, 36, 'HELD'), 'UJ9-06 START': (FCd, 40, 'HELD'),
           'UJ9-07 START': (FCd, 44, 'HELD'), 'UJ9-10 START': (FCd, 53, 'HELD')}
BLOKADY_ZDJETE = {}
PRZYJETE_STATUS = {'UJ8-10 START': (ST, 25, 'CLEAR (FC GRAF-API-014 r3)')}
NIEDOLACZONE = {'MARTA_38_*': 'brak odbioru (DECYZJE w. 1645)', 'M10_mirrored.png': 'brak na Git (DECYZJE w. 1645)'}
PL = re.compile('[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]')


def linia(plik, nr):
    with open(os.path.join(REPO, plik), encoding='utf-8') as f:
        L = f.read().split('\n')
    return L[nr - 1] if 0 < nr <= len(L) else ''


def tekst(plik, nr, kotwica):
    s = linia(plik, nr)
    if kotwica not in s:
        raise ValueError(f'{plik}:{nr}: brak kotwicy "{kotwica}"')
    s = s.strip()
    if s.startswith('|'):
        s = [c for c in s.strip('|').split('|') if c.strip()][-1]
    return re.sub(r'^[-*\d.\s]+(?=\S)', '', s.replace('**', '')).strip()


def sha256(p):
    h = hashlib.sha256()
    with open(os.path.join(REPO, p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def sha_zgodne(pelny, frag):
    if frag is None:
        return True
    if '…' in frag:
        a, b = frag.split('…')
        return pelny.startswith(a) and pelny.endswith(b)
    return pelny == frag


def rozmiar(p):
    with open(os.path.join(REPO, p), 'rb') as f:
        d = f.read(32)
    if d[:8] == b'\x89PNG\r\n\x1a\n':
        return [int.from_bytes(d[16:20], 'big'), int.from_bytes(d[20:24], 'big')]
    return None


def inwentarz():
    """Wiersze tabeli inwentarza: etykieta -> (linia, sciezka lub None, stan)."""
    out = {}
    with open(os.path.join(REPO, INW), encoding='utf-8') as f:
        for i, s in enumerate(f, 1):
            if s.startswith('| UJ'):
                c = [x.strip() for x in s.strip().strip('|').split('|')]
                m = re.search(r'`([^`]+\.png)`', c[2])
                out[c[0]] = (i, m.group(1) if m else None, c[3])
    return out


# --- JEDYNE miejsce czytania FIX: przelacznik zrodla ---
# 'CD' = STATUS sek. C/D + wskazane FC (stan rundy 2). 'F' = STATUS sek. F (GRAF-API-016, po jej FC); wlaczenie:
# flaga --fix-z F. Generacja czeka na sekcje F i jej FC.
ZRODLO_FIX = 'CD'


def _sekcja_f():
    """Tabela sekcji F STATUS: etykieta klatki -> (nr linii, {naglowek: komorka})."""
    with open(os.path.join(REPO, ST), encoding='utf-8') as f:
        L = f.read().split('\n')
    start = next((i for i, s in enumerate(L) if re.match(r'^#{2,3}\s*F\b', s)), None)
    if start is None:
        raise ValueError(f'{ST}: brak sekcji F (GRAF-API-016)')
    nagl, out = None, {}
    for i in range(start + 1, len(L)):
        s = L[i].strip()
        if re.match(r'^#{1,2}\s', s):
            break
        if not s.startswith('|') or re.match(r'^\|[\s:|-]+\|$', s):
            continue
        c = [x.strip() for x in s.strip('|').split('|')]
        if nagl is None:
            nagl = c
            continue
        out[c[0].replace('*', '')] = (i + 1, dict(zip(nagl, c)))
    return out


def _punkt(a, n, kot):
    z = f'{a}:{n}'
    return {'tekst_zrodla': tekst(a, n, kot), 'tekst_en': EN.get(z, '<<BRAK PRZEKLADU>>'), 'zrodlo': z}


def fixy(lab, fix_cd, neg_cd):
    """Zwraca (fix, negatyw) jako listy {tekst_zrodla, tekst_en, zrodlo}. Zrodlo wg ZRODLO_FIX."""
    if ZRODLO_FIX == 'F':
        tab = _sekcja_f()
        klucz = next((k for k in tab if lab.split()[0] in k and lab.split()[1].lower() in k.lower()), None) \
            or next((k for k in tab if lab.split()[0] in k), None)
        if klucz is None:
            raise ValueError(f'{lab}: brak wiersza w sekcji F')
        nr, w = tab[klucz]
        kol = lambda wz: [v for h, v in w.items() if re.search(wz, h, re.I) and v]
        fx = [{'tekst_zrodla': v.replace('**', ''), 'tekst_en': '<<BRAK PRZEKLADU>>', 'zrodlo': f'{ST}:{nr}'}
              for v in kol(r'poprawk|FIX')]
        ng = [_punkt(a, n, kot) for a, n, kot in NEG_ALL] + \
             [{'tekst_zrodla': v.replace('**', ''), 'tekst_en': '<<BRAK PRZEKLADU>>', 'zrodlo': f'{ST}:{nr}'}
              for v in kol(r'nie rusza|nie zmienia')]
        return fx, ng
    return [_punkt(*p) for p in fix_cd], [_punkt(*p) for p in NEG_ALL + neg_cd]


def wstep(wh):
    uklad = 'native 1672x941 coordinates' if wh == [1672, 941] else f'HD {wh[0]}x{wh[1]} coordinates'
    return ('Image 1 is a defective anime-style frame. The following images are accepted references of the same location and '
            'characters. Redraw image 1 as a 16:9 frame and apply ONLY these corrections; everything else stays as in image 1. '
            f'Pixel positions refer to image 1 ({uklad}):')


def buduj():
    inw = inwentarz()
    refs = {}
    for k, (p, frag, odb) in REFERENCJE.items():
        refs[k] = {'plik': p, 'sha256': sha256(p), 'sha_w_odbiorze': frag,
                   'odbior': [f'{a}:{n}' for a, n, kot in odb if kot in linia(a, n)]}
    zl = []
    for lab, obraz, lok, fix, neg, nadp in K:
        sciezka = W + obraz
        r = nadp if nadp is not None else LOK[lok]
        fx, ng = fixy(lab, fix, neg)
        wh = rozmiar(sciezka)
        pr = [x['tekst_en'] for x in fx if x['tekst_en']]
        prompt = wstep(wh) + '\n' + '\n'.join(f'{i}. {t}' for i, t in enumerate(pr, 1))
        prompt += '\nAvoid: ' + ', '.join(dict.fromkeys(t.strip() for x in ng if x['tekst_en'] for t in x['tekst_en'].split(',')))
        il, ip, stan = inw.get(lab, (None, None, None))
        zl.append({'klatka': lab, 'id': lab.replace(' ', '_').replace('/', '-'),
                   'obraz_wadliwy': {'plik': sciezka, 'sha256': sha256(sciezka), 'rozmiar': wh,
                                     'uklad_wspolrzednych': 'natywne 1672x941' if wh == [1672, 941] else 'HD 1920x1080'},
                   'inwentarz': f'{INW}:{il}', 'stan_w_inwentarzu': stan,
                   'referencje': [dict(id=x, plik=refs[x]['plik'], sha256=refs[x]['sha256'], odbior=refs[x]['odbior']) for x in r],
                   'liczba_obrazow_wejsciowych': 1 + len(r),
                   'blokada': ({'powod': 'HELD D6 (czeka na decyzje D6)', 'zrodlo': f'{BLOKADY[lab][0]}:{BLOKADY[lab][1]}',
                                'zdjeta': BLOKADY_ZDJETE.get(lab)} if lab in BLOKADY else None),
                   'fix': fx, 'negatyw': ng, 'prompt': prompt, 'size': API['size'],
                   'koszt_usd': {k: round(koszt(1 + len(r), k), 6) for k in MODELE}})
    poza = [{'klatka': k, 'powod': p, 'zrodlo': f'{a}:{n}'} for k, ((a, n, kot), p) in POZA_SEEDREAM.items()]
    return {'temat': 'KLATKI-sc7-sc8-SEEDREAM-PRZYG', 'runda': 2, 'zrodlo_fix': ZRODLO_FIX, 'api': API, 'modele': MODELE,
            'referencje': refs, 'niedolaczone': NIEDOLACZONE, 'poza_seedream': poza, 'zlecenia': zl}


def koszt(n_wej, model=None):
    m = MODELE[model or MODEL]
    return m['usd_obraz'] + m['usd_wejscie'] * n_wej


def kontrola(d):
    bledy = []
    inw = inwentarz()
    oczek = {k for k, (_, p, st) in inw.items() if p and not st.startswith('PRZYJĘTA')}
    for lab, (a, n, kot) in PRZYJETE_STATUS.items():
        if kot in linia(a, n):
            oczek.discard(lab)
        else:
            bledy.append(f'{lab}: brak potwierdzenia przyjecia {a}:{n}')
    for lab, (a, n, kot) in BLOKADY.items():
        if kot not in linia(a, n):
            bledy.append(f'{lab}: brak zrodla blokady {a}:{n}')
    for lab, ((a, n, kot), _) in POZA_SEEDREAM.items():
        if kot not in linia(a, n):
            bledy.append(f'{lab}: brak zrodla wylaczenia {a}:{n}')
    mam = {z['klatka'] for z in d['zlecenia']} | set(POZA_SEEDREAM)
    if mam != oczek:
        bledy.append(f'zbior klatek != inwentarz/STATUS: brak {sorted(oczek - mam)}, nadmiar {sorted(mam - oczek)}')
    for k, (p, frag, odb) in REFERENCJE.items():
        r = d['referencje'][k]
        if not sha_zgodne(r['sha256'], frag):
            bledy.append(f'referencja {k}: SHA {r["sha256"][:8]} niezgodne z odbiorem {frag}')
        if len(r['odbior']) != len(odb):
            bledy.append(f'referencja {k}: kotwica odbioru nie stoi w linii')
    for z in d['zlecenia']:
        lab = z['klatka']
        _, ip, _ = inw[lab]
        if z['obraz_wadliwy']['plik'] != W + ip:
            bledy.append(f'{lab}: obraz inny niz w inwentarzu ({ip})')
        if not [x for x in z['fix'] if x['tekst_en']]:
            bledy.append(f'{lab}: brak FIX w prompcie')
        if not [x for x in z['negatyw'] if x['tekst_en']]:
            bledy.append(f'{lab}: brak negatywu')
        if z['liczba_obrazow_wejsciowych'] > min(m['limit_referencji'] for m in MODELE.values()):
            bledy.append(f'{lab}: {z["liczba_obrazow_wejsciowych"]} obrazow > limit {API["limit_referencji"]}')
        if re.search(r'\b\d+\s*(-?\s*years?\b|-year|lat\b|l\.\s)', z['prompt']):
            bledy.append(f'{lab}: wiek liczba w prompcie (ECHO-223)')
        if PL.search(z['prompt']) or '<<BRAK PRZEKLADU>>' in z['prompt']:
            bledy.append(f'{lab}: prompt nie jest w calosci po angielsku')
        if z['obraz_wadliwy']['rozmiar'] == [1672, 941] and 'native 1672x941' not in z['prompt'].split('\n')[0]:
            bledy.append(f'{lab}: brak oznaczenia ukladu natywnego')
        w, h = map(int, z['size'].split('x'))
        if w * 9 != h * 16:
            bledy.append(f'{lab}: size nie 16:9')
        for x in z['fix'] + z['negatyw']:
            if not x['zrodlo'] or not x['tekst_zrodla']:
                bledy.append(f'{lab}: punkt bez zrodla')
    return bledy


def rejestr():
    with open(os.path.join(REPO, REJESTR), encoding='utf-8') as f:
        r = json.load(f)
    return r, round(sum(float(w['usd']) for w in r.get('wpisy', [])), 6)


def dry_run(zapisz):
    proby = []
    sys.addaudithook(lambda ev, a: proby.append(ev) if ev in ('socket.connect', 'socket.getaddrinfo', 'urllib.Request') else None)
    d = buduj()
    bledy = kontrola(d)
    if zapisz:
        with open(os.path.join(REPO, JSON_OUT), 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write('\n')
    else:
        try:
            with open(os.path.join(REPO, JSON_OUT), encoding='utf-8') as f:
                if json.load(f) != json.loads(json.dumps(d, ensure_ascii=False)):
                    bledy.append(f'{JSON_OUT} nieaktualny (uruchom z --zapisz)')
        except FileNotFoundError:
            bledy.append(f'brak {JSON_OUT}')
    _, wydane = rejestr()
    n = len(d['zlecenia'])
    wej = sum(z['liczba_obrazow_wejsciowych'] for z in d['zlecenia'])
    k1 = sum(koszt(z['liczba_obrazow_wejsciowych']) for z in d['zlecenia'])
    m = MODELE[MODEL]
    print('DRY-RUN (bez --generuj): nic nie wyslano')
    for z in d['zlecenia']:
        print(f"  {z['id']:<16} wej={z['liczba_obrazow_wejsciowych']:>2} fix={len(z['fix'])} neg={len(z['negatyw'])} "
              f"{z['obraz_wadliwy']['uklad_wspolrzednych']:<16} sha={z['obraz_wadliwy']['sha256'][:8]}")
    print(f'Poza Seedream: {", ".join(POZA_SEEDREAM)}')
    print(f'Zlecen: {n}; obrazow wejsciowych lacznie: {wej}')
    print(f'Model {MODEL} ({m["model"]}{"" if m["potwierdzony"] else ", identyfikator NIEPOTWIERDZONY"})')
    print(f'Koszt 1 podejscie: {k1:.3f} USD; 3 podejscia: {3*k1:.3f} USD (cena: {m["cena_zrodlo"]})')
    print(f'Rejestr wydatkow: {wydane:.3f} USD z limitu {LIMIT_LACZNY_USD:.2f} USD')
    print(f'Bledy kompletnosci: {len(bledy)}')
    for b in bledy:
        print('  BLAD', b)
    print(f'Zadania sieciowe: {len(proby)}')
    return 0 if not bledy and not proby else 1


def generuj(argv):
    lim = tylko = None
    if not MODELE[MODEL]['potwierdzony']:
        print(f'ODMOWA: model {MODEL}: identyfikator i endpoint NIEPOTWIERDZONE ({MODELE[MODEL]["model_zrodlo"]}). '
              'Potwierdz w dokumentacji BytePlus i oznacz potwierdzony=True. Nic nie wyslano.')
        return 2
    if '--limit-usd' in argv and argv.index('--limit-usd') + 1 < len(argv):
        try:
            lim = float(argv[argv.index('--limit-usd') + 1])
        except ValueError:
            lim = None
    if '--tylko' in argv and argv.index('--tylko') + 1 < len(argv):
        tylko = [x for x in argv[argv.index('--tylko') + 1].split(',') if x]
    if not lim or lim <= 0 or not tylko:
        print('ODMOWA: --generuj wymaga jawnego --limit-usd N (>0) i --tylko ID[,ID] (zgoda Q96). Nic nie wyslano.')
        return 2
    pilot = '--pilot' in argv
    if pilot and len(set(tylko)) > 3:
        print(f'ODMOWA: --pilot dopuszcza najwyzej 3 klatki w --tylko (podano {len(set(tylko))}). Nic nie wyslano.')
        return 2
    if not pilot and ZRODLO_FIX != 'F':
        print('ODMOWA: generacja czeka na STATUS sek. F (GRAF-API-016) i jej FC; uruchom z --fix-z F. Nic nie wyslano.')
        return 2
    d = buduj()
    wyb = [z for z in d['zlecenia'] if z['id'] in tylko]
    if len(wyb) != len(set(tylko)):
        print('ODMOWA: nieznane ID w --tylko (klatki poza Seedream nie sa w zestawie). Nic nie wyslano.')
        return 2
    if pilot:
        bez = [z['id'] for z in wyb if any(x['tekst_en'] == '<<BRAK PRZEKLADU>>' for x in z['fix'] + z['negatyw'])
               or not [x for x in z['fix'] if x['tekst_en']]]
        if bez:
            print(f'ODMOWA: --pilot: brak przekladu EN dla {", ".join(bez)}. Nic nie wyslano.')
            return 2
    if kontrola(d):
        print('ODMOWA: zlecenia niekompletne (uruchom dry-run). Nic nie wyslano.')
        return 2
    zabl = [z['id'] for z in wyb if z['blokada'] and not z['blokada']['zdjeta']]
    if zabl:
        print(f'ODMOWA: blokada D6 (FC P01-d, HELD) dla {", ".join(zabl)}; najpierw zdjecie blokady z przypisem. Nic nie wyslano.')
        return 2
    suma = sum(koszt(z['liczba_obrazow_wejsciowych']) for z in wyb)
    rj, wydane = rejestr()
    if wydane + suma > LIMIT_LACZNY_USD + 1e-9:
        print(f'ODMOWA: rejestr {wydane:.3f} + biezace {suma:.3f} USD > limit laczny {LIMIT_LACZNY_USD} USD (ECHO-254). Nic nie wyslano.')
        return 2
    if suma > lim + 1e-9:
        print(f'ODMOWA: szacunek {suma:.3f} USD > --limit-usd {lim}. Nic nie wyslano.')
        return 3
    if MODEL != '5.5':
        print(f'UWAGA: endpoint dla {MODEL} to ZALOZENIE: {MODELE[MODEL]["endpoint_zrodlo"]}.')
    wyj = os.path.join(REPO, TU, 'wyniki', 'pilot') if pilot else os.path.join(REPO, TU, 'wyniki')
    nazwa = (lambda z: f'{z["id"]}_{MODEL}_v1.png') if pilot else (lambda z: f'{z["id"]}_{MODEL}_seedream.png')
    jest = [nazwa(z) for z in wyb if os.path.exists(os.path.join(wyj, nazwa(z)))]
    if jest:
        print(f'ODMOWA: pliki juz istnieja (nigdy nie nadpisuje): {", ".join(jest)}. Nic nie wyslano.')
        return 2
    import base64, time, urllib.request  # dopiero tu: siec tylko w sciezce platnej
    os.makedirs(wyj, exist_ok=True)
    for z in wyb:
        pl = [z['obraz_wadliwy']['plik']] + [r['plik'] for r in z['referencje']]
        img = []
        for p in pl:
            mime = 'png' if p.endswith('.png') else 'jpeg'
            with open(os.path.join(REPO, p), 'rb') as f:
                img.append(f'data:image/{mime};base64,' + base64.b64encode(f.read()).decode())
        body = {'model': MODELE[MODEL]['model'], 'prompt': z['prompt'], 'size': z['size'], 'response_format': 'b64_json',
                'watermark': False, 'output_format': 'png', 'image': img}
        req = urllib.request.Request(MODELE[MODEL]['endpoint'], data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': AUTH})
        try:   # jedna proba; blad (np. modelu) przerywa cala partie, bez ponawiania
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:400] if hasattr(e, 'read') else ''
            print(f'PRZERWANO PARTIE na {z["id"]}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            return 5
        out = os.path.join(wyj, nazwa(z))
        with open(out, 'xb') as f:   # 'x': nigdy nie nadpisuje
            f.write(base64.b64decode(r['data'][0]['b64_json']))
        rj.setdefault('wpisy', []).append({'id': z['id'], 'model': MODELE[MODEL]['model'], 'pilot': pilot,
                                           'sha256': sha256(os.path.relpath(out, REPO)), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'),
                                           'usd': round(koszt(z['liczba_obrazow_wejsciowych']), 6), 'plik': os.path.relpath(out, REPO)})
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print(out, sha256(os.path.relpath(out, REPO)))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--fix-z' in a and a.index('--fix-z') + 1 < len(a):
        ZRODLO_FIX = a[a.index('--fix-z') + 1].upper()
    if '--model' in a:
        i = a.index('--model')
        if i + 1 >= len(a) or a[i + 1] not in MODELE:
            print(f'ODMOWA: --model musi byc jednym z {sorted(MODELE)}.')
            sys.exit(2)
        MODEL = a[i + 1]
    try:
        sys.exit(generuj(a) if '--generuj' in a else dry_run('--zapisz' in a))
    except ValueError as e:
        print(f'ODMOWA: {e}. Nic nie wyslano.')
        sys.exit(2)
