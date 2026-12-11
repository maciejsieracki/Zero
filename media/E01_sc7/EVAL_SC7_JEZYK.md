# EVAL SC7 JEZYK (ECHO-318) - werdykt: PWN

Evaluator niezalezny; diff z kopiami `*_jezyk`, 0 USD, bez --generuj.

1. Slad "norwesk/napisy": w kartach P2, UJ08, planie sc. 7 i scenariuszu (sc. kuchni) czysto; zostaly tylko adnotacje "bylo". Zostaly nieaktualne wpisy w `docs/produkcja/audio/E01_elevenlabs_instrukcja.md`: w. 423 (P2-015..017 jako norweskie), RG-02 (714), RG-05 (717), w. 788.
2. Diff: tylko zamierzone zmiany (karty, plan, UJ08, DECYZJE, scenariusz L1570-1573, spec, komentarz w .py). Dialogi nietkniete.
3. Okna ust: UJ8-25 1,51-5,15; UJ8-26 1,31-3,54; UJ8-27 1,51-4,17. Przeliczone z osi v6 i ffprobe (015 3,63 s; 016 2,35 s; 017 2,85 s): zgodne, mieszcza sie w klipach, nie zmieniane.
4. Spec: 29 klipow; UJ8-09 zablokowane; UJ8-25/26 gotowe; UJ8-27 tylko brak odbioru klatek (bez blokady karty). Ale spec nieaktualny wobec rozszerzonej bramki (ODBIORY ma 27 start i koniec).
5. `zbuduj_spec_sc7.py` = BLAD. Przyczyna: `status_fail()` (w. 360-363) bierze z STATUS_WERYFIKACJI_2026-12-10.md sek. D wiersze `UJ8-nn | 1/5 FAIL` (03, 08, 09, 13, 15, 16, 17, 18) tylko po ID. Po eb01ebd ODBIORY ma przyjete nowsze wersje (r2/r3, SHA zgodne z plikami), wiec kontrola zglasza FAIL. Zla suma SHA tu nie wystepuje; to stare wiersze FAIL, nie blad plikow. Na eb01ebd~1 skrypt przechodzi (gotowe 4). Naprawa: porownywac plik/SHA klatki, nie samo ID, albo oznaczyc wiersze jako zastapione. Skrypt przed fixem nie regeneruje spec.
6. macierz check: DIFF RAZEM = 0; skan_zestawu: kod 0; test bramki 22 OK.

Do naprawy: pkt 5, pkt 1 (ElevenLabs), regeneracja spec po fixie.
