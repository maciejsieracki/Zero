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

1. **Q-05 / P3-D7 — język gabinetu.** P3-015 „Tak.” i P3-022 „Co?” są nienagrane, a okna zostają puste. W scenariuszu cały
   gabinet (P3-014…025) jest „po norwesku”. Ścieżka zawiera wariant polski, więc przy wyborze norweskiego trzeba nagrać od
   nowa 12 kwestii.
2. **Q-02 — KP1 w sc. 9.** Opcjonalna kwestia, domyślnie scena jest bez mowy.
3. **Q-11 — T04-V w T−7.** Opcjonalny głos Michała, domyślnie bez mowy.
4. **Do odsłuchu, bez blokady:**
   - P3-014 ma intonację pytającą (karta chce stwierdzenia);
   - P3-012_v4 trwa 0,60 s.
