# Zlecenie: SPEC-sc7-UJ8-10-ODSWIEZ

- **Wyzwalacz:** ECHO-262; odblokowanie po zamknięciu BRAMKA-ODBIORY-SYNC (FC 69a660e/cd67b5f, Z3) i zgłoszenie Operatora fa57d8f.
- **GOAL:** media/E01_sc7/spec_sc7_flash480.json odzwierciedla przyjęcie UJ8-10 START (status PRZYJĘTA, first_frame wskazuje przyjęty eksport), komentarz w media/E01_sc7/zbuduj_spec_sc7.py w. 35 nie mówi już „OCZEKUJE”, a INWENTARZ_KLATEK_sc7_sc8.md w. 12 podaje 6 wpisów odbioru.
- **Allowlista:** te trzy pliki (INWENTARZ znaleźć `git ls-files | grep INWENTARZ_KLATEK_sc7_sc8`) + raport media/E01_sc7/RAPORT_SPEC_sc7_UJ8-10_r1.md. Operator nie zmienia tego zlecenia ani bramki.
- **Reguła przeciw samooszukiwaniu:** spec przebudować skryptem zbuduj_spec_sc7.py, nie ręczną edycją JSON; diff JSON ma dotyczyć tylko UJ8-10 — każda inna zmiana pola = zatrzymać i zgłosić, nie „przy okazji”. Zakaz uruchamiania płatnego generowania.
- **Kryterium binarne:** diff spec dotyczy wyłącznie wpisu UJ8-10; ścieżka first_frame istnieje i ma SHA eed8e95e…b474 zgodny z ODBIORY; `bramka()`/`odbior()` dla UJ8-10 START = PASS; macierz DIFF RAZEM = 0, skan polecenie (błąd) 0.
- **Procedura naprawcza:** jeśli przebudowa zmienia inne ujęcia — STATUS BLOCK z listą różnic, bez commita JSON.
