# EVAL INWENTARZ-UJ8-10-SYNC, runda 2

**Ocenia:** commity e8f59f8 i 085e694 (Operator). **Evaluator:** niezależny, tylko odczyt, własny skrypt `python3 -I` (parser tabeli + `ast` na `ODBIORY`).

**WERDYKT: PASS-WITH-NOTES**

## Sprawdzenia
1. **Bilans: zgodny.**
   - Tabela główna: 54 wiersze; PRZ 6, FAIL 20, WAIT 2, WSTRZ 3, DAWNIEJ 9, BRAK 14 = 54.
   - Podsumowanie (w. 90–95): 6+20+2+3+9+14 = 54 = „Razem 54” (w. 96).
   - w. 113 i 116: te same liczby, „Suma 54”.
   - Gotowe do wideo (w. 101) = 6. w. 12: 6 wpisów. `ODBIORY` (ast): 6 kluczy, zbiór identyczny z sześcioma wierszami PRZYJĘTA tabeli głównej.
2. **Diff r2: zgodny z intencją.** Inwentarz: dokładnie 2 wiersze (90, 101), oba ze śladem „[popr. … r2 …]”. W rodzicu e8f59f8 w. 90 to „PRZYJĘTA | 5”, a w. 91 to „FAIL | 20”. Zlecenie opisuje wiersz treścią („PRZYJĘTA | 5” → 6), więc numer 91 był błędem zlecenia/EVAL r1. Zmiana wiersza FAIL byłaby sprzeczna z celem. Operator zgłosił rozbieżność w raporcie.
3. **Grep „UJ8-10”: 8 wystąpień (w. 8, 12, 40, 90, 92, 101, 109, 113).** Żadne nie przeczy przyjęciu. Każda zmiana (r1 i r2) ma ślad „[popr. …]”.
4. **Kontrole:** macierz DIFF RAZEM = 0; skan polecenie (błąd) 0.
5. **Raport r2:** 231 słów (tokeny z literą lub cyfrą). GOAL obejmuje cel zlecenia (bez WAIT/FC_r2) i rozszerzenie r2 (podsumowanie, przekrój, PRZYJĘTA 6, suma 54).

## Uwagi (nie blokują)
- N1: `wc -w` raportu daje 301, bo liczy separatory tabeli („|”, „---:”). Warto ustalić w procesie, jak liczyć słowa.
- N2: GOAL w raporcie nie wymienia już w. 8, 40, 92, 109 ze zlecenia. Sens jest zachowany, a te wiersze sprawdziłem i są zgodne.
- N3: zlecenie r2 powinno opisywać wiersze treścią, nie numerem.
