# RAPORT RETUSZ UJ8-28 START (lokalny, 0 USD)

Wejscie: `wyniki/przejecie/UJ8-28_START_5.5_r6.png` (SHA-256 d7a88539...9e9d3c). Baza r6 (nie r5): EVAL r6 potwierdza w niej brak kaloryfera, jeden obraz, firanke z zaslona na jednym karniszu, kuchenke, krzeselko; wady sa lokalne i objete retuszem.
Wynik: `wyniki/przejecie/UJ8-28_START_5.5_r6_lokalny.png` + `.meta.json` (SHA-256 wyniku 8b5fcba0 w meta). Skrypt: `retusz_UJ8-28.py` (PIL/numpy/cv2, bez API, nie nadpisuje zrodel).

## Zmiany (zmienionych pikseli: patrz meta, ok. 121,6 tys. z 3,69 mln; bbox 55,424 - 2167,1171)
1. Lewa sciana: platki za kuchenka i lodowka zamalowane tynkiem (inpainting + tekstura tynku, ocieplenie cienia narozna z szaro-oliwkowego na musztardowy; dociagnieta linia narozna x=232).
2. Prawa strona: pole platek miedzy Markiem a firanka zamalowane tynkiem. Waski pas platek za zlewem i pod parapetem zostaje (kanon).
3. Lodowka: zloty pojemnik i koszyk wyciete z UJ8-29 START (grabcut), skala 1,07, miekki cien kontaktowy.
4. Stol: usunieta tylna prawa kartka (zostaja 3 luzne + gruby wydruk), blat uzupelniony drewnem.
Kadr bez zmian, postacie nietkniete (poza pasem 3 px miekkiego brzegu maski przy lewym brzegu Marka, x 1682-1684, 151 px).

## Szwy i pozostalosci (uczciwie)
- Wypelnienie tynku w narozniku jest rowniejsze i mniej "brudne" niz sciana; po powiekszeniu widac delikatna granice przy y~810 oraz resztki dwoch pionowych linii narozna/lodowka.
- Koszyk: lewa dolna czesc byla zaslonieta wlosami w dawcy, dopelniona syntetyczna plecionka (kafel odbity lustrzanie, widoczna symetria w powiekszeniu). Pojemnik z lekko ostrzejszym konturem niz tlo.
- Blat: wypelnienie gladsze od otoczenia, lekko zabkowany brzeg przy rogu srodkowej kartki (kilka px).
- Nie dodano: kredensu, deski/pojemnika na lyzki, misek na polce, kubka z olowkami, kosza na smieci (poza zakresem zadania; EVAL r6 pkt 4, 7).
- Perspektywa/pochylenie kadru bez zmian.

## Kontrole
`macierz_zaleznosci.py check` i `skan_zestawu.py`: wyniki w sekcji commita. Koszt 0 USD; REJESTR_WYDATKOW i licznik bez zmian.
