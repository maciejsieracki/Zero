# Ocena — AUDIO-sc11-sc12-T5, runda 2 (commit ae04b13)

Data: 2026-12-09. Evaluator. Własny pomiar: numpy (ramki 10 ms, mowa ≥3 ramki nad progiem), ffmpeg `ebur128`, `silencedetect`.

## Werdykt: **PASS**

## 1. Pary pytanie→odpowiedź ≤ 1 s (gorszy z progów −35/−40)

- sc. 11 v2: 0,76 / 0,76 / **0,98** s.
- sc. 12 v1: 0,79 / 0,77 / 0,77 / 0,76 / 0,77 / 0,79 s.
- T−5 v2: brak par. Pauza w W05-001: 10,73–11,25 s (0,52 s, −35 dBFS), w środku naturalny oddech −35…−42 dBFS. Słyszalna, niezlana.
- Ciągłość: 5,4–10,8 s = v1 próbka w próbkę; od 11,30 s = v1 od 13,05 s (to samo przesunięcie pliku 5,45 s). Korelacja z surowym `E01-W05-001_v2.mp3`: residuum ≤ −8,9 dB w każdym bloku 0,5 s. Bez wstawek i ucięć.

## 2. Poziomy

| | LUFS flac / mp3 | TP flac / mp3 [dBTP] |
|---|---|---|
| T−5 v2 | −20,5 / −20,8 | −4,0 / −4,3 |
| sc. 11 v2 | −20,7 / −20,9 | −2,8 / −3,1 |
| sc. 12 v1 | −20,8 / −21,0 | −4,7 / −5,0 |

- S07-004: v2/v1 = −1,50 dB (−1,49…−1,51) na każdej próbce, razem −3,0 dB od neutralu; −22,8 LUFS wobec −20,4…−20,5 sąsiadów.
- Granice (34,075 / 35,675 s) na −108 / −90 dBFS, skok próbki ≤ 9e-6: bez trzasków.

## 3. sc. 11 v2 a v1

Długości równe; różne próbki wyłącznie w 34,0752–35,6749 s.

## 4. Mapy

- T−5: suma odcinków = plik = **42,25 s**; UJ14-01 i odcinek od 18,25 s = v1. Okna z pomiaru: UJ14-02 1,50–7,19 (klip 7,21), UJ14-03 1,00–6,38/6,40 — zgodne z 1,50–7,20 i 1,00–6,40.
- sc. 11 os v2 ≠ v1 tylko w opisie, ścieżkach i S07-004 (cel −23,5, korekta −3,0); mowa_od/do zgodne z pomiarem −35 dBFS.

## 5. Higiena

10 plików A, 1 M (raport, same dopisania); v1 bez zmian od 8a7db2b; brak kluczy i usunięć.

## 6. GOAL

Zakres raportu = GOAL (dialogi ECHO-221, −20,5 LUFS, pary ≤ 1 s, TP bez limitera, v2 obok v1). Uwaga: brak jawnej linii „GOAL”.

Odsłuch właściciela: S07-004 (−3 dB), oddech w pauzie T−5.
