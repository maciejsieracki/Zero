# EVAL2: końcówka UJ9-13, etap 4, po R2

**Werdykt: PWN. Punkt operatora 9 naprawiony; punkty 5 i 6 nadal otwarte, czekają na decyzję FC lub właściciela.**

Sprawdzone od zera własnym narzędziem, raport R2 czytany po.

## Punkty EVAL1
- Pkt 9 (854x480 i SHA): plik `UJ9-13_START_kl1438_gen_r2_854x480.png` ma 854x480 RGB i SHA c437367f…45b4, zgodne z meta. Własny resize LANCZOS r2 daje różnicę 0 na każdym pikselu, czyli plik to wierne zmniejszenie bez innych zmian. Źródło r2 nadal a35f3fa5…1e66. PASS.
- Pkt 5 i 6 (przerysowana klatka, ostrzejsza twarz Marty): bez zmian. Brak nowej edycji jest zgodny z limitem 2 prób i BG-016. Ocena należy do FC lub właściciela. OTWARTE.
- Koszt: commit fd6f6c1 zmienia tylko 3 własne pliki. Rejestr wydatków bez nowych wpisów (2 wpisy kl1438). Brak klipu i odbioru. 0 USD. PASS.
- Macierz DIFF RAZEM=0, skan_zestawu exit 0. PASS.
- Raport R2 ma 139 słów. PASS.

## Dalej
FC: zaakceptować r2 w wariancie A albo zlecić nową próbę z nowym limitem.
