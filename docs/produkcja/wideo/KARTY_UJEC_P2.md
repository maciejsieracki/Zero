# E01 — Blok P2 (Warszawa, ok. 11 lat po przyjeździe): karty ujęć z rozpisaniem sekunda po sekundzie

> **ZERO-DOC-12/R1** · S07. W odcinku 2 po v40 zastosowano v41 i bliższy plan w przedziale [2025, 2086) klatek, aby ominąć dryf krzesła. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ08_blok_p2.md` (sek. 2, 3A–3C, 3E, 3.4, 5, 6; kwestie, kolejność, źródła), okna ust z
realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (sekcja `## UJ08_blok_p2`), mowa netto
`docs/produkcja/audio/E01_czasy_realne.json` (E01-P2-001…018), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`
(§0, §3, §9, §11, §12, §14 i dodatki po scenie 02), wzór `KARTY_UJEC_P1.md`. Obrazy referencyjne obejrzane na planszach
`/tmp/claude-0/plansze/UJ08_blok_p2_*.jpg` (M09, M10, M10 w lustrze, VERA_P2_35, DABROWSKI_P2_41, kierunki 3/4, AGA starsze).
Ten plik niczego nie generuje i nic nie kosztuje.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 7** (dawny blok P2, UJ8) — pierwsza niegotowa sekwencja po scenie 6; szczegółowa analiza: `ANALIZA_gotowosci_scena7_P2.md` (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Napis czasu:** na ekranie po angielsku „WARSAW. 29 YEARS AGO” — lewy dolny róg, 0,5–4,5 s sceny, wejście i zanik 0,4 s, `#F2F2F2` z cieniem, dodawany w montażu `narzedzia/napis_czasu.sh` (bez kosztu); poprzednie brzmienia napisu w tej karcie nieaktualne [ECHO-151, ECHO-152; B-152].
- **Epoka w poleceniach:** scena dzieje się ok. 29 lat przed teraźniejszością (Vera ok. 35 lat); w poleceniach tylko „about 29 years ago”; każde inne określenie epoki niż ok. 29 lat (np. „about 40 years ago”, „about 15 years ago”) = błąd [poprawka po `OCENA_UJECIA-014_przeglad_planow.md` N1] [ECHO-150 pkt 2; B-180].
- **Muzyka przeszłości:** motyw TM-02 na fortepian, poziomy jak w zaakceptowanej scenie 5 (wzorzec) [ECHO-166 Q07 A, Q08 A, ECHO-184].

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Napis w UJ8-01** — zamiast „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE.” (sek. 0) obowiązuje „WARSAW. 29 YEARS AGO”, 0,5–4,5 s sceny, montaż [ECHO-152]. Tytuł karty („ok. 11 lat po przyjeździe”) to tylko opis epoki — zgodny (Vera przyjechała 40 lat temu).
- **Okna mowy poprawione wg pomiaru plików** (tabela A0.3) — start okna = otwarcie ust zostaje jak w karcie, koniec = start + zmierzona długość mowy; różnice do −0,58 s (UJ8-03) [ECHO-180; `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 7”]. Przy rozbieżności z sek. 4 obowiązuje tabela A0.3.
- **UJ8-09 „Co?” (E01-P2-006) — audio JEST (sprostowanie r3):** stary plik `031_…` to był głos Tomka (Maciej), nie Very; zastąpiony nagraniem głosem Very `E01-P2-006_v2.mp3` (miks v6 go używa, ocena dograń: najbliższa Vera 5/5), okno 1,28–1,83 (tabela A0.4). Zostaje formalna decyzja właściciela Q25 (9 kwestii nagranych wcześniej złymi głosami; ECHO-201, ECHO-202, ECHO-204); do jej zamknięcia nie generować UJ8-09. Stare okno 1,30–2,02 było liczone z cudzego pliku [`AUDYT_czasow_dialogow_E01.md` sek. 3; ECHO-201: Q25].
- **UJ8-23 „Pod czerwonym. … Już wiem.”** — zmierzona pauza między frazami w pliku 1,24–1,51 s (0,27 s) — za krótka na odłożenie kartek i wstanie. Do czasu decyzji właściciela obowiązuje wariant z karty „wstaje dopiero po kwestii” (Q-12 C, sek. 4 UJ8-23); okna fraz w klipie: 1,50–2,71 i 2,98–3,57 [ECHO-153, ECHO-176].
- **Mała Aga i Vera — język kwestii kuchni (ECHO-318, 2026-12-11; było: „po norwesku — napisy polskie”, blokada UJ8-25…27 zdjęta):** zmiana scenariusza na polecenie właściciela: w scenie 7 Vera i Aga mówią **po polsku, bez napisów i bez norweskiego** (E01-P2-015, -016; -017 bez wskazania języka, po polsku jak nagranie); powód diegetyczny: Vera ma ojca polskiego pochodzenia. Nagrania zostają bez zmian (miks v6: `E01-P2-015_v2.mp3`, `E01-P2-016.mp3`, `E01-P2-017_v7.mp3`; głos Agi wg `OCENA_AUDIO_sc7_sc8_r3_r4.md`). Okna ust bez zmian: UJ8-25 3,64 s, UJ8-26 2,23 s (pauza 1,97–2,21), UJ8-27 2,66 s — każde mieści się w swoim klipie (koniec okna 5,15 / 3,54 / 4,17 s przy klipach 7 / 5 / 5 s; w UJ8-25 mowa kończy się 0,02 s przed cięciem montażu 5,167 s — nie przycinać). UJ8-09 zostaje zablokowane do decyzji Q25 (linia wyżej). Pozostałe sceny z norweskim Very (Oslo itd.) nie zmienione: `SC7_JEZYK_VERY_INNE_SCENY.md`.
- **Ucięte końcówki:** w plikach E01-P2-005, -008, -012, -013, -016 mowa trwa do samego końca pliku (po mowie 0,00–0,01 s) — odsłuch ostatniego słowa przed generowaniem [B-128].
- **Tempo dialogu (montaż):** odstęp ≤ 1,0 s w parach UJ8-08→09, 09→10, 12→13, 16→17, 21→22, 22→23, 25→26; dłuższa przerwa dozwolona tylko tam, gdzie scenariusz zapisał akcję: UJ8-03→04 („patrzy, milczy przez chwilę”), UJ8-13→14 („Chwila ciszy. On odwraca się.”), UJ8-27→28 (podnosi Agę przed „Jutro park”) [ECHO-172, ECHO-176].
- **Ciągłość postaci między scenami:** Vera (35) i Marek (41) to te same osoby co w zaakceptowanej scenie 5 (Vera 24: długie jasne blond włosy; Dąbrowski 30: ciemnobrązowe włosy) — Evaluator porównuje twarze klatek z klatkami sceny 5, nie tylko z referencjami P2 [`INSTRUKCJA_generowania_i_weryfikacji_klatek.md`, ECHO-155].
- **Głos Dąbrowskiego:** nagrania P2 są głosem „Matt – Deep & Calm” (profil Dąbrowskiego P2 wg A04 GL-06, starszy o 11 lat); przed montażem odsłuch porównawczy ze sceną 5, żeby widz rozpoznał tę samą osobę (propozycja w analizie gotowości) [spec `media/elevenlabs_nowe/spec_tts_E01_brakujace.json`].
- **Muzyka:** w bibliotece są wersje robocze TM-02 w.2 `media/muzyka/E01/E01_M_scena07_TM02w2_przeszlosc_v1.mp3` i `_v2.mp3` (po 60 s, a-moll); scena trwa ok. 3–3,5 min, więc kształt 50/30/50 na całą scenę wymaga decyzji (przedłużenie / pętla / kuchnia bez muzyki jak w starym opisie) — PYTANIE w analizie gotowości [ECHO-169, ECHO-173, ECHO-179].
- **Przejście na końcu:** „CUT do Sceny 6” w UJ8-30 oznacza dawną numerację — w filmie to cięcie do **sceny 8** (PSE, T−9) [`NUMERACJA_SCEN_E01.md`].
- **Koszt bez zmian:** 29 klipów, 172 s ≈ 11,61 USD (0,0675 USD/s); z zapasem na powtórki 20–30 % ≈ 13,9–15,1 USD; obrazy przez GPT (opłacone z góry) [`ZBIORCZE_decyzje_kart_ujec_E01.md` sek. 1; ECHO-201].

### A0.3 Okna mowy wg pomiaru plików (próg −35 dBFS, ramki 10 ms; zastępują okna z sek. 4)

> **Aktualizacja ECHO-213, 2026-12-09:** kolumna „Okno po poprawce” jest nieaktualna — obowiązuje **A0.4** (okna z sygnału finalnego audio). Tabela zostaje jako ślad.

| Ujęcie | Kwestia (plik `media/elevenlabs_nowe/E01/`) | Mowa w pliku [s] | Okno w karcie [s klipu] | **Okno po poprawce** [s klipu] | Plik wchodzi na oś klipu w [s] |
|---|---|---|---|---|---|
| UJ8-03 | E01-P2-001 | 0,08–9,95 (9,87) | 1,50–11,95 | **1,50–11,37** | 1,42 |
| UJ8-04 | E01-P2-002 | 0,12–6,53 (6,41; pauza 1,02–1,47) | 2,00–8,55 | **2,00–8,41** | 1,88 |
| UJ8-05/06 | E01-P2-003 (Vera) | 0,00–1,71 (1,71) | 1,50–3,21 | **1,50–3,21** | 1,50 |
| UJ8-05/06 | E01-P2-004 (Marek) | 0,02–1,86 (1,84) | 3,30–5,49 | **3,30–5,14** | 3,28 |
| UJ8-08 | E01-P2-005 | 0,12–1,92 (1,80) | 1,50–3,46 | **1,50–3,30** | 1,38 |
| UJ8-09 | E01-P2-006 | `E01-P2-006_v2.mp3` (Vera; stary plik 031 = głos Tomka, nieużywany) | 1,30–2,02 (stare) | 1,28–1,83 (A0.4) | — |
| UJ8-10 | E01-P2-007 | 0,02–5,25 (5,23) | 1,50–6,76 | **1,50–6,73** | 1,48 |
| UJ8-12 | E01-P2-008 | 0,09–2,08 (1,99) | 1,50–3,62 | **1,50–3,49** | 1,41 |
| UJ8-13 | E01-P2-009 | 0,01–1,84 (1,83) | 1,50–3,35 | **1,50–3,33** | 1,49 |
| UJ8-16 | E01-P2-010 | 0,11–3,32 (3,21; pauza 0,96–1,43) | 1,30–4,64 | **1,30–4,51** | 1,19 |
| UJ8-17 | E01-P2-011 | 0,01–1,36 (1,35) | 1,50–2,86 | **1,50–2,85** | 1,49 |
| UJ8-21 | E01-P2-012 | 0,19–3,04 (2,85) | 1,30–4,19 | **1,30–4,15** | 1,11 |
| UJ8-22 | E01-P2-013 | 0,10–2,79 (2,69) | 1,50–4,35 | **1,50–4,19** | 1,40 |
| UJ8-23 | E01-P2-014 | 0,03–2,10 (2,07; pauza 1,24–1,51) | 1,50–3,77 | **1,50–2,71 i 2,98–3,57** | 1,47 |
| UJ8-25 | E01-P2-015 | 0,03–3,29 (3,26) | 1,50–4,79 | **1,50–4,76** | 1,47 |
| UJ8-26 | E01-P2-016 | 0,06–2,32 (2,26; pauza 0,73–0,97) | 1,30–3,65 | **1,30–3,56** | 1,24 |
| UJ8-27 | E01-P2-017 | 0,03–2,48 (2,45; pauzy 0,23–0,41, 1,27–1,65) | 1,50–4,00 | **1,50–3,95** | 1,47 |
| UJ8-28 | E01-P2-018 | 0,03–1,86 (1,83; pauza 0,87–1,23) | 2,30–4,17 | **2,30–4,13** | 2,27 |

Pomiar: `ffmpeg` → mono 48 kHz, szczyt w ramkach 10 ms, mowa = ≥ 3 kolejne ramki > −35 dBFS (ta sama metoda co `AUDYT_czasow_dialogow_E01.md`; wyniki zgodne z audytem). Długości klipów z sek. 6 bez zmian — każda kwestia mieści się w klipie z zapasem ≥ 1,8 s.

### A0.4 Okna ust i montaż wg finalnego audio sceny 7 (aktualizacja ECHO-213, 2026-12-09)

Źródło: stem mowy `media/audio_scen/E01/E01_SCENA07_stem_mowa_v6.flac` ścieżki `E01_SCENA07_audio_v6.flac` (ffprobe 147,792 s;
Final Control PASS `docs/produkcja/audio/FC_AUDIO_sc7_sc8.md`; stem mowy v6 = v5 bitowo). Oś montażu: `E01_SCENA07_os_v6.json`.
**Okna liczone z sygnału:** start = początek mowy przy −40 dB (wdechu nie wykryto); koniec = późniejszy koniec z
`silencedetect` −35 i −40 dB (d = 0,2 s); czas klipu = czas sceny − początek ujęcia na osi + in. Pauzy > 0,2 s przy −40 dB,
„tylko −35” = ciche wybrzmienie (domknięcie ust opcjonalne). Granice słów/fraz, metoda i 6 przykładów obliczenia:
`docs/produkcja/audio/OKNA_UST_sc7_sc8.md`. Tabela zastępuje okna z A0.3 i sek. 4 (tamte zostają jako ślad). „Montaż in–out” =
fragment wygenerowanego klipu, który wchodzi do montażu (reszta to zapas wycinany).

| Ujęcie | Kwestia | Kto mówi / kadr | Okno ust — było [s klipu] | **Okno ust — jest (sygnał)** [s klipu] | Okno [s sceny] | Pauzy > 0,2 s [s klipu] | Montaż in–out [s klipu] | Na osi sceny [s] | W montażu [s] | Generować [s] |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ8-01 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 0,000–4,000 | 4,000 | 4 |
| UJ8-02 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 4,000–8,000 | 4,000 | 4 |
| UJ8-03 | E01-P2-001 Vera (`E01-P2-001_v3.mp3`) | Vera — w kadrze (plan średni, sama) | 1,50–11,37 | **1,50–10,93** | 9,50–18,93 | — | 0,000–12,125 | 8,000–20,125 | 12,125 | 14 |
| UJ8-04 | E01-P2-002 Marek (`E01-P2-002.mp3`) | Marek — w kadrze (zbliżenie, sam) | 2,00–8,41 | **2,00–8,43** | 22,12–28,56 | 2,90–3,35 | 0,000–8,792 | 20,125–28,917 | 8,792 | 10 |
| UJ8-05/06 | E01-P2-003 Vera (`E01-P2-003.mp3`) | w kadrze oboje (zbliżona dwójka) | 1,50–3,21 | **1,50–3,21** | 29,42–31,13 | 2,12–2,35 (tylko −35) | 1,000–7,000 | 28,917–34,917 | 6,000 | 7 |
| UJ8-05/06 | E01-P2-004 Marek (`E01-P2-004.mp3`) | w kadrze oboje (zbliżona dwójka) | 3,30–5,14 | **3,30–5,25** | 31,22–33,17 | 4,59–4,92 | 1,000–7,000 | 28,917–34,917 | 6,000 | 7 |
| UJ8-07 | — (bez mowy) | — | — | — | — | — | 0,000–5,000 | 34,917–39,917 | 5,000 | 5 |
| UJ8-08 | E01-P2-005 Marek (`E01-P2-005_v2.mp3`) | Marek — w kadrze (plan średni); Vera nieostra przy krawędzi albo poza kadrem | 1,50–3,30 | **1,49–3,37** | 41,41–43,28 | — | 0,000–3,750 | 39,917–43,667 | 3,750 | 5 |
| UJ8-09 | E01-P2-006 Vera (`E01-P2-006_v2.mp3`) | Vera — w kadrze (zbliżenie) | brak audio (1,30–2,02 z cudzego pliku) | **1,28–1,83** | 44,03–44,58 | — | 0,917–2,083 | 43,667–44,833 | 1,167 | 5 |
| UJ8-10 | E01-P2-007 Marek (`E01-P2-007.mp3`) | Marek — w kadrze (zbliżenie) | 1,50–6,73 | **1,50–6,74** | 45,25–50,49 | — | 1,083–8,000 | 44,833–51,750 | 6,917 | 11 |
| UJ8-11 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 51,750–55,750 | 4,000 | 4 |
| UJ8-12 | E01-P2-008 Vera (`E01-P2-008_v3.mp3`) | Vera — w kadrze (zbliżenie) | 1,50–3,49 | **1,51–4,02** | 57,26–59,77 | — | 0,000–4,333 | 55,750–60,083 | 4,333 | 6 |
| UJ8-13 | E01-P2-009 Marek (`E01-P2-009.mp3`) | Marek — w kadrze (zbliżenie) | 1,50–3,33 | **1,50–2,39** | 60,50–61,39 | — | 1,083–6,000 | 60,083–65,000 | 4,917 | 6 |
| UJ8-14 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 65,000–69,000 | 4,000 | 4 |
| UJ8-15 | — (bez mowy) | — | — | — | — | — | 0,000–5,000 | 69,000–74,000 | 5,000 | 5 |
| UJ8-16 | E01-P2-010 Marek (`E01-P2-010.mp3`) | Marek — w kadrze (plan średni, twarz 3/4, wzrok w dół) | 1,30–4,51 | **1,30–4,53** | 75,30–78,53 | 2,30–2,63 | 0,000–7,000 | 74,000–81,000 | 7,000 | 7 |
| UJ8-17 | E01-P2-011 Vera (`E01-P2-011_v3.mp3`) | Vera — w kadrze (plan średni) | 1,50–2,85 (stare nagranie) | **1,51–3,75** | 81,42–83,67 | — | 1,083–7,000 | 81,000–86,917 | 5,917 | 7 |
| UJ8-18 | — (bez mowy) | — | — | — | — | — | 0,000–5,000 | 86,917–91,917 | 5,000 | 5 |
| UJ8-19 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 91,917–95,917 | 4,000 | 4 |
| UJ8-20 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 95,917–99,917 | 4,000 | 4 |
| UJ8-21 | E01-P2-012 Marek (`E01-P2-012_v3.mp3`) | Marek — w kadrze (plan średni) | 1,30–4,15 | **1,27–4,56** | 101,19–104,48 | 2,25–2,53 (tylko −35) | 0,000–4,917 | 99,917–104,833 | 4,917 | 6 |
| UJ8-22 | E01-P2-013 Vera (`E01-P2-013_v2.mp3`) | Vera — w kadrze (plan średni) | 1,50–4,19 | **1,50–4,28** | 105,33–108,11 | — | 1,000–4,708 | 104,833–108,542 | 3,708 | 6 |
| UJ8-23 | E01-P2-014 Marek (`E01-P2-014.mp3`) | Marek — w kadrze (plan średni-ogólny, usta małe) | 1,50–2,71 i 2,98–3,57 | **1,51–3,59** | 109,05–111,13 | 2,72–2,98 (tylko −35) | 1,000–7,000 | 108,542–114,542 | 6,000 | 7 |
| UJ8-24 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 114,542–118,542 | 4,000 | 4 |
| UJ8-25 | E01-P2-015 Aga (`E01-P2-015_v2.mp3`) | Aga — w kadrze (zbliżona dwójka z Verą) | 1,50–4,76 | **1,51–5,15** | 120,05–123,69 | — | 0,000–5,167 | 118,542–123,708 | 5,167 | 7 |
| UJ8-26 | E01-P2-016 Vera (`E01-P2-016.mp3`) | Vera — w kadrze (zbliżenie) | 1,30–3,56 | **1,31–3,54** | 124,10–126,34 | 1,97–2,21 | 0,917–5,000 | 123,708–127,792 | 4,083 | 5 |
| UJ8-27 | E01-P2-017 Aga (`E01-P2-017_v7.mp3`) | Aga — w kadrze (plan średni-ogólny KA, twarz z profilu ku tacie; trzy osoby; r2: było „profil, trzy osoby”) | 1,50–3,95 | **1,51–4,17** | 129,30–131,96 | 1,67–1,88; 2,77–3,11 | 0,000–5,000 | 127,792–132,792 | 5,000 | 5 |
| UJ8-28 | E01-P2-018 Marek (`E01-P2-018.mp3`) | Marek — w kadrze (zbliżona dwójka z Agą) | 2,30–4,13 | **2,31–4,15** | 135,10–136,94 | 3,17–3,43 | 0,000–7,000 | 132,792–139,792 | 7,000 | 7 |
| UJ8-29 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 139,792–143,792 | 4,000 | 4 |
| UJ8-30 | — (bez mowy) | — | — | — | — | — | 0,000–4,000 | 143,792–147,792 | 4,000 | 4 |
| **Razem** | | | | | | | | | **147,792** | **172** |

Długość montażu: było — brak (karta podawała tylko generowanie 172 s, sek. 6) → jest **147,792 s** = ffprobe
`E01_SCENA07_audio_v6.flac` (147,791688 s; suma osi JSON 147,7917, suma zaokrąglonych wierszy 147,793); generowanie bez zmian **172 s**. Mówiący jest w kadrze we wszystkich 17 ujęciach z mową.

Uwagi do A0.2 (ślad, nie kasuję): UJ8-09 „Co?” — było „BRAK AUDIO” → jest `E01-P2-006_v2.mp3`, okno 1,28–1,83; UJ8-17 — było
okno ze starego nagrania „Wiem. Idę.” → jest `E01-P2-011_v3.mp3` „Będę na ósmą. Dobranoc.”, 1,51–3,75; UJ8-23 — było
1,50–2,71 i 2,98–3,57 → jest 1,51–3,59 z pauzą 2,72–2,98 (tylko −35; wstaje dopiero po kwestii, jak w A0.2).
**Zgłoszenia (audio bez zmian):** UJ8-25 — mowa kończy się 0,02 s przed cięciem (123,69 / 123,708 s): nie przycinać out
5,167 s. Para pytanie → odpowiedź P2-017 → P2-018 = 3,14 s (> 1 s, ECHO-172/176) — w karcie akcja (podnosi Agę 0,3–1,8 s);
P2-010 → P2-011 = 2,89 s (wyjątek akcji w osi JSON); P2-001 → P2-002 = 3,19 s („patrzy, milczy”).


### A0.5 Synchronizacja z klatkami obowiązującymi i wytycznymi generatora (SC7-WIDEO, ECHO-311, 2026-12-11)

Obowiązujące klatki START i KONIEC: `media/grafika_seedream/E01_sc7_sc8/SC7_ZAMKNIECIE.md` (35 z 35, ECHO-301). Spis zmian kart i promptów:
`docs/produkcja/wideo/SC7_WIDEO_ZMIANY.md`; podział na ujęcia: `SC7_WIDEO_PLAN.md`; dźwięk i montaż: `SC7_DZWIEK_MONTAZ.md`; koszt: `SC7_KOSZTORYS_WIDEO.md`.
Zasady dopisane do poleceń generatora (bez zmiany fabuły i dialogów): (1) opis sali zależy od stanowiska kamery — w K1 i K1b okien nie ma w kadrze;
(2) rysunek na tablicy „dokładnie jak w pierwszej klatce”, bez nowych napisów poza kreską wskazaną w karcie; (3) małe rekwizyty (garnek, kubek, kartki)
„jak w pierwszej klatce”; (4) blokada A0.2: UJ8-09 nie ruszona (czeka na Q25) — czyta ją bramka; blokada UJ8-25…27 zdjęta w ECHO-318 (język polski, bez napisów); przyczyny i decyzje: `SC7_WIDEO_DO_DECYZJI.md`.


## 0. Co zmieniam względem planu UJ08 (i dlaczego — z rejestru błędów)

| Plan UJ08 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| UJ8-04, -08, -10, -12: „Vera L-kadru, nieostro” / „Dąbrowski P-kadru, nieostro”; UJ8-23 „przez ramię” | w zbliżeniach mówiący SAM w kadrze, partner poza kadrem (kierunek spojrzenia); w planach średnich partner najwyżej DALEJ od kamery niż mówiący, nigdy na pierwszym planie; UJ8-23 bez ramienia | S2-I: ramię/głowa na pierwszym planie = druga, zdublowana postać |
| UJ8-05 i UJ8-06: ta sama zbliżona dwójka po cięciu, kwestia K04 „ciąg dalej” | jeden klip „UJ8-05/06” (7 s): Vera urywa, Marek kończy zdanie w tym samym ujęciu | rejestr scen 0–1: ten sam punkt widzenia po cięciu = urwana klatka; dwa klipy → jedno ujęcie |
| Pozycje L/P „PROPOZYCJA” (sek. 1.2 planu): Vera z lewej strony tablicy, kamera dowolna | Vera stoi/siedzi po WSCHODNIEJ stronie (przy oknach), Marek po ZACHODNIEJ (przy blatach); wszystkie ujęcia z postaciami kręcone od strony tablicy (stanowiska K1, K2, K4) — wtedy Vera zawsze po LEWEJ, Marek po PRAWEJ i widać ich twarze także na siedząco (szczegóły sek. 1) | „Strony bohaterów zmieniają się między ujęciami” (dodatki sc. 02): oś akcji jedna dla całej sceny |
| UJ8-07 „Vera siada. Marek siada obok”, miejsca do siedzenia BRAK DANYCH (LK-02); na referencji krzesła stoją pod tablicą tyłem do niej | dwa krzesła ustawione ok. 1,5 m przed tablicą, siedziskami DO tablicy (poprawa referencji, sek. 5); siadanie: odkładają kredę, krok w tył, siadają; kamera statyczna, TRYB KLATEK; 5 s zamiast 3 | S2-L: siadanie/ruch przy meblach bez wyznaczonej drogi; S2-C: dużo akcji w krótkim klipie |
| UJ8-15/16 „zbiera papiery” (gdzie — BRAK DANYCH) | papiery leżą na blacie przy zachodniej ścianie (tak jest na referencji `glowny`); Marek wstaje, dwa kroki w prawo kadru po wolnej podłodze do blatu; TRYB KLATEK w UJ8-15 | S2-L v2: droga skąd–dokąd po wolnej podłodze |
| UJ8-17 „zbliżenie Very, wstaje i wychodzi z kadru” | plan średni (nie zbliżenie), Vera mówi, wstaje i odchodzi w głąb ku drzwiom; drzwi w tle ZAMKNIĘTE, w tym klipie do nich nie dochodzi; 7 s; TRYB KLATEK | S2-H: zmiana planu w jednym klipie; S2-A: drzwi bez jawnego stanu |
| UJ8-18 „Vera poza kadrem”, dźwięk drzwi „ZAŁOŻENIE” | Marek po prawej przy blacie, w głębi kadru Vera otwiera drzwi, wychodzi i zamyka je za sobą — z ręką i sekundą; 5 s (2 s ciszy po zamknięciu, ROZP L536) | S2-A: drzwi zawsze z jawnym otwarciem/zamknięciem; dźwięk na zmierzone klatki |
| UJ8-24 „kamera podążająca za dzieckiem” | kamera STATYCZNA, droga Agi po wolnej podłodze (dywanik na środku) opisana; TRYB KLATEK | S2-L v2: ruch postaci między meblami + ruchoma kamera = przechodzenie przez meble |
| UJ8-25 „Aga chwyta fartuch mamy” (tylko BEAT 20) | bez fartucha i bez chwytania: Vera nie ma fartucha na referencji; Aga staje obok i patrzy w górę | strój z referencji, nie ze scenariusza/beatów (dodatki sc. 02) |
| UJ8-28 bierze Agę na ręce, okno 1,30–3,17 | najpierw podnosi (0,3–1,8 s), potem mówi: okno przesunięte o +1,00 s → 2,30–4,17; klip 7 s | S2-C: akcja fizyczna kończy się PRZED oknem mowy |
| UJ8-23 „(wstaje, idzie)” w środku kwestii | „Pod czerwonym.” na siedząco, wstaje w pauzie wewnątrz nagrania, „Już wiem.” na stojąco, potem wychodzi [ECHO-213 r4: nieaktualne — obowiązuje wariant A0.2: obie frazy na siedząco, wstaje 3,9–5,3 s klipu]; 7 s; TRYB KLATEK; miejsce pauzy z odsłuchu (sek. 5) | S2-C; S2-L |
| Napis „WARSAW. 29 YEARS AGO” w UJ8-01 (dawniej „WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE.”) [ECHO-152] | tylko w montażu (prompt: zero tekstu w kadrze); równania na tablicy jako schemat bez liter i cyfr | AN3 R-45; generator psuje napisy |
| Kuchnia: Vera przy kuchence L, Marek P (PROPOZYCJA), a referencja `M10…glowny` ma kuchenkę po PRAWEJ | referencja kuchni odbita w lustrze (bez kosztu): kuchenka z lewej, stół z prawej — oś planu zachowana | oś akcji; referencja zgodna z inscenizacją (§12 pkt 3) |
| Tło dźwiękowe laboratorium „szum wentylacji” (BEAT L20) | „cicha sala, odległa cisza budynku” — BEZ szumu wentylacji i bez buczenia (kontrola pasma < 200 Hz) | dodatki sc. 02: tło z buczeniem / „szum” |
| Okna mowy | z mowy netto (realne audio), +1 s zapasu; ruch fizyczny kończy się PRZED oknem albo okno przesunięte | S2-B, S2-C, S2-D |

## 1. Geografia miejsc (stała dla wszystkich ujęć)

Uwaga ogólna: widoki `_widok_N/E/S/W` obu lokacji są ze sobą NIESPÓJNE (generowane osobno: w M09 tablica pojawia się na
dwóch różnych ścianach, w M10 kuchenka, lodówka i drzwi są w każdym widoku gdzie indziej). Dlatego obowiązuje JEDEN obraz
główny na lokację, a widoki z innych stron trzeba zrobić na jego bazie (sek. 5). Poniżej układ wyprowadzony z obrazu głównego.

**Laboratorium UW (M09), obraz główny `M09_UW_LABORATORIUM_TABLICA_glowny` (= `widok_N`).** Kierunki umowne: tablica na
ścianie PÓŁNOCNEJ (na wprost w `glowny`), zielona, z dwoma kolorami kredy (biała i żółta) — schemat z prostokątów i strzałek.
Ściana WSCHODNIA (prawa w `glowny`): dwa duże okna, za nimi noc i światła miasta, pod oknami parapet. Ściana ZACHODNIA (lewa):
ciągły blat laboratoryjny z szufladami, na nim lampka i luźne kartki. Przed oknami (prawy pierwszy plan `glowny`) drewniany
stolik z lampką i kartkami. Pod tablicą stoją dwa drewniane krzesła — do przestawienia (sek. 5). Światło: noc, ciepłe lampki
biurkowe, bez górnych świetlówek. **Drzwi:** w ścianie POŁUDNIOWEJ, nieco na wschód od środka (`widok_S`) [PORZADKI-sc7-sc8-02: było „nieco na zachód od środka”; kanon `widok_S`, w. 166 i 313, nota DECYZJE 2026-12-10]: drewniane, gładkie,
klamka po PRAWEJ stronie skrzydła (patrząc od środka sali), zawiasy po lewej, otwierają się DO ŚRODKA sali (ustalenie dla
inscenizacji — referencja nie pokazuje kierunku). **Wolna podłoga:** pas ok. 1,5 m między tablicą a krzesłami; od krzeseł do
blatu zachodniego ok. 1,5 m; od krzesła Very do drzwi — prosto na południe, między krzesłami a stolikiem przy oknie.

**Stały mebel przy drzwiach — UNIEWAŻNIONE (ECHO-358/359 P13, korekta 2026-12-11; dopisek ECHO-349 był błędnym odczytem):** przy drzwiach (ściana W3)
NIE MA biurka, ani szarego, ani żadnego innego, i nie ma tablicy; drzwi stoją w gładkiej ścianie. Szare biurko z włączoną lampką biurkową
(ciągły blat z szufladami, szafki szare, ECHO-365) stoi na ścianie przyległej **W4** (zachodniej) i jest tam przez całą scenę 7; wzorzec: ujęcie
ok. 0:52 filmu v9 (UJ8-11, kl. 1248). Za Verą (UJ8-12, ok. 0:56, ECHO-359 P14) w kadrze tylko tablica i ściana, bez drzwi i biurka. ECHO-342
(biurka przy drzwiach nie ma) wraca w mocy. Układ ścian: `media/E01_sc7/pokoje/POKOJ_LAB_sc7.md`. Kopia przed korektą:
`_kopie_przed_ECHO358_KARTY/KARTY_UJEC_P2.md`. Tekst unieważniony, zostawiony dla śladu:

> ~~**Stały mebel przy drzwiach (dopisane, ECHO-349, P1 = A; nic powyżej nie zmieniono):** szare biurko z szufladami i włączoną lampką biurkową (blat szary, korpus z szufladami szary lub brązowy, metalowy klosz) stoi przy ścianie z drzwiami, tuż obok drzwi, w tym samym miejscu przez całą scenę 7. W kadrze od strony okien (UJ8-07) jest po PRAWEJ od drzwi, na prawym brzegu; w kadrach K1/K1b i UJ8-05/06, UJ8-12, UJ8-15 do UJ8-18 widać je jako blat z lampką pod ścianą obok drzwi (Dąbrowski przy nim pracuje, UJ8-15 do UJ8-18). Nie znika, nie zmienia koloru ani miejsca i nie „wsuwa się” w kadr; w ciepłym świetle lampki (UJ8-08, UJ8-11) blat może wyglądać cieplej, ale nie ma być w innym miejscu. Kontrola między ujęciami: tabela biurka w `media/E01_sc7/RAPORT_MONTAZ_SC7_V8.md`. Zastępuje „ma zniknąć” z ECHO-342.~~

**Stanowiska kamery w laboratorium (stałe):**
- **K1** — róg przy OKNACH, przy prawym końcu tablicy, patrzy na południowy zachód. Vera bliżej kamery i po LEWEJ, Marek
  dalej i po PRAWEJ, tablica przy prawej krawędzi kadru; postacie zwrócone do tablicy = twarzą w 3/4 do kamery. Tło: blat
  zachodni, ściana południowa z drzwiami.
- **K2** — róg przy BLATACH, przy lewym końcu tablicy, patrzy na południowy wschód. Marek bliżej i po PRAWEJ, Vera dalej po
  LEWEJ; tablica przy lewej krawędzi. Tło: okna wschodnie, ściana południowa z drzwiami.
- **K3** — na wprost tablicy z sali (jak `glowny`), tylko inserty bez postaci (UJ8-01, UJ8-19). [SC7-WIDEO-01: według przyjętych klatek 01S i 19S kadr to tablica na środku, lampka na blacie z lewej, okno z prawej, dwa puste krzesła pod tablicą; było — „plan bliski, kadr ciasny na tablicę”; ECHO-301, SC7_ZAMKNIECIE.md]
- **K4** — przy tablicy, plecami do niej, patrzy na południe: dwa krzesła z siedzącymi twarzą do kamery; Vera LEWA, Marek
  PRAWY; tło: ściana południowa z drzwiami (zamknięte), z prawej koniec blatu zachodniego, z lewej okna.
- **K1b** — [SC7-WIDEO-02: dopisane wg przyjętych klatek UJ8-17 i UJ8-18 oraz KOREKTA_KARTY_UJ8-18.md; ECHO-290, ECHO-301] wariant K1 bliżej
  drzwi: drzwi w gładkiej ścianie z LEWEJ strony kadru tuż przy kamerze (zawiasy po lewej, klamka po prawej), tablica przy prawej
  krawędzi, w głębi blat z lampą i szafkami, dwa krzesła na podłodze; okien w kadrze NIE ma (są za kamerą). Oś akcji bez zmian
  (Vera po LEWEJ, Marek po PRAWEJ). Używane w UJ8-17 i UJ8-18.

**Oś akcji P2 (laboratorium):** Vera zawsze po LEWEJ i patrzy w PRAWO (na Marka i na tablicę); Marek zawsze po PRAWEJ i patrzy
w LEWO (na Verę i na tablicę). Żadne ujęcie z postaciami nie jest kręcone od strony sali (od południa) — inaczej strony się
odwracają.

**Kuchnia (M10), obraz główny `M10_KUCHNIA_VERA_MAREK_glowny` ODBITY W LUSTRZE — jedyna baza kuchni: `M10_mirrored.png` (paczka poprawek 01 §0.6, ECHO-239; B2 ZASTĄPIONY) [PORZADKI-sc7-sc8-01: było „(`…glowny_lustro`, sek. 5)”].** W lustrze:
lewy pierwszy plan — kuchenka elektryczna (garnek z pokrywką, czajnik), obok blat z szufladami i deskami; w głębi z lewej
lodówka; na tylnej ścianie od lewej: krzesełko dziecięce (drewniane, zielone siedzisko) PUSTE przy ścianie, potem
**przejście do korytarzyka — sama futryna, BEZ drzwi**; w głębi korytarzyka drzwi ZAMKNIĘTE przez całą scenę; z prawej
przejścia kredens; prawa ściana: okno z firanką i zlewem. Na środku podłogi dywanik; z prawej okrągły stół z trzema krzesłami
(lewe — od strony przejścia, tylne — przed kredensem, przednie prawe). Światło: lampa sufitowa, w oknie dzień (pora dnia
w SCEN nie podana, LK-07 — zostawiam światło z referencji). **Wolna podłoga:** dywanik między kuchenką a stołem; droga od
tylnego krzesła stołu w lewo, za lewym krzesłem, do przejścia (ok. 2 m); droga od przejścia skosem do kuchenki (ok. 3 m), obok
krzesełka dziecięcego, bez dotykania go.

**Elementy stałe kuchni wg przyjętych klatek** [SC7-WIDEO-05: dopisane; ECHO-290/291, SC7_ZAMKNIECIE.md; zasada: układ mebli, okna, zasłony, kolory stałe, drobiazgi mogą się różnić]: czarny czajnik i garnek na kuchence ze spiralnymi palnikami; półka z deskami do krojenia na lewej ścianie; kremowa lodówka z mosiężną klamką; obraz w ramie i okrągły czerwony gobelin na tylnej ścianie; przejście w drewnianej futrynie; wysoki kredens z otwartymi półkami z pościelą; okno z białą firanką i ciemnobrązową zasłoną, widok na dachy w dzień; zlew z szafką i kosz na śmieci; parkiet z dywanikiem; okrągły stół (talerz, kubek, kartki). Kolor garnka i liczba kartek różnią się między klatkami (wyposażenie dodatkowe) — w poleceniu „jak w pierwszej klatce”.

**[ECHO-380, korekta ścian kuchni; rzut v6 `media/E01_sc7/pokoje/POKOJ_KUCHNIA_sc7_v6.md`]:** szafka przy lewej ścianie jest PROSTA (bez narożnika, L i skosu) i stoi ok. 1,0 m od lodówki; lodówka w rogu przy ścianie jest w pełni widoczna, nic jej nie zasłania; kredens ma widoczne drzwiczki; krzesełko dziecięce i okrągły stół z trzema krzesłami są w kadrach z ich widocznością wg rzutu v6 (w kadrze KA stół w dolnym prawym rogu). Klatki startowe UJ8-24 i UJ8-28 do regeneracji wg tego rzutu.

**Stanowiska kamery w kuchni:** **KA** — plan ogólny jak `M10_mirrored.png` [PORZADKI-sc7-sc8-01: było „jak `glowny_lustro`”], ale kamera ok. 1,5 m dalej (kuchenka cała w kadrze,
nikt przy samej kamerze; sek. 5); **KB** — od strony okna/zlewu, ok. 45° w prawo od KA, na stół i przejście (tło: kredens,
przejście); **KC** — od strony stołu na kuchenkę (tło: lodówka, półka, ściana). **Oś akcji kuchni:** Vera przy kuchence po
LEWEJ, Marek przy stole i w przejściu po PRAWEJ; Aga wbiega z przejścia w głębi.

**Barwa:** pośrednia — cieplejsza niż Oslo, chłodniejsza niż dzisiejsza Warszawa (BEAT L17, rząd 4; SCEN dla P2 milczy) — każdy
prompt. Laboratorium: noc, ciepłe lampki; kuchnia: ciepłe światło domowe.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Vera (ok. 35) | `VERA_P2_35_glowny`; patrzy w PRAWO: `_profil_prawo`, `_3_4_prawo` (na obrazie twarz zwrócona w lewo kadru — sprawdzić kierunek przy pierwszym klipie); `_tyl` (UJ8-17, -18) | jasne blond włosy do ramion, luźno upięte z tyłu, kilka pasm przy twarzy; granatowa, prawie czarna bluzka z długim rękawem, okrągły dekolt, rękawy lekko podciągnięte; ciemnografitowe proste spodnie; czarne płaskie buty. Bez fartucha, bez biżuterii |
| Dąbrowski / Marek (ok. 41) | `DABROWSKI_P2_41_glowny`; patrzy w LEWO: `_profil_lewo`, `_3_4_lewo` (kierunek 3/4 sprawdzić przy pierwszym klipie); `_tyl` | krótkie ciemnobrązowe włosy, lekko potargane, gładko ogolony; szarooliwkowa koszula z kołnierzykiem i kieszenią na piersi, rękawy podwinięte do łokci; czarne spodnie; ciemnoszare buty |
| Aga (mała, „young child”; wieku nie podajemy liczbą — ECHO-223) | `AGA_P2_mala_glowny.png` (A, twarz), `AGA_P2_mala_sylwetka.png` (B, sylwetka i strój), `AGA_P2_mala_3_4_lewo.png` (C, z ukosa), `AGA_P2_mala_ekspresja.png` (D, „z przejęciem”) — zatwierdzone ECHO-246 | jak na obrazach A–D: małe dziecko z dziecięcymi proporcjami, ciemnobrązowe proste włosy — bob do brody, przedziałek lekko z boku, nic we włosach; duże ciemnobrązowe oczy; gładki sweter w kolorze przybrudzonego różu, luźne spodnie łupkowoniebieskie, białe trampki; bez napisów, bez kokard i wstążek [GRAF-sc7-D2-BRIEF r1: było — w kolumnie postaci liczba lat, referencje „BRAK” (zadania `AGA_P2_mala_*` zablokowane: zgoda właściciela na wizerunek dziecka, R01 sek. 8.4), opis „z R01 (do potwierdzenia)” z liczbą lat, krótkimi ciemnobrązowymi włosami, pastelowym sweterkiem i spodniami bez napisów → jest — wzorce A–D i opis z obrazów] |

Rekwizyty spoza referencji (opisywać w KAŻDYM prompcie, w którym są): kreda BIAŁA (Marek, prawa ręka), kreda ŻÓŁTA (Vera,
prawa ręka) — przypisanie kolorów to PROPOZYCJA (LK-10); kartki na blacie; drewniana łyżka (Vera, prawa ręka, cała kuchnia);
kilka luźnych kartek (Marek przy stole); gruby plik wydruku (Marek, prawa ręka). Wszystkie kartki i wydruki bez czytelnego tekstu.

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

**Laboratorium**

| Rekwizyt | UJ8-01 | UJ8-02–04 | UJ8-05/06 | UJ8-07 | UJ8-08–14 | UJ8-15 | UJ8-16 | UJ8-17 | UJ8-18 | UJ8-19 |
|---|---|---|---|---|---|---|---|---|---|---|
| Kreda biała (Marek) | na półce tablicy | w PRAWEJ ręce Marka | w prawej ręce | 0,2–0,8 s odkłada na półkę tablicy | na półce | na półce | na półce | na półce | na półce | na półce |
| Kreda żółta (Vera) | na półce tablicy | w PRAWEJ ręce Very | w prawej ręce | 0,2–0,8 s odkłada na półkę | na półce | na półce | na półce | na półce | na półce | na półce |
| Schemat na tablicy | stan A | UJ8-02: Marek dopisuje strzałkę (biała), Vera poprawia żółtym znakiem → stan B | stan B | stan B | stan B | stan B | stan B | stan B | stan B | stan B (= koniec UJ8-02) |
| Kartki | na blacie zachodnim | na blacie | na blacie | na blacie | na blacie | 3,5–5,0 s Marek zaczyna je zbierać | składa w stos obiema rękami | stos w rękach Marka (tło) | stos w LEWEJ ręce Marka | — |
| Krzesła (2) | — | ok. 1,5 m przed tablicą, siedziskami do tablicy, puste | puste | siadają: Vera wschodnie, Marek zachodnie | oboje siedzą | Marek wstaje, jego krzesło zostaje w miejscu | Vera siedzi | Vera wstaje, krzesło zostaje | oba puste | — |
| Drzwi sali | — | zamknięte | zamknięte | zamknięte | zamknięte (widać w K4) | zamknięte | zamknięte | zamknięte (tło) | Vera otwiera 0,6–1,3 s, zamyka za sobą 2,1–2,7 s | zamknięte (poza kadrem) |

**Kuchnia**

| Rekwizyt | UJ8-20 | UJ8-21 | UJ8-22 | UJ8-23 | UJ8-24 | UJ8-25–26 | UJ8-27 | UJ8-28 | UJ8-29–30 |
|---|---|---|---|---|---|---|---|---|---|
| Łyżka (Vera) | w PRAWEJ ręce, miesza | w prawej (tło/poza kadrem) | w prawej, miesza | w prawej, miesza | w prawej | w prawej, uniesiona nad garnkiem | w prawej (tło) | w prawej (poza kadrem) | w prawej, opuszczona przy biodrze |
| Garnek | na kuchence, pokrywka zdjęta, leży na blacie obok | bez zmian | bez zmian | bez zmian | bez zmian | bez zmian | bez zmian | bez zmian | bez zmian |
| Kartki Marka | w LEWEJ ręce, prawa na stole | w lewej ręce | (poza kadrem) | 1,5–2,6 s odkłada na stół; zostają na stole | na stole | na stole | na stole | na stole | na stole |
| Krzesło Marka (tylne) | wsunięte, Marek siedzi | siedzi | — | odsuwa je do tyłu wstając; zostaje odsunięte | odsunięte, puste | odsunięte | odsunięte | odsunięte | odsunięte |
| Wydruk serii 3 | — | — | — | — | — | — | wnosi w PRAWEJ ręce; 2,0–2,8 s kładzie na stole | na stole | na stole |
| Krzesełko dziecięce | puste przy ścianie | puste | puste | puste | puste, Aga go nie dotyka | puste | puste | puste | puste |
| Przejście do korytarzyka | bez drzwi; drzwi w głębi korytarzyka zamknięte | j.w. | j.w. | Marek wychodzi przez nie w lewo | Aga wbiega przez nie | j.w. | Marek wraca przez nie | j.w. | j.w. |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem 1 s przed mową; zapas wycinany w montażu).
„Okno ust” = jedyny czas, gdy dana osoba porusza ustami (z sekcji `## UJ08_blok_p2`; mowa netto z `E01_czasy_realne.json`).
Każdy prompt zawiera: barwę z sek. 1, opis postaci i rekwizytów z sek. 2, oś akcji, „EXACTLY N people … each appears ONCE,
nobody close to the camera, no shoulder or head in the foreground”, „No cut inside the clip”, zakaz tekstu (tablica: „abstract
boxes and arrows, no letters, no numbers”), zakaz muzyki i logo.

### UJ8-01 — insert: tablica, dwa kolory pisma (bez mowy) — 4 s
- **Kadr:** K3, plan na wprost tablicy wg przyjętej klatki 01S: tablica na środku, lampka na blacie z lewej, okno z prawej, dwa
  puste drewniane krzesła pod tablicą; kamera statyczna (bez dojazdu). Bez postaci, bez rąk. [SC7-WIDEO-03: było „plan bliski tablicy na wprost (`M09…glowny`/`widok_N`, kadr ciasny na tablicę), ewentualnie dojazd o kilka procent” — klatka obowiązująca jest szersza, dojazd pominięty]
- **Start / sekunda po sekundzie:** 0–4,0 nieruchomy schemat: białe i żółte linie obok siebie; lampka daje ciepłe światło z
  lewej; za oknem po prawej noc. Nic się nie rusza.
- **Dźwięk:** cicha sala, bez szumu i buczenia; napis bloku w montażu.
- **Koniec:** stan A tablicy (ten sam co w UJ8-19, z różnicą strzałki z UJ8-02 — patrz sek. 3).
- **NIGDY:** litery, cyfry, czytelne równania; ludzie, ręce, cienie postaci.

### UJ8-02 — pracują przy tablicy (bez mowy) — 4 s
- **Kadr:** K1, plan ogólny, kamera statyczna na wysokości oczu (plan „kamera z ręki” z ROZP — nie: statyczna). Vera LEWA,
  bliżej (ok. 3 m od kamery), Marek PRAWY, dalej; oboje ok. 0,5 m przed tablicą, twarzą do niej (3/4 do kamery); krzesła
  za nimi, puste. „EXACTLY TWO people”.
- **Start:** Marek trzyma białą kredę w prawej ręce przy tablicy; Vera żółtą kredę w prawej ręce opuszczonej.
- **Sekunda po sekundzie:** 0–1,5 Marek prawą ręką rysuje krótką strzałkę między dwoma prostokątami; 1,5–3,0 Vera unosi
  prawą rękę i żółtą kredą stawia mały znak poprawki obok jego strzałki; Marek patrzy; 3,0–4,0 Marek raz kiwa głową, oboje
  patrzą na tablicę. Usta zamknięte cały klip.
- **Dźwięk:** skrobanie kredy 0,3–1,5 i 1,8–2,8 (dopasować do klatek); tło: cicha sala.
- **Koniec:** oboje przy tablicy, kreda w prawych rękach, ręce opuszczone.
- **NIGDY:** nikt nie stoi tyłem do kamery w całości; brak liter na tablicy; nikt nie siada.

### UJ8-03 — „Tu jest problem…” (okno Very) — 14 s
- **Kadr:** K1, plan średni Very (od pasa), 3/4, patrzy w PRAWO (na tablicę i na Marka). Marek poza kadrem z prawej. Tablica
  przy prawej krawędzi. Kamera statyczna. „EXACTLY ONE person”.
- **Start:** jak koniec UJ8-02; żółta kreda w prawej ręce.
- **Sekunda po sekundzie:** 0–1,3 patrzy na schemat, unosi prawą rękę z kredą i wskazuje czubkiem kredy jeden prostokąt
  (nie pisze) — gest kończy się przed mową; 1,50–10,93 [ECHO-213 r2: było 1,50–11,95] **mówi** spokojnie i precyzyjnie, wzrok przechodzi ze schematu na
  Marka (w prawo poza kadr) i z powrotem; ok. połowy kwestii przesuwa kredę do drugiego prostokąta (bez pisania); krótki
  oddech w środku zdania; 12,0–14,0 opuszcza rękę, patrzy w prawo na Marka, czeka, usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Vera 1,50–11,95 (E01-P2-001, mowa netto 10,45 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-001: było 1,50–11,37 → jest **1,50–10,93** (s sceny 9,50–18,93; pauzy w klipie: —).
- **Koniec:** Vera stoi, ręka z kredą opuszczona, patrzy w prawo.
- **NIGDY:** nie pisze; nie wychodzi z kadru; brak drugiej osoby w kadrze.

### UJ8-04 — „Masz rację. Diabeł tkwi w wariancie rs1799945.” (okno Dąbrowskiego) — 10 s
- **Kadr:** K2, zbliżenie Marka (od piersi), 3/4, patrzy w LEWO-w górę (na tablicę). Vera poza kadrem z lewej. Tło: okna, noc,
  nieostro. Kamera statyczna. „EXACTLY ONE person”.
- **Start:** biała kreda w prawej ręce opuszczonej (poza dołem kadru).
- **Sekunda po sekundzie:** 0–1,9 milczy, oczy wodzą po schemacie, brwi lekko ściągnięte (SCEN „patrzy, milczy przez
  chwilę”); 2,00–8,43 [ECHO-213 r2: było 2,00–8,55] **mówi** — przyznaje rację bez ironii, brwi unoszą się przy „Masz rację”, kącik ust łagodnieje;
  identyfikator czyta spokojnie; 8,6–10,0 cichy wydech, wzrok dalej na tablicy, usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Dąbrowski 2,00–8,55 (E01-P2-002, mowa netto 6,55 s). UWAGA: plan zakładał ok. 2,8 s; 6,55 s na 7 słów —
  **odsłuch przed generowaniem** (sek. 5): czy identyfikator jest czytany cyfra po cyfrze, czy w pliku są długie pauzy.
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-002: było 2,00–8,41 → jest **2,00–8,43** (s sceny 22,12–28,56; pauzy w klipie: 2,90–3,35).
- **Koniec:** jak start.

### UJ8-05/06 — „Właśnie. Więc musimy —” / „— wbudować drugi filtr. Tak.” (okna Very i Dąbrowskiego) — 7 s (jeden klip zamiast dwóch)
- **Kadr:** K1, zbliżona dwójka z niższej pozycji (kamera na wysokości piersi), Vera LEWA bliżej, Marek PRAWY dalej, oboje
  ramię w ramię przed tablicą, twarzami do niej (3/4 do kamery). Kamera statyczna. „EXACTLY TWO people, each appears ONCE”.
- **Start:** oboje z kredą w prawych rękach, patrzą na schemat.
- **Sekunda po sekundzie:** 0–1,3 patrzą na schemat, Vera bierze krótki oddech; 1,50–3,21 **Vera mówi** szybko i żywo, urywa
  w pół słowa; Marek ma usta zamknięte; 3,30–5,25 [ECHO-213 r2: było 3,30–5,49] **Marek mówi** od razu, bez pauzy, wzrok na tablicy, przy „filtr” wskazuje
  kredą miejsce na schemacie (bez pisania); Vera usta zamknięte, kiwa głową; 5,5–7,0 oboje patrzą na tablicę, nie patrzą na
  siebie (SCEN L455), usta zamknięte.
- **Okna ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Vera 1,50–3,21 (E01-P2-003, mowa 1,71 s; w osobnym klipie było też 1,50–3,21); Marek 3,30–5,49 (E01-P2-004,
  mowa 2,19 s; w osobnym klipie było 1,20–3,39 — przesunięte o +2,10 s, bo łączę klipy). Do potwierdzenia przez właściciela
  (sek. 5).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** Vera E01-P2-003: było 1,50–3,21 → jest **1,50–3,21** (s sceny 29,42–31,13; pauzy w klipie: 2,12–2,35 (tylko −35)); Marek E01-P2-004: było 3,30–5,14 → jest **3,30–5,25** (s sceny 31,22–33,17; pauzy w klipie: 4,59–4,92).
- **Koniec:** jak start.
- **NIGDY:** nikt nie mówi poza swoim oknem; nie odwracają się do siebie.

### UJ8-07 — siadają obok siebie (bez mowy) — 5 s (zamiast 3) — TRYB KLATEK
- **Kadr:** K2, plan ogólny (lustrzany do UJ8-02): Marek PRAWY bliżej, Vera LEWA dalej; tablica przy lewej krawędzi; widać
  oba krzesła i podłogę. Kamera STATYCZNA. „EXACTLY TWO people”.
- **Metoda:** pierwsza klatka (Seedream na bazie widoku K2): oboje stoją przy tablicy z kredą; ostatnia klatka: oboje siedzą
  na krzesłach twarzą do tablicy, blisko siebie, kreda na półce. Obie do akceptacji.
- **Sekunda po sekundzie:** 0,2–0,8 oboje odkładają kredę prawą ręką na półkę tablicy; 0,8–1,8 Vera robi krok w tył do
  swojego (wschodniego) krzesła, lewą ręką dotyka oparcia i siada; 1,5–3,0 Marek robi krok w tył do swojego (zachodniego)
  krzesła i siada obok niej, barki prawie się stykają; krzesła stoją w miejscu, nikt ich nie przesuwa; 3,0–5,0 siedzą
  swobodnie, patrzą na tablicę, twarze neutralne (to normalne — SCEN L457).
- **Dźwięk:** dwa krzesła przy siadaniu (momenty z klatek), szelest ubrań.
- **Koniec:** = ostatnia klatka.
- **NIGDY:** nikt nie siada obok krzesła ani przez krzesło; krzesła nie przesuwają się, nie znikają; nikt nie siada tyłem do tablicy.
- **Kontrola:** cały klip co 0,25 s + wycinek na nogi i krzesła (S2-L v2).

### UJ8-08 — „Wiesz, co jest w tym niezwykłe?” (okno Dąbrowskiego) — 5 s
- **Kadr:** K2, plan średni Marka siedzącego, 3/4, patrzy w LEWO-w górę na schemat (NIE na Verę). Vera dalej od kamery, przy
  lewej krawędzi, nieostra, patrzy na niego — albo poza kadrem (ciaśniejszy kadr). Kamera statyczna.
- **Sekunda po sekundzie:** 0–1,3 patrzy na schemat; 1,49–3,37 [ECHO-213 r2: było 1,50–3,46] **mówi** z namysłem, brwi lekko uniesione przy „niezwykłe”;
  3,5–5,0 dalej patrzy na tablicę, usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Dąbrowski 1,50–3,46 (E01-P2-005, mowa 1,96 s). Vera: usta zamknięte.
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-005: było 1,50–3,30 → jest **1,49–3,37** (s sceny 41,41–43,28; pauzy w klipie: —).
- **NIGDY:** Vera nie na pierwszym planie; Marek nie odwraca się do niej.

### UJ8-09 — „Co?” (okno Very) — 5 s
- **Kadr:** K1, zbliżenie Very (od piersi), siedzi, 3/4, patrzy w PRAWO na Marka (poza kadrem). Kamera statyczna.
- **Sekunda po sekundzie:** 0–1,1 przenosi wzrok z tablicy na Marka (w prawo); 1,28–1,83 [ECHO-213 r2: było 1,30–2,02] **mówi** jedno słowo, spokojnie;
  2,1–5,0 czeka, usta zamknięte, krótko wstrzymany oddech.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Vera 1,30–2,02 (E01-P2-006, mowa 0,72 s; „one short word, mouth moves only about 0.6 s” [ECHO-213 r2: było „about 0.7 s”]).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-006: było brak audio (1,30–2,02 z cudzego pliku) → jest **1,28–1,83** (s sceny 44,03–44,58; pauzy w klipie: —).

### UJ8-10 — „Że zaczęłaś ten projekt jako doktorantka…” (okno Dąbrowskiego) — 11 s
- **Kadr:** K2, zbliżenie Marka (od piersi), inny kadr niż UJ8-08 (ciaśniejszy, niżej), patrzy w LEWO-w górę na tablicę, nie na
  Verę. Vera poza kadrem. Kamera statyczna.
- **Sekunda po sekundzie:** 0–1,3 patrzy na tablicę; 1,50–6,74 [ECHO-213 r2: było 1,50–6,76] **mówi** cicho i szczerze, krótka pauza po „doktorantka”,
  cień ciepła w kąciku ust przy „ty wyjaśniasz”; 6,8–11,0 wydech, milknie, dalej patrzy na tablicę, usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Dąbrowski 1,50–6,76 (E01-P2-007, mowa 5,26 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-007: było 1,50–6,73 → jest **1,50–6,74** (s sceny 45,25–50,49; pauzy w klipie: —).

### UJ8-11 — „Vera patrzy na niego. On patrzy na tablicę.” (bez mowy) — 4 s
- **Kadr:** K4, plan zbliżony na dwójkę siedzącą, na wprost: Vera LEWA, Marek PRAWY; tło: ściana południowa, drzwi ZAMKNIĘTE.
  Kamera statyczna. „EXACTLY TWO people”.
- **Sekunda po sekundzie:** 0–4,0 Vera patrzy w prawo na Marka, oczy miękkie, usta zamknięte; Marek patrzy na tablicę (tuż nad
  obiektywem), twarz neutralna; nic się nie rusza.
- **NIGDY:** nikt nie mówi; drzwi w tle się nie otwierają.

### UJ8-12 — „Pracowałam nad tym od wielu lat.” (okno Very) — 6 s
- **Kadr:** K1, zbliżenie Very, bliżej niż UJ8-09 (inna wielkość planu), patrzy w PRAWO na Marka.
- **Sekunda po sekundzie:** 0–1,3 wdech, patrzy na niego; 1,51–4,02 [ECHO-213 r2: było 1,50–3,62] **mówi** cicho i poważnie (SCEN „cicho”), mikropauza
  po „tym”; 4,1–6,0 [ECHO-213 r2: było 3,7–6,0] trzyma spojrzenie, usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Vera 1,50–3,62 (E01-P2-008, mowa 2,12 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-008: było 1,50–3,49 → jest **1,51–4,02** (s sceny 57,26–59,77; pauzy w klipie: —).

### UJ8-13 — „Dlatego mówię.” (ECHO-209, P2-009: „Wiem.” wycięte) i odwraca się (okno Dąbrowskiego) — 6 s
- **Kadr:** K2, zbliżenie Marka, patrzy na tablicę; Vera poza kadrem. Kamera statyczna.
- **Sekunda po sekundzie:** 0–1,3 patrzy na tablicę; 1,50–2,39 [ECHO-213 r2: było 1,50–3,35] **mówi** cicho, ciepło; 2,4–3,8 [ECHO-213 r2: było 3,4–3,8] cisza, usta zamknięte; 3,8–5,2 powoli
  odwraca twarz w LEWO, ku Verze (odwrócenie PO kwestii — SCEN L478, Q-11 A); 5,2–6,0 patrzy na nią, usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Dąbrowski 1,50–3,35 (E01-P2-009, mowa 1,85 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-009: było 1,50–3,33 → jest **1,50–2,39** (s sceny 60,50–61,39; pauzy w klipie: —).
- **Koniec:** Marek zwrócony w lewo, ku Verze.

### UJ8-14 — cisza, twarze blisko (bez mowy) — 4 s
- **Kadr:** K4, zbliżona dwójka (ciaśniejsza niż UJ8-11): twarze blisko, Vera LEWA patrzy w prawo, Marek PRAWY patrzy w lewo.
  Kamera statyczna. „EXACTLY TWO people”.
- **Sekunda po sekundzie:** 0–4,0 patrzą sobie w oczy, ledwie widoczny oddech, bez uśmiechu, bez dotyku, bez ruchu („nie
  rozegrać dramatycznie”, BEAT L155; Q-10: tylko tekst SCEN).
- **NIGDY:** pocałunek, dotyk, przybliżanie się; nikt nie mówi.

### UJ8-15 — Marek wstaje i idzie do blatu (bez mowy) — 5 s — TRYB KLATEK
- **Kadr:** K4, plan średni szerszy niż UJ8-14 (widać oba krzesła, prawą krawędzią koniec blatu zachodniego z kartkami);
  kamera STATYCZNA. [SC7-WIDEO-04: klatka obowiązująca 15S dodatkowo pokazuje w lewym pierwszym planie mały drewniany stolik z lampką i jedną kartką, drzwi pośrodku, okno z lewej] „EXACTLY TWO people”.
- **Metoda:** pierwsza klatka = koniec UJ8-14 w szerszym kadrze; ostatnia klatka: Marek stoi przy blacie (prawa krawędź
  kadru), bokiem, dłonie na kartkach; Vera siedzi; jego krzesło puste w miejscu.
- **Sekunda po sekundzie:** 0–0,6 Marek odrywa wzrok od Very, patrzy w dół; 0,6–1,8 wstaje (dłonie na kolanach), krzesło
  zostaje; 1,8–3,5 dwa spokojne kroki w PRAWO kadru po wolnej podłodze, obok swojego krzesła, do blatu; 3,5–5,0 staje przy
  blacie bokiem do kamery i zaczyna zgarniać kartki obiema rękami (szelest kartek 3,46–4,22 s [ECHO-233: było 3,46–5,06 (oś pliku efektu, PORZADKI r3) → jest 3,46–4,22 wg ECHO-222: koniec kartek wg sygnału, ok. 4,2 s, w obrębie out 5,0], potem dłonie nieruchomo na kartkach) [ECHO-213 r4: było bez czasu szelestu; w OKNA_UST r3 błędnie 3,60–5,16 — do 5,16 doliczono stos z UJ8-16]; Vera siedzi, patrzy w dół, usta zamknięte.
- **Dźwięk:** krzesło przy wstawaniu, szelest kartek (z klatek); kroków nie dodajemy.
- **Koniec:** = ostatnia klatka; drzwi w tle zamknięte.
- **NIGDY:** Marek nie przechodzi przez krzesło; Vera nie wstaje.

### UJ8-16 — „Jest późno. Jutro o ósmej mamy radę wydziału.” (okno Dąbrowskiego) — 7 s
- **Kadr:** K2, plan średni Marka przy blacie: odwrócony do blatu (twarz 3/4 z przodu-prawej, wzrok w dół na kartki). Vera
  dalej, przy lewej krawędzi, siedzi, nieostra, patrzy na niego. Kamera statyczna. „EXACTLY TWO people, nobody close to the camera”.
- **Sekunda po sekundzie:** 0–1,1 składa kartki w stos obiema rękami; 1,30–4,53 [ECHO-213 r2: było 1,30–4,64] **mówi** rzeczowo, nie patrząc na Verę, ręce
  tylko lekko wyrównują stos (bez chodzenia); 4,7–7,0 stuka stosem o blat i bierze go w obie ręce; Vera usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Dąbrowski 1,30–4,64 (E01-P2-010, mowa 3,34 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-010: było 1,30–4,51 → jest **1,30–4,53** (s sceny 75,30–78,53; pauzy w klipie: 2,30–2,63).
- **Koniec:** Marek stoi przy blacie ze stosem kartek w obu rękach.

### UJ8-17 — „Będę na ósmą. Dobranoc.” (ECHO-209, P2-011: nagrane — `E01-P2-011_v3.mp3` w audio sc. 7 v6, okno 1,51–3,75 wg A0.4 / OKNA_UST [PORZADKI-sc7-sc8: było „P2-011: do nagrania”]) — Vera wstaje i odchodzi ku drzwiom (okno Very) — 7 s (zamiast 6) — TRYB KLATEK
- **Kadr:** K1b (sek. 1; [SC7-WIDEO-02: było „K1”]), plan średni Very (nie zbliżenie), siedzi na wschodnim krześle; w głębi z prawej Marek przy blacie (mały,
  nieostry, plecami), jedne DRZWI ZAMKNIĘTE z lewej, tuż przy kamerze (wg K1b). Kamera STATYCZNA. „EXACTLY TWO people”.
- **Metoda:** pierwsza klatka: Vera siedzi, Marek w tle przy blacie; ostatnia klatka: Vera plecami do kamery ok. 1,5 m przed
  zamkniętymi drzwiami, jej krzesło puste w miejscu. Obie do akceptacji.
- **Sekunda po sekundzie:** 0–1,3 patrzy w prawo na Marka; 1,51–3,75 [ECHO-213 r2: było 1,50–2,86] **mówi** spokojnie, „Dobranoc.” [ECHO-213 r2: było „Idę.”, tekst wg ECHO-209 i nagrania P2-011_v3] ciszej; 3,3–3,5 [ECHO-213 r3: było 3,8–4,0 (r2), 2,9–3,3 (pierwotnie)] krótko
  patrzy w dół (jeszcze mówi); 3,5–4,9 [ECHO-213 r3: było 4,0–5,0 (r2), 3,3–4,3 (pierwotnie)] wstaje (krzesło zostaje; dźwięk krzesła w audio 3,50–4,86), kończąc „Dobranoc.” (usta do 3,75), robi krok w bok od krzesła; 4,9–7,0 [ECHO-213 r3: było 5,0–7,0 (r2), 4,3–7,0 (pierwotnie)] spokojnie (nie biegnie) idzie w głąb,
  plecami do kamery, prosto ku drzwiom po wolnej podłodze między krzesłami a stolikiem przy oknie; do drzwi NIE dochodzi.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Vera 1,50–2,86 (E01-P2-011, mowa 1,36 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-011: było 1,50–2,85 (stare nagranie) → jest **1,51–3,75** (s sceny 81,42–83,67; pauzy w klipie: —).
- **Koniec:** = ostatnia klatka; drzwi zamknięte.
- **NIGDY:** drzwi nie otwierają się w tym klipie; Vera nie przechodzi przez stolik ani krzesło; kroków nie dodajemy.

### UJ8-18 — Marek patrzy, jak Vera wychodzi; drzwi (bez mowy) — 5 s (zamiast 3)
- **Kadr:** K1b (K1 jak w przyjętym UJ8-17; okna za kamerą, w kadrze ich nie ma), plan średni: drzwi z LEWEJ strony kadru, blisko
  kamery, w gładkiej ścianie, zawiasy po lewej; tablica przy prawej krawędzi; w głębi blat z lampą i szafkami, przy nim Marek
  (PRAWA strona kadru, tyłem do kamery, ze stosem kartek w LEWEJ ręce); Vera przed drzwiami, plecami do kamery. Dwa puste krzesła
  na podłodze. Kamera statyczna. „EXACTLY TWO people”. [KOREKTA-UJ8-18: było K2 z drzwiami w głębi na środku; zob. media/grafika_seedream/E01_sc7_sc8/KOREKTA_KARTY_UJ8-18.md]
- **Start:** = koniec UJ8-17: Vera plecami do kamery ok. 1,5 m przed zamkniętymi drzwiami.
- **Sekunda po sekundzie:** 0–0,6 Vera dochodzi do drzwi; Marek odwraca głowę przez lewe ramię i patrzy za nią (w lewo-w głąb);
  0,6–0,8 Vera kładzie PRAWĄ dłoń na klamce (prawa strona skrzydła); 0,8–1,3 naciska klamkę i ciągnie drzwi do siebie —
  skrzydło otwiera się DO ŚRODKA sali, na zawiasach po lewej; 1,3–2,1 Vera przechodzi przez otwór na korytarz (ciemny);
  2,1–2,7 z korytarza ciągnie drzwi za sobą LEWĄ ręką — drzwi całkowicie zamknięte w 2,7 s; 2,7–5,0 Marek patrzy jeszcze
  na zamknięte drzwi, potem wolno wraca wzrokiem do kartek; usta zamknięte cały klip.
- **Dźwięk:** klamka (ok. 0,8 s), zamknięcie drzwi (ok. 2,7 s) — na zmierzone klatki; potem ok. 2 s ciszy (ROZP L536).
- **Koniec:** drzwi zamknięte, Marek sam, stos kartek w LEWEJ ręce.
- **NIGDY:** drzwi nie zostają otwarte; Vera nie przechodzi przez zamknięte drzwi; Marek nie rusza się z miejsca.
- **Wariant zastępczy (decyzja właściciela):** ciasny kadr Marka bez drzwi, oba dźwięki drzwi spoza kadru (taniej o ryzyko).

### UJ8-19 — insert: tablica, dwa kolory pisma (bez mowy) — 4 s
- **Kadr:** K3, jak UJ8-01 (ten sam kadr, stan B tablicy — ze strzałką i żółtym znakiem z UJ8-02). Bez postaci. [SC7-WIDEO-03: klatka obowiązująca 19S — lampka z lewej, okno z prawej, dwa puste krzesła pod tablicą]
- **Sekunda po sekundzie:** 0–4,0 nieruchomo. Ostatnie 0,5 s: dźwięk sali cichnie (most do kuchni, PTW-W2, Q-13).
- **NIGDY:** tekst, ludzie, cienie.

### UJ8-20 — kuchnia, inny dzień (bez mowy) — 4 s
- **Kadr:** KA, plan ogólny (baza kuchni `M10_mirrored.png` wg paczki poprawek 01 §0.6, kamera jak KA [PORZADKI-sc7-sc8-01: było „`M10…glowny_lustro`, poszerzony — sek. 5”]), kamera statyczna. Vera LEWA przy kuchence, Marek PRAWY
  na tylnym krześle przy stole (przed kredensem), twarzą do kamery. „EXACTLY TWO people”. Krzesełko dziecięce PUSTE przy ścianie.
- **Sekunda po sekundzie:** 0–4,0 Vera stoi przy kuchence bokiem, prawą ręką miesza drewnianą łyżką w garnku (pokrywka leży
  na blacie); Marek czyta kilka luźnych kartek trzymanych w LEWEJ ręce, prawa na stole, ok. 2,4 s [ECHO-213 r4: było ok. 2,3 s (r3), ok. 2,5 s (pierwotnie); kartka w stemie efektów 2,38–3,08 s, szczyt 2,52 [PORZADKI-sc7-sc8: było „szelest kartki 2,27–3,21 s, pierwszy szczyt 2,28, 10 % energii 2,29, środek energii 2,75” — 2,28 to łyżka w garnku; jest wg osi `os_v6.json` i FC_KARTY_ECHO213]; ECHO-222] przewraca kartkę; nikt nie
  mówi.
- **Dźwięk:** łyżka o garnek (cicho), z pokoju poza kadrem zabawa dziecka (SCEN L499); bez buczenia lodówki.
- **Koniec:** jak start.
- **NIGDY:** w kadrze nie ma dziecka; drzwi w głębi korytarzyka zamknięte; brak tekstu na kartkach.

### UJ8-21 — „Vera — gdzie jest wydruk z serii trzeciej?” (okno Dąbrowskiego) — 6 s
- **Kadr:** KB, plan średni Marka przy stole, 3/4, wzrok w dół na kartki (nie podnosi wzroku, SCEN L502); tło: kredens i
  przejście. Vera poza kadrem z lewej. Kamera statyczna.
- **Sekunda po sekundzie:** 0–1,1 czyta; 1,27–4,56 [ECHO-213 r2: było 1,30–4,19] **mówi** mimochodem, krótka pauza po „Vera”, wzrok na kartce; 4,6–6,0 [ECHO-213 r2: było 4,2–6,0] czeka
  na odpowiedź, dalej czyta, usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Dąbrowski 1,30–4,19 (E01-P2-012, mowa netto 2,89 s; w pliku mowa od 0,19 s — plik wchodzi na oś w 1,11 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-012: było 1,30–4,15 → jest **1,27–4,56** (s sceny 101,19–104,48; pauzy w klipie: 2,25–2,53 (tylko −35)).

### UJ8-22 — „Na twoim biurku, pod czerwonym segregatorem.” (okno Very) — 6 s
- **Kadr:** KC, plan średni Very przy kuchence, 3/4, wzrok w dół na garnek; nie odwraca się. Marek poza kadrem. Kamera statyczna.
- **Sekunda po sekundzie:** 0–1,3 miesza; 1,50–4,28 [ECHO-213 r2: było 1,50–4,35] **mówi** od razu, z pamięci, cień ciepła w kąciku ust, dalej miesza
  (ręka tylko krąży łyżką); 4,4–6,0 miesza, usta zamknięte.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Vera 1,50–4,35 (E01-P2-013, mowa 2,85 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-013: było 1,50–4,19 → jest **1,50–4,28** (s sceny 105,33–108,11; pauzy w klipie: —).
- **Dźwięk:** łyżka o garnek (cicho, nie na słowach).

### UJ8-23 — „Pod czerwonym. (wstaje, idzie) Już wiem.” [ECHO-213 r4: nieaktualne — obowiązuje wariant A0.2: obie frazy na siedząco, wstaje 3,9–5,3 s klipu] (okno Dąbrowskiego) — 7 s (zamiast 6) — TRYB KLATEK
- **Kadr:** KA, plan średni-ogólny (ciaśniejszy niż UJ8-20): stół, tylne krzesło, przejście; Vera z lewej przy kuchence (w tle,
  miesza). Kamera STATYCZNA (bez ujęcia przez ramię). „EXACTLY TWO people”.
- **Metoda:** pierwsza klatka = Marek siedzi z kartkami; ostatnia klatka: puste przejście, krzesło odsunięte, kartki na stole.
- **Sekunda po sekundzie:** 0–1,3 czyta; 1,51–2,72 [ECHO-213 r2: było 1,50–~2,3] **mówi „Pod czerwonym.”** na siedząco; 2,72–2,98 krótka pauza (0,26 s), siedzi, usta zamknięte [ECHO-213 r3: było „w pauzie nagrania odkłada kartki LEWĄ ręką na stół i wstaje” — wariant A0.2 „wstaje po kwestii”, decyzja orkiestratora r3]; 2,98–3,59 [ECHO-213 r2: było ~2,8–3,77] **mówi „Już wiem.”** na siedząco [ECHO-213 r3: było „na stojąco”] [ECHO-374: tekst „Już widzę.” → „Już wiem.” (Marek nie patrzy na segregator); 2 sylaby zamiast 3; pomiar klatek klipu: usta „Już wiem.” 3,44–4,31 s klipu (±0,06; ruch co 3 kl.), cel dogrania ok. 870 ms, początek na osi v11b 110,98 s (v12 109,69 s)];
  3,6–4,3 LEWĄ ręką odkłada kartki na stół (dźwięk kartek 3,46–4,26 [PORZADKI-sc7-sc8: było 3,46–4,36; od 3,90 nakłada się krzesło]); 3,9–5,3 wstaje, odsuwając krzesło do tyłu (ku kredensowi; dźwięk krzesła 3,90–5,26 [PORZADKI-sc7-sc8 r3: było 3,90–5,30 → jest wg os_v6.json]) [ECHO-213 r3: było brak osobnego odcinka — w pauzie]; 5,3–6,3 [ECHO-213 r3: było 3,8–6,0] obchodzi lewe krzesło od tyłu i idzie spokojnie (nie biegnie) do przejścia; 6,3–6,8 [ECHO-213 r3: było 6,0–6,6] przechodzi przez przejście i
  skręca w lewo w korytarzyku, znika; 6,8–7,0 [ECHO-213 r3: było 6,6–7,0] puste przejście. Vera cały czas miesza w tle.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Dąbrowski 1,50–3,77 (E01-P2-014, mowa 2,27 s). Podział okna na dwie frazy i moment wstania — z odsłuchu
  (sek. 5); jeśli w pliku nie ma pauzy, wstaje dopiero po 3,59 [ECHO-213 r2: było 3,77] (Q-12 C).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-014: było 1,50–2,71 i 2,98–3,57 → jest **1,51–3,59** (s sceny 109,05–111,13; pauzy w klipie: 2,72–2,98 (tylko −35)).
- **Koniec:** = ostatnia klatka.
- **NIGDY:** nie przechodzi przez stół, krzesło ani krzesełko dziecięce; drzwi w głębi korytarzyka się nie otwierają.

### UJ8-24 — Aga wbiega do kuchni (bez mowy) — 4 s — TRYB KLATEK (wymaga referencji Agi)
- **Kadr:** KA, plan ogólny, kamera STATYCZNA (zamiast „kamera śledząca dziecko”). Vera LEWA przy kuchence. „EXACTLY TWO people”.
- **Metoda:** pierwsza klatka: puste przejście, Vera miesza; ostatnia klatka: Aga stoi obok Very z jej prawej strony (pół kroku
  od kuchenki), Vera z łyżką w prawej ręce patrzy na nią.
- **Sekunda po sekundzie:** 0–0,5 z korytarzyka (zza lewej krawędzi przejścia) wybiega Aga; 0,5–2,6 biegnie lekko po wolnej
  podłodze przez środek kuchni (po dywaniku) skosem w lewo ku kuchence, obok krzesełka dziecięcego, nie dotykając go;
  1,5–2,5 Vera odwraca głowę w prawo, łagodny uśmiech, łyżka nad garnkiem; 2,6–4,0 Aga zatrzymuje się z prawej strony
  Very, patrzy w górę.
- **Dźwięk:** lekki bieg dziecka (bieg — wyjątek od zasady „bez kroków”; z klatek), zabawa z pokoju cichnie.
- **Koniec:** = ostatnia klatka; Marka nie ma.
- **NIGDY:** Aga nie biegnie przez stół, krzesła ani krzesełko; nie dotyka kuchenki; drzwi w głębi zamknięte.
- **Korekta ECHO-380:** klatka startowa UJ8-24 wg rzutu v2: prosta szafka, wolna lodówka, kredens z drzwiczkami, stół z trzema krzesłami w dolnym prawym rogu; nic poza tym nie zmienia karty.

### UJ8-25 — „Mamma! Pappa powiedział, że możemy jutro do parku!” (okno Agi) — 7 s
- **Kadr:** KC szerzej (zbliżona dwójka): Vera LEWA (przy kuchence, łyżka w prawej ręce), Aga PRAWA (niższa, patrzy w górę na
  mamę). Kamera statyczna. „EXACTLY TWO people”.
- **Sekunda po sekundzie:** 0–1,3 Aga stoi, łapie oddech, patrzy w górę; 1,51–5,15 [ECHO-213 r2: było 1,50–4,79] **Aga mówi** z przejęciem, oczy szeroko,
  brwi w górę (bez chwytania fartucha — brak fartucha); Vera patrzy w dół na nią, półuśmiech, usta zamknięte; 5,2–7,0 [ECHO-213 r2: było 4,8–7,0] Aga czeka,
  przestępuje z nogi na nogę.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Aga 1,50–4,79 (E01-P2-015, mowa 3,29 s). Vera: usta zamknięte.
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-015: było 1,50–4,76 → jest **1,51–5,15** (s sceny 120,05–123,69; pauzy w klipie: —).
- **Język (ECHO-318):** Aga mówi po polsku, bez napisów w montażu i bez norweskiego.
- **NIGDY:** Aga nie dotyka kuchenki ani garnka.

### UJ8-26 — „Powiedział? To znaczy, że idziemy.” (okno Very) — 5 s
- **Kadr:** KC, zbliżenie Very, patrzy w PRAWO-w dół (na Agę poza kadrem poniżej prawej krawędzi). Kamera statyczna.
- **Sekunda po sekundzie:** 0–1,1 patrzy na Agę; 1,31–3,54 [ECHO-213 r2: było 1,30–3,65] **mówi** od razu, bez zastanowienia (SCEN L516), brwi lekko w górę
  przy „Powiedział?”; 3,7–5,0 wzrok idzie w prawo-w górę, za Agą, która odwraca się ku przejściu (taty jeszcze nie widać).
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Vera 1,30–3,65 (E01-P2-016, mowa 2,35 s).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-016: było 1,30–3,56 → jest **1,31–3,54** (s sceny 124,10–126,34; pauzy w klipie: 1,97–2,21).
- **Język (ECHO-318):** Vera mówi po polsku, bez napisów (ojciec polskiego pochodzenia).

### UJ8-27 — Marek wraca z wydrukiem; „Pappaaaaa. Jutro park?” (okno Agi) — 5 s — TRYB KLATEK
- **Kadr:** KA, plan średni-ogólny na środek kuchni i przejście; Vera z lewej w tle przy kuchence. Kamera STATYCZNA.
  „EXACTLY THREE people, each appears ONCE”.
- **Metoda:** pierwsza klatka: Aga przy Verze, puste przejście; ostatnia klatka: Marek krok za przejściem, pochylony ku Adze,
  wydruk leży na stole, Aga przed nim.
- **Sekunda po sekundzie:** 0–1,0 Marek wchodzi przez przejście (z lewej strony korytarzyka) z grubym plikiem wydruku w PRAWEJ
  ręce; 0,3–1,3 Aga biegnie od Very do niego po dywaniku i staje przed nim; 1,51–4,17 [ECHO-213 r2: było 1,50–4,00] **Aga woła i pyta** (twarz z profilu,
  zwrócona do taty); 2,0–2,8 Marek PRAWĄ ręką kładzie wydruk na brzegu stołu obok przejścia; 2,8–5,0 uśmiecha się szerzej i
  pochyla ku niej; Vera w tle z łyżką, patrzy.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Aga 1,50–4,00 (E01-P2-017, mowa 2,50 s). Marek i Vera: usta zamknięte.
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-017: było 1,50–3,95 → jest **1,51–4,17** (s sceny 129,30–131,96; pauzy w klipie: 1,67–1,88; 2,77–3,11).
- **NIGDY:** Marek nie przechodzi przez stół; drzwi w głębi zamknięte; wydruk bez tekstu.

### UJ8-28 — bierze Agę na ręce; „Jutro park. Obiecuję.” (okno Dąbrowskiego) — 7 s (zamiast 6)
- **Kadr:** KB, zbliżona dwójka Marek–Aga (od strony okna; tło: przejście, lodówka); Vera poza kadrem. Kamera statyczna.
  „EXACTLY TWO people”.
- **Sekunda po sekundzie:** 0,3–1,8 Marek bierze Agę pod pachy obiema rękami i podnosi; sadza ją na LEWYM przedramieniu,
  prawa dłoń na jej plecach; Aga obejmuje go za szyję; 1,8–2,2 spokój; 2,31–4,15 [ECHO-213 r2: było 2,30–4,17] **mówi** ciepło, patrzy na nią;
  4,2–7,0 Aga śmieje się, mruży oczy, głowa lekko w tył (SCEN L525); Marek usta zamknięte, uśmiecha się.
- **Okno ust (było — nieaktualne, ECHO-213; obowiązuje linia „aktualizacja” poniżej i A0.4):** Dąbrowski 2,30–4,17 (E01-P2-018, mowa 1,87 s; w tabeli audio 1,30–3,17 — przesunięte o +1,00 s, bo podnoszenie
  musi się skończyć przed mową). Aga: usta zamknięte do 4,2 s, potem śmiech (osobny dźwięk — sek. 5).
- **Okno ust — aktualizacja ECHO-213, 2026-12-09 (sygnał, A0.4):** E01-P2-018: było 2,30–4,13 → jest **2,31–4,15** (s sceny 135,10–136,94; pauzy w klipie: 3,17–3,43).
- **NIGDY:** dziecko nie wisi w powietrzu bez podparcia; nie przenika przez jego ręce.
- **Korekta ECHO-380:** tło klatki startowej wg rzutu v2 (prosta szafka, wolna lodówka, kredens z drzwiczkami, stół z krzesłami). Uwaga: ECHO-372 P25 = B (Vera w kadrze przy gotowaniu) obowiązuje; geometria klatki to KA, a karta mówi KB, rozstrzyga FC.

### UJ8-29 — troje w jednym kadrze (bez mowy) — 4 s
- **Kadr:** KA, plan ogólny (kluczowy kadr OPIS L74): Vera LEWA przy kuchence z łyżką w prawej ręce; Marek z Agą na rękach
  w głębi, między stołem a krzesełkiem dziecięcym, przed przejściem. Kamera statyczna. „EXACTLY THREE people, each appears ONCE”.
- **Sekunda po sekundzie:** 0–4,0 Aga śmieje się na rękach (cichnie); Marek uśmiechnięty, lekko ją kołysze; Vera nieruchomo,
  patrzy na nich, spokojny półuśmiech. Nikt nie chodzi, nikt nie mówi.
- **Koniec:** jak start.

### UJ8-30 — Vera patrzy na nich (bez mowy) — 4 s
- **Kadr:** KC, plan średni Very (szerszy niż UJ8-26), łyżka w prawej ręce opuszczona; patrzy w PRAWO (na Marka i Agę poza
  kadrem). Kamera statyczna.
- **Sekunda po sekundzie:** 0–1,0 patrzy, oczy miękkie; 1,0–3,0 półuśmiech powoli gaśnie do spokoju („Zwykła scena.
  Zupełnie zwykła.”); 3,0–4,0 wzrok zostaje, oddech spokojny, usta zamknięte.
- **Dźwięk:** dźwięki kuchni cichną, ok. 1 s ciszy na końcu; potem CUT do Sceny 6 (sek. 5.2 planu, Q-09).
- **Koniec:** ostatni kadr bloku P2.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

[SC7-WIDEO-06: stan po ECHO-301 — pkt 1–5 wykonane inną drogą: komplet 35 klatek (START i KONIEC, w tym klatki trybu klatek) zatwierdzony, koszt zdjęć 4,060 USD (KOSZT_SC7.md); referencje Agi A–D zatwierdzone (ECHO-246); kuchnia wg `M10_mirrored.png`. Kolejne kroki: `SC7_WIDEO_PLAN.md`.]

1. **Laboratorium — obraz główny z krzesłami i wolną drogą** (Seedream na bazie `M09…glowny`, ok. 0,04 USD): dwa krzesła
   przestawione ok. 1,5 m przed tablicę, siedziskami DO tablicy, ok. 0,5 m od siebie; wolny pas od krzeseł do blatu
   zachodniego i od wschodniego krzesła do drzwi; kartki na blacie zachodnim; reszta bez zmian.
2. **Laboratorium — widoki K1, K2, K4** na bazie obrazu z pkt 1 (3 × ok. 0,04 USD). K4 zastępuje `widok_S`, na którym jest
   druga tablica na złej ścianie (usunąć). Sprawdzić: drzwi w ścianie południowej, klamka po prawej, brak napisów.
3. **Kuchnia — jedyna baza: `M10_mirrored.png`** = `M10…glowny` odbity w poziomie raz, bez innych zmian (bez kadrowania
   i bez poszerzania; bez kosztu), wg paczki poprawek 01 §0.6 (ECHO-239; B2 ZASTĄPIONY). Wersja szersza i osobne obrazy widoków
   KB i KC nie powstają: każdy blok kuchni dołącza `M10_mirrored.png`, a kadr KA, KB albo KC opisuje jego prompt. Pozostałe
   widoki M10 nie używać (niespójne).
   [PORZADKI-sc7-sc8-01 poz. 1b: było „odbicie lustrzane `M10…glowny` (PIL, bez kosztu) i jego wersja szersza, z kamerą ok. 1,5 m dalej (Seedream, ok. 0,04 USD); widoki KB i KC na bazie wersji lustrzanej (2 × ok. 0,04 USD)” (dawne B2) → jest: tylko `M10_mirrored.png`.]
4. **Klatki do trybu klatek** (pierwsza + ostatnia, każda do akceptacji): UJ8-07, UJ8-15, UJ8-17, UJ8-18 (opcjonalnie), UJ8-23,
   UJ8-24, UJ8-27 — 14 obrazów × ok. 0,04 USD = ok. 0,56 USD.
5. **Referencja małej Agi — BRAK, zablokowana** (`AGA_P2_mala_*`, R01 sek. 8.4: zgoda właściciela na wizerunek dziecka). Bez
   niej nie da się zrobić UJ8-24…29 ani ich klatek. Po zdjęciu blokady: 4 obrazy × ok. 0,04 USD = ok. 0,16 USD.
6. **Odsłuchy przed generowaniem (decyzje właściciela):**
   - E01-P2-002 „Masz rację. Diabeł tkwi w wariancie rs1799945.” — 6,55 s mowy na 7 słów (plan: ok. 2,8 s): jak czytany
     identyfikator, czy nie ma długich pauz.
   - E01-P2-014 „Pod czerwonym. (wstaje, idzie) Już wiem.” — sprawdzić, czy didaskalium „wstaje, idzie” NIE zostało
     przeczytane; gdzie jest pauza między frazami (moment wstania w UJ8-23) [ECHO-213 r4: nieaktualne — obowiązuje wariant A0.2: obie frazy na siedząco, wstaje 3,9–5,3 s klipu].
   - E01-P2-001 — 10,45 s (plan 8,8 s); tylko potwierdzić tempo.
   - E01-P2-015, -016 — tekst nagrany po polsku; SCEN zmieniony w ECHO-318 na „po polsku”, bez napisów (dawne Q-06 planu zamknięte).
   - Śmiech Agi (UJ8-28, -29) i zabawa dziecka w tle — nie ma ich w audio; osobny dźwięk do przygotowania (płatny, nie robię).
7. **Decyzje inscenizacyjne do akceptacji:** strony przy tablicy (Vera przy oknach, Marek przy blatach) i kamera tylko od
   strony tablicy; połączenie UJ8-05/06 i nowe okno Marka 3,30–5,49; drzwi widoczne w UJ8-18 (albo wariant zastępczy);
   kolory kredy (biała = Marek, żółta = Vera); kuchnia w lustrze; dzień w oknie kuchni (LK-07).

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

[SC7-WIDEO-06: warianty kosztowe, rezerwa na powtórki i wariant docelowy — `SC7_KOSZTORYS_WIDEO.md`; tabela poniżej bez zmian.]

| Ujęcie | Generować (s) | Koszt (USD) |
|---|---|---|
| UJ8-01 | 4 | 0,27 |
| UJ8-02 | 4 | 0,27 |
| UJ8-03 | 14 | 0,95 |
| UJ8-04 | 10 | 0,68 |
| UJ8-05/06 | 7 | 0,47 |
| UJ8-07 | 5 | 0,34 |
| UJ8-08 | 5 | 0,34 |
| UJ8-09 | 5 | 0,34 |
| UJ8-10 | 11 | 0,74 |
| UJ8-11 | 4 | 0,27 |
| UJ8-12 | 6 | 0,41 |
| UJ8-13 | 6 | 0,41 |
| UJ8-14 | 4 | 0,27 |
| UJ8-15 | 5 | 0,34 |
| UJ8-16 | 7 | 0,47 |
| UJ8-17 | 7 | 0,47 |
| UJ8-18 | 5 | 0,34 |
| UJ8-19 | 4 | 0,27 |
| UJ8-20 | 4 | 0,27 |
| UJ8-21 | 6 | 0,41 |
| UJ8-22 | 6 | 0,41 |
| UJ8-23 | 7 | 0,47 |
| UJ8-24 | 4 | 0,27 |
| UJ8-25 | 7 | 0,47 |
| UJ8-26 | 5 | 0,34 |
| UJ8-27 | 5 | 0,34 |
| UJ8-28 | 7 | 0,47 |
| UJ8-29 | 4 | 0,27 |
| UJ8-30 | 4 | 0,27 |
| **Razem wideo (29 klipów)** | **172 s** | **ok. 11,61 USD** |
| w tym laboratorium (UJ8-01…19, 18 klipów) | 113 s | ok. 7,63 USD |
| w tym kuchnia (UJ8-20…30, 11 klipów) | 59 s | ok. 3,98 USD |
| Obrazy przygotowawcze (sek. 5, pkt 1–4) | 21 obrazów | ok. 0,84 USD |
| Referencje małej Agi (po zdjęciu blokady) | 4 obrazy | ok. 0,16 USD |

Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą. Kuchnia z Agą (UJ8-24…29)
dopiero po referencji Agi.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy siadaniu, wstawaniu, chodzeniu i biegu dodatkowo 10 kl./s na
   wycinku stóp.
2. Stopy zawsze na podłodze; sylwetka nie nachodzi na krzesła, blat, stół, krzesełko dziecięce, kuchenkę, drzwi.
3. Liczba osób = tyle, ile w karcie; nikt nie jest zdublowany; strony kadru zgodne z osią (Vera z lewej, Marek z prawej).
4. Drzwi sali: zamknięte wszędzie poza UJ8-18; otwarcie i zamknięcie w UJ8-18 tam, gdzie w karcie; drzwi w korytarzyku
   kuchni zawsze zamknięte; dźwięki nałożone na zmierzone klatki.
5. Usta: pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust (bez ponownego generowania).
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (kreda w prawej ręce, łyżka w prawej ręce Very, wydruk).
7. Tablica, kartki, wydruk: brak czytelnych liter i cyfr.
8. Po miksie: strumień audio i poziom > -60 dB; tło bez buczenia (pasmo < 200 Hz).
