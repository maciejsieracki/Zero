# RAPORT_FALA1_BAZY_r1

STATUS: DONE (pięć baz wygenerowanych, wszystkie KANDYDAT wg Operatora; przyjęcie: Evaluator i FC).

TEMAT: SEEDREAM-sc9-sc10-FALA1-BAZY, runda 1.

GOAL: bazy B1, B2 (sc. 9) i BT1, BT2, BT3 (T−7) w Seedream 5.5, po jednej próbie, bez BV, FA i K2.

ZMIANY (skrypt `fala1_bazy.py`, wywołania wpisane do REJESTR_WYDATKOW_SEEDREAM.json i log_wywolan.jsonl):
- B1_v1: 0,051 USD, 529 słów, E01_SC09_BAZA_widok_od_drzwi_v1.png, KANDYDAT z uwagami.
- B2_v1 (na B1 v1): 0,051 USD, 647 słów (opis pokoju skrócony, negatyw pełny), E01_SC09_BAZA_widok_z_naroznika_v1.png, KANDYDAT z uwagami.
- BT1_v1: 0,043 USD, 226 słów, E01_T07_BAZA_stacja2_v1.png, KANDYDAT.
- BT2_v1: 0,043 USD, 212 słów, E01_T07_BAZA_stacja3_v1.png, KANDYDAT.
- BT3_v1: 0,043 USD, 275 słów, E01_T07_BAZA_apteka_stojak_v1.png, KANDYDAT.
- Koszt rundy 0,231 USD (limit 0,40); razem w projekcie 1,634 USD z 7 (wg cennika, nie rachunku dostawcy).
- Zaktualizowano INWENTARZ_sc9_sc10.md (stany baz i suma: KANDYDAT 7, BLOCK 1, WSTRZYMANE 5) oraz OCENA_FALA1_BAZY_r1.md.

TESTY: dry-run i licznik słów przed każdym wywołaniem (≤ 650, blok negatywny w prompcie); każdy obraz obejrzany narzędziem Read; macierz zależności DIFF RAZEM i skan zestawu: macierz DIFF RAZEM = 0, skan zestawu błąd 0.

BLOKADY: brak błędów API ani odmów. Uwagi do B1 i B2: rozmieszczenie rekwizytów biurka (zszyty wydruk, plik B, telefon) i wąski pas przy prawej szybie do oceny Evaluatora; nie ponawiano (jedna próba).

NASTĘPNY KROK: Evaluator i FC oceniają pięć baz; po przyjęciu kolejne fale klatek zależnych (sc. 9, T−7). BV1–BV4 i FA wymagają akceptacji właściciela; K2 czeka na Q105.

DEPLOY/PUSH: NIE WYKONANO (push tylko gałęzi roboczej, bez deployu).
