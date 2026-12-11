# EVAL UJ8-21 START, runda 2/3

**Werdykt: FAIL** (jedna poprawka, niżej).

## Co przeczytałem
Kartę UJ8-21 (`docs/produkcja/wideo/KARTY_UJEC_P2.md`), `EVAL_UJ8-21_START_r1.md` (FAIL: kuchenka gazowa), prompt `UJ8-21_START` w `PROMPTY_P0_sc7_sc8.json`, referencje: baza `WYC_M10_stol_przejscie` (katalog `ref_pochodne`) i twarz Marka (`DABROWSKI_P2_41_glowny.jpg`); obejrzałem obraz; dopiero potem `RAPORT_FALA_paczkaC_r2_UJ13-05_r3.md` i rejestr wydatków.

## Ustalenia
- **Poprawione względem r1:** kuchenka elektryczna z płaskimi spiralami, czajnik czarny, garnek z pokrywką.
- **Błąd (zgłoszenie operatora potwierdzone):** w lewym górnym rogu widać szafkę wiszącą (front z gałką) oraz skośną krawędź okapu pod nią. Prompt wprost zabrania obu (ROOM, Avoid). Nie jest to artefakt kadru, tylko wprowadzony element; zbiega się z lewym brzegiem, który karta każe mieć pusty.
- Postacie: jedna osoba. Twarz, włosy, koszula, spodnie zgodne z referencją; usta zamknięte, wzrok w dół, 3/4. Vera poza kadrem.
- Układ zgodny z bazą (lodówka z koszem, puste krzesełko, przejście, drzwi zamknięte, kredens, okno, zlew, krzesło od strony przejścia puste).
- Uwaga drobna: w ręku 2–3 kartki, a na stole leży dodatkowy arkusz (prompt zabrania). Ręka trzymająca niejednoznaczna.
- Tekst, ikony, halo: brak.
- SHA-256 pliku bd0378c3…b45a zgodne z rejestrem.

## Poprawka (jedna)
Do ROOM/SHOT dopisać: „Top-left corner of the frame shows only plain wall and ceiling above the stove: no cabinet, no hood, no shelf”; do Avoid: „cabinet or hood edge at frame top-left, extra sheet on the table”.
