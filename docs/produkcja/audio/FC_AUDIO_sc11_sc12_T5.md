# FC — AUDIO-sc11-sc12-T5 (po r2)

**STATUS:** PASS

**DOMAIN:** audio, same ścieżki dialogowe (ECHO-221)

**TEMAT:** AUDIO-sc11-sc12-T5, rundy 2 z 3 (r1 PASS-WITH-NOTES, r2 PASS). ID się nie zmieniło, licznik nie był resetowany.

**GOAL:** dialogi sc. 11, sc. 12 i T−5. Przerwy w parach ≤ 1 s (ECHO-172/176), mowa −20,5 ±0,5 LUFS w stereo (ECHO-199), TP ≤ −1 dBTP bez limitera, mapa JSON zgodna z plikiem, v1 nienadpisane. Zakres w r1 i r2 się nie zmienił.

**ZMIANY:** dodałem tylko ten plik.

**TESTY** (pomiary własne: ffmpeg ebur128/silencedetect, numpy na ramkach 10 ms, STT scribe):
1. **Poziom i szczyt, flac / mp3.**
   - sc11 v2: −20,7 / −20,9 LUFS, TP −2,8 / −3,1 dBTP.
   - sc12 v1: −20,8 / −21,0 LUFS, TP −4,7 / −5,0 dBTP.
   - T5 v2: −20,5 / −20,8 LUFS, TP −4,0 / −4,3 dBTP.
   - Ścieżki są stereo 48 kHz, dual mono. W skrypcie nie ma limitera, loudnorm ani kompresora.
   - S07-004 ma −22,8 LUFS. Względem v1 (−21,3) to dokładnie −1,5 dB.
2. **Pary, próg −40 / −35 dBFS.**
   - sc11: 0,76; 0,82/0,86; 0,98.
   - sc12: 0,90/0,99; 0,81; 0,78; 0,77; 0,78; 0,86.
   - Wszystkie ≤ 1 s. Evaluator podał dla sc12 002→003 wartość 0,79, ja mierzę 0,90–0,99, czyli zapas jest mały.
3. **Pauza W05-001.** Zmierzyłem 0,52 s (10,73–11,25 przy −40), w środku jest oddech od −44 do −50 dBFS. W surowym pliku pauza ma tę samą długość, 0,52 s.
   - Prawdziwa jest wartość Evaluatora. „0,20 s przy −35” z raportu Operatora się nie odtwarza: od 10,74 s nic nie przekracza −35.
   - Rozbieżność nic nie zmienia. Pauza jest naturalna, mieści się w 0,3–0,6 s i nie ma w niej dodanej ciszy.
4. **Sklejki.**
   - sc11: v2 różni się od v1 tylko w przedziale 34,075–35,675 s. Na granicach jest −113 i −73 dBFS, a największy skok próbki wynosi 9e-5, więc trzasków brak.
   - T5 v2: nie ma żadnego skoku z ciszy.
   - Jedyny skok w sc11 (22,296 s) to zgłoska wewnątrz ciągłego S07-003, nie sklejka. Korelacja ze źródłem wynosi 0,88.
5. **Teksty.**
   - Wszystkie 15 kwestii w osiach JSON występuje dosłownie w scenariuszu.
   - STT całego W05-001 z T5 v2 jest zgodne słowo w słowo. STT końca sc12 daje „Co? Jedz.”.
6. **Mapa.** Suma odcinków zgadza się z długością pliku: 71,125 / 53,083 / 42,25 s. Mowa mieści się w oknach kwestii z odchyłką ≤ 0,14 s.
7. **Higiena.**
   - Pliki v1, S09-009_v2 i W05-001_v2 są bez zmian od 8a7db2b. W05-001_v2 pochodzi sprzed tematu (c801e23).
   - Usunięć nie ma: raport Operatora dostał same dopisania, a Evaluator skrócił tylko własną ocenę.
   - Kluczy nie ma.

**Uwagi z r1 (U1–U4):**
- U2 (pauza T−5) i „bardzo cicho” zamknięte w wytworze.
- U1 (karty) przekazane do osobnego tematu (ECHO-213).
- U3/U4 (odsłuch) zostają u właściciela.
- Uwagi dotyczące GOAL lub dowodu nie zostały otwarte.

**Najsłabsze ogniwo:** raport Operatora r2 podaje niepowtarzalny pomiar pauzy (0,20 s), a Evaluator zaniża przerwę sc12 002→003, więc margines ECHO-172 trzeba sprawdzać na pliku, nie w raportach.

**BLOKADY:** brak. Odsłuch właściciela: S07-004 (−3 dB), oddech w pauzie T−5 oraz pliki _v2 z listy r1.

**NASTĘPNY KROK:** aktualizacja kart wg ECHO-213 (montaż 71,1 / 53,1 / 42,25 s, okna ust).

**DEPLOY:** nie dotyczy.

**PUSH:** NIE WYKONANO (wykonuje FC po commicie tego pliku).
