# RAPORT POPRAWA SC8 G1 (retusz lokalny, 0 USD)

Zakres: 9 klatek sc. 8 ze statusem Z ZASTRZEŻENIEM (AUDYT_KOMPLETU_SC7-10). Źródła zastrzeżeń: FC_PACZKI_D_E_r1, FC_SC8_r2, EVAL-e. Skrypt: `retusz_SC8_G1.py`. Oryginały nietknięte; nowe pliki w `wyniki/przejecie/`, każdy z `.meta.json` (SHA-256 wejścia, wyniku i maski, bbox, liczba pikseli) i `_maska.png`. Pikseli zmienionych poza maską: 0 we wszystkich trzech. Układ sali, telebim, szafa, okna, postać Marty (twarz, kok, kurtka) bez zmian.

| Klatka | Zastrzeżenie | Działanie | Plik |
|---|---|---|---|
| UJ9-01 START r2 | dwa puste biurka na 1. planie (karta: zajęte) | do rundy płatnej (nowe postaci) | brak |
| UJ9-02 START r2 | głowa bliżej profilu, rękawy, kolor bluzki | do rundy płatnej (poza/anatomia, strój) | brak |
| UJ9-03 START r1 | kartka na styku konsol (karta: bez kartki) | RETUSZ: kartka usunięta, blat odtworzony | `UJ9-03_START_5.5_r1_lokalny.png` |
| UJ9-04 START r1 | dłoń przed słuchawką, drugi aparat z lampką | nie wykonano: dłoń to anatomia; sam aparat w tle zostaje (nieblokujący) | brak |
| UJ9-06 START r2 | wyraźne 3/4, słuchawka, zmarszczki twarzy | do rundy płatnej (twarz/poza) | brak |
| UJ9-09 START v2 | szew pionowy, cyjanowy pas, ślady retuszu ust/panelu | nie wykonano: to już drugi retusz; trzeci pogłębi ślady, wątpliwy zysk | brak |
| UJ9-13 START r2 | gest i wysokość kamery tylko częściowo wg karty | do rundy płatnej (poza, kadr) | brak |
| UJ9-14 START r1 | szklane drzwi z klamkami w oknach (zakaz) | RETUSZ: dolna część drzwi zastąpiona panelami okna | `UJ9-14_START_5.5_r1_lokalny.png` |
| UJ9-14 KONIEC r2 | to samo, identycznie jak w STARCIE | RETUSZ: ta sama operacja (ciągłość START-KONIEC) | `UJ9-14_KONIEC_5.5_r2_lokalny.png` |

Pliki w `wyniki/przejecie/`. Liczby: maska 2520 px (03), 32550 px (14 START), 32970 px (14 KONIEC).

## Uwagi do oceny (EVAL/FC jeszcze nie było)
- 03: przy krawędzi oparcia krzesła minimalna ciemna plamka po wypełnieniu; drugi aparat między monitorami zostaje (poza zapisem karty, nieblokujący).
- 14: próg drzwi (górna ramka i nadproże) zostaje, zmieniona dolna część; w START zostaje mała klawiatura sąsiadki (nieusuwana, ciągłość z KONIEC).
- Nowe wersje nie są jeszcze przyjęte formalnie (brak EVAL i FC).

## Do rundy płatnej
- UJ9-01: brakujące osoby przy biurkach.
- UJ9-02: poza głowy, rękawy, kolor bluzki.
- UJ9-06: poza 3/4, słuchawka, zmarszczki.
- UJ9-13: gest, wysokość kamery.
- UJ9-04 (dłoń) i UJ9-09 (szew/pas): opcjonalnie, niski priorytet.
