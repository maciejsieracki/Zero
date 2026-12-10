# FC SPEC-sc7-UJ8-10-ODSWIEZ (po rundzie 1)

**Werdykt: PRZYJĘTA Z ZASTRZEŻENIEM**

Oceniany commit: 2bc0f2e. Oceniane pliki są w HEAD bez zmian.

1. **Zlecenie i GOAL.** Zlecenie zmienia tylko commit 8a33bc9. Raport cytuje GOAL zgodnie ze zleceniem. ID i runda 1 zgadzają się w zleceniu, raporcie i EVAL.
2. **JSON (git show, porównanie własne).** Klucze top-level są bez zmian. Z 29 klipów zmienił się tylko `clips[8]` (UJ8-10). Klipy UJ8-01, UJ8-07, UJ8-11 i UJ8-22 są identyczne przed i po. Werdykt EVAL opiera się na artefaktach.
3. **N2 `placeholder`.** Pole było tylko we wpisie UJ8-10 START: `E01_SC07_UJ8-10_start_<wersja po przyjęciu>.png`. Była to nazwa zastępcza pliku, który miał powstać po przyjęciu. Generuje je `klatka()` (zbuduj_spec_sc7.py w. 48–49) wyłącznie w gałęzi OCZEKUJE. Gałąź PRZYJĘTA (w. 46) go nie tworzy, podobnie jak przy UJ8-22. Pozostałych 31 placeholderów nie ruszono. Zniknięcie pola to zamierzony skutek przyjęcia klatki, wymagany przez GOAL, a nie usunięcie poza GOAL. Nie blokuje. Raport powinien to jednak wymienić.
4. **N1.** INWENTARZ w. 8, 40, 92 i 109 przeczą w. 113 i bramce. GOAL wymagał tylko w. 12, a allowlista blokowała resztę, więc nie jest to wada GOAL. Raport i EVAL zgłaszają tę sprzeczność jawnie. PwN niczego nie ukrywa.
5. **`gotowy_do_generacji = true`** to tylko flaga w danych. Płatne wywołanie wymaga jawnych `--generuj ID` i `--limit-usd` (w. 483–491). `zloz_sc7.sh` nie wywołuje API. Nic nie uruchamia się samo.
6. **Kontrole (własne):** macierz DIFF RAZEM = 0, skan polecenie (błąd) 0.

**Zastrzeżenie:** INWENTARZ zawiera wewnętrzną sprzeczność (pkt 4). Trzeba otworzyć osobny temat INWENTARZ-UJ8-10-SYNC dla w. 8, 40, 92 i 109. Do jego zamknięcia źródłem stanu UJ8-10 jest bramka (`ODBIORY`) i w. 113, a nie te wiersze.
