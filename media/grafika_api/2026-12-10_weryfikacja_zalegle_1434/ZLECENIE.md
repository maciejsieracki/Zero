# GRAF-API-012-weryfikacja-zalegle-1434 (sesja graficzna, orkiestracja weryfikacji)

WYZWALACZ: przegląd pełnej historii media/grafika_wyniki od de4b822, zrobiony 2026-12-10 ok. 16:12. Wyszło przeoczenie sesji graficznej: heartbeat porównywał Git od złego punktu, przez co 4 commity drugiej sesji z 14:34–14:44 nie zostały zweryfikowane:
- 39dd4dc: UJ8-01 v3, UJ9-15 v2;
- fe58e79: UJ8-20 v2, UJ8-21 v2, UJ8-23 START v2;
- 9cc295d: UJ9-17 v2;
- ab355d7: uzupełniony manifest eksportów HD.
Polecenie właściciela: „zrób kontrolę wszystkich”.
GOAL: każdy z 6 obrazów ma niezależny werdykt CLEAR / BLOCK / WAIT oparty na obrazie, a manifest eksportów ma ocenę kompletności. Wszystko potwierdza osobny Final Control.
KONIEC: PRAWDA, gdy istnieją EVAL_a, EVAL_b, EVAL_c, EVAL_d oraz FC.md z werdyktem punkt po punkcie według ORKIESTRACJA_WERYFIKACJI.md §2.
WĘZŁY:
- a: UJ8-01 START v3 (paczka 01 §3.1) i UJ8-20 START v2 (paczka 01 §3.5);
- b: UJ8-21 START v2 (FC_P02) i UJ8-23 START v2 (paczka 01 §3.6);
- c: UJ9-15 START v2 i UJ9-17 START v2 (FC_P02: krawędź tła B-236, ślady maski w oczach, eksport z wycinka ×1,667);
- d: manifest i SHA256SUMS eksportów HD UJ8-22/-26/-30 (FC GRAF-API-006: brakowała skala).
FC: osobny agent.
ALLOWLISTA: tylko ten katalog. REGUŁY: ORKIESTRACJA §4; usta mierzone szerokością (48eb079); paczka według 695da97; skala ≤ ×1,5.
RUNDA: 1. DEPLOY/PUSH: NIE WYKONANO
