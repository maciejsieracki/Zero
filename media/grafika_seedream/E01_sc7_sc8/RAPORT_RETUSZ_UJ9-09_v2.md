# RAPORT RETUSZ UJ9-09 START r1_lokalny_v2 (0 USD)

**Wynik:** wyniki/przejecie/UJ9-09_START_5.5_r1_lokalny_v2.png (+ .meta.json), skrypt retusz_UJ9-09_v2.py (nie nadpisuje). Baza: r1_lokalny (nietknięta).
SHA-256 wejścia (r1_lokalny): cba0e567fd733da74b29785aee7d93417d976d2867c2c946e3b20383a10aee5e
SHA-256 wyniku: 30604d4164848e8d17e900d24d990307f1db657520ad1b9078d2bea563b7c70d

## Co zrobiono
1. Jasny panel za rośliną (x ok. 195-268, y ok. 332-562): odjęto składnik "panel" (projekcja koloru na kierunek ściana-panel względem interpolowanej ściany z lewego i prawego sąsiedztwa). Roślina, doniczka i szafka zostają, ich brzegi są odmieszane, a nie zamalowane. Ciemny pionowy pas przy prawej ramce (x 247-265, y 338-468) wyrównany do ściany.
2. Usta (x 800-848, y 536-555): otwór z zębami wypełniony inpaintingiem skóry, dorysowana cienka ciemna linia zamkniętych ust od kąta do prawego końca. Dawca z UJ9-08 / UJ9-11-12 nieużyty: Tomek jest tam za mały, brak użytecznej rozdzielczości.

## Weryfikacja
- Zmienione piksele względem bazy: 12 096 (panel 11 456, usta 640); bbox łączny x 195-848, y 332-562. Poza dwoma prostokątami maski zmian 0. Marta, Tomek poza ustami, kontur twarzy i ramienia: bez zmian.
- Luminancja ściany w wierszach y 380 i 430 po zabiegu płaska (różnica między panelem a ścianą z ok. 10-12 do ok. 1-2).

## Szwy i pozostałości (bez oceny)
- Panel: w powiększeniu 2x została słaba pionowa kreska przy x ok. 203 (krawędź dawnej ościeżnicy / maski) oraz delikatnie jaśniejsza góra panelu; w 1:1 ledwo widoczne.
- Dolny pas cyjanowy (y ok. 625-660, x ok. 205-250) nie ruszony; ma pionową krawędź przy x ok. 210.
- Usta: linia jest prostsza i cieńsza niż reszta konturów, przy prawym końcu mała ciemna plamka stykająca się z konturem twarzy; dolna warga to rozmyta czerwonawa plama bez obrysu. W powiększeniu 6x czytelna jako retusz, w 1:1 usta wyglądają na zamknięte.
- Mikroruch ust w wideo nie sprawdzony.
