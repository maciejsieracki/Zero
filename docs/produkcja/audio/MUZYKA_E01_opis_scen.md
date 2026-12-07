# E01 ADAM — muzyka scena po scenie i wersje robocze (ECHO-159)

| Pole | Wartość |
|---|---|
| Decyzja | ECHO-159 (2026-12-07): „opisz dokładnie muzykę do każdej sceny i zleć jej przygotowanie. Daj mi tutaj do pobrania” |
| Rola | Operator (AutoBot) |
| Numeracja | **NOWA** (numer sceny = kolejność w filmie, ECHO-123). Biblia dźwięku `A07` używa DAWNYCH numerów — przeliczenie wg `docs/produkcja/NUMERACJA_SCEN_E01.md`; dawny numer podany w nawiasie przy każdej scenie |
| Źródła | `docs/produkcja/pakiet/A07_biblia_dzwieku.md` (§3 FD-01, FD-02, FD-09; §8 mapa muzyczna; §9 motywy TM-01…TM-04; §10 cisze; §11 PM-04; §14.3 przejścia PD; §15 RD; §17 Q1–Q3), `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (nagłówki, uwagi „Muzyka:”/„Cisza”, scenopisy wg filmu), pliki `media/E01_ADAM_sceny_finalne/` (ffprobe) |
| Status | Opis = **PROPOZYCJA** do odsłuchu. Pytania o muzykę Q07–Q12 **rozstrzygnięte — ECHO-166** (2026-12-07): sceny przeszłości 5, 7, 10, 13 z muzyką; TM-02 na fortepian; scena 16 beep + bardzo ciche smyczki; Zero Day — dwa ostatnie kadry w ciszy, TM-04 poza E01; dżingle TV w T−10 i T−7; ElevenLabs na razie (ryzyko licencji — sek. 5). Pozostałe pozycje „DO DECYZJI WŁAŚCICIELA” (sek. 4) bez zmian. **ECHO-171 (Q18 B):** muzyka w każdej scenie poza 1, 18 od połowy i 19 — sceny 3 i 6 wygenerowane i zmiksowane, scena 4 opisana (sek. 6.6). **ECHO-174 (Q19 A):** muzyka do wszystkich scen, także sceny 1 — sceny 4 i 1 wygenerowane i zmiksowane wg ECHO-173 (50/30/50), sek. 6.7 |
| Pliki robocze | `media/muzyka/E01/` (mp3 + json z promptem), podglądy `media/muzyka/E01/podglad/`, paczka `media/muzyka/E01/E01_muzyka_wersje_robocze.zip` |

---

## 1. Zasady, z których wynika każdy wiersz

| Zasada | Treść | Źródło |
|---|---|---|
| FD-01 | Muzyka tylko wtedy, gdy życie jest normalne. Gdy życie się kończy — cisza | A07 §3 (`U04 L8`) |
| FD-02 | Im gorzej, tym mniej muzyki. Zero Day wg `U04` = cisza z sygnałami alarmowymi (rozbieżność ze scenariuszem RD-06) | A07 §3 |
| FD-09 | Muzyka nigdy w klipie wideo; zawsze osobna warstwa w montażu | A07 §3, §4 RW-05 |
| MU-01 | Wejścia i wyjścia muzyki na cięciach scen albo w ciszy, nigdy na słowie | A07 §8.3 |
| MU-03 | Zero Day: narasta mechanicznie, wygasa mechanicznie | A07 §8.3 (`U04 L52`) |
| MU-04 | Muzyka nie wchodzi w sceny „Cisza. Bez muzyki.” ani w statek widmo | A07 §8.3 |
| PM-04 | Pod dialogiem −24 dB, bez dialogu do −14 dB; wejścia/wyjścia 1,5–3 s | A07 §11 (PROPOZYCJA) |
| TM-02 | Jeden motyw przeszłości w 4 wariantach: każdy wolniejszy, rzadszy, smutniejszy; w ostatnim „prawie nie istnieje” | A07 §9 (`U04 L25`, `L49`) |

**ZASADA GŁOŚNOŚCI MUZYKI W SCENIE — ECHO-173 (2026-12-07, cały serial). ECHO-165 100/50/100 zastąpione ECHO-173 50/30/50.**
Cytat właściciela: „Zmieńmy zasady i przyciszajmy do trzydziestu procent. Muzyka jest zbyt rozpraszająca. A startujemy z głośnością pięćdziesiąt. Zasada ta będzie dotyczyć wszystkich scen.”

| Odcinek sceny | Głośność muzyki (względem dotychczasowej „pełnej” głośności danej sceny z ECHO-165, jako amplituda) |
|---|---|
| od początku sceny do startu pierwszej kwestii | 50% = −6,0 dB |
| od początku pierwszej do końca ostatniej kwestii | stale 30% = −10,5 dB |
| po ostatniej kwestii do końca sceny | 50% = −6,0 dB |

- Odczyt orkiestratora (do sprostowania): procenty = amplituda względem pełnej głośności sceny (scena 2 i 5: −12,7 dB względem pliku muzyki; scena 3: −14,8; scena 6: −13,9). Względem podglądów ECHO-165 muzyka jest o 6 dB ciszej przed i po dialogu oraz o 4,5 dB ciszej pod dialogiem.
- Kształt, rampy 0,5 s (w dół kończy się na starcie pierwszej kwestii, w górę zaczyna się na końcu ostatniej), fade-in/out 2 s, definicja kwestii i sposób mierzenia czasów — bez zmian (jak niżej w ECHO-165).
- Narzędzie: `miks_muzyka_pod_scene.py` ma od ECHO-173 parametry `--przed-db / --srodek-db / --po-db` (dB względem `--pelna-db`); domyślnie −6,0 / −10,5 / −6,0. Stara zasada: `--przed-db 0 --srodek-db -6.02 --po-db 0`.

**Historia — ZASADA ECHO-165 (2026-12-07; zastąpiła PM-04 i poziomy „−24 / −14” poniżej; poziomy 100/50/100 zastąpione przez ECHO-173, kształt nadal obowiązuje).**
Cytat właściciela: „pełna głośność muzyki jest na początku i na końcu sceny […] do momentu pierwszego dialogu, kiedy obniża się jej głośność o połowę i wznawia się pełna głośność w momencie zakończenia ostatniego dialogu. Od pierwszego dialogu do ostatniego głośność jest cały czas pięćdziesiąt procent. Popraw.”

| Odcinek sceny | Głośność muzyki |
|---|---|
| od początku sceny do pierwszej kwestii | 100% (pełna = poziom muzyki bez dialogu z dotychczasowego miksu: −12,7 dB względem pliku muzyki, szczyt ok. −14 dBFS) |
| od początku pierwszej do końca ostatniej kwestii | stale 50% = połowa amplitudy, −6,02 dB względem pełnej (odczyt orkiestratora; jeśli „połowa” ma znaczyć „o połowę ciszej na ucho”, to ok. −10 dB — do sprostowania) |
| po ostatniej kwestii do końca sceny | 100% |

- Rampa w dół 0,5 s **kończy się dokładnie** na starcie pierwszej kwestii; rampa w górę 0,5 s **zaczyna się dokładnie** na końcu ostatniej. Między nimi żadnych podniesień w pauzach.
- Krótki fade-in na początku i fade-out na końcu sceny (2 s) bez zmian; true peak całości < −1 dBFS.
- Kwestia = mowa postaci (także głos z telefonu). Dźwięki tła i efekty (kroki, tramwaj, śmiech, wibracja telefonu, fotel, pióro) nie są kwestią.
- Czasy kwestii: ze zmierzonych źródeł audio sceny (JSON/skrypt montażu), potwierdzone korelacją klipu kwestii ze ścieżką pliku sceny; początek/koniec mowy = obwiednia RMS 10 ms, próg −35 dB względem maksimum klipu.
- Narzędzie: `media/muzyka/E01/podglad/miks_muzyka_pod_scene.py` (przyjmuje `--pierwsza`, `--ostatnia`, opcjonalnie `--doklejka`); zapisuje JSON z pomiarami obok podglądu.

**Poziomy w tym dokumencie (interpretacja do potwierdzenia; nieaktualne od ECHO-165 — zostawione jako historia v1).** „−24 dB / −14 dB” czytam jako **szczyt muzyki względem pełnej skali** (dBFS) w danym oknie. Dialog w gotowych scenach ma ok. −26 LUFS (scena 2, audio v10), więc muzyka o głośności −24 LUFS byłaby głośniejsza od mowy; szczyt −24 dBFS daje muzykę ok. 7–10 LU pod dialogiem. Tak zrobione są podglądy (sek. 6).

**Motyw TM-02 — jedna fraza, cztery warianty.** Fraza pięciu nut fortepianu w a-moll: **A – C – E – D – C**, niedomknięta. **Instrument: fortepian solo na cały odcinek — zatwierdzone (ECHO-166 Q08 A).** Czołówka już ma pojedyncze nuty fortepianu A4/B♭4 i pad a-moll — motyw przeszłości „wyrasta” z czołówki. Wariant skrzypcowy (A07 §9) nie jest już rozważany. Muzyka w scenach przeszłości 5, 7, 10, 13 — **zatwierdzone (ECHO-166 Q07 A)**.

| Wariant | Scena | Tempo | Ile razy fraza | Kształt |
|---|---|---|---|---|
| w.1 | 5 (Vera, 40 lat temu) | ok. 66 BPM | co 15–20 s, pełna | najcieplejszy; pod koniec sceny lekkie rozjaśnienie |
| w.2 | 7 („Mamma!”, 29 lat temu) | ok. 60 BPM | 3 razy, długie pauzy | czułość codzienności z cieniem |
| w.3 | 10 (zdrada, 15 lat temu) | ok. 54 BPM | raz pełna, drugi raz urwana przed ostatnią nutą | gaśnie w chwili odkrycia |
| w.4 | 13 (kradzież badań, 12 lat temu) | ok. 48 BPM | pojedyncze nuty frazy, ostatniej nuty brak | „prawie nie istnieje” |

---

## 2. Tabela zbiorcza (kolejność filmu)

| Poz. | Dawny nr | Treść | Czas | Muzyka | Motyw | Plik roboczy |
|---|---|---|---|---|---|---|
| 0 | 0 | czołówka | 35,0 s (zmierzone) | **TAK — już jest** (fortepian + pad w zaakceptowanym audio) | (zalążek TM-02/TM-04) | brak nowego; do decyzji |
| 1 | S3 | Oslo, BSL-4 | 44,5 s (zm.) | **TAK** (było NIE, zmienione ECHO-174); faktura na granicy słyszalności, cisze CS-02…CS-04 bez akcentu | TM-03 faktura (zalążek) | `E01_M_scena01_TM03_BSL4_v1_CS04` (zalecana), `_v1` |
| 2 | S1 | Nowy Świat, Michał i Karolina | 81,0 s (zm.) | **TAK** | TM-01 | `E01_M_scena02_TM01_terazniejszosc_v1/_v2` |
| 3 | S2 | PSE, „Normalna środa” | 62,2 s (zm.) | **TAK** (było NIE, zmienione ECHO-171 Q18 B) | TM-01 | `E01_M_scena03_TM01_poranek_PSE_v1` |
| — | W-10 | wstawka T−10 | ok. 45 s | **DŻINGIEL TV** diegetyczny 3–4 s z telewizora (ECHO-166 Q11 B); poza tym bez muzyki | — (diegetyczny) | `E01_M_wstawkaT10_dzingiel_TV_v1` |
| 4 | S4 | szpital, Aga | 72,5 s (zm.) | **TAK** (było NIE, zmienione ECHO-171 Q18 B; dołączona ECHO-172) | TM-01 | `E01_M_scena04_TM01_szpital_Aga_v1` (wygenerowana ECHO-174, sek. 6.7) |
| 5 | P1 | Vera, UW, Dąbrowski | 134,0 s (zm.) | **TAK** (zatwierdzone, ECHO-166 Q07 A) | TM-02 w.1 | `E01_M_scena05_TM02w1_przeszlosc_v1_amoll` (zalecana), `_v1`, `_v2`, `_v3` |
| 6 | S5 | PSE popołudnie, Marta, Karolina | 73,7 s (zm. audio) | **TAK** (było NIE, zmienione ECHO-171 Q18 B); w ciszy CS-05 50% bez akcentu | TM-01 | `E01_M_scena06_TM01_popoludnie_telefon_v1_CS05` (zalecana), `_v1` |
| 7 | P2 | „Mamma!” | ok. 4 min | **TAK** (j.w.) | TM-02 w.2 | `E01_M_scena07_TM02w2_przeszlosc_v2` (zalecana, a-moll), `_v1` |
| 8 | S6 | PSE, Ares IV milczy | ok. 2 min | NIE | — | — |
| 9 | S8 | Vera, Oslo, wieczór | ok. 1,5 min | NIE | — | — |
| — | W-7 | wstawka T−7 | ok. 1 min | **DŻINGIEL TV** diegetyczny 3–4 s z telewizora (ECHO-166 Q11 B), nakładany na dżingiel z T−10 (kilka kanałów naraz) | — (diegetyczny) | `E01_M_wstawkaT7_dzingiel_TV_v1` (+ `E01_M_wstawkaT10_dzingiel_TV_v1`) |
| 10 | P3 | zdrada | ok. 5 min | **TAK** (j.w.), gaśnie w chwili odkrycia | TM-02 w.3 | `E01_M_scena10_TM02w3_przeszlosc_v1` |
| 11 | S7 | wideokonferencja | ok. 3 min | NIE | — | — |
| 12 | S9 | salon Marty | ok. 3 min | NIE (telewizor diegetyczny) | — | — |
| — | W-5 | wstawka T−5 | ok. 1 min | NIE | — | — |
| 13 | P4 | kradzież badań | ok. 3,5 min | **TAK** (j.w.), ledwie słyszalna | TM-02 w.4 | `E01_M_scena13_TM02w4_przeszlosc_v1` |
| 14 | S10 | pokój Karoliny | ok. 2,5 min | NIE („Cisza. Bez muzyki.” w scenariuszu) | — | — |
| 15 | S11 | PSE, puste krzesła | ok. 3,5 min | NIE | — | — |
| 16 | S12 | OIT, Paweł | ok. 5 min | **TAK — beep + bardzo ciche smyczki** (ECHO-166 Q09 B), wygasają zanim scena się kończy | TM-03 faktura | `E01_M_scena16_TM03_smyczki_OIT_v1` |
| — | W-1 | wstawka T−1 | ok. 45 s | NIE | — | — |
| 17 | S13 | korytarz, świt | ok. 2 min | NIE | — | — |
| 18 | S14 | Zero Day | ok. 4 min | **TAK** (scenariusz); koniec: muzyka gaśnie, **dwa ostatnie kadry w ciszy** (ECHO-166 Q10 A) | TM-03 | `E01_M_scena18_TM03_zero_day_v1`; `E01_M_scena18_TM04_motyw_glowny_v1` — **nieużywany w E01** |
| 19 | S15 | statek widmo | ok. 1,5 min | NIE („Reżysersko: bez muzyki”) | — | — |

Łącznie muzyka (po ECHO-174 Q19 A — plan; korekty: wcześniej „po ECHO-171 Q18 B: każda scena poza 1, 18 od połowy i 19”, a jeszcze wcześniej „po ECHO-166: sceny 2, 5, 7, 10, 13, 16, 18”): **każda scena E01, także scena 1 (BSL-4)** — w scenie 1 tylko zimna faktura TM-03 na granicy słyszalności; wyjątki dla sceny 18 od połowy (od wygaszenia przy „Powrót do Marty”) i sceny 19 (statek widmo) do rozstrzygnięcia przy ich produkcji (ECHO-174); do tego istniejąca czołówka i diegetyczne dżingle TV we wstawkach T−10 i T−7. Wiersze tabeli z „NIE” dla scen 8, 9, 11, 12, 14, 15, 17 i wstawek T−5, T−1 są nieaktualne (ECHO-171/174) — opis i generowanie dopiero przy produkcji tych scen (ECHO-169). Wygenerowane i zmiksowane do tej pory: sceny 1, 2, 3, 4, 5, 6 (podglądy 50/30/50 wg ECHO-173). Krzywa (pierwotna, do przeglądu po ECHO-171): pełna ciepła muzyka na początku (2), coraz rzadszy motyw przeszłości (5→7→10→13), potem prawie cisza (16 — faktura na granicy słyszalności) aż do Zero Day — zgodnie z FD-01/FD-02.

---

## 3. Opis scena po scenie

Pola: muzyka (tak/nie/do decyzji + źródło), motyw, charakter i emocja, instrumentarium, tempo, tonacja/barwa, dynamika i kształt (sekundy sceny tam, gdzie oś jest zmierzona), poziom pod dialogiem, długość, czego unikać, prompt EN do generatora.

### Scena 0 — czołówka (dawna 0) · 35,0 s

- **Muzyka:** TAK — **już jest w pliku finalnym.** Zaakceptowane audio czołówki (`REGENERACJA_sceny_0.md` §4, akceptacja 2026-12-05): pojedyncze nuty fortepianu A4/B♭4 (−12…−18 dB) pod planszami, pad a-moll (−30 dB), tło miasta; pomiar pliku `E01_SCENA00_ADAM_Czolowka.mp4`: −31,0 LUFS, szczyt −12,2 dBTP. Scenariusz: „Tło miejskie, fortepian, cichy pad.”
- **Motyw:** zalążek. Nuty A–B♭ w a-moll naturalnie prowadzą do TM-02 (A–C–E–D–C) i TM-04.
- **Charakter / barwa:** spokój, zawieszenie, chłodno-ciepła; ciemna (moll), bez pulsu.
- **Kształt:** nuty przy zdarzeniach obrazu (ZERO 2,0 s; kubek; telefon; sweter; teczka; ulica), pad pod końcówką.
- **Poziom:** bez dialogu — jak w zaakceptowanym pliku.
- **Czego unikać:** zmiany zaakceptowanego audio bez decyzji; perkusji; „hymnu” serialu (TM-04 to zapowiedź, nie rozwinięcie).
- **DO DECYZJI WŁAŚCICIELA:** (A) zostawić czołówkę bez zmian — **propozycja domyślna**; (B) w przyszłości zastąpić pojedyncze nuty frazą TM-04 z wersji roboczej; (C) dodać nutę pod kartą ADAM (dziś karta ADAM jest w ciszy — `REGENERACJA_sceny_0.md`, ryzyko „Muzyka po zmianie kolejności”).
- **Prompt EN:** nie generowano (czołówka ma muzykę).

### Scena 1 — Oslo, BSL-4 (dawna S3) · 44,5 s

- **Muzyka:** **TAK — było NIE, zmienione ECHO-174 (Q19 A: „Robimy muzykę do wszystkich scen.”).** Poprzedni wpis (historia): „NIE. Scenariusz: „Cisza zamiast miejskiego hałasu. Bez szumu wentylacji, bez tła — w laboratorium jest cicho (decyzja właściciela).” A07 §8.1: wszystkie źródła bez muzyki; cisze CS-01…CS-04.” Cisza sceny zostaje cechą sceny: muzyka jest fakturą na granicy słyszalności, nie komentarzem.
- **Motyw:** **TM-03 jako faktura (zalążek Zero Day)**, nie osobna nowa faktura. Uzasadnienie: (1) FD-01/FD-02 — w scenie 1 życie „się kończy” (fiolka, „Nå er alt over.”), więc nie TM-01 (ciepło zwykłego dnia) ani TM-02 (przeszłość); (2) TM-03 już jest w E01 zdefiniowany jako faktura bez melodii, bez pulsu, bez narastania (MU-05, scena 16) — dokładnie to, czego wymaga scena; (3) zasiew: ta sama barwa i dźwięk A wraca w scenie 16 i w Zero Day (scena 18, TM-03 = A) — widz słyszy przyczynę i skutek tym samym materiałem; (4) piąty, osobny motyw nie ma źródła w A07 (§9 zna tylko TM-01…TM-04).
- **Charakter:** zimne, sterylne, napięte laboratorium; wstrzymany oddech. Bez melodii, bez pulsu, bez wejść i akcentów.
- **Instrumentarium:** altówki i wiolonczele z tłumikami, flażolety; jeden długi dźwięk/kwinta w nisko-średnim zakresie.
- **Kształt (sekundy filmu `E01_SCENA01_…mp4`; jedyna kwestia = szept 33,70–34,86 s, zmierzony obwiednią 10 ms pliku sceny, próg −35 dB):** 0–2 s wejście z ciszy; 2–33,2 s **50%** (w tym szelesty karteczki 22,50–23,72 s, CS-02 — bez akcentu); rampa 33,2–33,7 s; **33,70–34,86 s 30%** (szept); rampa 34,86–35,36 s; 35,36–44,5 s **50%** (CS-03, CS-04 — bez akcentu); fade out 42,5–44,5 s (cięcie na scenę 2 bez muzyki po cięciu).
- **Poziom:** pełna głośność sceny ≈ −46 LUFS muzyki (ok. 18 dB ciszej niż sceny 2–6; scena 16 — ok. 16 dB). Laboratorium jest cyfrową ciszą: faktura nie może przykryć szelestów (powyżej 500 Hz szelest 22–26 dB nad muzyką, zmierzone w podglądzie).
- **Czego unikać:** melodii, pulsu, crescenda, „horrorowych” akcentów, bicia serca; żadnego zdarzenia w CS-02 (szelest), w szepcie i CS-03, w CS-04 (pusty boks).
- **Plan kompozycji (EN, użyty; 48 s):** global +: „instrumental film underscore, cold sterile ambient texture, muted violas and cellos, soft string harmonics, one long held open fifth on A, no melody, no rhythm, no pulse, extremely quiet and still, sealed high-containment laboratory, held breath”; global −: „vocals, choir, humming, spoken words, whispers, drums, percussion, ticking, melody, piano, synth arpeggio, bass drops, swells, crescendo, accents, stingers, horror effects, heartbeat, warm, major key brightness”. Sekcje: *Entry from silence* 0–4 s; *Held stillness* 4–33 s; *Thinner* 33–44,5 s; *Ending* 44,5–48 s (slow even fade to complete silence). Pełny plan: `E01_M_scena01_TM03_BSL4_v1.json`.
- **Wynik:** sek. 6.7 — v1 nie trzyma końca (nowy materiał z akcentami 40–47,5 s w CS-04, ucięty koniec), zalecana lokalna edycja `_v1_CS04` (0 kredytów).

### Scena 2 — Nowy Świat, Michał i Karolina (dawna S1) · 81,0 s (v21 + audio v10)

- **Muzyka:** TAK. Scenariusz: „Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.”; `U04 L18` „Pełna … Trwa pod rozmową.” Zastrzeżenie: Q1 (A07) i RD-01 — muzyka tylko w montażu, nigdy w klipie (FD-09).
- **Motyw:** TM-01 TERAŹNIEJSZOŚĆ — w E01 „nigdy więcej” (`U04 L46`).
- **Charakter i emocja:** świat, który działa; ciepło, kompletność, młodość, żart o swetrze. Zero zapowiedzi.
- **Instrumentarium:** miękkie elektryczne pianino, ciepłe pady, lekka elektronika, gitara akustyczna (palcami), szklane dzwonki/marimba w tle. Bez wokalu i bez perkusji.
- **Tempo:** ok. 80 BPM, puls ledwie wyczuwalny.
- **Tonacja / barwa:** dur (propozycja D-dur), jasna, „złocista” (paleta sceny).
- **Dynamika i kształt (sekundy sceny):**
  - 0–2 s wejście (fade in 2 s) na planie ogólnym z tramwajem;
  - 0–9 s pełniejsza faktura (−14 dBFS szczyt), zjazd kamery do ulicy;
  - 9–19 s ciszej, intymnie (przytulenie, insert swetra);
  - od 17,5 s zejście do poziomu pod dialog (rampa 2 s), **19,5–71,1 s pod dialogiem** (−24 dBFS): kwestie 19,88 → 69,26 („Kawa po wykładzie.”), telefon Marty 52,88 i 58,38, wibracja 41,15 s; bez linii melodycznej;
  - 71,1–73 s lekkie podniesienie (szeroki od tyłu, idą do torów), 73,48 s śmiech Karoliny;
  - 79–81 s wygaszenie 2 s na ostatniej klatce; ogon pliku (do 84 s) do wycięcia lub do mostu L-cut na cięcie do sceny 3.
- **Poziom pod dialogiem:** −24 dBFS szczyt (ok. −34 LUFS), czyli wyraźnie pod mową (−26 LUFS) i pod tłem ulicy.
- **Długość:** scena 81,0 s + 3 s zapasu = **84 s**.
- **Czego unikać:** napięcia, mollowych zwrotów, dysonansów, wyraźnego „haka”, crescenda, beatu; kawiarnianej piosenki z tekstem.
- **Przejście (PD-01, przeliczone):** na cięcie do sceny 3 muzyka kończy się, sala PSE startuje bez muzyki.
- **Prompt EN (użyty):**
  > Instrumental underscore for a film scene, 84 seconds. Warm, calm ambient music for an ordinary sunny morning in a European city: soft electric piano, warm analog pads, light airy synth textures, a gentle fingerpicked acoustic guitar figure, subtle glassy mallet notes. Major key (D major), bright and golden, no tension, no dissonance, no minor-key turns. Tempo about 80 BPM, pulse barely felt, no drums, no percussion beats, no bass drops. Structure: 0-9 s gentle bloom of pads and guitar; 9-19 s softer and intimate; 19-71 s very sparse and low in the midrange, leaving space for dialogue, no lead melody, only sustained pads and occasional soft piano chords; 71-81 s a small warm lift with the guitar figure returning; 81-84 s natural decay to silence with a reverb tail. Steady dynamics, no crescendo, no catchy hook. Background music under a conversation. No vocals, no choir, no humming, no spoken words.

### Scena 3 — Centrum PSE, „Normalna środa” (dawna S2) · 62,2 s

- **Muzyka:** **TAK — było NIE, zmienione ECHO-171 (Q18 B).** Poprzedni wpis (historia): „NIE. A07 §8.1: `U04 L19` „Hum elektroniczny, nie muzyka.”; beaty „Brak muzyki”.” Teraz: FD-01 — normalne życie w pracy, więc muzyka; hum/tło sali zostaje pod spodem.
- **Motyw:** TM-01 TERAŹNIEJSZOŚĆ, wariant „poranek w pracy” — ta sama barwa i tonacja co scena 2 (D-dur, zmierzone w pliku sceny 2: D/A/F#, Krumhansl D-dur 0,96), lżejszy i bardziej rytmiczny.
- **Charakter i emocja:** rutyna, lekko, „normalna środa”; ten sam ranek co scena 2, ale praca. Zero zapowiedzi.
- **Instrumentarium:** elektryczne pianino (krótka powtarzana figura), ciepłe pady, gitara akustyczna palcami, delikatne szklane dzwonki. Bez wokalu i bez perkusji.
- **Tempo:** ok. 84 BPM, puls ledwie wyczuwalny. **Tonacja:** D-dur.
- **Kształt (sekundy sceny wg pliku filmu `E01_SCENA03_…mp4`; kwestie zmierzone korelacją klipów, próg −35 dB):**
  - 0–2 s fade in; 0–12,05 s pełna (100%): wejście do sali, drzwi 5,4 / 8,2 s;
  - 11,55–12,05 s rampa; **12,05–51,88 s 50%** — od pierwszej kwestii Tomka (ujęcie B, klip 022) do ostatniej kwestii Marty (ujęcie J); bez linii melodycznej;
  - 51,88–52,38 s rampa w górę; 52,4–62,2 s 100%: mały „lift”, gitara wraca; 60,2–62,2 s fade out (koniec sceny).
- **Poziom 100%:** **−14,8 dB względem pliku** (zamiast −12,7 jak w scenach 2 i 5). Uzasadnienie: ten sam stosunek muzyka/scena co w zaakceptowanej scenie 2 — plik muzyki sceny 3 jest o 0,7 LU głośniejszy (−13,7 vs −14,4 LUFS), a ścieżka sceny 3 o 1,4 LU cichsza (−28,4 vs −27,0 LUFS); −12,7 − 0,7 − 1,4 = −14,8. Sala PSE ma brzmieć jak praca, nie jak teledysk.
- **Długość:** scena 62,2 s + zapas → **66 s**.
- **Czego unikać:** „korporacyjnego” jingla, beatu, napięcia, mollowych zwrotów.
- **Przejście:** z końca sceny 2 (D-dur) do sceny 3 (D-dur) — ciągłość barwy; PD-01 („sala PSE startuje bez muzyki”) nieaktualne po ECHO-171.
- **Plan kompozycji (EN, użyty — `composition_plan`, sekcje bez tekstu):** global +: „instrumental film underscore, warm calm ambient, D major, bright morning, soft electric piano, warm analog pads, fingerpicked acoustic guitar, light glassy mallets, 84 bpm, pulse barely felt, background music for dialogue”; global −: „vocals, choir, humming, spoken words, drums, percussion beats, bass drops, minor key, tension, dissonance, crescendo, catchy hook, corporate jingle”. Sekcje: *Morning entry* 0–12 s (gentle bloom of pads, light repeating electric piano figure, fingerpicked guitar, routine, light, easy morning); *Under dialogue* 12–52 s (very sparse, low in the midrange, sustained warm pads, occasional soft electric piano chords, no lead melody, steady quiet dynamics); *Small lift* 52–60 s (small warm lift, guitar figure returns, light and easy); *Outro* 60–66 s (natural decay to silence, reverb tail, final D major chord). Pełny plan: `E01_M_scena03_TM01_poranek_PSE_v1.json`.

### Wstawka T−10 — wiadomości (dawna W-10) · ok. 45 s

- **Muzyka:** NIE jako muzyka filmowa; **TAK — krótki dżingiel telewizyjny, diegetyczny (rozstrzygnięte, ECHO-166 Q11 B).** Źródła: `U04 L23` „Diegetic — muzyka studia TV. Jingle newsowy. Normalny.”, beat `BW10` „cicha muzyczka wejściowa serwisu”.
- **Opis dżingla:** 3–4 s, dźwięk **z telewizora** (nie z głośników filmu): neutralny serwis informacyjny, kilka czystych jasnych akordów i miękki ton wznoszący, czyste zakończenie. **Bez melodii przypominającej znane dżingle** (żadnych stacji istniejących). Ton: profesjonalny, „normalny”, uspokajający.
- **Montaż:** na wejściu programu, przed pierwszym słowem prezentera (MU-01 — nie na słowie); filtr „telewizor” (pasmo ok. 200–6000 Hz, lekki pogłos pokoju); poziom jak dźwięk studia z telewizora. Dalej tylko studio. Dżingiel to dźwięk diegetyczny — zasada ECHO-165 (100%/50%) go nie dotyczy, bo kończy się przed pierwszą kwestią.
- **Plik:** `media/muzyka/E01/E01_M_wstawkaT10_dzingiel_TV_v1.mp3` (4,0 s) — „kanał A”, ten sam plik wraca w T−7 jako jeden z nakładających się kanałów.
- **Czego unikać:** dramatycznego newsowego „alarmu” — tu jeszcze „zarządzany niepokój”.
- **Prompt EN (użyty):**
  > Short diegetic TV news channel ident, 4 seconds, heard from a television set in a living room. Neutral, calm, professional information-service sting: a few clean bright synth chords and a soft rising tone, then a short clean ending with a little natural decay. Original and generic, not resembling any famous news theme. Ordinary and reassuring, no drama, no alarm, no drums, no vocals, no voice-over, no spoken words.

### Scena 4 — szpital, Aga (dawna S4) · 72,5 s

- **Muzyka:** **TAK — było NIE, zmienione ECHO-171 (Q18 B), dołączone do zlecenia ECHO-172; wygenerowane ECHO-174 (Q19 A).** Poprzedni wpis (historia): „NIE. A07 §8.1 i §6.2: „Szpital działa pełną parą. Hałas, ruch.” (`SC`), `U04 L22` brak muzyki.”
- **Motyw:** TM-01, wariant „szpital, zwykły dzień”: D-dur, ciepło na początku (Paweł i Aga), potem powściągliwie (sala, wysypka) — **bez napięcia medycznego**, anomalia rozpoznawana klinicznie, nie przez muzykę.
- **Instrumentarium:** elektryczne pianino, ciepłe pady, gitara akustyczna; w sali otwarte akordy sus2, nisko. Bez pulsu (monitor 72/min jest jedynym „rytmem” sceny), bez wokalu i perkusji.
- **Kształt (sekundy filmu `E01_SCENA04_…mp4`; kwestie zmierzone korelacją klipów, próg −35 dB):** wg ECHO-173: 0–6,52 s **50%** (korytarz; rampa 6,02–6,52); **6,52–66,45 s 30%** — od Pawła „Obiad odpada…” (E01-S04-001) do Agi „Nie wiem jeszcze. Dlatego pytam.” (E01-S04-011), czasy potwierdzone ponownie korelacją klipów (ρ 0,998 i 0,988); 17,4–36,0 s przejście na salę bez kwestii — nadal 30%; 66,45–72,5 s **50%** (rampa 66,45–66,95), fade out 70,5–72,5 s. (Historia: wcześniej 100/50/100 wg ECHO-165.)
- **Długość:** 72,5 s + zapas → 76 s. **Poziom pełny:** −13,6 dB względem pliku (muzyka przy pełnej ok. −28,4 LUFS, jak sceny 3 i 6).
- **Plan kompozycji (EN, użyty ECHO-174; pełny plan w `E01_M_scena04_TM01_szpital_Aga_v1.json`):** global +: „instrumental film underscore, warm calm ambient, D major, ordinary working morning in a city hospital, soft electric piano, warm analog pads, gentle fingerpicked acoustic guitar, 72 bpm, no audible pulse, background music for dialogue, restrained and humane”; global −: „vocals, choir, humming, spoken words, drums, percussion, ticking, bass drops, minor key, tension, suspense, medical drama, dissonance, crescendo, catchy hook”. Sekcje: *Opening* 0–6,5 s; *Tender exchange* 6,5–17,5 s; *Walking to the ward* 17,5–36 s; *Ward* 36–66,5 s (very sparse, sustained soft pads, open sus2 chords, calm and attentive, no tension); *Gentle lift* 66,5–72,5 s; *Ending* 72,5–76 s (natural decay).
- **Status:** (historia: najpierw zablokowane przez zabezpieczenie sesji, 0 kredytów — sek. 6.6) **wygenerowane po ECHO-174** — `E01_M_scena04_TM01_szpital_Aga_v1`, D-dur, podgląd 50/30/50 (sek. 6.7).
- **ECHO-178 (2026-12-07) — podział korytarz / sala (wersja montażowa v2, 0 kredytów, istniejący materiał):** właściciel: od ujęcia z wnętrza sali pacjenta muzyka „bardziej dostosowana do szpitalnych warunków”, nie wesoła jak spotkanie z mężem; doprecyzowanie: „Możesz wykorzystać już jeden z tych typów muzyki, który masz.”
  - **Cięcie na salę: 28,667 s (klatka 688 przy 24 kl./s)** — wykryte w obrazie (`ffmpeg select=gt(scene,0.25)`: cięcia 4,0 / 18,04 / 22,67 / **28,67** / 35,67 / 66,5 s) i sprawdzone na klatkach: 687 = drzwi od korytarza, 688 = ogólny sali (Aga, łóżko, pacjent, Joanna).
  - **Korytarz 0–28,667 s:** TM-01 `E01_M_scena04_TM01_szpital_Aga_v1` bez zmian (pełna −13,6 dB), wygaszenie cos² 1,25 s (27,417–28,667 s) kończące się dokładnie na cięciu; po cięciu TM-01 = 0.
  - **Sala 28,667–72,5 s:** TM-03 smyczki z tłumikami `E01_M_scena16_TM03_smyczki_OIT_v1` (pisane do sali OIT): wejście sin² 1 s od cięcia; pętla z plateau źródła 25–42 s + 31,5–62,35 s, przenikanie równej mocy 4 s (41,67–45,67 s sceny, pod kwestią Joanny), szew bez dołka/garbu RMS. Wybór pomiarem: TM-03 = trwający akord C-dur (chroma G/C/E), bez melodii i pulsu; TM-01 jest w D-dur, ale oba nie brzmią jednocześnie (TM-01 kończy się na cięciu), więc brak zderzenia — zmiana koloru na cięciu zamierzona. TM-02 (fortepian, motyw przeszłości) odrzucony: niósłby znaczenie retrospekcji.
  - **Głośność:** ECHO-173 bez zmian (50/30/50 względem pełnej każdej części). Pełna sali −14,6 dB wzgl. pliku TM-03 = **6 dB ciszej niż korytarz** przy 100% (S-LUFS −35,9 vs −29,9) — pod dialogiem w sali muzyka ok. −46 S-LUFS, na poziomie tła sali (ok. −45…−50), ok. 20 dB pod dialogiem; nie konkuruje z dźwiękami sali.
  - **Kontrola gotowego podglądu (regresja):** korytarz przed −6,01 / środek −10,52; sala środek −10,54 / po −6,02 dB wzgl. pełnej (odchyłki ≤ 0,04 dB); TM-01 w 0,1 s po cięciu −123 dB vs −42,7 dB przed wygaszeniem (residuum z kodekiem −98,6 dB → ≥ 55 dB ciszej); dialog przesunięty o 0 próbek; obraz bit w bit (MD5 strumienia wideo jak w pliku sceny).
  - **Pliki:** `media/muzyka/E01/E01_M_scena04_montaz_korytarz_sala_v2.mp3` + `.json` (muzyka przy 100% obu części, bez obwiedni ECHO-173), podgląd `media/muzyka/E01/podglad/E01_SCENA04_z_muzyka_podglad_v2.mp4` + `.json`, skrypt `media/muzyka/E01/podglad/montaz_scena04_korytarz_sala.py` (+ `miks_muzyka_pod_scene.py --pelna-db 0`). v1 bez zmian.

### Scena 5 — Vera, UW, Dąbrowski (dawny blok P1) · 134,0 s (film zamknięty)

- **Muzyka:** TAK — **zatwierdzone (ECHO-166 Q07 A)**: TM-02 w.1 w montażu, fortepian (Q08 A). Źródła: `U04 L21` „Delikatna — temat przeszłości. Piano lub smyczki.” vs beat `BP1 L16` „Brak muzyki.” (beat opisuje klip — zgodne przy dwóch warstwach).
- **Motyw:** TM-02 PRZESZŁOŚĆ, wariant 1 (najpełniejszy).
- **Charakter i emocja:** kameralnie, ciepło, lekka nostalgia; początek historii Very — nieśmiała pewność siebie, nowe miejsce, zainteresowanie Dąbrowskiego. Bez zapowiedzi zdrady.
- **Instrumentarium:** fortepian solo, blisko, dość sucho, krótki naturalny pogłos. Bez smyczków (zostają dla Zero Day).
- **Tempo:** ok. 66 BPM, rubato.
- **Tonacja / barwa:** a-moll, ale ciepło (pełne akordy lewej ręki); barwa „cieplejsza niż Oslo, chłodniejsza niż dzisiejsza Warszawa”.
- **Dynamika i kształt (sekundy sceny):**
  - 0–2 s wejście (fade in) na kadrze korytarza — zgodnie z PD-02 (TM-02 wchodzi na korytarzu), napis „WARSAW. 40 YEARS AGO” 0,5–4,5 s; 0–5,5 s bez dialogu (do −14 dBFS);
  - 5,5–122 s pod dialogiem (−24 dBFS): kwestie 6,00 → 118,50; motyw co 15–20 s, między nimi pauzy; wejście do gabinetu ok. 60 s — od tu jeszcze rzadziej (akustyka gabinetu);
  - 113–117 s (Dąbrowski kiwa głową, bez słów) — motyw może wrócić, bez podnoszenia poziomu (zbyt krótko na rampę);
  - 122–124 s podniesienie do −14 dBFS: Vera siada, zeszyt, pióro (123–134 s, bez dialogu) — „zaczynamy”, cicha nadzieja;
  - 132–134 s wygaszenie 2 s; na cięcie do sceny 6 muzyka już nie gra (MU-01).
- **Poziom pod dialogiem:** −24 dBFS szczyt.
- **Długość:** **134 s** (= scena).
- **Czego unikać:** orkiestracji, smyczków, sentymentalnego crescenda, „romantycznego” tematu (relacja Very i Dąbrowskiego jeszcze się nie zaczęła).
- **Prompt EN (użyty w v1, v2; w v3 poprzedzony zdaniem „Key: A minor, strictly in A minor throughout, tonic A, no modulation, no transposition.”):**
  > Instrumental chamber underscore, 134 seconds. Intimate solo acoustic piano, recorded close and fairly dry with a short natural room reverb; warm, slightly nostalgic, a memory of youth many years ago. Main motif: a simple, recognizable five-note piano phrase in A minor (A, C, E, D, C), played gently and left unresolved, with soft open left-hand chords. Slow tempo, about 66 BPM, gentle rubato. Structure: 0-4 s soft entry with the motif; 4-60 s sparse, the motif returns every 15 to 20 seconds with long pauses between phrases, quiet, staying under dialogue; 60-110 s even sparser, low-register sustained chords only, lots of space; 110-130 s the motif returns once more, a little warmer and fuller, a quiet hope; 130-134 s a single final note decaying into silence. Pianissimo to piano dynamics, no crescendo, no strings, no orchestra, no percussion, no synths. No vocals, no humming, no spoken words.

### Scena 6 — PSE popołudnie, Marta i Karolina (dawna S5) · 73,7 s (oś wg audio, wideo w produkcji)

- **Muzyka:** **TAK — było NIE, zmienione ECHO-171 (Q18 B).** Poprzedni wpis (historia): „NIE. `U04 L24` „Minimalna” = „PSE hum”. Kluczowa cisza po stronie Marty (S 41,24–45,30 = 4,06 s, CS-05) musi zostać bez muzyki.” Teraz: cisza Marty leży wewnątrz dialogu, więc wg ECHO-165/ECHO-171 muzyka trwa tam na 50% — **ale bez akcentu i bez nowej frazy** (trzymany akord).
- **Motyw:** TM-01, wariant „popołudnie” — spokojniej i cieplej niż scena 3, ta sama tonacja D-dur.
- **Charakter i emocja:** ciepło rozmowy matki z córką przez telefon; zwykłe popołudnie w pracy. Nie „wzruszająca” muzyka pod obrazem z wodospadem — chwila ma zostać sama (stąd trzymany akord w ciszy).
- **Instrumentarium:** ciepłe pady, miękkie elektryczne pianino, delikatna gitara akustyczna. Bez wokalu, perkusji i smyczków.
- **Tempo:** ok. 70 BPM, puls ledwie wyczuwalny. **Tonacja:** D-dur.
- **Kształt (sekundy osi `S6_audio_podglad_v2`; kwestie zmierzone korelacją, próg −35 dB):**
  - 0–2 s fade in; 0–5,49 s 100% (squelch radia 3,55 s);
  - 4,99–5,49 s rampa; **5,49–57,23 s 50%** — od Marcina przez radio (E01-S05-001) do „Dobranoc kochanie.” (E01-S05-009);
  - **41,28–45,28 s cisza Marty (CS-05): 50%, jeden trzymany akord (G-dur), zero nowych dźwięków;**
  - 57,23–57,73 s rampa w górę; 57,7–71,7 s 100%: ciepłe „po rozmowie”; 71,7–73,7 s fade out (DISSOLVE do sceny 7 — TM-02 w.2 wchodzi dopiero w obraz sceny 7, PD-07).
- **Poziom 100%:** **−13,9 dB względem pliku** (zamiast −12,7). Uzasadnienie jak w scenie 3: plik muzyki −14,8 LUFS (0,4 LU ciszej niż scena 2), ścieżka sceny −28,6 LUFS (1,6 LU ciszej) → −12,7 + 0,4 − 1,6 = −13,9; ten sam stosunek muzyka/dialog co w scenie 2.
- **Długość:** 73,7 s + zapas → **77 s**.
- **Czego unikać:** akcentu/nowej frazy w CS-05, crescenda, sentymentalnych smyczków.
- **Plan kompozycji (EN, użyty — `composition_plan`, sekcje bez tekstu):** global +: „instrumental film underscore, warm calm ambient, D major, quiet late afternoon, tender and warm, soft electric piano, warm analog pads, gentle fingerpicked acoustic guitar, 70 bpm, pulse barely felt, background music for a phone conversation”; global −: „vocals, choir, humming, spoken words, drums, percussion beats, bass drops, minor key, tension, dissonance, crescendo, sentimental strings, catchy hook”. Sekcje: *Intro* 0–5,5 s; *Under dialogue A* 5,5–40 s (very sparse, sustained warm pads, no lead melody); *Held stillness* 40–46,5 s (one sustained soft pad chord held without change, no new notes; −: new phrase, accent, chord change, swell); *Under dialogue B* 46,5–57 s; *Warm afterglow* 57–71 s (warm gentle guitar and electric piano figure, slower, tender); *Ending* 71–77 s (natural decay to silence). Pełny plan: `E01_M_scena06_TM01_popoludnie_telefon_v1.json`.
- **Wynik:** generator **nie wykonał** sekcji „Held stillness” — nowy akord (+9 dB) w 41,98 s, w środku CS-05. Poprawka lokalna bez kredytów: `_v1_CS05` (sek. 6.6).

### Scena 7 — „Mamma!” (dawny blok P2) · ok. 4 min (szacunek scenariusza)

- **Muzyka:** TAK — **zatwierdzone (ECHO-166 Q07 A)**, fortepian (Q08 A). Źródła: `U04 L25` „Delikatna — ten sam temat przeszłości. Ciągłość z P1 — widz rozpoznaje motyw.” vs `BP2 L22` „Brak muzyki.”
- **Motyw:** TM-02 w.2.
- **Charakter i emocja:** codzienność, która się zrosła; bliskość przy tablicy, potem kuchnia i dziecko. Czułość z cieniem.
- **Instrumentarium:** ten sam fortepian solo.
- **Tempo:** ok. 60 BPM.
- **Tonacja / barwa:** a-moll, ciepło-szara.
- **Kształt (propozycja; oś sceny jeszcze nie istnieje):** wejście pod koniec przenikania ze sceny 6 (PD-07); motyw 3 razy w pierwszej części (laboratorium, „Kończą zdania wzajemnie”); wygaszenie przed „Chwila ciszy.” przy tablicy (cisza ma być ciszą) — ok. 60 s od początku. Kuchnia i „Mamma!” bez muzyki albo z jedną frazą pod „Zwykła scena. Zupełnie zwykła.” — do ustalenia przy montażu.
- **Poziom pod dialogiem:** −24 dBFS.
- **Długość:** **60 s** (krótsza niż scena).
- **Czego unikać:** podkreślania napięcia erotycznego, smyczków, crescenda.
- **Prompt EN (użyty w v1; w v2 poprzedzony zdaniem „Key: A minor, strictly in A minor throughout, tonic A, no modulation, no transposition.”):**
  > Instrumental chamber underscore, 60 seconds. Solo acoustic piano, close and fairly dry, short natural room reverb. The same simple five-note motif in A minor (A, C, E, D, C), now a little slower and a little more tired: tender everyday domestic warmth with a faint shadow. Tempo about 60 BPM, rubato, more space than before. Structure: 0-5 s soft entry; the motif is heard three times, each followed by long pauses with only a soft sustained low chord; 54-60 s a single note decaying into silence. Pianissimo, no crescendo, no strings, no orchestra, no percussion, no synths. No vocals, no humming, no spoken words.

### Scena 8 — PSE, „Ares IV milczy” (dawna S6) · ok. 2 min

- **Muzyka:** NIE. `U04 L26` brak; cisza 3 s po „Tak. Pewnie zakłócenia.” (CS-06).
- **Czego unikać:** muzyki pod spojrzeniem na szafę z żółtą teczką — działa obraz i hum.
- **Prompt EN:** nie dotyczy.

### Scena 9 — Vera, Oslo, wieczór (dawna S8) · ok. 1,5 min

- **Muzyka:** NIE. `U04 L30`: brak muzyki ma być „najgłośniejszą rzeczą”.
- **Czego unikać:** tematu Very — ona wie, widz jeszcze nie; muzyka by to zdradziła.
- **Prompt EN:** nie dotyczy.

### Wstawka T−7 — wiadomości (dawna W-7) · ok. 1 min

- **Muzyka:** NIE jako muzyka filmowa; **TAK — krótki dżingiel telewizyjny, diegetyczny (rozstrzygnięte, ECHO-166 Q11 B).** Źródła: `U04 L27` „Diegetic — kilka kanałów naraz, dźwięki się nakładają, chaos.”; `BW7` „brak muzyki scenariuszowej”.
- **Opis dżingla:** 3–4 s, z telewizora, neutralny serwis informacyjny **innego nadawcy** („kanał B”: miękkie elektryczne pianino, trzy nuty syntezatora, pad), **bez melodii przypominającej znane dżingle**.
- **Dlaczego osobny plik, a nie ten sam co w T−10:** T−7 to „kilka kanałów naraz”. Dwa różne dżingle (kanał A z T−10 i kanał B) nałożone z przesunięciem ok. 1–1,5 s i różną barwą „telewizora” dają słyszalnie dwa źródła; ten sam motyw dwa razy brzmiałby jak echo jednego kanału. Kanał A wraca rozpoznawalnie z T−10 (ciągłość: „ten sam serwis, ale już nie sam”).
- **Montaż:** oba dżingle pod nakładającą się mową kanałów, każdy z innym filtrem telewizora; bez tematu filmowego.
- **Plik:** `media/muzyka/E01/E01_M_wstawkaT7_dzingiel_TV_v1.mp3` (4,0 s) + `E01_M_wstawkaT10_dzingiel_TV_v1.mp3`.
- **Prompt EN (użyty):**
  > Short diegetic TV news channel ident, 4 seconds, heard from a television set. A different channel from another broadcaster: neutral information-service sting with soft electric piano and a light synth pluck figure of three notes, a gentle pad underneath, ending cleanly with short decay. Original and generic, not resembling any famous news theme. Professional, slightly brisk, no drama, no alarm, no drums, no vocals, no voice-over, no spoken words.

### Scena 10 — zdrada (dawny blok P3) · ok. 5 min

- **Muzyka:** TAK — **zatwierdzone (ECHO-166 Q07 A)**, fortepian (Q08 A), tylko na korytarzu. Źródło: `U04 L28` „Vera odkrywa zdradę: muzyka wygasa w momencie odkrycia. Cisza po cięciu do mieszkania.”
- **Motyw:** TM-02 w.3.
- **Charakter i emocja:** pewność kobiety u szczytu kariery, potem kamienna twarz; motyw zaczyna się, łamie i gaśnie.
- **Instrumentarium:** fortepian solo.
- **Tempo:** ok. 54 BPM, z wahaniem.
- **Tonacja / barwa:** a-moll, ciemniej.
- **Kształt:** wejście pod koniec przenikania ze wstawki T−7 (PD-10); fraza raz pełna (Vera idzie z teczką); przy drugiej frazie — w chwili, gdy Vera widzi przez szparę (ok. 4 s patrzenia) — fraza urywa się przed ostatnią nutą; zostaje niski dźwięk, gaśnie do końca ujęcia korytarza; od cięcia do mieszkania cisza (PD-24). Reszta sceny (kuchnia, „Wiem o Kaśce.”, pakowanie) bez muzyki.
- **Poziom:** korytarz bez dialogu — do −14 dBFS, ale propozycja: −18 dBFS (smutniej, mniej).
- **Długość:** **40 s**.
- **Czego unikać:** dramatycznego akcentu na odkrycie (żadnego uderzenia, żadnego smyczka) — muzyka po prostu znika.
- **Prompt EN (użyty):**
  > Instrumental chamber underscore, 40 seconds. Solo acoustic piano, close and dry, short room reverb. The same simple five-note motif in A minor (A, C, E, D, C), sadder and slower, about 54 BPM, hesitant. Structure: 0-4 s quiet entry; the motif is played once in full with long pauses; then it starts a second time and stops before the last note, broken off, unresolved; a single low sustained note remains and fades out completely by 36 s; 36-40 s silence. Very quiet, no crescendo, no strings, no orchestra, no percussion, no synths. No vocals, no humming, no spoken words.

### Scena 11 — wideokonferencja, Aga (dawna S7) · ok. 3 min

- **Muzyka:** NIE. `U04 L29` brak; „Cisza na połączeniu.”
- **Czego unikać:** muzyki pod „Ktoś to zaprojektował.” i dłonią na szybie.
- **Prompt EN:** nie dotyczy.

### Scena 12 — salon Marty (dawna S9) · ok. 3 min

- **Muzyka:** NIE. `U04 L33` brak; telewizor jako dźwięk diegetyczny (mowa programu), cisza między Martą a Karoliną.
- **Prompt EN:** nie dotyczy.

### Wstawka T−5 — wiadomości (dawna W-5) · ok. 1 min

- **Muzyka:** NIE. `U04 L31` „bez jingle”; „Cisza w studiu po tym zdaniu.” (CS-14); sygnał i poczta głosowa telefonu Karoliny.
- **Prompt EN:** nie dotyczy.

### Scena 13 — kradzież badań (dawny blok P4) · ok. 3,5 min

- **Muzyka:** TAK — **zatwierdzone (ECHO-166 Q07 A)**, fortepian (Q08 A), ledwie słyszalna. Źródła: `U04 L32` „muzyka wchodzi gdy rozumie co widzi, wygasa gdy zamyka laptopa”; `U04 L49` „prawie nie istnieje”.
- **Motyw:** TM-02 w.4.
- **Charakter i emocja:** odrętwienie. „Jej twarz — nic. Absolutnie nic.”
- **Instrumentarium:** fortepian, pojedyncze nuty, pedał.
- **Tempo:** ok. 48 BPM, bardzo daleko od siebie.
- **Tonacja / barwa:** a-moll, zimna.
- **Kształt:** wejście nie na przenikaniu z T−5, tylko gdy Vera rozumie, że to jej wyniki (PD-14); ostatnia nuta frazy nie pada; wygaszenie na „Zamyka laptopa.” — potem cisza CS-20 (ok. 4 s) i deszcz. „Moje.”, laboratorium nocne i „Adam.” bez muzyki.
- **Poziom:** pod brakiem dialogu −20…−24 dBFS (ma być „prawie nie”).
- **Długość:** **35 s**.
- **Czego unikać:** „złowrogiego” tematu narodzin Adama — muzyka gaśnie przed decyzją Very.
- **Prompt EN (użyty):**
  > Instrumental underscore, 35 seconds, almost nonexistent. Solo acoustic piano, very quiet, soft sustain pedal, close and dry. Isolated single notes taken from the same five-note motif in A minor (A ... C ... E ... D), very far apart, about 48 BPM, with long silences between them; the last note of the motif never comes. Cold, numb, barely audible. The final note fades to silence by 32 s, then silence. No chords, no strings, no orchestra, no percussion, no synths. No vocals, no humming, no spoken words.

### Scena 14 — pokój Karoliny (dawna S10) · ok. 2,5 min

- **Muzyka:** NIE. Scenariusz: „Cisza. Bez muzyki.” (MU-04); cisze CS-07…CS-10.
- **Czego unikać:** czegokolwiek pod swetrem — to jest najcichsza scena odcinka.
- **Prompt EN:** nie dotyczy.

### Scena 15 — PSE, puste krzesła (dawna S11) · ok. 3,5 min

- **Muzyka:** NIE. `U04 L35` brak; hum głośniejszy, bo nie ma głosów (FD-07). Na końcu ewentualny most beepu EKG do sceny 16 (PD-18, Q5).
- **Prompt EN:** nie dotyczy.

### Scena 16 — OIT, Paweł (dawna S12) · ok. 5 min

- **Muzyka:** TAK — **beep monitora + bardzo ciche smyczki (rozstrzygnięte, ECHO-166 Q09 B)**. Źródło: `U04 L36` „Bardzo cicha — smyczki na tle … Muzyka wygasa zanim scena się kończy.” (beat `BS12 L17` „Brak muzyki.” opisuje klip — muzyka tylko w montażu, FD-09).
- **Motyw:** TM-03 jako faktura (MU-05): bez melodii, bez pulsu, bez narastania. Beep monitora pozostaje metrum sceny i jest nienaruszony.
- **Charakter i emocja:** wstrzymany oddech w sali nocą; „Obie wiedzą.” Muzyka nie komentuje, jest na granicy słyszalności.
- **Instrumentarium:** altówki i wiolonczele z tłumikami, jeden długi akord w wąskim, nisko-średnim zakresie.
- **Poziom:** pełna głośność tej sceny (100%) = szczyt **ok. −30 dBFS** (ok. 16 dB ciszej niż „pełna” w scenach 2 i 5); pod dialogiem wg ECHO-165 stale 50% (−6 dB) = szczyt ok. −36 dBFS. Ma być ciszej niż beep monitora.
- **Kształt (oś sceny jeszcze nie istnieje — scenariusz: ok. 5 min):**
  - wejście z ciszy na pierwszym kadrze (Paweł, monitor; bez dialogu) — 100%; rampa do 50% kończy się na starcie „Przepraszam, że zawsze mówiłem…”;
  - pod całym dialogiem stale 50% (także w pauzie „Cisza. Monitor bije.” i „po dłuższej chwili”);
  - po ostatniej kwestii („Jestem tu. Nigdzie nie idę.”) powrót do 100% (rampa 0,5 s, ECHO-165), potem **wygaszenie zanim scena się kończy**: smyczki znikają całkowicie co najmniej 5–8 s przed cięciem; „Aga ściska jego rękę… Monitor bije. Bije. Bije.” — **sam beep**, bez muzyki, aż do cięcia na wstawkę T−1 (tam cisza, CS-15).
  - Wersja robocza ma ok. 65 s brzmienia; scena jest dłuższa — w montażu faktura przedłużona pętlą odcinka plateau (ok. 12–63 s pliku) z przenikaniem 4 s (brak melodii i pulsu, więc szew niesłyszalny), dopasowana do zmierzonej osi sceny.
- **Długość pliku:** 72,0 s (brzmienie ok. 2–67 s, potem cisza).
- **Czego unikać:** melodii, crescenda, „wzruszających” zwrotów, wysokich skrzypiec; muzyka nie może zagłuszyć ani zastąpić beepu; nic pod ostatnim „Bije.”
- **Prompt EN (użyty; zamówione 90 s, wycięta cisza z początku i końca):**
  > Instrumental, 90 seconds. Extremely quiet sustained string texture, violas and cellos only, one long held chord in a narrow low-middle range, played very softly with mutes, no melody, no rhythm, no pulse, no swells, no crescendo, cold and still, like a held breath in a hospital room at night. Structure: 0-4 s very slow entry from silence; 4-80 s the same soft held texture, unchanging, with only slow natural bow changes; 80-86 s even fade out to complete silence; 86-90 s silence. No percussion, no piano, no synths, no choir, no vocals, no humming, no spoken words.

### Wstawka T−1 — premier (dawna W-1) · ok. 45 s

- **Muzyka:** NIE. `U04 L38` brak; cisza w studiu po słowach premiera (CS-15), potem twarde cięcie na Zero Day.
- **Prompt EN:** nie dotyczy.

### Scena 17 — korytarz, świt (dawna S13) · ok. 2 min

- **Muzyka:** NIE. `U04 L37` brak; „Cisza.” Start po milknięciu beepu (PD-19, Q6).
- **Prompt EN:** nie dotyczy.

### Scena 18 — Zero Day (dawna S14) · ok. 4 min

- **Muzyka:** TAK wg scenariusza (rząd 1): „Muzyka: narasta od zera. Smyczki, cisza, smyczki.” **Zakończenie rozstrzygnięte (ECHO-166 Q10 A, A07 Q3 / RD-04):** muzyka gaśnie, **dwa ostatnie kadry w ciszy** (`U03 L113`: wygasa po pierwszym z trzech ostatnich kadrów). **TM-04 (motyw główny) poza E01** — nie wchodzi przed czernią. Rozbieżność RD-06 (`U04 L8` „Zero Day to cisza z sygnałami alarmowymi” vs scenariusz) — bez zmian, obowiązuje scenariusz (rząd 1): TM-03, dwa wejścia smyczków z ciszą pomiędzy.
- **Motyw:** TM-03 ZERO DAY (faktura bez melodii). TM-04 — nieużywany w E01 (ECHO-166 Q10 A).
- **Charakter i emocja:** nie komentuje, towarzyszy; mechanicznie, zimno.
- **Instrumentarium:** sekcja smyczkowa, długie równe dźwięki w wąskim ambitusie; bez perkusji, syntezatorów, chóru.
- **Tempo:** brak pulsu.
- **Tonacja / barwa:** ciemna, klaster bez funkcji harmonicznej.
- **Kształt (punkty źródłowe; osi sceny w ms jeszcze nie ma, BD-04):** start „od zera” przy mapie świata razem z pierwszym sygnałem syreny (PD-21); narastanie liniowe ok. 40 s (`U04 L39`) z jedną przerwą ciszy (scenariusz: „smyczki, cisza, smyczki”; w wersji roboczej 16–19 s); wygaszenie mechaniczne przy „Powrót do Marty” (`U04 L39`); „Sala bez pytań. Cisza zamiast pytań.” (CS-16) — muzyka już nie gra; koniec: wygaszenie najpóźniej na pierwszym z trzech ostatnich kadrów, dwa ostatnie kadry w ciszy (ECHO-166 Q10 A); czerń ≥ 3 s ciszy (CS-17).
- **Poziom:** bez dialogu, ale pod syrenami: od 0 do −16 dBFS szczyt na plateau; pod kwestią rzecznika WHO muzyki już nie ma.
- **Długość:** TM-03 **55 s** (narastanie ok. 40 s + wygaszenie). (TM-04 8 s — wygenerowany wcześniej do porównania, **nieużywany w E01**.)
- **Czego unikać:** melodii, pulsu perkusyjnego, „epickiego” crescenda, chóru; w TM-04 — rozwinięcia tematu.
- **Prompt EN TM-03 (użyty):**
  > Instrumental string texture for a montage of a global catastrophe, 55 seconds. String section only (violins, violas, cellos, double basses), long sustained bowed notes in a narrow pitch range, no melody, no chord changes, no rhythm, no pulse. Cold, mechanical, neutral: it accompanies and does not comment. Structure: 0-16 s starts from complete silence with a very slow, even, linear swell of one sustained string cluster; 16-19 s the strings stop, near silence; 19-42 s the strings re-enter from nothing and grow linearly and mechanically, adding lower octaves, to a dense but not loud plateau; 42-55 s an even, mechanical fade to silence, no final chord, no resolution. No percussion, no synths, no choir, no vocals, no spoken words.
- **Prompt EN TM-04 (użyty; plik `E01_M_scena18_TM04_motyw_glowny_v1` — NIEUŻYWANY W E01, ECHO-166 Q10 A; zostaje jako szkic na później):**
  > Instrumental main title motif, 8 seconds. Solo acoustic piano with a very soft, high sustained string note underneath. A short phrase of about four to five seconds in A minor that only hints at a theme (A, C, E, then rising to G, left open): a promise, not a development. Then about three seconds of natural decay into silence. Calm, cold, unresolved. No drums, no percussion, no vocals, no spoken words.
- **Uwaga:** TM-04 nie ma opisu w źródłach (BD-08) — fraza A–C–E–G to **propozycja** wyprowadzona z TM-02 (ta sama tonacja, początek tej samej frazy, ale „otwarta” w górę).

### Scena 19 — statek widmo (dawna S15) · ok. 1,5 min

- **Muzyka:** NIE. Scenariusz: „Reżysersko: bez muzyki. Tylko morze, wiatr i metal.”; „Cisza trzyma się dłużej, niż jest wygodnie.” (MU-04, CS-18, CS-19).
- **Czego unikać:** jakiegokolwiek tła muzycznego, dronów, „grozy” w muzyce.
- **Prompt EN:** nie dotyczy.

---

## 4. DO DECYZJI WŁAŚCICIELA (zbiorczo)

| Nr | Pytanie | Warianty | Propozycja domyślna (użyta w wersjach roboczych) |
|---|---|---|---|
| A07-Q1 | Reguła audio: muzyka tylko w montażu? Diegetyczna (kawiarnia w scenie 2, dżingle T−10/T−7)? | A dwie warstwy bez muzyki diegetycznej; B jak A + diegetyczna; C muzyka z modelu wideo | A + dżingle diegetyczne. **Dżingle T−10/T−7: ROZSTRZYGNIĘTE — ECHO-166 Q11 B** (dokładane w montażu, z telewizora). Kawiarnia w scenie 2 — nie (TM-01 wystarcza) |
| A07-Q1 / RD-05 | Bloki przeszłości (sceny 5, 7, 10, 13): `U04` „delikatna” vs beaty „Brak muzyki” | tak (TM-02 w montażu) / nie | **ROZSTRZYGNIĘTE — ECHO-166 Q07 A:** tak, TM-02 w 4 wariantach |
| A07-Q2 / RD-03 | Scena 16 (OIT): smyczki bardzo cicho czy sam beep | A smyczki / B sam beep / C inne | **ROZSTRZYGNIĘTE — ECHO-166 Q09 B:** beep + bardzo ciche smyczki (wersja robocza `E01_M_scena16_TM03_smyczki_OIT_v1`) |
| A07-Q3 / RD-04 | Koniec muzyki w Zero Day (scena 18) | A motyw główny 4–5 s / B urwany smyczek / C dwa ostatnie kadry w ciszy | **ROZSTRZYGNIĘTE — ECHO-166 Q10 A:** muzyka gaśnie, dwa ostatnie kadry w ciszy; TM-04 poza E01 (plik nieużywany) |
| RD-06 | Zero Day: muzyka czy „cisza z sygnałami” | scenariusz (smyczki) / `U04 L8` (cisza) | scenariusz (rząd 1) |
| M-1 | Instrument TM-02 | fortepian / skrzypce solo | **ROZSTRZYGNIĘTE — ECHO-166 Q08 A:** fortepian |
| M-2 | Czołówka (scena 0) | bez zmian / TM-04 / nuta pod ADAM | bez zmian |
| M-3 | Interpretacja poziomów −24/−14 dB | szczyt dBFS (tu) / względem dialogu (A07 PM-01) | szczyt dBFS |
| M-4 | **Licencja: plan Creator wyklucza film i TV** (sek. 5) | zmiana planu na Enterprise / inne źródło muzyki (Q8: biblioteka, kompozytor) / używać wersji tylko jako szkiców referencyjnych | **ECHO-166 Q12: na razie ElevenLabs**; licencja **do rozwiązania przed publikacją** — sek. 5.1 |

---

## 5. ElevenLabs Music — dokumentacja i licencja (sprawdzone 2026-12-07)

**API** (https://elevenlabs.io/docs/api-reference/music/compose):
- `POST https://api.elevenlabs.io/v1/music`, body JSON; cytat: „Compose a song from a prompt or a composition plan.”
- `prompt` (tekst) albo `composition_plan` (wykluczają się); `music_length_ms` — „Must be between 3000ms and 600000ms.”; `force_instrumental` — „If true, guarantees that the generated song will be instrumental.” (tylko z `prompt`); `seed` tylko z `composition_plan`.
- Format: parametr zapytania `output_format` (np. `mp3_44100_192`); odpowiedź = plik audio.
- Strona możliwości (https://elevenlabs.io/docs/overview/capabilities/music): „available for paid subscribers”; „Generated music has a minimum duration of 3 seconds and a maximum duration of 5 minutes.”
- Cena API (https://elevenlabs.io/pricing/api): Music „$0.15” „Price per minute”; plany samoobsługowe „deduct credits at a plan-specific rate”.

**Licencja** (https://elevenlabs.io/music-terms, „Last updated: 09 October 2026”):
- §4.1: „You may use Output in accordance with the Media Rights for your plan”.
- Exhibit A, plan Creator, Media Rights: **„All online and offline commercial use permitted, except film, TV, radio, and Studio Games”**.
- §4.8(d): „Media Rights” obejmują „the right to synchronize Output in timed relation to audiovisual content”.
- Creator: streaming dozwolony, API w planie, atrybucja niewymagana; zakaz tworzenia bibliotek muzycznych (§4.2) i odsprzedaży modelu (§4.3).
- Enterprise: „All online and offline commercial use permitted” (bez wyłączeń).
- §2.2: „you retain any and all rights in and to your Input and Output”.

**Wniosek (do decyzji, nie rozstrzygam):** odcinek anime ZERO to najpewniej „film” lub „TV” w rozumieniu Exhibit A — **na planie Creator użycie tej muzyki w odcinku jest wyłączone.** Wersje robocze nadają się jako szkic/referencja dla kompozytora lub biblioteki (A07 Q8). Czy publikacja wyłącznie online (np. serwis wideo) jest „film/TV” — warunki tego nie definiują (§4.8 nie definiuje „film”, „TV”) — **niepotwierdzone**; wymaga pytania do dostawcy lub prawnika (`C04_prawa_i_licencje.md`).

### 5.1 RYZYKO LICENCJI — do rozwiązania przed publikacją (ECHO-166 Q12)

| Pole | Treść |
|---|---|
| Decyzja | ECHO-166 Q12, cytat właściciela: „na razie używamy ElevenLabs, później będziemy się tym martwić.” |
| Ryzyko | Muzyka E01 (wszystkie pliki `media/muzyka/E01/`, także dżingle TV i smyczki sceny 16) pochodzi z ElevenLabs Music na planie **Creator**. Warunki (https://elevenlabs.io/music-terms, „Last updated: 09 October 2026”), Exhibit A, plan Creator, Media Rights: **„All online and offline commercial use permitted, except film, TV, radio, and Studio Games”**. §4.8(d): Media Rights obejmują „the right to synchronize Output in timed relation to audiovisual content”. §4.1: „You may use Output in accordance with the Media Rights for your plan”. Enterprise: „All online and offline commercial use permitted”. |
| Skutek | Odcinek anime to najpewniej „film” lub „TV” → na planie Creator synchronizacja tej muzyki z odcinkiem jest wyłączona. Czy publikacja wyłącznie online jest „film/TV” — warunki nie definiują (**niepotwierdzone**). |
| Status | **OTWARTE.** Do czasu rozwiązania pliki są wersjami roboczymi do montażu i odsłuchu wewnętrznego. **Przed publikacją odcinka obowiązkowy powrót do tematu** (ECHO-166). |
| Możliwe rozwiązania (do decyzji wtedy) | A zmiana planu na Enterprise (przed publikacją; sprawdzić, czy obejmuje wcześniej wygenerowane pliki); B zastąpienie muzyki kompozycją/biblioteką z licencją na synchronizację (wersje robocze jako referencja); C pisemne potwierdzenie dostawcy, że publikacja online nie jest „film/TV” |
| Rejestr ryzyk | Osobny rejestr ryzyk/budżetu projektu **nie istnieje** (szukano w `autobot/` i `docs/produkcja/`: „ryzyk”, „licencj”; `C04_prawa_i_licencje.md` i plik budżetu nie zostały utworzone) — ryzyko zapisane tutaj; przy założeniu rejestru przenieść ten wpis. |

---

## 6. Wygenerowane wersje robocze

Generator: ElevenLabs Music (API `POST /v1/music`, `force_instrumental: true`, `output_format=mp3_44100_192`, model domyślny API). Prompty: sek. 3 i pliki `.json` obok każdego mp3. W promptach nie ma nazw utworów ani wykonawców.

### 6.1 Kredyty

| Pomiar (`GET /v1/user/subscription`, pole `character_count`) | Wartość |
|---|---|
| Przed (plan Creator, limit okresu 124 928) | 32 814 |
| Po teście 10 s | 32 952 → **138 kredytów / 10 s = ok. 13,8 kredytu za sekundę** |
| Po całości | 44 335 |
| **Zużyte łącznie** | **11 521** (838 s wygenerowanego audio; limit zlecenia 25 000 — nieprzekroczony) |
| Koszt w USD (szacunek) | ok. 2,0–2,5 USD: 22 USD/mies. planu Creator × 11 521 / 124 928 = 2,03 USD; przy 100 000 kredytów za 22 USD = 2,53 USD; cennik API 0,15 USD/min × 13,97 min = 2,10 USD |

Licznik konta aktualizuje się z opóźnieniem kilku minut; kredyty per plik w `.json` to szacunek (długość × 13,75 kr/s), suma zgadza się z pomiarem (11 522 vs 11 521). Jedno żądanie (TM-04) dostało 429 „system_busy” i zostało powtórzone (bez opłaty za odrzucone).

### 6.2 Pliki i kontrola

Kontrola: długość (ffprobe), głośność i szczyt prawdziwy (ebur128), koniec pliku (ostatni dźwięk > −60 dBFS i poziom przed nim — naturalne wybrzmienie, nie ucięcie), wokal/mowa (`force_instrumental` „guarantees … instrumental” wg dokumentacji + heurystyka: modulacja obwiedni pasma 300–3400 Hz w zakresie sylab 3–6 Hz; dialog sceny 2 = 0,25), tonacja (dominujące klasy wysokości z widma).

| Plik | Scena | Długość | Szczyt (dBTP) | Koniec | Modulacja 3–6 Hz | Dominujące dźwięki | Uwagi |
|---|---|---|---|---|---|---|---|
| `E01_M_scena02_TM01_terazniejszosc_v1.mp3` | 2 | 84,0 s | −1,3 | wybrzmiewa do 80,0 s, potem cisza | 0,14 | D, A, F# (D-dur) | **zalecana** — zgodna z promptem; użyta w podglądzie |
| `E01_M_scena02_TM01_terazniejszosc_v2.mp3` | 2 | 84,0 s | −1,3 | do 78,1 s | 0,19 | B♭, F, D (B-dur) | inna tonacja niż w prompcie |
| `E01_M_scena05_TM02w1_przeszlosc_v1.mp3` | 5 | 134,1 s | −1,3 | do 128,3 s | 0,13 | B♭, F, D | **poza a-moll**; pauza ok. 60–68 s (trafia w wejście do gabinetu, 60 s), wygasa od ok. 120 s |
| `E01_M_scena05_TM02w1_przeszlosc_v1_amoll.mp3` | 5 | 134,1 s | −1,3 | do ok. 128 s | 0,14 | C, G, E (C-dur/a-moll) | **zalecana**: v1 transponowana o +2 półtony (bez kredytów) dla ciągłości TM-02; użyta w podglądzie |
| `E01_M_scena05_TM02w1_przeszlosc_v2.mp3` | 5 | 134,1 s | −1,3 | do 131,3 s | 0,13 | B♭, F, G | poza a-moll |
| `E01_M_scena05_TM02w1_przeszlosc_v3.mp3` | 5 | 134,1 s | −1,2 | do 129,7 s | 0,13 | C#, B, B♭ (rozmyte) | próba korekty tonacji — nieudana |
| `E01_M_scena07_TM02w2_przeszlosc_v1.mp3` | 7 | 60,0 s | −1,3 | do 55,4 s | 0,11 | A, D, E | poza a-moll |
| `E01_M_scena07_TM02w2_przeszlosc_v2.mp3` | 7 | 60,0 s | −1,3 | do 55,6 s | 0,13 | E, C, A (a-moll) | **zalecana** |
| `E01_M_scena10_TM02w3_przeszlosc_v1.mp3` | 10 | 40,1 s | −2,2 | do 38,1 s | 0,14 | A, E, C (a-moll) | od ok. 27 s cichnie (−37 → −57 dBFS) — „gaśnie w chwili odkrycia”; obniżona o 1 dB (oryginał −0,9 dBTP) |
| `E01_M_scena13_TM02w4_przeszlosc_v1.mp3` | 13 | 35,1 s | −1,3 | do 33,7 s | 0,08 | E, A, G (a-moll) | rzadkie dźwięki, zgodnie z „prawie nie istnieje” |
| `E01_M_scena18_TM03_zero_day_v1.mp3` | 18 | 55,0 s | −1,3 | do 51,3 s | 0,24 | A (91%) | **nie trzyma kształtu z promptu:** 0–6 s cisza, od ok. 8 s stałe plateau (bez liniowego narastania i bez przerwy 16–19 s), wygaszenie 48–51 s. Propozycja: narastanie 40 s i przerwę „smyczki, cisza, smyczki” zrobić automatyką głośności w montażu (to i tak „mechaniczne”, MU-03) |
| `E01_M_scena18_TM04_motyw_glowny_v1.mp3` | 18 | 8,1 s | −1,3 | do 5,7 s, potem cisza | 0,01 | C, A, E (a-moll) | 4–5 s motywu + ogon; wariant A z Q3 — **NIEUŻYWANY W E01** (ECHO-166 Q10 A) |
| `test/E01_M_test_10s.mp3` | — | 10,1 s | −2,7 | do ok. 9,3 s | 0,14 | — | test kosztu; nie do filmu |

Wszystkie pliki: szczyt < −1 dBFS; koniec bez ucięcia (wybrzmienie i cisza); żadnych oznak mowy/wokalu w heurystyce (najwyżej TM-03 — 0,24, efekt powolnych „oddechów” smyczków, nie sylab). Odsłuch właściciela rozstrzyga.

**Ciągłość TM-02 — ustalenie.** Generator nie trzyma zadanej tonacji ani dokładnej frazy w długich utworach (w.1: trzy próby, żadna w a-moll; w.2: jedna z dwóch). Zestaw zalecany (w.1 `_v1_amoll`, w.2 `_v2`, w.3 `_v1`, w.4 `_v1`) jest spójny tonacyjnie (a-moll/C-dur), ale **ta sama fraza A–C–E–D–C nie jest gwarantowana** — to szkice charakteru, nie motyw do odcinka. Docelowo: jeden motyw nagrany/napisany raz i aranżowany w 4 wariantach (kompozytor albo plan kompozycji z tym samym ziarnem — do decyzji, A07 Q8).

### 6.3 Podglądy (obraz bez zmian, `-c:v copy`)

| Plik | Muzyka | Poziomy | Pomiar wyniku |
|---|---|---|---|
| `media/muzyka/E01/podglad/E01_SCENA02_z_muzyka_podglad.mp4` (81,0 s, 9,2 MB) | TM-01 v1, przycięta do 81,04 s | szczyt muzyki −14 dBFS w 0–17,5 s i od 73,1 s; −24 dBFS w 19,5–71,1 s (rampy 2 s); fade in 2 s, fade out 79,0–81,0 s | muzyka pod dialogiem −36,7 LUFS (dialog sceny −27,0 LUFS); całość −27,6 LUFS, szczyt −7,8 dBTP |
| `media/muzyka/E01/podglad/E01_SCENA05_z_muzyka_podglad.mp4` (134,0 s, 14,0 MB) | TM-02 w.1 `_v1_amoll` | −14 dBFS w 0–3,5 s i od 124 s; −24 dBFS w 5,5–122 s; fade in 2 s, fade out 132–134 s | muzyka pod dialogiem −38,1 LUFS (scena −20,9 LUFS); całość −22,2 LUFS, szczyt −2,8 dBTP |

**Podglądy v2 — zasada ECHO-165** (v1 zostają do porównania; skrypt `miks_muzyka_pod_scene.py`, pomiary w `…_podglad_v2.json` obok plików):

| Plik | Kwestie (pierwsza start → ostatnia koniec) | Obwiednia muzyki | Pomiar wyniku |
|---|---|---|---|
| `media/muzyka/E01/podglad/E01_SCENA02_z_muzyka_podglad_v2.mp4` (81,0 s, 9,2 MB), TM-01 v1 | 19,785 s (Karolina „Skąd ty…”) → 70,641 s (Karolina „Kawa po wykładzie.”); źródło: `narzedzia/zloz_audio_scena1_pod_wideo_v10.py` + JSON v10, korelacja klipów (z atempo/filtrem jak w v10) w pliku sceny | fade in 0–2 s; 100% do 19,285; rampa 19,285–19,785; 50% do 70,641; rampa 70,641–71,141; 100%; fade out 79,04–81,04 | wzmocnienie odczytane z pliku: −12,72 / −18,75 / −12,72 dB (różnica 6,03 dB); muzyka S-LUFS (mediana): przed −28,9, środek −32,5 (ta sama przy 100%: −26,5 → 6,0 dB), po −32,8 (utwór od ok. 75,5 s sam wybrzmiewa); dialog przesunięcie 0 próbek; całość −27,0 LUFS, −7,5 dBTP |
| `media/muzyka/E01/podglad/E01_SCENA05_z_muzyka_podglad_v2.mp4` (134,0 s, 14,0 MB), TM-02 w.1 `_v1_amoll` | 6,005 s (Vera, E01-P1-001) → 120,225 s (Dąbrowski „zaczynamy spokojnie”, E01-P1-013); źródło: `media/blokP1/montaz/S5_audio_podglad.json`, korelacja w pliku sceny (+5 ms względem JSON) | fade in 0–2 s; 100% do 5,505; rampa 5,505–6,005; 50% do 120,225; rampa 120,225–120,725; 100%; fade out 132,0–134,0; **doklejka:** fraza otwierająca tego samego utworu (od 1,0 s pliku, start z ciszy, nuta 1,25 s) wstawiona od 120,5 s sceny — fraza wchodzi 120,75 s, sumowana z wybrzmieniem oryginału (bez szwu, bez kredytów) | wzmocnienie: −12,78 / −18,74 / −12,71 dB (różnice 5,96 i 6,03 dB); S-LUFS: przed −28,1 (tylko 3,5 s), środek −36,0 (przy 100%: −29,9 → 6,1 dB), po −30,5; dialog przesunięcie 0 próbek (korelacja 0,97); całość −23,1 LUFS, −2,3 dBTP |

**Podglądy — zasada ECHO-173 (50/30/50; ECHO-165 100/50/100 zastąpione ECHO-173 50/30/50).** Stare wersje zostają. Czasy kwestii, pliki muzyki i pełna głośność sceny — z dotychczasowych `.json` (sc. 2 v2, sc. 3 v1, sc. 6 v1); rampy 0,5 s. Pomiary z gotowych plików (regresja: podgląd − ścieżka sceny vs plik muzyki, w trzech oknach) w `.json` obok podglądów. Sceny 5 tu nie ma (ponowny miks po skróceniu pauz — osobne zlecenie).

| Plik | Pełna (dB wzgl. pliku muzyki) | Wzmocnienie odczytane przed / środek / po (dB wzgl. pliku) | To samo względem pełnej (cel −6,0 / −10,5 / −6,0) | Dialog | Całość |
|---|---|---|---|---|---|
| `media/muzyka/E01/podglad/E01_SCENA02_z_muzyka_podglad_v3.mp4` (81,0 s, 9,2 MB), TM-01 v1; kwestie 19,785 → 70,641 s | −12,7 | −18,72 / −23,23 / −18,73 | −6,02 / −10,53 / −6,03 | 0 próbek (korelacja 0,94) | −28,2 LUFS, −7,8 dBTP |
| `media/muzyka/E01/podglad/E01_SCENA03_z_muzyka_podglad_v2.mp4` (62,5 s, 8,5 MB), TM-01 `_v1`; kwestie 12,051 → 51,877 s | −14,8 | −20,81 / −25,33 / −20,81 | −6,01 / −10,53 / −6,01 | 0 próbek (korelacja 0,94) | −31,0 LUFS, −9,6 dBTP |
| `media/muzyka/E01/podglad/E01_SCENA06_z_muzyka_podglad_v2.mp3` (73,7 s, 3,0 MB, mp3 320k), `S6_audio_podglad_v2` + TM-01 `_v1_CS05`; kwestie 5,491 → 57,230 s; CS-05 wewnątrz dialogu → 30% | −13,9 | −19,90 / −24,40 / −19,90 | −6,00 / −10,50 / −6,00 | 0 próbek (korelacja 0,95) | −29,6 LUFS, −8,1 dBTP |

S-LUFS (mediana okien 3 s) tej samej muzyki przy pełnej vs w środku: 10,5 dB we wszystkich trzech scenach. Sprostowanie do uwagi o scenie 6 v1 (niżej): przyczyną −0,27 dB nie był filtr dolnoprzepustowy, tylko koder LAME przy 192 kb/s, który ściszał cały miks (dialog też: współczynnik ścieżki sceny 0,970 = −0,27 dB; test na sinusie: 192k −0,30 dB, 320k 0,00 dB). Skrypt koduje teraz scenę bez obrazu w mp3 320k (`--mp3-kbps`); v2 sceny 6 trafia w nastawę co do 0,01 dB.

Uwagi v2: (1) v1 miały ścieżkę przesuniętą o ok. +5 ms (219/239 próbek) względem pliku sceny — v2 są na zero. (2) Różnica „przed/środek/po” w S-LUFS zależy też od treści utworu; dokładną różnicę 6 dB potwierdza porównanie tej samej muzyki przy 100% i 50% oraz regresja (podgląd − ścieżka sceny vs plik muzyki). (3) Zintegrowana głośność sceny 5 z muzyką (−23,1) jest niższa niż bez (−21,1) przez bramkowanie względne EBU R128 (muzyka „podnosi” ciche bloki); RMS rośnie (−28,3 → −27,6 dBFS). (4) Śmiech Karoliny 73,48 s (scena 2) leży w części 100% — to efekt, nie kwestia.

Uwaga do sceny 5 (v1): w użytej wersji muzyka wygasa już ok. 120 s, więc końcówka sceny (Vera siada, 123–134 s) jest prawie bez muzyki — przy decyzji „tak” lepiej dołożyć jedną frazę pod 123–134 s albo wybrać inną wersję. Pliki scen finalnych nie były zmieniane.

### 6.4 Paczka

`media/muzyka/E01/E01_muzyka_wersje_robocze.zip` — wszystkie mp3 (z testem), pliki `.json` i ten opis (aktualizacja ECHO-166: dołączone pliki z sek. 6.5; aktualizacja ECHO-171: muzyka scen 3 i 6 z sek. 6.6 i ich podglądy v1; aktualizacja ECHO-174: muzyka scen 4 i 1 z sek. 6.7, skrypt edycji sceny 1 i podglądy `E01_SCENA04/01_z_muzyka_podglad_v1`).

### 6.5 Wersje robocze wg ECHO-166 (scena 16, dżingle T−10 i T−7)

Generator jak wyżej (`POST /v1/music`, `force_instrumental: true`, `mp3_44100_192`). Limit zlecenia: 3 000 kredytów.

| Pomiar (`GET /v1/user/subscription`, `character_count`) | Wartość |
|---|---|
| Przed | 44 335 |
| Po (pomiar po kilku minutach, bez zmian) | 45 683 |
| **Zużyte** | **1 348** (98 s zamówionego audio: 90 + 4 + 4; ok. 13,76 kr/s; limit 3 000 — nieprzekroczony) |

| Plik | Scena | Długość | Szczyt (dBFS) | LUFS | Koniec | Modulacja 3–6 Hz | Uwagi |
|---|---|---|---|---|---|---|---|
| `E01_M_scena16_TM03_smyczki_OIT_v1.mp3` | 16 | 72,0 s | −6,5 | −22,1 | brzmienie ok. 2–67 s, wygaszenie 63–67 s, potem cisza (−86…−89 dBFS) | 0,05 | zamówione 90 s; generator dał 10 s ciszy na początku i ciszę po ok. 76 s — wycięto 0–9 s i ogon po 81 s (bez zmiany poziomu). Bez melodii i pulsu; lekki stopień głośności ok. 24 s (ok. +8 dB) zamiast idealnie równego plateau — do wyrównania automatyką w montażu. Poziom w miksie: ok. −30 dBFS szczytu (sek. 3, scena 16) |
| `E01_M_wstawkaT10_dzingiel_TV_v1.mp3` | T−10 | 4,0 s | −1,5 | −10,0 | wybrzmienie 2,7–4,0 s, wygaszenie 3,6–4,0 s | 0,00 | generator dał 6,1 s (słyszalne do ok. 4,5 s) — przycięte do 4,0 s z wygaszeniem 0,4 s w miejscu ok. −40 dBFS. „Kanał A” |
| `E01_M_wstawkaT7_dzingiel_TV_v1.mp3` | T−7 | 4,0 s | −1,7 | −13,4 | wybrzmienie do ok. 3,3 s, potem cisza | 0,09 | bez obróbki. „Kanał B”, w montażu nakładany na kanał A |

Kontrola: długość (ffprobe), szczyt i głośność (ebur128) — wszystkie szczyty < −1 dBFS; koniec bez ucięcia (obwiednia RMS); wokal/mowa — `force_instrumental` + heurystyka modulacji pasma mowy 3–6 Hz (dialog = ok. 0,25; tu 0,00–0,09) → brak oznak wokalu. Prompty: sek. 3 (scena 16, T−10, T−7) i pliki `.json`. Odsłuch właściciela rozstrzyga.

### 6.6 Sceny 3, 4 i 6 wg ECHO-171 / ECHO-172 (TM-01)

Generator: `POST /v1/music`, `model_id: music_v1`, **`composition_plan`** (sekcje z czasami, `respect_sections_durations: true`, wszystkie sekcje bez tekstu — `lines: []`; wokal wykluczony w stylach negatywnych), `mp3_44100_192`. Plan zamiast samego promptu — próba lepszego trzymania kształtu (poprzednio generator go nie trzymał).

| Pomiar (`GET /v1/user/subscription`, `character_count`) | Wartość |
|---|---|
| Przed | 45 683 |
| Po scenie 3 (66 s) | 46 591 → **908** |
| Po scenie 6 (77 s) | 47 650 → **1 059** |
| **Zużyte łącznie** | **1 967** (143 s; ok. 13,76 kr/s; limit 3 000, po ECHO-172 4 500 — nieprzekroczony). Scena 4: 0 (zablokowane) |

| Plik | Scena | Długość | Szczyt (dBTP) | LUFS | Koniec | Mod. 3–6 Hz | Tonacja (zmierzona) | Kształt vs plan |
|---|---|---|---|---|---|---|---|---|
| `E01_M_scena03_TM01_poranek_PSE_v1.mp3` | 3 | 66,0 s | −1,1 | −13,7 | akord 59,8 s, wybrzmienie do 64,3 s, potem cisza (−89 dBFS) | 0,12 | D, A, F# — **D-dur** (0,93), okno 30–45 s A-dur (dominanta) | **nie trzyma:** sekcja „pod dialogiem” 12–52 s nie jest ciszej (RMS −16 → −13 dBFS, lekkie narastanie); lift i koniec ok. Poziom pod dialogiem robi obwiednia 50% |
| `E01_M_scena06_TM01_popoludnie_telefon_v1.mp3` | 6 | 77,0 s | −1,3 | −14,4 | wybrzmienie 72–75,7 s, cisza | 0,11 | D, F#, B — **D-dur** (0,86) we wszystkich oknach 15 s | **nie trzyma:** równy takt co 3,44 s przez cały utwór; „Held stillness” zignorowane — **akcent 41,98 s w CS-05** |
| `E01_M_scena06_TM01_popoludnie_telefon_v1_CS05.mp3` (**zalecana**) | 6 | 77,0 s | −1,5 | −14,8 | j.w. | 0,11 | D-dur; wstawka G, D, B (G-dur = IV) | lokalna edycja v1 (0 kredytów): spektralne zamrożenie akordu z wybrzmienia 40,4–41,8 s wstawione 41,75–45,15 s (przenikanie 0,3 s); w CS-05 **0 onsetów**, RMS −19…−23 dBFS; reszta pliku identyczna (korelacja 1,0, przesunięcie 0). Powrót D-dur 45,28 s = start „I co? Przypomina?” |

Kontrola: szczyt i LUFS (ebur128), koniec (obwiednia 0,1 s, ostatni dźwięk > −60 dBFS), wokal (sekcje bez tekstu + heurystyka modulacji pasma mowy 3–6 Hz; dialog = 0,25, tu 0,11–0,12 → brak oznak), tonacja (chroma + profil Krumhansla, całość i okna 15 s), akcenty (spectral flux, próg mediana + 3σ). Wszystkie szczyty < −1 dBFS; scena 3 ma tylko 0,1 dB zapasu (−1,1).

**Podglądy (zasada ECHO-165; skrypt `miks_muzyka_pod_scene.py` — dodana obsługa sceny bez obrazu → mp3):**

| Plik | Kwestie | 100% | Wzmocnienie odczytane (przed / środek / po) | Dialog | Całość |
|---|---|---|---|---|---|
| `podglad/E01_SCENA03_z_muzyka_podglad_v1.mp4` (62,2 s, 8,5 MB; obraz = gotowy film sceny 3, `-c:v copy`) | 12,051 → 51,877 s | −14,8 dB | −14,82 / −20,84 / −14,81 → **6,02 / 6,03 dB**; S-LUFS ta sama muzyka 100% vs 50%: 6,1 dB | przesunięcie 0 próbek (korelacja 0,85) | −28,9 LUFS, −9,3 dBTP |
| `podglad/E01_SCENA06_z_muzyka_podglad_v1.mp3` (73,7 s, 1,8 MB; `S6_audio_podglad_v2` + `_v1_CS05`) | 5,491 → 57,230 s | −13,9 dB | −14,17 / −20,19 / −14,17 → **6,02 / 6,02 dB**; S-LUFS: 6,0 dB | przesunięcie 0 próbek (korelacja 0,88) | −28,4 LUFS, −8,2 dBTP |

Uwaga: w scenie 6 wzmocnienie odczytane jest o 0,27 dB niższe od nastawy (−14,17 vs −13,9) we wszystkich trzech oknach jednakowo — najpewniej filtr dolnoprzepustowy kodera mp3 w regresji; różnica 100/50 bez zmian (6,02 dB).

**Scena 4 — zablokowane.** Opis i plan kompozycji gotowe (sek. 3), kwestie zmierzone (6,52 → 66,45 s). Wywołanie generowania zostało odrzucone przez zabezpieczenie sesji (prawdopodobny powód: rozszerzenie o scenę 4 to odczyt orkiestratora ECHO-172, a nie potwierdzenie właściciela w tej sesji) — nie obchodzono; 0 kredytów. Do wykonania po potwierdzeniu: 76 s ≈ 1 046 kredytów (łącznie ok. 3 013 ≤ 4 500). **Wykonane po ECHO-174 — sek. 6.7 (1 045 kredytów).**

### 6.7 Sceny 4 i 1 wg ECHO-174 (Q19 A: muzyka do wszystkich scen)

Generator jak w sek. 6.6 (`POST /v1/music`, `model_id: music_v1`, `composition_plan`, `respect_sections_durations: true`, sekcje bez tekstu, `mp3_44100_192`). Limit zlecenia: **2 000 kredytów łącznie**. Po jednej generacji na scenę; druga generacja sceny 1 nie mieściła się w limicie (1 705 + ok. 660), więc wada v1 sceny 1 poprawiona lokalnie (0 kredytów).

| Pomiar (`GET /v1/user/subscription`, `character_count`) | Wartość |
|---|---|
| Przed | 47 650 |
| Po scenie 4 (76 s) | 48 695 → **1 045** |
| Po scenie 1 (48 s) | 49 355 → **660** |
| **Zużyte łącznie** | **1 705** (124 s; ok. 13,75 kr/s; limit 2 000 — nieprzekroczony) |

| Plik | Scena | Długość | Szczyt (dBTP) | LUFS | Koniec | Mod. 3–6 Hz | Tonacja (zmierzona) | Akcenty / kształt |
|---|---|---|---|---|---|---|---|---|
| `E01_M_scena04_TM01_szpital_Aga_v1.mp3` (**zalecana**) | 4 | 76,0 s | −1,3 | −14,8 | akord końcowy, wybrzmienie do 75,2 s, potem cisza (−89 dBFS) | 0,24 (*) | A, D, G, F# — **D-dur** (0,88) we wszystkich oknach 15 s; ciągłość TM-01 ze scenami 2, 3, 6 | równy, gęsty takt gitary/pianina przez cały utwór; sekcja „Ward” niewyraźnie rzadsza (generator znów nie trzyma dynamiki) — poziom pod dialogiem robi obwiednia 30%. W scenie 4 brak zapisanych cisz CS |
| `E01_M_scena01_TM03_BSL4_v1.mp3` | 1 | 48,0 s | −3,1 | −13,6 | **ucięty** (ostatnie 250 ms −19 dBFS) | 0,26 | G (53%), G#, D, B♭ — g-moll (0,74) zamiast zadanego A | 0–39 s zgodnie z planem: trzymana kwinta G–D (0–18 s), dochodzi B♭ (18–30 s), Es (30–36 s), **0 onsetów**; potem spadek 36–41 s i **nowy materiał z akcentami 40,2–47,5 s — w CS-04** (41,5–44,5 s). Niezalecana |
| `E01_M_scena01_TM03_BSL4_v1_CS04.mp3` (**zalecana**) | 1 | 48,0 s | −1,9 | −16,5 | wygaszenie 43–47 s, cisza cyfrowa 47–48 s | 0,18 | **A** (75%), E, C — a-moll (0,74); od 33 s zamrożona faktura A z bliskimi alikwotami (zimne dudnienie) | lokalna edycja v1: 0–32 s oryginał; od 32,0 s spektralne zamrożenie faktury z 30,8–33,2 s (przenikanie 32,0–33,0 s, przed szeptem); wygaszenie 43–47 s; transpozycja +2 półtony (rubberband) G → A dla ciągłości z TM-03 sceny 18 (A); −1,5 dB. **0 onsetów w całym pliku**, w tym w 22,3–24,0 (szelesty, CS-02), 31,5–37,5 (szept, CS-03), 41,5–44,5 (CS-04); RMS 0,25 s w 30–38 s −15,7…−22,3 dBFS, bez skoku na przenikaniu. Skrypt: `media/muzyka/E01/edycja_scena01_CS04.py` |

(*) Modulacja pasma mowy 0,24 jest bliska wartości dialogu (0,25) — gęste szarpnięcia gitary/pianina dają energię 3–6 Hz. Dodatkowy test (drganie wysokości w oknach 0,35 s o stałej wysokości > 8 centów — śpiew ma vibrato, mowa nie ma stałej wysokości): scena 4 — 0,04, instrumentalne sceny 3 i 6 — 0,03; klip mowy E01-S04-001 — 0 okien o stałej wysokości. **Brak oznak wokalu;** odsłuch właściciela rozstrzyga.

Kontrola jak w sek. 6.6: szczyt i LUFS (ebur128), koniec (obwiednia 0,1 s, ostatni dźwięk > −60 dBFS, ostatnie 250 ms), wokal (sekcje bez tekstu + modulacja 3–6 Hz + test vibrato), tonacja (chroma + profil Krumhansla, okna 15 s; w scenie 1 także szczyty widma co 3 s), akcenty (spectral flux, próg mediana + 3σ).

**Podglądy (zasada ECHO-173: 50/30/50, rampy 0,5 s; skrypt `miks_muzyka_pod_scene.py` z parametrami poziomów; obraz = gotowy film sceny, `-c:v copy` — skrót MD5 strumienia wideo identyczny z plikiem sceny):**

| Plik | Kwestie | Pełna | Wzmocnienie odczytane z gotowego pliku względem pełnej (przed / środek / po) | Muzyka S-LUFS (przed / środek / po) | Dialog | Całość |
|---|---|---|---|---|---|---|
| `podglad/E01_SCENA04_z_muzyka_podglad_v1.mp4` (72,5 s, 7,0 MB), muzyka `_v1` | 6,52 → 66,45 s (Paweł E01-S04-001 → Aga E01-S04-011; korelacja klipów ρ 0,998 / 0,988) | −13,6 dB (muzyka przy pełnej ok. −28,4 LUFS jak sceny 3 i 6) | **−6,01 / −10,52 / −6,02 dB** (odchyłki −0,01 / −0,02 / −0,02) | −37,9 / −38,5 (ta sama muzyka przy pełnej −28,0 → 10,5 dB) / −33,7 | przesunięcie 0 próbek (korelacja 0,97) | −25,4 LUFS, −3,5 dBTP |
| `podglad/E01_SCENA01_z_muzyka_podglad_v1.mp4` (44,5 s, 5,1 MB), muzyka `_v1_CS04` | jedyna kwestia: szept 33,70 → 34,86 s (obwiednia 10 ms pliku sceny; poza szeptem i szelestami plik sceny to cyfrowa cisza) | −29,5 dB (muzyka przy pełnej ok. −46 LUFS — ok. 18 dB ciszej niż sceny 2–6) | **−6,01 / −10,57 / −6,01 dB** (odchyłki −0,01 / −0,07 / −0,01) | −52,1 / −53,9 (orientacyjnie, okna 3 s o środku w szepcie) / −51,6 | przesunięcie 0 próbek (korelacja 0,9998) | −25,5 LUFS, −9,4 dBTP |

Uwagi: (1) Scena 1 miksowana nakładką `podglad/miks_krotka_kwestia.py` — skrypt główny bez zmian, podmieniona tylko funkcja pomiaru S-LUFS, bo kwestia (1,16 s) jest krótsza niż okno 3 s; wiążący jest pomiar regresją dokładnie w oknie szeptu. (2) Szelesty karteczki (22,50–23,72 s) zostają czytelne: powyżej 500 Hz szelest 22–26 dB nad muzyką (zmierzone w podglądzie: podgląd − ścieżka sceny). (3) Czy faktura w scenie 1 ma zostać (ECHO-174 dopuszcza sprostowanie „scena 1 w ciszy”) — rozstrzyga odsłuch właściciela; wariant bez muzyki = gotowy film sceny bez zmian. Pliki scen finalnych nie były zmieniane.
