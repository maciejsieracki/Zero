# RAPORT_FALA1_BAZY_r2

STATUS: STOP (B1 v2 odrzucony, B2 v2 nie generowany zgodnie ze zleceniem).

TEMAT: SEEDREAM-sc9-sc10-FALA1-BAZY, runda 2 z 3.

GOAL: B1 v2 wg poprawki z EVAL_FALA1_B1_r1.md, a po kandydacie B1 v2 także B2 v2.

ZMIANY (skrypt `fala1_bazy_r2.py`, wpis w REJESTR_WYDATKOW_SEEDREAM.json i log_wywolan.jsonl):
- B1_v2: 0,051 USD, 551 słów, pełny negatyw z briefu plus „plant table under the curtain”, plik E01_SC09_BAZA_widok_od_drzwi_v2.png, ODRZUCONY.
- B2_v2: nie wywołano (0 USD).
- Koszt rundy 0,051 USD (limit 0,20); razem w projekcie 1,685 USD z 7 (wg cennika, nie rachunku dostawcy).
- Pliki v1 nietknięte. Dodano OCENA_FALA1_BAZY_r2.md, zaktualizowano stany baz w INWENTARZ_sc9_sc10.md (KANDYDAT 5, ODRZUCONA/BLOCK 3, WSTRZYMANE 5).

TESTY: dry-run: B1 551 słów (≤ 650), negatyw obecny w prompcie. Obraz obejrzany narzędziem Read. Wyniki wprost: wolny pas 1 m przy prawej szybie NIE (stolik z rośliną i lampa dalej przy kotarze); zszyty wydruk na stosie A TAK; plik B między A a lampą NIE (z przodu biurka); telefon przed stosem A NIE (przed lewym stosem); nowa wada: ekran laptopa ciemny. Macierz zależności: DIFF RAZEM = 0; skan zestawu: błąd 0.

BLOKADY: opisowa instrukcja przesunięcia mebli nie działa przy edycji z widok_W (dwie próby, v1 i v2, ten sam układ). Dalsze próby tą metodą nie mają sensu.

NASTĘPNY KROK: nota do właściciela przed rundą 3 (ECHO-240) z propozycją innej metody: nowa referencja pokoju z przesuniętym stolikiem (np. maska/edycja lokalna albo generacja od nowa z opisem układu) lub zmiana wymogu pasa. B2 v2 po kandydacie B1. Do FC: uwaga o kadrze BT2 (bez zmian).

DEPLOY/PUSH: NIE WYKONANO (push tylko gałęzi roboczej, bez deployu).
