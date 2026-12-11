# Raport: ekran UJ13-02, wariant A, wersja v2 (jasność)

Status: po operatorze, niezatwierdzone (czeka na FC). Koszt 0 USD, praca lokalna.

## Wynik
- Nowy klip `wideo/UJ13-02_ekran_A_lokalny_v2.mp4` + `.meta.json` (SHA-256, parametry, luma). v1 nietknięty.
- Skrypt `montaz/ekran_UJ13-02_zloz.py`: nowa opcja `--jasnosc G` (domyślnie 1.0 = zachowanie v1; G różne od 1 zapisuje `_v2`). Użyto G = 1.30 (25% dało lumę 152, za mało; 1.30 dopasowuje oryginał).
- Luma w masce (97 klatek): oryginał 160,5; v1 122,0; v2 158,4. Piksele >=250: 0,0001% (bez przepaleń). Ziarno czasowe zachowane (odch. std. w czasie 2,09 wobec 1,71 w v1).
- Poza maską: 0 różnych próbek Y i chrominancji (97 klatek), pierścień 8 px: 0 próbek Y. Uwaga: po dekodzie do RGB ok. 420 pikseli na krawędzi maski (do 1 px) różni się przez interpolację chrominancji 4:2:0; identycznie w v1.
- Nagłówek TE01 nadal osobną warstwą z pliku języka (PL bez zmian).

## EN
Zawijanie wyważone: „MYSTERIOUS ILLNESS IN MEN” / „— THIRD CASE IN BERLIN.” (koniec bez sieroty). Sprawdzono funkcją warstwy; klip EN nie był składany.

## Uwagi
Wariant B nietknięty. Maska i warstwa PL bez zmian bajtowych.
