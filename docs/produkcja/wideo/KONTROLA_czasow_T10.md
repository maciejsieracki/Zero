# Wstawka T−10 — kontrola czasów dialogu względem audio (ETAP 0, ECHO-180)

Temat: ZERO-E01-T10-WIDEO-010 (ECHO-187). Data: 2026-12-07. Koszt pomiaru: 0 (lokalny ffmpeg, RMS 10 ms, próg −35 dBFS,
przerwy < 0,15 s scalane). Zasada: prawdą jest audio; rozbieżność > 40 ms = poprawka przed generowaniem.

## 1. Pomiar fraz w pliku głosu

Plik: `media/elevenlabs_historia/104_1796462217_PQw4j7YWyRPYDj4mf6uC.mp3` (17,20 s; głos prezenterki użyty w
`media/wstawkaT10/montaz/T10_audio.mp3`, `zloz_audio_T10.py`, „Wu Ha O”).

| Fraza | Tekst | Plik od–do (s) | Długość (s) |
|---|---|---|---|
| F1 | Światowa Organizacja Zdrowia zwołała dziś nadzwyczajne posiedzenie w Genewie. | 0,06–4,31 | 4,25 |
| F2 | Temat: | 4,85–5,09 (−40 dB: 5,24) | 0,24 (0,39) |
| F3 | niezidentyfikowane zachorowania wśród mężczyzn w Niemczech, Francji | 5,94–9,28 | 3,34 |
| F4 | i Skandynawii. | 9,53–10,79 | 1,26 |
| F5 | Rzecznik WHO zapewnił, że sytuacja jest monitorowana i nie ma podstaw do niepokoju. | 11,41–16,95 | 5,54 |

Pauzy: 4,31–4,85 (0,54), 5,09–5,94 (0,85, „pauza po Temat:”), 9,28–9,53 (0,25), 10,79–11,41 (0,62 — wdech ok.
11,0–11,3 s jest poniżej −35 dB w tym pomiarze; audyt podawał koniec części 1 na 11,20 s).

## 2. Porównanie z kartą i osią audio

| Ujęcie | Karta `KARTY_UJEC_wstawka_T10.md` (wariant B) | Oś `T10_audio.mp3` | Zmierzone (mowa w ujęciu) | Różnica vs karta |
|---|---|---|---|---|
| UJ6-01 | 4 s, bez mowy | 0–4 | — | 0 |
| UJ6-02 | 12 s, usta 1,00–11,86 | 4–16, mowa od 0,44 | 0,44–11,17 (F1–F4) | start −560 ms, koniec −690 ms → **[E0]** |
| UJ6-03 | 9 s, usta 1,00–6,68 | 16–23, mowa od 0,47 | 0,47–6,01 (F5, 5,54 s) | start −530 ms, długość −140 ms → **[E0]** |
| UJ6-04 | 5 s, bez mowy | 23–28 | — | 0 |

Wniosek: karta (głos z pliku 086, mowa od 1,0 s) nie zgadza się z audio (plik 104) o > 40 ms w obu ujęciach z mową —
obowiązują czasy z audio. Znaczniki [E0] wpisane w `docs/produkcja/ujecia/UJ06_wstawka_t10.md` (sek. 3A i 4.3; allowlista
tematu nie obejmuje `KARTY_UJEC_wstawka_T10.md` — tam wariant B zostaje nieaktualny, do poprawy przy okazji).

## 3. Długości klipów i koszt (przed generowaniem)

| Ujęcie | Klip (s) | Okno mowy w prompcie (s klipu) | Szacunek (USD) |
|---|---|---|---|
| UJ6-01 | 4 | — | 0,28 |
| UJ6-02 | 12 | 0,50–11,25 (F1 0,50–4,75; F2 5,29–5,68; F3 6,38–9,72; F4 9,97–11,25) | 0,84 |
| UJ6-03 | 8 | 1,00–6,55 (zapas 0,5 s, wycinek w montażu) | 0,56 |
| UJ6-04 | 5 | — | 0,35 |
| **Razem** | **29 s** | | **2,04 (limit 2,30)** |

Wariant karty B (4/12/9/5 = 30 s, 2,11 USD) odrzucony: zostawiał tylko 0,19 USD na ewentualne ponowienie.

## 4. Oś po montażu (v1, po pomiarze ust w klipach)

Faktyczny koszt 4 klipów: **1,9615 USD**. Ruch ust w UJ6-03 (0,79–5,67 s = 4,88 s) okazał się krótszy od F5 (5,54 s),
więc obraz UJ6-03 zwolniono ×1,135 (dźwięk bez zmian). Frazy przesunięte wyłącznie w ciszy (`zloz_T10_v1.py`):

| Ujęcie | Wstawka (s) | Mowa (s wstawki) |
|---|---|---|
| UJ6-01 | 0–4 | — (dżingiel TV 0–4,0) |
| UJ6-02 | 4–16 | F1 4,51–8,76; F2 9,71–10,10; F3 10,72–14,06; F4 14,18–15,44 |
| UJ6-03 | 16–23,5 | F5 16,50–22,04 |
| UJ6-04 | 23,5–28,5 | — (szelest kartki 23,95) |
| **Razem** | **28,5 s** | |
