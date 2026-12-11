# EVAL r2 skilla zero-budowanie-scenariuszy (02b4398, ECHO-314)

**Werdykt: PASS.**

## Uwagi rundy 1
1. Numeracja §0-§11 bez luk (sprawdzone).
2. A-21: AUDYT_PELNE_AUDIO_sc7_sc8_runda1.md l. 63 "Mowa - tlo ok. 40 LU - OK (A-21 >= 27)". Zgodne.
3. ECHO-314: w §0; wpis w DECYZJE.md istnieje.
4. Przyklad UJ3-12: KARTY_UJEC_P1.md i E01_czasy_realne.json (P1-008, Vera "Dziekuje.", mowa netto 1,26 s, okno 1,50-2,76) zgodne; fabula bez zmian.
5. TEST-001: media/test_scena1/wynik istnieje (3 pliki).

## Wyrywkowo
- Mowa -20,5 LUFS (ECHO-199), muzyka -18,8/-23,2 (POMIAR), prog -35 dBFS/10 ms: zgodne.
- INSTRUKCJA §17 (lancuch klatek), §20, §8-9: sekcje istnieja.
- G2/G3 w WYBORY_TRWALE, BG-503/522/527: istnieja.
- 650/400 slow, generate_audio domyslnie false, 4-30 s: spojne z zero-budowanie-filmow i zero-weryfikacja-zdjec.

## Formalne
1188 slow (wc -w, <=1200). Brak sekretow i identyfikatorow modeli. Wszystkie wskazane pliki istnieja. Brak sprzecznosci miedzy skillami.

Uwaga kosmetyczna: ECHO-306/307 nie maja wlasnych wpisow w DECYZJE.md (zrodlo: WYTYCZNE/WYBORY_TRWALE); nieblokujace.
