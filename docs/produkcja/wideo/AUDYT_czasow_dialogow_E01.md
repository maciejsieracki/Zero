# E01 — audyt czasów dialogów względem plików audio (ZERO-E01-AUDYT-008)

Data: 2026-12-07. Operator-audytor (AutoBot). Wyzwalacz: ECHO-180 („Sprawdź jeszcze czy na pewno masz do dialogów, które już mamy, dobrze policzone w instrukcjach dla agenta czasy, żeby nic się nam nie rozeszło.”). **Tylko pomiar i raport — 0 USD, 0 kredytów, żaden plik produkcyjny nie był zmieniany.**

## 0. Metoda

- **Zakres:** wszystko, co w kolejności filmu (`NUMERACJA_SCEN_E01.md`) nie jest jeszcze zmontowane: wstawka T−10 i sceny 7–19 z wstawkami T−7, T−5, T−1, oraz scena 3 (przeróbka na pełną salę, `ANALIZA_pelna_sala_scena3.md`). Sceny 0–2, 4, 5 gotowe; scena 6 pominięta (robi ją inny agent).
- **Kwestie:** 96 kwestii z `E01_elevenlabs_kwestie.txt` w tym zakresie + 8 kwestii sceny 3 = 104 kwestie; kwestie dzielone na dwa ujęcia (W10, W05, S11-002) liczone osobno dla każdej części → 109 wierszy pomiaru (T−10 dodatkowo w dwóch wersjach: karta i montaż audio).
- **Pomiar (reguła przeciw samooszukiwaniu):** każdy plik audio dekodowany ffmpeg (mono 48 kHz), szczyt w ramkach 10 ms; **mowa = co najmniej 3 kolejne ramki powyżej −35 dBFS**; „od” = pierwsza, „do” = ostatnia taka ramka. Długości NIE są przepisywane z JSON-ów. Dla porównania zmierzyłem też metodą projektu (`silencedetect −40 dB, d=0,15`, jak w `E01_czasy_realne.*`) — z niej pochodzą liczby w kartach.
- **Co porównuję:** karta podaje okno ust `a–b` w czasie klipu i (pośrednio, przez `E01_czasy_realne.json` albo wprost) moment w pliku, od którego liczy się mowa. Plik wchodzi na oś klipu w `a − start_karty`. Stąd: **Δ start** = (zmierzony początek mowy − start przyjęty w karcie), **Δ koniec** = rzeczywisty koniec mowy w klipie − `b`. **OK** = |Δ start| ≤ 0,04 s i |Δ koniec| ≤ 0,04 s i po mowie zostaje ≥ 0,3 s klipu (scena 3: długość generowana ≥ 1 s zapasu + wycinek z montażu). Kwestia z plikiem innej postaci = **BRAK AUDIO** (nie OK, nawet gdy czasy pasują). **BRAK SPECU** = kwestia bez okna w karcie (nie wystąpiło).
- **Uwaga o progu:** większość rozbieżności to wdech przed frazą albo ciche wybrzmienie (−40…−35 dB) — karta liczyła je jako mowę, próg −35 dB nie. Takie wiersze mają dopisek „karta = pomiar −40 dB”. Nadal są to rozbieżności > 40 ms (usta otwarte przed dźwiękiem / po nim), ale poprawka jest mechaniczna: przesunąć `a` o Δ start i skrócić `b` o Δ koniec.

## 1. Zbiorczo per scena / wstawka (kolejność filmu)

| Pozycja | Kwestii (wierszy) | OK | Rozbieżność | w tym tylko próg −40/−35 | Brak audio (zły plik/głos) | Brak specu | Σ mowy −35 dB (s) | Σ klipów do generowania (s) | Każda kwestia mieści się w klipie? |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 8 | 2 | 6 | 0 | 0 | 0 | 17,43 | 70 (ANALIZA; po poprawce B, J: 72) | NIE: S2-B, S2-J |
| T−10 | 2 | 0 | 2 | 0 | 0 | 0 | 16,42 | 31 | tak wg karty; oś `T10_audio.mp3` (28 s) ≠ karta (31 s) — sek. 3 |
| 7 | 18 | 8 | 9 | 9 | 1 | 0 | 52,65 | 172 | tak (bez kwestii BRAK AUDIO) |
| 8 | 8 | 0 | 8 | 8 | 0 | 0 | 15,99 | 98 | tak (bez kwestii BRAK AUDIO) |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0,00 | 61 | — |
| T−7 | 0 | 0 | 0 | 0 | 0 | 0 | 0,00 | 38 | — |
| 10 | 25 | 5 | 16 | 16 | 4 | 0 | 42,13 | 255 | tak (bez kwestii BRAK AUDIO) |
| 11 | 5 | 0 | 4 | 4 | 1 | 0 | 25,41 | 79 | tak (bez kwestii BRAK AUDIO) |
| 12 | 9 | 0 | 7 | 7 | 2 | 0 | 10,52 | 73 | tak (bez kwestii BRAK AUDIO) |
| T−5 | 2 | 1 | 1 | 1 | 0 | 0 | 11,36 | 44 | tak (bez kwestii BRAK AUDIO) |
| 13 | 1 | 0 | 1 | 1 | 0 | 0 | 0,43 | 63 | tak (bez kwestii BRAK AUDIO) |
| 14 | 1 | 0 | 1 | 1 | 0 | 0 | 1,95 | 56 | tak (bez kwestii BRAK AUDIO) |
| 15 | 7 | 1 | 6 | 5 | 0 | 0 | 21,03 | 82 | tak (bez kwestii BRAK AUDIO) |
| 16 | 13 | 2 | 10 | 10 | 1 | 0 | 20,39 | 102 | tak (bez kwestii BRAK AUDIO) |
| T−1 | 1 | 0 | 1 | 1 | 0 | 0 | 5,35 | 21 | tak (bez kwestii BRAK AUDIO) |
| 17 | 5 | 1 | 4 | 4 | 0 | 0 | 8,40 | 53 | tak (bez kwestii BRAK AUDIO) |
| 18 | 2 | 0 | 2 | 2 | 0 | 0 | 10,98 | 98 | tak (bez kwestii BRAK AUDIO) |
| 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0,00 | 69 | — |
| **Razem** | **107** | **20** | **78** | **69** | **9** | **0** | | | |

„Każda kwestia mieści się w klipie” = koniec mowy w klipie ≤ długość klipu (dla sceny 3: długość generowana ≥ 1 s zapasu + wycinek). Sceny 9, 19 i wstawka T−7 nie mają kwestii (karty: „Okno ust: brak”).

## 2. Największe rozbieżności (> 40 ms), top 15

| # | Pozycja | Ujęcie | Kwestia | Δ start (s) | Δ koniec (s) | Zapas po mowie (s) | Co poprawić |
|---|---|---|---|---|---|---|---|
| 1 | 3 | S2-J | Tomek E01-S02-007 „Co?” | +0,12 | -0,10 | -0,50 | dźwięk rusza +0,12 s względem otwarcia ust; mowa kończy się -0,10 s względem zamknięcia ust; klip za krótki: długość generowana < 1 s zapasu + wycinek (-0,50 s) |
| 2 | 3 | S2-J | Marta E01-S02-008 (Alicja) | +0,09 | -0,01 | -0,50 | dźwięk rusza +0,09 s względem otwarcia ust; klip za krótki: długość generowana < 1 s zapasu + wycinek (-0,50 s) |
| 3 | 3 | S2-B | Tomek E01-S02-001 | +0,00 | -0,01 | -0,09 | klip za krótki: długość generowana < 1 s zapasu + wycinek (-0,09 s) |
| 4 | 12 | UJ16-05 | E01-S09-003 | +0,54 | -0,09 | +2,40 | dźwięk rusza +0,54 s względem otwarcia ust; mowa kończy się -0,09 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| 5 | 7 | UJ8-03 | E01-P2-001 | +0,08 | -0,50 | +2,55 | dźwięk rusza +0,08 s względem otwarcia ust; mowa kończy się -0,50 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| 6 | 14 | UJ17-04 | E01-S10-001 (głos z telefonu) | +0,00 | -0,48 | +3,55 | mowa kończy się -0,48 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| 7 | 16 | UJ19-10 | E01-S12-007 | +0,03 | -0,41 | +3,22 | mowa kończy się -0,41 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| 8 | 10 | UJ11-18 | E01-P3-010 | +0,08 | -0,37 | +3,22 | dźwięk rusza +0,08 s względem otwarcia ust; mowa kończy się -0,37 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| 9 | T−10 | UJ6-02 | E01-W10-001 (cz.1, wariant B, plik 086 z karty) | +0,04 | +0,01 | +0,13 | zapas po mowie < 0,3 s (+0,13 s) |
| 10 | 16 | UJ19-16 | E01-S12-012 | +0,00 | -0,34 | +2,96 | mowa kończy się -0,34 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| 11 | 7 | UJ8-05/06 | E01-P2-004 | +0,02 | -0,33 | +1,84 | mowa kończy się -0,33 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| 12 | 8 | UJ9-10 | E01-S06-006 | +0,09 | -0,28 | +2,08 | dźwięk rusza +0,09 s względem otwarcia ust; mowa kończy się -0,28 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| 13 | 12 | UJ16-04 | E01-S09-002 | +0,11 | -0,27 | +2,86 | dźwięk rusza +0,11 s względem otwarcia ust; mowa kończy się -0,27 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| 14 | 11 | UJ12-02 | E01-S07-001 | +0,06 | -0,22 | +2,74 | dźwięk rusza +0,06 s względem otwarcia ust; mowa kończy się -0,22 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| 15 | 12 | UJ16-09 | E01-S09-007 | +0,09 | -0,21 | +2,80 | dźwięk rusza +0,09 s względem otwarcia ust; mowa kończy się -0,21 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |

## 3. Braki i błędy strukturalne (nie do poprawienia samą zmianą liczb)

**BRAK AUDIO — plik przypisany w `E01_inwentarz_audio.json` / `E01_czasy_realne.json` należy do innej postaci albo zawiera inną kwestię (sprawdzone w `media/elevenlabs_historia/indeks.json`, pole `voice_name` i `text`). Karty tych ujęć liczą okna z cudzego nagrania — trzeba nagrać kwestię właściwym głosem i przeliczyć okno.**

| Pozycja | Ujęcie | Kwestia | Postać | Przypisany plik | Problem |
|---|---|---|---|---|---|
| 7 | UJ8-09 | E01-P2-006 | P2- | `031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3` | plik 031 = głos Macieja (Tomek), nie Very |
| 10 | UJ11-10 | E01-P3-004 | P3- | `071_1795799794_SxFLBAt7TKDcQxSntgOv.mp3` | plik 071 = Klara PRO (Joanna), nie Vera |
| 10 | UJ11-30 | E01-P3-015 | P3- | `071_1795799794_SxFLBAt7TKDcQxSntgOv.mp3` | plik 071 = Klara PRO (Joanna), nie Vera |
| 10 | UJ11-38 | E01-P3-022 | P3- | `031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3` | plik 031 = Maciej (Tomek), nie Aga |
| 12 | UJ16-10 | E01-S09-008 | S09 | `031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3` | plik 031 = Maciej (Tomek), nie Karolina |
| 16 | UJ19-07 | E01-S12-005 | S12 | `031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3` | plik 031 = Maciej (Tomek), nie Paweł |
| 11 | UJ12-03 | E01-S07-002 | S07 | `047_1795782963_8avC1Bq4JCn4e2OZnz3p.mp3` | plik 047 = Dąbrowski P1-007 („mechanizmy selekcji”), nie Aga |
| 10 | UJ11-09 | E01-P3-003 | P3- | `092_1795800193_u4glfqDuN9gkcoGVnWwf.mp3` | plik 092 = Natalia (Karolina), kilka kwestii |
| 12 | UJ16-07 | E01-S09-005 | S09 | `076_1795799808_YUblRv8sNgSODdEgEIR6.mp3` | plik 076 = Kinga (Aga, S04-011), nie Marta |

Do nagrania (głosy jak w `spec_tts_E01_brakujace.json`): P2-006 Vera „Co?” (Luiza), P3-003 Aga „Wszystko dobrze?” (Kinga), P3-004 i P3-015 Vera „Tak.” (Luiza), P3-022 Aga „Co?” (Kinga), S07-002 Aga „Mechanizm?” (Kinga), S09-005 Marta „Nie wiem jeszcze.” (Alicja), S09-008 Karolina „Co?” (Natalia), S12-005 Paweł „Co?” (Jarosław) — 9 kwestii, łącznie ok. 60 znaków.

**Wstawka T−10 — karta i złożone audio się rozeszły.** Karta (`KARTY_UJEC_wstawka_T10.md`) liczy głos z pliku `086_…` i klipy 4 / 12 / 10 (wariant B: 9) / 5 s, mowa od 1,00 s klipu. Złożone audio `media/wstawkaT10/montaz/T10_audio.mp3` (28,03 s, `zloz_audio_T10.py`, ECHO-145) używa pliku `104_…` i osi 4 / 12 / **7** / 5 s, mowa od **0,50 s** ujęcia UJ6-02 i UJ6-03. Różnica startu ust 0,50 s w obu ujęciach z mową, UJ6-03 o 2–3 s dłuższe w karcie niż na osi audio; w `104_…` między „Skandynawii” a „Rzecznik” jest wdech 11,0–11,3 s (−32…−37 dB), który przy −35 dB wydłuża część 1 do 11,20 s. Przed generowaniem trzeba ujednolicić kartę z osią audio (albo odwrotnie).

**Scena 3 (pełna sala) — długości generowane z `ANALIZA_pelna_sala_scena3.md`:** S2-B 6 s < 1 s zapasu + wycinek 5,085 s (brakuje 0,085 s; potrzeba 7 s), S2-J 6 s < 1 s + 5,5 s (potrzeba 7 s, chyba że zapas 0,5 s jak w obecnym klipie). Okno S2-I (2,39–4,92) zaczyna się 0,14 s po dźwięku (mowa w `S2_MARTA_I_aga.mp3` od 0,08 s, a nie 0,22 s); S2-F: dźwięk Tomka zaczyna się 0,21 s po otwarciu ust (wdech 0–0,21 s pliku poniżej −35 dB). Uwaga: plik `S2_MARTA_I_aga.mp3` ma w środku ciszę 0,85–1,10 s (usta muszą się zamknąć).

**Inne uwagi do kart (bez wpływu na czas):** P2-015…017 Aga 4–5 lat nagrana dorosłym głosem Kingi (ten sam co Aga dorosła); UJ8-24 wymaga referencji małej Agi (zablokowana zgodą na wizerunek dziecka) — karta P2 sama to zaznacza.

## 4. Szczegóły — każda kwestia

Kolumny: **Mowa w pliku** = od–do (długość) przy −35 dB, w sekundach pliku; **−40 dB** = długość metodą projektu (dla porównania); **Okno w karcie** = okno ust w czasie klipu (dla sceny 3 — czas ujęcia w filmie, generowany klip ma +1 s zapasu); **Klip** = długość generowana z karty.

### Scena 3 (dawna 2, PSE „Normalna środa”, folder `media/scena2`) — przeróbka na pełną salę

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| S2-B | Tomek E01-S02-001 | `022_1795776945_T9VMZBk9HnTVi7GigAYv.mp3` | 0,17–3,25 (3,08) | 3,09 | 1,95–5,04 (3,09) | 6 | +0,00 | -0,01 | ROZBIEŻNOŚĆ (+0,00 / -0,01) | klip za krótki: długość generowana < 1 s zapasu + wycinek (-0,09 s) |
| S2-C | Marta E01-S02-002 (Alicja) | `S2_MARTA_C_wiem.mp3` | 0,02–3,61 (3,59) | 3,62 | 1,20–4,82 (3,62) | 6 | +0,02 | -0,01 | OK |  |
| S2-D | Tomek E01-S02-003 | `021_1795776943_WxOSkn8rclTHofDX38aS.mp3` | 0,28–0,92 (0,64) | 0,66 | 0,45–1,11 (0,66) | 6 | +0,00 | -0,02 | OK |  |
| S2-E | Marta E01-S02-004 (Alicja) | `S2_MARTA_E_raport.mp3` | 0,10–2,00 (1,90) | 2,04 | 0,10–2,14 (2,04) | 4 | +0,10 | -0,04 | ROZBIEŻNOŚĆ (+0,10 / -0,04) | dźwięk rusza +0,10 s względem otwarcia ust |
| S2-F | Tomek E01-S02-005 | `030_1795776968_tPchUh1XZ1VlSF13Xutz.mp3` | 0,21–2,39 (2,18) | 2,40 | 0,25–2,65 (2,40) | 5 | +0,21 | -0,01 | ROZBIEŻNOŚĆ (+0,21 / -0,01) | dźwięk rusza +0,21 s względem otwarcia ust |
| S2-I | Marta nowa kwestia „Aga” take3 (Alicja) | `S2_MARTA_I_aga.mp3` | 0,08–2,75 (2,67) | 3,03 | 2,39–4,92 (2,53) | 7 | -0,14 | +0,00 | ROZBIEŻNOŚĆ (-0,14 / +0,00) | dźwięk rusza -0,14 s względem otwarcia ust |
| S2-J | Tomek E01-S02-007 „Co?” | `031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3` | 0,12–0,62 (0,50) | 0,72 | 0,20–0,92 (0,72) | 6 | +0,12 | -0,10 | ROZBIEŻNOŚĆ (+0,12 / -0,10) | dźwięk rusza +0,12 s względem otwarcia ust; mowa kończy się -0,10 s względem zamknięcia ust; klip za krótki: długość generowana < 1 s zapasu + wycinek (-0,50 s) |
| S2-J | Marta E01-S02-008 (Alicja) | `S2_MARTA_J_niewazne.mp3` | 0,09–2,96 (2,87) | 2,97 | 1,90–4,87 (2,97) | 6 | +0,09 | -0,01 | ROZBIEŻNOŚĆ (+0,09 / -0,01) | dźwięk rusza +0,09 s względem otwarcia ust; klip za krótki: długość generowana < 1 s zapasu + wycinek (-0,50 s) |

### Wstawka T−10 (UJ6, `KARTY_UJEC_wstawka_T10.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ6-02 | E01-W10-001 (cz.1, wariant B, plik 086 z karty) | `086_1795800183_jmSyFZaWKgFI9X7ASWP9.mp3` | 0,04–10,87 (10,83) | 10,98 | 1,00–11,86 (10,86) | 12 | +0,04 | +0,01 | ROZBIEŻNOŚĆ (+0,04 / +0,01) | zapas po mowie < 0,3 s (+0,13 s) |
| UJ6-03 | E01-W10-001 (cz.2, wariant B, plik 086 z karty) | `086_1795800183_jmSyFZaWKgFI9X7ASWP9.mp3` | 11,20–16,79 (5,59) | 6,03 | 1,00–6,68 (5,68) | 9 | +0,09 | +0,00 | ROZBIEŻNOŚĆ (+0,09 / +0,00) | dźwięk rusza +0,09 s względem otwarcia ust |
| UJ6-02 | E01-W10-001 (cz.1, plik 104 w T10_audio — montaż) | `104_1796462217_PQw4j7YWyRPYDj4mf6uC.mp3` | 0,04–11,20 (11,16) | 11,20 | 0,50–11,58 (11,08) | 12 | -0,08 | +0,00 | ROZBIEŻNOŚĆ (-0,08 / +0,00) | dźwięk rusza -0,08 s względem otwarcia ust |
| UJ6-03 | E01-W10-001 (cz.2, plik 104 w T10_audio — montaż) | `104_1796462217_PQw4j7YWyRPYDj4mf6uC.mp3` | 11,40–17,03 (5,63) | 6,04 | 0,50–6,09 (5,59) | 7 | -0,04 | +0,00 | OK |  |

### Scena 7 (blok P2, UJ8, `KARTY_UJEC_P2.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ8-03 | E01-P2-001 | `E01-P2-001.mp3` | 0,08–9,95 (9,87) | 10,45 | 1,50–11,95 (10,45) | 14 | +0,08 | -0,50 | ROZBIEŻNOŚĆ (+0,08 / -0,50) | dźwięk rusza +0,08 s względem otwarcia ust; mowa kończy się -0,50 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ8-04 | E01-P2-002 | `E01-P2-002.mp3` | 0,12–6,53 (6,41) | 6,55 | 2,00–8,55 (6,55) | 10 | +0,12 | -0,02 | ROZBIEŻNOŚĆ (+0,12 / -0,02) | dźwięk rusza +0,12 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ8-05/06 | E01-P2-003 | `E01-P2-003.mp3` | 0,00–1,71 (1,71) | 1,71 | 1,50–3,21 (1,71) | 7 | +0,00 | +0,00 | OK |  |
| UJ8-05/06 | E01-P2-004 | `E01-P2-004.mp3` | 0,02–1,86 (1,84) | 2,19 | 3,30–5,49 (2,19) | 7 | +0,02 | -0,33 | ROZBIEŻNOŚĆ (+0,02 / -0,33) | mowa kończy się -0,33 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ8-08 | E01-P2-005 | `E01-P2-005.mp3` | 0,12–1,92 (1,80) | 1,96 | 1,50–3,46 (1,96) | 5 | +0,12 | -0,04 | ROZBIEŻNOŚĆ (+0,12 / -0,04) | dźwięk rusza +0,12 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ8-09 | E01-P2-006 | `031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3` | 0,12–0,62 (0,50) | 0,72 | 1,30–2,02 (0,72) | 5 | +0,12 | -0,10 | BRAK AUDIO (zły plik/głos) | plik 031 = głos Macieja (Tomek), nie Very |
| UJ8-10 | E01-P2-007 | `E01-P2-007.mp3` | 0,02–5,25 (5,23) | 5,26 | 1,50–6,76 (5,26) | 11 | +0,02 | -0,01 | OK |  |
| UJ8-12 | E01-P2-008 | `E01-P2-008.mp3` | 0,09–2,08 (1,99) | 2,12 | 1,50–3,62 (2,12) | 6 | +0,09 | -0,04 | ROZBIEŻNOŚĆ (+0,09 / -0,04) | dźwięk rusza +0,09 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ8-13 | E01-P2-009 | `E01-P2-009.mp3` | 0,01–1,84 (1,83) | 1,85 | 1,50–3,35 (1,85) | 6 | +0,01 | -0,01 | OK |  |
| UJ8-16 | E01-P2-010 | `E01-P2-010.mp3` | 0,11–3,32 (3,21) | 3,34 | 1,30–4,64 (3,34) | 7 | +0,11 | -0,02 | ROZBIEŻNOŚĆ (+0,11 / -0,02) | dźwięk rusza +0,11 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ8-17 | E01-P2-011 | `E01-P2-011.mp3` | 0,01–1,36 (1,35) | 1,36 | 1,50–2,86 (1,36) | 7 | +0,01 | +0,00 | OK |  |
| UJ8-21 | E01-P2-012 | `E01-P2-012.mp3` | 0,19–3,04 (2,85) | 2,89 | 1,30–4,19 (2,89) | 6 | +0,00 | -0,04 | OK |  |
| UJ8-22 | E01-P2-013 | `E01-P2-013.mp3` | 0,10–2,79 (2,69) | 2,85 | 1,50–4,35 (2,85) | 6 | +0,10 | -0,06 | ROZBIEŻNOŚĆ (+0,10 / -0,06) | dźwięk rusza +0,10 s względem otwarcia ust; mowa kończy się -0,06 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ8-23 | E01-P2-014 | `E01-P2-014.mp3` | 0,03–2,10 (2,07) | 2,27 | 1,50–3,77 (2,27) | 7 | +0,03 | -0,17 | NIEAKTUALNE (ECHO-374: „Już widzę” → „Już wiem”; pomiar starego pliku; do ponownego pomiaru po nowym nagraniu, cel pełnej kwestii ok. 1,1 s SZACUNEK) | mowa kończy się -0,17 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ8-25 | E01-P2-015 | `E01-P2-015.mp3` | 0,03–3,29 (3,26) | 3,29 | 1,50–4,79 (3,29) | 7 | +0,03 | +0,00 | OK |  |
| UJ8-26 | E01-P2-016 | `E01-P2-016.mp3` | 0,06–2,32 (2,26) | 2,35 | 1,30–3,65 (2,35) | 5 | +0,06 | -0,03 | ROZBIEŻNOŚĆ (+0,06 / -0,03) | dźwięk rusza +0,06 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ8-27 | E01-P2-017 | `E01-P2-017.mp3` | 0,03–2,48 (2,45) | 2,50 | 1,50–4,00 (2,50) | 5 | +0,03 | -0,02 | OK |  |
| UJ8-28 | E01-P2-018 | `E01-P2-018.mp3` | 0,03–1,86 (1,83) | 1,87 | 2,30–4,17 (1,87) | 7 | +0,03 | -0,01 | OK |  |

### Scena 8 (dawna 6, UJ9, `KARTY_UJEC_scena6.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ9-02 | E01-S06-001 | `E01-S06-001.mp3` | 0,13–3,60 (3,47) | 3,63 | 1,50–5,13 (3,63) | 8 | +0,13 | -0,03 | ROZBIEŻNOŚĆ (+0,13 / -0,03) | dźwięk rusza +0,13 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ9-04 | E01-S06-002 | `E01-S06-002.mp3` | 0,12–1,35 (1,23) | 1,41 | 1,50–2,91 (1,41) | 5 | +0,12 | -0,06 | ROZBIEŻNOŚĆ (+0,12 / -0,06) | dźwięk rusza +0,12 s względem otwarcia ust; mowa kończy się -0,06 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ9-06 | E01-S06-003 | `E01-S06-003.mp3` | 0,09–0,48 (0,39) | 0,52 | 1,50–2,02 (0,52) | 11 | +0,09 | -0,04 | ROZBIEŻNOŚĆ (+0,09 / -0,04) | dźwięk rusza +0,09 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ9-07 | E01-S06-004 | `E01-S06-004.mp3` | 0,14–2,09 (1,95) | 2,09 | 1,50–3,59 (2,09) | 6 | +0,14 | +0,00 | ROZBIEŻNOŚĆ (+0,14 / +0,00) | dźwięk rusza +0,14 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ9-09 | E01-S06-005 | `031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3` | 0,12–0,62 (0,50) | 0,72 | 1,50–2,22 (0,72) | 4 | +0,12 | -0,10 | ROZBIEŻNOŚĆ (+0,12 / -0,10) | dźwięk rusza +0,12 s względem otwarcia ust; mowa kończy się -0,10 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ9-10 | E01-S06-006 | `E01-S06-006.mp3` | 0,09–4,42 (4,33) | 4,70 | 1,50–6,20 (4,70) | 8 | +0,09 | -0,28 | ROZBIEŻNOŚĆ (+0,09 / -0,28) | dźwięk rusza +0,09 s względem otwarcia ust; mowa kończy się -0,28 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ9-11/12 | E01-S06-007 | `E01-S06-007.mp3` | 0,20–2,41 (2,21) | 2,26 | 3,00–5,26 (2,26) | 7 | +0,00 | -0,05 | ROZBIEŻNOŚĆ (+0,00 / -0,05) | mowa kończy się -0,05 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ9-13 | E01-S06-008 | `E01-S06-008.mp3` | 0,07–1,98 (1,91) | 2,12 | 1,50–3,62 (2,12) | 6 | +0,07 | -0,14 | ROZBIEŻNOŚĆ (+0,07 / -0,14) | dźwięk rusza +0,07 s względem otwarcia ust; mowa kończy się -0,14 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |

### Scena 9 (dawna 8, UJ13) — bez kwestii

Brak kwestii mówionych — nic do sprawdzenia (okna ust „brak” w każdej karcie).

### Wstawka T−7 (UJ10) — bez kwestii

Brak kwestii mówionych — nic do sprawdzenia (okna ust „brak” w każdej karcie).

### Scena 10 (blok P3, UJ11, `KARTY_UJEC_P3.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ11-06 | E01-P3-001 | `E01-P3-001.mp3` | 0,10–3,84 (3,74) | 3,87 | 1,00–4,87 (3,87) | 7 | +0,10 | -0,03 | ROZBIEŻNOŚĆ (+0,10 / -0,03) | dźwięk rusza +0,10 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-07 | E01-P3-002 | `E01-P3-002.mp3` | 0,11–2,08 (1,97) | 2,27 | 1,00–3,27 (2,27) | 7 | +0,11 | -0,19 | ROZBIEŻNOŚĆ (+0,11 / -0,19) | dźwięk rusza +0,11 s względem otwarcia ust; mowa kończy się -0,19 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-10 | E01-P3-004 | `071_1795799794_SxFLBAt7TKDcQxSntgOv.mp3` | 0,17–0,62 (0,45) | 0,60 | 1,00–1,60 (0,60) | 5 | +0,00 | -0,15 | BRAK AUDIO (zły plik/głos) | plik 071 = Klara PRO (Joanna), nie Vera |
| UJ11-11 | E01-P3-005 | `E01-P3-005.mp3` | 0,06–3,19 (3,13) | 3,20 | 2,00–5,20 (3,20) | 7 | +0,06 | -0,01 | ROZBIEŻNOŚĆ (+0,06 / -0,01) | dźwięk rusza +0,06 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-12 | E01-P3-006 | `E01-P3-006.mp3` | 0,09–1,56 (1,47) | 1,65 | 1,50–3,15 (1,65) | 6 | +0,09 | -0,09 | ROZBIEŻNOŚĆ (+0,09 / -0,09) | dźwięk rusza +0,09 s względem otwarcia ust; mowa kończy się -0,09 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-13 | E01-P3-007 | `E01-P3-007.mp3` | 0,21–0,72 (0,51) | 0,56 | 1,00–1,56 (0,56) | 5 | +0,01 | -0,04 | OK |  |
| UJ11-14 | E01-P3-008 | `E01-P3-008.mp3` | 0,18–1,92 (1,74) | 1,80 | 1,00–2,80 (1,80) | 5 | +0,02 | -0,04 | OK |  |
| UJ11-17 | E01-P3-009 | `E01-P3-009.mp3` | 0,13–1,12 (0,99) | 1,15 | 1,00–2,15 (1,15) | 5 | +0,13 | -0,03 | ROZBIEŻNOŚĆ (+0,13 / -0,03) | dźwięk rusza +0,13 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-18 | E01-P3-010 | `E01-P3-010.mp3` | 0,08–0,78 (0,70) | 1,15 | 3,00–4,15 (1,15) | 7 | +0,08 | -0,37 | ROZBIEŻNOŚĆ (+0,08 / -0,37) | dźwięk rusza +0,08 s względem otwarcia ust; mowa kończy się -0,37 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-19 | E01-P3-011 | `E01-P3-011.mp3` | 0,20–3,72 (3,52) | 3,51 | 1,00–4,51 (3,51) | 8 | -0,01 | +0,00 | OK |  |
| UJ11-21 | E01-P3-012 | `E01-P3-012.mp3` | 0,18–2,17 (1,99) | 2,35 | 2,50–4,85 (2,35) | 7 | +0,18 | -0,18 | ROZBIEŻNOŚĆ (+0,18 / -0,18) | dźwięk rusza +0,18 s względem otwarcia ust; mowa kończy się -0,18 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-23 | E01-P3-013 | `E01-P3-013.mp3` | 0,13–0,77 (0,64) | 0,87 | 1,00–1,87 (0,87) | 7 | +0,13 | -0,10 | ROZBIEŻNOŚĆ (+0,13 / -0,10) | dźwięk rusza +0,13 s względem otwarcia ust; mowa kończy się -0,10 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-29 | E01-P3-014 | `E01-P3-014.mp3` | 0,21–1,54 (1,33) | 1,38 | 1,00–2,38 (1,38) | 6 | +0,00 | -0,05 | ROZBIEŻNOŚĆ (+0,00 / -0,05) | mowa kończy się -0,05 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-30 | E01-P3-015 | `071_1795799794_SxFLBAt7TKDcQxSntgOv.mp3` | 0,17–0,62 (0,45) | 0,60 | 1,00–1,60 (0,60) | 5 | +0,00 | -0,15 | BRAK AUDIO (zły plik/głos) | plik 071 = Klara PRO (Joanna), nie Vera |
| UJ11-31 | E01-P3-016 | `E01-P3-016.mp3` | 0,15–1,04 (0,89) | 1,05 | 1,00–2,05 (1,05) | 5 | +0,15 | -0,01 | ROZBIEŻNOŚĆ (+0,15 / -0,01) | dźwięk rusza +0,15 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-32 | E01-P3-017 | `E01-P3-017.mp3` | 0,13–3,05 (2,92) | 3,06 | 1,00–4,06 (3,06) | 7 | +0,13 | -0,01 | ROZBIEŻNOŚĆ (+0,13 / -0,01) | dźwięk rusza +0,13 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-33 | E01-P3-018 | `E01-P3-018.mp3` | 0,10–1,01 (0,91) | 1,02 | 1,50–2,52 (1,02) | 5 | +0,10 | -0,01 | ROZBIEŻNOŚĆ (+0,10 / -0,01) | dźwięk rusza +0,10 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-34 | E01-P3-019 | `E01-P3-019.mp3` | 0,19–1,32 (1,13) | 1,19 | 1,80–2,99 (1,19) | 5 | +0,04 | -0,02 | OK |  |
| UJ11-36 | E01-P3-020 | `E01-P3-020.mp3` | 0,12–4,34 (4,22) | 4,34 | 1,00–5,34 (4,34) | 12 | +0,12 | +0,00 | ROZBIEŻNOŚĆ (+0,12 / +0,00) | dźwięk rusza +0,12 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-37 | E01-P3-021 | `E01-P3-021.mp3` | 0,13–0,64 (0,51) | 0,68 | 1,00–1,68 (0,68) | 5 | +0,13 | -0,04 | ROZBIEŻNOŚĆ (+0,13 / -0,04) | dźwięk rusza +0,13 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-38 | E01-P3-022 | `031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3` | 0,12–0,62 (0,50) | 0,72 | 1,00–1,72 (0,72) | 5 | +0,12 | -0,10 | BRAK AUDIO (zły plik/głos) | plik 031 = Maciej (Tomek), nie Aga |
| UJ11-39 | E01-P3-023 | `E01-P3-023.mp3` | 0,24–7,71 (7,47) | 7,50 | 1,00–8,50 (7,50) | 10 | +0,00 | -0,03 | OK |  |
| UJ11-41 | E01-P3-024 | `E01-P3-024.mp3` | 0,08–0,78 (0,70) | 0,81 | 1,00–1,81 (0,81) | 6 | +0,08 | -0,03 | ROZBIEŻNOŚĆ (+0,08 / -0,03) | dźwięk rusza +0,08 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-42 | E01-P3-025 | `E01-P3-025.mp3` | 0,10–1,75 (1,65) | 1,80 | 3,00–4,80 (1,80) | 7 | +0,10 | -0,05 | ROZBIEŻNOŚĆ (+0,10 / -0,05) | dźwięk rusza +0,10 s względem otwarcia ust; mowa kończy się -0,05 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ11-09 | E01-P3-003 | `092_1795800193_u4glfqDuN9gkcoGVnWwf.mp3` | 0,05–4,72 (4,67) | 4,77 | 1,00–1,70 (0,70) | 4 | +0,05 | +4,02 | BRAK AUDIO (zły plik/głos) | plik 092 = Natalia (Karolina), kilka kwestii |

### Scena 11 (dawna 7, UJ12, `KARTY_UJEC_scena7.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ12-02 | E01-S07-001 | `E01-S07-001.mp3` | 0,06–6,76 (6,70) | 6,98 | 1,50–8,48 (6,98) | 11 | +0,06 | -0,22 | ROZBIEŻNOŚĆ (+0,06 / -0,22) | dźwięk rusza +0,06 s względem otwarcia ust; mowa kończy się -0,22 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ12-04/05 | E01-S07-003 | `E01-S07-003.mp3` | 0,10–12,28 (12,18) | 12,42 | 1,50–13,92 (12,42) | 15 | +0,10 | -0,14 | ROZBIEŻNOŚĆ (+0,10 / -0,14) | dźwięk rusza +0,10 s względem otwarcia ust; mowa kończy się -0,14 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ12-07 | E01-S07-004 | `E01-S07-004.mp3` | 0,18–1,57 (1,39) | 1,65 | 1,50–3,15 (1,65) | 5 | +0,18 | -0,08 | ROZBIEŻNOŚĆ (+0,18 / -0,08) | dźwięk rusza +0,18 s względem otwarcia ust; mowa kończy się -0,08 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ12-08 | E01-S07-005 | `E01-S07-005.mp3` | 0,11–5,25 (5,14) | 5,44 | 1,50–6,94 (5,44) | 10 | +0,11 | -0,19 | ROZBIEŻNOŚĆ (+0,11 / -0,19) | dźwięk rusza +0,11 s względem otwarcia ust; mowa kończy się -0,19 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ12-03 | E01-S07-002 | `047_1795782963_8avC1Bq4JCn4e2OZnz3p.mp3` | 0,03–7,74 (7,71) | 7,75 | 1,50–1,90 (0,40) | 4 | +0,03 | +7,34 | BRAK AUDIO (zły plik/głos) | plik 047 = Dąbrowski P1-007 („mechanizmy selekcji”), nie Aga |

### Scena 12 (dawna 9, UJ16, `KARTY_UJEC_scena9.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ16-02 | E01-S09-001 | `E01-S09-001.mp3` | 0,12–3,45 (3,33) | 3,63 | 1,50–5,13 (3,63) | 8 | +0,12 | -0,18 | ROZBIEŻNOŚĆ (+0,12 / -0,18) | dźwięk rusza +0,12 s względem otwarcia ust; mowa kończy się -0,18 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ16-04 | E01-S09-002 | `E01-S09-002.mp3` | 0,11–0,64 (0,53) | 0,91 | 1,50–2,41 (0,91) | 5 | +0,11 | -0,27 | ROZBIEŻNOŚĆ (+0,11 / -0,27) | dźwięk rusza +0,11 s względem otwarcia ust; mowa kończy się -0,27 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ16-05 | E01-S09-003 | `E01-S09-003.mp3` | 0,54–1,10 (0,56) | 1,19 | 1,50–2,69 (1,19) | 5 | +0,54 | -0,09 | ROZBIEŻNOŚĆ (+0,54 / -0,09) | dźwięk rusza +0,54 s względem otwarcia ust; mowa kończy się -0,09 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ16-06 | E01-S09-004 | `E01-S09-004.mp3` | 0,09–1,28 (1,19) | 1,31 | 1,50–2,81 (1,31) | 4 | +0,09 | -0,03 | ROZBIEŻNOŚĆ (+0,09 / -0,03) | dźwięk rusza +0,09 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ16-08 | E01-S09-006 | `E01-S09-006.mp3` | 0,12–3,70 (3,58) | 3,87 | 4,50–8,37 (3,87) | 11 | +0,12 | -0,17 | ROZBIEŻNOŚĆ (+0,12 / -0,17) | dźwięk rusza +0,12 s względem otwarcia ust; mowa kończy się -0,17 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ16-09 | E01-S09-007 | `E01-S09-007.mp3` | 0,09–0,70 (0,61) | 0,91 | 1,50–2,41 (0,91) | 5 | +0,09 | -0,21 | ROZBIEŻNOŚĆ (+0,09 / -0,21) | dźwięk rusza +0,09 s względem otwarcia ust; mowa kończy się -0,21 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ16-10 | E01-S09-008 | `031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3` | 0,12–0,62 (0,50) | 0,72 | 1,50–2,22 (0,72) | 5 | +0,12 | -0,10 | BRAK AUDIO (zły plik/głos) | plik 031 = Maciej (Tomek), nie Karolina |
| UJ16-11 | E01-S09-009 | `E01-S09-009.mp3` | 0,16–0,88 (0,72) | 0,91 | 1,50–2,41 (0,91) | 5 | +0,16 | -0,03 | ROZBIEŻNOŚĆ (+0,16 / -0,03) | dźwięk rusza +0,16 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ16-07 | E01-S09-005 | `076_1795799808_YUblRv8sNgSODdEgEIR6.mp3` | 0,18–2,83 (2,65) | 2,67 | 1,50–3,00 (1,50) | 4 | +0,00 | +1,15 | BRAK AUDIO (zły plik/głos) | plik 076 = Kinga (Aga, S04-011), nie Marta |

### Wstawka T−5 (UJ14, `KARTY_UJEC_wstawka_T5.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ14-02 | E01-W05-001 (cz.1, wariant B) | `E01-W05-001.mp3` | 0,02–5,77 (5,75) | 5,80 | 1,50–7,28 (5,78) | 8 | +0,02 | -0,01 | OK |  |
| UJ14-03 | E01-W05-001 (cz.2, wariant B) | `E01-W05-001.mp3` | 6,35–11,96 (5,61) | 5,71 | 1,00–6,71 (5,71) | 8 | +0,00 | -0,10 | ROZBIEŻNOŚĆ (+0,00 / -0,10) | mowa kończy się -0,10 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |

### Scena 13 (blok P4, UJ15, `KARTY_UJEC_P4.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ15-12 | E01-P4-001 | `E01-P4-001.mp3` | 0,19–0,62 (0,43) | 0,68 | 1,00–2,20 (1,20; ECHO-359, SZACUNEK) | 5 | +0,19 | -0,06 | NIEAKTUALNE: pomiar dotyczy starego pliku „Moje.”; do ponownego pomiaru po nowym nagraniu „To było moje.” | pomiar starego pliku (ECHO-359): dźwięk rusza +0,19 s względem otwarcia ust; mowa kończy się -0,06 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |

### Scena 14 (dawna 10, UJ17, `KARTY_UJEC_scena10.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ17-04 | E01-S10-001 (głos z telefonu) | `E01-S10-001.mp3` | 0,00–1,95 (1,95) | 2,43 | 1,50–3,93 (2,43) | 7 | +0,00 | -0,48 | ROZBIEŻNOŚĆ (+0,00 / -0,48) | mowa kończy się -0,48 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |

### Scena 15 (dawna 11, UJ18, `KARTY_UJEC_scena11.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ18-02 | E01-S11-001 | `E01-S11-001.mp3` | 0,13–1,11 (0,98) | 1,23 | 1,50–2,73 (1,23) | 5 | +0,13 | -0,12 | ROZBIEŻNOŚĆ (+0,13 / -0,12) | dźwięk rusza +0,13 s względem otwarcia ust; mowa kończy się -0,12 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ18-06 | E01-S11-003 | `E01-S11-003.mp3` | 0,01–4,00 (3,99) | 4,05 | 1,50–5,55 (4,05) | 7 | +0,01 | -0,05 | ROZBIEŻNOŚĆ (+0,01 / -0,05) | mowa kończy się -0,05 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ18-07 | E01-S11-004 | `E01-S11-004.mp3` | 0,09–2,58 (2,49) | 2,63 | 1,50–4,13 (2,63) | 6 | +0,09 | -0,05 | ROZBIEŻNOŚĆ (+0,09 / -0,05) | dźwięk rusza +0,09 s względem otwarcia ust; mowa kończy się -0,05 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ18-08 | E01-S11-005 | `E01-S11-005.mp3` | 0,05–1,44 (1,39) | 1,49 | 1,50–2,99 (1,49) | 5 | +0,05 | -0,05 | ROZBIEŻNOŚĆ (+0,05 / -0,05) | dźwięk rusza +0,05 s względem otwarcia ust; mowa kończy się -0,05 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ18-10 | E01-S11-006 | `E01-S11-006.mp3` | 0,04–6,31 (6,27) | 6,43 | 1,50–7,93 (6,43) | 10 | +0,04 | -0,12 | ROZBIEŻNOŚĆ (+0,04 / -0,12) | mowa kończy się -0,12 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ18-03 | E01-S11-002 (cz.1) | `E01-S11-002.mp3` | 0,06–2,98 (2,92) | 3,11 | 1,50–4,49 (2,99) | 6 | +0,06 | -0,01 | ROZBIEŻNOŚĆ (+0,06 / -0,01) | dźwięk rusza +0,06 s względem otwarcia ust |
| UJ18-04/05 | E01-S11-002 (cz.2) | `E01-S11-002.mp3` | 3,24–6,23 (2,99) | 3,15 | 1,50–4,53 (3,03) | 8 | +0,01 | -0,03 | OK |  |

### Scena 16 (dawna 12, UJ19, `KARTY_UJEC_scena12.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ19-03 | E01-S12-001 | `E01-S12-001.mp3` | 0,10–4,08 (3,98) | 4,13 | 1,50–5,63 (4,13) | 9 | +0,10 | -0,05 | ROZBIEŻNOŚĆ (+0,10 / -0,05) | dźwięk rusza +0,10 s względem otwarcia ust; mowa kończy się -0,05 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ19-04 | E01-S12-002 | `E01-S12-002.mp3` | 0,18–1,66 (1,48) | 1,54 | 1,50–3,04 (1,54) | 5 | +0,00 | -0,06 | ROZBIEŻNOŚĆ (+0,00 / -0,06) | mowa kończy się -0,06 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ19-05 | E01-S12-003 | `E01-S12-003.mp3` | 0,03–2,60 (2,57) | 2,61 | 1,50–4,11 (2,61) | 8 | +0,03 | -0,01 | OK |  |
| UJ19-06 | E01-S12-004 | `E01-S12-004.mp3` | 0,20–0,59 (0,39) | 0,47 | 1,50–1,97 (0,47) | 4 | -0,01 | -0,09 | ROZBIEŻNOŚĆ (-0,01 / -0,09) | mowa kończy się -0,09 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ19-07 | E01-S12-005 | `031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3` | 0,12–0,62 (0,50) | 0,72 | 1,50–2,22 (0,72) | 5 | +0,12 | -0,10 | BRAK AUDIO (zły plik/głos) | plik 031 = Maciej (Tomek), nie Paweł |
| UJ19-08 | E01-S12-006 | `E01-S12-006.mp3` | 0,13–1,45 (1,32) | 1,65 | 1,50–3,15 (1,65) | 5 | +0,13 | -0,20 | ROZBIEŻNOŚĆ (+0,13 / -0,20) | dźwięk rusza +0,13 s względem otwarcia ust; mowa kończy się -0,20 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ19-10 | E01-S12-007 | `E01-S12-007.mp3` | 0,03–2,28 (2,25) | 2,69 | 1,50–4,19 (2,69) | 7 | +0,03 | -0,41 | ROZBIEŻNOŚĆ (+0,03 / -0,41) | mowa kończy się -0,41 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ19-11 | E01-S12-008 | `E01-S12-008.mp3` | 0,08–3,60 (3,52) | 3,71 | 1,50–5,21 (3,71) | 8 | +0,08 | -0,11 | ROZBIEŻNOŚĆ (+0,08 / -0,11) | dźwięk rusza +0,08 s względem otwarcia ust; mowa kończy się -0,11 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ19-12 | E01-S12-009 | `E01-S12-009.mp3` | 0,09–1,28 (1,19) | 1,31 | 1,50–2,81 (1,31) | 5 | +0,09 | -0,03 | ROZBIEŻNOŚĆ (+0,09 / -0,03) | dźwięk rusza +0,09 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ19-14 | E01-S12-010 | `E01-S12-010.mp3` | 0,23–0,71 (0,48) | 0,72 | 1,50–2,22 (0,72) | 5 | +0,04 | -0,20 | ROZBIEŻNOŚĆ (+0,04 / -0,20) | mowa kończy się -0,20 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ19-15 | E01-S12-011 | `E01-S12-011.mp3` | 0,21–0,80 (0,59) | 0,62 | 1,50–2,12 (0,62) | 5 | +0,00 | -0,03 | OK |  |
| UJ19-16 | E01-S12-012 | `E01-S12-012.mp3` | 0,27–0,81 (0,54) | 0,88 | 1,50–2,38 (0,88) | 5 | +0,00 | -0,34 | ROZBIEŻNOŚĆ (+0,00 / -0,34) | mowa kończy się -0,34 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ19-17 | E01-S12-013 | `E01-S12-013.mp3` | 0,20–2,28 (2,08) | 2,16 | 1,50–3,66 (2,16) | 6 | +0,01 | -0,07 | ROZBIEŻNOŚĆ (+0,01 / -0,07) | mowa kończy się -0,07 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |

### Wstawka T−1 (UJ21, `KARTY_UJEC_wstawka_T1.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ21-02 | E01-W01-001 | `E01-W01-001.mp3` | 0,01–5,36 (5,35) | 5,41 | 2,50–7,91 (5,41) | 10 | +0,01 | -0,05 | ROZBIEŻNOŚĆ (+0,01 / -0,05) | mowa kończy się -0,05 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |

### Scena 17 (dawna 13, UJ20, `KARTY_UJEC_scena13.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ20-03 | E01-S13-001 | `E01-S13-001.mp3` | 0,35–0,96 (0,61) | 0,67 | 1,50–2,17 (0,67) | 4 | +0,02 | -0,04 | OK |  |
| UJ20-04 | E01-S13-002 | `E01-S13-002.mp3` | 0,14–1,60 (1,46) | 1,65 | 1,50–3,15 (1,65) | 4 | +0,14 | -0,05 | ROZBIEŻNOŚĆ (+0,14 / -0,05) | dźwięk rusza +0,14 s względem otwarcia ust; mowa kończy się -0,05 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ20-07 | E01-S13-003 | `E01-S13-003.mp3` | 0,12–1,84 (1,72) | 1,88 | 1,50–3,38 (1,88) | 6 | +0,12 | -0,04 | ROZBIEŻNOŚĆ (+0,12 / -0,04) | dźwięk rusza +0,12 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ20-08 | E01-S13-004 | `E01-S13-004.mp3` | 0,24–1,06 (0,82) | 1,00 | 1,50–2,50 (1,00) | 4 | +0,01 | -0,17 | ROZBIEŻNOŚĆ (+0,01 / -0,17) | mowa kończy się -0,17 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ20-09 | E01-S13-005 | `E01-S13-005.mp3` | 0,09–3,88 (3,79) | 4,05 | 1,50–5,55 (4,05) | 7 | +0,09 | -0,17 | ROZBIEŻNOŚĆ (+0,09 / -0,17) | dźwięk rusza +0,09 s względem otwarcia ust; mowa kończy się -0,17 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |

### Scena 18 (dawna 14 Zero Day, UJ22, `KARTY_UJEC_scena14.md`)

| Ujęcie | Kwestia | Plik audio | Mowa w pliku −35 dB | −40 dB | Okno w karcie | Klip (s) | Δ start | Δ koniec | Status | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| UJ22-15 | E01-S14-002 | `E01-S14-002.mp3` | 0,06–1,48 (1,42) | 1,51 | 2,00–3,51 (1,51) | 5 | +0,06 | -0,03 | ROZBIEŻNOŚĆ (+0,06 / -0,03) | dźwięk rusza +0,06 s względem otwarcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |
| UJ22-09 | E01-S14-001 | `E01-S14-001.mp3` | 0,08–9,64 (9,56) | 9,71 | 4,00–13,71 (9,71) | 18 | +0,08 | -0,07 | ROZBIEŻNOŚĆ (+0,08 / -0,07) | dźwięk rusza +0,08 s względem otwarcia ust; mowa kończy się -0,07 s względem zamknięcia ust; karta = pomiar −40 dB; różnica to cichy wdech/wybrzmienie między −40 a −35 dB |

### Scena 19 (dawna 15) — bez kwestii

Brak kwestii mówionych — nic do sprawdzenia (okna ust „brak” w każdej karcie).

## 5. Wycena nagrania pozostałych pozycji (bez sceny 6)

Stawki z polecenia: wideo **0,0675 USD/s** (Seedance 2.5 Flash 480p) **+10% na ponowienia**; klatka startowa **0,04 USD**. Klatki: 1 startowa na każde generowane ujęcie + 1 końcowa dla ujęć „TRYB KLATEK” (jak w scenie 6); istniejące klatki odjęte (T−10 ma 4 gotowe: `media/wstawkaT10/klatki/`). Długości = suma długości generowanych z kart (`— N s` w nagłówku ujęcia); ujęcia „MONTAŻ, bez Seedance/generowania” pominięte. Scena 3 — wariant pełny z `ANALIZA_pelna_sala_scena3.md` (11 ujęć, 70 s, 12 klatek), ale z poprawką długości S2-B i S2-J do 7 s (+2 s, sek. 3). Muzyka: przelicznik z `MUZYKA_E01_opis_scen.md` sek. 6.1 — ok. 13,8 kredytu/s, 11 521 kr ≈ 2,03 USD.

| Pozycja | Ujęć gen. | Σ klipów (s) | Wideo +10% (USD) | Klatki (szt.) | Klatki (USD) | Razem wideo+klatki (USD) | Muzyka: biblioteka (ECHO-179) | Muzyka: kredyty, gdyby generować |
|---|---|---|---|---|---|---|---|---|
| 3 | 11 | 72 | 5,35 | 12 | 0,48 | **5,83** | jest: `E01_M_scena03_TM01_poranek_PSE_v1` (66 s), już w filmie | 0 |
| T−10 | 4 | 31 | 2,30 | 0 | 0,00 | **2,30** | jest: dżingiel `E01_M_wstawkaT10_dzingiel_TV_v1` (4 s); poza nim bez muzyki | 0 |
| 7 | 29 | 172 | 12,77 | 35 | 1,40 | **14,17** | jest: `E01_M_scena07_TM02w2_przeszlosc_v2` (60 s, a-moll) | 0 |
| 8 | 16 | 98 | 7,28 | 19 | 0,76 | **8,04** | brak pliku sceny; z biblioteki pasuje TM-01 PSE (`…scena06_TM01_popoludnie_telefon_v1_CS05`, 77 s lub `…scena03_TM01_poranek_PSE_v1`) — ECHO-179: najpierw ten | do ok. 1350 kr (≈ 0,24 USD), tylko jeśli nic z biblioteki nie pasuje |
| 9 | 12 | 61 | 4,53 | 13 | 0,52 | **5,05** | brak; kandydat z biblioteki: TM-03 faktura (`…scena01_TM03_BSL4_v1_CS04`, 48 s, Oslo) | do ok. 840 kr (≈ 0,15 USD), tylko jeśli nic z biblioteki nie pasuje |
| T−7 | 7 | 38 | 2,82 | 7 | 0,28 | **3,10** | jest: dżingle `…wstawkaT7_dzingiel_TV_v1` + `…wstawkaT10_…` (po 4 s) | 0 |
| 10 | 45 | 255 | 18,93 | 47 | 1,88 | **20,81** | jest: `E01_M_scena10_TM02w3_przeszlosc_v1` (40 s) | 0 |
| 11 | 12 | 79 | 5,87 | 13 | 0,52 | **6,39** | brak; kandydat: TM-03 smyczki (`…scena16_TM03_smyczki_OIT_v1`, 72 s) | do ok. 1090 kr (≈ 0,19 USD), tylko jeśli nic z biblioteki nie pasuje |
| 12 | 14 | 73 | 5,42 | 14 | 0,56 | **5,98** | brak; kandydat: TM-01 lub TM-03 z biblioteki (scena domowa, TV diegetyczny) | do ok. 1010 kr (≈ 0,18 USD), tylko jeśli nic z biblioteki nie pasuje |
| T−5 | 6 | 44 | 3,27 | 6 | 0,24 | **3,51** | wg opisu muzyki: bez muzyki („bez jingle”); ECHO-174 do potwierdzenia | do ok. 610 kr (≈ 0,11 USD), tylko jeśli nic z biblioteki nie pasuje |
| 13 | 13 | 63 | 4,68 | 14 | 0,56 | **5,24** | jest: `E01_M_scena13_TM02w4_przeszlosc_v1` (35 s) | 0 |
| 14 | 12 | 56 | 4,16 | 13 | 0,52 | **4,68** | scenariusz „Cisza. Bez muzyki.”; po ECHO-174 do decyzji; kandydat TM-03 | do ok. 770 kr (≈ 0,14 USD), tylko jeśli nic z biblioteki nie pasuje |
| 15 | 14 | 82 | 6,09 | 16 | 0,64 | **6,73** | brak; kandydat TM-01 PSE z biblioteki | do ok. 1130 kr (≈ 0,20 USD), tylko jeśli nic z biblioteki nie pasuje |
| 16 | 19 | 102 | 7,57 | 19 | 0,76 | **8,33** | jest: `E01_M_scena16_TM03_smyczki_OIT_v1` (72 s, pętla plateau) | 0 |
| T−1 | 3 | 21 | 1,56 | 3 | 0,12 | **1,68** | wg opisu: bez muzyki; ECHO-174 do potwierdzenia | do ok. 290 kr (≈ 0,05 USD), tylko jeśli nic z biblioteki nie pasuje |
| 17 | 11 | 53 | 3,94 | 13 | 0,52 | **4,46** | brak; kandydat TM-03 smyczki OIT (ten sam szpital) | do ok. 730 kr (≈ 0,13 USD), tylko jeśli nic z biblioteki nie pasuje |
| 18 | 15 | 98 | 7,28 | 15 | 0,60 | **7,88** | jest: `E01_M_scena18_TM03_zero_day_v1` (55 s) | 0 |
| 19 | 7 | 69 | 5,12 | 8 | 0,32 | **5,44** | scenariusz „bez muzyki”; do rozstrzygnięcia (ECHO-174) | do ok. 950 kr (≈ 0,17 USD), tylko jeśli nic z biblioteki nie pasuje |
| **Razem E01 bez sceny 3** | | **1395** | **103,58** | **255** | **10,20** | **113,78** | | maks. ok. 8770 kr (≈ 1,55 USD) |
| **Razem E01 ze sceną 3** | | **1467** | **108,92** | **267** | **10,68** | **119,60** | | |

**Najbliższe 3 pozycje w kolejności filmu (po scenie 6): T−10, scena 7, scena 8 — razem ok. 24,51 USD** (T−10 2,30, scena 7 14,17, scena 8 8,04); muzyka 0 kredytów (T−10 i 7 mają gotowe pliki, 8 — TM-01 z biblioteki). Przeróbka sceny 3 (osobna decyzja, wcześniej w filmie): ok. 5,83 USD.

**Ryzyka wyceny:** (1) klatki — w scenie 6 na 14 ujęć wydano ≥ 71 klatek (`S6_koszt_log*.json`, ok. 5 na ujęcie); przy takiej liczbie rund klatki kosztują ok. 5× więcej niż w tabeli (dla całości ok. +40,80 USD). (2) Długości z kart mają zapas; po poprawkach okien z sek. 2–4 kilka klipów może się skrócić o 0,5–1 s — nie doliczam oszczędności. (3) Do kosztu dochodzi 9 kwestii do nagrania w ElevenLabs (ok. 60 znaków — pomijalne) i ewentualne referencje (np. studio z krzesłem T−10 ok. 0,08 USD, mała Aga dla sceny 7 — zablokowana).

## 6. Wniosek dla ECHO-180

Na 107 sprawdzonych wierszy kwestii zgodnych w granicy ±40 ms jest tylko 20. 69 rozbieżności to skutek progu: karty liczono z pomiaru −40 dB (wdech przed frazą i ciche wybrzmienie liczone jako mowa), przez co usta otwierają się zwykle 0,05–0,2 s przed dźwiękiem i zamykają do 0,5 s po nim. Poprawka jest mechaniczna i darmowa: w każdej karcie przesunąć początek okna o „Δ start” i skrócić koniec o „Δ koniec” z sek. 4 (albo przyjąć próg −40 dB jako obowiązujący — decyzja właściciela). Do poprawy przed generowaniem obowiązkowo: 9 kwestii z cudzym głosem (sek. 3, nagrać), niespójność karta/oś audio wstawki T−10, długości S2-B i S2-J sceny 3. Żadna kwestia nie wychodzi poza swój klip poza S2-B i S2-J.
