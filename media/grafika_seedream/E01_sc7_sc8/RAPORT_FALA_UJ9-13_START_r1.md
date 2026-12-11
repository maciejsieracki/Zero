# RAPORT FALA UJ9-13 START r1

## Prompt
- Wpis UJ9-13_START w prompty_P0_sc7_sc8.py: pierwszy ref = przyjęty UJ9-10 START r1 (`zal_pierwsze`), w SHOT zapis, że obraz 1 (sala, światło, ekran, szafa, okna, twarz) ma pierwszeństwo nad opisem.
- Kadr wg karty: od piersi, 3/4 w lewo, z lekko wyższej pozycji, prawa połowa kadru, ramiona uniesione, palce zaciśnięte, usta zamknięte, Tomek poza kadrem.
- Okno: rozmyte drzewa i niebo, bez rozpoznawalnego budynku. Klucz pokoju sala_ng (jeden ekran z zieloną mapą, szafa i roślina po lewej, głośniki, okna po prawej).
- Avoid: szklane drzwi, ościeżnica, panele, przegroda, ściana szklana, wąska pionowa wnęka z turkusową ramką (dziedziczona z UJ9-04), wieżowiec, budynek.
- Długość: 526 słów (limit 650). Inne klatki bez zmian (w ZLECENIA zmienił się tylko wpis UJ9-13).

## Generacja
- Zlecenia zregenerowane; dry-run: błędy kompletności 0, zadania sieciowe 0.
- Płatna, jedno wywołanie: `--generuj --fix-z G --tylko UJ9-13_START --przyjeta UJ9-10_START=media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ9-10_START_5.5_r1.png`. Bez blokad i odmów.
- Plik: wyniki/przejecie/UJ9-13_START_5.5_r1.png
- SHA-256: 114cab343fedaa394f1335713e94d04b6076ea5f6786de6c0a0893429f150e8a (zgodny z rejestrem).
- Koszt: 0,059 USD. Rejestr 12,126 -> 12,185 USD.
- Licznik rund UJ9-13 START: 1/3 (poprzednio brak wpisu), monotoniczny. Bramek i limitów nie zmieniano, licznika nie resetowano. Pełnego test_zlecenia_G.sh nie uruchamiano.

## Kontrole
- macierz_zaleznosci.py check: DIFF RAZEM = 0.
- skan_zestawu.py: błędów 0 (polecenie (błąd) 0).

## Dalej
Obrazu nie oceniam. Evaluator: twarz zgodna z refami, spójność sali z UJ9-10, brak szkła/ościeżnicy/wnęki, okno bez budynku, dłonie (pięć palców), kadr od piersi.
