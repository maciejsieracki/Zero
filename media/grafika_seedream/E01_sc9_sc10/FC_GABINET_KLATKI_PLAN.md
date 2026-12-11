# FC: plan i skrypt klatek gabinetu Very (20 klatek)

## Werdykt: Z ZASTRZEŻENIEM
Wytwór (plan + skrypt) nadaje się do pilota Flash po zastrzeżeniach. Nic płatnego nie uruchomiono.

## Sprawdzone na wytworze
- Testy skryptu bez sieci: 10 OK. Dry-run: kod 0, 20 klatek, prompty 370-564 słów (limit 650), rejestr wydatków bez zmian (suma kontrolna przed i po).
- macierz_zaleznosci check: DIFF RAZEM = 0. skan_zestawu: kod 0.
- ECHO-263: git diff zlecenia_seedream_G.py i test_zlecenia_G.sh od początku prac pusty.
- Bezpieczeństwo: dry-run domyślnie; generowanie tylko z --generuj, jednym --tylko i --limit-usd do 0,50; brak nadpisywania; KONIEC wymaga START z meta tej samej pary, zgodnego SHA i statusu innego niż KANDYDAT. Tylko Bearer proxy-injected, bez kluczy i wieku liczbowego.
- Rundy: 3 na klatkę liczone z wpisów „ok” 5.5; pilot Flash 1 na klatkę poza rundami (ECHO-300); wpis „blad” blokuje ponowienie. Zgodne.
- Koszty przeliczone ze skryptu: 0,36 / 1,08 / 1,38 / maks. 4,50 USD. Zgodne, ale ceny jednostkowe to założenie z rejestru, nie rachunek.
- EVAL R2 opiera się na artefaktach (własne wycięcie BV4, próby bramki) i nie ukrywa uwagi: sam zastrzega, że FC jeszcze nie był.

## Zastrzeżenia
1. Najsłabszy punkt: przyjęcie STARTU to ręcznie wpisany status w meta; skrypt nie wymaga istnienia EVAL ani FC.
2. Plan: „20 × Flash, 3 próby” (1,08) jest nieosiągalne, skrypt dopuszcza jeden pilot. To tylko zawyżony wariant.
3. Identyfikatory modeli są w skrypcie jako parametr API; zakaz dotyczy dokumentów, plan ich nie zawiera.
4. Pilot dopuszczony dopiero po zleceniu płatnym właściciela.
