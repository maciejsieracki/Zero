# OCENA Evaluatora — ZERO-E01-UJECIA-014, runda 1 (przegląd planów i analiza 2 scen)

Data: 2026-12-07. Oceniany commit: `8f4bd0d`. Rola: niezależny Evaluator (adwokat diabła). Koszt 0: tylko odczyt plików
i lokalny pomiar audio (`ffmpeg`), bez płatnych wywołań.

**Werdykt: PASS-WITH-NOTES.** Nie znaleziono zmiany kanonu ani dialogów bez źródła w ECHO, nie naruszono allowlisty.
Wszystkie twierdzenia sprawdzone pomiarem są prawdziwe. Do poprawy jest 9 uwag (N1–N9). N1–N4 mają wpływ na produkcję,
N5–N9 są redakcyjne.

## 1. Kolejność filmu: czy „dwie najbliższe” to sceny 7 i 8

- `NUMERACJA_SCEN_E01.md` podaje kolejność: 0, 1, 2, 3, T−10, 4, 5, 6, **7 (blok P2)**, **8 (dawna 6, T−9)**, 9, T−7…
  Między 6, 7 i 8 nie ma wstawki. Zasada ECHO-157 brzmi: „następna” = następna pozycja w filmie, łącznie ze wstawkami.
  Wniosek: wybór jest **poprawny**.
- `ujecia/UJ09_scena6.md` i `wideo/KARTY_UJEC_scena6.md` mają dawny numer 6, czyli **nową scenę 8** (wiersz „8 | 6 | … |
  `KARTY_UJEC_scena6.md` | `UJ9-…`”). Gotowa nowa scena 6 to dawna scena 5 (`KARTY_UJEC_scena5.md`, UJ7). Edycja UJ09
  i `KARTY_UJEC_scena6.md` jest więc **dozwolona**. Operator poprawnie zaznaczył w tytule karty „[w filmie: scena 8]”.

## 2. Allowlista (git diff 8f4bd0d~1 8f4bd0d)

Zmieniono 35 plików:
- 16 kart `KARTY_UJEC_{P2,P3,P4,scena6…15,wstawka_T1,T5,T7}`;
- 16 planów `ujecia/UJ08…UJ23`, każdy z jednolinijkową notą;
- 3 nowe pliki: dwie analizy i przegląd.

Kart sekwencji gotowych nie zmieniono: `scena3`, `sceny_2`, `wstawka_T10`, `scena4`, `P1`, `scena5`, a także UJ00–UJ07.
Nie zmieniono też `DECYZJE`, `REJESTR_BLEDOW`, `CHECKLISTY` ani `INSTRUKCJA_*`. Wynik: **OK**.

## 3. Próba zmian w treści kart (14 pozycji)

| # | Zmiana | Źródło sprawdzone | Wynik |
|---|---|---|---|
| 1 | P2: „WARSAW. 29 YEARS AGO” (A0 i tabela sek. 0) | ECHO-152 | OK |
| 2 | P3: „WARSAW. 15 YEARS AGO” | ECHO-152 | OK |
| 3 | P4: „OSLO. 12 YEARS AGO”, 0,5–4,5 s (UJ15-01) | ECHO-151/152 | OK |
| 4 | scena6 (nowa 8): pełna sala, statyści „2–3” nieaktualni | ECHO-160/167/170 | OK |
| 5 | scena6: JEDEN telefon stacjonarny przy PRAWYM monitorze | `DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` pkt 2 (dosłownie) | OK |
| 6 | T−7: pasek T02 „…BARDZO WYSOKA U HOSPITALIZOWANYCH MĘŻCZYZN”, 66 zn., czytanie 0,5–4,90 s | scenariusz L1451; ECHO-111 7A; liczba znaków przeliczona (66, 4,4 s przy 15 zn./s) | OK |
| 7 | scena9 (nowa 12): pasek TE01 „…BARDZO WYSOKA.” | scenariusz L1669; ECHO-111 7A | OK |
| 8 | scena14 (nowa 18): UJ22-13 cięcie zamiast 2 s czerni | scenariusz sc. 18: „Cięcie.” przed Agą w laboratorium, jedyny „Czarny ekran.” na końcu; ECHO-111 9A; L29 | OK (zob. N4) |
| 9 | scena13 (nowa 17): T0 zamiast „T minus 1 dzień” | scenariusz L1951 „T0”; ECHO-111 2A, 10A | OK |
| 10 | scena12 (nowa 16): napis T−1 zamiast T−2 | scenariusz L1876 „T−1”; ECHO-111 2A | OK |
| 11 | Nota UJ9-10: brak „Z Piotrem też.” | scenariusz L1392–1393; ECHO-111 8A; tekst w `E01_elevenlabs_kwestie.txt` (ID E01-S06-006) kończy się na „…kontaktu.” | OK |
| 12 | Nota UJ14-02: „bardzo wysoka” zamiast „stuprocentowej” | scenariusz wstawka T−5 L1720–1721; ECHO-111 7A | OK |
| 13 | scena11 (nowa 15): zajęte wszystkie biurka poza dwoma | scenariusz L1835 „dwa miejsca są puste”; ECHO-160/167 | OK |
| 14 | P2 UJ8-23: wariant „wstaje po kwestii”, okna 1,50–2,71 i 2,98–3,57 | pomiar własny (sek. 4); Q-12 C z karty | OK |

Żadna zmiana nie modyfikuje tekstu scenariusza ani dialogów. Każda rozbieżność karty ze scenariuszem dostała odnośnik
do scenariusza i ECHO.

## 4. Analizy gotowości: pomiary, koszt, twierdzenia

Pomiar własny wykonałem tą samą metodą co Operator: `ffmpeg`, mono 48 kHz, szczyt w ramkach 10 ms, mowa = co najmniej
3 kolejne ramki powyżej −35 dBFS.

| Plik | Operator | Mój pomiar | Zgodność |
|---|---|---|---|
| E01-P2-001 | 0,08–9,95 | 0,08–9,95, plik 10,40 s | tak |
| E01-P2-014 | 0,03–2,10, pauza 1,24–1,51 (0,27 s) | 0,03–2,10, pauza 1,24–1,51 | tak, **pauza 0,27 s potwierdzona** |
| E01-S06-006 | 0,09–4,42, pauza 3,01–3,60 | 0,09–4,42, pauza 2,94–3,60 | mowa tak; pauza różni się o 0,07 s (N6) |
| E01-S06-001 | 0,13–3,60, pauzy 0,67–0,90 i 2,31–2,94 | identycznie | tak |
| E01-P2-017 | 0,03–2,48, pauza 1,27–1,65 | identycznie | tak |
| `031_…` (Tomek „Co?”) | 0,12–0,62 | identycznie | tak |

Twierdzenia:
- **„Brak nagrania P2-006”: prawda.** W repo nie ma pliku `*P2-006*`, a przypisany plik 031 to głos Tomka
  (AUDYT sek. 3).
- **„S06-006 bez «Z Piotrem też.»”: prawda.** Tekst wysłany do generatora go nie zawiera. Mowa trwa 4,33 s i ma jedną
  pauzę między dwoma zdaniami, czyli w pliku są dwa zdania, nie trzy.
- **Koszt: spójny.**
  - Scena 7: suma klipów z tabeli to 172 s (laboratorium 113 + kuchnia 27 + Aga 32), × 0,0675 USD = 11,61 USD
    (7,63 + 1,82 + 2,16). Zapas 20–30 % daje 13,93–15,09 USD.
  - Scena 8: 98 s × 0,0675 USD = 6,615, czyli ok. 6,62 USD. Zapas: 7,94–8,60 USD.
  - Suma mowy w scenie 8 = 15,99 s, sprawdzone.

## 5. Pytania do właściciela

Pytania są zrozumiałe i mają warianty. Część z nich dubluje jednak decyzje już podjęte (N3).

## 6. Zasady ECHO-172/176/184/185/189/190/194/195/199/201 w sek. A0

Wszystkie 16 kart zawiera w A0 ECHO-172, -176, -184, -185, -189, -190, -199 i -201 (sprawdzone skryptem). ECHO-194
i -195 (reguły serwisu TV) są w 5 kartach z telewizją lub konferencją: scena9, scena14, T−1, T−5, T−7. W pozostałych
kartach nie ma ujęć TV, więc ich brak jest uzasadniony. Wynik: **OK**.

## 7. Uwagi do poprawy przez Operatora

- **N1 (P3, ważne):** w A0.1 „Epoka w poleceniach” karta `KARTY_UJEC_P3.md` mówi jednocześnie „scena dzieje się ok.
  15 lat przed teraźniejszością” i „(„about 15 years ago” itp. = błąd)”. To sprzeczność skopiowana z szablonu P1/P2,
  przez którą agent może odrzucić poprawne polecenie. Poprawka: w P3 podać błędne przykłady z innych epok (np. „40 / 29
  years ago”). W P2 i P4 sformułować to ogólnie: „inna epoka niż X lat = błąd”.
- **N2 (scena 8, muzyka):**
  - Nazwy pliku są niespójne: A0.2 karty podaje `E01_M_scena06_TM01_popoludnie_telefon_v1.mp3`, a decyzja 5 analizy
    `…_v1_CS05.mp3`. Wskazać jeden plik.
  - Opis kształtu „do „Ares IV…”, potem 30 % pod dialogiem” jest sprzeczny z ECHO-173. Według niej 30 % obowiązuje od
    pierwszej kwestii sceny, czyli S06-001 w UJ9-02.
- **N3 (pytania dublujące decyzje):**
  - **PRZEGLAD pyt. 5** i A0.2 karty `scena10` pytają o muzykę w scenie 14 („Cisza. Bez muzyki.”). Tymczasem
    ECHO-171 Q18 B wymienia scenę 14 wprost wśród scen z muzyką, a ECHO-174 to potwierdza. Zamienić na informację
    z możliwością sprostowania, nie na otwarte pytanie.
  - **PRZEGLAD pyt. 3 i decyzja 3 analizy sceny 8:** nagranie S06-006 jest już objęte zgodą ECHO-202 (audio dwóch
    najbliższych sekwencji).
  - **S07-005 „wu-ha-o”:** nagranie wynika już z ECHO-189 (przy swojej scenie).
  - **P2-006 i pozostałe kwestie Q25:** czekają na odpowiedź na Q25 (ECHO-201, ECHO-202), więc trzeba je opisać jako
    Q25, a nie jako nowe pytanie.
  - ECHO-202 nie jest cytowane w żadnym z trzech nowych plików. Dopisać.
- **N4 (scena14):** w karcie zostały stare zapisy czerni UJ22-13 w tabeli sek. 0 („UJ22-13, UJ22-17 (czerń) … 2 s
  i 3 s”) i w tabeli ciągłości („UJ22-13 | czerń (montaż)”). Oznaczyć je jako nieaktualne [ECHO-111 9A].
- **N5 (PRZEGLAD sek. 1):** zdanie „ECHO-157: wstawki i bloki przeszłości liczą się jak sceny” ma złe źródło.
  - Bloki liczone jako sceny pochodzą z ECHO-123.
  - ECHO-157 mówi, że „następna” to następna pozycja w filmie, łącznie ze wstawkami.
- **N6 (S06-006):** pauza wewnętrzna wychodzi mi 2,94–3,60 s, a nie 3,01–3,60. Na okno nie ma to wpływu, ale trzeba
  ujednolicić z AUDYT albo podać kryterium pauzy.
- **N7 (scena13, scena14):** szablon A0.1 „Napis czasu” opisuje „T0” jako „litera T, znak minus U+2212, liczba”.
  W „T0” nie ma minusa. Poprawka redakcyjna.
- **N8 (scena15 = nowa 19):** A0.1 mówi „muzyka w miksie każdej sceny”, a A0.2 „wyjątek ciszy do rozstrzygnięcia”.
  Dopisać w A0.1 „poza wyjątkiem z A0.2”.
- **N9 (T−7, T−5, scena10):** reguła „liczba widocznych dłoni = 2” przy telefonie Karoliny nie wynika z ECHO-182 (ta
  decyzja dotyczy liczby kartek). Oznaczyć jako PROPOZYCJĘ, a nie jako decyzję.
