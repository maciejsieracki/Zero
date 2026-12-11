# RAPORT MONTAZ SC8 V4 (Operator, 0 USD)

Film niezatwierdzony (ECHO-314): wymaga Evaluatora i FC. `montaz/E01_SCENA08_v4_z_dzwiekiem.mp4` (10,4 MB, 77,042 s, SHA-256 c672479501...), podglad `media/E01_ADAM_do_testow/E01_SCENA08_ADAM_podglad_v4.mp4` (5,3 MB). v1-v3 nietkniete. Skrypty `zloz_dzwiek_sc8_v7.py`, `zloz_sc8_v4_dzwiek.py`, `pomiar_sc8_v4.py` (+ JSON, mapa klatek). Bez nowych generacji.

## Zmiany wg EVAL v3
1. **Linia 006.** Usta Marty otwarte (odczyt wizualny, +-0,1 s): 50,75-51,90; 53,00-53,97; 55,15-55,75 (czas v3). Fragmenty z niedopasowanymi ustami zaslaniaja trzy wstawki Tomka z nieuzytego ogona klipu UJ9-11-12 (klatki 126-167, usta zamkniete, wstawki 0,46-1,1 s; dwie krotsze czesciowo od tylu). Pomiar (tolerancja 0,2 s, tylko klatki z Marta): mowa przy zamknietych ustach 0,06 s (v3: 1,70 s), usta otwarte bez mowy 0 s. Marta widoczna przy 3,05 z 4,94 s mowy (62%), reszta mowy jest nad Tomkiem.
2. **Poczatek/koniec.** Dodany cichy room tone (szum rozowy -52 dBFS RMS, bez nowych nagran; ambient z pliku jest prawie niemy), na poczatku i w ostatnich ok. 9 s; muzyka wchodzi wolniej (4 s w dB). Pierwsze 0,25 s: -57 dBFS RMS (v3: ok. -75), potem -52...-47. Ostatnie 2 s: -52 dBFS RMS (v3: -55...-70), zanik tylko w ostatnich 0,35 s. Cichych luk < -50 dBFS: 0 (v3: 3). Ambient +5 dB z v6 zastapiony.
3. **Rytm.** UJ9-05 -8 kl., UJ9-06 -18 kl. z poczatku i -34 z konca (razem -2,5 s, tylko w ujeciach bez kwestii; kwestie kotwiczone jak w v3). Przerwa 002-003: 8,9 s (bylo 10,0), zbliżenia Marty: 5,6 + 7,3 + 6,0 s (bylo 5,9 + 9,5 + 6,0). To nadal trzy kolejne zbliżenia; pelne rozbicie wymagaloby innego ujecia (propozycja: krotka wstawka szerokiego planu sali UJ9-03/14 w UJ9-06, decyzja wlasciciela).

## Pomiary (v3 -> v4)
Calosc -24,5 -> -24,2 LUFS, TP -3,4 -> -3,4 dBTP, przesterow 0; mowa na oknach -20,1 -> -20,0 LUFS (ECHO-199 ok); obraz = audio (1849 kl.), lag 0; kolejnosc 001-008 bez nakladania; start ust vs mowa 001-003, 005, 007, 008 <= 0,02 s; 004 jak w v3 (detektor lapie wdech).

## Do decyzji / ryzyka
- Tomek we wstawkach patrzy w lewo, jak Marta (linia wzroku); wstawki powtarzaja te same klatki, czesc od tylu (bez zmiany tempa).
- Okna ust z odczytu 0,125 s, nie z automatu.
- Skrocenie o 2,5 s zmienia rytm; muzyka 1:1.
- Wyglad UJ9-02: bez zmian, decyzja wlasciciela.

Testy: test_sc8.py OK (31; linie ODMOWA to testy negatywne), macierz DIFF RAZEM = 0, skan kod 0.
