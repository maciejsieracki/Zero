# FC AUDIO-sc10-v4-ECHO231

Final Control, 2026-12-09. Rundy: r1 0a268ab (FAIL), r2 408f596 (PASS, dfffb30). Pomiary własne na v4.flac (sha256 f32533f1…3ffa, ten sam od r1).

| # | Punkt | Wynik |
|---|---|---|
| 1 | GOAL i ID | Oba commity operatora i obie oceny noszą ID AUDIO-sc10-v4-ECHO231 i wyzwalacz ECHO-231. GOAL bez zmian, r2 poprawia tylko okno. **OK** |
| 2 | Artefakty | ebur128 FLAC: **−20,5 LUFS, TP −3,8 dBTP**. MP3: −20,8 / −4,1. Limitera nie ma (szczyt 2,8 dB poniżej −1). silencedetect −40, d=0,2: P3-013 cisza kończy się 107,087, a zaczyna **107,905**. Okno 107,080–107,905 zgodne z tabelą. **OK** |
| 3 | Trzy starty | P3-003 wychodzi 50,360 (Δ0,021), a P3-019 152,596 (Δ0,024). P3-010: silence_end 83,0265. Przy 83,025 jest jeden impuls 5 ms (szczyt −37, RMS −51 dBFS). Skok próbek wynosi 0,0055, więc to nie jest cyfrowa nieciągłość. Potem 55 ms szumu (RMS −54…−62) i mowa od 83,085. Ten odcinek jest **bit w bit taki sam w przyjętym v3**, a v4 go nie zmienia. To odgłos ust z nagrania TTS, ok. 17 dB pod mową. Metoda (≥3 ramki > −40 dB) go nie łapie. Start 83,080 jest zgodny z metodą, a 0,054 s to 1,3 klatki. Uwaga nie ukrywa błędu. Przy odsłuchu na słuchawkach impuls może być ledwo słyszalny jako mlaśnięcie, nie trzask. Nie ma tu defektu tematu. **OK** |
| 4 | Rundy | 2/3. **OK** |
| 5 | Allowlista | r1: 15 nowych plików (audio v4, próby i _v2, skrypt, json, log, okna). r2: okna i skrypt. v1–v3 nienadpisane. Commity tematu nie dotykają kart (zmiany kart pochodzą z innych tematów). `KEY = 'proxy-injected'`, kluczy nie ma. **OK** |
| 6 | Koszt | Log: licznik 53402 → 53477, czyli **75/150**. Koszt TTS na wywołanie ma wpis 0, a suma pochodzi z licznika konta. Uwaga dla logów, bez wpływu na werdykt. **OK** |

## Werdykt: **PRZYJĘTA**

Ścieżka sc. 10 v4 spełnia normy. Okna ust zgadzają się z sygnałem. Aktualizacja kart UJ11-23, -30 i -38 należy do osobnego tematu.
