# AUDIO-W05-001 — nagranie E01-W05-001 (wstawka T−5, „bardzo wysoka”)

Data: 2026-12-09. Rola: Operator audio. Podstawa: ECHO-202, ECHO-204 (brakujące audio bez pytania, limit 3000 kredytów na sesję), ECHO-189 (skróty fonetycznie).

## Dlaczego nowe nagranie

Stary plik `media/elevenlabs_nowe/E01/E01-W05-001.mp3` ma „…jest **bliska stuprocentowej**.” (spec ECHO-104, `media/elevenlabs_nowe/spec_tts_E01_brakujace.json`). Scenariusz po ECHO-111 7A (`scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`, wstawka T−5, kwestia EPIDEMIOLOG) ma „…jest **bardzo wysoka**.”. Brak nowego pliku zgłaszają `ANALIZA_gotowosci_scena12_i_T5.md` i `KARTY_UJEC_wstawka_T5.md` (A0.2, sek. 8). Stary plik zostaje bez zmian.

## Parametry

- Głos: EPIDEMIOLOG, Aleksandra AGK - Calm & Warm, `aAY9hMI6VU335JUszdRs` (ten sam co stary plik wg spec ECHO-104; karta T−5 A0.2).
- `POST /v1/text-to-speech/{voice_id}?output_format=mp3_44100_128`, `eleven_v4`, `language_code: pl`, stability 0.5, similarity_boost 0.75, bez previous_text/next_text.
- Tekst wysłany: `[tired, direct, plain, no cushioning, broadcast] Śmiertelność u mężczyzn -- we wszystkich udokumentowanych przypadkach -- jest bardzo wysoka. Wirus rozpoznaje sekwencję chromosomu igrek. Nie mamy leczenia przyczynowego. Pracujemy.` („Y” → „igrek”, WY-02 / ECHO-189).

## Podejścia (2 z 3 dozwolonych)

| Próba | Długość | STT (scribe_v1, pol) słowo po słowie | Mowa −35 dB | Ostatnie 10 ms | Pauza po zdaniu 1 |
|---|---|---|---|---|---|
| 1 | 11,23 s | 20/20 zgodne | 0,02–11,02 | −83,3 dBFS | 5,23–5,58 (0,36 s) |
| **2 (wybrana)** | 11,39 s | 20/20 zgodne | 0,06–11,09 | −83,7 dBFS | 5,27–5,80 (0,53 s) |

STT próby 2: „Śmiertelność u mężczyzn we wszystkich udokumentowanych przypadkach jest bardzo wysoka. Wirus rozpoznaje sekwencję chromosomu Y. Nie mamy leczenia przyczynowego. Pracujemy.” Porównanie znormalizowanych słów (małe litery, bez interpunkcji) z tekstem scenariusza: 20 = 20, identyczne. „Y” w STT = wymowa „igrek”.

Wybór próby 2: dłuższa pauza po zdaniu 1, czyli wygodne miejsce cięcia UJ14-02 → UJ14-03 (wariant B), i dłuższa cisza końcowa (0,27 s).

## Plik obowiązujący

`media/elevenlabs_nowe/E01/E01-W05-001_v2.mp3`: mp3 44,1 kHz mono 128 kb/s, 11,39 s, 182 691 B, SHA-256 `5b933decb83da7832d845cdcd043597d4baec7ad596abeb8f7400ae652752724`.

Okno mowy (silencedetect −35 dB; potwierdzone ramkami 10 ms): **0,06–11,09 s**. Pauzy ≥ 0,2 s: 5,27–5,80 (koniec zdania 1, „wysoka.”), 8,25–8,65 („igrek.”), 10,20–10,61 („przyczynowego.”); cisza końcowa 11,09–11,39. Ogon: ostatnie 10 ms −83,7 dBFS, zanik naturalny (maks. spadek 8,7 dB na ramkę).

Okna UJ14-02/03 w kartach liczone są ze starego pliku i trzeba je przeliczyć z tego pliku. Kart i briefów nie zmieniałem, bo trwa ich ocena.

## Koszt

TTS 2 × 101 kredytów (nagłówek; licznik konta +202), STT 2 × 3. Razem **208 kredytów** z limitu 3000. Request-id TTS: `rgqJxbABnPQACeTLOPvJ`, `l0bK7YB0PdTfTKqJ8SL5`. Próby robocze i log zostały w scratchpadzie sesji, poza repo.
