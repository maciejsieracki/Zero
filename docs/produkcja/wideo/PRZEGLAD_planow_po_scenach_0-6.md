# E01 — Przegląd planów i kart ujęć po produkcji scen 0–6 i wstawki T−10

Temat: ZERO-E01-UJECIA-014 (runda 1), 2026-12-07. Wyzwalacz: polecenie właściciela w pauzie ECHO-201: „zaktualizuj
wszystkie rzeczy w planach i w scenopisach, tak żeby następne wersje gładko przechodziły”. Koszt 0: nic nie generowano,
żadnych płatnych wywołań.

## 1. Kolejność i dwie najbliższe sekwencje

- Film (`NUMERACJA_SCEN_E01.md`, `E01_ADAM_czesci_v3.json`): 0, 1, 2, 3, T−10, 4, 5, 6. Wszystkie gotowe.
- Następne pozycje w filmie (bloki przeszłości liczą się jako sceny — ECHO-123; „następna” = następna pozycja w filmie,
  łącznie ze wstawkami — ECHO-157) [N5 oceny]:
  - **scena 7 (dawny P2)** — analiza `ANALIZA_gotowosci_scena7_P2.md`;
  - **scena 8 (dawna 6, PSE, T−9)** — analiza `ANALIZA_gotowosci_scena8_PSE_Ares.md`.
- Między 6, 7 i 8 nie ma wstawki. Wstawka T−7 stoi po scenie 9.
- **Scena 3 (osobno):** jest gotowa, ale planowane jest ponowienie z pełną salą (`ANALIZA_pelna_sala_scena3.md`, wariant
  pełny ok. 5,21 USD + rezerwa). Czeka na akceptację planszy `media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg`
  [ECHO-201]. Według `AUDYT_czasow_dialogow_E01.md` sek. 4 klipy S2-B i S2-J trzeba generować po **7 s**, a nie po 6 s,
  co daje +2 s i ok. +0,14 USD. Karty sceny 3 tu nie zmieniałem (scena gotowa, poza zakresem).

## 2. Lekcje ze scen 0–6 i T−10 wpisane do kart (sek. A0.1 każdej karty)

| Lekcja | Źródło |
|---|---|
| Obrazy przez API GPT; płatne tylko wideo, za zgodą z kwotą | ECHO-141, ECHO-201 |
| Kolejność: audio → pomiar → oś → klatki (Operator → Evaluator → Final Control, jedna runda) → plansza z werdyktami → „tak” → wideo | ECHO-153, ECHO-155, ECHO-164 Q02, ECHO-187; FINAL_CONTROL_S6 pkt 4 |
| Okna ust z pomiaru (−35 dBFS); dźwięk w klatce otwarcia ust; zwalniamy obraz ≤ 30 %, głosu nie przyspieszamy | ECHO-153, ECHO-180 |
| Odpowiedź ≤ 1 s; akcji bez dialogu nie skracamy | ECHO-172, ECHO-176 |
| Liczba rekwizytów stała i podana wprost | ECHO-182 |
| Strony w układzie kadru; telefon ekranem do policzka | DECYZJE_ORKIESTRATORA_klatki_S6 pkt 3–4 |
| Brak ukłonów | ECHO-190 |
| Mowa −20,5 LUFS, ≤ −1 dBTP, bez limitera; tło −6 dB, klawiatura −12 dB | ECHO-185, ECHO-188, ECHO-199 |
| Muzyka w każdej scenie, 50/30/50, −18,8 / −23,2 dB; najpierw biblioteka | ECHO-169, ECHO-171 Q18 B, ECHO-173, ECHO-174, ECHO-179, ECHO-184 |
| Skróty fonetycznie (WHO = „wu-ha-o”) | ECHO-189 |
| TV: pasek znika na cięciu; ujęcie wstępne ≤ ok. 3 s; dżingiel bez rampy | ECHO-193, ECHO-194, ECHO-195 |
| PSE: pełna sala, jeden telebim, jeden telefon przy prawym monitorze, sala nie w lustrze, drzwi szklane zamknięte | ECHO-160, ECHO-167, ECHO-170; DECYZJE_ORK pkt 2, 5, 7, 9; OCENA_klatek_S6 |
| Bloki przeszłości: napisy EN „WARSAW. 29 / 15 YEARS AGO”, „OSLO. 12 YEARS AGO”; epoka w poleceniach | ECHO-150 pkt 2, ECHO-151, ECHO-152 |
| Napis czasu „T−N” na początku sceny (nagłówek scenariusza) | decyzja 2026-12-06 (`DECYZJE_karty_ujec.md`); nota produkcyjna scenariusza (ECHO-107) |
| Zmiany kanonu ECHO-111 jeszcze niewdrożone w audio i kartach (7A, 8A, 9A, 2A/10A, 6C) | ECHO-111 |
| Kwestie złymi głosami (Q25) | `AUDYT_czasow_dialogow_E01.md` sek. 3 |

## 3. Co zmieniono w kartach (wszystkie 16 niegotowych)

W każdej karcie przed sek. 0 dodano sek. **A0** z trzema częściami:
- A0.1: zasady ogólne jak w sek. 2, plus bloki TV, PSE albo przeszłości;
- A0.2: zmiany właściwe tej karcie;
- A0.3: tylko w scenach 7 i 8, okna mowy z pomiaru.

Poprawki w treści kart mają ślad `[ECHO-xxx]`. W 16 planach `docs/produkcja/ujecia/UJ08…UJ23` dodano jednolinijkową
notę „obowiązuje karta…, sek. A0”.

| Karta (scena w filmie) | Zmiany właściwe (A0.2 i poprawki w treści) | Ślad |
|---|---|---|
| `KARTY_UJEC_P2` (7) | napis „WARSAW. 29 YEARS AGO” (także w tabeli sek. 0); okna mowy z pomiaru (A0.3); P2-006 brak audio; pauza P2-014 0,27 s; mała Aga (głos, język, zgoda); ucięte końcówki; tempo; ciągłość ze sceną 5; głos Dąbrowskiego; muzyka 60 s; „CUT do Sceny 6” = scena 8 | ECHO-152, -180, -172, -176, -173; Q25; B-128 |
| `KARTY_UJEC_scena6` (8) | S06-006 bez „Z Piotrem też.” (UJ9-10 z notą); ciągłość ze sceną 6 (strój, telefony, stanowisko); jeden telefon stacjonarny przy prawym monitorze (poprawka w sek. 1); pełna sala i wolne miejsca (poprawka w sek. 2); telefon ścienny na pełnej sali; okna z pomiaru (A0.3); tempo; prawe ucho; błędy generatora; tło i muzyka; T−9 (tytuł) | ECHO-111 8A, -160, -167, -170, -180, -185, -171; DECYZJE_ORK |
| `KARTY_UJEC_wstawka_T7` | pasek T02 „…BARDZO WYSOKA…” (66 zn., czytanie 0,5–4,90 s; poprawka w UJ10-02); każdy pasek tylko na swoim ujęciu; dżingiel z biblioteki; telefon Karoliny | ECHO-111 7A, -194, -166, -193, -182 |
| `KARTY_UJEC_P3` (10) | napis „WARSAW. 15 YEARS AGO” (także w tabeli); 4 kwestie Q25; okna wg audytu; język K14–K25; TM-02 w.3 | ECHO-152, -180; Q25; B-123 |
| `KARTY_UJEC_scena7` (11) | S07-005 WHO = „wu-ha-o”, do ponownego nagrania; S07-002 Q25; okna; bez ukłonu | ECHO-189, -180, -190; Q25 |
| `KARTY_UJEC_scena8` (9) | liczba wydruków; zdjęcie z dziećmi; odbicie w szybie; Vera jak w scenie 1; muzyka TAK | ECHO-182, -155, -171; B-012 |
| `KARTY_UJEC_scena9` (12) | pasek TE01 „…BARDZO WYSOKA.” (także w tabeli sek. 0); S09-005 i S09-008 Q25; okna; tempo; talerz i widelec | ECHO-111 7A, -194, -180, -172, -182; Q25 |
| `KARTY_UJEC_wstawka_T5` | W05-001 „stuprocentowej” → nagrać „bardzo wysoka” (nota w UJ14-02; okna i cięcie do przeliczenia); UJ14-01 ≤ 3 s; bez ukłonu; telefon Karoliny; muzyka | ECHO-111 7A, -195, -190, -182, -171 |
| `KARTY_UJEC_P4` (13) | napis „OSLO. 12 YEARS AGO” (także w UJ15-01); okna; język „Moje.”; TM-02 w.4 | ECHO-151, -152, -180 |
| `KARTY_UJEC_scena10` (14) | okno S10-001; telefon Karoliny; muzyka TAK wbrew „Cisza. Bez muzyki.” (rozstrzygnięte Q18 B, sek. 6) | ECHO-180, -182, -171 |
| `KARTY_UJEC_scena11` (15) | sala: zajęte wszystkie biurka poza dwoma (poprawki w sek. 2 i UJ18-01); okna; tempo; drzwi | ECHO-160, -167, -180, -172; B-143 |
| `KARTY_UJEC_scena12` (16) | napis **T−1** zamiast T−2 (tabela sek. 0); S12-005 Q25; okna; muzyka TM-03 OIT | ECHO-111 2A, -166 Q09, -180; Q25 |
| `KARTY_UJEC_wstawka_T1` | prezenterka jak w T−10; liczba kartek (kartka premiera = 1); UJ21-01 ok. 3 s (propozycja); bez ukłonów; muzyka | ECHO-187, -182, -195, -190, -171 |
| `KARTY_UJEC_scena13` (17) | czas akcji **T0** zamiast „T minus 1 dzień” (tytuł); okna; tempo | ECHO-111 2A, 10A; -180, -172 |
| `KARTY_UJEC_scena14` (18) | **UJ22-13: cięcie zamiast 2 s czerni** (sek. 0, UJ22-12, UJ22-13, tabela kosztów); sala ok. 80 % pusta (wyjątek); rzeczniczka: bez ukłonu, 1 kartka; język S14-001; napis ESA tylko na UJ22-08; muzyka; napis T0 (pytanie) | ECHO-111 9A, 6C; -175 pkt 1, -190, -182, -189, -194, -166 Q10, -174 |
| `KARTY_UJEC_scena15` (19) | wyjątek ciszy do decyzji przy produkcji; poza A0.1 **przejrzano, bez zmian** | ECHO-171, -174 |

Treści scenariusza i dialogów nie zmieniałem. Tam, gdzie karta różniła się od scenariusza po ECHO-111, karta dostała
odnośnik do scenariusza.

## 4. Pliki poza moją allowlistą, które są nieaktualne (do innego tematu)

- `docs/produkcja/audio/MUZYKA_E01_opis_scen.md`, tabela pozycji: „NIE” dla scen 8, 9, 11, 12, 14, 15, 17 i wstawek T−5,
  T−1 sprzeczne z Q18 B (ECHO-171). W kartach dopisano „przy sprzeczności obowiązuje ECHO”.
- `docs/produkcja/audio/E01_elevenlabs_kwestie.txt`:
  - S06-006 bez „Z Piotrem też.”;
  - W05-001 ze „stuprocentowej”;
  - S07-005 z „WHO” literowo.
  To źródło nagrań do poprawy przed dograniem.
- `docs/produkcja/REJESTR_BLEDOW_E01.md`: brak wpisów dla lekcji ECHO-182, -189, -190, -194, -195. Rejestr prowadzi inny
  agent, więc go nie edytowałem.

## 5. Pytania do właściciela (propozycje)

1. Scena 7: start klatek od laboratorium i kuchni bez Agi; mała Aga (wizerunek, głos, język) osobno. Szczegóły:
   `ANALIZA_gotowosci_scena7_P2.md` sek. 8.
2. Scena 8: akceptacja planszy pełnej sali i dodanie telefonu ściennego przez GPT. Szczegóły:
   `ANALIZA_gotowosci_scena8_PSE_Ares.md` sek. 8.
3. (Przeniesione do sek. 6 — nie są pytaniami, N3 oceny.)
4. Napisy czasu: scenariusz ma nagłówek T−N w każdej scenie teraźniejszości. Potwierdzić powtarzanie tego samego napisu
   w kolejnych scenach: „T−9” w scenach 4, 6 i 8 oraz „T0” w scenach 17 i 18.
5. (Przeniesione do sek. 6 — rozstrzygnięte przez Q18 B.)
6. Scena 15: biurka R-19 i R-22, które zajmują Agnieszka i Ela, są albo tymi samymi co „dwa puste miejsca”, albo innymi.
   W drugim przypadku nie mogą być widoczne w UJ18-01.
7. Scena 3: ponowienie pełnej sali po akceptacji planszy, z klipami S2-B i S2-J po 7 s.

## 6. Rzeczy już rozstrzygnięte (informacyjnie, nie pytania) [N3 oceny `OCENA_UJECIA-014_przeglad_planow.md`]

- **Audio dwóch najbliższych sekwencji (sceny 7 i 8):** zgoda ECHO-202 — audio tak, wideo i grafika (zdjęcia) wstrzymane
  do odwołania (grafika po odnowieniu limitu GPT, ECHO-201). Obejmuje S06-006 z „Z Piotrem też.” (ECHO-111 8A) i
  ewentualne powtórki ucięć. Listy nagrań z szacunkiem kredytów: `ANALIZA_gotowosci_scena7_P2.md` sek. 9 (B ok. 178 kr.,
  B + C ok. 616 kr.) i `ANALIZA_gotowosci_scena8_PSE_Ares.md` sek. 9 (A ok. 56 kr., A + B + C ok. 174 kr.); 1 próba,
  przelicznik ok. 0,5 kredytu/znak z `media/wstawkaT10/audio/WHO_T10_koszt_log.json`.
- **Kwestie złymi głosami (P2-006, P3-003, P3-004, P3-015, P3-022, S07-002, S09-005, S09-008, S12-005):** sprawa Q25 —
  nagranie dopiero po odpowiedzi na Q25 (ECHO-201, ECHO-202). Nie jest to nowe pytanie.
- **S07-005 „wu-ha-o” (scena 11):** wymowa rozstrzygnięta w ECHO-189; ponowne nagranie przy produkcji sceny 11.
- **W05-001 „bardzo wysoka” (wstawka T−5):** tekst rozstrzygnięty w ECHO-111 7A; nagranie przy produkcji wstawki T−5.
- **Muzyka w scenie 14:** Q18 B (ECHO-171) wprost wymienia scenę 14 wśród scen z muzyką, ECHO-174 to potwierdza —
  muzyka TAK; jeśli ma zostać „Cisza. Bez muzyki.” ze scenariusza, wystarczy sprostowanie jednym zdaniem.

## 7. Runda 2 (poprawki wg `OCENA_UJECIA-014_przeglad_planow.md`, PASS-WITH-NOTES)

- N1: „Epoka w poleceniach” w P2, P3, P4 — bez sprzeczności (błędne przykłady z innych epok).
- N2: muzyka sceny 8 — jeden plik `E01_M_scena06_TM01_popoludnie_telefon_v1_CS05.mp3` w karcie i analizie; 30 % od S06-001 (ECHO-173).
- N3: pytania rozstrzygnięte przeniesione do sek. 6; ECHO-202 dopisane w kartach P2, scena6 i w obu analizach.
- N4: stare zapisy czerni UJ22-13 w `KARTY_UJEC_scena14` oznaczone jako nieaktualne [ECHO-111 9A].
- N5: źródło numeracji (ECHO-123) i „następnej” pozycji (ECHO-157) rozdzielone.
- N6: pauza S06-006 2,94–3,60 s, kryterium pauzy dopisane w analizie sceny 8.
- N7: format „T0” i „T+8” bez znaku minus (scena13, scena15).
- N8: A0.1 „Muzyka” w scena14 i scena15 z dopiskiem o wyjątku z A0.2.
- N9: „dwie dłonie” przy telefonie Karoliny (T−7) oznaczone jako propozycja.
- Dodano sek. 9 obu analiz: lista nagrań do sesji dograń z szacunkiem kredytów.
