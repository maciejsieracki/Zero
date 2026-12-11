# Raport montażu sceny 7 v2 (zastępcze UJ8-09)

Koszt 0 USD, bez API. Status: niezatwierdzony (ECHO-314). V1 nietknięte.

## Pliki
Roboczy `media/E01_sc7/montaz/E01_SCENA07_v2_zastepcze_UJ8-09.mp4` (16,5 MB). Do oglądania `media/E01_ADAM_do_testow/E01_SCENA07_ADAM_podglad_v2_zastepcze_UJ8-09.mp4` (6,8 MB). Skrypty `zloz_sc7_v2.py`, `lokalne_poprawki_sc7_v3.py`, `pomiar_ust_sc7_v2.py`; tabela `offsety_kwestii_v2.json`.

## (1) Offsety audio (wideo bez zmian)
Pomiar: różnica klatek w obszarze ust, sprawdzona na wycinkach. Czasy w klipie [s].

- P2-007 / UJ8-10: usta od 2,17, kwestia 1,50, offset +0,52, rozjazd po offsecie −0,15 (OK).
- P2-008 / UJ8-12: usta 2,17, kwestia 1,50, offset +0,48, rozjazd −0,19 (OK).
- P2-009 / UJ8-13: usta ok. 1,0 (widoczne od cięcia 1,08), kwestia 1,50, offset −0,22, rozjazd +0,20 (OK).
- P2-015 / UJ8-25: usta 1,95, kwestia 1,50, offset 0 (rozjazd −0,45).
- P2-002 / UJ8-04: usta 2,50, kwestia 2,00, offset 0 (rozjazd −0,50).

Ograniczenia: 008 kończy się 0,09 s za cięciem; 009 przesunięta tylko tyle, by nie nakładać się na 008 (przerwa 0,11 s, było 0,81 s). W UJ8-10 usta kończą się 0,4 s przed kwestią; w UJ8-13 usta 1,7 s, kwestia 0,9 s. Pozostałych 13 klipów nie mierzyłem.

## (2) UJ8-04 i UJ8-25: przesunięcie nie wystarcza
- UJ8-04: usta ruszają się 2,50-3,29 s i 5,25-6,92 s, razem 2,5 s z 6,4 s kwestii. Propozycja: płatny regen, ok. 0,68 USD (decyzja właściciela).
- UJ8-25: kwestia 3,65 s, usta 1,95-4,35 s, kwestia kończy się przy cięciu, więc brak miejsca na przesunięcie. Wymaga regenu albo decyzji.

## (3) UJ8-26
`UJ8-26_lokalny_v1.mp4` + meta: klatki 0-86 żywe, od 87 dryf kamery, przytrzymana klatka 86 (126,375 s sceny); mowa kończy się w klatce 85.

## (4) UJ8-09 zastępcze (Q25 otwarte)
`UJ8-09_zastepcze_v1.mp4`: ostatnia klatka UJ8-08 wygaszana do czerni (28 kl.), żółta etykieta „ZASTEPCZE UJ8-09”. To nie klip ujęcia.

## (5) P2-016
Etykieta „wariant norweski” była stara (ECHO-318/319/320, Vera po polsku, tekst nagrania polski). W `E01_SCENA07_os_v6.json` status „gotowa (język PL)” plus `korekta_statusu`; nagrania bez zmian, brak ASR. P2-015 ma podobną etykietę, nie ruszałem; skrypt audio v6 niesie starą.

## Pomiary v2
Obraz 147,792 s = audio 147,792 s (3547 kl.); kolejność P2-001..018 zachowana, bez nakładania. Całość −21,8 LUFS, TP −1,3 dBFS, 0 próbek ≥0,999. Mowa w oknach −20,3 LUFS (cel −20,5 ±1). Cisza poniżej −60 dB: 0,3 s.

## Testy
`zloz_sc7.sh --dry-run` kod 0; `test_bramka_klatek.py` kod 0, wynik OK (KONTROLE BŁĄD to testy negatywne); `macierz_zaleznosci.py check` DIFF RAZEM = 0; `skan_zestawu.py` kod 0.
