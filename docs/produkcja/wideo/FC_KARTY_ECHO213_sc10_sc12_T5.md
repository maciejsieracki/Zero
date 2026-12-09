# Final Control: KARTY-ECHO213-sc10-sc12-T5 (po rundzie 2)

**STATUS:** PASS.

**DOMAIN:** wideo, karty ujęć E01.

**TEMAT:** KARTY-ECHO213-sc10-sc12-T5. Runda 2 z 3, bez resetu (r1 `1ed8699` FAIL, r2 `149373e` PASS). Wyzwalacz: ECHO-213.

**GOAL:** okna ust, długości montażu i pliki kwestii w kartach P3, scena7, scena9 i wstawka_T5 są zgodne ze ścieżkami SCENA10 v3, SCENA11 v2, SCENA12 v1 i T5 v2.

**ZMIANY:** tylko ten plik.

**TESTY** (pomiar własny: silencedetect −35/−40 dB przy d = 0,2 i 0,1 s, wyniki takie same; koniec okna = późniejszy z dwóch progów; klip = in_s + t − start_s)

1. **GOAL, ID i licznik: OK.** Obie oceny i oba commity mają ten sam temat i ECHO-213. Rundy idą po kolei r1 → r2. Licznik nie jest zapisany w repo w osobnym miejscu.
2. **Okna: OK.**

| Ujęcie | Mój koniec −35 / −40 | Karta |
|---|---|---|
| UJ11-21 | 3,23 / 3,30 | 2,50–3,30 |
| UJ11-10 | 1,52 / 1,58 | 1,00–1,58 |
| UJ11-34 | 2,96 / 3,01 | 1,80–3,01 |
| UJ12-08 | 6,91 / 6,93 | 1,50–6,92 |
| UJ16-04 | 2,21 / 2,24 | 1,50–2,21 |
| UJ14-02 | 7,03 / 7,21 | 1,50–7,21 |

   Dodatkowo UJ11-32 daje 3,92 (karta 3,92). W UJ14-01 jest cisza przy obu progach. Wyniki r2 dla UJ11-10, -21 i -34 zgadzają się z moimi.
   **Długości: OK.** Pliki FLAC według ffprobe mają 201,625 / 71,125 / 53,083 / 42,250 s. Tyle samo dają sumy kolumn w kartach. In–out wszystkich 77 ujęć zgadza się z JSON (0 różnic). Pliki kwestii w kartach są tym samym zbiorem co w JSON (23/5/9/1).
3. **Diffy: OK.** Usunięte wiersze są zastąpione zapisem „było → jest”. Linie promptów nie zmieniły się. Nie znalazłem sekretów (0 trafień).
4. **Kopie: OK.** Okna w BRIEF sc10 (23) i sc11 (5) oraz w ANALIZA sc11 (5) i sc12/T5 (11) są równe kartom. W ANALIZA sc10 przy P3-012 stoi 2,50–3,30.

**Najsłabsze ogniwo:** start UJ11-21. Na sygnale wychodzi 2,37 s przy −40 dB i 2,44 s przy −35 dB, a karta ma 2,50 s z JSON. Ocena r2 uznaje ten fragment za wdech. Tej analizy przejść przez zero nie powtórzyłem, więc jest niezmierzona. Reguła pomiaru dotyczy tylko końca okna. Drugie słabsze miejsce: koniec UJ16-04 przy −40 dB to 2,24, a karta ma 2,21 (różnica 0,03 s, mniej niż jedna klatka).

**BLOKADY:** Q-05 (UJ11-30 i UJ11-38 bez audio). UJ14-01 trzeba przyciąć do ≤ 3 s (ECHO-195).

**NASTĘPNY KROK:** karty są gotowe do przygotowania wideo. Przy montażu warto sprawdzić na obrazie start UJ11-21.

**DEPLOY:** nie dotyczy.

**PUSH:** NIE WYKONANO
