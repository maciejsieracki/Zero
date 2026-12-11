# RAPORT_MONTAZ_T7

Obróbka lokalna (PIL/numpy/OpenCV), 0 USD, bez generatora. Oryginały nietknięte. Skrypt: montaz_T7.py. Każdy wynik obejrzany (Read).

| Klatka | Co zrobiono | Rozmiar | Uwagi |
|---|---|---|---|
| UJ10-03 v1 | Retusz plamy na podłodze (prawy dół): wypełnienie gładkim gradientem plus ziarno | 2560x1440 | Plama usunięta, podłoga spójna; brak śladów szwu przy podglądzie 1:1 w skali ekranu. |
| UJ10-04 v3 | Przycięcie do x=2510, skala do 2560 (przycięcie góry/dołu po 14 px) | 2560x1440 | 14. osoba usunięta, zostaje 13 osób, 2 telefony (osoby 5 i 10). Karty (KARTY_UJEC_wstawka_T7.md w. 227, BRIEF_GRAFIKI_E01_sc9_T7.md w. 105: "4. i 9.") wymagają poprawki na 5. i 10. (poza zakresem tej obróbki). |
| UJ10-05 v2 | Bez obróbki | oryg. | EVAL/FC: brak wymogu montażowego; uwagi (budynek z łukiem, cień) nieblokujące. |
| UJ10-06 v2 | Usunięte ikony paska stanu i linia home (lokalne wypełnienie) pod nakładkę 18:23 | 2560x1440 | Pasek nazwy i dymek zostają; czas 18:23 NIE nałożony (to etap nakładek). Pasek statusu wolny na prawo od notcha. |
| UJ10-07 v3 | Chłodny grading lewej strony (x<1300), kadr 1280x720 od x=1280 (y=520), 2x upscale | 2560x1440 | Wycina lewą dłoń; prawy kciuk z poświatą widoczny. Kadr bez lewej dłoni jest silnie ciemny po prawej (puste tło); to skutek zalecanego wycinka. Zimny grading wpływa dopiero na wycięty lewy pas. |

Wynik: bez problemów wymagających generatora. UJ10-07 to znacznie przybliżony kadr, upscale 2x daje miękkość linii.
