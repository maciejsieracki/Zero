# EVAL UJ8-17 START, runda 1/3

**Werdykt: FAIL** (jedna poprawka promptu)

## Co przeczytałem
Kartę UJ8-17 i geografię K1 (`KARTY_UJEC_P2.md`), prompt i uwagę ECHO-263 w `PROMPTY_P0_sc7_sc8.json` oraz `ZLECENIA_P0_sc7_sc8.json`, bazę `WYC_K1_drzwi_blat.png` i obraz. Dopiero potem `RAPORT_FALA_paczkaA_r1.md` i rejestr wydatków.

## Ustalenia
- **Drzwi: dwoje.** Duże brązowe po lewej (z bazy K1) oraz drugie w głębi na środku. Karta i prompt: jedna para drzwi, zamknięte. Błąd blokujący.
- **Okna:** dwa okna z filarem po lewej, na miejscu drzwi/ściany z bazy K1, której okna są poza kadrem. Zgodne z planem G („dwa okna”), niezgodne z bazą. Samo w sobie nieblokujące, ale zmienia geometrię K1.
- Dwie osoby, każda raz. Vera siedzi, profil w prawo, usta zamknięte, blond włosy, granatowa bluzka, spokojna twarz zgodna z referencją. Marek tyłem z kartkami, koszula i czarne spodnie zgodne.
- Tablica po prawej, stan B (biała strzałka, żółty ptaszek), po jednej kredzie (biała i żółta) na półce. Drugie krzesło puste.
- Tekst, ikony, halo: brak czytelnego tekstu (tylko kreski na tablicy), brak halo.
- SHA-256 815874b2… zgodne z rejestrem (runda 1). Koszt: rejestr 0,067 USD, raport podaje 0,059. Rozbieżność drobna.

## Poprawka (runda 2)
Przyczyna: SHOT pisze „background centre the wall with the plain wooden door”, a CAMERA — drzwi po lewej. Usunąć z SHOT drzwi w tle i dodać „exactly ONE door in the whole room, at frame-left; the far wall behind Marek has NO door”. Dopisać „second door” do Avoid.
