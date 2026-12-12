# FC: ściany kuchni sc7, etap 0D (rzut v5)

**Werdykt: ZWROT** do operatora. Etap 0D nie jest gotowy do płatnej generacji. Pliku zgody nie zakładać. Limit 1,00 USD z ECHO-382 już jest, brakuje odbioru etapu.

## Potwierdzone
- Dry-run v5 powtórzony: zgoda BRAK, 0,279 USD na rundę, maks. 0,837 USD. DIFF RAZEM = 0, skan: kod 0.
- Lodówka, stół z trzema krzesłami i krzesełko są w rzucie i promptach (ECHO-380/383).

## Powody zwrotu (sprawdzone samodzielnie, EVAL 0D FAIL się potwierdza)
1. **R2 (300, 655):** promienie na front kredensu (x 510–590, y 222) przechodzą przez tylne krzesło (472–508, 307–343) na ok. 94% szerokości. Krzesło zasłania wysokość do ok. 0,7 m, czyli dolne drzwiczki. To przeczy ECHO-383 i promptowi W2 („doors clearly visible”).
2. Prompt W1 jest sprzeczny: kredens „in the corner”, a obok „no corner cabinet” (także w neg).
3. `docs/produkcja/wideo/KARTY_UJEC_P2.md` w linii 216 nadal podaje 0,6 m i rzut v2, a rzut v5 ma 1,0 m.

## Do zrobienia
Przestawić krzesło. Dodać kontrolę zasłaniania kredensu i krzesełka. Usunąć sprzeczność w W1. Poprawić linię 216. Potem ponowny EVAL i FC.
