# EVAL — DOKI-sc9-12-KOSMETYKA-2, runda 1

**Oceniany commit:** d75c0c9. **Werdykt: PASS-WITH-NOTES.**

## Sprawdzenia (własne polecenia)
1. **Zakres diffu.** `git show d75c0c9`: zmiany tylko w l. 3, wierszach Q38/Q39/Q50/Q69 tabeli, nagłówku sek. 2, sekcjach Q38/Q39 oraz kosztach Q50, Q69 i UJ11-36. Litery, warianty, kwoty i pytania Q47+ bez zmian; nic nie usunięto poza „, po ECHO-221” i odesłaniami do blokady Q43. Każda zmiana ma ślad „[popr. …]”. OK.
2. **ODCZYT Q38.** Skrypt: tekst DEC l. 913 (po „ODCZYT ORKIESTRATORA: ”) + l. 914 sklejone spacją jest podciągiem pliku: True. OK.
3. **Numery DEC.** l. 999: „KARTY-sc8-D6B przyjęta przez FC” — OK. l. 1271: ECHO-246, wzorce A–D zatwierdzone — OK. l. 1275: klatki D2 sc7 odblokowane do przygotowania — OK. l. 962–963: BV1–BV4 do akceptacji, klatki gabinetu czekają — OK. Grep „BV1”, „BV4”, „gabinet” w DECYZJE.md, REJESTR_TEMATOW.md, STATUS_WERYFIKACJI_2026-12-10.md i media/*.md: brak wpisu o akceptacji BV1–BV4; INSTRUKCJA_DLA_CZATU_sc10.md nadal „WZORZEC DO AKCEPTACJI” / „ON HOLD”. Stan „czekają” jest prawdziwy.
4. **„w BLOKADZIE Q43”**: grep = 0. Nowe zdania przy Q50, Q69, UJ11-36 są prawdziwe (UJ11-36 = blok 37, BV4, ON HOLD).
5. **Nagłówek sek. 2**: sekcja zawiera tylko Q43, Q44, Q45, Q38, Q39, Q40, Q46, wszystkie rozstrzygnięte. Nagłówek prawdziwy. l. 3 poprawna.
6. **Kontrole:** macierz DIFF RAZEM = 0; skan polecenie (błąd) 0.
7. **GOAL w raporcie** zgadza się z pkt 1–5 zlecenia.

## Uwagi (nie blokują)
- **N1.** Późniejsza nota DEC l. 1338 (zamknięcie GRAF-sc7-D2-BRIEF) zawęża l. 1275: sygnał D2 obejmuje tylko UJ8-25, -27, -28; UJ8-24 KONIEC i UJ8-29 czekają na przyjęcie UJ8-24 START v2 (też l. 1330). Dopiski przy Q38 („klatki D2 … odblokowane”) są prawdziwe względem l. 1275, który wskazało zlecenie, ale nieaktualne w szczegółach. Przy następnej synchronizacji dopisać „z zastrzeżeniem DEC l. 1338”.
- **N2.** W wierszu tabeli Q38 „wzorce A–D zatwierdzone” przypisano do l. 1275; to fakt z l. 1271. W sekcji Q38 przypis jest poprawny.
- **N3.** l. 6 i l. 18 (legenda „BLOKADA”) oraz l. 29 zostają; poza zakresem GOAL.
