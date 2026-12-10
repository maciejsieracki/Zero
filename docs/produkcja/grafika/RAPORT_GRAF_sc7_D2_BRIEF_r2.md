# Raport AutoBot — GRAF-sc7-D2-BRIEF, runda 2 (Operator)

**STATUS:** READY_FOR_EVAL
**DOMAIN:** grafika (brief E01 sc. 7–8, D2)
**TEMAT:** GRAF-sc7-D2-BRIEF r2 (nota orkiestratora b392505; EVAL r1 N1, N2, N4)
**GOAL:** bloki briefu sc7 z małą Agą (23 koniec, 24, 26 start/koniec, 27, 28 → UJ8-24 KONIEC, -25, -27, -28, -29) są gotowe do generowania: dołączają zatwierdzone wzorce A–D, opisują dziecko jako „young child” bez liczby lat, bez kokard, a ich status w macierzy przestaje być „WSTRZYMANY — czeka na wzorzec małej Agi”.

**ZMIANY:**
1. **N1, blok 28 (UJ8-29).** Prompt sprawdziłem z pełną listą K-012 i z FC P01-c. Dopisałem:
   - Vera stoi nieruchomo i nie miesza. Łyżka jest w PRAWEJ ręce, opuszczona wzdłuż biodra, poza garnkiem, jak w UJ8-30 (FC F1).
   - Na stole, jak w UJ8-24 START v2: 3 puste kartki, talerz na podkładce, kubek ze sztućcami (B-030, B-230).
   - Jeden wydruk leży na brzegu stołu od strony przejścia.
   - Krzesło Marka jest odsunięte i puste, a pokrywka leży na blacie (uwaga FC).
   - Negatyw dostał „stirring, spoon in the pot, spoon raised, empty table, missing sheets/plate/mug, printout in hands”.
   - Ślad „było → jest” jest w cytacie nad tabelą bloku. Blok promptu jest czysty.
   - Punkt K-012 o formacie 1920×1080 prompt już spełnia. Włącznik to uwaga niebokująca, bez zmian.
   - Status bez zmian: WSTRZYMANY do przyjęcia UJ8-24 START v2.
2. **N2, rejestr uwag K-011 i K-012.** Było: „edycja lokalna … POPRAWKI §4.1/§4.2”. Jest: nowa generacja według bloku briefu 24 (gotowe, wzorce A, C, D) i bloku 28 (WSTRZYMANE do przyjęcia UJ8-24 START v2). Odrzuconych klatek z paczki 01 nie dołączamy. Zmieniłem też sformułowania „tylko twarz” / „jedna edycja … reszta bez zmian”, które zakładały edycję. Każda zmiana ma ślad.
3. **N4.** GOAL w tym raporcie jest skopiowany dosłownie ze zlecenia.

**TESTY:**
- S-MACIERZ: `macierz_zaleznosci.py check` daje DIFF RAZEM = 0. Nie zmieniły się nagłówki ani pola „Dołącz”, więc `gen` nie był potrzebny.
- S-ZESTAW: `skan_zestawu.py` daje polecenie (błąd) = 0.
- S-WIEK: powtórzyłem szeroki skan z r1 na 5 plikach. Dodatkowo sprawdziłem nowy tekst bloku 28 i rejestru. Liczby lat dziecka w promptach i poleceniach: 0.
- ZIP: nie przebudowany. Lista `.jpg` i pola „Dołącz” są bez zmian.

**BLOKADY:** brak.

**UWAGI:**
- N3 i N6 bez zmian, zgodnie z notą.
- FC P01-c każe dopasować plan UJ8-29 do UJ8-30 („dostosować do tej klatki”). Prompt zostawia plan ogólny KA z karty P2. Przy ocenie klatki warto to sprawdzić.

**NASTĘPNY KROK:** Evaluator r2.

**DEPLOY:** nie dotyczy.
**PUSH: NIE WYKONANO** (w chwili pisania raportu; commit i push następują po nim).
