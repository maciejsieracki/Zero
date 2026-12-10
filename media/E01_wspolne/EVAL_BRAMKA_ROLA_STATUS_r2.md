# EVAL BRAMKA-ROLA-STATUS — runda 2 (Evaluator)

**Werdykt: PASS-WITH-NOTES.** Commit 5a76bf6 sprawdzony względem zlecenia (Runda 2) i DT-BRAMKA-ROLA.

## Test własny (scratchpad `eval_r2.py`, kopia repo, scenariusze ze zlecenia/DT): 76/77 zgodnie z oczekiwaniem
- 6/6 przyjęć → PASS.
- Wstrzyknięte UJ8-22/UJ8-10/UJ8-25 KONIEC (kopia wpisu START) → ODMOWA (rola z nazwy = start).
- Kopia przyjętego pliku: bez roli, `_start_koniec` (jako start i koniec), `_KONIEC_START`, `_startowy`, `restart`, rola tylko w katalogu (`UJ8-22_START_v2/`, `ev_start/`) → ODMOWA. Kontrole: `_START.png` → PASS; `_start` w katalogu `_koniec/` → PASS (rola z nazwy, nie ze ścieżki).
- UJ8-25 KONIEC z plikiem `_koniec` → ODMOWA (STATUS jawnie START).
- Podciągi ID (UJ8-1, UJ8-2, UJ8-3, UJ9-1, UJ8-02 z cudzym wpisem) → ODMOWA; `role_jawne_status('UJ8-1', 'UJ8-10 START')` = ∅.
- 25 klatek FAIL/WAIT/WSTRZYMANA × START/KONIEC → ODMOWA (50/50).
- Jedyny „XX” (oczekiwanie oznaczone „?”): patrz uwaga 1.

## Diff i kontrole
- ODBIORY (w. 21–44) identyczne z 5a76bf6^; w. 22/25/28/31/34 nadal UJ8-22/-25/-26/-30/UJ9-15 (`zlecenia_seedream_G.py`, `zlecenia_seedream_sc7_sc8.py`).
- Usunięte tylko 4 wiersze docstringu i 3 wiersze `odbior()`; uwaga MANIFEST przeniesiona do komentarza. Docstring zgodny z kodem.
- `zbuduj_spec_sc7.py` (kopia, bez `--generuj`): 3/29 gotowych, `spec_sc7_flash480.json` bez zmian.
- Macierz DIFF RAZEM = 0; skan polecenie (błąd) 0.
- Raport nie cytuje GOAL wprost, ale opis zmiany i 17/17 (16 + plik bez roli) zgadzają się ze zleceniem r2.

## Uwagi (nie blokują)
1. Kopia pliku START przemianowana na `_koniec` + ręczny wpis UJ8-22 KONIEC z tym samym SHA → PASS (dotyczy ID bez jawnej roli w STATUS: UJ8-22/-26/-30/-10). To skutek DT (nazwa = źródło roli), nie błąd wykonania. Tania poprawka na przyszłość: ODMOWA, gdy ten sam `sha256` występuje w ODBIORY dla dwóch ról jednego ID.
2. `role_jawne_status` nie ma granicy z lewej: „XUJ8-25 KONIEC” liczy się jako rola UJ8-25. Dziś bez skutku; dodać `(?<![\w-])`.
3. `_start-koniec` daje „start” (myślnik nie oddziela drugiej roli).
4. `status_sek_a()` jest teraz nieużywana w module.

## NASTĘPNY KROK
Final Control r2.
