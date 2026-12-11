# E01 — audio scen 9, T−7 i 10: ścieżki dialogowe, runda 1

Data: 2026-12-09. Rola: Operator. Temat: AUDIO-sc9-T7-sc10. Zakres według ECHO-221: **tylko dialogi**. Efekty dźwiękowe
pochodzą z Seedance, muzyka jest poza zakresem. Numeracja według `docs/produkcja/NUMERACJA_SCEN_E01.md`:
- sc. 9 = dawna 8 (UJ13);
- T−7 = UJ10;
- sc. 10 = blok P3 (UJ11).

Skrypt: `media/audio_scen/E01/zloz_dialog_sc9_T7_sc10_v1.py` (podkomendy `stt`, `tts`, `zloz`, `pomiar`). Zasady miksu jak w
`zloz_audio_sc7_sc8_v6.py`, ale bez tła, efektów i muzyki:
- każda kwestia mono −23,5 LUFS na odcinku mowy, czyli −20,5 LUFS stereo;
- HPF 70 Hz;
- TP kwestii ≤ −1,2 dBTP, pilnowane obniżeniem wzmocnienia, bez limitera;
- między kwestiami cyfrowa cisza.

## Wyniki

| Plik | Długość | I [LUFS] | LUFS mowy (odcinki kwestii) | TP [dBTP] | Rozmiar |
|---|---|---|---|---|---|
| `media/audio_scen/E01/E01_SCENA09_dialog_v1.flac` / `.mp3` | 57,000 s | cisza (−70) | — | −inf | 0,02 / 1,37 MB |
| `media/audio_scen/E01/E01_T7_dialog_v1.flac` / `.mp3` | 38,000 s | cisza (−70) | — | −inf | 0,01 / 0,91 MB |
| `media/audio_scen/E01/E01_SCENA10_dialog_v1.flac` | 212,125 s | **−20,6** | −20,0 | **−4,0** | 4,24 MB |
| `media/audio_scen/E01/E01_SCENA10_dialog_v1.mp3` | 212,125 s | −20,8 | −20,2 | −4,3 | 5,09 MB |

Pomiar: ffmpeg ebur128 na plikach końcowych (`E01_SCENA10_dialog_pomiar_v1.json`). Poza oknami mowy (±0,4 s) szczyt wynosi
−53,3 dBFS, czyli w tych miejscach jest tylko zanik zakończeń plików. Oś czasu jest w `E01_SCENA10_dialog_os_v1.json`.

**Długość sc. 10.** Suma klipów z karty (sek. 6) to 255 s, a plik ma 212,125 s. Różnica bierze się z przycięć:
- Przycinam tylko zapas klipów w parach, w których karta A0.3 i ECHO-172/176 wymagają odpowiedzi do 1,0 s. Karta sek. 4
  mówi: „zapas wycinany w montażu”; tak samo zrobiono w sc. 7.
- Zapas wynosi 0,4 s po końcu mowy i 0,3 s przed otwarciem ust. Daje to przerwy 0,69–0,71 s.
- Reszta klipów idzie 1:1.
- Pary 09→10 („nie odwraca się od razu”) i 24→25 („milczy przez chwilę”) mają pauzę zapisaną w scenariuszu. Wycinam tam
  tylko 1 s zapasu, więc przerwa wynosi 2,4 s.

Zlecenie wymaga jednocześnie „długość = suma klipów” i ECHO-172. Przy pełnych klipach obu warunków nie da się spełnić,
np. para 06→07 miałaby 3,3 s przerwy. Uznałem przycięcia z karty za obowiązujące.

**Sc. 9 i T−7.** Nie mają kwestii (scenariusz L1414–L1461, karty A0.3), więc pliki to cisza o długości z kart, potrzebna
do montażu.

## Inwentarz kwestii (scenariusz `ZERO_mini_serial_E01_ADAM_rev.md`, porównanie STT słowo po słowie)

| Sekwencja | Kwestia | Plik | STT | Stan |
|---|---|---|---|---|
| sc. 9 | brak kwestii; KP1 „Third case in Berlin.” to tylko opcja spoza kanonu | — | — | nie dotyczy; KP1 = BLOKADA Q-02 |
| T−7 | brak kwestii; T04-V (głos Michała) to tylko opcja | — | — | nie dotyczy; T04-V = BLOKADA Q-11 |
| sc. 10 | P3-001, 002, 005–009, 011, 013, 016–021, 023–025 | `E01-P3-0NN.mp3` | identyczne | jest aktualne |
| sc. 10 | P3-003, P3-004 | `_v2` | identyczne | jest aktualne |
| sc. 10 | P3-010 „Vera --” | `E01-P3-010.mp3` | „Wera.” | jest aktualne (zapis fonetyczny imienia) |
| sc. 10 | P3-012 „Nie wiem.” | `E01-P3-012.mp3` | „Nie wiem, nie wiem.” | **tekst nieaktualny** → nagrane `_v4` |
| sc. 10 | P3-014 „Naprawdę wyjeżdżasz.” | `E01-P3-014.mp3` | słowa zgodne, intonacja pytająca („?”) | jest aktualne (uwaga: karta chce stwierdzenia) |
| sc. 10 | P3-015 „Tak.”, P3-022 „Co?” | brak | — | **BLOKADA Q-05** (okno w ścieżce zarezerwowane, cisza) |

STT: `media/audio_scen/E01/E01_SCENA10_stt_v1.json`.

## Nagrania (eleven_v4, pl, bez previous/next_text, Matt `jGk1sjruA9wQTyWDbhL9` jak oryginał P3-012)

| Plik | Tekst | STT | Ostatnie 10 ms | Wynik |
|---|---|---|---|---|
| `E01-P3-012_v2.mp3` | `[helpless, honest, flat] Nie wiem.` | „Nie wiem, nie wiem.” | −68,5 | odrzucone (powtórzenie) |
| `E01-P3-012_v3.mp3` | `[quietly, resigned] Nie wiem.` | „Nie wiem.” | −39,6 | odrzucone (urwany wdech) |
| `E01-P3-012_v4.mp3` | `[quietly, resigned] Nie wiem.` | „Nie wiem.” | −48,1 | **użyte**, z wycięciem 0–1,20 s (dolina −60 dBFS) i zanikiem 30 ms, jak P2-016 w sc. 7 |

Wykorzystane 3 z 3 podejść. Mowa trwa 0,60 s, a cel z karty to 0,8 s. Okno UJ11-21 zmienia się z 2,50–4,49 na 2,50–3,10.
Log: `E01_SCENA10_koszt_log_v1.json`.

**Kredyty:** 92 znaki TTS (3 × 29–34), STT 0. Licznik konta wzrósł w tym czasie z 53 223 do 53 328 (+105), ale jest wspólny
z drugim Operatorem, więc nie mierzy tylko tego tematu.

## Mapa kwestii sc. 10 (sekundy pliku `E01_SCENA10_dialog_v1`; okno ust = sekundy klipu)

| Kwestia | Postać | Ujęcie | Mowa od | Mowa do | Okno ust w klipie | Plik |
|---|---|---|---|---|---|---|
| P3-001 | Aga | UJ11-06 | 26,000 | 29,710 | 1,00–4,71 | E01-P3-001 |
| P3-002 | Vera | UJ11-07 | 30,417 | 32,387 | 1,00–2,97 | E01-P3-002 |
| P3-003 | Aga | UJ11-09 | 50,417 | 51,347 | 1,00–1,93 | E01-P3-003_v2 |
| P3-004 | Vera | UJ11-10 | 52,042 | 52,492 | 1,00–1,45 | E01-P3-004_v2 |
| P3-005 | Aga | UJ11-11 | 58,042 | 61,172 | 2,00–5,13 | E01-P3-005 |
| P3-006 | Vera | UJ11-12 | 64,542 | 66,012 | 1,50–2,97 | E01-P3-006 |
| P3-007 | Aga | UJ11-13 | 70,042 | 70,522 | 1,00–1,48 | E01-P3-007 |
| P3-008 | Vera | UJ11-14 | 71,208 | 72,928 | 1,00–2,72 | E01-P3-008 |
| P3-009 | Vera | UJ11-17 | 86,208 | 87,168 | 1,00–1,96 | E01-P3-009 |
| P3-010 | Dąbrowski | UJ11-18 | 89,583 | 90,283 | 3,00–3,70 | E01-P3-010 |
| P3-011 | Vera | UJ11-19 | 94,583 | 98,093 | 1,00–4,51 | E01-P3-011 |
| P3-012 | Dąbrowski | UJ11-21 | 108,083 | 108,683 | 2,50–3,10 | E01-P3-012_v4 |
| P3-013 | Vera | UJ11-23 | 117,583 | 118,223 | 1,00–1,64 | E01-P3-013 |
| P3-014 | Aga | UJ11-29 | 145,583 | 146,923 | 1,00–2,34 | E01-P3-014 |
| P3-015 | Vera | UJ11-30 | 147,625 | 148,225 | 1,00–1,60 (karta) | BLOKADA |
| P3-016 | Aga | UJ11-31 | 148,917 | 149,807 | 1,00–1,89 | E01-P3-016 |
| P3-017 | Vera | UJ11-32 | 150,500 | 153,420 | 1,00–3,92 | E01-P3-017 |
| P3-018 | Aga | UJ11-33 | 158,000 | 158,910 | 1,50–2,41 | E01-P3-018 |
| P3-019 | Vera | UJ11-34 | 163,300 | 164,430 | 1,80–2,93 | E01-P3-019 |
| P3-020 | Aga | UJ11-36 | 173,500 | 177,720 | 1,00–5,22 | E01-P3-020 |
| P3-021 | Vera | UJ11-37 | 178,417 | 178,917 | 1,00–1,50 | E01-P3-021 |
| P3-022 | Aga | UJ11-38 | 179,625 | 180,345 | 1,00–1,72 (karta) | BLOKADA |
| P3-023 | Vera | UJ11-39 | 181,042 | 188,512 | 1,00–8,47 | E01-P3-023 |
| P3-024 | Aga | UJ11-41 | 195,042 | 195,742 | 1,00–1,70 | E01-P3-024 |
| P3-025 | Vera | UJ11-42 | 198,125 | 199,745 | 3,00–4,62 | E01-P3-025 |

Przycięte klipy (in–out, s):
- 06: 0–5,125
- 07: 0,708–7
- 09: 0–2,333
- 10: 0,708–5
- 13: 0–1,875
- 14: 0,708–5
- 17: 0–2,375
- 18: 1,0–7
- 29: 0–2,75
- 30: 0,708–2,0
- 31: 0,708–2,292
- 32: 0,708–7
- 36: 0–5,625
- 37: 0,708–1,917
- 38: 0,708–2,125
- 39: 0,708–10
- 41: 0–2,083
- 42: 1,0–7

Pozostałe 27 klipów idą 1:1.

## Blokady (decyzja właściciela)

1. **Q-05 / P3-D7 — język gabinetu.** P3-015 „Tak.” i P3-022 „Co?” są nienagrane, a okna zostają puste. [ECHO-319: zamknięte — gabinet po polsku, bez napisów; nagrania PL zostają.] Było: w scenariuszu cały
   gabinet (P3-014…025) „po norwesku”; ścieżka zawiera wariant polski.
2. **Q-02 — KP1 w sc. 9.** Opcjonalna kwestia, domyślnie scena jest bez mowy.
3. **Q-11 — T04-V w T−7.** Opcjonalny głos Michała, domyślnie bez mowy.
4. **Do odsłuchu, bez blokady:**
   - P3-014 ma intonację pytającą (karta chce stwierdzenia);
   - P3-012_v4 trwa 0,60 s.

## Runda 2 (po `OCENA_AUDIO_sc9_T7_sc10_r1.md`, FAIL ECHO-172)

Skrypt `media/audio_scen/E01/zloz_dialog_sc9_T7_sc10_v2.py`. Wynik to `E01_SCENA10_dialog_v2.flac` / `.mp3` oraz
`E01_SCENA10_dialog_os_v2.json` i `_pomiar_v2.json`. Pliki v1 zostały bez zmian. Sc. 9 i T−7 też bez zmian (v1).

**Zmiany**

1. **P3-006→007.** Para dostała zwykły zapas: UJ11-12 trwa teraz 0–3,375, a UJ11-13 0,708–1,875. Przerwa wynosi 0,70 s
   (w pliku 0,62 s).
2. **P3-010→011, „przerywa mu”** (karta sek. 4, UJ11-19). Dałem krótszy zapas: 0,2 s po mowie i 0,1 s przed oknem.
   UJ11-18 trwa 1,0–3,917, a UJ11-19 0,917–8. Przerwa wynosi 0,30 s (w pliku 0,14 s). Uzasadnienie: Marek urywa „Vera —”,
   a Vera mu przerywa, więc przy 0,7 s brzmiałoby to jak cisza, a nie wejście w słowo. Wybrałem 4,0 s
   zamiast 4,10 z oceny.

**Wyniki**

- **Długość montażu:** 204,792 s (v1: 212,125 s; suma klipów 255 s).
- **Poziomy (pomiar na v2):**

| Plik | I [LUFS] | Odcinki mowy [LUFS] | TP [dBTP] | Poza mową [dBFS] |
|---|---|---|---|---|
| FLAC | −20,6 | −20,0 | −4,0 | −53,3 |
| MP3 | −20,8 | −20,2 | −4,3 | −53,5 |

- **Pary pytanie→odpowiedź, zmierzone na pliku (−35 dBFS, 10 ms):**
  - wszystkie mieszczą się w 0,14–0,70 s;
  - pauzy ze scenariusza zostają: 09→10 2,40 s, 24→25 2,30 s.
- **Pozostałe przerwy dłuższe niż 1 s** to akcje lub cisza zapisane w scenariuszu albo w karcie:
  - 002→003, 005→006, 008→009, 011→012, 012→013, 013→014, 017→018, 018→019, 019→020, 023→024;
  - przerwy 014→016 i 021→023 wynikają z pustych okien P3-015 i P3-022.
  - Do oceny zostaje **004→005 (5,42 s)**. To nie jest para pytanie→odpowiedź. Scenariusz nie zapisuje tu akcji, ale karta
    przewiduje w tym miejscu „milczy” w UJ11-10 i nalewanie w UJ11-11.
- **Okno P3-012_v4:** 2,50–3,10.
- **P3-003** zaczyna się w pliku ok. 60 ms przed oknem karty (koniec okna 1,93 zamiast 1,99). W v2 jest tak samo w
  P3-011: początek w pliku ok. 0,09 s przed 1,00 s klipu.

**Mapa v2** (sekundy pliku, mowa od–do):

| Kwestia | Mowa od–do [s] |
|---|---|
| 001 | 26,000–29,710 |
| 002 | 30,417–32,387 |
| 003 | 50,417–51,347 |
| 004 | 52,042–52,492 |
| 005 | 58,042–61,172 |
| 006 | 64,542–66,012 |
| 007 | 66,708–67,188 |
| 008 | 67,875–69,595 |
| 009 | 82,875–83,835 |
| 010 | 86,250–86,950 |
| 011 | 87,250–90,760 |
| 012 | 100,750–101,350 |
| 013 | 110,250–110,890 |
| 014 | 138,250–139,590 |
| 015 | 140,292–140,892 (BLOKADA) |
| 016 | 141,583–142,473 |
| 017 | 143,167–146,087 |
| 018 | 150,667–151,577 |
| 019 | 155,967–157,097 |
| 020 | 166,167–170,387 |
| 021 | 171,083–171,583 |
| 022 | 172,292–173,012 (BLOKADA) |
| 023 | 173,708–181,178 |
| 024 | 187,708–188,408 |
| 025 | 190,792–192,412 |

**Przycięcia v2** (in–out, s):
- 06: 0–5,125
- 07: 0,708–7
- 09: 0–2,333
- 10: 0,708–5
- 12: 0–3,375
- 13: 0,708–1,875
- 14: 0,708–5
- 17: 0–2,375
- 18: 1–3,917
- 19: 0,917–8
- 29: 0–2,75
- 30: 0,708–2
- 31: 0,708–2,292
- 32: 0,708–7
- 36: 0–5,625
- 37: 0,708–1,917
- 38: 0,708–2,125
- 39: 0,708–10
- 41: 0–2,083
- 42: 1–7

**Co zmienić w karcie P3 (temat ECHO-213, tu nic nie zmieniam)**

1. A0.3: dopisać pary 06→07 („Idź…” → „Mamo.”, w karcie UJ11-12→13) i 10→11 (przerwanie, UJ11-18→19).
2. A0.3: okno UJ11-21 zmienić na **2,50–3,10** (P3-012_v4, mowa 0,60 s; plik wchodzi w 2,26 s).
3. A0.3: okna wpisać według `E01_SCENA10_dialog_os_v2.json` („okno_ust_w_klipie_s”). Dotyczy to też P3-003 (1,00–1,93)
   i początku P3-011 (ok. 0,91 s).
4. Sek. 6 / analiza: dopisać długość montażu 204,792 s przy generowaniu 255 s oraz listę in–out powyżej.
5. A0.2: zamiast „P3-012 do odsłuchu” wpisać, że plik `_v4` zastępuje stary (powtórzone „Nie wiem”).

## Runda 3 (ostatnia; Final Control FAIL: P3-004→005 5,4 s ciszy)

**GOAL:** pełne ścieżki dialogowe sc. 9, T−7 i sc. 10 według ECHO-221: wszystkie kwestie aktualne, mowa −20,5 LUFS
stereo, TP ≤ −1 dBTP, odpowiedzi ≤ 1 s (ECHO-172/176), lista blokad dla właściciela.

**Pliki:** skrypt `zloz_dialog_sc9_T7_sc10_v3.py`, wynik `E01_SCENA10_dialog_v3.flac` / `.mp3`, `_os_v3.json`,
`_pomiar_v3.json`. Pliki v1 i v2 bez zmian, sc. 9 i T−7 bez zmian (v1). Kredyty: 0.

**Zmiany**

1. **UJ11-10 skrócone** (decyzja orkiestratora, scenariusz L1507–1511 nie ma tu pauzy): klip trwa teraz 0,708–1,833,
   czyli kończy się 0,4 s po końcu mowy P3-004. Wcześniej trwał 0,708–5,0. Nalewanie w UJ11-11 zostaje (okno 2,00–5,13).
   Przerwa P3-004→005 wynosi **2,26 s przy progu −35 dBFS i 2,16 s przy progu −45 dBFS**.
2. **Stuk w ogonie P3-010.** To krótki trzask z końca pliku `E01-P3-010.mp3` w 0,98–1,00 s (szczyt −34 dBFS), który
   pojawia się po zaniku mowy do −45 dBFS. Mowa trwa 0,08–0,78 s. Plik ucięty w dolinie 0,96 s z zanikiem 30 ms.
   Teraz po −45 dBFS jest od razu cisza (≤ −74 dBFS), a mowa i jej położenie się nie zmieniły. Przy okazji wypadł też
   wznoszący się koniec pliku (1,11 s, −33 dBFS).

**Wyniki**

- **Długość montażu:** 201,625 s (v2: 204,792 s; generowanie bez zmian, 255 s).
- **Poziomy:** FLAC I −20,5 LUFS (odcinki mowy −20,0), TP −4,0 dBTP; MP3 −20,8 LUFS, TP −4,3 dBTP. Poza mową poziom
  ≤ −53,3 dBFS. Bez limitera.
- **Ciągłość mapy JSON:** każdy `koniec_s` ujęcia równa się `start_s` następnego, pierwsze ujęcie zaczyna się w 0,
  a ostatnie kończy w 201,625 s. Bez luk.

**Pozostałe pary względem v2:** przerwy nominalne w JSON są identyczne (różnice ≤ 1 ms z zaokrągleń). In/out zmieniło się
tylko w UJ11-10. Przerwy zmierzone na v3 (próg −35 / −45 dBFS):

| Para | −35 dBFS | −45 dBFS |
|---|---|---|
| 001→002 | 0,69 | 0,68 |
| 003→004 | 0,65 | 0,53 |
| 006→007 | 0,63 | 0,38 |
| 007→008 | 0,67 | 0,62 |
| 010→011 (przerwanie) | 0,23 | 0,11 |
| 016→017 | 0,66 | 0,56 |
| 020→021 | 0,70 | 0,69 |
| 09→10, pauza w scenariuszu | 2,41 | 2,39 |
| 24→25, pauza w scenariuszu | 2,31 | 2,18 |

**Okna ust w klipach:** bez zmian względem v2. Zmienił się tylko koniec klipu UJ11-10 (1,833). Wszystkie kwestie od P3-005
są o 3,167 s wcześniej.

**Mapa v3** (sekundy pliku, mowa od–do):

| Kwestia | Mowa od–do [s] |
|---|---|
| 001 | 26,000–29,710 |
| 002 | 30,417–32,387 |
| 003 | 50,417–51,347 |
| 004 | 52,042–52,492 |
| 005 | 54,875–58,005 |
| 006 | 61,375–62,845 |
| 007 | 63,542–64,022 |
| 008 | 64,708–66,428 |
| 009 | 79,708–80,668 |
| 010 | 83,083–83,783 |
| 011 | 84,083–87,593 |
| 012 | 97,583–98,183 |
| 013 | 107,083–107,723 |
| 014 | 135,083–136,423 |
| 015 | 137,125–137,725 (BLOKADA) |
| 016 | 138,417–139,307 |
| 017 | 140,000–142,920 |
| 018 | 147,500–148,410 |
| 019 | 152,800–153,930 |
| 020 | 163,000–167,220 |
| 021 | 167,917–168,417 |
| 022 | 169,125–169,845 (BLOKADA) |
| 023 | 170,542–178,012 |
| 024 | 184,542–185,242 |
| 025 | 187,625–189,245 |

**Dla ECHO-213 (dodatkowo do listy z rundy 2):**
- karta UJ11-10: w „1,6–5,0 milczy” zostawić tylko ok. 0,4 s, montaż do 1,833 s klipu (generowanie może zostać 5 s
  albo spaść do 4 s);
- długość montażu: 201,625 s.

**Blokady bez zmian:** Q-05 (P3-015, P3-022 oraz język gabinetu P3-014…025), Q-02 (KP1), Q-11 (T04-V).
