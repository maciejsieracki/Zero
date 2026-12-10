# FC r1: BRAMKA-ODBIORY-UJ8-20-UJ9-17

**WERDYKT: PRZYJĘTA Z ZASTRZEŻENIEM** (runda 1 z 1, licznik zgodny: istnieją tylko RAPORT_r1 i EVAL_r1). READY_FOR_DEPLOY nie wystawiam.

**GOAL:** w zleceniu, raporcie i EVAL identyczny; spełniony. Zlecenie istnieje w autobot/zlecenia/.

## Sprawdzone od zera (wytwór 7ac1fc0)
- Bramka: 8/8 ZEZWOLENIE (6 starych plus UJ8-20 i UJ9-17).
- Kopia z jednym zmienionym bajtem: ODMOWA dla UJ8-20, UJ9-17 i, kontrolnie, UJ8-22 (SHA różny). Pliki przywrócone, po teście OK.
- STATUS: diff = dokładnie 2 nowe wiersze sek. A, ID w pierwszej komórce. Reguła bramki bez zmian (DT-STATUS-A-WPIS zachowana).
- test_zlecenia_G.sh: 2 FAIL (UJ9-06 653 słowa, UJ9-07 670, limit 650), istniejące wcześniej.
- Werdykt Evaluatora opiera się na artefaktach; nie ukrywa uwag o GOAL, dowodzie, zakresie ani granicach (zarzut 1 i 7 jawne).

## Najsłabszy węzeł
Zakres: Operator sam rozszerzył allowlistę (2 skrypty i JSON, 168 podmian) bez decyzji, a przesunięcie cytowań wykonał mechanicznie i niedokładnie (dwa zepsute zakresy). Zlecenie dopuszczało aktualizację cytowań, ale nie wskazywało tych plików.

## Zastrzeżenia: do osobnego tematu
1. Zarzut 1: rozszerzenie allowlisty. Uznane za uzasadnione (przesunięcie nieuniknione, zlecenie dopuszczało aktualizację cytowań). Na przyszłość zgłaszać jako decyzję.
2. Zarzut 2 i 3: zlecenia_seedream_G.py:16 („306-335”, powinno 306-337) i zlecenia_seedream_sc7_sc8.py:249 („106-105”). To cytaty w komentarzu i tekście uzasadnienia, bez wpływu na bramkę ani na ZEZWOLENIE/ODMOWĘ. Zlecenie: „POPRAWKA-CYTOWAN-STATUS-SC7-SC8: naprawić zakresy, przegenerować ZLECENIA_sc7_sc8.json (54 cytaty), usunąć „brak kotwicy” (w. 99), uzupełnić cytaty z pkt 5 EVAL (bramka:43, spec_sc7_flash480.json:472, README, PROMPTY_PILOT_G, INWENTARZ, DECYZJE:1643); dodać test spójności cytatów”.
3. Zarzut 6: test UJ9-06/07 oczekuje „MARTA_SC2 brak pliku”, a plik istnieje; zielony tylko przez limit słów. Zlecenie: „TEST-G-UJ9-06-07: zaktualizować oczekiwanie testu i rozstrzygnąć limit 650 słów (skrócić prompty lub zmienić limit decyzją)”.
4. Zarzut 7: konflikt z niezatwierdzonymi zmianami PODPIECIE w głównym drzewie. Scalić po ich zatwierdzeniu, bez ruszania cudzych zmian.

## Zastrzeżenia: blokujące
Brak dla samej bramki i STATUS. Uwaga: skrypt sc7_sc8 nadal odmawia („brak kotwicy”, stan sprzed 7ac1fc0); zanim ten skrypt posłuży do generacji, wymagany jest pkt 2 powyżej. Nie blokuje to przyjęcia wpisów ODBIORY.

Nie sprawdzano klatek wizualnie ani deployu; nic nie wdrożono.
