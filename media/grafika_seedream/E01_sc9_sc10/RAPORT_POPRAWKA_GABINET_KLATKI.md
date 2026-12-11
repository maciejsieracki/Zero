# Raport: poprawka planu i skryptu klatek gabinetu Very (uwagi U1-U4)

Operator. 0 USD, bez API i bez generowania. Nie oceniam własnej pracy; poprawka czeka na ponowny EVAL.

## Zmiany
- U1: UJ11-36 START bierze teraz bazę BV4 (zgodnie z tabelą karty), wycinek (1300, 640, 2300, 1202), 16:9, wokół krzesła z otwartymi drzwiami z boku. Opis tła w prompcie bez zmian i zgodny z wycinkiem. Dodano test.
- U2: nowa funkcja `przyjety_start`. Bramka KONIEC wymaga: pliku START z `--przyjeta`, meta tej samej pary (id UJ11-35_START), zgodnego SHA i statusu innego niż KANDYDAT (pusty też odrzucony). Zapis przyjęcia robi operator po EVAL i FC, zmieniając status w meta startu. Testy bez sieci: brak argumentu, brak pliku, brak meta, KANDYDAT, pusty status, inna para, zły SHA, wariant poprawny oraz odmowa przez `main`.
- U3: plan opisuje wpis „blad” (blokuje ponowienie bez decyzji, nie liczy się do rund).
- U4: z STYLE usunięto „there is no window in this room and no sunbeams”; okno zostaje tylko w negatywie.
- Plan: zaktualizowano zakres promptów (370-564 słów) i liczbę testów.

## Pomiary przed commitem
- Plan: 349 słów (limit 400). Prompty: 370-564 słów (limit 650).
- Testy skryptu bez sieci: 10 OK. Rejestr wydatków nietknięty.
- Dry-run: kod 0.
- macierz_zaleznosci check: DIFF RAZEM = 0.
- skan_zestawu: kod 0.

## Nie ruszano
zlecenia_seedream_G.py, bramki ECHO-263, rejestru wydatków. Plik media/E01_sc7/montaz/zloz_sc7.sh jest zmieniony przez kogoś innego i nie wchodzi do commitu.
