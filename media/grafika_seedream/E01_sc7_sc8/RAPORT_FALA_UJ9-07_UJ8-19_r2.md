# RAPORT FALA UJ9-07 START r2 i UJ8-19 START r2

Operator platny, Seedream 5.5 (model domyslny), runda r2 dla obu klatek, kolejnosc: UJ9-07, UJ8-19. Prompty bez zmian (commity 9abf10c, c46efa4).

## Dry-run przed generacja
Dokladnie dwie klatki "gotowa do platnej generacji", bledy kompletnosci 0, zadania sieciowe 0. Zaleznosci (--przyjeta, sciezki od korzenia repo):
- UJ9-04_START = media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-04_START_5.5_r1.png (FC: z zastrzezeniem)
- UJ8-01_START = media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-01_START_5.5_r3_lokalny.png (przyjeta, FC paczki A)

## Wyniki
| Klatka | Plik | Koszt USD | SHA-256 | Runda |
|---|---|---|---|---|
| UJ9-07_START | wyniki/przejecie/UJ9-07_START_5.5_r2.png | 0.067 | 44782f408f8c9fea28fb57b6fb4e479e39d35596406b7ad51d4b2835d9a09652 | 2/3 |
| UJ8-19_START | wyniki/przejecie/UJ8-19_START_5.5_r2.png | 0.051 | b9a98549fa5e670e5a05c361d790e9a43ed12b1ffb435fbff89ff5009510774a | 2/3 |

(Sciezki wzgledem media/grafika_seedream/E01_sc7_sc8/.) Obok kazdego pliku: .meta.json wg wzoru UJ9-08_START_5.5_r3.meta.json.

## Koszty
- Ta fala: 0.118 USD.
- REJESTR_WYDATKOW_SEEDREAM.json (zrodlo prawdy): 11.303 -> 11.421 USD. Limit kwotowy nie obowiazuje (ECHO-280).

## Liczniki
LICZNIK_RUND_P0.json: UJ9-07_START 2/3, UJ8-19_START 2/3. Bez resetu; do 3 rund zostala jedna na klatke.

## Kontrole
- SHA-256 plikow = wpisy w rejestrze: zgodne (obie klatki).
- Dry-run: bledy kompletnosci 0.
- macierz_zaleznosci.py check: DIFF RAZEM = 0.
- skan_zestawu.py: blad 0.

## Blokady
Brak. Zadna kontrola ani bramka nie zatrzymala wywolania. Ocena obrazow (Evaluator) przed nami.
