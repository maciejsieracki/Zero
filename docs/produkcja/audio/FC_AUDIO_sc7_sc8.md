# FINAL CONTROL — AUDIO-sc7-sc8 (pełne audio scen 7 i 8)

Final Control (AutoBot), 2026-12-08. Punkt odniesienia: wytwór `media/audio_scen/E01/E01_SCENA07_audio_v6.flac/.mp3`
i `E01_SCENA08_audio_v3.flac/.mp3`. Pomiary własne (ffmpeg ebur128/volumedetect, numpy/scipy BS.1770).

## Werdykt: **PASS** (z uwagami, żadna nie dotyczy GOAL ani granic)

| # | Kontrola | Wynik |
|---|---|---|
| 1 | GOAL vs ECHO | GOAL = ECHO-205. Każda zmiana ma ECHO: 206 (muzyka całość), 207→211→212 (głos Agi, 212 jawnie zastępuje 211), 208 (E-es-a), 209 (mniej „Wiem.”), 214 (akceptacja odsłuchu). R4–r6 tylko sc. 7, bo zmiany dotyczyły tylko sc. 7; sc. 8 v3 bez zmian od 796d4fb. ECHO-213 (okna ust) nie jest raportowane jako zrobione (zadanie otwarte). |
| 2 | ID i licznik | Licznik r1..r6 ciągły (pliki, commity, wersje v1–v6/v1–v3), bez resetu. **ID `ZERO-E01-AUDIO-016` jest tylko w r1, r2 i audycie r1/r2; od r3 nagłówki i oceny go pomijają.** Tytuł tematu ten sam, ciągłość odtwarzalna, ale ID nie jest niesione. |
| 3a | Miks v6 | ebur128 całość −21,8 LUFS (= `pomiar_v6.json` „calosc”). −20,6 to głośność **na odcinkach mowy**: mój pomiar miksu bramkowanego stemem mowy −20,51…−20,64 (Evaluator −20,58). Potwierdzone. |
| 3b | Muzyka 92–96 s (stem v6) | ebur128 I = −41,3 LUFS, mean −40,8 dB, max −28,0 dB; w v5 mean −65,9 dB. Nie cisza. Potwierdzone. |
| 3c | Mowa/tło/efekty v6 vs v5 | sha256 plików i zdekodowanych próbek identyczne dla mowy, tła, efektów. Potwierdzone. |
| 4 | PASS-WITH-NOTES | Uwagi jawne: szew 123,17 s poza zakresem akceptacji ECHO-214 → odsłuch 122–125 s; modele TTS/STT w `gen_*` (parametr API, nie sekret); ścieżka lokalna. Nic o GOAL/granicach nie jest ukryte. Korekta: ścieżka scratchpada jest w `koszt_log_v4.json`, nie w `E01_SCENA07_pomiar_v4.json` (ten jest czysty); wersja nieobowiązująca, bez sekretu. |
| 5 | Sekrety | Wszystkie `gen_*`: `KEY = 'proxy-injected'`; brak kluczy, `.env`, `__pycache__` ignorowany. |

## Najsłabszy element

Kontrola 2: ID tematu nie jest niesione w rundach 3–6 i ich ocenach (oraz r3–r5 oceniono jedną oceną zbiorczą).
Do poprawy w następnym temacie: ID w nagłówku każdego raportu i oceny.

## Przed odsłuchem właściciela

Krótki odsłuch 122–125 s (nowy szew), jak w uwadze 1 oceny r6.
