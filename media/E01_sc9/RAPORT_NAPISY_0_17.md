# Napisy ok. 0:17 (ECHO-336): diagnoza, bez zmian w filmie

## A. Gdzie
Film 9 (dawniej scena 8, T−8), ujęcie UJ13-04 (wydruk z góry, 14–20 s). Najnowszy: `media/E01_sc9/montaz/E01_SCENA09_v3_z_dzwiekiem.mp4` (57 s; kopia: `media/E01_ADAM_do_testow/E01_SCENA09_ADAM_podglad_v3.mp4`). Klatki 14,5–19 s obejrzane: 14–17 s „prof. Marek Dąbrowski", 17–20 s „V. Strand (dane własne, niepublikowane)." (nie „opublikowane"). Obie nakładki to obrócone PNG ciemną czcionką na rozmytych liniach kartki, bez dźwięku. Źródło: `media/E01_sc9/montaz/zloz_sc9_v3.sh` (linie 83–84; filtr `naklad_sc9/filtr_sc9_v3.txt`), spec `zbuduj_spec_sc9.py` l. 100. Scena 5 nie ma tych napisów.

## B. Wymogi
Scenariusz (l. 1428–1429): „Nazwisko autora…", „W przypisach, drobnym drukiem…". Karta `docs/produkcja/ujecia/UJ13_scena8.md`: TE02 i TE03, tekst ekranowy, nie mowa; brak lektora. Plan: TE02 ostre 14–17, ostrość na TE03 17–20 (tu ostrość nie zmienia się, tekst dolepiony). Q-04 (język), RZ-06 (brzmienie) i LK-01 otwarte; opcja C karty: tekst w montażu. A02 (pkt 6): teksty w kadrze tylko w montażu. Wymóg treściowy: TE03 zapowiada scenę 13 (przypis „materiały niepublikowane", Vera czyta go trzy razy). Wymagana jest informacja (autor i jej dane), nie sposób pokazania.

## C. Warianty
1. **Lektor/napisy.** Brak tekstu w obrazie; krótka linia lektora albo napisy jako osobna warstwa tłumaczona. Wymaga nowego głosu i zmiany ECHO („brak lektora"). Koszt: kilka linii audio (ok. 0,1–0,3 USD, nowy głos) lub 0 USD, jeśli tylko napisy. Ryzyko: lektor w serialu bez narratora łamie konwencję; wyjaśnia za Verę.
2. **Jeden dyskretny napis.** Dolny pasek: „prof. Marek Dąbrowski" przy pierwszym planie wydruku, bez TE03; przypis tylko jako rozmyty druk. Lokalizacja: jeden krótki napis w pliku tekstów. 0 USD (montaż). Ryzyko: zapowiedź przypisu ginie; scena 13 traci „dlaczego".
3. **Obraz niesie informację.** Strona tytułowa i przypis z tekstem w pliku obrazu/warstwie lokalizowanej (JSON języków, rysowane przy montażu), kamera najeżdża na przypis i go podkreśla; naturalna nakładka jak ekran portalu w UJ13-02 (ECHO-335). Lokalizacja: tabela tekstów + render per język, 0 USD. Zmiana obrazu: najazd lub nowy wydruk, ewentualnie nowy klip (ok. 0,34 USD próbnie), albo lokalnie 0 USD.

## Rekomendacja
Wariant 3 z techniką wariantu 2: tekst jako warstwa lokalizowana, dopasowana do wydruku, bez „zawisających" napisów, tylko przypis TE03 podkreślony najazdem. Zachowuje zapowiedź sceny 13, nie wymaga lektora, tłumaczy się jednym plikiem.
