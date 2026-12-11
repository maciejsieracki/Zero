# Raport montażu sceny 7, wersja robocza bez UJ8-09 (ECHO-311)

Koszt 0 USD, bez API, bez Artifact. Status: niezatwierdzony (ECHO-314), czeka na Evaluatora i FC.

## Pliki
- Roboczy: `media/E01_sc7/montaz/E01_SCENA07_v1_bez_UJ8-09.mp4` (16,7 MB, SHA-256 b3df023a...a90c3). Nowy plik, nic nie nadpisano.
- Do oglądania: `media/E01_ADAM_do_testow/E01_SCENA07_ADAM_podglad_v1_bez_UJ8-09.mp4` (9,4 MB, przekodowany, SHA-256 e4c178f6...74814d).
- Skrypt: `media/E01_sc7/montaz/zloz_sc7_bez_UJ8-09.py`. `zloz_sc7.sh` wymaga 29 klipów, więc osobny skrypt z tą samą osią i miksem.

## Skład
Oś i miks v6 (18 gotowych nagrań ElevenLabs, tło, foley, muzyka). Klipy lokalne: UJ8-01 v1, UJ8-19 v1, UJ8-04 v2, UJ8-25 v2 (SHA zgodne z meta); reszta oryginały. UJ8-09 (Q25) to czarna plansza 1,167 s (28 kl.), dzięki czemu audio nie traci synchronizacji; kwestia P2-006 Very pada na czarnym. Napis czasu „WARSAW. 29 YEARS AGO” (0,5-4,5 s) zostaje jak w skrypcie i karcie (ECHO-152); to nie napisy do dialogów. Dialogi polskie, bez napisów.

## Pomiary
- Długość: obraz 147,792 s = audio 147,792 s, 3547 kl., 854x480, 24 kl./s, AAC 48 kHz stereo.
- Całość: -21,8 LUFS, TP -1,3 dBTP; bez przesterowania (0 próbek clip).
- Mowa w oknach: -20,3 LUFS (cel -20,5 ±1, ECHO-199).
- Luki: poniżej -60 dB tylko 0,34 s na starcie; poniżej -45 dB pięć przerw 0,4-0,85 s (5,2; 23,1; 40,8; 53,3 s) między kwestiami, tło ciągłe.

## Synchronizacja kwestii z oknami ust
Start i koniec 18 kwestii względem okien z kart: różnica 0,00 s (miks zbudowany z tych samych okien). Rozbieżności faktyczne ust w klipach, z EVAL (wady generatora):
- UJ8-04 v2: usta ruszają 2,5-3,2 s i 5,4-6,8 s wobec okna 2,0-8,43 s; start ok. 0,5 s po dźwięku, ok. 3,7 s zamkniętych ust podczas mowy.
- UJ8-25 v2: usta od 2,08 s wobec okna 1,51 s (ok. +0,55 s), koniec ok. 0,75 s przed.
- UJ8-09: kwestia bez obrazu (czarny).
Reszty ust nie mierzyłem; według EVAL mieszczą się w oknach.

## Przejścia
Wszystkie 28 cięć proste; 26 widocznych skoków obrazu w miejscach cięć, 0 poza nimi. Bez skoku: UJ8-02/03 i UJ8-17/18 (ten sam pokój). Zamrożenia: UJ8-01 (0,79-4,0 s), UJ8-19 (cały klip, 4 s), końcówki UJ8-04 (27,2-28,9 s) i UJ8-05/06 (33,8-34,9 s). Czarna plansza 43,667-44,833 s to jedyny czarny fragment.

## Testy po montażu
`zloz_sc7.sh --dry-run`: kod 0 (brak tylko UJ8-09, blokada bramki); `macierz_zaleznosci.py check`: DIFF RAZEM = 0; `skan_zestawu.py`: kod 0.

## Do decyzji
Q25 (UJ8-09). Wady ust UJ8-04 i UJ8-25 oraz zamrożenia to decyzja orkiestratora (regeneracja płatna).
