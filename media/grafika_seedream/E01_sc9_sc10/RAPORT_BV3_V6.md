# RAPORT BV3 v6 (ECHO-316)

Z ORYGINAŁU (nie z v5), 0 USD, opencv/numpy, bez generatora. Skrypt `retusz_BV3_v6.py`; obok `_v6.png`, `_v6_maska.png`, `_v6.meta.json` (SHA-256, bbox, piksele poza maską, ΔE).

## Przyczyna plam
Alfa podłogi w v3 ma bramkę koloru (b* 4-8, a* 1-3). W cieniu rogów oryginał ma b* 1-7, więc alfa była plamista i grading działał na części pikseli (dziedziczone z v4).

## Poprawka
W narożnikach podłoga = geometria poniżej listwy, bez bramki koloru; w obrębie podłogi tylko grading, bez korekty ścian. Ściany jak v5.

## Wyniki
- Rogi bez plam (std L 2 zamiast 4-8); zaciek i łuk usunięte; meble bez zmian (0,05).
- Poza maską 0 pikseli zmienionych.
- ΔE76 ściany vs BV1/2/4 v5: 1,1-1,2; podłoga 1,8-2,2.
- Rogi podłogi vs BV1/2/4: 1,4-2,7; pas pod listwą prawego rogu 4,1.
- Cień nogi drzwi przy podłodze zostaje.
