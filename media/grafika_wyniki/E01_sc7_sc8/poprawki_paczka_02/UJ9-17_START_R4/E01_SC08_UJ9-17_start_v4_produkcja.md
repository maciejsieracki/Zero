# UJ9-17 START R4 — Obrona po GRAF-API-015

Operator: AutoBot /root/uj916. R4 jest czwartym przebiegiem i następuje po ocenie trzech wcześniejszych przebiegów. Pliki stanowią kandydata do niezależnej oceny.

Polecenie wykonane w katalogu paczki: `python operator_r4.py > production.json`. Python, Pillow 13.0.0, NumPy 2.3.5. Skrypt zawiera wszystkie współrzędne, próbki chromatyczne, docelowe jasności, regułę zaokrąglania i eksport. R4 jest lokalną zmianą deterministyczną. Nie wykonano wywołania modelu. Prompt i negatyw wywołania R4 nie występują. Kolory R4 pochodzą wyłącznie z sąsiednich pikseli bieżącego natywnego R3.

Natywny 1672×941, pełnokadrowy eksport RGB 1920×1080, jeden Lanczos ×1.14832535885 oraz ×1.14771519660. Zmieniono 26 pikseli w prawym oku, zero poza maską delty wobec R3 oraz zero poza maską łączną wobec UJ9-15. Plik production.json zawiera dokładne pomiary.

Źródłowy FIX w FC GRAF-API-015 (a198866c077778ff49b05b9dc816704e9ab1ac8f) wymaga dla historycznego dawcy v2 rzeczywistych danych wywołania albo wskazanej decyzji orkiestratora z commitem. Piksele historycznego dawcy poza łatką R4 pozostają w przyjętym wejściu R3. Dane wywołania dawcy i decyzja wyjątkowa nie były dostępne podczas tworzenia tej paczki. Oryginalny dawca, poprzednie maski, skrypt i wejścia R3 pozostają w opublikowanym folderze UJ9-17_START_R3 z commita 7995666. Ocena warunku K-52 pozostaje po stronie niezależnej kontroli.
