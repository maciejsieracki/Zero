# FC KARTY-sc9-A03 (runda 1)

Final Control, 2026-12-10. Wytwór: `KARTY_UJEC_scena8.md` (dziś sc9) po 6ba2481. Od 6ba2481 do HEAD karta jest bez zmian.

## Werdykt: **PRZYJĘTA**

## AutoBot FC 1–7
1. **Zlecenie przed startem, GOAL bez zmian.** 315e7be jest przodkiem 6ba2481 (16:04 przed 16:05). GOAL w raporcie i w EVAL jest dosłowny.
2. **ID.** KARTY-sc9-A03 występuje w zleceniu, w śladzie „było”, w raporcie, w EVAL i w rejestrze (l. 167).
3. **EVAL na artefaktach.** Powtórzyłem grep „D-S9-1|UJ13-07|UJ13-09|WSTRZYM|ON HOLD”. „WSTRZYMANE” jest tylko w śladzie (l. 97). Status jest w l. 40 i 94–96 i zgadza się z ECHO-230 (DECYZJE l. 971–975). Wiek nie jest podany liczbą (ECHO-223). Pozostałe trafienia (69, 78, 111, 171, 371, 393–408, 421) dotyczą inscenizacji, kosztów i kontroli, nie statusu. Blokady D-S9-2…6 i Q-01…Q-07 zostały nietknięte.
4. **PwN nie ukrywa uwagi o GOAL.**
   - **Kryterium 2 i blok UJ13-09 bez dopisku: PRAWDA.** Allowlista ogranicza zmiany do „wpisów o D-S9-1 i o statusie” UJ13-07 i UJ13-09. Blok UJ13-09 (l. 297) nie ma żadnego wpisu o statusie, więc nic w nim nie przeczy warunkowi FA. A0.3 jest „nadrzędna wobec … sek. 0–7” (l. 48). Pkt 8 nazywa wprost „przed wideo UJ13-07 i UJ13-09”. Start UJ13-09 to „ten sam kontakt”, czyli obraz FA. Brief (l. 203) ustawia blok 9 jako ON HOLD, dziedziczony z bloku 7. Dopisek w bloku byłby zmianą poza allowlistą, więc jego brak nie łamie GOAL.
   - **Pliki spoza allowlisty to osobny temat, nie sprzeczność z GOAL.** `ANALIZA_gotowosci_scena9_Oslo_i_T7.md` l. 88 i 118 nadal ma „WSTRZYMANE do D-S9-1”. `DECYZJE_DO_WLASCICIELA_sc9-12.md` l. 35 nadal ma Q45 jako „BLOKADA”. GOAL obejmuje „wszystkie miejsca karty”, a te pliki leżą poza nią. Są już w kolejce jako DOKI-sc9-ECHO230 (348e96d).
5. **Licznik:** 1. To pierwsza runda, bez poprawek.
6. **Diff tylko z allowlisty.** `git diff --name-only 315e7be 6ba2481` daje dwa pliki: kartę i RAPORT r1. W karcie zmienił się tylko A0.3 pkt 8 (−2 i +5 linii, ze śladem „było”).
7. **Narzędzia.** `macierz_zaleznosci.py check` daje DIFF RAZEM = 0. `skan_zestawu.py` daje polecenie (błąd) 0.

## Najsłabszy element
Nagłówek pkt 8 twierdzi, że lista jest „ta sama … w analizie sek. 6”. Po tej zmianie to nieprawda, dopóki DOKI-sc9-ECHO230 nie zsynchronizuje analizy (l. 88 i 118). Do tego czasu czytelnik analizy zobaczy UJ13-07 i UJ13-09 jako wstrzymane. To dokument spoza tematu, a karta ma pierwszeństwo, ale DOKI-sc9-ECHO230 powinien zamknąć tę lukę przed pracą nad klatkami sc9.

Druga sprawa: warunek FA wiąże blok UJ13-09 tylko przez nadrzędność A0.3, nie ma go w samym bloku. Przy najbliższej edycji warto dodać tam odsyłacz (EVAL N2).

## Zakres r2
Nie dotyczy.
