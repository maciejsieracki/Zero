# Zlecenie: PLAN-sc7-KOMPLET (runda 1, Operator)

- **Wyzwalacz:** właściciel 2026-12-10: „Skupmy się najpierw na skompletowaniu wszystkich ze siódmej sceny.” (ECHO-269)
- **GOAL:** jeden plik planu z listą wszystkich 35 klatek sceny 7 (UJ8-*), dla każdej: stan, następny krok, zależności, wejścia/referencje, narzędzie (Flash / 5.5 / poprawka grafika), szacowany koszt, i kolejność realizacji.
- **Allowlista:** docs/produkcja/grafika/PLAN_KOMPLET_sc7.md (nowy).
- **Reguła przeciw samooszukiwaniu:** stan każdej klatki z inwentarza i najnowszych commitów grafika (git log), nie z pamięci; nie oznaczać „gotowa do generacji”, jeśli brakuje przyjętego START/referencji; prace „w toku” grafika (PRZEKAZANIE_DOT_SC7_SC8.md) nie dublować.
- **Kryterium binarne:** 35 wierszy; suma stanów = 35; każda zależność wskazuje ID klatki; łączny koszt ≤ budżet pozostały (7 − 1.012 USD) albo jawna nadwyżka.
- **Procedura naprawcza:** rozbieżność inwentarz vs git → zapisać obie wartości i źródła, nie wybierać po cichu.
