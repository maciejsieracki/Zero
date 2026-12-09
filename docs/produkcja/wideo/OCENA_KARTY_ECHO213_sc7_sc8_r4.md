# OCENA KARTY ECHO-213 sc. 7–8, runda 4 (2603d1c, ECHO-222)

Evaluator, 2026-12-09. Pomiar: stem efektów sc7 v6, ramki 10 ms. Każdy efekt sprawdziłem też na jego źródłowym wycinku, umieszczonym według osi `os_v6`.

## Werdykt: **PASS** (z jedną uwagą)

| # | Kontrola | Wynik |
|---|---|---|
| a | Wstawanie w UJ8-23 | Szukałem „w pauzie”, „na stojąco”, „wstaj”, „wstan” i „Już widzę” w karcie, BRIEF i ANALIZA sc7. Każda wzmianka o wstawaniu przed końcem kwestii ma ślad „nieaktualne” albo opisuje wariant obowiązujący. Dotyczy to nagłówka, wiersza sek. 0 (l. 146), sek. 5 (l. 550) i ANALIZA R3. Blok 22 w BRIEF mówi tylko „potem wychodzi”. |
| b | UJ8-15 | Szelest kartek w stemie trwa 3,46–4,22 s klipu. Źródło wycinka daje 3,60–4,17 przy progu −20 dB. Wartość 4,22 i wyjaśnienie dawnego 5,16 (stos z UJ8-16 od 4,96) są poprawne. |
| b | UJ8-20 | Kartka zaczyna się w osi w 2,38, a główna energia przypada na 2,52–3,08. „Ok. 2,4” mieści się w ±0,1 od początku dźwięku. |
| c | Diff | 3 pliki: karta, ANALIZA sc7, OKNA_UST. Zmiany dotyczą tylko UJ8-15, UJ8-20 i śladów UJ8-23. Prompty, okna ust i A0.4 są nietknięte, sekretów brak. |

## Uwaga (nie zmienia werdyktu)

UJ8-20: karta i OKNA_UST podają „szelest kartki 2,27–3,21, pierwszy szczyt 2,28”. Szczyt 2,28 (−38 dBFS) leży przed wejściem kartki na oś (2,38). Pochodzi z łyżki w garnku, która brzmi przez cały klip. Właściwy szelest kartki zaczyna się w 2,38, a główną energię ma w 2,52–3,08.

Sam czas akcji „ok. 2,4” jest poprawny. W następnej edycji warto poprawić liczby w nawiasie na „kartka 2,38–3,08 (szczyt 2,52)”.
