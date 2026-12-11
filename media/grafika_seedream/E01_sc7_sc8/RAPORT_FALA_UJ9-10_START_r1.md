# RAPORT FALA UJ9-10 START r1 (ECHO-288, DU-2 potwierdzone, wariant B)

## Zmiany w tekście
- Nowy klucz pokoju `sala_ng` (kanon: jeden ekran ścienny z zieloną mapą, szafa i roślina po lewej, głośniki, okna po prawej; obraz referencyjny ma pierwszeństwo nad opisem; okno bez rozpoznawalnego budynku). Zdanie o zamkniętych szklanych drzwiach usunięte.
- UJ9-10 START i UJ9-13 START używają `sala_ng`; do Avoid dopisano: szklane drzwi, ościeżnica, szklane panele, przegroda szklana. UJ9-10 dodatkowo: rozpoznawalny budynek, wieżowiec.
- Wymagania karty bez zmian (kadr od ramion, 3/4 w lewo, spojrzenie ku Tomkowi, usta zamknięte, ręce poza kadrem). Prompty: UJ9-10 467 słów, UJ9-13 455 (limit 650).
- Tylko tekst UJ9-13; generacji nie było. Inne klatki bez zmian (osobny klucz, nie ruszono wspólnego opisu sali).

## Generacja
- Zlecenia zregenerowane; dry-run: błędy kompletności 0, zadania sieciowe 0.
- Płatna: `--generuj --fix-z G --potwierdz-du2 UJ9-10_START --tylko UJ9-10_START --przyjeta UJ9-04_START=...UJ9-04_START_5.5_r1.png`. Jedno wywołanie, bez blokad.
- Plik: wyniki/przejecie/UJ9-10_START_5.5_r1.png
- SHA-256: 316530570a98e744fc7b62904ef156843c3b5a2e396282cbdcb346637bf492f4 (zgodny z rejestrem).
- Koszt: 0,059 USD. Rejestr 12,067 -> 12,126 USD.
- Licznik rund UJ9-10 START: 1/3 (poprzednio brak wpisu), monotoniczny; nic nie zerowano, bramek i limitów nie zmieniano.
- Pełnego test_zlecenia_G.sh nie uruchamiano.

## Kontrole
- macierz_zaleznosci.py check: DIFF RAZEM = 0.
- skan_zestawu.py: błędów 0 (polecenie (błąd) 0).

## Dalej
Obrazu nie oceniam; ocena Evaluatora (twarz, sala, szkło/ościeżnica, okno bez budynku). UJ9-13 START czeka na przyjęty UJ9-10.
