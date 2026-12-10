# EVAL INWENTARZ-UJ8-10-SYNC, runda 1

**Ocenia:** commit 2fff320 (Operator). **Evaluator:** niezależny, tylko odczyt.

**WERDYKT: FAIL** (przyczyna: zbyt wąskie kryterium zlecenia, nie błąd Operatora).

## Sprawdzenia
1. **Grep „UJ8-10” (6 wystąpień: w. 8, 12, 40, 92, 109, 113): zgodne.** Żadne nie podaje WAIT ani FC_r2 jako stanu bieżącego. Źródła się zgadzają: FC_r3 w. 5 „WERDYKT FC: CLEAR”, STATUS sek. A w. 25, `bramka_klatek.py` w. 37–41 (wpis `('UJ8-10','start')` w `ODBIORY`). Wszystkie dotyczą START, więc procedura naprawcza nie była potrzebna.
2. **Diff: TAK.** Zmienione są tylko 4 wiersze z UJ8-10, nic nie usunięto i każdy ma ślad „[popr. …]”.
3. **Tabela podsumowania: NOWA niespójność.**
   - Przed diffem: 5+20+3+3+9+14 = 54, zgodne z „Razem 54”.
   - Po diffie: 5+20+**2**+3+9+14 = **53**, a w. 96 nadal podaje „Razem 54”.
   - Diff wprowadził więc błąd sumy, którego wcześniej nie było. Tabela przeczy w. 113 (PRZYJĘTA 6) i STATUS w. 370 (PRZYJĘTA 6). GOAL („zgodne z w. 12 i 113”) nie jest osiągnięty.
   - Operator zgłosił to uczciwie. Przyczyną jest kryterium „diff tylko wiersze o UJ8-10”, które wyklucza w. 91.
4. **Kontrole:** macierz DIFF RAZEM = 0, skan polecenie (błąd) 0.
5. **GOAL w raporcie:** zgodny ze zleceniem.

## Poprawka r2
- Zmienić kryterium zlecenia, tak aby dopuszczało w. 91.
- W. 91 zmienić na: `| PRZYJĘTA | 6 | UJ8-22, UJ8-25, UJ8-26, UJ8-30, UJ9-15, UJ8-10 (zgodne z BRAMKA ODBIORY) |` ze śladem „[popr. …: +UJ8-10; FC_r3 w. 5, bramka w. 37]”.
- Po zmianie suma wyniesie 6+20+2+3+9+14 = 54.
- Uwaga dodatkowa (stan sprzed diffu): w. 101 „Gotowe do wideo według bramki: 5” przeczy w. 12 (6 wpisów). Warto dopuścić także w. 101 i zmienić go na 6.
