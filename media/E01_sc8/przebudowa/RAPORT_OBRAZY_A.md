# RAPORT OBRAZY A (ECHO-392): G2, G3, G4, G5, G5k

Operator. 9 obrazów (5 klatek), 0,539 USD z limitu 1,50 USD (wspólny dla obrazów przebudowy), bez klipów. Dry-run przed każdym wywołaniem, jedno naraz; rejestr wydatków, `.meta.json` z SHA, podgląd PNG, w `obrazy_A/`. Skrypt `zlecenia_obrazy_A.py` (bramka `zlecenia_seedream_G.py` nietknięta). Moje oceny nie są werdyktem; czeka Evaluator i FC.

| Klatka | Plik | Rundy | Wybór operatora |
|---|---|---|---|
| G2 (N2, widok wschodni, słuchawka przy uchu) | `G2_START_r3` | 3/3 | r3: jeden aparat; w r1, r2 dwa. |
| G3 (N3, zbliżenie) | `G3_START_r1` | 1/3 | r1 (wejście ciągłości: G2 r3) |
| G4 (N4, ten kadr co G2, słuchawka opuszczona, widełki puste) | `G4_START_r1` | 1/3 | r1, kadr zgodny z G2 |
| G5 (N5 start, plan ogólny, Marta siedzi, Tomek przy mapie) | `G5_START_r1` | 1/3 | r1, układ jak w klatce 3,67 s |
| G5k (N5 koniec, Marta stoi, Tomek z lewej) | `G5k_KONIEC_r3` (alternatywa r2) | 3/3 | r3 (r1 równoważna) |

## Zgodność z rzutem v2
Rzędy równoległe, brak L, okna po prawej w planie ogólnym i za Martą w G2–G4, telebim po lewej w widoku wschodnim, jeden aparat Marty, słuchawki nauszne na blacie, bez komórki. Wejście G3, G4: G2 r3 (nieocenione).

## Reguła kontynuacji (ECHO-388)
Startowe to zmiana widoku (uzasadnienia w `WYJATKI_KONTYNUACJI_A.jsonl`). G5 nie startuje z klatki 3,67 s, bo zmienił się stan (słuchawki zdjęte, słuchawka odłożona). G5k to klatka końcowa.

## Wady do oceny
1. G5k r3 i r1: nie widać krzesła Marty. W r2 jest, ale Tomek stoi przy telebimie, więc r2 odpada. Retusz lokalny niewykonany.
2. G5k: odstęp Marta–Tomek ok. dwóch metrów, nie jednego.
3. G2, G3: w oknie niski budynek (DU-1: tylko zieleń).
4. R-ST i W4 poza zakresem, nieużyte. Rundy wyczerpane: G2, G5k.
