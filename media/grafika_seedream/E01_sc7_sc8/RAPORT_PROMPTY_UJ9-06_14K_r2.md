# RAPORT PROMPTY UJ9-06 START r2 i UJ9-14 KONIEC r2

Zmieniono wyłącznie dwa prompty w prompty_P0_sc7_sc8.py (oraz wygenerowane z niego JSON-y). Bez generacji, sieci i wydatków; rejestry i bramka nietknięte.

## UJ9-06 START r2 (442 słowa) wg EVAL_UJ9-06_START_r1 (FAIL, smartfon zamiast słuchawki)
- "handset" zastąpiono: "black corded desk-telephone handset with a coiled spiral cord, pressed to her right ear", w prawej ręce, widoczna tylko krawędź za policzkiem.
- UJ9-05_START (wynik r1, wyniki/przejecie/UJ9-05_START_5.5_r1.png) dodano jako wejście zależne (zal, obraz 4) zgodnie z konwencją pliku; prompt mówi, że służy tylko do rekwizytu, tło zostaje gładkie.
- Avoid: dopisano "smartphone, mobile phone".
- Obejrzany UJ9-05_START: czarna słuchawka z przewodem spiralnym, zgodna z opisem.

## UJ9-14 KONIEC r2 (503 słowa) wg EVAL_UJ9-14_KONIEC_r1 (FAIL, złe biurko)
- Marta przy własnym, PRAWYM biurku: przysunięte krzesło, ręce na klawiaturze, długopis na biurku, jej telefon przy prawym monitorze.
- LEWE biurko z telefonem z zieloną lampką puste (jedyne puste w kadrze), krzesło odsunięte.
- Dodano: okna z prawej to zwykłe szyby bez drzwi; Avoid: Marta przy lewym biurku, szklane drzwi, ościeżnica, klamki w oknach.
- Obejrzany obraz r1 potwierdza błąd (Marta przy lewym biurku, drzwi w oknach).
- Prompt lab: nie dotyczy (sala), ECHO-263 bez zmian.

## Kontrole
- Walidator: limit 650 spełniony (max 650 w innej klatce), bez identyfikatorów, nazw urządzeń, modeli i wieku dziecka w treści.
- Dry-run zleceń: błędy kompletności 0, zadania sieciowe 0.
- macierz_zaleznosci.py check: DIFF RAZEM = 0.
- skan_zestawu.py: błąd 0.
- Zapisano: prompty_P0_sc7_sc8.py --zapisz oraz zlecenia --zapisz (ZLECENIA_P0 był nieaktualny, jak przy UJ9-08).
