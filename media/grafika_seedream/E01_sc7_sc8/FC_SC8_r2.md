# FC sceny 8, runda 2 (Final Control)

Punkt odniesienia: obrazy i powiększenia, potem karty, EVAL-e, raporty.

## Kontrola formalna
- **SHA-256:** 07 r2_lokalny (724c47d2), 09 v2 (30604d41), 10 r1 (316530), 13 r2 (e230374e…60f6) zgodne z meta.json lub rejestrem; źródła retuszy zgodne z wpisami rejestru.
- **Licznik:** zgodny z rejestrem (07: 2, 09: 1, 10: 1, 13: 2). Retusze lokalne 0 USD, bez wpisów, rundy nie rosną.
- **GOAL i ID:** treść zleceń po generacji niezmieniona (ostatnia zmiana promptów równa czasowi generacji); to samo ID w rundach. Zmiana gestu 13 r1 do r2 to doprecyzowanie karty, nie zmiana celu.
- **EVAL:** werdykty oparte na obrazach i różnicach pikseli; PWN nie ukrywa uwag, wszystkie zgodne z moim odczytem.
- **Skan i macierz:** DIFF RAZEM = 0; skan_zestawu: błędów 0.

## Werdykty
| Klatka | Werdykt | Uwaga |
|---|---|---|
| UJ9-07 START r2_lokalny | ZAAKCEPTOWANA | Rama i druga roślina usunięte, ściana czysta także w powiększeniu. Brak szkła, sala w kanonie. Ciągłość z UJ9-04: ten sam aparat i kurtka. |
| UJ9-09 START r1_lokalny_v2 | Z ZASTRZEŻENIEM | Panel nieczytelny, usta Tomka zamknięte w 1:1; zostaje słaby szew pionowy i cyjanowy pas przy lewej krawędzi. |
| UJ9-10 START r1 | ZAAKCEPTOWANA | Twarz i sala zgodne, bez szkła; kadr szerszy niż karta, tło ostrzejsze. |
| UJ9-13 START r2 | Z ZASTRZEŻENIEM | Pięści przy biodrach, bez skrzyżowania; kamera tylko minimalnie wyżej, ramiona słabo uniesione. |

## Najsłabszy punkt
- 07: szary wyświetlacz aparatu, w UJ9-04 zielony.
- 09: retusz ust i panelu widoczny przy mocnym powiększeniu; ryzyko w wideo.
- 10: tło operatorów mało rozmyte, czytelne twarze.
- 13: gest wg karty tylko częściowo, kamera prawie na poziomie oczu.

## Ciągłość
- Sala w 07, 09, 10, 13: jeden telebim, szafa z rośliną, okna z prawej, bez szklanych drzwi.
- Wąska turkusowa wnęka przy lewej krawędzi (10, 13, także 07) jest dziedziczona z UJ9-04, mimo Avoid w 13; nie blokuje.
- Tomek tylko w 09: zarost i zmęczenie jak w ostatnim FC, w 10 i 13 poza kadrem; 08 KONIEC nadal wymaga wyrównania w montażu.
- Przy montażu 04 do 07 poprawić kolor wyświetlacza aparatu.
