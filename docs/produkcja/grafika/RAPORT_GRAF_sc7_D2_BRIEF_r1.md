# Raport AutoBot — GRAF-sc7-D2-BRIEF, runda 1 (Operator)

**STATUS:** READY_FOR_EVAL
**DOMAIN:** grafika (brief E01 sc. 7–8, klatki D2 z małą Agą)
**TEMAT:** GRAF-sc7-D2-BRIEF r1 (wyzwalacz ECHO-246)
**GOAL:** bloki 23 koniec, 24, 26, 27, 28 dołączają wzorce A–D, opisują dziecko jako „young child” bez liczby lat i bez kokard; status „czeka na wzorzec małej Agi” znika z macierzy.

**ZMIANY** (każda z zapisem „było → jest” poza blokiem promptu):
1. Brief, bloki 23–28 (D2). W 6 promptach zdanie z liczbą lat zastąpiłem opisem „young child”. Opis pochodzi z obrazów A–D obejrzanych narzędziem Read: bob do brody, przedziałek lekko z boku, ciemnobrązowe oczy, sweter w kolorze przybrudzonego różu, spodnie łupkowoniebieskie, białe trampki, nic we włosach. W 6 negatywach dopisałem „hair bow, bows, ribbons, hair ribbon, hair clip…”. Prompt i negatyw startu bloku 23 (klatka bez Agi, z paczki 01) zostały bez zmian. Wzorce w polu „Dołącz”: 23 koniec A, B, C; 24 A, C, D; 26 A, B, D; 27 A, B; 28 A, B (zgodnie z REF §6, C dodane w 23 koniec, bo poza odpowiada widokowi C).
2. Statusy. Bloki 24, 26 i 27 mają teraz status „gotowy” (nie dołączają wcześniejszej klatki). Bloki 23 koniec i 28 mają status „WSTRZYMANY — czeka na: przyjęcie `E01_SC07_UJ8-24_start_v2.png`”: ten start jest W POPRAWIE (rejestr K-010), a paczka 01 §0.6/§4 wiąże z nim UJ8-29. Do „Dołącz” bloku 28 dodałem ten start. W polu „Plik wyniku” dopisałem `_start_v2` dla UJ8-25 i UJ8-29 (przebieg 2 z 5). Macierz w 4 miejscach odświeżyłem skryptem `gen`.
3. Inne miejsca. Karta postaci w §3 i wiersz D2 w §6 briefu. Punkt 5 instrukcji dla czatu. W paczce 01: §4 (zostały 2 wiersze), zdania o D2 w liniach 3, 42, 132 i 177, dopisek w §3.8, wiersze w §5/§6. W karcie P2 §2 wiersz Agi.

**TESTY:**
- S-MACIERZ: `macierz_zaleznosci.py check`: DIFF RAZEM = 0 (po `git pull`: 38 gotowych, 3 WSTRZYMANE).
- S-ZESTAW: `skan_zestawu.py`: polecenie (błąd) = 0.
- S-WIEK: skanowałem szeroko 5 plików: brief, instrukcję, paczkę 01, kartę P2 i REF. Wzorce: about N, N to N years, year/years old, lat, latk, N-lat, cyfry przy girl/child/Aga/dziewczynka/dziecko, (N–N), four/five/toddler/przedszkol, age/wiek. Każde trafienie przejrzałem ręcznie. Liczby lat dziecka w promptach i poleceniach: 0. Ślady „było” celowo nie powtarzają liczb. Pozostałe trafienia to okna ust, piksele i wiek dorosłych.
- ZIP: nie przebudowany. Paczka bierze tylko referencje `.jpg` z briefu, a etykiety bloków się nie zmieniły. Wzorce A–D (`.png`) czat pobiera z repozytorium według reguły prefiksu.

**BLOKADY:** brak. Uwaga: ECHO-190 w DECYZJE dotyczy ukłonu, nie kokard. Kokardy dopisałem na polecenie orkiestratora, a zakaz ukłonu („bowing”, „no bow”) zostaje.

**NASTĘPNY KROK:** Evaluator. Po przyjęciu UJ8-24 START v2 trzeba odblokować 23 koniec i 28 (nagłówki, potem `gen`).

**DEPLOY:** nie dotyczy.
**PUSH: NIE WYKONANO** (w chwili pisania raportu; commit i push następują po nim).
