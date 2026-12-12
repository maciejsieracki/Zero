#!/usr/bin/env python3
"""Zlecenia Seedream 5.5 wg sekcji G STATUS (temat KLATKI-sc7-sc8-SEEDREAM-G, ECHO-258), runda 3 (limit 650, K1/K2 doslownie, M10_mirrored pochodna).
SEEDREAM-G-REF-PODPIECIE r1: przyjete referencje ECHO-263 (plik przyjec PRZYJETE_REF_sc7_sc8.json) podpiete do UJ8-16;
bramka referencji (sciezka + sha256 z pliku przyjec, pozycje planu z inwentarza par. 4) blokuje --generuj kodem 2.
P0 (ECHO-279/280, plan PLAN-sc7-sc8-PRZEJECIE): PILOT zdjety (PILOT = ()), zdjete blokady UJ8-16, DU-3, UJ9-02/04/05 (ECHO-264...270);
45 klatek do naszej generacji (28 odrzuconych, 14 bez obrazu, 3 zalezne) maja prompty w PROMPTY_P0_sc7_sc8.json (generator:
prompty_P0_sc7_sc8.py; lokalne wycinki referencji: wycinki_P0.py -> ref_pochodne/WYC_*); wynik budowy: ZLECENIA_P0_sc7_sc8.json.
Limit lacznny 7 USD (ECHO-254) wylaczony (ECHO-280); rejestr wydatkow nadal zapisuje koszt kazdej generacji. Licznik rund: maks. 3 na zdjecie
(r1 = pierwsze wygenerowanie), po trzeciej STOP tej klatki (pozostale ida dalej), bez zerowania (LICZNIK_RUND_P0.json + rejestr).

Nowy skrypt obok `zlecenia_seedream_sc7_sc8.py` (stary skrypt, jego JSON i wyniki `wyniki/pilot/` bez zmian).

Uzycie (z katalogu glownego repo):
  python3 -I media/grafika_seedream/E01_sc7_sc8/zlecenia_seedream_G.py                 DRY-RUN wszystkich 32 wierszy G (0 zadan)
  python3 -I ... --zapisz                                                              DRY-RUN + zapis ZLECENIA_G_sc7_sc8.json
  python3 -I ... --paczka C --zapisz                                                   DRY-RUN jednej paczki (A-E) z P0: slowa, koszt, stan
  python3 -I ... --generuj --fix-z G --paczka C [--limit-usd N] [--przyjeta ID=plik]   PLATNE (nie uruchamiac bez zlecenia operatora
                                                                                       platnego): wyniki/przejecie/<klatka>_5.5_r<N>.png;
                                                                                       zalezne klatki wymagaja --przyjeta ID=plik
                                                                                       (obraz przyjety przez Evaluatora), UJ8-12:
                                                                                       --po-edycji-lokalnej UJ8-12_START, UJ9-10:
                                                                                       --potwierdz-du2 UJ9-10_START
  ... --ponow                                                                          jawna zgoda na ponowienie klatki, ktorej
                                                                                       poprzednia proba ma w rejestrze status "blad"

Zasady (zlecenie autobot/zlecenia/KLATKI-sc7-sc8-SEEDREAM-G.md, ECHO-258):
- FIX i klasyfikacja wylacznie z sekcji G (STATUS w. 306-337) i akapitu "Wartosci ostateczne po r4/r5" (w. 364-368).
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
LIMIT_LACZNY_USD = None   # ECHO-280 (DECYZJE w. 1880): limit 7 USD z ECHO-254 NIE obowiazuje; koszt zapisujemy w rejestrze i raportujemy po fakcie
PILOT = ()   # P0/ECHO-279: pilot (DT-PILOT-sc7) zdjety; generacja idzie paczkami A-E z PLAN-sc7-sc8-PRZEJECIE
P0_PROMPTY = TU + 'PROMPTY_P0_sc7_sc8.json'
JSON_P0 = TU + 'ZLECENIA_P0_sc7_sc8.json'
LICZNIK = TU + 'LICZNIK_RUND_P0.json'
WYNIKI_P0 = TU + 'wyniki/przejecie'
TEMAT_P0 = 'SEEDREAM-PRZEJECIE'
MAX_RUND = 3   # ECHO-280: maks. 3 rundy na zdjecie, po przekroczeniu STOP tej klatki, bez zerowania licznika
MAX_RUND_WYJATKI = {'UJ8-28_START': 6,   # ECHO-285 (decyzja wlasciciela 2026-12-11): +3 rundy tylko dla tej klatki
                      'UJ8-08_START': 6}   # ECHO-297 (polecenie wlasciciela 2026-12-11): jawne wznowienie, +3 rundy tylko dla tej klatki, licznik 3/3 bez resetu

# ECHO-286 (decyzja wlasciciela 2026-12-11, odp. A na UJ8-09 START-Q1): wyjatek od ECHO-263 (4 frazy opisu slownego lab) WYLACZNIE dla UJ8-09_START:
# kadr od piersi bez krzesel i mebli, wiec frazy o krzeslach i blacie z ECHO-263 przeczyly obrazowi. Kazda inna klatka paczki A/B nadal wymaga 4 fraz.
WYJATKI_FRAZY_ECHO263 = frozenset({'UJ8-09_START'})


def max_rund(i):
    return MAX_RUND_WYJATKI.get(i, MAX_RUND)
KOLEJKA_PACZEK = ('C', 'A', 'B', 'D', 'E')   # plan: kuchnia pierwsza (najmocniejsze przyjete kotwice)
OSOBY_P0 = {'V': ('Vera', ('VERA',)), 'M': ('Marek', ('MAREK',)), 'A': ('Aga', ('AGA_A',)), 'T': ('Marta', ('MARTA', 'UJ915')),
            'O': ('Tomek', ('TOMEK',)), 'D': ('the duty officer', ('DYZ',))}
# EVAL_G_r1 U1: w repo brak udokumentowanego limitu dlugosci promptu Seedream (RYZYKO: obciecie po stronie API).
# Twardy limit w kodzie: prompt dluzszy niz LIMIT_SLOW slow -> --generuj odmawia z kodem 2. Limit 650: decyzja A
# orkiestratora (DECYZJE w. 1751; wierny UJ8-02 ma 645 slow, wczesniej 550 wg w. 1747). Skroty w promptach pilota tylko
# sformulowan; zdanie zrodla znika tylko, gdy KAZDY jego warunek stoi doslownie w G albo w innym miejscu promptu.
LIMIT_SLOW = 650
CEL_SLOW = 400   # cel z EVAL_G_r1 U1; klatki powyzej celu, a ponizej limitu, sa wypisane w dry-run
TEMAT_REJESTRU = 'SEEDREAM-G'
AUTH = 'Bearer proxy-injected'
W = 'media/grafika_wyniki/E01_sc7_sc8/'
ST = 'media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md'
DEC = 'autobot/DECYZJE.md'
BR = 'docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md'
PP = 'media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md'
CENA_ZR = 'docs/research/ZERO-RESEARCH-010-klatki-alternatywy/EVAL_r1.md'
G_LINIE = (306, 337)      # wiersze tabeli G
R5_LINIE = (364, 368)     # "Wartosci ostateczne po r4/r5"
BILANS = {'od nowa': (347, 'Od nowa (19)'), 'drobna': (348, 'Drobna (8'), 'du': (349, 'DO USTALENIA: 1'),
          'nie': (350, 'Seedream NIE: 4')}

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
ECHO_259_KOMPLET_REFERENCJI = 'autobot/DECYZJE.md:1797 (ECHO-263: Q103 = A, komplet referencji przyjety; P0 ECHO-279, plan: brakujacych referencji nie ma)'
ECHO_259_ZRODLO = (DEC, 1703, 'także przed pilotem z ECHO-258')
# SEEDREAM-G-REF-PODPIECIE: niezaleznie od stalej (ktora zdejmuje orkiestrator osobnym commitem) bramka referencji czyta
# plik przyjec (sciezka + sha256, ECHO-263) i inwentarz (par. 4: ktore pozycje planu obejmuja klatke). Brak, zmiana SHA,
# przyjeta pozycja ani nie dolaczona, ani nie wylaczona z powodem, albo brak wymaganego opisu slownego -> kod 2.
PRZYJETE = 'media/referencje/PRZYJETE_REF_sc7_sc8.json'
KP2 = 'docs/produkcja/wideo/KARTY_UJEC_P2.md'
INSTR = 'media/grafika_brief/INSTRUKCJA_DLA_CZATU.md'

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
            [(DEC, 1643, 'M09 i UJ7-01_start_v5'), (ST, 300, 'UJ9-15 v2, M09, VERA')]),
    'VERA': (POST + 'VERA_P2_35_glowny.jpg', 'Vera reference (face, hair, clothes)',
             [(BRF, 39, 'referencje Very i Marka'), (DEC, 1644, 'Very i Marka'), (DEC, 1722, 'S7/S8')]),
    'MAREK': (POST + 'DABROWSKI_P2_41_glowny.jpg', 'Marek reference (face, hair, clothes)',
              [(BRF, 39, 'referencje Very i Marka'), (DEC, 1644, 'Very i Marka'), (DEC, 1722, 'S7/S8')]),
    'UJ8-10': (W + 'eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png',
               'accepted frame of the same laboratory: ONLY the proportion of the narrow wall pillar to the windows',
               [(ST, 25, 'GRAF-API-014 r3')]),
    'UJ8-22': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png', 'accepted frame of the same kitchen: ' + ROLA_KLATKA,
               [('media/E01_wspolne/bramka_klatek.py', 51, 'UJ8-22')]),
    'UJ8-25': (W + 'poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png', 'accepted frame of the same kitchen: ' + ROLA_KLATKA,
               [('media/E01_wspolne/bramka_klatek.py', 54, 'UJ8-25')]),
    'UJ8-26': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png', 'accepted frame of the same kitchen: ' + ROLA_KLATKA,
               [('media/E01_wspolne/bramka_klatek.py', 57, 'UJ8-26')]),
    'UJ8-30': (W + 'eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png', 'accepted frame of the same kitchen: ' + ROLA_KLATKA,
               [('media/E01_wspolne/bramka_klatek.py', 60, 'UJ8-30')]),
    'M10_MIRR': (TU + 'ref_pochodne/M10_mirrored.png', 'the kitchen (already mirrored, use as is): look and layout, not its camera',
                 [(BRF, 39, 'M10_mirrored'), (DEC, 1730, 'rekwizyty kuchni bierzemy z `M10_mirrored`'),
                  (DEC, 1746, 'Referencją kuchni jest przyjęty `M10_mirrored`')]),
    'UJ9-15': (W + 'poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png',
               'accepted frame of the same dispatch room with Marta: her look and the look of the room only, not its camera',
               [('media/E01_wspolne/bramka_klatek.py', 63, 'UJ9-15')]),
    'UJ7-01': ('media/scena5/klatki/UJ7-01_start_v5.jpg',
               'accepted earlier frame of the same room, Marta seen from behind: the desks, monitors and the black desk telephone, '
               'not its camera',
               [(DEC, 1643, 'M09 i UJ7-01_start_v5'), (ST, 354, 'UJ7-01_start_v5 JEST na Git'), (DEC, 1717, 'S1 Marta')]),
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
    'K2_V2': (MIEJ + 'M09_UW_LABORATORIUM_TABLICA_K2_v2.jpg',
              'the same laboratory from this camera corner: blackboard at the left edge, windows, lamp table and door; '
              'not the bench position or the chairs',
              [(DEC, 1797, 'ECHO-263: Q103 = A'), (INW, 49, '| P2 | Lab K2 szeroki')]),
    'TABLICA_B': (MIEJ + 'M09_UW_LABORATORIUM_tablica_B_v3.jpg', 'the chalk drawing on the blackboard only, not its camera or chalk sticks',
                  [(DEC, 1797, 'ECHO-263: Q103 = A'), (INW, 51, '| P4 | Tablica stan B')]),
    'DYZURNA': (POST + 'DYZURNA_30_glowny.jpg', 'duty-officer reference: her face, hair and clothes only, not the pose or background', []),
    'DYZURNA_34': (POST + 'DYZURNA_30_3_4_lewo.jpg', 'duty-officer reference, three-quarter view: face, hair, clothes only', []),
}
# Referencje przyjete, ktorych pliku jeszcze nie ma (inwentarz par. 4b: kadry z wideo sc. 2 "tylko plan, wyciagniecie po FC").
# Klatka z taka referencja: --generuj odmawia z kodem 2, dopoki plik nie istnieje.
OCZEKUJACE = {'MARTA_SC2': (INW, 57, '4b. Klatki z przyjętego wideo sc. 2')}
# Referencje pochodne (0 USD): plik powstaje z przyjetego obrazu deterministycznie (--pochodne); kontrola SHA zrodla i wyniku.
POCHODNE = {'M10_MIRR': {'zrodlo': MIEJ + 'M10_KUCHNIA_VERA_MAREK_glowny.jpg', 'operacja': 'PIL.ImageOps.mirror (odbicie w poziomie)',
                         'decyzja': f'{DEC}:1746; {DEC}:1723; {DEC}:1728-1730 (korekta 2224a20); {BRF}:39'}}


def utworz_pochodne():
    from PIL import Image, ImageOps   # tylko na zadanie (--pochodne); bez sieci
    for k, d in POCHODNE.items():
        cel = os.path.join(REPO, REF[k][0])
        os.makedirs(os.path.dirname(cel), exist_ok=True)
        with Image.open(os.path.join(REPO, d['zrodlo'])) as im:
            ImageOps.mirror(im.convert('RGB')).save(cel, format='PNG')
        meta = {'plik': REF[k][0], 'pochodna': True, 'zrodlo': d['zrodlo'], 'sha256_zrodla': sha256(d['zrodlo']),
                'operacja': d['operacja'], 'format': 'PNG (bezstratnie, piksele zrodla po odbiciu)', 'decyzja': d['decyzja'],
                'sha256': sha256(REF[k][0])}
        with open(cel.rsplit('.', 1)[0] + '.meta.json', 'w', encoding='utf-8') as f:
            json.dump(meta, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print(REF[k][0], meta['sha256'])
    return 0


NIEDOLACZONE = {
    'widok_S (M09_..._widok_S.jpg)': 'brak na liscie przyjetych G (zasady pkt 2); brief 4.1: pozostale widoki M09 niespojne - nie uzywac; drzwi opisane slowami',
    'DABROWSKI_P2_41_3_4_lewo.jpg': f'NIEPRZYJETA ({DEC}:1722 S7/S8; {INW}:10); usunieta z UJ8-04 i UJ8-21',
    'MARTA_38_* (arkusz postaci)': f'bez odbioru ({INW}:12); Marta z przyjetych klatek sc. 6 ({DEC}:1717) i z kadru wideo sc. 2 (OCZEKUJACE)',
    'M10_KUCHNIA_VERA_MAREK_glowny.jpg': f'zastapiony pochodna M10_mirrored (odbicie lustrzane, {DEC}:1746); {ST}:322 '
                                         '"M10 glowny (orientacje podac slowami)" i "BEZ M10_mirrored" nieaktualne wg tej decyzji',
    'STYL/*': 'G dopuszcza; pominiete, wzorzec stylu jest w opisie i w referencjach (koszt wejsc)',
    'VERA w UJ8-21': 'Very nie ma w kadrze (brief blok 20: Marek alone); identyczny obraz osoby spoza kadru grozi dodaniem postaci',
}

# --- Podstawienia globalne (kazde z powodem). Liczba wystapien >= 0.
GLOBALNE = [
    (' (target 1920x1080)', '', 'zlecenie: zakaz wymiarow w pikselach'),
    (', 1920x1080 pixels, RGB,', ',', 'zlecenie: zakaz wymiarow w pikselach'),
    ('the attached STYL frames and the attached input images', 'the attached input images', 'STYL nie jest dolaczany'),
    ('black flats', 'black flat shoes', f'{ST}:365 (r5: "black flat shoes"); brief tab. postaci: czarne plaskie buty'),
]
SLOWNIE = {'0.3': 'thirty centimetres', '0.5': 'half a metre', '0.9': 'ninety centimetres', '1.5': 'one and a half metres',
           '2': 'two metres', '2.5': 'two and a half metres', '3': 'three metres', '20cm': 'twenty centimetres'}

# --- Skroty zdan wspolnych (runda 3, EVAL_G_r2 B1/B2): stosowane do surowego zrodla PRZED podstawieniami klatki.
# Skrot zmienia WYLACZNIE sformulowanie: kazdy warunek zdania (liczba, strona, kolor, material, zakaz, cecha postaci)
# zostaje. Zdania K1 i K2 nie sa skracane (pelna geometria z briefu). Wystapien 0 albo 1 na klatke.
_R_SK = 'skrot sformulowania: wszystkie warunki zdania zostaja'
_R_TW = ('skrot postaci jak w r2 (EVAL_G_r2 N3: zgodny ze zleceniem): rysy twarzy i szczegoly stroju niesie przyjeta '
         'referencja tozsamosci dolaczona w tej klatce (kontrola OSOBY_REF)')
_STY = ('STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background '
        'art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, ')
_STY_K = ('STYLE: modern Japanese anime/manga, clean line art, soft cel shading, detailed hand-painted feature-film anime '
          'backgrounds, natural semi-realistic proportions, muted natural colours, ')   # wszystkie cechy zrodla
SKROTY = [
    (_STY + 'no photographic look; the same drawing style as the attached input images.',
     _STY_K + 'no photographic look; drawing style of the attached images.', _R_SK),
    (_STY + 'painted illustration look; the same drawing style as the attached STYL frames and the attached input images.',
     _STY_K + 'painted illustration look; drawing style of the attached images.', _R_SK + '; STYL nie jest dolaczany'),
    (_STY + 'painted illustration look; the same drawing style as the attached input images.',
     _STY_K + 'painted illustration look; drawing style of the attached images.', _R_SK),
    ('FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from '
     'edge to edge.', 'FORMAT: one single still 16:9 landscape image filling the whole frame edge to edge.',
     _R_SK + '; zakaz wymiarow w pikselach'),
    ('FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080), full frame, no black bars, no borders, no '
     'panel frames, no speech bubbles.',
     'FORMAT: one single 16:9 landscape still, full frame.',
     'zakaz wymiarow w pikselach; "black bars", "panel border", "speech bubble" stoja doslownie w Avoid kazdej klatki z tym zdaniem'),
    ('FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge '
     'to edge as one continuous film frame.', 'FORMAT: one single still 16:9 landscape image filling the whole frame edge to '
     'edge as one continuous film frame.', _R_SK + '; zakaz wymiarow w pikselach'),
    ('TIME AND LIGHT: Warsaw, about 29 years ago, late evening: the room is lit only by warm desk lamps (no overhead fluorescent '
     'lights), the windows are dark with night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette '
     '(beige, faded gold, olive, matte brown), between cold and warm.',
     'TIME AND LIGHT: Warsaw, about 29 years ago, late evening; only warm desk lamps, no overhead fluorescent lights; dark '
     'windows, night city lights; slightly warm-desaturated, faded warm-neutral palette (beige, faded gold, olive, matte '
     'brown) between cold and warm.', _R_SK),
    ('PROPS IN THE LAB (exact counts): exactly ONE green blackboard with an abstract schematic of rectangles and arrows drawn in '
     'two chalk colours, white and yellow, with NO letters and NO numbers; exactly ONE white chalk stick and exactly ONE yellow '
     'chalk stick; exactly TWO plain wooden chairs standing about 1.5 m in front of the blackboard with their seats facing the '
     'board, about 0.5 m apart; exactly ONE loose pile of paper sheets on the long laboratory bench with drawers along the side '
     'wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT side of the '
     'door leaf as seen from inside the room, hinges on the left, the door opens into the room.',
     'PROPS IN THE LAB (exact counts): ONE green blackboard, abstract schematic of rectangles and arrows in white and yellow '
     'chalk, NO letters or numbers; ONE white and ONE yellow chalk stick; TWO plain wooden chairs about 1.5 m in front of the '
     'board, seats facing it, about 0.5 m apart; ONE loose pile of paper sheets on the long laboratory bench with drawers along '
     'the side wall; desk lamps; ONE plain smooth wooden door in the wall opposite the blackboard, lever handle on the RIGHT '
     'of the leaf seen from inside, hinges left, opening into the room.',
     _R_SK + '; "exactly" zastepuje naglowek "(exact counts)"'),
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
    ('a woman of 38 (the same woman as in the attached Marta images, same face):',
     '38 (the same woman as in the attached Marta reference, same face):', _R_SK + '; OSOBY_REF'),
    ("All mouths CLOSED, lips together (unless this prompt says otherwise). Five fingers on each visible hand, no extra hands or "
     "limbs. Nobody bows. Sides are given as frame-left / frame-right (the viewer's left and right). Furniture is solid, nobody "
     "passes through it. No text, letters, numbers, logos, watermarks or captions anywhere (papers and screens unreadable). "
     "Static camera.",
     "All mouths CLOSED, lips together; five fingers on each visible hand; sides are frame-left / frame-right (the viewer's); "
     "furniture is solid, nobody passes through it; papers and screens unreadable; static camera.",
     'zostaje kazdy warunek; "no extra hands or limbs", "nobody bows" i zakaz tekstu stoja doslownie w Avoid kazdej klatki '
     'z tym zdaniem ("extra hands, extra limbs", "bowing", "text, letters, numbers, logo, watermark, caption"); zaden prompt '
     'nie mowi inaczej o ustach (EVAL_G_r2 N2)'),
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
            'outer edge band of the wooden frame, and keep every other pixel identical. ', '', f'{ST}:306 "bez zdania EDIT SCOPE"; brak obrazu GPT'),
           ('the attached STYL frames and the attached laboratory image M09', 'the attached laboratory reference image', 'STYL nie jest dolaczany'),
           ('the same as the attached M09 laboratory image', 'the same as the attached laboratory reference image', 'nazwa pliku poza promptem'),
           ('the abstract schematic of the attached image, line for line: the same rectangles, arrows, the small circle and the end ticks, '
            'in the same places,', 'an abstract schematic of rectangles and arrows with a small circle and end ticks,',
            'brak obrazu GPT (ECHO-258); konflikt K-UJ8-01'),
           (', in their present places', '', 'odwolanie do obrazu GPT'),
           ('plaster wall as in M09,', 'plaster wall as in the attached laboratory reference image,', 'nazwa pliku poza promptem')],
    fix=[(306, ['brązowe drewno ramy styka się z ochrowym tynkiem jedną czystą, ciepłą linią, bez jasnej, kremowej ani szarej linii 1 px'],
          'On all four edges of the blackboard frame the brown wood of the frame meets the ochre plaster in one clean, warm line, '
          'with no light, cream or grey hairline.'),
         (306, ['Rysunek tablicy (stan A), ochra ściany, drewno półki z obiema kredami'],
          'The board drawing is in state A; the ochre wall; the wooden ledge with both chalk sticks.')],
    negG=[], konflikt=[(306, 'Rysunek linia w linię jak w stanie A',
          'G wymaga rysunku tablicy linia w linie z v3 (obraz GPT tej klatki), a ECHO-258 zakazuje obrazu GPT tej klatki; '
          'bez v3 rysunek tylko slowami')]),
 'UJ8-02 START': dict(
    opis=(BR, 292, 'CAMERA K1'), neg=(BR, 297, 'letters on the board'), refy=['M09', 'VERA', 'MAREK'],
    podst=[('Vera holds the yellow chalk in her RIGHT hand, lowered.', 'Vera holds the yellow chalk in her RIGHT hand.',
            f'U6: {ST}:307 "ręka z kredą sięga tablicy" (zamiast "lowered")')],
    fix=[(307, ['Vera kadr-LEWO w zasięgu ręki od tablicy: ok. 0,5 m od jej powierzchni, naprzeciw przerwy między dwoma środkowymi '
                'prostokątami; ręka z kredą sięga tablicy, krzesła zostają za nią'],
          'Vera: frame-LEFT, within arm\'s reach, about half a metre from the board, opposite the gap between the two middle '
          'rectangles; her chalk hand reaches the board; the chairs stay behind her.'),
         (307, ['kamera w narożniku przy oknie, na PRAWYM końcu tablicy, patrzy ukośnie w głąb (dwa punkty zbiegu)'],
          'Camera K1: window corner at the RIGHT end of the board, looking diagonally into the depth (two vanishing points).'),
         (307, ['długi blat z szufladami na dalszej ścianie, która w dalekim narożniku styka się ze ścianą tablicy'],
          'Long bench with drawers on the far wall, which meets the board wall in the far corner.'),
         (307, ['jedyne drewniane drzwi, zamknięte, w ścianie kadr-LEWO równoległej do tablicy, bliżej kamery niż jej środek, '
                'klamka po prawej, zawiasy po lewej'],
          'The only door, wooden, closed: in the frame-LEFT wall parallel to the board, nearer the camera than that wall\'s '
          'middle; handle right, hinges left.')],
    negG=[(307, ['drzwi na ścianie stykającej się z tablicą', 'blat naprzeciw tablicy', 'drugie drzwi'],
           'a door in the wall meeting the board, a bench opposite the board, a second door')],
    konflikt=[]),
 'UJ8-04 START': dict(
    opis=(PP, 353, 'CAMERA K2'), neg=(PP, 361, 'text, letters'), refy=['M09', 'MAREK', 'UJ8-10'],
    podst=[('as in the attached M09 image', 'as in the attached laboratory reference image', 'nazwa pliku poza promptem'),
           ('the same proportion as in the attached accepted frame UJ8-10', 'the same proportion as in the attached accepted frame of '
            'the same laboratory', 'nazwa klatki poza promptem'),
           ('; the framing and Marek\'s pose as in the attached package-01 frame E01_SC07_UJ8-04_start.png, but with the narrow pillar '
            'described below', '', f'{ST}:309 "BEZ v2 i BEZ P01"; kadr i poza opisane w SHOT')],
    fix=[(309, ['Za barkami i w szczelinach włosów tylko nocna szyba albo wąski filar'],
          'Behind both shoulders and in the gaps of his hair only the dark night glass or the narrow wall pillar.'),
         (309, ['Bez beżowej obwódki i pionowych smug', 'bez fragmentów ramy'],
          'No beige outline and no vertical streaks around him, no pieces of a frame at his shoulders.'),
         (309, ['Każde okno ma dokładnie jeden środkowy słupek i dwie równe kolumny szyb, bez „ducha” słupka'],
          'Each window has exactly one vertical centre bar and two equal columns of panes, with no faint ghost of a bar.'),
         (309, ['Proporcja filar/okno 0,27–0,36 dla KAŻDEGO okna osobno'],
          'For EACH window separately the pillar is between about a quarter and about a third of that window\'s width.'),
         (367, ['to CEL'], 'Both windows are about equally wide.'),
         (309, ['Marek: twarz, włosy, koszula z kieszenią, zamknięte usta', 'wzrok kadr-LEWO. Kadr K2 zbliżenie, drzwi poza kadrem'],
          'Marek: face, hair, shirt with the pocket, closed mouth, eyes to frame-LEFT; K2 close-up; the door is outside the frame.')],
    negG=[], konflikt=[]),
 'UJ8-05-06 START': dict(
    opis=(BR, 364, 'CAMERA K1'), neg=(BR, 369, 'looking at each other'), refy=['M09', 'VERA', 'MAREK'],
    podst=[],
    fix=[(310, ['kamera w narożniku przy oknie, na prawym końcu tablicy, patrzy ukośnie'],
          'Camera K1 stands in the corner by the window at the right end of the blackboard and looks diagonally into the room.'),
         (310, ['długi blat z szufladami, lampą i kartkami na dalszej ścianie, stykającej się w dalekim narożniku ze ścianą tablicy'],
          'The long bench with drawers, a lamp and sheets of paper stands along the far wall, which meets the blackboard wall in the far corner.'),
         (310, ['jedyne drzwi, zamknięte (klamka prawo, zawiasy lewo), w ścianie kadr-LEWO równoległej do tablicy, bliżej kamery niż jej środek'],
          'The only door, closed (handle on the right, hinges on the left), is in the frame-LEFT wall parallel to the blackboard, '
          'closer to the camera than the middle of that wall.'),
         (310, ['Dwa puste drewniane krzesła ok. 1,5 m przed tablicą, siedziskami do niej, za postaciami'],
          'Two empty wooden chairs stand about one and a half metres in front of the blackboard, seats facing it, behind the two people.'),
         (310, ['Vera i Marek (twarze, ubrania, pozy, zamknięte usta, kreda w prawych rękach), tablica w stanie B'],
          'Vera and Marek have closed mouths and hold the chalk in their right hands; the board is in state B.')],
    negG=[], konflikt=[]),
 'UJ8-08 START': dict(
    opis=(BR, 422, 'CAMERA K2'), neg=(BR, 427, 'Vera in the foreground'), refy=['M09', 'VERA', 'MAREK'], podst=[],
    fix=[(311, ['Krzesło Very tuż obok krzesła Marka (na lewo od niego): ok. 0,5 m między środkami siedzisk, wąska szczelina'],
          'Vera\'s chair stands right next to Marek\'s chair, on his left: about half a metre between the seat centres, a narrow gap.'),
         (311, ['oba krzesła ok. 1,5 m od tablicy; Vera nieostra, patrzy na Marka'],
          'Both chairs stand about one and a half metres from the blackboard; Vera is out of focus and looks at Marek.'),
         (311, ['Tablica w stanie B: krótka biała strzałka i żółty ✓ między dwoma środkowymi prostokątami'],
          'Board state B: a short white arrow and a yellow tick mark between the two middle rectangles.'),
         (365, ['czarne płaskie buty, bez obcasa'], 'Vera wears black flat shoes without heels, not pumps.'),
         (311, ['Marek (patrzy w lewo i w górę, nie na Verę; usta zamknięte', 'dwie dłonie na kolanach', 'kreda na półce (biała i żółta)'],
          'Marek looks left and up, not at Vera, mouth closed, both hands on his knees; the white and the yellow chalk lie on the ledge.')],
    negG=[], konflikt=[]),
 'UJ8-11 START': dict(
    opis=(PP, 432, 'CAMERA K4'), neg=(PP, 442, 'text, letters'), refy=['M09', 'VERA', 'MAREK'],
    podst=[('; the framing and the poses as in the attached package-01 frame E01_SC07_UJ8-11_start.png, but with the door moved to the '
            'LEFT half as described below', '', f'{ST}:313 ODP tylko jako przewodnik; ECHO-258 bez obrazu GPT'),
           ('at about x 450 of 1920', 'a little less than a quarter of the frame width from the left edge', 'zakaz pikseli; 450/1920'),
           ('at about x 860 of 1920', 'a little less than half of the frame width from the left edge', 'zakaz pikseli; 860/1920'),
           ('at about x 800, y 510', 'a little left of that edge, at about mid-height of the frame', 'zakaz pikseli; 800/1920, 510/1080')],
    fix=[(313, ['Neutralne, poziome usta Very w samej generacji'], 'Vera\'s mouth is neutral, closed and horizontal.'),
         (313, ['Drzwi w LEWEJ połowie kadru', 'ok. 0,9 m'],
          'The door is in the LEFT half of the frame; its leaf is about ninety centimetres wide.'),
         (313, ['między ościeżem okna a futryną ≥ ok. 60 px gładkiej ściany'],
          'A strip of plain wall separates the window reveal from the door frame.'),
         (313, ['gładka ściana, bez drzwi i futryny'],
          'The RIGHT half of the frame behind Marek is a plain wall, with no door and no door frame.'),
         (313, ['okno przy lewej krawędzi, Vera po lewej i Marek po prawej, pozy, krzesła, ubrania, oboje z zamkniętymi ustami (nikt nie mówi)'],
          'The window is at the left edge; Vera on the left and Marek on the right sit on chairs, both with closed mouths.')],
    negG=[], konflikt=[]),
 'UJ8-16 START': dict(
    opis=(BR, 624, 'CAMERA K2'), neg=(BR, 629, 'Vera in the foreground'), refy=['M09', 'K2_V2', 'TABLICA_B', 'VERA', 'MAREK'],
    ref_wylaczone={},   # pozycje inwentarza obejmujace UJ8-16: P2 (K2_V2) i P4 (TABLICA_B), obie dolaczone
    podst=[('SHOT: medium shot of Marek standing at the laboratory bench, turned toward it, his face in three-quarter view from '
            'the front-right, eyes down at the papers, squaring exactly ONE pile of paper sheets with both hands. Vera sits '
            'farther from the camera at the LEFT edge of the frame, softly out of focus, looking at him. Matter-of-fact face, '
            'mouth closed.',
            'SHOT: medium shot: Marek stands at the laboratory bench, turned to it, face in three-quarter view from the '
            'front-right, eyes down at the papers, squaring exactly ONE pile of paper sheets with both hands; Vera sits farther '
            'away at the LEFT frame edge, softly out of focus, looking at him. Matter-of-fact face.',
            f'skrot sformulowania; "mouth closed" stoi doslownie w poprawce {ST}:318 ("Marek\'s mouth is closed")'),
           ('dark-graphite straight trousers; black flats; no apron', 'dark-graphite straight trousers; no apron',
            f'"black flat shoes" stoi doslownie w poprawce {ST}:365 ("Vera wears black flat shoes")')],
    fix=[(318, ['Oba krzesła ok. 1,5 m od ściany z tablicą'],
          'Both wooden chairs stand about one and a half metres from the blackboard wall.'),
         (365, ['czarne płaskie buty, bez obcasa'], 'Vera wears black flat shoes without heels, not pumps.'),
         (318, ['Usta Marka zamknięte, zalecenie szerokość ≥ 40 px'],
          'Marek\'s mouth is closed, lips together, drawn at its natural full width.'),
         (318, ['tablica przy lewej krawędzi, dwa okna, drzwi (zawiasy po lewej, klamka po prawej), blat zachodni z prawej'],
          'Layout: the blackboard along the LEFT frame edge, two windows, the closed door (hinges left, handle right), the '
          'laboratory bench frame-RIGHT.'),
         (318, ['Marek (twarz, koszula, dłonie na stosie)'], 'Marek\'s hands rest on the pile of paper sheets.'),
         ((DEC, 1797), ['blat tylko pod ścianą W', 'K2 v2 nie jest wejściem obrazowym klatek z widocznym blatem'],
          'The long bench with drawers stands ONLY along the west wall, frame-RIGHT near the camera; no bench on the door wall.'),
         ((KP2, 175), ['blatu zachodniego ok. 1,5 m', 'od krzesła Very do drzwi'],
          'Free floor about one and a half metres from the chairs to the bench; a clear path from Vera\'s chair to the door.'),
         ((DEC, 1797), ['kredy 1+1'], 'ONE white and ONE yellow chalk stick lie on the blackboard ledge.')],


    negG=[], konflikt=[]),
 'UJ8-17 START': dict(
    opis=(BR, 648, 'CAMERA K1'), neg=(BR, 653, 'open door'), refy=['M09', 'VERA', 'MAREK'], podst=[],
    fix=[(319, ['Na ścianie okien (wschodniej) dwa okna z filarem jak w M09/K2, zamiast trzech'],
          'On the window wall there are two windows with a wall pillar between them, not three windows.'),
         (319, ['w stanie B: biała strzałka i żółty ✓ między środkowymi prostokątami; bez pseudoznaków'],
          'The blackboard is in state B: a white arrow and a yellow tick mark between the middle rectangles; no letter-like marks.'),
         (319, ['Krzesła ok. 1,5 m od tablicy'], 'The chairs stand about one and a half metres from the blackboard.'),
         (319, ['Vera (zgodna ze wzorcem), Marek w tle, drzwi zamknięte w głębi (zawiasy po lewej, klamka po prawej), dwie kredy na półce'],
          'Marek is in the background; the closed door in the depth (hinges on the left, handle on the right); two chalk sticks on the ledge.')],
    negG=[], konflikt=[]),
 'UJ8-18 START': dict(
    opis=(BR, 682, 'CAMERA K2'), neg=(BR, 687, 'Vera close to camera'), refy=['M09', 'VERA', 'MAREK'], podst=[],
    fix=[(320, ['Usunąć brązową, schodkową łatę wokół kartek i lewej dłoni Marka'],
          'No brown stepped patch around the papers and Marek\'s left hand.'),
         (320, ['odsłonić biodro i lewą nogę Very (granatowa bluzka, grafitowe spodnie) oraz tło drzwi; krawędź kartek ostra, bez obwódki'],
          'Vera\'s hip and left leg (navy top, graphite trousers) and the door behind her are visible; the edge of the papers is sharp, with no outline.'),
         (320, ['Stolik z lampką: HD x 735–1105'],
          'The small table with a lamp stands between about two fifths and three fifths of the frame width from the left edge.'),
         (320, ['Blat zachodni: dolna krawędź przy HD x≈870'],
          'The lower end of the west bench reaches to a little left of the middle of the frame.'),
         (320, ['Krzesła ok. 1,5 m od tablicy'], 'The chairs stand about one and a half metres from the blackboard.'),
         (320, ['Stos kartek w lewej dłoni Marka (5 palców), prawa dłoń, drzwi (zawiasy po lewej, klamka po prawej), dwie kredy'],
          'Marek holds the pile of papers in his left hand with five fingers; his right hand, the door (hinges on the left, handle '
          'on the right) and two chalk sticks are visible.')],
    negG=[], konflikt=[]),
 'UJ8-21 START': dict(
    opis=(BR, 754, 'CAMERA KB'), neg=(BR, 759, 'second person'),
    refy=['MAREK', 'M10_MIRR', 'UJ8-22', 'UJ8-25', 'UJ8-26', 'UJ8-30'],
    podst=[('the attached M10_mirrored image (already mirrored', 'the attached mirrored kitchen reference image (already mirrored',
            'nazwa pliku poza promptem; obraz = pochodna M10_mirrored (DEC w. 1746)')],
    fix=[(322, ['Marek na TYLNYM krześle okrągłego stołu, między stołem a kredensem, z kredensem tuż za plecami'],
          'Marek sits on the BACK chair of the round table, between the table and the dresser, with the dresser right behind his back.'),
         (322, ['Krzesło od strony przejścia, po lewej, ma być puste'], 'The chair on the doorway side, on the left, is empty.'),
         (322, ['Ściana tylna od lewej: lodówka, okrągła makata z krzesełkiem dziecięcym pod nią i na PRAWO od niej, obraz, włącznik, przejście'],
          'The back wall from the left: the refrigerator, a round wall hanging with the child\'s high chair below it and to its RIGHT, '
          'a picture, a light switch, the doorway.'),
         (322, ['ściana lodówka–przejście węższa niż otwór przejścia z ościeżnicą (≈0,8'],
          'The wall between the refrigerator and the doorway is narrower than the doorway opening with its frame (about four fifths of it).'),
         (322, ['Ujęcie ¾. Usta zamknięte, w całości widoczne'], 'Three-quarter view; his mouth closed and fully visible.'),
         (322, ['Wzrok w dół, na TRZY kartki w LEWEJ ręce'], 'His eyes look down at the THREE sheets of paper in his LEFT hand.')],
    negG=[(322, ['Nie: Marek na lewym krześle, wycinek ani powiększenie, tekst'], 'Marek on the left chair, a cropped or enlarged view, text')],
    konflikt=[]),
 'UJ9-02 START': dict(
    opis=(PP, 900, 'CAMERA: static'), neg=(PP, 906, 'brand name on monitors'), refy=['M02_S_V5', 'SALA', 'DYZURNA', 'DYZURNA_34'],
    podst=[('the attached STYL frames;', 'the attached input images;', 'STYL nie jest dolaczany'),
           ('the attached full-room board REF_sala_pelna_FINAL', 'the attached sheet of room views', 'nazwa pliku poza promptem'),
           ('the attached image M02_PSE_SALA_PL_widok_S_v5', 'the attached back-wall image', 'nazwa pliku poza promptem')],
    fix=[(329, ['Plan średni od pasa, dyżurna przy swoim biurku w ostatnim rzędzie, przy tylnej ścianie, obok swojego pustego krzesła; '
                'ujęcie ¾, wzrok kadr-LEWO'],
          'Medium shot from the waist up: the duty officer at her own desk in the last row by the back wall, next to her own empty '
          'chair; three-quarter view, eyes to frame-LEFT.'),
         (329, ['Tło: tylna ściana z długim oknem wewnętrznym, nieostra; szklane drzwi poza kadrem'],
          'Background: the back wall with the long interior window, out of focus; the glass doors are outside the frame.'),
         (329, ['W tle dokładnie 2 siedzących operatorów przy sąsiednich biurkach, przodem do kamery'],
          'In the background exactly two seated operators at the neighbouring desks, facing the camera.'),
         (329, ['każde widoczne krzesło zajęte, z wyjątkiem jej własnego'], 'Every visible chair is occupied except her own.'),
         (329, ['Czyste tyły monitorów, ciągłe linie barków', 'Ramki monitorów bez logo'],
          'Clean backs of the monitors, continuous shoulder lines; monitor bezels without logos.'),
         (329, ['Usta zamknięte, ≥ 40 px szerokości'], 'Her mouth is closed, drawn at its natural full width.')],
    negG=[], konflikt=[]),
 'UJ9-03 START': dict(
    opis=(BR, 1115, 'SHOT (START FRAME)'), neg=(BR, 1120, 'text, letters'), refy=['MARTA', 'UJ7-01', 'SALA', 'UJ9-15'],
    podst=[('(as in the attached scene-6 frames)', '(as in the attached earlier frames of this room)', f'nazwa sceny poza promptem; klatki sc. 6 dolaczone ({DEC}:1717)')],
    fix=[(330, ['Marta z krzesłem na wprost swoich dwóch monitorów', 'klawiatura przed nią'],
          'Marta sits with her chair straight in front of her own two monitors, the keyboard in front of her.'),
         (330, ['Jej telefon po jej PRAWEJ stronie'], 'Her telephone is on her RIGHT side.'),
         (330, ['Usunąć kartkę z pustego biurka'], 'There is no sheet of paper on the empty desk.')],
    negG=[], konflikt=[]),
 'UJ9-04 START': dict(
    opis=(BR, 1152, 'SHOT: medium shot'), neg=(BR, 1157, 'text, letters'), refy=MARTA_STOI,
    podst=[('(as in the attached scene-6 frames)', '(as in the attached earlier frames of this room)', f'nazwa sceny poza promptem; klatki sc. 6 dolaczone ({DEC}:1717)')],
    fix=[(331, ['Rzędy biurek przodem do telebimu (operatorzy zwróceni w lewo kadru), wolny pas przy oknach'],
          'The rows of desks face the wall screen (the operators are turned to frame-LEFT); a free strip of floor by the windows.'),
         (331, ['Ramki monitorów bez znaków'], 'Monitor bezels without any marks.'),
         (331, ['telefon biurkowy przy pustym stanowisku obok, bez telefonu ściennego'],
          'The desk telephone stands at the empty desk next to her; there is no wall telephone.'),
         (331, ['W oknie bez rozpoznawalnego budynku (DU-1)'], 'No recognisable building in the windows.'),
         (331, ['Marta w prawej połowie kadru, ¾ w lewo, usta zamknięte'],
          'Marta is in the right half of the frame, three-quarter view to the left, mouth closed.')],
    negG=[], konflikt=[(331, 'ręce wzdłuż ciała', 'G "Czego nie ruszac": rece wzdluz ciala (OCENA P01-d); brief blok 33 (ECHO-224): '
                         'prawa dlon tuz nad sluchawka, lewa reka wzdluz ciala; prompt wg briefu, do rozstrzygniecia')]),
 'UJ9-05 START': dict(
    opis=(BR, 1179, 'SHOT: close-up'), neg=(BR, 1184, 'text, letters'), refy=MARTA_STOI,
    podst=[('(as in the attached scene-6 frames)', '(as in the attached earlier frames of this room)', f'nazwa sceny poza promptem; klatki sc. 6 dolaczone ({DEC}:1717)'),
           ('from the same side as the attached UJ9-04 image', 'from the same side as the wide shot of her at the empty desk '
            '(camera in the central aisle at the left end of the console)', f'UJ9-04 odrzucona; strona kamery z briefu {BR}:1152')],
    fix=[(332, ['Palce prawej dłoni połączone z dłonią i z uniesionym prawym przedramieniem'],
          'The fingers of her right hand are joined to the hand and to the raised right forearm.'),
         (332, ['Przewód ciągły, usta i bliższy policzek widoczne'], 'The cord is continuous; her mouth and the nearer cheek are visible.'),
         (332, ['W oknie bez rozpoznawalnego budynku (DU-1)'], 'No recognisable building in the windows.'),
         (332, ['Zamknięte usta (TRUE)'], 'Her mouth is closed.')],
    negG=[], konflikt=[]),
 'UJ9-06 START': dict(
    opis=(BR, 1206, 'SHOT: big close-up'), neg=(BR, 1211, 'text, letters'), refy=MARTA_STOI,
    podst=[('(as in the attached scene-6 frames)', '(as in the attached earlier frames of this room)', f'nazwa sceny poza promptem; klatki sc. 6 dolaczone ({DEC}:1717)')],
    fix=[(333, ['Duże zbliżenie twarzy (od brody do czoła)'], 'Big close-up of her face, from the chin to the forehead.'),
         (333, ['Tło jednolicie rozmyte, ściana lub okno: bez czytelnej mapy Polski, bez telebimu, bez drugiego aparatu', 'bez pustych krzeseł'],
          'The background is evenly blurred wall or window: no readable map of Poland, no wall screen, no second telephone, no empty chairs.'),
         (333, ['Słuchawka widoczna tylko krawędzią, za prawym policzkiem'], 'The handset shows only as an edge behind her right cheek.')],
    negG=[], konflikt=[]),
 'UJ9-07 START': dict(
    opis=(BR, 1233, 'SHOT: chest-up'), neg=(BR, 1238, 'text, letters'), refy=MARTA_STOI,
    podst=[('(as in the attached scene-6 frames)', '(as in the attached earlier frames of this room)', f'nazwa sceny poza promptem; klatki sc. 6 dolaczone ({DEC}:1717)'),
           ('than in the attached UJ9-04 image', 'than in the wide shot of her at the empty desk', f'{ST}:334 BEZ UJ9-04')],
    fix=[(334, ['Dłoń połączona z przedramieniem, usta wolne i widoczne, prawa ręka przy prawym uchu'],
          'Her hand is joined to the forearm, her mouth free and visible, her right hand at her right ear.'),
         ((INW, 71), ['czarna obudowa, słuchawka wzdłuż LEWEGO boku, spiralny przewód'],
          'The desk telephone is black; its empty hook runs along the LEFT side of the base; the cord is coiled.')],
    negG=[], konflikt=[],
    rozstrzygniete=[{'zrodlo': f'{ST}:334', 'fragment_zrodla': 'pusta wnęka na słuchawkę z prawej, gładka jasnoszara słuchawka',
                     'rozstrzygniecie': f'S3 ({DEC}:1720; {INW}:71): obowiazuje KS8 w. 277 - czarny telefon, sluchawka wzdluz '
                                        'LEWEGO boku, spiralny przewod; fragment G nie wchodzi do promptu'}]),
 'UJ9-16 START': dict(
    opis=(PP, 967, 'THE OBJECT'), neg=(PP, 973, 'open cabinet door'), refy=['M02_V6', 'S2H', 'SALA'],
    podst=[('the same cabinet as in the attached frame S2-H and in the attached package-01 image',
            'the same cabinet as in the attached frame from the earlier scene', f'{ST}:336 ODP P01 wylaczony (ECHO-258)')],
    fix=[(336, ['Ta sama szafa widziana z przodu-PRAWEJ, z wysokości siedzącej osoby, lekko z dołu'],
          'The same cabinet seen from its front-RIGHT, from the eye height of a seated person, slightly from below.'),
         (336, ['Widoczny wąski pas prawego boku, lewy bok niewidoczny'],
          'A narrow strip of the cabinet\'s right side panel is visible; the left side panel is not visible.'),
         (336, ['Górna krawędź lekko opada ku lewej stronie kadru'], 'The top edge of the cabinet slopes gently down toward frame-LEFT.'),
         (336, ['Roślina z lewej, nieostry skraj zielonej mapy przy prawej krawędzi'],
          'The plant at frame-LEFT; a soft, out-of-focus edge of the green map at the frame-RIGHT edge.'),
         (336, ['Dwa uchwyty, skrzynka na górze, gładka tabliczka, model szafy jak w S2-H, domknięte skrzydła. Brak teczki, osób i tekstu.'],
          'Two vertical handles, a small box on top, a plain smooth plate, the cabinet model of the earlier-scene frame, '
          'both doors closed. No folder, no people, no text.')],
    negG=[], konflikt=[]),
}

# --- Blokady w KODZIE (kod 2): klatka -> (powod, plik, linia, kotwica)
DU3 = []   # P0: blokada DU-3 zdjeta (8 klatek drobnych idzie od nowa wg planu; ich prompty w P0)
P0_KLATKI = set()   # uzupelnia wczytaj_p0(): etykiety G zastapione promptem P0
# P0: zdjete blokady UJ8-16, DU-3 (8 klatek), UJ9-02/04/05 (ECHO-264...270), UJ8-03 (przeklad w P0: patrz PROMPTY_P0 'przeklad_UJ8-03'),
# UJ8-23 KONIEC (zalezna: P0 'zal'), UJ9-10 (DU-2) i UJ8-12 (edycja lokalna) przechodza na 'warunek' w P0 (flagi w --generuj).
BLOKADY = {
           'UJ9-17 START': ('Seedream NIE: edycja lokalna (1d48255 pkt 3)', ST, 337, '**NIE**'),
           'UJ8-14 START': ('Seedream NIE: obraz OK, tylko paczka (1d48255 pkt 2)', ST, 316, '**NIE**'),
           'UJ8-20 START': ('Seedream NIE: obraz OK, tylko paczka (1d48255 pkt 2)', ST, 321, '**NIE**')}
BLOKADY_ZDJETE = {}   # D6 zdjete: G pkt (g) w. 350/354 i ECHO-224; brak wpisow D6 w BLOKADY (UJ9-10 tylko DU-2)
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
        z['zastapiona_przez_P0'] = lab in p0_ids()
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


def przyjete():
    with open(os.path.join(REPO, PRZYJETE), encoding='utf-8') as f:
        return json.load(f)


def _kody(komorka):
    """'UJ8-04, -16…-18' -> {'UJ8-04', 'UJ8-16', 'UJ8-17', 'UJ8-18'}; '-05-06' -> 'UJ8-05-06'."""
    out, pref = set(), None
    for t in [x.strip() for x in komorka.split(',') if x.strip()]:
        m = re.match(r'^(UJ\d)?-?(\d\d)(?:(…|-)-?(\d\d))?$', t)
        if not m or not (m.group(1) or pref):
            raise ValueError(f'{INW}: nieczytelny zapis ujec "{t}"')
        pref = m.group(1) or pref
        a, sep, b = int(m.group(2)), m.group(3), m.group(4)
        if sep == '…':
            out |= {f'{pref}-{n:02d}' for n in range(a, int(b) + 1)}
        elif sep == '-':
            out.add(f'{pref}-{a:02d}-{b}')
        else:
            out.add(f'{pref}-{a:02d}')
    return out


def pozycje_inwentarza():
    """Inwentarz par. 4 (plan brakujacych): pozycja P -> zbior kodow klatek z kolumny "Ujecia"."""
    with open(os.path.join(REPO, INW), encoding='utf-8') as f:
        L = f.read().split('\n')
    i = next(n for n, s in enumerate(L) if s.startswith('## 4. PLAN'))
    out = {}
    for s in L[i + 1:]:
        if s.startswith('## ') or s.startswith('### '):
            break
        c = [x.strip() for x in s.strip().strip('|').split('|')]
        if s.startswith('| P') and re.fullmatch(r'P\d', c[0]):
            out[c[0]] = _kody(c[2])
    return out


def bramka_ref(z, prz=None, poz=None):
    """Bramka ECHO-259 powiazana z inwentarzem i plikiem przyjec. Zwraca liste problemow (pusta = komplet)."""
    prz = prz or przyjete()
    poz = poz if poz is not None else pozycje_inwentarza()
    pr = []
    a, n, kot = prz['decyzja']['zrodlo'], prz['decyzja']['linia'], prz['decyzja']['kotwica']
    if kot not in linia(a, n):
        pr.append(f'plik przyjec: brak kotwicy decyzji {a}:{n}')
    for e in prz['referencje']:   # integralnosc calego kompletu: zmiana dowolnej przyjetej referencji blokuje
        if e['inwentarz_kotwica'] not in linia(INW, e['inwentarz_linia']):
            pr.append(f'{e["id"]}: brak kotwicy inwentarza {INW}:{e["inwentarz_linia"]}')
        if not os.path.exists(os.path.join(REPO, e['plik'])):
            pr.append(f'{e["id"]}: brak pliku {e["plik"]}')
        elif sha256(e['plik']) != e['sha256']:
            pr.append(f'{e["id"]}: SHA {sha256(e["plik"])[:12]} != przyjete {e["sha256"][:12]} ({PRZYJETE})')
    if not z.get('prompt'):
        return pr
    po_pliku = {e['plik']: e for e in prz['referencje']}
    ids = {r['id']: r for r in z['referencje']}
    kod = z['klatka'].split()[0]
    wyl = OD_NOWA.get(z['klatka'], {}).get('ref_wylaczone', {})
    for p, kody in sorted(poz.items()):
        if kod not in kody:
            continue
        wp = [e for e in prz['referencje'] if e['pozycja_inwentarza'] == p]
        if not wp:
            pr.append(f'{p}: pozycja inwentarza obejmuje {kod}, brak przyjetej referencji w {PRZYJETE} (WSTRZYMANE)')
        for e in wp:
            if e['id'] not in ids and e['id'] not in wyl:
                pr.append(f'{p} ({e["id"]}): przyjeta, ale ani wejsciem, ani wylaczona z powodem (ref_wylaczone)')
    lab = False
    for r in z['referencje']:
        e = po_pliku.get(r['plik'])
        if not e:
            continue
        lab = lab or e.get('pomieszczenie') == prz['opis_slowny_lab']['dotyczy_pomieszczenia']
        if r['sha256'] != e['sha256']:
            pr.append(f'{z["id"]}:{r["id"]}: SHA zadania {str(r["sha256"])[:12]} != przyjete {e["sha256"][:12]}')
        for fr in e.get('warunek_wejscia', {}).get('prompt_musi_zawierac', []):
            if fr not in z['prompt']:
                pr.append(f'{z["id"]}:{r["id"]}: wejscie tylko z jawnym nadpisaniem w prompcie ("{fr}"; {e["warunek_wejscia"]["zrodlo"]})')
    if lab:
        for fr in prz['opis_slowny_lab']['frazy_w_prompcie']:
            if fr not in z['prompt']:
                pr.append(f'{z["id"]}: brak opisu slownego ECHO-263 ("{fr}")')
    return pr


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
    p0 = p0_ids()   # P0: klatki objete zleceniem P0 nie wymagaja blokad G (warunki w stan_p0/generuj)
    if [x for x, z in g.items() if z['tryb'] == 'drobna' and x not in BLOKADY and x not in p0]:
        bledy.append('klatka drobna spoza P0 bez blokady')
    if [x for x, z in g.items() if z['tryb'] in ('nie', 'du') and x not in BLOKADY and x not in p0]:
        bledy.append('klatka NIE/DU spoza P0 bez blokady')
    a, n, kot = ECHO_259_ZRODLO
    if kot not in linia(a, n):
        bledy.append(f'ECHO-259: brak kotwicy {a}:{n}')
    for k, r in d['referencje'].items():
        if len(r['odbior']) != r['odbior_wymagany']:
            bledy.append(f'referencja {k}: kotwica odbioru nie stoi w linii')
    for lab, z in g.items():
        if z['tryb'] == 'od_nowa' and lab not in BLOKADY and lab not in OD_NOWA and lab not in p0:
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
            bledy.append(f'{lab}: buty Very bez "black flat shoes" ({ST}:365)')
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
            bledy.append(f'{lab}: "lowered" sprzeczne z {ST}:307 "ręka z kredą sięga tablicy" (U6)')
        if z['slowa'] != slowa(p) or z['za_dlugi'] != (z['slowa'] > LIMIT_SLOW):
            bledy.append(f'{lab}: niespojna liczba slow')
    uzyte = {x['bylo'] for z in g.values() for x in z.get('podstawienia', []) if x.get('skrot')}
    for old, _, _ in SKROTY:
        if old not in uzyte:
            bledy.append(f'skrot nieuzyty: "{old[:50]}..."')
    for k, d in POCHODNE.items():
        mp = os.path.join(REPO, REF[k][0].rsplit('.', 1)[0] + '.meta.json')
        try:
            with open(mp, encoding='utf-8') as f:
                m = json.load(f)
            if m['sha256_zrodla'] != sha256(d['zrodlo']) or m['sha256'] != sha256(REF[k][0]) or m['zrodlo'] != d['zrodlo']:
                bledy.append(f'pochodna {k}: SHA zrodla albo pliku niezgodne z meta (uruchom --pochodne)')
        except (FileNotFoundError, KeyError):
            bledy.append(f'pochodna {k}: brak pliku albo meta (uruchom --pochodne)')
    for k, (a, n, kot) in OCZEKUJACE.items():
        if kot not in linia(a, n):
            bledy.append(f'referencja oczekujaca {k}: brak kotwicy {a}:{n}')
    try:
        bledy += [f'bramka referencji: {x}' for x in bramka_ref({'prompt': None})]
    except (FileNotFoundError, KeyError, StopIteration, json.JSONDecodeError) as e:
        bledy.append(f'plik przyjec albo inwentarz nieczytelny: {type(e).__name__} {e}')
    return bledy


def pilot_niegotowy(d):
    """Klatki z listy PILOT, ktorych --generuj odmowi (kod 2): nie blad kompletnosci, tylko stan do decyzji."""
    g = {z['id']: z for z in d['zlecenia']}
    out = []
    for pid in PILOT:
        z = g[pid]
        pw = [w for w, b in (('blokada', z['blokada']), ('konflikt', z['konflikty']),
                             (f'{z.get("slowa")} slow > limit {LIMIT_SLOW}', z.get('za_dlugi')),
                             ('brak pliku referencji', not all(r['istnieje'] and r['odbior'] for r in z['referencje'])),
                             ('bramka referencji: ' + '; '.join(bramka_ref(z)), bramka_ref(z))) if b]
        if pw:
            out.append(f'{pid}: {", ".join(pw)}')
    return out


def rejestr():
    with open(os.path.join(REPO, REJESTR), encoding='utf-8') as f:
        r = json.load(f)
    return r, round(sum(float(w['usd']) for w in r.get('wpisy', [])), 6)


def argument(argv, nazwa):
    if nazwa in argv and argv.index(nazwa) + 1 < len(argv):
        return argv[argv.index(nazwa) + 1]
    return None


def p0_wczytaj():
    with open(os.path.join(REPO, P0_PROMPTY), encoding='utf-8') as f:
        return json.load(f)


def p0_ids():
    try:
        return {k['klatka'] for k in p0_wczytaj()['klatki']}
    except FileNotFoundError:
        return set()


def buduj_p0():
    """45 zlecen P0: prompt z PROMPTY_P0, wejscia = referencje (plik + SHA) + wejscia zalezne ZAL:<ID> (po przyjeciu)."""
    p = p0_wczytaj()
    wiersze = []
    for k in sorted(p['klatki'], key=lambda x: x['kolejnosc_w_paczce']):
        refs = []
        for rid in k['refs']:
            r = p['referencje'][rid]
            jest = os.path.exists(os.path.join(REPO, r['plik']))
            refs.append({'id': rid, 'plik': r['plik'], 'sha256': sha256(r['plik']) if jest else None, 'istnieje': jest,
                         'rola': r['rola']})
        n = len(refs) + len(k['zal'])
        wiersze.append({'id': k['id'], 'klatka': k['klatka'], 'paczka': k['paczka'], 'kolejnosc': k['kolejnosc_w_paczce'],
                        'zal': [f'ZAL:{x}' for x in k['zal']], 'zal_pierwsze': bool(k.get('zal_pierwsze')), 'warunek': k['warunek'], 'uwaga': k['uwaga'],
                        'referencje': refs, 'prompt': k['prompt'], 'slowa': slowa(k['prompt']), 'limit_slow': LIMIT_SLOW,
                        'za_dlugi': slowa(k['prompt']) > LIMIT_SLOW, 'size': SIZE, 'wejsc': n,
                        'koszt_usd': {m: koszt(n, m) for m in MODELE}})
    return {'temat': 'PRZEJECIE-sc7-sc8-P0', 'zrodlo_promptow': P0_PROMPTY, 'model_generacji': MODEL, 'limit_slow': LIMIT_SLOW,
            'maks_rund_na_zdjecie': MAX_RUND, 'limit_usd': None, 'kolejka_paczek': list(KOLEJKA_PACZEK),
            'zasady': p['zasady'], 'dyzurna': p['dyzurna'], 'przeklad_UJ8-03': p['przeklad_UJ8-03'], 'zlecenia': wiersze}


WYKLUCZONE_P0 = ('UJ8-10', 'UJ8-14', 'UJ8-20', 'UJ8-22', 'UJ8-25', 'UJ8-26', 'UJ8-30', 'UJ9-15', 'UJ9-17')
PACZKI_P0 = {'A': 9, 'B': 10, 'C': 9, 'D': 10, 'E': 7}


def kontrola_p0(dp):
    bledy = []
    zl = dp['zlecenia']
    if len(zl) != 45:
        bledy.append(f'P0: klatek {len(zl)} != 45')
    if len({z['id'] for z in zl}) != len(zl):
        bledy.append('P0: powtorzone id')
    for pc, n in PACZKI_P0.items():
        if len([z for z in zl if z['paczka'] == pc]) != n:
            bledy.append(f'P0: paczka {pc} ma {len([z for z in zl if z["paczka"] == pc])} klatek != {n}')
    ids = {z['id'] for z in zl}
    prz, tsv = przyjete(), {}
    for z in zl:
        i, p = z['id'], z['prompt']
        if any(z['klatka'].startswith(x + ' ') for x in WYKLUCZONE_P0):
            bledy.append(f'{i}: klatka wykluczona z planu P0')
        if not p.startswith(TRYB_ZDANIE):
            bledy.append(f'{i}: prompt bez zdania o trybie')
        for wz in ZAKAZANE_W_PROMPCIE:
            m = re.search(wz, p)
            if m:
                bledy.append(f'{i}: zakazany wzorzec w prompcie "{m.group(0)}"')
        if PL.search(p):
            bledy.append(f'{i}: polskie znaki w prompcie')
        m = re.search(r'\bUJ\d-\d\d|\bM\d\d\b|\bREF_|\bK[1-4]\b|\bECHO-', p)
        if m:
            bledy.append(f'{i}: identyfikator wewnetrzny w prompcie "{m.group(0)}"')
        if re.search(r'\b(?:young )?child\b', p) and (re.search(r'\b\d+[- ]?(?:years?[- ]old|yo)\b', p) or re.search(r'\baged?\s+\d', p)):
            bledy.append(f'{i}: wiek liczba w prompcie (ECHO-223)')
        if 'dark-graphite straight trousers' in p and 'black flat shoes' not in p:
            bledy.append(f'{i}: buty Very bez "black flat shoes"')
        if z['za_dlugi'] or z['slowa'] > LIMIT_SLOW:
            bledy.append(f'{i}: prompt {z["slowa"]} slow > {LIMIT_SLOW}')
        if z['wejsc'] > MODELE[MODEL]['limit_referencji']:
            bledy.append(f'{i}: za duzo obrazow wejsciowych')
        w = re.search(r'IMAGES:(.*?)\n', p)
        nm = len(re.findall(r'(?:^|\s)(\d+)\) ', w.group(1))) if w else 0
        if nm != z['wejsc']:
            bledy.append(f'{i}: IMAGES wymienia {nm} obrazow, zlecenie ma {z["wejsc"]}')
        for r in z['referencje']:
            if not r['istnieje']:
                bledy.append(f'{i}: brak pliku referencji {r["id"]} {r["plik"]}')
        for x in z['zal']:
            if x[4:] not in ids:
                bledy.append(f'{i}: wejscie zalezne {x} spoza P0')
        bz = {'A': 'A', 'B': 'B'}
        for x in bramka_ref({'id': i, 'klatka': z['klatka'], 'prompt': p, 'referencje': z['referencje']}, prz, {}):
            bledy.append(f'bramka referencji {i}: {x}')
        if z['paczka'] in ('A', 'B') and i not in WYJATKI_FRAZY_ECHO263 and any(f not in p for f in prz['opis_slowny_lab']['frazy_w_prompcie']):
            bledy.append(f'{i}: paczka lab bez 4 fraz ECHO-263')
        if re.search(r'\bPalace of Culture\b|\bPa[lł]ac Kultury\b', p, re.I) and 'no Palace' not in p and 'without' not in p:
            bledy.append(f'{i}: Palac Kultury w prompcie (ECHO-264)')
    for r in {r['plik'] for z in zl for r in z['referencje'] if '/ref_pochodne/WYC_' in r['plik']}:
        try:
            with open(os.path.join(REPO, r.rsplit('.', 1)[0] + '.meta.json'), encoding='utf-8') as f:
                m = json.load(f)
            if m['sha256'] != sha256(r):
                bledy.append(f'wycinek {r}: SHA pliku != meta')
            if m['sha256_zrodla'] != sha256(m['zrodlo']):
                bledy.append(f'wycinek {r}: SHA zrodla != meta')
        except (FileNotFoundError, KeyError):
            bledy.append(f'wycinek {r}: brak meta')
    return bledy


def liczniki_rund():
    """Rundy zuzyte na zdjecie: max(plik licznika, wpisy 'ok' rejestru tej klatki i modelu). Nigdy nie maleje (ECHO-280)."""
    plik = {}
    if os.path.exists(os.path.join(REPO, LICZNIK)):
        with open(os.path.join(REPO, LICZNIK), encoding='utf-8') as f:
            plik = json.load(f).get('rundy', {})
    rj, _ = rejestr()
    z_rej = {}
    for w in rj.get('wpisy', []):
        if w.get('model') == MODELE[MODEL]['model'] and w.get('status', 'ok') == 'ok' and w.get('id'):
            z_rej[w['id']] = z_rej.get(w['id'], 0) + 1
    return {k: max(plik.get(k, 0), z_rej.get(k, 0)) for k in set(plik) | set(z_rej)}


def licznik_zapisz(i):
    """Zwieksza licznik PRZED wyslaniem zadania (probe liczymy zawsze); brak sciezki zmniejszajacej lub zerujacej."""
    sc = os.path.join(REPO, LICZNIK)
    obecny = {}
    if os.path.exists(sc):
        with open(sc, encoding='utf-8') as f:
            obecny = json.load(f)
    rr = obecny.setdefault('rundy', {})
    rr[i] = max(rr.get(i, 0), liczniki_rund().get(i, 0)) + 1
    obecny['zasada'] = f'ECHO-280: maks. {MAX_RUND} rundy na zdjecie, po przekroczeniu STOP; kod nie ma sciezki zerowania'
    with open(sc, 'w', encoding='utf-8') as f:
        json.dump(obecny, f, ensure_ascii=False, indent=1)
        f.write('\n')
    return rr[i]


def stan_p0(z, przyjeta, rundy, argv):
    """Stan klatki wg dry-runu i --generuj: lista powodow odmowy (pusta = gotowa do platnej generacji)."""
    pw = []
    if rundy.get(z['id'], 0) >= max_rund(z['id']):
        pw.append(f'STOP: wyczerpane {max_rund(z["id"])}/{max_rund(z["id"])} rund na zdjecie (ECHO-280)')
    for x in z['zal']:
        i = x[4:]
        if i not in przyjeta:
            pw.append(f'czeka na przyjecie {i} (--przyjeta {i}=plik)')
    if z['warunek'] == 'UJ8-12' and z['id'] not in (argument(argv, '--po-edycji-lokalnej') or '').split(','):
        pw.append('warunek: najpierw edycja lokalna 0 USD (--po-edycji-lokalnej UJ8-12_START po jej niepowodzeniu)')
    if z['warunek'] == 'DU2' and z['id'] not in (argument(argv, '--potwierdz-du2') or '').split(','):
        pw.append('warunek DU-2: --potwierdz-du2 UJ9-10_START')
    return pw


def przyjete_zal(argv):
    out, i = {}, 0
    while i < len(argv):
        if argv[i] == '--przyjeta' and i + 1 < len(argv):
            k, _, v = argv[i + 1].partition('=')
            out[k] = v
            i += 1
        i += 1
    return out


def dry_run(argv):
    proby = []
    sys.addaudithook(lambda ev, a: proby.append(ev) if ev in ('socket.connect', 'socket.getaddrinfo', 'urllib.Request') else None)
    d, dp = buduj(), buduj_p0()
    bledy = kontrola(d) + kontrola_p0(dp)
    if '--zapisz' in argv:
        for sc, obj in ((JSON_OUT, d), (JSON_P0, dp)):
            with open(os.path.join(REPO, sc), 'w', encoding='utf-8') as f:
                json.dump(obj, f, ensure_ascii=False, indent=1)
                f.write('\n')
    else:
        for sc, obj in ((JSON_OUT, d), (JSON_P0, dp)):
            try:
                with open(os.path.join(REPO, sc), encoding='utf-8') as f:
                    if json.load(f) != json.loads(json.dumps(obj, ensure_ascii=False)):
                        bledy.append(f'{sc} nieaktualny (uruchom z --zapisz)')
            except FileNotFoundError:
                bledy.append(f'brak {sc}')
    tylko = [x for x in (argument(argv, '--tylko') or '').split(',') if x]
    pacz = (argument(argv, '--paczka') or '').upper()
    wyb = [z for z in dp['zlecenia'] if (not tylko or z['id'] in tylko) and (not pacz or z['paczka'] == pacz)]
    if tylko and len({z['id'] for z in wyb}) != len(set(tylko)):
        bledy.append(f'nieznane ID w --tylko: {sorted(set(tylko) - {z["id"] for z in wyb})}')
    przyjeta, rundy = przyjete_zal(argv), liczniki_rund()
    print(f'DRY-RUN (bez --generuj): nic nie wyslano, 0 USD. Zrodlo promptow: {P0_PROMPTY}; kolejnosc paczek: {", ".join(KOLEJKA_PACZEK)}')
    for z in sorted(wyb, key=lambda x: (KOLEJKA_PACZEK.index(x['paczka']), x['kolejnosc'])):
        pw = stan_p0(z, przyjeta, rundy, argv)
        print(f"  {z['paczka']} {z['id']:<16} wej={z['wejsc']:>2} slow={z['slowa']:>4} koszt={z['koszt_usd'][MODEL]:.3f} USD "
              f"rundy={rundy.get(z['id'], 0)}/{max_rund(z['id'])} " + ('; '.join(pw) if pw else 'gotowa do platnej generacji'))
    sl = [z['slowa'] for z in wyb]
    mx = max(wyb, key=lambda z: z['slowa']) if wyb else None
    print(f'Klatek P0: {len(wyb)}; slowa promptow: min {min(sl) if sl else 0}, srednio {sum(sl) // max(len(sl), 1)}, '
          f'maks {mx["slowa"] if mx else 0} ({mx["id"] if mx else "-"}), limit {LIMIT_SLOW}; powyzej 600 slow: '
          f'{len([s for s in sl if s > 600])}')
    for pc in KOLEJKA_PACZEK:
        sp = [z for z in wyb if z['paczka'] == pc]
        if sp:
            print(f'  paczka {pc}: {len(sp)} klatek, szacunek 1 rundy {sum(z["koszt_usd"][MODEL] for z in sp):.3f} USD')
    suma = sum(z['koszt_usd'][MODEL] for z in wyb)
    _, wydane = rejestr()
    print(f'Model {MODEL} ({MODELE[MODEL]["model"]}); szacunek 1 rundy wybranych: {suma:.3f} USD (maks. {MAX_RUND} rundy: '
          f'{suma * MAX_RUND:.3f} USD); cena: {MODELE[MODEL]["cena_zrodlo"]}')
    print(f'Rejestr wydatkow: {wydane:.3f} USD; limit laczny: BRAK (ECHO-280; koszt nadal zapisywany w rejestrze)')
    print(f'ECHO-259 (komplet referencji): {"zdjeta " + str(ECHO_259_KOMPLET_REFERENCJI) if ECHO_259_KOMPLET_REFERENCJI else "generacja wstrzymana"}')
    gr = [x for x in d['zlecenia'] if x['klatka'] not in p0_ids()]
    print(f'Wiersze G poza P0 (bez zmian, nieobjete zleceniem): {len(gr)} z {len(d["zlecenia"])}')
    print(f'Bledy kompletnosci: {len(bledy)}')
    for b in bledy:
        print('  BLAD', b)
    print(f'Zadania sieciowe: {len(proby)}')
    return 0 if not bledy and not proby else 1


def generuj(argv):
    """Sciezka PLATNA. Nie uruchamiac bez zlecenia operatora platnego. Bez limitu USD (ECHO-280), z licznikiem rund."""
    if (argument(argv, '--fix-z') or '').upper() != 'G':
        print('ODMOWA: --generuj wymaga --fix-z G (zrodlo FIX: sekcja G). Nic nie wyslano.')
        return 2
    if not MODELE[MODEL]['generuj']:
        print(f'ODMOWA: model {MODEL} nie generuje w tym temacie (ECHO-258 pkt 3: wylacznie 5.5). Nic nie wyslano.')
        return 2
    tylko = [x for x in (argument(argv, '--tylko') or '').split(',') if x]
    pacz = (argument(argv, '--paczka') or '').upper()
    if not tylko and pacz not in KOLEJKA_PACZEK:
        print('ODMOWA: --generuj wymaga --paczka A|B|C|D|E albo --tylko ID[,ID]. Nic nie wyslano.')
        return 2
    lim = None
    if argument(argv, '--limit-usd') is not None:   # opcjonalny, jako zabezpieczenie jednego wywolania (nie limit z ECHO-254)
        try:
            lim = float(argument(argv, '--limit-usd'))
        except ValueError:
            print('ODMOWA: --limit-usd musi byc liczba. Nic nie wyslano.')
            return 2
    dp, d = buduj_p0(), buduj()
    wszystkie = {z['id']: z for z in dp['zlecenia']}
    if tylko and any(x not in wszystkie for x in tylko):
        print('ODMOWA: nieznane ID w --tylko (format np. UJ8-02_START). Nic nie wyslano.')
        return 2
    przyjeta, rundy = przyjete_zal(argv), liczniki_rund()
    rj, wydane = rejestr()
    if tylko:
        wyb = [wszystkie[x] for x in dict.fromkeys(tylko)]
        stop = [f'{z["id"]} ({rundy.get(z["id"], 0)}/{max_rund(z["id"])})' for z in wyb if rundy.get(z['id'], 0) >= max_rund(z['id'])]
        if stop:
            print(f'STOP (ECHO-280): wyczerpane rundy: {", ".join(stop)}. Nic nie wyslano.')
            return 4
        pw = [f'{z["id"]}: {"; ".join(stan_p0(z, przyjeta, rundy, argv))}' for z in wyb if stan_p0(z, przyjeta, rundy, argv)]
        if pw:
            print(f'ODMOWA: {" | ".join(pw)}. Nic nie wyslano.')
            return 2
    else:   # cala paczka: klatki gotowe; zalezne bez przyjetego wejscia, warunkowe i juz wygenerowane tej rundy pomijamy
        zrobione = {w.get('id') for w in rj.get('wpisy', []) if w.get('temat') == TEMAT_P0 and w.get('status', 'ok') == 'ok'}
        wyb, pomin = [], []
        for z in sorted((z for z in dp['zlecenia'] if z['paczka'] == pacz), key=lambda x: x['kolejnosc']):
            if z['id'] in zrobione:
                pomin.append(f'{z["id"]} (juz wygenerowana w tej serii: kolejna runda tylko przez --tylko)')
            elif stan_p0(z, przyjeta, rundy, argv):
                pomin.append(f'{z["id"]} ({"; ".join(stan_p0(z, przyjeta, rundy, argv))})')
            else:
                wyb.append(z)
        for x in pomin:
            print('POMINIETA:', x)
        if not wyb:
            print('Brak klatek do wygenerowania w tej paczce. Nic nie wyslano.')
            return 0
    dlugie = [f"{z['id']} ({z['slowa']} slow)" for z in wyb if z['za_dlugi']]
    if dlugie:
        print(f'ODMOWA: prompt dluzszy niz limit {LIMIT_SLOW} slow: {", ".join(dlugie)}. Nic nie wyslano.')
        return 2
    bledy = kontrola(d) + kontrola_p0(dp)
    if bledy:
        print(f'ODMOWA: zlecenia niekompletne ({len(bledy)} bledow; uruchom dry-run). Nic nie wyslano.')
        return 2
    sys.path.insert(0, os.path.join(REPO, 'media', 'E01_wspolne'))
    import bramka_kontynuacji as BK   # ECHO-388: START z referencji tylko przy zmianie sceny/widoku (wpis lub parametr)
    zm = BK.argument_zmiany(argv)
    pk = [p for z in wyb for p in BK.start_zlecenia(z['id'], zm)[0]]
    if pk:
        print('ODMOWA (ECHO-388): ' + ' | '.join(pk) + '. Nic nie wyslano.')
        return 2
    BK.zapisz_wyjatki([w for z in wyb for w in [BK.start_zlecenia(z['id'], zm)[1]] if w])
    if not ECHO_259_KOMPLET_REFERENCJI:
        a, n, _ = ECHO_259_ZRODLO
        print(f'ODMOWA: ECHO-259 ({a}:{n}): generacja czeka na zatwierdzenie kompletu referencji. Nic nie wyslano.')
        return 2
    wejscia_zal = {}
    for z in wyb:
        for x in z['zal']:
            p = przyjeta[x[4:]]
            if not os.path.isfile(os.path.join(REPO, p)):
                print(f'ODMOWA: --przyjeta {x[4:]}={p}: plik nie istnieje. Nic nie wyslano.')
                return 2
            wejscia_zal[x] = {'plik': p, 'sha256': sha256(p)}
    suma = round(sum(z['koszt_usd'][MODEL] for z in wyb), 6)
    if lim is not None and suma > lim + 1e-9:
        print(f'ODMOWA: szacunek {suma:.3f} USD > --limit-usd {lim}. Nic nie wyslano.')
        return 3
    print(f'Rejestr przed: {wydane:.3f} USD; ta seria: {suma:.3f} USD (bez limitu lacznego, ECHO-280); klatek {len(wyb)}')
    wyj = os.path.join(REPO, WYNIKI_P0)
    import base64, time, urllib.request   # dopiero tu: siec tylko w sciezce platnej
    os.makedirs(wyj, exist_ok=True)
    for z in wyb:
        r_ = liczniki_rund().get(z['id'], 0)
        if r_ >= max_rund(z['id']):   # powtorne sprawdzenie tuz przed wyslaniem
            print(f'STOP (ECHO-280): {z["id"]} wyczerpane {r_}/{max_rund(z["id"])} rund.')
            return 4
        nazwa = f'{z["id"]}_{MODEL}_r{r_ + 1}.png'
        out = os.path.join(wyj, nazwa)
        if os.path.exists(out):
            print(f'ODMOWA: plik {nazwa} juz istnieje (nigdy nie nadpisuje). Przerwano.')
            return 2
        img = []
        _zl, _rf = [wejscia_zal[x] for x in z['zal']], [r for r in z['referencje']]
        for o in (_zl + _rf if z.get('zal_pierwsze') else _rf + _zl):
            mime = 'png' if o['plik'].endswith('.png') else 'jpeg'
            with open(os.path.join(REPO, o['plik']), 'rb') as f:
                img.append(f'data:image/{mime};base64,' + base64.b64encode(f.read()).decode())
        body = {'model': MODELE[MODEL]['model'], 'prompt': z['prompt'], 'size': z['size'], 'response_format': 'b64_json',
                'watermark': False, 'output_format': 'png', 'image': img}
        req = urllib.request.Request(MODELE[MODEL]['endpoint'], data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json', 'Authorization': AUTH})
        runda = licznik_zapisz(z['id'])   # licznik rosnie przed wyslaniem; nie ma sciezki zmniejszajacej
        try:   # jedna proba na klatke; blad przerywa serie, bez ponawiania
            r = json.loads(urllib.request.urlopen(req, timeout=300).read())
            dane = base64.b64decode(r['data'][0]['b64_json'])
        except Exception as e:
            info = e.read().decode('utf-8', 'replace')[:400] if hasattr(e, 'read') else ''
            print(f'PRZERWANO SERIE na {z["id"]}: {type(e).__name__} {getattr(e, "code", "")} {info}')
            rj.setdefault('wpisy', []).append({'id': z['id'], 'model': MODELE[MODEL]['model'], 'pilot': False, 'temat': TEMAT_P0,
                                               'tryb': 'przejecie', 'status': 'blad', 'runda': runda,
                                               'blad': f'{type(e).__name__} {getattr(e, "code", "")}'.strip(),
                                               'czas': time.strftime('%Y-%m-%d %H:%M:%S'), 'usd': 0.0, 'plik': None,
                                               'uwaga': 'koszt nieznany; 0 USD w sumie rejestru, do sprawdzenia w panelu'})
            with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
                json.dump(rj, f, ensure_ascii=False, indent=1)
                f.write('\n')
            return 5
        with open(out, 'xb') as f:   # 'x': nigdy nie nadpisuje
            f.write(dane)
        rel = os.path.relpath(out, REPO)
        rj.setdefault('wpisy', []).append({'id': z['id'], 'model': MODELE[MODEL]['model'], 'pilot': False, 'temat': TEMAT_P0,
                                           'tryb': 'przejecie', 'status': 'ok', 'runda': runda, 'paczka': z['paczka'],
                                           'sha256': sha256(rel), 'czas': time.strftime('%Y-%m-%d %H:%M:%S'),
                                           'usd': z['koszt_usd'][MODEL], 'plik': rel})
        with open(os.path.join(REPO, REJESTR), 'w', encoding='utf-8') as f:
            json.dump(rj, f, ensure_ascii=False, indent=1)
            f.write('\n')
        print(rel, sha256(rel), f'runda {runda}/{max_rund(z["id"])}')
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
        sys.exit(utworz_pochodne() if '--pochodne' in a else generuj(a) if '--generuj' in a else dry_run(a))
    except ValueError as e:
        print(f'ODMOWA: {e}. Nic nie wyslano.')
        sys.exit(2)
