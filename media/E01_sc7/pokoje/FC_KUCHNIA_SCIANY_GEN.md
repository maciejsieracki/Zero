# FC: ściany kuchni sc7, etap 0D i generacja v2

**Werdykt: ZWROT** (prompty W1v2 i W4v2 przed rundą 2). 0 USD, tylko dry-run.

## Stan
- Etap 0D (rzut v5) miał ZWROT. Trzy punkty poprawiono w v6 (krzesło, „corner cabinet” w W1, linia 216 = 1,0 m). Kontrola v6: 0 niezgodności.
- Dry-run v6: zgoda JEST (ECHO-382/389), 0,279 USD na rundę. Runda 1 już wykonana: 0,129 USD z 1,00. DIFF RAZEM = 0, skan: kod 0.
- W2v2 PASS, zostaje.

## Powody zwrotu (przyczyny FAIL obrazów są w promptach)
1. W4v2: lodówka „against the wall” W4, czyli tył przy W4, a w rzucie tył jest przy W1, drzwi ku W3. Kamera „looking forward along W4” daje kadr czołowy, a nie skośny R4.
2. W1v2: lista NIE MA bez „no wall tiles”, więc za kuchenką pojawiły się płytki. Nie ma też zakazu stawiania szafki na W1.

## Do zrobienia (0 USD)
Opisać orientację lodówki i skośny kadr w W4. W W1 dopisać zakaz płytek i szafki na W1. Potem dry-run i runda 2 tylko W1 i W4.
