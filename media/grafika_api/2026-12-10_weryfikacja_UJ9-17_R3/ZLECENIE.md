# GRAF-API-015: UJ9-17 START R3 (przebieg 3/5)

Data: 2026-12-10, 19:00. Zlecający: sesja graficzna (orkiestracja, zgodnie z ORKIESTRACJA_WERYFIKACJI §8).

- **Obiekt:** UJ9-17 START R3. Obraz `media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/UJ9-17_START_R3/E01_SC08_UJ9-17_start_v3.png` oraz natywny `_v3_native.png` i maska, commit 7995666; zgłoszenie do rejestru w 4113ac3.
- **Historia:** P02 = 1/5 FAIL. v2 (9cc295d) = 2/5 BLOCK + WAIT procesowy (GRAF-API-012, FC.md, wiersz UJ9-17 i FIX w linii 96). R3 = **przebieg 3/5**; licznika nie zerujemy. Wykonawca R3 to AutoBot `/root/uj916` (transfer w rejestrze).
- **Co sprawdzić:**
  1. Czy FIX z GRAF-API-012 FC jest wykonany: dolny obrys starej tęczówki usunięty do linii powieki; natywne lewe oko x 1017–1028, y 431–435; prawe oko x 1124–1134, y 425–428.
  2. Baza: UJ9-15 v2 natywny b50929eb…; 0 px zmian poza maską.
  3. Paczka według 695da97: `_produkcja.md` z narzędziem, promptem i negatywem dosłownie, parametrami, SHA maski i skalą.
  4. Eksport HD: skala ≤ ×1,5 (581464d), integralność PNG.
  5. Pełna checklista A–K i K-47…K-55.
- **Źródła:** kopia S = gałąź produkcyjna @ 4113ac3.
- **Przebieg:** Evaluator, potem osobny FC na tych samych bajtach.
- **Zasady:** te same co w szablonie SZABLON_ZLECENIA_SUBAGENTA.md. EVAL i FC lokalnego AutoBota wykonawcy (EVAL_R3.md, FC_R3.md) czytasz dopiero po zapisaniu własnego werdyktu; nie zastępują one niezależnej oceny.
