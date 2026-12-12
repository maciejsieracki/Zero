# FC: końcówka UJ9-13, etap 0B (ECHO-384/385)

**Werdykt: ZWROT** (etap 0 USD jest niepełny i niegotowy do płatnej generacji; STOP operatora słuszny).

## Sprawdzone od zera
- SHA klatek 1437, 1438, UJ9-14 START i montażu v8 zgadzają się z meta. Podgląd obejrzany: 1437 to Tomek, 1438 to Marta, a przy lewym biurku z telefonem siedzi operator.
- Koszt 0 USD. DIFF RAZEM = 0, skan zestawu exit 0.
- Limit 1,30 USD właściciel podał w ECHO-384. Brakuje jego zgody na wyjątek od ECHO-385 (wariant A).

## Braki
1. Nie ma poprawionej klatki startowej bez operatora ani jej EVAL i FC. Wpis w `bramka_klatek.py` nadal wskazuje stary START r2.
2. Nie ma promptu klipu: ruch Marty w lewo do pozycji z UJ9-14 START, puste stanowisko.
3. Nie ma dry-runu ani kosztorysu rund.
4. Nie ma pytania do właściciela z obiema klatkami (startową i końcową).

ECHO-380/381 dotyczą kuchni sc7. Tu stosuje się z nich tylko zasada „najpierw 0 USD”, i jest spełniona.
