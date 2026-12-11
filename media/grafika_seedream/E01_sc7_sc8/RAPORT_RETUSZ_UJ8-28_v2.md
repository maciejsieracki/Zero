# RAPORT RETUSZ UJ8-28 START v2 (lokalny, 0 USD)

Wejście: oryginał r6 (SHA-256 d7a88539...9e9d3c), nie v1. Wynik: `wyniki/przejecie/UJ8-28_START_5.5_r6_lokalny_v2.png` + `.meta.json` (SHA-256 27fae7cf...367516). Skrypt `retusz_UJ8-28_v2.py` (cv2/numpy, deterministyczny). Dawca obiektów: baza `ref_pochodne/M10_mirrored.png`.

## Zmiany
1. Narożnik za kuchenką i lodówką: płytki zastąpione prawdziwym tynkiem tej samej ściany (lustro pionowe kolumn nad krawędzią płytek: to samo ziarno, cień lodówki, pionowa linia narożnika x≈232 idzie w dół, miękkie krawędzie).
2. Pole płytek przy oknie: tynk (kolor z krawędzi, ziarno z lustra). Płytek poza pasem za zlewem (x>1840) nie ma.
3. Lodówka: złoty pojemnik i koszyk z bazy M10, w całości, bez lustra i łatki, przycięte linią górnej krawędzi lodówki.
4. Kanon kuchni: dwie deski i miski na półce; deska i pojemnik z łyżkami przy kuchence.
5. Stół: usunięta jedna tylna kartka, sąsiednie nienaruszone; blat z kopii prawdziwego drewna z korektą koloru. Zostają 3 luźne kartki i gruby wydruk.

## Skala zmian
Zmienionych pikseli: 97 444 z 3 686 400; bbox 27,267 - 2158,1168.
Wokół Marka i Agi (obwiednia 1255,480-1700,1375): 1 418 px, wyłącznie tło (płytki i fuga tuż przy brzegu Marka, x 1673-1699, y 748-881). W sylwetce Marka i Agi (ciemny obrys, spodnie, włosy, szara koszula): 0 px zmian (v1: ok. 445 ciemnych px). Aga: 0 px.

## Szwy i pozostałości (uczciwie)
- Miski na półce: niski kontrast, nieostry kształt, leżą na skośnej krawędzi półki; widoczny drobny jasny ułamek poniżej.
- Deska z łyżkami: perspektywa z bazy M10 (widok z góry), kadr widzi od dołu.
- Narożnik: przy powiększeniu 5x delikatne powtórzenie ziarna; drobna kreska przy gałce.
- Prawa ściana: cienka pionowa kreska przy firance, ślad drobnej fugi nad blatem.
- Stół: drewno gładsze od otoczenia.

## Nie zrobione
- Kredens: kadr nie ma miejsca. Między futryną (x 1645) a firanką (x 1838) jest 190 px, a kredens potrzebuje ok. 440 px i zasłoniłby drzwi lub okno; Marek zasłania resztę.
- Kosz na śmieci: poza kadrem (zajęte przez krzesło i stół). Kubek z ołówkami: pominięty, bo stół ma już kartki i kubek.

## Kontrole
macierz: DIFF RAZEM = 0; skan: błąd 0. Koszt 0 USD; rejestr i licznik bez zmian.
