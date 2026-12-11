# RAPORT FALA paczka B, r2 (Operator platny)

Seedream 5.5, selekcja `--tylko` po ID (6 klatek), poprawione prompty z RAPORT_PROMPTY_B_r2 i r2b. Kandydaci do EVAL, nie przyjete. Licznik nie resetowany. Bledow wywolan 0, bez obejsc. Klucz tylko Bearer proxy-injected.

| Klatka | Plik (wyniki/przejecie/) | Runda | USD | SHA-256 (skrot 12) |
|---|---|---|---|---|
| UJ8-04 START | UJ8-04_START_5.5_r2.png | 2/3 | 0,059 | ba05116fe4dc |
| UJ8-13 START | UJ8-13_START_5.5_r2.png | 2/3 | 0,051 | 226025d365d2 |
| UJ8-07 START | UJ8-07_START_5.5_r2.png | 2/3 | 0,067 | 7b9570c30ef6 |
| UJ8-08 START | UJ8-08_START_5.5_r2.png | 2/3 | 0,067 | 1a081ba56125 |
| UJ8-11 START | UJ8-11_START_5.5_r2.png | 2/3 | 0,059 | 02f45606f778 |
| UJ8-18 START | UJ8-18_START_5.5_r2.png | 2/3 | 0,059 | cd612535d9ae |

**Suma kosztu: 0,362 USD** (rejestr 9,434 -> 9,796 USD, bez limitu).

## UJ8-15 KONIEC: NIE wygenerowano (zatrzymanie)
Prompt KONIEC (PROMPTY_P0_sc7_sc8.json) NIE utrzymuje krawedzi tablicy z pierwszego planu. Przeciwnie: pisze "the blackboard is behind the camera", "none [chalk] in view", a START (przyjety PWN) ma w lewym dolnym rogu krawedz tablicy z kreda (EVAL_UJ8-15_START_r1, uwaga 1). Prompt kaze "keep [start frame] props exactly", ale zakaz kredy w kadrze i brak tablicy w opisie moga ja usunac, czyli zerwac ciaglosc ze STARTEM. Potrzebna poprawka promptu (jawna fraza o krawedzi tablicy i kredzie w lewym dolnym rogu) i nowe zlecenie. Licznik UJ8-15_KONIEC bez zmian.

Nie generowano: UJ8-16, UJ8-09, UJ8-17, UJ8-07 KONIEC, paczek A, C, D, E.

## Kontrole
- SHA-256 6 plikow = rejestr (6/6 zgodne); licznik zapisany (rundy 2/3).
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: blad 0.
- Obrazow nie oceniano; nic nie opublikowano na zewnatrz.
