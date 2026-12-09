# E01 — audio sc. 11, sc. 12 i T−5, runda 1 (same dialogi)

Data: 2026-12-09. Rola: Operator audio. Podstawa: polecenie właściciela z 2026-12-09, ECHO-202/204, **ECHO-221 (zmiana zakresu: tylko dialogi; efekty natywne z Seedance, muzyka poza zakresem)**. Efektów, muzyki, dźwięku studia TV ani regresji muzyki nie robiłem.

Numeracja (`docs/produkcja/NUMERACJA_SCEN_E01.md`): sc. 11 = dawna 7 (UJ12), sc. 12 = dawna 9 (UJ16), T−5 (UJ14).

## Pliki

| Plik | Co |
|---|---|
| `media/audio_scen/E01/E01_SCENA11_dialog_v1.flac` / `.mp3` | ścieżka dialogowa sc. 11, stereo 48 kHz |
| `media/audio_scen/E01/E01_SCENA12_dialog_v1.flac` / `.mp3` | ścieżka dialogowa sc. 12 |
| `media/audio_scen/E01/E01_T5_dialog_v1.flac` / `.mp3` | ścieżka dialogowa T−5 |
| `…_dialog_os_v1.json` | oś montażu: in/out każdego klipu (klatki 24 kl/s), kwestie, wzmocnienia, statusy |
| `…_dialog_pomiar_v1.json` | pomiar plików końcowych |
| `media/audio_scen/E01/zloz_dialog_sc11_sc12_T5_v1.py`, `pomiar_dialog_sc11_sc12_T5_v1.py` | skład i pomiar (własny kod, ffmpeg ebur128) |
| `media/elevenlabs_nowe/E01/E01-S09-009_v2.mp3` | nowe nagranie „Jedz.” |

## 1. Inwentarz (scenariusz `ZERO_mini_serial_E01_ADAM_rev.md` L1622–L1733 a pliki)

Każdy plik przepuściłem przez STT (scribe_v1, pol) i porównałem słowo po słowie z tekstem scenariusza.

| Kwestia | Postać | Plik | STT | Stan |
|---|---|---|---|---|
| S07-001 | Lekarz | `E01-S07-001.mp3` | zgodne | aktualne |
| S07-002 | Aga | `E01-S07-002_v2.mp3` | zgodne | aktualne, **czeka na odsłuch** (Q25) |
| S07-003 | Lekarz | `E01-S07-003.mp3` | zgodne | aktualne |
| S07-004 | Aga | `E01-S07-004.mp3` | zgodne | aktualne |
| S07-005 | Lekarz | `E01-S07-005_v2.mp3` („wu-ha-o”) | zgodne | aktualne, **czeka na odsłuch** (WY-03 / S11-D6) |
| S09-001…004, 006, 007 | Karolina / Marta | pliki bez `_vN` | zgodne | aktualne |
| S09-005 | Marta | `E01-S09-005_v2.mp3` | zgodne | aktualne, **czeka na odsłuch** (Q25) |
| S09-008 | Karolina | `E01-S09-008_v2.mp3` | zgodne | aktualne, **czeka na odsłuch**; w składzie wycięty początek 0,08–0,27 s (patrz niżej) |
| S09-009 | Marta | `E01-S09-009.mp3` | **„Jest.”** (2 razy) | **tekst niezgodny** → nagrane `_v2` |
| W05-001 | Epidemiolog | `E01-W05-001_v2.mp3` | zgodne 20/20 | aktualne (stary `E01-W05-001.mp3` z „bliska stuprocentowej” nie jest używany) |

Razem 15 kwestii: 14 aktualnych, 1 nieaktualna (nagrana), 0 brakujących. W scenie 11 i 12 nie ma „Wiem.”, więc ECHO-209/210 ich nie dotyczą. ECHO-212 też ich nie dotyczy.

Poza kwestiami: w sc. 12 „telewizor gada” (stłumiony, niezrozumiały głos prezentera wg karty UJ16-01/-14). To nie jest kwestia scenariusza, tylko tło lub efekt, więc wg ECHO-221 nie wchodzi w ten zakres. Poczta głosowa w T−5 jest bez słów (karta, Q-09 A).

## 2. Nagranie

`E01-S09-009_v2.mp3`: `eleven_v4`, `pl`, stability 0,5 / similarity 0,75, bez previous/next_text, głos Marty `ldzFbnOs5w23MLcNBXQx` (ten sam co S09-003/007 w spec). Tekst `[gentle, firm, motherly] Jedz.`. Zrobiłem 1 podejście z 3. STT: „Jedz.” (zgodne). Ostatnie 10 ms: −80,7 dBFS. Mowa 0,19–0,80 s.

## 3. Zasady składu

- Kwestia startuje w klatce otwarcia ust z A0.3 kart (1,50 s; UJ16-08 4,50 s; UJ14-03 1,00 s).
- Mowa ma −20,5 LUFS stereo na odcinku mowy. Korekty zamierzone „(cicho)” to −1,5 dB, jak w sc. 7–8: S07-004 „bardzo cicho” i S09-006 „cicho”. HPF 70 Hz. Szczyt kwestii ≤ −1,2 dBTP regulowany samym wzmocnieniem, bez limitera.
- Na wejściach i wyjściach są zaniki do 0,10 s, a między kwestiami cisza.
- **ECHO-172/176:** w parach dialogowych przycinam tylko zapas klipów: klip pytania kończy się 0,30 s po końcu mowy, a klip odpowiedzi tak, żeby przerwa wynosiła ok. 0,8 s. W sc. 11 para 004→005 („po krótkim zatrzymaniu”) ma 1,0 s. Bez skracania zostają UJ12-06 „Cisza na połączeniu”, UJ16-03 „Marta nic nie mówi”, akcja UJ16-08 do 4,5 s i całe T−5.
- Wycięcia: w S09-003 wdech 0,09–0,27 s (karta pozwala, N1 r2). W S09-008_v2 początek 0,08–0,27 s (peak −11 dBFS), bo STT całej sceny słyszał w nim drugie „Co?” (karta N7 r3).

## 4. Pomiar plików końcowych

| | sc. 11 | sc. 12 | T−5 |
|---|---|---|---|
| Długość pliku = suma odcinków klipów w montażu | 71,125 s | 53,083 s | 44,000 s |
| Suma klipów generowanych (karta sek. 6) | 79 s | 73 s | 44 s |
| Mowa, cały plik, ebur128 stereo | −20,6 LUFS | −20,8 LUFS | −20,5 LUFS |
| Kwestie (osobno) | −20,5 (S07-004: −22,0 zamierzone) | −20,5 (S09-006: −22,0 zamierzone) | −20,6 / −20,6 |
| TP flac / mp3 | −2,8 / −3,1 dBTP | −4,7 / −5,0 dBTP | −4,0 / −4,3 dBTP |
| Pary ≤ 1,0 s | 0,76 / 0,78 / 0,97 | 0,79 / 0,77 / 0,77 / 0,77 / 0,77 / 0,79 | — |
| Granice wklejek, pierwsze i ostatnie 10 ms | < −50 dBFS | < −50 poza urwaniami S09-004 (−32,7, „Czy to jest…”) i S09-007 (zanik 30 ms) | < −50 |
| STT całego pliku a scenariusz | 54/54 słów | 31/31 | 20/20 |
| Rozmiar flac / mp3 | 2,3 / 1,7 MB | 1,5 / 1,3 MB | 0,96 / 1,06 MB |

Muzyki w plikach nie ma, więc regresji poziomu muzyki nie liczyłem (ECHO-221).

## 5. Mapa kwestii (mowa w pliku sceny, s; zmierzona na pliku końcowym)

**Sc. 11:** S07-001 5,50–12,45 · S07-002 13,21–14,35 · S07-003 15,13–27,55 · S07-004 34,13–35,66 · S07-005 36,63–42,05.
Przycięte klipy (in–out): UJ12-02 0–8,75 · UJ12-03 1,04–2,96 · UJ12-04/05 1,04–15 · UJ12-07 0–3,33 · UJ12-08 0,83–10. Pozostałe 1:1.

**Sc. 12:** S09-001 6,50–9,85 · S09-002 18,50–19,21 · S09-003 20,00–20,73 · S09-004 21,50–22,69 · S09-005 23,46–24,57 · S09-006 30,46–34,07 · S09-007 34,83–35,48 · S09-008 36,25–36,79 · S09-009 37,58–38,21.
Przycięte: UJ16-04 0–2,54 · -05 1,04–2,54 · -06 1,04–3,00 · -07 1,04–4,00 · -08 0–8,42 · -09 1,04–2,46 · -10 1,04–2,38 · -11 1,04–5,00. Pozostałe 1:1.

**T−5:** W05-001 cz. 1 (UJ14-02) 5,50–10,73 · cz. 2 (UJ14-03) 13,00–18,38. Wszystkie klipy 1:1.

Okna ust w klipach są w `…_os_v1.json`. Zgadzają się z A0.3 kart z dokładnością do ±0,1 s, bo pomiar robiłem po wzmocnieniu. Według ECHO-213 karty trzeba przeliczyć z tych plików.

## 6. Kredyty

Z nagłówków odpowiedzi zużyłem **94 kredyty** z limitu 1300 (TTS 13, reszta to STT: inwentarz, kontrola nagrania i plików końcowych). Licznika konta nie podaję jako miary, bo w tym samym czasie korzysta z niego drugi Operator.

## 7. Blokady i decyzje właściciela

1. **Długość = suma klipów.** Plik ma długość równą sumie odcinków montażowych (sc. 11: 71,1 s, sc. 12: 53,1 s). Pełne klipy dają 79 i 73 s, ale wtedy przerwy w parach wynoszą 4,1–4,4 s, co narusza ECHO-172. Wybrałem wzorzec sc. 7/8, czyli przycięcie zapasu. Jeśli ma być 79/73 s, trzeba to zdecydować.
2. **T−5:** kwestia ciągła tnie się między UJ14-02 a UJ14-03, a pauza między zdaniami trwa 2,27 s (w nagraniu 0,30 s). Wynika to z okien i długości klipów z karty. ECHO-172 tego nie obejmuje. Do decyzji, czy skrócić ogon UJ14-02 lub zapas UJ14-03.
3. **Pary nieobjęte listą w karcie sc. 12 (A0.3 pkt 8):** 05→06 („Słyszę.” → „Czy to jest…”) i 08→09 (przerwanie „…to nie…” → „Karolina.”) skróciłem wg ogólnej zasady ECHO-172.
4. **Odsłuch:** S07-002_v2, S07-005_v2 (S11-D6), S09-005_v2, S09-008_v2 (również wycięty początek) i nowe S09-009_v2.
5. Blokad dostawcy nie było.

## Runda 2 (ocena r1 PASS-WITH-NOTES, `OCENA_AUDIO_sc11_sc12_T5_r1.md`)

Nowe pliki (v1 bez zmian): `E01_SCENA11_dialog_v2.*`, `E01_T5_dialog_v2.*`, `…_dialog_os_v2.json`, `…_dialog_pomiar_v2.json`, skrypty `zloz_dialog_sc11_sc12_T5_v2.py`, `pomiar_dialog_sc11_sc12_T5_v2.py`. Sc. 12 bez zmian (obowiązuje v1). Kredyty: 0.

**1. T−5, pauza (U2).** Kwestia W05-001 leży teraz w ścieżce jako jeden ciągły plik, bez rozcinania i bez dodanej ciszy. Pauza na cięciu UJ14-02 → UJ14-03 jest więc dokładnie pauzą z nagrania. Klipy: UJ14-02 0–7,208 s (173 kl.), UJ14-03 0,958–8 s (in 23 kl.). Plik 5,80 s trafia w 1,00 s klipu UJ14-03, jak w karcie. Pozostałe klipy zostały 1:1. Długość pliku to **42,250 s** = suma odcinków.

Pauza zmierzona w ścieżce:
- ramki −35 dBFS: 11,05–11,25 s = **0,20 s**;
- −40 dBFS: 0,05 s;
- silencedetect −50 dB: brak ciszy ≥ 0,2 s.

Ta sama pauza zmierzona na surowym pliku metodą karty daje 0,30 s (5,50–5,80) albo 0,52 s (−35, 5,28–5,80). W ścieżce wychodzi krócej, bo wzmocnienie o +4,2 dB podnosi wybrzmienie „wysoka” ponad próg. Słyszalnie to ta sama pauza, ale w pomiarze ścieżki przy −35 dBFS wynik jest poniżej widełek 0,3–0,6 s. Podniesienie go wymagałoby sztucznej ciszy, więc zostawiam do oceny.

**2. „Bardzo cicho”.** W scenariuszu E01 „bardzo cicho” występuje dwa razy: S07-004 Aga (L1643, ten temat) i Vera w sc. 13 (L1775, poza zakresem). Sc. 7/8 mają tylko „(cicho)” i „bardzo spokojnie” z korektą −1,5 dB. Precedensu dla „bardzo cicho” nie ma. Daję **−3,0 dB**, czyli jeden stopień poniżej „cicho”, z mową −23,5 LUFS. To wyraźna różnica, a nadal jest zrozumiała. Zmienił się tylko plik sc. 11. Różnica v2 − v1 jest wyłącznie w 34,08–35,67 s, długość ta sama.

**Pomiar (pliki końcowe v2):**

| | sc. 11 v2 | T−5 v2 |
|---|---|---|
| Mowa, cały plik | −20,7 LUFS | −20,5 LUFS |
| Kwestie | −20,5; S07-004 −23,5 (cel −23,5); S09: bez zmian | −20,5 |
| TP flac / mp3 | −2,8 / −3,1 dBTP | −4,0 / −4,3 dBTP |
| Przerwy | 0,76 / 0,78 / 0,97 s | pauza wewnątrz kwestii 0,20 s (−35 dBFS) |
| Mapa | jak r1 | W05-001 5,50–16,63 s |

**Zmiany w kartach do zrobienia (ECHO-213, osobny temat, kart nie ruszałem):**
- sc. 9, sek. 6: montaż 53,1 s; UJ16-03/12/13/14 po 4 s zamiast 3 s (ECHO-176);
- sc. 7, sek. 6: montaż 71,1 s;
- UJ16-11: plik `E01-S09-009_v2`, okno 1,50–2,16;
- okna ust przeliczyć ze ścieżek, odchyłka do +0,14 s (UJ12-07 do 3,03; UJ12-04/05 do 13,92);
- T−5: UJ14-02 okno 1,50–7,20, montaż 0–7,21 s; UJ14-03 okno 1,00–6,40, montaż 0,96–8 s; montaż wstawki 42,25 s (koszt generowania bez zmian).
