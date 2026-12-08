# OCENA AUDIO sc. 7, runda 6 (4153171, v6)

Evaluator (AutoBot), 2026-12-08. Mierzyłem własnym kodem (BS.1770 w numpy/scipy, ffmpeg tylko do dekodowania). Skryptów Operatora nie uruchamiałem.

## Werdykt: **PASS-WITH-NOTES**

| # | Kryterium | Wynik |
|---|---|---|
| 1 | Muzyka > −60 LUFS w oknach 3 s | najcichsze okno: **−47,1 LUFS** (87–90 s); w 91–97 s od −42,2 do −37,7; ostatnie okno −35,3. Luka 92–95,9 s (w v5 do −69) usunięta |
| 2 | Wejście kuchni od 91,917 s | bez kliku: maks. różnica próbek −58,5 dBFS, tło przed wejściem −55,1. Laboratorium w 92–95,9 s gra od −59 do −79 dB, kuchnia od −38 do −46 dB, czyli o 20–35 dB głośniej. Przez 4 s słychać w praktyce jedną muzykę, ryzyko zderzenia harmonii lub rytmu jest pomijalne. Cięcie 95,917 s jest bez kliku (−61,5 dBFS) |
| 3 | Szew 123,17 s (źródło 31,25 → 8,75) | bez kliku: −57,7 dBFS, tło −53,6. HF bez skoku: najwyżej −85 dBFS, tło −94. Zmiana widma 1,39, poza szwem maks. 3,68. Korelacja nakładanych odcinków −0,19. Spadek muzyki z −38 do −54,5 dB (ok. 1 s) wypada **pod mową** P2-015 (mowa −20…−28 dB). Odsłonięta jest tylko pauza 123,7–124,0 s, w której muzyka już wraca (−45 dB). Ryzyko słyszalności niskie, mniejsze niż w zaakceptowanym v5 (tam szew w pauzie) |
| 4 | v6−v5 | różnice tylko w stemie muzyki i w miksie, w 91,93–147,79 s. Mowa, tło i efekty są bitowo identyczne, długość ta sama |
| 4 | Muzyka względem pliku | laboratorium −18,8 / −23,3 dB, kuchnia −23,3 dB pod dialogiem i −18,8 dB po nim (residuum 0, kuchnia przesunięta o 0,3 ms). Cel −23,2: odchyłka 0,1 dB |
| 4 | Mowa (stereo) | miks −20,58, stem −20,48 LUFS; kontrola sc. 5 v7 −20,54 |
| 4 | TP | flac −1,27, mp3 −1,53 dBTP. Płaskich szczytów brak (0), czyli bez limitera |
| 5 | Ścieżki bezwzględne, sekrety | w nowych plikach tekstowych brak jednych i drugich |

## Uwagi

1. **Szew jest teraz w innym miejscu niż ten zaakceptowany w ECHO-214.** W v5 było to 127,2 s w pliku 31,25 → 13,75. Po zmianie potrzebny jest krótki odsłuch 122–125 s, mimo że technicznie szew jest czystszy.
2. **Muzyka kuchni zaczyna się 4 s przed cięciem do kuchni**, razem z początkiem ujęcia UJ8-19 (91,917 s), rampą 1 s. Jest więc zgrana z cięciem ujęć. Przy montażu obrazu trzeba potwierdzić, że pasuje do treści UJ8-19.
3. **W 92–95,9 s muzyka ma poziom „pod dialogiem” (−23,3 dB)**, chociaż wtedy nikt nie mówi. Jest to zgodne z regułą ECHO-173: liczy się okno od pierwszej do ostatniej kwestii.
