# Zlecenie: SEEDREAM-sc9-sc10-FALA1-BAZY (runda 1, Operator)

- **Wyzwalacz:** FC 5f8b114 (K1 v2, K3 v2 przyjęte), ECHO-271/273/274; stany GOTOWA w INWENTARZ_sc9_sc10.md.
- **GOAL:** wygenerować bazy GOTOWE do generacji w Seedream 5.5: BT1, BT2, BT3 (T−7) oraz B1 i po jego kandydacie B2 (sc. 9), po jednym wariancie, z referencjami z inwentarza (wejścia przyjęte ECHO-273). Nie robić baz BV1–BV4 ani FA (wymagają akceptacji obrazów, ECHO-274), ani K2 (Q105).
- **Zgoda na koszt (ECHO-271, w limicie ECHO-254):** nominalnie 5 × ok. 0,05 = ok. 0,25 USD; limit rundy 0,40 USD (wydane razem w projekcie 1,403 USD z 7). Każde wywołanie z kwotą do REJESTR_WYDATKOW_SEEDREAM.json.
- **Allowlista:** media/grafika_seedream/E01_sc9_sc10/ (nowe pliki _vN, log, raport RAPORT_FALA1_BAZY_r1.md i OCENA), INWENTARZ_sc9_sc10.md (tylko stany i wiersze baz), REJESTR_WYDATKOW_SEEDREAM.json (dopisanie). Nie nadpisywać plików.
- **Reguła przeciw samooszukiwaniu:** (1) blok negatywny z briefu obowiązkowy i mieści się w ≤ 650 słowach — policz słowa PRZED wywołaniem, skracaj opis załączników, nie negatyw (błąd z K1 v1); (2) każdy obraz obejrzeć narzędziem Read i porównać z blokiem w inwentarzu i kartą, zapisać „kandydat/odrzucony” z uzasadnieniem — przyjęcie robi osobny Evaluator i FC; (3) B2 generować dopiero na kandydacie B1 (zależność); (4) nie dopisywać do promptu wyglądu spoza karty i arkusza (ECHO-245).
- **Kryterium binarne:** 5 plików (lub BLOCK z powodem), log wywołań = wpisy w rejestrze, suma = koszt, inwentarz z poprawnymi sumami stanów, macierz DIFF = 0, skan błąd = 0.
- **Procedura naprawcza:** błąd API/odmowa → stop, bez ponawiania płatnego; obraz odrzucony → nie ponawiaj w tej rundzie (runda 2 po EVAL).
