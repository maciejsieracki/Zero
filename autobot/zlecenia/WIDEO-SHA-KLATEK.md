# WIDEO-SHA-KLATEK: bramka płatnej generacji wideo (sc7–8)

## Wyzwalacz
Warunek FC d044ab4 (WIDEO-sc7-sc8-PRZYG-01): przed pierwszym `--generuj` w sc7 bramka ma egzekwować odbiór klatki i blokady z karty. Decyzja techniczna orkiestratora (ECHO-245).

## GOAL
Skrypty `media/E01_sc7/zbuduj_spec_sc7.py` i `media/E01_sc8/zbuduj_spec_sc8.py`, wraz z ich trybem `--generuj`, odmawiają płatnego wywołania dla każdego klipu, który spełnia którykolwiek z warunków:
- klatka nie ma odbioru w STATUS albo FC;
- SHA-256 pliku klatki różni się od SHA zapisanego w odbiorze;
- ujęcie jest zablokowane w karcie (UJ8-25…27 do decyzji właściciela, UJ8-09 do Q25), także z `--audio-echo218`.

Pole `gotowy_do_generacji` odzwierciedla te same warunki.

## Allowlista
- `media/E01_sc7/zbuduj_spec_sc7.py`, `media/E01_sc7/spec_sc7_flash480.json`, `media/E01_sc7/README.md`.
- To samo dla `media/E01_sc8/`.
- Ewentualny wspólny moduł `media/E01_wspolne/bramka_klatek.py`.
- `docs/produkcja/wideo/RAPORT_WIDEO_SHA_KLATEK_r*.md`.

## Kryterium końca (PRAWDA/FAŁSZ)
1. Test bez sieci: dla klatki z niezgodnym SHA, dla klatki bez odbioru i dla UJ8-25, UJ8-26, UJ8-27, UJ8-09 polecenie `--generuj` kończy się kodem ≠ 0 przed jakimkolwiek żądaniem. Sieć ma być odcięta (`unshare -rn`). Komunikat podaje powód.
2. Dla ujęcia z odbiorem i zgodnym SHA (np. UJ8-22) bramka przepuszcza do etapu żądania. W teście bez sieci żądanie się nie udaje, co jest oczekiwane. Nie wolno wykonać żadnego płatnego wywołania.
3. `gotowy_do_generacji` ma wartość false dla wszystkich klipów z kryterium 1.
4. Lista blokad z karty jest czytana z pliku karty albo zapisana w jednym miejscu z odsyłaczem do wiersza karty.
5. `--dry-run` montażu kończy się kodem 0. Liczba klipów i długości się nie zmieniły.
6. Macierz DIFF 0, skan 0.

## Reguła przeciw samooszukiwaniu
- Nie testować bramki na mocku, który sam zwraca „odmowę”. Test musi przejść przez prawdziwą ścieżkę `--generuj` aż do miejsca przed żądaniem.
- Nie uznawać odbioru na podstawie MANIFEST dostawcy. Liczy się tylko STATUS albo FC sesji weryfikacyjnej (lekcja GRAF-API-014).

## Procedura naprawcza
Poprawka tylko wskazanego warunku, pod tym samym ID. Przed rundą 4 potrzebna nota orkiestratora.

## REGUŁA KONTYNUACJI (wklej w każdy prompt operatora klipów)

REGUŁA KONTYNUACJI (ECHO-385, 387, 388; obowiązek, nadrzędna): gdy scena i widok się nie zmieniają, nowy klip zaczyna się OSTATNIĄ DOBRĄ klatką poprzedniego ujęcia z zatwierdzonego montażu jako PIERWSZĄ klatką generacji (wyciągnięta bez przetwarzania, z SHA-256). Referencje pokoju i postaci tylko uzupełniają. Generowanie z samych referencji/opisu wyłącznie przy zmianie sceny lub widoku, z uzasadnieniem w raporcie. Wada ostatniej klatki idzie do raportu i do pokazania właścicielowi, bez cichej podmiany. Evaluator/FC: SHA pierwszej klatki różne od SHA ostatniej klatki poprzedniego ujęcia = automatyczny FAIL (chyba że opisany wyjątek zmiany sceny/widoku). Bez tego nie generuj. Kod: `media/E01_wspolne/bramka_kontynuacji.py` odmawia generacji bez wpisu w `media/E01_wspolne/KONTYNUACJE.json` albo bez jawnego `--zmiana-sceny-widoku "uzasadnienie"`.
