# E01 — Scena 9 (salon Marty, T−6): karty ujęć z rozpisaniem sekunda po sekundzie

Polecenie właściciela (2026-12-06): „tak dokładnie musisz opisywać wszystkie sceny na podstawie obecnych błędów […] sekundę po
sekundzie, co się ma dziać, co ktoś ma robić, jak ma otwierać, jak ma przechodzić, skąd ma wchodzić”.

Podstawa: plan `docs/produkcja/ujecia/UJ16_scena9.md` (kwestie, kolejność, akcja: sek. 2, 3A–3G, 5, 6), okna ust i długości
z realnego audio `docs/produkcja/wideo/E01_ujecia_dopasowane_do_audio.md` (sekcja „## UJ16_scena9”), mowa netto
`docs/produkcja/audio/E01_czasy_realne.json` (E01-S09-001…009), rejestr błędów `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`
(§0, §3, §9, §11, §12, §14 i dodatki po scenie 02), wzór `KARTY_UJEC_P1.md`. Referencje obejrzane na planszach
roboczych (salon, detale salonu, drzwi, Marta, Karolina, widoki 3/4; obrazy źródłowe w `media/referencje/`). Ten plik niczego nie
generuje i nic nie kosztuje.

## A0. Przegląd po produkcji scen 0–6 i wstawki T−10 (ZERO-E01-UJECIA-014, 2026-12-07)

**Sekwencja w filmie:** **scena 12** (dawna scena 9, UJ16, salon Marty, T−6) (`docs/produkcja/NUMERACJA_SCEN_E01.md`).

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
- **Serwis TV:** pasek/belka widoczna tylko tak długo, jak trzeba — znika na cięciu do zbliżenia lub do innego ujęcia [ECHO-194, zmienia ECHO-186]; ujęcie wstępne przed pierwszym słowem w studiu ≤ ok. 3 s w montażu (generujemy dłużej, tniemy) [ECHO-195]; koniec ujęcia tniemy przed niechcianym ruchem (obrót głowy, wstawanie) [ECHO-194]; dżingiel typowo telewizyjny, wejście bez rampy 0,5 s (ok. 20 ms), wybrzmiewa przed pierwszym słowem [ECHO-190, ECHO-192, ECHO-193].
- **Napis czasu:** jeśli scena ma napis, to w formacie „T−6” (litera T, znak minus U+2212, liczba; bez „dni”, bez „minus”), na początku sceny, w montażu [decyzja właściciela 2026-12-06 w `DECYZJE_karty_ujec.md`; scenariusz E01 L89–90; B-151]. Scenariusz ma ten nagłówek na początku sceny, więc napis jest częścią kanonu (nota produkcyjna scenariusza, ECHO-107).

### A0.2 Zmiany i ryzyka właściwe tej karcie

- **Pasek TE01 — nowy tekst ze scenariusza:** „WIRUS Y (HYV-1): WHO -- ŚMIERTELNOŚĆ U MĘŻCZYZN BARDZO WYSOKA.” (było „WHO POTWIERDZA -- ŚMIERTELNOŚĆ 100% U MĘŻCZYZN.”, plan UJ16 Z03/TE01) — grafika w montażu tylko w ujęciach, w których widać TV (UJ16-01, -14) [ECHO-111 7A, ECHO-194].
- **BRAK AUDIO (Q25):** E01-S09-005 Marta „Nie wiem jeszcze.” (plik 076 = Kinga/Aga) i E01-S09-008 Karolina „Co?” (plik 031 = Maciej/Tomek) — nagrać głosami Alicji i Natalii przed generowaniem UJ16-07 i UJ16-10 [`AUDYT_czasow_dialogow_E01.md` sek. 3].
- **Okna mowy:** 7 z 9 kwestii z rozbieżnością > 40 ms, największa UJ16-05 (+0,54 s startu) — poprawić wg `AUDYT_czasow_dialogow_E01.md` sek. 4 „Scena 12” [ECHO-180].
- **Dialog matki i córki:** odpowiedzi ≤ 1,0 s („Mamo.” → „Słyszę.”, „Czy to jest…” → „Nie wiem jeszcze.”, „Co?” → „Jedz.”); „Marta nic nie mówi.” i „Michał pisał. Teraz nie pisze.” to zapisane pauzy [ECHO-172, ECHO-176].
- **Talerz i widelec:** jeden talerz, jeden widelec, stała ilość jedzenia (nietknięte) w każdym ujęciu [ECHO-182].

### A0.3 Aktualizacja przed klatkami (PRZYGOTOWANIE-sc12-T5, 2026-12-09)

Ta podsekcja jest nadrzędna wobec A0.1–A0.2 i sek. 0–7 tam, gdzie się z nimi różni. Fabuła, akcja i dialog bez zmian. Każdy punkt ma ID (błąd z `docs/produkcja/REJESTR_BLEDOW_E01.md`, punkt checklisty z `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`, ECHO z `autobot/DECYZJE.md` albo uwaga z oceny). Brief klatek: `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc12_T5.md`; instrukcja dla czatu: `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc12_T5.md`; analiza: `docs/produkcja/wideo/ANALIZA_gotowosci_scena12_i_T5.md`. Kopia karty sprzed zmian: `docs/produkcja/wideo/_kopie_przed_PRZYGOTOWANIE-sc12-T5/KARTY_UJEC_scena9.md`.

**1. Zgodność ze scenariuszem** (`scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`, SCENA 12 [dawniej: SCENA 9], L1663–L1709). 9 kwestii karty = 9 kwestii scenariusza, w tej samej kolejności; pasek TE01 = L1668 [ECHO-111 7A]. ECHO-209/210: „Nie wiem jeszcze.” to „Nie wiem”, który ECHO-209 wprost wyłącza; innych „Wiem.” w scenie nie ma. ECHO-212 (głos małej Agi) tej sceny nie dotyczy. Uwaga fabularna bez zmiany treści: SCENA 14 (T−5) mówi „Ostatnia wiadomość od Michała … wczoraj, wieczór”, a wstawka T−5 pokazuje wiadomość z 09:47 — sprzeczność z planu (RZ-06, Q-06), tylko do odnotowania; klatek sc. 12 nie dotyczy.

**2. Geografia i osie kamery** [S2-L; G-09, G-14]. Jedyny master miejsca: `M15_SALON_MARTY_widok_E` po poprawce (obraz bazowy B1 w briefie); pozostałe widoki M15 mają inny układ mebli i nie są wzorem (sek. 1). Plan podłogi (sprawdzony geometrycznie na `widok_E`): Marta na końcu kanapy bliżej środka kadru (lewy pierwszy plan), Karolina w fotelu z prawej w głębi, TV w głębi pośrodku, stolik między nimi. Kamera zawsze po stronie kamery `widok_E` względem linii Marta–Karolina; TV leży po przeciwnej stronie tej linii, więc żaden kadr nie patrzy „od telewizora”. Zbliżenia Marty (3/4 w prawo kadru) — kamera przed stolikiem po jej prawej, tło: lampa, zasłona, okno (lewa ściana); zbliżenia Karoliny (3/4 w lewo kadru) — tło: jasna ściana z listwami i puste przejście. Drzwi salonu (`widok_S`: zawiasy po lewej, klamka po prawej, do środka) są za kamerą, ZAMKNIĘTE, w żadnym kadrze niewidoczne; reguła drzwi z ECHO-138/142 nie ma tu zastosowania w kadrze.

**3. Ciągłość z poprzednimi scenami** [B-004, K-01; ECHO-111 „film = prawda”; ECHO-182].
   - Stroje: Marta — ciemnografitowa bluza na zamek ze stójką, niski luźny kok (tak samo w gotowym filmie sceny 6, `media/E01_ADAM_sceny_finalne/E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v5.mp4`); Karolina — ciemnobrązowe długie włosy, oliwkowa kurtka koszulowa z rękawami do połowy przedramienia, kremowa koszulka, kremowe spodnie (tak samo w filmie sceny 2). Wygląd z referencji jest więc zgodny z filmem; rozbieżność z planem UJ16 („jasne włosy, bluza”, sek. 0, Q-09/RZ-08) rozstrzyga ECHO-111 — nie jest już otwarta.
   - Telefon Karoliny: wygląd wg wspólnej decyzji **D-T7-7** (karta T−7 A0.3 pkt 2; wariant domyślny jak w filmie sceny 2: tył jasnoniebieski, rama różowo-miedziana, ciemny ekran, bez oznaczeń). Zastępuje „ciemne etui” z sek. 2 do czasu decyzji. Ten sam telefon w T−7, sc. 12, T−5 i sc. 14 [B-030, B-184; K-08, K-26].
   - Pora dnia i światło: wieczór, za oknem noc; ciepła lampa przy oknie (główne światło) + zimne migotanie TV na ścianach i twarzach (sek. 1). Poprzednia scena z tymi postaciami w tym miejscu nie istnieje — salon pojawia się w E01 pierwszy raz.

**4. Liczba osób na KLATCE STARTOWEJ** („EXACTLY N people in the whole frame”) [B-006…B-008; K-03; `docs/produkcja/grafika/OCENA_BRIEF_GRAFIKI_sc7_sc8_r1.md` U3]: UJ16-01, -03, -14 — 2 (prezenter tylko jako rozmyty obraz na ekranie TV); UJ16-02, -04, -06, -08, -10 — 1 (Karolina); UJ16-05, -07, -09, -11 — 1 (Marta); UJ16-12 — 0; UJ16-13 — 0 na starcie (prawa dłoń Karoliny wchodzi w klipie od 0 s, sek. 4). Krzesło lub siedzisko bez osoby, sugerujące brakującą postać, i druga kopia postaci — zakazane [`docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_r1.md` F2 V-42 (oparcia krzeseł bez osoby), F2 V-15 (druga kopia postaci); B-006].

**5. Rekwizyty — liczby wprost** [ECHO-182; K-25, K-26]: talerz 1 (pełny, nietknięty, wystygły — przez całą scenę), widelec 1 (obok talerza z prawej; od UJ16-13 w PRAWEJ dłoni Karoliny), książka 1 (ciemna, na stoliku, nieruszana), telefon Karoliny 1 (w obu dłoniach do UJ16-10, w LEWEJ od UJ16-13), TV 1 (włączony), lampa 1 (włączona). Rodzaj potrawy — **S12-D2**.

**6. Usta na klatce startowej:** w każdej klatce startowej usta zamknięte (wargi złączone), także w ujęciach z mową — mowa zaczyna się dopiero w oknie z pkt 8 [B-113; K-17].

**7. Zakazy w każdym poleceniu:** bez ukłonów, także skinienia głową na powitanie (słowo „bowing / head bow” tylko w negative) [ECHO-190; B-193; KK-01]; zero liter, cyfr i logo w kadrze — pasek TE01 i napis „T−6” wyłącznie w montażu, ekran TV i telefonu nieczytelny [B-060, B-062; K-13, K-35; AN3 R-45]; drzwi zamknięte, przejście puste, nikt nie wstaje ani nie wchodzi [S2-A; G-05]. Słowa zakazane występują w poleceniach obrazów wyłącznie w negative prompt, nigdy jako przeczenie w części pozytywnej [`docs/produkcja/grafika/OCENA_PRZYGOTOWANIE_sc10_P3_r2.md` U1].

**8. Okna mowy wg pomiaru plików** (`media/elevenlabs_nowe/E01/`; ffprobe + szczyt w ramkach 10 ms, mowa = co najmniej 3 ramki powyżej −35 dBFS, metoda `AUDYT_czasow_dialogow_E01.md`; kontrolnie `silencedetect −35 dB, d = 0,2 s` — brak pauz > 0,2 s wewnątrz mowy żadnej kwestii). Początek mowy z progu −35 dBFS, koniec — późniejszy z progów −35 i −40 dBFS (zasada późniejszych końców; N7 r3: koniec przy −40 dB późniejszy w 002, 003, 005_v2, 006, 007, 008_v2, 001; równy w 004 i 009). Start okna jak w sek. 4 (otwarcie ust 1,50 s, w UJ16-08 4,50 s); koniec = start + zmierzona mowa; „plik wchodzi” = start okna − początek mowy w pliku [ECHO-153, ECHO-180]. Okna zastępują sek. 4; czasy akcji po końcu mowy w sek. 4 przesuwają się o tę samą różnicę (akcja bez zmian). `media/audio_scen/E01/` nie ma jeszcze stemu sceny 12 — po zmontowaniu audio okna mierzy się ponownie ze stemu mowy [ECHO-213].

> **Aktualizacja ECHO-213, data 2026-12-09:** kolumna „Okno po poprawce” jest nieaktualna — obowiązuje **A0.4** (okna z zaakceptowanej ścieżki `E01_SCENA12_dialog_os_v1.json`). UJ16-11: było `E01-S09-009.mp3` (STT „Jest.”) → jest `E01-S09-009_v2.mp3` („Jedz.”). Tabela zostaje jako ślad.

| Ujęcie | Kwestia (plik) | Mowa w pliku [s] | Okno w sek. 4 [s klipu] | **Okno po poprawce** | Plik wchodzi w [s] | Uwagi |
|---|---|---|---|---|---|---|
| UJ16-02 | E01-S09-001 | 0,12–3,49 (3,37) | 1,50–5,13 | **1,50–4,87** | 1,38 | |
| UJ16-04 | E01-S09-002 | 0,11–0,70 (0,59) | 1,50–2,41 | **1,50–2,09** | 1,39 | |
| UJ16-05 | E01-S09-003 | 0,54–1,19 (0,65) | 1,50–2,69 | **1,50–2,15** | 0,96 | przed mową cichy wdech ok. 0,14–0,24 s pliku (ok. −33 dBFS; przy progu −40 dB 0,09–0,27) — poniżej progu mowy, w montażu zostaje albo jest wycinany z odsłuchu [N1 r2] |
| UJ16-06 | E01-S09-004 | 0,09–1,28 (1,19) | 1,50–2,81 | **1,50–2,69** | 1,41 | urwanie: usta lekko otwarte od 2,69 do 3,4 s |
| UJ16-07 | E01-S09-005_v2 | 0,21–1,31 (1,10) | 1,50–3,00 | **1,50–2,60** | 1,29 | nowy plik głosem Marty (Q25); klip zostaje 4 s — decyzja „4 czy 5 s” z sek. 4 zamknięta pomiarem; odsłuch wg `docs/produkcja/audio/OCENA_DOGRANIA_sc7_sc8_runda1.md` (PASS-WITH-NOTES) |
| UJ16-08 | E01-S09-006 | 0,12–3,72 (3,60) | 4,50–8,37 | **4,50–8,10** | 4,38 | pauzy po „zdrowy” < 0,2 s — z odsłuchu |
| UJ16-09 | E01-S09-007 | 0,09–0,75 (0,66) | 1,50–2,41 | **1,50–2,16** | 1,41 | |
| UJ16-10 | E01-S09-008_v2 | 0,08–0,97 (0,89) | 1,50–2,22 | **1,50–2,39** | 1,42 | nowy plik głosem Karoliny (Q25); 0,08–0,27 s wdech — jeśli odsłuch go wytnie, „Co?” ok. 0,37–0,97 s pliku, okno 1,50–2,10, plik wchodzi w 1,13 s [N1 r2, N7 r3] |
| UJ16-11 | E01-S09-009 | 0,16–0,88 (0,72) | 1,50–2,41 | **1,50–2,22** | 1,34 | |

Brakujących nagrań w sc. 12 nie ma (9/9); `E01-S09-005_v2` i `E01-S09-008_v2` czekają na odsłuch właściciela (PASS-WITH-NOTES). Każda kwestia mieści się w klipie z sek. 6 z zapasem ≥ 1,4 s. Tempo ≤ 1,0 s w parach 04→05, 06→07, 09→10→11 [ECHO-172, ECHO-176].

**9. Klatki do zrobienia:** 14 ujęć = 14 klatek startowych (bloki 1–14 briefu), klatek końcowych 0 (karta nie przewiduje trybu klatek), obraz bazowy 1 (B1 = sek. 5 pkt 1; pkt 2 i 3 to bloki 1 i 14; wycinki z pkt 4 zastępuje dołączanie B1 jako tła).

**10. Decyzje otwarte i macierz blok × decyzja** (macierz policzona skryptem z treści promptów briefu; to samo oznaczenie stoi w nagłówku bloku, w briefie sek. 6, w analizie sek. 6 i w kroku 5 instrukcji czatu). Reguła bez decyzji: BLOKADA — żaden blok; czekać — żaden blok; każda otwarta decyzja → wariant domyślny i plik z dopiskiem `_DOMYSLNY`. **TERAZ można generować wszystkie bloki tej sceny** — wszystkie z dopiskiem `_DOMYSLNY`, bo każdy blok dołącza wynik B1 (bezpośrednio albo przez wynik wcześniejszego bloku) i dziedziczy jego decyzje S12-D1 i S12-D2 [N4 r2: macierz = decyzje z treści promptu + decyzje dołączonych wyników bloków].
   - **S12-D1 — obraz na ekranie TV w salonie.** A (domyślny, karta sek. 1 i 5 pkt 1): mały, rozmyty obraz prezentera przy biurku i gładki ciemny pas u dołu (miejsce na TE01 w montażu); B: rozmyte studio M08 jak w T−10/T−5 (ta sama stacja); C: sama zimna poświata, ekran pod kątem. Bloki: B1, 1–14 (z treści promptu: B1, 1, 3, 14; pozostałe przez dołączony wynik B1).
   - **S12-D2 — co leży na talerzu.** Scenariusz i karta: „pełny, nietknięty, wystygły”; rodzaj potrawy — BRAK DANYCH. A (domyślny): „domowy obiad” bez wskazania potrawy, a wygląd z B1 obowiązuje dalej (ciągłość); B: potrawa wskazana przez właściciela. Bloki: B1, 1–14 (z treści promptu: B1, 1, 3, 12, 13, 14; pozostałe przez dołączony wynik B1).
   - **D-T7-7 — wygląd telefonu Karoliny** (decyzja wspólna z T−7, pkt 3). Bloki: 1, 2, 3, 8, 14.
   - Nie zmienia klatek: **S12-D3** — pasek TE01 i napis „T−6” tylko w montażu (sek. 5 pkt 5; praktyka T−10 i T−7 [ECHO-194, B-060]).

| Blok briefu | Ujęcie | Oznaczenie (nagłówek bloku) | Plik dziś |
|---|---|---|---|
| B1 | obraz bazowy | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_BAZA_salon_widok_E_DOMYSLNY.png` |
| 1 | UJ16-01 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-01_start_DOMYSLNY.png` |
| 2 | UJ16-02 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-02_start_DOMYSLNY.png` |
| 3 | UJ16-03 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-03_start_DOMYSLNY.png` |
| 4 | UJ16-04 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-04_start_DOMYSLNY.png` |
| 5 | UJ16-05 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-05_start_DOMYSLNY.png` |
| 6 | UJ16-06 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-06_start_DOMYSLNY.png` |
| 7 | UJ16-07 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-07_start_DOMYSLNY.png` |
| 8 | UJ16-08 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-08_start_DOMYSLNY.png` |
| 9 | UJ16-09 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-09_start_DOMYSLNY.png` |
| 10 | UJ16-10 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-10_start_DOMYSLNY.png` |
| 11 | UJ16-11 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-11_start_DOMYSLNY.png` |
| 12 | UJ16-12 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-12_start_DOMYSLNY.png` |
| 13 | UJ16-13 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-13_start_DOMYSLNY.png` |
| 14 | UJ16-14 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-14_start_DOMYSLNY.png` |

**11. Ślad roboczy:** z nagłówka karty usunięto ścieżkę do plansz w katalogu tymczasowym (uwaga N4 z `docs/produkcja/grafika/OCENA_PRZYGOTOWANIE_sc9_T7_r1.md`).

### A0.4 Okna ust i montaż wg zaakceptowanej ścieżki sceny 12 (aktualizacja ECHO-213, data 2026-12-09)

Źródło: `media/audio_scen/E01/E01_SCENA12_dialog_os_v1.json` (oś montażu ścieżki `E01_SCENA12_dialog_v1.flac`, ffprobe 53,083 s; Final Control PASS, `docs/produkcja/audio/FC_AUDIO_sc11_sc12_T5.md`). Okno = mowa z JSON (`mowa_od_s`–`mowa_do_s`, sekundy ścieżki) przeliczona na sekundy klipu: okno = mowa − `start_s` ujęcia + `in_s`. Okna zastępują okna z A0.3 i z sek. 4 (tamte zostają jako ślad). „Montaż in–out” = fragment wygenerowanego klipu, który wchodzi do montażu.

| Ujęcie | Kwestia (plik w ścieżce) | Okno ust — było [s klipu] | **Okno ust — jest (JSON)** [s klipu] | Montaż in–out [s klipu] | W montażu [s] | Generować [s] |
|---|---|---|---|---|---|---|
| UJ16-01 | — (bez mowy) | — | — | 0,000–5,000 | 5,000 | 5 |
| UJ16-02 | E01-S09-001 (`E01-S09-001.mp3`) | 1,50–4,87 | **1,50–4,85** | 0,000–8,000 | 8,000 | 8 |
| UJ16-03 | — (bez mowy) | — | — | 0,000–4,000 | 4,000 | 4 |
| UJ16-04 | E01-S09-002 (`E01-S09-002.mp3`) | 1,50–2,09 | **1,50–2,21** | 0,000–2,542 | 2,542 | 5 |
| UJ16-05 | E01-S09-003 (`E01-S09-003.mp3`) | 1,50–2,15 | **1,50–2,23** | 1,042–2,542 | 1,500 | 5 |
| UJ16-06 | E01-S09-004 (`E01-S09-004.mp3`) | 1,50–2,69 | **1,50–2,69** | 1,042–3,000 | 1,958 | 4 |
| UJ16-07 | E01-S09-005 (`E01-S09-005_v2.mp3`) | 1,50–2,60 | **1,50–2,61** | 1,042–4,000 | 2,958 | 4 |
| UJ16-08 | E01-S09-006 (`E01-S09-006.mp3`) | 4,50–8,10 | **4,50–8,11** | 0,000–8,417 | 8,417 | 11 |
| UJ16-09 | E01-S09-007 (`E01-S09-007.mp3`) | 1,50–2,16 | **1,50–2,15** | 1,042–2,458 | 1,417 | 5 |
| UJ16-10 | E01-S09-008 (`E01-S09-008_v2.mp3`) | 1,50–2,39 | **1,50–2,04** | 1,042–2,375 | 1,333 | 5 |
| UJ16-11 | E01-S09-009 (`E01-S09-009_v2.mp3`) | 1,50–2,22 (stary plik `E01-S09-009.mp3`) | **1,50–2,13** | 1,042–5,000 | 3,958 | 5 |
| UJ16-12 | — (bez mowy) | — | — | 0,000–4,000 | 4,000 | 4 |
| UJ16-13 | — (bez mowy) | — | — | 0,000–4,000 | 4,000 | 4 |
| UJ16-14 | — (bez mowy) | — | — | 0,000–4,000 | 4,000 | 4 |
| **Razem** | | | | | **53,083** (suma 53,083) | **73** |

Długość montażu: było — 57,1 s (sek. 6, plik dopasowania) → jest **53,083 s** (≈ 53,1 s) = długość `E01_SCENA12_dialog_v1.flac`; generowanie bez zmian **73 s**. UJ16-03, -12, -13, -14 wchodzą do montażu w całości po **4 s** (było 3,0 s; ECHO-176). Wycięcia w plikach (z JSON): S09-003 fragment 0,38–1,44 s pliku (wdech wycięty), S09-008_v2 fragment 0,32–1,12 s (początek 0,08–0,27 s wycięty). Do odsłuchu właściciela: S09-005_v2, S09-008_v2, S09-009_v2. Pary ≤ 1 s wg JSON: S09-002→003→004→005, 006→007→008→009; bez skracania UJ16-03 i akcja UJ16-08 0–4,5 s.

## 0. Co zmieniam względem planu UJ16 (i dlaczego — z rejestru błędów)

| Plan UJ16 | Zmiana | Błąd z rejestru, który to wymusza |
|---|---|---|
| Wygląd: Marta „ciemne włosy, sweter, spodnie”, Karolina „jasne włosy, bluza” (sek. 3G, ZAŁOŻENIE wg BEAT) | strój i włosy przepisane z obrazów referencyjnych (sek. 2): Karolina ma CIEMNOBRĄZOWE długie włosy i oliwkową kurtkę koszulową; Marta ciemnografitową bluzę na zamek | dodatki sc. 02: „opis stroju niezgodny z obrazem referencyjnym”. Rozstrzyga to w praktyce Q-09 i RZ-08 — **do potwierdzenia przez właściciela** |
| UJ16-01, -14: pasek TE01 „WIRUS Y (HYV-1): WHO -- ŚMIERTELNOŚĆ U MĘŻCZYZN BARDZO WYSOKA.” [ECHO-111 7A] czytelny w obrazie TV | TV w obrazie pokazuje tylko nieostrego prezentera i ciemny pasek BEZ liter; tekst TE01 wstawiany w montażu jako grafika na pasek (prompt: zero tekstu w kadrze). Tak samo „T−6” (jeśli to napis — LK-12) | AN3 R-45, KARTY_UJEC_P1 sek. 0: generator psuje napisy, polskie znaki (LK-09) |
| Układ salonu „ZAŁOŻENIE” (sek. 3.1): kanapa L, fotel P blisko kamery, TV w rogu z prawej | układ wzięty z JEDNEGO widoku referencji `M15_SALON_MARTY_widok_E` (kanapa z lewej na pierwszym planie, fotel z prawej w głębi, stolik z talerzem między nimi, TV w głębi pośrodku). Fotel NIE jest blisko kamery | S2-I: postać blisko kamery = zdublowana postać; S2-L: geografia z referencji, nie z opisu. Widoki M15 nie są ze sobą spójne (sek. 1) — dlatego jeden widok + wycinki |
| UJ16-03: ten sam plan szeroki co UJ16-01 zaraz po jednym zbliżeniu | UJ16-03 = plan średni dwójki (ciaśniej, niżej, ten sam bok osi); plan szeroki tylko w UJ16-01 i UJ16-14 (klamra) | §3 i §11: ten sam punkt widzenia po cięciu wygląda jak urwana klatka; różnicować plany |
| Zbliżenia Karoliny (02, 04, 06, 08, 10) i Marty (05, 07, 09, 11) „jak UJ16-02 / jak UJ16-05” — ten sam kadr 5 i 4 razy | różne wielkości planu na zmianę (plan średni zbliżony / zbliżenie / zbliżenie bliższe / plan średni z telefonem) przy tym samym boku osi | §11: nie więcej niż dwa ujęcia z tego samego planu i kąta; urozmaicenie |
| Okna mowy z tempa 2,0 sł/s (np. K01 5,5–10,9 s w sekwencji) | okna ust = mowa NETTO z realnego audio, w klipie od 1,50 s (pre-roll 1 s + 0,5 s), liczby z `E01_ujecia_dopasowane_do_audio.md` | S2-B, S2-D, §9 |
| UJ16-04, -05, -11: ruch (uniesienie głowy, odwrócenie głowy, wzrok na talerz) „w pierwszych 0,5 s” razem z mową | ruch kończy się PRZED oknem ust (do 1,3 s), mowa od 1,50 s | S2-C: akcja na początku klipu = spóźniona mowa |
| UJ16-13: „dłoń bliższa kamery, ta sama, która trzymała telefon (ZAŁOŻENIE)” | jawnie: telefon w LEWEJ dłoni, widelec bierze PRAWA dłoń; tabela ciągłości (sek. 3) | ECHO-103: rekwizyty znikają / ręce się zmieniają |
| Talerz „nietknięty od pół godziny” — na referencji talerz z resztkami i widelcem NA talerzu | najpierw poprawa referencji (Seedream): pełny talerz nietkniętego, wystygłego jedzenia, widelec obok talerza po prawej (sek. 5) | §10: niechciany element referencji przechodzi do wideo; instrukcja słowna nie wystarcza |
| Drzwi salonu: plan ich nie wymienia | jawnie w każdym prompcie: drzwi zamknięte przez całą scenę, nikt nie wchodzi; przejście w głębi puste | dodatki sc. 02 (S2-A): „żadne inne drzwi się nie otwierają, nikt nie wchodzi” |
| Ujęcia 3-sekundowe (Q-10) | każde ujęcie osobnym klipem min. 4 s (długości „Generować” z pliku audio); nadmiar wycinany w montażu | §9, §12: klip 4–15 s, całkowite sekundy |

## 1. Geografia miejsca (stała dla wszystkich ujęć)

**Salon Marty (M15), wieczór.** Widoki referencji M15 (`glowny`, `widok_N/E/S/W`) pokazują te same meble, ale w RÓŻNYM
układzie (np. na `glowny` fotel stoi z lewej na pierwszym planie, a TV obok kanapy; na `widok_E` fotel jest z prawej w
głębi). Dlatego cała scena opiera się na **jednym widoku: `M15_SALON_MARTY_widok_E`** i darmowych wycinkach z niego (sek. 5).
Z `widok_E`:
- **lewa ściana:** okno z ciemną szybą, beżowe zasłony rozsunięte na boki, pod oknem biały kaloryfer; przed oknem okrągły
  stolik z lampą z kremowym abażurem (ciepłe, główne światło sceny); za lampą regał z książkami i doniczką;
- **lewy pierwszy plan:** bordowa welurowa kanapa z oliwkową poduszką, oparciem skośnie do kamery; Marta siedzi na jej
  PRAWYM końcu (bliżej środka kadru);
- **środek:** niski drewniany stolik kawowy na czerwonym dywanie; na stoliku talerz (po poprawie: pełny, nietknięty) i
  ciemna książka (rekwizyt z referencji — zostaje, nikt jej nie rusza); talerz stoi na krawędzi stolika bliżej fotela;
- **głębia pośrodku:** niska drewniana szafka RTV, na niej telewizor (zimne, migoczące światło na ścianach i twarzach);
- **prawa strona w głębi:** oliwkowy welurowy fotel, ustawiony skośnie przodem do kanapy; siedzi w nim Karolina;
- **prawa krawędź:** framuga przejścia do dalszej części mieszkania — ciemna, pusta.
- **Drzwi:** na `widok_S` drewniane czteropłycinowe drzwi w ścianie naprzeciw okna; klamka mosiężna przy PRAWEJ krawędzi
  skrzydła, zawiasy po lewej, widoczne od strony salonu → otwierają się DO salonu. W tej scenie **zamknięte przez cały
  czas**, nikt ich nie dotyka; w żadnym kadrze `widok_E` nie są widoczne (są za kamerą). Przejście na prawej krawędzi
  `widok_E` — puste, nikt w nim nie stoi.
- **Wolna podłoga:** nikt w tej scenie nie chodzi (obie siedzą od pierwszej do ostatniej klatki), więc nie ma drogi do
  wyznaczania; kamera mimo to STATYCZNA we wszystkich ujęciach (wnętrze z meblami, ton sceny „bez ruchu”).

**Oś akcji sceny 9:** Marta zawsze po LEWEJ stronie kadru i patrzy w PRAWO (na TV przed sobą / na Karolinę po prawej);
Karolina zawsze po PRAWEJ i patrzy w LEWO (na Martę). Kamera zawsze po tej samej (przedniej, „od widza”) stronie linii
kanapa–fotel. W zbliżeniu Marty Karolina jest poza kadrem z PRAWEJ, w zbliżeniu Karoliny Marta poza kadrem z LEWEJ. Talerz
jest przed Karoliną, czyli z punktu widzenia Marty poza kadrem w prawo-w dół.

**Tła zbliżeń (z `widok_E`, ten sam bok osi):** za Martą — lampa, zasłona i ciemne okno (lewa część `widok_E`), nieostre;
za Karoliną — jasna ściana z listwami sztukaterii i ciemna framuga przejścia (prawa część `widok_E`), nieostre.

**Barwa:** Warszawa teraźniejszość — ciepła, złocista, nasycona (NOTA L24) od lampy, przecięta zimnym, migoczącym
niebieskawym światłem TV na twarzach; za oknem noc. Każdy prompt.

## 2. Postacie (opis stroju z obrazów referencyjnych, nie ze scenariusza)

| Postać | Referencje | Wygląd do promptu |
|---|---|---|
| Marta (38) | `MARTA_38_glowny`, `_3_4_prawo` (twarz zwrócona w prawo — do wszystkich jej zbliżeń), `_profil_prawo` (plan szeroki: patrzy w prawo na TV), `_tyl` | ciemnobrązowe włosy upięte nisko w luźny kok, kilka kosmyków przy twarzy; ciemnografitowa (prawie czarna) luźna bluza na zamek ze stójką, zamek do połowy, pod spodem ciemnogranatowa koszulka; ciemne proste spodnie; ciemne buty (w scenie niewidoczne). Bez biżuterii |
| Karolina (19) | `KAROLINA_19_glowny`, `_3_4_lewo` (twarz zwrócona w lewo — do wszystkich jej zbliżeń), `_profil_lewo`, `_tyl` | długie ciemnobrązowe włosy rozpuszczone za ramiona, z grzywką na bok; oliwkowozielona rozpięta kurtka koszulowa z kieszeniami na piersi, rękawy podwinięte do połowy przedramienia; kremowa koszulka z dekoltem w serek; jasnokremowe spodnie; jasnoszare tenisówki. **Rekwizyt spoza referencji — w każdym jej prompcie:** smartfon w ciemnym etui, ekran świeci, bez czytelnego tekstu |
| Prezenter w TV | bez referencji | tylko nieostra postać w telewizorze (mały, rozmyty kształt); nie mówi zrozumiale; NIE jest trzecią osobą w pokoju |

Uwaga do kontroli: oliwkowa kurtka Karoliny na oliwkowym fotelu może się zlewać — w promptach „her olive jacket clearly
separated from the armchair by the cream top and her dark hair”.

## 3. Ciągłość rekwizytów i drzwi (stan na początku i końcu każdego ujęcia)

| Rekwizyt | UJ16-01 | -02 | -03 | -04 | -05 / -07 / -09 | -06 | -08 | -10 | -11 | -12 | -13 | -14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Telefon Karoliny | w OBU dłoniach na wysokości piersi | w obu dłoniach, kciuk prawej raz przesuwa po ekranie | w obu dłoniach | w obu; przy unoszeniu głowy opada ku kolanom | poza kadrem (w obu dłoniach) | w obu, nisko | w obu, na wysokości piersi, kciuk zatrzymany | w obu; kciuk opuszcza ekran | poza kadrem | poza kadrem | w LEWEJ dłoni poza kadrem (przełożenie w cięciu między -10 a -13) | w LEWEJ dłoni na kolanach |
| Talerz z jedzeniem | na stoliku, krawędź bliżej fotela, pełny, nietknięty | poza kadrem | na stoliku | poza kadrem | poza kadrem | poza kadrem | poza kadrem | poza kadrem | poza kadrem (Marta patrzy w jego stronę: w prawo-w dół) | na stoliku, pełny, bez pary | ten sam | ten sam, nietknięty |
| Widelec | na stoliku obok talerza, z prawej (od strony Karoliny) | — | jak -01 | — | — | — | — | — | — | leży obok talerza z prawej | 1,5–2,5 s PRAWA dłoń go bierze; 2,5–4,0 uniesiony nad talerz | w PRAWEJ dłoni nad talerzem, bez kęsa |
| Książka na stoliku | leży (z referencji) | — | leży | — | — | — | — | — | — | może być na skraju kadru, nieruszana | nieruszana | leży |
| Telewizor | włączony, zimne migotanie | światło na policzku | włączony | światło | światło na twarzy Marty | światło | światło | światło | światło | światło w tle | światło w tle | włączony |
| Lampa | włączona | — | włączona | — | za Martą, nieostra | — | — | — | za Martą | — | — | włączona |
| Drzwi salonu (`widok_S`) | zamknięte, poza kadrem | zamknięte | zamknięte | zamknięte | zamknięte | zamknięte | zamknięte | zamknięte | zamknięte | zamknięte | zamknięte | zamknięte |
| Przejście (prawa krawędź `widok_E`) | puste, ciemne | w tle Karoliny, puste | puste | puste | — | puste | puste | puste | — | — | — | puste |
| Pozycje | Marta siedzi na prawym końcu kanapy, Karolina w fotelu — obie siedzą przez CAŁĄ scenę, nikt nie wstaje | | | | | | | | | | | |

## 4. Karty ujęć

Oznaczenia: **czas klipu** = sekundy od początku generowanego klipu (z zapasem 1 s przed mową; zapas wycinany w
montażu). „Okno ust” = jedyny czas, gdy dana osoba porusza ustami; poza nim usta zamknięte i nieruchome. Każdy prompt
zawiera: barwę z sek. 1, opis postaci z sek. 2 (z telefonem Karoliny), oś akcji, „EXACTLY N people … each appears ONCE,
nobody close to the camera, no shoulder or head in the foreground”, „No cut inside the clip”, „the door stays closed,
nobody enters, the doorway stays empty”, zakaz tekstu (TV: „a blurred news anchor and a dark lower banner with NO letters”),
zakaz muzyki i logo. Głos prezentera, ambient i efekty — tylko w montażu (nie w promptach audio Seedance). Kolumna
„w montażu” w sek. 6 = długość po audio z pliku dopasowania.

### UJ16-01 — salon, TV, Marta i Karolina (bez mowy) — 5 s
- **Kadr:** plan szeroki salonu, kamera statyczna na wysokości oczu siedzącego, dokładnie jak `M15…widok_E` (po poprawie
  talerza, sek. 5). Pierwsza klatka zalecana z Seedream (sek. 5, pkt 2), żeby generator nie przestawiał mebli.
- **Start:** Marta siedzi na prawym końcu kanapy (lewa połowa kadru, ok. 1/3 wysokości kadru, cała głowa i ramiona nad
  oparciem, nieucięta), plecami/ramieniem częściowo do kamery, głowa w profilu w prawo — patrzy na TV w głębi; dłonie na
  kolanach. Karolina siedzi w fotelu w prawej części kadru, przodem do kamery w 3/4 w lewo, pochylona nad telefonem
  trzymanym obiema dłońmi na wysokości piersi. TV w głębi świeci (nieostry prezenter, pasek bez liter).
- **Sekunda po sekundzie:** 0–5,0 bez ruchu poza oddechem; 1,5–2,0 Marta mruga raz; 2,5–3,0 kciuk prawej dłoni Karoliny
  przesuwa się raz po ekranie; światło TV migocze na ścianach i twarzach przez cały klip.
- **Okno ust:** brak — obie usta zamknięte cały klip.
- **Dźwięk (montaż):** stłumiony, niezrozumiały głos prezentera + cichy ambient domowy; bez muzyki; tło bez buczenia
  (kontrola pasma < 200 Hz). TE01 jako grafika na pasek TV w montażu (decyzja właściciela, sek. 5 pkt 5).
- **Koniec:** jak start.
- **NIGDY:** nikt nie wstaje, nie wchodzi; nikt trzeci w pokoju (prezenter tylko w ekranie); drzwi/przejście puste;
  czytelny tekst na TV; meble nie zmieniają miejsc; talerz nie jest pusty.
- **Kontrola:** liczba osób = 2 (+ rozmyty prezenter w TV); Marta z lewej, Karolina z prawej; talerz pełny.

### UJ16-02 — „Michał mówi, że jego tata jest w szpitalu od wczoraj.” (okno Karoliny) — 8 s
- **Kadr:** plan średni zbliżony KAROLINY samej (od pasa w górę, z telefonem w kadrze), 3/4, twarz w LEWO
  (`KAROLINA_19_3_4_lewo`); tło: wycinek prawej części `widok_E` (jasna ściana z listwami, ciemna pusta framuga), nieostre.
  Kamera statyczna. Marty NIE ma w kadrze (bez ramienia na pierwszym planie).
- **Start:** pochylona, oczy na ekranie telefonu w obu dłoniach; zimne światło TV na jej twarzy z lewej strony kadru.
- **Sekunda po sekundzie:** 0–1,3 patrzy w telefon, płytki wdech; 1,50–5,13 **mówi** cicho i równo, NIE odrywając wzroku od
  telefonu (ani razu nie patrzy w lewo); 5,2–5,6 milknie, mały przełyk; 5,6–8,0 dalej patrzy w telefon, kciuk prawej dłoni
  przesuwa się raz po ekranie (ok. 6,5), usta zamknięte.
- **Okno ust:** Karolina 1,50–5,13 (E01-S09-001, mowa 3,63 s).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–4,87 → jest **1,50–4,85** (`E01-S09-001.mp3`; montaż klipu 0,000–8,000 s; A0.4).
- **Koniec:** jak start; telefon w obu dłoniach.
- **NIGDY:** nie patrzy na Martę; nikt drugi w kadrze; tekst na ekranie telefonu nieczytelny; nie płacze.

### UJ16-03 — „Marta nic nie mówi.” (bez mowy) — 4 s
- **Kadr:** plan średni DWÓJKI z tego samego boku osi, ciaśniej i niżej niż UJ16-01 (kanapa z Martą lewa połowa, fotel z
  Karoliną prawa, stolik z talerzem w dolnej części kadru, TV w głębi częściowo w kadrze); referencja `widok_E` (wycinek
  środkowy, sek. 5). Kamera statyczna. „EXACTLY TWO people, each appears ONCE, nobody close to the camera”.
- **Start:** Marta w profilu w prawo, patrzy w TV; Karolina z głową pochyloną nad telefonem w obu dłoniach.
- **Sekunda po sekundzie:** 0–4,0 Marta patrzy w TV, twarz bez wyrazu, NIE odwraca głowy do córki; ok. 2,5 mały przełyk;
  Karolina nieruchoma, czeka, głowa pochylona; jedyny ruch — migotanie światła TV i oddech.
- **Okno ust:** brak — obie usta zamknięte.
- **Koniec:** jak start.
- **NIGDY:** Marta nie mówi i nie odwraca się; Karolina jeszcze nie podnosi głowy; kamera się nie rusza.

### UJ16-04 — „Mamo.” (okno Karoliny) — 5 s
- **Kadr:** ZBLIŻENIE Karoliny (od piersi w górę, telefon poza dolną krawędzią) — bliżej niż UJ16-02; 3/4, twarz w LEWO;
  tło jak UJ16-02. Kamera statyczna. Marty nie ma w kadrze.
- **Start:** głowa pochylona, wzrok w dół (na telefon poza kadrem).
- **Sekunda po sekundzie:** 0–0,4 patrzy w dół; 0,4–1,3 unosi głowę i przenosi wzrok w LEWO (na Martę poza kadrem), wdech
  przy unoszeniu — ruch skończony przed oknem; 1,50–2,41 **mówi „Mamo.”** płasko, nie pytająco, brwi minimalnie w górę;
  2,5–5,0 czeka: usta lekko zaciśnięte, wzrok trzyma Martę, oddech wstrzymany ok. 1 s.
- **Okno ust:** Karolina 1,50–2,41 (E01-S09-002, mowa 0,91 s; „one short word, mouth moves only about 0.9 s”).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–2,09 → jest **1,50–2,21** (`E01-S09-002.mp3`; montaż klipu 0,000–2,542 s; A0.4).
- **Koniec:** głowa uniesiona, patrzy w lewo.
- **NIGDY:** nie mówi nic więcej; nie odwraca wzroku od matki po kwestii.

### UJ16-05 — „Słyszę.” (okno Marty) — 5 s
- **Kadr:** ZBLIŻENIE Marty (od piersi), 3/4, twarz w PRAWO (`MARTA_38_3_4_prawo`); tło: wycinek lewej części `widok_E`
  (lampa, zasłona, ciemne okno), nieostre. Kamera statyczna. Karoliny nie ma w kadrze.
- **Start:** Marta patrzy przed siebie (na TV poza kadrem), zimne światło TV na twarzy, ciepłe od lampy z tyłu.
- **Sekunda po sekundzie:** 0–0,4 patrzy na TV; 0,4–1,3 spokojnie odwraca głowę w PRAWO, ku córce poza kadrem, cichy wdech
  — ruch skończony przed oknem; 1,50–2,69 **mówi „Słyszę.”** miękko, bez dramatu, brwi bez ruchu; 2,7–5,0 patrzy na córkę,
  usta zamknięte, wdech nosem.
- **Okno ust:** Marta 1,50–2,69 (E01-S09-003, mowa 1,19 s; „one short word, mouth moves only about 1.2 s”).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–2,15 → jest **1,50–2,23** (`E01-S09-003.mp3`; montaż klipu 1,042–2,542 s; A0.4).
- **Koniec:** patrzy w prawo.
- **NIGDY:** nie uśmiecha się, nie dodaje słów; nikt w kadrze poza nią.

### UJ16-06 — „Czy to jest…” (okno Karoliny) — 4 s
- **Kadr:** zbliżenie Karoliny BLIŻSZE niż UJ16-04 (twarz i szyja), lekko niższa kamera; 3/4, twarz w LEWO; tło jak
  UJ16-02 (mocniej nieostre). Kamera statyczna.
- **Start:** patrzy w lewo na matkę.
- **Sekunda po sekundzie:** 0–1,3 patrzy, wdech; 1,50–2,81 **mówi „Czy to jest…”**, brwi ściągnięte, ostatnie słowo cichnie i
  zdanie się URYWA; 2,81–3,4 usta zostają lekko otwarte, oddech wstrzymany; 3,4–4,0 usta zamykają się, wzrok nie schodzi z
  matki; bez łez.
- **Okno ust:** Karolina 1,50–2,81 (E01-S09-004, mowa 1,31 s).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–2,69 → jest **1,50–2,69** (`E01-S09-004.mp3`; montaż klipu 1,042–3,000 s; A0.4).
- **Koniec:** patrzy w lewo, usta zamknięte.
- **NIGDY:** nie kończy zdania (po 2,81 s usta się nie ruszają); nie płacze.

### UJ16-07 — „Nie wiem jeszcze.” (okno Marty) — 4 s
- **Kadr:** zbliżenie Marty BLIŻSZE niż UJ16-05 i z kamery nieco niżej (inny kąt); 3/4 w PRAWO; tło jak UJ16-05.
  Kamera statyczna.
- **Start:** patrzy w prawo na córkę.
- **Sekunda po sekundzie:** 0–1,3 patrzy, wdech; 1,50–3,00 **mówi** ostrożnie, twarz neutralna; na „jeszcze” powieki ledwo
  opadają i wracają; 3,0–4,0 patrzy na córkę, usta zamknięte, szczęka minimalnie napięta.
- **Okno ust:** Marta 1,50–3,00 (E01-S09-005; „plik wspólny: okno z planu”). **UWAGA — do odsłuchu przed generowaniem:** plik
  z historii właściciela zawiera kilka kwestii (`wiele_kwestii: true`), mowa netto wg JSON 2,68 s (0,18–2,86 s pliku) — dużo
  jak na trzy słowa. Jeśli po wycięciu sama kwestia trwa ~2,7 s: okno 1,50–4,18 i klip 5 s (+0,07 USD); jeśli ~1,5 s —
  zostaje 1,50–3,00 / 4 s. Decyzja właściciela.
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–2,60 → jest **1,50–2,61** (`E01-S09-005_v2.mp3`; montaż klipu 1,042–4,000 s; A0.4).
- **Koniec:** patrzy w prawo.
- **NIGDY:** nie odwraca wzroku; nie kiwa uspokajająco głową; nie uśmiecha się.

### UJ16-08 — Michał przestał pisać; „On jest zdrowy. Ma gorączkę, ale powiedzieli, że to nie…” (okno Karoliny) — 11 s
- **Kadr:** plan średni Karoliny jak UJ16-02, ale z wyżej (lekko z góry), żeby widać było dłonie i świecący ekran telefonu
  (ekran bez czytelnego tekstu, odwrócony skosem od kamery); 3/4 w LEWO; tło jak UJ16-02. Kamera statyczna.
- **Start:** patrzy w ekran telefonu w obu dłoniach na wysokości piersi.
- **Sekunda po sekundzie:** 0–1,0 patrzy w ekran; 1,0–3,8 oczy przesuwają się po ekranie i ZATRZYMUJĄ (ktoś pisał — teraz nie
  pisze), kciuk prawej dłoni zastyga nad ekranem, brwi lekko ściągnięte; 3,8–4,3 płytki wdech; 4,50–8,37 **mówi** bardzo
  cicho, trochę za spokojnie, nie odrywając wzroku od telefonu; ostatnie słowo „nie…” urywa się, usta zostają lekko
  otwarte; 8,4–9,0 oddech wstrzymany; 9,0–11,0 cichy wydech, oczy nieruchome na ekranie, usta zamknięte, ramiona
  odrobinę podniesione.
- **Okno ust:** Karolina 4,50–8,37 (E01-S09-006, mowa 3,87 s; pauza po „zdrowy” i miejsce urwania — z odsłuchu, sek. 5).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 4,50–8,10 → jest **4,50–8,11** (`E01-S09-006.mp3`; montaż klipu 0,000–8,417 s; A0.4).
- **Koniec:** patrzy w telefon, kciuk nad ekranem.
- **NIGDY:** nie patrzy na Martę; żadnego gestu wskazującego, kim jest „on” (RZ-04); na ekranie brak czytelnych liter i
  twarzy; nie płacze.

### UJ16-09 — „Karolina.” (okno Marty) — 5 s
- **Kadr:** plan średni zbliżony Marty (od pasa, widać oparcie kanapy i jej dłonie na kolanach) — szerzej niż jej
  zbliżenia; 3/4 w PRAWO; tło: lampa i zasłona, nieostre. Kamera statyczna. Karoliny nie ma w kadrze.
- **Start:** patrzy w prawo na córkę, dłonie na kolanach.
- **Sekunda po sekundzie:** 0–1,3 patrzy, wdech; 1,50–2,41 **mówi „Karolina.”** spokojnie, definitywnie, nie pytająco, wzrok
  pewny; 2,5–5,0 czeka, usta zamknięte i minimalnie zaciśnięte, oddech równy, dłonie nieruchome.
- **Okno ust:** Marta 1,50–2,41 (E01-S09-007, mowa 0,91 s; „one word, mouth moves only about 0.9 s”).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–2,16 → jest **1,50–2,15** (`E01-S09-007.mp3`; montaż klipu 1,042–2,458 s; A0.4).
- **Koniec:** patrzy w prawo, dłonie na kolanach.
- **NIGDY:** nie podnosi głosu, nie wstaje, nie sięga ręką w stronę córki.

### UJ16-10 — „Co?” (okno Karoliny) — 5 s
- **Kadr:** zbliżenie Karoliny jak UJ16-04 (ta sama wielkość dozwolona — nie sąsiaduje z UJ16-04); 3/4 w LEWO; tło jak
  UJ16-02. Kamera statyczna.
- **Start:** wzrok w dół na telefon (poza dolną krawędzią).
- **Sekunda po sekundzie:** 0–0,4 patrzy w dół; 0,4–1,2 unosi wzrok i głowę w LEWO na matkę; 1,50–2,22 **mówi „Co?”** prawie
  bez dźwięku, brwi o ułamek w górę; 2,3–5,0 czeka, wzrok na matce, krótki oddech, usta zamknięte.
- **Okno ust:** Karolina 1,50–2,22 (E01-S09-008, mowa 0,72 s; „one tiny word, mouth moves only about 0.7 s”).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–2,39 → jest **1,50–2,04** (`E01-S09-008_v2.mp3`; montaż klipu 1,042–2,375 s; A0.4).
- **Koniec:** patrzy w lewo.
- **NIGDY:** nie mówi więcej; nie odkłada telefonu w kadrze.

### UJ16-11 — „Jedz.” (okno Marty) — 5 s
- **Kadr:** zbliżenie Marty jak UJ16-05 (nie sąsiaduje z UJ16-05); 3/4 w PRAWO; tło lampa/zasłona. Kamera statyczna.
- **Start:** patrzy w prawo na córkę.
- **Sekunda po sekundzie:** 0–0,5 patrzy na córkę; 0,5–1,3 wzrok schodzi w PRAWO-W DÓŁ (na talerz poza kadrem), lekki ruch
  podbródka w tę stronę — skończony przed oknem; 1,50–2,41 **mówi „Jedz.”** krótko, cicho, stanowczo, wzrok na talerzu;
  2,5–5,0 trzyma wzrok na talerzu, odrobina zmiękczenia wokół oczu, usta zamknięte.
- **Okno ust:** Marta 1,50–2,41 (E01-S09-009, mowa 0,91 s; „one short word, mouth moves only about 0.9 s”).
- **Okno ust — aktualizacja ECHO-213, data 2026-12-09:** było 1,50–2,22 (stary plik `E01-S09-009.mp3`) → jest **1,50–2,13** (`E01-S09-009_v2.mp3`; montaż klipu 1,042–5,000 s; A0.4).
- **Koniec:** patrzy w prawo-w dół.
- **NIGDY:** nie wskazuje palcem; nie pochyla się do stolika.

### UJ16-12 — talerz nietknięty od pół godziny (insert, bez mowy) — 4 s
- **Kadr:** zbliżenie talerza na stoliku, kamera nisko (tuż nad blatem) z przodu stolika, od strony kamery z planu
  szerokiego; talerz w środku kadru, widelec leży obok z PRAWEJ; tło: nieostry oliwkowy skraj fotela i dywan, BEZ ludzi.
  Kamera statyczna. Referencja: wycinek środka poprawionego `widok_E` (sek. 5).
- **Start / sekunda po sekundzie:** 0–4,0 nic się nie rusza; jedzenie wystygłe, bez pary; tylko migotanie światła TV na
  blacie.
- **Okno ust:** brak (zero osób w kadrze).
- **Koniec:** talerz pełny, widelec obok z prawej.
- **NIGDY:** żadnej dłoni ani osoby w kadrze; widelec się nie rusza; talerz nie jest pusty ani nadjedzony.

### UJ16-13 — Karolina bierze widelec (insert, bez mowy) — 4 s
- **Kadr:** ten sam talerz z bliska, kamera trochę wyżej i bardziej z boku fotela niż UJ16-12 (inny kąt, ten sam bok osi);
  w kadrze tylko PRAWA dłoń i przedramię Karoliny z podwiniętym oliwkowym rękawem kurtki. Kamera statyczna.
- **Start:** talerz i widelec jak koniec UJ16-12; dłoni brak.
- **Sekunda po sekundzie:** 0–1,5 PRAWA dłoń wolno wchodzi w kadr z PRAWEJ górnej krawędzi (od strony fotela), palce
  niepewne; 1,5–2,5 palce zamykają się na widelcu leżącym obok talerza; 2,5–4,0 unosi widelec kilka centymetrów nad talerz
  i zatrzymuje — bez nabierania jedzenia, bez kęsa.
- **Dźwięk (montaż):** ledwo słyszalny stuk metalu przy podniesieniu widelca — na zmierzoną klatkę (ok. 2,5 s).
- **Koniec:** widelec w prawej dłoni nad talerzem.
- **NIGDY:** w kadrze nie ma twarzy, drugiej dłoni ani telefonu; widelec nie znika i nie dubluje się; jedzenie nie ubywa.

### UJ16-14 — „Telewizor gada. Marta słucha.” (bez mowy, koniec sceny) — 4 s
- **Kadr:** plan szeroki jak UJ16-01 (klamra), ten sam `widok_E`; kamera statyczna. Pierwsza klatka zalecana: klatka startowa
  UJ16-01 przerobiona (Seedream) — Karolina z widelcem w prawej dłoni, telefon w lewej na kolanach (sek. 5, pkt 3).
- **Start:** Marta na kanapie w profilu w prawo, patrzy w TV, słucha; Karolina w fotelu z widelcem uniesionym nad talerzem
  (pochyla się lekko ku stolikowi), wzrok na talerzu; telefon w lewej dłoni na kolanach.
- **Sekunda po sekundzie:** 0–4,0 bez ruchu poza oddechem; ok. 2,0 Marta mruga raz; widelec nieruchomy; TV migocze.
- **Okno ust:** brak — obie usta zamknięte.
- **Dźwięk (montaż):** TV na poziomie jak w UJ16-01, ambient; wyjście CUT TO do sceny 10 wg Q-03.
- **Koniec:** jak start (ostatnia klatka sceny).
- **NIGDY:** Karolina nie je; nikt nie wstaje; liczba osób = 2; tekst na TV nieczytelny.

## 5. Przygotowanie przed generowaniem (tanie kroki, do zgody właściciela)

1. **Poprawa referencji salonu** (Seedream na bazie `M15_SALON_MARTY_widok_E`, ok. 0,04 USD): talerz na stoliku PEŁNY
   nietkniętego, wystygłego jedzenia (na referencji są resztki i widelec na talerzu), widelec leży OBOK talerza z prawej;
   ekran TV: nieostry prezenter i ciemny pasek bez liter; reszta pokoju bez zmian. Sprawdzić: przejście na prawej krawędzi
   puste, brak napisów.
2. **Klatka startowa UJ16-01** (Seedream na bazie obrazu z pkt 1 + referencje Marty i Karoliny, ok. 0,04 USD): Marta na
   prawym końcu kanapy w profilu w prawo, Karolina w fotelu pochylona nad telefonem; dokładnie 2 osoby. Do akceptacji;
   użyć też jako referencji miejsca dla UJ16-03.
3. **Klatka startowa UJ16-14** (Seedream z klatki z pkt 2, ok. 0,04 USD): Karolina z widelcem w prawej dłoni nad
   talerzem, telefon w lewej na kolanach, Marta bez zmian. Do akceptacji.
4. **Wycinki tła zbliżeń** (PIL z obrazu z pkt 1, 0 USD): lewa część (lampa, zasłona, okno) — tło Marty; prawa część
   (ściana z listwami, framuga) — tło Karoliny; środek (stolik z talerzem) — UJ16-03, -12, -13.
5. **Decyzja: napis TE01 i „T−6”** — tylko w montażu (grafika na pasek TV w UJ16-01 i -14); polskie znaki
   wpisane ręcznie. Do potwierdzenia.
6. **Odsłuchy (właściciel, przed generowaniem):**
   - E01-S09-005 „Nie wiem jeszcze.” — plik wspólny z kilkoma kwestiami, mowa netto 2,68 s na 3 słowa; wyciąć samą
     kwestię i podać realną długość (decyduje o oknie i długości UJ16-07).
   - E01-S09-002 „Mamo.”, -007 „Karolina.”, -009 „Jedz.” — mowa netto = cała długość pliku (0,91 s), więc cisza na
     początku/końcu nie została wykryta; „Jedz.” 0,91 s to dużo na jedną sylabę. Sprawdzić, czy nie ma ciszy lub oddechu.
   - E01-S09-003 „Słyszę.” — 1,19 s na jedno słowo; sprawdzić, czy to nie oddech.
   - E01-S09-001 (3,63 s, plan 5,4 s) i E01-S09-006 (3,87 s, plan 5,5 s) — wyraźnie szybciej niż plan („cicho, z pauzą”);
     sprawdzić, czy są pauzy po „szpitalu” i po „zdrowy” oraz urwanie na „nie…” (zapisać ich czasy do promptu UJ16-08).
7. **Potwierdzenie wyglądu** (Q-09/RZ-08): Karolina według referencji ma ciemnobrązowe włosy i oliwkową kurtkę, nie „jasne
   włosy, bluza” z planu.

Brakujące referencje: lokacja i obie postacie są; brak spójnego zestawu widoków salonu (widoki M15 mają różny układ mebli —
rozwiązanie: jeden widok + pkt 1–4); brak referencji rekwizytów (telefon, talerz z jedzeniem) — opisywane w promptach.

## 6. Długości i koszt (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s)

| Ujęcie | Generować (s) | W montażu (s) | Koszt (USD) |
|---|---|---|---|
| UJ16-01 | 5 | 5,0 → **5,00** | 0,34 |
| UJ16-02 | 8 | 7,0 → **8,00** | 0,54 |
| UJ16-03 | 4 | 3,0 → **4,00** | 0,27 |
| UJ16-04 | 5 | 3,4 → **2,54** | 0,34 |
| UJ16-05 | 5 | 3,7 → **1,50** | 0,34 |
| UJ16-06 | 4 | 3,0 → **1,96** | 0,27 |
| UJ16-07 | 4 (5, jeśli okno 1,50–4,18 po odsłuchu) | 3,0 → **2,96** | 0,27 (0,34) |
| UJ16-08 | 11 | 10,0 → **8,42** | 0,74 |
| UJ16-09 | 5 | 3,4 → **1,42** | 0,34 |
| UJ16-10 | 5 | 3,2 → **1,33** | 0,34 |
| UJ16-11 | 5 | 3,4 → **3,96** | 0,34 |
| UJ16-12 | 4 | 3,0 → **4,00** | 0,27 |
| UJ16-13 | 4 | 3,0 → **4,00** | 0,27 |
| UJ16-14 | 4 | 3,0 → **4,00** | 0,27 |
| **Razem wideo** | **73 s** | **57,1 s → 53,083 s** | **ok. 4,93 USD** (73 × 0,0675; suma zaokrągleń 4,94) |
| Obrazy przygotowawcze (sek. 5, pkt 1–3) | 3 obrazy | — | ok. 0,12 USD |

**Aktualizacja ECHO-213, data 2026-12-09:** kolumna „W montażu” — było (plik dopasowania) → jest (zaakceptowana ścieżka `E01_SCENA12_dialog_os_v1.json`, in–out w A0.4); razem 53,083 s = długość `E01_SCENA12_dialog_v1.flac`. Generowanie i koszt bez zmian.

Generowanie: po jednym ujęciu, każde pokazane osobno (§11), tylko na wyraźne polecenie z kwotą.

## 7. Kontrola każdego wygenerowanego ujęcia (zanim pokażę właścicielowi)

1. Cały klip od 0 s w pełnej rozdzielczości, co 0,25 s; przy UJ16-13 dodatkowo 10 kl./s na wycinku dłoni i widelca.
2. Obie siedzą przez cały klip; sylwetki nie nachodzą na stolik, oparcie kanapy, fotel; kurtka Karoliny odróżnia się od fotela.
3. Liczba osób = tyle, ile w karcie (prezenter tylko w ekranie TV); nikt nie jest zdublowany; strony kadru zgodne z osią
   (Marta z lewej / patrzy w prawo, Karolina z prawej / patrzy w lewo).
4. Drzwi zamknięte, przejście puste; nikt nie wchodzi.
5. Usta: pomiar na wycinku ust co 0,1 s; plik audio przesuwany do ruchu ust (bez ponownego generowania); słuchająca /
   milcząca ma usta zamknięte; po urwaniu (UJ16-06, -08) usta się już nie ruszają.
6. Rekwizyty zgodne z tabelą w sek. 3 na początku i na końcu klipu (telefon w obu dłoniach do -10, widelec w prawej od
   -13, talerz pełny), brak czytelnego tekstu na TV i telefonie.
7. Po miksie: strumień audio i poziom > -60 dB; tło (TV + ambient) bez buczenia (pasmo < 200 Hz), bez muzyki.
