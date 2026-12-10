# RAPORT — PORZADKI-sc7-sc8-04, runda 2 (Operator)

**GOAL:** paczka poprawek 01 każe zrobić UJ8-04 START pełną regenerację, bez maski, z jawnym celem proporcji filar/okno 0,27–0,36, a UJ8-11 START dopuszcza R5 w (f) wyłącznie jako wzór kadru, pozy i drzwi.

**Zakres r2:** nota orkiestratora w `autobot/DECYZJE.md` („PORZADKI-sc7-sc8-04: poszerzenie zakresu przed r2”).

**STATUS:** DONE. Evaluator ocenia r1 i r2 razem.

## Liczniki i nazwy
Źródło: `STATUS_WERYFIKACJI_2026-12-10.md`, sekcja C. UJ8-04 v2 i UJ8-11 v2 to przebieg 2/5, a następny jest 3/5. `ls`/`find` w `media/grafika_wyniki` nie znajduje żadnego pliku `UJ8-04*v3*` ani `UJ8-11*v3*`, więc następne wolne `_vN` to `_v3`.

`media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`, każda zmiana ze śladem „was” z pełnym poprzednim tekstem:
- Nagłówki §3.2 i §3.3: „pass 2 of 5” → „pass 3 of 5”. Dopisano też, że v2 dostało BLOCK (FC GRAF-API-010 i -009).
- (h) w §3.2 i §3.3: `_v2` / RUN 2 of 5 → `E01_SC07_UJ8-04_start_v3.png` i `E01_SC07_UJ8-11_start_v3.png`, RUN 3 of 5. Dodano zakaz nadpisania v2 (§0.2).
- §0.1, tabela przebiegów: nowe wiersze UJ8-04 i UJ8-11 (pass 3 of 5). Wiersz „the other 14” zmieniono na „the other 12”.
- Whitelist, wiersze 2 i 3: nazwy wyjściowe zmienione na `_v3`.
- §1, wiersze 2 i 4: 2/5 → 3/5, `_v2` → `_v3`.

## REJESTR_UWAG (`media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md`)
- K-004, warunek zaliczenia, sformułowany pod pełną regenerację:
  - kadr K2 i poza Marka jak we wzorze, czyli w pliku z paczki 01;
  - dwa okna i parapet jak w UJ8-10;
  - proporcja filar/okno 0,27–0,36 dla KAŻDEGO okna, mierzona natywnie przy y=20 według definicji z FC-010;
  - brak śladów maski i łat, brak halo i obwódki, brak ducha słupka;
  - usta ≥ ok. 40 px.
  - Ślad zawiera pełny poprzedni tekst („okna, parapet i Marek bez zmian”).
- K-004 i K-005, pole „Stan”: przebieg 3 z 5 i plik `_v3`. Każda zmiana ma ślad.

## Kontrole
- Bloki kodu: nie doszedł żaden ślad. Jedno trafienie `start_v2` w bloku UJ8-23 KONIEC było w pliku wcześniej i jest prawidłowe, bo to nazwa wejścia.
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) 0.
- Brief się nie zmienił, więc ZIP i INDEKS nie wymagają przebudowy.
- Brak liczby lat dziecka. Nie ruszano niczego poza allowlistą i notą r2.

## Uwagi
Nagłówki pozostałych sekcji (3.4–3.10) nadal mają „pass 2 of 5”. Część tych klatek ma już według STATUS nowe przebiegi, np. UJ8-12 v3. Te sekcje są poza zakresem r2, a sprawa wymaga osobnego tematu.

**Pliki:** 2 powyższe + ten raport.
**PUSH:** wykonany (hash w odpowiedzi Operatora).
