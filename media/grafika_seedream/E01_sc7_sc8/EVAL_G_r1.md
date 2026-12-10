# EVAL r1 — KLATKI-sc7-sc8-SEEDREAM-G (cb37e95)

**STATUS: PASS-WITH-NOTES**

## Sprawdzone od zera (własne skrypty, `unshare -rn`, 0 płatnych wywołań)
- **Obrazy GPT:** w 17 żądaniach jest 55 obrazów. Porównanie ze 138 obrazami (`grafika_wyniki`, `grafika_api`, `grafika_brief`, `E01_wspolne`; nazwa i SHA). Trafień 0. Maks. korelacja z GPT tej klatki 0,57 (widok_S_v5 → UJ9-02): brak tożsamych kadrów.
- **Prompty pilota:** opis kadru jest równy brief 292/624 i POPR01 967 po jawnych podstawieniach. Fragmenty G stoją w w. 305/316/334/363. Pikseli brak. Role referencji są. Jest „black flat shoes”, a w UJ8-16 Vera „softly out of focus” (brief 624).
- **Blokady:** 15 odmów z kodem 2 (UJ8-03, 8 × DU-3, UJ8-23 KONIEC, UJ9-10, 4 × NIE) i 3 konflikty (kod 2). D6 zdjęte. Bramki ECHO-259 nie obchodzą flagi (`--echo-259`, `--fix-z g`, podwójne `--model`, `nan`).
- **Atrapa na kopii:** 3 żądania 5.5, wyłącznie `Bearer proxy-injected`, 0 odczytów env. Powstają 3 pliki i 3 wpisy SHA. Kod 2 przy: ponownym uruchomieniu (rejestr bez zmian), rejestrze 6,9 USD, cenie ×3 (0,387 USD). Błąd sieci przy 2. klatce daje kod 5 i brak 3. żądania.
- **Konflikty:** UJ8-01 (G w. 304, v3 = GPT), UJ9-04 (w. 329 kontra brief 1152) i UJ9-07 (w. 332 kontra brief 1233 i 4.3) potwierdzone.
- **Zakres zmian:** 6 plików w katalogu, bez usunięć. Stare pliki i `wyniki/pilot` nietknięte. DIFF RAZEM = 0, polecenie (błąd) 0. GOAL dosłowny. Test Operatora 33/33 OK.

## Uwagi
- **U1 (niebl., ryzyko):** prompty mają 639–1168 słów (712f243: 86–217). W repo, w RESEARCH-010 i w `seedream_client.py` nie ma limitu długości. Poprawki G stoją na końcu: obcięcie usunie właśnie je. Przed płatnym wywołaniem sprawdzić albo przenieść ten blok wyżej.
- **U2 (niebl. dla pilota):** po bffbf2f (DEC w. 1717, ECHO-260, DEC w. 510) zapis „Marta bez odbioru” jest nieaktualny. UJ9-03…-07 nadal opisują Martę bez referencji. Wybór UJ9-16 słuszny (kryterium „bez Marty”). UJ9-02 nie ma Marty, a odpada przez DYZURNA bez odbioru (DEC w. 1724).
- **U3 (niebl.):** kod nie wiąże pilota z UJ8-02, UJ8-16 i UJ9-16. Po zdjęciu ECHO-259 UJ9-05 z Martą przechodzi (atrapa, rc 0).
- **U4 (niebl.):** nieudane wywołanie nie trafia do rejestru, więc ponowienie zablokuje tylko procedura.
- **U5 (kosm.):** odbiór M02 v6 to „Q40a” (DEC w. 925), a ta decyzja dotyczy planszy. Właściwy przypis to EVAL r5 PASS.
- **U6 (kosm.):** „Keep:” w trybie od_nowa. „can reach the board” obok „lowered” (UJ8-02).
- **U7 (kosm.):** test Operatora domyślnie używa `mktemp`.

**Następny krok:** FC. Pilot czeka na ECHO-259 i na U1.
