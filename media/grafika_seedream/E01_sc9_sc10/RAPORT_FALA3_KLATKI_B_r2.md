# RAPORT_FALA3_KLATKI_B_r2

**STATUS:** DONE_WITH_CONCERNS (8 klatek, 4 kandydaci, 4 odrzucone; koszt w limicie)

**TEMAT:** SEEDREAM-sc9-sc10-FALA3-KLATKI-B, runda 2 z 3.

**GOAL:** poprawić osiem klatek odrzuconych w r1 metodą z wycinkiem K1/K3 (0 USD lokalnie) jako referencją kadru, twarz z referencji, jawnie jedna postać.

**ZMIANY**
- `fala3_klatki_b_r2.py` (nowy, `Bearer proxy-injected`, dry-run, limit 0,70 USD)
- 8 obrazów `E01_SC10_UJ11-{12,13,14,15,17,19,21,23}_start_v2.png`, 8 wycinków w `ref_pochodne/`
- `OCENA_FALA3_KLATKI_B_r2.md`, rejestr wydatków i `log_wywolan.jsonl` (8 wpisów), `INWENTARZ_sc9_sc10.md`

**WYNIK:** kandydat: UJ11-14; kandydat z zastrzeżeniem: UJ11-12, -13, -19 (kadr szerszy, tło ostre). Odrzucone: UJ11-15 (Vera unosi kubek do ust), -17 (dwie Very), -21 (obca ręka, zła poza), -23 (spojrzenie w kamerę). Wycinek usunął dublowanie w -12, -13, -14 oraz drugi garnek i czwarte krzesło.

**TESTY:** prompty 441–611 słów (≤650, liczone przed wywołaniem), negatyw pełny; rejestr = log, SHA zgodne; koszt rundy 0,488 USD z 0,70, razem 5,467 USD z 7; `macierz_zaleznosci.py check` DIFF RAZEM = 0; `skan_zestawu.py` błąd 0.

**BLOKADY:** karty nie podają ogniskowych (dobrałem do wielkości planu). Odrzucone mają 2 z 3 rund.

**NASTĘPNY KROK:** osobny Evaluator na kandydatów, potem Final Control; r3 odrzuconych tylko po EVAL.

**DEPLOY:** NIE WYKONANO; bez publikacji zewnętrznej.
