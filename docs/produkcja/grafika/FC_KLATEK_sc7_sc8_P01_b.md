# Final Control klatek sc. 7, paczka 01, węzeł P01-b

- **Podstawa:** obrazy z `paczka_01_21_do_weryfikacji/` (commit `2c4c8d9`), nie raporty ani manifest. Ocena Evaluatora: `OCENA_KLATEK_sc7_sc8_P01_b_r1.md`.
- **Pliki:** SHA-256 pięciu PNG zgodne z `SHA256SUMS.txt` (sprawdzone ponownie). 1672×941, 16:9, bez pasów; poniżej 1920×1080, więc eksport zostaje otwarty (V-01).
- **Wzorce:** karta P2 (sek. 3, 4, A0.2, A0.3/A0.4 wiersz UJ8-23), brief §3, §4.2 i bloki 19, 21–23, instrukcja V-01…V-65, K-17, B-227…B-234, referencje Very i Marka P2.

## Werdykty

| Klatka | Evaluator | FC |
|---|---|---|
| UJ8-20 START | BLOCK | **ODRZUCONA** |
| UJ8-22 START | CLEAR | **PRZYJĘTA** |
| UJ8-23 START | CLEAR | **ODRZUCONA** (nowy błąd) |
| UJ8-23 KONIEC | BLOCK | **ODRZUCONA** |
| UJ8-24 START | BLOCK | **ODRZUCONA** |

## UJ8-20 START: BLOCK potwierdzony
Na cropie `c20_eyes` głowa jest skręcona w lewo kadru, a powieki opuszczone na blat. Kartki są po prawej (x≈1295–1370). Karta wymaga „czyta kartki” (V-20/V-51). Poprawka Evaluatora jednoznaczna: zmienić tylko głowę i oczy, wzrok na 3 kartki w lewej dłoni.

## UJ8-22 START: PRZYJĘTA
- `c22_face`: twarz, wiek, blond upięty i szare oczy jak w `VERA_P2_35_glowny` (V-11…V-13), usta zamknięte (V-17).
- `c22_hands`: łyżka w dalszej dłoni, czyli prawej anatomicznie, bo Vera stoi zwrócona w lewo kadru (V-22). Bliższa lewa dłoń jest opuszczona, palce bez anomalii (V-16).
- Jest 1 garnek, pokrywka leży na blacie (V-23).
- `c22_fridge`: plakietki na lodówce bez znaków (V-44). Pojemnik na lodówce: też w UJ8-23/24 (`fridgetops`).
- Kolejność lodówka → makatka → obraz → krzesełko zgadza się z KA (V-35/V-41).
- **Uwaga:** ciągłość z UJ8-21 zostaje otwarta.

## UJ8-23 START: ODRZUCONA (Evaluator przeoczył)
- **Błąd (B-227, V-49/V-50, K-17):** karta wymaga planu „średnio-ogólnego, ciaśniejszego niż UJ8-20”, a kadr jest ciaśniejszy tylko o ok. 1,15×. Wysokość Very to 695 wobec 602 px, a przejście ma 230 wobec 187 px.
- B-227 wymienia dokładnie tę klatkę jako „zbyt szeroki plan”. Cięcie do UJ8-24 byłoby prawie identyczne (V-50).
- Usta mówiącego Marka mają ok. 18 px (`c23_mouth`), a K-17/V-17 wymaga ok. 40 px.
- **Poprawka:** wygenerować START od nowa, nie skalując obecnego PNG (V-63). Kamera KA bliżej, kadr jak wycinek x140–1440, y110–841 obecnego pliku (`mock23`): Vera przy lewej krawędzi, lampa i przód dywanu poza kadrem. Reszta bez zmian.
- **DECISION_REQUIRED:** przy tym układzie 40 px ust jest geometrycznie nieosiągalne (≈29 px po eksporcie). Orkiestrator musi rozstrzygnąć zapis „usta małe” z karty A0.3 wobec K-17.
- **Sprawdzone TRUE:**
  - `c23_marek`: 3 kartki w lewej dłoni, prawa dłoń na stole, wzrok na kartkach, oczy brązowe (V-57/B-229, V-20);
  - `c23_under`: krzesło pod Markiem jest kompletne (V-05);
  - `c23_vera`: łyżka w prawej dłoni (V-22);
  - przejście puste, drzwi zamknięte, krzesełko puste (V-29/V-32).

## UJ8-23 KONIEC: BLOCK potwierdzony
- Para START/KONIEC spójna (tło, światło, kamera).
- `c23k_under`: pod blatem jest półprzezroczysta noga-duch (x≈1160) i rozmazana plama (x≈1280–1325, y≈655–735). Siedzisko tylnego krzesła jest niekompletne (V-03/V-62, B-234).
- Krzesło stoi dosunięte, a nie odsunięte ku kredensowi (V-25, karta sek. 3).
- Poprawka: KONIEC od nowa jako pochodna nowego START (V-54/V-58, B-230): bez Marka, 3 kartki na stole, tylne krzesło pełne, ostre, odsunięte o pół siedziska ku kredensowi.

## UJ8-24 START: BLOCK potwierdzony
- `c24_chair`: oparcie wystaje nad stołem (x≈1200–1276), ale pod blatem są tylko podłoga i nogi stołu. Krzesło nie ma siedziska ani nóg (V-05/V-36).
- Krzesło jest dosunięte (V-25/V-58).
- Poprawka jest jednoznaczna: pełne, puste krzesło z 4 nogami, odsunięte jak w poprawionym UJ8-23 KONIEC.
- **Sprawdzone TRUE:** Vera z łyżką w prawej dłoni, przejście puste, drzwi zamknięte. Klatka końcowa UJ8-24 jest WSTRZYMANA (D2, V-53).

## Ocena pracy Evaluatora
BLOCK-i poparte cropami, potwierdzone moimi. CLEAR UJ8-23 START pominął K-17 i uznał znany B-227 za „granicę” bez rozstrzygnięcia.

**Najsłabsza klatka węzła:** UJ8-23 KONIEC. Ślady maski, niespełniona akcja, zbyt szeroki START.
