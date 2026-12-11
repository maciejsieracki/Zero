# FC: ściany kuchni sc7, etap 0B (ECHO-380/381/383)

**Werdykt: ZWROT** do operatora. Płatna generacja wstrzymana, pliku zgody nie zakładać.

## Potwierdzone
- Uwagi ECHO-380 i rozstrzygnięcia ECHO-383 są w tabeli v3, na rzucie i w promptach. Referencje ścian to tylko M10 (kształt, styl), przerwa 0,6 m wszędzie.
- Dry-run: 0 zadań sieciowych, brak pliku zgody, `--generuj` odmawia. Kosztorys 0,837 USD przy 3 rundach mieści się w 1,00 USD (ECHO-382).
- Macierz DIFF RAZEM = 0, skan zestawu: kod 0.

## Powody zwrotu (potwierdzam EVAL 0B FAIL, od tamtej pory brak poprawek)
1. Lewy brzeg R1 przecina kuchenkę: na wysokości palnika (y=405) leży przy x≈225, a front kuchenki sięga x=254. Prompt W1 mówi „stove is outside the frame”. Przeczy to też klatkom UJ8-24/28.
2. Stół (490, 410, promień 55) jest w wachlarzu R4. Linia wzroku na lodówkę mija jego środek o ok. 0,3 m, więc stół zasłania lodówkę. Prompt W4 zakazuje stołu, a ECHO-380 wymaga wolnej lodówki.

Po poprawce R1 i R4 (albo list i promptów): ponowny EVAL, potem FC.
