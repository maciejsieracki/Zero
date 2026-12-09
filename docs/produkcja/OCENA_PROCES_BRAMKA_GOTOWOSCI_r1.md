# OCENA — PROCES-BRAMKA-GOTOWOSCI, runda 1

Evaluator niezależny. Wytwór: commit 456cac7. Podstawa: ECHO-227 z uzupełnieniem i sprostowaniem (99ebe1e), pliki `grafika/FC_KLATEK_sc7_sc8_P01_a…d.md`.

## Werdykt: **FAIL**

## Punkty

1. **Pokrycie ECHO-227 — TAK.** Pkt 1 → BG-01, pkt 2 → BG-02 i BG-03, pkt 3 → BG-04 i BG-05, pkt 4 → BG-06, „lekcje z poprzedniej sceny” → BG-07. Każdy punkt ma pole TAK/NIE i wskazany dowód.
2. **Sprawdzalność — TAK.** Dowodem są pliki, `grep`, `curl` albo `git log`. BG-02 wymaga pliku `FC_*` z werdyktem PASS i sha256 audio, a nie deklaracji. Reguła „punkt bez dowodu = NIE” zamyka drogę do odhaczenia. Uwaga drobna: BG-05 opiera się na ocenie Evaluatora bramki, ale wymaga macierzy w briefie, więc jest akceptowalny.
3. **Paczka 01 sc. 7–8 — TAK, zostałaby zatrzymana.** D2/D6 bez ECHO: BG-01 = NIE, a BG-04 wyłapuje „WSTRZYMANE/HELD/domyślny”. Karty niezgrane z audio: BG-02 = NIE (brak FC kart wobec audio; ECHO-213 powstało dopiero po generowaniu). K-001..003 równolegle z poprawkami czatu: BG-06 = NIE (nie było oceny bramki z commitem przed promptem).
4. **B-238 — NIE.** Format, kolumny, odsyłacz BG, tabela pokrycia, lista „10 najczęstszych” i licznik 238 są poprawne. Liczba jest jednak błędna: w polu „Co było błędem” stoi „6 klatek sc. 8 zrobionych z telefonem ściennym”, a lista obok i FC P01-d wskazują 5 klatek D6 (UJ9-04, -05, -06, -07, -10). Sprostowanie ECHO-227 potwierdza 5.
5. **Zakres diffu — TAK.** Są tylko dopisy, z wyjątkiem licznika „Razem” 237→238. Numery K-xx są bez zmian. Zmieniono tylko 2 pliki.

## Pozycja do poprawy (jedna)

B-238, kolumna „Co było błędem”, punkt (1).

**Poprawka:** zamienić „6 klatek sc. 8 zrobionych z telefonem ściennym” na „5 klatek sc. 8 (HELD D6) zrobionych z telefonem ściennym”. Reszta wiersza zostaje bez zmian.
