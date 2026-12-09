# OCENA — KARTY ECHO-213 (sc. 10, 11, 12, T−5), runda 1

Evaluator, 2026-12-09. Wytwór: commit `1ed8699` (9 plików).

## Werdykt: **FAIL**

**Pozycja:** `KARTY_UJEC_P3.md` A0.5, UJ11-21 (`E01-P3-012_v4`). Karta podaje 2,50–3,10, a mój pomiar daje **2,44–3,30**. Koniec różni się o 0,20 s, a nawet przy samym −35 dB o 0,13 s (3,23).
**Poprawka:** końce okien sc. 10 trzeba policzyć z sygnału ścieżki v3 (silencedetect −35/−40 dB, późniejszy koniec), a nie z `mowa_do_s` w JSON. Wartości: UJ11-21 → 2,50–**3,30**; tą samą regułą UJ11-10 → 1,00–**1,58** (karta 1,45), UJ11-23 → 1,00–**1,82** (1,64), UJ11-41 → 1,00–**1,82** (1,70). Kopie w `BRIEF_GRAFIKI_E01_sc10_P3.md` i `ANALIZA_gotowosci_scena10_P3.md` trzeba poprawić razem z kartą. Przyczyna: `mowa_do_s` w JSON jest liczona przed wzmocnieniem kwestii (+2…+10 dB). Po wzmocnieniu wybrzmienie przekracza −40 dB.

## Punkty

1. Okna: sc. 11, sc. 12 i T−5 zgadzają się z moim pomiarem (±0,1 s). Sc. 10 nie zgadza się w 4 ujęciach z 23 (powyżej). **Nie.**
2. Długości montażu 201,625 / 71,125 / 53,083 / 42,250 s są równe ffprobe plików FLAC. In–out wszystkich 77 ujęć zgadza się z JSON (sprawdzone skryptem). **Tak.**
3. Pliki `P3-012_v4`, `S09-009_v2`, `W05-001_v2` są aktualne. **Tak.**
4. Każda zmiana ma ślad „było → jest”. Usunięte wiersze zostały zastąpione wierszami z wartością „było”. **Tak.**
5. Diff dotyczy tylko okien, czasów, długości i plików audio. Prompty nie są ruszone. **Tak.**
6. Kopie okien w ANALIZA i BRIEF są równe kartom. Przenoszą jednak ten sam błąd sc. 10. **Tak (formalnie).**
7. Brak sekretów. Wszystkie pliki leżą w `docs/produkcja/`. **Tak.**

## T−5 / UJ14-01 (zgłoszenie Operatora)

W UJ14-01 (ścieżka 0–4 s) jest cyfrowa cisza: astats daje szczyt i RMS −inf. Mowy nie ma, więc to nie jest błąd ścieżki. **Uwaga:** przy montażu obrazu trzeba skrócić UJ14-01 do ≤ 3 s (A0.2, ECHO-195). Oś przesunie się wtedy o tę samą wartość, a okna w klipach zostaną bez zmian.

## 8 losowych okien (własny pomiar; klip = in_s + t − start_s)

| Ujęcie | Mowa w ścieżce [s] | start_s / in_s | Moje okno | Karta | OK |
|---|---|---|---|---|---|
| UJ11-06 | 26,00–29,73 | 25,000 / 0 | 1,00–4,73 | 1,00–4,71 | tak |
| UJ11-21 | 97,52–98,38 | 95,083 / 0 | 2,44–3,30 | 2,50–3,10 | **nie** |
| UJ11-39 | 170,54–178,04 | 170,250 / 0,708 | 1,00–8,50 | 1,00–8,47 | tak |
| UJ12-04/05 | 15,11–27,54 | 14,667 / 1,042 | 1,49–13,91 | 1,50–13,92 | tak |
| UJ12-07 | 34,13–35,66 | 32,625 / 0 | 1,50–3,03 | 1,50–3,03 | tak |
| UJ16-08 | 30,46–34,07 | 25,958 / 0 | 4,51–8,11 | 4,50–8,11 | tak |
| UJ16-10 | 36,25–36,85 | 35,792 / 1,042 | 1,50–2,10 | 1,50–2,04 | tak |
| UJ14-03 | 11,21–16,63 | 11,208 / 0,958 | 0,96–6,38 | 1,00–6,38 | tak |
