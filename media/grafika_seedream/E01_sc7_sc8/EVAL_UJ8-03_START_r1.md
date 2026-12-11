# EVAL UJ8-03 START, runda 1/3 (paczka A, laboratorium)

**Werdykt: FAIL** (jedna poprawka niżej).

## Co przeczytałem i obejrzałem
Kartę UJ8-03 (KARTY_UJEC_P2.md: K1, plan średni Very, 3/4, patrzy w prawo, żółta kreda w prawej ręce, sama w kadrze), prompt i przekład UJ8-03 w PROMPTY_P0_sc7_sc8.json (Vera sama, jedna żółta kreda, druga biała usunięta; refy K1_TAB, TABLICA_B, VERA), bazy WYC_K1_tablica_krzesla i WYC_K1_drzwi_blat, referencję VERA_P2_35_glowny, RAPORT_FALA_paczkaA_r1.md, wpis w rejestrze, sam obraz.

## Ustalenia
- SHA-256 pliku = rejestr (5a0de3c6...7185), zgodne.
- Liczba postaci: 1, Vera. Twarz, włosy, granatowa bluzka zgodne z referencją. Pięć palców, usta zamknięte, żółta kreda w prawej ręce.
- Układ: okna z filarem, blat z lampą, tablica po prawej, drzwi po lewej: zgodne z K1/K3. Stan B (biała strzałka, żółty ptaszek) obecny.
- **Drzwi (zgłoszenie operatora): potwierdzone.** Baza K1 ma drzwi brązowe z ciemną ościeżnicą; tu skrzydło kremowo-białe z białą ościeżnicą. Przyczyna: do generacji nie podano K1_DRZWI (K1_TAB nie obejmuje drzwi), a prompt mówi tylko "wooden", bez koloru.
- Usterki dodatkowe: na półce tablicy dwie białe kredy (łamie "jedna biała"); czarny but na podłodze za krzesłem (wygląda jak druga osoba); widoczne jedno krzesło zamiast dwóch.
- Tekst/ikony/halo: brak liter i logo; napisy to kreski.

## Jedna poprawka (runda 2)
Dodać ref K1_DRZWI i zapis: "door leaf and frame in polished brown wood, never white; exactly one white chalk stick, none loose on the ledge" oraz do Avoid: "shoe on the floor, white door".
