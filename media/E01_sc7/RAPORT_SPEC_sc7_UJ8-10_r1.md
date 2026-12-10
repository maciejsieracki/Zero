# RAPORT SPEC-sc7-UJ8-10-ODSWIEZ, runda 1 (Operator)

**STATUS:** PASS (kryterium binarne spełnione), do oceny przez Evaluatora.

**GOAL:** spec sc7 pokazuje przyjęcie UJ8-10 START, komentarz w zbuduj_spec_sc7.py w. 35 nie mówi już „OCZEKUJE”, INWENTARZ w. 12 podaje 6 wpisów ODBIORY.

## Zmiany (tylko allowlista)
1. `media/E01_sc7/spec_sc7_flash480.json`: przebudowany skryptem `python3 -I media/E01_sc7/zbuduj_spec_sc7.py`, bez flagi `--generuj`, więc bez żądań sieciowych. Ręcznie nie edytowałem JSON. Diff to jeden hunk we wpisie UJ8-10: START OCZEKUJE → PRZYJĘTA (plik, zrodlo_statusu, sha_odbioru, zrodlo_sha), `first_frame` = `../grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/UJ8-10_START_v2/E01_SC07_UJ8-10_start_1920x1080.png`, `bramka_powody` = [], `gotowy_do_generacji` = true. Inne ujęcia się nie zmieniły.
2. `media/E01_sc7/zbuduj_spec_sc7.py` w. 35 to sam komentarz: „eksport v2 PRZYJĘTA (FC GRAF-API-014 r3, SHA eed8e95e…b474; wpis ODBIORY po BRAMKA-ODBIORY-SYNC)”. Po zmianie przebudowa daje identyczny JSON.
3. `media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md` w. 12: „Ma dokładnie 6 wpisów: UJ8-22, UJ8-25, UJ8-26, UJ8-30, UJ9-15, UJ8-10.”

## Testy
- Plik first_frame istnieje. sha256sum = eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474, zgodny z ODBIORY.
- `BR.odbior('UJ8-10','start')` = (True, …). `BR.bramka(klip UJ8-10, KARTY_UJEC_P2.md, 'UJ8')` = [], czyli PASS.
- Skrypt podaje: gotowe do generacji 3 z 29 klipów.
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.

## Uwagi (poza allowlistą, nie zmieniałem)
INWENTARZ w. 8, 40, 92 i 109 nadal opisują UJ8-10 jako WAIT procesowy, FC_r2 i „nie ma jej w BRAMKA”. Dopisek w w. 113 już mówi o przyjęciu. Te wiersze można odświeżyć w osobnym temacie.

Nie wywoływałem płatnego API. Nie dotykałem media/referencje/.
