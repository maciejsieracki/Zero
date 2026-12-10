#!/usr/bin/env python3
"""Zlecenia Seedream 5.5 wg sekcji G STATUS (temat KLATKI-sc7-sc8-SEEDREAM-G, ECHO-258), runda 2.

Nowy skrypt obok `zlecenia_seedream_sc7_sc8.py` (stary skrypt, jego JSON i wyniki `wyniki/pilot/` bez zmian).

Uzycie (z katalogu glownego repo):
  python3 -I media/grafika_seedream/E01_sc7_sc8/zlecenia_seedream_G.py                 DRY-RUN wszystkich 32 wierszy G (0 zadan)
  python3 -I ... --zapisz                                                              DRY-RUN + zapis ZLECENIA_G_sc7_sc8.json
  python3 -I ... --pilot --tylko ID,ID,ID                                              DRY-RUN pilota: koszt i obrazy zadan
  python3 -I ... --generuj --pilot --fix-z G --limit-usd 0.30 --tylko ID,ID,ID         PLATNE: pilot, tylko klatki z PILOT,
                                                                                       wyniki/pilot_g/<klatka>_5.5_v1.png
  ... --ponow                                                                          jawna zgoda na ponowienie klatki, ktorej
                                                                                       poprzednia proba ma w rejestrze status "blad"

Zasady (zlecenie autobot/zlecenia/KLATKI-sc7-sc8-SEEDREAM-G.md, ECHO-258):
- FIX i klasyfikacja wylacznie z sekcji G (STATUS w. 304-335) i akapitu "Wartosci ostateczne po r4/r5" (w. 362-366).
  Kazdy punkt promptu ma `fragment_zrodla`: doslowny fragment wiersza G; dry-run sprawdza, ze fragment stoi w tej linii.
- Tryb `od_nowa` (19 klatek G): BEZ obrazu GPT tej klatki. Opis calego kadru = prompt klatki z briefu albo z paczki
  poprawek 01 (plik:linia, kotwica), z jawnymi podstawieniami (lista `podstawienia`), plus poprawki z wiersza G.
  Referencje wylacznie z wiersza G, kazda z jawna rola (tozsamosc postaci / wyglad miejsca / wzorzec obiektu).
- Tryb `drobna` (edycja na obrazie GPT + FIX z G): zostaje w kodzie, ale wszystkie 8 klatek DU-3 jest zablokowanych.
- Blokady w KODZIE (kod 2): UJ8-03 (1ae0e85), 8 klatek DU-3, UJ8-23 KONIEC (czeka na START v3), UJ9-10 (DU-2),
  4 klatki "NIE", klatki z nierozstrzygnieta sprzecznoscia zrodel (KONFLIKTY) i ECHO-259 (generacja czeka na komplet
  referencji). D6 zdjete dla UJ9-04...-07 (G pkt (g), ECHO-224).
- Odleglosci slownie, bez wymiarow w pikselach (kontrola w dry-run). Model wylacznie 5.5 dla --generuj (ECHO-258 pkt 3).
- Bez --generuj skrypt nie importuje modulow sieciowych; hak audytu liczy proby polaczen (wynik: 0).
- Runda 2 (EVAL_G_r1 U1-U7): kolejnosc promptu = zdanie o trybie, poprawki z G, role obrazow, skrocony opis, "Avoid";
  twardy limit slow (LIMIT_SLOW, kod 2); pilot tylko z listy PILOT (kod 2); nieudane wywolanie -> wpis "blad" (0 USD)
  w rejestrze i blokada ponowienia bez --ponow; referencje Marty z przyjetych klatek sc. 6 (DEC w. 1717), kadr wideo
  sc. 2 oczekuje na plik (kod 2); telefon wg S3 (czarny, sluchawka wzdluz LEWEGO boku, spiralny przewod);
  klatki z pytaniami do wlasciciela (inwentarz par. 6) zablokowane.
- Naglowek autoryzacji jest stala: `Authorization: Bearer proxy-injected` (klucz wstrzykuje proxy); zadnych zmiennych srodowiska.
"""
import hashlib, json, os, re, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TU = 'media/grafika_seedream/E01_sc7_sc8/'
JSON_OUT = TU + 'ZLECENIA_G_sc7_sc8.json'
JSON_STARY = TU + 'ZLECENIA_sc7_sc8.json'
REJESTR = TU + 'REJESTR_WYDATKOW_SEEDREAM.json'
WYNIKI_PILOTA = TU + 'wyniki/pilot_g'
LIMIT_LACZNY_USD = 7.0   # ECHO-254
LIMIT_PILOTA_USD = 0.30  # ECHO-258 (tresc A: limit 0,30 USD)
PILOT = ('UJ8-02_START', 'UJ8-16_START', 'UJ9-16_START')   # EVAL_G_r1 U3: lista pilota w kodzie, inna klatka -> kod 2
# EVAL_G_r1 U1: w repo brak udokumentowanego limitu dlugosci promptu Seedream (RYZYKO: obciecie po stronie API).
# Twardy limit w kodzie: prompt dluzszy niz LIMIT_SLOW slow -> --generuj odmawia z kodem 2. Limit 500, nie 400: UJ8-02
# (4 poprawki G, dwie postacie) po skrotach ma ~490 slow; nizej trzeba by ciac tresc zrodla (RAPORT_G_r2).
LIMIT_SLOW = 500
CEL_SLOW = 400   # cel z EVAL_G_r1 U1; klatki powyzej celu, a ponizej limitu, sa wypisane w dry-run
TEMAT_REJESTRU = 'SEEDREAM-G'
AUTH = 'Bearer proxy-injected'
W = 'media/grafika_wyniki/E01_sc7_sc8/'
ST = 'media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md'
DEC = 'autobot/DECYZJE.md'
BR = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md'
PP = 'media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md'
CENA_ZR = 'docs/research/ZERO-RESEARCH-010-klatki-alternatywy/EVAL_r1.md'
G_LINIE = (304, 335)      # wiersze tabeli G
R5_LINIE = (362, 366)     # "Wartosci ostateczne po r4/r5"
BILANS = {'od nowa': (345, 'Od nowa (19)'), 'drobna': (346, 'Drobna (8'), 'du': (347, 'DO USTALENIA: 1'),
          'nie': (348, 'Seedream NIE: 4')}

# --- Modele: --generuj tylko 5.5 (ECHO-258 pkt 3). Flash zostaje jako opcja dry-run (koszt porownawczy).
MODELE = {
    '5.5': {'model': 'dola-seedream-5-5-261028', 'endpoint': 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations',
            'model_zrodlo': 'media/scena5/klatki/gen_obrazy_S6_r6c.py:12-13; narzedzia/zero_gen/seedream_client.py:48',
            'usd_obraz': 0.035, 'usd_wejscie': 0.008, 'limit_referencji': 10,
            'cena_zrodlo': CENA_ZR + ':11 (0,035 USD za obraz 2K, 0,008 USD za obraz wejsciowy)', 'generuj': True},
    '5.0-flash': {'model': 'dola-seedream-5-0-flash-260915', 'endpoint': 'https://ark.ap-southeast.bytepluses.com/api/v3/images/generations',
                  'endpoint_zrodlo': 'ZALOZENIE: ten sam endpoint co dla 5.5',
                  'model_zrodlo': DEC + ':1662-1664', 'usd_obraz': 0.018, 'usd_wejscie': 0.0, 'limit_referencji': 10,
                  'cena_zrodlo': CENA_ZR + ':11; ECHO-257', 'generuj': False},
}
MODEL = '5.5'
SIZE = '2560x1440'   # 16:9, seedream_client.py:21-22,61-62

# --- ECHO-259: generacja (takze pilota) czeka na zatwierdzenie kompletu referencji (REF-sc7-sc8-INWENTARZ).
# Zdjecie bramki = wpis (plik:linia decyzji) przez Operatora generacji, z przypisem.
ECHO_259_KOMPLET_REFERENCJI = None
ECHO_259_ZRODLO = (DEC, 1703, 'także przed pilotem z ECHO-258')

# --- Referencje: id -> (sciezka, rola EN, odbior [(plik, linia, kotwica)] albo [] gdy wejscie tylko z mocy wiersza G)
POST = 'media/referencje/postacie/'
MIEJ = 'media/referencje/miejsca/'
BRF = 'docs/produkcja/grafika/FC_GRAF_sc7_D2_BRIEF.md'
SALA5 = 'docs/produkcja/wideo/OCENA_referencji_sali_pelnej_runda5.md'
INW = 'media/referencje/INWENTARZ_REF_sc7_sc8.md'
OS6 = 'docs/produkcja/wideo/OCENA_klatek_S6_runda7.md'
ROLA_MIEJSCE = 'look only, not its camera or layout'
ROLA_KLATKA = 'look only, not its camera or people'
REF = {
    'M09': (MIEJ + 'M09_UW_LABORATORIUM_TABLICA_glowny.jpg', 'the laboratory (look only, not its camera or layout)',
            [(DEC, 1643, 'M09 i UJ7-01_start_v5'), (ST, 298, 'UJ9-15 v2, M09, VERA')]),
    'VERA': (POST + 'VERA_P2_35_glowny.jpg', 'Vera reference (face, hair, clothes)',
             [(BRF, 39, 'referencje Very i Marka'), (DEC, 1644, 'Very i Marka'), (DEC, 1722, 'S7/S8')]),
    'MAREK': (POST + 'DABROWSKI_P2_41_glowny.jpg', 'Marek reference (face, hair, clothes)',
              [(BRF, 39, 'referencje Very i Marka'), (DEC, 1644, 'Very i Marka'), (DEC, 1722, 'S7/S8')]),
    'UJ8-10': (W + 'eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png',
               'accepted frame of the same laboratory: ONLY the proportion of the narrow wall pillar to the windows',
               [(ST, 25, 'GRAF-API-014 r3')]),
    'UJ8-22': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png', 'accepted frame of the same kitchen: ' + ROLA_KLATKA,
               [('media/E01_wspolne/bramka_klatek.py', 22, 'UJ8-22')]),
    'UJ8-25': (W + 'poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png', 'accepted frame of the same kitchen: ' + ROLA_KLATKA,
               [('media/E01_wspolne/bramka_klatek.py', 25, 'UJ8-25')]),
    'UJ8-26': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png', 'accepted frame of the same kitchen: ' + ROLA_KLATKA,
               [('media/E01_wspolne/bramka_klatek.py', 28, 'UJ8-26')]),
    'UJ8-30': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png', 'accepted frame of the same kitchen: ' + ROLA_KLATKA,
               [('media/E01_wspolne/bramka_klatek.py', 31, 'UJ8-30')]),
    'M10': (MIEJ + 'M10_KUCHNIA_VERA_MAREK_glowny.jpg', 'the kitchen: ' + ROLA_MIEJSCE +
            '; its stove stands on the opposite side, the left-right layout comes only from the text',
            [(DEC, 1723, 'przyjętego M10_glowny'), (INW, 22, 'PRZYJĘTA')]),
    'UJ9-15': (W + 'poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png',
               'accepted frame of the same dispatch room with Marta: her look and the look of the room only, not its camera',
               [('media/E01_wspolne/bramka_klatek.py', 34, 'UJ9-15')]),
    'UJ7-01': ('media/scena5/klatki/UJ7-01_start_v5.jpg',
               'accepted earlier frame of the same room, Marta seen from behind: the desks, monitors and the black desk telephone, '
               'not its camera',
               [(DEC, 1643, 'M09 i UJ7-01_start_v5'), (ST, 352, 'UJ7-01_start_v5 JEST na Git'), (DEC, 1717, 'S1 Marta')]),
    'MARTA': ('media/scena5/klatki/UJ7-05_start_v4.jpg',
              'Marta reference (accepted earlier frame, three-quarter view): her face, hair and graphite jacket, and the black desk '
              'telephone; not its camera or pose',
              [(DEC, 510, 'Q23 = A'), (OS6, 39, '15 plików jpg'), (DEC, 1717, 'S1 Marta'), (INW, 12, 'UJ7-05_start_v4.jpg')]),
    'MARTA_SC2': (POST + 'MARTA_38_sc2_H_37s.png',
                  'Marta reference (frame from an accepted earlier scene, standing): her figure, face, hair and jacket only, '
                  'not its camera or background',
                  [(DEC, 1717, 'klatka stojącej Marty'), (DEC, 129, 'Akceptacja sceny 2'), (INW, 65, 'MARTA_38_sc2_H_37s.png')]),
    'SALA': (MIEJ + 'REF_sala_pelna_FINAL_do_akceptacji.jpg',
             'sheet of dispatch-room views: ' + ROLA_MIEJSCE,
             [(DEC, 926, 'REF_sala_pelna_FINAL_do_akceptacji')]),
    'M02_V6': (MIEJ + 'M02_PSE_SALA_PL_glowny_v6.jpg', 'the dispatch room and its grey two-door cabinet: ' + ROLA_MIEJSCE,
               [(SALA5, 7, 'STATUS: **PASS**'), (SALA5, 48, 'PL_glowny')]),
    'M02_S_V5': (MIEJ + 'M02_PSE_SALA_PL_widok_S_v5.jpg', 'the back wall of the dispatch room: ' + ROLA_MIEJSCE,
                 [(SALA5, 7, 'STATUS: **PASS**'), (SALA5, 49, 'PL_widok_S')]),
    'S2H': ('media/scena2/wideo/S2-H_klatka_3.5s.png',
            'earlier-scene frame: ONLY the cabinet model, not its camera or angle',
            [(DEC, 129, 'Akceptacja sceny 2'), ('docs/produkcja/wideo/KARTY_UJEC_scena6.md', 578, 'S2-H')]),
    'DYZURNA': (POST + 'DYZURNA_30_glowny.jpg', 'duty-officer reference: her face, hair and clothes only, not the pose or background', []),
    'DYZURNA_34': (POST + 'DYZURNA_30_3_4_lewo.jpg', 'duty-officer reference, three-quarter view: face, hair, clothes only', []),
}
# Referencje przyjete, ktorych pliku jeszcze nie ma (inwentarz par. 4b: kadry z wideo sc. 2 "tylko plan, wyciagniecie po FC").
# Klatka z taka referencja: --generuj odmawia z kodem 2, dopoki plik nie istnieje.
OCZEKUJACE = {'MARTA_SC2': (INW, 57, '4b. Klatki z przyjętego wideo sc. 2')}
NIEDOLACZONE = {
    'widok_S (M09_..._widok_S.jpg)': 'brak na liscie przyjetych G (zasady pkt 2); brief 4.1: pozostale widoki M09 niespojne - nie uzywac; drzwi opisane slowami',
    'DABROWSKI_P2_41_3_4_lewo.jpg': f'NIEPRZYJETA ({DEC}:1722 S7/S8; {INW}:10); usunieta z UJ8-04 i UJ8-21',
    'MARTA_38_* (arkusz postaci)': f'bez odbioru ({INW}:12); Marta z przyjetych klatek sc. 6 ({DEC}:1717) i z kadru wideo sc. 2 (OCZEKUJACE)',
    'M10_mirrored': f'brak na Git; {ST}:320 "BEZ M10_mirrored"; uklad kuchni slowami (pochodna dozwolona: {DEC}:1723)',
    'STYL/*': 'G dopuszcza; pominiete, wzorzec stylu jest w opisie i w referencjach (koszt wejsc)',
    'VERA w UJ8-21': 'Very nie ma w kadrze (brief blok 20: Marek alone); identyczny obraz osoby spoza kadru grozi dodaniem postaci',
}

# --- Podstawienia globalne (kazde z powodem). Liczba wystapien >= 0.
GLOBALNE = [
    (' (target 1920x1080)', '', 'zlecenie: zakaz wymiarow w pikselach'),
    (', 1920x1080 pixels, RGB,', ',', 'zlecenie: zakaz wymiarow w pikselach'),
    ('the attached STYL frames and the attached input images', 'the attached input images', 'STYL nie jest dolaczany'),
    ('black flats', 'black flat shoes', f'{ST}:363 (r5: "black flat shoes"); brief tab. postaci: czarne plaskie buty'),
]
SLOWNIE = {'0.3': 'thirty centimetres', '0.5': 'half a metre', '0.9': 'ninety centimetres', '1.5': 'one and a half metres',
           '2': 'two metres', '2.5': 'two and a half metres', '3': 'three metres', '20cm': 'twenty centimetres'}

# --- EVAL_G_r1 U1: skroty zdan wspolnych opisow (stosowane do surowego zrodla PRZED podstawieniami klatki).
# Kazdy skrot zachowuje tresc zdania (liczby, strony, kolory, zakazy); usuwa powtorzenia i rysy twarzy, ktore niesie
# przyjeta referencja tozsamosci tej postaci (dolaczona w tej samej klatce, kontrola OSOBY_REF). Wystapien 0 albo 1.
_STY = ('STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background '
        'art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, ')
_STY_K = ('STYLE: feature-film Japanese anime, clean line art, soft cel shading, hand-painted backgrounds, semi-realistic '
          'proportions, muted natural colours, ')
_STY_K2 = 'STYLE: feature-film Japanese anime, clean line art, soft cel shading, hand-painted backgrounds, semi-realistic proportions; '
_R_SK = 'U1 skrot: ta sama tresc krocej'
K1_KROTKO = ('CAMERA K1: in the corner by the windows at the RIGHT end of the blackboard, looking diagonally back into the room; '
             'the blackboard runs along the RIGHT frame edge; behind: the long bench with drawers along the side wall and the '
             'wall with the closed wooden door.')
_PROPS_A = ('LAB PROPS (exact counts): ONE green blackboard with an abstract white-and-yellow chalk schematic of rectangles and '
            'arrows, NO letters or numbers; ONE white and ONE yellow chalk stick; ')
PROPS_KROTKO = (_PROPS_A + 'TWO plain wooden chairs about 1.5 m in front of the board, seats facing it, about 0.5 m apart; ONE '
                'loose pile of papers on the long bench with drawers along the side wall; desk lamps; ONE plain wooden door in the '
                'wall opposite the board, lever handle RIGHT, hinges left, opening inward.')
K2_KROTKO = ('CAMERA K2: in the corner by the benches at the LEFT end of the blackboard, looking diagonally back into the room; '
             'the blackboard runs along the LEFT frame edge; behind: two tall dark windows with night city lights and the wall '
             'with the closed wooden door.')
_R_TW = 'U1 skrot: rysy twarzy i szczegoly stroju niesie przyjeta referencja tozsamosci (dolaczona w tej klatce)'
SKROTY = [
    (_STY + 'no photographic look; the same drawing style as the attached input images.',
     _STY_K2 + 'style of the attached images.', _R_SK + '; muted colours w LIGHT, "photorealistic" w Avoid kazdej klatki z tym zdaniem'),
    (_STY + 'painted illustration look; the same drawing style as the attached STYL frames and the attached input images.',
     _STY_K + 'painted illustration look; drawing style of the attached images.', _R_SK + '; STYL nie jest dolaczany'),
    (_STY + 'painted illustration look; the same drawing style as the attached input images.',
     _STY_K + 'painted illustration look; drawing style of the attached images.', _R_SK),
    ('FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from '
     'edge to edge.', 'FORMAT: one 16:9 full-frame still.', _R_SK + '; zakaz wymiarow w pikselach'),
    ('FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no '
     'panel frames, no speech bubbles.',
     'FORMAT: one 16:9 full-frame still.',
     _R_SK + '; zakaz wymiarow w pikselach; paski, ramki i dymki stoja w "Avoid" kazdej klatki z tym zdaniem'),
    ('FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge '
     'to edge as one continuous film frame.', 'FORMAT: one 16:9 full-frame still, one continuous film frame.', _R_SK + '; zakaz wymiarow w pikselach'),
    ('TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent '
     'lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette '
     '(beige, faded gold, olive, matte brown), between cold and warm.',
     'LIGHT: Warsaw, 29 years ago, late evening; only warm desk lamps; dark windows, night city lights; faded, muted palette '
     'between cold and warm (beige, faded gold, olive, matte brown).', _R_SK),
    ('PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in '
     'two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow '
     'chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the '
     'board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side '
     'wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the '
     'door leaf as seen from inside the room, hinges on the left, the door opens into the room.',
     PROPS_KROTKO, _R_SK),
    ('CAMERA K1: in the corner by the windows next to the RIGHT end of the blackboard, looking diagonally back into the room; the '
     'blackboard runs along the RIGHT edge of the frame; in the background the long laboratory bench with drawers along the side '
     'wall and the wall with the closed wooden door.',
     K1_KROTKO, _R_SK),
    ('CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the '
     'room; the blackboard runs along the LEFT edge of the frame; in the background two tall dark windows with night city lights '
     'and the wall with the closed wooden door.',
     K2_KROTKO, _R_SK),
    ('a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high '
     'cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin,',
     'about 35 (the woman in the attached Vera reference, same face and clothes): tall, fair skin,', _R_TW),
    ('shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black '
     'long-sleeve top with a round neckline, sleeves slightly pushed up; dark-graphite straight trousers; black flats; no apron, '
     'no jewellery.', 'light-blond hair pinned back; navy top; dark-graphite straight trousers; black flats; no apron, no jewellery.', _R_TW),
    ('a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown '
     'eyes, straight dark eyebrows, expressive mouth, clean-shaven;',
     'about 41 (the man in the attached Marek reference, same face and clothes): clean-shaven;', _R_TW),
    ('; a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows; black trousers; dark-grey shoes; no tie, '
     'no glasses, no jewellery.', '; grey-olive shirt with a chest pocket, sleeves rolled up; black trousers; dark-grey shoes; '
     'no tie, glasses or jewellery.', _R_TW),
    ('short dark-brown slightly tousled hair;', 'short dark-brown tousled hair;', _R_SK),
    ('a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, '
     'alert brown eyes;', '38 (the woman in the attached Marta reference, same face and clothes): focused look;', _R_TW),
    ('RULES: EXACTLY TWO people in the whole frame, each appears ONCE; nobody close to the camera, no shoulder or head in the '
     'foreground.', 'RULES: EXACTLY TWO people, each appears ONCE; nobody near the camera.', _R_SK + '; glowa i bark w pierwszym planie to "nobody near the camera"'),
    ("All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or "
     "limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody "
     "passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). "
     "Static camera.",
     "Five fingers per hand; left and right are the viewer's; solid furniture; papers and screens unreadable; static camera.",
     _R_SK + '; otwarte usta, dodatkowe konczyny, uklon i tekst stoja w "Avoid" kazdej klatki z tym zdaniem'),
    ("RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and "
     "objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright "
     "posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person "
     "stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static "
     "camera.",
     "RULES: EXACTLY ONE person in the foreground, each person appears ONCE; nothing near the camera; mouths CLOSED; five fingers "
     "per visible hand, two arms and two hands per person; upright posture; left and right are the viewer's; furniture is solid, "
     "people stay clear of it; screens, papers, keyboards and phone buttons blank or softly blurred; static camera.", _R_SK),
    ("THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its "
     "left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room "
     "(as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side "
     "of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part "
     "with plain blank keys, one small green line light.",
     "THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at its LEFT end next to its left monitor, "
     "about 20 cm from the front edge: a black office desk telephone, the same model as on every desk (as in the attached "
     "scene-6 frames): low angled black base, handset lying lengthwise on the hook along the LEFT side of the base, black coiled "
     "cord, keypad and small grey display on the right with blank keys, one small green line light.", _R_SK),
    ("THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT "
     "WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, "
     "at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the "
     "right of the screen a black speaker panel; the rest of the front wall is a plain wall surface.",
     "THE ROOM (the dispatch room of the attached room images, fixed geography): on the FRONT WALL ONE large wall screen with a "
     "calm GREEN map of Poland and thin white grid lines; left of it a closed grey metal TWO-DOOR cabinet with two vertical "
     "handles in the middle and a potted plant; right of it a black speaker panel; the rest is plain wall.", _R_SK),
]


def _slownie(m):
    k = m.group(1) + ('cm' if m.group(2) == 'cm' else '')
    if k not in SLOWNIE:
        raise ValueError(f'odleglosc "{m.group(0)}" bez zapisu slownego')
    return SLOWNIE[k]


# --- Klatki od nowa: zrodlo opisu, referencje, podstawienia, poprawki z G, negatywy z G, konflikty.
# Poprawka/negatyw = (linia STATUS albo (plik, linia), [fragmenty doslowne], tekst EN). Konflikt = (linia, fragment, opis PL).
MARTA_STOI = ['MARTA', 'MARTA_SC2', 'UJ7-01', 'SALA', 'UJ9-15']   # Marta stoi (brief bloki 33-36): + kadr stojacej Marty z sc. 2
OD_NOWA = {
 'UJ8-01 START': dict(
    opis=(PP, 277, 'CAMERA K3'), neg=(PP, 283, 'readable equations'), refy=['M09'],
    podst=[('EDIT SCOPE: work on the attached image E01_SC07_UJ8-01_start.png from package 01; repaint only the chalk ledge and the '
            'outer edge band of the wooden frame, and keep every other pixel identical. ', '', f'{ST}:304 "bez zdania EDIT SCOPE"; brak obrazu GPT'),
           ('the attached STYL frames and the attached laboratory image M09', 'the attached laboratory reference image', 'STYL nie jest dolaczany'),
           ('the same as the attached M09 laboratory image', 'the same as the attached laboratory reference image', 'nazwa pliku poza promptem'),
           ('the abstract schematic of the attached image, line for line: the same rectangles, arrows, the small circle and the end ticks, '
            'in the same places,', 'an abstract schematic of rectangles and arrows with a small circle and end ticks,',
            'brak obrazu GPT (ECHO-258); konflikt K-UJ8-01'),
           (', in their present places', '', 'odwolanie do obrazu GPT'),
           ('plaster wall as in M09,', 'plaster wall as in the attached laboratory reference image,', 'nazwa pliku poza promptem')],
    fix=[(304, ['brązowe drewno ramy styka się z ochrowym tynkiem jedną czystą, ciepłą linią, bez jasnej, kremowej ani szarej linii 1 px'],
          'On all four edges of the blackboard frame the brown wood of the frame meets the ochre plaster in one clean, warm line, '
          'with no light, cream or grey hairline.'),
         (304, ['Rysunek tablicy (stan A), ochra ściany, drewno półki z obiema kredami'],
          'The board drawing is in state A; the ochre wall; the wooden ledge with both chalk sticks.')],
    negG=[], konflikt=[(304, 'Rysunek linia w linię jak w stanie A',
          'G wymaga rysunku tablicy linia w linie z v3 (obraz GPT tej klatki), a ECHO-258 zakazuje obrazu GPT tej klatki; '
          'bez v3 rysunek tylko slowami')]),
 'UJ8-02 START': dict(
    opis=(BR, 292, 'CAMERA K1'), neg=(BR, 297, 'letters on the board'), refy=['M09', 'VERA', 'MAREK'],
    podst=[(K1_KROTKO + ' ', '', f'U1: kamere K1 i tlo podaje poprawka {ST}:305 na poczatku promptu'),
           (PROPS_KROTKO, _PROPS_A + 'TWO plain wooden chairs about 1.5 m in front of the board, seats facing it, about 0.5 m '
            'apart; ONE loose pile of papers on the bench; desk lamps; the door opens inward.',
            f'U1: blat i drzwi (sciana, klamka, zawiasy) podaje poprawka {ST}:305'),
           ('SHOT: wide shot at standing eye height. Vera stands frame-LEFT, nearer to the camera (about 3 m away); Marek stands '
            'frame-RIGHT, farther away; both stand about 0.5 m in front of the blackboard, facing it, so their faces are seen in '
            'three-quarter view toward the camera. Marek holds the white chalk in his RIGHT hand raised at the board, about to '
            'draw; Vera holds the yellow chalk in her RIGHT hand, lowered.',
            'SHOT: wide, at standing eye height. Vera frame-LEFT, nearer (about 3 m from the camera); Marek frame-RIGHT, farther; '
            'both face the board from about 0.5 m, faces in three-quarter view toward the camera. Marek raises the white '
            'chalk in his RIGHT hand at the board, about to draw; Vera holds the yellow chalk in her RIGHT hand.',
            f'U1 skrot; U6: bez "lowered", bo {ST}:305 "ręka z kredą sięga tablicy"'),
           ('Behind them the two wooden chairs stand EMPTY.', 'The chairs are EMPTY.',
            f'U1: polozenie krzesel za Vera podaje poprawka {ST}:305')],
    fix=[(305, ['Vera kadr-LEWO w zasięgu ręki od tablicy: ok. 0,5 m od jej powierzchni, naprzeciw przerwy między dwoma środkowymi '
                'prostokątami; ręka z kredą sięga tablicy, krzesła zostają za nią'],
          'Vera stands frame-LEFT within arm\'s reach of the board, about half a metre from it, opposite the gap between the two '
          'middle rectangles; her chalk hand reaches the board; both chairs stay behind her.'),
         (305, ['kamera w narożniku przy oknie, na PRAWYM końcu tablicy, patrzy ukośnie w głąb (dwa punkty zbiegu)'],
          'Camera K1: in the window corner at the RIGHT end of the board, looking diagonally into the room (two vanishing points).'),
         (305, ['długi blat z szufladami na dalszej ścianie, która w dalekim narożniku styka się ze ścianą tablicy'],
          'The long bench with drawers stands on the far wall, meeting the board wall in the far corner.'),
         (305, ['jedyne drewniane drzwi, zamknięte, w ścianie kadr-LEWO równoległej do tablicy, bliżej kamery niż jej środek, '
                'klamka po prawej, zawiasy po lewej'],
          'The only door, wooden and closed, is in the frame-LEFT wall parallel to the board, nearer the camera than that wall\'s '
          'middle; handle right, hinges left.')],
    negG=[(305, ['drzwi na ścianie stykającej się z tablicą', 'blat naprzeciw tablicy', 'drugie drzwi'],
           'a door in the wall meeting the board, a bench opposite the board, a second door')],
    konflikt=[]),
 'UJ8-04 START': dict(
    opis=(PP, 353, 'CAMERA K2'), neg=(PP, 361, 'text, letters'), refy=['M09', 'MAREK', 'UJ8-10'],
    podst=[('as in the attached M09 image', 'as in the attached laboratory reference image', 'nazwa pliku poza promptem'),
           ('the same proportion as in the attached accepted frame UJ8-10', 'the same proportion as in the attached accepted frame of '
            'the same laboratory', 'nazwa klatki poza promptem'),
           ('; the framing and Marek\'s pose as in the attached package-01 frame E01_SC07_UJ8-04_start.png, but with the narrow pillar '
            'described below', '', f'{ST}:307 "BEZ v2 i BEZ P01"; kadr i poza opisane w SHOT')],
    fix=[(307, ['Za barkami i w szczelinach włosów tylko nocna szyba albo wąski filar'],
          'Behind both shoulders and in the gaps of his hair only the dark night glass or the narrow wall pillar.'),
         (307, ['Bez beżowej obwódki i pionowych smug', 'bez fragmentów ramy'],
          'No beige outline and no vertical streaks around him, no pieces of a frame at his shoulders.'),
         (307, ['Każde okno ma dokładnie jeden środkowy słupek i dwie równe kolumny szyb, bez „ducha” słupka'],
          'Each window has exactly one vertical centre bar and two equal columns of panes, with no faint ghost of a bar.'),
         (307, ['Proporcja filar/okno 0,27–0,36 dla KAŻDEGO okna osobno'],
          'For EACH window separately the pillar is between about a quarter and about a third of that window\'s width.'),
         (365, ['to CEL'], 'Both windows are about equally wide.'),
         (307, ['Marek: twarz, włosy, koszula z kieszenią, zamknięte usta', 'wzrok kadr-LEWO. Kadr K2 zbliżenie, drzwi poza kadrem'],
          'Marek: face, hair, shirt with the pocket, closed mouth, eyes to frame-LEFT; K2 close-up; the door is outside the frame.')],
    negG=[], konflikt=[]),
 'UJ8-05-06 START': dict(
    opis=(BR, 364, 'CAMERA K1'), neg=(BR, 369, 'looking at each other'), refy=['M09', 'VERA', 'MAREK'],
    podst=[(K1_KROTKO + ' ', '', f'U1: kamere K1 i tlo podaje poprawka {ST}:308 na poczatku promptu')],
    fix=[(308, ['kamera w narożniku przy oknie, na prawym końcu tablicy, patrzy ukośnie'],
          'Camera K1 stands in the corner by the window at the right end of the blackboard and looks diagonally into the room.'),
         (308, ['długi blat z szufladami, lampą i kartkami na dalszej ścianie, stykającej się w dalekim narożniku ze ścianą tablicy'],
          'The long bench with drawers, a lamp and sheets of paper stands along the far wall, which meets the blackboard wall in the far corner.'),
         (308, ['jedyne drzwi, zamknięte (klamka prawo, zawiasy lewo), w ścianie kadr-LEWO równoległej do tablicy, bliżej kamery niż jej środek'],
          'The only door, closed (handle on the right, hinges on the left), is in the frame-LEFT wall parallel to the blackboard, '
          'closer to the camera than the middle of that wall.'),
         (308, ['Dwa puste drewniane krzesła ok. 1,5 m przed tablicą, siedziskami do niej, za postaciami'],
          'Two empty wooden chairs stand about one and a half metres in front of the blackboard, seats facing it, behind the two people.'),
         (308, ['Vera i Marek (twarze, ubrania, pozy, zamknięte usta, kreda w prawych rękach), tablica w stanie B'],
          'Vera and Marek have closed mouths and hold the chalk in their right hands; the board is in state B.')],
    negG=[], konflikt=[]),
 'UJ8-08 START': dict(
    opis=(BR, 422, 'CAMERA K2'), neg=(BR, 427, 'Vera in the foreground'), refy=['M09', 'VERA', 'MAREK'], podst=[],
    fix=[(309, ['Krzesło Very tuż obok krzesła Marka (na lewo od niego): ok. 0,5 m między środkami siedzisk, wąska szczelina'],
          'Vera\'s chair stands right next to Marek\'s chair, on his left: about half a metre between the seat centres, a narrow gap.'),
         (309, ['oba krzesła ok. 1,5 m od tablicy; Vera nieostra, patrzy na Marka'],
          'Both chairs stand about one and a half metres from the blackboard; Vera is out of focus and looks at Marek.'),
         (309, ['Tablica w stanie B: krótka biała strzałka i żółty ✓ między dwoma środkowymi prostokątami'],
          'Board state B: a short white arrow and a yellow tick mark between the two middle rectangles.'),
         (363, ['czarne płaskie buty, bez obcasa'], 'Vera wears black flat shoes without heels, not pumps.'),
         (309, ['Marek (patrzy w lewo i w górę, nie na Verę; usta zamknięte', 'dwie dłonie na kolanach', 'kreda na półce (biała i żółta)'],
          'Marek looks left and up, not at Vera, mouth closed, both hands on his knees; the white and the yellow chalk lie on the ledge.')],
    negG=[], konflikt=[]),
 'UJ8-11 START': dict(
    opis=(PP, 432, 'CAMERA K4'), neg=(PP, 442, 'text, letters'), refy=['M09', 'VERA', 'MAREK'],
    podst=[('; the framing and the poses as in the attached package-01 frame E01_SC07_UJ8-11_start.png, but with the door moved to the '
            'LEFT half as described below', '', f'{ST}:311 ODP tylko jako przewodnik; ECHO-258 bez obrazu GPT'),
           ('at about x 450 of 1920', 'a little less than a quarter of the frame width from the left edge', 'zakaz pikseli; 450/1920'),
           ('at about x 860 of 1920', 'a little less than half of the frame width from the left edge', 'zakaz pikseli; 860/1920'),
           ('at about x 800, y 510', 'a little left of that edge, at about mid-height of the frame', 'zakaz pikseli; 800/1920, 510/1080')],
    fix=[(311, ['Neutralne, poziome usta Very w samej generacji'], 'Vera\'s mouth is neutral, closed and horizontal.'),
         (311, ['Drzwi w LEWEJ połowie kadru', 'ok. 0,9 m'],
          'The door is in the LEFT half of the frame; its leaf is about ninety centimetres wide.'),
         (311, ['między ościeżem okna a futryną ≥ ok. 60 px gładkiej ściany'],
          'A strip of plain wall separates the window reveal from the door frame.'),
         (311, ['gładka ściana, bez drzwi i futryny'],
          'The RIGHT half of the frame behind Marek is a plain wall, with no door and no door frame.'),
         (311, ['okno przy lewej krawędzi, Vera po lewej i Marek po prawej, pozy, krzesła, ubrania, oboje z zamkniętymi ustami (nikt nie mówi)'],
          'The window is at the left edge; Vera on the left and Marek on the right sit on chairs, both with closed mouths.')],
    negG=[], konflikt=[]),
 'UJ8-16 START': dict(
    opis=(BR, 624, 'CAMERA K2'), neg=(BR, 629, 'Vera in the foreground'), refy=['M09', 'VERA', 'MAREK'],
    podst=[(K2_KROTKO, 'CAMERA K2: in the corner by the benches at the LEFT end of the blackboard, looking diagonally back into '
            'the room.', f'U1: uklad (tablica przy lewej krawedzi, okna, drzwi, blat) podaje poprawka {ST}:316'),
           (PROPS_KROTKO, _PROPS_A + 'TWO plain wooden chairs, seats facing the board, about 0.5 m apart; ONE loose pile of papers '
            'on the long bench with drawers; desk lamps; ONE plain wooden door, opening inward.',
            f'U1: odleglosc krzesel i zawiasy/klamke drzwi podaje poprawka {ST}:316')],
    fix=[(316, ['Oba krzesła ok. 1,5 m od ściany z tablicą'],
          'Both wooden chairs stand about one and a half metres from the blackboard wall.'),
         (363, ['czarne płaskie buty, bez obcasa'], 'Vera wears black flat shoes without heels, not pumps.'),
         (316, ['Usta Marka zamknięte, zalecenie szerokość ≥ 40 px'],
          'Marek\'s mouth is closed, lips together, drawn at its natural full width.'),
         (316, ['tablica przy lewej krawędzi, dwa okna, drzwi (zawiasy po lewej, klamka po prawej), blat zachodni z prawej'],
          'Layout: the blackboard along the LEFT frame edge, two windows, the closed door (hinges left, handle right), the '
          'laboratory bench frame-RIGHT.'),
         (316, ['Marek (twarz, koszula, dłonie na stosie)'], 'Marek\'s hands rest on the pile of paper sheets.')],
    negG=[], konflikt=[]),
 'UJ8-17 START': dict(
    opis=(BR, 648, 'CAMERA K1'), neg=(BR, 653, 'open door'), refy=['M09', 'VERA', 'MAREK'], podst=[],
    fix=[(317, ['Na ścianie okien (wschodniej) dwa okna z filarem jak w M09/K2, zamiast trzech'],
          'On the window wall there are two windows with a wall pillar between them, not three windows.'),
         (317, ['w stanie B: biała strzałka i żółty ✓ między środkowymi prostokątami; bez pseudoznaków'],
          'The blackboard is in state B: a white arrow and a yellow tick mark between the middle rectangles; no letter-like marks.'),
         (317, ['Krzesła ok. 1,5 m od tablicy'], 'The chairs stand about one and a half metres from the blackboard.'),
         (317, ['Vera (zgodna ze wzorcem), Marek w tle, drzwi zamknięte w głębi (zawiasy po lewej, klamka po prawej), dwie kredy na półce'],
          'Marek is in the background; the closed door in the depth (hinges on the left, handle on the right); two chalk sticks on the ledge.')],
    negG=[], konflikt=[]),
 'UJ8-18 START': dict(
    opis=(BR, 682, 'CAMERA K2'), neg=(BR, 687, 'Vera close to camera'), refy=['M09', 'VERA', 'MAREK'], podst=[],
    fix=[(318, ['Usunąć brązową, schodkową łatę wokół kartek i lewej dłoni Marka'],
          'No brown stepped patch around the papers and Marek\'s left hand.'),
         (318, ['odsłonić biodro i lewą nogę Very (granatowa bluzka, grafitowe spodnie) oraz tło drzwi; krawędź kartek ostra, bez obwódki'],
          'Vera\'s hip and left leg (navy top, graphite trousers) and the door behind her are visible; the edge of the papers is sharp, with no outline.'),
         (318, ['Stolik z lampką: HD x 735–1105'],
          'The small table with a lamp stands between about two fifths and three fifths of the frame width from the left edge.'),
         (318, ['Blat zachodni: dolna krawędź przy HD x≈870'],
          'The lower end of the west bench reaches to a little left of the middle of the frame.'),
         (318, ['Krzesła ok. 1,5 m od tablicy'], 'The chairs stand about one and a half metres from the blackboard.'),
         (318, ['Stos kartek w lewej dłoni Marka (5 palców), prawa dłoń, drzwi (zawiasy po lewej, klamka po prawej), dwie kredy'],
          'Marek holds the pile of papers in his left hand with five fingers; his right hand, the door (hinges on the left, handle '
          'on the right) and two chalk sticks are visible.')],
    negG=[], konflikt=[]),
 'UJ8-21 START': dict(
    opis=(BR, 754, 'CAMERA KB'), neg=(BR, 759, 'second person'),
    refy=['MAREK', 'M10', 'UJ8-22', 'UJ8-25', 'UJ8-26', 'UJ8-30'],
    podst=[('(the kitchen of the attached M10_mirrored image (already mirrored — use as is);', '(the kitchen of the attached kitchen images;',
            f'{ST}:320 BEZ M10_mirrored; orientacja slowami')],
    fix=[(320, ['Marek na TYLNYM krześle okrągłego stołu, między stołem a kredensem, z kredensem tuż za plecami'],
          'Marek sits on the BACK chair of the round table, between the table and the dresser, with the dresser right behind his back.'),
         (320, ['Krzesło od strony przejścia, po lewej, ma być puste'], 'The chair on the doorway side, on the left, is empty.'),
         (320, ['Ściana tylna od lewej: lodówka, okrągła makata z krzesełkiem dziecięcym pod nią i na PRAWO od niej, obraz, włącznik, przejście'],
          'The back wall from the left: the refrigerator, a round wall hanging with the child\'s high chair below it and to its RIGHT, '
          'a picture, a light switch, the doorway.'),
         (320, ['ściana lodówka–przejście węższa niż otwór przejścia z ościeżnicą (≈0,8'],
          'The wall between the refrigerator and the doorway is narrower than the doorway opening with its frame (about four fifths of it).'),
         (320, ['Ujęcie ¾. Usta zamknięte, w całości widoczne'], 'Three-quarter view; his mouth closed and fully visible.'),
         (320, ['Wzrok w dół, na TRZY kartki w LEWEJ ręce'], 'His eyes look down at the THREE sheets of paper in his LEFT hand.')],
    negG=[(320, ['Nie: Marek na lewym krześle, wycinek ani powiększenie, tekst'], 'Marek on the left chair, a cropped or enlarged view, text')],
    konflikt=[]),
 'UJ9-02 START': dict(
    opis=(PP, 900, 'CAMERA: static'), neg=(PP, 906, 'brand name on monitors'), refy=['M02_S_V5', 'SALA', 'DYZURNA', 'DYZURNA_34'],
    podst=[('the attached STYL frames;', 'the attached input images;', 'STYL nie jest dolaczany'),
           ('the attached full-room board REF_sala_pelna_FINAL', 'the attached sheet of room views', 'nazwa pliku poza promptem'),
           ('the attached image M02_PSE_SALA_PL_widok_S_v5', 'the attached back-wall image', 'nazwa pliku poza promptem')],
    fix=[(327, ['Plan średni od pasa, dyżurna przy swoim biurku w ostatnim rzędzie, przy tylnej ścianie, obok swojego pustego krzesła; '
                'ujęcie ¾, wzrok kadr-LEWO'],
          'Medium shot from the waist up: the duty officer at her own desk in the last row by the back wall, next to her own empty '
          'chair; three-quarter view, eyes to frame-LEFT.'),
         (327, ['Tło: tylna ściana z długim oknem wewnętrznym, nieostra; szklane drzwi poza kadrem'],
          'Background: the back wall with the long interior window, out of focus; the glass doors are outside the frame.'),
         (327, ['W tle dokładnie 2 siedzących operatorów przy sąsiednich biurkach, przodem do kamery'],
          'In the background exactly two seated operators at the neighbouring desks, facing the camera.'),
         (327, ['każde widoczne krzesło zajęte, z wyjątkiem jej własnego'], 'Every visible chair is occupied except her own.'),
         (327, ['Czyste tyły monitorów, ciągłe linie barków', 'Ramki monitorów bez logo'],
          'Clean backs of the monitors, continuous shoulder lines; monitor bezels without logos.'),
         (327, ['Usta zamknięte, ≥ 40 px szerokości'], 'Her mouth is closed, drawn at its natural full width.')],
    negG=[], konflikt=[]),
 'UJ9-03 START': dict(
    opis=(BR, 1115, 'SHOT (START FRAME)'), neg=(BR, 1120, 'text, letters'), refy=['MARTA', 'UJ7-01', 'SALA', 'UJ9-15'],
    podst=[('(as in the attached scene-6 frames)', '(as in the attached earlier frames of this room)', f'nazwa sceny poza promptem; klatki sc. 6 dolaczone ({DEC}:1717)')],
    fix=[(328, ['Marta z krzesłem na wprost swoich dwóch monitorów', 'klawiatura przed nią'],
          'Marta sits with her chair straight in front of her own two monitors, the keyboard in front of her.'),
         (328, ['Jej telefon po jej PRAWEJ stronie'], 'Her telephone is on her RIGHT side.'),
         (328, ['Usunąć kartkę z pustego biurka'], 'There is no sheet of paper on the empty desk.')],
    negG=[], konflikt=[]),
 'UJ9-04 START': dict(
    opis=(BR, 1152, 'SHOT: medium shot'), neg=(BR, 1157, 'text, letters'), refy=MARTA_STOI,
    podst=[('(as in the attached scene-6 frames)', '(as in the attached earlier frames of this room)', f'nazwa sceny poza promptem; klatki sc. 6 dolaczone ({DEC}:1717)')],
    fix=[(329, ['Rzędy biurek przodem do telebimu (operatorzy zwróceni w lewo kadru), wolny pas przy oknach'],
          'The rows of desks face the wall screen (the operators are turned to frame-LEFT); a free strip of floor by the windows.'),
         (329, ['Ramki monitorów bez znaków'], 'Monitor bezels without any marks.'),
         (329, ['telefon biurkowy przy pustym stanowisku obok, bez telefonu ściennego'],
          'The desk telephone stands at the empty desk next to her; there is no wall telephone.'),
         (329, ['W oknie bez rozpoznawalnego budynku (DU-1)'], 'No recognisable building in the windows.'),
         (329, ['Marta w prawej połowie kadru, ¾ w lewo, usta zamknięte'],
          'Marta is in the right half of the frame, three-quarter view to the left, mouth closed.')],
    negG=[], konflikt=[(329, 'ręce wzdłuż ciała', 'G "Czego nie ruszac": rece wzdluz ciala (OCENA P01-d); brief blok 33 (ECHO-224): '
                         'prawa dlon tuz nad sluchawka, lewa reka wzdluz ciala; prompt wg briefu, do rozstrzygniecia')]),
 'UJ9-05 START': dict(
    opis=(BR, 1179, 'SHOT: close-up'), neg=(BR, 1184, 'text, letters'), refy=MARTA_STOI,
    podst=[('(as in the attached scene-6 frames)', '(as in the attached earlier frames of this room)', f'nazwa sceny poza promptem; klatki sc. 6 dolaczone ({DEC}:1717)'),
           ('from the same side as the attached UJ9-04 image', 'from the same side as the wide shot of her at the empty desk '
            '(camera in the central aisle at the left end of the console)', f'UJ9-04 odrzucona; strona kamery z briefu {BR}:1152')],
    fix=[(330, ['Palce prawej dłoni połączone z dłonią i z uniesionym prawym przedramieniem'],
          'The fingers of her right hand are joined to the hand and to the raised right forearm.'),
         (330, ['Przewód ciągły, usta i bliższy policzek widoczne'], 'The cord is continuous; her mouth and the nearer cheek are visible.'),
         (330, ['W oknie bez rozpoznawalnego budynku (DU-1)'], 'No recognisable building in the windows.'),
         (330, ['Zamknięte usta (TRUE)'], 'Her mouth is closed.')],
    negG=[], konflikt=[]),
 'UJ9-06 START': dict(
    opis=(BR, 1206, 'SHOT: big close-up'), neg=(BR, 1211, 'text, letters'), refy=MARTA_STOI,
    podst=[('(as in the attached scene-6 frames)', '(as in the attached earlier frames of this room)', f'nazwa sceny poza promptem; klatki sc. 6 dolaczone ({DEC}:1717)')],
    fix=[(331, ['Duże zbliżenie twarzy (od brody do czoła)'], 'Big close-up of her face, from the chin to the forehead.'),
         (331, ['Tło jednolicie rozmyte, ściana lub okno: bez czytelnej mapy Polski, bez telebimu, bez drugiego aparatu', 'bez pustych krzeseł'],
          'The background is evenly blurred wall or window: no readable map of Poland, no wall screen, no second telephone, no empty chairs.'),
         (331, ['Słuchawka widoczna tylko krawędzią, za prawym policzkiem'], 'The handset shows only as an edge behind her right cheek.')],
    negG=[], konflikt=[]),
 'UJ9-07 START': dict(
    opis=(BR, 1233, 'SHOT: chest-up'), neg=(BR, 1238, 'text, letters'), refy=MARTA_STOI,
    podst=[('(as in the attached scene-6 frames)', '(as in the attached earlier frames of this room)', f'nazwa sceny poza promptem; klatki sc. 6 dolaczone ({DEC}:1717)'),
           ('than in the attached UJ9-04 image', 'than in the wide shot of her at the empty desk', f'{ST}:332 BEZ UJ9-04')],
    fix=[(332, ['Dłoń połączona z przedramieniem, usta wolne i widoczne, prawa ręka przy prawym uchu'],
          'Her hand is joined to the forearm, her mouth free and visible, her right hand at her right ear.'),
         ((INW, 71), ['czarna obudowa, słuchawka wzdłuż LEWEGO boku, spiralny przewód'],
          'The desk telephone is black; its empty hook runs along the LEFT side of the base; the cord is coiled.')],
    negG=[], konflikt=[],
    rozstrzygniete=[{'zrodlo': f'{ST}:332', 'fragment_zrodla': 'pusta wnęka na słuchawkę z prawej, gładka jasnoszara słuchawka',
                     'rozstrzygniecie': f'S3 ({DEC}:1720; {INW}:71): obowiazuje KS8 w. 277 - czarny telefon, sluchawka wzdluz '
                                        'LEWEGO boku, spiralny przewod; fragment G nie wchodzi do promptu'}]),
 'UJ9-16 START': dict(
    opis=(PP, 967, 'THE OBJECT'), neg=(PP, 973, 'open cabinet door'), refy=['M02_V6', 'S2H', 'SALA'],
    podst=[('the same cabinet as in the attached frame S2-H and in the attached package-01 image',
            'the same cabinet as in the attached frame from the earlier scene', f'{ST}:334 ODP P01 wylaczony (ECHO-258)'),
           ("CAMERA: static, at the eye height of a seated person, placed at the front-RIGHT of the cabinet, in the direction of "
            "Marta's desk in the right half of the room, looking slightly up at the cabinet. The front of the cabinet faces the "
            "camera at a slight angle; a narrow strip of the cabinet's RIGHT side panel is visible along its right edge, and the "
            "left side panel stays hidden behind the front; the top edge of the cabinet slopes gently down toward frame-LEFT.",
            "CAMERA: static, at the front-RIGHT of the cabinet, toward Marta's desk in the right half of the room; the front of "
            "the cabinet faces the camera at a slight angle.",
            f'U1: wysokosc kamery, widok z dolu, prawy bok i spadek gornej krawedzi podaje poprawka {ST}:334'),
           ('SHOT: close shot of the cabinet filling the centre of the frame; the potted plant at frame-LEFT; along the '
            'frame-RIGHT edge a soft, out-of-focus strip of the calm GREEN map on the wall screen.',
            'SHOT: close shot of the cabinet filling the centre of the frame; the map on the wall screen is calm GREEN.',
            f'U1: roslina i pas mapy podaje poprawka {ST}:334')],
    fix=[(334, ['Ta sama szafa widziana z przodu-PRAWEJ, z wysokości siedzącej osoby, lekko z dołu'],
          'The same cabinet seen from its front-RIGHT, from the eye height of a seated person, slightly from below.'),
         (334, ['Widoczny wąski pas prawego boku, lewy bok niewidoczny'],
          'A narrow strip of the cabinet\'s right side panel is visible; the left side panel is not visible.'),
         (334, ['Górna krawędź lekko opada ku lewej stronie kadru'], 'The top edge of the cabinet slopes gently down toward frame-LEFT.'),
         (334, ['Roślina z lewej, nieostry skraj zielonej mapy przy prawej krawędzi'],
          'The plant at frame-LEFT; a soft, out-of-focus edge of the green map at the frame-RIGHT edge.'),
         (334, ['Dwa uchwyty, skrzynka na górze, gładka tabliczka, model szafy jak w S2-H, domknięte skrzydła. Brak teczki, osób i tekstu.'],
          'Two vertical handles, a small box on top, a plain smooth plate, the cabinet model of the earlier-scene frame, '
          'both doors closed. No folder, no people, no text.')],
    negG=[], konflikt=[]),
}

# --- Blokady w KODZIE (kod 2): klatka -> (powod, plik, linia, kotwica)
DU3 = ['UJ8-09 START', 'UJ8-13 START', 'UJ8-15 START', 'UJ8-23 START', 'UJ8-24 START', 'UJ8-27 START', 'UJ8-29 START', 'UJ9-01 START']
BLOKADY = {'UJ8-03 START': ('wylaczona z generacji do tematu SEEDREAM-UJ8-03-PRZEKLAD (1ae0e85)', ST, 306, '1ae0e85'),
           'UJ8-23 KONIEC': ('czeka na przyjecie UJ8-23 START v3', ST, 322, 'WSTRZYMANA'),
           'UJ9-10 START': ('DU-2: domyslnie nie generowac', ST, 333, 'DU-2'),
           'UJ8-12 START': ('Seedream NIE: edycja lokalna (1d48255 pkt 3)', ST, 312, '**NIE**'),
           'UJ9-17 START': ('Seedream NIE: edycja lokalna (1d48255 pkt 3)', ST, 335, '**NIE**'),
           'UJ8-14 START': ('Seedream NIE: obraz OK, tylko paczka (1d48255 pkt 2)', ST, 314, '**NIE**'),
           'UJ8-20 START': ('Seedream NIE: obraz OK, tylko paczka (1d48255 pkt 2)', ST, 319, '**NIE**')}
# Pytania do wlasciciela (inwentarz par. 6; w REJESTR_TEMATOW "Q98-Q102"): klatki, ktorych dotycza, NIE sa odblokowane.
BLOKADY['UJ9-02 START'] = ('pytania do wlasciciela: S4 dyzurna, S5 tylna sciana, przyjecie DYZURNA_30 (inwentarz par. 6 pkt 1, 2, 4)',
                           INW, 78, 'S4, dyżurna')
BLOKADY['UJ9-04 START'] = ('pytania do wlasciciela: DU-1 Palac w oknie i rece Marty (inwentarz par. 6 pkt 3, 5)', INW, 82,
                           'UJ9-04, ręce Marty')
BLOKADY['UJ9-05 START'] = ('pytanie do wlasciciela: DU-1 Palac w oknie (inwentarz par. 6 pkt 3)', INW, 80, 'DU-1, Pałac Kultury')
for _k in DU3:
    BLOKADY[_k] = ('DU-3: edycja maska wstrzymana (bezpieczne zachowanie domyslne G)', ST, 340, 'DU-3. Edycje maską')
BLOKADY_ZDJETE = {}   # D6 zdjete: G pkt (g) w. 348/352 i ECHO-224; brak wpisow D6 w BLOKADY (UJ9-10 tylko DU-2)
D6_ZDJETE = {'UJ9-04 START', 'UJ9-05 START', 'UJ9-06 START', 'UJ9-07 START'}
PL = re.compile('[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]')
ZAKAZANE_W_PROMPCIE = [r'\d+(?:[.,]\d+)?\s*(?:px|pixels?|cm|m)\b', r'\b\d{3,4}\s*[x×]\s*\d{3,4}\b', r'\bpixels?\b',
                       r'\b[xy]\s*≈?\s*\d{2,4}\b', r'\bSTYL\b', r'package-01', r'M10_mirrored', r'UJ\d-\d\d', r'scene-6 frames',
                       r'Marta images', r'EDIT SCOPE', r'REF_sala', r'M02_PSE', r'E01_SC0', r'\bM09\b', r'line for line',
                       r'\bballet flats\b', r'black flats\b', r'\bKeep:', r'light-grey handset']
OSOBY_REF = {'Vera reference': 'VERA', 'Marek reference': 'MAREK', 'Marta reference': 'MARTA', 'duty-officer images': 'DYZURNA'}


def linia(plik, nr):
    with open(os.path.join(REPO, plik), encoding='utf-8') as f:
        L = f.read().split('\n')
    return L[nr - 1] if 0 < nr <= len(L) else ''


def sha256(p):
    h = hashlib.sha256()
    with open(os.path.join(REPO, p), 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def wiersze_g():
    """Tabela G: etykieta -> (nr linii, {naglowek: komorka}) - komorki doslownie."""
    nagl = [c.strip() for c in linia(ST, G_LINIE[0] - 2).strip().strip('|').split('|')]
    out = {}
    for n in range(G_LINIE[0], G_LINIE[1] + 1):
        s = linia(ST, n)
        if not s.startswith('| UJ'):
            raise ValueError(f'{ST}:{n}: oczekiwany wiersz tabeli G')
        c = [x.strip() for x in s.strip().strip('|').split('|')]
        out[c[0]] = (n, dict(zip(nagl, c)))
    return out


def tryb_z_g(komorki):
    s, k = komorki['Seedream (tak/nie, powód)'], komorki['Klasyfikacja']
    if s.startswith('**NIE**'):
        return 'nie'
    if s.startswith('**DO USTALENIA'):
        return 'du'
    return 'od_nowa' if k.startswith('od nowa') else 'drobna'


def bilans():
    out = {}
    for k, (n, kot) in BILANS.items():
        s = linia(ST, n)
        if kot not in s:
            raise ValueError(f'{ST}:{n}: brak kotwicy bilansu "{kot}"')
        s = s.split(':', 1)[1] if k in ('od nowa', 'drobna') else s.split('**', 2)[-1]
        out[k] = {re.sub(r'\s+', ' ', x.strip()) for x in re.findall(r'UJ\d-\d\d(?:-\d\d)?(?: KONIEC)?', s)}
    return out


def _sciezka_wadliwa(komorki):
    m = re.findall(r'`([^`…]+\.png)`', komorki['Ścieżka wadliwego pliku'])
    return [W + x for x in m]


def opis_zrodla(plik, nr, kot):
    s = linia(plik, nr)
    if kot not in s:
        raise ValueError(f'{plik}:{nr}: brak kotwicy "{kot}"')
    return s.strip()


def zastosuj(tekst, podst, globalne=True):
    log = []
    if globalne:
        for old, new, why in SKROTY:
            n = tekst.count(old)
            if n > 1:
                raise ValueError(f'skrot "{old[:50]}..." wystepuje {n} razy (dozwolone 0 albo 1)')
            if n:
                tekst = tekst.replace(old, new)
                log.append({'bylo': old, 'jest': new, 'powod': why, 'skrot': True})
    for old, new, why in podst:
        n = tekst.count(old)
        if n != 1:
            raise ValueError(f'podstawienie "{old[:50]}..." wystepuje {n} razy (wymagane 1)')
        tekst = tekst.replace(old, new)
        log.append({'bylo': old, 'jest': new, 'powod': why})
    if globalne:
        for old, new, why in GLOBALNE:
            n = tekst.count(old)
            if n:
                tekst = tekst.replace(old, new)
                log.append({'bylo': old, 'jest': new, 'powod': why, 'wystapien': n})
        t2 = re.sub(r'\babout (\d+(?:\.\d+)?)\s*(m|cm)\b', lambda m: 'about ' + _slownie(m), tekst)
        if t2 != tekst:
            log.append({'bylo': 'odleglosci liczbami (m, cm)', 'jest': 'odleglosci slownie', 'powod': 'zlecenie: odleglosci slownie'})
        tekst = t2
    return tekst, log


def punkty(lista):
    out = []
    for nr, frag, en in lista:
        plik, nr = nr if isinstance(nr, tuple) else (ST, nr)
        s = linia(plik, nr)
        brak = [f for f in frag if f not in s]
        if brak:
            raise ValueError(f'{plik}:{nr}: fragment zrodla nie stoi w linii: "{brak[0][:60]}"')
        out.append({'zrodlo': f'{plik}:{nr}', 'fragment_zrodla': frag, 'tekst_en': en})
    return out


TRYB_ZDANIE = 'MODE: new picture from this text; attached images are references, not drafts.'


def naglowek_ref(refy):
    return 'IMAGES: ' + ' '.join(f'{i}) {REF[k][1]}.' for i, k in enumerate(refy, 1))


def slowa(tekst):
    return len(tekst.split())


def koszt(n_wej, model=None):
    m = MODELE[model or MODEL]
    return round(m['usd_obraz'] + m['usd_wejscie'] * n_wej, 6)


def buduj():
    g = wiersze_g()
    refs = {}
    for k, (p, rola, odb) in REF.items():
        jest = os.path.exists(os.path.join(REPO, p))
        refs[k] = {'plik': p, 'sha256': sha256(p) if jest else None, 'istnieje': jest, 'rola': rola,
                   'odbior': [f'{a}:{n}' for a, n, kot in odb if kot in linia(a, n)], 'odbior_wymagany': len(odb)}
        if k in OCZEKUJACE:
            a, n, kot = OCZEKUJACE[k]
            refs[k]['oczekuje'] = {'zrodlo': f'{a}:{n}', 'kotwica_ok': kot in linia(a, n),
                                   'stan': 'plik istnieje' if jest else 'BRAK PLIKU: generacja klatki odmawia (kod 2)'}
    zl = []
    for lab, (nr, kom) in g.items():
        tryb = tryb_z_g(kom)
        z = {'klatka': lab, 'id': lab.replace(' ', '_'), 'wiersz_g': f'{ST}:{nr}', 'komorki_g': kom, 'tryb': tryb,
             'obraz_gpt_tej_klatki': [{'plik': p, 'sha256': sha256(p)} for p in _sciezka_wadliwa(kom)
                                      if os.path.exists(os.path.join(REPO, p))],
             'blokada': None, 'konflikty': [], 'prompt': None, 'obrazy_zadania': [], 'koszt_usd': None,
             'pilot': lab.replace(' ', '_') in PILOT}
        if lab == 'UJ9-01 START':
            z['s3_telefon'] = (f'S3 ({DEC}:1720; {INW}:71): czarny telefon, sluchawka wzdluz LEWEGO boku, spiralny przewod; '
                               'obowiazuje w prompcie tej klatki po zdjeciu DU-3')
        if lab in BLOKADY:
            pw, a, n, kot = BLOKADY[lab]
            z['blokada'] = {'powod': pw, 'zrodlo': f'{a}:{n}', 'zdjeta': BLOKADY_ZDJETE.get(lab)}
        if lab in D6_ZDJETE:
            z['d6'] = 'zdjete: G pkt (g) i ECHO-224 (blokada HELD D6 nieaktualna)'
        if tryb == 'od_nowa' and lab in OD_NOWA:
            s = OD_NOWA[lab]
            pos, log = zastosuj(opis_zrodla(*s['opis']), s['podst'])
            neg, _ = zastosuj(opis_zrodla(*s['neg']), [])
            fx, ng = punkty(s['fix']), punkty(s['negG'])
            z['konflikty'] = [{'zrodlo': f'{ST}:{n}', 'fragment_zrodla': f, 'opis': o} for n, f, o in s['konflikt']
                              if f in linia(ST, n)] + [{'blad': f'{ST}:{n}: brak fragmentu'} for n, f, o in s['konflikt']
                                                       if f not in linia(ST, n)]
            prompt = (TRYB_ZDANIE + '\nREQUIRED (overrides the description): ' +
                      ' '.join(x['tekst_en'] for x in fx) + '\n' + naglowek_ref(s['refy']) + '\nDESCRIPTION: ' + pos +
                      '\nAvoid: ' + ', '.join(dict.fromkeys(t.strip() for t in (neg + ', ' + ', '.join(x['tekst_en'] for x in ng)).split(',')
                                                            if t.strip())))
            z.update({'zrodlo_opisu': f'{s["opis"][0]}:{s["opis"][1]}', 'zrodlo_negatywu': f'{s["neg"][0]}:{s["neg"][1]}',
                      'podstawienia': log, 'poprawki_g': fx, 'negatyw_g': ng,
                      'referencje': [{'id': k, 'plik': REF[k][0], 'sha256': refs[k]['sha256'], 'rola': REF[k][1],
                                      'odbior': refs[k]['odbior'], 'istnieje': refs[k]['istnieje']} for k in s['refy']],
                      'prompt': prompt, 'slowa': slowa(prompt), 'limit_slow': LIMIT_SLOW,
                      'za_dlugi': slowa(prompt) > LIMIT_SLOW, 'rozstrzygniete': s.get('rozstrzygniete', []), 'size': SIZE,
                      'obrazy_zadania': [{'plik': REF[k][0], 'sha256': refs[k]['sha256']} for k in s['refy']]})
            z['koszt_usd'] = {m: koszt(len(s['refy']), m) for m in MODELE}
        elif tryb == 'od_nowa':
            z['uwaga'] = 'prompt nie jest budowany, bo klatka jest zablokowana w kodzie'
        elif tryb == 'drobna':
            z['uwaga'] = ('tryb drobnych poprawek (obraz GPT + FIX z G); prompt powstaje dopiero po zdjeciu DU-3 i dopisaniu '
                          'przekladu EN wiersza G')
        zl.append(z)
    return {'temat': 'KLATKI-sc7-sc8-SEEDREAM-G', 'runda': 2, 'zrodlo_fix': 'G', 'model_generacji': MODEL,
            'pilot': list(PILOT), 'limit_slow': LIMIT_SLOW,
            'limit_slow_zrodlo': 'EVAL_G_r1 U1: brak limitu Seedream w repo (ryzyko obciecia); limit wlasny, kod 2',
            'kolejnosc_promptu': ['MODE', 'REQUIRED DETAILS (G)', 'IMAGES (role)', 'DESCRIPTION', 'Avoid'],
            'skroty': [{'bylo': a, 'jest': b, 'powod': c} for a, b, c in SKROTY],
            'modele': MODELE, 'size': SIZE, 'autoryzacja': 'Authorization: ' + AUTH, 'referencje': refs,
            'niedolaczone': NIEDOLACZONE, 'globalne_podstawienia': [{'bylo': a, 'jest': b, 'powod': c} for a, b, c in GLOBALNE],
            'odleglosci_slownie': SLOWNIE, 'echo_259': {'bramka': 'generacja czeka na komplet referencji',
                                                         'zrodlo': f'{ECHO_259_ZRODLO[0]}:{ECHO_259_ZRODLO[1]}',
                                                         'zdjeta': ECHO_259_KOMPLET_REFERENCJI},
            'zlecenia': zl}


def zakazane_obrazy(z):
    """Pliki GPT tej klatki: sciezki z wiersza G, obraz_wadliwy starego JSON i kazdy plik w W z kodem klatki w nazwie."""
    kod = z['klatka'].split()[0]
    sciezki = {x['plik'] for x in z['obraz_gpt_tej_klatki']}
    shas = {x['sha256'] for x in z['obraz_gpt_tej_klatki']}
    try:
        with open(os.path.join(REPO, JSON_STARY), encoding='utf-8') as f:
            for s in json.load(f)['zlecenia']:
                if s['id'] == z['id'] or s['klatka'].replace('/', '-') == z['klatka']:
                    sciezki.add(s['obraz_wadliwy']['plik'])
                    shas.add(s['obraz_wadliwy']['sha256'])
    except FileNotFoundError:
        pass
    for kat, _, pliki in os.walk(os.path.join(REPO, W)):
        for p in pliki:
            if re.search(re.escape(kod) + r'(?![\d])', p, re.I) and not p.endswith('.md'):
                rel = os.path.relpath(os.path.join(kat, p), REPO)
                sciezki.add(rel)
                shas.add(sha256(rel))
    return sciezki, shas


def kontrola(d):
    bledy = []
    g = {z['klatka']: z for z in d['zlecenia']}
    if len(g) != 32:
        bledy.append(f'wierszy G {len(g)} != 32')
    bil = bilans()
    for k, zb in (('od nowa', 'od_nowa'), ('drobna', 'drobna'), ('du', 'du'), ('nie', 'nie')):
        mam = {x.replace(' START', '') for x, z in g.items() if z['tryb'] == zb}
        if mam != bil[k]:
            bledy.append(f'bilans G "{k}": wiersze {sorted(mam)} != bilans {sorted(bil[k])}')
    for lab, (pw, a, n, kot) in BLOKADY.items():
        if kot not in linia(a, n):
            bledy.append(f'{lab}: brak zrodla blokady {a}:{n}')
        if lab not in g:
            bledy.append(f'{lab}: blokada dla klatki spoza G')
    for lab in DU3:
        if g[lab]['tryb'] != 'drobna':
            bledy.append(f'{lab}: DU-3 dla klatki spoza "drobna"')
    if [x for x, z in g.items() if z['tryb'] == 'drobna' and x not in BLOKADY]:
        bledy.append('klatka drobna bez blokady DU-3')
    if [x for x, z in g.items() if z['tryb'] in ('nie', 'du') and x not in BLOKADY]:
        bledy.append('klatka NIE/DU bez blokady')
    a, n, kot = ECHO_259_ZRODLO
    if kot not in linia(a, n):
        bledy.append(f'ECHO-259: brak kotwicy {a}:{n}')
    for k, r in d['referencje'].items():
        if len(r['odbior']) != r['odbior_wymagany']:
            bledy.append(f'referencja {k}: kotwica odbioru nie stoi w linii')
    for lab, z in g.items():
        if z['tryb'] == 'od_nowa' and lab not in BLOKADY and lab not in OD_NOWA:
            bledy.append(f'{lab}: od nowa bez specyfikacji')
        if not z['prompt']:
            continue
        p = z['prompt']
        if not p.startswith(TRYB_ZDANIE + '\nREQUIRED (overrides'):
            bledy.append(f'{lab}: poprawki G nie stoja zaraz po zdaniu o trybie (U1)')
        for wz in ZAKAZANE_W_PROMPCIE:
            m = re.search(wz, p)
            if m:
                bledy.append(f'{lab}: zakazany wzorzec w prompcie "{m.group(0)}"')
        if PL.search(p):
            bledy.append(f'{lab}: polskie znaki w prompcie')
        for fr, rid in OSOBY_REF.items():
            if f'attached {fr}' in p and rid not in [r['id'] for r in z['referencje']]:
                bledy.append(f'{lab}: prompt odwoluje sie do "{fr}" bez tej referencji')
        if re.search(r'\byoung child\b', p) and re.search(r'\b\d+\s*(?:-?\s*years?|-year)', p):
            bledy.append(f'{lab}: wiek dziecka liczba (ECHO-223)')
        if 'dark-graphite straight trousers' in p and 'black flat shoes' not in p:
            bledy.append(f'{lab}: buty Very bez "black flat shoes" ({ST}:363)')
        if len(z['obrazy_zadania']) > MODELE[MODEL]['limit_referencji']:
            bledy.append(f'{lab}: za duzo obrazow wejsciowych')
        if any('blad' in k for k in z['konflikty']):
            bledy.append(f'{lab}: fragment konfliktu nie stoi w linii G')
        sciezki, shas = zakazane_obrazy(z)
        for o in z['obrazy_zadania']:
            if o['plik'] in sciezki or o['sha256'] in shas:
                bledy.append(f'{lab}: zadanie od_nowa zawiera obraz GPT tej klatki ({o["plik"]})')
        w, h = map(int, z['size'].split('x'))
        if w * 9 != h * 16:
            bledy.append(f'{lab}: size nie 16:9')
        if lab == 'UJ8-02 START' and re.search(r'\blowered\b', p):
            bledy.append(f'{lab}: "lowered" sprzeczne z {ST}:305 "ręka z kredą sięga tablicy" (U6)')
        if z['slowa'] != slowa(p) or z['za_dlugi'] != (z['slowa'] > LIMIT_SLOW):
            bledy.append(f'{lab}: niespojna liczba slow')
    uzyte = {x['bylo'] for z in g.values() for x in z.get('podstawienia', []) if x.get('skrot')}
    for old, _, _ in SKROTY:
        if old not in uzyte:
            bledy.append(f'skrot nieuzyty: "{old[:50]}..."')
    for k, (a, n, kot) in OCZEKUJACE.items():
        if kot not in linia(a, n):
            bledy.append(f'referencja oczekujaca {k}: brak kotwicy {a}:{n}')
    for pid in PILOT:
        z = g.get(pid.replace('_', ' '))
        if not z or not z['prompt'] or z['blokada'] or z['konflikty'] or z['za_dlugi'] or \
                not all(r['istnieje'] and r['odbior'] for r in z['referencje']):
            bledy.append(f'klatka pilota {pid} nie jest gotowa (blokada, konflikt, dlugosc albo referencja)')
    return bledy


def rejestr():
    with open(os.path.join(REPO, REJESTR), encoding='utf-8') as f:
        r = json.load(f)
    return r, round(sum(float(w['usd']) for w in r.get('wpisy', [])), 6)


def argument(argv, nazwa):
    if nazwa in argv and argv.index(nazwa) + 1 < len(argv):
        return argv[argv.index(nazwa) + 1]
    return None


def dry_run(argv):
    proby = []
    sys.addaudithook(lambda ev, a: proby.append(ev) if ev in ('socket.connect', 'socket.getaddrinfo', 'urllib.Request') else None)
    d = buduj()
    bledy = kontrola(d)
    if '--zapisz' in argv:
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
    tylko = [x for x in (argument(argv, '--tylko') or '').split(',') if x]
    wyb = [z for z in d['zlecenia'] if not tylko or z['id'] in tylko]
    if tylko and len(wyb) != len(set(tylko)):
        bledy.append(f'nieznane ID w --tylko: {sorted(set(tylko) - {z["id"] for z in wyb})}')
    print(f'DRY-RUN (bez --generuj): nic nie wyslano. Zrodlo FIX: G ({ST}:{G_LINIE[0]}-{G_LINIE[1]})')
    for z in wyb:
        brak = [r['id'] for r in z.get('referencje', []) if not r['istnieje']]
        stan = ('ZABLOKOWANA: ' + z['blokada']['powod']) if z['blokada'] else \
               ('KONFLIKT ZRODEL (generacja kod 2)' if z['konflikty'] else
                ('OCZEKUJE NA PLIK REFERENCJI ' + ','.join(brak) + ' (kod 2)' if brak else
                 (f'ZA DLUGI PROMPT (> {LIMIT_SLOW} slow, kod 2)' if z.get('za_dlugi') else ('gotowa' if z['prompt'] else '-'))))
        k = f"{z['koszt_usd'][MODEL]:.3f} USD" if z['koszt_usd'] else '-'
        sl = z.get('slowa', '-')
        print(f"  {z['id']:<16} {z['tryb']:<8} wej={len(z['obrazy_zadania']):>2} slow={sl!s:>4} koszt={k:<10} "
              f"{'PILOT ' if z['pilot'] else ''}{stan}")
    n_got = [z for z in wyb if z['prompt'] and not z['blokada'] and not z['konflikty'] and not z['za_dlugi']
             and all(r['istnieje'] for r in z['referencje'])]
    suma = sum(z['koszt_usd'][MODEL] for z in wyb if z['koszt_usd'])
    _, wydane = rejestr()
    print(f'Klatek: {len(wyb)}; z promptem: {len([z for z in wyb if z["prompt"]])}; gotowych bez blokad, konfliktow, '
          f'brakow i nadmiaru slow: {len(n_got)}; lista pilota w kodzie: {", ".join(PILOT)}; limit slow: {LIMIT_SLOW}')
    print(f'Model {MODEL} ({MODELE[MODEL]["model"]}); koszt wybranych zlecen z promptem: {suma:.3f} USD '
          f'(cena: {MODELE[MODEL]["cena_zrodlo"]})')
    if '--pilot' in argv:
        poza = [z['id'] for z in wyb if z['id'] not in PILOT]
        print(f'PILOT: {len(wyb)} klatek, koszt {suma:.3f} USD, limit pilota {LIMIT_PILOTA_USD:.2f} USD -> '
              f'{"OK" if suma <= LIMIT_PILOTA_USD + 1e-9 and len(wyb) <= 3 and not poza else "PRZEKROCZONY"}'
              + (f'; spoza listy PILOT: {", ".join(poza)}' if poza else ''))
        for z in wyb:
            for o in z['obrazy_zadania']:
                print(f'    {z["id"]}: {o["plik"]} sha={o["sha256"][:12]}')
    print(f'Rejestr wydatkow: {wydane:.3f} USD z limitu {LIMIT_LACZNY_USD:.2f} USD')
    print(f'ECHO-259 (komplet referencji): {"zdjeta " + str(ECHO_259_KOMPLET_REFERENCJI) if ECHO_259_KOMPLET_REFERENCJI else "generacja wstrzymana"}')
    print(f'Bledy kompletnosci: {len(bledy)}')
    for b in bledy:
        print('  BLAD', b)
    print(f'Zadania sieciowe: {len(proby)}')
    return 0 if not bledy and not proby else 1


def generuj(argv):
    if (argument(argv, '--fix-z') or '').upper() != 'G':
        print('ODMOWA: --generuj wymaga --fix-z G (zrodlo FIX: sekcja G). Nic nie wyslano.')
        return 2
    if not MODELE[MODEL]['generuj']:
        print(f'ODMOWA: model {MODEL} nie generuje w tym temacie (ECHO-258 pkt 3: wylacznie 5.5). Nic nie wyslano.')
        return 2
    if '--pilot' not in argv:
        print('ODMOWA: w tym temacie dozwolony jest tylko pilot (--pilot, ECHO-258). Nic nie wyslano.')
        return 2
    try:
        lim = float(argument(argv, '--limit-usd') or 0)
    except ValueError:
        lim = 0
    tylko = [x for x in (argument(argv, '--tylko') or '').split(',') if x]
    if lim <= 0 or not tylko:
        print('ODMOWA: --generuj wymaga jawnego --limit-usd N (>0) i --tylko ID[,ID,ID]. Nic nie wyslano.')
        return 2
    if len(set(tylko)) > 3:
        print(f'ODMOWA: --pilot dopuszcza najwyzej 3 klatki (podano {len(set(tylko))}). Nic nie wyslano.')
        return 2
    d = buduj()
    wyb = [z for z in d['zlecenia'] if z['id'] in tylko]
    if len(wyb) != len(set(tylko)):
        print('ODMOWA: nieznane ID w --tylko (format np. UJ8-02_START). Nic nie wyslano.')
        return 2
    zabl = [f"{z['id']} ({z['blokada']['powod']})" for z in wyb if z['blokada'] and not z['blokada']['zdjeta']]
    if zabl:
        print(f'ODMOWA: blokada w kodzie: {"; ".join(zabl)}. Nic nie wyslano.')
        return 2
    konf = [z['id'] for z in wyb if z['konflikty']]
    if konf:
        print(f'ODMOWA: nierozstrzygnieta sprzecznosc zrodel dla {", ".join(konf)} (pole konflikty). Nic nie wyslano.')
        return 2
    bez = [z['id'] for z in wyb if z['tryb'] != 'od_nowa' or not z['prompt']]
    if bez:
        print(f'ODMOWA: brak gotowego zlecenia od_nowa dla {", ".join(bez)}. Nic nie wyslano.')
        return 2
    brak = [f"{z['id']}:{r['id']}" for z in wyb for r in z['referencje'] if not r['istnieje']]
    if brak:
        print(f'ODMOWA: referencja przyjeta, ale pliku jeszcze nie ma (oczekuje): {", ".join(brak)}. Nic nie wyslano.')
        return 2
    dlugie = [f"{z['id']} ({z['slowa']} slow)" for z in wyb if z['za_dlugi']]
    if dlugie:
        print(f'ODMOWA: prompt dluzszy niz limit {LIMIT_SLOW} slow: {", ".join(dlugie)}. Nic nie wyslano.')
        return 2
    nieprz = [f"{z['id']}:{r['id']}" for z in wyb for r in z['referencje'] if not r['odbior']]
    if nieprz:
        print(f'ODMOWA: pilot wymaga przyjetych referencji; bez odbioru: {", ".join(nieprz)}. Nic nie wyslano.')
        return 2
    poza = [x for x in tylko if x not in PILOT]
    if poza:
        print(f'ODMOWA: pilot tylko z listy w kodzie ({", ".join(PILOT)}); spoza listy: {", ".join(poza)}. Nic nie wyslano.')
        return 2
    bledy = kontrola(d)
    if bledy:
        print(f'ODMOWA: zlecenia niekompletne ({len(bledy)} bledow; uruchom dry-run). Nic nie wyslano.')
        return 2
    if not ECHO_259_KOMPLET_REFERENCJI:
        a, n, _ = ECHO_259_ZRODLO
        print(f'ODMOWA: ECHO-259 ({a}:{n}): generacja czeka na zatwierdzenie kompletu referencji. Nic nie wyslano.')
        return 2
    suma = round(sum(z['koszt_usd'][MODEL] for z in wyb), 6)
    rj, wydane = rejestr()
    if suma > LIMIT_PILOTA_USD + 1e-9:
        print(f'ODMOWA: pilot {suma:.3f} USD > limit pilota {LIMIT_PILOTA_USD} USD (ECHO-258). Nic nie wyslano.')
        return 2
    if wydane + suma > LIMIT_LACZNY_USD + 1e-9:
        print(f'ODMOWA: rejestr {wydane:.3f} + biezace {suma:.3f} USD > limit laczny {LIMIT_LACZNY_USD} USD (ECHO-254). Nic nie wyslano.')
        return 2
    if suma > lim + 1e-9:
        print(f'ODMOWA: szacunek {suma:.3f} USD > --limit-usd {lim}. Nic nie wyslano.')
        return 3
    if MODEL != '5.5':
        print(f'UWAGA: endpoint dla {MODEL} to ZALOZENIE: {MODELE[MODEL].get("endpoint_zrodlo")}.')
    wyj = os.path.join(REPO, WYNIKI_PILOTA)
    nazwa = lambda z: f'{z["id"]}_{MODEL}_v1.png'
    jest = [nazwa(z) for z in wyb if os.path.exists(os.path.join(wyj, nazwa(z)))]
    if jest:
        print(f'ODMOWA: pliki juz istnieja (nigdy nie nadpisuje): {", ".join(jest)}. Nic nie wyslano.')
        return 2
    # EVAL_G_r1 U4: kazda wczesniejsza proba tej klatki i modelu w tym temacie blokuje ponowienie; wpis "blad"
    # mozna ponowic tylko z jawnym --ponow; wpisu udanego nie ponawia nic.
    for z in wyb:
        wcz = [w for w in rj.get('wpisy', []) if w.get('id') == z['id'] and w.get('model') == MODELE[MODEL]['model']
               and w.get('temat') == TEMAT_REJESTRU]
        if any(w.get('status', 'ok') != 'blad' for w in wcz):
            print(f'ODMOWA: {z["id"]} ma juz udany wpis w rejestrze ({TEMAT_REJESTRU}). Nic nie wyslano.')
            return 2
        if wcz and '--ponow' not in argv:
            print(f'ODMOWA: {z["id"]} ma w rejestrze nieudana probe ({len(wcz)}x "blad"); ponowienie tylko z jawnym --ponow. '
                  'Nic nie wyslano.')
            return 2
    import base64, time, urllib.request  # dopiero tu: siec tylko w sciezce platnej
    os.makedirs(wyj, exist_ok=True)
    for z in wyb:
        img = []
        for o in z['obrazy_zadania']:
            mime = 'png' if o['plik'].endswith('.png') else 'jpeg'
            with open(os.path.join(REPO, o['plik']), 'rb') as f:
                img.append(f'data:image/{mime};base64,' + base64.b64encode(f.read()).decode())
        body = {'model': MODELE[MODEL]['model'], 'prompt': z['prompt'], 'size': z['size'], 'response_format': 'b64_json',
                'watermark': False, 'output_format': 'png', 'image': img}
        req = urllib.request.Request(MODELE[MODEL]['endpoint'], data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': AUTH})
        try:   # jedna proba; blad przerywa partie, bez ponawiania (raport INFRA)
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            dane = base64.b64decode(r['data'][0]['b64_json'])
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:400] if hasattr(e, 'read') else ''
            print(f'PRZERWANO PARTIE na {z["id"]}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            rj.setdefault('wpisy', []).append({'id': z['id'], 'model': MODELE[MODEL]['model'], 'pilot': True,
                                               'temat': TEMAT_REJESTRU, 'tryb': 'od_nowa', 'status': 'blad',
                                               'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                                               'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                                               'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
            with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
                json.dump(rj, f, ensure_ascii=False, indent=1)
                f.write('\n')
            return 5
        out = os.path.join(wyj, nazwa(z))
        with open(out, 'xb') as f:   # 'x': nigdy nie nadpisuje
            f.write(dane)
        rel = os.path.relpath(out, REPO)
        rj.setdefault('wpisy', []).append({'id': z['id'], 'model': MODELE[MODEL]['model'], 'pilot': True, 'temat': TEMAT_REJESTRU,
                                           'tryb': 'od_nowa', 'status': 'ok', 'sha256': sha256(rel), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'),
                                           'usd': z['koszt_usd'][MODEL], 'plik': rel})
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print(rel, sha256(rel))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--model' in a:
        m = argument(a, '--model')
        if m not in MODELE:
            print(f'ODMOWA: --model musi byc jednym z {sorted(MODELE)}.')
            sys.exit(2)
        MODEL = m
    if '--fix-z' in a and (argument(a, '--fix-z') or '').upper() != 'G':
        print('ODMOWA: ten skrypt czyta FIX wylacznie z sekcji G (--fix-z G). Nic nie wyslano.')
        sys.exit(2)
    try:
        sys.exit(generuj(a) if '--generuj' in a else dry_run(a))
    except ValueError as e:
        print(f'ODMOWA: {e}. Nic nie wyslano.')
        sys.exit(2)
