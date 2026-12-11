# RAPORT FALA UJ9 r2 (Operator platny): UJ9-08 START, UJ9-06 START, UJ9-14 KONIEC

Seedream 5.5 (domyslny, bez Flash), kolejnosc: UJ9-08_START, UJ9-06_START, UJ9-14_KONIEC. Dry-run: `--tylko` wskazal dokladnie te trzy klatki, bledy kompletnosci 0, zadania sieciowe w dry-runie 0 (tak ma byc; do wyslania 3). Prompty bez zmian (b2e352e, 9e2aeb5). Klucz tylko Bearer proxy-injected. Bledow 0, bez obejsc. Wyniki to kandydaci do EVAL, nieocenieni, nieprzyjeci. Nic nie opublikowano.

## Wyniki (wyniki/przejecie/, od korzenia media/grafika_seedream/E01_sc7_sc8/)
| Plik | Runda | USD | SHA-256 |
|---|---|---|---|
| UJ9-08_START_5.5_r2.png | 2/3 | 0,075 | c7fe45dae35de95e912c0db891eb9a759d09c0be74b2eda995bb4d1c497767d5 |
| UJ9-06_START_5.5_r2.png | 2/3 | 0,067 | a0b7b9ceaca159ea3a00b31065bfefa9e655fea3df10f1f2e2eb235282cf8122 |
| UJ9-14_KONIEC_5.5_r2.png | 2/3 | 0,051 | 497557184e3982927d2988ecbe74e4a5535d1a209347ecccb582fb79bb908433 |

Razem 0,193 USD. Rozmiar 2560x1440 (wszystkie trzy).

## Wejscia przyjete (--przyjeta)
- UJ9-08_START: UJ9-01_START r2, UJ9-03_KONIEC r2.
- UJ9-06_START: UJ9-04_START r1, UJ9-05_START r1.
- UJ9-14_KONIEC: UJ9-14_START r1.

## Liczniki i rejestr
- REJESTR_WYDATKOW_SEEDREAM.json (zrodlo prawdy): 11,000 -> 11,193 USD; SHA-256 plikow zgodne z wpisami rejestru (sprawdzone ponownie po generacji).
- LICZNIK_RUND_P0.json: UJ9-08_START 1->2, UJ9-06_START 1->2, UJ9-14_KONIEC 1->2 (z 3), bez resetu.
- Pliki .meta.json obok kazdego wyniku (wynik, SHA, wejscia przyjete z SHA, runda, koszt).

## Kontrole
macierz_zaleznosci check: DIFF RAZEM = 0. skan_zestawu: blad 0. Nie generowano niczego innego (UJ8-09, UJ8-17 poza zleceniem).
