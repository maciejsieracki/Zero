# RAPORT PROMPT UJ9-08_START r3

Zmieniono wyłącznie prompt UJ9-08_START (649 słów, limit 650) wg EVAL_UJ9-08_START_r2 (FAIL). Runda 3 jest ostatnia; bez generowania, sieci i wydatków.

## Poprawka
- Referencje: odrzucono SALA_N i UJ9-01_START (przenosiły drzwi i szeroki kadr). Zostały TOMEK, UJ915 i jedyny ref kamery: UJ9-03_KONIEC r2 (obraz 3). Wejść 3 zamiast 5.
- Rola refu kamery: zlecenie dostało rolę "ta sama kamera, kadr, pokój, światło; zmieniają się tylko pozy" (sama=True). W r2 rola mówiła "not its camera" i przeczyła treści promptu.
- Marta: jak na końcu UJ9-03, przy lewym końcu pustego biurka, głowa w lewo i w dół ku telefonowi, ręce przy ciele.
- Tomek: lewa trzecia kadru, przejście środkowe przy kanałach kablowych w podłodze, lewy koniec 3. rzędu, ok. 3 m od Marty, zwrócony do niej; zakaz telebimu za jego plecami (ekran daleko za rzędami).
- Drzwi: zakaz wzmocniony (szklane drzwi, skrzydło, ościeżnica, czytnik, klamka) w CAMERA i w negatywie; dodano wariant opisu pokoju `sala_bd` ("no door in view") zamiast wspólnego "the glass doors are closed". To nowy klucz używany tylko tym promptem; inne prompty nietknięte.

## Zależności
W prompcie zależność ograniczona do UJ9-03_KONIEC (było UJ9-01_START + UJ9-03_KONIEC). Macierz zależności liczona jest z briefu i karty (bloki 37 start: "30, 32 koniec"), nie z listy zal skryptu promptów, więc zmiana nie narusza walidatora; macierz bez zmian.

## Kontrole
- ZLECENIA_P0 odświeżone przez zlecenia_seedream_G.py --zapisz (zmiana tylko w UJ9-08_START; ZLECENIA_G bez zmian). Dry-run: błędy kompletności 0, zadania sieciowe 0.
- Macierz zależności: DIFF RAZEM = 0. Skan zestawu: błąd 0.
- Nietknięte: zlecenia_seedream_G.py, REJESTR_WYDATKOW_SEEDREAM.json, LICZNIK_RUND_P0.json, inne prompty.

Ryzyko: obraz 3 pokazuje Martę z ręką nad słuchawką, prompt każe ręce przy ciele; model może pominąć dodanego Tomka z lewej, bo ref kamery go nie zawiera.
