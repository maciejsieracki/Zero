# RAPORT POPRAWA SC7 G1 (ECHO-297): UJ8-02S, 03S, 04S, 07S, 07K

Metoda: retusz lokalny 0 USD, skrypt `retusz_SC7_G1.py` (PIL/numpy/OpenCV). Źródła nietknięte, nowe pliki z `.meta.json` (SHA-256 wejścia i wyjścia, bbox maski) i `_maska.png`. Liczby pikseli ze skryptu. Własnych wyników nie uznaję za przyjęte: następny krok to niezależny Evaluator.

| Klatka | Wynik | Nowy plik (wyniki/przejecie/) |
|---|---|---|
| UJ8-02 START r3 | bez zmian | brak |
| UJ8-03 START r2 | nowy plik | UJ8-03_START_5.5_r2_lokalny.png |
| UJ8-04 START r3_lokalny | bez zmian | brak |
| UJ8-07 START r2_lokalny | nowy plik | UJ8-07_START_5.5_r2_lokalny_v2.png |
| UJ8-07 KONIEC r2 | nowy plik (częściowo) | UJ8-07_KONIEC_5.5_r2_lokalny.png |

## Zmiany (maska, piksele zmienione, poza maską 0)
- **03S:** otwarta szuflada blatu z wymyśloną kredą zamknięta (front i wnęka w kolorach z UJ8-02/18). Jedna maska, 14302 px. Powiększenie: bez plamy i szwu, front płaski jak w UJ8-02. 
- **07S:** (a) biała czapka kredy Very przekolorowana na żółty, 161 px; (b) żółty czubek za pięścią Marka usunięty, 152 px (razem 313). Przy powiększeniu 14x przy pięści Marka zostaje pomarańczowy pikselowy ślad; przy 4x niewidoczny.
- **07K:** dwa nadmiarowe białe elementy na końcu półki zdjęte łatą z czystego odcinka tej samej półki, 1292 px. Półka ciągła; zostały żółta kreda, biała kreda i gąbka.

## Bez zmian
- **02S:** krzesła stłoczone przy parze (część nóg Marka) dziedziczone z bazy; usunięcie wymagałoby dorysowania nóg i podłogi. Anatomia poprawna, pomieszczenie zgodne. Poza tym profil zamiast 3/4 i zbędne żółte linie tablicy (kosmetyka).
- **04S:** jedyna uwaga to szeroki odstęp okien, niewidoczny dla widza.

## Wady do rejestru
1. UJ8-07 KONIEC: stopy Marka ucięte dolną krawędzią kadru. Retusz nie wystarcza (trzeba narysować stopy i podłogę). Propozycja promptu dla płatnej rundy: „kadr nieco szerszy u dołu, obie postacie siedzą, buty Marka w całości w kadrze; reszta bez zmian".
2. UJ8-07 KONIEC: ława z lampą i papierami szersza niż na starcie (cecha kadru, bez poprawki).
3. UJ8-03 START: Vera w profilu, nie 3/4 (kosmetyka wg zasad oceny, bez rundy).
4. UJ8-02 START: krzesła przy parze zasłaniają nogi Marka; jeśli właściciel zechce, runda z promptem „dwa krzesła pod tylną ścianą, daleko od pary".

## Kontrole
macierz_zaleznosci check: DIFF RAZEM = 0. skan_zestawu: bez błędów (polecenie (błąd) 0). Płatnych wywołań: 0; REJESTR_WYDATKOW, LICZNIK_RUND, prompty i ZLECENIA nietknięte.
