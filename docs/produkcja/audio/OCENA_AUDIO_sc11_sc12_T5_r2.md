# Ocena — AUDIO-sc11-sc12-T5, runda 2 (commit ae04b13)

Data: 2026-12-09. Rola: Evaluator. Mierzyłem własnym kodem: numpy (ramki 10 ms, mowa = ≥3 ramki nad progiem), ffmpeg `ebur128=peak=true` i `silencedetect`. Skryptów Operatora nie uruchamiałem.

## Werdykt: **PASS**

## 1. Pary pytanie→odpowiedź ≤ 1 s (gorszy z progów −35/−40)

- sc. 11 v2: 0,76 / 0,76 / **0,98** s.
- sc. 12 v1: 0,79 / 0,77 / 0,77 / 0,76 / 0,77 / 0,79 s.
- T−5 v2: brak par. Pauza wewnątrz W05-001 trwa 10,73–11,25 s, czyli 0,52 s przy −35 dBFS. Między 10,82 a 11,19 s jest naturalny oddech na poziomie −35…−42 dBFS (silencedetect −50 dB ciszy nie widzi). Pauza jest słyszalna i nie jest zlana.
- Ciągłość T−5: v2 w 5,4–10,8 s jest identyczne z v1 próbka w próbkę. Dalsza część od 11,30 s odpowiada v1 od 13,05 s, przy tym samym przesunięciu pliku (start 5,45 s). Korelacja z surowym `E01-W05-001_v2.mp3` daje jednolity residuum ≤ −8,9 dB na każdym bloku 0,5 s. Wstawek i ucięć nie ma.

## 2. Poziomy

| | LUFS flac / mp3 | TP flac / mp3 [dBTP] |
|---|---|---|
| T−5 v2 | −20,5 / −20,8 | −4,0 / −4,3 |
| sc. 11 v2 | −20,7 / −20,9 | −2,8 / −3,1 |
| sc. 12 v1 | −20,8 / −21,0 | −4,7 / −5,0 |

- Wszystkie pliki są dual mono, 48 kHz.
- S07-004: v2/v1 = −1,50 dB na każdej próbce (rozrzut −1,49…−1,51). Łącznie daje to −3,0 dB względem neutralu. Okno mowy ma −22,8 LUFS, a sąsiednie kwestie −20,4…−20,5.
- Granice odcinka (34,075 i 35,675 s) leżą na poziomie −108 i −90 dBFS. Maksymalny skok próbki wynosi 9e-6, więc trzasków nie ma.

## 3. sc. 11 v2 a v1

Długości są równe. Różne próbki występują wyłącznie w 34,0752–35,6749 s.

## 4. Mapy

- T−5 v2: odcinki ciągłe, suma = plik = **42,25 s**. UJ14-01 i odcinek od 18,25 s są identyczne z v1 (1:1).
- Okna przeliczone z mojego pomiaru:
  - UJ14-02: 1,50–7,19 s (koniec oddechu przy −40 dBFS; klip kończy się 7,21 s);
  - UJ14-03: 1,00–6,38 s (6,40 s przy −50 dB).
  Oba okna są zgodne z 1,50–7,20 i 1,00–6,40.
- sc. 11 os v2 różni się od v1 tylko opisem, ścieżkami i polami S07-004 (cel −23,5, korekta −3,0).
- mowa_od/do wszystkich kwestii zgadza się z moim pomiarem przy −35 dBFS.

## 5. Higiena

- Commit ma 10 plików A i 1 M (raport, same dopisania).
- Pliki v1 nie zmieniły się od 8a7db2b.
- W diffie nie ma kluczy ani tokenów.
- Commit niczego nie usuwa.

## 6. GOAL

Zakres raportu zgadza się z GOAL: tylko dialogi (ECHO-221), −20,5 LUFS, pary ≤ 1 s, TP bez limitera, wersje v2 obok v1.
Uwaga: raport nie ma jawnej linii „GOAL”. Przy następnym raporcie warto ją dopisać.

Odsłuch właściciela nadal czeka dla S07-004 (−3 dB) i dla oddechu w pauzie T−5.
