# E01 — pełne audio scen 7 i 8, runda 1 (ZERO-E01-AUDIO-016)

Data: 2026-12-07. Rola: Operator. Wyzwalacz: ECHO-205 (pełne audio scen 7 i 8, bez obrazu; do właściciela dopiero po
audycie i poprawkach). Podstawy: ECHO-172/176 (przerwy ≤ 1 s tylko w wymianie zdań, akcja 1:1), ECHO-173/184 (muzyka
50/30/50, wzorzec sc. 5), ECHO-179 (najpierw biblioteka), ECHO-185/188/199 (tło = cichy szum, mowa −20,5 LUFS, bez limitera),
ECHO-189 (wymowa), ECHO-202/204 (generacje audio). Dodatkowe wejście: `OCENA_DOGRANIA_sc7_sc8_runda1.md` (uwagi 1–4).

**Status: wersja do audytu niezależnego, NIE do odsłuchu właściciela** (ECHO-205). 13 kwestii jest TYMCZASOWYCH (sek. 4).

## 1. Pliki (`media/audio_scen/E01/`)

| Plik | Opis |
|---|---|
| `E01_SCENA07_audio_v1.flac` / `.mp3` | scena 7, 146,25 s, 48 kHz, FLAC 24 bit (mp3 192k do odsłuchu) |
| `E01_SCENA08_audio_v1.flac` / `.mp3` | scena 8, 88,83 s |
| `E01_SCENA0N_stem_{mowa,tlo,efekty,muzyka}_v1.flac` | stemy (mono); suma stemów = mix (reszta < −128 dBFS) |
| `E01_SCENA0N_os_v1.json` | oś: ujęcia (in/out w klipie, klatki 24 kl/s, start w scenie), każda kwestia (ID, plik, start/koniec pliku i mowy, ujęcie, okno ust w klipie, wzmocnienie, status), efekty, tła, muzyka |
| `E01_SCENA0N_pomiar_v1.json` | pomiary gotowych plików |
| `zloz_audio_sc7_sc8_v1.py` | skrypt składania (`python3 -I media/audio_scen/E01/zloz_audio_sc7_sc8_v1.py [7\|8]`) |
| `pomiar_audio_sc7_sc8_v1.py`, `wspolne_audio.py` | pomiar i funkcje wspólne |
| `gen_audio016.py`, `AUDIO016_koszt_log.json` | generacje płatne i log kredytów |
| `nagrania/E01-<ID>_v3.mp3` (+ `_probaN`) | nowe nagrania P2-008, P2-012, S06-001 |
| `sfx/*.mp3` + `.json` | 11 nowych efektów (z promptami) |

Nic nie nadpisano; stare nagrania i biblioteka bez zmian. Największy plik 11,7 MB; katalog 61 MB.

## 2. Montaż (oś = montaż przyszłego wideo)

- Ujęcia i czasy z kart (`KARTY_UJEC_P2.md`, `KARTY_UJEC_scena6.md`, sek. A0.3 + sek. 4). Dźwięk kwestii startuje w chwili
  otwarcia ust (start okna z karty), tempo 1,0. Cięcia na pełnych klatkach (24 kl/s).
- Przycięte wyłącznie zapasy/cisza przy kwestiach w parach dialogowych (wzorzec sc. 5 v7):
  - sc. 7: UJ8-03 out 12,6 (z 14), UJ8-04 out 8,8 (z 10), UJ8-05/06 in 1,0, UJ8-08 out 3,75, UJ8-09 0,9–2,1, UJ8-10 1,1–8,0,
    UJ8-12 out 4,35, UJ8-13 in 1,1, UJ8-16 out 5,0, UJ8-17 in 1,1, UJ8-21 out 4,9, UJ8-22 1,0–4,7, UJ8-23 in 1,0, UJ8-25 out 5,15, UJ8-26 in 0,9;
  - sc. 8: UJ9-09 out 2,4, UJ9-10 in 1,1, UJ9-11/12 1,0–5,6 (karta: zapas 1 s wycięty), UJ9-13 in 1,1, UJ9-16 1,5–2,5 (karta: 1 s).
  - Pozostałe ujęcia (akcja, przejścia, ciszę zapisaną w scenariuszu) 1:1.
  - **Do audytu (ECHO-176):** UJ8-16 out 5,0 ucina część „stuka stosem i bierze go” (stuknięcie zostaje przy 4,7 s), UJ8-03 i
    UJ8-04 tracą końcówki „czeka”/„wydech”. Bez tych cięć przerwy 16→17 i 04→05 byłyby > 1 s.
- **Zmiany okien ust względem kart (nowe nagrania):** P2-005 1,50–3,34 (karta 3,30); P2-006 1,30–1,67 (karta liczona z cudzego
  pliku); P2-008 1,50–3,94 (+0,45); P2-012 1,30–4,52 (+0,37); P2-013 1,50–4,28 (+0,09); S06-001 1,50–5,00 (+0,03); S06-002
  1,50–2,71; S06-003 1,50–1,91; **S06-006 1,50–7,38** (pełna kwestia, +1,18 s wobec starego okna 6,20; mieści się w klipie 8 s).
  Każda kwestia mieści się w klipie z karty.

## 3. Pomiary gotowych plików (`pomiar_audio_sc7_sc8_v1.py`, metody jak `POMIAR_poziomow_E01_sc0-6.md`)

| Pozycja | Próg | Scena 7 | Scena 8 |
|---|---|---|---|
| Całość I / TP (FLAC) | TP ≤ −1 dBTP | −18,8 LUFS / **−1,3** | −21,8 LUFS / **−1,4** |
| Odsłuch mp3 I / TP | TP ≤ −1 | −19,1 / −1,6 | −22,0 / −1,7 |
| Mowa (bloki M) gotowy plik / bez muzyki | −20,5 ±1 | **−21,16 / −21,13** (735 / 581 bloków) | **−21,18 / −21,11** (201 / 187) |
| Muzyka przed / pod / po [dB wzgl. pliku], R² | −18,8 / −23,2 / −18,8 | −18,80 / −23,30 / −18,80, R² 1,000 | −18,80 / −23,30 / −18,81, R² ≥ 0,999 |
| Tło: mediana M bloków ciszy / RMS | wzorzec sc. 6 v5: −61,8 LUFS / −64,7 dBFS | −60,8 / −60,1 (stem tła −61,7) | −61,7 / −64,3 (stem tła −61,8) |
| Mowa − tło | ≥ 33,8 LU | 39,7 | 40,6 |
| Szczyt stemu mowy | — | −1,5 dBTP | −1,5 dBTP |

- Bez limitera i normalizacji. Mowa: każda kwestia na −20,5 LUFS; **11 kwestii podniesionych mniej** (szczyt kwestii ≤ −1,5 dBTP,
  reguła ECHO-199): P2-002 −1,5, -004 −0,9, -005 −1,3, -007 −2,2, -009 −0,7, -012 −3,2, -014 −2,0, S06-002 −1,0, -005 −0,6,
  -007 −1,1, -008 −2,2 dB. Stąd średnia −21,1 zamiast −20,5 (w progu). Zamierzenie „cicho”: P2-008, S06-003, S06-008 −1,5 dB.
- Tło: laboratorium = tło gabinetu UW ze sc. 5 (ta sama uczelnia; „quiet university laboratory, faint ventilation”, A07 ML-06),
  kuchnia = nowy efekt (garnek, cisza mieszkania) + zabawa dziecka za ścianą (filtr 3 kHz, −52 LUFS, cichnie, gdy Aga wybiega),
  PSE = ten sam plik i pętla co sc. 6 v4/v5. Tła ustawione na medianę M −61,8 LUFS (wzorzec sc. 6 v5).
- Muzyka sc. 7: TM-02 w.2 `_v2` (60 s) → frazy fortepianu ułożone do 146 s (3 przebiegi fraz 2–9, zakończenie pliku na końcu),
  łączone tuż przed atakiem nowej frazy (ogon poprzedniej 0,6 s pod atakiem). Kontrola 26 połączeń: poziom przed atakiem i
  skok ramkowy = jak w pliku źródłowym (różnica 0–3,3 dB w trzech łączeniach na dolinie po frazie 9). Drugi utwór z biblioteki
  niepotrzebny; 0 kredytów. Uwaga do audytu: motyw słychać kilka razy (zamierzone w opisie TM-02, ale do odsłuchu).
- Muzyka sc. 8: TM-01 `_v1_CS05` (77 s) + jedno powtórzenie 36,40–48,25 s (11,85 s), przenikanie mocy 3 s (podobieństwo widma
  0,84, różnica RMS 0,2 dB); w przenikaniu obwiednia maks. 3,4 dB pod cichszym i 0,4 dB nad głośniejszym źródłem. Wejście 2 s,
  zanik 2 s na końcu (sc. 9 bez muzyki).

## 4. Lista kontrolna kwestii (scenariusz L1250–1350 i L1354–1418)

Każda kwestia: dokładnie 1 raz w osi, tekst znaleziony w scenariuszu, mowa obecna w stemie (`pomiar_v1.json`).

| ID | Postać | Ujęcie | Mowa w scenie [s] | Plik | Status |
|---|---|---|---|---|---|
| P2-001 | Vera | UJ8-03 | 9,50–19,37 | E01-P2-001 | gotowa (WY-02 „XY/XX” — tekst wysłany literami; długość słów STT 0,82/0,70 s ≈ „iks-igrek/iks-iks”; WY-03 odsłuch) |
| P2-002 | Dąbrowski | UJ8-04 | 22,58–28,99 | E01-P2-002 | **TYMCZASOWA** (głos Matt, decyzja 8) |
| P2-003 | Vera | UJ8-05/06 | 29,88–31,59 | E01-P2-003 | gotowa |
| P2-004 | Dąbrowski | UJ8-05/06 | 31,68–33,52 | E01-P2-004 | **TYMCZASOWA** (dec. 8) |
| P2-005 | Dąbrowski | UJ8-08 | 41,88–43,72 | `_v2` | **TYMCZASOWA** (dec. 8) |
| P2-006 | Vera | UJ8-09 | 44,51–44,88 | `_v2` | gotowa |
| P2-007 | Dąbrowski | UJ8-10 | 45,71–50,94 | E01-P2-007 | **TYMCZASOWA** (dec. 8) |
| P2-008 | Vera | UJ8-12 | 57,71–60,15 | **`_v3`** | gotowa |
| P2-009 | Dąbrowski | UJ8-13 | 60,96–62,79 | E01-P2-009 | **TYMCZASOWA** (dec. 8) |
| P2-010 | Dąbrowski | UJ8-16 | 75,76–78,97 | E01-P2-010 | **TYMCZASOWA** (dec. 8) |
| P2-011 | Vera | UJ8-17 | 79,88–81,23 | E01-P2-011 | gotowa |
| P2-012 | Dąbrowski | UJ8-21 | 99,68–102,90 | **`_v3`** | **TYMCZASOWA** (dec. 8) |
| P2-013 | Vera | UJ8-22 | 103,79–106,57 | `_v2` | gotowa |
| P2-014 | Dąbrowski | UJ8-23 | 107,50–109,57 | E01-P2-014 | **TYMCZASOWA** (dec. 8) |
| P2-015 | Aga | UJ8-25 | 118,50–121,76 | E01-P2-015 | **TYMCZASOWA** (mała Aga: głos dorosły, PL zamiast NO; dec. 7) |
| P2-016 | Vera | UJ8-26 | 122,55–124,81 | E01-P2-016 | **TYMCZASOWA** (wariant norweski, dec. 7) |
| P2-017 | Aga | UJ8-27 | 127,75–130,20 | E01-P2-017 | **TYMCZASOWA** (dec. 7) |
| P2-018 | Dąbrowski | UJ8-28 | 133,55–135,37 | E01-P2-018 | **TYMCZASOWA** (dec. 8) |
| S06-001 | dyżurna | UJ9-02 | 5,50–9,00 | **`_v3`** | gotowa |
| S06-002 | Marta | UJ9-04 | 20,50–21,71 | `_v2` | gotowa |
| S06-003 | Marta | UJ9-06 | 34,50–34,91 | `_v2` | gotowa |
| S06-004 | Marta | UJ9-07 | 45,50–47,41 | E01-S06-004 | gotowa |
| S06-005 | Tomek | UJ9-09 | 56,50–57,00 | historia `031_…` | **TYMCZASOWA** (dec. 4: wykonanie ze sc. 3) |
| S06-006 | Marta | UJ9-10 | 57,83–63,71 | `_v2` (do 6,07 s, zanik 30 ms) | gotowa („Ares cztery”, „Esa” — STT) |
| S06-007 | Tomek | UJ9-11/12 | 66,33–68,53 | E01-S06-007 | gotowa |
| S06-008 | Marta | UJ9-13 | 69,33–71,24 | E01-S06-008 | gotowa (−24,2 LUFS: „bardzo spokojnie” −1,5 + szczyt −2,2) |

Efekty TYMCZASOWE (mała Aga, dec. 6–7): bieg dziecka (UJ8-24, UJ8-27), śmiech Agi (UJ8-28/29).

## 5. Przerwy dialogowe (z obwiedni stemu mowy, nie z osi)

| Para | Przerwa [s] | | Para | Przerwa [s] |
|---|---|---|---|---|
| P2-002→003 | 0,87 | | P2-012→013 | 0,89 |
| P2-003→004 | 0,10 (wejście w słowo, zamierzone) | | P2-013→014 | 0,93 |
| P2-005→006 | 0,76 | | P2-015→016 | 0,79 |
| P2-006→007 | 0,72 | | S06-005→006 | 0,73 |
| P2-008→009 | 0,79 | | S06-007→008 | 0,70 |
| P2-010→011 | 0,88 | | | |

Dłuższe = akcja ze scenariusza: 001→002 3,22 („milczy przez chwilę”), 007→008 6,77 (UJ8-11 „Vera patrzy”), 009→010 12,96
(cisza, wstaje), 016→017 2,94, 017→018 3,37 (podnosi Agę), S06-006→007 2,59 („Tomek patrzy”); pozostałe = zmiana miejsca/akcja.

## 6. Uwagi z oceny dograń (wejście koordynatora) — wykonanie

1. S06-006: plik cięty w dolinie −62 dBFS po „też” (6,07 s) + zanik 30 ms — ucięty oddech nie trafia do sceny.
2. P2-012 → `_v3` (3 próby, wybrana 3): tekst „… Wera -- …” (wielokropek = cisza na wejściu); STT „Wera” we wszystkich 3; mowa od 0,10 s.
3. S06-001 → `_v3` (2 próby, wybrana 1): „masz pilny, na wewnętrznym”; STT 3/3 „pilny”.
4. P2-008: chrypa potwierdzona pomiarem (F0 mediana `_v2` 102 Hz, 64 % ramek < 130 Hz; inne kwestie Very 203–258 Hz).
   Próby 1–6 (znaczniki z „quiet/tired”) nadal ok. 100 Hz, próba 1–2 STT „Pracowałem”; próby 7–8 ze znacznikiem
   „[calm, sincere, soft-spoken]”: F0 193/195 Hz, STT „Pracowałam” — wybrana 7 → `_v3`.

## 7. Kredyty

Licznik konta: 50 391 → 51 452 = **1 061 ≤ 1 500** (nagłówki: 1 061). 13 TTS (P2-008 ×8, P2-012 ×3, S06-001 ×2),
11 efektów (sound-generation), 21 STT. Muzyka: 0 (biblioteka).

## 8. Kryterium binarne

Obie sceny mają pełną ścieżkę, każda kwestia ze scenariusza dokładnie raz, wszystkie pomiary w progach, przerwy w parach
dialogowych ≤ 1 s: **PRAWDA** (`E01_SCENA0N_pomiar_v1.json`, pole `wszystko`). Zastrzeżenie: 13 kwestii TYMCZASOWYCH — sceny
nie są gotowe do zamknięcia, dopóki decyzje 4, 7 i 8 nie zostaną podjęte.

## 9. Następny krok

Audyt niezależny (Evaluator) → poprawki → ponowny pomiar → dopiero wtedy odsłuch właściciela (ECHO-205). Do audytu: cięcia
UJ8-03/04/16 (ECHO-176), powtarzalność motywu w sc. 7, poziom P2-012 i S06-008 (obniżone przez szczyt), WY-03 dla P2-001.
