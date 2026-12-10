# FC WIDEO-SHA-KLATEK r1

**WERDYKT: PRZYJĘTA** (runda 1 z 3). Warunki poniżej są dla orkiestratora, nie zakres r2.

## FC 1–7
1. Zlecenie 88d4d26 (15:57) jest przodkiem 8b84ae4 (16:03). Plik ma jeden commit, GOAL bez zmian. Raport cytuje GOAL dosłownie.
2. ID WIDEO-SHA-KLATEK jest takie samo w zleceniu, raporcie, EVAL i rejestrze.
3. EVAL 4242d89 opiera się na artefaktach: własne testy `unshare -rn`, diff spec względem `8b84ae4^` i numery wierszy źródeł.
4. PASS-WITH-NOTES nie ukrywa uwagi o GOAL. Rozstrzygnięcia N1–N3 są niżej. N4 (cudzy plik) przyjęto w 315e7be.
5. Runda 1 bez resetu licznika.
6. Rejestr w. 165 nadal pokazuje „→ EVAL”, choć EVAL już jest. Orkiestrator aktualizuje go przy zamknięciu.
7. Bez węzłów.

## Powtórzenie FC
Test w tymczasowym worktree pod `unshare -rn`, bez płatnych wywołań. Worktree usunięty, `git status` czysty.

| Przypadek | Wynik |
|---|---|
| UJ8-25 z `--audio-echo218` | kod 2: „ODMOWA bramki … [także z --audio-echo218]”, karta P2 w. 41 |
| UJ8-10 | kod 2: „klatka bez odbioru w STATUS/FC” |
| UJ8-22 | `BRAMKA OK -> zadanie POST`, potem `Network is unreachable` |

Kod 1 przy UJ8-22 pochodzi od sieci, nie od bramki.

## Rozstrzygnięcia
- **N1: GOAL spełniony.** Bramka porównuje SHA-256 pliku z SHA, które zapisano w odbiorze. Dla UJ8-25 odbiór zawiera tylko prefiks 32-bitowy, a bramka sprawdza dokładnie tę wartość. Kod wymaga co najmniej 8 znaków hex. Wada dotyczy siły zapisu w odbiorze, nie bramki. Dziś UJ8-25 jest zablokowane w karcie.
  - **Warunek:** zanim właściciel zdejmie blokadę UJ8-25…27, sesja weryfikacyjna zapisuje pełne SHA w FC i aktualizuje `ODBIORY`.
- **N2: poza GOAL.** GOAL wylicza blokady wprost: UJ8-25…27 i UJ8-09. Warunki „przed generowaniem” to osobna sprawa, bo nie są blokadami decyzyjnymi. Chodzi o P2 w. 42 (odsłuch końcówek, m.in. UJ8-22) oraz scena6 w. 33 i w. 44.
  - **Warunek:** przed pierwszym płatnym `--generuj` UJ8-22 orkiestrator otwiera osobny temat albo listę kontrolną „warunki wstępne z kart”. Do tego czasu potrzebny jest ręczny odsłuch P2-005/008/012/013/016.
- **N3: realna luka, nie FAIL r1.** Dowód z danych: wiersz STATUS w. 25 ma w pierwszej komórce UJ8-22, a w treści „BLOCK” dotyczący UJ8-10. Mimo to UJ8-22 przechodzi.
  - Prosta poprawka „wiersz zawiera BLOCK” zablokowałaby więc poprawny odbiór. Do naprawy potrzebny jest jednoznaczny format STATUS (jeden wiersz = jedna klatka, kolumna stanu). STATUS jest poza allowlistą tego tematu.
  - Dziś zabezpieczeniem jest ręczna lista `ODBIORY` plus SHA.
  - **Warunek:** osobny temat. Do czasu jego zamknięcia cofnięcie odbioru wymaga usunięcia wpisu z `ODBIORY`, a nie samego dopisania BLOCK.

## Najsłabszy element
N3: bramka uznaje odbiór po samym ID w pierwszej komórce wiersza STATUS i nie czyta stanu wiersza. Wpisanie „BLOCK” w STATUS nie cofa więc odbioru.
