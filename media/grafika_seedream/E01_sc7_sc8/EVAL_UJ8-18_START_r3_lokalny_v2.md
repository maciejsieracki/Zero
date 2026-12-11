# EVAL UJ8-18 START r3, retusz lokalny v2 (0 USD)

**Kolejność lektury:** karta i prompt UJ8-18 (PROMPTY_P0), przyjęte UJ8-17 START r3 i KONIEC r2, v1 i v2 (całość 1:1, powiększenia 3-10x: oko, półka, nogawka, but), diff pikseli; dopiero potem RAPORT_RETUSZ v2 i EVAL v1.

**SHA-256:** wejście v1 dd95b3e5... i wynik 6a15495b... zgodne z meta.json.
**Diff v1→v2:** 2684 pikseli, dokładnie trzy skupiska (oko 21 px, półka 430 px, nogawka 2233 px), bbox [1513,374,1779,957]; poza nimi 0 zmian. Brak nowych obiektów, tekstu, halo.

**Werdykt: PASS-WITH-NOTES**

**Poprawa względem v1:**
- Wzrok: tęczówka przesunięta ku Verze (w lewo), biel po prawej; w 1:1 spojrzenie czytelne jako boczne, nie w obiektyw; naturalne, bez artefaktu. Przy 9 px oka to maksimum rozsądnego.
- Półka: ciemna smuga prawie zniknęła; został słaby, jaśniejszy, gładszy placek (widoczny przy 3x).
- Nogawka: pasek wyraźnie ciemniejszy, w 1:1 prawie niewidoczny.

**Uwagi:**
1. Głowa nadal 3/4, nie profil (prompt dopuszcza profil lub twarz ukrytą); ryzyko dla wideo niskie-umiarkowane.
2. Przy 7x przy cholewce buta mały ciemniejszy klin od retuszu paska; w 1:1 niewidoczny.
3. Resztka jaśniejszego paska na wys. ok. y612-680 (słaba).
4. Ciągłość z UJ8-17 (pokój, tablica, poza Very) bez zmian względem v1.

**Zalecenie: przyjąć v2.** Nie gorszy od v1 w żadnym punkcie, lepszy w wzroku, półce i nogawce.
