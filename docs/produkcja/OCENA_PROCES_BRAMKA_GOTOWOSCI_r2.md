# OCENA — PROCES-BRAMKA-GOTOWOSCI, runda 2

Evaluator niezależny. Wytwór: commit 63f61f33 (1 plik, 1+/1−). Podstawa: ECHO-227 z uzupełnieniem i sprostowaniem, `grafika/FC_KLATEK_sc7_sc8_P01_d.md`, brief sc. 7–8, ocena r1.

## Werdykt: **FAIL**

## Punkty

1. **Pokrycie ECHO-227 — TAK.** Sekcja 0 checklist bez zmian od r1: warunek 1 → BG-01, 2 → BG-02/BG-03, 3 → BG-04/BG-05, 4 → BG-06, „lekcje z poprzedniej sceny” → BG-07. Każdy punkt ma dowód i pole TAK/NIE; tabela pokrycia (B-238 → BG-01…BG-07) i zdanie „Najpierw bramka” są obecne.
2. **Liczba klatek = 5 — TAK co do liczby.** FC P01-d: „D6 otwarta, bloki 33–36 i 39 = HELD”; tabela FC: UJ9-04, -05, -06, -07, -10 ODRZUCONE, plus UJ9-02 i UJ9-16 (razem 7). Brief: bloki 33, 34, 35, 36, 39 = UJ9-04, -05, -06, -07, -10, dawne tło „ściana z telefonem” dla UJ9-04…07, -10 (-13 poza paczką). FC potwierdza aparat ścienny w UJ9-04 i UJ9-07. W rejestrze i checklistach nie ma już „6 klatek”. W `DECYZJE.md` historyczne „6” zostaje, z odrębnym sprostowaniem → 5 (append-only, poprawnie).
3. **Usunięcia — TAK.** Między 456cac7~1 a HEAD jedyne usunięcia to licznik „Razem 237” → 238 i podmieniony wiersz B-238.
4. **Sekrety — TAK.** Brak w diffie.
5. **Zgodność zmiany z GOAL — NIE.** Operator nie wykonał poprawki z r1 dosłownie („reszta wiersza bez zmian”). Wstawił dodatkowy fragment, który psuje zdanie:
   > „(1) 5 klatek sc. 8 (HELD D6: UJ9-04, -05, -06, -07, -10) zrobionych z telefonem ściennym; **ECHO-227 sprostowane** (wariant D6 „dodać”), który właściciel odrzucił (ECHO-224); …”

   Po wstawce „który właściciel odrzucił” odnosi się do „ECHO-227”, więc wpis twierdzi, że właściciel odrzucił ECHO-227. To nieprawda: odrzucił wariant D6 „dodać”. Dodatkowo lista klatek występuje w tym samym punkcie dwa razy. Rejestr błędów jest dokumentem dowodowym, więc fałszywe stwierdzenie w B-238 nie przechodzi.

## Pozycja do poprawy (jedna)

B-238, kolumna „Co było błędem”, punkt (1). Zastąpić fragment od „(1)” do „(ECHO-224);” tekstem:

„(1) 5 klatek sc. 8 (HELD D6) zrobionych z telefonem ściennym (wariant D6 „dodać”), który właściciel odrzucił (ECHO-224; liczba według sprostowania ECHO-227);”

Dalsza część („w FC P01-d jako HELD D6 (bloki 33–36, 39): UJ9-04, -05, -06, -07, -10, …”) zostaje bez zmian. Nic poza tym nie zmieniać.
