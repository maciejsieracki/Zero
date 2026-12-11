# RAPORT BV1 lokalny v2 (drugi retusz, 0 USD)

Decyzja ECHO-315: wariant B. Drugi (ostatni, limit 2 RL) lokalny retusz BV1 przed, bez generacji i bez API (opencv, numpy). Start od oryginału r2, nie od `_lokalny`. Skrypt: `retusz_BV1_lokalny_v2.py`. Istniejące pliki nietknięte.

## Zmiany względem v1
Maska i wielokąty wyłączające (biurko, krzesło, pudło B, walizka) bez zmian. Zmieniono tylko parametry gradingu w Lab:
- v1: a*0,72-2 oraz b*0,72-7 (silniej w plamie światła). Dawało mauve (a/b ok. 0,74).
- v2: chroma 0,60 (w plamie 0,48), a mnożone przez 0,88 k, b przez 1,04 k, offset b tylko -0,8 w plamie. Bez stałych przesunięć w stronę fioletu i błękitu.

## Pomiar (średnia po masce, Lab)
- oryginał: a 9,4, b 18,5 (ciepły brąz),
- v1: a 5,2, b 7,0 (szaro-fioletowy),
- v2: a 5,4, b 12,0 (chłodny brązowo-szary, RGB ok. 128/108/92).
Cień pod biurkiem i krzesłem: RGB ok. 66/53/48 (oryginał 67/53/46, v1 65/53/49): bez nadmiaru błękitu.

## Wynik
- `E01_SC10_BV1_gabinet_Very_przed_r2_lokalny_v2.png`, `_maska.png`, `.meta.json` (SHA-256 wejścia i wyniku, bbox 210,954,2278,1440, 634344 px maski).
- Piksele zmienione poza maską: 0.
- Podgląd wzrokowy: podłoga chłodny brąz-szary, bez mauve, spójna z ciepłymi ścianami i drewnem mebli; brak szwów.

## Uwagi
Kandydat do oceny Evaluatora, nie przyjęcie. Odcień podłogi to zmiana wyglądu pomieszczenia: ostateczna decyzja po stronie orkiestratora i właściciela. Wady nienaprawialne lokalnie bez zmian (pudło A, naklejka). Koszt: 0 USD.
