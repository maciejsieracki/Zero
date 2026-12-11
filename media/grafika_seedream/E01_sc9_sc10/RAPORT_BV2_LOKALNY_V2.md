# RAPORT BV2 lokalny v2 (drugi retusz, 0 USD)

Drugi lokalny retusz BV2 (w trakcie, r1), bez generacji i bez API (opencv, numpy). Start od oryginału r1, nie od `_lokalny`. Skrypt: `retusz_BV2_lokalny_v2.py`. Istniejące pliki nietknięte (skrypt odmawia nadpisania).

## Zmiany
1. Zamalowanie trzeciego prostokąta: jak w `_lokalny` (te same funkcje i bbox 398,472,535,675). Zostają dwa jaśniejsze prostokąty i jedna ramka.
2. Podłoga: parametry z `retusz_BV1_lokalny_v2.py` bez zmian (chroma 0,60, w plamie 0,48; a*0,88, b*1,04; offset b -0,8 w plamie). Obiekty wycięte wielokątami.
3. Ściany (lewa, tylna, prawa przed i za drzwiami): Lab a*0,95, b*0,78, L bez zmian. Wyłączone ramka, pudło A, biurko z krzesłem, włącznik. Sufit, listwy, drzwi, półka bez zmian.

## Pomiar (średnia Lab, a/b)
- ściana tylna: przed 1,5/15,8, po 1,4/12,5 (RGB ok. 181/167/147, kremowa, nie szara),
- ściana lewa: 1,4/14,5 -> 1,3/11,6,
- podłoga (obszar bez plamy): a 6,4, b 16,4 (RGB 154/128/105), brąz-szary bez fioletu; w BV1 v2 średnia po całej masce b 12,0, tu fragment jaśniejszy.

## Maska i piksele poza maską
Grading ścian i podłogi jest obszarowy, nie globalny. Maska to suma zamalowania i gradingu: bbox 210,0,2560,1440 wg meta, 2147584 px. Zmienione 2048779 px, z czego poza maską 0. Sufit, półka, meble, drzwi i korytarz poza maską.

## Pliki
`E01_SC10_BV2_gabinet_Very_w_trakcie_r1_lokalny_v2.png`, `_maska.png`, `.meta.json` (SHA-256 wejścia, wyniku, maski).

## Uwagi
Podgląd wzrokowy: brak szwu po zamalowaniu, ściany nie kontrastują z podłogą. Plama światła od drzwi nadal widoczna, lecz chłodniejsza. Skrzydło drzwi pod kątem bez zmian. To kandydat do oceny Evaluatora, nie przyjęcie; wygląd pomieszczenia decyduje orkiestrator. Limit 2 RL wyczerpany. Koszt: 0 USD.
