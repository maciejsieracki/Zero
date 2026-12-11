# EVAL lokalne poprawki sc7, runda 2: UJ8-04_lokalny_v2, UJ8-25_lokalny_v2

Kolejność: karta ujęcia i okna mowy, klatki (granica 171/172 i 112/113 w oryginale, arkusze v2, usta co 0,2 s), SHA, audio mowy, dopiero potem RAPORT_LOKALNE_POPRAWKI_SC7_V2.md. Bez dźwięku, 854x480. Skala, kadr, gest, mimika pomijalne (ECHO-290/291).

Weryfikacja zbiorcza: SHA wyników i źródeł zgodne z meta; oryginały i v1 bez zmian (SHA, git). Klatki żywe v2 = oryginał (różnica średnia ≤ 1,1, kodowanie). Mapowanie: 04 i 25 na v2, dry-run OK (brak tylko UJ8-09, jak wcześniej). `test_bramka_klatek.py`: 30 testów, OK, exit 0; linie KONTROLE: BŁĄD/ODMOWA to testy negatywne, nie usterka.

## UJ8-04: PWN
Żywa część (klatki 0-171, 7,17 s): ani jednej klatki innego pokoju; cięcie to 172 (różnica 43 wobec ≤ 1). Ciągłość pokoju i osoby zachowana, zamrożenie wymazane do klatki cięcia. Przytrzymanie 1,6 s (7,17 do 8,79): obraz całkiem martwy (zero ziarna, bez oddechu), ale poza ujęciem zamkniętych ust, więc widoczne, lecz tolerowalne.
Realna wada karty (generator, nie poprawka): okno ust 2,00 do 8,43 s. Usta ruszają 2,5 do 3,2 s oraz 5,4 do 6,8 s; start ok. 0,5 s później niż dźwięk, a zdanie od 3,33 s (mowa ciągła do 8,43) ma zamknięte usta przez ok. 3,7 s z 5,1 s. Lepiej niż v1 (6,4 s bez ruchu), ale to nie jest kosmetyka.
Regen (ok. 0,68 USD, 10 s) niekonieczny: bez audio generator nie gwarantuje synchronizacji; decyzja orkiestratora. FC proszony o ocenę, czy PWN nie jest za łagodne.

## UJ8-25: PWN
Żywa część (0-112, 4,71 s) czysta, bez resztek kuchni z cięcia (cięcie to 113, różnica 54). Aga mówi, usta ruszają 2,08 do 4,4 s wobec okna 1,51 do 5,15: start ok. 0,55 s po dźwięku, koniec ok. 0,75 s przed. Przytrzymanie 0,46 s z zamkniętymi ustami wygląda jak naturalna pauza, niewidoczne. Wada kosmetyczna (poza tolerancją karty 0,2 s, wada generatora). Regen zbędny.
