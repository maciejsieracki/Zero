# Plan skompletowania klatek sceny 7 (UJ8-*, 35 klatek)

**Zlecenie:** `autobot/zlecenia/PLAN-sc7-KOMPLET.md` (runda 2, Operator; r1 = FAIL, `f10cf94`). **Wyzwalacz:** ECHO-269 (priorytet sceny 7).
**Stan na:** 2026-12-10, gałąź `claude/friendly-franklin-mn4e88` @ `b794610`. Plan nie generuje obrazów i nie wywołuje płatnych API.

## 0. Źródła i zasady planu

- **Stan klatki (kolumna „Stan wg inwentarza”):** `media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md` (35 wierszy UJ8-*), z aktualizacjami 18:15 i 19:10.
- **Stan u grafika (doprecyzowanie właściciela, przekazane przez koordynatora):** commity autora `maciejsieracki` w `media/grafika_wyniki/` i `media/grafika_brief/` (`git log --author=maciejsieracki -- media/grafika_wyniki/ media/grafika_brief/`) oraz sekcja „W toku — nie dublować” w `media/grafika_wyniki/E01_sc7_sc8/PRZEKAZANIE_DOT_SC7_SC8.md`. Wartości:
  - **przyjęta przez grafika** = własny EVAL + FC wykonawcy, commit podany;
  - **w toku u grafika** = klatka w sekcji „W toku” PRZEKAZANIE albo z dyspozycją Obrony lub przydziałem operatora w commicie grafika;
  - **w kolejce grafika** = klatka w tabeli A `INSTRUKCJA_DLA_CZATU.md` (w. 98–117, „gotowy”), w paczce 02 (`de4b822`, STATUS sek. D w. 145–152), w łańcuchu dyspozycji Obrony (REJ K-010) albo w POPRAWKI_PACZKA_01 jako robiona przez grafika; liczy się tak samo jak „w toku” i nasza generacja nie jest planowana, dopóki grafik pisemnie nie potwierdzi, że jej nie robi;
  - **przyjęta (lista grafika)** = 5 zdjęć grafika z ECHO-269: UJ8-10, -22, -25, -26, -30 (PRZEKAZANIE w. 9);
  - **brak** = żadnego z powyższych (tylko klatki WSTRZYMANE, zależne od klatek grafika).
  - **Rozbieżność źródeł (zapisana w wierszach):** tabela A i paczka 02 mówią „gotowy / bez nowej wersji”, PRZEKAZANIE (w. 13–26) nie ma tych klatek w „W toku”, a w. 5 i 28 przekazuje produkcję „pozostałych klatek” nowemu czatowi. Plan stosuje regułę zlecenia: nie dublować, zapisać obie wartości i prosić o potwierdzenie.
- **Reguła właściciela:** klatkom „przyjęta przez grafika”, „w toku u grafika” i „w kolejce grafika” plan NIE przydziela generacji ani poprawki z naszej strony. Następny krok: odpowiednio „odbiór niezależny (ODBIOR-GRAFIK-5 lub kolejny)” albo „czekać na grafika”.
- **Lista poprawek i klasyfikacja (od nowa / drobna):** sekcja G w `media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md` (GRAF-API-016, CLEAR r5) z „Wartościami ostatecznymi po r4/r5”.
- **Zależności klatek:** macierz 5.0 w `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md` (w. 145–209), sekcja G (łańcuch 23 → 24 → 29), PRZEKAZANIE („Kolejność”, pkt 3).
- **Przyjęte referencje:** M09 (`media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg`), widok_S (tylko skrzydło drzwi), VERA (`VERA_P2_35_glowny.jpg`), MAREK (`DABROWSKI_P2_41_glowny.jpg`, `_3_4_lewo`), AGA_A/AGA_B, M10_mirrored (pochodna M10_glowny), przyjęte klatki UJ8-10, -22, -25 v2, -26, -30; od ECHO-263 także K1 r2 v1, K2 v2 (nie jako wejście obrazowe przy widocznym blacie), K4 v3, tablica_B v3 (`media/referencje/miejsca/M09_UW_LABORATORIUM_*`).
- **Narzędzie (ECHO-257, ECHO-258, FC 712f243):** Seedream 5.5 dla nowych referencji i dla pilota trybu „od nowa” (ECHO-258 pkt 3); Flash dla klatek generowanych od nowa z przyjętych referencji; **nie Flash w trybie edycji wadliwego obrazu z postaciami** (FC 712f243). Edycje maską „0 px poza maską” (DU-3) nie idą do Seedream.
- **Bramka generacji:** stała ECHO-259 w generatorze G jest nadal `None`; zdejmuje ją osobny commit orkiestratora (DECYZJE, zamknięcie SEEDREAM-G). Żadna klatka poniżej nie ruszy przed tym commitem.

## 1. Model kosztu

- Ceny: Seedream 5.5 = 0,035 USD/obraz + 0,008 USD/referencję; Flash = 0,018 USD/obraz (ECHO-257).
- Budżet: 7,000 USD (ECHO-254), wydane 1,012 USD, **pozostało 5,988 USD**.
- Założenie na klatkę „nasza generacja”: 3 warianty w przebiegu ocenianym + 3 warianty w jednym przebiegu poprawkowym = 6 obrazów. Flash: 6 × 0,018 = **0,108 USD**.
- Pilot 5.5 (ECHO-258, jedno podejście na klatkę, U6): 1 obraz z n referencjami = 0,035 + n × 0,008; z 4 referencjami **0,067 USD**, z 5 referencjami 0,075 USD (wpisy pilota w `media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json`).
- Odbiór, decyzje i czekanie: 0 USD.

## 2. Tabela 35 klatek

Skróty: S = START, K = KONIEC; „—” = brak zależności od innej klatki.

| # | Klatka | Stan wg inwentarza (X/5) | Stan u grafika (dowód) | Następny krok | Zależności (ID klatek) | Wejścia / referencje | Narzędzie | Koszt USD |
|---|---|---|---|---|---|---|---|---:|
| 1 | UJ8-01 S | FAIL + WAIT proc., 3/5 | w toku u grafika (Obrona: REJ, `12f4034`) | czekać na grafika | — | (u grafika: §3.1 POPR01) | poprawka grafika | 0 |
| 2 | UJ8-02 S | FAIL, 2/5 | w toku u grafika (PRZEKAZANIE „W toku”) | czekać na grafika; wyjąć z pilota G (konflikt, sek. 4 pkt 1) | — | (u grafika) | poprawka grafika | 0 |
| 3 | UJ8-03 S | FAIL, 1/5 | w kolejce grafika (INSTRUKCJA tab. A w. 99 „gotowy”; STATUS D w. 145 „bez nowej wersji”, paczka 02 `de4b822`); PRZEKAZANIE w. 13–26 nie wymienia w „W toku”, w. 28 „nowy czat prowadzi pozostałe” — **obie wartości, do potwierdzenia pisemnego** | czekać na pisemne potwierdzenie grafika (robi / nie robi); generacji naszej nie planuję | — | (u grafika); jeśli zwrot: M09, K1 r2 v1, widok_S, VERA; temat SEEDREAM-UJ8-03-PRZEKLAD (1ae0e85) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 4 | UJ8-04 S | FAIL, 2/5 | w toku u grafika (Obrona: REJ, `0db447f`) | czekać na grafika | — | (u grafika: §3.2 POPR01) | poprawka grafika | 0 |
| 5 | UJ8-05/06 S | FAIL, 2/5 | w toku u grafika (PRZEKAZANIE, R6) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 6 | UJ8-07 S | BRAK OBRAZU, 0/5 | w toku u grafika (przydział `7ce4c52`, BLOCK przed renderem `dbaab16`) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 7 | UJ8-07 K | BRAK OBRAZU, 0/5 | w kolejce grafika (INSTRUKCJA tab. A w. 102 „6 koniec”, zależy od 6 start; UJ8-07 S przydział `7ce4c52`, BLOCK `dbaab16`) | czekać na grafika (po UJ8-07 S); generacji naszej nie planuję | UJ8-07 S | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 8 | UJ8-08 S | FAIL, 1/5 | w kolejce grafika (INSTRUKCJA tab. A w. 103 „gotowy”; STATUS D w. 146 „bez nowej wersji”, paczka 02 `de4b822`); PRZEKAZANIE w. 13–26 nie wymienia w „W toku”, w. 28 „nowy czat prowadzi pozostałe” — **obie wartości, do potwierdzenia pisemnego** | czekać na pisemne potwierdzenie grafika (robi / nie robi); generacji naszej nie planuję | — | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 9 | UJ8-09 S | FAIL, 1/5 | w toku u grafika (PRZEKAZANIE: korekta podłogi) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 10 | UJ8-10 S | PRZYJĘTA (BRAMKA), 1/5 | przyjęta (lista grafika: PRZEKAZANIE w. 9; FC GRAF-API-014 r3) | nic — gotowa | — | — | — | 0 |
| 11 | UJ8-11 S | FAIL + WAIT proc., 2/5 | w toku u grafika (PRZEKAZANIE: maska ust, K-52) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 12 | UJ8-12 S | FAIL + WAIT proc., 3/5 | w toku u grafika (PRZEKAZANIE: korekta lampy/listwy) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 13 | UJ8-13 S | FAIL, 1/5 | w toku u grafika (PRZEKAZANIE: nowy wariant K2) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 14 | UJ8-14 S | WAIT proc., 1/5 | w toku u grafika (PRZEKAZANIE: natywny + maski; `72498e2`) | czekać na grafika | — | (u grafika) | uzupełnienie paczki u grafika | 0 |
| 15 | UJ8-15 S | FAIL, 1/5 | w kolejce grafika (INSTRUKCJA tab. A w. 107 „gotowy”; STATUS D w. 149 „bez nowej wersji”, paczka 02 `de4b822`); PRZEKAZANIE w. 13–26 nie wymienia w „W toku”, w. 28 „nowy czat prowadzi pozostałe” — **obie wartości, do potwierdzenia pisemnego** | czekać na pisemne potwierdzenie grafika (robi / nie robi); generacji naszej nie planuję; DU-3 (stolik maską) rozstrzygać dopiero po zwrocie | — | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 16 | UJ8-15 K | BRAK OBRAZU, 0/5 | w kolejce grafika (INSTRUKCJA tab. A w. 108 „14 koniec”, zależy od 14 start) | czekać na grafika (po UJ8-15 S); generacji naszej nie planuję | UJ8-15 S | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 17 | UJ8-16 S | FAIL, 1/5 | w kolejce grafika (INSTRUKCJA tab. A w. 109 „gotowy”; STATUS D w. 150 „bez nowej wersji”, paczka 02 `de4b822`); PRZEKAZANIE w. 13–26 nie wymienia w „W toku”, w. 28 „nowy czat prowadzi pozostałe” — **obie wartości, do potwierdzenia pisemnego** | czekać na pisemne potwierdzenie grafika (robi / nie robi); generacji naszej nie planuję; **pilot UJ8-16 WSTRZYMANY** (sek. 4) | — | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 18 | UJ8-17 S | FAIL, 1/5 | w kolejce grafika (INSTRUKCJA tab. A w. 110 „gotowy”; STATUS D w. 151 „bez nowej wersji”, paczka 02 `de4b822`); PRZEKAZANIE w. 13–26 nie wymienia w „W toku”, w. 28 „nowy czat prowadzi pozostałe” — **obie wartości, do potwierdzenia pisemnego** | czekać na pisemne potwierdzenie grafika (robi / nie robi); generacji naszej nie planuję | — | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 19 | UJ8-17 K | BRAK OBRAZU, 0/5 | w kolejce grafika (INSTRUKCJA tab. A w. 111 „16 koniec”, zależy od 16 start) | czekać na grafika (po UJ8-17 S); generacji naszej nie planuję | UJ8-17 S | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 20 | UJ8-18 S | FAIL, 1/5 | w kolejce grafika (INSTRUKCJA tab. A w. 112 „gotowy”; STATUS D w. 152 „bez nowej wersji”, paczka 02 `de4b822`); PRZEKAZANIE w. 13–26 nie wymienia w „W toku”, w. 28 „nowy czat prowadzi pozostałe” — **obie wartości, do potwierdzenia pisemnego** | czekać na pisemne potwierdzenie grafika (robi / nie robi); generacji naszej nie planuję | — | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 21 | UJ8-19 S | WSTRZYMANA, 0/5 | brak u grafika; nasza, WSTRZYMANA | czekać na przyjęcie UJ8-01 S (u grafika), potem generacja | UJ8-01 S, UJ8-02 S (stan B = koniec UJ8-02, brief blok 18) | UJ8-01 S (przyjęta, ten sam kadr K3), M09, tablica_B v3; bez postaci | Flash (od nowa z referencji) | 0,108 (warunkowo) |
| 22 | UJ8-20 S | WAIT proc., 2/5 (v2 `fe58e79`) | **przyjęta przez grafika** (R3: EVAL + FC wykonawcy, `1fad01a`, przekazanie `7831323`); FC ODBIOR-GRAFIK-5 r1 `a9c44f8`: PRZYJĘTA, wpis do BRAMKA `ODBIORY` w toku (zlecenie BRAMKA-ODBIORY-UJ8-20-UJ9-17) | brak naszej generacji; czekać na wpis do BRAMKA `ODBIORY` | — | `poprawki_paczka_02/UJ8-20_START_R3/` | odbiór | 0 |
| 23 | UJ8-21 S | FAIL, 2/5 | w toku u grafika (Obrona: REJ, `801b23d`, `12f4034`) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 24 | UJ8-22 S | PRZYJĘTA (BRAMKA), 1/5 | przyjęta (lista grafika: PRZEKAZANIE w. 9; FC P01-b + eksport CLEAR) | nic — gotowa | — | — | — | 0 |
| 25 | UJ8-23 S | FAIL, 2/5 | w toku u grafika (Obrona: REJ, `801b23d`) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 26 | UJ8-23 K | OCENIONA DAWNIEJ (ODRZUCONA P01-b), 1/5 | w toku u grafika (PRZEKAZANIE: szkic Dota) | czekać na grafika | UJ8-23 S | (u grafika) | poprawka grafika | 0 |
| 27 | UJ8-24 S | OCENIONA DAWNIEJ (ODRZUCONA P01-b), 1/5 | w kolejce grafika (łańcuch dyspozycji grafika 23 S → 23 K → 24 S; REJ K-010 w. 164–175 i 283, `801b23d`: WAIT do UJ8-23 K; POPR01 §3.8, w. 166 „UJ8-24 v2”) | czekać na grafika (po UJ8-23 K); DU-3 po zwrocie; generacji naszej nie planuję | UJ8-23 K, UJ8-23 S | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 28 | UJ8-24 K | WSTRZYMANA, 0/5 | brak u grafika; nasza, WSTRZYMANA | po przyjęciu UJ8-24 S | UJ8-24 S | UJ8-24 S (przyjęta), VERA, M10_mirrored | Flash (od nowa z referencji) | 0,108 (warunkowo) |
| 29 | UJ8-25 S | PRZYJĘTA (BRAMKA), 2/5 | przyjęta (lista grafika: PRZEKAZANIE w. 9, `bad0bba`; FC GRAF-API-006) | nic — gotowa | — | — | — | 0 |
| 30 | UJ8-26 S | PRZYJĘTA (BRAMKA), 1/5 | przyjęta (lista grafika: PRZEKAZANIE w. 9; FC P01-c + eksport CLEAR) | nic — gotowa | — | — | — | 0 |
| 31 | UJ8-27 S | FAIL, 2/5 | w toku u grafika (Obrona: REJ, `0db447f`) | czekać na grafika | — | (u grafika) | poprawka grafika | 0 |
| 32 | UJ8-27 K | BRAK OBRAZU, 0/5 | w kolejce grafika (INSTRUKCJA tab. A w. 116 „26 koniec”, zależy od 26 start; UJ8-27 S `a2a15e7`) | czekać na grafika (po UJ8-27 S); generacji naszej nie planuję; komplet 7 wejść vs limit 10 referencji Seedream (RESEARCH-010 w. 54) do rozstrzygnięcia przez grafika | UJ8-27 S | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 33 | UJ8-28 S | BRAK OBRAZU, 0/5 | w kolejce grafika (POPRAWKI_PACZKA_01: UJ8-25, -27, -28 robi grafik wg tab. A; INSTRUKCJA tab. A w. 117 „gotowy”; UJ8-25 i UJ8-27 S już zrobione `bad0bba`, `a2a15e7`; OD_ORK: blok 27 „gotowy do generowania”) | czekać na grafika (po UJ8-27 K, ciągłość); generacji naszej nie planuję | UJ8-27 K | (u grafika) | w kolejce grafika (nasze: Flash tylko po zwrocie) | 0 |
| 34 | UJ8-29 S | WSTRZYMANA, 1/5 | brak u grafika; nasza, WSTRZYMANA (REJ K-012: ON HOLD) | czekać na przyjęcie UJ8-24 S; nowa generacja (REJ K-012: nie edycja lokalna) | UJ8-24 S, UJ8-30 S | UJ8-30 (przyjęta; poza ręki Very), AGA_A, AGA_B, VERA, MAREK, M10_mirrored | Flash (od nowa z referencji) | 0,108 (warunkowo) |
| 35 | UJ8-30 S | PRZYJĘTA (BRAMKA), 1/5 | przyjęta (lista grafika: PRZEKAZANIE w. 9; FC P01-c + eksport CLEAR) | nic — gotowa | — | — | — | 0 |

## 3. Bilanse

**Stan wg inwentarza (35):** PRZYJĘTA 5 (UJ8-10, -22, -25, -26, -30); FAIL 17; WAIT procesowy 2 (UJ8-14, -20); WSTRZYMANA 3 (UJ8-19, -24 K, -29); OCENIONA DAWNIEJ 2 (UJ8-23 K, -24 S); BRAK OBRAZU 6 (UJ8-07 S, -07 K, -15 K, -17 K, -27 K, -28). Razem 5 + 17 + 2 + 3 + 2 + 6 = **35**.

**Stan u grafika (35):** przyjęta przez grafika 1 (UJ8-20 S R3); przyjęta (lista grafika) 5 (UJ8-10, -22, -25, -26, -30); w kolejce / w toku 26 (wiersze 1–9, 11–20, 23, 25–27, 31–33, czyli UJ8-01, -02, -03, -04, -05/06, -07 S, -07 K, -08, -09, -11, -12, -13, -14, -15 S, -15 K, -16, -17 S, -17 K, -18, -21, -23 S, -23 K, -24 S, -27 S, -27 K, -28); brak 3 (UJ8-19 S, -24 K, -29 S, wszystkie WSTRZYMANE). Razem 1 + 5 + 26 + 3 = **35**.

**Plan (35):** u grafika (czekać) 26; przyjęte / gotowe 5; przyjęta przez grafika, wpis ODBIORY w toku 1; **nasza generacja planowana 0**; nasza WSTRZYMANA warunkowo 3. Razem 26 + 5 + 1 + 0 + 3 = **35**. (r1: 15 naszych generacji; r2: 0.)

**Koszt planowany teraz:** 0 USD (brak naszej generacji; pilot wstrzymany). **Koszt warunkowy:** (a) 3 klatki WSTRZYMANE po spełnieniu zależności: 3 × 0,108 = 0,324 USD; (b) jeśli grafik pisemnie zwróci 12 klatek (UJ8-03, -07 K, -08, -15 S, -15 K, -16, -17 S, -17 K, -18, -24 S, -27 K, -28): 11 × 0,108 + UJ8-16 (pilot 4 ref. 0,067 + Flash 0,108 = 0,175) = 1,363 USD. Maksimum (a) + (b) = **1,687 USD** (z opcją drugiego kadru pilota 0,067: 1,754) przy budżecie 5,988 USD; zostaje ok. 4,30 USD.
**Wariant skrajny (jawna nadwyżka):** jeśli grafik zwróci wszystkie 12, Flash nie da jakości i 15 klatek pójdzie w 5.5 (6 obrazów × 0,075 przy 5 ref.): 6,750 USD, **nadwyżka 0,762 USD** ponad 5,988; wymaga nowej zgody właściciela (ECHO-254 pkt 2, ECHO-257).

## 4. Kolejność realizacji

1. **Pisemne potwierdzenie grafika**, które klatki z kolejki robi (UJ8-03, -07 K, -08, -15, -16, -17, -18, -24 S, -27 K, -28). Do tego czasu nasza generacja = 0 USD.
2. **UJ8-20 S:** czekać na wpis do BRAMKA `ODBIORY` (FC `a9c44f8` PRZYJĘTA). 0 USD.
3. **SEEDREAM-G-REF-PODPIECIE** (dry-run bramki referencji, 0 USD, EVAL, FC); commit orkiestratora zdejmujący bramkę ECHO-259 (stała nadal `None`).
4. **Pilot 5.5: WSTRZYMANY do potwierdzenia, że grafik nie robi UJ8-16** (UJ8-16 jest w tabeli A w. 109 i w STATUS D w. 150; UJ8-02 też u grafika). Żadna klatka nie jest dziś w pełni po naszej stronie. Propozycja: pilot na UJ8-19 S (bez postaci; referencje UJ8-01 S, M09, tablica_B v3 = 3 ref., 0,035 + 3 × 0,008 = 0,059 USD) po przyjęciu UJ8-01 S, albo na UJ8-16 (4 ref., 0,067 USD) po zwrocie od grafika. Wybór: orkiestrator.
5. Po odpowiedzi grafika: klatki zwrócone wg zależności (UJ8-08, -17 S, -18 bez zależności; UJ8-07 K, -15 K, -17 K, -27 K, -28 po swoich START; UJ8-03, -15 S po DU-3 i SEEDREAM-UJ8-03-PRZEKLAD).
6. Klatki WSTRZYMANE: UJ8-19 S (po UJ8-01 S), UJ8-24 K i UJ8-29 S (po UJ8-24 S).

## 5. Rozbieżności (obie wartości, bez wyboru po cichu)

1. **UJ8-20 S:** inwentarz — WAIT procesowy, v2 `fe58e79`, 2/5; git — R3 (v3), EVAL i FC PASS, `1fad01a`, przekazana `7831323`, FC ODBIOR-GRAFIK-5 `a9c44f8` PRZYJĘTA; wpis do BRAMKA `ODBIORY` jeszcze nie ma, więc nie liczę jako PRZYJĘTA w sensie bramki.
2. **UJ8-28:** macierz 5.0 — „Dołącza: —”; brief blok 27 i PRZEKAZANIE w. 32 — „po właściwym UJ8-27 KONIEC”. Zależność UJ8-27 K dotyczy ciągłości. POPRAWKI_PACZKA_01 i tabela A (w. 117) — robi grafik.
3. **UJ8-03, -08, -15, -16, -17, -18 (paczka 02):** tabela A „gotowy” i STATUS D „bez nowej wersji” (w. 145–152) vs PRZEKAZANIE bez „W toku” (w. 13–26). Obie wartości; potwierdzenie grafika przed jakąkolwiek generacją.
4. **UJ8-07 S:** inwentarz — BRAK OBRAZU; git — przydział `7ce4c52`, BLOCK `dbaab16`. Traktuję jako w kolejce grafika.
5. **UJ8-12 S:** STATUS C — „wstrzymana”; OD_ORK i PRZEKAZANIE — zwolniona, korekta w toku (zgodnie z inwentarzem, uw. 5).
6. **UJ8-19 S:** macierz 5.0 — zależy tylko od B1 i bloku 1; brief blok 18 — „stan B = koniec UJ8-02”. Oba ID.
7. **UJ8-24 S → UJ8-23 K / S:** macierz 5.0 — „—” (brak zależności); REJ K-010 (w. 164–175, 283), dyspozycja grafika 23 S → 23 K → 24 S i POPR01 §3.8 (w. 166) — START UJ8-24 czeka na przyjęcie UJ8-23 KONIEC i START. Plan przyjmuje zależność z git; macierz wymaga poprawki (poza zakresem tej rundy).
8. **5 zdjęć grafika:** inwentarz — PRZYJĘTA (BRAMKA); PRZEKAZANIE w. 9 — to samo (UJ8-10, -22, -26, -30 + UJ8-25 v2). Zgodne; w planie „przyjęta (lista grafika)”.

## 6. Raport Operatora

STATUS: DONE
TEMAT: PLAN-sc7-KOMPLET, runda 2
GOAL: poprawić plan 35 klatek wg EVAL r1 (FAIL): klatki z kolejki grafika nie są przydzielane nam.
ZMIANY: tylko `docs/produkcja/grafika/PLAN_KOMPLET_sc7.md`. Wiersze 3, 7, 8, 15–20, 27, 32, 33: „w kolejce grafika”, obie wartości z numerami wierszy, koszt 0. Wiersze 10, 24, 29, 30, 35: „przyjęta (lista grafika)”. Dopisana zależność UJ8-24 S → UJ8-23 K/S (sek. 5, p. 7). Pilot UJ8-16 WSTRZYMANY, propozycja pilota na UJ8-19 S. Wiersz 22 uzupełniony o FC `a9c44f8`.
BILANS: u grafika 26 w kolejce + 1 przyjęta + 5 przyjętych z listy; nasza generacja 0 (WSTRZYMANE warunkowo 3); gotowe 5; razem 35.
KOSZT: planowany 0 USD; warunkowo maks. 1,687 USD z 5,988 USD (pilot 4 ref. 0,067); wariant skrajny 6,750 USD, nadwyżka 0,762 USD.
TESTY: 35 wierszy; sumy 35; zależności wskazują ID klatek; `macierz_zaleznosci.py check` DIFF RAZEM = 0; `skan_zestawu.py` błąd 0; bez płatnych wywołań.
BLOKADY: potwierdzenie grafika; bramka ECHO-259 `None`; DU-3; SEEDREAM-UJ8-03-PRZEKLAD.
NASTĘPNY KROK: pisemne potwierdzenie grafika, wpis ODBIORY UJ8-20, SEEDREAM-G-REF-PODPIECIE (dry-run).
PUSH: NIE WYKONANO
