# KANON_WDROZENIE_RAPORT — wdrożenie zmian ECHO-050..058 i ECHO-060 w scenariuszach E01 i E02

- **ID tematu:** ZERO-KANON-002-wdrozenie-zmian-w-scenariuszach
- **Data:** 2026-12-05
- **Rola / runda:** Operator, runda 3 z 3 (ECHO-042, Sonnet 5.5); runda 2 wdrożyła decyzję właściciela ECHO-076 (E-1-2 = A: wycofanie nowej linii nekrologu w E01) i poprawiła E-1-1 (liczba linii E01 w mapie przesunięć); runda 3 poprawia wyłącznie P-2-1 (kosmetyka: numer linii prologu T+9 = nowe L53, stare L54, w sek. 4 i 8); scenariusze i MANIFEST bez zmian w rundzie 3
- **Wyzwalacz:** ECHO-070 (G1 wyłączona tylko dla tego tematu; kopia przed zmianą wg G4)
- **GOAL:** Zmiany z decyzji ECHO-050..058 i ECHO-060 są wdrożone w `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` i `scenariusze/ZERO_mini_serial_E02_EWA_rev.md` (z kopią przed zmianą w `scenariusze/_kopie_przed_ECHO-070/`, zaktualizowanym MANIFEST i raportem `docs/produkcja/kanon/KANON_WDROZENIE_RAPORT.md` do przeglądu właściciela), bez zmian ubocznych i bez ruszania E03.
- **Wejście wiążące:** `docs/produkcja/kanon/KANON_ZMIANY_E01_E02.md` (tabela z ZERO-KANON-001; numery linii „stare” w tym raporcie = numery z tej tabeli = stan plików przed zmianą). Żywe pliki (`DECYZJE.md`, `SCENARIUSZE.md`, `REJESTR_TEMATOW.md`) cytowane po identyfikatorach (ECHO-xxx, S-W1..S-W6), bez hashy.
- **Zakres:** edytowane wyłącznie E01 i E02, `MANIFEST.sha256` (tylko wpisy E01 i E02), kopie i ten raport. E03 nietknięty (ECHO-005, G7). Zero poleceń git zmieniających stan, zero sieci, zero sekretów. DEPLOY/PUSH: NIE WYKONANO.

Konwencja identyfikatorów: **W-NNN-k** = k-ta pozycja tabeli „Tabela zmian w scenariuszach” decyzji ECHO-NNN w KANON-001 (kolejność wierszy jak w tabeli). Razem 53 pozycje (zgodnie z tabelą „Podsumowanie” KANON-001).

---

## 1. Wynik zbiorczy

Każda z 53 pozycji tabeli „Tabela zmian w scenariuszach” (KANON-001) ma w sekcji 3 dokładnie jeden status. Rachunek (autorytatywny; Evaluator liczy od zera):

| Status | Liczba | Pozycje |
|---|---|---|
| WDROŻONE w brzmieniu PROPOZYCJI ZMIANY (edycja tekstu, przeniesienie lub usunięcie) | 36 | W-050-1, W-050-2, W-051-1, W-051-6, W-052-1, W-052-4, W-052-5, W-052-6, W-052-7, W-053-1, W-053-2, W-054-1 do W-054-14, W-056-1, W-056-2, W-056-3, W-056-4, W-056-6, W-056-7, W-056-8, W-057-1, W-057-4, W-057-5, W-058-1 |
| WDROŻONE, BRZMIENIE ROBOCZE (tabela podaje sens, brzmienie = BRAK DANYCH) | 5 | W-055-1, W-056-5, W-057-2, W-057-3, W-057-6 |
| WDROŻONE CZĘŚCIOWO (uzasadnione odstępstwo) | 2 | W-052-2 (imię tak, funkcja nie: K8), W-054-16 (zakres dni tak, czas BRAK DANYCH) |
| NAPIS ZOSTAJE bez edycji (zgodnie z PROPOZYCJĄ: rok = BRAK DANYCH) | 4 | W-051-2, W-051-3, W-051-4, W-051-5 |
| SPRAWDZONE BEZ EDYCJI TEKSTU (uzasadnione odstępstwo albo kontrola numeracji) | 2 | W-052-3 (K8), W-054-15 (numeracja briefingów) |
| POMINIĘTE jako DO_DECYZJI | 3 | W-056-9, W-056-10, W-058-2 |
| WYCOFANE decyzją właściciela ECHO-076 (E-1-2 = A; bez edycji tekstu, ujęcie jako WYPEŁNIENIE w pliku sceny) | 1 | W-053-3 |
| **RAZEM** | **53** | 36 + 5 + 2 + 4 + 2 + 3 + 1 = 53 = liczba pozycji tabeli KANON-001 |

Pozycje z edycją tekstu w plikach: 36 + 5 + 2 = **43** (E01: 9 wierszy tabeli, z czego 4 z edycją: W-058-1, W-051-1, W-053-1, W-053-2; E02: 44 wiersze tabeli, z czego 39 z edycją; pominięte 3, bez edycji 6, wycofane 1 — razem 53; 4 + 39 = 43). Liczba hunków diff: E01 = 4, E02 = 32 (sekcja 5).

---

## 2. Kopie przed zmianą i hashe (S-W1, S-W4)

| Plik | SHA-256 przed zmianą (kopia w `_kopie_przed_ECHO-070/` = HEAD = stary MANIFEST) | SHA-256 po zmianie (nowy MANIFEST) |
|---|---|---|
| `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` | `07ebe3047986166d4f1ea070fc3d46d5436cc3e38825e487782216706d27b75f` |
| `scenariusze/ZERO_mini_serial_E02_EWA_rev.md` | `1166c23dd0652dc76607167d9452263f036777a3ec0dbe1f35035c5610b4b093` | `5f54650d87118ab7c25f7a98310949209f22473773863f096181636709770754` |
| `scenariusze/ZERO_mini_serial_E03_ARES_rev.md` | `24315de717144266667f843d43a6d74ce2ca19e54f0832db7731427b3512e5a8` | bez zmiany (ten sam) |

- Kopie: `scenariusze/_kopie_przed_ECHO-070/ZERO_mini_serial_E01_ADAM_rev.md` i `..._E02_EWA_rev.md` wykonane **na początku pracy** (`cp -p`), przed jakąkolwiek edycją; hashe kopii = hashe starego MANIFEST (sprawdzone przed edycją: `sha256sum -c scenariusze/MANIFEST.sha256` z katalogu `scenariusze/`).
- `MANIFEST.sha256`: zmienione wyłącznie wiersze E01 i E02 (wiersz E03 bajt w bajt jak wcześniej). `cd scenariusze && sha256sum -c MANIFEST.sha256` → E01: OK, E02: OK, E03: OK.
- E03: `cmp` z wersją z HEAD (`git show HEAD:...`) → identyczny.
- Format E01/E02: UTF-8, LF, bez CR, jak w oryginałach. Zakończenie pliku jak w oryginale: E01 kończy się znakiem nowej linii (`wc -l` = liczba linii); E02 **nie** kończy się znakiem nowej linii ani w kopii, ani po zmianie (ostatnia linia bez `\n`, więc `wc -l` = liczba linii − 1; sekcja 6 podaje obie wartości).
- Runda 2: po wycofaniu linii nekrologu (W-053-3, ECHO-076) hash E01 zmienił się z `439e6501…` (stan rundy 1) na wartość z tabeli powyżej; MANIFEST przeliczony (zmieniony wyłącznie wiersz E01 względem stanu z rundy 1); `sha256sum -c MANIFEST.sha256` → E01: OK, E02: OK, E03: OK.

---

## 3. Tabela wdrożenia pozycji KANON-001 (S-W2, S-W5)

Kolumny: ID | ECHO | plik | linia stara (z KANON-001) | linia nowa | tekst przed | tekst po | status. Każdy nowy lub zmieniony napis, kwestia lub didaskalium ma w kolumnie status znacznik **DO PRZEGLĄDU WŁAŚCICIELA** (G2). „(usunięta)” = linia nie istnieje w nowym pliku; „(przeniesiona)” = tekst bez zmiany słów, nowe położenie w kolumnie „linia nowa”.

### ECHO-050 (pyt. 1 = A) — Aga w sc. 3 rozpoznaje oboje rodziców

| ID | ECHO | Plik | Linia stara | Linia nowa | Tekst przed | Tekst po | Status |
|---|---|---|---|---|---|---|---|
| W-050-1 | 050 | E02 | 45 | (usunięta) | `Widz jeszcze tego nie wie.` (wiersz obsady Very) | wiersz usunięty; L44 `Przybywa na farmę jako nieznajoma. Matka Agi.` zostaje | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (usunięty zapis obsady) |
| W-050-2 | 050 | E02 | 410 | 390 | `"V. Strand. Kim jest?"` | `"V. Strand. Mama. Tata to opublikował?"` | WDROŻONE (brzmienie ANALIZA-002 E02-01 w. 1 wg KANON-001); DO PRZEGLĄDU WŁAŚCICIELA (nowa kwestia/notatka) |

### ECHO-051 (pyt. 2 = A) — jedna oś czasu Very i Agi

| ID | ECHO | Plik | Linia stara | Linia nowa | Tekst przed | Tekst po | Status |
|---|---|---|---|---|---|---|---|
| W-051-1 | 051 | E01 | 423 | 423 | `BLOK PRZESZŁOŚCI (2) -- WARSZAWA, KILKA LAT PO PRZYJEŹDZIE` | `BLOK PRZESZŁOŚCI (2) -- WARSZAWA, OK. 11 LAT PO PRZYJEŹDZIE` | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (nagłówek bloku) |
| W-051-2 | 051 | E01 | 186 | 186 | `Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."` [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] | bez zmiany (PROPOZYCJA: napis zostaje; rok R−40 dopiero po decyzji o roku teraźniejszości; do tego czasu BRAK DANYCH) | NAPIS ZOSTAJE (zgodnie z PROPOZYCJĄ) |
| W-051-3 | 051 | E01 | 431 | 431 | `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."` | bez zmiany (rok R−29: BRAK DANYCH) | NAPIS ZOSTAJE |
| W-051-4 | 051 | E01 | 615 | 615 | `Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."` | bez zmiany (rok R−15: BRAK DANYCH) | NAPIS ZOSTAJE |
| W-051-5 | 051 | E01 | 869 | 869 | `Napis: "OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY."` | bez zmiany (rok R−12: BRAK DANYCH) | NAPIS ZOSTAJE |
| W-051-6 | 051 | E02 | 400 | 380 | `Data: osiemnaście lat temu.` | `Data: dwanaście lat temu.` | WDROŻONE (WYLICZENIE 64−52 = 12 wg KANON-001); DO PRZEGLĄDU WŁAŚCICIELA (napis w kadrze) |

### ECHO-052 (pyt. 3 = B) — Wolska = Anna, 51 lat; p.o. premiera od T+2

| ID | ECHO | Plik | Linia stara | Linia nowa | Tekst przed | Tekst po | Status |
|---|---|---|---|---|---|---|---|
| W-052-1 | 052 | E02 | 42 | 42 | `  Wicepremier Katarzyna Wolska  ~58 lat. Dawna minister finansów. Twarda.` | `  Wicepremier, od T+2 p.o. premiera, Anna Wolska  51 lat. Dawna minister finansów. Twarda.` | WDROŻONE (brzmienie ANALIZA-002 E02-17; formuła obejmuje obie funkcje, więc nie rozstrzyga K8); DO PRZEGLĄDU WŁAŚCICIELA |
| W-052-2 | 052 | E02 | 111 | 111 | `T PLUS 2: Sala konferencyjna. Wicepremier KATARZYNA WOLSKA` | `T PLUS 2: Sala konferencyjna. Wicepremier ANNA WOLSKA` | WDROŻONE CZĘŚCIOWO: imię zmienione (decyzja ECHO-052); funkcja „Wicepremier” zostawiona, bo PROPOZYCJA `P.o. premiera ANNA WOLSKA` zawiera granicę L111/L117 oznaczoną w tabeli DO_DECYZJI (K8); DO PRZEGLĄDU WŁAŚCICIELA |
| W-052-3 | 052 | E02 | 115 | 115 | `  WICEPREMIER WOLSKA` | bez zmiany | SPRAWDZONE BEZ EDYCJI — odstępstwo z uzasadnieniem: etykieta mówcy ogłoszenia stanu wyjątkowego pada PRZED `Przejmuję pełnię władzy wykonawczej.` (L117), a granica „od kiedy p.o. premiera” to DO_DECYZJI (K8); etykieta nie zawiera imienia; DO PRZEGLĄDU WŁAŚCICIELA |
| W-052-4 | 052 | E02 | 120 | 277 | `  WICEPREMIER WOLSKA` (druga kwestia w montażu 1) | `  P.O. PREMIERA WOLSKA` (ta sama kwestia, przeniesiona za scenę 1A — patrz W-054-2) | WDROŻONE (etykieta wędruje z kwestią, KANON-001 „Pozostałe pary”: 052 × 054; kwestia po `Przejmuję pełnię władzy`); DO PRZEGLĄDU WŁAŚCICIELA |
| W-052-5 | 052 | E02 | 421 | 401 | `  Pani doktor. Dzwonię z Gabinetu Wicepremiera.` | `  Pani doktor. Dzwonię z Gabinetu p.o. premiera.` | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (kwestia GŁOSU) |
| W-052-6 | 052 | E02 | 895 | 897 | `  Wicepremier Wolska -- BRIEFING 3.` | `  P.o. premiera Wolska -- BRIEFING 3.` | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (napis) |
| W-052-7 | 052 | E02 | 1319 | 1321 | `  Odczytuję komunikat wicepremier Wolskiej z godziny` | `  Odczytuję komunikat p.o. premiera Wolskiej z godziny` | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (kwestia PREZENTERKI) |

### ECHO-053 (pyt. 4 = A) — Paweł umiera T0 04:14; nagłówki sc. 12-13; ujęcie Dąbrowskiego z Verą

| ID | ECHO | Plik | Linia stara | Linia nowa | Tekst przed | Tekst po | Status |
|---|---|---|---|---|---|---|---|
| W-053-1 | 053 | E01 | 1050 | 1050 | `T MINUS 2 DNI` | `T MINUS 1 DZIEŃ` | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (nagłówek) |
| W-053-2 | 053 | E01 | 1108 | 1108 | `T MINUS 1 DZIEŃ` | `T ZERO` (konwencja jak E01 L1158 `MONTAŻ -- T ZERO`) | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (nagłówek) |
| W-053-3 | 053 | E01 | 1222 | 1222 (bez zmiany; linia „Patrzy na własne dłonie.” zostaje pod numerem 1222) | `Vera -- w hotelu. Telewizor wyłączony.` (L1221) / `Patrzy na własne dłonie.` (L1222) | **bez zmiany tekstu — jak w oryginale.** Linia `Na ekranie -- nekrolog z nazwiskiem Dąbrowskiego.` dodana w rundzie 1 została **wycofana** w rundzie 2; wiersz `Vera -- w hotelu. Telewizor wyłączony.` bez zmiany | WYCOFANE decyzją właściciela ECHO-076 (E-1-2 = A: „wycofaj nową linię nekrologu”). Ujęcie Dąbrowski–Vera jest WYPEŁNIENIEM (ECHO-053, ECHO-061 = pyt. 12; w ECHO-076 zapisane jako „ECHO-057 pkt 12” — ECHO-057 dotyczy telefonu satelitarnego, a pyt. 12 to ECHO-061: odnotowane do sprostowania przez właściciela), opisanym w pliku sceny, **bez nowego dialogu i bez zmiany scenariusza**; forma obrazu (nekrolog / lista zmarłych) i to, który ekran widzi Vera, pozostają DO_DECYZJI przy pisaniu pliku sceny (KANON-001). **DO PRZEGLĄDU WŁAŚCICIELA jako pozycja WYPEŁNIENIA** (nie jako edycja scenariusza). Kontrola: `diff` E01 względem kopii nie zawiera żadnego hunka w okolicy L1221-L1223; `grep -c nekrolog` w E01 = 0 |

### ECHO-054 (pyt. 5 = A) — przebudowa montaży 1 i 7 w E02

| ID | ECHO | Plik | Linia stara | Linia nowa | Tekst przed | Tekst po | Status |
|---|---|---|---|---|---|---|---|
| W-054-1 | 054 | E02 | 100 | 100 | `T PLUS 1 DO T PLUS 8` | `T PLUS 1 DO T PLUS 2` | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (nagłówek) |
| W-054-2 | 054 | E02 | 121 (z L120) | 277-285 (etykieta + 8 wierszy) | druga kwestia Wolskiej w montażu 1, od `Apeluję do wszystkich obywatelek o spokój` do `Damy radę.` (stare L121-L128, etykieta L120) | kwestia przeniesiona bez zmiany słów za scenę 1A; w montażu 1 zostaje ogłoszenie stanu wyjątkowego (L115-L118) | WDROŻONE (przeniesienie); K2 (etykieta dnia komunikatu po naradzie T+3) pozostaje DO_DECYZJI — beat nie dostał etykiety dnia; DO PRZEGLĄDU WŁAŚCICIELA |
| W-054-3 | 054 | E02 | 302 | 275-285 | kotwica `  Za godzinę jestem na antenie.` (L302), koniec sc. 1A L305 `Pozostałe kobiety przez chwilę siedzą w ciszy.` | po scenie 1A (po L305) nowy krótki beat: wiersz `Wolska przy podium. Odczytuje komunikat do kamer.`, potem przeniesiona kwestia (W-054-2) | WDROŻONE; wiersz didaskaliów jest moim sformułowaniem na bazie L111-L113 (`przy podium ... Mówi do kamer`) — DO PRZEGLĄDU WŁAŚCICIELA; bez etykiety dnia (K2 DO_DECYZJI) |
| W-054-4 | 054 | E02 | 134 | 576-578 | `T PLUS 3: Sklep spożywczy. ...` w montażu 1 | beat T+3 (3 wiersze, bez zmiany słów) w montażu 5A, jako pierwszy beat | WDROŻONE (przeniesienie, kolejność chronologiczna); kolejność wewnątrz 5A = K3 (DO_DECYZJI), użyto chronologicznej; DO PRZEGLĄDU WŁAŚCICIELA |
| W-054-5 | 054 | E02 | 138 | 580-582 | `T PLUS 4: Blok mieszkalny. Na drzwiach kartka:` | beat T+4 w montażu 5A (bez zmiany słów) | WDROŻONE (przeniesienie); jw. |
| W-054-6 | 054 | E02 | 142 | 584-585 | `T PLUS 5: Szpital. Drzwi zamknięte. Kartka:` | beat T+5 w montażu 5A | WDROŻONE (przeniesienie); jw. |
| W-054-7 | 054 | E02 | 145 | 587-590 | `T PLUS 6: Wieczór. Karolina w salonie -- telefon przy uchu.` | beat T+6 w montażu 5A | WDROŻONE (przeniesienie); jw. |
| W-054-8 | 054 | E02 | 150 | 647-649 | `T PLUS 8: Wschodnia Warszawa, blok. Kobieta na balkonie.` | beat T+8 w montażu 5A, po istniejącym beacie `T PLUS 8, ŚWIT` (bez zmiany słów) | WDROŻONE (przeniesienie); położenie względem `T PLUS 8, ŚWIT` = K3 (DO_DECYZJI), użyto położenia po nim; DO PRZEGLĄDU WŁAŚCICIELA |
| W-054-9 | 054 | E02 | 594 | 574 | `T PLUS 7 DO T PLUS 8` | `T PLUS 3 DO T PLUS 8` | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (nagłówek 5A); kolejność beatów K3 (patrz W-054-4) |
| W-054-10 | 054 | E02 | 154 | 651 | `  Napis biały na czarnym: T PLUS 8 DNI` (po beacie T+8 w montażu 1) | napis w brzmieniu bez zmiany („T PLUS 8 DNI”), jako napis zamykający montaż 5A, po beacie T+8 | WDROŻONE (brzmienie PROPOZYCJI); miejsce napisu względem `T PLUS 8, ŚWIT` i prologu T+9 = K3 (DO_DECYZJI) — wdrożono wariant domyślny z PROPOZYCJI (napis zamykający 5A); DO PRZEGLĄDU WŁAŚCICIELA |
| W-054-11 | 054 | E02 | 865 | 867 | `T PLUS 9 DO T PLUS 11` | `T PLUS 9 DO T PLUS 10` | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (nagłówek) |
| W-054-12 | 054 | E02 | 913 (z beatami od L906) | 1214-1240 | beaty `T PLUS 10, WIECZÓR`, `T PLUS 11, ŚWIT`, `T PLUS 11, RANEK` (stare L906-L929) w montażu 7 | te trzy beaty (bez zmiany słów) przeniesione za scenę 6C w nowy krótki montaż; nowe wiersze: `MONTAŻ -- PO WYŁĄCZENIU` i `T PLUS 10 DO T PLUS 11` (L1214-L1215) | WDROŻONE; nagłówek montażu „po wyłączeniu” to moje sformułowanie (PROPOZYCJA podaje nazwę roboczą, nie nagłówek), bez `SCENA`/`[CZAS]` (czas BRAK DANYCH) — DO PRZEGLĄDU WŁAŚCICIELA |
| W-054-13 | 054 | E02 | 931 | (usunięta) | `  Centrum PSE -- za oknem świt.` | wiersz usunięty (duplikat beatu wyjścia z sc. 6C: L1211 `Wychodzą. Marta zostaje sama.`) | WDROŻONE (usunięcie); DO PRZEGLĄDU WŁAŚCICIELA |
| W-054-14 | 054 | E02 | 933 | (usunięta) | `  Marta zostaje sama przy wygasłej konsoli.` (oraz L932 `Beata i Ania zbierają się do wyjścia.`, usunięty razem, bo PROPOZYCJA wskazuje usunięcie L931-L933) | wiersze usunięte | WDROŻONE (usunięcie L931-L933 wg E02-08 w. 1); DO PRZEGLĄDU WŁAŚCICIELA |
| W-054-15 | 054 | E02 | 895 | 897 | `Wicepremier Wolska -- BRIEFING 3.` (PROPOZYCJA: „sprawdzić numerację briefingów po przeniesieniu komunikatu”) | numeracja sprawdzona: BRIEFING 2 (sc. 4, tylko tabela czasu), BRIEFING 3 (E02 L897), BRIEFING 4 (E02 L1244); przeniesienie komunikatu nie zmienia numerów | SPRAWDZONE BEZ EDYCJI (etykieta tego wiersza zmieniona w W-052-6) |
| W-054-16 | 054 | E02 | 2052 | 2055 | `  Scena 1    Aftermath montaż + komunikat Wolskiej (T+1-8)   ok. 3,0 min` | `  Scena 1    Aftermath montaż + komunikat Wolskiej (T+1-2)   ok. 3,0 min` | WDROŻONE CZĘŚCIOWO: zakres dni (T+1-2) zmieniony; **czas „ok. 3,0 min” bez zmiany, nowy czas = BRAK DANYCH** (PROPOZYCJA: „nowy czas: BRAK DANYCH”); DO PRZEGLĄDU WŁAŚCICIELA |

### ECHO-055 (pyt. 6 = A) — prolog E02 = T+9 ze zdaniem o zgubionym kursie

| ID | ECHO | Plik | Linia stara | Linia nowa | Tekst przed | Tekst po | Status |
|---|---|---|---|---|---|---|---|
| W-055-1 | 055 | E02 | 56 (akapit L56-L60) | nowy wiersz 60 | akapit `Reżysersko: ciągłość z ostatnim kadrem ...` kończy się `Nie celebrujemy katastrofy. Pokazujemy ją chłodno i nieuchronnie.` | na końcu akapitu nowy wiersz: `  Statek zgubił kurs w nocy -- autopilot nie utrzymał linii.` | WDROŻONE, BRZMIENIE ROBOCZE (tabela: sens „statek zgubił kurs (autopilot zgubił kurs w nocy)”, dokładne brzmienie BRAK DANYCH); DO PRZEGLĄDU WŁAŚCICIELA (zdanie jest moim sformułowaniem; spójne z E01 L1249 `autopilot trzyma linię`) |

### ECHO-056 (pyt. 7 = A) — „bez mężczyzn” w E02 absolutna

| ID | ECHO | Plik | Linia stara | Linia nowa | Tekst przed | Tekst po | Status |
|---|---|---|---|---|---|---|---|
| W-056-1 | 056 | E02 | 66 | 66 | `kilka sylwetek przy konsolach. Cały terminal trzyma się na tych` | `kilka kobiecych sylwetek przy konsolach. Cały terminal trzyma się na tych` | WDROŻONE (M02); DO PRZEGLĄDU WŁAŚCICIELA |
| W-056-2 | 056 | E02 | 83 | 83 | `Trzy kobiety na molo giną. Sylwetki w budynku operacyjnym -- giną.` | `Trzy kobiety na molo giną. Kobiece sylwetki w budynku operacyjnym -- giną.` | WDROŻONE (M02); DO PRZEGLĄDU WŁAŚCICIELA |
| W-056-3 | 056 | E02 | 620 | 616 | `  GŁOS W RADIU` | `  GŁOS W RADIU (kobieta)` | WDROŻONE (M04; wzór jak E02 `GŁOS (kobieta, oficjalny ton, krótko)`); DO PRZEGLĄDU WŁAŚCICIELA |
| W-056-4 | 056 | E02 | 1254 | 1256 | `Ktoś poza kadrem mówi coś cicho.` | `Asystentka poza kadrem mówi coś cicho.` | WDROŻONE (M05); DO PRZEGLĄDU WŁAŚCICIELA |
| W-056-5 | 056 | E02 | 1535 (zdanie L1535-L1536) | 1537-1538 | `Za oknem: porzucone auto na poboczu. Ktoś dostosował` / `sobie ciezarowke do prowadzenia. Na skrzyzowaniu --` | `Za oknem: porzucone auto na poboczu. Ciężarówka dostosowana do prowadzenia --` / `w kabinie nikogo nie widać. Na skrzyzowaniu --` | WDROŻONE, BRZMIENIE ROBOCZE (tabela: „bez kierowcy w kadrze (M07)”, brzmienie linii BRAK DANYCH); DO PRZEGLĄDU WŁAŚCICIELA (zmiana obejmuje też L1536, bo to jedno zdanie; pisownia `skrzyzowaniu` bez zmian) |
| W-056-6 | 056 | E02 | 1522 | 1524 | `Inni wynoszą rzeczy. Bez pośpiechu, bez paniki.` | `Inne wynoszą rzeczy. Bez pośpiechu, bez paniki.` | WDROŻONE (M06); DO PRZEGLĄDU WŁAŚCICIELA |
| W-056-7 | 056 | E02 | 1949 | 1951 | `Gdzieś z tyłu ktoś zaczyna śpiewać -- niski głos, stara pieśń,` | `Gdzieś z tyłu ktoś zaczyna śpiewać -- niski kobiecy głos, stara pieśń,` | WDROŻONE (M08); DO PRZEGLĄDU WŁAŚCICIELA |
| W-056-8 | 056 | E02 | 2025 | nowy wiersz 2028 (stary L2025 → 2027) | `Łopata. Ostrze sztyletu. Kilof zarzucony na ramię. Trzonek kopaczki.` | wiersz z narzędziami zostaje; po nim nowy wiersz: `Jedna lampa wyłuskuje kobiecą dłoń lub warkocz -- widz wie, że to kobiety.` | WDROŻONE (E02-M10 w. 1; „lub” zachowane z PROPOZYCJI); DO PRZEGLĄDU WŁAŚCICIELA |
| W-056-9 | 056 | E02 | 177 | 145 | `  MINISTER INFRASTRUKTURY` | bez zmiany | POMINIĘTE — DO_DECYZJI (zakres: czy ECHO-056 obejmuje etykiety rodzaju; zob. sekcja 4) |
| W-056-10 | 056 | E02 | 161 | 129 | `  Okrągły stół. Osiem kobiet -- ministrowie, szefowe służb,` | bez zmiany | POMINIĘTE — DO_DECYZJI (jw., E02-20) |

### ECHO-057 (pyt. 8 = A) — telefon satelitarny: w E02 „oddzwonię rano”

| ID | ECHO | Plik | Linia stara | Linia nowa | Tekst przed | Tekst po | Status |
|---|---|---|---|---|---|---|---|
| W-057-1 | 057 | E02 | 1875 | 1877 | `  Jutro rano.` | `  Oddzwonię rano.` | WDROŻONE (blok `Tak. / Rozumiem. / Oddzwonię rano.`); DO PRZEGLĄDU WŁAŚCICIELA (kwestia Agi) |
| W-057-2 | 057 | E02 | 1883 | 1885 | `  Jutro rano jadę do Warszawy.` | `  Jutro rano może będę musiała jechać do Warszawy.` | WDROŻONE, BRZMIENIE ROBOCZE (tabela: „przeformułować na «może będę musiała»”, brzmienie BRAK DANYCH); DO PRZEGLĄDU WŁAŚCICIELA |
| W-057-3 | 057 | E02 | 1884 | 1886 | `  Chcę żebyś pojechała ze mną.` | `  Jeśli tak, chcę żebyś pojechała ze mną.` | WDROŻONE, BRZMIENIE ROBOCZE (zamiar warunkowy; BRAK DANYCH); DO PRZEGLĄDU WŁAŚCICIELA |
| W-057-4 | 057 | E02 | 1902 | 1904 | `  Zofia. Jutro rano muszę wyjechać.` | `  Zofia. Jutro rano może będę musiała wyjechać.` | WDROŻONE (brzmienie robocze z PROPOZYCJI); DO PRZEGLĄDU WŁAŚCICIELA |
| W-057-5 | 057 | E02 | 1929 | 1931 | `  Jutro rano muszę jechać.` | `  Jutro rano może będę musiała jechać.` | WDROŻONE (brzmienie robocze z PROPOZYCJI); DO PRZEGLĄDU WŁAŚCICIELA |
| W-057-6 | 057 | E02 | 2099 | 2102 | `  AGA: Odchodzi. Wie gdzie. Nie mówi. Najkrótsze pożegnanie` | `  AGA: Może odejdzie -- decyzja zapada w E03. Wie gdzie. Nie mówi. Najkrótsze pożegnanie` | WDROŻONE, BRZMIENIE ROBOCZE (tabela: „decyzja Agi otwarta do E03”, brzmienie BRAK DANYCH); DO PRZEGLĄDU WŁAŚCICIELA (nota autorska; dalszy tekst noty L2100 `między dwoma bliskimi osobami, jakie możliwe.` bez zmiany) |

### ECHO-058 (pyt. 9 = A) — E01 = 60 min z czołówką i Sceną 15; E02 po ECHO

| ID | ECHO | Plik | Linia stara | Linia nowa | Tekst przed | Tekst po | Status |
|---|---|---|---|---|---|---|---|
| W-058-1 | 058 | E01 | 3 | 3 | `Format: ok. 60 minut` | `Format: ok. 60 minut (w tym czołówka i Scena 15)` | WDROŻONE; DO PRZEGLĄDU WŁAŚCICIELA (suma etykiet E01 + czołówka = 61,53 min wg WYLICZENIA KANON-001, K6) |
| W-058-2 | 058 | E02 | 3 | 3 | `Format: ok. 65 minut` | bez zmiany | POMINIĘTE — DO_DECYZJI (docelowy metraż E02 po ECHO = BRAK DANYCH; K6) |

### ECHO-060 (pyt. 11 = A) — Karolina

Zmian w scenariuszach: **0** (KANON-001: brak opisu włosów i kurtki w E01/E02; E01 L35 sprawdzony, bez zmiany). Zmiany tej decyzji dotyczą wyłącznie plików produkcyjnych (sekcja 9).

### Kontrola licznika (S-W2)

Liczba pozycji tabeli „Tabela zmian w scenariuszach” w KANON-001: ECHO-050: 2, -051: 6, -052: 7, -053: 3, -054: 16, -055: 1, -056: 10, -057: 6, -058: 2, -060: 0 = **53**. Liczba wierszy W-… w tej sekcji: 2 + 6 + 7 + 3 + 16 + 1 + 10 + 6 + 2 = **53**. Rozkład statusów — patrz sekcja 1 (36 + 5 + 2 + 4 + 2 + 3 + 1 = 53). Wiersze E01: W-051-1..5, W-053-1..3, W-058-1 = 9; wiersze E02: pozostałe 44 (2 + 1 + 7 + 16 + 1 + 10 + 6 + 1).

---

## 4. Pozycje pominięte i odstępstwa (DO_DECYZJI — wymagają decyzji właściciela, G3)

Pominięte w całości (nie ruszono tekstu):

| ID | Miejsce | Dlaczego pominięte |
|---|---|---|
| W-056-9 | E02 L177 `MINISTER INFRASTRUKTURY` (nowe L145) | KANON-001 oznacza zakres DO_DECYZJI: czy ECHO-056 („żaden żywy mężczyzna w kadrze ani w dźwięku”) obejmuje etykiety rodzaju gramatycznego. Uwaga: w E02 już dziś występuje mieszanka: `MINISTRA ENERGETYKI` (4×) obok `MINISTER KOMUNIKACJI` (2×) i `MINISTER INFRASTRUKTURY` (2×; nowe L145 i L974). |
| W-056-10 | E02 L161 `ministrowie` (nowe L129) | jw. (E02-20). |
| W-058-2 | E02 L3 `Format: ok. 65 minut` | docelowy metraż E02 po ECHO-054/-056/-057 = BRAK DANYCH (K6); suma etykiet E02 = 73,5 min wg KANON-001, wiersz `RAZEM: ok. 69,0 min` w tabeli czasu E02 także niezgodny. |

Odstępstwa częściowe (z uzasadnieniem, S-W2):

| ID | Co zrobiono | Co pominięto i dlaczego |
|---|---|---|
| W-052-2, W-052-3 (K8) | E02 L111: imię `KATARZYNA` → `ANNA` (decyzja ECHO-052 bezsporna). | Zmiana funkcji na `P.o. premiera` w L111 i `P.O. PREMIERA WOLSKA` w L115 — KANON-001 oznacza granicę L111/L117 jako DO_DECYZJI (K8: E03 używa zarówno „wicepremier” L13/L889, jak i „pełniąca obowiązki premiera” L915-L916). Etykieta L115 jest PRZED zdaniem `Przejmuję pełnię władzy wykonawczej.` (L117), a etykieta z L120 (po tym zdaniu) dostała `P.O. PREMIERA WOLSKA`. Obsada L42 używa formuły łączącej obie funkcje (nie rozstrzyga K8). |
| W-054-16 | Zakres dni w wierszu sc. 1 tabeli czasu. | Czas „3,0 min” bez zmiany (nowy czas = BRAK DANYCH wg PROPOZYCJI). |

Kwestie otwarte K1–K9 i inne pozycje „do decyzji” z KANON-001 — stan po KANON-002 (nic z tego nie zostało zmienione w scenariuszach, G3):

| Nr | Stan po wdrożeniu |
|---|---|
| K1 (ECHO-053 × układ E01) | OTWARTE. E01 L1140 `WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ` stoi po sc. 13, która jest teraz `T ZERO` — chronologia zaburzona; nagłówek wstawki bez zmiany. Dodatkowo sc. 12 (L1050) ma teraz ten sam nagłówek `T MINUS 1 DZIEŃ` co wstawka. |
| K2 (ECHO-054 wewn.) | OTWARTE. Przeniesiony komunikat (E02 L275-L285) nie ma etykiety dnia; ogłoszenie stanu wyjątkowego zostaje w montażu 1 z etykietą `T PLUS 2`. |
| K3 (ECHO-054 × ECHO-055) | OTWARTE. W montażu 5A beaty ułożono chronologicznie (T+3, T+4, T+5, T+6, T+7 …, `T PLUS 8, ŚWIT`, T+8 balkon, napis `T PLUS 8 DNI` na końcu). Napis „T PLUS 8 DNI” jest teraz po prologu T+9 (E02 nowe L53, stare L54) w kolejności odcinka — do decyzji właściciela. |
| K4 (ECHO-020 × ECHO-050) | OTWARTE. E01 L16 i L41 (`Widz nie wie jeszcze…`, `Widz tego jeszcze nie wie.`) bez zmiany; E02 L27 bez zmiany. |
| K5 (imiona Anna/Ania) | OTWARTE. E02 `GENERAŁ ANNA SOWA` (stare L165, nowe L133) i `ANIA` (stare L321, nowe L301) bez zmiany; po ECHO-052 jest Anna Wolska, Anna Sowa, Ania (E02) i Anna Ford (E03). |
| K6 (metraż) | OTWARTE: E01 = „ok. 60 minut (w tym czołówka i Scena 15)”, suma etykiet 60,5 + czołówka 62 s (WYLICZENIE KANON-001); metraż E02 BRAK DANYCH. |
| K7 (ECHO-060 × ECHO-059) | Nie dotyczy scenariuszy. |
| K8 (funkcja Wolskiej) | OTWARTE (patrz wyżej). |
| K9 (kolejność wdrożenia) | Zastosowano ECHO-070 (KANON-002 przed plikami scen). |
| WYPEŁNIENIE: ujęcie Dąbrowski–Vera (W-053-3; E-1-2 = A, ECHO-076) | Nowa linia scenariusza WYCOFANA; scenariusz E01 L1221-L1222 jak w oryginale. Ujęcie powstaje wyłącznie w pliku sceny (montaż sc. 14, wg KANON-001 „Kolejność wdrożenia” pkt 8: WYPEŁNIENIA powstają w plikach scen) jako WYPEŁNIENIE bez nowego dialogu; forma obrazu (nekrolog / lista zmarłych) i ekran (E01 L1221 „Telewizor wyłączony”) = DO_DECYZJI przy pisaniu pliku sceny; czas ujęcia = BRAK DANYCH. DO PRZEGLĄDU WŁAŚCICIELA. |
| E02 L1869 (skąd telefon satelitarny Agi), E03 (przyjęcie wezwania) | OTWARTE, bez zmiany. E03 poza zakresem — wymóg zgodności: E03 musi przyjąć, że w E02 Aga mówi `Oddzwonię rano.` i że decyzja o wyjeździe zapada w E03; E03 L233 `jedna kreska zasięgu` (komórka/satelitarny) do rozstrzygnięcia. |
| E02 L2085 (nota `WOLSKA: Widzimy ją cztery razy`) | OTWARTE: liczba występów Wolskiej po przeniesieniu komunikatu do przeliczenia (nie zmieniano). |

---

## 5. Hunki diff → ID pozycji (S-W3)

Polecenie dla Evaluatora: `diff scenariusze/_kopie_przed_ECHO-070/ZERO_mini_serial_E01_ADAM_rev.md scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (analogicznie E02). Wynik: **E01 = 4 hunki; E02 = 32 hunki**; każdy należy do co najmniej jednej pozycji:

E01: `3c3` W-058-1; `423c423` W-051-1; `1050c1050` W-053-1; `1108c1108` W-053-2. (Hunk `1221a1222` W-053-3 z rundy 1 nie istnieje po rundzie 2 — wycofany, ECHO-076; W-053-3 nie ma hunka.)

E02 (numer hunku w kolejności diff → ID):
`42c42` W-052-1 · `45d44` W-050-1 · `60a60` W-055-1 · `66c66` W-056-1 · `83c83` W-056-2 · `100c100` W-054-1 · `111c111` W-052-2 · `120,129d119` W-054-2 (+W-052-4) · `134,155d123` W-054-4, -5, -6, -7, -8, -10 (wyjęcie beatów i napisu z montażu 1) · `306a275,286` W-054-2, W-054-3, W-052-4 (nowy beat po 1A) · `400c380` W-051-6 · `410c390` W-050-2 · `421c401` W-052-5 · `594c574,590` W-054-9 (+ wstawione beaty T+3..T+6: W-054-4..7) · `620c616` W-056-3 · `650a647,652` W-054-8, W-054-10 · `865c867` W-054-11 · `895c897` W-052-6 · `906,934d907` W-054-12 (wyjęcie beatów), W-054-13, W-054-14 · `1240a1214,1242` W-054-12 (nowy montaż po 6C) · `1254c1256` W-056-4 · `1319c1321` W-052-7 · `1522c1524` W-056-6 · `1535,1536c1537,1538` W-056-5 · `1875c1877` W-057-1 · `1883,1884c1885,1886` W-057-2, W-057-3 · `1902c1904` W-057-4 · `1929c1931` W-057-5 · `1949c1951` W-056-7 · `2025a2028` W-056-8 · `2052c2055` W-054-16 · `2099c2102` W-057-6.

Pozycje W-051-2..5, W-052-3, W-054-15 (bez edycji), W-056-9, W-056-10, W-058-2 (pominięte), W-053-3 (wycofana) nie mają hunków — zgodnie ze statusami. Zero hunków poza powyższymi. Pozostałe pliki w `scenariusze/` (E03) — bez zmian (hash, sekcja 2). Przy przeniesieniach (montaż 1 → 5A, montaż 7 → po 6C, kwestia Wolskiej → po 1A) słowa przeniesionych wierszy są bez zmian (kontrola: wiersze przeniesione mają w nowych plikach identyczną treść jak w kopiach; jedyna różnica to etykieta W-052-4).

---

## 6. Mapa przesunięć linii (stare → nowe) — dla plików UJ i pakietu (S-W5)

Numery „stare” = numery linii w kopiach `_kopie_przed_ECHO-070/` (czyli w KANON-001 i w plikach UJ/pakietu powstałych przed zmianami). Reguła: zakres „stare a–b → nowe c–d” oznacza, że linia stara n (a ≤ n ≤ b) ma numer n + (c − a). Wiersze zmienione w miejscu (ta sama liczba linii) mają ten sam offset co otoczenie — ich treść zmieniono wg sekcji 3.

### E01 (`ZERO_mini_serial_E01_ADAM_rev.md`, 1263 → 1263 linii wg `wc -l`; poprawione w rundzie 2, zarzut E-1-1)

Liczba linii przeliczona po wszystkich edycjach: kopia przed zmianą `wc -l` = 1263 (E01 kończy się znakiem nowej linii, więc liczba linii = `wc -l`), plik po zmianie `wc -l` = 1263. Wartości „1264 → 1265” z rundy 1 były błędne (o 1 za duże w obu liczbach; poza tym zawierały linię dodaną w rundzie 1, wycofaną w rundzie 2, ECHO-076).

| Stare | Nowe | Offset | Uwaga |
|---|---|---|---|
| 1–1263 | 1–1263 | 0 | brak przesunięć: wszystkie 4 zmiany są w miejscu (L3, L423, L1050, L1108 — zmieniona treść, ta sama liczba linii); numeracja całego pliku bez zmian |

Dla plików UJ i pakietu: odwołania do `E01 L…` **nie wymagają przeliczenia numerów** (mapa tożsamościowa); wymagają tylko korekty treści cytowanych wierszy L3, L423, L1050, L1108 (sekcja 3).

### E02 (`ZERO_mini_serial_E02_EWA_rev.md`, 2108 → 2111 linii; `wc -l` 2107 → 2110)

Liczba linii przeliczona w rundzie 2: plik E02 nie kończy się znakiem nowej linii (ostatnia linia bez `\n`, zarówno w kopii, jak i po zmianie), więc liczba linii = `wc -l` + 1: kopia 2107 + 1 = **2108**, po zmianie 2110 + 1 = **2111**. Numeracja w tabeli poniżej liczy ostatnią linię (stare 2108 → nowe 2111). E02 nie był zmieniany w rundzie 2 (hash bez zmiany).

Zakresy wyliczone programowo z faktycznego przekształcenia (każda linia stara albo ma numer nowy, albo jest wskazana jako usunięta). Linie zmienione w miejscu (25 linii: stare 42, 66, 83, 100, 111, 400, 410, 421, 594, 620, 865, 895, 1254, 1319, 1522, 1535, 1536, 1875, 1883, 1884, 1902, 1929, 1949, 2052, 2099) mają numer wg zakresu, treść wg sekcji 3.

| Stare | Nowe | Offset | Uwaga |
|---|---|---|---|
| 1–44 | 1–44 | 0 | |
| 45 | (usunięta) | — | `Widz jeszcze tego nie wie.` |
| 46–60 | 45–59 | −1 | |
| (nowy wiersz) | 60 | — | zdanie o zgubionym kursie (W-055-1) |
| 61–119 | 61–119 | 0 | w tym montaż 1 (L98–L119) |
| 120 | (usunięta) | — | etykieta `WICEPREMIER WOLSKA` drugiej kwestii; nowa etykieta `P.O. PREMIERA WOLSKA` na nowym L277 |
| 121–128 | 278–285 | +157 | druga kwestia Wolskiej (przeniesiona za sc. 1A) |
| 129 | (usunięta) | — | pusty wiersz |
| 130–132 | 120–122 | −10 | `Kamera na jej twarz …` |
| 133 | (usunięta) | — | pusty wiersz |
| 134–149 | 576–591 | +442 | beaty T+3, T+4, T+5, T+6 (w montażu 5A) |
| 150–152 | 647–649 | +497 | beat T+8 (w montażu 5A) |
| 153 | (usunięta) | — | pusty wiersz |
| 154 | 651 | +497 | napis `T PLUS 8 DNI` (w montażu 5A) |
| 155–305 | 123–273 | −32 | `SCENA 1A` (stare 158 → 126) do końca sc. 1A (stare 305 → 273) |
| (nowe wiersze) | 274–277 | — | pusty, `Wolska przy podium. Odczytuje komunikat do kamer.`, pusty, `  P.O. PREMIERA WOLSKA` (wiersze 278–285 to stare 121–128) |
| 306–595 | 286–575 | −20 | sc. 2, 3, 3B, 4, 4A i początek 5A (stare 592 → 572; nagłówek 5A stare 594 → 574) |
| 596–649 | 592–645 | −4 | montaż 5A od `T PLUS 7, POŁUDNIE:` do `Nie zwalnia.` (stare 649 → 645) |
| (nowe wiersze) | 646, 650 | — | puste wiersze wokół beatu T+8 (647–649) i napisu (651) |
| 650–904 | 652–906 | +2 | sc. 5, 5B, 6, 6A, 7 do `Nie ma czasu słuchać.` (stare 904 → 906) |
| 905 | (usunięta) | — | pusty wiersz |
| 906–929 | 1217–1240 | +311 | beaty `T PLUS 10, WIECZÓR`, `T PLUS 11, ŚWIT`, `T PLUS 11, RANEK` (po sc. 6C) |
| 930–933 | (usunięte) | — | pusty wiersz i L931–L933 (`Centrum PSE -- za oknem świt.` … `Marta zostaje sama przy wygasłej konsoli.`) |
| 934–1238 | 907–1211 | −27 | sc. 7A, 6B, 6C do `Wychodzą. Marta zostaje sama.` (stare 1238 → 1211) |
| (nowe wiersze) | 1212–1216 | — | 2 puste, `MONTAŻ -- PO WYŁĄCZENIU`, `T PLUS 10 DO T PLUS 11`, pusty (1217–1240 = stare 906–929) |
| 1239–2025 | 1241–2027 | +2 | puste przed sc. 8 (stare 1239–1240) i `SCENA 8` (stare 1241 → 1243) do `Łopata. Ostrze sztyletu…` (stare 2025 → 2027) |
| (nowy wiersz) | 2028 | — | `Jedna lampa wyłuskuje kobiecą dłoń lub warkocz …` (W-056-8) |
| 2026–2108 | 2029–2111 | +3 | reszta sc. 19, `KONIEC ODCINKA 2.`, tabela czasu, nota dramaturgiczna |

Wartości kontrolne (stare → nowe), sprawdzone na plikach: `SCENA 1A` 158 → 126; `SCENA 2` 309 → 289; `SCENA 3` 357 → 337; `SCENA 5A` 592 → 572; `T PLUS 7, POŁUDNIE:` 596 → 592; `SCENA 5` 652 → 654; `SCENA 7` 863 → 865; `SCENA 7A` 937 → 910; `SCENA 6B` 1048 → 1021; `SCENA 6C` 1113 → 1086; `SCENA 8` 1241 → 1243; `SCENA 17` 1808 → 1810; `SCENA 19` 2012 → 2014; `KONIEC ODCINKA 2.` 2046 → 2049.

Linie cytowane w KANON-001 (stare → nowe): L42 → 42; L111 → 111; L115 → 115; L154 → 651; L159 → 127; L161 → 129; L165 → 133; L177 → 145; L270 → 238; L321 → 301; L358 → 338; L364 → 344; L369 → 349; L399 → 379; L400 → 380; L406 → 386; L410 → 390; L421 → 401; L594 → 574; L811 → 813; L895 → 897; L1128 → 1101; L1319 → 1321; L1869 → 1871; L1875 → 1877; L1935 → 1937; L2052 → 2055; L2058 → 2061; L2063 → 2066; L2085 → 2088; L2099 → 2102.

---

## 7. Lista DO PRZEGLĄDU WŁAŚCICIELA (G2) — wszystkie nowe lub zmienione napisy, kwestie i didaskalia

Nowe brzmienia pochodzą z PROPOZYCJI ZMIANY w KANON-001 (minimalne, z decyzji). **Moimi sformułowaniami** (tabela podaje sens, nie brzmienie, albo wymaga dodatkowego wiersza) są pozycje oznaczone (M); właściciel powinien je przejrzeć w pierwszej kolejności.

E01 (4 pozycje; po wycofaniu linii nekrologu, ECHO-076):
1. L3 `Format: ok. 60 minut (w tym czołówka i Scena 15)`.
2. L423 `BLOK PRZESZŁOŚCI (2) -- WARSZAWA, OK. 11 LAT PO PRZYJEŹDZIE`.
3. L1050 `T MINUS 1 DZIEŃ` (sc. 12).
4. L1108 `T ZERO` (sc. 13).

E02 (numeracja ciągła z E01):
5. L42 obsada Wolskiej: `Wicepremier, od T+2 p.o. premiera, Anna Wolska  51 lat. …`.
6. Usunięcie wiersza obsady `Widz jeszcze tego nie wie.` (stare L45).
7. L60 (nowy wiersz) `Statek zgubił kurs w nocy -- autopilot nie utrzymał linii.` (M)
8. L66, L83: `kobiecych sylwetek`, `Kobiece sylwetki`.
9. L100 `T PLUS 1 DO T PLUS 2`; L111 `… Wicepremier ANNA WOLSKA`.
10. L275 `Wolska przy podium. Odczytuje komunikat do kamer.` (M) i etykieta `P.O. PREMIERA WOLSKA` (L277).
11. L380 `Data: dwanaście lat temu.`; L390 `"V. Strand. Mama. Tata to opublikował?"`.
12. L401 `… Dzwonię z Gabinetu p.o. premiera.`
13. L574 `T PLUS 3 DO T PLUS 8` oraz układ montażu 5A (K3).
14. L616 `GŁOS W RADIU (kobieta)`.
15. L867 `T PLUS 9 DO T PLUS 10`; L897 `P.o. premiera Wolska -- BRIEFING 3.`
16. L1214-L1215 `MONTAŻ -- PO WYŁĄCZENIU` / `T PLUS 10 DO T PLUS 11` (M — nagłówek nowego montażu).
17. L1256 `Asystentka poza kadrem mówi coś cicho.`; L1321 `… komunikat p.o. premiera Wolskiej …`.
18. L1524 `Inne wynoszą rzeczy.`; L1537-L1538 `Ciężarówka dostosowana do prowadzenia -- / w kabinie nikogo nie widać.` (M)
19. L1877 `Oddzwonię rano.`; L1885 `Jutro rano może będę musiała jechać do Warszawy.` (M); L1886 `Jeśli tak, chcę żebyś pojechała ze mną.` (M); L1904 `Zofia. Jutro rano może będę musiała wyjechać.`; L1931 `Jutro rano może będę musiała jechać.`
20. L1951 `niski kobiecy głos`; L2028 `Jedna lampa wyłuskuje kobiecą dłoń lub warkocz -- widz wie, że to kobiety.`
21. L2055 (tabela czasu) `(T+1-2)`; L2102 `AGA: Może odejdzie -- decyzja zapada w E03. …` (M)

Kwestie do przeglądu (nie zmienione, ale widoczne po wdrożeniu), bez zmiany tekstu przeze mnie:
- E01 / WYPEŁNIENIE (W-053-3; ECHO-076 E-1-2 = A): ujęcie Dąbrowski–Vera (nekrolog z nazwiskiem Dąbrowskiego, po którym Vera patrzy na własne dłonie) **nie ma wiersza w scenariuszu**; E01 L1221-L1222 (`Vera -- w hotelu. Telewizor wyłączony.` / `Patrzy na własne dłonie.`) jak w oryginale. Ujęcie jest WYPEŁNIENIEM do opisania w pliku sceny, bez nowego dialogu; forma obrazu i ekran = DO_DECYZJI, czas = BRAK DANYCH.
- E02 sc. 17: po zmianie L1877/L1885-L1886 odpowiedzi Very (`Dobrze.`, L1897 → 1899), Zofii (`Idź robić co masz robić.`), Marty (`Wiem.`) i wiersz L1935 `Nie mogę powiedzieć dokąd.` (→ 1937) zakładają już zapadłą decyzję o wyjeździe — nie zmieniano (nie ma w tabeli).
- E02 tabela czasu (nowe L2052-L2083): wiersze `Scena 5A … (T+7-8)` (stare L2058) i `Scena 7 … (T+9-11)` (stare L2063) oraz brak wiersza dla nowego montażu „po wyłączeniu” — nie zmieniano (nie ma w tabeli KANON-001); wiersz `RAZEM: ok. 69,0 min` bez zmiany.
- E02 `NOTA DRAMATURGICZNA` `WOLSKA: Widzimy ją cztery razy` (stare L2085 → 2088) — liczba po przeniesieniu komunikatu do przeliczenia (DO_DECYZJI w KANON-001).

---

## 8. Spójność i brak nowych faktów (S-W6)

Kontrola programowa (grep) po wdrożeniu:

| Element | Wynik |
|---|---|
| Oś czasu 2A × 4A, 5A, 6A | E01 L423 (`OK. 11 LAT`) zgodne z E01 L431; E02 L380 `dwanaście lat temu` (64−52 = 12) zgodne z E01 P4 (L867 Vera 52); E01 L1050 `T MINUS 1 DZIEŃ` / L1108 `T ZERO` nie dotykają osi lat; montaże 1 i 7 nie dotykają osi lat. |
| Wolska = Anna 51 | E02 L42 `Anna Wolska  51 lat`; L111 `ANNA WOLSKA`; `Katarzyn` w E01 i E02: 0 trafień; `~58`: 0 trafień. |
| Karolina (ciemne włosy do ramion, zielona kurtka) | Scenariusze nie opisują wyglądu (KANON-001); nic nie dodano. |
| Paweł T0 04:14 | E01 L1108 `T ZERO` + L1119 `O czwartej czternaście.`; E02 L38 `umarł w E01, o 04:14` bez zmiany; E01 L27 bez zmiany. |
| Prolog E02 T+9 | E02 nowe L53 (stare L54) `T PLUS 9` bez zmiany; dodane zdanie o kursie w nowym L60. |
| E01 60 min | E01 L3 `Format: ok. 60 minut (w tym czołówka i Scena 15)`; etykieta Sceny 15 (`ok. 1,5 min`) bez zmiany. |
| „Bez mężczyzn” w E02 | zmiany M02, M04, M05, M06, M07, M08, M10 wdrożone (poza pominiętymi W-056-9/-10). |
| Nowe imiona / daty / zdarzenia | Brak. Jedyne nowe elementy „treściowe” to: wiersz o Asystentce (W-056-4, z tabeli), `Mama. Tata to opublikował?` (z tabeli). Brak nowych imion, dat, zdarzeń ponad decyzje. |

**Skan E02 pod kątem pozostałych żywych mężczyzn w kadrze i dźwięku** (po wdrożeniu; wyszukiwanie wg słów: mężczyzn/chłop/facet/ojciec/tata/mąż/syn/kierowc/żołnierz/technik/strażak/policjant/pilot/lekarz/ochroniarz/oficer/prezydent/reporter/dziennikarz/on/jego/imiona męskie, oraz przegląd wszystkich etykiet mówców). Etykiety mówców w E02: MARTA, WOLSKA/P.O. PREMIERA WOLSKA/WICEPREMIER WOLSKA, KAROLINA, AGA, ZOFIA, GENERAŁ SOWA (Anna Sowa), VERA, BEATA, MINISTRA ENERGETYKI, MINISTER KOMUNIKACJI, MINISTER INFRASTRUKTURY, KOBIETA Z ELEKTROWNI, SZEREGOWA NOWAK, PREZENTERKA, ANIA, GŁOS, GŁOS W RADIU (kobieta), POLICJANTKA, JOANNA, HELENA, BASIA, DYŻURNA. **Nie znaleziono żadnej żywej postaci męskiej w kadrze ani w dźwięku poza zakresem tabeli.** Trafienia, które decyzja 7A może dotykać, zapisane jako **DO_DECYZJI** (nie zmieniano):

| Miejsce (nowe L / stare L) | Treść | Uwaga |
|---|---|---|
| 145, 974 / 177, 1001 | `MINISTER INFRASTRUKTURY` | etykieta rodzaju — zakres 7A, W-056-9; E02 ma już `MINISTRA ENERGETYKI` (nowe L156, 158, 170, 180, 189) |
| 240, 246 / 272, 278 | `MINISTER KOMUNIKACJI` | jw. |
| 978 / 1005 | `WOLSKA (do generała)` oraz etykieta `GENERAŁ SOWA` (Anna Sowa) | rodzaj gramatyczny „generał” przy postaci kobiecej; do decyzji razem z etykietami rodzaju |
| 183 / 215 | `Terminal LNG w Świnoujściu: marynarze byli mężczyznami.` (kwestia MINISTRY ENERGETYKI) | mowa o zmarłych z E01 (wyjątek „zmarli z E01”); nie jest żywym mężczyzną; zostawiono |
| 836 / 834 | `Szukamy. Inżynier sieci bez mężczyzn...` (kwestia Wolskiej) | metakomentarz o nieobecności mężczyzn; nie postać; zostawiono |
| 1987, 1504, 1824, 1831, 1840, 1849 / 1985, 1502, 1822, 1829, 1838, 1847 | `On żyje?`, `Czy tata...`, `Mój syn miał cztery lata.`, `Mój mąż …`, `Starsza pyta kiedy tata wróci.` | wzmianki o nieobecnych lub zmarłych; poza kadrem i dźwiękiem; zostawiono |
| 349, 1971-1972 / 369, 1969-1970 | zdjęcia (Paweł i dziewczynki; Piotrek przy rakiecie, Marta i Piotrek) | wyjątek „zdjęcia”; zostawiono |
| 344 / 364 | napis na tablicy `Tomasz Kamiński, W-wa, 14.03 -- pacjent zero` | napis ≠ żywy mężczyzna; ryzyko wizualne: zdjęcie pacjenta na tablicy (M14) |
| 379, 390 / 399, 410 | autor `prof. Marek Dąbrowski` (publikacja), `Tata to opublikował?` | rozpoznanie ojca z nowej notatki; nie jest postacią w kadrze |
| 71 / 71 | `Na pokładzie nieruchome cienie martwej załogi.` | zmarli z E01 — wyjątek |


---

## 9. Pliki produkcyjne dotknięte zmianą (z KANON-001, sekcje (c))

Źródło: sekcje „(c) Wpływ na pliki produkcyjne” KANON-001 (wiersze z PROPOZYCJĄ ZMIANY). W nawiasie decyzje i liczba wierszy PROPOZYCJI. **Pliki produkcyjne nie były zmieniane przez KANON-002** (poza allowlistą); do poprawy w kolejnych tematach, razem z przeliczeniem odwołań do linii wg mapy z sekcji 6.

| Plik | Decyzje (liczba wierszy PROPOZYCJI) |
|---|---|
| `docs/produkcja/pakiet/A01_biblia_serialu.md` | 050 (1), 051 (5), 052 (3), 053 (9), 054 (2), 056 (4), 058 (8), 060 (2) |
| `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` | 051 (1), 053 (5), 060 (2) |
| `docs/produkcja/pakiet/A03_biblia_postaci.md` | 050 (1), 051 (1), 052 (8), 060 (10) |
| `docs/produkcja/pakiet/A04_arkusze_glosow.md` | 051 (1), 053 (2) |
| `docs/produkcja/pakiet/A05_biblia_lokacji.md` | 053 (4) |
| `docs/produkcja/pakiet/A06_biblia_rekwizytow_i_ciaglosci.md` | 051 (2), 053 (1) |
| `docs/produkcja/pakiet/A07_biblia_dzwieku.md` | 053 (1) |
| `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` (w rundzie) | 050 (4), 051 (4), 052 (8), 053 (2), 056 (1), 058 (11), 060 (4) |
| `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | 060 (2) |
| `docs/produkcja/ujecia/UJ07_scena5.md` (w rundzie) | 051 (4) |
| `docs/produkcja/ujecia/UJ08_blok_p2.md` | 051 (10) |
| `docs/produkcja/ujecia/UJ10_wstawka_t7.md` | 051 (2), 060 (1) |
| `docs/produkcja/ujecia/UJ11_blok_p3.md` | 051 (4) |
| `docs/produkcja/ujecia/UJ13_scena8.md` | 051 (1) |
| `docs/produkcja/ujecia/UJ14_wstawka_t5.md` | 060 (2) |
| `docs/produkcja/ujecia/UJ16_scena9.md` | 060 (5) |
| `docs/produkcja/ujecia/UJ17_scena10.md` | 060 (4) |
| `docs/produkcja/ujecia/UJ18_scena11.md` | 053 (1) |
| `docs/produkcja/ujecia/UJ19_scena12.md` (w rundzie) | 053 (11) |
| `docs/produkcja/ujecia/UJ20_scena13.md` (w rundzie) | 053 (15) |
| `docs/produkcja/ujecia/UJ21_wstawka_t1.md` | 052 (8), 053 (4) |
| `docs/produkcja/ujecia/UJ22_scena14_zero_day.md` | 053 (2) |
| `docs/produkcja/ujecia/UJ23_scena15.md` | 053 (2), 058 (1) |

Pliki, które w KANON-001 mają tylko wiersze „BEZ ZMIANY / kontrola zgodności”, ale cytują linie scenariuszy i wymagają przeliczenia numerów wg mapy (sekcja 6): `docs/produkcja/ujecia/UJ12_scena7.md`, `docs/produkcja/ujecia/UJ15_blok_p4.md` (w rundzie) oraz — ogólnie — każdy plik `ujecia/UJ02`..`UJ23` i `pakiet/A01`..`A07` cytujący `E01 L…` / `E02 L…` / `SC L…` / `SCEN L…`: dla E01 **brak przesunięć** (mapa tożsamościowa, 1263 → 1263; po wycofaniu linii nekrologu, ECHO-076); dla E02 wg tabeli w sekcji 6 (największe przesunięcia: montaż 1, 5A, 7 i okolice scen 1A, 6C, tabela czasu). Raporty `docs/analiza/` pozostają źródłami tylko do odczytu (cytują stan sprzed decyzji; nie są poprawiane).

Zmiany w UJ19, UJ20, UJ15, UJ07, UJ09 i `E01_rejestr_decyzji_kanonicznych.md` dopiero po zamknięciu ich rund (KANON-001 „Kolejność wdrożenia”, pkt 5).

---

## 10. Weryfikacja do powtórzenia przez Evaluatora (od zera)

```
cd /home/user/Zero/scenariusze
sha256sum -c MANIFEST.sha256                                # E01, E02, E03: OK
sha256sum _kopie_przed_ECHO-070/*.md                        # = stary MANIFEST: b0264c95…, 1166c23d…
git show HEAD:scenariusze/ZERO_mini_serial_E01_ADAM_rev.md | sha256sum   # = hash kopii E01
git show HEAD:scenariusze/ZERO_mini_serial_E02_EWA_rev.md | sha256sum    # = hash kopii E02
cmp ZERO_mini_serial_E03_ARES_rev.md <(git show HEAD:scenariusze/ZERO_mini_serial_E03_ARES_rev.md)
diff _kopie_przed_ECHO-070/ZERO_mini_serial_E01_ADAM_rev.md ZERO_mini_serial_E01_ADAM_rev.md      # 4 hunki: 3c3, 423c423, 1050c1050, 1108c1108
wc -l ZERO_mini_serial_E01_ADAM_rev.md _kopie_przed_ECHO-070/ZERO_mini_serial_E01_ADAM_rev.md      # 1263 i 1263
wc -l ZERO_mini_serial_E02_EWA_rev.md _kopie_przed_ECHO-070/ZERO_mini_serial_E02_EWA_rev.md        # 2110 i 2107 (+1 ostatnia linia bez \n: 2111 i 2108)
grep -c nekrolog ZERO_mini_serial_E01_ADAM_rev.md                                                  # 0
diff _kopie_przed_ECHO-070/ZERO_mini_serial_E02_EWA_rev.md ZERO_mini_serial_E02_EWA_rev.md
grep -c -E "Katarzyn|~58|Kim jest|osiemnaście lat|KILKA LAT PO|T MINUS 2 DNI|Widz jeszcze tego nie wie" ZERO_mini_serial_E0[12]_*_rev.md   # 0 + 0
```

Znane celowo pozostawione stare brzmienia (z uzasadnieniem w sekcjach 3-4): `WICEPREMIER WOLSKA` w E02 L115 (K8), `MINISTER …` w E02 (DO_DECYZJI), `Format: ok. 65 minut` w E02 L3 (DO_DECYZJI), `T MINUS 1 DZIEŃ` w E01 L1140 (K1).

DEPLOY/PUSH: NIE WYKONANO. Brak zmian w gicie (żadnych commitów).
