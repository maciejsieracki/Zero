# RAPORT FALA paczka A (lab K1/K3), r1 - Operator (ECHO-279/280)

Seedream 5.5, bez Flash. Dry-run: 9 klatek, bledy 0, sieci 0, prompty 438-630 slow (limit 650, skracanie niepotrzebne). `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: bledy 0. SHA-256 plikow = rejestr (6/6 zgodne). Wszystko to kandydaci do EVAL, nie przyjete; Evaluatora nie wolano.

## Wygenerowane (6 niezaleznych, pliki w wyniki/przejecie/)
| Klatka | Plik | Runda | USD | Wstepna ocena / ryzyka |
|---|---|---|---|---|
| UJ8-01 START | UJ8-01_START_5.5_r1.png | 1/3 | 0,043 | Zblizenie tablicy, kreda biala i zolta na polce, schemat zgodny z baza; napisy to nieczytelne kreski (zamierzone). Ryzyko niskie. |
| UJ8-02 START | UJ8-02_START_5.5_r2.png | 2/3 | 0,067 | Vera zolta kreda przy tablicy, Marek z biala; drzwi lewo, dwa okna, lampa. Rejestr liczy wczesniejszy pilot jako r1, wiec to r2 (zostaje 1 runda). Ryzyko: dwa krzesla, stan A vs TABLICA_B/G otwarte. |
| UJ8-03 START | UJ8-03_START_5.5_r1.png | 1/3 | 0,059 | Vera sama, jedna zolta kreda w prawej rece, biala na polce (przeklad zgodny). Ryzyko: drzwi jasne/biale zamiast brazowych, jak w bazie K1. |
| UJ8-05-06 START | UJ8-05-06_START_5.5_r1.png | 1/3 | 0,067 | Vera i Marek, obie kredy obecne. Ryzyko: okna po lewej i male drzwi w tylnej scianie - uklad pokoju odbiega od bazy K1/K3; do porownania z wycinkiem. |
| UJ8-09 START | UJ8-09_START_5.5_r1.png | 1/3 | 0,051 | Zblizenie Very, tablica i lampa dobre. Ryzyko: Marek siedzi tylko jako nogi na krzesle (obciety, nienaturalne); sprawdzic zgodnosc z opisem. |
| UJ8-17 START | UJ8-17_START_5.5_r1.png | 1/3 | 0,059 | Vera siedzi, Marek tylem z papierami przy biurku. Ryzyko: dwoje drzwi, okna po lewej; plan mowi o oknach za kamera (konflikt G vs referencja K1, wygrywa referencja). |

Koszt serii: 0,354 USD. Rejestr: 7,884 -> 8,238 USD (bez limitu, ECHO-280). Liczniki rund zapisane w LICZNIK_RUND_P0.json.

## Pominiete (3)
- UJ8-12 START: warunkowa; najpierw edycja lokalna 0 USD (`--po-edycji-lokalnej`), jeszcze niewykonana.
- UJ8-17 KONIEC: zalezna od przyjetej UJ8-17 START.
- UJ8-19 START: zalezna od przyjetej UJ8-01 START.

## Uwagi
Wspolne ryzyko calej paczki: zgodnosc geometrii pokoju (drzwi, okna, biurko) z baza K1/K3 oceni Evaluator. Bledow wywolan: 0. Nic nie opublikowano na zewnatrz.
