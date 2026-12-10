# RAPORT KLATKI-sc7-sc8-SEEDREAM-G r1

**STATUS:** READY_FOR_REVIEW
**DOMAIN:** grafika / przygotowanie zleceń Seedream (bez kosztów i sieci)
**TEMAT:** KLATKI-sc7-sc8-SEEDREAM-G (ECHO-258), runda 1

**GOAL (dosłownie):** generator Seedream buduje zlecenia z sekcji G. Dla 19 klatek „od nowa” tworzy żądanie bez wadliwego obrazu GPT (tylko opis klatki i przyjęte referencje). Na koniec wykonuje się płatny pilot 3 klatek w Seedream 5.5 z limitem 0,30 USD.

## ZMIANY (tylko ten katalog, stare pliki bez zmian)
- `zlecenia_seedream_G.py`, `ZLECENIA_G_sc7_sc8.json`, `test_zlecenia_G.sh`, `PROMPTY_PILOT_G.md` (pełne prompty pilota), dopisek w README.
- **Opis kadru:** blok briefu lub paczki 01 (plik:linia) z jawnymi podstawieniami.
- **Poprawki:** z wiersza G, każda z dosłownym fragmentem źródła sprawdzanym w dry-run.
- **Referencje:** każda z przypisaną rolą.
- **Kod 2:** UJ8-03, DU-3 ×8, UJ8-23 KONIEC, UJ9-10, „NIE” ×4, konflikty, ECHO-259.
- **D6:** zdjęte dla UJ9-04…-07.

## TRZECIA KLATKA: UJ9-16 START
- UJ9-03…-07 mają Martę (bez odbioru).
- UJ9-02: DYZURNA_30 bez potwierdzonego odbioru (G w. 327).
- UJ9-16 jest jedyna bez postaci i bez DU.
- Referencje UJ9-16:
  - M02 `PL_glowny_v6`: plansza ECHO-225;
  - S2-H 3,5 s: scena 2 przyjęta (ECHO-121);
  - plansza sali.
- Pilot: 3 × 0,059 = 0,177 USD.

## TESTY (`unshare -rn`, wszystkie OK)
- **Dry-run 32 wierszy G:** rc 0, 0 błędów, 0 żądań. Bilans 19/8/1/4 zgodny.
- **Kod 2:** 15 blokad i 3 konflikty, a także `--fix-z F`, brak `--pilot`, 4 klatki, brak limitu, Flash, DYZURNA i ECHO-259.
- **Obrazy GPT:** 55 obrazów w 17 żądaniach, 0 trafień według ścieżek i SHA (obrazy GPT klatki i wszystkie `obraz_wadliwy` starego JSON).
- **Dry-run pilota:** 0,177 USD, czyli ≤ 0,30.
- **Atrapa API na kopii:** 3 żądania z `Bearer proxy-injected` w modelu 5.5, 3 pliki `_5.5_v1` i 3 wpisy z SHA w rejestrze.
- **Ponowne uruchomienie:** kod 2, 0 żądań, plik i rejestr bez zmian.
- **Macierz:** DIFF RAZEM = 0. **Skan:** polecenie (błąd) 0.

## DO DECYZJI (spoza pilota, kod 2)
1. **UJ8-01:** G wymaga rysunku „linia w linię” z v3, a v3 to obraz GPT tej klatki (ECHO-258).
2. **UJ9-04:** G podaje „ręce wzdłuż ciała”, a brief (blok 33) prawą dłoń nad słuchawką.
3. **UJ9-07:** G opisuje jasnoszarą słuchawkę we wnęce z prawej, a brief 4.3 czarny telefon ze słuchawką z lewej. To kwestia wyglądu, decyduje właściciel.

## UWAGI
- ECHO-259: pilot czeka na zatwierdzenie referencji.
- Stary dry-run padał już wcześniej, bo przesunęły się linie STATUS. Nie ruszałem go.
- Prompty mają 640–1170 słów. Brak źródła o limicie długości.
