# EVAL r2 — GRAF-API-007-reguly-K51-miara-ust

Evaluator niezależny (wcześniej nie byłem Operatorem, Evaluatorem ani FC tego tematu). Podstawa oceny: `git diff 49e8402 8271a87` i `git diff 08a8bf0 8271a87` w docs/, pliki w wersji 8271a87 oraz nota 48eb079. RAPORT_OPERATOR_r2 przeczytałem dopiero po ocenie.

## Punkty

1. **TRUE.** Runda 2 zmienia w docs/ dwie linie.
   - REJESTR:425: z nagłówka dopisu usunięto żywe „wiersz B-112 bez zmian; ”. Fraza zostaje wyłącznie w śladzie „było »wiersz B-112 bez zmian« → jest: wiersz B-112 zmieniony co do miary ust (48eb079)”, co zgadza się z wierszem 168.
   - CHECKLISTY:54 (K-17): usunięto „; decyzja zlecającego GRAF-API-007, wariant A”. Jedynym źródłem jest „nota 48eb079 (K-17/K-51, wariant C)”.
   - Reszta obu linii pozostała bez zmian (diff słowo w słowo).
2. **TRUE.** Grep całych trzech plików (wysoko, 40 px, 29 px, K-17, K-51, B-112, usta, ust) znajduje miarę ust w 6 miejscach: REJESTR:168 i :425, CHECKLISTY:54 i :232, INSTRUKCJA:197 i :199. Wszystkie podają szerokość od kącika do kącika w 1920×1080: ok. 40 px, a ok. 29 px przy „usta małe” (ECHO-226). Jest to zgodne z 48eb079. W całym diffie „wysoko” przy ustach występuje tylko w śladach „było”. Pozostałe trafienia „wysoko” dotyczą kamery, spojrzenia, postaci i przedmiotów. Wycinek 130×70 px służy do pomiaru ruchu, a „+40 px” w B-191 dotyczy referencji. Skutki się nie zmieniły: mowa poniżej progu daje BLOCK (B-112), a bez mowy sprawdza się tylko, czy usta są „zamknięte i nieruchome”.
3. **TRUE.** Runda 2 zmienia 2 linie w docs/ oraz RAPORT_OPERATOR_r2. Cały zakres od 08a8bf0 to 6 linii w 3 dozwolonych plikach. Pliki `weryfikacja_D2_eksporty/*` należą do innego tematu (9d8979f), co FC już odnotował.
4. **TRUE.** Liczyłem skryptem, dzieląc po `|` z pominięciem `\|`, w wersjach 08a8bf0, 49e8402 i 8271a87. We wszystkich trzech plikach jest 0 wierszy niezgodnych z nagłówkiem. B-112 ma 10 kolumn, K-17 i K-51 po 5, indeks B-112 (CHECKLISTY:431) ma 3.

## Uwagi
- Brak. Uwagi N3 i N4 z r1 (poza allowlistą lub równoważne) zostają bez zmian, zgodnie z FC.

## WERDYKT: PASS

Obie poprawki FC wprowadzono, regresji nie ma. Bez commita.
