# GRAF-API-008-weryfikacja-UJ8-12v3-UJ8-02v2 (sesja graficzna, orkiestracja weryfikacji)

WYZWALACZ: wiadomość właściciela 2026-12-10 („Masz kolejne klatki do weryfikacji na GitHub”) oraz nowe commity na claude/friendly-franklin-mn4e88 @ 5a730ce: 5a730ce (UJ8-12 v3 + dowody K-52), 25a25c6 (UJ8-02 START v2).
GOAL: obie klatki mają niezależny werdykt CLEAR / BLOCK / WAIT oparty na obrazie, potwierdzony przez osobny Final Control.
KONIEC: PRAWDA, gdy istnieją EVAL_a.md (UJ8-12 v3), EVAL_b.md (UJ8-02 v2) i FC.md z werdyktem punkt po punkcie według ORKIESTRACJA_WERYFIKACJI.md §2.
WĘZŁY:
- a: UJ8-12 v3. Kontrola FIX z GRAF-API-005 (media/grafika_api/2026-12-10_weryfikacja_UJ8-12_v2/FC.md), masek i plików natywnych. Licznik prowadzi wykonawca; przebieg odczytany z paczki.
- b: UJ8-02 START v2. Kontrola zarzutów FC_P02 (BLOCK: Vera ≥2 m od tablicy, krzesła między nią a tablicą; drzwi wg 17309b6) oraz reguł B-239…B-242.
FC: osobny agent.
ALLOWLISTA: tylko media/grafika_api/2026-12-10_weryfikacja_UJ8-12v3_UJ8-02v2/.
REGUŁY: ORKIESTRACJA_WERYFIKACJI.md §4; miara ust = szerokość (48eb079); paczka wg 695da97; skala ≤ ×1,5 (581464d).
RUNDA: 1. DEPLOY/PUSH: NIE WYKONANO
