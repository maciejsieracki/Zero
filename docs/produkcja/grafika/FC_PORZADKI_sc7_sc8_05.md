# FC PORZADKI-sc7-sc8-05 — rundy 1–2 (Final Control)

Zakres oceny:
- zlecenie `autobot/zlecenia/PORZADKI-sc7-sc8-05.md` (47c5bd0);
- nota 1ded920;
- commity Operatora: r1 05c5a6f, r2 020c22c;
- Eval r2 (r1+r2) 1318ec8: PASS-WITH-NOTES.

Punktem odniesienia jest wytwór (`POPRAWKI_PACZKA_01_sc7_sc8.md`, `REJESTR_UWAG_WIDEO_DO_KLATEK.md`), porównany ze `STATUS_WERYFIKACJI_2026-12-10.md` i z FC GRAF-API-005, -008 i -012. Przed pracą `git pull` przeszedł czysto, a `.git/MERGE_HEAD` nie było.

**WERDYKT: ODRZUCONA** (runda 2). Liczniki, pola (h), tabele §0.1 i §1, whitelista i K-004 są poprawne. Paczka nadal jednak wskazuje pliki wyniku i bazy niezgodne ze STATUS. Część tych błędów powstała w samej r2, bo poprawiono (c) i (f), a resztę sekcji zostawiono bez zmian. Pozycje P1 i P2 nie leżą poza GOAL (uzasadnienie w pkt 3).

## 1. Proces (FC 1–6)
1. **Zlecenie i GOAL.** Zlecenie 47c5bd0 (15:23:53) powstało przed r1 (15:27:13), a GOAL się nie zmienił. ID jest jedno.
2. **Poszerzenie zakresu.** Nota 1ded920 (15:27:47) powstała przed r2 (15:30:13). Operator trzymał się jej literalnie.
3. **Licznik rund:** r1 i r2. Evaluator ocenił je łącznie, co nota wprost przewidziała.
4. **Werdykt Evaluatora** opiera się na artefaktach: skrypty, `ls-tree` wszystkich gałęzi, FC 005, 006, 008 i 012. Ustalenia faktów są trafne i je potwierdzam.
5. **Klasyfikacja Evaluatora jest błędna.** Uznał P1–P3 i N1–N3 za „nie łamiące GOAL”. P2 i część N2/N3 są wprost w GOAL, a P1 jest regresją wprowadzoną przez r2 (pkt 3).
6. **Rejestr tematów,** w. 160: „w toku, runda 2 (Operator 020c22c → EVAL)”, werdykt „—”. Brakuje Eval r2 PASS-WITH-NOTES (1318ec8). Nie poprawiałem tego.

## 2. Co jest poprawne (własne sprawdzenie)
- **Pola (h).** Każda nazwa z (h) sprawdzona przez `git ls-files` i `ls-tree` na wszystkich gałęziach `origin`. Żadna nie istnieje: UJ8-01 v4, 04 v3, 11 v3, 12 v4, 23 START v3, 23 KONIEC v2, 24 START v2, UJ9-02 v3, UJ9-16 v2. Nie ma więc ryzyka nadpisania przez (h).
- **Nagłówki §3, §0.1 i §1 zgadzają się ze STATUS:**
  - UJ8-01: 4/5;
  - UJ8-12: 4/5 (v2 BLOCK według FC 005, v3 FAIL według FC 008);
  - UJ8-20: v2 = 2/5, obraz OK, WAIT procesowy, bez nowego przebiegu;
  - UJ8-23 START: 3/5;
  - UJ9-03: 2/5 według noty;
  - UJ8-25: przyjęta;
  - eksporty 22, 26 i 30 przyjęte, eksport UJ8-10 do zrobienia.
- **K-004** w polu „Wynik” podaje v2 BLOCK (FC 010), ze śladem. Pola „Stan” w K-001, K-006, K-007, K-008 i K-011 zgadzają się ze STATUS.
- **Prompty, ślady i tabele.** Bloki promptów są nietknięte (20/20). Ślady stoją poza blokami kodu. Tabele są ciągłe.
- **Skrypty:** macierz `check` daje DIFF RAZEM = 0, `skan_zestawu` daje polecenie (błąd) 0.

## 3. Dlaczego uwagi Evaluatora nie leżą poza GOAL
GOAL brzmi: „każda sekcja §3 paczki 01 oraz tabele §0.1 i §1 podają przebieg i nazwę pliku wyniku zgodne ze STATUS…, a żadne pole (h) nie wskazuje istniejącego pliku jako nowego wyniku”. Cel tematu to usunąć ryzyko złego pliku.

- **P2, §3.7 UJ8-23 KONIEC — w GOAL.** Sekcja §3 podaje tu nazwę wyniku START niezgodną ze STATUS:
  - (b): „Start from the exact bytes of the new `E01_SC07_UJ8-23_start_v2.png`”;
  - (c): „Base = START v2 (frozen)… Make it right after START v2”;
  - (d): „EDIT SCOPE: work on your new image E01_SC07_UJ8-23_start_v2.png”;
  - (g): „Diff START v2 → KONIEC v2”, „identical to START v2”.
  Według STATUS v2 ma FAIL, a następnym wynikiem START jest `_v3`. Sekcja przeczy sama sobie, bo (f) po r2 mówi „v2 … is never an input”. Rozjazd powstał w r2: przemianowano wyjście START na `_v3` i poprawiono (f), ale nie resztę §3.7.
- **P1, §3.4 UJ8-12 — regresja r2 w klatce READY.** (c) i (f) wskazują bazę `E01_SC07_UJ8-12_start_v3_native.png` (FC 008 §6). Prompt (d) zaczyna się jednak od „EDIT SCOPE: work on the attached image E01_SC07_UJ8-12_start.png from package 01”. Checklista (g) każe sprawdzać „0 changed pixels outside M1 + M2”, a M1 i M2 trafiły w r2 do śladu, więc (c) już ich nie definiuje. To nie jest stan zastany: sprzeczność utworzyła r2. Klatka jest READY (§1 „yes”, priorytet 3), więc wykonawca, który wklei (d), poda generatorowi zły plik. Nie mogę przyjąć wytworu, który w gotowej do wysłania sekcji podaje dwie różne bazy.
- **§0.6 „Chains” — ta sama klasa błędu co GOAL.** Tekst mówi „UJ8-23 START v2 → UJ8-23 KONIEC v2 → UJ8-24 START v2” i „UJ8-01 v3 is made in this file”. Mówi też, że blok 18 „waits for the acceptance of `E01_SC07_UJ8-01_start_v3.png`”. Plik v3 istnieje i ma FAIL, więc nigdy nie zostanie przyjęty; następny jest v4. Paczka wskazuje tu istniejący plik jako wynik „made in this file”.
- **„Dispatch priority” (pod §1) — w GOAL dla §1.** Wiersz podaje „(1) the four exports of section 2”, a trzy z tych eksportów są przyjęte. Pozycja „(4) UJ8-20” stoi jak klatka do wygenerowania, a §3.5 i STATUS mówią „no new pass”.
- **N3, K-003 (UJ9-03), pole „Stan”: „Autor deklaruje przebieg 4 z 5”.** Ten rodzaj pola jest w allowliście („Stan … dotyczące przebiegów”). Wpis przeczy STATUS (P02 = 1/5, następny 2/5) i decyzji z noty 1ded920. Nota pominęła K-003 przez przeoczenie, nie celowo.
- **Poza GOAL, można zostawić:** N4 (dwa obrazy Very i STYL w §3.4 (f) przy edycji lokalnej). To nieszkodliwe.

## 4. Zakres rundy 3
Większość pozycji leży poza allowlistą (prompty, (b), (c), (g), §0.6), dlatego **najpierw potrzebna jest nota orkiestratora z poszerzeniem zakresu**, a dopiero potem r3. Ślady „było → jest” z pełnym poprzednim tekstem mają stać poza blokami kodu i pod tabelami.

1. **§3.7 (b), (c), (d), (g):** bazą jest przyjęty UJ8-23 START (`_v3`, gdy zostanie przyjęty), nigdy v2. W (d) nazwa pliku w zdaniu EDIT SCOPE ma być zgodna z (f). Ślad pod blokiem kodu.
2. **§3.4 (d) i (g):**
   - EDIT SCOPE ma wskazywać `E01_SC07_UJ8-12_start_v3_native.png` i trzy obszary FIX z FC 008 §6;
   - (g) ma sprawdzać te trzy obszary i zmiany tylko w nich, bez odwołań do M1, M2 i mikroskopu z przebiegu 2;
   - treść promptu poza zdaniem EDIT SCOPE bez zmian.
3. **§0.6 „Chains”:** łańcuch ma brzmieć UJ8-23 START v3 → KONIEC v2 → UJ8-24 START v2. UJ8-01 robi się jako v4, a blok 18 czeka na przyjęcie UJ8-01 (v4 lub późniejszej).
4. **„Dispatch priority”:**
   - eksporty: tylko UJ8-10, bo 22, 26 i 30 są przyjęte;
   - UJ8-20: uzupełnić paczkę v2, bez nowego obrazu.
5. **REJESTR_UWAG K-003, pole „Stan”:** przebieg według STATUS (P02 = 1/5 FAIL, następny 2/5) i decyzji 1ded920, ze śladem deklaracji autora.
6. **N1:** w §0.1 i §1 zamienić „after #8” na „after #8 is accepted”.

Kryterium r3:
- w sekcjach §3 i w §0.6 żadna baza ani nazwa wyniku nie wskazuje pliku FAIL, nieprzyjętego albo istniejącego jako nowego;
- każda sekcja READY ma (c), (d), (f) i (g) zgodne ze sobą;
- macierz daje DIFF 0, skan daje 0.

## 5. Najsłabszy element
§3.4 UJ8-12, klatka READY o priorytecie 3: (c) i (f) wskazują bazę v3_native, a prompt (d), wklejany dosłownie, każe edytować plik z paczki 01.
