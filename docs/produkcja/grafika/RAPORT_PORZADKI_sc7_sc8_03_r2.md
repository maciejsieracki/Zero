# Raport AutoBot — PORZADKI-sc7-sc8-03, runda 2 (Operator)

**STATUS:** READY_FOR_EVAL
**DOMAIN:** grafika (brief E01 sc. 7–8, blok 26)
**TEMAT:** PORZADKI-sc7-sc8-03 r2 (EVAL r1 PASS-WITH-NOTES, a736e2e: poprawka N1, N3)
**GOAL:** prompt bloku 26 briefu sc7–8 (UJ8-27 START i KONIEC) opisuje stan stołu zgodny z ciągłością M10, bloku 24/UJ8-24 START v2 i bloku 28, w tym talerz na podkładce ze sztućcami, chyba że karta P2 lub kadr wprost wyklucza stół z kadru.

**ZMIANY:**
1. **N1, prompt START bloku 26.** Obejrzałem M10 (Read; M10_mirrored różni się tylko odbiciem). Na stole jest talerz na plecionej podkładce i kubek ze sztućcami, kartek nie ma. Poprzednie zdanie przypisywało M10 także kartki. Teraz z M10 bierze tylko talerz na podkładce i kubek ze sztućcami. „Plus exactly THREE loose blank sheets” to osobny stan, a jego źródła to karta P2 (kartki na stole od UJ8-23), K-012 i UJ8-24 START v2 (§3.8). Ślad „było → jest” z pełnym poprzednim zdaniem jest nad tabelą bloku, poza blokiem kodu. Bloki promptów są czyste.
2. **N3.** Wiersz PUSH w tym raporcie opisuje stan rzeczywisty (niżej).

Bez zmian: prompt KONIEC (nie wiąże kartek z M10), negatywy, „Dołącz”, status. N2 to temat orkiestratora (kolejka).

**TESTY:**
- S-MACIERZ: `python3 -I narzedzia/macierz_zaleznosci.py check` daje DIFF RAZEM = 0.
- S-ZESTAW: `python3 -I narzedzia/skan_zestawu.py` daje polecenie (błąd) = 0.
- Wiek: bez liczby lat dziecka („young child”).
- Rekwizyty spoza źródeł: brak.

**BLOKADY:** brak.

**UWAGI:** na M10 na talerzu leży widelec. Nie dopisałem go, żeby brzmienie zostało takie samo jak w bloku 28 („a plate on a placemat and a mug with cutlery”), a M10 i tak jest dołączony. Jeśli orkiestrator chce widelec jawnie, trzeba go dopisać w blokach 26 i 28 razem.

**NASTĘPNY KROK:** Evaluator r2.

**DEPLOY:** nie dotyczy.
**PUSH:** wykonany razem z tym raportem w jednym commicie na claude/friendly-franklin-mn4e88. Hash podaje odpowiedź Operatora do orkiestratora.
