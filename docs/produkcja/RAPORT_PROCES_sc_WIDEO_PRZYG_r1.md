# RAPORT PROCES-sc-WIDEO-PRZYG r1

STATUS: DONE (do oceny Evaluatora)
DOMAIN: produkcja E01, proces (bramka gotowości, rejestr błędów)
TEMAT: PROCES-sc-WIDEO-PRZYG

GOAL (dosłownie): Bramka gotowości ma nowy punkt BG-08 z dowodem, a rejestr błędów E01 ma zapisany błąd sc7–8 (brak specyfikacji wideo i skryptu montażu) z odsyłaczem do BG-08. Dzięki temu żadna następna scena nie przejdzie bramki bez tych plików.

## ZMIANY (tylko dodania, 0 usuniętych wierszy)
- `docs/produkcja/CHECKLISTY_KONTROLI_E01.md`:
  - §0: wiersz BG-08 (ID, Sprawdź, Dowód, Rejestr B-244, „☐ TAK ☐ NIE”) pod BG-07; pliki w `media/E01_scNN/`: `zbuduj_spec_scNN.py` + `spec_scNN_*.json` (wpis na ujęcie, suma = oś audio ±1 klatka), `montaz/zloz_scNN.sh --dry-run` (kod 0), README z kosztem; dowód braku żądań bez `--generuj`; kiedy: z kartami i audio, przed przyjęciem paczki klatek.
  - tabela pokrycia: wiersz B-244 → sekcja 0: BG-08.
  - lista „10 najczęstszych błędów” i wstęp §0 nietknięte.
- `docs/produkcja/REJESTR_BLEDOW_E01.md`:
  - nowa sekcja „UZUPEŁNIENIE — PROCES-sc-WIDEO-PRZYG” z wpisem B-244 (format 10 kolumn jak B-238/B-243), odsyła do BG-08 i ECHO-251;
  - w podsumowaniu dopisane 2 wiersze licznika (kategoria +1, „Razem po dopisie 2026-12-10 (3) (B-244)” = 244), wzorem dopisu B-243. Jeśli Evaluator uzna je za poza allowlistą — do usunięcia procedurą naprawczą.
- ten raport.

## TESTY
1. BG-08 w formacie tabeli §0: PRAWDA.
2. B-244 istnieje, odsyła do BG-08 i ECHO-251: PRAWDA.
3. Tabela pokrycia B-244 → BG-08: PRAWDA.
4. `git diff`: 12 dodanych, 0 usuniętych wierszy: PRAWDA.
5. `python3 -I narzedzia/macierz_zaleznosci.py check` → DIFF RAZEM = 0; `python3 -I narzedzia/skan_zestawu.py` → polecenie (błąd) 0: PRAWDA.
- Reguła przeciw samooszukiwaniu: BG-08 jest szablonem (☐ TAK ☐ NIE), dla sc7–8 niezaznaczony; w B-244 stan „BG-08 dla sc. 7–8 niezaznaczony”.

## BLOKADY
Brak. Uwaga: katalogi `media/E01_scNN/` jeszcze nie istnieją (repo ma stare `media/scenaN`); BG-08 opisuje konwencję docelową.

## NASTĘPNY KROK
Ocena Evaluatora i Final Control; wykonanie dla sc7–8 w WIDEO-sc7-sc8-PRZYG-01.

DEPLOY: nie dotyczy
PUSH: NIE WYKONANO
