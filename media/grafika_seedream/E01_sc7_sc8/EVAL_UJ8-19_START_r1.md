# EVAL UJ8-19_START r1 (Evaluator)

Plik: wyniki/przejecie/UJ8-19_START_5.5_r1.png. SHA-256 zgodny z rejestrem (aecc2610...e17e9).
Kolejność lektury: karta UJ8-19 (K3, insert bez postaci), prompt i ref TABLICA_B, baza K1, UJ8-01 r3_lokalny, obraz, potem raport.

## Werdykt: FAIL

## Ustalenia
1. Kluczowe: po prawej, w pasie okiennym, pojawiły się brązowe drzwi z klamką i ościeżnicą, a okno jest rozbite na dwa mniejsze. W UJ8-01 (ta sama kamera) są tam tylko okna, a w K3 patrzącym na północ drzwi (ściana południowa, za kamerą) nie mają prawa być w kadrze. Błąd układu pomieszczenia i ciągłości.
2. Kreda na półce: widać co najmniej 6-7 kawałków, w tym dwie żółte i kilka białych. Wymagane: jedna biała i jedna żółta. Model skopiował półkę z refa mimo zakazu w prompcie.
3. Stan B poprawny: dodana biała strzałka i żółty ptaszek między środkowymi prostokątami, reszta schematu zgodna z refem.
4. Pozostałe: ramka tablicy i krzesła dwa, stół tylko pod lewą ścianą, bez postaci, tekstu i ikon; jedna kupka kartek (lekko rozłożona względem UJ8-01, drobiazg).

## Jedna poprawka
Dodać do promptu: "no door visible anywhere in this shot; the right edge shows only the window wall, as in the accepted start frame" oraz "chalk ledge holds exactly two sticks, one white one yellow, ignore the sticks in the first image"; ewentualnie lokalna edycja usuwająca drzwi i nadmiar kredy.
