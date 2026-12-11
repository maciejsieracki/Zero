# Raport montażu sceny 7 v5 (zastępcze UJ8-09)

Operator, 0 USD, bez API. Niezatwierdzone do czasu Evaluatora i FC (ECHO-314). V1-v4 nietknięte.

## Pliki
Film `montaz/E01_SCENA07_v5_zastepcze_UJ8-09.mp4` (16,5 MB); kopia `media/E01_ADAM_do_testow/E01_SCENA07_ADAM_podglad_v5_zastepcze_UJ8-09.mp4`. Oś `montaz/os_montazu_sc7_v5.json`; skrypty `lokalne_poprawki_sc7_montaz_v5.py`, `zloz_sc7_v5.py`, `pomiar_montazu_sc7_v5.py`; pomiar `pomiar_montazu_sc7_v5.json`; offsety `offsety_kwestii_v5.json`.

## 1. P2-002 (usta Marka)
Pomiar klatkami (crop ust): do 23,04 s tylko subtelny ruch linii warg; pierwsza otwarta klatka 554 = 23,083 s (v4: głos 22,25 s, 0,83 s wcześniej). Kwestię podzielono w ciszy między frazami (23,28 s pliku, poniżej −60 dB):
- faza A offset +0,955 s (v4: +0,125): start głosu 23,08 s, różnica z ustami −0,003 s;
- faza B offset +0,78 s: pauza między frazami 0,285 s (było 0,46), koniec mowy 29,315 s, przerwa 0,10 s do P2-003 (29,417 s; precedens P2-003/004: 0,09 s). Pełne przesunięcie o +0,958 s nałożyłoby się na P2-003.
Reszta osi bez zmian (różnica audio v4/v5 tylko 22,1-29,8 s). Głos nie przyspieszony. Mowa P2-002 kończy się 0,4 s po cięciu na Verę (L-cut); w ujęciu ust Marka rusza się ok. 3 s z 6,4 s mowy (ograniczenie klipu).

## 2. Kolor wstawki Marka
UJ8-03_lokalny_v2 (v1 nietknięty): cała wstawka (15,125-19,0 s) przez colorchannelmixer 1,01/1,12/1,12, bez maski. Średnia RGB wstawki 81,3/59,0/46,8 → 80,9/64,7/50,9; sąsiedzi (Vera przed/po, UJ8-04) 80,9/64,8/51,6. Sprawdzone klatki 14,9-21,0 s: ściana mniej pomarańczowa; lampa nadal ciepła (źródło światła). Klatki r3 bez zmian.

## 3. Bez zmian
Napis „ZASTEPCZE UJ8-09 (Q25 otwarte)”, drzwi UJ8-18 (twarde cięcie), śmiech.

## Poziomy (v4 → v5)
Mowa −20,39 → −20,29 LUFS (cel −20,5 ±1); całość −21,7; TP −1,3 dBFS; 0 próbek ≥0,999; kolejność P2-001..018 zachowana; obraz 147,792 s = audio, 3547 kl.

## Testy
`zloz_sc7.sh --dry-run` (MAPOWANIE v5) kod 0; `macierz_zaleznosci.py check`; `skan_zestawu.py`: dry-run kod 0, DIFF RAZEM = 0, skan kod 0.
