# FC ECHO-318 domknięcie: ZWROT

Sprawdzone samodzielnie na wytworze.

1. PDF `e01_audiobook_jezyk7.pdf`: tekst zgodny z .md (449 zdań, 0 różnic); Vera i Aga w P2 po polsku. Szept w sc. 1 po norwesku, zgodnie z kanonem. Stary `e01_audiobook.pdf` nadal leży obok z „po norwesku” (ryzyko pomyłki lektora).
2. A04 RG-05: ZAMKNIĘTE jak sąsiednie. OK.
3. `E01_elevenlabs_kwestie.txt`: G-VERA-P3 „Native Polish”. Inwentarz 150, testy 201 OK, bez sieci. OK.
4. Grep: `E01_elevenlabs_instrukcja.md` ma nadal „Native Norwegian” w promptach G-VERA-P2 (l. 154), G-VERA-P3 (164), G-AGA-MALA (223); sprzeczne z kwestie.txt. Aktualna instrukcja sc. 7 do poprawy. Sc. 1 nietknięta.
5. GOAL bez dryfu; runda r2 zgodna.
6. Macierz DIFF RAZEM = 0, skan kod 0.

Akcja: poprawić trzy prompty, oznaczyć stary PDF nieaktualnym.

## Runda 2

Werdykt: Z ZASTRZEŻENIEM. Sprawdzone samodzielnie na wytworze.

- G-VERA-P2, G-VERA-P3, G-AGA-MALA: Native Polish (instrukcja i kwestie.txt). OK.
- Szept Very (G-VERA-DZIS, sc. 1, ECHO-109): Native Norwegian dozwolone.
- G-VERA-P1: "Native Norwegian, speaking Polish" to akcent w polskim (SC L190), nie sc. 1; mowa polska, OK.
- Zastrzeżenie: G-VERA-P4 ("Moje.", ECHO-319: po polsku) nadal ma prompt "Native Norwegian" (instrukcja l. 174, kwestie l. 176). Jedno słowo; poprawić przy odsłuchu, bez nowej rundy.
- Parsery 150/150, testy 201 OK bez sieci. Macierz DIFF RAZEM = 0, skan kod 0.
- NIEAKTUALNE.txt wskazuje e01_audiobook_jezyk7.pdf; stary PDF nietknięty. Kopie _jezyk8 są.
- Licznik r1, r2, r3 zgodny; limit, bez dalszych rund operatora.
