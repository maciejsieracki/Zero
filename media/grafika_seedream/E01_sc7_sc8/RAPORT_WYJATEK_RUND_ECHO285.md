# RAPORT: wyjątek rund ECHO-285 (UJ8-28_START)

Podstawa: decyzja właściciela ECHO-285 (autobot/DECYZJE.md), +3 rundy (r4–r6) tylko dla UJ8-28_START. Bez sieci, bez generacji, 0 USD.

## Diff (zlecenia_seedream_G.py)
- w. 61–65 (nowe): `MAX_RUND_WYJATKI = {'UJ8-28_START': 6}` z komentarzem ECHO-285 oraz `max_rund(i)` (wyjątek albo MAX_RUND=3).
- w. 1122–1123 (stan_p0): kontrola i komunikat STOP wg `max_rund(id)`.
- w. 1174 (dry-run): wyświetlane rundy=N/limit klatki.
- w. 1228 (generuj, lista STOP) i w. 1281–1282 (powtórna kontrola przed wysłaniem): `max_rund(id)`.
- w. 1324: log "runda r/limit".
MAX_RUND=3 bez zmian; licznik bez resetu (r4 = czwarta runda, plik ..._5.5_r4.png). Nie ruszano bramek, ECHO-263 ani wyłączeń. Zostawiono bez zmian metadane (w. ok. 1016 maks_rund_na_zdjecie, tekst zasady w liczniku).

## Test (test_zlecenia_G.sh, sekcja 0b)
Dowodzi: UJ8-28_START gotowa przy 3 i 5 rundach, STOP przy 6 (czyli r4–r6 dozwolone, r7 STOP); UJ8-09 i UJ8-17 STOP przy 3/3, gotowe przy 2. Sekcja 0b uruchomiona osobno: OK.

## Dry-run
- --tylko UJ8-28_START: rundy=3/6, gotowa do płatnej generacji; błędy kompletności 0; zadania sieciowe 0.
- bez --tylko: wszystkie inne klatki STOP 3/3 lub czekają na zależności; jedynie UJ8-28_START gotowa; błędy 0, zadania 0.
- macierz_zaleznosci check: DIFF RAZEM = 0; skan_zestawu: błąd 0.

## Uwaga (poza zakresem)
Pełny test_zlecenia_G.sh (stare sekcje 2 i 5) zapisał w repo błędy URLError do REJESTR_WYDATKOW_SEEDREAM.json i podbił LICZNIK_RUND_P0.json (sekcje wywołują --generuj na realnych klatkach). Przywrócono oba pliki z git (checkout); nie commituję ich. Te sekcje wymagają osobnej naprawy. Nieśledzone pliki UJ9-08 retusz nie są moje.
