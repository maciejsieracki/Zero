# E01 — pełne audio sceny 7, runda 6 (v6)

Data: 2026-12-08. Rola: Operator. Podstawa: ocena `OCENA_AUDIO_sc7_sc8_r3_r4.md`, uwaga 2. Muzyka w laboratorium
w 92–95,9 s miała poniżej −60 LUFS, co narusza ECHO-206. Wynik: `media/audio_scen/E01/E01_SCENA07_audio_v6.flac` /
`.mp3` oraz stemy, `os_v6.json` i `pomiar_v6.json`. Pliki v4 i v5 bez zmian.

## Zmiana

Muzyka kuchni wchodzi 4,0 s przed cięciem, czyli od 91,917 s, z wejściem liniowym 1,0 s. Gra pod wybrzmieniem
ostatniej nuty laboratorium, które jak dotąd kończy się zanikiem 0,5 s na cięciu 95,917 s.

Plik kuchni zaczyna się miękkim niskim A (0–3 s). Cięcie wypada w nim w 4,0 s, w dolinie przed frazą z 4,59 s,
więc motyw zaczyna się tuż po cięciu.

Odcinek kuchni jest teraz dłuższy, więc skok pętli policzyłem na nowo. Pozycje w pliku: 0–31,25 s, potem
8,75–33,38 s. Przenikanie mocy 2 s w scenie ok. 123,2 s. Podobieństwo widma 0,886, różnica RMS 1,1 dB.
Zanik 1 s na końcu sceny jak w v4.

## Pomiar (stereo)

| Warunek | Wynik |
|---|---|
| Muzyka, okna 3 s co 0,5 s w całej scenie (291 okien) | minimum **−46,2 LUFS** w oknie od 87,0 s (próg −60) |
| Okna 92–97 s | od −37,8 do −42,0 LUFS (w v5 min −69) |
| Ostatnie okno | −34,8 LUFS |
| Klik w przejściu | brak. Największy skok ramek 5 ms (16,0 dB przy 92,9 s) to atak nuty w samym pliku kuchni (16,2 dB przy 0,83 s pliku). W v5 w tym oknie: 17,3 dB. |
| Mowa: gotowy plik / bez muzyki; kontrola sc. 5 | −20,6 / −20,5 LUFS; −20,56 |
| Muzyka przed / pod (lab, kuchnia) / po [dB wzgl. pliku] | −18,8 / −23,3 / −23,3 / −18,8 |
| TP flac / mp3 | −1,3 / −1,5 dBTP |
| Różnica v6 − v5 poza oknem 91,92–147,79 s (tylko muzyka) | −240 dBFS (bitowo identyczne); długość ta sama |

Wszystkie kryteria w `pomiar_v6.json` mają wartość PRAWDA. Nowe pliki nie zawierają ścieżek bezwzględnych. Koszt: 0 kredytów.
