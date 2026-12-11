# RAPORT RETUSZ UJ8-18 START r3 (lokalny, 0 USD)

Wejscie: `wyniki/przejecie/UJ8-18_START_5.5_r3.png` (SHA-256 ce0e7dc10a6a8e19d98e88836eeab6300a011b2807244f6a8ba57b68e79861e9).
Wynik: `wyniki/przejecie/UJ8-18_START_5.5_r3_lokalny.png` (SHA-256 w `.meta.json`). Skrypt: `retusz_UJ8-18.py` (PIL/numpy/cv2, bez API). Zrodla nie nadpisane.
Zmienionych pikseli: 199166 (bbox x1508-2425, y0-1061; reszta kadru: Vera, drzwi, stol, krzesla, podloga - roznica 0).

## Zmiany wg wad
1. **Tablica** - schemat stanu B z UJ8-17 KONIEC r2 (SHA b8ff7b03...3981; ta sama kamera, geometria niemal identyczna). Homografia SIFT+RANSAC (65 inlierow z 112, blad sr. ok. 1 px) na ramie/polce; przeniesiona tylko warstwa kredy (jasne elementy ponad tlem po otwarciu morfologicznym), swiatlo dopasowane ilorazem tla; maska = wnetrze tablicy z erozja i miekka krawedzia. Istniejace zacieki/kurz tablicy z r3 zachowane.
2. **Polka** - usuniete: biala + ciemny pret (lewy kraniec), mala biala, zolta z bialym koncem. Zostaje jedna zolta, jedna biala i gabka. Zamalowanie teksturą polki przesunieta wzdluz polki (przesuniecia [45,35], [192,148], [100,79] px).
3. **Wzrok Marka** - prawe (od strony widza) oko odbite poziomo w obrebie powieki: zrenica po lewej, bielmo po prawej, czyli spojrzenie ku Verze. Lewe (dalsze) oko, w cieniu profilu, nietkniete.
4. **Pas na lewej nogawce Marka** - szare piksele pasa x1508-1534 sciemnione do koloru nogawki (wiersz po wierszu).

## Szwy i pozostalosci (uczciwie)
- Polka: w miejscu dawnych kred szczegol drewna jest lekko rozmyty (tekstura kopiowana z innego odcinka); przy powiekszeniu 5x widac delikatna smuge w lewym gornym rogu polki. Jasna listwa krawedzi tablicy ma krotka przerwe obok zoltej kredy - byla przeslonieta kreda juz w oryginale, nie dorysowywalem.
- Tablica: kreda jest cienka warstwa dodana, odrobine bardziej "czysta" niz kurz tla; blisko lewej krawedzi tablicy (tuz nad polka) rysunek bladniejszy. Brak widocznego szwu przy ramie.
- Oko: zrenica jest mala (oko ok. 12 px szerokosci), kierunek spojrzenia czytelny dopiero w powiekszeniu; dalsze oko nadal zwrocone mniej wyraznie.
- Nogawka: po sciemnieniu zostaje ledwo widoczny, nieco blyszczacy pasek przy lewym konturze (miedzy konturem a tkanina); jasnosc zgodna z nogawka, nie z pasem.
- Nie oceniam wlasnej pracy; ocena nalezy do niezaleznego Evaluatora.

Koszt: 0 USD; REJESTR_WYDATKOW i licznik rund bez zmian.
