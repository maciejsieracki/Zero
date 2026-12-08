# E01 — pełne audio sceny 7, runda 5 (v5)

Data: 2026-12-08. Rola: Operator. Podstawa: ECHO-212 (głos małej Agi = wariant A „Mithi”, zastępuje ECHO-211).
Wynik: `media/audio_scen/E01/E01_SCENA07_audio_v5.flac` / `.mp3` oraz stemy, `os_v5.json` i `pomiar_v5.json`.
Pliki v4 bez zmian. Sc. 8 bez zmian (obowiązuje v3).

## Zmiany względem v4

| Kwestia | Plik | Głos | STT | F0 śr./med. [Hz] | Ostatnie 10 ms |
|---|---|---|---|---|---|
| P2-015 | `E01-P2-015_v2.mp3` (wybór właściciela) | Mithi, MIl0Flub6Sc9KSkX2A42 | „Mama! Papa powiedział, że możemy jutro do parku!” | 393 / 397 | −80,9 dBFS |
| P2-017 | `E01-P2-017_v7.mp3` (nowe) | Mithi | „Papa! Jutro park?” | 354 / 336 | −83,5 dBFS |

- P2-017 nagrałem z tym samym tekstem i znacznikami co v4: `[excited, drawn-out] Pappaaaaa. Jutro park?` (eleven_v4,
  pl, stability 0,5, similarity 0,75, bez previous/next). Były dwie próby: v7 i v8. Obie mają STT „Papa! Jutro park?”
  i końcówkę −83 dBFS. Wybrałem v7, bo ma wyższe F0 i jest krótsza.
- **Nazwa pliku:** zlecenie mówiło o `E01-P2-017_v5.mp3`, ale v5 i v6 zostały już nagrane głosem Piku (ECHO-211),
  zanim przyszła zmiana ECHO-212. Oba pliki zostały w repo, ale nie są użyte. Piku v5: STT „Papa.”. Piku v6: końcówka
  −35,4 dBFS, czyli wadliwa.
- Okna czasowe: P2-015 kończy się na 5,15 s klipu UJ8-25 (klip ma 5,17 s), P2-017 na 4,12 s klipu UJ8-27 (5,0 s).
  Oś się nie zmieniła. Przerwa P2-015→016 wynosi 0,40 s.

## Pomiar (stereo, metody jak runda 4)

| Warunek | Wynik |
|---|---|
| Mowa: gotowy plik / bez muzyki; kontrola sc. 5 | −20,7 / −20,5 LUFS; −20,56 |
| Kwestie P2-015, P2-017 | −20,5 LUFS; TP −9,0 / −5,3 dBTP |
| Muzyka przed / pod / po [dB wzgl. pliku] | −18,8 / −23,3 / −18,8 (R² = 1,0) |
| Muzyka do ostatniej sekundy (okna 3 s) | min −42,3 LUFS, ostatnie okno −36,7 (próg −60) |
| TP flac / mp3 | −1,3 / −1,5 dBTP |
| Pary dialogowe | ≤ 0,93 s (010→011 = 2,90 s: akcja) |
| Różnica v5 − v4 poza P2-015 i P2-017 | −240 dBFS (bitowo identyczne); długość ta sama |
| P2-009, P2-011, muzyka | jak v4 (bez zmian) |

Wszystkie kryteria w `E01_SCENA07_pomiar_v5.json` mają wartość PRAWDA.

## Kredyty

Licznik konta: 52 935 → 53 015 = **80 kredytów** (4 nagrania, z tego 2 nieużyte, i 4 STT). Rundy 3–5 razem: 349 z 3000.
