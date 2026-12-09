# OCENA AUDIO-sc10-v4-ECHO231, runda 2

Evaluator, 2026-12-09, commit operatora 408f596. Pomiary własne na v4.flac: silencedetect −35 i −40 dB, d = 0,2; numpy (ramki 5 i 10 ms). Skryptu operatora nie uruchamiałem.

| # | Punkt | Wynik |
|---|---|---|
| 1 | P3-013 (UJ11-23) | Mój pomiar: silence_start −40 dB = 107,905 s. Okno 107,080–107,905 w osi sceny, 0,997–1,822 w klipie. Zgodne z tabelą. **OK** |
| 2 | 24 pozostałe okna | Końce: 24 z 24 zgodne co do ms. Starty: 21 w ±0,02 s. Trzy różnice wynikają z definicji startu, nie z błędu. P3-010: 0,054 s; przy 83,025 s jest pojedynczy trzask 5 ms (−39 dBFS), potem 55 ms poniżej −50 dBFS, mowa od 83,085 s. To nie otwarcie ust, start 83,080 jest poprawny. P3-003: 0,021 s, P3-019: 0,024 s; to narastanie poniżej −40 dB RMS. Starty z tabeli leżą między moim startem ze szczytów (silencedetect) a moim startem z RMS 3 × 10 ms. Różnica wynosi pół klatki. **OK** |
| 3 | Ograniczenie „przed następną kwestią” | W v4 nie ma pary z przerwą < 0,2 s. Najkrótsza to przerwanie 010→011: 0,208 s przy −40 dB i 0,260 s przy −35 dB, a silencedetect ją wykrywa. Mój pomiar nie stosuje tego ograniczenia, a daje te same 25 końców, więc ograniczenie niczego nie skróciło. Przy przyszłej przerwie < 0,2 s ograniczenie może skrócić okno najwyżej do startu następnej kwestii, czyli o mniej niż 0,2 s. Bez ograniczenia skrypt wziąłby ciszę po następnej kwestii, co byłoby gorsze. **OK** |
| 4 | Audio | sha256 FLAC f32533f1…3ffa, MP3 cc8ff4e0…12ac. Identyczne z 0a268ab. **OK** |
| 5 | Allowlista i sekrety | Zmienione 2 pliki tematu: OKNA_UST_sc10_v4.md i zloz_dialog_sc10_v4.py. Karty i audio nietknięte. W diffie nie ma klucza ani tokenu. **OK** |

## Werdykt: **PASS**

Poprawka z rundy 1 została wykonana. Okna ust sc. 10 v4 zgadzają się z sygnałem. Aktualizacja kart UJ11-23, -30 i -38 należy do osobnego tematu.
