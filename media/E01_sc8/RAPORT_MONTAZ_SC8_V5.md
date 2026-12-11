# RAPORT MONTAZ SC8 V5 (Operator, 0 USD)

Film niezatwierdzony (ECHO-314): wymaga Evaluatora i FC. `montaz/E01_SCENA08_v5_z_dzwiekiem.mp4` (10,5 MB, 77,042 s, SHA-256 ec45bba06c...), podglad `media/E01_ADAM_do_testow/E01_SCENA08_ADAM_podglad_v5.mp4` (5,1 MB). v1-v4 nietkniete. Skrypty `zloz_sc8_v5_dzwiek.py`, `pomiar_sc8_v5.py` (+ JSON, mapa klatek). Bez nowych generacji.

## Zmiana wg EVAL v4 (jedyna)
Seria zbliżeń Marty (UJ9-05, 06, 07) przerwana wstawką planu ogólnego sali w UJ9-06, 29,25-30,5 s. Źródło: UJ9-03, klatki 138-168 (Marta stoi przy telefonie na pustym stanowisku). UJ9-14 odrzucone: Marta po rozmowie, ręce w dół. UJ9-03 daje to samo miejsce, światło i obsadę. Wstawka zastępuje klatki UJ9-06, więc długość, oś i audio v7 bez zmian (strumień audio identyczny z v4). Kwestia 003 kończy się w 28,16 s; we wstawce brak kwestii.

## Pomiary (v4 -> v5)
Obraz 1849 kl. = audio, lag 0. Całość -24,2 LUFS, TP -3,4 dBTP, przesterów 0 (bez zmian). Mowa na oknach -20,0 LUFS. Kolejność 001-008 rosnąca. Start ust vs mowa ≤0,02 s (004 jak w v4). Linia 006: mowa przy zamkniętych ustach 0,06 s, jak v4. Brak luk poniżej -50 dBFS. Zbliżenia Marty: 5,6 s, 3,75 s, wstawka, 2,1 s, 6,0 s.

## Ryzyka
- Na planie ogólnym Marta nie trzyma słuchawki przy uchu (w UJ9-03 sięga do aparatu).
- Pierwsze klatki wstawki: końcówka kroku.
- Wygląd UJ9-02 i wstawek w 006: decyzja właściciela.

Testy: test_sc8.py OK (31; ODMOWA = testy negatywne), macierz DIFF RAZEM = 0, skan kod 0.
