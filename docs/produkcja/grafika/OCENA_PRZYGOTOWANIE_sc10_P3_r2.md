# OCENA PRZYGOTOWANIE-sc10-P3 — runda 2 (commit c4a6916)

Evaluator (AutoBot, adwokat diabła), 2026-12-09. **Werdykt: PASS-WITH-NOTES.**

## Sprawdzone (własne polecenia)
- **Diff:** `git show --stat c4a6916` — 4 pliki z allowlisty (pozostałe pliki w 1ff8ae0..c4a6916 to cudze commity sc9). W karcie zmienione tylko nagłówek (bez `/tmp`), A0.4 pkt 4/5/10 i opis ściany E w sek. 1; akcja i dialog sek. 4 bez zmian.
- **F1:** własna macierz z treści promptów (włosy Very „light-blond hair with grey” → P3-D5; „navy” → P3-D6; „ELECTRIC stove” + „FOUR chairs” → P3-D2/D11; „dish towel” na stole → P3-D13; ramki → P3-D12; „SECOND door” → P3-D3; szpara/gabinet → P3-D4; blok 28 → P3-D14). Zgodna z nagłówkami WSZYSTKICH bloków (K1–K3, BV1–BV4, 1–45), sek. 6 briefu, karta A0.4 pkt 10, analiza sek. 4 (wiersze) i 8, instrukcja krok 5. Brak oznaczeń bez podstawy. Ścierka na blacie (K1, 5, 8, 9-start) to stan sprzed przeniesienia — poprawnie bez P3-D13. Kuchnia elektryczna = brief sc7-8 sek. 4.2 (wiersz 128).
- **F2:** „od razu” nie występuje. Zasada D1 BLOKADA / D2 czekać / reszta `_DOMYSLNY` spójna w 4 plikach; „tylko bloki 1–4” wprost: brief w. 8 i sek. 7, karta w. 129, analiza w. 36; instrukcja: „blocks 1–4 — usable now” (w. 53) + kroki 3–4 „Only after the owner writes…”.
- **F3:** 3 → zdejmuje jedną → 1 + 2 prostokąty identycznie (brief 4.4/6/BV1/BV2/bloki 27–45, karta A0.4 pkt 5, analiza pkt 9, instrukcja w. 88). Źródła istnieją: UJ11 PK8 w. 686, A05 w. 428 SL-UW-04.
- **F4:** scenariusz w. 107–112: „40, 29, 15 i 12 lat wcześniej”; sc5 = „WARSAW. 40 YEARS AGO” (w. 665), sc10 = „15 YEARS AGO” (w. 1472). Karta w. 1: „ok. 25 lat po przyjeździe”. Instrukcja w. 60 porównuje osoby z klatki sceny 5 z osobami sceny 10 („scene 5 → scene 10 = 25 years”), w. 152 to samo → 40 − 15 = **25 poprawne** (15 = odstęp od teraźniejszości, nie dotyczy tego zdania). Zgodne z wiekami 24→49, 30→55.
- **N1:** P3-D8…D10 opisane jako nieużywane (brief sek. 6, karta pkt 10, analiza sek. 8, instrukcja w. 92). **N2:** brak `/tmp`, `/home`, `/root`.
- 10 losowych URL = 200. Brak sekretów i identyfikatorów modeli asystenta w dodanych liniach.

## Uwagi (nie blokują)
- **U1:** słowo „gas” zostaje w promptach pozytywnych jako negacja: „no gas burners” (15 wierszy, K1–K2 i bloki 5–16) oraz K1 „instead of the gas burners”. Generatory słabo rozumieją negację — lepiej zostawić „gas burner, flame” tylko w negative prompt.
- **U2:** blok 12 (UJ11-11): garnek na podstawce w kadrze, ścierka (P3-D13, „obok garnka”) nie wymieniona ani wykluczona — ryzyko ciągłości; przy naprawie dopisać ścierkę albo „towel out of frame”.
