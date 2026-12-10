# EVAL FALA2A UJ11-05 START v1, r1

**Werdykt: FAIL** (dwa błędy ciągłości).

SHA-256 pliku (8d99f667...aa28a) zgodny z log_wywolan.jsonl. Refy w logu zgodne ze skryptem (K1 v2, M10_mirrored, Vera x2).

## Zgodne
- Jedna osoba; przejście puste, drzwi w głębi i lodówka zamknięte.
- Vera: blond z siwymi pasmami, niski kok, czarny żakiet, kremowa bluzka, czarne spodnie i buty; twarz zgodna z refem; usta zamknięte, wzrok na kubku; ręce poprawne.
- Pokój i światło jak K1; 3 kompletne krzesła, jeden kubek, pusty talerz, jedna mata, ścierka, chochla w garnku, pokrywka na blacie, bez krzesełka dziecięcego.
- Brak tekstu i obcych osób; wiek nie podany (ECHO-223).

## Błędy
1. Vera siedzi na LEWYM krześle (od strony przejścia), bokiem do stołu. Wymóg: tylne krzesło przed kredensem, twarzą do kamery; tylne stoi puste. Łamie ciągłość UJ11-06.
2. Przy talerzu dwa sztućce (widelec/nóż i łyżka); wymóg: jedna łyżka.

## Uwaga
Kubek na sztućce na stole pochodzi z K1, nie z promptu; przyjąć albo wykluczyć.

## Poprawka promptu
Dodać: "Vera sits ONLY on the back chair in front of the dresser, body square to the camera; the left chair stays EMPTY." Zmienić: "exactly ONE spoon beside the plate, no fork, no knife". Negatyw: "fork, knife, person on the left chair".
