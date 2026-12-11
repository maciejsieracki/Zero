# RAPORT BV1/BV3/BV4 v5 (ECHO-316)

Z ORYGINAŁÓW (BV1 r2, BV3 r2, BV4 r2 z zamalowanym 3. prostokątem jak v4), nie z v4. 0 USD, opencv/numpy, bez generatora. Skrypt `retusz_BV134_v5.py`; obok `_v5.png`, `_v5_maska.png`, `_v5.meta.json` (SHA-256, bbox, piksele poza maską, ΔE). Istniejące pliki nietknięte.

## Metoda
Ta sama co BV2 v5: grading v4 z celem Lab z meta v4, miękka korekta zacieków (L i b* ku tłu czystej ściany, część tekstury zostaje), spłaszczenie łuku światła osobno na każdej ścianie. Dopasowanie do obrazu: strefy zacieków, wykluczenia (ramki, drzwi, cień drzwi, pudło, listwy), podział ścian. Bramka L zależna od pasa listew.

## Wyniki
- Zacieki w narożnikach i łuk zniknęły (oglądane też przy jasności x3).
- Zmienione piksele poza maską: 0. Meble: średnia różnica względem v4 0,03 do 0,81.
- ΔE76 (Lab, mediana próbek A/B/C) względem BV2 v5 i siebie: ściany max 1,2, podłoga max 2,8. Pojedyncza próbka podłogi B: do 4,1 (odziedziczone z v4, podłóg nie ruszano).
- Ograniczenie: plamy na podłodze w prawym dolnym rogu BV3 pozostały.
