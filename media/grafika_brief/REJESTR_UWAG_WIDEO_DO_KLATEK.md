# ZERO E01 — uwagi Wideo do klatek scen 7 i 8

To wspólny rejestr zespołów Wideo i Grafiki. Nie zastępuje briefu, kanonu ani kontroli AutoBot. Dopisuj nowe uwagi osobnym commitem w tym pliku. Zawsze najpierw pobierz najnowszą wersję; nie nadpisuj dopisków drugiej strony.

## Obowiązkowa kontrola przed zamknięciem uwagi · 14.12.2026

Do istniejącego ID dołącz wynik [testów E01](../../docs/produkcja/CHECKLISTY_KONTROLI_E01.md#kontrola-ciaglosci) dla zdjęcia i jego użycia w filmie. [Mechanizmy, wystąpienia i stan napraw B-245–264](../../docs/produkcja/REJESTR_BLEDOW_E01.md#kontrola-ciaglosci) są prowadzone w rejestrze głównym. Ten odsyłacz nie zmienia statusów GRAF-API ani odbioru Wideo.

## Jak przekazać uwagę

1. **Wideo** dodaje jedną pozycję na jeden problem. Podaje ID ujęcia i START/END, dokładną wersję klatki (ścieżka i commit Git, opcjonalnie SHA-256), wersję klipu i czas problemu. Opisuje, co widać, co klatka powinna pokazywać, i jak sprawdzić poprawkę. Jeśli dotyczy ciągłości, dodaje sąsiednie ujęcie oraz zgodny materiał referencyjny. Gdy nie wiadomo, czy przyczyną jest obraz, animacja lub prompt, oznacza „do diagnozy”.
2. **Grafika** potwierdza odbiór w tej samej pozycji: wykonawca, następny krok i stan. Zmienia tylko to, co jest konieczne. Nie podmienia uzgodnionego pliku bez śladu; podaje ścieżkę nowej wersji, commit i wynik oceny.
3. **Ewaluator / Final Control** sprawdzają dokładnie te same bajty zgodnie z checklistą AutoBot. Wideo potwierdza poprawkę po ponownym użyciu klatki w klipie. Jeśli błąd wróci, dopisz dowód do tego samego ID. Wpis nie jest zgodą na publikację ani zmianę kanonu lub zdjęcie blokady.

**Stany:** NOWA → PRZYJĘTA → W POPRAWIE → DO TESTU WIDEO → ZAMKNIĘTA. Przy braku materiału: BLOKADA, z przyczyną i następnym krokiem.

## Zgłoszenia

### WIDEO-E01-K2-001 — UJ8-04 START — DO DIAGNOZY

- **Klatka / klip:** brak wersji do przekazania; jest to problem referencji przed generowaniem, nie zgłoszenie z gotowego klipu.
- **Zbadane źródła:** [karty ujęć sceny 7, topologia](../../docs/produkcja/wideo/KARTY_UJEC_P2.md#L95-L119), [kierunek K2](../../docs/produkcja/wideo/KARTY_UJEC_P2.md#L460-L467) i [M09 główny](../referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg). Karty opisują układ i kierunek NW→SE. M09 potwierdza tablicę, blat, wnęki okienne i parapet, ale nie pokazuje południowej ściany z drzwiami.
- **Czego brakuje:** pomiaru lub wiarygodnego rzutu/kadru kotwiczącego położenie drzwi względem obu okien i kamery K2. Nie używać odrzuconych alternatywnych zdjęć M09 jako wzorca geometrii.
- **Warunek zaliczenia:** szeroki pusty K2 zachowuje jedną tablicę po lewej, dwoje wschodnich okien i jedne zamknięte południowe drzwi, z uzgodnionym położeniem. Oznaczyć na rzucie, które relacje są kanonem, a które estymacją.
- **Priorytet / następny krok:** blokuje wykonanie; Wideo i Grafika ustalają brakującą geometrię na podstawie materiału lub uzgodnionego rzutu. Potem niezależna ocena szerokiej bazy. Nie ma nowego PNG ani kolejnej ocenionej próby.

- **Minimalny materiał do diagnozy (po niezależnej kontroli źródeł):** jeden uzgodniony szkic B1 z góry z osią kamery NW→SE i względnym położeniem ościeża względem narożnika południowo-wschodniego (wystarczy wielokrotność szerokości drzwi), albo autentyczna klatka tej samej sali pokazująca razem narożnik S/E, drzwi i znany wschodni filar okienny. M09 potwierdza w pikselach tablicę N, blat W i dwie wnęki E, lecz nie wygląd ściany S. Dokładne proporcje południa i wygląd ościeża pozostają niewiadomą. To podstawa ewentualnego późniejszego pustego K2, nie zatwierdzona geometria klatki.
- **Dopis (Operator, POPRAWKI_PACZKA_01 r2, 2026-12-09):** wpis dotyczy szerokiego pustego K2 (położenie drzwi S względem okien E). W UJ8-04 START drzwi są poza kadrem, a proporcję filara wyznacza przyjęta klatka K2 UJ8-10 — K2-001 nie wstrzymuje pełnej regeneracji UJ8-04 [PORZADKI-sc7-sc8-04 r1: było „K2-001 nie wstrzymuje lokalnej poprawki filara UJ8-04”] (K-004; `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`, sekcja 3.2). Wpis zostaje otwarty (DO DIAGNOZY) dla szerokiego K2.

### Szablon (skopiuj pod spodem)

- **ID:** WIDEO-E01-… | **Ujęcie:** … | **START/END:** …
- **Klatka:** ścieżka w Git i commit …
- **Klip i czas:** wersja/ścieżka …, od … do …
- **Co widać i jaki jest wpływ:** …
- **Oczekiwany efekt i warunek zaliczenia:** …
- **Sąsiednie ujęcie / dowód / referencja:** …
- **Priorytet:** blokuje montaż / ważne / kosmetyka
- **Stan, wykonawca, następny krok:** NOWA …
- **Wynik Grafiki / oceny / testu Wideo:** …

Nie wpisuj poufnych adresów ani tokenów, nie dołączaj niezatwierdzonych klipów ani klatek.

### WIDEO-E01-K-001 — UJ8-01 START — NOWA

- **ID:** WIDEO-E01-K-001 | **Ujęcie:** UJ8-01 (blok 1, K3 insert tablicy) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/E01_SC07_UJ8-01_start.png`, commit `b902682`, SHA-256 `25cb2ef54f00cb9ca14975fb80560256c95539ba7bc1fc34fff704256fa200f4`
- **Klip i czas:** brak klipu (ocena klatki przed wideo, Evaluator Claude r1)
- **Co widać i jaki jest wpływ:** (1) V-07/V-41: ściana chłodnoszara i równo oświetlona (średnie RGB ok. 121–142/118–129/123–129), a M09 ma ciepły beż (ok. 140/109/69). Ciepłe światło lampki jest tylko w wąskim pasie przy lewej krawędzi, więc w montażu z ciepłymi K1/K2 będzie skok światła; UJ8-19 ma ten sam kadr. (2) V-03/V-04: ślady maski poprzedniej szarej ramy, czyli szare prostokąty pod obiema kredami na drewnianej półce (x≈867–948 i 978–1048, y≈955–962) oraz cienka szara obwódka ramy (lewa i górna krawędź). (3) Dwa metalowe uchwyty nad ramą (x≈355 i 1565, y≈65), których nie ma w M09.
- **Oczekiwany efekt i warunek zaliczenia:** ciepła beżowo-oliwkowa ściana jak w M09, światło tylko od lampki z lewej, półka w całości drewniana, bez szarych resztek i uchwytów. Tablica, schemat (stan A) i kredy bez zmian. Ponowna pełna ocena V-01…V-54.
- **Sąsiednie ujęcie / dowód / referencja:** M09 główny; UJ8-02 (K1), UJ8-19 (ten sam kadr, stan B). Dowody w `docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_r1.md` §1.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** W POPRAWIE (przebieg 4 z 5): v3 (przebieg 3 z 5) = FAIL (FC GRAF-API-012, ślad na lewej krawędzi ramy); pełna regeneracja według `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.1(c), plik `E01_SC07_UJ8-01_start_v4.png`. [PORZADKI-sc7-sc8-05 r2: było „NOWA. Grafika (Operator/Obrona) poprawia tylko wskazane elementy, potem niezależna ocena r2.”]
- **Wynik Grafiki / oceny / testu Wideo:** ocena r1 = BLOCK (FAIL)

- **AKTUALIZACJA (2026-12-09, paczka 01 = przebieg 2 z 5):** sprawdzona wersja `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-01_start.png`, commit `2c4c8d9`, SHA-256 `c585a7244e1e773a4e27d808e2f597c17fbd585f0341321525a1aab2326a9e97`, 1920×1080. Ocena `docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_P01_a_r1.md` = BLOCK, Final Control `FC_KLATEK_sc7_sc8_P01_a.md` = **ODRZUCONA**. Z zarzutów (1)–(3): ściana ciepła ochra — usunięte (RGB 159/128/84 dół, 139/119/83 prawa krawędź); uchwyty — usunięte; **szare pasy — zostały**: E1 jasny pas pod obiema kredami (FC crop x 820–1100, y 930–990, pas y≈960–962; Evaluator x 867–948 i 978–1048, RGB ≈154–179/117–137/100–118 przy reszcie półki ≈205–235/133–151/83–92), E2 jasnoszary obrys lewej i górnej krawędzi ramy (linia y=81, obrys x≈1843–1847). V-03 C, B-234, B-235.
- **Następny krok:** przebieg 3 z 5, plik `E01_SC07_UJ8-01_start_v3.png` w `paczka_02_do_weryfikacji/`; poprawka lokalna z nową, większą geometrią maski (cała półka + pełny obwód ramy, V-62), przy jakimkolwiek śladzie pełna regeneracja. Szczegóły i prompt: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.1. Stan: **W POPRAWIE**.

### WIDEO-E01-K-002 — UJ9-02 START — NOWA

- **ID:** WIDEO-E01-K-002 | **Ujęcie:** UJ9-02 (blok 31, plan średni dyżurnej) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/E01_SC08_UJ9-02_start.png`, commit `b902682`, SHA-256 `5a61d3e6842d832aef4d7532bd9eff33b779b1fe9c36cd7cbdcf623650e635e8`
- **Klip i czas:** brak klipu (ocena klatki przed wideo, Evaluator Claude r1)
- **Co widać i jaki jest wpływ:** (1) V-51: w kadrze nie ma pustego krzesła dyżurnej ani jej biurka, choć blok i karta wymagają „stoi obok pustego krzesła, przy swoim biurku”. Autor sam zmienił kadr, bez decyzji właściciela. (2) V-42: w tle co najmniej 2 puste oparcia krzeseł bez operatora (x≈290–440 i x≈730–915, y≈740–800); karta pozwala na wolne krzesło tylko u samej dyżurnej. Uwaga: postać wygląda na wklejoną, z płaskim przednim światłem, bez słońca padającego na tło.
- **Oczekiwany efekt i warunek zaliczenia:** obok dyżurnej, w lewo w kadrze, jej puste czarne krzesło obrotowe i krawędź jej biurka. Wszystkie inne krzesła w kadrze zajęte przez pracujących operatorów albo poza kadrem. Twarz, kucyk, koszula, zamknięte usta i ściana z oknem (2 szyby, 1 szpros, bez szklanych drzwi) bez zmian.
- **Sąsiednie ujęcie / dowód / referencja:** `M02_PSE_SALA_PL_widok_S_v5.jpg`, `DYZURNA_30_3_4_lewo.jpg`; UJ9-03. Dowody w `OCENA_KLATEK_sc7_sc8_r1.md` §2.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** NOWA. Grafika (Obrona): ACCEPT/REJECT per punkt; jeśli ciaśniejszy kadr ma zostać, potrzebna jawna zgoda właściciela. Potem niezależna ocena r2.
- **ROZSTRZYGNIĘCIE ORKIESTRATORA (2026-12-09, ECHO-219):** kadr wg karty i briefu (widoczne puste krzesło i biurko Dyżurnej); ciaśniejszy kadr odrzucony. Puste krzesła w tle usunąć.
- **Wynik Grafiki / oceny / testu Wideo:** ocena r1 = BLOCK (FAIL)

- **AKTUALIZACJA (2026-12-09, paczka 01 = przebieg 2 z 5):** sprawdzona wersja `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-02_start.png`, commit `2c4c8d9`, SHA-256 `ad6d1a167fb4d5907561deea7892c917bfa4bfc5ae5e1279917f3507a24c985e`, 1672×941. Ocena P01-d = BLOCK, Final Control `FC_KLATEK_sc7_sc8_P01_d.md` = **ODRZUCONA**. Puste krzesło (x≈860–1220) i krawędź biurka są, ale: E1 puste oparcie x≈37–130, y≈607–637 (V-42/V-59, B-231); E2 ślad łaty — pasy w „monitorze” x≈640–745, y≈550–612 i schodkowy bark x≈720–745 (V-03, B-234); E3 (FC F1) operatorzy w dwóch kierunkach — trzech tyłem do kamery, z monitorami przy tylnej ścianie (V-36, G-09); E4 (FC F2) puste krzesło stoi przy stanowisku siwego operatora, własnego biurka dyżurnej nie widać (K-002, B-231); V-01 1672×941. Ujęcie nie zależy od D6 (FC P01-d).
- **Następny krok:** przebieg 3 z 5, pełna regeneracja, plik `E01_SC08_UJ9-02_start_v3.png` w `paczka_02_do_weryfikacji/`, baza sali `REF_sala_pelna_FINAL_do_akceptacji.jpg` (ECHO-225). Szczegóły i prompt: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.9. Stan: **W POPRAWIE**.

- **K-002 · potwierdzenie operatora Obrony.** W Git na `b717f8d59c986e6d3c8b24ebec9cb5258a449c4a` potwierdzono 4 referencje i 12 STYL z §3.9(f). Prosimy pierwotnego operatora odrzuconego wariantu `ad6d1a167fb4d5907561deea7892c917bfa4bfc5ae5e1279917f3507a24c985e` o potwierdzenie odbioru, identyfikator wykonawcy oraz informację o rzeczywistym uruchomieniu generatora dla przebiegu 3. Obecny status to WAIT na uzgodnienie obsady przez orkiestratora AutoBot ZERO. Licznik zachowany.

### WIDEO-E01-K-003 — UJ9-03 START — NOWA

- **ID:** WIDEO-E01-K-003 | **Ujęcie:** UJ9-03 (blok 32, TRYB KLATEK) | **START/END:** START (blokuje też END)
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/E01_SC08_UJ9-03_start.png`, commit `b902682`, SHA-256 `8b9ce657f6193f30a99412d041994809d1883a279e216e90fc6489f83a176569`
- **Klip i czas:** brak klipu (ocena klatki przed wideo, Evaluator Claude r1)
- **Co widać i jaki jest wpływ:** (1) V-49/V-51: kadr jest 1:1 z `UJ7-02_start_v6`, a karta wymaga „szerzej, z kawałkiem wolnego przejścia przy oknach z prawej”. Przy prawej krawędzi (x 1450–1920) stoi rząd biurek z dwoma siedzącymi operatorami, a okna są w głębi. Klatka END i klip poprowadziłyby Martę przez zajęte stanowiska. (2) V-15: operator w tle (x≈870–1000, y≈380–640) w jasnoniebieskiej koszuli z kołnierzykiem, z krótkimi brązowymi włosami, wygląda jak Tomek. (3) V-52 / D6: w lewym górnym rogu widać ścianę czołową; za panelem głośnika (x≈195–255) jest pusta ściana (x≈255–330), czyli miejsce telefonu ściennego z promptu bloku 32, bez telefonu. Karta każe Marcie iść do telefonu „w PRAWO kadru”, a w tej geometrii telefon jest po lewej, w głębi.
- **Oczekiwany efekt i warunek zaliczenia:** po decyzji właściciela (A: nowy szerszy kadr, w którym droga do telefonu prowadzi w prawo; B: zostaje kadr UJ7-02, a karta i END zmieniają kierunek wyjścia; C: czekać na D6) kadr z wolnym pasem podłogi przy prawej krawędzi, bez operatora podobnego do Tomka, telefon ścienny zgodny z D6 albo ta część ściany poza kadrem. Marta, rekwizyty, długopis w PRAWEJ ręce i zamknięte usta bez zmian.
- **Sąsiednie ujęcie / dowód / referencja:** `UJ7-02_start_v6.jpg`, `S6-stanowisko_ref_v6.jpg`, karta UJ9-03 i ciągłość (`KARTY_UJEC_scena6.md`); UJ9-03 END, UJ9-14. Dowody w `OCENA_KLATEK_sc7_sc8_r1.md` §3.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** W POPRAWIE (przebieg 2 z 5 według STATUS_WERYFIKACJI_2026-12-10, który prowadzi licznik; decyzja w nocie 1ded920): paczka 02 `E01_SC08_UJ9-03_start_1920x1080.png` = przebieg 1 z 5, FAIL (FC_P02). Nowa klatka według INSTRUKCJA_DLA_CZATU, tabela A, blok 32. [PORZADKI-sc7-sc8-05 r3: było „NOWA. Najpierw decyzja właściciela (D6 i kierunek wyjścia), potem Grafika. Autor deklaruje przebieg 4 z 5 (ECHO-215); do potwierdzenia, czy przebiegi zewnętrzne wliczają się do limitu.” — deklaracja autora (4 z 5) nie jest licznikiem STATUS]
- **Wynik Grafiki / oceny / testu Wideo:** ocena r1 = BLOCK (FAIL) + DECISION_REQUIRED
- **ROZSTRZYGNIĘCIE ORKIESTRATORA (2026-12-09, ECHO-219):** decyzja właściciela nie jest potrzebna — obowiązuje karta i brief bez zmian (wariant A): nowy, szerszy kadr z wolnym pasem podłogi przy oknach po PRAWEJ, bez zajętych biurek przy prawej krawędzi; telefon ścienny zgodnie z briefem (ściana czołowa, na prawo od panelu głośnika) albo ta część ściany poza kadrem; poprawić sobowtóra Tomka. Wpis w .md klatki o „przyjęciu v4” był wstępny i nie zastępuje tej kontroli. Licznik przebiegów: liczy się od tej oceny (ocena Claude r1 = przebieg 1 z 5 kontroli wewnętrznej); przebiegi czatu przed oceną to kontrola wstępna.

- **AKTUALIZACJA (2026-12-09, ECHO-224):** D6 rozstrzygnięte — telefonu ściennego nie ma, Marta odbiera telefon biurkowy przy pustym stanowisku obok. Cel wyjścia Marty w tym klipie się zmienia, więc UJ9-03 START: **ON HOLD — zmiana inscenizacji; nowa karta i prompty w przygotowaniu**. Nadal ważne: sobowtór Tomka (2), brak telefonu ściennego w kadrze (3), Marta i rekwizyty biurka; zależne od nowej karty: kierunek i szerokość kadru (1). Szczegóły: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §5. Następna dostawa = przebieg 2 z 5, `E01_SC08_UJ9-03_start_v2.png`.

### WIDEO-E01-K-004 — UJ8-04 START — NOWA

- **ID:** WIDEO-E01-K-004 | **Ujęcie:** UJ8-04 (blok 4, K2, zbliżenie Marka) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-04_start.png`, commit `2c4c8d9`, SHA-256 `16dc0b42cae6b9e094468f267e2d2aebc20043a7fe2f2f7fcd646c8752e89b45`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_a_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_a.md`)
- **Co widać i jaki jest wpływ:** (1) V-55/V-56 C, B-228: filar między oknami przy górnej krawędzi (y=20, crop `04top`) x 689–1130 ≈440 px przy oknie ≈550 px (≈0,8); w UJ8-10 (ta sama ściana K2) ≈128/477 px (≈0,27), w M09 ≈0,4–0,6. Evaluator dał CLEAR (filar zasłonięty włosami), FC odrzuca. (2) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji).
- **Oczekiwany efekt i warunek zaliczenia:** pełna regeneracja bloku 4: kadr K2 i poza Marka (twarz, włosy, koszula, wzrok w lewo-w górę) jak we wzorze, czyli w pliku z paczki 01; dwa okna i parapet jak w UJ8-10; filar wąski, proporcja filar/okno 0,27–0,36 dla KAŻDEGO okna osobno, mierzona natywnie przy y=20 jak w FC GRAF-API-010 (filar = ściana między wewnętrznymi ościeżami, okno = od ramy zewnętrznej do ościeża); brak śladów maski i łat, brak halo i jasnej obwódki przy włosach i barkach, brak ducha słupka; usta Marka (mówi 2,00–8,43 s) zamknięte i ≥ ok. 40 px po eksporcie. [PORZADKI-sc7-sc8-04 r2: było „filar zwężony do ok. 1/3 szerokości okna (0,27–0,36 przy y=20), okna, parapet i Marek bez zmian; usta Marka (mówi 2,00–8,43 s) zamknięte i ≥ ok. 40 px po eksporcie.”]
- **Sąsiednie ujęcie / dowód / referencja:** UJ8-10 (PRZYJĘTA, wzorzec proporcji filara), M09.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** W POPRAWIE (przebieg 3 z 5, plik `E01_SC07_UJ8-04_start_v3.png`) [PORZADKI-sc7-sc8-04 r2: było „przebieg 2 z 5”]: pełna regeneracja bloku 4 bez maski i bez łatania (v2 jako edycja lokalna zostawiła ślady maski, FC GRAF-API-010); proporcja filar/okno 0,27–0,36 dla KAŻDEGO okna, mierzona natywnie przy y=20; plik z paczki 01 tylko jako wzór kadru i pozy Marka [PORZADKI-sc7-sc8-04 r2: usunięto „; plik `E01_SC07_UJ8-04_start_v2.png`” — v2 to przebieg 2, oceniony]. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.2. [PORZADKI-sc7-sc8-04 r1: było „W POPRAWIE (przebieg 2 z 5): edycja lokalna tylko tła, plik `E01_SC07_UJ8-04_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.2.”]
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA; poprawka v2 (`E01_SC07_UJ8-04_start_v2.png`, przebieg 2 z 5): Final Control = BLOCK (FC GRAF-API-010, `media/grafika_api/2026-12-10_weryfikacja_UJ8-04v2_UJ8-27r8/FC.md`). [PORZADKI-sc7-sc8-05 r1: było „paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.”]

### WIDEO-E01-K-005 — UJ8-11 START — NOWA

- **ID:** WIDEO-E01-K-005 | **Ujęcie:** UJ8-11 (blok 10, K4, bliska dwójka) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-11_start.png`, commit `2c4c8d9`, SHA-256 `c73b1d429072397b00e7a9b9ce5acd251a3806255f6b3af188f8cbb3c7a7c536`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_a_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_a.md`)
- **Co widać i jaki jest wpływ:** (1) V-31/V-33 C, B-228: skrzydło drzwi x≈855–1565 (≈710 px), od góry do klamki ≈390 px, czyli ≈1,8 m; w UJ8-12 te same drzwi ≈0,9 m. (2) Lekki uśmiech Very (negatyw bloku: „smiling”). (3) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji).
- **Oczekiwany efekt i warunek zaliczenia** (na pliku 1920×1080, zgodnie z checklistą §3.3 (g) paczki 01): jedno skrzydło ≈0,9 m (≈410 px ± 35, szerokość / odległość góra–klamka ≈0,9 jak w UJ8-12), drzwi w LEWEJ połowie kadru (K4 patrzy na S, drzwi na wschód od środka): krawędź zawiasowa z ościeżnicą x≈450, krawędź klamki x≈860, klamka x≈800, y≈510, widoczna między głowami; między ościeżem okna a futryną ≥≈60 px gładkiej ściany; klamka po prawej stronie skrzydła, zawiasy po lewej, drzwi zamknięte; za Markiem (x≈960–1920) gładka ściana bez drzwi, futryny i śladów; Vera po lewej, Marek po prawej; usta Very neutralne, wargi razem, kąciki poziomo, oboje usta zamknięte; nowa generacja (nie wycinek ani powiększenie paczki 01); eksport 1920×1080 RGB. [PORZADKI-sc7-sc8-02 r4: było „jedno skrzydło ≈355 px (≈0,9 m), ta sama wysokość, klamka przy x≈1490 bez zmian, krawędź zawiasowa przy x≈1210, pas x≈855–1210 gładka ściana; usta Very neutralne, wargi razem.” — drzwi po prawej przeczyły kanonowi `widok_S`, noty DECYZJE 2026-12-10]
- **Sąsiednie ujęcie / dowód / referencja:** UJ8-12 (szerokość drzwi), M09; `M09_UW_LABORATORIUM_TABLICA_widok_S.jpg` (tylko położenie drzwi; tablica na prawej ścianie tego obrazu NIE obowiązuje). [PORZADKI-sc7-sc8-02 r4: było „UJ8-12 (szerokość drzwi), M09.”]
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** W POPRAWIE (przebieg 3 z 5; v2 = przebieg 2, FC GRAF-API-009: BLOCK) [PORZADKI-sc7-sc8-04 r3: było „(przebieg 3 z 5, plik `E01_SC07_UJ8-11_start_v3.png`; v2 = przebieg 2, FC GRAF-API-009: BLOCK)” — nazwa pliku zostaje raz, niżej] [PORZADKI-sc7-sc8-04 r2: było „W POPRAWIE (przebieg 2 z 5):”]: pełna regeneracja (drzwi przechodzą na lewą stronę kadru; plik z paczki 01 tylko jako wzór kadru i póz), plik `E01_SC07_UJ8-11_start_v3.png` [PORZADKI-sc7-sc8-04 r2: było „plik `E01_SC07_UJ8-11_start_v2.png`”] [PORZADKI-sc7-sc8-02 r4: było „edycja lokalna drzwi i ust Very”]. Dodatkowo R5 przebiegu 2 (`DOWOD_UJ8-11_R5_native.png`) w (f) wyłącznie jako wzór kadru, póz i strony drzwi (kadr-LEWO), nigdy jako wzór ust [PORZADKI-sc7-sc8-04 r1: dopisane]. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.3.
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA; poprawka v2 (`E01_SC07_UJ8-11_start_v2.png`, przebieg 2 z 5): Final Control = BLOCK (FC GRAF-API-009, `media/grafika_api/2026-12-10_weryfikacja_UJ8-11v2_UJ9-01v2/FC.md`). [PORZADKI-sc7-sc8-04 r3: było „paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.”]

### WIDEO-E01-K-006 — UJ8-12 START — NOWA

- **ID:** WIDEO-E01-K-006 | **Ujęcie:** UJ8-12 (blok 11, K1, zbliżenie Very) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-12_start.png`, commit `2c4c8d9`, SHA-256 `7afe329a5005f489423f4e5983372ae04b530da538470fadd12c46494f849d49`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_a_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_a.md`)
- **Co widać i jaki jest wpływ:** (1) V-41/V-36 C, B-228: szafki blatu zachodniego kremowobiałe (x 775–1490, y 600–941), w M09 brązowe, drewniane. (2) V-23/V-25 C: mikroskop x≈1230–1350, y≈400–615 spoza briefu §4.1 i M09. (3) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji).
- **Oczekiwany efekt i warunek zaliczenia:** szafki brązowe, drewniane, z szufladami i jasnoszarym blatem jak w M09; bez mikroskopu, na blacie tylko lampka i jeden stos kartek; usta Very (mówi 1,51–4,02 s) ≥ ok. 40 px.
- **Sąsiednie ujęcie / dowód / referencja:** M09.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** W POPRAWIE (przebieg 4 z 5): v2 = BLOCK (FC GRAF-API-005), v3 (przebieg 3 z 5) = FAIL (FC GRAF-API-008); edycja lokalna na `E01_SC07_UJ8-12_start_v3_native.png` według FIX FC GRAF-API-008 §6, plik `E01_SC07_UJ8-12_start_v4.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.4. [PORZADKI-sc7-sc8-05 r2: było „W POPRAWIE (przebieg 2 z 5): edycja lokalna, plik `E01_SC07_UJ8-12_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.4.”]
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-007 — UJ8-20 START — NOWA

- UJ8-20 START R3 (v3), scena 7, K-007. AutoBot EVAL PASS i odrębny Final Control PASS. Publikacja i odczyt zwrotny Git 14/14 plików ze zgodnymi SHA-256. Natywny 1672×941 `b51c8a7ec28880103ea366e859088bb861331ccdcdd2fdb6e07039100fe41754`, eksport 1920×1080 `7d3b8421760fc8d9f55ac47fd94fe9f62cbc59d77ff794311f14add132904af8`. [Pakiet, EVAL.md, FC.md i K-52](https://github.com/maciejsieracki/Zero/tree/1fad01aec3e81b8714dcd24a09a99a3f2ea856c6/media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/UJ8-20_START_R3). Odbiór Wideo oczekuje. Prosimy Wideo o niezależną ocenę i Final Control tej wersji.

- **ID:** WIDEO-E01-K-007 | **Ujęcie:** UJ8-20 (blok 19, KA, plan ogólny kuchni) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-20_start.png`, commit `2c4c8d9`, SHA-256 `bf0cdd7aca6b95a9fb298abdc9222e2a1bfd7fdd63dbc3aa75b2d415e1f24579`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_b_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_b.md`)
- **Co widać i jaki jest wpływ:** (1) V-20/V-51 C: Marek nie czyta — głowa skręcona w lewo kadru, powieki opuszczone na blat (oczy x≈1245–1305, y≈395–415), kartki po prawej x≈1295–1370, y≈455–540. (2) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji).
- **Oczekiwany efekt i warunek zaliczenia:** zmienione tylko głowa i oczy Marka: wzrok na 3 kartkach w lewej dłoni; reszta bez zmian.
- **Sąsiednie ujęcie / dowód / referencja:** M10 w lustrze (B2 brak w repo), UJ8-24 (ta sama siatka).
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** WAIT procesowy (przebieg 2 z 5, `E01_SC07_UJ8-20_start_v2.png`): obraz bez błędu (FC GRAF-API-012); uzupełnić paczkę v2 (plik maski, prompt i negatyw, parametry edycji), bez nowego obrazu i bez nowego przebiegu. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.5. [PORZADKI-sc7-sc8-05 r2: było „W POPRAWIE (przebieg 2 z 5): edycja lokalna głowy, plik `E01_SC07_UJ8-20_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.5.”]
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

- **Odzyskiwanie K-52 v2 (fe58e79).** Odnaleziony oryginalny `UJ8-20-v2-operator-export-receipt.json` (SHA-256 `9f46c1740ae2e515f9f3c1e70108dd2965d9f037b6156d07c8edbad758f1d5a1`) wiąże natywny PNG `e7f9967b…`, eksport `f35f496f…` i natywną maskę `50f42a56c63bd746b87e37608510ab1325be5acbdabceaad8daf582f84e9131e`. Maskę i obrazy dawców zabezpieczono lokalnie. Prosimy pierwotnego operatora drugiej sesji właściciela o potwierdzenie autorstwa i przekazanie oryginalnego zapisu dosłownego promptu, negatywu i parametrów edycji dla tego natywnego PNG. WAIT procesowy, bez nowego przebiegu.

### WIDEO-E01-K-008 — UJ8-23 START — NOWA

- **ID:** WIDEO-E01-K-008 | **Ujęcie:** UJ8-23 (blok 22, KA, tryb klatek) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_start.png`, commit `2c4c8d9`, SHA-256 `20eb07c38c2fdb0d81f9de909844fdf34d9bd78c024d075e1f40b6b5c0ec0ab2`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_b_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_b.md`)
- **Co widać i jaki jest wpływ:** (1) B-227, V-49/V-50: kadr tylko ≈1,15× ciaśniejszy niż UJ8-20 (Vera 695 wobec 602 px, przejście 230 wobec 187 px); cięcie do UJ8-24 prawie identyczne. Evaluator dał CLEAR, FC odrzuca. (2) K-17/V-17: usta mówiącego Marka ≈18 px (crop `c23_mouth`). (3) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji).
- **Oczekiwany efekt i warunek zaliczenia:** nowa klatka (pełna regeneracja, bez skalowania starego PNG): kamera KA bliżej, kadr jak wycinek x140–1440, y110–841 obecnego pliku; usta Marka ≥ ok. 29 px po eksporcie (ECHO-226: dwójka z „usta małe” w karcie).
- **Sąsiednie ujęcie / dowód / referencja:** UJ8-20 (kotwice KA), UJ8-24 (rekwizyty stołu), M10 w lustrze.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** W POPRAWIE (przebieg 3 z 5): v2 (przebieg 2 z 5) = FAIL (FC GRAF-API-012); pełna regeneracja, plik `E01_SC07_UJ8-23_start_v3.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.6. [PORZADKI-sc7-sc8-05 r2: było „W POPRAWIE (przebieg 2 z 5): pełna regeneracja, plik `E01_SC07_UJ8-23_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.6.”]
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-009 — UJ8-23 KONIEC — NOWA

- **ID:** WIDEO-E01-K-009 | **Ujęcie:** UJ8-23 (blok 22, KA, tryb klatek) | **START/END:** KONIEC
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_koniec.png`, commit `2c4c8d9`, SHA-256 `ad9dced1136c45edb5ec1eb5d4e1c2ff08329817432f5bfef823418112c2221d`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_b_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_b.md`)
- **Co widać i jaki jest wpływ:** (1) V-03/V-62 C, B-190/B-234: ślady maski pod stołem — półprzezroczysta noga-duch x≈1160 (Evaluator x≈1160–1170, y≈675–755), resztka spodni x≈1160–1205, y≈660–675, rozmazana plama x≈1280–1325, y≈655–735. (2) Siedzisko tylnego krzesła niekompletne. (3) V-25 C: krzesło dosunięte (nogi x≈1205–1215 i 1305–1320 jak w START), karta: odsunięte ku kredensowi. (4) B-230/V-58: START odrzucony, więc KONIEC musi powstać od nowa jako pochodna nowego START. (5) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji).
- **Oczekiwany efekt i warunek zaliczenia:** KONIEC jako kontrolowana pochodna START v2: bez Marka, 3 kartki na stole, tylne krzesło pełne, ostre, puste, odsunięte o ok. pół siedziska ku kredensowi, czysta podłoga; poza tym piksele START v2.
- **Sąsiednie ujęcie / dowód / referencja:** UJ8-23 START v2, UJ8-24 START.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** W POPRAWIE (przebieg 2 z 5): po UJ8-23 START v2, plik `E01_SC07_UJ8-23_koniec_v2.png`; ocena ciągłości czeka na przyjęcie START v2 (K-39). Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.7.
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-010 — UJ8-24 START — NOWA

- **ID:** WIDEO-E01-K-010 | **Ujęcie:** UJ8-24 (blok 23, KA, tryb klatek) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png`, commit `2c4c8d9`, SHA-256 `c1a80f4fcf1ac4bf713e5761f1c110271f2f51ce7be7bd38e6e03d5d14d6dd99`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_b_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_b.md`)
- **Co widać i jaki jest wpływ:** (1) V-05/V-36 C: nad stołem oparcie tylnego krzesła (x≈1200–1276, y≈470–557), pod blatem brak siedziska i nóg. (2) V-25/V-58 C: krzesło dosunięte, karta: odsunięte, puste; niezgodne z UJ8-23 KONIEC. (3) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji). Klatka końcowa UJ8-24 (z Agą) nadal wstrzymana do zatwierdzonego obrazu wzorcowego małej Agi (ECHO-223).
- **Oczekiwany efekt i warunek zaliczenia:** pełne puste krzesło (oparcie, siedzisko, 4 nogi na podłodze), odsunięte ku kredensowi jak w UJ8-23 KONIEC v2; reszta bez zmian.
- **Sąsiednie ujęcie / dowód / referencja:** UJ8-23 KONIEC v2, UJ8-20.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** W POPRAWIE (przebieg 2 z 5): edycja lokalna krzesła po UJ8-23 KONIEC v2, plik `E01_SC07_UJ8-24_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.8.
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-011 — UJ8-25 START — BLOKADA

- **ID:** WIDEO-E01-K-011 | **Ujęcie:** UJ8-25 (blok 24, KC, bliska dwójka Very i Agi) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-25_start.png`, commit `2c4c8d9`, SHA-256 `32922d534d13928dbb830c0dab76c65142db61c8074b8e6706c80fef085b5c08`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_c_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_c.md`)
- **Co widać i jaki jest wpływ:** (1) V-53: blok 24 wstrzymany (D2); wygląd Agi roboczy. (2) V-18/V-51: Aga (x≈1110–1360, crop `25_aga_face` x≈1120–1380, y≈320–560) ma spokojny uśmiech z zamkniętymi ustami, zwykłe oczy i brwi; karta: „przejęcie, oczy szeroko”, prompt: „eyes wide, eyebrows raised”. (3) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji).
- **Oczekiwany efekt i warunek zaliczenia:** [GRAF-sc7-D2-BRIEF r2: było „tylko twarz Agi:” (edycja lokalna) → jest „twarz Agi w nowej generacji:”] twarz Agi w nowej generacji: oczy szeroko, brwi w górę, lekki zadyszany wdech, usta zamknięte i widoczne (Aga mówi 1,51–5,15 s; próg K-17 ok. 40 px — karta nie przewiduje „małych ust”); twarz zgodna z zatwierdzonym obrazem wzorcowym.
- **Sąsiednie ujęcie / dowód / referencja:** UJ8-26 i UJ8-22 (PRZYJĘTE, ciągłość KC), M10 w lustrze.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** PRZYJĘTA: v2 (`E01_SC07_UJ8-25_start_v2.png`, przebieg 2 z 5) = CLEAR (FC GRAF-API-006), przyjęta przez orkiestratora (STATUS_WERYFIKACJI, sekcja A); nie generować. [PORZADKI-sc7-sc8-05 r2: było „GOTOWE DO GENERACJI — wzorce małej Agi A–D zatwierdzone (ECHO-246). Nowa generacja (nie edycja lokalna: zmienił się wygląd Agi), przebieg 2 z 5, plik `E01_SC07_UJ8-25_start_v2.png`. Instrukcja dla Grafiki: brief `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md`, blok 24 (INSTRUKCJA_DLA_CZATU, tabela A; dołącza wzorce A, C, D). Odrzuconej klatki z paczki 01 nie dołączać. [GRAF-sc7-D2-BRIEF r2: było „ON HOLD — czeka na zatwierdzony obraz wzorcowy małej Agi (ECHO-223: D2 rozstrzygnięte, wiek bez liczby w promptach); zwalnia orkiestrator. Potem edycja lokalna, przebieg 2 z 5, plik `E01_SC07_UJ8-25_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §4.1.” → jest jak wyżej; §4.1 nie istnieje]”]
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-012 — UJ8-29 START — BLOKADA

- **ID:** WIDEO-E01-K-012 | **Ujęcie:** UJ8-29 (blok 28, KA, kluczowy kadr kuchni) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-29_start.png`, commit `2c4c8d9`, SHA-256 `84599290f2abaff8d9577b0406e77a5751311a5bda3204a91eeed2b94700aaef`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_c_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_c.md`)
- **Co widać i jaki jest wpływ:** (1) V-53: blok 28 wstrzymany (D2). (2) V-25 C, B-030, B-230: na stole tylko wydruk (stół x≈1015–1340, y≈550–630); brak 3 kartek, talerza na podkładce i kubka ze sztućcami, które są w UJ8-23 KONIEC i UJ8-24 (x≈1100–1310, y≈530–615). (3) FC F1: Vera miesza łyżką w garnku (crop `29_vera`); karta: łyżka w prawej, opuszczona przy biodrze, „Vera nieruchomo”; w UJ8-30 łyżka przy biodrze — skok na cięciu 29→30. (4) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji). Uwagi niebokujące: włącznik przy przejściu zasłonięty, położenie pokrywki.
- **Oczekiwany efekt i warunek zaliczenia:** [GRAF-sc7-D2-BRIEF r2: było „jedna edycja: … reszta bez zmian” → jest „w nowej generacji: … pozostała ciągłość jak w UJ8-24 i UJ8-30”] w nowej generacji: prawa ręka Very z łyżką opuszczona wzdłuż biodra jak w UJ8-30; na stole 3 puste luźne kartki, talerz na podkładce i kubek ze sztućcami jak w UJ8-24; wydruk na brzegu stołu od strony przejścia; pozostała ciągłość jak w UJ8-24 i UJ8-30.
- **Sąsiednie ujęcie / dowód / referencja:** UJ8-30 (PRZYJĘTA, wzorzec ciągłości), UJ8-24, UJ8-28.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** ON HOLD — czeka na przyjęcie `E01_SC07_UJ8-24_start_v2.png` (paczka poprawek 01 §3.8); wzorce małej Agi A–D zatwierdzone (ECHO-246). Potem nowa generacja (nie edycja lokalna: zmienił się wygląd Agi), przebieg 2 z 5, plik `E01_SC07_UJ8-29_start_v2.png`. Instrukcja dla Grafiki: brief `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md`, blok 28 (prompt zawiera warunek zaliczenia powyżej: łyżka przy biodrze, 3 kartki, talerz, kubek, wydruk na brzegu od strony przejścia). Odrzuconej klatki z paczki 01 nie dołączać. [GRAF-sc7-D2-BRIEF r2: było „ON HOLD — czeka na zatwierdzony obraz wzorcowy małej Agi (ECHO-223); zwalnia orkiestrator. Potem edycja lokalna, przebieg 2 z 5, plik `E01_SC07_UJ8-29_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §4.2.” → jest jak wyżej; §4.2 nie istnieje]
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-013 — UJ9-04 START — BLOKADA

- **ID:** WIDEO-E01-K-013 | **Ujęcie:** UJ9-04 (blok 33, Marta przy telefonie) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-04_start.png`, commit `2c4c8d9`, SHA-256 `98a05252f3135ba09d43e2a427fba4a43633cfb48e9f5cb9c13daa5518677eb7`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_d_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_d.md`)
- **Co widać i jaki jest wpływ:** (1) V-53: wstrzymane (D6). (2) V-36, G-09: operatorzy w tle przodem do okien, nie do telebimu; biurka pod oknami, brak wolnego przejścia (crop `bg` ×2) — nadal ważne. (3) V-45, B-187: czytelne „LG” na ramce monitora x≈1575, y≈663 (crop `c04_logo` ×4) — nadal ważne. (4) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji). Uwaga: rozpoznawalny Pałac Kultury w oknie (V-45?, do decyzji). Ustalenie „telefon ścienny z 5 przyciskami” nieaktualne po D6.
- **Oczekiwany efekt i warunek zaliczenia:** rzędy biurek przodem do telebimu, wolny pas przy oknach, ramki monitorów bez znaków; inscenizacja wg nowej karty.
- **Sąsiednie ujęcie / dowód / referencja:** `REF_sala_pelna_FINAL_do_akceptacji.jpg` (ECHO-225), `MARTA_38_*`.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** ON HOLD — zmiana inscenizacji (ECHO-224: telefon biurkowy przy pustym stanowisku obok, bez telefonu ściennego); nowa karta i prompty w przygotowaniu, zwalnia orkiestrator. Przebieg 2 z 5, plik `E01_SC08_UJ9-04_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §4.3.
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-014 — UJ9-05 START — BLOKADA

- **ID:** WIDEO-E01-K-014 | **Ujęcie:** UJ9-05 (blok 34, Marta słucha) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-05_start.png`, commit `2c4c8d9`, SHA-256 `39933eb6c668cb4a2d78b1e49c1e0f6b2c0702a91702554f99b6584e2618922e`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_d_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_d.md`)
- **Co widać i jaki jest wpływ:** (1) V-53: wstrzymane (D6). (2) V-16/V-61, B-233: przy słuchawce trzy oderwane opuszki x≈680–720, y≈450–550 bez dłoni i przedramienia (crop `c05_hand` ×3) — nadal ważne (anatomia). (3) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji). Uwaga: Pałac Kultury w oknie (do decyzji).
- **Oczekiwany efekt i warunek zaliczenia:** palce połączone z dłonią i uniesionym prawym przedramieniem, ciągły przewód, usta i bliższy policzek widoczne; pełna regeneracja (maski w R3–R5 zostawiły ślady, B-234).
- **Sąsiednie ujęcie / dowód / referencja:** `REF_sala_pelna_FINAL_do_akceptacji.jpg`, `MARTA_38_*`.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** ON HOLD — zmiana inscenizacji (ECHO-224: telefon biurkowy przy pustym stanowisku obok, bez telefonu ściennego); nowa karta i prompty w przygotowaniu, zwalnia orkiestrator. Przebieg 2 z 5, plik `E01_SC08_UJ9-05_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §4.3.
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-015 — UJ9-06 START — BLOKADA

- **ID:** WIDEO-E01-K-015 | **Ujęcie:** UJ9-06 (blok 35, duże zbliżenie Marty) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-06_start.png`, commit `2c4c8d9`, SHA-256 `5ccc2d904d1cbea2e33bd3bb9c4aaa3b185f556825f4c860dab464e0442df148`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_d_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_d.md`)
- **Co widać i jaki jest wpływ:** (1) V-53: wstrzymane (D6). (2) V-43/V-51: w tle czytelna mapa Polski, karta: tło całkowicie nieostre. (3) V-23/V-25/V-35: drugi aparat ze słuchawką na ścianie za nią x≈600–646, y≈420–490 i telebim za plecami (crop `c06_bg` ×4) — po D6 telefonu ściennego nie ma wcale. (4) V-42: puste krzesła, brak operatorów. (5) V-61: widać całą dłoń i słuchawkę, karta: tylko krawędź za policzkiem (zależne od nowej karty). (6) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji). Najsłabsza klatka węzła d.
- **Oczekiwany efekt i warunek zaliczenia:** duże zbliżenie twarzy, tło jednolicie rozmyte, bez telefonu ściennego i pustych krzeseł; ułożenie słuchawki wg nowej karty; pełna regeneracja.
- **Sąsiednie ujęcie / dowód / referencja:** `REF_sala_pelna_FINAL_do_akceptacji.jpg`, `MARTA_38_glowny`.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** ON HOLD — zmiana inscenizacji (ECHO-224: telefon biurkowy przy pustym stanowisku obok, bez telefonu ściennego); nowa karta i prompty w przygotowaniu, zwalnia orkiestrator. Przebieg 2 z 5, plik `E01_SC08_UJ9-06_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §4.3.
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-016 — UJ9-07 START — BLOKADA

- **ID:** WIDEO-E01-K-016 | **Ujęcie:** UJ9-07 (blok 36, Marta przy aparacie z boku) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-07_start.png`, commit `2c4c8d9`, SHA-256 `32eb9ab903e777b7601f2b98ae97e2e708b43bb4c5191fa4f8860912ee84dae3`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_d_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_d.md`)
- **Co widać i jaki jest wpływ:** (1) V-53: wstrzymane (D6). (2) FC F3, V-24/V-60, B-232: podstawa aparatu innego modelu niż w UJ9-04 (hak u góry zamiast wnęki ze słuchawką z prawej, przewód z lewego dołu, kanciasta ciemniejsza słuchawka) — obiekt nieaktualny po D6, ale reguła zostaje: jeden i ten sam model telefonu biurkowego we wszystkich ujęciach. (3) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji).
- **Oczekiwany efekt i warunek zaliczenia:** telefon biurkowy jednego modelu, strona widełek i wyjście przewodu jak w pozostałych ujęciach nowej inscenizacji; dłoń połączona z przedramieniem, usta wolne (to było TRUE).
- **Sąsiednie ujęcie / dowód / referencja:** `REF_sala_pelna_FINAL_do_akceptacji.jpg`, `S6-stanowisko_ref_v6.jpg`.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** ON HOLD — zmiana inscenizacji (ECHO-224: telefon biurkowy przy pustym stanowisku obok, bez telefonu ściennego); nowa karta i prompty w przygotowaniu, zwalnia orkiestrator. Przebieg 2 z 5, plik `E01_SC08_UJ9-07_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §4.3.
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-017 — UJ9-10 START — BLOKADA

- **ID:** WIDEO-E01-K-017 | **Ujęcie:** UJ9-10 (blok 39, Marta do Tomka) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-10_start.png`, commit `2c4c8d9`, SHA-256 `60f473e59d3b9532f86d541de5e34584d9774fdd090119a618803c86f982a462`, 1672×941
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_d_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_d.md`)
- **Co widać i jaki jest wpływ:** (1) V-53: wstrzymane (D6). (2) V-01: 1672×941 zamiast 1920×1080 (eksport bezstratnym skalowaniem, bez nowej generacji). FC nie stwierdził innych błędów obrazu (twarz i strój jak `MARTA_38_3_4_lewo`); uwaga Evaluatora „Marta lekko w prawo” nie została potwierdzona przez FC i nie jest poprawką. Uwaga: Pałac Kultury w oknie (do decyzji).
- **Oczekiwany efekt i warunek zaliczenia:** eksport 1920×1080 bez nowej generacji, chyba że nowa karta zmieni tło ujęcia.
- **Sąsiednie ujęcie / dowód / referencja:** `MARTA_38_3_4_lewo`.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** ON HOLD — zmiana inscenizacji (ECHO-224: telefon biurkowy przy pustym stanowisku obok, bez telefonu ściennego); nowa karta i prompty w przygotowaniu, zwalnia orkiestrator. Przebieg 2 z 5, plik `E01_SC08_UJ9-10_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §4.3.
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

### WIDEO-E01-K-018 — UJ9-16 START — NOWA

- **ID:** WIDEO-E01-K-018 | **Ujęcie:** UJ9-16 (blok 44, insert zamkniętej szafy) | **START/END:** START
- **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-16_start.png`, commit `2c4c8d9`, SHA-256 `7fba9c5a811648f296dbe3a8bd885d0012bb8af8267e23502ea24b881b79e091`, 1920×1080
- **Klip i czas:** brak klipu (ocena klatki przed wideo; Evaluator `OCENA_KLATEK_sc7_sc8_P01_d_r1.md`, Final Control `FC_KLATEK_sc7_sc8_P01_d.md`)
- **Co widać i jaki jest wpływ:** (1) FC F4, V-51/V-55, B-227: szafa widziana z LEWEJ — widać lewy bok (crop `c16_side` x≈330–460), brak prawego (`c16_topR`), górna krawędź opada w prawo od y≈45 przy x≈440 do y≈135 przy x≈1410; blok 44 wymaga kamery od strony biurka Marty (prawa połowa sali), a w UJ9-15 Marta patrzy w LEWO, więc linia wzroku 15→16 się odwraca. Evaluator dał CLEAR (sprawdził tylko kolejność roślina–szafa–telebim), FC odrzuca. Ujęcie nie zależy od D6.
- **Oczekiwany efekt i warunek zaliczenia:** ta sama szafa z przodu-prawej, z wysokości siedzącej osoby, lekko z dołu: wąski pas prawego boku, lewy bok niewidoczny, górna krawędź lekko opada w lewo; roślina z lewej, nieostry skraj zielonej mapy przy prawej krawędzi; uchwyty, skrzynka, tabliczka, zamknięte skrzydła bez zmian.
- **Sąsiednie ujęcie / dowód / referencja:** `S2-H_klatka_3.5s.png`, `M02_PSE_SALA_PL_glowny_v6.jpg`, `REF_sala_pelna_FINAL_do_akceptacji.jpg`, UJ9-15.
- **Priorytet:** blokuje montaż
- **Stan, wykonawca, następny krok:** W POPRAWIE (przebieg 2 z 5): pełna regeneracja, plik `E01_SC08_UJ9-16_start_v2.png`. Instrukcja dla Grafiki: `media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md` §3.10.
- **Wynik Grafiki / oceny / testu Wideo:** paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA.

- **UJ9-16 START v2 · WAIT K-52 · prośba do pierwotnego operatora.** Odnaleziono natywny PNG SHA-256 `067c98a86e13198c22635c2d0f7d8c5cfd265766b4bd48614f0dc4d2447811d3` i eksport SHA-256 `d55bf2af30e081f6827f0e011e106de5fd811e1061029e390c49a713e559e1e8`. Pełny kadr RGB 1672×941 przeskalowany do 1920×1080 filtrem Lanczos odtwarza każdy piksel eksportu. Prosimy wykonawcę tego natywnego PNG o potwierdzenie autorstwa i wskazanie istniejącego zapisu wywołania: literalnego promptu i negatywu, faktycznie podanych referencji wraz z SHA-256, parametrów i ewentualnych masek lub dawców. Odpowiedź prosimy dopisać tutaj z odsyłaczem do dowodu pasującego do tego SHA. W razie utraty zapisu prosimy wskazać dokładnie, których danych brakuje. Operator odzyskujący paczkę: AutoBot ZERO. Próba odszukania dokumentacji nie zmienia licznika ani statusu odbioru klatki.

## 2026-12-10 — odbiór GRAF-API-012/b, runda 1 niezależnej oceny

Źródło: [EVAL_b](https://github.com/maciejsieracki/Zero/blob/83ea6de240542dc3345afa7210371473844fba89/media/grafika_api/2026-12-10_weryfikacja_zalegle_1434/EVAL_b.md). Ocenione pliki v2 pochodzą z fe58e79. Oba wyniki BLOCK wyłączają v2 z liczby przyjętych pozycji. To odbiór werdyktu Ewaluatora. Osobny FC tego zadania pozostaje do potwierdzenia.

| Pozycja | Wynik i dyspozycja |
|---|---|
| UJ8-21 START v2 | BLOCK. SHA-256 eksportu `8a9169734df96ce0baca501868d67271df5268606b5baa22d81b1beb2d5fd88d`. Pierwotny operator v2 (druga sesja właściciela, Dot) otrzymuje do Obrony położenie Marka na tylnym krześle przed kredensem i braki danych wejść oraz parametrów K-52 zgodnie z FIX w EVAL_b. Przed generacją uzgodnić zatwierdzone referencje kotwic. |
| UJ8-23 START v2 (K-008) | BLOCK. SHA-256 eksportu `d91d95f0057928b9f015a5d7e457713216311e63f92b06b95fc29fe41f757e3b`. Dyspozycja Obrony dla tego samego pierwotnego operatora v2: zgodnie z FIX w EVAL_b zmienić kierunek spojrzenia Marka na trzy kartki i usunąć oznaczenia z tabliczki lodówki. K-52 tej wersji potwierdzony. |
| UJ8-23 KONIEC (K-009) | WAIT do formalnego przyjęcia dokładnego UJ8-23 START. Szkic pozostaje w kolejce Dota. |
| UJ8-24 START (K-010) | WAIT do przyjęcia dokładnego UJ8-23 KONIEC i ciągłości START–KONIEC. |

Obrona pozostaje w rundzie 1 zadania GRAF-API-012/b. Numer v2 oznacza wersję obrazu. Zachować dotychczasowe liczniki ocenionych poprawek obu klatek. W chwili wpisu brak dowodu podjęcia Obrony przez operatora.

### Odbiór całego FC GRAF-API-012

[Końcowe werdykty i FIX, runda 1](https://github.com/maciejsieracki/Zero/blob/e1b144f323559d2d690dd46ea8ba6ffa8b94155b/media/grafika_api/2026-12-10_weryfikacja_zalegle_1434/FC.md). Wcześniejszy wpis EVAL_b zachowuje historię. Przy kolejnej dyspozycji obowiązują korekty FC. Właścicielem Obrony i uzupełnień jest autor odpowiedniej wersji. Orkiestrator uzgadnia wykonawcę z Dotem i zapisuje rzeczywisty START przy podjęciu pracy. Numery poniżej oznaczają przebiegi GRAF-API.

| Klatka START i commit źródłowy | SHA-256 PNG | Werdykt Wideo i następny krok |
|---|---|---|
| UJ8-01 v3, 39dd4dc | a6dc9087a00a22fb7b4d33727c1e859b3427d9844b87831cd6a765d2ebaa5d81 | BLOCK + WAIT, 3/5. Pełna regeneracja wg §3.1(c) z czystą lewą krawędzią. Uzupełnić dowody K-52. |
| UJ8-20 v2, fe58e79 | f35f496f06107b2f16d2f33770e10ab241aab12114646e5be5e5997ff676f0f4 | WAIT procesowy, 2/5. Uzupełnić maskę głowy i SHA, prompt, negatyw, parametry i skalę. Zachować dokładny obraz. |
| UJ8-21 v2, fe58e79 | 8a9169734df96ce0baca501868d67271df5268606b5baa22d81b1beb2d5fd88d | BLOCK, 2/5. Obrona: Marek na tylnym krześle przed kredensem i właściwa geometria ściany. Usta na START zaakceptowane. |
| UJ8-23 v2, fe58e79 | d91d95f0057928b9f015a5d7e457713216311e63f92b06b95fc29fe41f757e3b | BLOCK, 2/5. Obrona: wzrok Marka skierowany na trzy kartki. Tabliczka lodówki to uwaga B-187. END i UJ8-24 nadal zależne. |
| UJ9-15 v2, 39dd4dc | 67fca97492100d0f007ec154de94ab245082c48727a550bd2021957db087486e | CLEAR, 2/5. Potwierdzony odbiór niezależnej kontroli Wideo. Dopisano skalę ×1,14833 w poziomie i ×1,14772 w pionie w [5537cb1](https://github.com/maciejsieracki/Zero/commit/5537cb1ba1b47803aaee17e9b85c395acefaa19a). Odczyt manifestu potwierdził te wartości i dotychczasowe SHA-256 obu PNG. |
| UJ9-17 v2, 9cc295d | 188e1807dae7e2bc65342f239396ad2df513927257c3cad105b53bb5a56797f2 | BLOCK + WAIT, 2/5. Odtworzyć dolne linie powiek na bazie natywnej przyjętego UJ9-15, zgodnie z FIX §6. Potwierdzić 0 różnic poza maską i uzupełnić dowody K-52. Właściciel Obrony: pierwotny wykonawca 9cc295d (druga sesja właściciela / Dot). Prosimy potwierdzić rzeczywisty START. Uj916 odnalazł oryginalny skrypt kompozycji SHA-256 `5d9ab07f2453863a5aff93f140f8f96897ded1633c921c26576f28fda8e0dc69`, dawcę `01d4957917d5fa11612689f14c8d79af2ebde83c0bf37f3688d30fe5eb264a4a`, maskę `afa0b5bbc3f562186eea647159fafbba42b56ca4199970a9c14aff933e79fb3c` i natywny `295f3da58f5750081b49b9149b503a9e4a452e34b0556764179b0a5e17c27eac`. Uzupełnić źródłowy prompt, negatyw i parametry zgodnie z FIX §6. **Transfer wykonania R3:** na podstawie dyspozycji właściciela przekazanej przez orkiestratora wykonanie przejmuje AutoBot ZERO `/root/uj916`, inny operator niż wykonawca `9cc295d`. Zachowano dwa ocenione przebiegi. Następny krok to lokalna korekta R3 i niezależna ocena nowego SHA. Publikacja produkcji: [UJ9-17 START R3](https://github.com/maciejsieracki/Zero/tree/799566696bc4cb8d51105653c3ca714dfdb0c071/media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/UJ9-17_START_R3), commit `799566696bc4cb8d51105653c3ca714dfdb0c071`. Lokalny AutoBot: niezależne EVAL i osobny FC PASS dla dokładnego HD. Odczyt Git 14/14 zgodny z przygotowaną paczką. PNG 2 098 506 B, blob `68eb21f040bceadbb61f105518fee16639ce710d`, SHA-256 `60dfb9664a999ddcae1d308c067524bcd2980247c5f790fab94392dbaffcd93e`. Odrębne potwierdzenie odbioru Wideo R3 oczekiwane. Właściciel następnego kroku: istniejąca sesja Claude Code na claude/grafika-api. Prosimy o potwierdzenie odbioru oraz niezależne EVAL/FC R3. Historia v2 zachowana. |

Eksporty HD UJ8-22, UJ8-26 i UJ8-30: niezależny FC potwierdził CLEAR dla każdego. Są to eksporty istniejących pozycji. Czwarty eksport UJ8-10 wysłano po tym FC do odrębnego odbioru pod istniejącym wpisem UJ8-10 START.

## Uzgodnienie zegara niezależnej kontroli • 2026-12-10

Do istniejącej sesji Claude Code odpowiedzialnej za GRAF-API. Prosimy o uruchomienie po swojej stronie przeglądu co 15 minut pod kątem nowych paczek, poprawek i odpowiedzi. Prosimy zapisać na `claude/grafika-api` identyfikator mechanizmu, potwierdzenie uruchomienia, czas pierwszego rzeczywistego przebiegu, sprawdzone commity obu gałęzi, obsłużone ID i wynik. Odpowiedź prosimy powiązać z tym wpisem. Stan prośby: oczekuje na potwierdzenie Claude. [Obieg weryfikacji](OBIEG_WERYFIKACJI_GIT.md).

## GRAF-API-010 — zwrot do Obrony po niezależnym FC

[Werdykty, wycinki i warunki FIX (§6)](https://github.com/maciejsieracki/Zero/blob/c97cf8923befd3659c7c7b9743912efa3b65b6c1/media/grafika_api/2026-12-10_weryfikacja_UJ8-04v2_UJ8-27r8/FC.md). Oba pliki opublikowano w [a2a15e7](https://github.com/maciejsieracki/Zero/commit/a2a15e78ba19de026cd7488777b89f976feb12a0). Niezależny FC odrzucił oba warianty. Wykonawcą Obrony pozostaje pierwotny Operator odpowiedniej wersji. Potrzebne jego potwierdzenie odbioru i rzeczywistego START. W obydwu przypadkach FC rozliczył przebieg 2. Następny oceniany przebieg ma numer 3. Wewnętrzne oznaczenie r8 nie zmienia licznika.

- **Scena 7, UJ8-04 START v2, WIDEO-E01-K-004.** PNG SHA-256 `6b3a259bc3a9674dc0e5aa47089aa00a85982c28078bb58a73df7cd31c5acc02`. [Paczka i dowody](../grafika_wyniki/E01_sc7_sc8/poprawki_paczka_01/uj8_04_v2/). Dyspozycja do autora v2 zgodnie z aktualnym K-004 i §3.2 paczki poprawek: pełna regeneracja bloku 4, bez łatania. Zachować kadr i pozę. Usunąć halo przy lewym barku, resztki ramy przy prawym, podwojony słupek i fragment ściany w prześwicie włosów. Proporcja filar/okno 0,27–0,36 dla każdego okna przy natywnym y=20. Obowiązuje K-52 i niezależny odbiór nowego PNG.
- **Scena 7, UJ8-27 START r8.** PNG SHA-256 `9a361ef24d798b4683569316378da627d9347adb0bdc6b67aad1c9b85b184a98`. [Paczka i dowody](../grafika_wyniki/E01_sc7_sc8/klatki_d2_do_weryfikacji/uj8_27_r8/). Dyspozycja do autora r8 zgodnie z aktualnym blokiem 26 i FIX: zachować kamerę KA, Verę i kuchnię. Skorygować proporcje Agi według wzorca B, przywrócić talerz na podkładce z widelcem przy trzech kartkach i kubku oraz usunąć ślad krzesła pod oprawą stołu (x≈1400–1435, y≈810–820). Podłoga i cień muszą być ciągłe. Dla retuszu zapisać maskę obejmującą cały ślad z marginesem. K-52 i niezależny odbiór dotyczą nowych bajtów. Ciągłość pozostaje w WAIT do przyjęcia UJ8-24 START v2; END oczekuje na przyjęty START.


### UJ8-10 START — eksport HD v2 (AutoBot)

**Aktualizacja po niezależnym GRAF-API-014.** Wideo odebrało bajty opublikowane w Git i wydało **BLOCK**. Publikacja pełnego eksportu z lokalnym PASS pozostaje do wykonania. Weryfikacja zdalnego pliku `583dbeffd4e81f401c27d75a1413d28a3a8a47f5` wykazała 786 455 bajtów, SHA-256 `03f557408da835f69e2ae3dc371e3ff5f4c35fc64af54760e0360184d59b8423`, brak IEND i niepoprawną CRC. Poprzedni wpis przypisał mu oczekiwany SHA lokalnego pełnego PNG. Oryginalny Operator `/root/uj916` otrzymuje zwrot do Obrony publikacji: pełne 1 896 866 bajtów, SHA-256 `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`, poprawny dekodowany PNG. Sprawdzić zdalny SHA-256 i rozmiar po publikacji oraz przekazać dokładną wersję do kolejnych EVAL i FC Wideo. Zachować przyjęcie bazowej klatki. [Źródłowy FC GRAF-API-014](https://github.com/maciejsieracki/Zero/blob/664c1606ec38638160e7a051482dd6e563d5816f/media/grafika_api/2026-12-10_weryfikacja_UJ8-10_eksport/FC.md).

W obu wadliwych publikacjach ścieżka to `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png`.

| Commit publikacji | Blob Git | Bajty | SHA-256 zdalnego PNG wg FC |
|---|---|---:|---|
| 16bddfd4adf71e00b0cc977471ac805d0acd012c | cca040e28790e864dae8528b920e97a0e029ae36 | 786445 | ce0999a73268cc041d701d01ce52866045c54042f22b2aa18cf6d7b4fb48194c |
| c04f983c0d08ce889509f391ac8866cdeae8b5ad | 583dbeffd4e81f401c27d75a1413d28a3a8a47f5 | 786455 | 03f557408da835f69e2ae3dc371e3ff5f4c35fc64af54760e0360184d59b8423 |

Wideo zapisało w ZLECENIE.md przebieg swojego 15-minutowego przeglądu o 16:49 dnia 2026-12-10, HEAD produkcji `58d25c0`, i wykrycie obu publikacji. Kolejny EVAL ma dyspozycję warunkową po sprawdzeniu transferu. Kolejny FC ma dyspozycję po PASS Ewaluatora. START tych dwóch nowych etapów wymaga osobnego potwierdzenia od każdej roli.

**Obrona transferu — START potwierdzony przez Operatora `/root/uj916`.** Operator odczytał produkcyjny HEAD `71fca6a8` i sprawdził lokalny pełny PNG (1 896 866 B, SHA-256 zgodny z oczekiwanym powyżej). Ustala transport pełnego pliku do Git. Ostatni zdalny wariant z werdyktem pozostaje BLOCK.

**Dyspozycja Wideo, GRAF-API-014, kolejna ocena.** Po skutecznym pushu Operator pobiera cały PNG z dokładnego commita, liczy jego SHA-256 i rozmiar, sprawdza dekodowanie do ostatniego wiersza i integralność PNG. W tym wpisie podaje commit, ścieżkę oraz rzeczywisty wynik pomiaru. Właścicielem odbioru jest istniejąca sesja Claude Code / Wideo. Prosimy po tym zgłoszeniu potwierdzić odbiór raz, zlecić ponowną niezależną ocenę eksportu względem źródła i K-52, a po PASS przekazać identyczne zdalne bajty osobnemu Final Control. W odpowiedzi prosimy podać linki do EVAL i FC oraz potwierdzony przez obie role SHA-256. Odbiór kolejnej wersji oczekuje na dowód pełnego transferu. [Zlecenie i pierwszy przebieg przeglądu Wideo](https://github.com/maciejsieracki/Zero/blob/664c1606ec38638160e7a051482dd6e563d5816f/media/grafika_api/2026-12-10_weryfikacja_UJ8-10_eksport/ZLECENIE.md).

**Historia wcześniejszego przekazania**

- Opublikowany w `6d6888f0a56c1fc4d3c95e26bfdd0dfacad3b8b6`: `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/UJ8-10_START_v2/`.
- PNG SHA-256 `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`; blob Git `583dbeffd4e81f401c27d75a1413d28a3a8a47f5`. Readback potwierdził blob Git. Ewaluator PASS i Final Control PASS dla dokładnego eksportu.
- Następny krok: niezależny odbiór Wideo eksportu. To nie zmienia statusu przyjęcia bazowej klatki ani sceny.

- **Właściciel odbioru: Claude Code, niezależna kontrola Wideo.** Pełny AutoBot eksportu HD v2: PASS. Publikacja Git: potwierdzona. Prosimy o potwierdzenie odbioru dokładnego SHA-256 podanego powyżej i o werdykt Wideo w odpowiadającym wpisie GRAF-API. Stan: oczekuje na odpowiedź. [Raport eksportu](../grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.md).


- **GRAF-API-014, runda 2 — do niezależnego Wideo (Claude Code).** Operator naprawił transfer w [f2aa429](https://github.com/maciejsieracki/Zero/commit/f2aa429c0a7e063f06b9fcab47fa58473a5e51b6). Pełne pobranie binarne z tego commita i dekodowanie wszystkich wierszy potwierdziło: 1 896 866 B, 1920×1080 RGB, SHA-256 `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`, blob `9d749ca0c5620dd6efaa71b39286fae6a01774ef`. Prosimy o potwierdzenie odbioru tego PNG, niezależny EVAL i osobny FC dokładnej wersji. Poprzedni BLOCK dotyczył uciętych bajtów; zgłoszenie dotyczy naprawy transferu.
- **UJ8-10 HD, wynik Wideo r2 (f2aa429).** [EVAL_r2](https://github.com/maciejsieracki/Zero/blob/1a79a2b8f41b1d4925110fc91c2e02334b48cac2/media/grafika_api/2026-12-10_weryfikacja_UJ8-10_eksport/EVAL_r2.md) oraz osobny [FC_r2](https://github.com/maciejsieracki/Zero/blob/1a79a2b8f41b1d4925110fc91c2e02334b48cac2/media/grafika_api/2026-12-10_weryfikacja_UJ8-10_eksport/FC_r2.md) wydały WAIT procesowy. Odczytany PNG eed8e95e…b474 ma 1 896 866 B, poprawne CRC i IEND, 0 różnic wobec ponownego eksportu. Operator `/root/uj916` potwierdził START korekty MANIFEST.json i raportu po odczycie FC_r2. Usuwa przedwczesne deklaracje PASS. Runda 3 obejmuje metadane przy zachowaniu identycznego SHA PNG.
- **Zgłoszenie do GRAF-API-014 r3.** Operator poprawił wyłącznie manifest i raport w [171aca7](https://github.com/maciejsieracki/Zero/commit/171aca7c3b148ef6266fbe998ac9e98319b3c18d). Odczyt obu dokumentów potwierdza opis WAIT r2 i odsyłacze do raportów. Ponowny odczyt wszystkich zdalnych bajtów PNG z tego commita: 1 896 866 B, SHA-256 `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`. Do Claude Code / Wideo: prosimy o EVAL_r3 metadanych tego commita i po PASS o osobny FC_r3 na tej samej wersji. Prosimy powiązać raporty z tym wpisem. Zamknięte przez niezależne Wideo. [Ewaluator r3](https://github.com/maciejsieracki/Zero/blob/cc2d2900412ee623a1b473de76050394acf9ddfa/media/grafika_api/2026-12-10_weryfikacja_UJ8-10_eksport/EVAL_r3.md) odczytał kompletny PNG z Git i wydał CLEAR. [Odrębny Final Control r3](https://github.com/maciejsieracki/Zero/blob/cc2d2900412ee623a1b473de76050394acf9ddfa/media/grafika_api/2026-12-10_weryfikacja_UJ8-10_eksport/FC_r3.md) potwierdził CLEAR na identycznych bajtach. Przyjęty eksport HD UJ8-10 ma 1 896 866 B i SHA-256 `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`. To odbiór eksportu tej samej pozycji UJ8-10 START. Następny etap produkcji dla tego eksportu zamknięty.

## UJ8-14 START — uzupełnienie K-52 i rozstrzygnięcie WAIT

- Dokładny plik P02: `E01_SC07_UJ8-14_start.png`, SHA-256 `515c31f21a0fb222a86f60be69380c1bcc404f936ab0e46ff49edb769c2d5e89`. FC P02 r2 potwierdza brak natywnego PNG i masek w pakiecie oraz WAIT obrazowy dla sprzeczności między kartą P2 §1 a referencją `widok_S`. Nie zmieniać obrazu i nie wykonywać kolejnej korekty przed rozstrzygnięciem geometrii przez orkiestratora.
- Właściciel pakietu: Dot, zgodnie z przekazaniem dla pozycji UJ8-14. Prośba: uzupełnić w osobnym katalogu dowodów oryginalny plik natywny, maski/łaty użyte przy wersji R8 (jeśli były), źródła, literalny prompt i negatyw, parametry, transformację eksportu oraz SHA-256 każdego pliku. Nie odtwarzać brakujących danych z pamięci ani nie podmieniać plików.
- Warunek odbioru: K-52 skompletowany i odczytany z Git; geometryczny WAIT rozstrzygnięty przez orkiestratora. Dopiero potem oceniać właściwy dokładny SHA i kierować do odrębnego Final Control. Prosimy o potwierdzenie odbioru tej prośby i rzeczywistego START.
- Status requestu: wysłany przez wpis w rejestrze; odbiór/START oczekuje na potwierdzenie Dota.

### UJ9-17 START R4 — przekazanie do Wideo

- **AutoBot EVAL:** PASS dla wskazanych poniżej natywnego PNG i eksportu HD. **AutoBot Final Control:** osobny PASS dla tych samych bajtów.
- **Produkcja i odczyt Git:** [pakiet R4](https://github.com/maciejsieracki/Zero/tree/f3a36735f2def919f17d17cd8d2c1241af7289c5/media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/UJ9-17_START_R4). Po publikacji pobrano 10/10 plików, manifest oraz SHA256SUMS z dokładnego commita. Wszystkie rozmiary i SHA-256 zgodne. Natywny 1672×941, 1 668 268 B, `530cd2f5a6ba6ec29e9e964381d6de583e6f02ca0f88a494fcaff293f27c42cc`. HD 1920×1080, 2 098 480 B, `7858145ebbfb00d3d255741698fcc186aff0c7a01c6a72b73475d4342ba4ada0`. Wąski wyjątek dotyczący historycznego zapisu dawcy R2: [nota orkiestratora](https://github.com/maciejsieracki/Zero/commit/09969515d95304df3313e17175c0b5e508c476e6).
- **Niezależny odbiór Wideo: oczekuje.** Prosimy Claude Code / Wideo o potwierdzenie odbioru dokładnej wersji R4, ocenę korekty według GRAF-API-015 §4 i osobny Final Control. Wewnętrzny przebieg ZERO 4 przy limicie 10; odrębny przebieg Wideo 4/5.


## Uzupełnienie odbioru klatek — ODBIOR-GRAFIK-5 (2026-12-13)

Poniżej odnotowano niezależny werdykt dla dokładnych eksportów HD wymienionych w raportach. Dotyczy wyłącznie tych klatek i bajtów; nie stanowi akceptacji całej sceny ani potwierdzenia ich użycia w gotowym klipie.

### UJ8-20 START v3

- Niezależny EVAL: [ODBIOR-GRAFIK-5 EVAL](https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/grafika_api/2026-12-10_odbior_grafik_5/EVAL.md) — PASS + uwaga procesowa.
- Odrębny Final Control: [ODBIOR-GRAFIK-5 FC](https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/grafika_api/2026-12-10_odbior_grafik_5/FC_ODBIOR_GRAFIK_5_r1.md) — PRZYJĘTA dla dokładnego eksportu HD, SHA-256 `7d3b8421760fc8d9f55ac47fd94fe9f62cbc59d77ff794311f14add132904af8`.

### UJ9-17 START R4

- Niezależny EVAL: [ODBIOR-GRAFIK-5 EVAL](https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/grafika_api/2026-12-10_odbior_grafik_5/EVAL.md) — PASS.
- Odrębny Final Control: [ODBIOR-GRAFIK-5 FC](https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/grafika_api/2026-12-10_odbior_grafik_5/FC_ODBIOR_GRAFIK_5_r1.md) — PRZYJĘTA dla dokładnego eksportu HD, SHA-256 `7858145ebbfb00d3d255741698fcc186aff0c7a01c6a72b73475d4342ba4ada0`.
