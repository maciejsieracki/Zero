# EVAL FALA2A UJ11-05 START v1, r1 (Evaluator niezależny)

**Werdykt: FAIL** (dwa błędy ciągłości; reszta poprawna).

SHA-256 pliku (8d99f667...aa28a) zgodny z log_wywolan.jsonl (wiersz UJ11-05_START_v1). Refy w logu: K1 v2, M10_mirrored, Vera glowny i 3_4_prawo, zgodne ze skryptem. Prompt z briefu (blok 5) z poziomem skrótu.

## Zgodne
- Jedna osoba, doorway i korytarzyk puste, drzwi w głębi zamknięte, lodówka zamknięta, uchwyt z prawej.
- Vera: blond z siwymi pasmami, niski kok, czarny żakiet, kremowa bluzka, czarne spodnie i płaskie buty; twarz zgodna z refem; usta zamknięte, wzrok na kubku, bez kontaktu z kamerą; ręce poprawne.
- Pokój i światło jak K1: kuchenka z lewej, KA, okno granatowe, 3 kompletne krzesła, jeden kubek, jeden talerz pusty, jedna mata, jedna ścierka, chochla w garnku, pokrywka na blacie, bez krzesełka dziecięcego.
- Brak tekstu i obcych osób; wiek nie padł (ECHO-223).

## Błędy
1. **Miejsce Very:** siedzi na LEWYM krześle (od strony przejścia), bokiem do stołu. Wymóg: tylne krzesło przed kredensem, twarzą do kamery. Tylne krzesło puste. Łamie ciągłość UJ11-06 (Vera na tylnym krześle, Aga z lewej).
2. **Sztućce:** przy talerzu leżą dwa (widelec/nóż i łyżka); wymóg: dokładnie jedna łyżka.

## Uwaga
Kubek na sztućce na stole to rekwizyt z K1, nieobecny w prompcie; przyjąć albo wykluczyć.

## Poprawka promptu
Dodać: "Vera sits ONLY on the back chair in front of the dresser (the middle-right chair), body square to the camera; the left chair on the doorway side stays EMPTY and pushed slightly out." Zmienić: "exactly ONE spoon and NOTHING else beside the plate, no fork, no knife". Do negatywu: "fork, knife, person on the left chair".
