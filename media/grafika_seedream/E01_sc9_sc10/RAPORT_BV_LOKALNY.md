# RAPORT BV lokalny (retusz 0 USD)

Retusz lokalny dwóch obrazów gabinetu Very, bez generacji i bez wywołań API (opencv, numpy). Skrypt: `retusz_BV_lokalny.py`. Oryginały nietknięte. Werdykty PWN z EVAL_BV1 i EVAL_BV2, wady z RAPORT_BV1-4.

## BV1 (przed, r2) -> `E01_SC10_BV1_gabinet_Very_przed_r2_lokalny.png`
Tylko korekta koloru (wada 3: ciepła podłoga i plama od korytarza). Podłoga i plama światła ochłodzone (przesunięcie a/b w Lab w stronę zimnego, chroma ok. 0,72, plama silniej). Drzwi, pudło A, pudło B, walizka, biurko, krzesło, ściany i półka poza maską (wycięte wielokątami, krawędź zmiękczona).
Maska: obszar podłogi bez obiektów, bbox 215,962,2270,1440, 634344 px. Zmienione poza maską: 0.

## BV2 (w trakcie, r1) -> `E01_SC10_BV2_gabinet_Very_w_trakcie_r1_lokalny.png`
Brief (sek. 8, P3-D12, wariant A) wymaga dla BV2: 1 ramka + 2 jaśniejsze prostokąty. Obraz miał trzy. Dolny prostokąt na lewej ścianie (ok. x 419-513, y 493-653) zamalowany: niska częstotliwość z inpaintingu otoczenia, faktura z sąsiedniego, czystego fragmentu ściany. Do tego ten sam grading podłogi i plamy co w BV1.
Maska: suma zamalowania i gradingu, 659093 px; bbox zamalowania zapisany w meta. Zmienione poza maską: 0.

## Pliki wyjściowe
Dla każdego obrazu: `_lokalny.png`, `_lokalny_maska.png`, `_lokalny.meta.json` (SHA-256 wejścia, wyniku i maski, bbox, liczba pikseli zmienionych poza maską, rozmiar 2560x1440). Maska to obszar zmian (próg > 0,004 po zmiękczeniu), nie ostra granica.

## Uwagi do oceny
- To grading obszarowy (podłoga), nie globalny; ściany BV2 pozostają ciepłe jak w oryginale, bo zadanie obejmowało podłogę i plamę światła.
- Podłoga po korekcie jest szarawo-fioletowa; cień pod biurkiem lekko niebieski. Do oceny przez Evaluatora; siłę łatwo zmniejszyć (parametr `k`).
- Wady nienaprawialne lokalnie, bez zmian: skrzydło drzwi pod kątem, pudło A bliżej środka blatu (BV1), naklejka z pseudo-kodem.
- Wyniki to kandydaci, nie przyjęcia. Koszt: 0 USD.
