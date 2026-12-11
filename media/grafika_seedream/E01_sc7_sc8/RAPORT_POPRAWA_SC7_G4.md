# RAPORT POPRAWA SC7 G4 (ECHO-297), klatki UJ8-23K, 24K, 27S, 27K, 29S

Metoda: retusz lokalny 0 USD (`retusz_SC7_G4.py`), źródła nietknięte. Oceny nie wydaję; następny krok to niezależny Evaluator. Zasady: WYBORY_TRWALE, „Zasady oceny klatek”.

| Klatka | Wada (EVAL/FC) | Wynik |
|---|---|---|
| UJ8-23 KONIEC r2 | brak trzeciej kartki; krzesło nieodsunięte | NOWY PLIK `UJ8-23_KONIEC_5.5_r2_lokalny.png` (+ meta, maska): dołożona trzecia kartka. Krzesło: wymaga rundy |
| UJ8-24 KONIEC r1 | Vera patrzy w garnek, nie na Agę | WYMAGA RUNDY |
| UJ8-27 START r1 | dwie kartki zamiast trzech | NOWY PLIK `UJ8-27_START_5.5_r1_lokalny.png` (+ meta, maska) |
| UJ8-27 KONIEC r2 | wzrok Very lekko ponad Agą | BEZ ZMIAN (kosmetyka, pomijalne) |
| UJ8-29 START r1 | łyżka Very uniesiona | WYMAGA RUNDY |

## Liczby ze skryptu
- 23K: 4239 pikseli zmienionych, bbox [1659,983,1828,1023], poza maską 0. SHA wejścia d0a9e2ec…, wyniku 38085e5f….
- 27S: 4354 pikseli, bbox [1798,964,1958,1018], poza maską 0. SHA wejścia 18f67d69…, wyniku a2903a63….
- Postacie nietknięte (maski leżą wyłącznie na blacie stołu).

## Jak powstała kartka
Kopia czworokąta istniejącej kartki (obrót, skala 0,75, krawędź rozmyta, cień 28%) w wolnym miejscu blatu. Obejrzane w powiększeniu: brak plamy i resztek; ograniczenie: to kopia, więc linie „tekstu” powtarzają się, widoczne tylko z bliska.

## Wady do rejestru
- 23K: krzesło przy stole nie odsunięte (karta: odsunięte). Retusz nie wystarcza: przesunięcie krzesła wymaga przerysowania podłogi, cienia i stołu.
- 24K: spojrzenie Very. Retusz nie wystarcza: obrót głowy to zmiana anatomii. Poprawka promptu: „Vera turns her head and looks down at Aga with a gentle smile”.
- 29S: łyżka uniesiona ukośnie; retusz nie wystarcza (wymaga przerysowania dłoni i przedramienia). Poprawka promptu: „spoon hangs straight down at her side, tip pointing to the floor, forearm relaxed”.
- 29S (uwaga, nie do poprawki): Aga na prawym przedramieniu Marka (karta: lewe); kredens znika i wraca w ciągu UJ8-27 do 29.
- 23K/27S: odstępstwa talerza i czajnika między START i KONIEC to drobne wyposażenie, bez działania.

## Do Evaluatora
Porównać 23K i 27S z poprzednimi wersjami; ocenić, czy kartka nie wygląda na wklejoną. Stare pliki zostają w repo.
