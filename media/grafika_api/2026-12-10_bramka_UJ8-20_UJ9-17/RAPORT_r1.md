# RAPORT r1: BRAMKA-ODBIORY-UJ8-20-UJ9-17

**STATUS:** DONE_WITH_NOTES

**TEMAT:** BRAMKA-ODBIORY-UJ8-20-UJ9-17 (runda 1, Operator)

**GOAL:** UJ8-20 START v3 i UJ9-17 START R4 w ODBIORY z pełnym sha256 i rolą „start”, a STATUS sek. A ma po jednym wierszu z ID w pierwszej komórce. Spełnione.

## ZMIANY
- `media/E01_wspolne/bramka_klatek.py`: dopisano 2 wpisy po UJ8-10, przed `}`. Wiersze 22/25/28/31/34 bez przesunięcia. SHA policzone z plików na dysku (zgodne z FC a9c44f8): 7d3b8421…4af8 i 7858145e…ada0.
- `media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md`: tylko 2 nowe wiersze w sek. A, istniejące bez zmian.
- Nieuniknione przesunięcie: 2 wiersze w sek. A przesuwają wszystkie dalsze wiersze STATUS o +2. Dlatego, zgodnie ze zleceniem operatora, rozszerzono allowlistę o `zlecenia_seedream_G.py` i `zlecenia_seedream_sc7_sc8.py`: zaktualizowano cytowania wierszy STATUS ≥27 (+2; 168 miejsc) i przegenerowano `ZLECENIA_G_sc7_sc8.json` (`--zapisz`).

## TESTY
- Bramka: wszystkie 8 wpisów ZEZWOLENIE (6 dawnych + UJ8-20 + UJ9-17).
- Plik z jednym zmienionym bajtem (UJ8-20 i UJ9-17): ODMOWA (SHA pliku różny od SHA odbioru).
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: błąd 0.
- `test_zlecenia_G.sh`: na HEAD przed zmianą było 8 FAIL (nieaktualny JSON, obraz GPT, limit słów). Po zmianie 2 FAIL, oba istniejące wcześniej (UJ9-06 i UJ9-07: prompt ponad limit 650 słów). Nowych brak.

## BLOKADY
- Poza zakresem, istniejące wcześniej: w `zlecenia_seedream_sc7_sc8.py` cytat „STATUS w. 99” wskazywał wiersz 102 już na HEAD (po +2: 101 kontra 104), więc ten skrypt nadal odmawia z „brak kotwicy”. Nie naprawiano.
- Nieaktualne po +2, poza allowlistą: opis „STATUS w. 370” w wpisie UJ8-10 bramki oraz cytaty wierszy STATUS w README i dokumentach pomocniczych.
- Pracę wykonano w osobnym worktree, bo w głównym drzewie inna sesja ma niezatwierdzone zmiany tych samych plików (PODPIECIE referencji); nie zostały włączone.

## NASTĘPNY KROK
EVAL, potem Final Control. Osobny temat: cytaty STATUS w sc7_sc8 (off-by-3) i limit słów UJ9-06/07.

## DEPLOY/PUSH: NIE WYKONANO
