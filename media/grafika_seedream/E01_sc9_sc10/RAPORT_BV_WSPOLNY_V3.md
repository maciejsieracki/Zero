# RAPORT BV_WSPOLNY_V3 (ECHO-316)

Jeden wspólny grading, te same parametry, cztery oryginały: BV1 r2, BV2 r1, BV3 r2, BV4 r2. Retusz lokalny, 0 USD, opencv/numpy, bez API. Skrypt: `retusz_BV_wspolny_v3.py`. Wyniki `..._lokalny_v3.png` + `_maska.png` + `.meta.json` (SHA-256 wejścia i wyniku, bbox, liczby pikseli). Istniejące pliki nietknięte; maska BV4 v1 użyta tylko do odczytu.

## Metoda
Grading w Lab, osobne maski: ściany, podłoga, sufit, korytarz (bramka koloru plus wielokąty). Parametry w meta (`parametry_wspolne`):
- ściany: cel a* 1,0, b* 9,5 (chłodny krem, nie szary), L cel 73, wyblaknięcie 0,92;
- podłoga: a* 5,5, b* 13 (chłodny brąz-szary, bez fioletu), L cel 55,5;
- sufit: a* 0,3, b* -0,5;
- korytarz: a* x0,90, b* x0,85;
- reszta (meble, drzwi, szyba, półka, pudła, walizka, ramki, lampa): tylko a* x0,97, b* x0,94, L bez zmian.

Dla BV2 i BV4 przed gradingiem zamalowano trzeci prostokąt. Kontrola wzrokowa: zostają dokładnie dwa jaśniejsze prostokąty i jedna ramka.

## ΔE76 (średnie Lab na tych samych maskach)
| Powierzchnia | maks. ΔE między obrazami | Lab wyników (BV1/BV2/BV3/BV4) |
|---|---|---|
| Ściany | 0,03 | 72,9/1,0/9,5 w każdym |
| Podłoga | 2,41 (BV3 vs reszta) | L 55,4 (BV3: 53,0), a* 5,5, b* 13,1 |
| Sufit | 0,24 | L 44,8, a* 0,3, b* -0,2 |

Wszystkie pary ≤ 4. Pełna macierz w każdym `.meta.json`.

## Zastrzeżenia (jawnie)
- Zgodność średnich wynika częściowo z konstrukcji: ten sam cel średniej dla każdej powierzchni. Różnice światła między ujęciami zostają tylko lokalnie (plama od korytarza, gradient).
- Jasność ścian wzrosła o 6 do 8 jednostek L (średnio 65-67 na 73), podłoga w BV3 o 10 (limit przesunięcia).
- Maski: 255 = powierzchnie i obszar zamalowania; 128 = reszta kadru z lekkim tonem; bbox = cały kadr. Pikseli poza maską (0): 0; zmienionych poza maską: 0 w każdym obrazie.
- Pomiar na własnych maskach nie jest niezależny. Do oceny Evaluatora: czy ściany nie są zbyt jasne i czy podłoga nie jest zbyt wyblakła wobec sc. 5.
- Skrzydło drzwi (geometria) poza zakresem.
