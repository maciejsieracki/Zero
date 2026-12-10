# RAPORT KOSMETYKA-G-sc7-sc8-ZBIORCZE, runda 1

**STATUS:** DONE_WITH_CONCERNS (do oceny Evaluatora)

**TEMAT:** KOSMETYKA-G-sc7-sc8-ZBIORCZE (Operator, runda 1). Praca w osobnym worktree, bo główne drzewo miało cudze zmiany (rejestr wydatków i log FALA1).

**GOAL:** (a) cytaty wierszy STATUS spójne z treścią, z testem; (b) UJ9-06/07 testują to, co mają; (c) test odmawia poza własną kopią repo.

## ZMIANY
- Skrypt sc7_sc8: 30 cytatów wskazywało wiersze o 1–6 za wcześnie, nie tylko o 2. Każdy sprawdzony z treścią i frazą w sekcji klatki (np. UJ8-01 101→104, UJ8-05-06 126–128→131–133, UJ8-13 144→150). Klucze tłumaczeń EN przeniesione tak samo. Naprawione „brak kotwicy”, „106-105” → 108-110, „w. 95” → 93.
- ZLECENIA_sc7_sc8.json przegenerowany. Po normalizacji numerów różni się tylko dwoma polami `powod`, treść promptów bez zmian.
- zlecenia_seedream_G.py:19 „306-335” → 306-337.
- bramka_klatek.py:43 i spec_sc7_flash480.json:472: 370 → 372. Wiersze 22/25/28/31/34 bez zmian (cmp).
- README (w. 31→33, 104-105→108-110, 126→133, 70→73), PROMPTY_PILOT_G (+2), INWENTARZ (+2, zakres 292–368): tylko numery, sprawdzone z treścią wiersza.
- test_zlecenia_G.sh: test spójności cytatów (203 sprawdzenia, mutacja wykryta), UJ9-06/07 (plik MARTA_SC2 jest, kod 2 z limitu 650: 653 i 670 słów), odmowa poza własną kopią repo, kontrola SHA rejestru i braku dowiązania.

## TESTY
- `bash test_zlecenia_G.sh` dwa razy: WSZYSTKIE OK, REJESTR_WYDATKOW_SEEDREAM.json bez zmian.
- Uruchomienie w katalogu bez repo: odmowa, kod 2.
- macierz: DIFF RAZEM = 0. skan: błąd 0. Brak sieci i płatnych wywołań.

## BLOKADY
- DECYZJE.md:1643 (nie zmieniałem): „STATUS w. 70/126” → proponuję „STATUS w. 73/133”.
- Niejednoznaczność: „wzorzec B i A” (sc7_sc8.py:101) wskazuje wiersz 93, który wymienia tylko wzorzec B. Zostawione na 93.
- Limit słów UJ9-06/07: test utrwala stan (odmowa przy 653 i 670 słowach, decyzja A). Skrócenie promptów lub zmiana limitu to decyzja orkiestratora.
- Wiersze G (306–337) i C/D to tylko cytaty; nie sprawdzałem sensu treści poza kotwicami.

## NASTĘPNY KROK
Evaluator, potem Final Control. Orkiestrator: poprawka DECYZJE:1643 i decyzja o limicie.

## DEPLOY/PUSH: NIE WYKONANO (deploy). Push gałęzi roboczej po commicie.
