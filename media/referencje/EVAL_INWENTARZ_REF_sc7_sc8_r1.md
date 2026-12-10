# EVAL — REF-sc7-sc8-INWENTARZ, runda 1 (wytwór ac0a5fc)

**STATUS: FAIL**

**GOAL:** sprawdzić inwentarz własnym przeszukaniem (G w. 304–335, BR, KP2, KS8, DEC, klatki sc. 2 i 6).

**Weryfikacja:** allowlista TAK (1 plik), sekrety brak, `macierz check` DIFF RAZEM = 0, `skan_zestawu` polecenie (błąd) 0. Koszty P1–P7 policzone poprawnie (suma 1,281 USD).

## Uwagi blokujące
- **B1. Kryterium binarne FAŁSZ: brak rekwizytów z G.** Nie mają wierszy: 3 kartki i wydruk Marka (UJ8-21, -23, -27, -29), talerz na podkładce, kubek ze sztućcami, łyżka Very, tabliczka lodówki (w. 321), kreda w rękach i stos kartek (UJ8-18), długopis Marty, słuchawki, smartfon i mysz (w. 326, BR w. 138). Wszystkie są na przyjętych klatkach (UJ8-22/-25/-26/-30, UJ7-04), więc nic nie trzeba generować. Brakuje tylko wierszy.
- **B2. Błędne przypisy.** „FC GRAF-API-009 w. 25” to porównanie z kanonem, a nie odbiór UJ7-01. Poprawny przypis to DEC w. 510 i OCENA_klatek_S6_runda7 w. 39. „DEC w. 1223” to nagłówek noty; treść jest w w. 1224–1231. „FC_r3 w. 9” to suma SHA; werdykt CLEAR jest w w. 5.
- **B3. P7 łamie ECHO-260.** Przyjęte wideo sc. 2 (DEC w. 129) pokazuje Martę stojącą w tej samej grafitowej kurtce i z kokiem (S2-A, S2-I). Zamiast P7 wystarczy klatka z tego wideo (0 USD).
- **B4. Pominięte DU-1** (G w. 337): widok z okna z Pałacem Kultury w UJ9-04, -05, -10. Brak pozycji i brak wpisu S.

## Uwagi kosmetyczne
- Tomek: stan powinien brzmieć PRZYJĘTY przez wideo sc. 2 (S2-B, S2-F; strój zgodny z BR w. 112), z wyciągnięciem klatki za 0 USD, tak jak przy szafie (S2-H).
- Pominięto nieprzyjęte pliki M09 `widok_E`, `widok_N` i `widok_W`. Można je dać właścicielowi do decyzji przed P1–P3.
- P5: zamiast całej planszy (2572×12040) dołączyć sam plik `PL_widok_S_v5`.

## S1–S8 (wszystkie istnieją w podanych wierszach)
- **S1:** techniczna, bo ECHO-260 już ją rozstrzyga.
- **S2:** techniczna, bo film jest prawdą (ECHO-111), a przyjęte sc. 2 i sc. 6 pokazują kurtkę.
- **S3:** techniczna, rozstrzyga ciągłość z UJ7.
- **S4:** właściciel (wygląd).
- **S5:** potwierdzona na pikselach. Na `PL_widok_S_v5` i `widok_S` z lewej jest telebim, w środku krótkie okno, z prawej szklane drzwi. Długiej tylnej ściany z oknem nie ma. Rozstrzyga właściciel (wygląd).
- **S6:** techniczna, bo A05 to PROPOZYCJA, a nie kanon.
- **S7 i S8:** techniczne.

## Sprzeczności przeoczone
- **N1.** DU-1, czyli Pałac Kultury w oknie. Rozstrzyga właściciel (scenariusz i wygląd).
- **N2.** Tomek jest w UJ9-01 (karta i obraz v2), ale wiersz G w. 326 nie daje mu wejścia z wcześniejszej sceny. Sprawa techniczna.

## Co naprawdę trzeba wygenerować
1. **P1–P3:** laboratorium K1, K2, K4 (żadna wcześniejsza scena nie pokazuje M09): 0,483 USD.
2. **P4:** tablica w stanie B: 0,129 USD.
3. **P5:** tylna ściana sali PSE, dopiero po decyzji w sprawie S5: 0,153 USD.
4. **P6:** dyżurna, chyba że właściciel przyjmie `DYZURNA_30_*`: 0,363 USD.

Razem 1,128 USD (bez P6: 0,765 USD). Za 0 USD, przez wyciągnięcie klatek z sc. 2: Marta stojąca i Tomek.

**Kierunek poprawy:** dodać wiersze z B1, poprawić przypisy z B2, usunąć P7 i dodać DU-1.
