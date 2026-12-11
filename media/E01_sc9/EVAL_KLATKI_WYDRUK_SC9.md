# EVAL klatek wydruku sc. 9 (UJ13-04A/B/C, r1)

**Werdykty: 04A PWN, 04B PWN, 04C PWN. Żadna klatka nie wymaga rundy 2; wystarcza lokalna obróbka (0 USD). Pozostała próba na klatkę niewykorzystana.**

Kolejność: karta i prompty, ECHO-339/340/353, obrazy (całość, powiększenia, jasność x3, pomiar pasów), SHA, na końcu raport operatora (deklaracje, nie dowód). Ocena niezależna.
SHA-256 (początek): 04A f45ab161, 04B eaac0ebf, 04C 5dab1004; wszystkie 2560x1440.

## 04A plan ogólny: PWN
- Brak ludzi i anatomii. Pokój zgodny z bazą z narożnika: okno z wieżą, zasłona, regał, drzwi z włącznikiem, puste krzesło, lampa jedynym ciepłym światłem. Brak czytelnego tekstu; wierzchnia kartka stosu A ma tylko rozmyte, nieczytelne kreski; ekran laptopa nieczytelny.
- Wada: na stosie A widać spinkę (papierową), nie zszywkę; wbrew 04B (zszywka). Kartka nie jest tak centralna, jak w opisie (kosmetyka).
- Poprawka lokalna: usunięcie spinki małą maską (kilkadziesiąt pikseli, okolica ok. 897,1128), bez rundy.

## 04B nagłówek: PWN
- Wygląd jednolitego, wiarygodnego wydruku: papier, zszywka ukośna w rogu, cienka linia, światło lampy z prawej, chłodny cień z lewej. Nad linią drobne rozmyte kreski (nieczytelne), dwie kolumny z pionową kreską, stopka rozmyta.
- Pas na nazwisko: pusty, czysty, ok. 900x270 px (ok. 300x90 px w 854x480). „prof. Marek Dąbrowski” zmieści się z zapasem; litery ok. 35 px wysokości w 854 dają czytelność >2,5 s. Gradient światła przechodzi przez pas, więc tekst ciemnoszary, z lekkim ziarnem.
- Wada: kartka ukośna (linia nagłówka ok. 4,3 stopnia, boki z perspektywą); lampa duża w kadrze.
- Poprawka lokalna: warstwę tekstu obrócić o ok. -4,3 stopnia w pasie (lepsze niż obrót całego kadru, który zmusza do skali ok. 1,1x i przechyla lampę). Wycinanie spinki niepotrzebne.

## 04C przypis: PWN (najlepsza)
- Czysta strona, bez liter, dwie cienkie linie i wyraźny pusty pas między nimi (ok. 1460x230 px, w 854x480 ok. 490x77 px). „V. Strand (dane własne, niepublikowane).” przy ok. 70 px wysokości w 2560 daje ok. 23 px w 854: czytelne ponad 2,5 s. Linie pochylone ok. -0,45 stopnia: warstwę obrócić tak samo.
- Wada: dolny pas (pod drugą linią) jest też pusty; tekst wstawić między linie, nie pod. Stopka rozmyta, nieczytelna.

## Spójność 04B i 04C
Papier, barwa, światło i lampa po prawej zgodne. Różnice: 04B ma dwie kolumny z kreską, w 04C górny blok jest na całą szerokość; w 04B kartka mocno ukośna, w 04C prawie frontalna. Przy cięciu to dopuszczalne (przypis pod kolumnami jest typowy), ale zauważalne; zastąpić ewentualnie dopiero przy skardze właściciela. Spójność z 04A: papier i stos zgodne, spinka vs zszywka do usunięcia.

## Zalecenie
Montaż z warstwą tekstu (ECHO-339) na 04B i 04C, retusz spinki w 04A, ponowna ocena skryptem (SHA, 0 pikseli poza maską). Runda 2 niepotrzebna.
