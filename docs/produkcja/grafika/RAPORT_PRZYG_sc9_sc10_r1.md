# RAPORT PRZYG-sc9-sc10-ZDJECIA, runda 1

STATUS: READY_FOR_EVAL (Operator, runda 1). Zero płatnych wywołań, zero obrazów.

TEMAT: pakiet pod zdjęcia sc. 9 (z wstawką T−7) i sc. 10: brief, inwentarz klatek, plan reuse, koszt (ECHO-271, zadanie #92).

GOAL: lista klatek START/KONIEC z blokami (kadr, postacie, wnętrze, wejścia, tryb wg ECHO-257, zależności), plan reuse (ECHO-259/260), szacunek kosztu.

ZMIANY (tylko allowlista, nowe pliki):
- `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_sc10.md`: 13 baz (krok 0) i 67 bloków klatek, plan reuse postaci i miejsc, macierz pytań, rozbieżności, koszt.
- `docs/produkcja/grafika/INWENTARZ_sc9_sc10.md`: tabele baz i klatek ze stanem, wejściami i źródłem (plik i wiersz karty).
- Ten raport.

LICZBY: 67 klatek = 64 START (sc. 9: 12, T−7: 7, sc. 10: 45) + 3 KONIEC (UJ13-10, UJ11-08b, UJ11-35); zgodne z kartami i analizą sc. 10. GOTOWE: 3 klatki (UJ13-02, UJ13-12, UJ11-25) i 4 bazy (FA, K1, K2, K3). WSTRZYMANE: 64 klatki i 9 baz z numerami pytań Q47, Q49, Q50, Q54, Q55, Q56, Q58, Q59, Q60, Q61, Q62, Q63, Q64, Q65, Q68, Q69. Wszystkie mają wariant domyślny A; jedna odpowiedź „Q47 A … Q69 A” odblokowuje całość poza bramkami akceptacji BV1–BV4 (20 klatek gabinetu, ECHO-228) i FA (ECHO-230).

ROZBIEŻNOŚCI (zapisane z numerami wierszy, sek. 6 briefu): zasięg Q55 i Q56 w sc. 9 (karta w. 99–100 i arkusz w. 48–49: 6 i 5 klatek; po dziedziczeniu przez bazy: po 10), status Q48 (arkusz otwarty, karta A0.6: wynika z ECHO-229, ta sama wartość).

KOSZT (szacunek): nominalnie 1,83 USD (13 baz w 5.5 po 0,62 USD plus 67 klatek Flash po 0,018). Realistycznie 3,88 USD (1 wariant baz) do 5,12 USD (3 warianty). Zapas limitu ECHO-254 wg ECHO-271 ok. 4,29 USD, więc wariant z 3 wariantami wymaga nowej zgody.

TESTY: macierz_zaleznosci check: DIFF RAZEM = 0; skan_zestawu: błąd 0; wszystkie cytowane ścieżki istniejących plików sprawdzone skryptem (0 braków); sumy klatek zgodne z kartami.

BLOKADY: pytania o wygląd (powyżej); akceptacja BV1–BV4 i FA; brak zapisu odbioru referencji postaci i miejsc spoza sc. 7–8 (Evaluator potwierdza na pierwszej klatce).

NASTĘPNY KROK: EVAL runda 1; po akceptacji fala 0 (FA, K1–K3, UJ13-02, UJ13-12, UJ11-25) za zgodą z kwotą.

DEPLOY/PUSH: NIE WYKONANO
