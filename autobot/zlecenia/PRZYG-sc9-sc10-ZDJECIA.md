# Zlecenie: PRZYG-sc9-sc10-ZDJECIA (runda 1, Operator)

- **Wyzwalacz:** ECHO-271 (właściciel 2026-12-10: po scenach 7–8 przygotować scenariusz sc. 9–10 pod zdjęcia). Rejestr: zadanie #92. Sloty wolne, praca nie koliduje ze sceną 7.
- **GOAL:** pakiet pod zdjęcia sc. 9 (+ wstawka T−7) i sc. 10 w formacie brief + inwentarz klatek analogicznym do sc. 7–8: lista klatek START/KONIEC z blokami (opis kadru, postacie, wnętrze, referencje wejściowe, tryb narzędzia wg ECHO-257, zależności), plan reuse pomieszczeń i postaci (ECHO-259/260) i szacunek kosztu.
- **Allowlista:** nowe pliki w docs/produkcja/grafika/ (BRIEF_GRAFIKI_E01_sc9_sc10.md, INWENTARZ_sc9_sc10.md) oraz raport docs/produkcja/grafika/RAPORT_PRZYG_sc9_sc10_r1.md. Nic poza tym; nie zmieniać kart sc. 9/10, DECYZJE, rejestru.
- **Źródła:** karty sc. 9/10 (KARTY-sc9-sc10-SYNC-01, KARTY-sc9-A03), ECHO-230, ANALIZA_gotowosci_scena9, DECYZJE_DO_WLASCICIELA_sc9-12.md, media/referencje/, brief sc. 7–8 jako wzór.
- **Reguła przeciw samooszukiwaniu:** nie wymyślać wnętrz ani postaci, które są już w referencjach — wskazać plik; klatka zależna od nierozstrzygniętej decyzji właściciela dostaje status WSTRZYMANA z numerem pytania, nie opis „na zgadywanie”. Zero płatnych wywołań.
- **Kryterium binarne:** każda klatka ma ID, kadr, wejścia (ścieżki istniejących plików), tryb, zależność; suma klatek = suma w kartach; macierz DIFF = 0, skan błąd = 0.
- **Procedura naprawcza:** rozbieżność karta vs analiza → zapisać obie wartości z numerami wierszy i oznaczyć WSTRZYMANA.
