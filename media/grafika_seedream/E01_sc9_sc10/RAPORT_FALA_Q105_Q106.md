# RAPORT_FALA_Q105_Q106

STATUS: A i B wykonane, oba obrazy ODRZUCONE (kandydatów brak). Nic nie wypchnięte poza gałąź roboczą; bez deployu i publikacji.

TEMAT: Q105 = B (ECHO-276), Q106 = B (ECHO-277).

ZMIANY:
- Skrypt `fala_q105_q106.py` (dry-run, limit 0,25 USD, blok negatywny obowiązkowy, ≤ 650 słów).
- A: `E01_SC09_BAZA_widok_od_drzwi_v4_pas.png`, nowa referencja pokoju Very (widok_W, glowny), Seedream 5.5, 607 słów, 0,051 USD. ODRZUCONY: biurko nadal do kotary, pasa 1 m brak, stolik i lampa jak w widok_W. Temat FALA1-BAZY: licznik B1 3/3 zachowany, to nowe wejście (1/1 wykorzystane). B1 i B2 nie generowane.
- B: `E01_SC10_UJ11-08a_start_v1.png`, UJ11-08a z UJ8-30 bez K2 (plus K1 v2, K3 v2, twarz Agi), Seedream 5.5, 601 słów, 0,075 USD. ODRZUCONY: kadr szeroki KA zamiast KC, druga lodówka, brak przejścia do korytarza. Próba 1/3.
- Zaktualizowano: log_wywolan.jsonl, REJESTR_WYDATKOW_SEEDREAM.json (2 wpisy), INWENTARZ_sc9_sc10.md, OCENA_FALA_Q105_Q106.md.

KOSZT: 0,126 USD (limit 0,25); projekt 6,081 USD z 7 (wg cennika).

TESTY: dry-run przed wywołaniem (słowa, negatyw, referencje, limit). Oba obrazy obejrzane narzędziem Read. Macierz zależności: DIFF RAZEM = 0; skan zestawu: błąd 0.

BLOKADY: referencje obrazowe przeważają nad opisem słownym (układ mebli w A, szeroki kadr i duplikat lodówki w B).

NASTĘPNY KROK: B: próba 2/3 tylko z UJ8-30 i twarzą Agi, negatyw „second refrigerator, wide room view”. A: nowa baza wymaga innej metody (np. ręczna korekta układu przez grafika, wariant C z Q106) albo świadomej decyzji właściciela o kolejnej próbie; bez kandydata B1/B2 nie startują.

DEPLOY/PUSH: tylko push gałęzi roboczej.
