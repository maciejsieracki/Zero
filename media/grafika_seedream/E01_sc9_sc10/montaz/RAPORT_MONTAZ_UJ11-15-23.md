# Raport montażu UJ11-15 i UJ11-23 (lokalnie, 0 USD)

Skrypt: `montaz_UJ11-15-23.py` (PIL, Lanczos). Oryginały nietknięte. Każdy wynik obejrzany (Read).

| Klatka | Obróbka | Rozmiar | Uwagi |
|---|---|---|---|
| UJ11-15 v3 | retusz klonowaniem blatu (usunięty cienki przedmiot przy talerzu); przycięcie x200–2360, y0–1215 (16:9, nad płytki); skala Lanczos 1,185× | 2560×1440 | Płytki usunięte, twarze i dłonie obu postaci w kadrze, retusz niewidoczny. Lekko miękki obraz po skalowaniu. Ucięte stopy i dolna część krzeseł. Lodówki w kadrze brak. Akceptowalna. |
| UJ11-23 v3 | przycięcie x700–1900, y330–1005 (1200×675); upscale Lanczos 2,13× | 2560×1440 | Płytki i czwarte krzesło usunięte; w kadrze Vera od kolan w górę, obie dłonie na blacie, wzrok w prawo. Widoczne dwa krzesła (prawe pierwszoplanowe, lewe skrajne). Kontury i faktury miękkie, ale styl malarski znosi to dobrze; brak artefaktów. |

## Ocena UJ11-23
Jakość: dostateczna do dobra przy podglądzie; do klatki startowej (image-to-video) nadaje się. Zastrzeżenia: (1) utrata wolnej podłogi do wyjścia w lewo, kadr kończy się przy lewej krawędzi stołu i szafie, ruch w lewo wymaga wygenerowania nowego tła przez model wideo; (2) Vera zajmuje centrum, więc ruch w prawo ma więcej miejsca; (3) rozmycie 2,13× może się wzmocnić w wideo. Rekomendacja: użyć jako start, jeśli ruch Very nie wychodzi w lewo przez wolną podłogę.
