# RAPORT BRAMKA-ROLA-STATUS — runda 1 (Operator)

**STATUS: DECISION_REQUIRED.** Zadziałała procedura naprawcza zlecenia. Kodu bramki nie zmieniłem.

## Ustalenie

Rola (START/KONIEC) musi być w wierszu STATUS sek. A. Jest tam tylko dla 2 z 6 przyjęć:

| Przyjęcie | Wiersz sek. A | Rola w wierszu |
|---|---|---|
| UJ8-25 START | w. 24 „UJ8-25 START” | TAK |
| UJ9-15 START | w. 26 „UJ9-15 START” | TAK |
| UJ8-22 START | w. 25 „Eksporty HD UJ8-22, UJ8-26, UJ8-30” | BRAK |
| UJ8-26 START | w. 25 (jw.) | BRAK |
| UJ8-30 START | w. 25 (jw.) | BRAK |
| UJ8-10 START | w. 25, komórka 3 „Eksport UJ8-10 v2: CLEAR…” | BRAK |

Bramka, która wymaga roli z STATUS, odrzuciłaby 4 przyjęcia, a kryterium wymaga 6/6 PASS. Uznanie „Eksporty HD” za START byłoby zgadywaniem. Rolę START widać tylko w nazwach plików i w „Skrótach plików” (STATUS w. 300), poza sek. A.

## Test (scratchpad, ze scenariuszy, bez zmiany kodu)

- 6/6 przyjętych daje PASS.
- Wstrzyknięte KONIEC dla UJ8-22, UJ8-10 i UJ8-25 (prawdziwy plik START, poprawny SHA) dają **PASS**. Luka Z2/U4 jest więc potwierdzona.
- FAIL (UJ8-04, -23), WAIT (UJ8-14, -20) i WSTRZYMANA (UJ8-19, UJ8-24 KONIEC, UJ8-29) dają ODMOWĘ.
- Wynik: 13/16.

## Reguła przeciw samooszukiwaniu

`ODBIORY` i wiersze 22/25/28/31/34 (UJ8-22/-25/-26/-30/UJ9-15) mają tę samą treść przed i po. Plik ma ten sam SHA-256 `4d2fd171…d048`.

## Do decyzji (Orkiestrator)

1. **Dopisać rolę w STATUS sek. A** (poza allowlistą Operatora): „Eksporty HD UJ8-22 START, UJ8-26 START, UJ8-30 START” oraz „Eksport UJ8-10 v2 START”. Potem bramka wymaga wzorca `ID ROLA`, a dla `status_wpis` tekstu zawierającego rolę.
2. **Dodać źródło roli poza sek. A** (np. STATUS w. 300 albo nazwa pliku `_start_`). Taka decyzja zmienia definicję odbioru.
3. **Wiersz bez roli = tylko START.** To reguła wnioskowania, która wymaga jawnej zgody.

Docstring w. 5 (`status_wpis`) poprawię w następnej rundzie razem z regułą, bo opis zależy od decyzji.

## Kontrole

- Macierz: DIFF RAZEM = 0.
- Skan: polecenie (błąd) 0.

## NASTĘPNY KROK

Decyzja 1, 2 lub 3, a po niej runda 2.
