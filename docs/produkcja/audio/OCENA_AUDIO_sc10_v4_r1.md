# OCENA AUDIO-sc10-v4-ECHO231, runda 1

Evaluator, 2026-12-09, commit 0a268ab. Mierzyłem sam: ebur128, silencedetect (−35 i −40 dB, d = 0,2), numpy na PCM.

| # | Punkt | Wynik |
|---|---|---|
| 1 | LUFS/TP | FLAC: −20,5 LUFS, −3,8 dBTP. MP3: −20,8 LUFS, −4,1 dBTP (±1 LU; v3 MP3 też −20,8). Szczyt pliku pochodzi z P3-015, więc limitera nie ma. **OK** |
| 2 | Przerwy | 014→015: 0,59/0,66 s. 015→016: 0,62/0,66. 021→022: 0,68/0,72. 022→023: 0,68/0,70. Wszystkie pary ≤ 0,72 s, w MP3 też. **OK** |
| 3 | v4 a v3 | Bit w bit: 0–137,065 s (przesunięcie 0); 137,845–168,930 s (+0,125 s); od 169,679 s do końca (+22 000 próbek). Usunięte odcinki v3 to cisza cyfrowa. **OK** |
| 4 | Pauzy | W scenariuszu nie ma pauzy po „Tak.” ani po „Co?”. Pauzy „(po chwili)” (4,58 s) i „milczy” (2,27 s) nietknięte. **OK.** Karta (out, okna) do aktualizacji w osobnym temacie. |
| 5 | Okna nowych | P3-015: w klipie 0,996–1,546 (plik: 0,995–1,546). P3-022: 0,979–1,393 (plik: 0,970–1,393, różnica < 1 klatki). Oddechu brak. **OK** |
| 5a | Okno P3-013 | **BŁĄD.** silencedetect −40 daje koniec 107,905 s, plik podaje 107,810 s. Skrypt (`cand` e−0,02…e+0,05) przeszedł na koniec ramek. W klipie powinno być 1,822, w pliku jest 1,727. Pozostałe końce zgadzają się. |
| 6 | Przesunięcia | UJ11-31…38: −0,125 s. UJ11-39…44: −0,4583 s. Out UJ11-30: 1,875, UJ11-38: 1,7917. **OK** |
| 7 | Styki | Wejścia i wyjścia ok. 1e-6. Zanik na −58…−69 dBFS (P3-015) i −94 dBFS (P3-022), mowa nieucięta. Skok 0,26 to wybuch „T”, jest też w źródle. **OK** |
| 8 | Treść | „Tak.”: zwarcie, „k”, 0,55 s. „Co?”: afrykata, rosnąca samogłoska, 0,41 s. Obwiednia zgodna z tekstem. **OK (bez odsłuchu)** |
| 9 | Allowlista | Wszystkie 15 plików nowe. v3 i karty nietknięte. `KEY = 'proxy-injected'`, w logu nie ma klucza. **OK** |
| 10 | Koszt | 75 z 150 kredytów. **OK** |

## Werdykt: **FAIL**

Audio v4 spełnia normy. Plik okien ma jeden wiersz niezgodny z metodą.

**Poprawka (bez kosztów, audio bez zmian):**

1. W `OKNA_UST_sc10_v4.md` wiersz UJ11-23: koniec −40 = **107,905**, okno **107,080–107,905**, w klipie **0,997–1,822**.
2. W `sygnal_okna` brać pierwszy `silence_start` ≥ e−0,02, bez górnej granicy.
