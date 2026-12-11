# RAPORT BV_LOKALNY_B (BV3, BV4)

Retusz lokalny, 0 USD, PIL/numpy/OpenCV, bez wywolan API. Zrodlo werdyktow: EVAL_BV3.md, EVAL_BV4.md (oba PWN), RAPORT_BV1-4.md. Oryginaly niezmienione. BV1 i BV2 poza zakresem (inny operator).

## Wyniki
| Obraz | Plik | Maska | Meta |
|---|---|---|---|
| BV3 | `E01_SC10_BV3_gabinet_Very_drzwi_r2_lokalny.png` | `..._maska.png` (pusta) | `.meta.json` |
| BV4 | `E01_SC10_BV4_gabinet_Very_z_boku_r2_lokalny.png` | `..._maska.png` | `.meta.json` |

SHA-256 wejscia i wyniku, bbox, liczby pikseli: w plikach `.meta.json`.

## BV3
Tylko korekta koloru, geometria nietknieta. Grading globalny: odsycenie ok. 28% (mocniej ciepłe i nasycone: zolte sciany, bursztynowa podloga, plama od korytarza), biel ku zimnemu (R x0,93; G x0,985; B x1,08), luminancja zachowana. Maska pusta, bo zmiana dotyczy calego kadru (3 686 400 pikseli poza maska, jawnie).

## BV4
1. Retusz: zamalowano najnizszy, trzeci jasniejszy prostokat po ramce (maska 535,525 do 678,698). Karta (BRIEF sek. 8, P3-D12) wymaga 1 ramki i 2 prostokatow. Wypelnienie: tekstura sciany z pasa nizej (wysokie czestotliwosci), kolor z pierscienia wokol maski, krawedz rozmyta. Po retuszu zostaja ramka i dwa prostokaty.
2. Ten sam grading globalny co BV3.
Piksele zmienione poza maska: sam retusz 5 968 (miekka krawedz maski), z gradingiem 3 661 661 (grading globalny, opisany w meta).

## Nie naprawiono
Skrzydlo drzwi otwarte pod katem (BV3 i BV4): zmiana geometrii, poza zakresem lokalnym. Do decyzji przy ECHO-290/291 lub ponownej generacji.

## Uwagi
Wynik gradingu jest wyraznie chlodniejszy i bardziej wyblakly; podloga szaro-brazowa. Do oceny Evaluatora, czy nie za mocno wzgledem sc. 5. Wyniki to kandydaci, nie przyjecia.
