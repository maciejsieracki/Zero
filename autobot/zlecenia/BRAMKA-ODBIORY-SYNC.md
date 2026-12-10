# Zlecenie: BRAMKA-ODBIORY-SYNC

- **Wyzwalacz:** ECHO-262 (wolne miejsce, temat niezablokowany). Wiersz REJESTR jest z 3a62f5a. Stan klatek po zamknięciu sesji graficznej: 78b97fe.
- **GOAL:** słownik `ODBIORY` w `media/E01_wspolne/bramka_klatek.py` zawiera wszystkie klatki sc. 7–8 przyjęte do dziś (6: UJ8-25 v2, UJ9-15 v2, UJ8-22, UJ8-26, UJ8-30, UJ8-10), każdą z pełnym SHA i przypisem odbioru. Bramka przepuszcza je i tylko je.
- **Allowlista:** `media/E01_wspolne/bramka_klatek.py` oraz jego testy, jeśli istnieją; raport `media/E01_wspolne/RAPORT_BRAMKA_ODBIORY_SYNC_r1.md`.
- **Reguła przeciw samooszukiwaniu:** SHA liczyć z pliku na dysku, a nie przepisywać z dokumentu. Klatka bez zapisu odbioru (FC/STATUS z numerem wiersza) nie wchodzi do słownika, nawet jeśli wygląda dobrze.
- **Kryterium binarne:** sprawdzenie bramki daje PASS dla 6 przyjętych klatek i odmowę dla klatek FAIL/WAIT/WSTRZYMANA. Macierz DIFF = 0, skan błąd = 0.
- **Procedura naprawcza:** jeśli odbiór budzi wątpliwość, oznaczyć DECISION_REQUIRED.
