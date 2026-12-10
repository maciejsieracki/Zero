# PORZADKI-sc7-sc8-05 r2 — tabela kontrolna (załącznik do raportu r2)

Źródła: STATUS_WERYFIKACJI_2026-12-10, FC GRAF-API-005/-006/-008/-009/-010/-012, FC_P02 oraz nota orkiestratora przed r2. Istnienie plików sprawdzone skryptem (`os.walk media/grafika_wyniki`) i `find`.

| Klatka | Ostatni oceniony przebieg (źródło) | Następny przebieg | (h) / whitelist: nowe wyjście | Istnieje? |
|---|---|---|---|---|
| UJ8-01 START | 3: v3 FAIL (FC 012) | 4/5, pełna regeneracja | `E01_SC07_UJ8-01_start_v4.png` | nie |
| UJ8-04 START | 2: v2 BLOCK (FC 010) | 3/5 | `E01_SC07_UJ8-04_start_v3.png` | nie |
| UJ8-10 START | P01 przyjęta | eksport | `E01_SC07_UJ8-10_start_1920x1080.png` (do zrobienia) | nie |
| UJ8-11 START | 2: v2 BLOCK (FC 009) | 3/5 | `E01_SC07_UJ8-11_start_v3.png` | nie |
| UJ8-12 START | 3: v3 FAIL (FC 008) | 4/5, baza `v3_native` | `E01_SC07_UJ8-12_start_v4.png` | nie |
| UJ8-20 START | 2: v2 obraz OK, WAIT proc. (FC 012) | brak, tylko paczka v2 | brak nowego wyjścia | — |
| UJ8-22/-26/-30 | P01 przyjęte; eksporty przyjęte (FC 012, 615cae6) | — | brak nowego wyjścia | eksporty tak |
| UJ8-23 START | 2: v2 FAIL (FC 012) | 3/5 | `E01_SC07_UJ8-23_start_v3.png` | nie |
| UJ8-23 KONIEC | 1: P01 | 2/5 (po przyjęciu START) | `E01_SC07_UJ8-23_koniec_v2.png` | nie |
| UJ8-24 START | 1: P01 | 2/5 (po KONIEC) | `E01_SC07_UJ8-24_start_v2.png` | nie |
| UJ8-25 START | 2: v2 CLEAR (FC 006), przyjęta | — | brak | v2 tak |
| UJ8-29 START | 1: P01 | ON HOLD | brak | — |
| UJ9-02 START | 2: P01 | 3/5 | `E01_SC08_UJ9-02_start_v3.png` | nie |
| UJ9-03 START | 1: P02 FAIL (STATUS; r1 b902682 nieliczony, ślad) | 2/5 przez INSTRUKCJĘ | — | — |
| UJ9-04..-10 | 1: P01 | przez INSTRUKCJĘ | — | — |
| UJ9-16 START | 1: P01 | 2/5 | `E01_SC08_UJ9-16_start_v2.png` | nie |

Wynik skryptu: 0 pól (h) i 0 wierszy whitelist wskazujących istniejący plik jako nowe wyjście. Istniejące pliki występują tylko w zakazie nadpisania lub jako „delivered”. Tabele whitelist (10), §0.1 (22), §1 (22) i §2 (4) są ciągłe w surowym tekście.
