# RAPORT MONTAZ SC8 V2 (Operator, 0 USD)

Film niezatwierdzony (ECHO-314): wymaga Evaluatora i FC. `montaz/E01_SCENA08_v2_z_dzwiekiem.mp4` (10,7 MB, 83,625 s, SHA-256 dd56a3adccdbbe77810f...), podgląd `media/E01_ADAM_do_testow/E01_SCENA08_ADAM_podglad_v2.mp4` (5,4 MB). v1 nietknięte; skrypty `*_v2`/`_v5` w `montaz/`.

## Zmiany wg EVAL
1. Napis „T−9”: pogrubiony, 46 px z obrysem (było 22), 0,2-3,5 s, w całości w UJ9-01 (cięcie 3,71 s go nie przecina).
2. Szew UJ9-05: przenikanie 4 klatek (`UJ9-05_lokalny_v2`), w filmie ok. 28,2 s; różnica klatek 0,8-0,9 (było skok 2,1 wobec mediany 0,1).
3. UJ9-13 („Tak. Pewnie zakłócenia.”): ruch ust Marty trwa tylko ok. 0,85 s. „Pewnie zakłócenia.” (65,84-66,82 s) leży teraz na ruchu ust (różnica 0,01 s, ogon 0,13 s po zamknięciu ust). „Tak.” (64,91-65,36 s) to głos Marty nad końcem kadru Tomka (cięcie 65,5 s, UJ9-11/12 wydłużone do 5,21 s). Do decyzji: to zmiana układu kwestii (przerwa po 007: 0,38 s).
4. Kwestia 008: −20,8 LUFS (cel −20,5; wzmocnienie ograniczone szczytem −1,2 dBTP, bez limitera).
5. Cisza: start skrócony o 0,29 s (UJ9-01 od 0,29 s); koniec: UJ9-17 do 3,33 s, klawisze głośniejsze (−46 LUFS) i wcześniejsze; cisza końcowa ok. 0,6 s zamiast 3,5 s.
6. UJ9-06: 1,0-10,5 s (−1,5 s); „Kiedy?” w tym samym ruchu ust.
7. UJ9-07_r2 (SHA zgodny z EVAL): ruch ust związany z mową od ok. 1,3 s klipu do 3,4 s; „Rozumiem. Przekażę dalej.” od 1,45 s (40,575-42,485 s), koniec mowy ok. 0,04 s przed końcem ruchu; słuchawka odłożona 5,1 s. Detektor automatyczny wskazał 39,925 s (ruch przed oknem, wdech); pomiar ręczny w JSON.
8. UJ9-02: bez zmian (decyzja właściciela).

## Linia 001
„Numer trzy” (8,26-8,88 s): mowa przekracza ruch ust o ok. 0,7 s; przesunięcie ±0,2 s nie pomaga, więc zostaje. Opcja do decyzji: pominąć frazę (zmiana dialogu) albo regeneracja.

## Pomiary
- Obraz = audio = 83,625 s (2007 kl.), 854x480, 24 kl./s; opóźnienie 0 ms.
- Mowa na oknach −20,0 LUFS; kwestie −20,5 (003 −22,0 celowo, 008 −20,8); całość −24,4 LUFS, TP −1,2 dBTP, przesterów 0.
- Kolejność 001-008 zgodna, bez nakładania; przerwy 12,8; 10,0; 7,3; 9,9; 0,82; 2,6; 0,38 s.
- Start ruchu ust względem mowy: 001, 002, 003, 005-008 w ≤0,02 s.
- Luki poniżej −50 dBFS ≥0,3 s: 0,06-0,37 i końcówka 83,0-83,6 s.

## Testy
`macierz_zaleznosci.py check`: DIFF RAZEM = 0; `skan_zestawu.py`: kod 0. `test_sc8.py` odmawia z powodu SHA klatki UJ9-15 start (odbiór e…e), nie ruszałem.

Uwaga: przypadkowo usunąłem lokalnie pliki sceny 7 `*_v5` (glob), przywrócone z gita bez zmian.
