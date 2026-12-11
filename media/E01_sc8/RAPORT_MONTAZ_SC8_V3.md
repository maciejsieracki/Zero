# RAPORT MONTAZ SC8 V3 (Operator, 0 USD)

Film niezatwierdzony (ECHO-314): wymaga Evaluatora i FC. `montaz/E01_SCENA08_v3_z_dzwiekiem.mp4` (10,3 MB, 79,542 s, SHA-256 e6331a4313...), podgląd `media/E01_ADAM_do_testow/E01_SCENA08_ADAM_podglad_v3.mp4` (5,0 MB). v1 i v2 nietknięte. Skrypty `*_v6`/`*_v3`, `pomiar_sc8_v3.py` (+ JSON).

## Zmiany
1. **UJ9-10_r3** (SHA zgodny z raportem paczki). Pomiar ust: subtelny ruch 1,42-2,25 s, otwarcie 2,46-3,67 s, potem usta zamknięte do 4,6 s, dalej 4,6-5,8 s i 6,8-7,6 s. Skan przesunięcia: najlepsze pokrycie mowy dla początku kwestii 1,3-1,4 s klipu, wybrane 1,40 s (v5: 1,21 s). Wejście w klatce 17 (przerwa 0,97 s).
2. **Linia 001**: UJ9-02 kończy się w klatce 95 (7,667 s; usta zamknięte od ok. 3,92 s klipu), potem Marta z UJ9-03; „Numer trzy” (8,26-8,88 s) głosem zza kadru. Scena krótsza o 4,04 s (przerwa 001→002 8,75 s zamiast 12,8 s).
3. **Linia 008**: „Pewnie zakłócenia.” +2,4 dB (−20,7 LUFS; było −22,9), „Tak.” −5 dB (−20,2; było ok. −15), bez limitera.
4. Ambient w UJ9-17 +5 dB; ostatnie 1,5 s ok. 4 dB głośniej. Reszta jak v2 (UJ9-06 −1,5 s, T−9, dissolve UJ9-05, UJ9-13, UJ9-07_r2, stuk słuchawki 5,1 s). UJ9-02 wygląd bez zmian.

## Pomiary
- Obraz = audio (1909 kl.), 854x480, 24 kl./s, lag 0 ms.
- Całość −24,5 LUFS, mowa na oknach −20,1 LUFS, TP −3,4 dBTP, przesterów 0.
- Kolejność 001-008 poprawna, bez nakładania; przerwy 8,75; 10,0; 7,29; 9,89; 0,97; 2,44; 0,38 s.
- Start ust vs mowa ≤0,04 s (001-003, 005-008); 004 (UJ9-07): detektor wskazuje wdech (0,65 s), jak w v2 pomiar ręczny.
- Ciche luki <−50 dBFS ≥0,3 s: 0,06-0,37 s i ok. 79,0-79,3 s.

## Reszta do decyzji
- **006**: mowa pokryta ruchem ust w 70%. Pierwsza fraza (3,11 s): ruch ust 2,0 s, ok. 0,85 s ostatniej części („…ośmiu godzin”) przy zamkniętych ustach; fraza 2 zaczyna się ok. 0,4 s po otwarciu ust, fraza 3 ok. 0,1 s przed. Offset tego nie naprawi; opcje: skrócenie pauz między frazami albo zwolnienie obrazu.
- 008: „Tak.” nadal głosem Marty nad twarzą Tomka (jak v2).
- Skrócenie sceny o 4,04 s w 001 to zmiana rytmu; wymaga akceptacji.

Testy: macierz DIFF RAZEM = 0; skan kod 0.
