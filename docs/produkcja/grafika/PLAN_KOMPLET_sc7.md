# Plan skompletowania klatek sceny 7 (UJ8-*, 35 klatek)

**Zlecenie:** `autobot/zlecenia/PLAN-sc7-KOMPLET.md` (runda 1, Operator). **Wyzwalacz:** ECHO-269 (priorytet sceny 7).
**Stan na:** 2026-12-10, gałąź `claude/friendly-franklin-mn4e88` @ `b794610`. Plan nie generuje obrazów i nie wywołuje płatnych API.

## 0. Źródła i zasady planu

- **Stan klatki (kolumna „Stan wg inwentarza”):** `media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md` (35 wierszy UJ8-*), z aktualizacjami 18:15 i 19:10.
- **Stan u grafika (doprecyzowanie właściciela, przekazane przez koordynatora):** commity autora `maciejsieracki` w `media/grafika_wyniki/` i `media/grafika_brief/` (`git log --author=maciejsieracki -- media/grafika_wyniki/ media/grafika_brief/`) oraz sekcja „W toku — nie dublować” w `media/grafika_wyniki/E01_sc7_sc8/PRZEKAZANIE_DOT_SC7_SC8.md`. Wartości:
  - **przyjęta przez grafika** = własny EVAL + FC wykonawcy, commit podany;
  - **w toku u grafika** = klatka w sekcji „W toku” PRZEKAZANIE albo z dyspozycją Obrony lub przydziałem operatora w commicie grafika;
  - **brak** = żadnego z powyższych. Dla 5 klatek już przyjętych niezależnie (BRAMKA `ODBIORY`) grafik nie ma pracy, więc też „brak”.
- **Reguła właściciela:** klatkom „przyjęta przez grafika” i „w toku u grafika” plan NIE przydziela generacji ani poprawki z naszej strony. Następny krok: odpowiednio „odbiór niezależny (ODBIOR-GRAFIK-5 lub kolejny)” albo „czekać na grafika”.
- **Lista poprawek i klasyfikacja (od nowa / drobna):** sekcja G w `media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md` (GRAF-API-016, CLEAR r5) z „Wartościami ostatecznymi po r4/r5”.
- **Zależności klatek:** macierz 5.0 w `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md` (w. 145–209), sekcja G (łańcuch 23 → 24 → 29), PRZEKAZANIE („Kolejność”, pkt 3).
- **Przyjęte referencje:** M09 (`media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`), widok_S (tylko skrzydło drzwi), VERA (`VERA_P2_35_glowny.jpg`), MAREK (`DABROWSKI_P2_41_glowny.jpg`, `_3_4_lewo`), AGA_A/AGA_B, M10_mirrored (pochodna M10_glowny), przyjęte klatki UJ8-10, -22, -25 v2, -26, -30; od ECHO-263 także K1 r2 v1, K2 v2 (nie jako wejście obrazowe przy widocznym blacie), K4 v3, tablica_B v3 (`media/referencje/miejsca/M09_UW_LABORATORIUM_*`).
- **Narzędzie (ECHO-257, ECHO-258, FC 712f243):** Seedream 5.5 dla nowych referencji i dla pilota trybu „od nowa” (ECHO-258 pkt 3); Flash dla klatek generowanych od nowa z przyjętych referencji; **nie Flash w trybie edycji wadliwego obrazu z postaciami** (FC 712f243). Edycje maską „0 px poza maską” (DU-3) nie idą do Seedream.
- **Bramka generacji:** stała ECHO-259 w generatorze G jest nadal `None`; zdejmuje ją osobny commit orkiestratora (DECYZJE, zamknięcie SEEDREAM-G). Żadna klatka poniżej nie ruszy przed tym commitem.

## 1. Model kosztu

- Ceny: Seedream 5.5 = 0,035 USD/obraz + 0,008 USD/referencję; Flash = 0,018 USD/obraz (ECHO-257).
- Budżet: 7,000 USD (ECHO-254), wydane 1,012 USD, **pozostało 5,988 USD**.
- Założenie na klatkę „nasza generacja”: 3 warianty w przebiegu ocenianym + 3 warianty w jednym przebiegu poprawkowym = 6 obrazów. Flash: 6 × 0,018 = **0,108 USD**.
- Pilot 5.5 (ECHO-258, jedno podejście na klatkę, U6): 1 obraz z 5 referencjami = 0,035 + 5 × 0,008 = **0,075 USD** (zgodne z wpisami pilota w `media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json`).
- Odbiór, decyzje i czekanie: 0 USD.

## 2. Tabela 35 klatek

Skróty: S = START, K = KONIEC; „—” = brak zależności od innej klatki.

| # | Klatka | Stan wg inwentarza (X/5) | Stan u grafika (dowód) | Następny krok | Zależności (ID klatek) | Wejścia / referencje | Narzędzie | Koszt USD |
|---|---|---|---|---|---|---|---|---:|
| 1 | UJ8-01 S | FAIL + WAIT proc., 3/5 | w toku u grafika (Obrona: REJ, `12f4034`) | czekać na grafika | — | (u grafika: §3.1 POPR01) | poprawka grafika | 0 |
| 2 | UJ8-02 S | FAIL, 2/5 | w toku u grafika (PRZEKAZANIE „W toku”) | czekać na grafika; wyjąć z pilota G (konflikt, sek. 4 pkt 1) | — | (u grafika) | poprawka grafika | 0 |
| 3 | UJ8-03 S | FAIL, 1/5 | brak | temat SEEDREAM-UJ8-03-PRZEKLAD (1ae0e85), potem generacja od nowa | — | M09, K1 r2 v1, widok_S, VERA; schemat tablicy słowami (K-47) | Flash (od nowa) | 0,108 |
| 4 | UJ8-04 S | FAIL, 2/5 | w toku u grafika (Obrona: REJ, `0db447f`) | czekać na grafika | — | (u grafika: §3.2 POPR01) | poprawka grafika | 0 |
| 5 | UJ8-05/06 S | FAIL, 2/5 | w toku u grafika (PRZEKAZANIE, R6) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 6 | UJ8-07 S | BRAK OBRAZU, 0/5 | w toku u grafika (przydział `7ce4c52`, BLOCK przed renderem `dbaab16`) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 7 | UJ8-07 K | BRAK OBRAZU, 0/5 | brak | po przyjęciu UJ8-07 S: generacja z S jako wejściem | UJ8-07 S | UJ8-07 S (przyjęta), M09/K2 v2, VERA, MAREK | Flash (od nowa z referencji) | 0,108 |
| 8 | UJ8-08 S | FAIL, 1/5 | brak | generacja od nowa (gotowa po zdjęciu bramki ECHO-259) | — | M09, K1/K4 wg kadru, VERA, MAREK, tablica_B v3 (stan B) | Flash; opcjonalnie drugi kadr pilota 5.5 (sek. 4 pkt 1) | 0,108 (+0,075 opcja) |
| 9 | UJ8-09 S | FAIL, 1/5 | w toku u grafika (PRZEKAZANIE: korekta podłogi) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 10 | UJ8-10 S | PRZYJĘTA (BRAMKA), 1/5 | brak (przyjęta niezależnie, FC GRAF-API-014 r3) | nic — gotowa | — | — | — | 0 |
| 11 | UJ8-11 S | FAIL + WAIT proc., 2/5 | w toku u grafika (PRZEKAZANIE: maska ust, K-52) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 12 | UJ8-12 S | FAIL + WAIT proc., 3/5 | w toku u grafika (PRZEKAZANIE: korekta lampy/listwy) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 13 | UJ8-13 S | FAIL, 1/5 | w toku u grafika (PRZEKAZANIE: nowy wariant K2) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 14 | UJ8-14 S | WAIT proc., 1/5 | w toku u grafika (PRZEKAZANIE: natywny + maski; `72498e2`) | czekać na grafika | — | (u grafika) | uzupełnienie paczki u grafika | 0 |
| 15 | UJ8-15 S | FAIL, 1/5 | brak | decyzja DU-3 (orkiestrator): stolik maską poza Seedream albo reklasyfikacja „od nowa” | — | M09, K4 v3, VERA, MAREK; położenie stolika liczbami (G) | Flash (od nowa, jeśli DU-3 tak zdecyduje) | 0,108 |
| 16 | UJ8-15 K | BRAK OBRAZU, 0/5 | brak | po przyjęciu UJ8-15 S | UJ8-15 S | UJ8-15 S (przyjęta), M09, VERA, MAREK | Flash (od nowa z referencji) | 0,108 |
| 17 | UJ8-16 S | FAIL, 1/5 | brak | pilot SEEDREAM-G-REF-PODPIECIE (dry-run 0 USD), potem pilot 5.5, EVAL, FC, właściciel; dalej Flash | — | M09, K4 v3 / K2 v2 tylko z nadpisaniem blatu (ECHO-263), VERA, MAREK | 5.5 (pilot), potem Flash | 0,183 |
| 18 | UJ8-17 S | FAIL, 1/5 | brak | generacja od nowa po pilocie | — | M09, K2 v2 (dwa okna), VERA, MAREK, tablica_B v3 | Flash (od nowa) | 0,108 |
| 19 | UJ8-17 K | BRAK OBRAZU, 0/5 | brak | po przyjęciu UJ8-17 S | UJ8-17 S | UJ8-17 S (przyjęta), tablica_B v3, VERA, MAREK | Flash (od nowa z referencji) | 0,108 |
| 20 | UJ8-18 S | FAIL, 1/5 | brak | generacja od nowa po pilocie | — | M09, K4 v3, VERA, MAREK; stolik i blat liczbami (G) | Flash (od nowa) | 0,108 |
| 21 | UJ8-19 S | WSTRZYMANA, 0/5 | brak | czekać na przyjęcie UJ8-01 S (u grafika), potem generacja | UJ8-01 S, UJ8-02 S (stan B = koniec UJ8-02, brief blok 18) | UJ8-01 S (przyjęta, ten sam kadr K3), M09, tablica_B v3; bez postaci | Flash (od nowa z referencji) | 0,108 |
| 22 | UJ8-20 S | WAIT proc., 2/5 (v2 `fe58e79`) | **przyjęta przez grafika** (R3: EVAL + FC AutoBot wykonawcy, `1fad01a`; przekazanie `7831323`) | odbiór niezależny (ODBIOR-GRAFIK-5 lub kolejny); po CLEAR wpis do BRAMKA `ODBIORY` | — | `poprawki_paczka_02/UJ8-20_START_R3/` | odbiór | 0 |
| 23 | UJ8-21 S | FAIL, 2/5 | w toku u grafika (Obrona: REJ, `801b23d`, `12f4034`) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 24 | UJ8-22 S | PRZYJĘTA (BRAMKA), 1/5 | brak (przyjęta niezależnie, FC P01-b + eksport CLEAR) | nic — gotowa | — | — | — | 0 |
| 25 | UJ8-23 S | FAIL, 2/5 | w toku u grafika (Obrona: REJ, `801b23d`) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 26 | UJ8-23 K | OCENIONA DAWNIEJ (ODRZUCONA P01-b), 1/5 | w toku u grafika (PRZEKAZANIE: szkic Dota) | czekać na grafika | UJ8-23 S | (u grafika) | poprawka grafika | 0 |
| 27 | UJ8-24 S | OCENIONA DAWNIEJ (ODRZUCONA P01-b), 1/5 | brak (REJ K-010: WAIT zależności) | czekać na przyjęcie UJ8-23 K; decyzja DU-3 (maska krzesła albo od nowa) | UJ8-23 K, UJ8-23 S | UJ8-23 K (przyjęta), VERA, M10_mirrored, UJ8-22/-25 v2/-26/-30 | Flash (od nowa, jeśli DU-3) | 0,108 |
| 28 | UJ8-24 K | WSTRZYMANA, 0/5 | brak | po przyjęciu UJ8-24 S | UJ8-24 S | UJ8-24 S (przyjęta), VERA, M10_mirrored | Flash (od nowa z referencji) | 0,108 |
| 29 | UJ8-25 S | PRZYJĘTA (BRAMKA), 2/5 | brak (przyjęta niezależnie, FC GRAF-API-006) | nic — gotowa | — | — | — | 0 |
| 30 | UJ8-26 S | PRZYJĘTA (BRAMKA), 1/5 | brak (przyjęta niezależnie, FC P01-c + eksport CLEAR) | nic — gotowa | — | — | — | 0 |
| 31 | UJ8-27 S | FAIL, 2/5 | w toku u grafika (Obrona: REJ, `0db447f`) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 32 | UJ8-27 K | BRAK OBRAZU, 0/5 | brak | po przyjęciu UJ8-27 S; komplet 7 wejść mieści się w limicie 10 referencji Seedream (RESEARCH-010 w. 54) | UJ8-27 S | UJ8-27 S (przyjęta), AGA_A, AGA_B, VERA, M10_mirrored, UJ8-25 v2, UJ8-30 | Flash (od nowa z referencji) | 0,108 |
| 33 | UJ8-28 S | BRAK OBRAZU, 0/5 | brak (OD_ORK wymienia blok 27 jako „gotowy do generowania” dla grafika — potwierdzić przed startem) | czekać na przyjęcie UJ8-27 K (ciągłość), potem generacja | UJ8-27 K | UJ8-27 K (przyjęta), M10_mirrored, MAREK, AGA_A, AGA_B | Flash (od nowa z referencji) | 0,108 |
| 34 | UJ8-29 S | WSTRZYMANA, 1/5 | brak (REJ K-012: ON HOLD) | czekać na przyjęcie UJ8-24 S; nowa generacja (REJ K-012: nie edycja lokalna) | UJ8-24 S, UJ8-30 S | UJ8-30 (przyjęta; poza ręki Very), AGA_A, AGA_B, VERA, MAREK, M10_mirrored | Flash (od nowa z referencji) | 0,108 |
| 35 | UJ8-30 S | PRZYJĘTA (BRAMKA), 1/5 | brak (przyjęta niezależnie, FC P01-c + eksport CLEAR) | nic — gotowa | — | — | — | 0 |

## 3. Bilanse

**Stan wg inwentarza (35):** PRZYJĘTA 5 (UJ8-10, -22, -25, -26, -30); FAIL 17 (UJ8-01, -02, -03, -04, -05/06, -08, -09, -11, -12, -13, -15 S, -16, -17 S, -18, -21, -23 S, -27 S); WAIT procesowy 2 (UJ8-14, -20); WSTRZYMANA 3 (UJ8-19, -24 K, -29); OCENIONA DAWNIEJ 2 (UJ8-23 K, -24 S); BRAK OBRAZU 6 (UJ8-07 S, -07 K, -15 K, -17 K, -27 K, -28). Razem 5 + 17 + 2 + 3 + 2 + 6 = **35**.

**Stan u grafika (35):** przyjęta przez grafika **1** (UJ8-20 S R3); w toku u grafika **14** (UJ8-01, -02, -04, -05/06, -07 S, -09, -11, -12, -13, -14, -21, -23 S, -23 K, -27 S); brak **20**. Razem 1 + 14 + 20 = **35**.

**Plan (35):** gotowe 5; odbiór niezależny 1 (UJ8-20); czekać na grafika 14; nasza generacja 15 (UJ8-03, -07 K, -08, -15 S, -15 K, -16, -17 S, -17 K, -18, -19, -24 S, -24 K, -27 K, -28, -29). Razem **35**.

**Koszt:** 14 klatek Flash × 0,108 = 1,512; UJ8-16 = 0,075 (pilot 5.5) + 0,108 (Flash) = 0,183. **Łącznie 1,695 USD** (z opcją drugiego kadru pilota UJ8-08: 1,770 USD). Pozostały budżet 5,988 USD, więc mieści się; po planie zostaje ok. 4,29 USD.
**Wariant skrajny (jawna nadwyżka):** jeśli Flash nie da jakości i wszystkie 15 klatek pójdą w 5.5 (6 obrazów × 0,075): 6,750 USD, czyli **nadwyżka 0,762 USD** ponad 5,988. Wymagałby nowej zgody właściciela (ECHO-254 pkt 2, ECHO-257 „wracam do właściciela”).

## 4. Kolejność realizacji

1. **UJ8-20 S: odbiór niezależny** R3 (ODBIOR-GRAFIK-5 lub kolejny), po CLEAR wpis do BRAMKA `ODBIORY`. 0 USD.
2. **Konflikt pilota:** ECHO-269 zawęża pilot SEEDREAM-G-REF-PODPIECIE do UJ8-02 i UJ8-16, a UJ8-02 jest w toku u grafika. Orkiestrator decyduje: pilot tylko UJ8-16 albo UJ8-16 + UJ8-08 (wolna, „od nowa”, te same referencje). 0 USD.
3. **SEEDREAM-G-REF-PODPIECIE** (dry-run, test bramki referencji, EVAL, FC), potem commit orkiestratora zdejmujący bramkę ECHO-259. 0 USD.
4. **Pilot 5.5 UJ8-16** (0,075 USD; + opcja UJ8-08 0,075), osobny Evaluator na obraz, FC, pokazanie właścicielowi.
5. **Flash od nowa: UJ8-08, UJ8-17 S, UJ8-18** (bez zależności od klatek), każdy obraz osobny Evaluator, potem FC.
6. UJ8-17 K po przyjęciu UJ8-17 S.
7. Decyzje 0 USD: DU-3 (UJ8-15 S, UJ8-24 S) i temat SEEDREAM-UJ8-03-PRZEKLAD; potem UJ8-03, UJ8-15 S, UJ8-15 K.
8. Po klatkach grafika: UJ8-07 K (po UJ8-07 S), UJ8-19 (po UJ8-01 S), UJ8-27 K (po UJ8-27 S), UJ8-28 (po UJ8-27 K), UJ8-24 S (po UJ8-23 K), UJ8-24 K, UJ8-29 (po UJ8-24 S).

## 5. Rozbieżności (obie wartości, bez wyboru po cichu)

1. **UJ8-20 S:** inwentarz — WAIT procesowy, v2 `fe58e79`, 2/5; git — R3 (v3) z EVAL PASS i FC PASS wykonawcy, `1fad01a`, przekazana do Wideo `7831323`. Brak w BRAMKA `ODBIORY`, więc nie liczę jako PRZYJĘTA.
2. **UJ8-28:** macierz 5.0 — „Dołącza: —”; brief blok 27 („Ciągłość = koniec UJ8-27”) i PRZEKAZANIE pkt 3 — „po właściwym UJ8-27 KONIEC”. Plan przyjmuje zależność UJ8-27 K, bo odnosi się do ciągłości, nie do wejścia obrazowego.
3. **UJ8-28 i D2:** OD_ORK (w. „D2, klatki z małą Agą”) kieruje blok 27 do grafika jako gotowy; brak commitu ani wpisu „W toku”. Przed generacją potwierdzić, że grafik go nie robi.
4. **UJ8-07 S:** inwentarz — BRAK OBRAZU; git — przydział operatora grafika `7ce4c52`, BLOCK przed renderem `dbaab16`. Oba zgodne co do braku obrazu; plan traktuje klatkę jako „w toku u grafika”.
5. **UJ8-12 S:** STATUS C — „wstrzymana”; OD_ORK i PRZEKAZANIE — zwolniona, korekta w toku (zgodnie z inwentarzem, uw. 5).
6. **UJ8-19 S:** macierz 5.0 — zależy tylko od B1 i bloku 1; brief blok 18 — ciągłość „stan B = koniec UJ8-02”. Podaję oba ID.

## 6. Raport Operatora

STATUS: DONE
TEMAT: PLAN-sc7-KOMPLET, runda 1
GOAL: jeden plik planu dla 35 klatek UJ8-* ze stanem, stanem u grafika, następnym krokiem, zależnościami, wejściami, narzędziem, kosztem i kolejnością.
ZMIANY: nowy `docs/produkcja/grafika/PLAN_KOMPLET_sc7.md`. Bez innych plików, bez obrazów, bez płatnych wywołań.
TESTY: 35 wierszy; bilans inwentarza 5/17/2/3/2/6 = 35; stan u grafika 1/14/20 = 35; plan 5/1/14/15 = 35; zależności wskazują ID klatek; koszt 1,695 USD ≤ 5,988 USD (wariant skrajny 6,750 USD, nadwyżka 0,762 jawnie). `macierz_zaleznosci.py check`: DIFF RAZEM = 0; `skan_zestawu.py`: błąd 0.
BLOKADY: (1) konflikt pilota UJ8-02 (ECHO-269 wobec „w toku u grafika”) — decyzja orkiestratora; (2) bramka ECHO-259 nadal `None`; (3) DU-3 dla UJ8-15 S i UJ8-24 S; (4) SEEDREAM-UJ8-03-PRZEKLAD; (5) potwierdzenie, że UJ8-28 nie jest w kolejce grafika.
NASTĘPNY KROK: odbiór niezależny UJ8-20 R3, decyzja o składzie pilota, SEEDREAM-G-REF-PODPIECIE, pilot UJ8-16.
DEPLOY: nie dotyczy.
PUSH: NIE WYKONANO
