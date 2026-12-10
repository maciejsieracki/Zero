# Zlecenie: BRAMKA-ROLA-STATUS

- **Wyzwalacz:** ECHO-262; zastrzeżenie Z2 z FC BRAMKA-ODBIORY-SYNC (69a660e/cd67b5f), EVAL 3f25122 uwaga 4.
- **GOAL:** w media/E01_wspolne/bramka_klatek.py kontrola wiersza STATUS sprawdza nie tylko ID ujęcia, lecz także rolę klatki (START/KONIEC), tak by ręcznie dopisany wpis ODBIORY dla roli bez przyjęcia (np. UJ8-22 KONIEC, gdy przyjęty jest tylko START) był odrzucany; docstring (w. ~5) opisuje faktyczną regułę, w tym `status_wpis`.
- **Allowlista:** media/E01_wspolne/bramka_klatek.py, raport media/E01_wspolne/RAPORT_BRAMKA_ROLA_STATUS_r1.md, test w scratchpadzie (nie w repo). Operator nie zmienia zlecenia ani STATUS.
- **Reguła przeciw samooszukiwaniu:** zakaz zmiany słownika ODBIORY i wierszy cytowanych po numerze przez zlecenia_seedream_*.py (sprawdzić grepem przed i po); test musi zawierać wpis wstrzyknięty dla roli nieprzyjętej przy przyjętym ID (musi być ODMOWA) oraz wszystkie 6 obecnych przyjęć (musi być PASS) — test pisany ze scenariuszy, nie z kodu.
- **Kryterium binarne:** 6/6 przyjętych PASS; wstrzyknięte UJ8-22 KONIEC, UJ8-10 KONIEC, UJ8-25 KONIEC → ODMOWA; FAIL/WAIT/WSTRZYMANA → ODMOWA; macierz DIFF = 0, skan błąd = 0.
- **Procedura naprawcza:** jeśli STATUS nie zawiera informacji o roli dla któregoś przyjęcia — nie zgadywać; STATUS DECISION_REQUIRED z listą przypadków.
