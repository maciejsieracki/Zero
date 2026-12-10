# DOKI-sc9-ECHO230: dokumenty pomocnicze sc9 zgodne z ECHO-230

## Wyzwalacz
- EVAL 2419b0d i FC 2870ad9 (KARTY-sc9-A03) wskazały, że analiza gotowości sc9 i lista pytań do właściciela nadal pokazują D-S9-1 (Q45) jako blokadę. ECHO-230 (Q45 = B) ją rozstrzygnęło.
- FC 2870ad9: temat trzeba zamknąć przed klatkami sc9. Dziś karta sc9 A0.3 pkt 8 powołuje się na analizę sek. 6, która mówi coś innego.

## GOAL
Analiza gotowości sc9/T−7 i lista decyzji sc9–12 pokazują D-S9-1 (Q45) jako rozstrzygnięte przez ECHO-230: UJ13-07 i UJ13-09 nie są wstrzymane, a jedynym warunkiem jest akceptacja wyglądu zdjęcia w telefonie (FA) przez właściciela przed wideo.

## Allowlista
- `docs/produkcja/wideo/ANALIZA_gotowosci_scena9_Oslo_i_T7.md`: wyłącznie wpisy o D-S9-1 / dziewczynkach na zdjęciu i ich skutkach (dziś l. 74, 88, 118, 124).
- `docs/produkcja/DECYZJE_DO_WLASCICIELA_sc9-12.md`: wyłącznie wpisy o Q45 / D-S9-1 (dziś l. 35, 145–166, 1033).
- `docs/produkcja/wideo/RAPORT_DOKI_sc9_ECHO230_r*.md`.

## Kryterium końca (PRAWDA/FAŁSZ)
1. Grep „D-S9-1|Q45|WSTRZYM|BLOKADA” w obu plikach: 0 wpisów wstrzymujących UJ13-07/09 z powodu D-S9-1, poza śladami „było: …”.
2. Każdy zmieniony wpis podaje ECHO-230 i warunek akceptacji FA przed wideo.
3. Każda zmiana ma ślad „było: …”.
4. Brak liczbowego wieku dziecka (ECHO-223).
5. `python3 -I narzedzia/macierz_zaleznosci.py check` → DIFF RAZEM = 0; `python3 -I narzedzia/skan_zestawu.py` → polecenie (błąd) 0.

## Reguła przeciw samooszukiwaniu
- Nie usuwać warunku akceptacji FA i nie zmieniać wyglądu ani inscenizacji.
- Nie zdejmować innych blokad (BRAK DANYCH o wyglądzie dziewczynek LK-05 zostaje jako brak danych do uzupełnienia w generacji wg karty, nie jako blokada decyzji; Q55, Q56, Q74, Q75 bez zmian).
- Nie uznawać tematu za zrobiony po zmianie jednej linii: grep obu plików musi być spójny.

## Procedura naprawcza
Poprawka tylko miejsc wskazanych przez Evaluatora, pod tym samym ID, licznik rund ciągły.

## Zasady wykonawcze
- `git pull --no-edit` przed pracą; commit tylko `git add <własne ścieżki>`; zakaz `-a`, `-A`, `--amend`.
- Zakaz publikacji przez Artifact i jakichkolwiek publikacji zewnętrznych.
- Raport ≤ 400 słów.
