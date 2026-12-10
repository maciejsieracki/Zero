# FC — KLATKI-sc7-sc8-SEEDREAM-PRZYG (HEAD 1ae0e85)

**WERDYKT: PRZYJĘTA Z ZASTRZEŻENIEM. Pilot 3 klatek (UJ8-02, UJ8-16, UJ9-01; 5.5 i 5.0-flash) może ruszyć.**

## Punkty FC
1. **Zlecenie:** plik istnieje, jedyny commit b736075. GOAL bez zmian, w RAPORT_r3 przytoczony dosłownie.
2. **ID:** to samo we wszystkich commitach r1–r3 i EVAL r1–r3.
3. **EVAL r3 a artefakty:** sprawdziłem sam pod `unshare -rn`, na kopii w scratchpadzie, z atrapą `urlopen`. 0 płatnych wywołań, 0 sieci.
   - Dry-run 5.5 i 5.0-flash: 28 zleceń, 0 błędów, 0 żądań, kod 0.
   - Pilot `--tylko UJ8-02_START,UJ8-16_START,UJ9-01_START`, `--limit-usd 1`: w obu modelach 3 próby z `Bearer proxy-injected`, 6 plików `_v1`, rejestr 0,271 USD.
   - Ponowne UJ8-16: „nigdy nie nadpisuje”, kod 2. UJ9-04 (D6): kod 2. 4 klatki: kod 2. Brak `--limit-usd`: kod 2.
   - Werdykt EVAL r3 zgadza się z wytworem.
4. **PwN a ukryte uwagi:** U1 jest opisana jawnie, nic nie ukryto. Zastrzeżenia:
   - **Z1 (UJ8-03 bez blokady technicznej).** `--generuj --pilot --tylko UJ8-03_START` przechodzi wszystkie kontrole i dochodzi do `urlopen` w obu modelach (atrapa: 1 próba, kod 5). W skrypcie nie ma odmowy dla UJ8-03, a README nie wspomina o wyłączeniu. Wyłączenie z 1ae0e85 działa tylko proceduralnie. Pilota to nie blokuje, bo UJ8-03 nie jest w `--tylko`. Warunek: Operator pilota podaje dokładnie te 3 ID. Przed każdą inną generacją UJ8-03 trzeba dodać blokadę w kodzie, wzorem `BLOKADY` (temat SEEDREAM-UJ8-03-PRZEKLAD).
   - **Z2 (decyzja 1ae0e85).** Rundy się wyczerpały, a dla UJ8-03 GOAL („gotowe zlecenie” z FIX tylko ze źródła) nie jest spełniony. Orkiestrator nie zwrócił tematu, tylko zawęził zakres wykonania. To dopuszczalne, bo decyzja jest jawna, zapisana w DECYZJE i REJESTR, z osobnym tematem i bez resetu licznika. Formalnie jest to jednak przyjęcie częściowe: 27 z 28 zleceń gotowych, UJ8-03 do poprawy.
   - **Z3.** Dry-run ignoruje `--pilot` i `--tylko`, zawsze pokazuje cały zestaw 28 zleceń. ID w `--tylko` mają sufiks `_START`. Bez niego skrypt odmawia „nieznane ID”.
5. **Licznik:** r3 z 3, „Licznika nie zeruję” (DECYZJE w. 1681). Brak cichego resetu.
6. **REJESTR:** wiersz 174 („FC w toku”, U1 → UJ8-03 wyłączona) oraz wiersze 175–176 dla nowych tematów zgadzają się ze stanem. Po tym FC wiersz wymaga aktualizacji przez orkiestratora.
7. **Granice:**
   - Jedyny wpis autoryzacji to `Bearer proxy-injected`. Brak `environ`/`getenv`, brak identyfikatorów modeli asystenta.
   - Wszystkie pliki < 1 MB.
   - Commity Operatora zmieniają tylko ten katalog. Od b736075 nic nie usunięto.
   - Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) 0.
   - `REJESTR_WYDATKOW_SEEDREAM.json`: 0 wpisów.
   - `__pycache__` jest ignorowany przez git.

## Uwagi do kolejki
U2–U6 i N8 bez zmian (SEEDREAM-PRZYG-KOSMETYKA). Do tego tematu dopisać Z3.
