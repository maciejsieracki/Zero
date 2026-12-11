# Raport P0 - przejecie sc. 7-8 (ECHO-279/280)

0 USD, bez wywolan platnych, rejestr wydatkow i log nietkniete.

## Zrobione
- **Wycinki lokalne** (PIL, bez skalowania, `wycinki_P0.py`): 17 plikow `ref_pochodne/WYC_*` z `.meta.json` (zrodlo, SHA, ramka). Nic nie nadpisano.
- **Prompty 45 klatek** (`prompty_P0_sc7_sc8.py` -> `PROMPTY_P0_sc7_sc8.json`): paczki A 9, B 10, C 9, D 10, E 7. Wycinek kadru jako referencja plus "exactly ONE", bez obrazu wadliwego, odleglosci slowami, 4 frazy ECHO-263 w prompcie lab, okno bez Palacu (ECHO-264), bez liczby lat dziecka.
- **Dyzurna (ECHO-270):** wariant `DYZURNA_30_3_4_lewo` (trzy czwarte, wzrok w lewo, kucyk widoczny). Uzasadnienie w JSON. Wymaga potwierdzenia Evaluatora przed UJ9-02.
- **UJ8-03:** tlumaczenie = usunieta druga biala kreda, Vera sama z JEDNA zolta w prawej rece (JSON, `przeklad_UJ8-03`).
- **Kod `zlecenia_seedream_G.py`:** PILOT zdjety, blokady UJ8-16/DU-3/UJ9-02/04/05 zdjete; 45 klatek (w tym 14 spoza G); limit 7 USD wylaczony, koszt nadal do rejestru; licznik rund 3 na zdjecie (`LICZNIK_RUND_P0.json` + rejestr), STOP po przekroczeniu, brak sciezki zerowania; wejscia zalezne `--przyjeta ID=plik`; bramki `--po-edycji-lokalnej UJ8-12_START`, `--potwierdz-du2 UJ9-10_START`.

## Wynik dry-run
45 klatek, bledy 0, sieci 0. Slowa: min 398, srednio 525, maks 640 (UJ9-01 START), limit 650; 7 klatek powyzej 600. Szacunek jednej rundy 2,703 USD (maks. 3 rundy 8,109 USD). `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: bledy 0. Sciezki platnej (`--generuj`) nie uruchamiano ani nie testowano.

## Ryzyka
1. UJ8-02: plan podaje TABLICA_B, G i brief stan A; uzyto stanu A (do rozstrzygniecia).
2. UJ9-04 vs ECHO-266: dyzurna oddaje sluchawke; w kadrze Marta sama, gest w wideo.
3. UJ8-17: G pisze "dwa okna", referencja K1 ma okna za kamera; wygrywa przyjeta referencja.
4. UJ8-11: pozycja drzwi (K4 srodek, FC lewa polowa); wycinek plus ulamki slowne.
5. Referencje Tomka/Marty z sc. 2 sa niskiej rozdzielczosci; lancuchy zaleznosci D i E (D.03 K przed E.08 S).
6. Prompty ~640 slow blisko limitu (ryzyko obciecia); UJ9-10 (DU-2) i UJ8-12 warunkowe.
7. Wyczerpanie 3 rund na zdjecie = STOP tej klatki, bez zerowania.

## Kolejnosc paczek
C (kuchnia, najmocniejsze kotwice), A, B, D, E. Najpierw klatki niezalezne, zalezne dopiero po przyjeciu Evaluatora.
