# FC INWENTARZ-UJ8-10-SYNC (po r2 z 3)

**Oceniam:** 2fff320 (r1), e8f59f8 i 085e694 (r2); EVAL r1 4f7fa1e FAIL, EVAL r2 3d633a7 PASS-WITH-NOTES. FC niezależny, tylko odczyt.

**WERDYKT FC: PRZYJĘTA**

## Sprawdzenia
1. **Zlecenie:** 4f9957e jest przodkiem 2fff320. 7d84499 (orkiestrator, sekcja „Runda 2”) tylko dopisuje wiersze, GOAL r1 bez zmian. Rozszerzenie zakresu ma jawny ślad „rozszerzony przez orkiestratora”. Operator nie zmieniał zlecenia.
2. **ID i rundy:** ID wszędzie to samo. Zlecenie, rejestr (w. 178) i EVAL r2 podają rundę 2/3.
3. **Bilans (własny skrypt):** tabela główna ma 54 wiersze: 6+20+2+3+9+14 = 54. Podsumowanie (w. 90–95) daje tyle samo, „Razem 54” (w. 96). W. 113 i 116 też dają „Suma 54”. PRZYJĘTA = 6 i gotowe do wideo (w. 101) = 6. Zbiór sześciu klatek PRZYJĘTA jest identyczny z kluczami `ODBIORY` (`ast`, bramka_klatek.py w. 21–41).
4. **PwN:** N1–N3 są jawne. N2 (GOAL raportu r2 bez numerów w. 8/40/92/109) sprawdziłem: te wiersze są zgodne. Nic nie ukrywa problemu z GOAL, dowodem, zakresem ani granicami.
5. **Diff łączny (4f9957e..HEAD):** 6 wierszy zastąpionych (8, 40, 90, 92, 101, 109), każdy ze śladem „[popr. …]”. Nie ma usunięć treści ani innych plików poza raportami r1/r2.
6. **Kontrole:** macierz DIFF RAZEM = 0; skan polecenie (błąd) 0.

## Uwaga (nie blokuje)
Zlecenie r2 wskazało „w. 91”, a wiersz „PRZYJĘTA | 5” stał w w. 90. Zlecenie opisało go też treścią. Operator zmienił właściwy wiersz i zgłosił rozbieżność. To błąd zlecenia, nie wytworu. Na przyszłość: wskazywać wiersze treścią.

Temat można zamknąć w rejestrze.
