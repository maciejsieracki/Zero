# EVAL SC9-WIDEO-PRZYG (bed05a3)

**Werdykt: PASS** (4 uwagi, bez blokady).

1. Bramka: 13 klatek, SHA-256 policzone z plików, zgodne z ODBIORY9 i źródłami. Negatywy na kopii w katalogu tymczasowym: zła suma, brak pliku, brak wiersza SC9_STAN, klatka spoza listy, brak KONIEC (UJ13-05 w trybie klatek). Wszystkie blokują, CLI kod 2 przed siecią. Commit nie dotyka `media/E01_wspolne` ani narzędzi; sc. 7 i 8 bez zmian (sc. 7: 28/29 jak przed commitem).
2. Spec: 12 klipów, 61 s, montaż 57 s. A 4,1175; C (43 s) 2,9025; C-min (21 s) 1,4175, zgodne.
3. Audio: flac 57,000 s, SHA zgodny, mp3 jest; 0 kwestii, okien ust brak, więc nic do rozjazdu. Szelest w planie (2,7 s) vs karta (ok. 2,8): kosmetyka.
4. Prompty 223–441 słów (≤650).
5. Fakty: ECHO-171 Q18 B zastępuje „NIE” dla dawnej sc. 8, a MUZYKA_E01_opis nadal ma „NIE” (wiersz 9/S8): sprzeczność prawdziwa. ECHO-109 to szept „Nå er alt over.” (dziś sc. 1), ECHO-147 ojciec z Polski, ECHO-318/319 Vera po polsku poza sc. 1. Q-02 C (angielski) łamie ECHO-319; nie rozstrzygam. UJ13-05 (FAIL, ECHO-296) i UJ13-10 KONIEC (ZWROT, ECHO-290) to realne ryzyko powtórek.
6. Pytania proste, A/B/C po dwa argumenty, rekomendacje są.
7. Testy sc9 34, sc8, bramka wspólna: OK. `macierz_zaleznosci check`: DIFF RAZEM = 0. `skan_zestawu`: kod 0.

Uwagi: (a) pytanie 3 miesza mowę Very z językiem napisów TE01–TE04 (Q-04), a spec ma je po polsku; zapytać osobno. (b) Pytanie 2 nie podaje, że ECHO-171 jest cytowaną odpowiedzią właściciela. (c) Pytanie 1: ECHO-322 (partie) niewspomniane.
