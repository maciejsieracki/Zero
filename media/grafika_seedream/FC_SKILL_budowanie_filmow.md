# FC: skill zero-budowanie-filmow (r2, bc80e20)

**Werdykt: Z ZASTRZEŻENIEM** (nieblokujące, jedna poprawka).

1. **GOAL:** symulacja nowego agenta: wie, jak przejść karta → klatki → ujęcie → kontrola → dźwięk → `zlacz_sceny.sh` → eksport MP4 ≤ 90 MB → ocena → pokazanie właścicielowi (kontekst, koszt, A/B/C). Spełnione.
2. **Twierdzenia (niezależnie):** ECHO-083 (90 MB, `--podziel` 85 MB) zgodne; ECHO-199 (−20,5 LUFS, ≤ −1 dBTP, bez limitera) zgodne; INSTRUKCJA §11 (plan/kąt, nie więcej niż dwa) zgodne; skrypty w `narzedzia/` i `zero_gen/` istnieją. Wszystkie 4 potwierdzone.
3. **Rundy:** r1 PWN, r2 PASS, licznik 2; w EVAL r2 tylko dwie uwagi kosmetyczne, ukrytych brak. Oznaczenia „niepotwierdzone” uczciwe.
4. **Spójność:** z zero-weryfikacja-zdjec (3 rundy, ścieżka AutoBot) i zero-budowanie-scenariuszy bez sprzeczności.
5. **Sekrety/ID modeli:** brak (tylko terminologia pipeline'u).
6. **Zastrzeżenie:** §5 „generate_audio… domyślnie fałsz” jest sprzeczne z `narzedzia/zero_gen/spec_schema.md` (domyślnie `true`). Agent może zostawić domyślną wartość i dostać dźwięk natywny. Poprawić na: „w specyfikacji ustaw jawnie `generate_audio:false`; domyślnie generator daje `true`”. Skill ma 1198 słów, więc poprawka musi się zmieścić w ≤ 1200.

Skill zaakceptowany po tej jednozdaniowej korekcie (orkiestrator/operator, bez nowej rundy Evaluatora).
