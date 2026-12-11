# RAPORT PROMPT UJ8-19_START r2 (Operator 0 USD)

Podstawa: EVAL_UJ8-19_START_r1.md (FAIL: drzwi i rozbite okno po prawej, 6-7 kawalkow kredy), karta UJ8-19 (K3, insert bez postaci, stan B), obrazy r1, UJ8-01 r3_lokalny i ref tablicy B v3. Bez generowania, bez sieci, bez wydatkow; rejestr wydatkow i licznik rund nietkniete.

## Przyczyna
Ref TABLICA_B v3 zawiera polke z kreda (kilka kawalkow), wiec model ja skopiowal mimo zakazu slownego. Drzwi nie ma w zadnym refie: pojawily sie z samego opisu "wall band"/prawej krawedzi bez wyraznego zakazu. Drzwi K1 sa za kamera K3.

## Zmiany
1. Prompt (prompty_P0_sc7_sc8.py, tylko UJ8-19_START): dopisane "same windows at the right"; "chalk ledge holds exactly TWO chalk sticks, one white and one yellow, and one sponge at its far right; ignore any sticks in the first image"; "No door visible anywhere in this shot; the right edge shows only the window wall, as in the accepted start frame, with the same window panes and no door leaf, no door frame and no handle". Avoid rozszerzone o drzwi i podzial okna. Cztery frazy ECHO-263 zachowane (pochodza z blokow pokoju/kamery, nietkniete).
2. Refy: TABLICA_B zastapiony nowym lokalnym wycinkiem TAB_B_POLE = ref_pochodne/WYC_TABLICA_B_pole.png (PIL, ramka 230,0,2354,1195 z tablica_B_v3.jpg, 2124x1195, 16:9; pole z rysunkiem i strzalka+ptaszkiem, bez polki, kredy, drzwi i okien) wraz z .meta.json; dopisany wpis w wycinki_P0.py (istniejace wycinki bez zmian: JEST). Drugi ref bez zmian: przyjety UJ8-01 r3_lokalny (zal, sama).
3. Przepisane przez skrypty: PROMPTY_P0_sc7_sc8.json i ZLECENIA_P0_sc7_sc8.json (--zapisz); roznice tylko w wierszu UJ8-19.

## Slowa
UJ8-19_START: 525 slow (poprzednio znacznie mniej; limit 650). Bez identyfikatorow wewnetrznych, nazw urzadzen/modeli i liczbowego wieku dziecka.

## Kontrole
- prompty_P0_sc7_sc8.py: OK (zapis JSON).
- zlecenia_seedream_G.py --zapisz / dry-run: bledy kompletnosci 0, zadania sieciowe 0; rejestr 11.303 USD bez zmiany.
- macierz_zaleznosci.py check: DIFF RAZEM = 0.
- skan_zestawu.py: polecenie (blad) 0.

## Ryzyko
Wycinek ma u gory pasek ramy tablicy; model moze go zdublowac, ale zal UJ8-01 narzuca kadr. Jesli r2 nadal da drzwi, kolejny krok to edycja lokalna 0 USD (kopia okien z UJ8-01).

Nie ruszano: zlecenia_seedream_G.py, REJESTR, LICZNIK, innych promptow (w tym UJ9-07/08, UJ8-09/17).
