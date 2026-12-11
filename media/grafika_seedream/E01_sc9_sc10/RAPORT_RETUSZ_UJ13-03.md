# Raport: retusz lokalny UJ13-03 v2

Koszt: 0 USD. Bez generacji, bez publikacji. Narzędzia: PIL, numpy, OpenCV.

## Wynik
- Wejście: `E01_SC09_UJ13-03_start_v2.png` (nie ruszone), SHA-256 `1f7b6a68134690788a976a7a0a1287d6f8db418f2a06f2f50b96cc3bfacd4ffb`.
- Wyjście: `E01_SC09_UJ13-03_start_v2_lokalny.png`, SHA-256 `e443a20f6b7f26c795f1c87fc008957eb17cc5081eeb3d1fbc7f533dbbb5b508`.
- Skrypt: `retusz_UJ13-03.py`; metadane: `E01_SC09_UJ13-03_start_v2_lokalny.meta.json`.

## Uczciwe liczby
- Bbox maski (x0,y0,x1,y1): 783, 913, 1285, 1397 (obraz 2560x1440).
- Piksele w masce: 90836; faktycznie zmienione: 88403.
- Zmienione poza maską: **0** (sprawdzone po zapisie i ponownym wczytaniu pliku).
- Z tego 3321 px to wąski pas miękkiego rozmycia krawędzi siedziska krzesła (kadr jest nieostry, ostra krawędź po usunięciu ud wyglądała obco). To jedyna ingerencja w krzesło; nogi, oparcie i słupki krzesła pozostały bez zmian.

## Co usunięto
Ciemne uda za oparciem, nogi, but ze skórą kostki i cień pod nimi. Tło odtworzone z pikseli sąsiednich: ściana z pasa nad sylwetką i lewej kolumny, podłoga z lewej kolumny (ze skosem linii podłoga/ściana), przestrzeń między nogami krzesła z podłogi tuż obok. Dodane ziarno dopasowane do oryginału. Dokończono nogę biurka, którą zasłaniała sylwetka, do podłogi.

## Kontrola wizualna (powiększenie 2x-4x, także z podbitą jasnością)
- Brak śladu drugiej osoby, brak resztek buta i nogawek. Obraz całościowy: pomieszczenie czyta się jako puste za krzesłem.
- Początkowe próby dawały płaską plamę, kolumnę nogawki i jasny prostokąt; odrzucone i poprawione (maska krzesła, ratio jasności, ziarno, miękka krawędź).
- Zostaje: przy podbitej jasności ledwo widoczny łuk dawnej krawędzi sylwetki na ścianie (różnica kilku poziomów) oraz drobny uskok w lewym górnym rogu siedziska. Przy normalnej jasności niewidoczne; nie uznaję tego za ślad drugiej osoby.

## Kryterium
PRAWDA: za krzesłem nie ma śladu drugiej osoby; poza maską 0 zmienionych pikseli. Ocenę końcową klatki (ciągłość pomieszczenia, ECHO-290/291) pozostawiam Evaluatorowi/FC. Ostatnia płatna runda nie jest potrzebna.
