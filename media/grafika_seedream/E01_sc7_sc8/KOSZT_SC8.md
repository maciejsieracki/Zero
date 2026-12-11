# KOSZT SC8 (klatki UJ9-*), stan rejestru 2026-12-11 po ECHO-302/303

Źródło: REJESTR_WYDATKOW_SEEDREAM.json (wpisy UJ9-*), kwoty w USD; sumy policzone skryptem z rejestru.

**Suma sceny 8: 2,053 USD, 34 wywołania płatne** (było 1,710 / 29 przed rundami po audycie).

klatka|rundy|wywołania|koszt
---|---|---|---
01S|pilot+r2+r3|4|0,227
02S|r1-r3|3|0,161
03S|r1|1|0,059
03K|r1-r2|2|0,118
04S|r1-r2|2|0,126
05S|r1|1|0,059
06S|r1-r3|3|0,201
07S|r1-r2|2|0,134
08S|r1-r3|3|0,209
08K|r1-r2|2|0,118
09S|r1|1|0,059
10S|r1|1|0,059
11-12S|r1|1|0,051
13S|r1-r3|3|0,185
14S|r1|1|0,067
14K|r1-r2|2|0,102
16S|r1-r2|2|0,118

Klatki UJ9-15 i UJ9-17 pochodzą ze starszego potoku i nie mają wpisów w tym rejestrze.

## Rundy po audycie (ECHO-297/302/303)
- RAPORT_SC8_RUNDA_P1.md: 4 wywołania (01S r3 0,075; 02S r3 0,059; 06S r3 0,075; 13S r3 0,067) = **0,276 USD**.
- RAPORT_POPRAWA_SC8_G2.md: UJ9-04S r2 = **0,067 USD**; UJ9-09S v3 retusz lokalny 0 USD.
- Płatne po audycie razem: **0,343 USD** (5 wywołań). Retusze lokalne po audycie (03S, 14S, 14K, 09S v3): 0 USD, bez wpisów w rejestrze.
- Wyniki: przyjęte 01S, 02S, 06S, 04S; 13S r3 odrzucona (FAIL), obowiązuje r2, więc 0,067 USD poszło bez efektu.

Wg rund (przed audytem): r1 0,952 (16); r2 0,614 (10); r3 0,059 (1, 08S); pilot 0,085 (2). Rundy po audycie: 0,343 (5).

Retusze lokalne wcześniejsze: 0 USD: 07S r2, 08S r3 (v1, v2), 09S r1 (v1, v2).

**Suma całego rejestru: 13,225 USD (236 wpisów).** W tym sc. 7 (UJ8): 4,060 (70); sc. 8 (UJ9): 2,053 (34); razem 6,113. Poza sc. 7/8: 7,112 (UJ10, UJ11, UJ13, wpisy bez prefiksu klatki).

**Rozbieżność (bez naprawiania):** UJ9-01S: licznik 3/3, rejestr 4 wpisy, bo jeden to pilot Flash (ECHO-294: pilot nie liczy się do rund). Liczniki 01S, 02S, 06S, 13S = 3/3 (wyczerpane).

Limit 7 USD wyłączony (ECHO-280). Wszystkie wpisy UJ9 mają status ok.
