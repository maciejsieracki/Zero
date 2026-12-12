# Raport: ściany kuchni sc7, etap 0C (ECHO-383), 0 USD

**Status:** po operatorze, do ponownego EVAL i FC. Zero płatnych wywołań i zadań sieciowych; `--generuj` nie uruchamiałem.

## Poprawki
1. **R1 a kuchenka.** Geometrię R1 zostawiłem i opisałem skraj: lewy brzeg +37,9 st, kuchenka 31,6-50,2 st, więc w kadrze jest przód kuchenki z jednym rzędem palników. Lista i prompt W1 mówią: przód kuchenki ucięty ramką, z czajnikiem. Zgodne z KA klatek UJ8-24/28 (brzeg +34,0 st): R1 widzi kuchenkę co najmniej tak jak KA.
2. **R4 a stół.** Kamera R4 z (610,560) na (450,655), kąty 17,5 do 62,0 st. Stół i krzesła są poza kadrem. Promienie na 31 punktów lodówki: zasłonięte przez stół i krzesła 0/31 (w v3 31/31), linia na środek frontu mija środek stołu o 150 px (było 37 px, promień 55). Szafka zasłania w planie 6/31 punktów, wąski pas frontu przy ścianie.
3. **Kontrola z SVG** (`pokoje/kontrola_wachlarzy_v4.py`): elementy w kadrze każdego wachlarza (R1, R2, R4, KA) kontra JEST/NIE MA w promptach, AVOID i tabeli. W v3 znalazła zlew w R1, gobelin, obraz i włącznik w R2, dywanik w R4. Naprawione w listach i promptach (R2 zwężona z lewej, szafka W4 poza kadrem), dopisek w UJ8-24/28. **Wynik: 0 niezgodności** (R1, R2, R4, UJ8-24, UJ8-28), wynik w `GEOMETRIA_KUCHNIA_V4_ECHO383.txt`.

## Pliki (nowe, stare nietknięte)
`pokoje/POKOJ_KUCHNIA_sc7_v4.md` i `.svg`, `klatki_kuchnia_gen_v4.py`, `DRYRUN_KUCHNIA_V4_ECHO383.txt`, kopie v3 w `backup_przed_ECHO383_v4/`. Klucze klatek (v2) i temat rejestru bez zmian.

## Kosztorys (cennik, szacunek)
Dry-run ECHO-383: 0 zadań sieciowych, brak pliku zgody. Runda pięciu klatek 5 wywołań, 0,279 USD; maks. 3 rundy 15 wywołań, 0,837 USD (limit 1,00 USD). Prompty 460-643 słów.

## Kontrola
Macierz DIFF RAZEM = 0, skan zestawu: kod 0.

## Do oceny
- Wąski pas frontu lodówki przy ścianie zasłania szafka (6/31).
- R4 patrzy wzdłuż W4 (kąt do 62 st).
