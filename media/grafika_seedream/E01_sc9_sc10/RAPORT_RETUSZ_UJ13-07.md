# Raport: retusz lokalny UJ13-07 START

Koszt: 0 USD. Bez generacji, bez publikacji. PIL, numpy, OpenCV. Wejście `E01_SC09_UJ13-07_start_flash_v1.png` nie ruszone.

## _lokalny (abażur)
Lewa krawędź abażura w tle wypukła (kopułka) zamiast stożkowej. Skrypt `retusz_UJ13-07.py`. Kciuk nietknięty.

## _lokalny_v2 (kciuk, best-effort, osobny plik)
Pliki: `..._lokalny_v2.png`, `_maska.png`, `.meta.json` (SHA-256, bbox, poza maską = 0), skrypt `retusz_UJ13-07_v2.py`. Abażur jak w _lokalny.
Stary kciuk usunięty (inpainting i relaksacja tła, nowy łuk dłoni z obrysem). Nowy kciuk dorysowany: zwężająca się kapsuła od dłoni przez ramkę telefonu do punktu nad przyciskiem, gradient skóry, obrys, paznokieć, miękki cień na ekranie. Koniuszek tuż nad przyciskiem, bez zasłaniania.

## Ryzyka (ocena należy do Evaluatora)
- Kciuk wygląda jak rysowany od zera: gładki, bez zgięcia stawu i zmarszczek, paznokieć płaski i okrągły, kontur grubszy niż u palców.
- Podstawa miękko zlewa się z dłonią, brak naturalnego zagłębienia kciuka.
- Kciuk długi i prawie poziomy; może wyglądać nienaturalnie.
- Nowy łuk dłoni nad kciukiem: lekko ostra linia, bez jasnej obwódki.
- Tło po starym kciuku wygładzone, bez ziarna jak okolice.
