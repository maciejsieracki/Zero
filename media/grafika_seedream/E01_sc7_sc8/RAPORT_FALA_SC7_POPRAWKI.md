# RAPORT FALA SC7 POPRAWKI (ECHO-297), Operator

Trzy klatki, po jednej płatnej rundzie (model 5.5). Nowe pliki, stare nietknięte. Nie oceniam ich jako przyjętych: dalej niezależny Evaluator na każdy obraz.

## Wykonanie
| Klatka | Plik | Runda | SHA-256 (rejestr = plik) | USD |
|---|---|---|---|---|
| UJ8-08 START | `wyniki/przejecie/UJ8-08_START_5.5_r4.png` | 4/6 | 263f42c2…1c08 | 0,075 |
| UJ8-24 KONIEC | `…/UJ8-24_KONIEC_5.5_r2.png` | 2/3 | b6f5e756…e7f6 | 0,059 |
| UJ8-29 START | `…/UJ8-29_START_5.5_r2.png` | 2/3 | 5e1db9e1…9351 | 0,075 |

Koszt z rejestru: 0,209 USD (3 wywołania); rejestr łącznie 12,882 USD. Liczniki: 3→4, 1→2, 1→2 (monotoniczne). UJ8-08 miała 3/3, więc dodałem jawny wyjątek `MAX_RUND_WYJATKI['UJ8-08_START']=6` z odwołaniem do ECHO-297 (jak ECHO-285), bez resetu.

## Zmiany
- UJ8-08: dopisane „wooden chairs, square dark-wood legs, no metal tube frame”; nowa referencja krzeseł, wycinek lokalny z UJ8-11 START r2 (`WYC_UJ8-11_krzesla`, 0 USD, meta z SHA).
- UJ8-24 K: „Vera turns her head and looks down at Aga with a gentle smile”.
- UJ8-29 S: łyżka „hangs straight down at her side, tip pointing to the floor, forearm relaxed”. Dodatkowo własny opis roli klatki UJ8-24 START (tylko pokój, światło, rekwizyty, bez pozy Very), bo ta klatka niesie uniesioną łyżkę.
- Limit 650 słów utrzymany (skróciłem własne dodatki oraz „white chalk pieces” z listy Avoid w UJ8-08). Bramka ECHO-263: 4 frazy bez zmian.
- Dry-run: błędy kompletności 0, zadania sieciowe 0. `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: 0 błędów.

## Oględziny obok poprzednich wersji (nie werdykt)
- UJ8-29 r2: łyżka wisi w dół, końcem do podłogi. Wada usunięta.
- UJ8-08 r4: krzesła drewniane, bez rurek (oparcie drewniane, nogi ciemne). Ale patrz niżej.
- UJ8-24 K r2: Vera dalej patrzy w dół w stronę garnka, spojrzenie na Agę nieczytelne. Wada niepewnie usunięta.

## Wady do rejestru
- UJ8-08 r4: Vera patrzy w obiektyw, a nie na Marka (regresja względem r3).
- UJ8-08 r4: ława po prawej na metalowych nogach, bez szuflad (r3: szafki z szufladami) (ECHO-290, spójność pokoju).
- UJ8-08 r4: schemat na tablicy zmieniony (druga strzałka w dół, inny układ).
- UJ8-24 KONIEC r2: zniknęły talerz na podkładce i sztućce ze stołu (w r1 były). Nowa wada.
- UJ8-29 r2: za Markiem widać krzesło w otworze przejścia (karta: krzesło odsunięte, puste; do oceny Evaluatora).

## Blokady
Brak: żadne wywołanie nie zostało zatrzymane. Nic nie publikowałem; `test_zlecenia_G.sh` nie uruchamiany.
