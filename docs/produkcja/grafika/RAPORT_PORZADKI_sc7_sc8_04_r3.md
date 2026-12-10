# RAPORT — PORZADKI-sc7-sc8-04, runda 3 (Operator)

**GOAL:** paczka poprawek 01 każe zrobić UJ8-04 START pełną regenerację, bez maski, z jawnym celem proporcji filar/okno 0,27–0,36, a UJ8-11 START dopuszcza R5 w (f) wyłącznie jako wzór kadru, pozy i drzwi.

**Zakres r3:** tylko uwagi N1 i N3 z `docs/produkcja/grafika/EVAL_PORZADKI_sc7_sc8_04.md` (PASS-WITH-NOTES, b11554a). N2 i liczniki §3.4–3.10 nie wchodzą w tę rundę (osobny temat).

**STATUS:** DONE.

## Zmiany
- **N1** (`media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`, §0.1): ślad r2 stał wcześniej między wierszami tabeli. Przeniosłem go pod tabelę i dopisałem do niego ślad r3 z opisem tego przeniesienia. Treść śladu r2 się nie zmieniła. Tabela ma teraz 7 kolejnych wierszy danych, od UJ8-01 do „the 4 accepted frames”, bez pustej ani nietabelowej linii w środku (sprawdzone na surowym tekście).
- **N3** (`media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md`, K-005):
  - W polu „Stan” nazwa `E01_SC07_UJ8-11_start_v3.png` występuje teraz w tekście czynnym tylko raz, w zdaniu „plik …”. Z nawiasu „(przebieg 3 z 5 …)” ją usunąłem, a pełny poprzedni tekst jest w śladzie r3.
  - Do pola „Wynik Grafiki” dopisałem: v2 (przebieg 2 z 5) → Final Control = BLOCK, z odwołaniem do FC GRAF-API-009 (`media/grafika_api/2026-12-10_weryfikacja_UJ8-11v2_UJ9-01v2/FC.md`). Ślad r3 ma pełny poprzedni tekst.

## Kontrole
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) 0.
- Ślady stoją poza blokami kodu, a bloki promptów nie były zmieniane.
- ZIP i INDEKS nie wymagają przebudowy, bo brief się nie zmienił.

**Pliki:** 2 powyższe + ten raport. **Allowlista:** zachowana.
**PUSH:** wykonany (hash w odpowiedzi Operatora).
