# EVAL BRAMKA-ROLA-SHA — runda 1 (Evaluator)

**Werdykt: PASS-WITH-NOTES.** Commit 806f521 sprawdzony względem `autobot/zlecenia/BRAMKA-ROLA-SHA.md`.

## Test własny (scratchpad `eval_sha_r1_skrypt/ev.py`, kopia repo, scenariusze ze zlecenia): 167/177 (10 rozbieżności = uwagi 1–3, żadna w GOAL)
- 6/6 przyjęć → PASS.
- (a) Kopia START → `_koniec`/`_KONIEC`/`_Koniec` + wpis KONIEC + ręczny wiersz „ID KONIEC” w STATUS, 6 ID × 3 → ODMOWA (18/18). Plik = START przy innym `sha256` wpisu → ODMOWA (6/6).
- (b) `XUJ8-25`, `-UJ8-25`, `_UJ8-25`, `aUJ8-25` → ∅; e2e UJ8-25 KONIEC + wiersz „XUJ8-25 KONIEC” → ODMOWA.
- (c) 9 zapisów (`_start-koniec`, `_koniec.start`, `_Start_Koniec`, `_startkoniec`…) × 2 role → ODMOWA.
- 31 ID z sek. B/G (FAIL/WAIT/WSTRZYMANA) × START/KONIEC → ODMOWA (62/62). Stare ODMOWY (kopia wpisu START, podciągi ID) nadal ODMOWA.
- Ten sam test na 806f521^: 42 niezgodności, więc test rozróżnia.

## Diff i kontrole
- W. 1–44 (ODBIORY) identyczne z 806f521^; w. 22/25/28/31/34 zgodne z `zlecenia_seedream_G.py` i `_sc7_sc8.py`.
- `status_sek_a(` w całym repo (.py/.sh/.md/.json): tylko .md (raport, EVAL r2, FC, zlecenie, rejestr). Usunięcie poprawne.
- Docstring `rola_z_nazwy()` zgodny z kodem.
- Spec sc7 (kopia, bez `--generuj`): 3/29, plik identyczny.
- Macierz DIFF RAZEM = 0; skan polecenie (błąd) 0.
- Raport nie cytuje GOAL. Opis zmian (a)–(c) i usunięcie funkcji są zgodne ze zleceniem.

## Uwagi (nie blokują)
1. **Kontrola dodatnia.** Legalny KONIEC z innym plikiem → PASS dla 6/6. Reguła (a) nie blokuje START. Jednak wiersz „UJ8-22 KONIEC” w sek. A odrzuca START UJ8-22/-26/-30, bo STATUS jawnie podaje teraz tylko KONIEC. To wynika z DT-BRAMKA-ROLA i występuje też w 806f521^. Przy przyszłym odbiorze KONIEC trzeba w STATUS dopisać jawnie „START” dla tych ID.
2. Kopia z 1 zmienionym bajtem → `_koniec` → PASS (6/6). Wymaga jednak sfabrykowania źródła SHA, wiersza STATUS i wpisu ODBIORY. GOAL obejmuje tylko identyczny SHA, więc to wykracza poza temat. Podobieństwo obrazu wymagałoby osobnego tematu.
3. Selektor wiersza (w. 113/120) nie ma granicy z lewej: „| XUJ8-12 KONIEC |” liczy się jako wiersz odbioru UJ8-12. Poza literą (b), tania poprawka `(?<![\w-])`.
4. `_restart_koniec` i `_koniecznie_start` → ODMOWA. Bramka odrzuca tu nadmiarowo, ale to kierunek bezpieczny.
5. Docstring modułu nie wspomina reguły SHA. Jest ona opisana tylko w komentarzu w. 51–52.
