# Zlecenie PORZADKI-sc7-sc8-04 — paczka 01: metoda UJ8-04 (§3.2) i wejścia UJ8-11 (§3.3)

- Wyzwalacz: sekcja E w STATUS_WERYFIKACJI_2026-12-10 (FC GRAF-API-009 i -010, sesja graficzna). Decyzje techniczne orkiestratora:
  - (a) UJ8-04: instrukcja §3.2(c) każe prowadzić brzeg maski 4–6 px od włosów i barku. Zostaje przez to pas starego tła, który daje halo. Wersja v2 tak właśnie wyszła (ślady maski, proporcja filar/okno 0,41–0,45 zamiast 0,27–0,36). Zgodnie z §0.4 („Masked patches are forbidden where a previous mask left traces”) UJ8-04 przechodzi na PEŁNĄ REGENERACJĘ.
  - (b) UJ8-11: przebieg R5 (dobre drzwi kadr-LEWO i poza) WOLNO dołączyć w (f) jako wzór kadru, pozy i położenia drzwi przy pełnej regeneracji. Nie jest wzorem ust ani obszaru warg: tam zostały resztki starej wargi.
- GOAL: paczka poprawek 01 każe zrobić UJ8-04 START pełną regenerację, bez maski, z jawnym celem proporcji filar/okno 0,27–0,36, a UJ8-11 START dopuszcza R5 w (f) wyłącznie jako wzór kadru, pozy i drzwi.
- Zakres:
  1. §3.2 UJ8-04: (c) metoda = full regeneration (wejścia w (f)). Opis maski M1 przenieść do śladu. (f) uzupełnić o wejścia potrzebne do pełnej regeneracji (zgodnie z kartą P2 i dotychczasowymi wejściami; bez odrzuconych klatek jako wzoru treści, z wyjątkiem wzoru kadru, jeśli karta to uzasadnia). Prompt (d) i negatyw (e) dostosować do nowej generacji, w tym proporcja filar/okno 0,27–0,36 i wymagania kontrolne z FC GRAF-API-010. Lista kontrolna §3.2 spójna z nową metodą.
  2. §3.3 UJ8-11: (f) dopisać R5 (dokładna nazwa pliku z repo, sprawdź, który plik to „R5”) z celem: kadr, pozy, położenie drzwi; zakaz użycia go jako wzoru ust. Zgodność z §0.4 (stare PNG tylko w celu nazwanym w (f)).
  3. Wiersze §0.x/tabele przeglądowe paczki, które opisują metodę UJ8-04 (np. tabela B / §6 pokrycie), zaktualizować spójnie. Każda zmiana ze śladem „było → jest” z PEŁNYM poprzednim tekstem, poza blokami kodu.
- Allowlista: media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md (§3.2, §3.3, tabele i wiersze przeglądowe dotyczące UJ8-04 i UJ8-11); media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md (tylko wpisy UJ8-04 i UJ8-11, jeśli opisują metodę); raport w docs/produkcja/grafika/.
- Poza allowlistą: brief sc7–8 (w toku PORZADKI-03), obrazy, DECYZJE.md, REJESTR_BLEDOW (reguły prowadzi sesja graficzna), inne klatki.
- Reguła przeciw samooszukiwaniu: nie zostawiać nigdzie w paczce zdania, które nadal każe maskować UJ8-04 (szeroki grep: mask, M1, „local edit”, „4–6 px” w sekcjach UJ8-04). Nie wpisywać R5 bez sprawdzenia, który plik w repo to R5 i że ma drzwi kadr-LEWO (obejrzeć Read). Proporcję filar/okno podać tak samo, jak mierzy ją FC GRAF-API-010 (przeczytać jego definicję).
- Kryterium: w §3.2 nie ma już polecenia maski dla UJ8-04 (poza śladami); (f) §3.3 zawiera R5 z ograniczonym celem; macierz check DIFF 0; skan_zestawu 0 błędów poleceń. Scenariusze: S-ZESTAW, S-MACIERZ.
- Procedura naprawcza: FAIL → ta sama pozycja wraca, rundy do skutku (ECHO-240), powtórzony błąd → zmiana podejścia.
- Git: commit i push przed raportem; bez merge w toku.
