# RAPORT FALA UJ8-09 START, runda 3/3 (ostatnia)

**Podstawa:** ECHO-286 (decyzja właściciela 2026-12-11, odpowiedź A): wyjątek od ECHO-263 wyłącznie dla UJ8-09 START, kadr bez krzeseł. Przeczytane: ECHO-286, ECHO-263, EVAL_UJ8-09_START_r2 i r2_lokalny, karta UJ8-09, PROPOZYCJA r3, bramka w zlecenia_seedream_G.py.

**Prompt (prompty_P0_sc7_sc8.py, JSON przegenerowany):** wariant z PROPOZYCJI wpisany do UJ8-09_START, 578 słów (limit 650). Kanon K1: okna za kamerą, jedne brązowe drzwi z ciemną ościeżnicą po lewej, tablica po prawej, jedna biała i jedna żółta kreda oraz gąbka na półce. Referencje: nowy wpis K1_POKOJ_BK (wycinek pokoju bez krzeseł, ma pierwszeństwo nad opisem) i Vera. Fraza „NO chair" w SHOT, ROOM i Avoid.

**Bramka (zlecenia_seedream_G.py):** stała WYJATKI_FRAZY_ECHO263 = {UJ8-09_START} z komentarzem „ECHO-286 (decyzja właściciela 2026-12-11)", użyta w jednym miejscu kontroli 4 fraz. Pozostałe klatki paczek A/B nadal wymagają 4 fraz. Limity rund i licznik bez zmian.

**Test:** w test_zlecenia_G.sh sekcja 0c (wyjątek tylko dla UJ8-09_START, reszta A/B z kompletem fraz, brak krzeseł w prompcie). Uruchomiona osobno, wynik OK. Pełnego skryptu nie uruchamiano.

**Zlecenia i dry-run:** `--zapisz`; błędy kompletności 0, zadania sieciowe 0.

**Generacja:** `--generuj --fix-z G --tylko UJ8-09_START`, jedno wywołanie.
- Plik: wyniki/przejecie/UJ8-09_START_5.5_r3.png
- SHA-256: bc09323ac567bfa94527fb0c6fe1ec34ffd8824807c66f1014a5ddffcfe6fd42, zgodny z rejestrem
- Koszt: 0,051 USD; rejestr 12,016 do 12,067 USD
- Licznik: UJ8-09_START 2 do 3 (3/3), monotonicznie; kolejna próba zablokowana (STOP)

**Kontrole z korzenia repo:** macierz_zaleznosci check: DIFF RAZEM = 0. skan_zestawu: błąd 0.

**Obrazu nie oceniam.** Wymaga Evaluatora (EVAL_UJ8-09_START_r3). Przy FAIL po 3/3: STOP i zgłoszenie właścicielowi (ECHO-286), bez resetu licznika.
