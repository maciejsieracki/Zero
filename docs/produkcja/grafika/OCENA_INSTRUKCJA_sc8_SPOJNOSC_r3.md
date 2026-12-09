# Ocena: INSTRUKCJA-sc8-SPOJNOSC (f47e4db), r3

**Werdykt: PASS (z odstępstwem procesu w pkt 5 do zapisania notą).**

| Pkt | Wynik |
|---|---|
| 1 | TAK. Skrypt zestawił 22 klatki §1 paczki 01 z tabelami A/B. Przyjęte (9, 21, 25, 29) i poprawiane (1, 4, 10, 11, 19, 22, 23s, 31, 44) są w B. W A są tylko UJ9-03, -04, -05, -06, -07, -10, zgodnie z §1 paczki: „new frame per INSTRUKCJA table A”. |
| 2 | TAK. Pkt 4 (a) mówi „do NOT generate … only … export” i podaje 4 nazwy `_1920x1080`. „Plik wyniku” w briefie podaje wejście `paczka_01_21_do_weryfikacji/E01_SC07_UJ8-xx_start.png`. Wejście i wyjście są zgodne z §2 paczki. Pkt 5 (0) objaśnia przedrostek „WSTRZYMANY” jako „not from this file”. |
| 3 | TAK. W `d1c5887^` i w HEAD żaden blok nie dołącza UJ8-10/-22/-26/-30. Paczka §2 wskazuje je jako wzorce dla UJ8-04 (dołączony w 3.2), UJ8-25 i -29 (D2). Nic nie usunięto. |
| 4 | TAK. Kolejność: pkt 3 B1, B2; pkt 4 (a) 4 eksporty, (b) 10 klatek 3.1–3.10, (c) tabela A bez B1/B2. Bez sprzeczności. |
| 5 | Treść TAK. `check`: DIFF = 0 (35 gotowych, 21 wstrzymanych). Moje domknięcie = 21 = tabela B. B bez promptu. Bez sekretów. **Odstępstwo:** „Plik wyniku” bloków 9/21/25/29 to coś więcej niż status (d7e2f35), a b156d65 obejmuje tylko bloki 1, 22, 23. Nota po fakcie przed FC. |

## Uwagi (niewiążące, ryzyko ciągłości)

- Pkt 3 każe zrobić B2, a tabela A dołącza go do bloku 20 (UJ8-21). Paczka 01 (0.6, lekcja L2) robi kuchnię z `M10_mirrored`. Wyjdą dwie bazy kuchni w jednej scenie. Osobny temat.
- Tabela A nie dołącza przyjętych wzorców: UJ8-21 nie dostaje UJ8-22 (FC P01-b: ciągłość otwarta), a laboratorium nie dostaje UJ8-10.
- Przedrostek „WSTRZYMANY” przy wierszach (0) i (1): osobny status w skrypcie.
