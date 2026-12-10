# Zlecenie: DOKI-sc9-12-KOSMETYKA-2

- **Wyzwalacz:** ECHO-262; zastrzeżenia FC 667349d (DOKI-sc9-12-ECHO-SYNC) i EVAL a11ee9a.
- **GOAL:** docs/produkcja/DECYZJE_DO_WLASCICIELA_sc9-12.md przestaje zawierać nieaktualne lub ucięte zapisy: (1) ODCZYT ORKIESTRATORA przy Q38 dopełniony dosłownie z autobot/DECYZJE.md l. 914; (2) kroki przy Q38/Q39 opatrzone dopiskiem o stanie faktycznym (KARTY-sc8-D6B przyjęte — DEC l. 999; D2 odblokowane — DEC l. 1275) bez zmiany treści rozstrzygnięcia; (3) nagłówek sek. 2 „BLOKADY” zmieniony tak, by nie sugerował otwartych blokad; (4) „w BLOKADZIE Q43” przy Q50, Q69 i w kosztach zastąpione stanem po ECHO-228 (warunek BV1–BV4); (5) l. 3 bez niezręczności „po ECHO-221” obok ECHO-231.
- **Allowlista:** tylko ten plik + raport docs/produkcja/wideo/RAPORT_DOKI_sc9_12_KOSMETYKA_2_r1.md. Operator nie zmienia zlecenia.
- **Reguła przeciw samooszukiwaniu:** każdy dopisek o stanie musi mieć numer linii DEC sprawdzony grepem w tej rundzie (nie przepisany z FC/EVAL); zakaz zmiany liter, wariantów, kosztów liczbowych i pytań otwartych (Q47+); każda zmiana ze śladem „[popr. …]”.
- **Kryterium binarne:** diff obejmuje tylko punkty 1–5; ODCZYT przy Q38 identyczny znak w znak z DEC l. 914; nigdzie w pliku nie ma „w BLOKADZIE Q43”; macierz DIFF = 0, skan błąd = 0.
- **Procedura naprawcza:** jeśli stan faktyczny wymaga oceny merytorycznej (np. czy BV1–BV4 spełnione) — nie rozstrzygać, zapisać „czeka na BV1–BV4” i zgłosić.

## Runda 2 (po FC 7faed5c ODRZUCONA)
- **Wyzwalacz:** powrót po FAIL, runda 2/3, ten sam ID.
- **Zakres:** wyłącznie dwa dopiski przy Q38 (sekcja i wiersz tabeli). Treść według FC: „wzorce A–D zatwierdzone (DEC l. 1271); UJ8-25, -27, -28 odblokowane (l. 1275, zawężone l. 1338); UJ8-24 KONIEC i UJ8-29 czekają na UJ8-24 START v2 (l. 1330, 1338)”, ze śladem „[popr.]”. Pozostałe zmiany r1 zostają.
- **Reguła przeciw samooszukiwaniu:** każdy numer linii DEC sprawdzony grepem w tej rundzie i zacytowany w raporcie (cytat ≤ 1 zdanie); sprawdzić także, czy po l. 1338 nie ma jeszcze późniejszego wpisu o UJ8-24 START v2 (jeśli jest — opisać stan faktyczny z tym wpisem).
- **Kryterium binarne:** diff r2 tylko w dwóch dopiskach przy Q38; każdy fakt przypisany do linii DEC, która go zawiera; macierz DIFF = 0, skan błąd = 0.
