# PRZEGLAD SC7 STAN (UJ8-*, 2026-12-11, odczyt plików)

Skróty: S=START, K=KONIEC, PWN=PASS-WITH-NOTES, L=retusz lokalny 0 USD, A=ZAAKCEPTOWANA, Z=Z ZASTRZEŻENIEM. Pliki w wyniki/przejecie/ (sufiks _rN lub _rN_lokalny). FC: A/Z/ZW=zwrot, brak=nie ma wpisu FC.

|Klatka|Plik|Rundy|Ostatni EVAL|FC|Status|Następny krok (kto)|
|---|---|---|---|---|---|---|
|01S|r3_lokalny|3|PWN|A|A|brak|
|02S|r3|3|PWN|Z|Z|brak|
|03S|r2|2|PWN|Z|Z|brak|
|04S|r3_lokalny|3|PWN|Z|Z|brak|
|05-06S|r3|3|PWN|A|A|brak|
|07S|r2_lokalny|2|PWN|Z|Z|brak|
|07K|r2|2|PWN|Z|Z|brak|
|08S|r3|3|PWN|Z|Z|brak|
|09S|brak kandydata|2|FAIL (r2_lokalny)|brak|CZEKA NA WŁAŚCICIELA|decyzja: wyjątek ECHO-263 (kadr bez krzeseł) czy r3 płatna (właściciel)|
|11S|r2|2|PWN|Z|Z|brak|
|12S|brak|0|brak|brak|W TOKU|edycja lokalna (Operator); płatnie dopiero po nieudanej|
|13S|r2_lokalny|2|PWN|A|A|brak|
|15S|r1|1|PWN|Z|Z|brak|
|15K|r1|1|PWN|A|A|brak|
|16S|r2|2|PWN|Z|Z|brak|
|17S|r3|3|FAIL, przyjęta ECHO-284|brak|Z|brak|
|17K|r2|2|PWN|brak|Z|FC (opcjonalnie)|
|18S|r2 (r3 w toku)|3 (licznik)|PWN r2|ZW|W TOKU|generacja r3, potem EVAL (Operator, Evaluator)|
|19S|r2_lokalny|2|PASS|brak|A|FC (opcjonalnie)|
|21S|r3|3|PWN|Z|Z|brak|
|23S|r2|2|PWN|Z|Z|brak|
|23K|r2|2|PWN|ZW (r1)|Z|brak|
|24S|r1|1|PWN|A|A|brak|
|24K|r1|1|PWN|Z|Z|brak|
|27S|r1|1|PWN|Z|Z|brak|
|27K|r2|2|PWN|ZW (r1)|Z|brak|
|28S|r5 (najlepszy)|6|FAIL (r6)|Z (r3)|W TOKU|retusz lokalny wariant A wg EVAL, potem EVAL (Operator)|
|29S|r1|1|PWN|Z|Z|brak|

Razem 28: A 6, Z 18, W TOKU 3, CZEKA NA WŁAŚCICIELA 1, NIEROZPOCZĘTA 0.

## Blokady sceny 7 (4 klatki bez przyjętego pliku)
1. 09S: odpowiedź właściciela; w plikach to jedno pytanie o wyjątek, wariantów A/B/C nie znalazłem.
2. 18S: r3 to ostatnia runda, brak wpisu r3 w rejestrze.
3. 28S: r6 FAIL, plik retuszu nie istnieje; bez niego zostaje r5 z zastrzeżeniami.
4. 12S: brak jakiegokolwiek pliku.

## Rozbieżności
- Licznik 18S=3 jest tylko w niezacommitowanej kopii roboczej (razem ze zmianami zleceń i promptów), rejestr kończy na r2.
- 17K i 19S nie mają wpisu FC; 19S uznana za przyjętą wg notatki orkiestratora.
- FC paczki C (28S r3 do decyzji, limit 7 USD) wyprzedzone przez ECHO-280/285.
- Zlecenia P0 nie obejmują UJ8-10, 14, 20, 22, 25, 26, 30; pominięte.
