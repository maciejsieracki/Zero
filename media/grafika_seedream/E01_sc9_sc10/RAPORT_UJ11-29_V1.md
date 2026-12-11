# RAPORT UJ11-29 v1 (retusz lokalny, 0 USD)

Status: KANDYDAT, czeka na niezależnego Evaluatora, potem FC. Nie oceniam własnej pracy.

## Co zrobiono
Z oryginału `E01_SC10_UJ11-29_start_flash_v1.png` (nietknięty) usunięto szaro-beżową walizkę z blatu. Nowy plik: `E01_SC10_UJ11-29_start_flash_v1_lokalny_v1.png`. Aga i reszta klatki bez zmian.

## Metoda (opencv/numpy, 2 rundy)
- Maska: wielokąt sylwetki walizki (+5 px) i jej cienia na ścianie i blacie, minus pudło A (twarda krawędź), miękki brzeg 2,5 px. bbox 950,650-1252,898; 44 991 px.
- Ściana: pas czystej ściany nad walizką (zachowuje linię narożnika).
- Blat: średnia pasa czystego blatu wzdłuż skosu krawędzi, drobne ziarno, dopasowanie tonu do pikseli tuż pod maską; krawędź ściana/blat prosta wg pomiaru.
- Runda 1: szewron z lustrzanego ziarna blatu, smuga pod maską, część walizki przy pudle niezamaskowana. Runda 2: poprawione.
- Walizka nie występuje w bazie BV3 na blacie, więc brak z czego kopiować; kolory sprawdzone względem BV3.

## Wyniki
- Zmienione piksele poza maską: 0 (SHA-256 źródła i wyniku w meta).
- ΔE76 wypełnienie vs sąsiedztwo: ściana prawa 0,63; ściana lewa 1,74; blat 0,44. Ściana vs BV3: 3,3 (inny kadr).
- Oglądane powiększenia i jasność x2,2: brak mglistego prostokąta i szwu; ściana i narożnik czyste.
- Zastrzeżenia do oceny: blat gładszy niż oryginał (mało ziarna), lekkie rozjaśnienie blatu przy prawym brzegu maski (x ok. 1240). Bez rundy na 5.5.

## Testy
macierz_zaleznosci check: DIFF RAZEM = 0. skan_zestawu: exit 0.

## Pliki
`retusz_UJ11-29_v1.py`, `_lokalny_v1.png`, `_lokalny_v1_maska.png`, `_lokalny_v1.meta.json`.
