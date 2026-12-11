# KOSZT SC8 (klatki UJ9-*), stan rejestru 2026-12-11

Źródło: REJESTR_WYDATKOW_SEEDREAM.json (wpisy UJ9-*), kwoty w USD.

**Suma sceny 8: 1,710 USD, 29 wywołań płatnych.**

klatka|rundy|wywołania|koszt
---|---|---|---
01S|pilot+r2|3|0,152
02S|r1-r2|2|0,102
03S|r1|1|0,059
03K|r1-r2|2|0,118
04S|r1|1|0,059
05S|r1|1|0,059
06S|r1-r2|2|0,126
07S|r1-r2|2|0,134
08S|r1-r3|3|0,209
08K|r1-r2|2|0,118
09S|r1|1|0,059
10S|r1|1|0,059
11-12S|r1|1|0,051
13S|r1-r2|2|0,118
14S|r1|1|0,067
14K|r1-r2|2|0,102
16S|r1-r2|2|0,118

Wg rund: r1 0,952 (16 wywołań); r2 0,614 (10); r3 0,059 (1, tylko 08S); pilot 0,085 (2 wywołania: 01S w wersji pełnej 0,067 i tańszej Flash 0,018).

Retusze lokalne: 0 USD, bez wpisów w rejestrze: 07S r2, 08S r3 (v1, v2), 09S r1 (v1, v2).

**Suma całego rejestru: 12,244 USD (217 wpisów).** W tym sc. 7 (UJ8): 3,779 (63 wywołania); sc. 8 (UJ9): 1,710 (29); razem 5,489. Poza zakresem sc7/sc8: 6,755 (UJ10, UJ11, UJ13 i wpisy bez prefiksu klatki).

**Rozbieżności (bez naprawiania):**
1. UJ9-01S: LICZNIK_RUND_P0.json podaje 2 rundy, a rejestr ma 3 wpisy płatne (pilot pełny, pilot Flash, r2). Wpisu r1 brak; pilot wygląda na zastępujący r1, więc licznik liczy go jako jedną rundę, a rejestr jako dwa wywołania.
2. KOSZT_SC7.md podaje UJ9-* = 1,533 USD (26 wywołań) i rejestr 12,067 USD. Stan wtedy był niepełny; teraz 1,710 (29) i 12,244, różnica 0,177 to 3 późniejsze wywołania.
3. Pozostałe liczniki (poza 01S) zgadzają się z najwyższą rundą w rejestrze.

Limit 7 USD wyłączony (ECHO-280). Błędy: wszystkie wpisy UJ9 mają status ok; ewentualne wywołania nieudane (0 USD w kodzie) nie są widoczne.
