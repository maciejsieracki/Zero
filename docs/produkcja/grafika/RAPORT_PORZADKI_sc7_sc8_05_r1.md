# RAPORT — PORZADKI-sc7-sc8-05, runda 1 (Operator)

**GOAL:** każda sekcja §3 paczki 01 oraz tabele §0.1 i §1 podają przebieg i nazwę pliku wyniku zgodne ze STATUS_WERYFIKACJI_2026-12-10 i ze stanem plików w repo, a żadne pole (h) nie wskazuje istniejącego pliku jako nowego wyniku.

**STATUS:** DONE, z jednym DECISION_REQUIRED (UJ9-03, niżej), które nie blokuje GOAL.

**Tabela kontrolna** (klatka → przebieg → plik (h) → czy istnieje): [RAPORT_PORZADKI_sc7_sc8_05_r1_tabela.md](RAPORT_PORZADKI_sc7_sc8_05_r1_tabela.md).

## Zmiany (`media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`)
Każda zmiana ma ślad z pełnym poprzednim tekstem, umieszczony pod tabelą albo pod nagłówkiem.
- **§0.1 (N2):** tabela zbudowana od nowa, jeden wiersz na klatkę §1 (21 + UJ9-03). Ma te same klatki i tę samą kolejność co §1. Poprzednio liczyła 16 odrzuconych klatek przy 17 w §1. Kolumny: przebiegi ocenione (źródło) → dostawa z tej paczki.
- **§1:** zmienione wiersze 1, 5, 6, 7, 8, 11, 12, 14. UJ8-25 v2 oznaczona jako PRZYJĘTA. Eksporty UJ8-22, -26 i -30 mają status „done”, bez nowego wyjścia.
- **Nagłówki i (h):**
  - §3.1: 4/5, `_v4`;
  - §3.4: 4/5, `_v4`, plus odnośnik do FIX z FC GRAF-API-008 §6;
  - §3.5: bez nowego obrazu, tylko uzupełnić paczkę v2; `_v3` tylko po odrzuceniu;
  - §3.6: 3/5, `_v3`.
  - §3.2, §3.3 i §3.7–3.10 sprawdzone, bez zmian.
- Prompty, negatywy, (c) i (f) są nietknięte.

**REJESTR_UWAG (N4):** w K-004, w polu „Wynik”, dopisano v2 = BLOCK (FC GRAF-API-010), ze śladem.

## Kontrole
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.
- Skrypt sprawdził każde (h): nowe nazwy nie istnieją, a istniejące występują tylko w zakazie nadpisania.
- Tabele są ciągłe w surowym tekście, każda ma 22 wiersze.

## Do decyzji i uwagi
1. **DECISION_REQUIRED, UJ9-03:** STATUS (sekcja D) podaje P02 jako „1/5”. Paczka §0.1 liczyła r1 (b902682) jako przebieg 1, więc P02 byłoby 2/5. Sprzeczność zostawiam. W tabeli UJ9-03 ma „counter in STATUS_WERYFIKACJI” i nie ma numeru. Ta klatka nie powstaje z tej paczki.
2. **GRAF-API-012 nie ma jeszcze FC**, a dotyczy UJ8-01 v3, UJ8-20 v2 i UJ8-23 START v2. Dlatego (h) tych klatek ma warunek „po FC”.
3. **Poza allowlistą, nadal nieaktualne:**
   - whitelist §0 (UJ8-01 `_v3`, UJ8-12/-20/-23 START `_v2` wskazują istniejące pliki);
   - tabela §2 (eksporty już dostarczone);
   - (f) §3.7/3.8 („your UJ8-23 START v2”);
   - (c) §3.4 (edycja na bazie P01, a STATUS każe pracować na `v3_native`);
   - „Stan” w K-001, K-006, K-007, K-008, K-011 w REJESTR_UWAG.
   
   Proponuję osobny temat.

**Pliki:** paczka, REJESTR_UWAG, raport i tabela. **Allowlista:** zachowana.
**PUSH:** wykonany (hash w odpowiedzi Operatora).
