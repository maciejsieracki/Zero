# RAPORT OPERATOR — GRAF-API-003-reguly-P02, runda 2

STATUS: GOTOWE DO OCENY. Poprawki po EVAL_r1 (FAIL) są wprowadzone; Operator nie ocenia, czy zostaną przyjęte.
DOMAIN: produkcja ZERO E01 — rejestr błędów, checklisty, instrukcja klatek
TEMAT: GRAF-API-003-reguly-P02
GOAL: bez zmian względem r1. Poprawione są wyłącznie moje dopisy z commita 29998be.

ZMIANY:
1. **K-49 (checklisty) i B-241 (rejestr, kolumna „Test / dowód”):** we wzorze zamieniłem `|` na `\|`.
2. **Licznik w rejestrze:** wiersz „UZUPEŁNIENIE GRAF-API-003 … | 4” stoi teraz pod „Razem 238”, nad „Razem po dopisie … 242”. Suma kategorii to 238, a 238 + 4 = 242, więc licznik się zgadza.
3. **B-239 / K-47 / §11 — wzorzec stanu B:** wzorcem jest opis z briefu (blok 18 UJ8-19: „one short extra white chalk arrow … one small yellow correction mark…”, „same schematic”) i karta P2 §3, a nie klatka. Zapisałem zakaz używania klatek z BLOCK jako wzorca. Brak przyjętej UJ8-01 daje WAIT dla elementu „prostokąty”.
4. **Kiedy obowiązuje stan B** (karta P2 §3 l. 220, brief §4.1 l. 125, blok 2): stan A jest w UJ8-01 i na klatce startowej UJ8-02. Przejście A→B następuje w klipie UJ8-02. Stan B obowiązuje na końcu UJ8-02 i od UJ8-03 do UJ8-19.
5. **K-49 / B-241 / §11 — zakres zakazu:** usunąłem regułę „skala > 1”. Obecny zapis:
   - eksport z cyfrowego zbliżenia małego wycinka bez przewidzenia w karcie daje BLOCK (f1a8ded);
   - „mały wycinek” oznacza skalę > ×1,5. To granica ryzyka z FC_P02 p. 7 NOWY-3;
   - skala od 1 do ×1,5 nie daje BLOCK (FC_P02 p. 4), ale wymaga rekordu ECHO-215 i wpisu ryzyka w raporcie.
6. **Metoda testu „zmniejsz ×1,5 i wróć”:** obraz w odcieniach szarości (PIL `L`), skalowanie 1920×1080 → 1280×720 → 1920×1080 filtrem Lanczos w obu krokach. Pomiar powtórzyłem na 16 klatkach P02 i odtwarza wartości FC: UJ8-21 0,39, UJ9-15/-17 0,29–0,30, natywne 0,74–2,05. Bicubic i bilinear dają wyższe wartości.
7. **B-240:** dopisałem B-230 jako pozycję pokrewną.

TESTY:
- `git diff d366f65 -- <3 pliki> | grep '^-[^-]'` jest puste. Wiersze sprzed GRAF-API-003 nie są ruszone.
- Diff roboczy względem 29998be: +11/−10, wyłącznie w moich dopisach.
- Skrypt policzył kolumny, pomijając `\|`, we wszystkich dodanych wierszach tabel (rejestr 29, checklisty 37): 0 niezgodności z nagłówkiem.
- „skala > 1” nie występuje już nigdzie.

BLOKADY: brak. Uwaga B z EVAL_r1 (zdanie o „CLEAR z uwagami” w B-242) nie była obowiązkowa, więc treść zostawiłem bez zmian. Decyduje FC.

NASTĘPNY KROK: Evaluator r2, potem FC.

DEPLOY/PUSH: NIE WYKONANO (bez commita)
