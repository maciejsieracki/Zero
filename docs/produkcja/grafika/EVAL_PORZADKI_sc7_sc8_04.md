# EVAL — PORZADKI-sc7-sc8-04 (Evaluator AutoBot)

## r1+r2 — commity 2a7698d (r1), 8001198 + eb06ae3 (r2); raporty `RAPORT_PORZADKI_sc7_sc8_04_r1.md`, `_r2.md`

Punkt odniesienia: zlecenie `autobot/zlecenia/PORZADKI-sc7-sc8-04.md` i nota orkiestratora 0e4d354 w `autobot/DECYZJE.md` (zakres r2: liczniki i nazwy, K-004). Ocena od zera, po `git pull`. Diff liczony od 9e49574 do eb06ae3.

**WERDYKT: PASS-WITH-NOTES**

| # | Kryterium | Wynik | Dowód |
|---|---|---|---|
| 1 | Diff w allowliście, bez usunięć spoza GOAL | TAK | Trzy commity Operatora zmieniają tylko `POPRAWKI_PACZKA_01_sc7_sc8.md` (+43/−28), `REJESTR_UWAG_WIDEO_DO_KLATEK.md` (+4/−4) i 2 raporty. Inne pliki w zakresie 9e49574..eb06ae3 (DECYZJE, PRZEKAZANIE, `OD_ORKIESTRATORA_DLA_GRAFIKI.md`) pochodzą z commitów orkiestratora 0e4d354 i fc92cb9. W paczce zmienione są tylko: L6, whitelist w. 2 i 3, §0.1 (wiersze UJ8-04/UJ8-11 i „other 12”), §1 w. 2 i 4, §3.2 i §3.3 (nagłówek, (f), (h)). W rejestrze zmienione są dopis K2-001, K-004 (warunek, Stan) i K-005 (Stan). Każdy z 32 usuniętych wierszy ma zamiennik ze śladem. |
| 2 | Brak polecenia maskowania UJ8-04 | TAK | Grep w §3.2 (l. 272–352) na mask, M1, local edit, patch, 4–6, composite, EDIT SCOPE, byte-identical, „0 changed”. Wszystkie trafienia to ślady „was”, negatyw (e), zakaz w (c) („No mask, no patch, no composite”), uzasadnienie metody albo punkt (g) „not an edit, composite…”. W tabelach: §1 w. 2 „full regeneration, no mask”, whitelist w. 2 „not a base”, L6. §6 (l. 941) nie opisuje metody. |
| 3 | Proporcja filar/okno jak w FC GRAF-API-010 | TAK | FC.md §2/§6 i EVAL_a F5: pomiar natywny przy y=20; filar to ściana między ościeżami, okno od ramy zewnętrznej do ościeża; 0,27–0,36 dla KAŻDEGO okna. §3.2(b), (g), prompt (d) i K-004 podają to samo i wprost wykluczają średnią. M09 (0,4–0,6) usunięto z roli wzoru proporcji; uzasadnienie jest w śladzie, zgodne z FC §2. |
| 4 | R5 w §3.3(f) | TAK | `poprawki_paczka_01/uj8_11_v2/DOWOD_UJ8-11_R5_native.png` istnieje: 1672×941 RGB, SHA-256 `d0b189ec…029c`, zgodny z wpisem w (f), z `MANIFEST_UJ8-11_V2.json` i `_produkcja.md` („Exact immutable R5 PNG”). Obejrzany przez Read: drzwi zajmują x≈415–810, cały środek leży w lewej połowie kadru, Vera po lewej, Marek po prawej. Cel jest ograniczony: kadr, pozy, strona drzwi. Zakazy: wzór ust i warg, baza, maska i łata. Współrzędne drzwi pochodzą z (b)/(g), bo w R5 drzwi są ≈45 px za bardzo w prawo (FC-009). Prompt (d)/(e) §3.3 bez zmian (porównanie skryptem). |
| 5 | Liczniki, nazwy `_v3`, §0.1 | TAK, z uwagą N1/N2 | STATUS_WERYFIKACJI sekcja C: UJ8-04 v2 i UJ8-11 v2 = przebieg 2/5, następny 3/5. Nowszy stan `origin/claude/grafika-api` (711485f) tego nie zmienia. Pliki `*UJ8-04*v3*` i `*UJ8-11*v3*` nie istnieją ani w working tree, ani na gałęzi grafika-api, więc nic nie zostanie nadpisane. (h) zawiera zakaz nadpisania v2. Rachunek „other 14 − 2 = other 12” zgadza się z poprzednim tekstem tabeli. |
| 6 | K-004 a pełna regeneracja | TAK | Warunek mówi teraz: kadr i poza jak w pliku P01, okna i parapet jak w UJ8-10, 0,27–0,36 dla każdego okna, brak śladów, halo i ducha słupka, usta ≥ ok. 40 px. „Bez zmian” zostało tylko w śladzie. Zgodne z §3.2(c)/(f)/(g) i z K2-001 („nie wstrzymuje pełnej regeneracji”). |
| 7 | Ślady, bloki kodu, wiek | TAK | Porównanie promptów słowo po słowie (9e49574 ↔ eb06ae3): 6 zmian w (d) i 1 wstawka w (e). Ślad r1 pod (d) i (e) pokrywa wszystkie z pełnym poprzednim tekstem. Pozostałe ślady też zawierają pełny poprzedni tekst. W blokach ```text 0 trafień „PORZADKI/was/było”, a liczba bloków jest ta sama (40). Brak liczby lat dziecka („about 41” to Marek, „29 years ago” to czas akcji). |
| 8 | Narzędzia, ZIP/INDEKS | TAK | `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: polecenie (błąd) 0. ZIP zawiera tylko INDEKS.txt jako tekst. Ani INDEKS, ani `zbuduj_paczke.py` nie zawierają paczki 01 ani rejestru, a brief się nie zmienił, więc słusznie bez przebudowy. |
| 9 | GOAL, limit | TAK | GOAL w obu raportach jest dosłownie taki jak w zleceniu. `wc -w`: 397 i 399 słów (≤ 400). |

**Uwagi (nieblokujące):**
- N1 (forma, r2): ślad „[PORZADKI-sc7-sc8-04 r2: rows UJ8-04 and UJ8-11 added …]” stoi w §0.1 między wierszami tabeli, po pustej linii. Ostatni wiersz „| the 4 accepted frames | … |” odpada przez to od tabeli i renderuje się jako ciąg dalszy akapitu śladu. W surowym tekście treść jest kompletna. Przy najbliższej edycji przenieść ślad pod tabelę.
- N2 (stan poprzedni, nie wina r1/r2): §0.1 nie zgadza się z §1. §1 ma 17 odrzuconych klatek paczki 01, a §0.1 liczy UJ8-01, UJ9-02, UJ8-04, UJ8-11 i „other 12”, czyli 16. Do tego UJ9-03 spoza paczki. Rozjazd o 1 był już w „other 14”. Wiersz „other 12 … pass 2 of 5” jest też nieaktualny dla UJ8-12 (v3 = 3/5, następny 4/5), UJ8-25 (v2 PRZYJĘTA) i UJ9-04..10 („via INSTRUKCJA”, bez przebiegu w tym pliku).
- N3 (kosmetyka): K-005 „Stan” podaje `E01_SC07_UJ8-11_start_v3.png` dwa razy. Pole „Wynik Grafiki” K-004/K-005 nadal mówi tylko o paczce 01, bez wyniku v2 (BLOCK). Poza GOAL.

**Uwaga Operatora (§3.4–3.10 „pass 2 of 5”): nie blokuje tego tematu, osobny temat o wysokim priorytecie.** GOAL i nota 0e4d354 obejmują tylko UJ8-04 i UJ8-11, a allowlista zawęża zmiany do ich sekcji. Ryzyko jest jednak realne, nie tylko formalne. Pole (h) §3.4 każe zapisać `E01_SC07_UJ8-12_start_v2.png`, a ten plik już istnieje, istnieje też v3. Podobnie `_v2` dla UJ8-20 i UJ8-23 START oraz `_v3` dla UJ8-01 wskazują pliki, które już są w `poprawki_paczka_01/`. Proponowany temat PORZADKI-sc7-sc8-05 obejmuje: liczniki i (h) wszystkich sekcji §3 według STATUS_WERYFIKACJI, tabele §0.1 i §1 (razem z N1 i N2), z zachowaniem §0.2.

## r3 — commit 992f9ed; raport `RAPORT_PORZADKI_sc7_sc8_04_r3.md`

**WERDYKT: PASS-WITH-NOTES**

| # | Kryterium | Wynik | Dowód |
|---|---|---|---|
| 1 | N1: tabela §0.1 ciągła, ślady pod tabelą | TAK | Na surowym tekście (l. 78–86) nagłówek, separator i 8 wierszy danych od UJ8-01 do „the 4 accepted frames” następują po sobie bez pustej ani nietabelowej linii. Pod tabelą, po pustej linii, stoi ślad r2 o niezmienionej, pełnej treści, a obok ślad r3 z opisem przeniesienia. |
| 2 | N3: K-005 | TAK | W polu „Stan” po usunięciu nawiasów śladów `E01_SC07_UJ8-11_start_v3.png` występuje raz, a `v2.png` w tekście czynnym nie występuje. Ślad r3 podaje pełny poprzedni nawias. W polu „Wynik” dopisano: v2, przebieg 2 z 5, FC = BLOCK (FC GRAF-API-009). Plik `media/grafika_api/2026-12-10_weryfikacja_UJ8-11v2_UJ9-01v2/FC.md` istnieje, w l. 7: „BLOCK — potwierdzony”. Ślad r3 zawiera pełny poprzedni tekst. |
| 3 | Brak regresji, zakres diffu | TAK | Commit 992f9ed zmienia tylko 2 hunki (§0.1 i K-005) oraz dodaje raport. Pozostałe zmiany w eb06ae3..992f9ed pochodzą z commitów orkiestratora i przeniesienia grafika-api (d3aefe0, c9bfa98, bc217bb, f86224f) oraz z mojego EVAL b11554a, nie od Operatora. Ustalenia r1+r2 (§3.2, §3.3, K-004, liczniki) są nietknięte. |
| 4 | Bloki promptów | TAK | W diffie 992f9ed nie ma żadnej linii z ```. Bloki §3.2 i §3.3 bez zmian. |
| 5 | Narzędzia | TAK | `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: polecenie (błąd) 0. |
| 6 | GOAL, limit | TAK | GOAL jest dosłownie taki jak w zleceniu. `wc -w` = 241 (≤ 400). |

**Uwagi (nieblokujące):**
- N4: moja uwaga N3 z r1+r2 dotyczyła pola „Wynik Grafiki” w K-004 i K-005. Runda r3, zgodnie z poleceniem koordynatora, poprawiła tylko K-005. K-004 nadal podaje tylko „paczka 01 (przebieg 1 z 5): Final Control = ODRZUCONA” i nie ma wyniku v2 (BLOCK, FC GRAF-API-010). To kosmetyka. Można to dołączyć do PORZADKI-sc7-sc8-05.
- N2 (rozjazd §0.1 z §1, stały „pass 2 of 5”) i §3.4–3.10 pozostają do osobnego tematu, jak w r1+r2.
