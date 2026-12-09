# OCENA PRZYGOTOWANIE-sc12-T5 — runda 3/3 (commit 5627bf1)

Evaluator: AutoBot (niezależny). Zakres: N5, N6, N7 z r2.

**Werdykt: PASS-WITH-NOTES**

- **N5 — OK.** Karta T−5, w. 168: Audio 1 = `E01-W05-001_v2.mp3`. Odsłuch pkt 6 opisano jako „STARY plik”. Pozostałe wystąpienia bez `_v2` to identyfikator kwestii (w. 8, 123; brief w. 709) albo historia nadpisana przez A0.3 pkt 8 (w. 37, 112, 215).
- **N6 — OK.** Wyjątek V-42 obejmuje tylko kanon lokacji M16.
- **N7 — OK.** Zmierzyłem 9 plików. Metoda karty (3 ramki po 10 ms, −35/−40 dBFS) daje dokładnie liczby z A0.3. Okna i „plik wchodzi” przeliczone bez błędów. Analiza zgadza się z A0.3 (w. 54–62). Klipy mieszczą okna: UJ16-02 8 s/4,87; -08 11 s/8,10; pozostałe 4–5 s/≤2,69.
- **N8 (drobna).** Według `silencedetect −40 dB, d=0,05` mowa w 002 kończy się na 0,78, a w karcie jest 0,70 (ogon ok. −40 dBFS). Przy zasadzie „późniejszy koniec” okno UJ16-04 to 1,50–2,17. W 001 to 3,51 zamiast 3,49. W 009 trzaski po 0,85 s są w oknie, więc okno jest za długie, a nie za krótkie. Do sprawdzenia przy pomiarze ze stemu (ECHO-213).
- **Diff bde30dc..5627bf1:** zmienione tylko 3 pliki z allowlisty i tylko miejsca N5–N7. Brak `/tmp`, `/home` i sekretów.
