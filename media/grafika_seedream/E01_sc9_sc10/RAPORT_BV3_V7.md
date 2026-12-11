# RAPORT BV3 v7 (ECHO-316)

Z ORYGINAŁU, 0 USD, opencv/numpy, bez generatora. Skrypt `retusz_BV3_v7.py`; obok `_v7.png`, `_v7_maska.png`, `_v7.meta.json` (SHA-256, bbox, piksele poza maską, ΔE).

## Przyczyna
Plamy pod biurkiem i szew przy stopie drzwi powstały z bramki koloru w alfie podłogi (plamista w cieniu) oraz z łat v6 tylko na rogach. Zacieki v4 miały to samo źródło.

## Poprawka
Pipeline v6, ale alfa podłogi to cały wielokąt podłogi bez bramki koloru, z gładkim wykluczeniem listwy, biurka, pudła i skrzydła drzwi (brzegi na krawędziach mebli).

## Wyniki
- Rogi: std L 1,7-2,2 (v4: 4-8). Pod biurkiem std 7,5 jak oryginał (v4/v6: 14).
- ΔE76 vs BV1/2/4 v5: ściany 1,1-1,2; podłoga 0,5-1,2.
- Stopa drzwi bez szwu (gradient L 6,2; v4 8,0). Pas pod listwą bez zmian wobec v6.
- Meble nietknięte (0,26 średnio vs v4).

Rekomendacja: v7 zamiast v4, do Evaluatora.
