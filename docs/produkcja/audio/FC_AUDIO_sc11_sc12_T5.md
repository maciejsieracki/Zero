# FC — AUDIO-sc11-sc12-T5

**STATUS:** PASS

**DOMAIN:** audio, ścieżki dialogowe (ECHO-221)

**TEMAT:** AUDIO-sc11-sc12-T5. Runda 2 z 3, ID bez zmian, bez resetu.

**GOAL:** pary ≤1 s, mowa −20,5±0,5 LUFS stereo, TP ≤−1 dBTP bez limitera, mapa zgodna z plikiem, v1 nienadpisane. W r1 i r2 bez zmian.

**ZMIANY:** tylko ten plik.

**TESTY** (moje pomiary: ffmpeg, numpy, STT)
- LUFS (flac/mp3):
  - sc11 v2: −20,7/−20,9, TP −2,8/−3,1;
  - sc12 v1: −20,8/−21,0, TP −4,7/−5,0;
  - T5 v2: −20,5/−20,8, TP −4,0/−4,3.
- Limiter: brak w skrypcie. S07-004: −22,8 LUFS, v2−v1 = −1,5 dB.
- Pary (próg −40/−35 dBFS):
  - sc11: 0,76; 0,82/0,86; 0,98;
  - sc12: 0,90/0,99; 0,81; 0,78; 0,77; 0,78; 0,86.
  - Evaluator dla sc12 002→003 podał 0,79. Moje 0,90–0,99 mieści się w limicie, ale zapas jest mały.
- Pauza W05-001: 0,52 s, z oddechem; tyle samo w surowym pliku.
  - Rację ma Evaluator. Wartość 0,20 s Operatora się nie odtwarza.
  - Werdyktu to nie zmienia, bo pauza jest naturalna i bez dodanej ciszy.
- Sklejki:
  - sc11 v2 różni się od v1 tylko w 34,075–35,675 s. Granice −113/−73 dBFS, skok ≤9e-5, bez trzasków.
  - T5 v2 bez trzasków.
- Teksty: 15/15 kwestii zgodnych ze scenariuszem. STT W05-001 i „Co? Jedz.” zgodne.
- Mapa: suma odcinków = plik (71,125/53,083/42,25 s), mowa w oknach ±0,14 s.
- Higiena: v1 i nowe take'i bez zmian od 8a7db2b. Brak usunięć i kluczy.

**Uwagi r1:**
- Zamknięte w wytworze: U2 (pauza T−5) i „bardzo cicho”.
- U1 (karty) przeniesiona do ECHO-213.
- Odsłuch zostaje u właściciela.
- Uwag dotyczących GOAL ani dowodu nie było.

**Najsłabsze ogniwo:** w raporcie r2 Operatora jest niepowtarzalny pomiar pauzy (0,20 s). Evaluator zaniżył przerwę w sc12 002→003. Margines ECHO-172 trzeba więc mierzyć na pliku.

**BLOKADY:** brak. Do odsłuchu: S07-004 i oddech w T−5.

**NASTĘPNY KROK:** karty wg ECHO-213.

**DEPLOY:** nie dotyczy.

**PUSH:** NIE WYKONANO
