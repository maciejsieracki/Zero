# Raport operatora: UJ11-36 START, poprawka runda 1 z 3

Status: KANDYDAT. Niezatwierdzony: czeka na niezależną ocenę Evaluatora, potem FC. Własnej pracy nie oceniam.

## Co zrobiono
Wg EVAL (FAIL: dwie Agi, brak Very) zmieniono jawnie opis klatki i uruchomiono jedną poprawkę na modelu 5.5 (ECHO-300). Nowy plik: `E01_SC10_UJ11-36_start_r1.png` (+ `.meta.json`, status KANDYDAT). Oryginał pilota nie ruszony.

## Co dostał generator (ECHO-306/307)
Kadr: dwuosobowe ujęcie z lekko niskiego kąta. Po prawej siedzi Aga na drewnianym krześle, dłonie na kolanach, patrzy w lewo w górę. Przy lewej krawędzi stoi Vera, od pasa, w czarnym żakiecie i kremowej bluzce, jasny blond z siwizną w koku, patrzy w dół na córkę. Prompt mówi wprost, że to dwie różne kobiety: stojąca blondynka w czerni to Vera, siedząca ciemnowłosa w szarobeżowym swetrze to Aga, nikogo więcej. Usta zamknięte, zero tekstu, jedno krzesło, pokój bez zmian.
Referencje (6 obrazów): wycinek BV4 wokół krzesła (w pamięci), cała baza BV4, dwa obrazy Agi (główny, 3/4 lewo), dwa obrazy Very (VERA_P3_49_glowny, 3_4_prawo). Prompt wskazuje numery obrazów: 3-4 to Aga, 5-6 to Vera. Negatyw: dwie identyczne twarze, dwie kobiety w szarych swetrach.
Prompt: 598 słów (limit 650).

## Odstępstwo od karty (do decyzji właściciela, BG-527)
Karta opisuje Agę samą, matka poza kadrem. Zgodnie ze zleceniem Vera jest teraz widoczna przy krawędzi kadru. Karty nie zmieniałem.

## Skrypt i testy
Zmiany minimalne: wpis UJ11-36, zbiór `JAWNE_ROLE` (tylko ta klatka), nazwa wyjścia 5.5 z sufiksem `_rN`. Nie ruszono zlecenia_seedream_G.py ani bramki ECHO-263. Testy bez sieci: 12 OK (dwa nowe). Dry-run poprzedził generowanie.

## Koszt
0,083 USD wg cennika (obraz plus 6 wejść), limit 0,50. Jedno wywołanie, rejestr wydatków i log uzupełnione. Klucz tylko przez proxy.

## Wynik
Obraz powstał (SHA 62c82268…), plik zapisany. Weryfikacja i werdykt: Evaluator.
