# RAPORT BRAMKA-ODBIORY-SYNC — runda 1 (Operator)

**STATUS:** DO_OCENY

**DOMAIN:** produkcja wideo, bramka klatek sc. 7–8

**TEMAT:** BRAMKA-ODBIORY-SYNC

**GOAL:** `ODBIORY` w `media/E01_wspolne/bramka_klatek.py` ma 6 przyjętych klatek (bilans 78b97fe), każdą z pełnym SHA i przypisem odbioru. Bramka przepuszcza je i tylko je.

## ZMIANY

`media/E01_wspolne/bramka_klatek.py`:
- Dodany wpis UJ8-10 START: `eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png`. Pełny SHA w FC_r3 (GRAF-API-014) w. 9, CLEAR w w. 5. STATUS sek. A w. 25.
- Wpis na końcu słownika: wiersze 22/25/28/31/34 cytowane w `zlecenia_seedream_*.py` się nie przesunęły.
- Każdy wpis dostał pole `sha256` z pełnym SHA policzonym z pliku na dysku. Bramka wymaga dokładnej równości. Pola `sha`, `zrodlo` i `opis` w istniejących 5 wpisach są bez zmian, nic nie usunięto.
- Nowe opcjonalne pole `status_wpis`: w STATUS sek. A UJ8-10 jest w 3. komórce wiersza „Eksporty HD …”. Wymagany jest wiersz sek. A z ID i tekstem `Eksport UJ8-10 v2: **CLEAR (FC GRAF-API-014 r3)**`. Pozostałe wpisy sprawdzane są jak dotąd (ID w 1. komórce).

| Klatka | SHA (dysk) | Odbiór |
|---|---|---|
| UJ8-22 | a6eba878…1470 | EVAL_d w. 16 (zalegle_1434), STATUS w. 25 |
| UJ8-25 v2 | 18ef01cd…3149 | EVAL_a w. 9, FC D2_eksporty w. 9 CLEAR, STATUS w. 24 |
| UJ8-26 | a4c39a0c…630b | EVAL_d w. 16, STATUS w. 25 |
| UJ8-30 | 4e9895fa…f920 | EVAL_d w. 16, STATUS w. 25 |
| UJ9-15 v2 | 67fca974…87486e | EVAL_c w. 11, FC zalegle_1434 w. 13 CLEAR, STATUS w. 26 |
| UJ8-10 | eed8e95e…b474 | FC_r3 w. 5/9, STATUS w. 25 |

## TESTY

Skrypt testowy (24 sprawdzenia):
- `odbior()`: PASS dla 6 klatek.
- Odmowa: FAIL (UJ8-04, UJ8-01), WAIT (UJ8-14, UJ8-20), WSTRZYMANA (UJ8-19, UJ8-29, UJ8-24 KONIEC).
- Odmowa dla podstawionego wpisu FAIL/WAIT z prawdziwym SHA (brak wiersza w STATUS sek. A).
- Odmowa dla zmodyfikowanej kopii (1 bajt) UJ8-10 i UJ8-25, dla wpisu bez `sha256` i dla złego `status_wpis`.
- `bramka()` z kartą zwraca odmowę dla UJ8-25 i UJ8-26, ale wyłącznie z powodu blokady karty A0.2 w. 41 („nie generować UJ8-25…27 z tym dźwiękiem”). Blokada wcześniejsza, poza tematem; odbiór spełniony.
- `python3 -I narzedzia/macierz_zaleznosci.py check` → DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py` → polecenie (błąd) 0.

## BLOKADY

Brak.

## NASTĘPNY KROK

1. Regeneracja `media/E01_sc7/spec_sc7_flash480.json` (poza allowlistą). Po zmianie UJ8-10 dostaje PRZYJĘTA i `first_frame`. Przypadkową regenerację cofnąłem (`git checkout`).
2. Nieaktualny komentarz „UJ8-10 … OCZEKUJE” w `zbuduj_spec_sc7.py` w. 35.

Evaluator: ocena według kryterium binarnego zlecenia.

## DEPLOY

Nie dotyczy.
