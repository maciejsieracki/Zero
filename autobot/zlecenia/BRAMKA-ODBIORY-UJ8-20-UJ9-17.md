# Zlecenie: BRAMKA-ODBIORY-UJ8-20-UJ9-17 (runda 1, Operator)

- **Wyzwalacz:** FC a9c44f8 (ODBIOR-GRAFIK-5 r1) i DT-STATUS-A-WPIS w autobot/DECYZJE.md.
- **GOAL:** UJ8-20 START v3 i UJ9-17 START R4 są w ODBIORY bramki media/E01_wspolne/bramka_klatek.py z pełnym sha256 i rolą „start” z nazwy pliku, a STATUS sek. A ma po jednym nowym wierszu z ID w pierwszej komórce, co spełnia warunek (1a).
- **Allowlista:** media/E01_wspolne/bramka_klatek.py (tylko dopisanie 2 wpisów do ODBIORY), media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md (tylko dopisanie 2 wierszy w sek. A, istniejące bez zmian), media/grafika_api/2026-12-10_bramka_UJ8-20_UJ9-17/RAPORT_r1.md.
- **Źródło:** media/grafika_api/2026-12-10_odbior_grafik_5/FC_ODBIOR_GRAFIK_5_r1.md (pola ODBIORY gotowe w pliku), EVAL.md w tym samym katalogu.
- **Reguła przeciw samooszukiwaniu:** SHA liczyć z pliku na dysku, nie przepisywać z raportu. Nie zmieniać numerów wierszy 22/25/28/31/34 w bramce (cytowane w zlecenia_seedream_*.py): wpisy dopisać tak, by ich nie przesunąć, albo zaktualizować wszystkie cytowania i opisać to w raporcie. Nie dopisywać wpisów dla klatek innych niż te dwie.
- **Kryterium binarne:** bramka dla obu klatek zwraca ZEZWOLENIE, a dla pliku z jednym zmienionym bajtem ODMOWĘ; istniejące 6 wpisów nadal przechodzi; testy bramki zielone; macierz DIFF = 0; skan błąd = 0; diff STATUS zawiera wyłącznie 2 nowe wiersze.
- **Procedura naprawcza:** jeśli bramka odmawia mimo wiersza → raport BLOCK z dokładnym warunkiem, bez zmiany reguły.
