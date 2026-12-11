# EVAL SC8-WIDEO-PRZYG (a1670b8)

**Werdykt: PASS** (3 uwagi kosmetyczne, bez blokady).

1. Bramka: 19 klatek sc. 8, SHA-256 policzone z plików, zgodne z ODBIORY i obecne w źródłach. Negatywy w pamięci i na kopii tymczasowej: zła suma, werdykt FAIL, klatka spoza listy, brak KONIEC blokują przed siecią. Diff bramki to wyłącznie dodatki; sc. 7 i ECHO-263 bez zmian. Testy: sc8 25, bramka 30, OK.
2. Spec: 16 klipów, 98 s. A 98 x 0,0675 = 6,615; C (5 ujęć, 30 s) 2,025; B 22,65; A z trzema podejściami do ryzykownych 10,67; sc. 7+8 = 270 s = 18,23. Zgodne.
3. Audio: 8 nagrań mp3 i efekty istnieją. Okna ust w specu szersze od mowy o 0,07 (UJ9-07), 0,10 (09), 0,09 s (13): poniżej 2,5 klatki przy 24 kl./s, usta zamykają się lekko później. Dopuszczalne.
4. Prompty 211-649 słów (maks. UJ9-03: 649, ≤650). Brak norweskiego, napisów i Very w kartach i promptach.
5. Karty i spec: czasy in/out, długości, okna zgodne z tabelą A0.4 karty sc6.
6. Pytania: proste, A/B/C po dwa argumenty, rekomendacje (A w partiach; B nagrać "Co?" od nowa).
7. `macierz_zaleznosci check`: DIFF RAZEM = 0; `skan_zestawu`: kod 0.

Uwagi: (a) brak pliku SC8_ZAMKNIECIE.md daje wyjątek, nie czytelną odmowę (nadal blokuje); (b) plan jest cienki w kwestii tego, że wideo jest bez dźwięku z generatora; (c) 649/650 słów nie zostawia zapasu przy edycji promptu.
