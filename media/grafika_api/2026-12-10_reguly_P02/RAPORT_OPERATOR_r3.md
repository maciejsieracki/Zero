# RAPORT OPERATOR — GRAF-API-003-reguly-P02, runda 3

STATUS: GOTOWE DO OCENY (poprawka punktu 4 z EVAL_r2 + decyzja orkiestratora wariant A; Operator nie ocenia przyjęcia)
DOMAIN: produkcja ZERO E01 — rejestr błędów, checklisty, instrukcja klatek
TEMAT: GRAF-API-003-reguly-P02
GOAL: „każdy z 4 nowych błędów z FC_P02 jest wpisany do rejestru błędów E01 i ma regułę generowania (rób / nie rób) oraz regułę weryfikacji (jak wykryć) w checklistach i w instrukcji generowania i weryfikacji klatek.”

ZMIANY (baza: 4418fda, runda 2):
- Miejsca zmian (trzy):
  - `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` — K-49, kolumna „Jak sprawdzić”;
  - `docs/produkcja/REJESTR_BLEDOW_E01.md` — B-241, kolumna „Test / dowód”;
  - `docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md` — §11, B-241, „WERYFIKACJA — sprawdź”.
- Krok 1 (według EVAL_r2): zdania od „Za „mały wycinek” przyjmij skalę…” do „…są obowiązkowe.” zastąpiłem tekstem z EVAL_r2.
- Krok 2 (zmiana w trakcie rundy, polecenie orkiestratora): tekst z EVAL_r2 zastąpiłem w całości progiem OBOWIĄZUJĄCYM. Źródło: „decyzja orkiestratora 2026-12-10, wariant A (wiadomość do sesji graficznej; wpis w autobot/DECYZJE.md w toku)”. Brzmienie jest dosłowne we wszystkich trzech miejscach:
  - skala > ×1,5 przy cyfrowym zbliżeniu albo wycinku, którego karta nie przewiduje = BLOCK;
  - skala od ×1 do ×1,5 jest dozwolona, jeśli w paczce jest zapisana skala i dołączony plik natywny; bez nich BLOCK dowodu (K-52);
  - skala = długość boku eksportu / długość boku użytego wycinka natywnego;
  - uzasadnienie: natywne wyjście generatora (np. 1536×1024) wymaga ok. ×1,25 do 1920×1080.
- Usunięte sformułowania: „odczyt roboczy / do potwierdzenia przez orkiestratora” i „wpis ryzyka”. Grep w moich dopisach daje 0 trafień; słowo „roboczo” pozostaje tylko w starszych wierszach B-227…B-236.
- Zdanie wcześniejsze („Eksport z cyfrowego zbliżenia małego wycinka bez przewidzenia w karcie ujęcia = BLOCK (f1a8ded)”) oraz opis testu Lanczos zostały bez zmian.

TESTY:
- `git diff d366f65 -- docs/ | grep '^-[^-]'` — wynik pusty.
- Diff roboczy względem 4418fda: 3 pliki, +3/−3, tylko w moich dopisach.
- Kolumny policzone skryptem z pominięciem `\|`: rejestr 6 wierszy, checklisty 11 wierszy z B-239…B-242, K-47…K-52 i GRAF-API-003 — wszystkie zgodne z nagłówkiem.

- Krok 3 (domknięcie rundy): w 3 miejscach odnośnik zmieniony na „decyzja orkiestratora 2026-12-10, wariant A (autobot/DECYZJE.md, commit 581464d)”. Zapis porównałem z treścią 581464d (`git show`). Próg > ×1,5 → BLOCK, gdy karta nie przewiduje kadru; ×1–×1,5 dozwolone przy zapisanej skali i pliku natywnym; skala = bok eksportu / bok wycinka natywnego; uzasadnienie 1536×1024 ≈ ×1,25. Te warunki są zgodne, więc niczego nie dopasowywałem. Jedna różnica: 581464d nie zawiera zdania „jeśli ich brak, BLOCK dowodu (K-52)”. Zostawiłem je, bo pochodzi z polecenia orkiestratora w r3 i z f1a8ded: brak elementu paczki = BLOCK dowodu. Do potwierdzenia przez Evaluatora i FC.

BLOKADY: brak.

NASTĘPNY KROK: Evaluator r3, potem FC.

DEPLOY/PUSH: NIE WYKONANO (runda 3 bez commita)
