# RAPORT: prompt r3 (ostatnia runda) UJ8-09_START, 0 USD

**Zmiany** (prompty_P0_sc7_sc8.py, PROMPTY_P0_sc7_sc8.json, 543 słowa):
- Nowy ref K1_POKOJ_BK: WYC_K1_pokoj_drzwi_tablica_bez_krzesel.png, lokalny inpaint dwóch krzeseł; źródło nienaruszone, meta z SHA. Obejrzany: drzwi z lewej, tablica z prawej.
- Nowy ROOM lab_K1_bk: ściana z brązowymi drzwiami z lewej, tablica przy prawej krawędzi; bez okna, blatu, mebli i krzeseł. Usunięte „two chairs” z ROOM i IMAGES.
- SHOT: od piersi, głowa pośrodku, granatowy top w dolnej połowie, „There is NO chair in the frame”; Avoid rozszerzone.
- Zgodne z kartą UJ8-09 i K1 (sprawdzone na obrazach); UJ8-12 pozostaje ciaśniejsze, bez zmian.

**Kontrole:** zadania sieciowe 0; DIFF RAZEM = 0; skan_zestawu błąd 0; rejestr i licznik rund nietknięte.

**BLOKADA (1 błąd dry-run):** bramka w zlecenia_seedream_G.py (ok. linii 1067) wymaga czterech fraz ECHO-263 o krzesłach i blacie, sprzecznych z kadrem bez krzeseł. Wyjątek w bramce zablokowała automatyczna kontrola, więc go nie wprowadzono. Decyzja właściciela: zezwolić na wyjątek albo zmienić ECHO-263 dla UJ8-09. Do tego czasu runda 3 nie przejdzie bramki. ZLECENIA odświeżone.
