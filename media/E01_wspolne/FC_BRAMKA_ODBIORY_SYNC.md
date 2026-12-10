# FC BRAMKA-ODBIORY-SYNC — runda 1

**Ocenione:** Operator fa57d8f, EVAL 3f25122 (PASS-WITH-NOTES). **Werdykt: PRZYJĘTA Z ZASTRZEŻENIEM.**

## Sprawdzenia

1. **Zlecenie i GOAL:** zlecenie powstało w 4a83d78, przed fa57d8f. `git diff 4a83d78 HEAD` zmienia tylko linię allowlisty: Operator dopisał własny raport. GOAL, kryterium binarne i reguła SHA są bez zmian. Bramka nie dostała dodatkowego zakresu. Zmiana jest nieszkodliwa, ale proceduralnie niewłaściwa (Z1).
2. **ID i rundy:** wszędzie występuje BRAMKA-ODBIORY-SYNC r1: w zleceniu, commicie, raporcie, EVAL i REJESTR w. 172. Spójne.
3. **Artefakty:** sam policzyłem `sha256sum` dla UJ8-10, UJ9-15 i UJ8-25. Wszystkie trzy są równe polom `sha256`. `ODBIORY` zawiera dokładnie 6 kluczy, wszystkie `start`. `odbior()` przepuszcza UJ8-22 i UJ8-10 START. Odmawia UJ8-24 START, UJ8-24 KONIEC, UJ8-22 KONIEC, UJ8-10 KONIEC, UJ8-29 i UJ8-04 z powodem „klatka bez odbioru”.
4. **Uwaga U4 (rola):** nie ma furtki w czasie działania. Klucz słownika to (ID, rola), więc każda klatka KONIEC zostaje odrzucona na pierwszym warunku. Sprawdziłem to też z wstrzykniętym wpisem UJ8-24 KONIEC: odmowa, bo w sek. A STATUS nie ma UJ8-24. Wstrzyknięty wpis UJ8-22 KONIEC z plikiem UJ8-22 przechodzi. Furtkę otwiera więc tylko ręczna edycja `ODBIORY`, czyli zmiana kodu, która przechodzi przez proces. To utwardzenie na przyszłość, a nie luka w GOAL. PwN niczego istotnego nie ukrywa.
5. **Rejestr:** w. 172 ma status „→ EVAL”, choć EVAL 3f25122 już jest. Jest to zwykłe opóźnienie przed FC. Orkiestrator musi zamknąć wiersz.
6. **Kontrole:** macierz `DIFF RAZEM = 0`, skan `polecenie (błąd) 0`.

## Zastrzeżenia (osobne tematy, nie blokują)

- **Z1.** Allowlistę zmienia Orkiestrator przy dispatchu, nie Operator. Raport ma być na allowliście od początku.
- **Z2 (BRAMKA-ROLA-STATUS).** Kontrola STATUS powinna sprawdzać ID razem z rolą (START/KONIEC). Do tego dochodzi docstring w. 5 („PIERWSZA komórka”), nieaktualny przy `status_wpis` (EVAL U2).
- **Z3.** Trzeba zsynchronizować `INWENTARZ_KLATEK_sc7_sc8.md` w. 12 („5 wpisów”) z SPEC-sc7-UJ8-10-ODSWIEZ (EVAL U3).
- **Z4.** REJESTR w. 172: zamknąć wiersz z odwołaniem do tego FC.
