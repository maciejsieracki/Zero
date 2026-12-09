# E01 — Scena 6 [w filmie: scena 8] (Centrum PSE, popołudnie, T−9 [decyzja 2026-12-06; było: T minus 9 dni]): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ09_scena6.md` (kwestie, kolejność, akcja: sek. 2, 3A–3G, 5, 6, 7), okna ust z realnego
audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (TYLKO sekcja „## UJ09_scena6”), mowa netto
`docs/produkcja/audio/E01_czasy_realne.json` (E01-S06-001…008), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`
(§0, §3, §9, §11, §12, §14, dodatki ECHO-103), wzór `KARTY_UJEC_P1.md`; ta sama sala i ta sama zmiana w `KARTY_UJEC_sceny_2.md`
i `KARTY_UJEC_scena5.md`. Obrazy referencyjne obejrzane na planszach `/tmp/claude-0/plansze/UJ09_scena6_sala1.jpg`,
`_sala2.jpg`, `_marta.jpg`, `_tomek_dyzurna.jpg`, `_szafa.jpg` (ta ostatnia: wycinek szafy z `M02_PSE_SALA_PL_glowny` i klatki
z gotowych klipów S2-H 2,0 s / 3,5 s i S2-L). Ten plik niczego nie generuje i nic nie kosztuje.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 8** (dawna scena 6, UJ9) — druga niegotowa sekwencja po scenie 6; szczegółowa analiza: `ANALIZA_gotowosci_scena8_PSE_Ares.md` (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

Ta sekcja jest nadrzędna wobec sekcji 0–7 tej karty tam, gdzie się z nimi różni. Każdy punkt ma źródło (ECHO z `autobot/DECYZJE.md` albo plik oceny). Treść scenariusza i dialogów bez zmian. Zestawienie wszystkich kart: `docs/produkcja/wideo/PRZEGLAD_planow_po_scenach_0-6.md`. Koszt 0, nic nie generowano.

### A0.1 Zasady ogólne z produkcji scen 0–6 i T−10

- **Klatki i referencje:** od wznowienia prac obrazy (klatki startowe, ostatnie klatki, poprawki referencji) robimy przez API GPT; Seedream tylko jako zapas. Płatnie zlecamy wyłącznie wideo, zawsze za zgodą z kwotą. Wszędzie, gdzie ta karta podaje „Seedream, ok. 0,04 USD”, czytaj „GPT (opłacone z góry), test na jednym obrazie przed pierwszą serią” [ECHO-141, ECHO-201].
- **Kolejność pracy:** audio sceny → pomiar → oś czasu w scenariuszu i karcie → klatki (Operator → niezależny Evaluator → Final Control wg checklisty, jedna automatyczna runda poprawek) → plansza z dużymi białymi podpisami I werdyktami Evaluatora → „tak” właściciela → wideo po jednym ujęciu [ECHO-153, ECHO-155, ECHO-164 Q02, ECHO-187; `FINAL_CONTROL_S6_klatki_i_scenopis.md` pkt 4; B-158, B-169].
- **Czasy mowy:** okna ust liczone z pomiaru pliku (próg −35 dBFS, ramki 10 ms), nie z szacunku; rozbieżność > 40 ms względem karty poprawiamy PRZED generowaniem; dźwięk kwestii startuje w klatce otwarcia ust; w razie rozjazdu zwalniamy obraz (≤ ok. 30 %) tylko w oknie mowy, głosu nigdy nie przyspieszamy [ECHO-153, ECHO-180; `AUDYT_czasow_dialogow_E01.md`; B-131].
- **Tempo dialogu:** odpowiedź zaczyna się ≤ 1,0 s po końcu poprzedniej kwestii; dłużej tylko przy akcji lub ciszy zapisanej w scenariuszu. Fragmentów bez dialogu (przejścia, chodzenie, drzwi, gesty) NIE skracamy bez polecenia właściciela [ECHO-172, ECHO-176; B-133, B-134].
- **Rekwizyty:** liczba i stan każdego rekwizytu identyczne we wszystkich klatkach i klipach; w poleceniu podajemy liczbę wprost („exactly two sheets of paper”); Evaluator liczy je na każdej klatce [ECHO-182].
- **Strony w poleceniach:** w układzie kadru („frame-left / frame-right”), strona anatomiczna tylko dodatkowo; telefon przy uchu ekranem do policzka [`DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` pkt 3–4].
- **Zachowanie postaci:** akcja dzieje się w Polsce/Europie — nikt się nie kłania (w poleceniu „no bowing”), ukłon w klipie = cięcie albo odrzucenie [ECHO-190].
- **Dźwięk:** mowa ok. −20,5 LUFS na odcinkach mowy, szczyt ≤ −1 dBTP, bez limitera na mowie; tło jako cichy szum pod dialogiem (wzorzec sceny 6 v4: tło −6 dB, klawiatura łącznie −12 dB względem pierwszych podglądów); efekty na zmierzone klatki zdarzeń, najpierw z biblioteki [ECHO-179, ECHO-185, ECHO-188, ECHO-199; `docs/produkcja/audio/POMIAR_poziomow_E01_sc0-6.md`].
- **Muzyka:** w miksie każdej sceny (zapisy „bez muzyki” w tej karcie dotyczą tylko poleceń dla generatora wideo — klip bez muzyki); kształt 50 % do pierwszej kwestii → 30 % pod dialogiem → 50 % po ostatniej, rampy 0,5 s; poziom względem pliku muzyki ok. −18,8 dB poza dialogiem i −23,2 dB pod dialogiem; najpierw przegląd `media/muzyka/E01/`, generowanie dopiero, gdy scena jest w produkcji [ECHO-169, ECHO-171 Q18, ECHO-173, ECHO-174, ECHO-179, ECHO-184]. Opis muzyki w `docs/produkcja/audio/MUZYKA_E01_opis_scen.md` jest starszy niż Q18 B — przy sprzeczności obowiązuje ECHO.
- **Skróty w nagraniach:** czytane fonetycznie po polsku (WHO = „wu-ha-o”); w tekście dla generatora głosu zapis fonetyczny, na ekranie zapis literowy [ECHO-189].
- **Pełna sala PSE:** przy każdym biurku w kadrze siedzi pracujący operator; wolne są wyłącznie miejsca ustalone dla tej sceny (niżej); nikt z tła nie stoi i nikt nie przypomina Marty ani Tomka; gęstość ludzi zgodna z planem ogólnym sceny. Zapisy „2–3 operatorów daleko w głębi” w tej karcie są nieaktualne [ECHO-160, ECHO-167, ECHO-170].
- **Referencje sali:** pełna sala `media/referencje/miejsca/M02_PSE_SALA_PL_*_v6` (i _v3–_v5 wg `OCENA_referencji_sali_pelnej_runda5.md`, PASS) — plansza `REF_sala_pelna_FINAL_do_akceptacji.jpg` CZEKA na akceptację właściciela [ECHO-201]; tylko warianty „PL” (bez „PL” na telebimie jest mapa Japonii) [B-058].
- **Stanowisko i stałe błędy generatora w tej sali:** jeden telebim (nigdy dwa), jeden telefon stacjonarny na biurku Marty przy PRAWYM monitorze, geografia jak kanon tła `media/scena5/klatki/UJ7-11_start_v5.jpg` (telebim z lewej kadru, okna w głębi i z prawej), sala nie może wyjść w lustrze; drzwi sali SZKLANE, zamknięte [`DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` pkt 2, 5, 7, 9; `OCENA_klatek_S6_runda1.md`].
- **Napis czasu:** jeśli scena ma napis, to w formacie „T−9” (litera T, znak minus U+2212, liczba; bez „dni”, bez „minus”), na początku sceny, w montażu [decyzja właściciela 2026-12-06 w `DECYZJE_karty_ujec.md`; scenariusz E01 L89–90; B-151]. Scenariusz ma ten nagłówek na początku sceny, więc napis jest częścią kanonu (nota produkcyjna scenariusza, ECHO-107).

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Kwestia UJ9-10 niezgodna z kanonem** [ECHO-213 r3: było — opis stanu sprzed nagrania; jest — `E01-S06-006_v4.mp3` z „Z Piotrem też.” w zaakceptowanym audio v3, okno 1,50–7,65, A0.4]**:** scenariusz (ECHO-111, 8A) — „Ares IV milczy od czterdziestu ośmiu godzin. ESA nie ma kontaktu. **Z Piotrem też.**”; plik E01-S06-006 kończy się na „…nie ma kontaktu.” (mowa 0,09–4,42 s). Nowe nagranie (głos Alicji) z pełnym tekstem jest objęte zgodą ECHO-202 (audio dwóch najbliższych sekwencji — tak; wideo i grafika wstrzymane), lista nagrań: `ANALIZA_gotowosci_scena8_PSE_Ares.md` sek. 9; okno UJ9-10 i długość klipu do przeliczenia po nagraniu (dla nowej wersji: brak audio). Wymowa wg pola „Wymowa”: „Ares cztery”, „Esa” — zapis fonetyczny w tekście dla generatora głosu [ECHO-111 8A, ECHO-189; `E01_elevenlabs_kwestie.txt` E01-S06-006]. Termin milknięcia Ares IV (T−9 czy T0) czeka na decyzję z E03 — tekst bez zmian [ECHO-111 6C].
- **Ciągłość ze sceną 6 (to samo popołudnie T−9, ta sama sala):** Marta w tym samym stroju (ciemnografitowa kurtka na zamek ze stójką, ciemna koszulka, kok nisko); prywatny telefon w beżowym etui w PRAWEJ kieszeni kurtki (schowany w UJ7-15); słuchawki nauszne z mikrofonem i czarny smartfon służbowy leżą na jej biurku; JEDEN telefon stacjonarny przy prawym monitorze (zapis sek. 1 „telefon biurkowy w lewym tylnym rogu” — nieaktualny); stanowisko jak `media/scena5/klatki/S6-stanowisko_ref_v6.jpg` i kanon tła `UJ7-11_start_v5.jpg`; zielony telebim [`KARTY_UJEC_scena5.md` sek. 3; `DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` pkt 2, 6, 7; ECHO-184].
- **Wolne miejsca w tej scenie:** biurko obok Marty (nieobecna koleżanka, jak w scenie 6) przez całą scenę; krzesło Marty od UJ9-03 do UJ9-14; krzesło dyżurnej, gdy ona stoi (UJ9-02). Wszystkie inne biurka w kadrze zajęte — dotyczy UJ9-01, -02, -03, -08, -14 i każdego kadru z biurkami w tle. Wiersz „Statyści (tylko UJ9-01, -02, -14 w głębi) 2–3 operatorów” w sek. 2 — nieaktualny [ECHO-160, ECHO-167, ECHO-170].
- **Telefon ścienny:** nadal nie ma go na żadnej referencji; pkt 1–2 sek. 5 wykonujemy przez GPT na bazie PEŁNEJ sali `M02_PSE_SALA_PL_popoludnie_v6.jpg` (nie na starych obrazach z pustymi biurkami) — dopiero po akceptacji planszy pełnej sali [ECHO-167, ECHO-201].
- **Okna mowy poprawione wg pomiaru plików** (tabela A0.3) — start okna = otwarcie ust bez zmian, koniec = start + zmierzona długość; różnice do −0,37 s [ECHO-180; `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 8”].
- **Ucięte końcówki:** E01-S06-001, -002, -003 — mowa do samego końca pliku (po mowie 0,00–0,01 s); odsłuch ostatniego słowa przed generowaniem; przy ucięciu — ponowne nagranie [B-128; karta sek. 5 pkt 6].
- **Tempo dialogu (montaż):** „Co?” (UJ9-09) → „Ares IV…” (UJ9-10) ≤ 1,0 s; „Pewnie zakłócenia. Zdarzało się.” → „Tak. Pewnie zakłócenia.” ≤ 1,0 s; przerwa przed kwestią Tomka zostaje, bo scenariusz zapisuje akcję („Tomek patrzy na nią.” — 2 s spojrzenia w UJ9-11/12); „Stoi przez chwilę. Tomek podchodzi.” (UJ9-08) i 3 s ciszy po siadaniu (UJ9-14) — bez skracania [ECHO-172, ECHO-176].
- **Słuchawka przy uchu:** zostaje PRAWA ręka / PRAWE ucho (dalsze od kamery, gdy Marta patrzy w lewo kadru) — w scenie 6 generator dał to poprawnie, spór Operatora rozstrzygnięty na korzyść karty; Evaluator sprawdza wg tej reguły [`DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` (weryfikacja sporu o ucho); ECHO-156].
- **Błędy generatora znane z tej sali (kontrola klatek):** dwa telebimy, dwa telefony stacjonarne, sala w lustrze (telebim z prawej), telefon ekranem na zewnątrz, mikrofon słuchawek po złej stronie, ostry statysta przy krawędzi kadru — każdy = POPRAWKA [`OCENA_klatek_S6_runda1.md` wiersze UJ7-01…UJ7-09-10].
- **Tło i muzyka:** tło sali = stem tła sceny 6 v4 (tło −6 dB, klawiatura łącznie −12 dB) [ECHO-185, ECHO-188]. Muzyka: TAK (Q18 B; stary opis muzyki „NIE” nieaktualny); najpierw biblioteka — kandydat `media/muzyka/E01/E01_M_scena06_TM01_popoludnie_telefon_v1_CS05.mp3` (wersja użyta w scenie 6, to samo popołudnie); kształt wg ECHO-173: 50 % do pierwszej kwestii sceny (S06-001 dyżurnej w UJ9-02), 30 % od S06-001 do końca S06-008, 50 % po niej; wybór pliku w analizie gotowości, decyzja 5 [ECHO-171, ECHO-173, ECHO-179; N2 oceny]. Wejście: muzyka sceny 7 urywa się na cięciu (UJ9-01, bez zmian).
- **Nagłówek karty** „T minus 9 dni” = **T−9** [decyzja właściciela 2026-12-06, `DECYZJE_karty_ujec.md`]. Scenariusz ma nagłówek „T−9” na początku sceny 8 (jak w scenach 4 i 6) → napis „T−9” na początku sceny, w montażu [nota produkcyjna scenariusza, ECHO-107].
- **Koszt bez zmian:** 16 klipów, 98 s ≈ 6,62 USD (0,0675 USD/s); UJ9-10 może się wydłużyć po nowym nagraniu (brak audio — nie szacuję); z zapasem 20–30 % ≈ 7,9–8,6 USD; obrazy przez GPT [`ZBIORCZE_decyzje_kart_ujec_E01.md` sek. 1; ECHO-201].

### A0.3 Okna mowy wg pomiaru plików (próg −35 dBFS, ramki 10 ms; zastępują okna z sek. 4)

> **Aktualizacja ECHO-213, 2026-12-09:** kolumna „Okno po poprawce” jest nieaktualna — obowiązuje **A0.4** (okna z sygnału finalnego audio). Tabela zostaje jako ślad.

| Ujęcie | Kwestia (plik) | Mowa w pliku [s] | Okno w karcie [s klipu] | **Okno po poprawce** [s klipu] | Plik wchodzi na oś klipu w [s] |
|---|---|---|---|---|---|
| UJ9-02 | E01-S06-001 dyżurna (`media/elevenlabs_nowe/E01/`) | 0,13–3,60 (3,47; pauzy 0,67–0,90, 2,31–2,94) | 1,50–5,13 | **1,50–4,97** | 1,37 |
| UJ9-04 | E01-S06-002 Marta | 0,12–1,35 (1,23) | 1,50–2,91 | **1,50–2,73** | 1,38 |
| UJ9-06 | E01-S06-003 Marta | 0,09–0,48 (0,39) | 1,50–2,02 | **1,50–1,89** | 1,41 |
| UJ9-07 | E01-S06-004 Marta | 0,14–2,09 (1,95; pauza 0,79–1,24) | 1,50–3,59 | **1,50–3,45** | 1,36 |
| UJ9-09 | E01-S06-005 Tomek (`media/elevenlabs_historia/031_…mp3`) | 0,12–0,62 (0,50) | 1,50–2,22 | **1,50–2,00** | 1,38 |
| UJ9-10 | E01-S06-006 Marta — obecny plik BEZ „Z Piotrem też.” | 0,09–4,42 (4,33; pauza 2,94–3,60) | 1,50–6,20 | **brak audio pełnej kwestii** — do przeliczenia po nagraniu | — |
| UJ9-11/12 | E01-S06-007 Tomek | 0,20–2,41 (2,21; pauza 1,28–1,63) | 3,00–5,26 | **3,00–5,21** | 2,80 |
| UJ9-13 | E01-S06-008 Marta | 0,07–1,98 (1,91; pauza 0,52–1,00) | 1,50–3,62 | **1,50–3,41** (odwraca się od 3,5 s) | 1,43 |

Pomiar jak w `AUDYT_czasow_dialogow_E01.md` (wyniki zgodne). Ruchy przypięte do końca mowy (UJ9-07 odkładanie słuchawki od 3,7 s, UJ9-13 odwrót) zostają po nowym końcu okna.

### A0.4 Okna ust i montaż wg finalnego audio sceny 8 (aktualizacja ECHO-213, 2026-12-09)

Źródło: stem mowy `media/audio_scen/E01/E01_SCENA08_stem_mowa_v3.flac` ścieżki `E01_SCENA08_audio_v3.flac` (ffprobe 88,833 s;
Final Control PASS `docs/produkcja/audio/FC_AUDIO_sc7_sc8.md`). Oś montażu: `E01_SCENA08_os_v3.json`. **Okna liczone
z sygnału:** start = początek mowy przy −40 dB (wdechu nie wykryto); koniec = późniejszy koniec z `silencedetect` −35 i −40 dB
(d = 0,2 s); czas klipu = czas sceny − początek ujęcia na osi + in. Pauzy > 0,2 s przy −40 dB, „tylko −35” = ciche wybrzmienie.
Granice słów/fraz, metoda i przykłady obliczenia: `docs/produkcja/audio/OKNA_UST_sc7_sc8.md`. Tabela zastępuje okna z A0.3
i sek. 4 (tamte zostają jako ślad). „Montaż in–out” = fragment wygenerowanego klipu, który wchodzi do montażu.

| Ujęcie | Kwestia | Kto mówi / kadr | Okno ust — było [s klipu] | **Okno ust — jest (sygnał)** [s klipu] | Okno [s sceny] | Pauzy > 0,2 s [s klipu] | Montaż in–out [s klipu] | Na osi sceny [s] | W montażu [s] | Generować [s] |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ9-01 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 0,000–4,000 | 4,000 | 4 |
| UJ9-02 | E01-S06-001 dyżurna (`E01-S06-001_v3.mp3`) | dyżurna — w kadrze (plan średni, sama) | 1,50–4,97 | **1,50–5,03** | 5,50–9,03 | 3,92–4,38 | 0,000–8,000 | 4,000–12,000 | 8,000 | 8 |
| UJ9-03 | — (bez mowy) | — | — | — | — | — | 0,000–7,000 | 12,000–19,000 | 7,000 | 7 |
| UJ9-04 | E01-S06-002 Marta (`E01-S06-002_v2.mp3`) | Marta — w kadrze (plan średni, sama) | 1,50–2,73 | **1,49–2,72** | 20,49–21,72 | — | 0,000–5,000 | 19,000–24,000 | 5,000 | 5 |
| UJ9-05 | — (bez mowy) | — | — | — | — | — | 0,000–9,000 | 24,000–33,000 | 9,000 | 9 |
| UJ9-06 | E01-S06-003 Marta (`E01-S06-003_v2.mp3`) | Marta — w kadrze (duże zbliżenie) | 1,50–1,89 | **1,51–1,94** | 34,51–34,94 | — | 0,000–11,000 | 33,000–44,000 | 11,000 | 11 |
| UJ9-07 | E01-S06-004 Marta (`E01-S06-004.mp3`) | Marta — w kadrze (plan zbliżony z boku) | 1,50–3,45 | **1,51–3,48** | 45,51–47,48 | 2,20–2,60 | 0,000–6,000 | 44,000–50,000 | 6,000 | 6 |
| UJ9-08 | — (bez mowy) | — | — | — | — | — | 0,000–5,000 | 50,000–55,000 | 5,000 | 5 |
| UJ9-09 | E01-S06-005 Tomek (`031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3`) | Tomek — w kadrze (dwójka z Martą) | 1,50–2,00 | **1,47–2,10** | 56,47–57,10 | — | 0,000–2,417 | 55,000–57,417 | 2,417 | 4 |
| UJ9-10 | E01-S06-006 Marta (`E01-S06-006_v4.mp3`) | Marta — w kadrze (zbliżenie) | brak audio pełnej kwestii | **1,50–7,65** | 57,84–63,98 | 4,73–5,00; 6,38–6,80 (tylko −35) | 1,083–8,000 | 57,417–64,333 | 6,917 | 8 |
| UJ9-11/12 | E01-S06-007 Tomek (`E01-S06-007.mp3`) | Tomek — w kadrze (zbliżenie) | 3,00–5,21 | **3,00–5,26** | 66,34–68,60 | 4,09–4,43 | 1,000–5,583 | 64,333–68,917 | 4,583 | 7 |
| UJ9-13 | E01-S06-008 Marta (`E01-S06-008.mp3`) | Marta — w kadrze (plan zbliżony) | 1,50–3,41 | **1,47–3,50** | 69,30–71,33 | 2,13–2,42 | 1,083–6,000 | 68,917–73,833 | 4,917 | 6 |
| UJ9-14 | — (bez mowy) | — | — | — | — | — | 0,000–6,000 | 73,833–79,833 | 6,000 | 6 |
| UJ9-15 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 79,833–83,833 | 4,000 | 4 |
| UJ9-16 | — (bez mowy) | — | — | — | — | — | 1,500–2,500 | 83,833–84,833 | 1,000 | 4 |
| UJ9-17 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 84,833–88,833 | 4,000 | 4 |
| **Razem** | | | | | | | | | **88,833** | **98** |

Długość montażu: było — brak (karta podawała generowanie 98 s i „ok. 70,0 s” po audio, sek. 6) → jest **88,833 s** = ffprobe
`E01_SCENA08_audio_v3.flac` (88,833354 s; suma osi JSON 88,8334, suma zaokrąglonych wierszy 88,834); generowanie bez zmian **98 s**. Mówiący jest w kadrze we wszystkich 8 ujęciach z mową.

Uwagi do A0.2 (ślad, nie kasuję): UJ9-10 — było „brak audio pełnej kwestii” → jest `E01-S06-006_v4.mp3` z „Z Piotrem też.”,
okno 1,50–7,65 (pauzy 4,73–5,00 i 6,38–6,80 tylko −35); mieści się w montażu 1,083–8,000. **Zgłoszenia (audio bez zmian):**
odpowiedź S06-006 → S06-007 = 2,35 s (> 1 s; w karcie 2 s spojrzenia Tomka); S06-001 → S06-002 = 11,46 s (Marta idzie do
telefonu). Pary z pytaniem ≤ 1 s: S06-005 → S06-006 0,73 s.


## 0. Co zmieniam względem planu UJ09 (i dlaczego — z rejestru błędów)

| Plan UJ09 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ9-02 „dwójka przez salę: Marta na pierwszym planie, dyżurna w głębi” | dyżurna SAMA w kadrze (plan średni, patrzy w lewo kadru, przez salę); reakcja Marty (podnosi głowę, kiwa) przeniesiona na początek UJ9-03 | S2-I: postać na pierwszym planie = zdublowana postać; ruch ust dyżurnej z daleka byłby niemierzalny (§1) |
| UJ9-03 3 s: odkłada długopis, wstaje, idzie (ruch kamery: BRAK DANYCH) | 7 s; kamera STATYCZNA; tryb pierwsza + ostatnia klatka; krzesło odsuwa przy wstawaniu, droga po wolnym przejściu na końcu rzędu, wyjście z kadru w prawo | S2-L v1/v2/v3: chodzenie między biurkami przy ruchomej kamerze; S2-C: dużo akcji w krótkim klipie |
| UJ9-04…UJ9-07: cztery „zbliżenia Marty” z rzędu przy telefonie | cztery różne plany/kąty: plan średni (04) → zbliżenie (05) → duże zbliżenie z dołu (06) → plan zbliżony z boku (07) | §11: nie więcej niż dwa razy ten sam plan i kąt; rejestr scen 0–1: ten sam punkt widzenia = „urwana klatka” |
| UJ9-11 (Tomek patrzy, 2 s) i UJ9-12 (Tomek mówi, 3 s) — ten sam kadr po sobie | jeden klip „UJ9-11/12” (7 s): spojrzenie 2 s, potem kwestia; okno przesunięte o 1,50 s | §3, §10: dwa klipy z jednym cięciem w tym samym kadrze → jedno ujęcie |
| UJ9-14 3 s: wraca do konsoli i siada | 6 s, tryb klatek, kamera statyczna; krzesło stoi odsunięte od UJ9-03, siada, potem przysuwa się do biurka | S2-L: siadanie i droga między meblami; S2-C |
| UJ9-08: Tomek „wchodzi w kadr od L i podchodzi” | 5 s (zamiast 3/4), kamera statyczna, droga po WOLNYM pasie podłogi wzdłuż ściany czołowej (od telebimu do telefonu), tryb klatek | S2-L v2 pkt (1)–(2): początek ruchu = miejsce z poprzedniego ujęcia (Tomek był przy telebimie w UJ9-01) |
| Telefon wewnętrzny „na ścianie po P” (ZAŁOŻENIE wg BEAT L38) — na żadnym obrazie `M02_PSE_SALA_PL_*` nie ma telefonu ściennego | telefon ścienny DODANY do referencji (Seedream, sek. 5) na ścianie czołowej, między prawą krawędzią telebimu a pierwszym oknem — **decyzja właściciela** | §12 pkt 3 i ECHO-103: rekwizytu z akcji nie ma na widoku miejsca → poprawić referencję przed wideo |
| Szafa „przy ścianie po P”, spojrzenie w UJ9-15 „ku P” | szafa tam, gdzie jest na referencji i w gotowym S2-H: szara, metalowa, DWUDRZWIOWA, przy ścianie czołowej z LEWEJ od telebimu. Spojrzenie Marty w UJ9-15 idzie w LEWO i lekko w górę, ponad monitorami | ECHO-103: rekwizyt musi być tam, gdzie na widoku miejsca; ciągłość ze sc. 2 (S2-H) |
| Słuchawka „w lewej ręce przy lewym uchu (ucho od strony kamery)” | słuchawka w PRAWEJ ręce przy PRAWYM uchu (strona dalsza od kamery), jak smartfon w sc. 5 — usta i bliższy policzek odsłonięte | §1, §9: pomiar ust tylko na widocznych ustach; ciągłość ze sc. 5 |
| UJ9-01: Marta i Tomek „rozmawiają” (usta się poruszają, rozmowa niesłyszalna, Q-13 A) | rozmowa pokazana gestem: Tomek wskazuje dłonią telebim, Marta podnosi wzrok i kiwa głową; usta obojga ZAMKNIĘTE | §9: poza oknem mowy usta zamknięte (nie ma nagrania, pod które można by je dopasować) |
| Wygląd Marty wg BEAT L10 („marynarka”), Tomka „koszula z podwiniętymi rękawami”, dyżurna: BRAK DANYCH (sek. 3G) | stroje przepisane z referencji `MARTA_38_*`, `TOMEK_35_*`, `DYZURNA_30_*` (sek. 2) | ECHO-103: strój z obrazu referencyjnego, nie ze scenariusza (RZ-10, LK-03) |
| Dźwięk „hum serwerów i klimatyzacji” (sek. 3B), „PSE hum” | tło sali jak w sc. 2 po poprawce (`S2_tlo_biuro_bez_buczenia`): klawiatury, kliknięcia, daleki gwar — BEZ buczenia; „cisza” = samo tło, bez głosów | dodatki ECHO-103: tło bez buczenia (pasmo < 200 Hz) |
| Okna mowy z planu (tempo 2,5 sł./s, sek. 4.1) | okna z mowy NETTO realnego audio (tabela UJ09_scena6), +1 s zapasu; ruchy fizyczne kończą się PRZED oknem albo zaczynają po nim | S2-B, S2-C, S2-D |
| Ujęcia 1–3 s (Q-12) | wszystkie klipy ≥ 4 s (wymóg generatora); nadmiar wycinany w montażu (insert szafy 1 s z klipu 4 s) | §9, §12 pkt 1 |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Sala dyspozytorska PSE (M02, wersja z mapą Polski).** Referencje: `M02_PSE_SALA_PL_popoludnie` (podstawowa: widok od strony
szklanych drzwi na ścianę czołową, ciepłe popołudniowe światło), `M02_PSE_SALA_PL_glowny`, `_widok_N`, `_widok_E`. Z obrazów:
na ŚCIANIE CZOŁOWEJ duży telebim z ZIELONĄ, spokojną mapą Polski i białymi liniami sieci; na lewo od telebimu (przy tej samej
ścianie) **szara metalowa szafa dwudrzwiowa** z dwoma pionowymi uchwytami pośrodku (taka sama jak w gotowym S2-H, gdzie Marta
chowała do niej żółtą teczkę) i roślina w doniczce; na prawo od telebimu czarny panel głośnika, dalej PRAWA ściana sali = rząd
dużych okien z popołudniowym słońcem (ciepłe smugi na podłodze). Biurka-konsole stoją rzędami przodem do telebimu; na każdym
dwa monitory, klawiatura, czarny telefon biurkowy; czarne krzesła obrotowe na kółkach. Podłoga jasna, techniczna. Między
ścianą czołową a pierwszym rzędem biurek jest **wolny pas podłogi** (na `popoludnie` widoczny pod telebimem) — to jedyna droga
Tomka w UJ9-08. Wzdłuż ściany z oknami biegnie **wolne przejście** na końcach rzędów (`widok_E`: szerokie przejście w stronę
okien) — droga Marty do telefonu i z powrotem. **Szklane drzwi** sali (prawy pierwszy plan na `glowny`, klamka-pochwyt
pionowy) — ZAMKNIĘTE przez całą sekwencję, nikt ich nie dotyka i nie ma ich w kadrze poza UJ9-01.

**Telefon ścienny (do dodania na referencji, sek. 5 pkt 1).** Na ścianie czołowej, między czarnym panelem po prawej od
telebimu a pierwszym oknem, ok. 1,4 m nad podłogą: jasnoszary aparat ścienny ze słuchawką na spiralnym przewodzie, rząd
przycisków linii bez czytelnych cyfr i napisów. Słuchawka wisi na widełkach z PRAWEJ strony aparatu (Marta bierze ją prawą
ręką). Przed telefonem wolna podłoga (wolny pas przy ścianie czołowej + przejście przy oknach).

**Stanowisko Marty (jak w sc. 5).** Biurko w drugim rzędzie, w prawej połowie sali, przodem do telebimu; dwa monitory bez
czytelnego tekstu, klawiatura, mysz po prawej; JEDEN czarny telefon stacjonarny przy PRAWYM monitorze [`DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` pkt 2; było: „w lewym tylnym rogu”] (w tej scenie nie dzwoni i nikt
go nie dotyka). Prawy koniec jej rzędu wychodzi na wolne przejście przy oknach. Krzesło Marty: czarne, obrotowe.

**Stanowisko dyżurnej („z drugiego końca sali”, SCEN L540).** Ostatni rząd biurek przy tylnej ścianie (od strony szklanych
drzwi), w lewej połowie sali. Tło jej ujęcia: tylna ściana z długim oknem wewnętrznym (`widok_S`, lewa i środkowa część
obrazu). UWAGA: na `widok_S` szklane drzwi stoją po innej stronie niż na `glowny` (widoki nie są spójne) — kadr dyżurnej
ustawiony tak, żeby drzwi NIE były widoczne.

**Oś akcji:** Marta zawsze w PRAWEJ połowie kadru; gdy pracuje — patrzy w LEWO kadru (monitory, telebim, szafa), jak w sc. 5.
Przy telefonie i w rozmowie z Tomkiem: Marta z PRAWEJ, twarzą w LEWO; Tomek z LEWEJ, twarzą w PRAWO (stała zasada ze sc. 2).
Dyżurna (sama w kadrze) patrzy w LEWO kadru, w stronę przodu sali; Marta odpowiada spojrzeniem w PRAWO-w głąb (przez prawe
ramię) — zgodne linie wzroku. Kierunek drogi Marty: do telefonu w PRAWO kadru (UJ9-03), z powrotem od PRAWEJ (UJ9-14).
Tomek przychodzi od LEWEJ (od telebimu).

**Barwa:** chłodne, robocze światło sali + ciepłe smugi popołudniowego słońca z okien, jak na `M02_PSE_SALA_PL_popoludnie`
(to samo, co w sc. 5; RZ-18 planu) — każdy prompt.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Marta (38) | `MARTA_38_glowny`, `_3_4_lewo` (patrzy w lewo — większość ujęć), `_3_4_prawo` (UJ9-03: odwraca głowę w prawo), `_profil_prawo`, `_tyl` (UJ9-13 koniec, UJ9-14 start) | ciemnobrązowe włosy upięte nisko w luźny kok, kilka luźnych pasm przy twarzy; ciemnografitowa, luźna kurtka na zamek ze stójką, ciemna koszulka pod spodem; ciemne proste spodnie, ciemne buty. Rekwizyty spoza referencji (opisywać w każdym prompcie, w którym są): czarny długopis (UJ9-01, -03); słuchawka telefonu ściennego (UJ9-04…07) |
| Tomek (35) | `TOMEK_35_glowny`, `_3_4_prawo` (patrzy w prawo — wszystkie jego ujęcia), `_sylwetka` (UJ9-01, -08) | krótkie, lekko potargane brązowe włosy; jasnoniebieska koszula z kołnierzykiem, rękawy podwinięte do łokci, rozpięty górny guzik; granatowe spodnie; brązowe buty. Bez rekwizytów (puste ręce) |
| Dyżurna (ok. 30) | `DYZURNA_30_glowny`, `_3_4_lewo` (patrzy w lewo), `_sylwetka` | długie ciemnobrązowe włosy w wysoki kucyk, kilka pasm przy twarzy; kremowobiała koszula z kołnierzykiem; ciemne spodnie z wysokim stanem; czarne płaskie buty. Bez rekwizytów. UWAGA: ma ciemne włosy jak Marta — w prompcie zawsze „high ponytail, cream-white blouse” (Marta: „low bun, graphite zip jacket”) |
| Statyści (każdy kadr z biurkami) | pełna sala `M02_PSE_SALA_PL_*_v6` | **[ECHO-160, ECHO-167] przy każdym biurku w kadrze operator, wolne tylko miejsca z A0.2; zapis „2–3 operatorów” nieaktualny** — dawniej: 2–3 operatorów daleko przy biurkach, siedzą, nieostrzy; NIKT nie ma koka i grafitowej kurtki, jasnoniebieskiej koszuli ani kremowej koszuli z kucykiem (żeby nie powstała druga Marta, drugi Tomek, druga dyżurna) |
| Rozmówca przez telefon | — | nie pojawia się i nie jest słyszany (plan LK-08) |

Głosy do generatora: w każdym ujęciu tylko głos osoby mówiącej, jawnie „X (voice of Audio 1)”, osoba mówiąca = Image 1.
Marta = E01-S06-002/003/004/006/008 (głos „Alicja”), Tomek = E01-S06-005/007 („Maciej”, jak w sc. 2), dyżurna = E01-S06-001.

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt / stan | UJ9-01 | UJ9-02 | UJ9-03 | UJ9-04 | UJ9-05–06 | UJ9-07 | UJ9-08–09 | UJ9-10–13 | UJ9-14 | UJ9-15–17 |
|---|---|---|---|---|---|---|---|---|---|---|
| Długopis (czarny) | w PRAWEJ ręce Marty | (poza kadrem, w ręce) | 2,5–3,3 s kładzie go prawą ręką na blacie z prawej od klawiatury | leży na jej biurku (poza kadrem) | leży | leży | leży | leży | leży na blacie z prawej, nikt go nie bierze | leży (jeśli w kadrze) |
| Krzesło Marty | wsunięte, Marta siedzi | — | 3,3–4,3 s odsuwa je tyłem łydek przy wstawaniu; zostaje ODSUNIĘTE ok. 0,5 m od biurka | odsunięte (poza kadrem) | odsunięte | odsunięte | odsunięte | odsunięte | 2,6–3,6 s siada na nim; 3,6–4,4 przysuwa się do biurka | wsunięte, siedzi |
| Słuchawka telefonu ściennego | — | — | — | na widełkach do 0,3 s; 0,3–1,2 PRAWA ręka podnosi do PRAWEGO ucha | przy prawym uchu, prawa ręka | do 3,7 s przy uchu; 3,7–5,0 odwiesza na widełki prawą ręką | na widełkach | na widełkach (poza kadrem lub w tle) | — | — |
| Marta — miejsce | siedzi przy swoim biurku | — | od 4,3 s idzie w prawo, wychodzi z kadru ok. 6,8 s | stoi przed telefonem ściennym | stoi | stoi | stoi przy telefonie | stoi; UJ9-13 od 3,8 s odwraca się w prawo i rusza | wchodzi od prawej, siada | siedzi |
| Tomek — miejsce | stoi na wolnym pasie przed telebimem, lewa połowa kadru | — | — | — | — | — | UJ9-08 idzie od telebimu wzdłuż ściany, staje ok. 1 m z lewej od Marty | stoi z lewej od Marty | poza kadrem (zostaje przy telefonie, LK-05) | poza kadrem |
| Szafa (szara, dwudrzwiowa) | zamknięta, w tle z lewej od telebimu | — | — | — | — | — | — | — | zamknięta, jeśli w kadrze | UJ9-16: zamknięta, oba skrzydła domknięte, nikt jej nie dotyka |
| Szklane drzwi sali | zamknięte (prawy pierwszy plan) | poza kadrem | poza kadrem | — | — | — | — | — | poza kadrem | poza kadrem |
| Telebim (mapa Polski) | zielona, spokojna | — | w tle, zielona | — | — | — | z lewej, zielona | w tle Tomka zielona | zielona | zielona (nieostra) |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem 1 s przed mową; zapas wycinany w montażu).
„Okno ust” = jedyny czas, gdy dana osoba porusza ustami; liczby przepisane z tabeli „## UJ09_scena6” w
`E01_ujecia_dopasowane_do_audio.md` (mowa netto z `E01_czasy_realne.json`). Każdy prompt zawiera: barwę z sek. 1, opis postaci
z sek. 2 (z rekwizytami), oś akcji, „EXACTLY N people in the foreground, each appears ONCE, nobody close to the camera, no
shoulder or head in the foreground”, „No cut inside the clip”, zakaz tekstu (monitory, mapa, telefon bez czytelnych liter i
cyfr), muzyki i logo; „desks, chairs, the cabinet and the wall phone are solid, nobody passes through them”.

### UJ9-01 — sala PSE, zwykłe popołudnie: Marta przy konsoli, Tomek przy mapie (bez mowy) — 4 s
- **Kadr:** plan ogólny sali z wysokości stojącego człowieka, od strony szklanych drzwi na ścianę czołową
  (`M02_PSE_SALA_PL_popoludnie`); bardzo wolny najazd o kilka procent (dozwolony: nikt nie chodzi; bez zmiany planu).
- **Start:** Marta siedzi przy biurku w drugim rzędzie, PRAWA połowa kadru, widziana z tyłu w 3/4 (`MARTA_38_tyl`), przodem
  do monitorów, czarny długopis w PRAWEJ ręce nad kartką/klawiaturą. Tomek stoi na wolnym pasie podłogi przed telebimem,
  LEWA połowa kadru, bokiem do telebimu, twarzą w prawo (ku Marcie), puste ręce. Szafa z lewej od telebimu zamknięta.
  W głębi 2–3 nieostrych operatorów siedzi. Szklane drzwi (prawy pierwszy plan) ZAMKNIĘTE.
- **Sekunda po sekundzie:** 0–1,2 Marta patrzy w lewy monitor, lekko stuka długopisem w blat (oblicza coś); 1,2–2,2 Tomek
  unosi PRAWĄ dłoń i spokojnie wskazuje fragment mapy na telebimie; Marta podnosi wzrok na telebim; 2,2–3,0 Marta kiwa raz
  głową; Tomek opuszcza rękę; 3,0–4,0 Marta wraca wzrokiem do monitora; Tomek patrzy na telebim. Usta obojga zamknięte.
- **Koniec:** Marta przy biurku z długopisem w prawej ręce; Tomek przed telebimem, lewa połowa kadru.
- **Dźwięk:** tło sali (klawiatury, kliknięcia, daleki cichy gwar — bez buczenia, kontrola jak w sc. 2); muzyka P2 urywa się na
  cięciu (PT6-A, decyzja Q-02 planu bez zmian).
- **NIGDY:** szklane drzwi się otwierają; ktoś wchodzi; mapa zmienia kolor (NIE używać `M02_PSE_SALA_*` bez „PL” — mapa
  Japonii — ani `_mapa_pomaranczowa`/`_mapa_czerwona`); ktoś porusza ustami; statysta podobny do Marty/Tomka; napisy.
- **Kontrola:** jedna Marta, jeden Tomek; mapa Polski zielona; Tomek stoi na wolnej podłodze, nie w biurku.

### UJ9-02 — dyżurna woła przez salę (okno dyżurnej) — 8 s
- **Kadr:** plan średni (od pasa) DYŻURNEJ samej, przy jej biurku w ostatnim rzędzie; 3/4, patrzy w LEWO kadru (w stronę
  przodu sali, ku Marcie poza kadrem) (`DYZURNA_30_3_4_lewo`); tło: tylna ściana z długim oknem wewnętrznym, nieostra
  (`M02_PSE_SALA_PL_widok_S`, BEZ szklanych drzwi w kadrze). Kamera statyczna. „EXACTLY ONE person in the foreground”.
- **Start:** dyżurna stoi obok swojego krzesła, ręce wzdłuż ciała, patrzy w lewo, w głąb sali.
- **Sekunda po sekundzie:** 0–1,0 stoi, bierze wdech; 1,0–1,4 unosi PRAWĄ dłoń na wysokość ramienia (gest „hej, do ciebie”),
  dłoń zostaje uniesiona; 1,50–5,03 [ECHO-213 r2: było 1,50–5,13] **mówi** głośno i wyraźnie przez salę, bez krzyku: „Marta” z wołaniem, krótka pauza na
  myślniku; 5,2–6,0 opuszcza dłoń; 6,0–8,0 patrzy dalej w lewo, czeka, usta zamknięte, lekko kiwa głową, jakby Marta dała
  znak.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** dyżurna S06-001 1,50–5,13 (mowa netto 3,63 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-S06-001: było 1,50–4,97 → jest **1,50–5,03** (s sceny 5,50–9,03; pauzy w klipie: 3,92–4,38).
- **Koniec:** dyżurna stoi przy biurku, ręce opuszczone, patrzy w lewo.
- **NIGDY:** dyżurna podnosi słuchawkę lub telefon (nie ma tego w planie); idzie; ktoś drugi na pierwszym planie; szklane
  drzwi w kadrze; czytelny tekst na monitorach.

### UJ9-03 — Marta reaguje, odkłada długopis, wstaje i idzie do telefonu (bez mowy) — 7 s (zamiast 4) — TRYB KLATEK
- **Kadr:** plan średni szeroki z przodu-lewej strony (jak UJ7-02 w sc. 5, ale szerzej: widać biurko, krzesło i kawałek
  wolnego przejścia przy oknach z prawej); Marta w PRAWEJ połowie kadru (`M02_PSE_SALA_PL_widok_E` + stanowisko z sek. 5 pkt 3).
  Kamera STATYCZNA.
- **Metoda:** pierwsza klatka (Seedream): Marta siedzi przy biurku, przodem do monitorów, długopis w prawej ręce, krzesło
  wsunięte; ostatnia klatka (Seedream): krzesło odsunięte ok. 0,5 m od biurka i puste, Marta przy prawej krawędzi kadru w
  wolnym przejściu na końcu rzędu, idzie w prawo, widziana w 3/4 z tyłu. Obie do akceptacji właściciela przed wideo.
- **Sekunda po sekundzie:** 0–1,0 patrzy w monitor (zapas); 1,0–2,0 odwraca głowę przez PRAWE ramię w prawo-w głąb sali (w
  stronę dyżurnej), brwi lekko w górę (`_3_4_prawo`); 2,0–2,5 jedno krótkie kiwnięcie głową; 2,5–3,3 PRAWĄ ręką kładzie
  długopis na blacie z prawej od klawiatury, wzrok na chwilę na blacie; 3,3–4,3 obie dłonie na krawędzi blatu, wstaje — krzesło
  odjeżdża do tyłu od nacisku łydek (nie przewraca się, zostaje ODSUNIĘTE); 4,3–5,0 obchodzi krzesło po jego prawej stronie
  (od strony okien), nie przez krzesło; 5,0–6,8 idzie spokojnie, bez pośpiechu, wolnym przejściem na końcu rzędu w prawo i
  wychodzi z kadru prawą krawędzią; 6,8–7,0 puste stanowisko, odsunięte krzesło.
- **Dźwięk:** krzesło przy wstawaniu (moment z klatek, ok. 3,8 s); długopis o blat — cichy (ok. 3,0 s); kroków NIE dodajemy
  (spokojny chód — decyzja właściciela ze sc. 2).
- **Koniec:** = ostatnia klatka (krzesło odsunięte, długopis na blacie, Marty brak lub tylko przy krawędzi).
- **NIGDY:** biegnie; przechodzi przez krzesło, biurko lub sąsiednie krzesła; wstaje przed odwróceniem głowy; usta się
  poruszają; dotyka telefonu biurkowego; kamera się rusza.
- **Kontrola:** cały klip co 0,25 s w pełnej rozdzielczości + wycinek na stopy i krzesło 10 kl./s (rejestr S2-L v2).

### UJ9-04 — „Kowalska, słucham.” (okno Marty) — 5 s
- **Kadr:** plan średni (od pasa) MARTY samej przy telefonie ściennym. Kamera przy ścianie czołowej, z LEWEJ strony telefonu,
  patrzy wzdłuż ściany w stronę okien: ściana z telefonem przy LEWEJ krawędzi kadru, Marta w PRAWEJ połowie kadru, twarz w 3/4
  w LEWO (ku ścianie i telefonowi); w tle z prawej okna z popołudniowym słońcem, nieostre (referencja z sek. 5 pkt 2). Kamera
  statyczna. „EXACTLY ONE person”.
- **Start:** Marta stoi przodem do telefonu, ok. 0,5 m od ściany; słuchawka wisi na widełkach z prawej strony aparatu; ręce
  wzdłuż ciała.
- **Sekunda po sekundzie:** 0–0,3 stoi; 0,3–1,2 PRAWĄ ręką zdejmuje słuchawkę z widełek i przykłada do PRAWEGO ucha (strona
  dalsza od kamery; widać dłoń i krawędź słuchawki za policzkiem, spiralny przewód zwisa do aparatu); 1,2–1,5 nieruchomo;
  1,49–2,72 [ECHO-213 r2: było 1,50–2,91] **mówi** zawodowo, równo, bez ciepła; 3,0–5,0 słucha, wzrok w jeden punkt na ścianie, lewa ręka wzdłuż ciała.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Marta S06-002 1,50–2,91 (mowa netto 1,41 s; „one short line, mouth moves only about 1.2 s” [ECHO-213 r2: było „about 1.4 s”]).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-S06-002: było 1,50–2,73 → jest **1,49–2,72** (s sceny 20,49–21,72; pauzy w klipie: —).
- **Dźwięk:** zdjęcie słuchawki z widełek (klik na zmierzonej klatce, ok. 0,4 s); brak sygnału wywołania (plan: BRAK DANYCH).
- **Koniec:** słuchawka przy prawym uchu, prawa ręka; Marta stoi przodem do telefonu.
- **NIGDY:** słuchawka w lewej ręce lub przy lewym uchu; dłoń lub słuchawka zasłania usta; ruch ręki w oknie mowy; czytelne
  cyfry na aparacie.

### UJ9-05 — słucha; „coś w niej zatrzymuje się na sekundę” (bez mowy) — 9 s
- **Kadr:** zbliżenie (od ramion) MARTY samej, 3/4 w LEWO, poziomo; ta sama strona co UJ9-04, ale bliżej i bardziej z przodu
  (inny plan); tło: ściana i okno, całkowicie nieostre. Kamera ZABLOKOWANA, bez najazdu, bez cięcia (BEAT L46 „Kamera trzyma
  twarz”).
- **Start:** jak koniec UJ9-04: słuchawka przy prawym uchu (krawędź słuchawki i palce za policzkiem).
- **Sekunda po sekundzie:** 0–3,0 słucha, twarz nieruchoma, oddech równy, rzadkie mrugnięcia; 3,0–4,0 brwi minimalnie
  ściągnięte na ułamek sekundy, potem wygładzone; 4,0–5,0 oczy przestają się poruszać, oddech wstrzymany (ok. 1 s) — na
  zewnątrz nic się nie zmienia; 5,0–6,0 powolny cichy wydech; 6,0–9,0 twarz wraca do zawodowej neutralności. Usta zamknięte
  CAŁY klip.
- **Dźwięk:** samo tło sali, ciszej; bez głosu rozmówcy; cichy wydech ok. 5,0–6,0 s tylko jeśli właściciel zaakceptuje
  (PROPOZYCJA planu).
- **Koniec:** jak start; twarz neutralna.
- **NIGDY:** ruch ust; łzy, drżenie ust, melodramatyczny gest (BEAT L91); ruch kamery; słuchawka zmienia rękę.

### UJ9-06 — „Kiedy?” i słucha dalej (okno Marty) — 11 s
- **Kadr:** duże zbliżenie twarzy (od brody do czoła z zapasem), z lekko niższej pozycji, prawie en face (lekko z lewej);
  PRAWA połowa kadru; tło całkowicie nieostre. Kamera statyczna. (Inny plan i kąt niż UJ9-05.)
- **Start:** jak koniec UJ9-05: słuchawka przy prawym uchu.
- **Sekunda po sekundzie:** 0–1,2 słucha (zapas); 1,2–1,5 krótkie wstrzymanie oddechu, brwi o ułamek w górę; 1,51–1,94 [ECHO-213 r2: było 1,50–2,02]
  **mówi** cicho, do słuchawki, jedno słowo; 2,1–5,0 słucha, wzrok utkwiony, oddech płytki i równy; ok. 6,5 jedno powolne
  mrugnięcie; 5,0–11,0 słucha dalej, twarz zawodowa, usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Marta S06-003 1,50–2,02 (mowa netto 0,52 s; „one short word, mouth moves only about 0.4 s” [ECHO-213 r2: było „about 0.5 s”]).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-S06-003: było 1,50–1,89 → jest **1,51–1,94** (s sceny 34,51–34,94; pauzy w klipie: —).
- **Dźwięk:** po kwestii ok. 8 s samego tła sali, bez głosów.
- **Koniec:** słucha, słuchawka przy prawym uchu.
- **NIGDY:** ruch ust poza oknem (szczególnie w 8 s słuchania); kamera się rusza.

### UJ9-07 — „Rozumiem. Przekażę dalej.” i odkłada słuchawkę (okno Marty) — 6 s
- **Kadr:** plan zbliżony (od piersi) z boku, z drugiej pozycji przy ścianie (kamera bliżej ściany, bardziej z profilu niż
  UJ9-04), tak żeby w kadrze był aparat telefonu przy LEWEJ krawędzi; Marta w PRAWEJ połowie, 3/4 w LEWO. Kamera statyczna.
- **Start:** słuchawka przy prawym uchu, aparat na ścianie w kadrze, widełki puste.
- **Sekunda po sekundzie:** 0–1,2 słucha (zapas); 1,2–1,5 krótki wdech; 1,51–3,48 [ECHO-213 r2: było 1,50–3,59] **mówi** spokojnie, zawodowo; małe
  kiwnięcie głową po „Rozumiem”; 3,6–3,7 krótki wydech nosem; 3,7–4,5 PRAWĄ ręką odsuwa słuchawkę od ucha i prowadzi ją do
  aparatu (przewód zwisa); 4,5–5,0 odwiesza słuchawkę na widełki, bez pośpiechu; 5,0–6,0 prawa dłoń jeszcze chwilę na
  słuchawce, wzrok opada na ułamek sekundy i wraca.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Marta S06-004 1,50–3,59 (mowa netto 2,09 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-S06-004: było 1,50–3,45 → jest **1,51–3,48** (s sceny 45,51–47,48; pauzy w klipie: 2,20–2,60).
- **Dźwięk:** słuchawka na widełkach — cichy stuk na zmierzonej klatce (ok. 4,8 s; PROPOZYCJA planu).
- **Koniec:** słuchawka na widełkach, prawa dłoń na niej lub opuszczona, Marta stoi przodem do telefonu.
- **NIGDY:** ruch ręki ze słuchawką przed końcem mowy (3,59); słuchawka znika w powietrzu (widać, jak trafia na widełki).

### UJ9-08 — Marta stoi przez chwilę; Tomek podchodzi (bez mowy) — 5 s (zamiast 4) — TRYB KLATEK
- **Kadr:** plan średni szeroki, DWÓJKA Z BOKU: kamera w sali (od strony pierwszego rzędu biurek), patrzy na ścianę czołową:
  z lewej skraj telebimu, w środku-prawo czarny panel, telefon ścienny i Marta przy nim (PRAWA połowa kadru); okna przy prawej
  krawędzi. Kamera STATYCZNA. „EXACTLY TWO people in the foreground, each appears ONCE, nobody close to the camera”.
- **Metoda:** pierwsza klatka (Seedream na referencji z sek. 5 pkt 1): Marta stoi przy telefonie (słuchawka na widełkach),
  Tomek na wolnym pasie przy lewej krawędzi kadru, przed telebimem; ostatnia klatka: Tomek stoi ok. 1 m z LEWEJ od Marty,
  oboje twarzami do siebie (Tomek w prawo, Marta w lewo). Obie do akceptacji.
- **Sekunda po sekundzie:** 0–1,0 Marta stoi nieruchomo przodem do telefonu, oczy w jednym punkcie, oddech płytki („Stoi
  przez chwilę”); Tomek stoi przy lewej krawędzi, patrzy na nią, brwi minimalnie ściągnięte („coś wyczuwa”); 1,0–3,8 Tomek
  idzie spokojnie wolnym pasem podłogi wzdłuż ściany czołowej (między ścianą a pierwszym rzędem biurek), od lewej do Marty;
  3,8–4,3 zwalnia i staje ok. 1 m z lewej od niej; Marta w 4,0–4,5 odwraca głowę i ramiona w lewo, ku niemu; 4,5–5,0 stoją,
  patrzą na siebie, usta zamknięte.
- **Dźwięk:** tło sali; kroków Tomka NIE dodajemy (spokojny chód).
- **Koniec:** = ostatnia klatka.
- **NIGDY:** Tomek przechodzi przez biurko lub krzesło pierwszego rzędu; ktoś mówi; Marta dotyka telefonu; kamera się rusza.
- **Kontrola:** cały klip co 0,25 s + wycinek na stopy Tomka.

### UJ9-09 — „Co?” (okno Tomka) — 4 s
- **Kadr:** zbliżenie dwójki (od piersi), z boku, ciasno: Tomek LEWA połowa kadru, twarzą w prawo; Marta PRAWA połowa,
  twarzą w lewo; tło: ściana czołowa (panel, telefon za Martą), nieostra. Kamera statyczna. „EXACTLY TWO people, each
  appears ONCE, no shoulder or head in the foreground”.
- **Start:** = koniec UJ9-08, bliżej (inny plan).
- **Sekunda po sekundzie:** 0–1,2 Tomek pochyla lekko tułów ku Marcie, brwi lekko w górę; Marta patrzy na niego; 1,47–2,10 [ECHO-213 r2: było 1,50–2,22]
  **Tomek mówi** cicho; 2,3–4,0 czeka na odpowiedź, wzrok szuka jej oczu; Marta patrzy na niego, twarz neutralna, usta
  zamknięte cały klip.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Tomek S06-005 1,50–2,22 (mowa netto 0,72 s; „one short word, mouth moves only about 0.6 s” [ECHO-213 r2: było „about 0.7 s”]). Marta: usta
  zamknięte.
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-S06-005: było 1,50–2,00 → jest **1,47–2,10** (s sceny 56,47–57,10; pauzy w klipie: —).
- **Koniec:** stoją blisko, Tomek z lewej, Marta z prawej.
- **NIGDY:** Marta mówi; trzecia osoba.

### UJ9-10 — „Ares IV milczy od czterdziestu ośmiu godzin. ESA nie ma kontaktu. Z Piotrem też.” [ECHO-213 r3: było bez „Z Piotrem też.”] (okno Marty) — 8 s

> **[ECHO-111 8A, aktualizacja ECHO-213 r3, 2026-12-09]** było: „obecny plik jej nie ma […] Opis poniżej dotyczy starego pliku.” → jest: zaakceptowane audio v3 używa `E01-S06-006_v4.mp3` z pełnym tekstem („…ESA nie ma kontaktu. Z Piotrem też.”); okno ust **1,50–7,65**, pauza 6,38–6,80 (tylko −35), ostatnia fraza „Z Piotrem też.” **6,80–7,65**; montaż 1,083–8,000 (A0.4). Opis poniżej dotyczy pliku v4.
- **Kadr:** zbliżenie (od ramion) MARTY samej, 3/4 w LEWO (ku Tomkowi poza kadrem z lewej), poziomo; tło: okna z ciepłym
  światłem, nieostre. Kamera statyczna. Bez ramienia Tomka na pierwszym planie.
- **Start:** stoi zwrócona w lewo, ręce wzdłuż ciała.
- **Sekunda po sekundzie:** 0–1,2 patrzy na Tomka, nieruchomo; 1,2–1,5 cichy wdech; 1,50–7,65 [ECHO-213 r2: było 1,50–6,20] **mówi** bardzo spokojnie,
  równym głosem, jak komunikat; pauza po „godzin.” (4,73–5,00); przy „nie ma kontaktu” kącik ust napina się na ułamek sekundy; prawa dłoń
  przy boku zaciska się minimalnie; krótka pauza 6,38–6,80, potem 6,80–7,65 „Z Piotrem też.” ciszej [ECHO-213 r3: było brak frazy w opisie]; 7,7–8,0 [ECHO-213 r2: było 6,3–8,0] usta zamknięte, wzrok trzyma na Tomku.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Marta S06-006 1,50–6,20 (mowa netto 4,70 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-S06-006: było brak audio pełnej kwestii → jest **1,50–7,65** (s sceny 57,84–63,98; pauzy w klipie: 4,73–5,00; 6,38–6,80 (tylko −35)).
- **Koniec:** patrzy w lewo, usta zamknięte.
- **NIGDY:** łzy, drżenie głosu i ust; ruch dłoni do twarzy; ruch kamery.

### UJ9-11/12 — Tomek patrzy; „Pewnie zakłócenia. Zdarzało się.” (okno Tomka) — 7 s (jeden klip zamiast dwóch)
- **Kadr:** zbliżenie (od ramion) TOMKA samego, 3/4 w PRAWO (ku Marcie poza kadrem z prawej) (`TOMEK_35_3_4_prawo`); tło:
  skraj telebimu z zieloną mapą, nieostry. Kamera statyczna. Bez ramienia Marty.
- **Start:** stoi zwrócony w prawo, ręce luźno.
- **Sekunda po sekundzie:** 0–1,0 patrzy (zapas); 1,0–3,0 patrzy na Martę, brwi ściągnięte, oczy szukają jej reakcji, usta
  zamknięte (UJ9-11, 2 s); 2,8–3,0 krótki wdech; 3,00–5,26 **mówi** łagodnie, pocieszająco: brwi w górę na „Pewnie”, przy
  „Zdarzało się” półuśmiech gaśnie; ok. 4,0 PRAWA dłoń unosi się do pół gestu uspokajającego i opada (gest kończy się przed
  5,26); 5,3–7,0 czeka na jej reakcję, usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Tomek S06-007 3,00–5,26 (mowa netto 2,26 s; = okno 1,50–3,76 z tabeli dla UJ9-12 przesunięte o 1,50 s, bo
  przed nim jest 2 s spojrzenia UJ9-11 zamiast 0,5 s wejścia). UWAGA dla montażu: w pliku E01-S06-007 mowa zaczyna się od
  0,20 s (mowa_od_s), więc plik wchodzi na 2,80 s klipu.
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-S06-007: było 3,00–5,21 → jest **3,00–5,26** (s sceny 66,34–68,60; pauzy w klipie: 4,09–4,43).
- **Montaż:** zapas 1,0 s wycięty — 2 s spojrzenia jak w planie, potem kwestia.
- **Koniec:** Tomek patrzy w prawo, ręce opuszczone.
- **NIGDY:** ruch ust w 1,0–3,0 s; Tomek odchodzi.

### UJ9-13 — „Tak. Pewnie zakłócenia.” i odwraca się ku monitorom (okno Marty) — 6 s
- **Kadr:** plan zbliżony (od piersi — szerszy niż UJ9-10, żeby widać było napięte ramiona i dłonie, POD L83), 3/4 w LEWO,
  z lekko wyższej pozycji; PRAWA połowa kadru; tło: okna, nieostre. Kamera statyczna.
- **Start:** jak koniec UJ9-10: patrzy w lewo na Tomka (poza kadrem).
- **Sekunda po sekundzie:** 0–1,2 patrzy na Tomka, ramiona minimalnie uniesione, palce zaciśnięte; 1,2–1,5 wstrzymany oddech;
  1,47–3,50 [ECHO-213 r2: było 1,50–3,62] **mówi** bardzo spokojnie, „zbyt spokojnie”, cicho, bez koloru; pauza po „Tak.”; usta ledwie się poruszają;
  3,7–4,2 oczy schodzą w bok; 4,2–6,0 spokojnie odwraca się w PRAWO (od Tomka, w stronę sali i swojego biurka), robi pierwszy
  krok; na końcu widać ją w 3/4 z tyłu (`MARTA_38_tyl`), nadal w kadrze przy prawej krawędzi.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Marta S06-008 1,50–3,62 (mowa netto 2,12 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-S06-008: było 1,50–3,41 → jest **1,47–3,50** (s sceny 69,30–71,33; pauzy w klipie: 2,13–2,42).
- **Koniec:** Marta odwrócona w prawo, w ruchu, przy prawej krawędzi kadru.
- **NIGDY:** odwraca się przed końcem mowy (3,62); łzy; Tomek wchodzi w kadr.

### UJ9-14 — wraca do konsoli i siada; cisza 3 s (bez mowy) — 6 s (zamiast 4) — TRYB KLATEK
- **Kadr:** ten sam ustaw co UJ9-03 (plan średni szeroki z przodu-lewej, stanowisko Marty, wolne przejście przy oknach z
  prawej). Kamera STATYCZNA. Tomka nie ma w kadrze; w głębi daleko 1–2 nieostrych operatorów.
- **Metoda:** pierwsza klatka = ostatnia klatka UJ9-03 z Martą idącą w przejściu w stronę biurka (Seedream na jej bazie,
  krzesło nadal odsunięte, długopis na blacie); ostatnia klatka = pierwsza klatka UJ9-03 (siedzi przodem do monitorów,
  krzesło wsunięte), ale z długopisem leżącym na blacie, dłonie na klawiaturze. Do akceptacji.
- **Sekunda po sekundzie:** 0–1,8 Marta wchodzi z prawej krawędzi kadru wolnym przejściem na końcu rzędu, idzie spokojnie do
  swojego krzesła; 1,8–2,6 staje przed odsuniętym krzesłem (po jego prawej stronie), lewą ręką lekko przytrzymuje oparcie;
  2,6–3,6 siada; 3,6–4,4 przysuwa się z krzesłem do biurka (stopami), dłonie na klawiaturze; 4,4–6,0 patrzy w monitor, twarz
  neutralna, zawodowa, plecy proste.
- **Dźwięk:** krzesło przy siadaniu (moment z klatek, ok. 3,0 s); 3 s samego tła od siadania (DZW L62) — bez głosów i efektów;
  klawisze cicho od ok. 4,5 s.
- **Koniec:** siedzi przodem do monitorów, dłonie na klawiaturze, długopis na blacie z prawej.
- **NIGDY:** przechodzi przez krzesło lub biurko; siada obok krzesła; krzesło przenika przez biurko; ktoś mówi; Tomek w kadrze.
- **Kontrola:** cały klip co 0,25 s + wycinek na stopy i krzesło 10 kl./s.

### UJ9-15 — praca przy monitorze; oczy idą ku szafie (bez mowy) — 4 s
- **Kadr:** zbliżenie twarzy przy monitorze, z przodu-lewej (od strony monitorów), PRAWA połowa kadru, Marta 3/4 w LEWO,
  lekko podświetlona od ekranu; tło nieostre. Kamera ZABLOKOWANA.
- **Start:** siedzi, wzrok na monitorze, usta zamknięte.
- **Sekunda po sekundzie:** 0–1,0 nieruchomo (zapas); 1,0–2,2 pracuje wzrokiem po ekranie; 2,2–2,8 same oczy przesuwają się
  dalej w LEWO i lekko w górę, ponad monitory (w stronę szafy przy ścianie czołowej) — głowa się nie rusza, oddech wstrzymany
  na pół sekundy; 2,8–4,0 wzrok trzyma w tym punkcie.
- **Koniec:** wzrok w lewo-w górę, poza kadr; twarz neutralna.
- **NIGDY:** ruch głowy; łzy; ruch ust; spojrzenie w prawo (szafa jest z lewej).

### UJ9-16 — insert: zamknięta szafa (bez mowy) — 4 s (w montażu 1 s)
- **Kadr:** plan zbliżony szafy: szara metalowa szafa dwudrzwiowa z dwoma pionowymi uchwytami pośrodku, oba skrzydła
  zamknięte, przy ścianie obok telebimu (skraj zielonej mapy przy prawej krawędzi kadru, nieostry); lekko z dołu, od strony
  biurka Marty. Kamera statyczna. Bez osób. Referencja: `M02_PSE_SALA_PL_glowny` (szafa) + klatka S2-H 3,5 s (szafa
  zamknięta, ten sam model) — ciągłość ze sc. 2.
- **Start i cały klip:** szafa zamknięta, nieruchoma, nikt jej nie dotyka; teczki NIE widać (RZ-09, Q-07 A planu).
- **Montaż:** 1,0 s ze środka klipu (np. 1,5–2,5 s), SCEN L582 „przez jedną sekundę”.
- **NIGDY:** drzwi szafy uchylają się; ktoś wchodzi w kadr; napisy, naklejki, numery na szafie; inna szafa niż w S2-H.

### UJ9-17 — wraca do pracy (bez mowy) — 4 s
- **Kadr:** ten sam kadr co UJ9-15 (dopuszczalne: między nimi insert; nie stoją bezpośrednio po sobie).
- **Start:** wzrok jeszcze w lewo-w górę (koniec UJ9-15).
- **Sekunda po sekundzie:** 0–1,0 nieruchomo (zapas), „cień w oczach”; 1,0–2,0 wzrok wraca na monitor, oczy odzyskują
  zawodową ostrość; 2,0–3,0 brwi minimalnie ściągnięte, usta zwarte, oddech wyrównany; palce zaczynają pisać na klawiaturze
  (dłonie przy dolnej krawędzi kadru); 3,0–4,0 pracuje.
- **Dźwięk:** tło sali, klawisze wracają ok. 2,5 s (na zmierzone klatki).
- **Koniec (ostatnia klatka sekwencji):** Marta pracuje przy monitorze, profil 3/4 w lewo. Wyjście: CUT TO do wstawki T-7
  (PT6-D planu; decyzja Q-03 bez zmian w tym pliku).
- **NIGDY:** łzy, drżenie ust, ruch ust; ruch kamery.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Referencja ściany czołowej z telefonem ściennym** (Seedream na bazie `M02_PSE_SALA_PL_popoludnie` i `_widok_N`, ok.
   0,04 USD): dodać jasnoszary telefon ścienny ze słuchawką na spiralnym przewodzie (widełki po prawej stronie aparatu, bez
   czytelnych cyfr) między czarnym panelem z prawej od telebimu a pierwszym oknem, ok. 1,4 m nad podłogą; sprawdzić, że wolny
   pas podłogi między ścianą czołową a pierwszym rzędem jest widoczny i pusty od telebimu do telefonu. Reszta sali bez zmian
   (mapa Polski zielona). Baza dla UJ9-08, -09 i pierwszej klatki UJ9-08.
2. **Widok wzdłuż ściany z telefonem** (Seedream na bazie obrazu z pkt 1, ok. 0,04 USD): kamera przy ścianie czołowej z lewej
   od telefonu, patrzy w stronę okien; telefon przy lewej krawędzi, okna z popołudniowym słońcem w tle. Tło dla UJ9-04…07,
   -10, -13.
3. **Stanowisko Marty z boku-przodu** — jeśli powstało w sc. 5 (KARTY_UJEC_scena5 sek. 5 pkt 2), użyć tego samego obrazu
   (0 USD); jeśli nie — Seedream na bazie `widok_E` + `popoludnie` (ok. 0,04 USD), z wolnym przejściem przy oknach z prawej.
4. **Klatki do trybu klatek** (ok. 0,04 USD każda, każda do akceptacji): UJ9-03 pierwsza + ostatnia (2), UJ9-08 pierwsza +
   ostatnia (2), UJ9-14 pierwsza (1; ostatnia = pierwsza klatka UJ9-03 z długopisem na blacie, ewentualnie poprawka
   +0,04 USD). Razem 5–6 obrazów.
5. **Szafa (UJ9-16)** — bez kosztu: klatka 3,5 s z `media/scena2/wideo/S2-H.mp4` (szafa zamknięta) jako referencja obiektu.
6. **Odsłuchy przed generowaniem (bez kosztu):**
   - **E01-S06-002** Marta „Kowalska, słucham.” — 2 słowa, mowa netto 1,41 s (cel planu 0,8 s, +0,61 s), a mowa kończy się
     dokładnie na końcu pliku (1,41 = 1,41 s): sprawdzić, czy „słucham” nie jest ucięte i czy pauza po „Kowalska” nie jest za
     długa.
   - **E01-S06-001** dyżurna (3,63 s), **E01-S06-003** „Kiedy?” (0,52 s), **E01-S06-008** „Tak. Pewnie zakłócenia.” (2,12 s)
     — mowa kończy się na samym końcu pliku: sprawdzić, czy ostatnie słowo nie jest ucięte (jak S05-004 w sc. 5).
   - **E01-S06-005** Tomek „Co?” — to nagranie z historii właściciela (ten sam plik 031 co „Co?” w sc. 2, ujęcie J): czy to
     samo wykonanie ma zostać w sc. 6 (tam: zdziwienie, tu: niepokój, BEAT L59).
   - (S06-004 2,09 s / 3 słowa, S06-006 4,70 s / 11 słów, S06-007 2,26 s / 4 słowa — w normie przy „spokojnie”.)
7. **Decyzje właściciela (krótko):** (a) telefon ścienny dodany na ścianie czołowej z prawej od telebimu (zamiast „na ścianie
   po P”, której na referencjach nie ma) — alternatywa: Marta odbiera na telefonie biurkowym przy pustym stanowisku obok, ale
   wtedy „idzie do telefonu” (SCEN L545) traci sens; (b) spojrzenie na szafę w LEWO (szafa z lewej od telebimu, jak w sc. 2)
   zamiast „ku P”; (c) UJ9-02 dyżurna sama w kadrze, reakcja Marty w UJ9-03; (d) słuchawka w prawej ręce przy prawym uchu;
   (e) UJ9-11 i UJ9-12 w jednym klipie; (f) w UJ9-01 rozmowa Marty z Tomkiem tylko gestem, bez ruchu ust; (g) Tomek po UJ9-13
   zostaje przy telefonie poza kadrem (LK-05, Q-15 A planu).
8. **Brakujące referencje:** telefonu ściennego nie ma na żadnym obrazie sali (pkt 1–2 — obowiązkowe); brak widoku tylnej
   ściany spójnego z `glowny` (na `widok_S` szklane drzwi są po drugiej stronie — w UJ9-02 kadr bez drzwi; przy problemach
   Seedream tła dyżurnej, ok. 0,04 USD); brak obrazu stanowiska Marty z bliska (pkt 3). Postacie: komplet (`MARTA_38`,
   `TOMEK_35`, `DYZURNA_30`). Długopis i słuchawka — tylko opis w prompcie.

Koszt przygotowania: obowiązkowe 2 (pkt 1–2) + klatki 5–6 (pkt 4) + 0–2 opcjonalne (pkt 3, tło dyżurnej) = 7–10 obrazów,
ok. 0,28–0,40 USD.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Generować (s) | Koszt (USD) |
|---|---|---|
| UJ9-01 | 4 | 0,27 |
| UJ9-02 | 8 | 0,54 |
| UJ9-03 | 7 | 0,47 |
| UJ9-04 | 5 | 0,34 |
| UJ9-05 | 9 | 0,61 |
| UJ9-06 | 11 | 0,74 |
| UJ9-07 | 6 | 0,41 |
| UJ9-08 | 5 | 0,34 |
| UJ9-09 | 4 | 0,27 |
| UJ9-10 | 8 | 0,54 |
| UJ9-11/12 | 7 | 0,47 |
| UJ9-13 | 6 | 0,41 |
| UJ9-14 | 6 | 0,41 |
| UJ9-15 | 4 | 0,27 |
| UJ9-16 | 4 | 0,27 |
| UJ9-17 | 4 | 0,27 |
| **Razem wideo** | **98 s (16 klipów)** | **ok. 6,62 USD** (98 × 0,0675 = 6,615; suma zaokrągleń w wierszach 6,63) |
| Obrazy przygotowawcze (sek. 5) | 7–10 obrazów | ok. 0,28–0,40 USD |

Porównanie: tabela audio dla UJ09 = 94 s w 17 klipach; tu +4 s (UJ9-03 +3, UJ9-08 +1, UJ9-14 +2, połączenie UJ9-11/12 −2),
jeden klip mniej. Po wycięciu zapasów i przycięciu w montażu sekwencja ma długość planu po audio (70,0 s).

Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy chodzeniu i siadaniu (UJ9-03, -08, -13, -14) dodatkowo 10 kl./s
   na wycinku stóp i krzesła; przy słuchawce (UJ9-04, -07) wycinek dłoni.
2. Stopy zawsze na podłodze; sylwetka nie nachodzi na biurko, krzesło, szafę ani ścianę z telefonem; Tomek idzie po wolnym
   pasie przy ścianie czołowej.
3. Liczba osób = tyle, ile w karcie; nikt nie jest zdublowany (szczególnie dyżurna vs Marta — kucyk vs kok); strony kadru
   zgodne z osią (Marta z prawej, Tomek z lewej).
4. Szklane drzwi zamknięte i nieużywane; szafa zamknięta (oba skrzydła) w każdej klatce; telefon biurkowy nie dzwoni; mapa
   na telebimie zielona, mapa Polski.
5. Usta: pomiar na wycinku ust co 0,1 s; słuchawka nie zasłania ust; w ujęciach bez mowy usta zamknięte cały klip; plik audio
   przesuwany do ruchu ust (bez ponownego generowania).
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (długopis, krzesło odsunięte/wsunięte, słuchawka w prawej
   ręce, na widełkach po UJ9-07).
7. Brak czytelnego tekstu w obrazie (monitory, mapa, aparat telefonu, szafa).
8. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz); efekty (słuchawka, krzesło) nałożone na
   zmierzone klatki.
