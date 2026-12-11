# EVAL: lista kontrolna, wytyczne, rejestry BG

**Werdykt: PWN** (treść rzetelna, brakuje wymaganych odniesień i kilku pokryć).

**Kolejność:** pliki i źródła (EVAL, DECYZJE), raporty operatorów nieczytane.

## Wyniki
1. Słowa: lista 506/600, wytyczne 354/500. OK. Rejestry ok. 900 słów każdy (bez limitu).
2. Sprawdzono 14 wpisów: BG-002, 004, 006, 007, 008, 010, 012, 017, 500, 506, 507, 509, 510, 513. Klatki i EVAL istnieją, opisane wady zgodne (np. UJ8-08 r4 FAIL, 24 pliki UJ8-28, UJ13-07 "walec"). BG-003 "3 iteracje" i liczniki 3/3 nieweryfikowane w pełni. [S] przy BG-521, 523 oraz części 524 oznaczone uczciwie.
3. Pokrycie: kuchenka/okap, krzesła, szkło, dryf, anatomia, kadr, mglisty prostokąt, proces: tak (rejestr). Luki w liście: brak "gąbki" i obcych osób wprost ("nikogo poza X", BG-003, 500); utrata elementów stałych tylko pośrednio.
4. Wytyczne: są ECHO-306/307/309, limity 400/250/650, zakaz obchodzenia blokad. BRAK ECHO-290/291 i ECHO-314.
5. Sekretów, liczbowego wieku nie ma. Nazwy "Flash"/"Pilot Flash" (BG-018, 511, 527) to de facto identyfikator modelu.
6. Odnośniki: wskazane pliki istnieją; sekcja w REJESTR_BLEDOW_E01 to tylko dwa odnośniki (linie 512-513).

## Poprawki
- Wytyczne: dodać ECHO-290/291 (wady pomijalne, ciągłość pokoju) i ECHO-314.
- Lista: dodać kredę/gąbkę i obce osoby.
- Zamienić "Flash" na "słabszy model".
