# PROCES-sc-WIDEO-PRZYG: punkt bramki gotowości dla specyfikacji wideo i montażu

## Wyzwalacz
ECHO-251 (właściciel, 2026-12-10): przygotowanie wideo i montażu ma być robione od razu, przy przygotowaniu każdej sceny.

## GOAL
Bramka gotowości ma nowy punkt BG-08 z dowodem, a rejestr błędów E01 ma zapisany błąd sc7–8 (brak specyfikacji wideo i skryptu montażu) z odsyłaczem do BG-08. Dzięki temu żadna następna scena nie przejdzie bramki bez tych plików.

## Allowlista
- `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`:
  - §0: nowy wiersz BG-08;
  - tabela pokrycia: wiersz nowego błędu;
  - jeśli jest lista „10 najczęstszych błędów”, nie ruszać jej.
- `docs/produkcja/REJESTR_BLEDOW_E01.md`: nowy wpis B-244.
- `docs/produkcja/RAPORT_PROCES_sc_WIDEO_PRZYG_r*.md`.

## Treść BG-08
Sprawdzenie: dla sceny istnieją w `media/E01_scNN/`:
- `zbuduj_spec_scNN.py` i `spec_scNN_*.json`, z jednym wpisem na każde ujęcie z kart i sumą długości równą osi audio (tolerancja 1 klatka);
- `montaz/zloz_scNN.sh`, którego `--dry-run` kończy się kodem 0;
- README z kosztem wideo.

Dowód:
- liczba wpisów w spec równa liczbie ujęć w karcie;
- wynik `--dry-run`;
- skrypty nie wysyłają żądań bez flagi `--generuj`.

Kiedy: przed przyjęciem paczki klatek sceny, czyli razem z kartami i audio.

## Kryterium końca (PRAWDA/FAŁSZ)
1. Wiersz BG-08 ma format tabeli §0 (ID, Sprawdź, Dowód, Rejestr, TAK/NIE).
2. B-244 istnieje i odsyła do BG-08 oraz ECHO-251.
3. Tabela pokrycia ma B-244 → BG-08.
4. Żadnych innych zmian. Diff zawiera tylko dodania.
5. Macierz DIFF 0, skan 0.

## Reguła przeciw samooszukiwaniu
Nie wpisywać BG-08 jako „TAK” dla sc7–8. Wiersz jest szablonem z polem do zaznaczenia.

## Procedura naprawcza
Poprawka tylko wskazanego wiersza, z tym samym ID.

## REGUŁA KONTYNUACJI (wklej w każdy prompt operatora klipów)

REGUŁA KONTYNUACJI (ECHO-385, 387, 388; obowiązek, nadrzędna): gdy scena i widok się nie zmieniają, nowy klip zaczyna się OSTATNIĄ DOBRĄ klatką poprzedniego ujęcia z zatwierdzonego montażu jako PIERWSZĄ klatką generacji (wyciągnięta bez przetwarzania, z SHA-256). Referencje pokoju i postaci tylko uzupełniają. Generowanie z samych referencji/opisu wyłącznie przy zmianie sceny lub widoku, z uzasadnieniem w raporcie. Wada ostatniej klatki idzie do raportu i do pokazania właścicielowi, bez cichej podmiany. Evaluator/FC: SHA pierwszej klatki różne od SHA ostatniej klatki poprzedniego ujęcia = automatyczny FAIL (chyba że opisany wyjątek zmiany sceny/widoku). Bez tego nie generuj. Kod: `media/E01_wspolne/bramka_kontynuacji.py` odmawia generacji bez wpisu w `media/E01_wspolne/KONTYNUACJE.json` albo bez jawnego `--zmiana-sceny-widoku "uzasadnienie"`.
