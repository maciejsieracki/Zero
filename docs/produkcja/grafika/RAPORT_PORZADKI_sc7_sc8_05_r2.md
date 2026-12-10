# RAPORT — PORZADKI-sc7-sc8-05, runda 2 (Operator)

**GOAL:** każda sekcja §3 paczki 01 oraz tabele §0.1 i §1 podają przebieg i nazwę pliku wyniku zgodne ze STATUS_WERYFIKACJI_2026-12-10 i ze stanem plików w repo, a żadne pole (h) nie wskazuje istniejącego pliku jako nowego wyniku.

**Zakres r2:** nota orkiestratora w `autobot/DECYZJE.md` (przed r2).

**STATUS:** DONE.

**Tabela kontrolna:** [RAPORT_PORZADKI_sc7_sc8_05_r2_tabela.md](RAPORT_PORZADKI_sc7_sc8_05_r2_tabela.md).

## Zmiany
Każda zmiana ma ślad z pełnym poprzednim tekstem.

`media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`:
1. Wyjścia, które w r1 były warunkowe, są rozstrzygnięte. Zmiany objęły nagłówek, (h), §0.1 i §1:
   - UJ8-01: 4/5, `_v4`, pełna regeneracja (§3.1 c);
   - UJ8-20: tylko uzupełnienie paczki v2 (maska, prompt i negatyw, parametry), bez nowego obrazu i bez nowego przebiegu;
   - UJ8-23 START: 3/5, `_v3`.
2. UJ9-03: licznik według STATUS (P02 = 1/5, następny 2/5). Ślad zapisuje rozbieżność ze starą tabelą §0.1, w której r1 b902682 był liczony jako przebieg 1.
3. Pozostałe pozycje:
   - whitelist §0, wiersze 1, 4, 5, 6, 7: nazwy według STATUS;
   - §2: eksporty UJ8-22, -26 i -30 przyjęte (FC 012, 615cae6), UJ8-10 do zrobienia;
   - §3.7 (f): wejściem jest przyjęty UJ8-23 START (gdy będzie), a v2 ma FAIL i nigdy nie jest wejściem. §3.8 (f) nie odwołuje się do START v2, więc nie było czego zmieniać;
   - §3.4 (c) i (f): baza `E01_SC07_UJ8-12_start_v3_native.png` i obszary według FIX FC GRAF-API-008 §6. FC wskazuje je wprost („Input images: …v3_native + M09”). Metoda pozostaje edycją lokalną.

REJESTR_UWAG: pola „Stan” w K-001, K-006, K-007, K-008 i K-011 zgodne ze STATUS i FC.

## Kontrole
- Skrypt: 0 pól (h) i 0 wierszy whitelist wskazujących istniejący plik jako nowe wyjście.
- Tabele są ciągłe w surowym tekście.
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.
- Prompty i negatywy nietknięte.

## Zgłoszenia (bez zmian, bo leżą w blokach kodu albo poza zakresem)
1. Prompt (d) §3.4 zaczyna się od „EDIT SCOPE: … E01_SC07_UJ8-12_start.png from package 01” (blok kodu). Zostawiłem go bez zmian. §3.4 (c) mówi teraz, że dla przebiegu 4 wiąże FIX z FC 008.
2. W §3.7 punkty (b), (c), (g) i prompt (d) (blok kodu: „EDIT SCOPE: … your new image E01_SC07_UJ8-23_start_v2.png”) nadal mówią o START v2. To samo dotyczy linii „Chains” w §0.6. Wymaga to osobnej zmiany na „przyjęty START”.
3. Sekcja §3.4 (g) nadal ma kontrole w stylu P01 (M1 + M2). Do uzgodnienia z FIX z FC 008.

**Pliki:** paczka, REJESTR_UWAG, raport i tabela. **PUSH:** wykonany (hash w odpowiedzi Operatora).
