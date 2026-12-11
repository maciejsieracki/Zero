# EVAL1: nagranie „Już wiem.” (P2-014B, UJ8-23, Marek)

Werdykt: **PASS** (z uwagami, bez poprawki przed v13).

Pomiar własny (ffmpeg ebur128/silencedetect, obwiednia RMS 10 ms, autokorelacja F0), raport czytany po pomiarze.

## Punkty
1. Długość mowy (plik surowy): 850 ms przy -35 dB, 930 ms przy -40 dB, 950 ms przy -45 dB. Cel 870 ±60 (810-930): mieści się przy progach -35/-40; przy niższych progach ogon na granicy. Start mowy 0,14 s od początku pliku, jak w raporcie.
2. Głośność: -20,9 LUFS (cel ok. -20,5, ECHO-199; odchyłka 0,4 LU, akceptowalna dla klipu 1,1 s), szczyt -6,6 dBFS, zapas do -1 dBTP duży.
3. Głos: mediana F0 107 Hz wobec 111 Hz w zatwierdzonym E01-P2-014 (ta sama postać); meta podaje voice_id i ustawienia ze spec. Zgodne.
4. Próby 2/3, kredyty 43/500, licznik konta przed/po spójny z sumą. Zgodne.
5. Pliki nowe (_v1 + _surowe + .meta.json), bez nadpisywania; brak montażu do filmu. Zgodne.
6. Raport 230 słów (≤250). Zgodne.

## Uwagi (nie blokują)
- Znacznik próby 2 rozszerzony o „slow, unhurried” względem spec; ujawnione w meta.
- Brak skryptu lub logu wywołań w repo; odtworzenie tylko z meta.
- Treść i dykcja niesprawdzone przez ASR ani człowieka (brak narzędzia); do odsłuchu właściciela.
- Spec nadal ma status DRY-RUN; zaktualizować przy montażu v13.
