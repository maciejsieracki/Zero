# RAPORT: przywrócenie UJ8-09_START (0 USD)

**Problem:** bramka kompletności (4 frazy ECHO-263 o krzesłach i blacie) blokowała całe `--generuj`, bo prompt r3 bez krzeseł jej nie spełnia. Bramki nie edytowano ani nie omijano.

**Zrobione:**
- Wersja r3 „bez krzeseł” zachowana jako PROPOZYCJA_UJ8-09_START_r3_bez_krzesel.json (prompt 543 słowa, refy, uzasadnienie); poza słownikami zlecenia.
- W prompty_P0_sc7_sc8.py UJ8-09_START wrócił do r2 (z frazami ECHO-263); usunięte nieużywane K1_POKOJ_BK i lab_K1_bk.
- Przeregenerowane PROMPTY_P0 i ZLECENIA_P0 (`--zapisz`).

**Kontrole:** dry-run: błędy 0, zadania sieciowe 0; macierz_zaleznosci check: DIFF RAZEM = 0; skan_zestawu: błąd 0. Prompty pozostałych 44 klatek (paczki A poza UJ8-09, B, C, D, E) bez zmian względem HEAD.

**Stan:** UJ8-09 WSTRZYMANY (licznik 2/3, nie generować). Rejestr wydatków i licznik rund nietknięte.

**Decyzja właściciela:** czy wolno wyjątek od ECHO-263 dla tej klatki (kadr od piersi bez mebli)?
