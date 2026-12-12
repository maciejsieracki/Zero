# FC: końcówka UJ9-13, etap 2 (klatka startowa kl1438 v1 + dry-run)

**Werdykt: ZWROT** (klatka nie jest gotowa jako pierwsza klatka klipu; płatna generacja wstrzymana).

## Sprawdzone od zera
- SHA wejścia c61c2af9…, wyniku fd8f1355…, końca 8346eb20… (= UJ9-14 START) zgodne. Maska 22180 px, 0 pikseli zmienionych poza maską (własny skrypt).
- Podgląd przed/po obejrzany: mglista łata za prawym monitorem, nierówna krawędź blatu, krzesło usunięte, a w UJ9-14 START stoi puste krzesło. Potwierdzam FAIL Evaluatora.
- Dry-run bez sieci i klucza, 0 USD, plan 3 x 0,405 = 1,215 USD ≤ 1,30 USD. Limit właściciela jest w ECHO-384, wyjątek kl1438 w ECHO-386.
- DIFF RAZEM = 0, skan_zestawu exit 0.

## Do poprawy przed klipem
1. Retusz v2 (ostatni lokalny): tło z sąsiednich rzędów, blat jedną linią, puste odsunięte krzesło jak w UJ9-14. Przy FAIL: edycja do 0,20 USD.
2. Odbiór nowej klatki w `bramka_klatek.py` (dziś stara r2) i zmiana `first_frame` w spec.

ECHO-380/381 dotyczą kuchni sc7; tu obowiązuje z nich tylko zasada „najpierw 0 USD” i jest ona spełniona.
