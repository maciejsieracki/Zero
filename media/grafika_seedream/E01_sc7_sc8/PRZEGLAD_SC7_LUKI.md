# PRZEGLAD SC7 LUKI (UJ8-*, 2026-12-11, odczyt plików)

Źródła: KARTY_UJEC_P2.md (sek. 4, 30 ujęć; UJ8-05/06 to jeden klip, razem 29 klipów), ZLECENIA_P0, STAN, bramka_klatek.py, INWENTARZ, DECYZJE.

Skróty: P = media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/ (ostatnia runda wg STAN); W = media/grafika_wyniki/E01_sc7_sc8/; A = zaakceptowana, Z = z zastrzeżeniem.

## Wniosek
Siedem klatek spoza ZLECENIA_P0 jest potrzebnych (każde ujęcie ma START), ale sześć jest już zaakceptowanych w starszym potoku, a siódma ma obraz bez formalnego odbioru. Żadna nie wymaga generacji. KONIEC karta każe robić tylko w trybie klatek (UJ8-07, 15, 17, 23, 24, 27); w pozostałych „Koniec: jak start”, więc drugiej klatki nie ma.

## Klatki spoza ZLECENIA_P0
|Ujęcie|Obraz|Status|
|---|---|---|
|10 START|W eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png|A (bramka, FC r3)|
|20 START|W poprawki_paczka_02/UJ8-20_START_R3/E01_SC07_UJ8-20_start_v3.png|A (bramka, odbiór)|
|22 START|W eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png|A (bramka)|
|25 START|W poprawki_paczka_01/E01_SC07_UJ8-25_start_v2.png|A (bramka); głos Agi to osobna sprawa, nie klatka|
|26 START|W eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png|A (bramka)|
|30 START|W eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png|A (bramka)|
|14 START|W paczka_02_16_do_weryfikacji/E01_SC07_UJ8-14_start.png|obraz dobry, bez odbioru: WAIT procesowy (brak pliku natywnego i masek, DECYZJE w. 1231–1233, 1646). Drzwi po lewej, zgodnie z K4 w promptach P0. Nie wymaga generacji|

## Pozostałe ujęcia (w ZLECENIA_P0)
|Ujęcie|Obraz|Status|
|---|---|---|
|01 S|P UJ8-01_START_5.5 r3_lokalny|A|
|05/06 S, 24 S (r1), 13 S (r2_lokalny)|P (jw.)|A|
|02, 03, 04, 07 S i K, 08, 11, 15 S i K, 16, 17 S i K, 19, 21, 23 S i K, 24 K, 27 S i K, 29|P, ostatnie rundy wg STAN|Z lub A (19 bez wpisu FC)|
|09 S|P r2_lokalny: FAIL, bez kandydata|BRAK — wymaga decyzji właściciela (wyjątek ECHO-263 lub r3 płatna), potem generacji|
|12 S|W poprawki_paczka_01/uj8_12_v3 (FAIL: blat, listwa, szew)|BRAK — wymaga generacji lub retuszu lokalnego (ECHO-263 nie dopuszcza płatnej przed lokalną)|
|18 S|P r2 (PWN); r3 FAIL|BRAK zaakceptowanej — wymaga generacji (r3 ostatnia runda), w razie porażki przyjąć r2 jako Z|
|28 S|P r5 (FAIL r6)|BRAK zaakceptowanej — retusz lokalny wg EVAL, inaczej r5 jako Z|

## Liczby
Ujęć 30 (29 klipów); START dla każdego, KONIEC dla 6. Klatek wymaganych 35. Spoza P0 zbędna generacja: 0. Faktycznie brakujących: 4 (09 S, 12 S, 18 S, 28 S). Z nich bez żadnego użytecznego obrazu: 09 S i 12 S.
Różnica względem STAN: 28 klatek w P0 + 7 spoza P0 = 35.
