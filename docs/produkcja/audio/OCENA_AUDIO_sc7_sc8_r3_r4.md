# OCENA AUDIO sc. 7–8, rundy 3–5 (796d4fb, a83c180, a1c6bf0)

Evaluator (AutoBot), 2026-12-08. Pomiary własnym kodem (BS.1770 w numpy/scipy, ffmpeg do dekodowania). Skryptów Operatora nie uruchamiano.
Oceniane: **sc. 7 v5** (z tym, co dziedziczy po v4) i **sc. 8 v3**.

## Werdykt: **PASS-WITH-NOTES**

| # | Kryterium | Wynik |
|---|---|---|
| 1 | Mowa stereo, odcinki mowy (cel −20,5 ±0,5) | kontrola sc. 5 v7: −20,54. Sc. 7 v5: miks −20,68, stem −20,48. Sc. 8 v3: miks −20,73, stem −20,56. Miks L=R, stemy mono liczone jako 2×mono (nie mono) |
| 2 | Muzyka względem pliku | przed i po dialogu −18,8 dB, pod dialogiem −23,3 dB (residuum 0). Sc. 7: muzyka do końca (ostatnie okno 3 s −36,4 LUFS) |
| 2 | Szew ok. 127,2 s | brak kliku: maks. różnica próbek −56,5 dBFS (poza szwem −51,9). Brak skoku HF: HF/RMS −40,6 dB (poza p99 −40,2). Strumień widma 1,25 (poza: p95 0,87, maks. 3,26). Korelacja nakładanych odcinków 0,10. Spadek RMS: −38 → −47 dB przez ok. 0,5 s, w pauzie bez mowy |
| 3 | TP, bez limitera | sc. 7: −1,26 (flac) / −1,52 (mp3). Sc. 8: −2,48 / −2,75. Płaskich szczytów: 0 |
| 4 | Głos Agi (v5 = A/Mithi) | korelacja P2-015 z `_v2`: 0,977, P2-017 z `_v7`: 0,986. Inne pliki ≤ 0,10, czyli Piku v5/v6 nie jest użyty. F0: 381 Hz przy starym 320, 314 Hz przy starym 246. Końcówki plików −87,7 / −88,6 dBFS. Poziom −20,17 / −20,04 LUFS |
| 5 | P2-009 | „Wiem.” usunięte: mowa trwa 0,88 s (było 1,83 s), korelacja z resztą z v3 0,996. Cięcie bez kliku (−60,8 dBFS). Przerwa 008→009: 0,79 s |
| 5 | P2-011 a krzesło | przy 83,44–83,60 s mowa ma −26…−41 dB, krzesło −45…−53 dB. Krzesło jest o 8–20 dB ciszej, więc nie maskuje słowa „Dobranoc” |
| 6 | S06-006 | korelacja z `E01-S06-006_v4.mp3` 0,936. Ze starymi plikami 0,11 i −0,12 |
| 7 | Zmiany tylko w oknach | v5−v4: tylko 119,96–123,96 i 129,20–132,40. v4−v3: P2-009, P2-011, muzyka od 126,17 s. v3−v2: sc. 7 tylko kwestie Agi, sc. 8 tylko 57,79–64,12. Długości bez zmian. Pliki w commitach mieszczą się w allowliście. Klucz: tylko `'proxy-injected'` |
| 8 | Przerwy po pytaniu | wszystkie ≤ 0,93 s (015→016: 0,40 s). Dłuższe są tylko przy zapisanej akcji: 010→011 2,89 s (UJ8-16), 017→018 3,16 s (UJ8-27→28, podnosi Agę, karta P2), S06-006→007 2,37 s („Tomek patrzy”) |

## Uwagi (nie blokują)

1. **Szew 127,2 s.** Technicznie czysto, ale spadek ok. 9 dB przez 0,5 s wypada w pauzie dialogu, bez mowy. Ryzyko słyszalności niskie do średniego, do sprawdzenia w odsłuchu.
2. **Muzyka w laboratorium 92–95,9 s ma < −60 LUFS** (3 okna, min. −69,0). Tak było już w v2 i dotyczy pliku źródłowego przed cięciem do kuchni. To przerwa w „muzyce na całej długości” (ECHO-206), do decyzji.
3. **Identyfikatory modeli usługi głosowej** (`eleven_v4`, `scribe_v1`) są w skryptach `gen_*` i w raporcie r3. To nie są sekrety. Jeśli zasada obejmuje też modele TTS, trzeba je zamaskować.
4. `E01_SCENA07_pomiar_v4.json` zawiera lokalną ścieżkę scratchpada (artefakt).
5. P2-015 v5 kończy się 20 ms przed końcem klipu UJ8-25, więc zapas jest minimalny.
6. Pozostałe kwestie: ich poziom mieści się w −21,7…−18,5 LUFS (moje bramkowanie BS.1770, krótkie okna). Operator podaje ±0,0 przy innej metodzie, a całość mowy jest w tolerancji.
