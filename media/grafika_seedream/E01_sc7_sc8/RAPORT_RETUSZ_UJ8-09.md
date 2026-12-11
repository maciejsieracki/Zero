# RAPORT RETUSZ UJ8-09_START r2 (0 USD, lokalnie)

**Wybrana droga: (b)** - kadr samej Very z lewej części obrazu, Lanczos 1,5x (kadr 1280x720 px od x=0, y=60 do 1920x1080; limit 2x zachowany).

**Dlaczego nie (a):** próbowałem zamalować postać (nogi, tułów) odtworzeniem szafki, ściany, podłogi i siedziska. Trzy iteracje (inpainting, kopiowanie bloków tła, interpolacja podłogi) dały widoczne ślady: twarde szwy, plamy o innym tonie, brak kształtu siedziska i nóg tylnego krzesła. To nie jest czysty retusz, więc zgodnie z EVAL przeszedłem na (b).

**Wynik:** w kadrze tylko Vera, drzwi z lewej; brak drugiej postaci i krzeseł. Vera bez zmian (poza skalą). Brak artefaktów retuszu.

**Ryzyka:**
- Pełnej twarzy nie da się objąć bez okna: przy prawej krawędzi, za włosami, wąski pas ciemnego okna i blatu (dalsza uwaga do okien z EVAL, tło rozmyte).
- Zbliżenie: kadr kończy się na brodzie, bez tułowia i tablicy; nie jest to pierwotna kompozycja (drzwi i tablica). Kontynuacja z K1 wymaga decyzji Evaluatora.
- Skala 1,5x lekko zmiękcza kreskę.

SHA-256 źródła: 4ffb125c5331ba7b7c0f226a08d457ee61c8a95049c922955cc302d70cc30e07
SHA-256 wyniku: 4a3ccb214d1adfba35f67751b82be90400f92bfb9555706e1b017af72768fbfd

Pliki: retusz_UJ8-09.py, wyniki/przejecie/UJ8-09_START_5.5_r2_lokalny.png i .meta.json. Rejestr wydatków i licznik rund nietknięte.
