# EVAL — REF-sc7-sc8-INWENTARZ, runda 1 (wytwór ac0a5fc)

**STATUS: FAIL**

**GOAL:** sprawdzić inwentarz własnym przeszukaniem (G, BR, KP2, KS8, DEC, klatki sc. 2 i 6).

**Weryfikacja:** allowlista TAK, sekrety brak, macierz DIFF RAZEM = 0, skan polecenie (błąd) 0. Koszty P1–P7 poprawne (1,281 USD).

## Uwagi blokujące
- **B1. Kryterium binarne FAŁSZ: brak rekwizytów z G.** Nie mają wierszy:
  - kuchnia: 3 kartki i wydruk, talerz, kubek, łyżka, tabliczka lodówki;
  - laboratorium: kreda w rękach, stos kartek (UJ8-18);
  - sala PSE: długopis, słuchawki, smartfon i mysz Marty (G w. 326, BR w. 138).

  Wszystkie są na przyjętych klatkach (UJ8-22/-25/-26/-30, UJ7-04), więc generacja niepotrzebna.
- **B2. Błędne przypisy.**
  - „FC GRAF-API-009 w. 25” to wzmianka, nie odbiór UJ7-01. Poprawnie: DEC w. 510 i OCENA_klatek_S6_runda7 w. 39.
  - „DEC w. 1223” to nagłówek. Treść jest w w. 1224–1231.
  - „FC_r3 w. 9” to suma SHA. Werdykt jest w w. 5.
- **B3. P7 łamie ECHO-260.** Przyjęte wideo sc. 2 (DEC w. 129) pokazuje Martę stojącą w tej samej kurtce i z kokiem (S2-A, S2-I). Wystarczy klatka z wideo za 0 USD.
- **B4. Pominięte DU-1** (G w. 337): widok z okna w UJ9-04, -05 i -10.

## Uwagi kosmetyczne
- Tomek jest przyjęty przez wideo sc. 2 (S2-B, S2-F, strój zgodny z BR w. 112). Klatka z wideo za 0 USD, jak przy szafie.
- Nie wspomniano nieprzyjętych M09 `widok_E/N/W`.
- P5: dołączyć sam `PL_widok_S_v5`, nie całą planszę.

## S1–S8 (wszystkie istnieją w podanych wierszach)

| S | Kto rozstrzyga | Uzasadnienie |
|---|---|---|
| S1 | technicznie | rozstrzyga ECHO-260 |
| S2 | technicznie | film jest prawdą (ECHO-111), przyjęte sc. 2 i 6 pokazują kurtkę |
| S3 | technicznie | ciągłość z UJ7 |
| S4 | właściciel (wygląd) | – |
| S5 | właściciel (wygląd) | potwierdzona na pikselach: `widok_S` i v5 to telebim, krótkie okno, szklane drzwi; tylnej ściany brak |
| S6 | technicznie | A05 to PROPOZYCJA |
| S7, S8 | technicznie | – |

**Przeoczone:**
- N1. DU-1, czyli Pałac Kultury w oknie. Rozstrzyga właściciel.
- N2. Tomek jest w UJ9-01 (karta i obraz v2), ale wiersz G nie ma dla niego wejścia. Sprawa techniczna.

## Co naprawdę trzeba wygenerować
- P1–P3, laboratorium K1, K2, K4 (M09 nie występuje wcześniej): 0,483 USD.
- P4, tablica w stanie B: 0,129 USD.
- P5, tylna ściana PSE, dopiero po decyzji o S5: 0,153 USD.
- P6, dyżurna, chyba że właściciel przyjmie `DYZURNA_30_*`: 0,363 USD.

Razem 1,128 USD (bez P6: 0,765 USD). Marta stojąca i Tomek: klatki z sc. 2 za 0 USD.
