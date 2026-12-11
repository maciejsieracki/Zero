# EVAL klipy lokalne sceny 7 (zamrożenie klatki): UJ8-01, 04, 19, 25

Kolejność: karta ujęcia i okna mowy, klatki (początek, środek, koniec, plus usta co 0,3 s w oryginale), porównanie z klatką START, SHA, dopiero potem RAPORT_LOKALNE_POPRAWKI_SC7.md. Zakres: bez dźwięku, 854x480. Skala, kadr, gest, drobna mimika pomijalne (ECHO-290/291).

Weryfikacja zbiorcza: SHA wyników zgodne z .meta.json (01 82409698, 04 94030985, 19 74cec53a, 25 716253ad); SHA źródeł zgodne z meta, oryginały bez zmian (git czysty). Mapowanie montażu poprawne, `zloz_sc7.sh --dry-run` OK (UJ8-09 OCZEKUJE, jak wcześniej). Długości pokrywają oś (01 i 19: 97, 04: 211, 25: 124 klatki).

| ID | werdykt |
|---|---|
| UJ8-01 | PASS |
| UJ8-04 | FAIL |
| UJ8-19 | PASS |
| UJ8-25 | FAIL |

## UJ8-01: PASS
Cały klip to klatka 0 (różnice max 3 poziomy, kodowanie), czyli START: tablica, lampka z lewej, okno z prawej, dwa puste krzesła, bez kreski. Karta: "nieruchomy schemat, nic się nie rusza", więc zamrożenie jest zgodne i fabularnie bezpieczne (wstawka z napisem w montażu). Uwaga kosmetyczna: martwy kadr bez ziarna i migotania lampki.

## UJ8-19: PASS
Klatka 0 = START stanu B (strzałka i żółty znak, kartki na biurku), bez kreski. Karta: "nieruchomo". Akceptowalne, jak UJ8-01. Kartki na biurku względem UJ8-01 to drobne wyposażenie (pomijalne).

## UJ8-04: FAIL
Wbrew oczekiwaniu zamrożony jest CAŁY klip (211 identycznych klatek z klatki 171), nie tylko ogon. Zbliżenie Marka z zamkniętymi ustami (uśmiech, ręka z kredą w rogu) przez 8,79 s, a okno mowy to 2,00 do 8,43 s: 6,4 s kwestii z dźwięku na nieruchomej twarzy, widoczne jako głos z offu na zdjęciu. Klatka różni się też od START (uśmiech zamiast powagi). Oryginał miał żywą mimikę i ruch ust do ok. 6,8 s, cięcie do innego pokoju dopiero po klatce 171 (7,125 s); ta żywa część została wyrzucona.
Zalecenie: poprawka montażowa, 0 USD. Wersja v2: klatki oryginału 0 do 171 na żywo, potem przytrzymanie ostatniej klatki ok. 1,67 s (zostaje ok. 1,5 s zamkniętych ust na końcu kwestii, wada kosmetyczna). Płatny regen (ok. 0,67 USD, 10 s) tylko jeśli v2 nie przejdzie, z ryzykiem ponownego cięcia.

## UJ8-25: FAIL
Ten sam błąd: cały klip (124 klatki) to klatka 112, Aga i Vera z zamkniętymi ustami, a Aga mówi 1,51 do 5,15 s (3,64 s). Oryginał miał otwarte usta Agi ok. 2,0 do 4,4 s i czyste klatki do 4,67 s; zamrożenie wyrzuciło żywy ruch, zostawiając tylko skutek cięcia.
Zalecenie: v2 montażowe, 0 USD: klatki 0 do 112 na żywo plus przytrzymanie ok. 0,5 s. Po poprawce oczekiwany PWN (start ust ok. 0,5 s po dźwięku, koniec ok. 0,7 s przed końcem kwestii, wada generatora). Regen (ok. 0,47 USD, 7 s) zbędny.

## Uwagi
Raport operatora trafnie opisuje zamrożenie całego klipu; błąd leży w decyzji, nie w opisie. Przepis na v2: zmienić PLAN w skrypcie (żywe klatki plus ogon).
