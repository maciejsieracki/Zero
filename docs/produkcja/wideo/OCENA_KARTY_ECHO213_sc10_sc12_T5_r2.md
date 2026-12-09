# OCENA — KARTY ECHO-213 (sc. 10, 11, 12, T−5), runda 2

Evaluator, 2026-12-09. Wytwór: commit `149373e` (4 pliki). Moja metoda pomiaru: ścieżka `E01_SCENA10_dialog_v3.flac`, silencedetect −35 i −40 dB (d = 0,1 s). Start okna liczę przy −35 dB, koniec biorę późniejszy z obu progów. Przeliczenie na klip: in_s + t − start_s.

## Werdykt: **PASS**

## Punkty

1. **Wszystkie 23 okna sc. 10 zgadzają się z moim pomiarem w ±0,1 s.** Karta A0.5 przechodzi automatyczne porównanie. Dziewięć poprawionych okien (pomiar → karta):

| Ujęcie | Mój pomiar | Karta |
|---|---|---|
| UJ11-10 | 1,00–1,58 | 1,00–1,58 |
| UJ11-12 | 1,51–3,06 | 1,50–3,06 |
| UJ11-18 | 3,01–3,79 | 3,00–3,79 |
| UJ11-21 | 2,44–3,30 | 2,50–3,30 |
| UJ11-23 | 1,01–1,82 | 1,00–1,82 |
| UJ11-29 | 0,99–2,44 | 1,00–2,44 |
| UJ11-31 | 1,00–1,96 | 1,00–1,96 |
| UJ11-34 | 1,76–3,01 | 1,80–3,01 |
| UJ11-41 | 1,01–1,82 | 1,00–1,82 |

   W pozostałych 12 oknach największa odchyłka to 0,06 s (UJ11-09). UJ11-30 i UJ11-38 to cisza (BLOKADA Q-05), więc okna są zarezerwowane.
2. **Kopie się zgadzają.** W `BRIEF_GRAFIKI_E01_sc10_P3.md` i `ANALIZA_gotowosci_scena10_P3.md` stoją nowe wartości. Starych wartości nie ma poza wpisami „było”.
3. **Zakres zmian jest poprawny.** Diff zmienia tylko okna sc. 10, ich kopie, opis metody i dodaje notę T−5. Okna sc. 11, sc. 12 i T−5 są bez zmian: karty scena7 i scena9, BRIEF sc11 i obie analizy tych scen nie są w diffie. Sekretów nie ma.
4. **Ślad zmian jest pełny.** Każda zmiana ma zapis „było (JSON) → jest (sygnał, r2)” z wartościami −35/−40 dB. Wcześniejsze wartości zostały w zapisie.

## UJ11-21: start 2,37–2,44 s (zgłoszenie Operatora)

Przebieg w klipie, w oknach po 20 ms:

| Czas [s] | Poziom RMS | Przejścia przez zero |
|---|---|---|
| 2,34–2,46 | od −52 do −36 dB | 3100–6500/s |
| 2,48 | −34 dB | 2500/s |
| 2,50 | −24 dB | 1750/s |
| 2,52 | −16 dB | 500/s |

Do ok. 2,48 s sygnał jest cichy i szumowy: wysoka liczba przejść przez zero oznacza przydech lub wdech, a nie głos. Dźwięczna mowa („Nie”) zaczyna się ok. 2,49–2,50 s, czyli tam, gdzie zaczyna się okno 2,50. **Uwaga:** to wdech przed słowem, a nie mowa, więc startu okna nie trzeba przesuwać. Usta mogą się lekko rozchylić od ok. 2,45 s.

## T−5

Nota przy UJ14-01 jest zgodna z sygnałem: w ścieżce 0–4 s jest cyfrowa cisza (−inf). Przycięcie do ≤ 3 s dotyczy tylko montażu obrazu.
