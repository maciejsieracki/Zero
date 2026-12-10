# Zlecenie: DOKI-sc9-12-KOSMETYKA-2

- **Wyzwalacz:** ECHO-262; zastrzeżenia FC 667349d (DOKI-sc9-12-ECHO-SYNC) i EVAL a11ee9a.
- **GOAL:** docs/produkcja/DECYZJE_DO_WLASCICIELA_sc9-12.md przestaje zawierać nieaktualne lub ucięte zapisy: (1) ODCZYT ORKIESTRATORA przy Q38 dopełniony dosłownie z autobot/DECYZJE.md l. 914; (2) kroki przy Q38/Q39 opatrzone dopiskiem o stanie faktycznym (KARTY-sc8-D6B przyjęte — DEC l. 999; D2 odblokowane — DEC l. 1275) bez zmiany treści rozstrzygnięcia; (3) nagłówek sek. 2 „BLOKADY” zmieniony tak, by nie sugerował otwartych blokad; (4) „w BLOKADZIE Q43” przy Q50, Q69 i w kosztach zastąpione stanem po ECHO-228 (warunek BV1–BV4); (5) l. 3 bez niezręczności „po ECHO-221” obok ECHO-231.
- **Allowlista:** tylko ten plik + raport docs/produkcja/wideo/RAPORT_DOKI_sc9_12_KOSMETYKA_2_r1.md. Operator nie zmienia zlecenia.
- **Reguła przeciw samooszukiwaniu:** każdy dopisek o stanie musi mieć numer linii DEC sprawdzony grepem w tej rundzie (nie przepisany z FC/EVAL); zakaz zmiany liter, wariantów, kosztów liczbowych i pytań otwartych (Q47+); każda zmiana ze śladem „[popr. …]”.
- **Kryterium binarne:** diff obejmuje tylko punkty 1–5; ODCZYT przy Q38 identyczny znak w znak z DEC l. 914; nigdzie w pliku nie ma „w BLOKADZIE Q43”; macierz DIFF = 0, skan błąd = 0.
- **Procedura naprawcza:** jeśli stan faktyczny wymaga oceny merytorycznej (np. czy BV1–BV4 spełnione) — nie rozstrzygać, zapisać „czeka na BV1–BV4” i zgłosić.
