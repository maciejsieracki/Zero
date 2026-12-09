# Ocena AUDIO-sc9-T7-sc10, runda 3 (Evaluator)

**Werdykt: PASS**

Wytwór: commit ff31ea8, `E01_SCENA10_dialog_v3.{flac,mp3}`, `_os_v3.json`. Wszystkie liczby pochodzą z moich pomiarów: ffmpeg ebur128 i silencedetect oraz numpy na ramkach 5–10 ms, progi −35 i −45 dBFS.

| # | Kryterium | Wynik |
|---|---|---|
| 1 | P3-004→005 w 2,0–2,6 s | 2,315 s przy −35 dBFS, 2,175 s przy −45 dBFS. silencedetect na MP3 (−45 dB): 2,178 s. **OK** |
| 2 | Pary ≤1 s | 001→002 0,71/0,69; 003→004 0,69/0,56; 006→007 0,66/0,26; 007→008 0,66/0,64; 016→017 0,70/0,58; 020→021 0,71/0,69. Przerwanie 010→011: 0,250/0,135 s. Przerwa jest dodatnia, więc nic się nie nakłada, a początek P3-011 nie jest ucięty. Pauzy ze scenariusza: 09→10 2,43/2,34 s, 24→25 2,33/2,21 s. Pary z blokadą Q-05 wg mapy ≤0,71 s. **OK** |
| 3 | Stuk P3-010 | Surowy plik: mowa opada do −45 dBFS przy 0,88 s, stuk ma −34,1 dBFS przy 1,00 s. W v2 ten fragment (83,97–84,01 s osi v3) miał −30,9 dBFS, w v3 ma −49,3 dBFS. v3 zgadza się z v2 próbka w próbkę do 83,933 s, czyli do 0,93 s pliku, a mowa w mapie kończy się na 83,783 s. **OK** |
| 4 | Różnice v2→v3 | Obie wersje są monofoniczne (L = R). v3 jest krótsza o 152 000 próbek (3,1667 s). Usunięty fragment v2 to cyfrowa cisza (szczyt −240 dBFS). Po przesunięciu jedyne różnice leżą w 83,933–84,123 s, czyli w ogonie P3-010. Do 54,815 s pliki są identyczne. W JSON zmieniło się tylko out UJ11-10 (z 5,0 na 1,8333). **OK** |
| 5 | LUFS/TP | FLAC: I −20,5 LUFS, TP −4,0 dBTP. MP3: I −20,8 LUFS, TP −4,3 dBTP. Same odcinki mowy (sklejone z FLAC): −20,0 LUFS. Poza oknami mowy ±0,4 s szczyt wynosi −53,3 dBFS. W skrypcie nie ma limitera, kompresora ani loudnorm, a `limiter=False`. **OK** |
| 6 | Mapa JSON | 45 ujęć od 0 do 201,625 s, bez luk, a długość każdego ujęcia równa się out − in. Wszystkie 25 kwestii mieści się w swoich ujęciach. Od P3-005 kwestie są przesunięte o 3,166–3,167 s. **OK** |
| 7 | Integralność | Commit tylko dodaje pliki: 0 usuniętych linii, żadnego usuniętego pliku. Od rundy 2 nikt nie zmieniał v1, v2, sc. 9, T−7 ani surowych plików kwestii. Klucz API ma wartość `proxy-injected` i nie znalazłem innych sekretów. GOAL w raporcie zgadza się z tematem (ECHO-221/172/176/199, TP ≤ −1). **OK** |

**Uwagi (nie blokują):**
- Przerwa 005→006: 3,37 s, jak w v2.
- Zanik od 0,93 s przycina resztkę wybrzmienia P3-010 na poziomie około −44 dBFS.
- Kwestie P3-015 i P3-022 nadal są zablokowane (Q-05).
