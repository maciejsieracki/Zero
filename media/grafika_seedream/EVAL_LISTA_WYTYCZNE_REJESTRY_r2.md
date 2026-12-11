# EVAL r2: lista kontrolna, wytyczne, rejestry BG

**Werdykt: PASS** (z dwiema drobnymi uwagami, bez blokady).

**Kolejność:** pliki i DECYZJE.md najpierw, EVAL r1 i raporty operatora po własnym przejrzeniu.

Uwaga: wskazany commit 02b4398 dotyczy skilla scenariuszy; zmiany grafiki to 87d2376. Oceniono stan pliku i diff 87d2376~1..87d2376.

## Wyniki
1. Słowa (`wc -w`): lista 553/600, wytyczne 414/500. OK. Rejestry 897 i 904 (bez limitu).
2. ECHO-290/291: wytyczne (Evaluator) opisują wady pomijalne (skala, kadr, gest, spojrzenie) i liczące się (układ pokoi, okna, drzwi, elementy stałe, osoby, kostium, anatomia). Zgodne z DECYZJE.md. ECHO-314: sekcja "Ścieżka zatwierdzenia" (Operator, Evaluator, FC, "niezatwierdzony") zgodna.
3. Lista: punkt 8 (kreda, gąbka, BG-001) i 9 (obce osoby, nogi, BG-003, 500). Wpisy BG-001, 003, 500 faktycznie opisują kredę, drugą gąbkę, obce nogi i sylwetki.
4. Diff rejestrów: dokładnie trzy zamiany "Flash" na "tryb próbny (tani)" (BG-018, 511, 527); pola danych, ścieżki, koszty i klatki nietknięte. W plikach nie ma już "Flash".
5. Brak regresji, sekretów, identyfikatorów modeli i liczbowego wieku.

## Uwagi (niekrytyczne)
- BG-511: w komórce przyczyny zdanie zaczyna się małą literą ("tryb próbny (tani) gubi").
- Wytyczne: "Wymogi karty oceniaj osobno, nie spłaszczaj" (BG-525) i ECHO-290 są spójne, lecz warto jednym zdaniem wskazać pierwszeństwo ECHO-290.
