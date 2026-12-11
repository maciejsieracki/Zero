# RAPORT FALA UJ8-17 KONIEC r2 (runda 2/3)

Powód: EVAL_UJ8-17_KONIEC_r1 (FAIL): okna w ścianie za blatem, klatka z nieprzyjętego START r2, szerszy kadr, brak drugiego krzesła i gąbki, dwie kartki, jasne pasy na spodniach.

## Zmiany we wpisie UJ8-17_KONIEC
- Pierwszy ref: przyjęty START r3 (`wyniki/przejecie/UJ8-17_START_5.5_r3.png`, mechanizm `--przyjeta`). Aby stał na pozycji 1, dodano opcję `zal_pierwsze` (kolejność IMAGES w prompcie i w ładunku); bramki, limity i licznik bez zmian.
- Kamera K1b (okna za kamerą), światło bez okien; zdanie o kadrze: jak obraz 1, ta sama pozycja i odległość kamery.
- Pokój (krótszy opis K1, zawiera 4 frazy ECHO-263): ściana za blatem gładka, jedne drzwi brązowe z ciemną ościeżnicą, krzesła ok. 1,5 m przed tablicą, jedna biała i jedna żółta kreda plus gąbka, jeden stos kartek.
- Spodnie jednolite, bez pasów. Avoid uzupełnione (okna, szerszy kadr, dwie kartki, pasy).
- Obraz ma pierwszeństwo nad opisem. Prompt: 601 słów (limit 650).

## Przebieg
- Regeneracja ZLECEŃ: `zlecenia_seedream_G.py --zapisz`; dry-run: błędy kompletności 0, zadania sieciowe 0.
- Płatna generacja wyłącznie: `--generuj --fix-z G --tylko UJ8-17_KONIEC --przyjeta UJ8-17_START=...r3.png` (jedna klatka, 3 wejścia).
- Plik: `wyniki/przejecie/UJ8-17_KONIEC_5.5_r2.png`, SHA-256 b8ff7b0386a9d7d9ebab7bb6d89225caa7169439087920b12505ecde0c7b3981, zgodny z rejestrem.
- Koszt: 0,059 USD; rejestr 11,890 -> 11,949 USD.
- Licznik UJ8-17_KONIEC: 1 -> 2 (z 3), monotoniczny.

## Kontrole
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: błąd 0.
- Pełny test_zlecenia_G.sh nie uruchamiany.

Obrazu nie oceniam; ocena należy do Evaluatora.
