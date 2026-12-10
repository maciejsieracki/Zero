# FC — DOKI-sc9-12-KOSMETYKA-2, runda 1

**Ocenione:** Operator d75c0c9, EVAL e0be8de (PASS-WITH-NOTES). **Werdykt: ODRZUCONA.**

## Sprawdzenia
1. Zlecenie (648ff29) bez zmian od utworzenia; ID i runda 1 spójne w zleceniu, raporcie, EVAL i rejestrze.
2. ODCZYT przy Q38 jest identyczny z DEC l. 913–914, co sprawdziłem skryptem (True). „BV1–BV4” to DEC l. 962. „w BLOKADZIE Q43”: 0 trafień. Punkty 1, 3, 4 i 5 GOAL są spełnione.
3. Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) 0.
4. Rejestr: „w toku, runda 1: Operator”. Wpis jest nieaktualny, ale to zadanie orkiestratora.

## Dlaczego odrzucam
**N1 dotyczy GOAL.** Dopiski przy Q38 (wiersz tabeli i sekcja) podają jako stan faktyczny, że klatki D2, w tym UJ8-24 KONIEC i UJ8-29, są odblokowane. Późniejsze noty DEC l. 1330 i l. 1338 (f82d1cb, przodek d75c0c9) zawężają to odblokowanie: sygnał obejmuje tylko UJ8-25, -27 i -28. UJ8-24 KONIEC i UJ8-29 czekają na przyjęcie UJ8-24 START v2. Temat miał usuwać nieaktualne zapisy, a dodał nowy, który wprowadza właściciela w błąd. EVAL zauważył tę niezgodność, ale niesłusznie uznał ją za drobną.

**N2.** W wierszu tabeli Q38 fakt z l. 1271 (wzorce A–D zatwierdzone) przypisano do l. 1275. To narusza regułę przeciw samooszukiwaniu, która wymaga poprawnych numerów linii.

## Poprawka dla rundy 2
W obu dopiskach przy Q38 (tabela i sekcja) wpisz: „wzorce A–D zatwierdzone (DEC l. 1271); klatki UJ8-25, -27, -28 odblokowane (l. 1275, zawężone l. 1338); UJ8-24 KONIEC i UJ8-29 czekają na przyjęcie UJ8-24 START v2 (l. 1330, 1338)”. Zachowaj ślad „[popr. …]” z pełnym poprzednim tekstem. Numery linii sprawdź grepem w rundzie 2. Pozostałych zmian nie ruszaj.
