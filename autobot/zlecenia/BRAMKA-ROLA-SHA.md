# Zlecenie: BRAMKA-ROLA-SHA

- **Wyzwalacz:** ECHO-262; zastrzeżenie FC 76f683c (BRAMKA-ROLA-STATUS), uwagi EVAL 5d69120 nr 1–4.
- **GOAL:** media/E01_wspolne/bramka_klatek.py odrzuca: (a) wpis, którego sha256 występuje w ODBIORY także dla innej roli tego samego ID, oraz plik o sha256 równym przyjętemu plikowi innej roli tego samego ID; (b) dopasowanie roli jawnej w STATUS bez granicy z lewej (np. „XUJ8-25”); (c) nazwę pliku z dwiema rolami w dowolnym zapisie (`_start_koniec`, `_start-koniec`). Nieużywana `status_sek_a()` usunięta, jeśli grep w całym repo potwierdza brak użyć.
- **Allowlista:** media/E01_wspolne/bramka_klatek.py, raport media/E01_wspolne/RAPORT_BRAMKA_ROLA_SHA_r1.md; test tylko w scratchpadzie. Operator nie zmienia zlecenia, ODBIORY ani STATUS.
- **Reguła przeciw samooszukiwaniu:** test pisany ze scenariuszy w tym zleceniu, nie z kodu; zawiera przypadek z FC (kopia START UJ8-22 przemianowana na `_koniec` + ręczny wpis KONIEC → ODMOWA); ODBIORY i wiersze cytowane po numerze przez zlecenia_seedream_*.py sprawdzone grepem przed i po; usunięcie funkcji tylko po grepie całego repo (wynik w raporcie).
- **Kryterium binarne:** 6/6 przyjęć PASS; przypadki a–c → ODMOWA; wszystkie dotychczasowe ODMOWY z EVAL 5d69120 nadal ODMOWA; spec sc7 (kopia, bez --generuj) nadal 3/29; macierz DIFF = 0, skan błąd = 0.
- **Procedura naprawcza:** jeśli reguła (a) odrzuca któreś z 6 przyjęć — zatrzymać, DECISION_REQUIRED z danymi.
