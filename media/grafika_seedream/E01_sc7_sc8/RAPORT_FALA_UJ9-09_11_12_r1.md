# RAPORT FALA UJ9-09 / UJ9-11-12, r1

## Wygenerowano (Seedream 5.5, runda 1/3, bez resetu liczników)
Dry-run (--tylko + --przyjeta): obie klatki "gotowa do platnej generacji", bledy kompletnosci 0, zadania sieciowe 0. UJ9-11 i UJ9-12 to jedno zlecenie UJ9-11-12_START.

| Klatka | Plik | Koszt USD | SHA-256 |
|---|---|---|---|
| UJ9-09_START | wyniki/przejecie/UJ9-09_START_5.5_r1.png | 0.059 | a23415e1ee1fd57c657f467c6bfaa2b16d23510962e3f387013f775db816f698 |
| UJ9-11-12_START | wyniki/przejecie/UJ9-11-12_START_5.5_r1.png | 0.051 | c5ccc1acbec57d7ef41fc095cf2e49b30e6d51fd5d0c7303c6d07c3336b064e4 |

Razem 0.110 USD. Rejestr: 11.697 -> 11.807 USD. SHA-256 plikow zgodne z wpisami w REJESTR_WYDATKOW_SEEDREAM.json.

## Liczniki (LICZNIK_RUND_P0.json)
UJ9-09_START = 1, UJ9-11-12_START = 1. Pozostale bez zmian.

## Meta
Obok kazdego obrazu plik .meta.json wg wzoru UJ9-08_START_5.5_r3.meta.json. Przyjete wejscie: UJ9-08_KONIEC (UJ9-08_KONIEC_5.5_r2.png, SHA-256 a5fd1d2a7bb70ed1fa16775e855efcfdd4590550bf03d5439c4d1318213d5d88).

## Pominiete (zgodnie z zadaniem)
UJ9-10_START i UJ9-13_START (wymagaja potwierdzenia DU-2 przez wlasciciela), wszystkie KONIEC oraz pozostale klatki (UJ8-*, UJ9-03..07, UJ9-14).

## Kontrole
macierz_zaleznosci.py check: DIFF RAZEM = 0. skan_zestawu.py: polecenie (blad) 0. Pelny test_zlecenia_G.sh nie uruchamiany.

## Blokady
Brak. Przed startem: git pull aktualny, rejestr i licznik czyste, 0 wpisow URLError. Obrazy nie byly oceniane (EVAL do wykonania przez Evaluatora).
