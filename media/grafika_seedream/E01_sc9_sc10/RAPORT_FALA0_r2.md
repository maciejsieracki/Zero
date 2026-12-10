# RAPORT_FALA0_r2

STATUS: DONE-WITH-NOTES (K1 v2 i K3 v2 kandydaci, K2 v2 odrzucony: kamera nadal nie KC)

TEMAT: SEEDREAM-sc9-sc10-FALA0, runda 2 z 3.

GOAL: poprawić K1, K2, K3 po EVAL bdc830f (negatyw z briefu w prompcie, właściwa kamera K2, przygaszona lampa i tkaniny w K3), po jednej próbie, limit rundy 0,25 USD.

ZMIANY:
- Nowy skrypt `fala0_r2.py`: skrócone opisy załączników i powtórzenia briefu, negatyw z briefu obowiązkowy (bez niego odmowa), K2 bez K1 v1, limit rundy 0,25 USD. Pliki v1 nietknięte.
- Wywołania (Seedream 5.5, jedna próba każde, wpisy K1_v2, K2_v2, K3_v2 w rejestrze i logu):
  1. K1 v2, 2 referencje, 623 słowa: 0,051 USD, kandydat z uwagami (brak krzesełka; rekwizyty stołu częściowo niezgodne).
  2. K2 v2, 2 referencje, 648 słów: 0,051 USD, ODRZUCONY (kamera nadal szeroka KA, nie KC).
  3. K3 v2, 3 referencje (z K1 v2), 628 słów: 0,059 USD, kandydat (lampa przygaszona, jasność 61,0 wobec 95,7; tkaniny na półkach).
- Koszt rundy 0,161 USD; fala 0 razem 0,348 USD z 0,60; rejestr 1,360 USD z 7.
- UJ11-25 v1: geometria okna zgodna z K3 v2, bez zmian.
- INWENTARZ: 22 klatki zależne od K1 w stanie CZEKA NA K1; klatki 22 GOTOWA + 22 CZEKA + 1 KANDYDAT + 22 WSTRZYMANA = 67; bazy 6 GOTOWE (K2 wymaga nowego wariantu), 2 KANDYDAT (K1, K3), 5 WSTRZYMANE.
- Oceny: `OCENA_FALA0_r2.md`.

TESTY: dry-run przed każdym wywołaniem (słowa ≤ 650, negatyw obecny, lista referencji właściwa); macierz DIFF RAZEM = 0; skan błąd = 0.

BLOKADY: K2 nie ma poprawnej kamery KC po dwóch próbach; trzecia próba to runda 3 i wymaga noty orkiestratora do właściciela (ECHO-240).

NASTĘPNY KROK: Evaluator i FC dla K1 v2 i K3 v2; decyzja co do K2 (runda 3, inny sposób wymuszenia KC, np. bez M10_mirrored jako referencji).

DEPLOY/PUSH: NIE WYKONANO
