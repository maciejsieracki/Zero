# EVAL WIDEO-SHA-KLATEK r1 (Operator 8b84ae4)

**WERDYKT: PASS-WITH-NOTES.**

Testy: tymczasowy worktree, `unshare -rn`, zero płatnych wywołań.

## Kryteria
1. **TAK.** `--generuj` kończy się kodem 2 i komunikatem „ODMOWA bramki”, zanim padnie `import urllib`:
   - UJ8-25, -26, -27: blokada karty, w. 41;
   - UJ8-09: blokada karty, w. 39;
   - to samo z `--audio-echo218`;
   - UJ8-10, UJ8-02, UJ9-01: „bez odbioru”.

   Odmowa też dla: UJ9-15 +1 B, UJ8-22 obcięty, usunięty wiersz STATUS sek. A.
2. **TAK.** UJ8-22 i UJ9-15 kończą się na `BRAMKA OK -> zadanie POST`, a potem `Network is unreachable`. Para UJ8-22+UJ8-25: odmowa całości.
3. **TAK.** Gotowe są tylko UJ8-22, UJ8-30 i UJ9-15. Wszystkie klipy z pkt 1 mają false.
4. **TAK.** Blokady są czytane z A0.2 karty, z numerem wiersza. `ODBIORY` to jedno miejsce w kodzie.
5. **TAK.** Diff spec względem `8b84ae4^`:
   - klipy 29/16, długości, prompty i okna bez zmian;
   - zmieniły się tylko pola statusu/SHA/bramki i `gotowy_do_generacji` (UJ8-25, -26 → false);
   - oba `--dry-run`: kod 0.
6. **TAK.** Macierz DIFF 0, skan 0.

Raport 396 słów, GOAL dosłowny.

## Odbiór tylko z STATUS/FC (pkt 4 polecenia)
`odbior()` wymaga trzech rzeczy:
- ID w pierwszej komórce STATUS sek. A;
- fragmentu SHA w pliku EVAL z `media/grafika_api`;
- zgodnego SHA-256 pliku.

MANIFEST nie jest czytany. Fragmenty SHA sprawdziłem w EVAL_d w. 16, EVAL_a w. 9 i EVAL_c w. 11. FC 006 i FC 012 dają CLEAR/PRZYJĘTA.

## Uwagi
- **N1 (UJ8-25):** odbiór ma tylko 32-bitowy prefiks (`18ef01cd…`). EVAL_a dopisał przy nim „zgodne z manifestem”, czyli pełne SHA jest tylko u dostawcy.
  - Chroni przed przypadkową zmianą lub obcięciem (≈2⁻³²), nie przed celową podmianą. Dziś UJ8-25 blokuje karta; przed zdjęciem blokady FC zapisuje pełne SHA.
- **N2 (parser):** łapie wyłącznie dosłowne „nie generować UJx-NN(…NN)”. Przejrzałem A0.2 i A0.3 obu kart i innych blokad nie ma.
  - Są natomiast warunki wstępne, których bramka nie modeluje:
    - P2 w. 42: odsłuch końcówek P2-005/008/012/013/016 „przed generowaniem”. Dotyczy to m.in. **UJ8-22**, który bramka przepuszcza.
    - scena6 w. 44: S06-001…003.
    - scena6 w. 33: plansza sali „CZEKA na akceptację”.
  - P2 w. 40 (UJ8-23) to wariant inscenizacji, a nie blokada.
  - Poza GOAL; decyzja orkiestratora: lista kontrolna albo blokada.
- **N3:** STATUS jest sprawdzany tylko po ID w pierwszej komórce, treść wiersza (np. „BLOCK”) nie jest czytana. Kruche, choć UJ8-10 dziś odrzucone.
- **N4:** 8b84ae4 objął cudzy plik `FC_KARTY_sc9_sc10_SYNC_01.md`, czyli formalnie wyszedł poza allowlistę. Przyjęte w 315e7be; nieoceniany.
