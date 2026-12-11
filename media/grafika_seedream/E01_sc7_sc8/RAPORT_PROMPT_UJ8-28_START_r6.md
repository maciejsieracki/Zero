# RAPORT prompt UJ8-28 START, runda 6 (ECHO-285, ostatnia), Operator 0 USD

Bez generowania, sieci i wydatków. Przeczytano EVAL r5, raport r5, prompt i definicje refów; obejrzano wynik r5, M10_mirrored.png, wycinki okno_bez_plytek i stol_przejscie oraz klatkę UJ8-27 START (kamera równa, bez pochylenia).

## Diagnoza referencji
WYC_M10_okno_bez_plytek (przycięty z prawej do x=2480 bazy) nie zawiera kaloryfera ani wysokiego pasa płytek: pod oknem jest tylko goły tynk, blat i wąski pas płytek tuż za zlewem. M10 nie ma kaloryfera. Wycinek kuchenka_blat_lodowka też czysty. Nowy wycinek nie był potrzebny; nic nie dodano ani nie nadpisano w wycinki_P0.py. Referencje bez zmian (6 z 10).

## Zmiany w prompcie (tylko UJ8-28 START)
- Avoid: dodano "radiator, heater, tall tile panel", "full-length figures", "tilted camera".
- ROOM: "under the window only bare mustard wall and the sink counter; tiles only a narrow strip directly behind the sink".
- Kartki: "exactly 3 loose sheets plus the thick printout at the edge nearest the doorway".
- Kadr: "close two-shot, waist up, level camera as in the wide kitchen view"; CAMERA: "level and straight".
- Skrócone opisy ról refów 2 i 3 (bez zmiany treści), by zmieścić limit.
Zachowane: parkiet, firanka plus zasłona, kuchnia, blat, rekwizyty lodówki, stół.

## Wyniki
- Słowa promptu: 644 (limit 650). Koszt rundy 0,083 USD.
- prompty_P0 uruchomiony; ZLECENIA odświeżone przez --zapisz (zmieniona tylko klatka UJ8-28 START).
- Dry-run --tylko UJ8-28_START: rundy=5/6 gotowa; błędy kompletności 0; zadania sieciowe 0.
- macierz_zaleznosci check: DIFF RAZEM = 0. skan_zestawu: błąd 0.
- Nie ruszono zlecenia_seedream_G.py, rejestru wydatków, licznika rund ani promptów innych klatek.
