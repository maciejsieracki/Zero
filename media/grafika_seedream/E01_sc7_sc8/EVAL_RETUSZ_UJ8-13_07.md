# EVAL retusz lokalny UJ8-13 i UJ8-07 (paczka B przejęcia sc. 7-8, 0 USD)

**Co przeczytałem i obejrzałem (przed raportem):** git pull (aktualne); karty UJ8-13 i UJ8-07 oraz tabelę rekwizytów (KARTY_UJEC_P2.md); EVAL_UJ8-13_START_r2.md i EVAL_UJ8-07_START_r2.md; wycinek bazy K2 (WYC_K2_szeroki.png) i opisy referencji twarzy z EVAL r2; źródła i wyniki obu obrazów (całość oraz powiększenia miejsc retuszu, różnica pikseli); pliki .meta.json. Referencji twarzy nie otwierałem ponownie: twarze są poza maską retuszu i identyczne ze źródłem.

## UJ8-13 - PASS
- Szary but usunięty; podłoga i listwa przypodłogowa ciągłe, bez szwu. Na powiększeniu lekkie rozmycie cienia przy nodze krzesła, niewidoczne w kadrze.
- Reszta obrazu bez zmian (zmiany tylko w bbox 542-684 x 1343-1434; poza maską różnica 0).
- Półka: biała kreda, żółta kreda, gąbka - zgodnie z kartą. Układ pokoju, Marek, krzesło bez zmian.
- SHA-256 wyniku (a4c9b81b...) i źródła (226025d3...) zgodne z .meta.json.

## UJ8-07 - PASS-WITH-NOTES
- Rozstrzygnięcie wg karty: na starcie UJ8-07 obie kredy są w rękach (odkładają je na półkę dopiero w 0,2-0,8 s). Półka bez kredy jest więc zgodna z kartą; została gąbka.
- Usunięte: żółty kawałek kredy z półki, druga kredka z opuszczonej ręki Marka, żółty ptaszek i biała strzałka z tablicy. Tablica zgodna ze schematem bazy K2, bez plam i szwów; dłoń naturalna.
- Postacie, twarze, stroje, układ pokoju (okna z filarem, drzwi, stolik, dwa krzesła) bez zmian; poza maską różnica 0 (bbox 423-851 x 536-1000).
- SHA-256 (07bd7993... / 7b9570c3...) zgodne z .meta.json.
- Uwaga: w prawej ręce Marka nadal widać białą kredę z żółtym wierzchołkiem (jak w źródle); czyta się jako jedna kreda z żółtą końcówką. Dopuszczalne przy starcie klipu; nie wymaga rundy 3.

Koszt: 0 USD. Bez publikacji zewnętrznej.
