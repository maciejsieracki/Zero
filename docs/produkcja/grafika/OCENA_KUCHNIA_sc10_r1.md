# Ocena Evaluatora — GRAF-sc10-KUCHNIA-ECHO229, runda 1 (c618aec)

**Werdykt: FAIL** (2 poprawki obowiązkowe).

| # | Punkt | Wynik | Dowód |
|---|---|---|---|
| 1 | Ciągłość kuchni | OK | Obejrzane: M10 odbite oraz UJ8-22/-26/-30. Kuchenka, półka, lodówka (uchwyt z prawej), makatka, obrazek, przejście, kredens, okno i zlew, 3 krzesła: zgodne z A0.6 pkt 3 i K1–K3. |
| 2 | Oś | OK | Geometria sc. 7 (kuchenka LEWA, stół PRAWY) wymaga, żeby wieczorem Vera była PRAWA. Wieczór i noc to osobne sekwencje, kierunki w UJ11-05…24 są spójne. |
| 3 | SFX | OK | Audio v3 (sha256 zgodny) ma tylko dialog, bez stemu efektów (ECHO-221). W UJ11-05/-08a/-08b jest cisza −91 dB, gazu brak, więc brak sprzeczności. |
| 4 | Okna ust | OK | Skrypt porównał 340 zakresów z c618aec^: 0 różnic. UJ11-30/-38 oznaczone. |
| 5 | Macierz | OK | Własny skrypt (pola „Dołącz”, „Plik wyniku”, dziedziczenie): 52 wiersze × 4 miejsca, DIFF 0. |
| 6 | ON HOLD | OK | Sek. 9 bez promptów, tabela w instrukcji dozwolona. |
| 7 | Prompty | **FAIL** | URL 45/45 = 200, negacje są tylko w negative. Wiek liczbą jest jednak w 22 z 34 promptów i w WKLEJ NAJPIERW (l. 96–97): „about 49”, „about 55”, „about 27”. |
| 8 | Decyzje domyślne | **FAIL** | BG-01 i BG-04 uczciwie pokazują NIE. Lista 7 decyzji jest niepełna: brakuje Q49 (P3-STR, strój Very i Agi, wpływa na obraz) i Q83 (UJ11-36). |
| 9 | Kuchenka | OK | UJ8-22/-30 pokazują płyty spiralne i pokrętła z tyłu, więc kuchenka elektryczna wynika z ECHO-229. |
| 10 | Zakres | OK | Tylko allowlista. Usunięcia wynikają z GOAL. Brak sekretów i identyfikatorów modeli. |

## Poprawki obowiązkowe

1. Usunąć wiek liczbą z promptów i WKLEJ NAJPIERW (brief l. 96–978). Zastąpić go opisem bez liczb, np. „a middle-aged woman”, „a grey-haired man”, „a young woman”. Poprawić zdanie w sek. 13.
2. Dopisać Q49 i Q83 do decyzji bez ECHO: w briefie sek. 0.1, 10 i BG-01 oraz w karcie A0.6 pkt 1.

## Uwagi nieblokujące

- A0.6: „czasy dźwięków zgodne ze ścieżką v3” zmienić na „bez zmian (efekty z Seedance, ECHO-221)”.
- Karta, sek. 5 pkt 7: Q-05 jest już rozstrzygnięte przez ECHO-231.
