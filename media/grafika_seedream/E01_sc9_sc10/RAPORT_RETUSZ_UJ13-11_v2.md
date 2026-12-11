# Raport: retusz lokalny UJ13-11 START (v2_lokalny_v2)

Koszt: 0 USD. Bez generacji, bez publikacji. Narzędzia: PIL, numpy, OpenCV.

## Wynik
- Wejście: `E01_SC09_UJ13-11_start_v2.png` (nie ruszone), SHA-256 `c14160fe8dcdb2b821efa3cf342d8f18bcc753b8020cdc68cd01ff3af8206ee1`.
- Wyjście: `E01_SC09_UJ13-11_start_v2_lokalny_v2.png`; maska `_maska.png`; metadane `.meta.json` (SHA-256 wyjścia i maski); skrypt `retusz_UJ13-11_v2.py`.
- Poprzednie pliki (v2, v2_lokalny) nie nadpisane.

## Metoda
Odbicie potraktowano jako gładki dodatek koloru w równoległoboku. Wartość na brzegu to skok koloru po obu stronach krawędzi (mediany), wnętrze wypełnione harmonicznie. Odjęto go miękką maską (rozmycie 3 px). Dodano korektę jasnej listwy przy górnej krawędzi. Światła budynków, okna, ziarno i kurz na szybie pochodzą z oryginału, bez łaty i bez rozmycia.

## Liczby
- Bbox maski: patrz meta.json (obszar szyby wokół odbicia).
- Zmienione piksele poza maską: 0 (sprawdzone po zapisie).
- Elementy stałe (ramy okna, lampy poza odbiciem): bez zmian.

## Stan
Ocenę wizualną pozostawiam Evaluatorowi. Przy powiększeniu możliwy słaby jasny ślad w dolnej części dawnego prostokąta.
