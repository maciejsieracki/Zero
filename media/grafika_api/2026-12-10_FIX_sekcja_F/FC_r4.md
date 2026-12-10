# FC r4 GRAF-API-016: sekcja G (Final Control, nie byłem Operatorem ani FC r1-r3)

## WERDYKT: BLOCK (formalny; 4 nowe korekty, dopisane jako „Korekta FC r4:” pod G; nic nie usunięto)
Bez commita, bez płatnego API. Źródła: FC klatek, DECYZJE origin (stan fdeb881), POPR01 z origin (po PORZADKI-04/05), brief, FC r1-r3.

## Co się zgadza
- 32 wiersze, bilans 27 / 1 / 4 (19 od nowa + 8 drobnych; UJ9-10 poza „tak”; UJ8-12, -14, -20, UJ9-17 „nie”); 17 gotowych + 10 wstrzymanych.
- 5 korekt r3 uwzględnione: UJ9-02 bez P01 i ODP, UJ8-04 bez v2, UJ8-21 bez UJ8-20 v2, maski UJ8-27 i UJ9-01 oznaczone, UJ9-10 poza „tak”.
- Przeliczenia: sprawdziłem 58 par HD↔nat. skryptem (wszystkie w ±1 px; jedyny odczyt 1,1 px to piksele UJ9-17, dopuszczalne). Ścieżki plików wadliwych istnieją na origin. UJ7-01 v5 jest na Git.
- Przebiegi, klasyfikacja i „Seedream tak/nie” zgodne z 1d48255, 1ae0e85, 48eb079, 17309b6, f1a8ded, 695da97.

## Korekty r4
1. UJ8-08/-16: „baleriny” spoza źródeł; brief i FC_P02: czarne płaskie buty.
2. UJ8-03: „reszta kadru bez zarzutów” fałszywe (FC_P02 zgłasza geometrię K1); wzorzec tablicy z przyjętej klatki nie istnieje.
3. UJ8-04: „dwa okna ≈600-700 px” to cel, nie stan.
4. UJ8-11/-04: uzasadnienie „L4” wykluczenia R5/P01 błędne; POPR01 §3.3(f)/§3.2(f) i DECYZJE dopuszczają je jako przewodnik. Domyślnie bez zmian, do DU-4.

## Niejasności Operatora: rozstrzygnięcie
- UJ8-03: G poprawne (1ae0e85); brak blokady kodowej to sprawa generatora.
- 8 drobnych z maską: G poprawne (r3 pkt 4, 1d48255 pkt 3); DU-3 zostaje decyzją orkiestratora.
- UJ8-27 nat. z EVAL: G ma rację (HD x 0,8708 daje 1143, nie 1170); drobne: 1313-1440 to HD z EVAL, FC podaje 1400-1435.
- Blokada D6: nieaktualna dla UJ9-04…-07 (ECHO-224); UJ9-10 zostaje wstrzymana, ale z powodu DU-2.

## Do poprawy w generatorze (nie edytowałem)
`zlecenia_seedream_sc7_sc8.py`: `--fix-z F` zmienić na G; `BLOKADY_ZDJETE` dla UJ9-04…-07 z przypisem (DECYZJE ECHO-224, w. 917-921; POPR01 §0.6), UJ9-10 przenieść do blokady DU-2; dodać blokady kodowe: UJ8-03 (1ae0e85, FC Z1), 8 klatek DU-3, UJ8-23 KONIEC (do przyjęcia START v3), łańcuch UJ8-24/-29.
`ZLECENIA_sc7_sc8.json`: przebudować wejścia z wierszy G (dziś jednolite zestawy): UJ8-04 bez ODP v2, UJ9-02 bez P01 i z widok_S_v5/DYZURNA_30 zamiast UJ9-15/UJ7-01, UJ9-16 z M02 v6 i S2-H, UJ8-03 bez Marka, UJ8-05-06 bez VERA/MAREK; poprawić obszary UJ8-27 i „czarne płaskie buty”.
Uwaga: nagłówek G cytuje stan e46399e; pilot (6/6 FAIL) już jest, a reguła modeli ECHO-257 czeka na jego porównanie.
