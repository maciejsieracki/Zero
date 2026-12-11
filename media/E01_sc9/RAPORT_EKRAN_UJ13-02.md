# Raport: ekran portalu w UJ13-02 (ECHO-335)

Status: po operatorze, niezatwierdzone (czeka na Evaluatora i FC).

## Wynik
- Dwa obrazy ekranu (Seedream 5.5, po jednym wywołaniu, bez referencji obrazem): A (rozmyty szpitalny korytarz z noszami) i B (zamazana pierwsza strona gazety). Koszt 0,07 USD z limitu 0,40; wpis w rejestrze wydatków i logu.
- Nagłówek TE01 to OSOBNA warstwa (przezroczysty PNG, DejaVu Sans Bold, dwa wiersze, polskie znaki) z pliku naklad_sc9/TE01_pl.txt; jest też TE01_en.txt (propozycja z karty). Inny język: ten sam skrypt z `--jezyk en`.
- Klipy UJ13-02_ekran_A_lokalny_v1.mp4 i _B_ (0 USD); oryginał nietknięty. Ekran zmierzony z mediany 97 klatek, perspektywa, brzegi antyaliasowane; zachowane ziarno i migotanie klipu oraz jasność bieli ekranu.
- Pomiar: poza maską (ekran + 2 px, bbox 130,87-728,427, 196 806 px) zmienionych pikseli 0 w RGB i 0 różnych próbek YUV po kodowaniu na 97 klatkach. Brak halo (powiększenie x5, jasność x3). .meta.json: SHA, bbox, maska.
- Ostrzeżenie: kodowanie bezstratne (ok. 5,4 MB na klip, profil 4:4:4 Predictive); jeśli montaż go nie przyjmie, trzeba kodować stratnie i szum kodeka pojawi się poza maską.

## Co podano generatorowi (ECHO-306/307)
Strona portalu newsowego na cały kadr, bez laptopa i pokoju, malowane tło anime, zimna tonacja. Od góry: ciemny pasek ze zmyślonym znaczkiem, jedno duże zdjęcie na całą szerokość, szerokie PUSTE pole na nagłówek, kilka szarych linijek. A: celowo nieostry korytarz, nosze i wózek w tle, dwie rozmyte postacie w dali. B: nieostra gazeta, nieczytelny druk. Zakazy: tekst, cyfry, prawdziwe marki i tytuły, wyraźne twarze, krew. Runda 1.

## Uwagi dla Evaluatora
- B: nieczytelny nagłówek gazety przypomina pismo azjatyckie; A: rozmyte pseudo-napisy na plakacie.
- Nagłówek ma ok. 15 px wysokości w klatce 480p; czytelny.

## Nakładka TE01 w montażu dubluje się
Nakładka UJ13-02 w zloz_sc9_v3.sh (drawbox + drawtext) zakryje zdjęcie i zdubluje tekst. Propozycja dla montażu v4 (montażu nie zmieniałem): usunąć te dwie linie dla UJ13-02, użyć klipu _lokalny_v1; język zmieniać przez ponowne złożenie klipu z innym plikiem TE01. Wybór A lub B należy do właściciela po ocenie.
