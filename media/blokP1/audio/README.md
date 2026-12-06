# Blok P1 — pełne audio (przygotowane przed wideo, ECHO-114)

`P1_audio_calosc.mp3` / `.wav` — 134 s, 19 ujęć z `docs/produkcja/wideo/KARTY_UJEC_P1.md` po kolei (UJ3-01 … UJ3-20).
Mapa czasów (ujęcia, kwestie, efekty): `P1_audio_calosc.json`. Skrypt: `zloz_audio_P1.py` (uruchamiać z katalogu repozytorium).

- **Kwestie** E01-P1-001…013 (nagrania właściciela z historii ElevenLabs; 004 i 007 przycięte — ECHO-110/111): każda zaczyna się dokładnie na początku okna ust z karty. Wszystkie mieszczą się w swoich ujęciach, bez nakładania.
- **Tła** z projektu ElevenLabs właściciela: korytarz uczelni (UJ3-01…09, ×0,6), gabinet (UJ3-10…20, ×0,35); filtr `highpass=120` (bez buczenia).
- **Efekty:** drzwi, papiery, krzesło — z biblioteki sceny 2. **Syntetyczne (ffmpeg, do zastąpienia lepszymi, jeśli właściciel zechce):** puknięcia ×3, kubek, plecak o podłogę, notatnik, długopis (`efekty_syntetyczne/`).
- Czasy efektów są z kart; po wygenerowaniu wideo przestawić je na zmierzone klatki (tak jak w scenach 2–4).

| Ujęcie | Start w P1 [s] | Kwestia (początek mowy) |
|---|---|---|
| UJ3-01 | 0 | — |
| UJ3-02 | 4 | Vera „Przepraszam… gabinet profesora Dąbrowskiego?” 6,00 |
| UJ3-03 | 13 | Studentka „Drugie piętro, w lewo, ostatnie drzwi.” 14,50 |
| UJ3-04 | 19 | Vera „Dziękuję bardzo.” 20,50 (nagrane od nowa, neutralnie — ECHO-115) |
| UJ3-05 | 26 | puka 29,6 / 29,9 / 30,2 |
| UJ3-06/07 | 31 | Dąbrowski „Vera Strand?” 35,00 |
| UJ3-08 | 41 | Vera „Tak. Przyjechałam na — stypendium…” 42,50 |
| UJ3-09 | 53 | Dąbrowski „Doktorem. Jeszcze nie profesorem. Wejdź.” 55,00 |
| UJ3-10 | 60 | drzwi zamknięte 62,4, kubek 63,3 |
| UJ3-11 | 66 | Dąbrowski „Czytałem propozycję. Ciekawe podejście.” 68,50 |
| UJ3-12 | 74 | Vera „Dziękuję.” 75,50 |
| UJ3-13 | 79 | Dąbrowski „Mówię «ciekawe»…” 80,50 |
| UJ3-14 | 91 | Vera „Rozumiem.” 92,50 |
| UJ3-15 | 97 | Dąbrowski „Po polsku mówisz dobrze…” 99,00 |
| UJ3-16 | 104 | Vera „Uczyłam się rok przed przyjazdem…” 105,50 (nagrane od nowa, skromnie — ECHO-116) |
| UJ3-17 | 113 | — |
| UJ3-18 | 117 | Dąbrowski „W takim razie — zaczynamy.” 118,50 |
| UJ3-19 | 123 | plecak, krzesło, notatnik |
| UJ3-20 | 129 | kartki, długopis |
