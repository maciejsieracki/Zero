# RAPORT MONTAZ SC9 V4 (Operator, lokalnie, 0 USD)

Status: **niezatwierdzony** (ECHO-314). v1-v3 nietkniete.

## Pliki
- `montaz/E01_SCENA09_v4_z_dzwiekiem.mp4` (58,500 s, 1404 kl., 6,5 MB); kopia `media/E01_ADAM_do_testow/E01_SCENA09_ADAM_podglad_v4.mp4`.
- Skrypty w `montaz/`: `zloz_sc9_v4.sh`, `zloz_dzwiek_sc9_v4.py`, `wydruk_sc9_warstwy.py`, `retusz_spinka_UJ13-04A.py`.

## (a) Poprawki
1. **Ekran laptopa**: UJ13-02 = wariant A v2 (naglowek TE01 jako warstwa w klipie). W v3 ekran nie byl zintegrowany.
2. **Napis „Aga”**: w v3 klatka 31,000 s (pierwsza klatka UJ13-08) miala „Aga” na twarzy, tak samo naglowek TE01 w klatce 8,000 s. W v4 nakladki na pol-otwartym przedziale klatek: pierwsze klatki UJ13-08 i UJ13-03 czyste (0,4).
3. **Chowanie wydruku: lokalnie sie nie da.** UJ13-05 pokazuje przesuwanie calego stosu; nie ma klatek ani klipu z jedna kartka. Potrzebny nowy klip UJ13-05 r2 (5 s, Flash 480p, ok. 0,34 USD) plus nowa klatka startu (ok. 0,02-0,05 USD): ok. 0,4 USD na runde, do ok. 1,2 USD przy 3 rundach. 

## (b) Trzy ujecia wydruku (dostarczone klatki 04A/B/C, PWN)
- 04A: spinka usunieta lokalnie (`_lokalny_v1` + `.meta.json`, 0 zmian poza maska); r1 nietkniete.
- 04B/04C: tekst jako warstwa PIL (szeryfowa, mnozenie z papierem, obrot -4,3 i -0,45 stopnia, ok. 30 i 24 px w 854). Teksty: `naklad_sc9/WYDRUK_*_{pl,en}.txt`; EN to propozycja robocza (render sprawdzony, klipu EN nie skladano).
- Kolejnosc 04A, 04B, 04C po 2,5 s, ciecia, bez ruchu kamery. **Scena rosnie z 57 do 58,5 s**; zdarzenia po 14 s przesuniete o 1,5 s (do decyzji, czy akceptowac).

## (c) Zdjecie w telefonie (wnuczki): specyfikacja dla platnego operatora
Zrodlo: UJ13-07; kolko ok. 91 px (w 854x480) stoi w miejscu (dryf do 1,5 px przez 97 kl.).
- **Sciezka A (zalecana)**: tylko nowe zdjecie 1:1 (receptura `FOTO_Aga_z_dziewczynkami_flash_v1`, referencje Aga + 5 klatek stylu, prompt „dwie male wnuczki”, bez liczby lat i tekstu). Wyglad dziewczynek rozstrzyga wlasciciel. Koszt 0,018 USD/proba, 3 proby 0,054 USD. Wideo: 0 klipow do przegenerowania, 97 klatek podmienia lokalnie 0 USD (jak ekran laptopa).
- Sciezka B: nowa klatka startu i klip UJ13-07 (4 s): ok. 0,27 USD + 0,02-0,05 za runde, do ok. 1,1 USD.

## (d) Dzwiek v4
Bez muzyki (P3 otwarte), bez mowy. Tlo plus 8 efektow jak v3, przesuniete +1,5 s po 14 s. −28,3 LUFS (jak v3), szczyt −8,9 dBFS (v3: −10,2), cisza <−60 dB: 0; okna: tlo −27,4, wydruk −30,4, miasto −24,4. Obwiednie efektow nad tlem +3,6 do +10,7 dB (jak v3).

## Testy
test_sc9.py 38 OK; macierz DIFF RAZEM = 0; skan kod 0.
