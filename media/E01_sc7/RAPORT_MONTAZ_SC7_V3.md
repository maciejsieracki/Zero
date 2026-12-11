# Raport montażu sceny 7 v3 (zastępcze UJ8-09)

Operator, 0 USD, bez API. Status: niezatwierdzony (ECHO-314). V1 i v2 nietknięte.

## Pliki
Roboczy `montaz/E01_SCENA07_v3_zastepcze_UJ8-09.mp4` (16,6 MB); do oglądania `media/E01_ADAM_do_testow/E01_SCENA07_ADAM_podglad_v3_zastepcze_UJ8-09.mp4` (ta sama treść). Skrypty: `zloz_sc7_v3.py`, `pomiar_ust_sc7_v3.py`, `dobor_offsetow_sc7_v3.py`, `pomiar_montazu_sc7_v3.py`; wyniki: `offsety_kwestii_v3.json`, `pomiar_ust_sc7_v3.json`, `pomiar_montazu_sc7_v3.json`.

## Klipy
UJ8-04_r2 klatki 0-210 w całości; na końcu dissolve 6 klatek (0,25 s) do UJ8-05/06, bez skrócenia osi (UJ8-05/06 ma 6 klatek wstępu przed in-pointem, różnica klatek tam 0,4). Reszta wg mapowania v3; UJ8-09 zastępcze (Q25).

## Pomiar ust (klatka po klatce: ruch plus rozwarcie)
- UJ8-04_r2: ruch 2,12-4,25, 5,79-6,79, 7,62-9,33 s (0-1 s dryf głowy, usta zamknięte, pominięte).
- UJ8-25_r2: 0,38-4,29 s (usta otwarte od 0,42, artykulacja od 1,38).

## Offsety (P2-007 +0,52, 008 +0,48, 009 −0,22 jak v2)
- P2-002: +0,125 s. Start mowy 2,13 s w klipie, ruch od 2,125 (różnica 0,005). Mowa kończy się 8,55 s, przed dissolve. Pokrycie oknami ruchu 59,7% (offset 0: 57,6%).
- P2-015: −1,125 s. Mowa 0,38-4,05 s, ruch 0,375-4,29 (różnica 0,004), pokrycie 100% (offset 0: 76,5%); drugie zdanie zaczyna się przy artykulacji 1,38 s.

UJ8-04: wyższego pokrycia się nie da. Okna ruchu mają 4,3 s przy 5,8 s mowy, a przerwy 1,5 s i 0,8 s wypadają w środku zdania. Podział kwestii przy pauzie zdań nie daje swobody (dopuszczalny start drugiej części 3,50-3,54 s). Pokrycie 83% wymagałoby zmiany rytmu kwestii, decyzja właściciela.

## Pomiary montażu
- Obraz 147,792 s (3547 kl.) = audio 147,792 s, zgodne z osią.
- Kolejność P2-001..018 zachowana, bez nakładania; start każdej kwestii w stemie zgodny z tabelą.
- Mowa w oknach −20,4 LUFS (cel −20,5 ±1); kwestie −21,7...−18,6; całość −21,8 LUFS, TP −1,3 dBFS, 0 próbek ≥0,999.
- Cisza poniżej −60 dB: 0,34 s na starcie. Luk w tle brak.
- Szwy 28: 25 twardych cięć, dissolve UJ8-04 (stałe różnice 7,1-7,5, bez skoku), UJ8-09 zastępcze, UJ8-18 miękkie. Skoków poza szwami brak.

## Testy
`zloz_sc7.sh --dry-run` (MAPOWANIE=v3) kod 0; `test_bramka_klatek.py` 34 testy OK; `macierz_zaleznosci.py check` DIFF RAZEM = 0; `skan_zestawu.py` kod 0.
