# SEEDREAM-sc9-sc10-FALA2-KLATKI-A (runda 1)
- **Wyzwalacz:** ECHO-271 (generować zdjęcia sc. 9–10 po sc. 7–8), ECHO-272/273 (referencje i warianty domyślne przyjęte), odblokowanie: K1 v2, K3 v2, UJ11-25 v1, BT1–BT3 przyjęte (FC 5f8b114, FALA1 r1 EVAL PASS).
- **GOAL:** wygenerować klatki sc. 9/10, które NIE zależą od B1, B2, K2, BV1–BV4 ani FA, każda jednym wywołaniem z referencji z inwentarza, jako kandydaci do osobnych Evaluatorów.
- **Zakres:** z docs/produkcja/grafika/INWENTARZ_sc9_sc10.md wybierz klatki o stanie „GOTOWA” lub „CZEKA NA K1” (K1 już kandydat) oraz klatki oparte na K3/UJ11-25/BT1–BT3; pomiń zależne od B1/B2/K2/BV/FA i klatki z kolejki grafika. Pierwsza partia ≤ 20 klatek, w kolejności inwentarza.
- **Zgoda na koszt (ECHO-254/271):** limit rundy 1,20 USD (wydane 1,754 USD z 7). Seedream 5.5 dla klatek z referencją według ECHO-257 (Flash tylko tam, gdzie inwentarz tak mówi). Dry-run, ≤ 650 słów liczone PRZED wywołaniem, negatyw nie skracany, jedna próba na klatkę, rekwizyty K1 w UJ11-08b i UJ11-09 (ściereczka, chochla, pokrywka) w prompcie, bez numerycznego wieku dziecka (ECHO-223).
- **Reguła przeciw samooszukiwaniu:** nie oceniaj własnych obrazów jako „przyjęte”; tylko „kandydat do EVAL”. Nie nadpisuj plików. Każde wywołanie do REJESTR_WYDATKOW_SEEDREAM.json i log_wywolan.jsonl.
- **Kryterium (binarne):** lista klatek wygenerowanych z kosztem, SHA-256, ścieżką, ocena wstępna po obejrzeniu każdego obrazu (Read); INWENTARZ zaktualizowany; koszt ≤ 1,20 USD; macierz_zaleznosci check DIFF RAZEM = 0; skan_zestawu błąd 0.
- **Procedura naprawcza:** klatka z oczywistym błędem → zaznacz „odrzucona” i nie powtarzaj w tej rundzie; następne rundy tylko po EVAL.
- **Dalej:** po raporcie osobny Evaluator na każdy obraz (≤ 250 słów), potem Final Control na partię.
