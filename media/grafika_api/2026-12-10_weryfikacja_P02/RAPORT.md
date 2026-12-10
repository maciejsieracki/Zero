# GRAF-API-002-weryfikacja-P02: raport

STATUS: FC PRZYJĘTA Z KOREKTĄ (ocena rzetelna po korekcie 4 werdyktów, bez powtórki węzłów)
DOMAIN: grafika / weryfikacja klatek
TEMAT: GRAF-API-002-weryfikacja-P02 (węzły a–d + FC)
GOAL: każda z 16 klatek START paczki 02 ma niezależny werdykt z dowodem na obrazie, potwierdzony przez Final Control.

WYNIK (po FC): 15 BLOCK, 1 WAIT, 0 CLEAR. Żadna klatka paczki 02 nie jest gotowa do Wideo.
- BLOCK: UJ8-02, -03, -05-06, -08, -09, -13, -15, -16, -17, -18, -21; UJ9-01, -03, -15, -17
- WAIT: UJ8-14 (sprzeczność briefu i karty co do rozstawu krzeseł; rozstrzyga orkiestrator z właścicielem)
- Werdykty zmienione przez FC: UJ8-05-06 WAIT→BLOCK, UJ8-16 WAIT→BLOCK, UJ9-15 CLEAR→BLOCK, UJ9-17 CLEAR→BLOCK.
- Najsłabszy węzeł: d (przepuścił jako CLEAR klatki z uwagami przypisanymi do rejestru).
- Nowe błędy spoza rejestru: 4 (FC_P02.md, punkt 7). Idą do osobnego tematu aktualizacji reguł (rejestr, checklisty, instrukcja).
- Pytania do decyzji: rozstaw krzeseł w K4; próg szerokości ust K-17 w planach średnich; czy paczki mają zawierać pliki natywne, maski i prompty z SHA.

PLIKI: ZLECENIE.md, EVAL_P02_a.md, EVAL_P02_b.md, EVAL_P02_c.md, EVAL_P02_d.md, FC_P02.md.
KOSZT: 0 USD (bez API obrazowego).
DEPLOY/PUSH: NIE WYKONANO (wyniki na claude/grafika-api; scala orkiestrator).
