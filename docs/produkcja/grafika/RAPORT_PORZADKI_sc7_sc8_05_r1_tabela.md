# PORZADKI-sc7-sc8-05 r1 — tabela kontrolna (załącznik do raportu r1)

Źródła przebiegów: `media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md` oraz pliki FC/EVAL w `media/grafika_api/`. Nagłówki paczki nie były źródłem. Istnienie plików sprawdzone przez `find media/grafika_wyniki` (cały repo, `-name`) 2026-12-10.

| Klatka | Ostatni oceniony przebieg (źródło) | Przebieg w paczce | Plik (h) / wyjście | Plik istnieje? |
|---|---|---|---|---|
| UJ8-01 START (§3.1) | 3: v3, GRAF-API-012 EVAL a BLOCK, FC brak | 4/5 (warunkowo, po FC) | `E01_SC07_UJ8-01_start_v4.png` | nie |
| UJ8-04 START (§3.2) | 2: v2, FC GRAF-API-010 BLOCK | 3/5 | `E01_SC07_UJ8-04_start_v3.png` | nie |
| UJ8-10 START | P01 PRZYJĘTA | — (eksport) | `E01_SC07_UJ8-10_start_1920x1080.png` | nie |
| UJ8-11 START (§3.3) | 2: v2, FC GRAF-API-009 BLOCK | 3/5 | `E01_SC07_UJ8-11_start_v3.png` | nie |
| UJ8-12 START (§3.4) | 3: v3, FC GRAF-API-008 FAIL (v2: FC GRAF-API-005 BLOCK) | 4/5 | `E01_SC07_UJ8-12_start_v4.png` | nie |
| UJ8-20 START (§3.5) | 2: v2, GRAF-API-012 EVAL a WAIT procesowy, FC brak | bez nowego obrazu; 3/5 tylko po odrzuceniu | `E01_SC07_UJ8-20_start_v3.png` (warunkowo) | nie |
| UJ8-22 START | P01 PRZYJĘTA | — | eksport dostarczony, brak nowego wyjścia | (eksport tak) |
| UJ8-23 START (§3.6) | 2: v2, GRAF-API-012 EVAL b BLOCK, FC brak | 3/5 | `E01_SC07_UJ8-23_start_v3.png` | nie |
| UJ8-23 KONIEC (§3.7) | 1: P01 | 2/5 | `E01_SC07_UJ8-23_koniec_v2.png` | nie |
| UJ8-24 START (§3.8) | 1: P01 | 2/5 | `E01_SC07_UJ8-24_start_v2.png` | nie |
| UJ8-25 START | 2: v2, FC GRAF-API-006 CLEAR, PRZYJĘTA | — | brak (nie generować) | (v2 tak) |
| UJ8-26 START | P01 PRZYJĘTA | — | eksport dostarczony | (eksport tak) |
| UJ8-29 START | 1: P01 | ON HOLD, 2/5 po zwolnieniu | brak (§4) | — |
| UJ8-30 START | P01 PRZYJĘTA | — | eksport dostarczony | (eksport tak) |
| UJ9-02 START (§3.9) | 2: P01 (1: r1 b902682) | 3/5 | `E01_SC08_UJ9-02_start_v3.png` | nie |
| UJ9-04/-05/-06/-07/-10 | 1: P01 | nie z tej paczki (INSTRUKCJA) | — | — |
| UJ9-16 START (§3.10) | 1: P01 | 2/5 | `E01_SC08_UJ9-16_start_v2.png` | nie |
| UJ9-03 START | P02 FC_P02 BLOCK (r1 b902682) | nie z tej paczki (INSTRUKCJA); licznik: DECISION_REQUIRED | — | — |

Wynik: 0 pól (h) wskazujących istniejący plik jako nowy wynik. Pliki istniejące występują w (h) tylko w zakazie nadpisania albo jako „v2 dostarczone”. §0.1 i §1 mają po 22 wiersze, tych samych klatek, w tej samej kolejności, i są ciągłe w surowym tekście.
