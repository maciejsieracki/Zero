# Poprawka promptów kuchni (UJ8-21, UJ8-23, UJ8-28)

Problem: FAIL oceny UJ8-28; model rysował kuchenkę gazową z okapem i szafkami wiszącymi, stalowy czajnik i garnek bez pokrywki.

Sprawdzone: obraz M10_mirrored.png (kuchenka elektryczna ze spiralami, czarny czajnik, garnek z pokrywką, brak okapu i szafek wiszących) oraz KARTY_UJEC_P2.md (kuchenka elektryczna, garnek z pokrywką, czajnik).

Zmiana w prompty_P0_sc7_sc8.py (JSON przegenerowany):
- ROOM 'kit': "electric stove with black spiral coil burners at the left, ONE pot WITH lid and ONE black enamel kettle; no range hood, no wall cabinets, no gas burners".
- Avoid dla pokoju 'kit': "range hood, gas stove, steel kettle, wall cabinets" (nowa stała AVOID_KIT).

Zmienione klatki (wszystkie 9 kuchennych, paczka C): UJ8-21_START, UJ8-23_START, UJ8-23_KONIEC, UJ8-24_START, UJ8-24_KONIEC, UJ8-27_START, UJ8-27_KONIEC, UJ8-28_START, UJ8-29_START. Reszta promptów bez zmian (diff JSON dotyczy tylko tych 9).

Słowa: max 650 (UJ8-29_START, było 624); pozostałe kuchenne 477-557. Wszystkie ≤650.

Uwaga: UJ8-29_START ma w treści zdanie o pokrywce leżącej na blacie (zgodnie z kartą); ROOM mówi o garnku z pokrywką, więc to stan zmieniony w tej klatce. Do oceny przy kolejnej rundzie.

Kontrole: dry-run zleceń bez --generuj: błędy kompletności 0, zadania sieciowe 0; macierz_zaleznosci check: DIFF RAZEM = 0; skan_zestawu: błąd 0. Stare obrazy nietknięte; rejestr, log, licznik rund niezmienione. Nie generowano.
