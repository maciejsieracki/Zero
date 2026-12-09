# FC GRAF-sc10-KUCHNIA-ECHO229, runda r4 (ECHO-238)

**Werdykt: PRZYJĘTA**

FC r4 bez wcześniejszego udziału. Odniesienie: wytwór (brief sc10, karta P3 A0.6, `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc10.md`), stan fa1a2b7.

| # | Sprawdzenie | Dowód (własny) | Wynik |
|---|---|---|---|
| 1 | Proces | ECHO-238 (021d89b, 22:25) przed r4 (3a75fa3, 22:27); r4 zmienia tylko brief: WKLEJ NAJPIERW (a), sek. 13 (b); ID stałe, licznik 3+1 | OK |
| 2 | Wiek liczbą dla modelu | 69 bloków kodu (WKLEJ + 34 prompty + 34 negative). Wyrażenie: `at\s+\d{1,2}` \| `\d{1,2}\s*-?\s*(year|yr)s?` \| `aged?\s+\d` \| `\(\s*\d{1,2}\s*\)` \| imię/rola + ≤25 znaków + liczba \| liczba + imię \| `teens…sixties`. Trafienia 37 = 35× „about 15 years ago” (epoka) + 2 fałszywe („3/4 view”, „3 m behind”). Wiek = **0**. Instrukcja (bez URL): 3 trafienia, numery scen/bloków; wiek = 0 | OK |
| 3 | Co trafia do modelu | prompty = angielskie bloki; polskie „ok. 49/55/27/35” (brief sek. 1.3, 4; A0.6 pkt 7) poza zakresem ECHO-238; sek. 13 zgodna z wytworem | OK |
| 4a | Macierz | 4 miejsca × 52 wiersze, diff = 0; dziedziczenie: 0 naruszeń | OK |
| 4b | 9 decyzji bez ECHO | `_DOMYSLNY` (brief sek. 2, 10; instrukcja krok 5) lub ON HOLD | OK |
| 4c | ON HOLD | sek. 9: 0 promptów | OK |
| 4d | Pozytywne bez negacji | 34 prompty, `no|not|never|without|n't|avoid` = 0 | OK |
| 4e | URL | 45 unikalnych, `curl -sI` = 45× 200 | OK |
| 4f | Bramka | NIE przy BG-01, 02, 04, 06 | OK |
| 5 | Ciągłość z sc7 | M10 odbity i UJ8-22/-26/-30: kuchenka z czajnikiem LEWA, pokrętła na tylnym panelu, lodówka z uchwytem z prawej, makatka, obrazek, przejście, kredens, okno ze zlewem PRAWA, 3 krzesła — zgodne z A0.6 pkt 3 i promptem K1; krzesełko dziecięce usunięte | OK |
| 6 | Granice | mała Aga bez liczby; ukłony tylko w negative; brak sekretów; „claude” tylko w nazwie gałęzi; przyjęte pliki nienaruszone | OK |

**Najsłabszy element:** instrukcja nie mówi wprost „do modelu wklejaj wyłącznie bloki kodu”, a każe przeczytać cały brief z polskim „ok. 49/55/27” i nazwami plików z liczbami (`VERA_P1_24_*`, `AGA_dzis34_*`). Poza zakresem ECHO-238, więc bez odrzucenia; kandydat na osobny temat (jedno zdanie w kroku 2). Drobiazg: BG-06 nadal mówi „runda 1”.
