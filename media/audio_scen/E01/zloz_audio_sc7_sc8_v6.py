#!/usr/bin/env python3
"""AUDIO sc. 7-8 runda 6 (ocena r3/r4, ECHO-206) - sc. 7 _v6 = v5 z jedna zmiana: muzyka kuchni startuje 4,0 s PRZED
cieciem lab->kuchnia (wejscie 1,0 s), pod wybrzmieniem ostatniej nuty laboratorium - usuwa luke < -60 LUFS w 92-95,9 s.
Ciecie w pliku kuchni wypada w dolinie 3,5-4,5 s (przed fraza 4,59 s). Muzyka kuchni wydluzona do konca sceny jak v4/v5
(skok wstecz liczony na nowo dla dluzszego odcinka). Mowa, tla, efekty, poziomy bez zmian.
Uruchamiac: python3 -I media/audio_scen/E01/zloz_audio_sc7_sc8_v6.py 7
--- opis z v5: ---
AUDIO sc. 7-8 runda 5 (ECHO-212) - sc. 7 _v5 = v4 z jedna zmiana: glos malej Agi = wariant A (ECHO-212, zastepuje ECHO-211;
Mithi, MIl0Flub6Sc9KSkX2A42): P2-015 = E01-P2-015_v2.mp3, P2-017 = nowe nagranie tym glosem (_v7). Reszta jak v4.
Uruchamiac: python3 -I media/audio_scen/E01/zloz_audio_sc7_sc8_v5.py 7
--- opis z v4: ---
AUDIO sc. 7-8 runda 4 (ECHO-206/209) - sc. 7 _v4 = v3 z trzema zmianami:
(1) ECHO-206: muzyka kuchni do samego konca sceny - jedno powtorzenie odcinka pliku (skok wstecz w dolinie frazy, przenikanie mocy 2 s),
    zanik dopiero na ostatniej sekundzie; poziomy jak dotad;
(2) ECHO-209: P2-009 bez "Wiem." - wyciecie z istniejacego nagrania (od 0,88 s pliku, w ciszy, wejscie 20 ms);
(3) ECHO-209: P2-011 "Bede na osma. Dobranoc." - nowe nagranie glosem Very (E01-P2-011_v3.mp3).
Sc. 8 bez zmian (v3). Uruchamiac: python3 -I media/audio_scen/E01/zloz_audio_sc7_sc8_v4.py 7
--- opis z v3: ---
AUDIO sc. 7-8 runda 3 (ECHO-206/207/208) - _v3 = v2 z trzema zmianami:
(1) ECHO-207: mala Aga (P2-015, P2-017) nowym glosem dziecka (biblioteka, voice_id VOGEEZj2Kly5dP9LrQy8), pliki _v3/_v4;
(2) ECHO-206: sc. 7 tylko wariant A (muzyka na calej dlugosci, kuchnia od ciecia 95,917 s); wariant B v2 w odrzucone/;
(3) ECHO-208: S06-006 wariant literowany "E-es-a" (E01-S06-006_v4.mp3). Os ujec, reszta kwestii, efekty, tla i poziomy bez zmian.
--- opis z v2: ---
ZERO-E01-AUDIO-016 runda 2 (poprawki po audycie FAIL, AUDYT_PELNE_AUDIO_sc7_sc8_runda1.md): pelne audio scen 7 i 8 - _v2.
Zmiany wzgledem v1 (punkty audytu): P1/P2 mowa ustawiana na STEREO (kwestia mono -23,5 LUFS = -20,5 LUFS po rozlozeniu na
dwa kanaly), wzmocnienie liczone na samym odcinku mowy (bez ciszy), szczyt kwestii <= -1,2 dBTP bez limitera; P3 tlo = wzorzec
sc. 6 (v5 = tlo v4) mierzony na stereo, efekty -3 dB (tyle co mowa); P4 UJ8-16 1:1; P5 lyzka tylko w pauzach (maska mowy);
P6 muzyka sc. 7 TYMCZASOWA, dwa warianty (A: kuchnia nowy plik TM-02 w.2, B: kuchnia bez muzyki), zmiana na cieciu
laboratorium->kuchnia; P7 tla lab/kuchni HPF 250/300 Hz rzad 6; P10 P2-001 i S06-006 nagrane fonetycznie (_v3);
P11 krzeslo obrotowe i lyzka UJ8-20 z limitem szczytu, P2-016 zanik konca 80 ms.
--- opis z v1: ---
ZERO-E01-AUDIO-016 runda 1 (ECHO-205): pelne audio scen 7 (dawny P2, UJ8) i 8 (dawna S6, UJ9) - bez obrazu.
Audio budowane PRZED wideo: przyszle klipy beda montowane wg osi z tego skryptu (in/out kazdego ujecia w klipie).

Zasady (zrodla w raporcie docs/produkcja/audio/PELNE_AUDIO_sc7_sc8_runda1.md):
- ujecia i czasy w klipach z kart (KARTY_UJEC_P2.md, KARTY_UJEC_scena6.md, sek. A0.3 + sek. 4); ciecia na pelnych klatkach 24 kl/s;
- dzwiek kwestii startuje w chwili otwarcia ust (start okna z karty), tempo 1,0, bez przyspieszania (ECHO-153/180);
- przerwy kwestia->odpowiedz <= 1 s skracane WYLACZNIE przez przyciecie ciszy/zapasu klipow (wzorzec sc. 5 v7, ECHO-172/176);
  ujecia akcji i przejsc 1:1 jak w karcie;
- mowa: kazda kwestia -20,5 LUFS (BS.1770 na pliku kwestii), korekty zamierzone (cicho) zapisane w KW; HPF 70 Hz; bez limitera;
- muzyka: wzgledem pliku muzyki -18,8 dB przed/po dialogu, -23,3 dB pod dialogiem (wzorzec sc. 5, ECHO-173/184), rampy 0,5 s;
- tlo: petla z przenikaniem, -57 LUFS (jak tlo sceny 6 v4/v5: -45 LUFS -12 dB), wiec "cichy szum";
- bez limitera i normalizacji na mixie; TP sprawdzane pomiarem (pomiar_audio_sc7_sc8_v1.py).
Uruchamiac z katalogu repozytorium: python3 -I media/audio_scen/E01/zloz_audio_sc7_sc8_v1.py [7|8]
(opis wyniku v1 - v2 ponizej)"""
import json, os, subprocess, sys, tempfile
import numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wspolne_audio as W

SR = W.SR; FPS = 24
OUT = 'media/audio_scen/E01/'
E = 'media/elevenlabs_nowe/E01/'; N3 = OUT + 'nagrania/'; HIST = 'media/elevenlabs_historia/'
FX = OUT + 'sfx/'; E2 = 'media/elevenlabs_nowe/efekty/'; F5 = 'media/elevenlabs_nowe/efekty_S5/'; S6SFX = 'media/scena5/montaz/sfx/'
TLA = 'media/elevenlabs_projekt/tla/'
MOWA_LUFS = -20.5                  # cel na pliku STEREO (wzorzec sc. 5 v7, ebur128 stereo)
STEREO_DB = 10 * np.log10(2)       # kwestia mono na obu kanalach = +3,01 LU
MOWA_MONO = MOWA_LUFS - STEREO_DB  # -23,5 LUFS kwestii mono (liczone na odcinku mowy)
EF_DB = -STEREO_DB                 # P3: efekty w dol o tyle co mowa (v1 ustawiane na mono)
MUZ_POZA = -18.8; MUZ_POD = -23.3   # dB wzgledem pliku muzyki (wzorzec sc. 5: -18,84 / -23,19; ECHO-173: 30 % = 50 % - 4,5 dB)
TLO_LUFS = -57.0   # punkt wyjscia (jak tlo sc. 6 v4); ostatecznie tlo ustawiane na mediane M = TLO_M_MED
TLO_M_MED_STEREO = -61.8  # wzorzec: tlo sc. 6 v5 (= tlo v4, SCENA6_v4_bez_muzyki.mp4) stereo, mediana M blokow ciszy
                          # (pomiar_audio_sc7_sc8_v2.py, ta sama funkcja co dla sc. 7/8; mono pomocniczo -64,8)
TLO_M_MED = TLO_M_MED_STEREO - STEREO_DB  # stem tla mono przed rozlozeniem na dwa kanaly
TP_KWESTII = -1.2  # zlecenie r2: TP <= -1 dBTP bez limitera; zapas 0,2 dB; kwestia, ktora sie nie miesci - zgloszona w osi
TMP = tempfile.mkdtemp(prefix='a016v6_')

# ------------------------------------------------------------------------------------------------------------------
# SCENA 7: ujecia (ujecie, dlugosc klipu z karty [s], in [s w klipie], out [s w klipie]) - zaokraglane do klatek
# Przyciete tylko: zapas przed/po kwestii w parach dialogowych (A0.2 karty: 08->09->10, 12->13, 16->17, 21->22->23, 25->26)
# oraz 04->05/06 (wymiana zdan, ECHO-172) i koncowka UJ8-10 (cisza po kwestii przed ujeciem akcji UJ8-11). Reszta 1:1.
S7_UJ = [('UJ8-01', 4, 0.0, 4.0), ('UJ8-02', 4, 0.0, 4.0), ('UJ8-03', 14, 0.0, 12.125), ('UJ8-04', 10, 0.0, 8.8),
         ('UJ8-05/06', 7, 1.0, 7.0), ('UJ8-07', 5, 0.0, 5.0), ('UJ8-08', 5, 0.0, 3.75), ('UJ8-09', 5, 0.9, 2.1),
         ('UJ8-10', 11, 1.1, 8.0), ('UJ8-11', 4, 0.0, 4.0), ('UJ8-12', 6, 0.0, 4.35), ('UJ8-13', 6, 1.1, 6.0),
         ('UJ8-14', 4, 0.0, 4.0), ('UJ8-15', 5, 0.0, 5.0), ('UJ8-16', 7, 0.0, 7.0), ('UJ8-17', 7, 1.1, 7.0),
         ('UJ8-18', 5, 0.0, 5.0), ('UJ8-19', 4, 0.0, 4.0), ('UJ8-20', 4, 0.0, 4.0), ('UJ8-21', 6, 0.0, 4.9),
         ('UJ8-22', 6, 1.0, 4.7), ('UJ8-23', 7, 1.0, 7.0), ('UJ8-24', 4, 0.0, 4.0), ('UJ8-25', 7, 0.0, 5.15),
         ('UJ8-26', 5, 0.9, 5.0), ('UJ8-27', 5, 0.0, 5.0), ('UJ8-28', 7, 0.0, 7.0), ('UJ8-29', 4, 0.0, 4.0),
         ('UJ8-30', 4, 0.0, 4.0)]
# Kwestie: id, postac, plik, ujecie, start okna ust w klipie [s] (A0.3 karty), (wyciecie z pliku od, do) albo None,
#          korekta zamierzona [dB], status (None = gotowa; tekst = TYMCZASOWA + powod), tekst scenariusza
P2_017_V5 = 'E01-P2-017_v7.mp3'   # runda 5: glos A, proba v7 (v5/v6 = glos C Piku, nagrane przed ECHO-212, nieuzyte)
TD = 'TYMCZASOWA: glos Dabrowskiego P2 (Matt) - decyzja 8 (odsluch porownawczy ze sc. 5)'
S7_KW = [
    ('E01-P2-001', 'VERA', N3 + 'E01-P2-001_v3.mp3', 'UJ8-03', 1.50, None, 0, None,   # P10: "iks igrek", "iks iks" (proba 1)
     'Tu jest problem. Wektor przy tej sekwencji nie jest wystarczająco selektywny -- zadziała na XY, ale też na część XX z anomalią chromosomową.'),
    ('E01-P2-002', 'DABROWSKI', E + 'E01-P2-002.mp3', 'UJ8-04', 2.00, None, 0, TD, 'Masz rację. Diabeł tkwi w wariancie rs1799945.'),
    ('E01-P2-003', 'VERA', E + 'E01-P2-003.mp3', 'UJ8-05/06', 1.50, None, 0, None, 'Właśnie. Więc musimy --'),
    ('E01-P2-004', 'DABROWSKI', E + 'E01-P2-004.mp3', 'UJ8-05/06', 3.30, None, 0, TD, '-- wbudować drugi filtr. Tak.'),
    ('E01-P2-005', 'DABROWSKI', E + 'E01-P2-005_v2.mp3', 'UJ8-08', 1.50, None, 0, TD, 'Wiesz, co jest w tym niezwykłe?'),
    ('E01-P2-006', 'VERA', E + 'E01-P2-006_v2.mp3', 'UJ8-09', 1.30, None, 0, None, 'Co?'),
    ('E01-P2-007', 'DABROWSKI', E + 'E01-P2-007.mp3', 'UJ8-10', 1.50, None, 0, TD,
     'Że zaczęłaś ten projekt jako doktorantka i teraz ty wyjaśniasz mi rzeczy, których ja nie widziałem.'),
    ('E01-P2-008', 'VERA', N3 + 'E01-P2-008_v3.mp3', 'UJ8-12', 1.50, None, -1.5, None, 'Pracowałam nad tym od wielu lat.'),  # (cicho)
    ('E01-P2-009', 'DABROWSKI', E + 'E01-P2-009.mp3', 'UJ8-13', 1.50, (0.88, 2.24), 0, TD, 'Dlatego mówię.'),   # ECHO-209: bez "Wiem." (cisza 0,63-0,95 s pliku)
    ('E01-P2-010', 'DABROWSKI', E + 'E01-P2-010.mp3', 'UJ8-16', 1.30, None, 0, TD, 'Jest późno. Jutro o ósmej mamy radę wydziału.'),
    ('E01-P2-011', 'VERA', E + 'E01-P2-011_v3.mp3', 'UJ8-17', 1.50, None, 0, None, 'Będę na ósmą. Dobranoc.'),   # ECHO-209: nowe nagranie
    ('E01-P2-012', 'DABROWSKI', N3 + 'E01-P2-012_v3.mp3', 'UJ8-21', 1.30, None, 0, TD, 'Vera -- gdzie jest wydruk z serii trzeciej?'),
    ('E01-P2-013', 'VERA', E + 'E01-P2-013_v2.mp3', 'UJ8-22', 1.50, None, 0, None, 'Na twoim biurku, pod czerwonym segregatorem.'),
    ('E01-P2-014', 'DABROWSKI', E + 'E01-P2-014.mp3', 'UJ8-23', 1.50, None, 0, TD, 'Pod czerwonym. (wstaje, idzie) Już widzę.'),
    ('E01-P2-015', 'AGA', E + 'E01-P2-015_v2.mp3', 'UJ8-25', 1.50, None, 0,   # ECHO-212: glos A (Mithi) wybrany przez wlasciciela
     'TYMCZASOWA (jezyk): glos dziecka wg ECHO-207; jezyk PL zamiast NO - decyzja 7 otwarta', 'Mamma! Pappa powiedział, że możemy jutro do parku!'),
    ('E01-P2-016', 'VERA', E + 'E01-P2-016.mp3', 'UJ8-26', 1.30, 'zanik', 0,   # P11: mowa do ostatniej ramki -> zanik 80 ms
     'TYMCZASOWA: wariant norweski (scenariusz: po norwesku) - decyzja 7', 'Powiedział? To znaczy, że idziemy.'),
    ('E01-P2-017', 'AGA', E + P2_017_V5, 'UJ8-27', 1.50, None, 0,   # ECHO-212: nowe nagranie glosem A (Mithi)
     None, 'Pappaaaaa. Jutro park?'),
    ('E01-P2-018', 'DABROWSKI', E + 'E01-P2-018.mp3', 'UJ8-28', 2.30, None, 0, TD, 'Jutro park. Obiecuję.'),
]
# Pary dialogowe z wymogiem <= 1,0 s (A0.2 karty + 04->05 wymiana zdan); pozostale przerwy = akcja zapisana w scenariuszu
# Wyjatki od <= 1 s: przerwa wypelniona akcja (ECHO-176; zlecenie r2 P4: UJ8-16 1:1 "stuka stosem i bierze go")
S7_WYJATKI = {('E01-P2-010', 'E01-P2-011'): 'UJ8-16 1:1 (4,7-7,0 s: stuka stosem o blat i bierze go w obie rece) - akcja, ECHO-176'}
S7_PARY = [('E01-P2-002', 'E01-P2-003'), ('E01-P2-003', 'E01-P2-004'), ('E01-P2-005', 'E01-P2-006'), ('E01-P2-006', 'E01-P2-007'),
           ('E01-P2-008', 'E01-P2-009'), ('E01-P2-010', 'E01-P2-011'), ('E01-P2-012', 'E01-P2-013'),
           ('E01-P2-013', 'E01-P2-014'), ('E01-P2-015', 'E01-P2-016')]
# Efekty: opis, plik, (wyciecie od, do), ujecie, moment w klipie [s] (= poczatek uderzenia efektu), ('lufs'|'peak', wartosc),
#         filtr ('lp3k' = za sciana) albo None, zanik konca [s], status
S7_EF = [
    ('kreda: strzalka Marka', FX + 'P2_kreda_pisanie_tablica_v1.mp3', (0.0, 0.9), 'UJ8-02', 0.3, ('lufs', -38), None, 0.08, None),
    ('kreda: znak poprawki Very', FX + 'P2_kreda_pisanie_tablica_v1.mp3', (0.0, 0.9), 'UJ8-02', 1.85, ('lufs', -40), None, 0.08, None),
    ('kreda: krotkie stukniecie', FX + 'P2_kreda_pisanie_tablica_v1.mp3', (2.0, 2.4), 'UJ8-02', 2.6, ('peak', -30), None, 0.05, None),
    ('kreda odlozona na polke (2x)', FX + 'P2_kreda_odlozenie_polka_v1.mp3', (0.0, 0.62), 'UJ8-07', 0.2, ('peak', -30), None, 0.05, None),
    ('krzeslo drewniane: Vera siada', F5 + 'S5_krzeslo_drewniane_siadanie_v1.mp3', None, 'UJ8-07', 1.3, ('peak', -28), None, 0.1, None),
    ('krzeslo drewniane: Marek siada', F5 + 'S5_krzeslo_drewniane_siadanie_v2.mp3', None, 'UJ8-07', 2.4, ('peak', -29), None, 0.1, None),
    ('krzeslo drewniane: Marek wstaje', F5 + 'S5_krzeslo_drewniane_szuranie_v2.mp3', None, 'UJ8-15', 0.9, ('peak', -30), None, 0.1, None),
    ('kartki zgarniane z blatu', E2 + 'S2_teczka_papiery.mp3', (0.6, 2.2), 'UJ8-15', 3.6, ('peak', -32), None, 0.2, None),
    ('kartki skladane w stos', E2 + 'S2_teczka_papiery.mp3', (0.6, 1.6), 'UJ8-16', 0.1, ('peak', -36), None, 0.2, None),
    ('stos kartek stukniety o blat', FX + 'P2_kartki_stos_stukniecie_v1.mp3', (0.0, 0.45), 'UJ8-16', 4.7, ('peak', -28), None, 0.08, None),
    ('stos kartek brany w obie rece (P4: UJ8-16 1:1)', E2 + 'S2_teczka_papiery.mp3', (0.6, 1.3), 'UJ8-16', 5.6, ('peak', -38), None, 0.15, None),
    ('krzeslo drewniane: Vera wstaje', F5 + 'S5_krzeslo_drewniane_szuranie_v1.mp3', None, 'UJ8-17', 3.5, ('peak', -31), None, 0.1, None),
    ('klamka i otwarcie drzwi', E2 + 'S2_drzwi_otwarcie.mp3', None, 'UJ8-18', 0.8, ('peak', -28), None, 0.2, None),
    ('zamkniecie drzwi', E2 + 'S2_drzwi_zamkniecie.mp3', None, 'UJ8-18', 2.7, ('peak', -25), None, 0.3, None),
    ('lyzka drewniana w garnku', FX + 'P2_lyzka_drewniana_garnek_v1.mp3', (0.0, 4.2), 'UJ8-20', 0.0, ('lufs', -42, -27), None, 0.4, None),
    ('kartka przewrocona', E2 + 'S2_teczka_papiery.mp3', (0.6, 1.3), 'UJ8-20', 2.5, ('peak', -36), None, 0.15, None),
    ('lyzka w garnku (tylko w pauzach P2-012/013/014)', FX + 'P2_lyzka_drewniana_garnek_v1.mp3', (1.0, 4.9), 'UJ8-22', 1.0, ('lufs', -48, -30), None, 0.4, None),
    ('lyzka w garnku (tlo, tylko w pauzach)', FX + 'P2_lyzka_drewniana_garnek_v1.mp3', (1.5, 5.5), 'UJ8-23', 2.9, ('lufs', -48, -30), None, 0.5, None),
    ('kartki odlozone na stol', E2 + 'S2_teczka_papiery.mp3', (0.6, 1.4), 'UJ8-23', 3.6, ('peak', -34), None, 0.15, None),
    ('krzeslo odsuniete (wstaje)', F5 + 'S5_krzeslo_drewniane_szuranie_v2.mp3', None, 'UJ8-23', 3.9, ('peak', -30), None, 0.1, None),
    ('bieg dziecka do kuchni', FX + 'P2_bieg_dziecka_v1.mp3', None, 'UJ8-24', 0.4, ('peak', -30), None, 0.2,
     'TYMCZASOWY: mala Aga (decyzja 6-7)'),
    ('bieg dziecka do taty', FX + 'P2_bieg_dziecka_v1.mp3', (0.0, 1.2), 'UJ8-27', 0.3, ('peak', -32), None, 0.2,
     'TYMCZASOWY: mala Aga (decyzja 6-7)'),
    ('wydruk polozony na stole', F5 + 'S5_zeszyt_na_blat_v2.mp3', None, 'UJ8-27', 2.1, ('peak', -30), None, 0.1, None),
    ('szelest ubran: podnosi Age', S6SFX + 'S6_kurtka_szelest_v1.mp3', None, 'UJ8-28', 0.4, ('lufs', -44), None, 0.2, None),
    ('smiech Agi', FX + 'P2_smiech_dziewczynki_v1.mp3', (0.0, 2.8), 'UJ8-28', 4.25, ('lufs', -30), None, 0.3,
     'TYMCZASOWY: glos malej Agi (decyzja 7)'),
    ('smiech Agi cichnie', FX + 'P2_smiech_dziewczynki_v1.mp3', (2.5, 4.0), 'UJ8-29', 0.0, ('lufs', -36), None, 1.0,
     'TYMCZASOWY: glos malej Agi (decyzja 7)'),
]
# Tla: plik, odcinek petli (od, do) w pliku, od ujecia (moment w klipie) do ujecia (moment), LUFS, wejscie, zejscie [s], filtr
S7_TLA = [
    ('laboratorium UW (cicha sala, wentylacja; ta sama uczelnia co gabinet sc. 5)', TLA + 'S3_tlo_gabinet_2026-11-27T12-35-42.mp3',
     (0.5, 29.0), ('UJ8-01', 0.0), ('UJ8-19', 4.0), TLO_LUFS, 1.0, 0.5, 'hp250o6'),   # P7: bez pasma wentylacji < 200 Hz   # UJ8-19: ostatnie 0,5 s sala cichnie
    ('kuchnia (garnek na kuchence, cisza mieszkania)', FX + 'P2_kuchnia_tlo_garnek_v1.mp3', (0.5, 19.5), ('UJ8-20', 0.0),
     ('UJ8-30', 4.0), TLO_LUFS, 0.05, 1.5, 'hp300o6'),   # P7: bez garbu 180-260 Hz                                 # UJ8-30: kuchnia cichnie, ok. 1 s ciszy
    ('zabawa dziecka w pokoju (za sciana)', FX + 'P2_zabawa_dziecka_pokoj_v1.mp3', (0.0, 11.5), ('UJ8-20', 0.0),
     ('UJ8-24', 0.6), -52.0, 0.05, 0.6, 'hp250o6+lp3k'),                                     # cichnie, gdy Aga wybiega (UJ8-24)
]
S7_MUZ = 'media/muzyka/E01/E01_M_scena07_TM02w2_przeszlosc_v2.mp3'           # laboratorium
S7_MUZ_KUCHNIA = 'media/muzyka/E01/E01_M_scena07_TM02w2_kuchnia_v1.mp3'     # wariant A: kuchnia (nowy plik, runda 2)
S7_CIECIE = ('UJ8-20', 0.0)   # "Ciecie. Mieszkanie. Inny dzien." - zmiana muzyki na cieciu (P6)
MUZ_STATUS = 'wariant A (ECHO-206, Q35 = A): muzyka na calej dlugosci sceny, kuchnia od ciecia; wariant B odrzucony'

# ------------------------------------------------------------------------------------------------------------------
# SCENA 8 (dawna S6, T-9). Przyciete tylko: UJ9-09 koniec, UJ9-10 zapas, UJ9-11/12 zapas 1 s (karta: "zapas 1,0 s wyciety"),
# UJ9-11/12 koniec, UJ9-13 zapas (pary 09->10, 12->13); UJ9-16 w montazu 1 s ze srodka (karta). Reszta 1:1.
S8_UJ = [('UJ9-01', 4, 0.0, 4.0), ('UJ9-02', 8, 0.0, 8.0), ('UJ9-03', 7, 0.0, 7.0), ('UJ9-04', 5, 0.0, 5.0),
         ('UJ9-05', 9, 0.0, 9.0), ('UJ9-06', 11, 0.0, 11.0), ('UJ9-07', 6, 0.0, 6.0), ('UJ9-08', 5, 0.0, 5.0),
         ('UJ9-09', 4, 0.0, 2.4), ('UJ9-10', 8, 1.1, 8.0), ('UJ9-11/12', 7, 1.0, 5.6), ('UJ9-13', 6, 1.1, 6.0),
         ('UJ9-14', 6, 0.0, 6.0), ('UJ9-15', 4, 0.0, 4.0), ('UJ9-16', 4, 1.5, 2.5), ('UJ9-17', 4, 0.0, 4.0)]
S8_KW = [
    ('E01-S06-001', 'DYZURNA', N3 + 'E01-S06-001_v3.mp3', 'UJ9-02', 1.50, None, 0, None, 'Marta -- masz pilny na wewnętrznym. Numer trzy.'),
    ('E01-S06-002', 'MARTA', E + 'E01-S06-002_v2.mp3', 'UJ9-04', 1.50, None, 0, None, 'Kowalska, słucham.'),
    ('E01-S06-003', 'MARTA', E + 'E01-S06-003_v2.mp3', 'UJ9-06', 1.50, None, -1.5, None, 'Kiedy?'),  # cicho, do sluchawki
    ('E01-S06-004', 'MARTA', E + 'E01-S06-004.mp3', 'UJ9-07', 1.50, None, 0, None, 'Rozumiem. Przekażę dalej.'),
    ('E01-S06-005', 'TOMEK', HIST + '031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3', 'UJ9-09', 1.50, None, 0,
     'TYMCZASOWA: plik 031 (to samo wykonanie co w sc. 3) - decyzja 4', 'Co?'),
    # po "tez" ucity oddech (ok. -50 dBFS na koncu pliku, ocena dograń) -> plik do 6,07 s (dolina -62 dBFS), zanik 30 ms
    ('E01-S06-006', 'MARTA', E + 'E01-S06-006_v4.mp3', 'UJ9-10', 1.50, None, 0, None,   # ECHO-208 (Q36 = B): "E-es-a" (= nagrania/E01-S06-006_v3lit_proba1.mp3)
     'Ares IV milczy od czterdziestu ośmiu godzin. ESA nie ma kontaktu. Z Piotrem też.'),
    ('E01-S06-007', 'TOMEK', E + 'E01-S06-007.mp3', 'UJ9-11/12', 3.00, None, 0, None, 'Pewnie zakłócenia. Zdarzało się.'),
    ('E01-S06-008', 'MARTA', E + 'E01-S06-008.mp3', 'UJ9-13', 1.50, None, -1.5, None, 'Tak. Pewnie zakłócenia.'),  # bardzo spokojnie
]
S8_PARY = [('E01-S06-005', 'E01-S06-006'), ('E01-S06-007', 'E01-S06-008')]
BIURO = E2 + 'S2_tlo_biuro_bez_buczenia.mp3'
S8_EF = [
    ('dlugopis odlozony na blat', FX + 'S8_dlugopis_na_blat_v1.mp3', (0.3, 0.75), 'UJ9-03', 3.0, ('peak', -34), None, 0.1, None),
    ('krzeslo obrotowe: Marta wstaje', S6SFX + 'S6_krzeslo_obrotowe_skrzyp_v1.mp3', (0.0, 1.2), 'UJ9-03', 3.8, ('lufs', -42, -30), 'lp6k', 0.2, None),
    ('sluchawka zdjeta z widelek', FX + 'S8_sluchawka_podniesienie_v1.mp3', None, 'UJ9-04', 0.45, ('peak', -30), None, 0.1, None),
    ('sluchawka odlozona na widelki', FX + 'S8_sluchawka_odlozenie_v1.mp3', None, 'UJ9-07', 4.8, ('peak', -28), None, 0.1, None),
    ('krzeslo obrotowe: Marta siada', S6SFX + 'S6_krzeslo_obrotowe_skrzyp_v1.mp3', (0.0, 1.2), 'UJ9-14', 3.0, ('lufs', -42, -30), 'lp6k', 0.2, None),
    ('klawisze - powrot do pracy (jak sc. 6)', BIURO, (9.0, 10.5), 'UJ9-17', 2.5, ('lufs', -59), 'hp120', 0.2, None),
]
S8_TLA = [('sala PSE (jak sc. 6 v4/v5: plik S2_tlo_biuro_bez_buczenia, 0-21 s, petla)', BIURO, (0.0, 21.0), ('UJ9-01', 0.0),
           ('UJ9-17', 4.0), TLO_LUFS, 0.05, 0.3, 'hp120')]
S8_MUZ = 'media/muzyka/E01/E01_M_scena06_TM01_popoludnie_telefon_v1_CS05.mp3'


# ------------------------------------------------------------------------------------------------------------------
def os_ujec(UJ):
    st = {}; t = 0.0; rows = []
    for u, L, a, b in UJ:
        fa, fb = round(a * FPS), round(b * FPS)
        st[u] = (t, fa / FPS, fb / FPS)
        rows.append(dict(ujecie=u, dlugosc_klipu_karta_s=L, in_s=round(fa / FPS, 4), out_s=round(fb / FPS, 4), in_klatka=fa,
                         out_klatka=fb, start_s=round(t, 4), koniec_s=round(t + (fb - fa) / FPS, 4),
                         przyciete=(fa > 0 or fb < round(L * FPS))))
        t += (fb - fa) / FPS
    return st, t, rows


def at(st, u, tc):
    t0, a, b = st[u]
    assert a - 1e-6 <= tc <= b + 1e-6, (u, tc, a, b)
    return t0 + tc - a


def seg(path, crop):
    x = W.load(path)
    if crop: x = x[int(crop[0] * SR):int(crop[1] * SR)]
    return x


def fade(x, fi, fo):
    x = x.copy(); n = len(x)
    if fi > 0: k = min(n, int(fi * SR)); x[:k] *= np.linspace(0, 1, k)
    if fo > 0: k = min(n, int(fo * SR)); x[n - k:] *= np.linspace(1, 0, k)
    return x


def filt(x, f):
    if not f: return x
    if '+' in f:
        for g in f.split('+'): x = filt(x, g)
        return x
    sos = {'hp70': butter(2, 70, 'hp', fs=SR, output='sos'), 'hp120': butter(2, 120, 'hp', fs=SR, output='sos'),
           'hp250o6': butter(6, 250, 'hp', fs=SR, output='sos'), 'hp300o6': butter(6, 300, 'hp', fs=SR, output='sos'),
           'lp6k': butter(4, 6000, 'lp', fs=SR, output='sos'),
           'lp3k': butter(4, 3000, 'lp', fs=SR, output='sos')}[f]
    return sosfilt(sos, x).astype(np.float32)


def lufs_arr(x):
    p = os.path.join(TMP, 'm.wav'); pad = np.zeros(int(0.5 * SR), np.float32)
    W.write_wav(p, np.concatenate([pad, x, pad]), codec='pcm_f32le'); return W.ebur(p)[0]


def tp_arr(x):
    p = os.path.join(TMP, 't.wav'); W.write_wav(p, x, codec='pcm_f32le'); return W.ebur(p)[1]   # float: bez obcinania > 0 dBFS


def mediana_M(x):
    p = os.path.join(TMP, 'mm.wav'); W.write_wav(p, x, codec='pcm_f32le'); t, m = W.momentary(p)
    return float(np.median(m[(t > 0.5) & (t < len(x) / SR - 0.1)]))


def onset(x, rel=20):
    db = W.frames_db(x); return float(np.where(db >= db.max() - rel)[0][0] * 0.01)


def put(track, x, t):
    i = int(round(t * SR)); assert i >= 0, t
    j = min(len(track), i + len(x)); track[i:j] += x[:j - i]


def petla(x, L, xf=1.0):
    """Petla z przenikaniem trojkatnym xf [s] do dlugosci L [s]."""
    n = int(L * SR); k = int(xf * SR); out = x.copy()
    while len(out) < n + k:
        r = np.linspace(0, 1, k)
        out = np.concatenate([out[:-k], out[-k:] * (1 - r) + x[:k] * r, x[k:]])
    return out[:n]


# --- muzyka ---------------------------------------------------------------------------------------------------------
def onsety_fraz(x):
    """Poczatki fraz fortepianu: doliny RMS (< -30 dBFS) z nastepujacym wzrostem > 12 dB w 0,15 s."""
    n = 480; m = len(x) // n; r = 20 * np.log10(np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9); on = []
    for i in range(20, m - 15):
        if r[i - 5:i].mean() < -30 and r[i:i + 15].max() - r[i - 5:i].mean() > 12 and r[i] - r[i - 1] > 6:
            if not on or i - on[-1] > 150: on.append(i)
    return [o * 0.01 - 0.02 for o in on]


def muzyka_s7(L, wariant='A', tc=None):
    """P6 (decyzja 9): laboratorium = TM-02 w.2 v2 do ciecia tc: przebieg 1 (0-48,07 s pliku) + powtorzenie fraz 2-9
    (6,22-48,07; kazda fraza najwyzej 2 razy) + zakonczenie pliku (ostatnia nuta) tak, by wybrzmiala do ciecia; zanik 0,5 s
    przed cieciem. Kuchnia od ciecia: A = nowy plik TM-02 w.2 (kuchnia, 52 s) od 0 s; B = bez muzyki (same dzwieki kuchni)."""
    x = W.load(S7_MUZ); O = onsety_fraz(x)
    end_on = O[-1]                                          # atak zakonczenia (48,07 s)
    seq = [(0.0, end_on), (O[0] if O[0] > 1 else O[1], end_on), (end_on, len(x) / SR)]
    out = np.zeros(int((L + 20) * SR), np.float32); t = 0.0; tail = int(0.6 * SR); xf = int(0.02 * SR); starts = []
    for k, (a, b) in enumerate(seq):
        ia, ib = int(a * SR), int(b * SR)
        s_ = x[ia:min(len(x), ib + tail)].copy()
        if k: s_[:xf] *= np.linspace(0, 1, xf)
        if k < len(seq) - 1 and len(s_) > ib - ia: s_[ib - ia:] *= np.linspace(1, 0, len(s_) - (ib - ia))
        put(out, s_, t); starts.append(round(t, 3)); t += b - a
    lab = out[:int(tc * SR)].copy(); k = int(0.5 * SR); lab[-k:] *= np.linspace(1, 0, k)
    full = np.zeros(int(L * SR), np.float32); full[:len(lab)] = lab
    info = dict(status=MUZ_STATUS, wariant=wariant, ciecie_lab_kuchnia_s=tc,
                laboratorium=dict(plik=S7_MUZ, odcinki_zrodla_s=[[round(a, 2), round(b, 2)] for a, b in seq], start_w_scenie_s=starts,
                                  zanik_przed_cieciem_s=0.5,
                                  zrodlo_w_cieciu_s=round(seq[-1][0] + tc - starts[-1], 2)))
    if wariant == 'A':
        t0 = tc - KUCHNIA_PRZED_CIECIEM                                     # runda 6: wejscie przed cieciem
        y, kinfo = kuchnia_do_konca(L - t0); k = int(KUCHNIA_WEJSCIE * SR); y = y.copy(); y[:k] *= np.linspace(0, 1, k)
        n = min(len(y), len(full) - int(round(t0 * SR)))
        full[int(round(t0 * SR)):int(round(t0 * SR)) + n] += y[:n]
        info['kuchnia'] = dict(plik=S7_MUZ_KUCHNIA, od_s=round(t0, 3), przed_cieciem_s=KUCHNIA_PRZED_CIECIEM, wejscie_s=KUCHNIA_WEJSCIE,
                               pozycja_pliku_w_cieciu_s=KUCHNIA_PRZED_CIECIEM, **kinfo)
    else:
        info['kuchnia'] = dict(plik=None, opis='bez muzyki - same dzwieki kuchni (alternatywa z decyzji 9)')
    return full, info


KUCHNIA_PRZED_CIECIEM = 4.0   # runda 6: kuchnia od tc - 4,0 s (plik: 0-3 s miekkie wejscie niskim A, dolina 3,5-4,5 s)
KUCHNIA_WEJSCIE = 1.0         # wejscie liniowe 1,0 s (bez kliku)
KUCHNIA_GESTA_DO = 36.5   # s pliku kuchni: do tej chwili graja frazy, potem wybrzmienie (RMS 0,5 s < -26 dBFS i dalej w dol)


def kuchnia_do_konca(D):
    """ECHO-206 (runda 4): muzyka kuchni na D sekund do konca sceny, bez wybrzmienia przed koncem. Jedno powtorzenie:
    plik od 0 do b, skok wstecz do a (a < b), dalej plik od a. a i b w dolinach RMS miedzy frazami (minimum lokalne RMS 0,5 s),
    tak by koniec (a + D - b) wypadl przed KUCHNIA_GESTA_DO; wybor: podobienstwo widma 2 s (cos. log-widma) i bliska glosnosc.
    Przenikanie mocy 2 s wokol b/a. Zanik 1,0 s na ostatniej sekundzie."""
    y = W.load(S7_MUZ_KUCHNIA); n5 = SR // 2; m = len(y) // n5
    r = 20 * np.log10(np.sqrt((y[:m * n5].reshape(m, n5) ** 2).mean(1)) + 1e-9)
    doliny = [i * 0.5 + 0.25 for i in range(2, m - 2) if r[i] <= r[i - 1] and r[i] <= r[i + 1] and r[i] < np.median(r[:int(KUCHNIA_GESTA_DO * 2)]) - 4
              and (i + 1) * 0.5 < KUCHNIA_GESTA_DO]
    def spec(t):
        s_ = y[int((t - 1) * SR):int((t + 1) * SR)] * np.hanning(2 * SR)
        return np.log(np.abs(np.fft.rfft(s_))[200:8000:20] + 1e-6)
    def rms(t): return 20 * np.log10(np.sqrt(np.mean(y[int((t - 1) * SR):int((t + 1) * SR)] ** 2)) + 1e-9)
    best = None
    for b in doliny:
        for a in doliny:
            if a >= b - 4 or a < 2 or a + D - b > KUCHNIA_GESTA_DO: continue
            u, v = spec(a), spec(b)
            c = float(np.dot(u - u.mean(), v - v.mean()) / np.linalg.norm(u - u.mean()) / np.linalg.norm(v - v.mean()))
            sc = c - 0.05 * abs(rms(a) - rms(b))
            if best is None or sc > best[0]: best = (sc, a, b, c, rms(a) - rms(b))
    _, a, b, c, dr = best; k = 2 * SR; ia, ib = int(a * SR), int(b * SR); rr = np.linspace(0, np.pi / 2, k)
    out = np.concatenate([y[:ib - k // 2], y[ib - k // 2:ib + k // 2] * np.cos(rr) + y[ia - k // 2:ia + k // 2] * np.sin(rr), y[ia + k // 2:]])
    out = out[:int(D * SR)].copy(); kz = int(1.0 * SR); out[-kz:] *= np.linspace(1, 0, kz)
    return out, dict(metoda='jedno powtorzenie odcinka (skok wstecz w dolinie frazy), przenikanie mocy 2 s; zanik 1,0 s na koncu sceny',
                     odcinki_zrodla_s=[[0.0, round(b, 2)], [round(a, 2), round(a + D - b, 2)]], skok_z_s=round(b, 2), na_s=round(a, 2),
                     podobienstwo_widma=round(c, 3), roznica_rms_dB=round(dr, 2), doliny_s=doliny)


def muzyka_s8(L):
    """TM-01 popoludnie (CS05, 77 s) wydluzone do L: jeden powtorzony odcinek srodkowy (b-a = L-77), przenikanie mocy 3 s w
    miejscu o najwiekszym podobienstwie widma (cos. log-widma 2 s) i zblizonej glosnosci; poza tym plik 1:1."""
    x = W.load(S8_MUZ); D = len(x) / SR; ext = L - D
    if ext <= 0: return x[:int(L * SR)], dict(plik=S8_MUZ, metoda='bez zmian', powtorzenie=None)
    def spec(t):
        s = x[int((t - 1) * SR):int((t + 1) * SR)] * np.hanning(2 * SR)
        return np.log(np.abs(np.fft.rfft(s))[200:8000:20] + 1e-6)
    best = None
    for b in np.arange(25.0, 70.0, 0.25):
        a = b - ext
        if a < 8 or (40.5 < a < 46.5) or (40.5 < b < 46.5): continue   # nie powtarzac i nie ciac ciszy CS-05
        u, v = spec(a), spec(b); c = float(np.dot(u - u.mean(), v - v.mean()) / np.linalg.norm(u - u.mean()) / np.linalg.norm(v - v.mean()))
        ra = 20 * np.log10(np.sqrt(np.mean(x[int((a - 1) * SR):int((a + 1) * SR)] ** 2)))
        rb = 20 * np.log10(np.sqrt(np.mean(x[int((b - 1) * SR):int((b + 1) * SR)] ** 2)))
        sc = c - 0.05 * abs(ra - rb)
        if best is None or sc > best[0]: best = (sc, a, b, c, ra - rb)
    _, a, b, c, dr = best; k = int(3 * SR); ib = int(b * SR); ia = int(a * SR)
    r = np.linspace(0, np.pi / 2, k)
    out = np.concatenate([x[:ib - k // 2], x[ib - k // 2:ib + k // 2] * np.cos(r) + x[ia - k // 2:ia + k // 2] * np.sin(r), x[ia + k // 2:]])
    return out[:int(L * SR)], dict(plik=S8_MUZ, metoda='jedno powtorzenie odcinka, przenikanie mocy 3 s',
                                   powtorzenie=dict(skok_z_s=round(b, 2), na_s=round(a, 2), dlugosc_s=round(ext, 2),
                                                    podobienstwo_widma=round(c, 3), roznica_rms_dB=round(dr, 2)))


def obwiednia_muzyki(L, d0, d1):
    """Wzmocnienie [dB] muzyki w czasie: wejscie 2 s, -18,8 dB, rampa 0,5 s do -23,3 dB konczaca sie na poczatku pierwszej
    kwestii (d0), od konca ostatniej (d1) rampa 0,5 s do -18,8 dB (ECHO-173/184, jak sc. 6)."""
    t = np.arange(int(L * SR)) / SR
    g = np.full(len(t), MUZ_POZA)
    g[(t >= d0) & (t <= d1)] = MUZ_POD
    m = (t > d0 - 0.5) & (t < d0); g[m] = MUZ_POZA + (MUZ_POD - MUZ_POZA) * (t[m] - (d0 - 0.5)) / 0.5
    m = (t > d1) & (t < d1 + 0.5); g[m] = MUZ_POD + (MUZ_POZA - MUZ_POD) * (t[m] - d1) / 0.5
    lin = 10 ** (g / 20); fi = t < 2.0; lin[fi] *= t[fi] / 2.0
    return lin.astype(np.float32)


# ------------------------------------------------------------------------------------------------------------------
def maska_mowy(mowa, margin=0.06, ramp=0.02):
    """1 poza mowa, 0 w ramkach mowy stemu (10 ms, szczyt > -35 dBFS) +- margin; rampy ramp [s]. P5: lyzka nie na slowach."""
    db = W.frames_db(mowa); on = (db > -35).astype(float); m = int(round(margin / 0.01))
    on = np.convolve(on, np.ones(2 * m + 1), 'same') > 0
    g = np.repeat(1.0 - on.astype(float), int(SR * 0.01)); g = np.concatenate([g, np.ones(len(mowa) - len(g))])
    k = int(ramp * SR); g = np.convolve(g, np.ones(k) / k, 'same')
    return g.astype(np.float32)


def scena(nr):
    UJ, KW, EF, TL, MUZ, PARY = (S7_UJ, S7_KW, S7_EF, S7_TLA, S7_MUZ, S7_PARY) if nr == 7 else (S8_UJ, S8_KW, S8_EF, S8_TLA, S8_MUZ, S8_PARY)
    st, L, rows = os_ujec(UJ); n = int(round(L * SR)) + 1
    mowa = np.zeros(n, np.float32); tlo = np.zeros(n, np.float32); ef = np.zeros(n, np.float32)
    kw_os = []; d0 = None; d1 = None
    for k, who, p, u, w, crop, kor, status, txt in KW:
        zanik = crop == 'zanik'
        x = seg(p, None if zanik else crop)
        if crop and not zanik: x = fade(x, 0.02 if crop[0] > 0 else 0.0, 0.03)   # v4: wejscie 20 ms przy cieciu w srodku pliku
        x = filt(x, 'hp70'); x = fade(x, 0.005, 0.08 if zanik else 0.01)
        sg = W.speech_segments(x); a, b = sg[0][0], sg[-1][1]
        lm = lufs_arr(x[int(a * SR):int(b * SR)])                   # P2: poziom liczony na samym odcinku mowy (bez ciszy)
        g0 = MOWA_MONO - lm + kor; tp0 = tp_arr(x * 10 ** (g0 / 20))
        g = g0 - max(0.0, tp0 - TP_KWESTII); x = x * 10 ** (g / 20)   # ograniczenie szczytu wzmocnieniem, nie limiterem
        t0 = at(st, u, w) - a
        put(mowa, x, t0)
        kw_os.append(dict(id=k, postac=who, tekst_scenariusza=txt, plik=p, wyciecie_pliku_s=crop, ujecie=u,
                          start_pliku_s=round(t0, 3), koniec_pliku_s=round(t0 + len(x) / SR, 3),
                          mowa_od_s=round(t0 + a, 3), mowa_do_s=round(t0 + b, 3), okno_ust_w_klipie_s=[w, round(w + b - a, 2)],
                          miesci_sie_w_klipie=bool(w + b - a <= st[u][2] + 1e-6),
                          lufs_mowy_pliku_mono=round(lm, 2), wzmocnienie_dB=round(g, 2), korekta_zamierzona_dB=kor,
                          cel_stereo_LUFS=round(MOWA_LUFS + kor, 1), tp_kwestii_dBTP=round(tp0 - (g0 - g), 2),
                          obnizenie_przez_szczyt_dB=round(g0 - g, 2), status=status or 'gotowa'))
        d0 = t0 + a if d0 is None else min(d0, t0 + a); d1 = t0 + b if d1 is None else max(d1, t0 + b)
    maska = maska_mowy(mowa)
    ef_os = []
    for opis, p, crop, u, tc, cel, f, fo, status in EF:
        typ, v = cel[0], cel[1]; cap = cel[2] if len(cel) > 2 else None
        x = filt(seg(p, crop), f or 'hp70'); x = fade(x, 0.005, fo)
        on = onset(x); pk = 20 * np.log10(np.abs(x).max() + 1e-12)
        g = (v - lufs_arr(x)) if typ == 'lufs' else (v - pk)
        if cap is not None: g = min(g, cap - pk)                    # P11: limit szczytu (krzeslo obrotowe, lyzka)
        g += EF_DB; x = x * 10 ** (g / 20)
        t0 = max(0.0, at(st, u, tc) - on)
        if opis.startswith('lyzka'):                                # P5: lyzka tylko poza slowami
            i = int(round(t0 * SR)); x = x * maska[i:i + len(x)][:len(x)]
        put(ef, x, t0)
        ef_os.append(dict(opis=opis, plik=p, wyciecie_pliku_s=crop, ujecie=u, moment_w_klipie_s=tc, start_s=round(t0, 3),
                          koniec_s=round(t0 + len(x) / SR, 3), cel=f'{typ} {v}' + (f' (szczyt <= {cap})' if cap else '') + f', potem {EF_DB:+.2f} dB',
                          szczyt_dBFS=round(float(20 * np.log10(np.abs(x).max() + 1e-12)), 1), filtr=f,
                          maska_mowy=opis.startswith('lyzka'), status=status or 'gotowy'))
    tl_os = []
    for opis, p, crop, (u0, c0), (u1, c1), lu, fi, fo, f in TL:
        a, b = at(st, u0, c0), at(st, u1, c1)
        x = filt(seg(p, crop), f); x = petla(x, b - a, 1.0); x = x * 10 ** ((lu - lufs_arr(x)) / 20)
        if lu == TLO_LUFS:   # tlo miejsca: mediana M jak tlo sc. 6 v5 na stereo
            x = x * 10 ** ((TLO_M_MED - mediana_M(x)) / 20)
        else:
            x = x * 10 ** (EF_DB / 20)
        x = fade(x, fi, fo); put(tlo, x, a)
        tl_os.append(dict(opis=opis, plik=p, odcinek_petli_s=crop, od_s=round(a, 3), do_s=round(b, 3),
                          poziom=('mediana M %.1f LUFS stereo (%.2f mono)' % (TLO_M_MED_STEREO, TLO_M_MED)) if lu == TLO_LUFS
                          else ('%.1f LUFS mono %+.2f dB' % (lu, EF_DB)), lufs_zintegrowana_mono=round(lufs_arr(x), 1), filtr=f))
    base = OUT + f'E01_SCENA0{nr}_'
    warianty = ['A'] if nr == 7 else [None]   # ECHO-206: tylko wariant A
    wyn = {}
    for wa in warianty:
        if nr == 7:
            mz, mz_info = muzyka_s7(L, wa, at(st, *S7_CIECIE))
        else:
            mz, mz_info = muzyka_s8(L)
        mref = np.zeros(n, np.float32); mref[:len(mz)] = mz
        env = np.zeros(n, np.float32); env[:len(mz)] = obwiednia_muzyki(len(mz) / SR, d0, d1)
        if nr == 8: k = int(2 * SR); env[len(mz) - k:len(mz)] *= np.linspace(1, 0, k)   # ciecie do sc. 9 (bez muzyki)
        muz = mref * env
        mix = mowa + tlo + ef + muz
        suf = '_v6'
        stems = (('mowa', mowa), ('tlo', tlo), ('efekty', ef), ('muzyka', muz))
        for nm, x in stems:
            W.write_wav(base + f'stem_{nm}{suf}.flac', x, codec='flac')
        W.write_wav(base + f'audio{suf}.flac', np.stack([mix, mix], 1), codec='flac')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base + f'audio{suf}.flac', '-c:a', 'libmp3lame', '-b:a', '192k',
                        base + f'audio{suf}.mp3'], check=True)
        wyn[wa] = (suf, mz_info)
    sA, mA = wyn[warianty[0]]
    os_ = dict(opis=f'Scena {nr}: pelne audio (bez obrazu), runda 6 (ECHO-206/209/212); os montazu przyszlego wideo',
               skrypt='media/audio_scen/E01/zloz_audio_sc7_sc8_v6.py', fps=FPS, dlugosc_s=round(L, 4), sr=SR,
               pliki=dict(mix=base + 'audio_v6.flac', odsluch=base + 'audio_v6.mp3',
                          stemy={k: base + f'stem_{k}_v6.flac' for k in ('mowa', 'tlo', 'efekty', 'muzyka')}),
               zasady=dict(mowa_lufs_stereo=MOWA_LUFS, mowa_lufs_kwestii_mono=round(MOWA_MONO, 2), pomiar_kwestii='odcinek mowy (bez ciszy)',
                           tp_kwestii_max_dBTP=TP_KWESTII, efekty_dB=round(EF_DB, 2),
                           tlo_mediana_M_stereo=TLO_M_MED_STEREO,
                           muzyka_dB_wzgl_pliku=dict(przed_po=MUZ_POZA, pod_dialogiem=MUZ_POD, rampa_s=0.5),
                           limiter=False, normalizacja_miksu=False),
               dialog_od_s=round(d0, 3), dialog_do_s=round(d1, 3), pary_max_1s=PARY,
               wyjatki_przerw_akcja=[dict(z=a, do=b, powod=v) for (a, b), v in (S7_WYJATKI.items() if nr == 7 else [])],
               ujecia=rows, kwestie=kw_os, efekty=ef_os, tla=tl_os, muzyka=mA)
    json.dump(os_, open(base + 'os_v6.json', 'w'), ensure_ascii=False, indent=1, default=float)
    print('scena', nr, 'dlugosc', round(L, 2), 's; dialog', round(d0, 2), '-', round(d1, 2))
    return os_


if __name__ == '__main__':
    for nr in ([int(a) for a in sys.argv[1:]] or [7]): scena(nr)   # runda 4: tylko sc. 7 (sc. 8 = v3)
