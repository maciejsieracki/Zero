# Zlecenie: SEEDREAM-sc9-sc10-FALA1-BAZY (runda 1, Operator)

- **Wyzwalacz:** FC 5f8b114 (K1 v2, K3 v2 przyjęte), ECHO-271/273/274; stany GOTOWA w INWENTARZ_sc9_sc10.md.
- **GOAL:** wygenerować bazy GOTOWE do generacji w Seedream 5.5: BT1, BT2, BT3 (T−7) oraz B1 i po jego kandydacie B2 (sc. 9), po jednym wariancie, z referencjami z inwentarza (wejścia przyjęte ECHO-273). Nie robić baz BV1–BV4 ani FA (wymagają akceptacji obrazów, ECHO-274), ani K2 (Q105).
- **Zgoda na koszt (ECHO-271, w limicie ECHO-254):** nominalnie 5 × ok. 0,05 = ok. 0,25 USD; limit rundy 0,40 USD (wydane razem w projekcie 1,403 USD z 7). Każde wywołanie z kwotą do REJESTR_WYDATKOW_SEEDREAM.json.
- **Allowlista:** media/grafika_seedream/E01_sc9_sc10/ (nowe pliki _vN, log, raport RAPORT_FALA1_BAZY_r1.md i OCENA), INWENTARZ_sc9_sc10.md (tylko stany i wiersze baz), REJESTR_WYDATKOW_SEEDREAM.json (dopisanie). Nie nadpisywać plików.
- **Reguła przeciw samooszukiwaniu:** (1) blok negatywny z briefu obowiązkowy i mieści się w ≤ 650 słowach — policz słowa PRZED wywołaniem, skracaj opis załączników, nie negatyw (błąd z K1 v1); (2) każdy obraz obejrzeć narzędziem Read i porównać z blokiem w inwentarzu i kartą, zapisać „kandydat/odrzucony” z uzasadnieniem — przyjęcie robi osobny Evaluator i FC; (3) B2 generować dopiero na kandydacie B1 (zależność); (4) nie dopisywać do promptu wyglądu spoza karty i arkusza (ECHO-245).
- **Kryterium binarne:** 5 plików (lub BLOCK z powodem), log wywołań = wpisy w rejestrze, suma = koszt, inwentarz z poprawnymi sumami stanów, macierz DIFF = 0, skan błąd = 0.
- **Procedura naprawcza:** błąd API/odmowa → stop, bez ponawiania płatnego; obraz odrzucony → nie ponawiaj w tej rundzie (runda 2 po EVAL).

## Runda 2 z 3 (orkiestrator, po EVAL B1 9985a60: FAIL; BT1/BT2/BT3 PASS)
- **Licznik:** runda 2 z 3 (dotyczy B1 i B2; BT1–BT3 zamknięte w rundzie 1). Rundy 3 nie wolno bez noty do właściciela (ECHO-240).
- **Zgoda na koszt (ECHO-271, w limicie ECHO-254):** B1 v2 ok. 0,051 + B2 v2 ok. 0,051 = ok. 0,10 USD; limit rundy 0,20 USD (wydane projekt 1,634 USD z 7).
- **Zakres:** B1 v2 wg poprawki z media/grafika_seedream/E01_sc9_sc10/EVAL_FALA1_B1_r1.md (usunąć stolik z rośliną i lampę spod kotary, ustawić w skrajnym prawym rogu za skrzynią i fotelem, między prawym końcem biurka a kotarą wolne miejsce ok. 1 m; pozycje zszytego wydruku na stosie A, pliku B między A a lampą, telefonu przed stosem A; w negatywie „plant table under the curtain”; bez pseudo-napisu na stronie tytułowej). Potem B2 v2 na kandydacie B1 v2, uwzględniając EVAL_FALA1_B2_r1.md, jeśli już jest w repo (git pull). BT1/BT2/BT3 bez zmian; uwaga o kadrze BT2 (frontalny widok_W vs ukośny) idzie do FC, nie do poprawki.
- **Reguły:** jak w rundzie 1 (dry-run, ≤ 650 słów liczone PRZED wywołaniem, negatyw obowiązkowy i nie skracany, ocena „kandydat/odrzucony” z uzasadnieniem po obejrzeniu obrazu, nie nadpisywać plików, wpis do REJESTR_WYDATKOW). Jeśli B1 v2 odrzucony → STOP, nie generuj B2 v2, zgłoś.

## Runda 3 z 3 (orkiestrator, po RAPORT r2 fc42b0d: B1 v2 odrzucony, B2 v2 nie generowany)
- **Licznik:** runda 3 z 3, OSTATNIA dla B1 i B2. Po niej bez kandydata: STOP i nota do właściciela (ECHO-240).
- **Zgoda na koszt (ECHO-271, w limicie ECHO-254):** limit rundy 0,15 USD (wydane 1,685 USD z 7).
- **Zmiana metody (opis słowny nie działa, v1 i v2 dały ten sam układ):** B1 v3 = edycja obrazu (Flash, bez postaci, więc zgodnie z ECHO-257) z wejściem B1 v2 lub v1 (wybierz lepszy układ po obejrzeniu): usuń stolik z rośliną i lampę podłogową spod kotary, wstaw je w skrajny prawy róg za skrzynią; wolny pas podłogi ok. 1 m przy prawym końcu biurka; pozostałe elementy bez zmian; ekran laptopa włączony; plik B między stosem A a lampą; telefon przed stosem A. Alternatywa, jeśli edycja zawiedzie: Seedream 5.5 z referencjami (widok_W plus obraz pomocniczy z samym pasem). Jedna próba na metodę, razem maks. 2 wywołania na B1.
- **B2 v3** tylko po kandydacie B1 v3, z poprawkami z EVAL_FALA1_B2_r1.md (pas 1 m, stos książek przy regale, kufer przy prawej ścianie; prompt ≤ 650 słów liczony PRZED wywołaniem). Maks. 2 wywołania.
- **Reguły:** jak w rundach 1–2 (dry-run, negatyw nie skracany, obejrzeć obraz, ocena z uzasadnieniem, nie nadpisywać, wpis do rejestru wydatków, ŻADNYCH commitów cudzych plików). Odrzucony B1 v3 → STOP.
