# RAPORT GEN SC7 PELNY (ECHO-318, wariant A)

Komenda na ujecie: `python3 -I media/E01_sc7/zbuduj_spec_sc7.py --generuj <ID> --limit-usd <limit>`, kolejno. Limit = koszt wg specu + najwyzej 15%. Dry-run: kod 0, 28 gotowych.

| ID (UJ8-) | czas s | koszt USD | status |
|---|---|---|---|
| 01, 02, 11, 14, 19, 20, 24, 29, 30 | 4 | 0,27 | OK |
| 08, 15, 18, 26, 27 | 5 | 0,3375 | OK |
| 12, 13, 21, 22 | 6 | 0,405 | OK |
| 05/06, 16, 17, 23, 25, 28 | 7 | 0,4725 | OK |
| 04 | 10 | 0,675 | OK |
| 10 | 11 | 0,7425 | OK |
| 03 | 14 | 0,945 | OK |

Wiersz = koszt jednego klipu. Suma: 27 klipow, 167 s, 11,27 USD (limit operatora 12,00, nie przekroczony). UJ8-07 poza suma (0,34 USD, wczesniej).

Bledy: brak. UJ8-09 pominiete (ZABLOKOWANE, Q25). Po restarcie kontenera sprawdzono pliki: 27 klipow + UJ8-07 obecne, nic nie generowano ponownie.

ffprobe: h264, 854x480 (UJ8-12: 852x480), czas = spec +0,04 s, bez sciezki audio.

Co dano generatorowi (ECHO-307), zbiorczo:
- Prompt: anime, angielski, z karty ujecia.
- Klatka START: przyjeta (SHA) w kazdym klipie; KONIEC tylko w 6.
- Dzwiek: generate_audio=false; dzwiek z osi v6 przy montazu.
- Parametry: Flash 480p, adaptive, bez znaku wodnego.

Obrazu nie ogladalem; ocena nalezy do Evaluatorow.
