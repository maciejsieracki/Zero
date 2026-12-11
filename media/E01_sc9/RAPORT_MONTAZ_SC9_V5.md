# RAPORT MONTAZ SC9 V5 (Operator, lokalnie, 0 USD)

Status: **po operatorze, niezatwierdzone**. v3 i v4 nietkniete. Teksty sceny 9 bez zmian (ECHO-353), bez muzyki (P3=A).

## Pliki
- `montaz/E01_SCENA09_v5_z_dzwiekiem.mp4` (58,500 s, 1404 kl., 6,6 MB), kopia `media/E01_ADAM_do_testow/E01_SCENA09_ADAM_podglad_v5.mp4`.
- Skrypty: `zloz_sc9_v5.sh`, `zloz_dzwiek_sc9_v5.py`, `foto_wnuczki_podmien_UJ13-07.py`, `retusz_spinka_UJ13-04B.py`, konfiguracje `*_v5.json`.
- Podglady przed/po: `podglad_v5/` (wydruk W2/W3, telefon, ciecia, czysta klatka).

## Poprawki
1. **Zdjecie w telefonie (ECHO-358 P11=A):** w 97 klatkach UJ13-07 kolo ze starym zdjeciem zastapione zatwierdzonym zdjeciem babci z wnuczkami; uzyte tylko wykadrowane kolo o srednicy 1600 px (mgla zaczyna sie ok. 1000 px od srodka, w kadrze jej nie ma). Pozycja kola wykrywana w kazdej klatce, tor wygladzony (dryf do 1,5 px). Poza kolem 0 zmian pikseli.
2. **Wydruk 04B:** spinka usunieta lokalnie (`..._04B_..._lokalny_v1`, 0 zmian poza maska). Krawedzie tekstu 04B i 04C zmiekczone (warstwa PIL, rozmycie 4,0 i 3,5 px w kadrze 2560, krycie 0,80), tekst nadal czytelny, wyglada jak rozmyty wydruk.
3. **Trzy ujecia wydruku:** sprawdzone na klatkach: plan ogolny 14,0-16,5 s, nazwisko autora 16,5-19,0 s, przypis o Verze 19,0-21,5 s; ciecia na pelnych klatkach, bez ruchu kamery, warstwy tekstu zgodne z `wydruk_sc9_konfig_v5.json`. Scena trwa 58,5 s.
4. **Podpis „Aga”:** klatka 32,500 s (pierwsza UJ13-08; w v3 31,000 s przed przesunieciem o 1,5 s) czysta; tak samo UJ13-03 (8,000 s).
5. **Jezyk ekranu laptopa UJ13-02 v2 (ROZBIEZNOSC):** zlecenie mowilo EN, ale klip v2, specyfikacja sceny (TE01) i ECHO-335 maja naglowek PL; jezyk napisow ekranowych jest otwartym pytaniem do wlasciciela (ECHO-151). Nie zgadywalem: v5 zostaje PL.

## NIEWYKONANE (platne)
Ukrycie jednej kartki wydruku (UJ13-05 r2, P19=A, ok. 0,4 USD za runde, najpierw pokazanie klatek, ECHO-362). W v5 jest dotychczasowe ujecie UJ13-05 (przesuwanie calego stosu, 21,5-25,5 s); **oznaczone jako do wymiany**, nie udaje wykonania.

## Dzwiek v5
Przeniesiony z v4 z przesunieciem +1,5 s po 14 s (te same efekty i tlo). Poziom: v4 mial -28,3 LUFS, bo scena nie ma mowy, a tlo i efekty miksowano cicho; ECHO-199 (-20,5 LUFS) dotyczy mowy. Wg zlecenia podniesiono calosc jednym wzmocnieniem +7,45 dB (bez limitera, balans bez zmian): **-20,9 LUFS, TP -1,3 dBTP**. Pelne -20,5 LUFS dawaloby po kodowaniu AAC ok. -0,8 dBTP (limit -1), wiec 0,4 LU mniej. Tlo pokoju jest teraz glosne (okna: tlo -19,6, wydruk -22,9, miasto -16,6 LUFS), do decyzji wlasciciela. Cisza < -60 dB: 0.

## Testy
`test_sc9.py` 38 OK; macierz DIFF RAZEM = 0; skan zestawu kod 0.
