# FC BRAMKA-ROLA-STATUS (po rundzie 2/3)

**Werdykt: PRZYJĘTA Z ZASTRZEŻENIEM.**

## Proces
- Zlecenie a75f82e jest wcześniejsze niż r1 bb0ae18. GOAL nie zmienił się: bef264e tylko dopisał sekcję „Runda 2”.
- DT-BRAMKA-ROLA (bef264e) zapisano przed Operatorem r2 (5a76bf6), a ten przed EVAL 5d69120.
- ID i licznik są spójne: r1/r2, „2/3” w zleceniu i rejestrze.
- Kod bramki zmienia tylko 5a76bf6. ODBIORY i wiersze 22/25/28/31/34 są bez zmian.

## Próby FC (klon repo w scratchpadzie)
1. Przyjęcia: 6/6 dało PASS.
2. Wstrzyknięte KONIEC (kopia wpisu START) dla UJ8-22, UJ8-10 i UJ8-25 dało za każdym razem ODMOWĘ (rola z nazwy = start).
3. Kopia START przemianowana na `_koniec` z nowym wpisem: UJ8-22 dało **PASS**, co potwierdza uwagę 1. UJ8-25 dało ODMOWĘ, bo STATUS jawnie podaje START.
- Uwaga 2 potwierdzona: `role_jawne_status('UJ8-25', ['XUJ8-25 KONIEC'])` zwraca {koniec}.

EVAL opiera się na artefaktach; wyniki zgodne.

## Ocena uwag
- **Uwaga 1** nie jest wadą GOAL. Ręcznie dopisany wpis z przykładu GOAL jest odrzucany. Obejście wymaga dodatkowo sfałszowania pliku pod nową nazwą, a to wynika ze świadomej DT (nazwa pliku jako źródło roli). PwN tego nie ukrywa: EVAL nazywa lukę wprost i podaje poprawkę.
- **Uwaga 2**: brak granicy z lewej dziś nie daje fałszywego PASS. To kosmetyka.
- **Uwagi 3–4** (`_start-koniec`, nieużywana `status_sek_a`) nie blokują.

## Zastrzeżenie: osobny temat BRAMKA-ROLA-SHA
- ODMOWA, gdy ten sam `sha256` występuje w ODBIORY dla dwóch ról jednego ID.
- `(?<![\w-])` w `role_jawne_status`.
- Usunąć `status_sek_a` albo ją opisać.

Runda 3 nie jest potrzebna.

## Rejestr
Wiersz „w toku, r2 Operator” nie uwzględnia EVAL 5d69120. Orkiestrator ma go zamknąć z tym FC i dopisać nowy temat.

## Kontrole
- Macierz: DIFF RAZEM = 0.
- Skan: polecenie (błąd) 0.
