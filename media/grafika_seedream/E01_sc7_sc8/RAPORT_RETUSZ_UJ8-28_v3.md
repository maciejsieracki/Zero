# RAPORT RETUSZ UJ8-28 v3 (Operator, 0 USD)

Wejście: `wyniki/przejecie/UJ8-28_START_5.5_r6_lokalny_v2.png` (SHA-256 27fae7cf...367516, nienaruszone). Wynik: `UJ8-28_START_5.5_r6_lokalny_v3.png` (SHA-256 6826598a...789526) z `.meta.json`; skrypt `retusz_UJ8-28_v3.py`. Metoda lokalna (PIL/numpy/cv2), bez API.

Zmiany względem v2: 96 315 px, bbox x 170-1835, y 434-931. Marek i Aga: 0 zmienionych pikseli w obwiedni postaci (diff, assert w skrypcie).

1. Miska (x 170-265, y 434-490): usunięta, zamalowana fakturą ściany z pasa nad nią z korektą niskich częstotliwości; maska nie wchodzi w półkę (skośny brzeg). Na półce nie było innych czystych naczyń, deski bez zmian. Obejrzane 3x: bez widocznego szwu, pionowa linia narożnika ściany ciągła.
2. Tynk przy firance (x 1728-1836, y 560-882): obniżone nasycenie (Lab a/b) do poziomu sąsiedniej ściany, rozmyte ukośne smugi chromatyczne, ziarno z lewej ściany, miękkie wejście od góry i od strony zasłony. Twarda pionowa kreska narożnika pozostaje (to realny narożnik).
3. Narożnik za lodówką (x 233-388, y ok. 545-926): ocieplenie do musztardy, gradient pionowy, ziarno ze ściany nad lodówką.

Szwy i pozostałości (uczciwie):
- Panel za lodówką jest nadal nieco ciemniejszy i bardziej brunatny niż ściana na wprost; lewy brzeg przy pionowej kresce to wyraźny skok względem szarawego pasa (x 183-230), którego nie ruszałem poza zakresem zadania. Może wymagać decyzji Evaluatora.
- W 1:1 ziarno panelu jest drobniejsze niż w tynku na lewo od kuchenki.
- Nie dodano kredensu (decyzja kadrowa właściciela).

Samoocena nie jest werdyktem; ocenia niezależny Evaluator.
