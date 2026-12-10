# FC — DOKI-sc9-12-KOSMETYKA-2, runda 2

**Ocenione:** Operator 812f68b, EVAL 7e460bd (PASS-WITH-NOTES). **Werdykt: PRZYJĘTA Z ZASTRZEŻENIEM.**

## Sprawdzenia
1. Zlecenie: tylko 648ff29 i dopisek „Runda 2” (10b3907); GOAL bez zmian. ID i runda 2 spójne w zleceniu, raporcie i EVAL.
2. Zarzuty FC r1 usunięte (DEC odczytany sam): l. 1271 — wzorce A–D zatwierdzone; l. 1275 — klatki D2 odblokowane do przygotowania; l. 1330 i 1338 — UJ8-24 KONIEC i UJ8-29 czekają na UJ8-24 START v2. Oba dopiski przy Q38 przypisują każdy fakt do właściwej linii. Grep: po l. 1338 brak przyjęcia UJ8-24 START v2.
3. PwN nie ukrywa wady GOAL. „Odblokowane” znaczy zdjęcie blokady decyzyjnej D2 (l. 1275, 1338), nie ocenę jakości klatki. UJ8-25 START v2 przyjęty (l. 1348) to stan dalszy, niesprzeczny. UJ8-27 R4 BLOCK/WAIT (l. 1350) to wynik oceny, nie blokada D2. Żadne zdanie nie jest fałszywe; dopisek jest niepełny.
4. Łączny diff (d75c0c9 + 812f68b) obejmuje tylko punkty 1–5 GOAL. Liter, wariantów, kosztów liczbowych i Q47+ nie zmieniono. Każda zmiana ma ślad „[popr.]”.
5. Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) 0.

## Zastrzeżenie
Z1. Dopiski przy Q38 nie podają, że UJ8-25 START v2 jest przyjęty (DEC l. 1348) ani że UJ8-27 jest w stanie BLOCK/WAIT (l. 1350). Uzupełnić w temacie zbiorczym o przyjęciach klatek (DEC l. 1352), nie w tym temacie.
