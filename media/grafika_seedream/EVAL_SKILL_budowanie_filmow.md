# EVAL: skill zero-budowanie-filmow

**Werdykt: PWN** (1150 słów, limit spełniony; poprawki drobne, bez wad blokujących).

## Zgodne ze źródłami
- Pipeline kompletny: karty, klatki, ujęcia, kontrola, dźwięk, montaż, eksport, Evaluator, FC, właściciel.
- Zweryfikowane 8 twierdzeń: ECHO-199 (−20,5 LUFS, bez limitera), 0,067 USD/s, `--budget-usd` i dry-run, okna ust (0,2 s, 1,0–1,05), ≤90 MB i `--podziel` 85 MB, `_vN`, limit 3 rund, §17 (2–3 ogniwa).
- Wszystkie ścieżki i skrypty istnieją; komend wymyślonych brak. Sekretów brak.
- Spójne z ECHO-314 i skillami siostrzanymi.

## Poprawki
1. §6: reguły „nie więcej niż dwa kolejne ujęcia z tym samym planem”, „przenikanie tylko przy upływie czasu”, nakładka 0,2–0,5 s nie mają źródła w repo. Oznacz jako zalecenie lub wskaż źródło.
2. §6: pusty punkt „- ” przed nagłówkiem §7.
3. §5 „głosu nigdy nie przyspieszasz” obok „tempo 1,0–1,05”: doprecyzuj, że to tolerancja pomiaru okna, nie przyspieszanie.
4. TEST-001: „właściciel ocenił «super»” nie znalazłem w źródłach (ECHO-311 „super” dotyczy innej sprawy). Usuń albo podaj ECHO.
5. „≤90 MB (ECHO-311)”: źródłem jest ECHO-083; ECHO-311 tego nie zapisuje.
6. `SC7_WIDEO_*` nie istnieją; „jeśli już są” słabe. Napisz: „jeszcze nie ma”.
7. Dodaj ECHO-200 (części bez pogorszenia jakości).
