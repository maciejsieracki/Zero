# EVAL kontroli sc. 7, runda 2 (commit 5c52872): PASS

Metoda: kod (git show), własne negatywy na kopii w katalogu tymczasowym (hardlinki, siec zablokowana wrapperem), repo bez zmian.

1. Zabezpieczenia. Zmiana pliku klatki (UJ8-02 +1 bajt): kontrole BLAD, kod 1, także z --generuj. Brak wiersza 02S w SC7_ZAMKNIECIE: kod 1. Wiersz z werdyktem FAIL: kod 1. UJ8-09: kod 2 (blokada karty i twarda). --generuj bez ID: zero zadań, bez sieci; bez --limit-usd: odmowa. Klatki spoza listy: PRZYJETE jest wyprowadzone z ODBIORY, a spec budowany w tym samym procesie. Uwaga (nie wada): bramka() nie porównuje ścieżki klatki z klipu z ODBIORY, więc bezpieczeństwo opiera się na przebudowie specu. Diff 5c52872: bramka_klatek.py bez zmian, ECHO-263 i limity kosztów nietknięte.
2. Odbiór. Kontrole bez błędów, 34 klatki przechodzą. Stare FAIL (UJ8-03, 08, 13, 15, 16, 17, 18) nie blokują klatek z wierszem zamknięcia. Klatka odebrana tylko ze STATUS (symulacja UJ8-22 z FAIL) blokuje.
3. Spec. Policzone: 29 klipów, 28 gotowych, przeliczenie bramki zgodne z polem w 29/29. UJ8-25/26/27 gotowe, bramka_powody puste. A0.2 karty blokuje już tylko UJ8-09, zdjęcie blokady UJ8-27 zasadne. Koszt 11,61 USD (172 s x 0,0675), suma montażu 147,79 s zgodna z osią. Ponowne uruchomienie daje identyczny spec.
4. Testy 27 OK; macierz DIFF RAZEM = 0; skan_zestawu kod 0.

Braków blokujących brak.
