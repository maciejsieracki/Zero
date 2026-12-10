# Inwentarz klatek START/KONIEC — E01, sceny 7 i 8 (54 klatki)

**Stan na:** 2026-12-10, po `git fetch`. Produkcja `origin/claude/friendly-franklin-mn4e88` @ `50ec9a4`, weryfikacja `origin/claude/grafika-api` @ `f8e63a0`.
**Liczba 54:** 45 bloków briefu (`docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md`, sek. 5) daje 45 klatek START. 9 bloków w TRYBIE KLATEK (6, 14, 16, 22, 23, 26, 32, 37, 42) dodaje po jednej klatce KONIEC. 45 + 9 = 54. Zgadza się to z INSTRUKCJA_DLA_CZATU: tabela A ma 37 wierszy klatek (bez B1), tabela B ma 17 (bez B2), razem 54. Obrazów bazowych B1 i B2 nie liczę.

**Źródła werdyktów (skróty w tabeli):**
- **STATUS** = `media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md` (grafika-api).
- **FC-xxx** = pliki FC w `media/grafika_api/2026-12-10_*/` (grafika-api): `zalegle_1434/FC.md` (GRAF-API-012), `UJ8-12v3_UJ8-02v2/FC.md` (GRAF-API-008 i następne), `UJ8-11v2_UJ9-01v2/FC.md` (GRAF-API-009), `UJ8-04v2_UJ8-27r8/FC.md` (GRAF-API-010), `UJ8-05-06v2/FC.md` (GRAF-API-011), `UJ8-10_eksport/FC_r3.md` (GRAF-API-014 r3: CLEAR, w. 5; wcześniej FC_r2 WAIT) [popr. INWENTARZ-UJ8-10-SYNC: FC_r3 w. 5, bramka_klatek.py w. 37–40], `D2_eksporty/FC.md` (GRAF-API-006), `weryfikacja_P02/FC_P02.md` i `FC_P02_r2_UJ8-14.md`.
- **FC P01-a…d** = `docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_{a,b,c,d}.md` (dawne przyjęcia i odrzucenia paczki 01).
- **POPR01** = `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` (§0.1 liczniki, §1, §2, §4).
- **REJ** = `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (WIDEO-E01-K-xxx i odbiory).
- **BRAMKA** = `media/E01_wspolne/bramka_klatek.py`, słownik `ODBIORY`. Ma dokładnie 6 wpisów: UJ8-22, UJ8-25, UJ8-26, UJ8-30, UJ9-15, UJ8-10.
- **OD_ORK** = `media/grafika_wyniki/E01_sc7_sc8/OD_ORKIESTRATORA_DLA_GRAFIKI.md`.

**Znaczenie stanów:**
- **PRZYJĘTA:** najnowsza wersja ma CLEAR/PRZYJĘTA. Zgadza się z BRAMKA.
- **FAIL:** najnowsza wersja ma BLOCK/FAIL od sesji weryfikacyjnej grafika-api. Mogą jej towarzyszyć WAIT procesowy albo WAIT ciągłości.
- **WAIT procesowy:** obraz jest bez błędu albo przyjęty, ale paczka lub metadane są niekompletne.
- **WSTRZYMANA:** formalna blokada z nagłówka briefu lub tabeli B („czeka na: …”).
- **BRAK OBRAZU:** na Git nie ma żadnego pliku tej klatki.
- **OCENIONA DAWNIEJ:** najnowsza wersja ma tylko werdykt sprzed sesji grafika-api (FC P01 albo r1). Treść tego werdyktu podaję w kolumnie Stan.

**Przebieg X/5:** liczę tylko przebiegi ocenione, według STATUS i POPR01 §0.1. W nawiasie podaję następny numer przebiegu.

Wszystkie ścieżki zaczynają się od `media/grafika_wyniki/E01_sc7_sc8/`. Commit to ostatni commit gałęzi produkcyjnej, który zmienił plik. `14c48af` to korzeń płytkiej historii, więc dla plików z niego pierwotny commit jest starszy. Pliki r1 pochodzą według POPR01 z `b902682`.

## Tabela

| Klatka | Blok briefu | Najnowsza wersja na Git (ścieżka i commit) | Stan | Przebieg X/5 | Źródło werdyktu |
|---|---|---|---|---|---|
| UJ8-01 START | 1 (nagł. „W PACZCE POPRAWEK 01 §3.1”) | `poprawki_paczka_01/E01_SC07_UJ8-01_start_v3.png` @ `39dd4dc` | FAIL + WAIT procesowy. Szarokremowa linia na lewej krawędzi ramy. Wymagana pełna regeneracja wg §3.1(c) | 3/5 (nast. 4/5) | FC zalegle_1434 (GRAF-API-012), STATUS C, REJ (odbiór FC GRAF-API-012), POPR01 §0.1 #1 |
| UJ8-02 START | 2 | `poprawki_paczka_02/E01_SC07_UJ8-02_start_v2.png` @ `25a25c6` | FAIL. Vera za daleko od tablicy, drzwi i blat zamienione ścianami (K1) | 2/5 (nast. 3/5) | FC UJ8-12v3_UJ8-02v2 §6, STATUS C |
| UJ8-03 START | 3 | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-03_start.png` @ `de4b822` | FAIL. Druga kreda na półce, geometria K1, inny schemat tablicy | 1/5 (nast. 2/5) | FC_P02, STATUS D |
| UJ8-04 START | 4 (nagł. „W PACZCE POPRAWEK 01 §3.2”) | `poprawki_paczka_01/uj8_04_v2/E01_SC07_UJ8-04_start_v2.png` @ `a2a15e7` | FAIL. Ślady maski (halo, „duch” słupka), proporcja filar/okno 0,41–0,45 | 2/5 (nast. 3/5) | FC UJ8-04v2_UJ8-27r8 (GRAF-API-010), STATUS C, REJ K-004 |
| UJ8-05/06 START | 5 | `poprawki_paczka_02/uj8_05_06_v2/E01_SC07_UJ8-05-06_start_v2.png` @ `8f7893f` | FAIL (§7). Układ ścian K1 (B-228), krzesła ok. 3 m zamiast 1,5 m. Tablica B: WAIT do przyjęcia UJ8-01 | 2/5 (nast. 3/5) | FC UJ8-05-06v2 (GRAF-API-011), STATUS C |
| UJ8-07 START | 6 start (tabela A) | brak | BRAK OBRAZU. OD_ORK: przydział `operator_uj807`, BLOCK przed renderem (12 klatek STYL a limit 5 obrazów generatora), 0 generacji | 0/5 | OD_ORK (dbaab16) |
| UJ8-07 KONIEC | 6 koniec (tabela A) | brak | BRAK OBRAZU. Czeka na odbiór UJ8-07 START | 0/5 | OD_ORK, macierz 5.0 |
| UJ8-08 START | 7 | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-08_start.png` @ `de4b822` | FAIL. Krzesła, tablica w stanie A, czółenka zamiast płaskich butów | 1/5 (nast. 2/5) | FC_P02, STATUS D |
| UJ8-09 START | 8 | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-09_start_1920x1080.png` @ `de4b822` | FAIL. Puste krzesło Marka w kadrze (B-010) | 1/5 (nast. 2/5) | FC_P02, STATUS D |
| UJ8-10 START | 9 (nagł. „PRZYJĘTY — tylko eksport”) | `eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png` @ `f2aa429` (metadane poprawione w `171aca7`) | PRZYJĘTA. Klatka bazowa PRZYJĘTA (FC P01-a). Eksport HD v2: CLEAR w FC GRAF-API-014 r3 (EVAL_r3 CLEAR); PNG eed8e95e…b474, fałszywe PASS z MANIFEST i `.md` usunięte w `171aca7`. Jest w BRAMKA `ODBIORY` [popr. INWENTARZ-UJ8-10-SYNC: było WAIT procesowy wg FC_r2; źródło FC_r3 w. 5, STATUS sek. A w. 25, bramka_klatek.py w. 37–41] | 1/5 (eksport nie jest przebiegiem) | FC UJ8-10_eksport/FC_r3 (GRAF-API-014 r3), STATUS A, REJ (UJ8-10 HD), FC P01-a |
| UJ8-11 START | 10 (nagł. „W PACZCE POPRAWEK 01 §3.3”) | `poprawki_paczka_01/uj8_11_v2/E01_SC07_UJ8-11_start_v2.png` @ `cd04f9a` | FAIL + WAIT procesowy. Łata ust zamiast pełnej regeneracji, położenie drzwi i klamki, brak promptu i parametrów R5 | 2/5 (nast. 3/5) | FC UJ8-11v2_UJ9-01v2 (GRAF-API-009), STATUS C |
| UJ8-12 START | 11 (nagł. „W PACZCE POPRAWEK 01 §3.4”) | `poprawki_paczka_01/uj8_12_v3/E01_SC07_UJ8-12_start_v3.png` @ `5a730ce` | FAIL + WAIT procesowy (K-52). Blat, styk listwy, szew ściany. Zwolniona do przebiegu 4/5 (OD_ORK, FC d6d538c). STATUS nadal pisze „wstrzymana”, co jest nieaktualne | 3/5 (nast. 4/5) | FC UJ8-12v3_UJ8-02v2 + FC_FIX_UJ8-12_korekta, STATUS C, OD_ORK |
| UJ8-13 START | 12 | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-13_start.png` @ `de4b822` | FAIL. Puste oparcie krzesła Very (B-010) | 1/5 (nast. 2/5) | FC_P02, STATUS D |
| UJ8-14 START | 13 | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-14_start.png` @ `de4b822` | WAIT procesowy. Obraz OK (G-08 TRUE bez warunku), brak pliku natywnego i masek. REJ nadal podaje też WAIT geometryczny, który FC r2 już zamknął | 1/5 | FC_P02_r2_UJ8-14, STATUS B, REJ (UJ8-14) |
| UJ8-15 START | 14 start | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-15_start.png` @ `de4b822` | FAIL. Brak stolika z lampką, rozstaw krzeseł | 1/5 (nast. 2/5) | FC_P02, STATUS D |
| UJ8-15 KONIEC | 14 koniec | brak | BRAK OBRAZU. Zależy od przyjęcia 14 start (FAIL) | 0/5 | macierz 5.0 |
| UJ8-16 START | 15 | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-16_start.png` @ `de4b822` | FAIL. Krzesła 0,3–0,4 m od tablicy, czółenka, usta ≈30 px | 1/5 (nast. 2/5) | FC_P02, STATUS D |
| UJ8-17 START | 16 start | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-17_start.png` @ `de4b822` | FAIL. Trzy okna, tablica bez stanu B, krzesła | 1/5 (nast. 2/5) | FC_P02, STATUS D |
| UJ8-17 KONIEC | 16 koniec | brak | BRAK OBRAZU. Zależy od przyjęcia 16 start (FAIL) | 0/5 | macierz 5.0 |
| UJ8-18 START | 17 | `paczka_02_16_do_weryfikacji/E01_SC07_UJ8-18_start.png` @ `de4b822` | FAIL. Brązowa schodkowa łata na Verze (B-234), stolik, krzesła | 1/5 (nast. 2/5) | FC_P02, STATUS D |
| UJ8-19 START | 18 (nagł. „WSTRZYMANE”) | brak | WSTRZYMANA. Czeka na przyjęcie `E01_SC07_UJ8-01_start_v3.png` (§3.1). v3 ma FAIL, więc w praktyce czeka na przyjętą UJ8-01 | 0/5 | brief nagł. bloku 18, INSTRUKCJA tab. B |
| UJ8-20 START | 19 (nagł. „W PACZCE POPRAWEK 01 §3.5”) | `poprawki_paczka_01/E01_SC07_UJ8-20_start_v2.png` @ `fe58e79` | WAIT procesowy. Obraz bez błędu, brak maski, promptu, negatywu i parametrów. Przejdzie bez ponownej oceny obrazu | 2/5 (bez nowego przebiegu) | FC zalegle_1434, STATUS C, REJ K-007/odbiór, POPR01 §0.1 #6 |
| UJ8-21 START | 20 | `poprawki_paczka_02/E01_SC07_UJ8-21_start_v2.png` @ `fe58e79` | FAIL. Marek nie na tylnym krześle, geometria ściany, krzesełko dziecięce; K-52 | 2/5 (nast. 3/5) | FC zalegle_1434, STATUS C, REJ odbiór |
| UJ8-22 START | 21 (nagł. „PRZYJĘTY — tylko eksport”) | `eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png` @ `8a9fcf2` | PRZYJĘTA. Klatka przyjęta w FC P01-b, eksport HD CLEAR | 1/5 | FC P01-b, FC zalegle_1434 (eksport CLEAR), STATUS A, BRAMKA |
| UJ8-23 START | 22 start (nagł. „W PACZCE POPRAWEK 01 §3.6”) | `poprawki_paczka_01/E01_SC07_UJ8-23_start_v2.png` @ `fe58e79` | FAIL. Wzrok Marka na blat zamiast na kartki (V-20/V-51); uwaga B-187 o tabliczce lodówki | 2/5 (nast. 3/5) | FC zalegle_1434, STATUS C, REJ K-008 |
| UJ8-23 KONIEC | 22 koniec (nagł. „W PACZCE POPRAWEK 01 §3.7”) | `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_koniec.png` @ `14c48af` | OCENIONA DAWNIEJ: ODRZUCONA (FC P01-b, najsłabsza klatka węzła b). Przebieg 2/5 czeka na przyjęty UJ8-23 START (OD_ORK: „nie generuj”) | 1/5 (nast. 2/5) | FC P01-b, POPR01 §0.1 #9, REJ K-009 |
| UJ8-24 START | 23 start (nagł. „W PACZCE POPRAWEK 01 §3.8”) | `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png` @ `14c48af` | OCENIONA DAWNIEJ: ODRZUCONA (FC P01-b). Przebieg 2/5 czeka na przyjęty UJ8-23 KONIEC (WAIT zależności) | 1/5 (nast. 2/5) | FC P01-b, POPR01 §0.1 #10, REJ K-010 |
| UJ8-24 KONIEC | 23 koniec (nagł. „WSTRZYMANE”) | brak | WSTRZYMANA. Czeka na przyjęcie `E01_SC07_UJ8-24_start_v2.png` (§3.8) | 0/5 | brief nagł. bloku 23, INSTRUKCJA tab. B, POPR01 §4 |
| UJ8-25 START | 24 | `poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png` @ `bad0bba` | PRZYJĘTA (CLEAR, mała Aga zgodna z A–D) | 2/5 | FC D2_eksporty (GRAF-API-006), STATUS A, BRAMKA, FC P01-c (v1 odrzucona) |
| UJ8-26 START | 25 (nagł. „PRZYJĘTY — tylko eksport”) | `eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png` @ `8a9fcf2` | PRZYJĘTA. Klatka przyjęta w FC P01-c, eksport HD CLEAR | 1/5 | FC P01-c, FC zalegle_1434, STATUS A, BRAMKA |
| UJ8-27 START | 26 start | `klatki_d2_do_weryfikacji/uj8_27_r8/E01_SC07_UJ8-27_start_r8.png` @ `a2a15e7` | FAIL. Proporcje Agi (≈5,2 głowy zamiast ≈4), brak talerza (Q1 = TAK), ślad krzesła pod stołem. Ciągłość z UJ8-24 v2: WAIT | 2/5 (nast. 3/5) | FC UJ8-04v2_UJ8-27r8 (GRAF-API-010), STATUS C, REJ; R4 = 1/5 w FC D2_eksporty |
| UJ8-27 KONIEC | 26 koniec | brak | BRAK OBRAZU. Czeka na przyjęty 26 start | 0/5 | REJ (GRAF-API-010: „END oczekuje na przyjęty START”) |
| UJ8-28 START | 27 | brak | BRAK OBRAZU (tabela A, gotowy) | 0/5 | INSTRUKCJA tab. A |
| UJ8-29 START | 28 (nagł. „WSTRZYMANE”) | `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-29_start.png` @ `14c48af` | WSTRZYMANA. Czeka na przyjęcie `E01_SC07_UJ8-24_start_v2.png` (§3.8). Wersja z paczki 01 ma ODRZUCONA (FC P01-c, BLOKADA K-012) | 1/5 (nast. 2/5 po zwolnieniu) | brief nagł. bloku 28, POPR01 §4, FC P01-c, REJ K-012 |
| UJ8-30 START | 29 (nagł. „PRZYJĘTY — tylko eksport”) | `eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png` @ `8a9fcf2` | PRZYJĘTA. Klatka przyjęta w FC P01-c, eksport HD CLEAR | 1/5 | FC P01-c, FC zalegle_1434, STATUS A, BRAMKA |
| UJ9-01 START | 30 | `poprawki_paczka_02/uj9_01_v2/E01_SC08_UJ9-01_start_v2.png` @ `4ec48ea` | FAIL + WAIT procesowy. Długopis w LEWEJ ręce, przewód w powietrzu i smuga, brak parametrów R8/R9 | 2/5 (nast. 3/5) | FC UJ8-11v2_UJ9-01v2 (GRAF-API-009), STATUS C; r7 = 1/5 w FC_P02 |
| UJ9-02 START | 31 (nagł. „W PACZCE POPRAWEK 01 §3.9”) | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-02_start.png` @ `14c48af` | OCENIONA DAWNIEJ: ODRZUCONA (FC P01-d + F1, F2; wcześniej r1, K-002). Pełna regeneracja wg §3.9 | 2/5 (nast. 3/5) | FC P01-d, POPR01 §0.1 #15, REJ K-002 |
| UJ9-03 START | 32 start | `paczka_02_16_do_weryfikacji/E01_SC08_UJ9-03_start_1920x1080.png` @ `de4b822` | FAIL. Marta nie przed swoimi monitorami, telefon po LEWEJ, kartka na pustym biurku | 1/5 (nast. 2/5) | FC_P02, STATUS D, REJ K-003. STATUS nie liczy r1 (b902682), POPR01 zapisuje tę rozbieżność |
| UJ9-03 KONIEC | 32 koniec | brak | BRAK OBRAZU. Zależy od przyjęcia 32 start (K-003 „blokuje też END”) | 0/5 | REJ K-003, macierz 5.0 |
| UJ9-04 START | 33 | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-04_start.png` @ `14c48af` | OCENIONA DAWNIEJ: ODRZUCONA (FC P01-d, BLOKADA K-013). Nowa klatka wg tabeli A, zależna od 32 koniec | 1/5 (nast. 2/5) | FC P01-d, POPR01 §1 #16, REJ K-013 |
| UJ9-05 START | 34 | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-05_start.png` @ `14c48af` | OCENIONA DAWNIEJ: ODRZUCONA (FC P01-d, K-014). Zależna od 33 | 1/5 (nast. 2/5) | FC P01-d, POPR01 §1 #17, REJ K-014 |
| UJ9-06 START | 35 | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-06_start.png` @ `14c48af` | OCENIONA DAWNIEJ: ODRZUCONA (FC P01-d, K-015). Zależna od 33 | 1/5 (nast. 2/5) | FC P01-d, POPR01 §1 #18, REJ K-015 |
| UJ9-07 START | 36 | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-07_start.png` @ `14c48af` | OCENIONA DAWNIEJ: ODRZUCONA (FC P01-d + F3, K-016). Zależna od 33 | 1/5 (nast. 2/5) | FC P01-d, POPR01 §1 #19, REJ K-016 |
| UJ9-08 START | 37 start | brak | BRAK OBRAZU. Zależy od 30 i 32 koniec | 0/5 | macierz 5.0 |
| UJ9-08 KONIEC | 37 koniec | brak | BRAK OBRAZU. Zależy od 37 start | 0/5 | macierz 5.0 |
| UJ9-09 START | 38 | brak | BRAK OBRAZU. Zależy od 37 koniec | 0/5 | macierz 5.0 |
| UJ9-10 START | 39 | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-10_start.png` @ `14c48af` | OCENIONA DAWNIEJ: ODRZUCONA (FC P01-d, K-017). Zależna od 33 | 1/5 (nast. 2/5) | FC P01-d, POPR01 §1 #20, REJ K-017 |
| UJ9-11/12 START | 40 | brak | BRAK OBRAZU. Zależy od 37 koniec | 0/5 | macierz 5.0 |
| UJ9-13 START | 41 | brak | BRAK OBRAZU. Zależy od 39 | 0/5 | macierz 5.0 |
| UJ9-14 START | 42 start | brak | BRAK OBRAZU. Zależy od 32 start i 32 koniec | 0/5 | macierz 5.0 |
| UJ9-14 KONIEC | 42 koniec | brak | BRAK OBRAZU. Zależy od 42 start | 0/5 | macierz 5.0 |
| UJ9-15 START | 43 | `poprawki_paczka_02/E01_SC08_UJ9-15_start_v2.png` @ `39dd4dc` (skala dopisana w manifeście `5537cb1`) | PRZYJĘTA (CLEAR) | 2/5 | FC zalegle_1434 (GRAF-API-012), STATUS A, REJ odbiór, BRAMKA |
| UJ9-16 START | 44 (nagł. „W PACZCE POPRAWEK 01 §3.10”) | `paczka_01_21_do_weryfikacji/E01_SC08_UJ9-16_start.png` @ `14c48af` | OCENIONA DAWNIEJ: ODRZUCONA (FC P01-d, niezgoda z CLEAR Evaluatora, F4; K-018). Pełna regeneracja wg §3.10 | 1/5 (nast. 2/5) | FC P01-d, POPR01 §0.1 #21, REJ K-018 |
| UJ9-17 START | 45 | `poprawki_paczka_02/E01_SC08_UJ9-17_start_v2.png` @ `9cc295d` | FAIL + WAIT procesowy. Piksele starej tęczówki pod maską oczu (B-234/B-190); brak promptu i parametrów | 2/5 (nast. 3/5) | FC zalegle_1434, STATUS C, REJ odbiór |

## Podsumowanie liczbowe

| Stan | Liczba | Klatki |
|---|---:|---|
| PRZYJĘTA | 6 | UJ8-22, UJ8-25, UJ8-26, UJ8-30, UJ9-15, UJ8-10 (zgodne z BRAMKA `ODBIORY`) [popr. INWENTARZ-UJ8-10-SYNC r2: +UJ8-10, było 5; FC_r3 w. 5, bramka_klatek.py w. 37] |
| FAIL | 20 | UJ8-01, -02, -03, -04, -05/06, -08, -09, -11, -12, -13, -15 S, -16, -17 S, -18, -21, -23 S, -27 S; UJ9-01, -03 S, -17 |
| WAIT procesowy | 2 | UJ8-14, UJ8-20 [popr. INWENTARZ-UJ8-10-SYNC: UJ8-10 START przeszła do PRZYJĘTEJ (FC GRAF-API-014 r3 w. 5, STATUS sek. A w. 25, bramka_klatek.py w. 37); bilans jak w. 113] |
| WSTRZYMANA | 3 | UJ8-19 (czeka na UJ8-01), UJ8-24 KONIEC i UJ8-29 (czekają na UJ8-24 START v2) |
| OCENIONA DAWNIEJ | 9 | UJ8-23 KONIEC, UJ8-24 START, UJ9-02, -04, -05, -06, -07, -10, -16 (wszystkie ODRZUCONE w FC P01) |
| BRAK OBRAZU | 14 | UJ8-07 S+K, UJ8-15 K, UJ8-17 K, UJ8-27 K, UJ8-28, UJ9-03 K, UJ9-08 S+K, UJ9-09, UJ9-11/12, UJ9-13, UJ9-14 S+K |
| **Razem** | **54** | 45 START + 9 KONIEC |

Przekrój dodatkowy:
- Klatki z jakimkolwiek obrazem na Git: 54 − 14 (BRAK OBRAZU) − 2 (UJ8-19 i UJ8-24 KONIEC, wstrzymane bez obrazu) = **38**.
- Klatki KONIEC: 1 z obrazem (UJ8-23 KONIEC, ocenione dawniej), 1 wstrzymana, 7 bez obrazu.
- Gotowe do wideo według bramki: 6 [popr. INWENTARZ-UJ8-10-SYNC r2: było 5; BRAMKA `ODBIORY` ma 6 wpisów, w. 12; bramka_klatek.py w. 37].

## Rozbieżności i uwagi (liczba 54 się zgadza)
1. Brief §7 mówi o 56 plikach do odesłania (2 bazowe + 45 + 9). Różnica 2 to obrazy bazowe B1 i B2. B2 zastąpiono `M10_mirrored.png` (ECHO-239), a B1 nie ma na Git. Żadnego z nich nie liczę wśród 54 klatek.
2. Na Git są pliki nadmiarowe, wycofane przez nowsze wersje: r1 w korzeniu katalogu (`E01_SC07_UJ8-01_start.png`, `E01_SC08_UJ9-02_start.png`, `E01_SC08_UJ9-03_start.png`), klatki paczki 01 zastąpione przez v2/v3/eksporty, `E01_SC08_UJ9-01_start_1920x1080_r7.png`, UJ8-27 R4 (`klatki_d2_do_weryfikacji/E01_SC07_UJ8-27_start.png`) i UJ8-12 v2. Nie tworzą one dodatkowych klatek.
3. UJ8-29 ma obraz na Git (paczka 01), choć blok 28 jest WSTRZYMANY. Obraz ma odrzucenie FC P01-c.
4. Licznik UJ9-03: STATUS liczy P02 jako 1/5 i pomija r1 (b902682). Dawny POPR01 liczył r1 jako 1. Przyjmuję licznik STATUS, tak jak robi to POPR01 (wiersz „+”).
5. Nieaktualne zapisy w źródłach: STATUS C nadal podaje UJ8-12 jako „wstrzymaną”, a OD_ORK ją zwolnił (PORZADKI-05, FC d6d538c). REJ przy UJ8-14 nadal podaje WAIT geometryczny, który FC_P02_r2 zamknął (zostaje tylko WAIT procesowy).
6. UJ8-10: klatka bazowa jest przyjęta od P01-a, a eksport HD (wymagany produkt) dostał CLEAR w GRAF-API-014 r3 (EVAL_r3 i FC_r3 wydane; metadane `171aca7`). Bramka ją przepuszcza (wpis w `ODBIORY`), dlatego liczę ją jako PRZYJĘTĄ [popr. INWENTARZ-UJ8-10-SYNC: było WAIT procesowy, r3 czekał na EVAL_r3/FC_r3; źródło FC_r3 w. 5, STATUS sek. A w. 25, bramka_klatek.py w. 37–41].


## Aktualizacja 2026-12-10 18:15
UJ8-10 START: eksport HD v2 dostał CLEAR (GRAF-API-014 FC_r3; PNG eed8e95e…b474, metadane poprawione w 171aca7). Klatka przechodzi z WAIT procesowego do PRZYJĘTEJ. Bilans: PRZYJĘTA 6, FAIL 20, WAIT procesowy 2 (UJ8-14, UJ8-20), WSTRZYMANA 3, OCENIONA DAWNIEJ (FAIL P01) 9, BRAK OBRAZU 14. Suma 54.

## Aktualizacja 2026-12-10 19:10
UJ9-17 START R3: FAIL 3/5 (GRAF-API-015 FC), klasyfikacja „drobna poprawka”. Bilans bez zmian: PRZYJĘTA 6, FAIL 20, WAIT procesowy 2, WSTRZYMANA 3, FAIL P01 9, BRAK OBRAZU 14. Suma 54.
