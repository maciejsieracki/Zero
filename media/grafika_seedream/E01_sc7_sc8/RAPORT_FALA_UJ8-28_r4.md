# RAPORT FALA UJ8-28_START r4

Operator, ECHO-285 (wyjatek MAX_RUND_WYJATKI, dc373f5; prompt i referencje pokoju z 878d904, bez zmian).

## Wynik
- Klatka: UJ8-28_START, Seedream 5.5 (domyslny model), jedna klatka, pozostale wylaczone (--tylko).
- Plik: media/grafika_seedream/E01_sc7_sc8/wyniki/przejecie/UJ8-28_START_5.5_r4.png
- SHA-256: 60c6fef85305c3cc6c4529c6ff7fb5391dc077f359b22488d61e2ab45d5245ce (zgodny z wpisem w rejestrze i z sha256sum pliku).
- Koszt: 0.075 USD. Rejestr wydatkow: 11.421 -> 11.496 USD (limit kwotowy nie obowiazuje, ECHO-280).
- Licznik rund: UJ8-28_START = 4 (z 6), bez resetu.
- Metadane: UJ8-28_START_5.5_r4.meta.json wg wzoru UJ9-08_START_5.5_r3.meta.json (brak zaleznosci, przyjete_wejscia puste).

## Kontrole
- git pull: aktualne; rejestr i licznik przed startem bez zmian i bez wpisow URLError (potem 0).
- Dry-run przed: rundy=3/6, gotowa do platnej generacji, bledy kompletnosci 0, zadania sieciowe 0; po: rundy=4/6.
- macierz_zaleznosci.py check: DIFF RAZEM = 0.
- skan_zestawu.py: blad 0.
- Pelny test_zlecenia_G.sh nie uruchamiany.

## Blokady
Brak. Ocena obrazu (Evaluator) poza zakresem tego zlecenia.
