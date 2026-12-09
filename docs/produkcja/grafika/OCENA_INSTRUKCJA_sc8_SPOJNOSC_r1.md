# Ocena: INSTRUKCJA-sc8-SPOJNOSC (d1c5887, a95f529), r1

**Werdykt: FAIL (pkt 2).**

| Pkt | Wynik |
|---|---|
| 1 | TAK. Krok 4 pkt 4: najpierw paczka 01, potem tabela A w jej kolejności. „in order / every block / 1–45” trafia tylko w ślady. |
| 2 | **NIE**. bloki 1, 4, 10, 11, 19, 22 s/k, 23 s, 31, 44 = 10 klatek, sekcje 3.1–3.10 zgodne. Instrukcja nie ma promptów. |
| 3 | TAK. Blok 18 w B. „Dołącz” (brief l. 701) = wynik UJ8-01. |
| 4 | TAK. Oba wiersze 23 mają ten sam status (start 3.8, koniec D2), zgodnie z §4 paczki. |
| 5 | TAK. `check`: DIFF = 0. Mój skrypt: domknięcie B dodaje tylko blok 18. |
| 6 | TAK, bez promptów. |
| 7 | TAK, zakres d7e2f35, brak sekretów. |

## Pkt 2: pkt 5 przeczy sam sobie

Pkt 5 zaczyna się od „Do NOT make these frames”. Potem każe robić 10 wierszy z POPRAWKI 3.x. Na końcu, po nawiasie, ma „do NOT use their prompts … the owner will send a new instruction when a frame is released”. Status „WSTRZYMANY — czeka na: przyjęcie klatki z paczki 01” brzmi jak wstrzymanie do przyjęcia tej samej klatki. Robić UJ8-01 v3 czy nie?

## Poprawka

Pkt 5 rozdzielić:

1. „Rows naming ‚paczki poprawek 01, sekcja 3.x’: made only in fix package 01 (item 4, first), from that section; never from the brief block.”
2. „All other rows: do NOT make; the owner sends a new instruction.”

W 4 miejscach zmienić status tych 10 wierszy na „W PACZCE POPRAWEK 01 — sekcja 3.x (prompt tylko tam)”, bez „czeka na przyjęcie”.

## Uwagi

- „Dołącz” bloku 18 ma `E01_SC07_UJ8-01_start.png`, a instrukcja wymaga `_v3` (brief poza allowlistą).
- Brief §0 pkt 2: „po kolei, 1–45”.
