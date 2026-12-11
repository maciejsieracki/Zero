# Raport: statusy akceptacji klatek START gabinetu Very

## Zrobione
- W plikach `.meta.json` zmieniono wyłącznie pole `status` (KANDYDAT na wynik Final Control). SHA, pozostałe pola i obrazy bez zmian.
- ZAAKCEPTOWANA (flash_v1): UJ11-26, 28, 30, 31, 32, 34, 35, 37, 39, 40, 41, 42, 43, 44 (14).
- Z ZASTRZEŻENIEM: 29 (lokalny_v1), 33 (lokalny_v1), 36 (r1_kadr_lokalny_v1), 38 (flash_v1; Aga siedzi bez widocznego krzesła, puste krzesło przy biurku) oraz UJ11-27 `kadr_lokalny_v1` (warunek: kontrola klipu pod kątem pudła A).
- Oryginał UJ11-27 flash_v1 zostaje KANDYDAT (zwrot zamknięty kadrem lokalnym).

## Skrypt `gabinet_Very_klatki.py`
- UJ11-36: obsada Aga sama (zgodnie z kartą). Usunięto Verę z referencji, reguł i opisu ujęcia; kadr z bazy BV4 bez zmian, opis jako zbliżenie od piersi.
- Bramka KONIEC (`przyjety_start`): odrzuca KANDYDAT i pusty, a teraz także status obcy; uznaje ZAAKCEPTOWAN..., PRZYJĘT..., Z ZASTRZEŻ....

## Testy (bez sieci)
14 testów OK: nowe dla obsady UJ11-36, rozpoznawania statusów, meta UJ11-35 START i dry-runu KONIEC; rozszerzony test bramki.

## UJ11-35 KONIEC odblokowany
Dry-run z `--przyjeta` kończy się kodem 0, bez blokad. Komenda generacji (NIE uruchomiona):

`python3 -I media/grafika_seedream/E01_sc9_sc10/gabinet_Very_klatki.py --generuj --tylko UJ11-35_KONIEC --przyjeta UJ11-35_START=media/grafika_seedream/E01_sc9_sc10/E01_SC10_UJ11-35_start_flash_v1.png --limit-usd 0.10`

Koszt: 0,018 USD (pilot Flash, 6 referencji, prompt 564 słowa; poza licznikiem rund). Ewentualna runda 5.5: ok. 0,083 USD.

## Uwagi
- UJ11-36: dotychczasowa klatka powstała z obsadą dwuosobową; zmiana skryptu dotyczy ewentualnych dalszych rund.
- Meta klatek lokalnych/kadru nie mają pól `id`/`sha256` w formacie bramki; dla START 35 nie jest to potrzebne.
