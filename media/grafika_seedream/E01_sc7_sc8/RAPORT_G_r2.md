# RAPORT G r2 — KLATKI-sc7-sc8-SEEDREAM-G (Operator)

**GOAL (dosłownie):** generator Seedream buduje zlecenia z sekcji G. Dla 19 klatek „od nowa” tworzy żądanie bez wadliwego obrazu GPT (tylko opis klatki i przyjęte referencje). Na koniec wykonuje się płatny pilot 3 klatek w Seedream 5.5 z limitem 0,30 USD.

**STATUS:** gotowe do EVAL. Bez kosztów i bez sieci. Pilot czeka na ECHO-259.

## Uwagi EVAL_G_r1
- **U1.** Kolejność promptu: MODE, REQUIRED (poprawki G), IMAGES, DESCRIPTION, Avoid. Zdania wspólne skraca lista `skroty`; powtórzenia poprawek G usunięto (każde podstawienie z powodem). W repo nie ma limitu Seedream (ryzyko). Twardy limit: 500 słów (kod 2). Pilot: 497, 439, 449 słów. Cel 400 nie mieści UJ8-02 bez cięcia treści. 14 klatek spoza pilota (508–1038 słów) dostaje kod 2 do skrócenia.
- **U2.** Marta: `UJ7-05_start_v4.jpg` (DEC w. 510, 1717; OS6 w. 39). Brak pliku `MARTA_38_sc2_H_37s.png`, więc UJ9-04…-07 dostają kod 2. „Marta bez referencji” usunięte; także `_3_4_lewo` Marka (DEC w. 1722). M10 przyjęte (DEC w. 1723).
- **U3.** `PILOT` = UJ8-02, UJ8-16, UJ9-16. Inna klatka dostaje kod 2.
- **U4.** Błąd wywołania: wpis `blad` (0 USD); ponowienie tylko z `--ponow`, po udanym nigdy.
- **U5.** Przypis M02 v6 i widok_S v5 wskazuje EVAL r5 PASS (`OCENA_referencji_sali_pelnej_runda5.md` w. 7, 48/49).
- **U6.** Bez „Keep:”. UJ8-02 bez „lowered” (ST w. 305: „ręka z kredą sięga tablicy”).
- **U7.** Test działa w scratchpadzie sesji.

## S3 i pytania
- UJ9-07 bez konfliktu: czarny telefon, słuchawka wzdłuż LEWEGO boku, spiralny przewód (DEC w. 1720, inwentarz w. 71); G w. 332 oznaczony jako rozstrzygnięty. UJ9-01: nota S3, DU-3 zostaje.
- Pytania z inwentarza §6 (REJESTR: Q98–Q102) blokują UJ9-02, -04 i -05 (kod 2). UJ9-10 blokuje DU-2.

## Testy (`unshare -rn`)
- Dry-run 32 wierszy G: rc 0, 0 błędów, 0 żądań sieciowych.
- Kod 2: 18 blokad, konflikt UJ8-01, brak pliku (UJ9-06, -07), limit słów (UJ8-17), fix-z F, brak `--pilot`, 4 klatki, brak limitu, Flash, ECHO-259.
- Kolejność promptu, brak „Keep:” i „lowered”, S3 i referencje Marty: OK.
- 62 obrazy w 17 żądaniach; żaden nie jest obrazem GPT tej klatki.
- Pilot w dry-run: 0,177 USD, OK.
- Atrapa: awaria → kod 5 i `blad`; bez `--ponow` → 2; z `--ponow` → 3 pliki, 0,177 USD; nadpisanie, udany wpis, UJ8-17 spoza listy → 2. Repo bez `pilot_g`.
- Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) 0.
