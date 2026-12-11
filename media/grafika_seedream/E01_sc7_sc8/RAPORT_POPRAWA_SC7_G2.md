# RAPORT POPRAWA SC7 G2 (UJ8-08, 09, 11, 12, 15 START; ECHO-297)

Retusz lokalny 0 USD, bez generatora; rejestr, licznik, prompty i zlecenia nietknięte; stare pliki zostają. Samooceny nie wystawiam: następny krok to niezależny Evaluator.

| Klatka | Wynik |
|---|---|
| UJ8-09 START | NOWY PLIK: `UJ8-09_START_5.5_r3_lokalny.png` (+ maska, meta, `retusz_UJ8-09_r3.py`) |
| UJ8-12 START | NOWY PLIK: `UJ8-12_START_v6_lokalny.png` (+ maska, meta, `retusz_UJ8-12_v6.py`) |
| UJ8-08 START | wymaga płatnej rundy |
| UJ8-11 START | bez zmian retuszem (opcjonalnie runda) |
| UJ8-15 START | bez zmian (rekomendacja) |

## UJ8-09 (wada: rozmyty płaski biały przedmiot na końcu półki czytał się jak druga kreda)
Maska: wielokąt bloku. Przebarwienie i przyciemnienie (kształt i rozmycie zostają), bo trzy próby wypełnienia tłem (inpainting, profil poprzeczny, konwolucja ważona) dały widoczną jasną plamę, więc je odrzuciłem. Zmienionych pikseli: 5031, bbox x 2030-2148, y 1083-1145, poza stopą maski 0. Ryzyko: czyta się jako ciemny drugi kawałek gąbki; jasna kreska przy stopie tablicy zostaje.

## UJ8-12 (wada: pomarańczowa pozostałość kabla przy podstawie lampy, uwaga z v5)
Kabel wycięty w całości; blat interpolowany z czystych kolumn po bokach, nad y=584 tylko z prawej. Pikseli zmienionych vs v5: 672, poza maską 0, Vera (x<762) 0.

## UJ8-08 (wada: krzesła na metalowych rurkach, w innych klatkach drewniane)
Retusz nie wystarcza: przebarwienie nie zmieni kształtu (okrągłe rurki, kapturki). Propozycja do prompta: „wooden chairs with square dark-wood legs and a wooden back, same as in the ref; no metal tube frame”, dodać ref krzesła z UJ8-11.

## UJ8-11 (Marek patrzy w obiektyw; pusta ściana)
Ściana zgodna z bazą (włącznik, gładka). Wzrok: zmiana tęczówek ok. 18 px to malowanie twarzy, nie robię; wg ECHO-290 kosmetyka. Jeśli utrzymane: „Marek looks up-left at the board, not at the camera”.

## UJ8-15 (obca krawędź tablicy z kredami w rogu)
Ten sam element jest w zaakceptowanym UJ8-15 KONIEC; usunięcie tylko ze START zerwałoby ciągłość pary, a odtworzenie podłogi i listwy pod nim (ok. 1170x140 px) to inwencja. Rekomendacja: zostawić jako stały element pokoju. Jeśli ma zniknąć: runda pary S+K, „no blackboard or chalk in the foreground, bare floor at bottom-left”.

## Wady do rejestru
- UJ8-09: ciemny rozmyty przedmiot na końcu półki (po retuszu) do oceny.
- UJ8-08: krzesła metalowe vs drewniane (otwarta).
- UJ8-11: wzrok Marka w obiektyw (kosmetyka).
- UJ8-15: tablica w kadrze, wspólna z KONIEC (decyzja).
- UJ8-12: lampa ciemna vs UJ8-13, niska rozdzielczość natywna.
