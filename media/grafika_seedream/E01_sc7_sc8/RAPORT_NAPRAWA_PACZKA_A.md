# RAPORT NAPRAWA PACZKA A (sc. 7-8), 0 USD

**Nowy wycinek:** `ref_pochodne/WYC_K1_pokoj_drzwi_tablica.png` (2360x1328, crop bazy K1, meta z SHA). Jedno ujęcie ma brązowe drzwi z ciemną ościeżnicą (lewo), blat z lampą (tył), tablicę (prawo) i dwa krzesła; okien brak (za kamerą). Zastępuje K1_TAB w 6 klatkach (ref `K1_POKOJ`, rola: układ wygrywa ze słowami). Nowy wariant ROOM `lab_K1` i kamera `K1b`: bez okien, lewa ściana gładka z jednymi drzwiami, tył tylko blat; cztery frazy ECHO-263 zachowane.

**Per klatka (słowa):**
- UJ8-01 (495): dopisane „no third chalk, no grey or green stick…, one eraser at the far right”; Avoid: trzecia kreda.
- UJ8-02 (650, ostatnia próba): Vera LEWA bliżej, Marek PRAWY dalej; krzesła za ludźmi, żadne bliżej; okna tylko za kamerą; kredy tylko w rękach, półka pusta; K1_POKOJ ma pierwszeństwo.
- UJ8-03 (623): refy K1_POKOJ i K1_DRZWI; drzwi brązowe, nigdy białe; jedna biała kreda, żadna luzem na półce; dwa krzesła; Avoid: but na podłodze, białe drzwi.
- UJ8-05/06 (638): okna usunięte z ROOM; drzwi bliżej kamery; tył tylko blat; zbliżona dwójka z piersi; Vera bliżej; Marek jedna biała kreda; dwa krzesła.
- UJ8-09 (549): tylko Vera, bez nóg, butów, sylwetki Marka i drugiego krzesła; za nią pusta podłoga i blat.
- UJ8-17 (617): drzwi z SHOT usunięte; „exactly ONE door… frame-left; far wall behind Marek has NO door”; Avoid: second door.

**Weryfikacja:** dry-run: błędy 0, sieć 0, wszystkie ≤650 (zapisano ZLECENIA_P0 jako pochodną). `macierz_zaleznosci check`: DIFF RAZEM = 0. `skan_zestawu`: błąd 0.

**Ryzyka:**
1. Karta UJ8-17 pisze drzwi „w głębi na środku”; wg zlecenia, bazy K1 i EVAL poprawka daje drzwi z lewej. Odstępstwo od karty, do decyzji Final Control.
2. UJ8-02 ma zapas 0 słów; kolejne dopiski wymagają cięcia.
3. Baza K1 ma krzesła blisko kamery; UJ8-02 każe je dać za ludźmi, ref i tekst mogą się kłócić.
