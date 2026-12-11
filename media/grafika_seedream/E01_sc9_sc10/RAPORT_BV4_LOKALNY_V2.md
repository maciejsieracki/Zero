# RAPORT BV4 lokalny v2 (ECHO-316, drugi retusz, 0 USD)

Start od oryginału `E01_SC10_BV4_gabinet_Very_z_boku_r2.png` (nie od `_lokalny`). Opencv, numpy, bez API. Istniejące pliki nietknięte. Skrypt: `retusz_BV4_lokalny_v2.py`.

## Zmiany względem v1 (PWN: grading zbyt mocny)
- Retusz trzeciego prostokąta jak w v1 (ta sama maska, wypełnienie: kolor z otoczenia, faktura ściany z pasa niżej). Zostają dwa jaśniejsze prostokąty i jedna ramka.
- Grading globalny zastąpiony gradingiem tylko w podłodze i cieniach na niej, z parametrami BV1 v2 (chroma 0,60, w plamie 0,48; a×0,88, b×1,04, offset b -0,8 w plamie). Wielokąty wyłączające: biurko, szafka, krzesło, pudło, walizka, drzwi, regał.

## Pomiar (RGB, średnia z próbki 40×40 px)
- ściana lewa: 214/198/170 przed i po (identyczna, kremowa jak w sc. 5),
- ściana tylna: 178/162/139 przed i po,
- podłoga: 209/165/118 po: 194/169/141 (chłodny brązowo-szary, bez fioletu),
- cień pod krzesłem: 139/103/74 po: 128/105/86 (B poniżej R, bez błękitu).

## Wynik
`E01_SC10_BV4_gabinet_Very_z_boku_r2_lokalny_v2.png`, `_maska.png`, `.meta.json` (SHA-256 wejścia i wyniku, bbox 302,504,2123,1440, maska 586 495 px).
- Piksele zmienione poza maską: 0 (v1 miał 5 968 poza maską i 3 661 661 gradingu globalnego). Maska obejmuje miękką krawędź retuszu i gradingu, więc ta krawędź leży w masce.
- Podgląd: łatka niewidoczna, brak szwów przy meblach; podłoga spójna ze ścianami.

## Uwagi
Kandydat do oceny Evaluatora, nie przyjęcie. Skrzydło drzwi pod kątem bez zmian (ECHO-290/291). Koszt: 0 USD.
