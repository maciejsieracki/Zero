# EVAL montażu sceny 7 v12, runda 2 (ECHO-370)

Evaluator niezależny, 0 USD. Pomiar własny od zera (OpenCV, ffmpeg, numpy).

**Werdykt: PASS**

## Punkty z rundy 1
Runda 1 nie zgłosiła wad, więc nie było czego naprawiać. Została jedna uwaga do pokazu: zapytać właściciela, czy wyjście Very za kadrem mu odpowiada. To pytanie do właściciela, operator go nie zamyka. Uwaga pozostaje otwarta.

## Obraz
- Plik ma 3516 klatek (v11b 3547 − 31), 24 kl./s, 146,500 s, 854×480.
- Klatki 0–2084 są takie jak w v11b (największa różnica 1,0, to kodowanie). Od klatki 2086 v12 równa się klatce +31 v11b (różnica 0,0 w całym zakresie).
- W miejscu przeskoku jest jedno twarde cięcie, klatka 2086 (różnica 49,9): Vera idzie do drzwi, potem Marek przy lampie. Przeskoku „jak Matrix” nie ma. Kolejne cięcia są przy klatkach 2112 i 2138, tak jak w v11b.
- W ujęciu Marka przy klatce 2099 jest szybki ruch: podnosi kartki (różnica 8,2). Był już w v11b i nie wynika z cięcia. Właściciel go nie zgłaszał.

## Dźwięk
- Korelacja z v11b przy 30, 80, 95, 110, 130 i 145 s: opóźnienie 0 próbek (po cięciu przesunięcie −1,2917 s). Obraz i dźwięk są zsynchronizowane.
- W miejscu cięcia poziom wynosi −46,4 dBFS. Największy skok próbki to 0,0006, mniej niż w tle (0,0011). Nie ma kliknięcia.
- Głośność −21,7 LUFS (przyjęty wyjątek), szczyt −1,9 dBFS.

## Kontrole
Macierz: DIFF RAZEM = 0. Skan zestawu: kod 0.
