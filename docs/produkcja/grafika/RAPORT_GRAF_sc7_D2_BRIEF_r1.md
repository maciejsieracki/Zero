# Raport AutoBot — GRAF-sc7-D2-BRIEF, runda 1 (Operator)

**STATUS:** READY_FOR_EVAL
**DOMAIN:** grafika (brief E01 sc. 7–8, klatki D2 z małą Agą)
**TEMAT:** GRAF-sc7-D2-BRIEF r1 (wyzwalacz ECHO-246)
**GOAL:** bloki 23 koniec, 24, 26, 27, 28 dołączają wzorce A–D, opisują dziecko jako „young child” bez liczby lat i bez kokard; status „czeka na wzorzec małej Agi” znika z macierzy.

**ZMIANY** (każda z zapisem „było → jest” poza blokiem promptu):
1. Brief, bloki 23–28 (D2). W 6 promptach zdanie z liczbą lat zastąpiłem opisem „young child”. Opis z obrazów A–D (Read): bob do brody, przedziałek lekko z boku, ciemnobrązowe oczy, sweter w kolorze przybrudzonego różu, spodnie łupkowoniebieskie, białe trampki, nic we włosach. W 6 negatywach dopisałem „hair bow, bows, ribbons, hair ribbon, hair clip…”. Prompt i negatyw startu bloku 23 (bez Agi) bez zmian. Wzorce w polu „Dołącz”: 23 koniec A, B, C; 24 A, C, D; 26 A, B, D; 27 A, B; 28 A, B (wg REF §6; C w 23 koniec, bo poza = widok C).
2. Statusy. Bloki 24, 26 i 27 mają teraz status „gotowy” (nie dołączają wcześniejszej klatki). Bloki 23 koniec i 28 mają status „WSTRZYMANY — czeka na: przyjęcie `E01_SC07_UJ8-24_start_v2.png`”: ten start jest W POPRAWIE (rejestr K-010), a paczka 01 §0.6/§4 wiąże z nim UJ8-29. Do „Dołącz” bloku 28 dodałem ten start. W polu „Plik wyniku” dopisałem `_start_v2` dla UJ8-25 i UJ8-29 (przebieg 2 z 5). Macierz w 4 miejscach odświeżyłem skryptem `gen`.
3. Brief §3 i §6 (D2), instrukcja pkt 5, paczka 01 §4 (2 wiersze) i zdania o D2, karta P2 §2 (wiersz Agi).

**TESTY:**
- S-MACIERZ: `macierz_zaleznosci.py check`: DIFF RAZEM = 0 (po `git pull`: 38 gotowych, 3 WSTRZYMANE).
- S-ZESTAW: `skan_zestawu.py`: polecenie (błąd) = 0.
- S-WIEK: szeroki skan 5 plików (brief, instrukcja, paczka 01, karta P2, REF; 13 wzorców: about N, N to N years, year-old, lat, latk, cyfry przy girl/child/Aga/dziecko, (N–N), four/five, age/wiek). Wszystkie trafienia przejrzałem ręcznie. Liczby lat dziecka w promptach i poleceniach: 0; ślady „było” nie powtarzają liczb.
- ZIP: nie przebudowany (paczka bierze tylko `.jpg` z briefu; etykiety bloków bez zmian). A–D (`.png`) czat pobiera z repo.

**BLOKADY:** brak. Uwaga: ECHO-190 w DECYZJE dotyczy ukłonu, nie kokard. Kokardy dopisałem na polecenie orkiestratora, a zakaz ukłonu („bowing”, „no bow”) zostaje.

**NASTĘPNY KROK:** Evaluator. Po przyjęciu UJ8-24 START v2 trzeba odblokować 23 koniec i 28 (nagłówki, potem `gen`).

**DEPLOY:** nie dotyczy.
**PUSH: NIE WYKONANO** (w chwili pisania raportu; commit i push następują po nim).
