# E01 — pełne audio sceny 7, runda 4 (v4)

Data: 2026-12-08. Rola: Operator. Podstawa: ECHO-206 (muzyka na całej długości sceny) i ECHO-209 (mniej „Wiem.”).
Wynik: `media/audio_scen/E01/E01_SCENA07_audio_v4.flac` / `.mp3` oraz stemy, `os_v4.json` i `pomiar_v4.json`.
Sc. 8 bez zmian (obowiązuje v3). Głos Agi bez zmian (Munni, v3); czeka na odsłuch.

## Zmiany

1. **Muzyka kuchni do końca sceny (ECHO-206).** W v3 plik kuchni wybrzmiewał ok. 134,4 s. W v4 jeden odcinek pliku
   powtarza się raz. Pozycje w pliku: 0–31,25 s, potem skok wstecz do 13,75 s i dalej do 34,38 s. Oba punkty skoku leżą
   w dolinach głośności między frazami i mają podobne widmo (współczynnik 0,892, różnica RMS 0,9 dB). Przejście to
   przenikanie mocy 2 s, w scenie ok. 127,2 s. Wyciszenie 1,0 s dopiero na ostatniej sekundzie sceny. Poziomy bez zmian.
   W miejscu skoku muzyka cichnie o ok. 4–6 dB, tak jak w naturalnej pauzie frazy. Braku słyszalnego szwu nie mogę
   sprawdzić uchem, więc to punkt odsłuchu.
2. **P2-009 „Dlatego mówię.”** „Wiem.” wycięte z istniejącego nagrania. Cięcie w 0,88 s pliku, w ciszy między słowami
   (ok. −52 dBFS), z wejściem 20 ms, bez kliku. „Dlatego” startuje w tym samym miejscu okna (1,50 s w UJ8-13).
3. **P2-011 „Będę na ósmą. Dobranoc.”** Nowe nagranie głosem Very (C8ZVSJxcymeT86xT429O, ten sam co P2-008), bez
   previous/next. Dwie próby, obie z poprawnym STT. Wybrana `E01-P2-011_v3.mp3`: ostatnie 10 ms −83,5 dBFS
   (próba v2: −74,4). Kwestia trwa 2,21 s zamiast 1,35 s i mieści się w UJ8-17. Oś się nie zmieniła.
   **Uwaga:** koniec „Dobranoc” (83,46–83,60 s) nakłada się na początek dźwięku krzesła „Vera wstaje” (−36…−43 dBFS).
   Akcji nie przesuwałem.

## Pomiar (stereo)

| Warunek | Wynik |
|---|---|
| Muzyka w oknach 3 s od 95,917 s do ostatniej sekundy | min −42,3 LUFS (próg −60); ostatnie okno −36,7 |
| STT P2-009 (fragment z gotowego stemu) | „Dlatego mówię.” |
| STT P2-011 | „Będę na ósmą. Dobranoc.” |
| Mowa: gotowy plik / bez muzyki; kontrola sc. 5 | −20,73 / −20,52 LUFS; −20,56 |
| Kwestie | −20,5 ±0,0 LU |
| Muzyka przed / pod (lab, kuchnia) / po [dB wzgl. pliku] | −18,8 / −23,3 / −18,8 (R² = 1,0) |
| TP flac / mp3 | −1,3 / −1,5 dBTP |
| Przerwa P2-008→009 | 0,81 s; pozostałe pary ≤ 0,93 s |
| Różnica v4 − v3 poza zmianami (P2-009, P2-011, muzyka od 126,2 s) | −240 dBFS; długość ta sama |

Teksty P2-009 i P2-011 nie są jeszcze w scenariuszu (zmiana wg ECHO-209). Pomiar przyjmuje je jako wyjątek
`TEKSTY_ECHO209`. Scenariusz wymaga aktualizacji poza tą rundą.

## Kredyty

Licznik konta: 52 886 → 52 935 = **49 kredytów** (2 nagrania, 3 STT). Razem rundy 3 i 4: 269.
