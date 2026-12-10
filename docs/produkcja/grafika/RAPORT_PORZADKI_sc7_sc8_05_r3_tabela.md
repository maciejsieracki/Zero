# PORZADKI-sc7-sc8-05 r3 — tabela kontrolna (załącznik do raportu r3)

Skrypt (`python3 -I`): w §3.4, §3.7 i §0.6 szuka nazw plików z FAIL albo nieprzyjętych, po usunięciu śladów `[PORZADKI…]`/`[GRAF-…]`.

| Miejsce | Szukana nazwa (FAIL / nieprzyjęty) | Wystąpienia jako wejście/baza | Pozostałe wystąpienia (nie wejście) |
|---|---|---|---|
| §3.4 UJ8-12 | `E01_SC07_UJ8-12_start.png` (P01) | 0 | 1: „Checked file” (opis ocenianego pliku P01) |
| §3.7 UJ8-23 KONIEC | `E01_SC07_UJ8-23_start_v2.png` | 0 | 1: w (f) „has FAIL … is never an input” |
| §3.7 UJ8-23 KONIEC | „START v2” | 0 | 0 |
| §0.6 | „UJ8-23 START v2”, „UJ8-01 v3”, `E01_SC07_UJ8-01_start_v3.png` | 0 | 0 |

| Pozycja r3 | Stan po r3 |
|---|---|
| §3.7 (b), (c), (d), (g) | baza = przyjęty `E01_SC07_UJ8-23_start_v3.png`; (d) zmienione tylko w nazwie pliku |
| §3.4 (d) | EDIT SCOPE: `E01_SC07_UJ8-12_start_v3_native.png` (tylko nazwa pliku) |
| §3.4 (g) | 3 obszary FIX FC 008 §6, diff względem v3_native, paczka masek; bez M1/M2 i mikroskopu |
| §0.6 Chains | UJ8-23 START v3 → KONIEC v2 → UJ8-24 START v2; UJ8-01 v4; blok 18 czeka na UJ8-01 v4 lub późniejszą |
| Dispatch priority | (1) tylko eksport UJ8-10; (4) UJ8-20: tylko paczka v2 |
| §0.1 i §1, wiersz 9 | „after #8 is accepted” |
| K-003 „Stan” | przebieg 2 z 5 według STATUS (P02 = 1/5 FAIL); deklaracja autora „4 z 5” zapisana w śladzie |
