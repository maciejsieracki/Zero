# RAPORT MONTAZ SC9 V5B

Status: **po operatorze, niezatwierdzone**. v5 nietkniete (nie nadpisane). Teksty sceny 9 bez zmian (ECHO-353), bez muzyki (P3=A).

## Plik
`montaz/E01_SCENA09_v5b_z_dzwiekiem.mp4` (58,500 s, 1404 kl., 6,6 MB), kopia `media/E01_ADAM_do_testow/E01_SCENA09_ADAM_podglad_v5b.mp4`. Skrypty obok pliku, podglady w `podglad_v5b/`.

## Poprawka lokalna (EVAL v5, punkt 2: FAIL -> do ponownej oceny)
Telefon w UJ13-09 (37,5-44,5 s) pokazywal stare zdjecie. Teraz jest to samo zatwierdzone zdjecie co w UJ13-07 (ECHO-358 P11=A).
- Telefon sie obraca, wiec kolo staje sie elipsa (w kl. 99-101 bardzo waska). Metoda: elipsa kola z progowania w kazdej klatce 0-101, potem afiniczne dopasowanie (ECC) starej zawartosci kola, co daje obrot, pochylenie i skale. Nowe zdjecie (tylko wykadrowane kolo, bez mgly) wstawione ta sama transformacja, brzeg z antyaliasingiem, zmiekczenie jak w reszcie wideo.
- Korelacja dopasowania min. 0,85. Zdjecie obraca sie razem z telefonem. Kl. 102+ (telefon odlozony) bez zmian, kola tam nie ma.
- Kontrola: przed kodowaniem 0 zmian pikseli poza maska kola. Po kodowaniu klipu (CRF 12) srednia roznica poza kolem ok. 2/255 w oknie 37,5-44,5 s (strata kompresji, nie zmiana tresci); poza oknem v5b = v5 (srednia 0,008/255).
- Do oceny: w kl. 93-95 stare kolo mialo poswiate, nowe jest ostrzejsze.

## Dzwiek
Strumien audio identyczny z v5 (porownanie probek: zgodne, czasy bez zmian). -20,9 LUFS przy celu -20,5 (ECHO-199), TP -1,3 dBTP (limit <= -1). v4 mial -28,3 LUFS (scena bez mowy, tlo miksowane cicho); pelne -20,5 dawaloby po AAC ok. -0,8 dBTP, wiec 0,4 LU mniej. Glosnosc tla do decyzji wlasciciela.

## NIEWYKONANE (platne, nie ruszane)
UJ13-05, punkt 10 EVAL: ukrycie jednej kartki wydruku (P19=A, ok. 0,4 USD za runde, najpierw pokazanie klatek, ECHO-362). W v5b nadal stare ujecie (przesuwany caly stos, 21,5-25,5 s), oznaczone jako do wymiany.

## Testy
`test_sc9.py` 38 OK; macierz DIFF RAZEM = 0; skan zestawu kod 0.
