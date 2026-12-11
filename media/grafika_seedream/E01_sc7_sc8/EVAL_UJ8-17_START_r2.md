# EVAL UJ8-17 START, runda 2/3

**Werdykt: FAIL** (jedna poprawka promptu; runda 3 ostatnia)

## Co przeczytałem
Kartę UJ8-17 i geografię laboratorium (`KARTY_UJEC_P2.md`, sek. 1 i 3), prompt UJ8-17_START w `PROMPTY_P0_sc7_sc8.json`, bazy `WYC_K1_pokoj_drzwi_tablica.png` i `WYC_K1_drzwi_blat.png`, referencje Very, Marka i tablicy B oraz obraz. Dopiero potem EVAL r1, RAPORT_NAPRAWA_PACZKA_A i RAPORT_FALA_paczkaA_r2.

## Kanon drzwi
Jedne drzwi z lewej (baza K1). Sek. 1 karty: K1 widzi ścianę południową z drzwiami, bliżej kamery niż środek. Zapis „w głębi na środku” w opisie UJ8-17 to nieścisłość karty, do poprawy w karcie, nie w obrazie. Drzwi na obrazie: jedne, zamknięte, brązowe. OK.

## Ustalenia
- **Okna (blokujące):** trzy okna z nocnym miastem na tylnej ścianie, gdzie baza K1 ma gładką ścianę. Okna mają być za kamerą. Przyczyna: LIGHT zawiera „dark windows with night city lights”.
- **Kreda (blokujące):** na półce tablicy dwie pary (biała+żółta), powinna być jedna.
- Dwie postacie, każda raz; twarze zgodne z referencjami; Marek tyłem z kartkami; stan tablicy B, drugie krzesło puste.
- Tekst, ikony, halo: brak czytelnego tekstu; halo lampy tylko naturalne.
- SHA-256 daf979a6… zgodne z rejestrem.

## Poprawka (runda 3)
W LIGHT usunąć „dark windows with night city lights” (dać „no window visible in the frame”); w SHOT: „solid plain wall behind the bench, no window, no sky, no city”; „exactly ONE white and ONE yellow chalk on the ledge, nothing else”; do Avoid: window, night cityscape, second chalk.
