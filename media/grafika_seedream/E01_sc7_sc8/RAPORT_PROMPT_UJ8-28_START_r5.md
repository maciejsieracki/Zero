# RAPORT prompt UJ8-28 START, runda 5 (ECHO-285), Operator 0 USD

Bez generowania, sieci i wydatków. Obejrzałem EVAL r4, raport r4, kartę UJ8-28, wynik r4, bazę M10_mirrored.png, wycinki WYC_M10_* oraz klatki UJ8-27 i UJ8-29 START.

## Diagnoza referencji
Wycinki r4 nie niosły błędów płytek ani drugiego obrazu: okno (przycięte do x=2560 bazy) zawierało jednak wąski pas płytek przy prawej krawędzi, a żaden wycinek nie pokazywał kuchenki z blatem, lodówki z rekwizytami i gołej ściany. Stąd halucynacje po lewej.

## Nowe wycinki (PIL, 16:9, bez skalowania, z meta, nic nie nadpisano; wpisane do wycinki_P0.py)
- WYC_M10_okno_bez_plytek (1520x855): okno z firanką i zasłoną, zlew, kredens; bez pasa płytek i bez obrazu przy oknie. Zastępuje WYC_M10_okno_zaslony w tej klatce.
- WYC_M10_kuchenka_blat_lodowka (1440x810): ciemnoszara kuchenka, blat z szufladami, złoty pojemnik i kosz na lodówce, goły tynk, jeden obraz.

## Referencje (6 z 10)
1 WYC_M10_stol_przejscie (rola skrócona), 2 okno_bez_plytek, 3 kuchenka_blat_lodowka, 4 podloga_parkiet (bez zmian), 5 Marek, 6 Aga.

## Zmiany w prompcie (tylko UJ8-28 START)
Kadr: nowa kamera "close", dwoje w środku, róg stołu w dolnym prawym rogu. Pokój: goły musztardowy tynk za kuchenką i lodówką, płytki tylko wąskim pasem za zlewem, jeden obraz nad krzesełkiem, blat z szufladami między kuchenką a lodówką, ciemnoszara kuchenka, złoty pojemnik i kosz na lodówce. Stół jak w UJ8-27/29: podkładka z talerzem, kubek ze sztućcami, trzy luźne kartki i jeden gruby wydruk przy brzegu od przejścia. Avoid rozszerzony. Zachowane: parkiet, firanka plus zasłona, kanon kuchni.

## Wyniki
- Słowa promptu: 642 (limit 650). Koszt rundy 0,083 USD.
- prompty_P0 uruchomiony, ZLECENIA odświeżone (--zapisz), inne klatki bez zmian w JSON.
- Dry-run --tylko UJ8-28_START: rundy=4/6 gotowa; błędy kompletności 0; zadania sieciowe 0.
- macierz_zaleznosci check: DIFF RAZEM = 0. skan_zestawu: błąd 0.
- Nie ruszono zlecenia_seedream_G.py, rejestru wydatków, licznika rund.
