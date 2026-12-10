# FC r2 GRAF-API-016: sekcja F (Final Control, nie byłem Operatorem ani FC r1)

## WERDYKT: BLOCK (formalny; 7 nowych korekt, wszystkie dopisane na końcu F)
Bez commita, bez płatnego API. Źródła: FC/EVAL klatek, DECYZJE origin @ 25f87a0 (1d48255, ECHO-224/225/253/254/256/257), FC_P02.

## 1. Korekty FC r1: 15 z 15 potwierdzonych
Potwierdzone na źródle: wspólne (ECHO-253 pkt 1 + L4/§0.6), UJ8-02/-21/-18/-11 (cudze FAIL poza wejściami), UJ8-15 (EVAL_P02_b: rozstaw ≈0,3–0,5 m, więc spełnia f1a8ded), UJ8-16 (48eb079: „usta małe” tylko UJ8-23; START przed mową 1,30 s), UJ8-17 (≥3 m wg FC_P02), UJ8-27 (f755fe2), UJ8-29/UJ9-03 (współrzędne zgodne), UJ8-08 (EVAL_P02_a), UJ8-12/UJ9-17 (1d48255 pkt 3; R4 w repo od f3a3673), UJ8-14/-20 (pkt 2), łańcuch 23→24→29 (PORZADKI-05 r3 pkt 3). Zastrzeżenie: FC_P02 wymieniał usta ≈30 px w UJ8-16 jako powód BLOCK; r1 obniżył to do zalecenia, więc w tabeli zostaje „≥40 px”.

## 2. Sprzeczności wiersz kontra dopisek: były
Stare wiersze nadal podają UJ8-12 v3 (UJ8-02), UJ8-23 v2 i M10_mirrored (UJ8-21, -27), „v2/P01 nie jest załącznikiem (DO USTALENIA)”, stare nat. UJ8-27, UJ8-12/UJ9-17 jako „drobna” dla Seedream. Dopisana Tabela ostateczna (32 linie) i korekty r2.

## 3. Nowe korekty (7)
1 sprzeczności, tabela nadrzędna; 2 nagłówek „Seedream 5.5” wobec ECHO-257; 3 UJ8-11/-04: R5 i P01 (starsze FAIL) jako wejścia, wyłączone; 4 UJ8-08 brak nat.; 5 „START v3 (przyjęty)” nie istnieje; 6 wiersze „drobna” z maską vs 1d48255 pkt 3 (DO UST., orkiestrator); 7 właściciele DO USTALENIA (3 nie miały).

## 4. Próby
Współrzędne: sprawdziłem ponad 20 przeliczeń HD↔nat. (UJ8-02, -03, -04, -09, -11, -12 wielokąt, -13, -17, -18, -23, -24, -05-06, UJ9-01, -02, -03, -17): wszystkie w granicach ±1 px. Ścieżki: 10 plików wadliwych (UJ8-02, -03, -05-06, -18, -23 START, -24, -27, UJ9-16, -17 oraz DOWOD R5) istnieje w `git ls-tree` gałęzi produkcyjnej.

## 5. Wejścia
Referencje istnieją: M09, VERA_P2_35, DABROWSKI_P2_41, AGA_P2_mala_*, M10 glowny, widok_S_v5, REF_sala_pelna (ECHO-225). `UJ7-01_start_v5` nie ma na Git (tylko jako „nie ruszać”). Status DYZURNA_30 nieustalony.

## 6. DO USTALENIA
Pałac Kultury UJ9-04/-05/-10: właściciel. UJ9-10 eksport/nowa klatka, pomiar UJ8-15, ECHO-254 dla UJ8-29, UJ8-20 v2 jako kotwica, maski: orkiestrator. Nie rozstrzygałem.
