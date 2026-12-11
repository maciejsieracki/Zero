# Raport montażu sceny 7 v9

Operator, 0 USD. **Status: niezatwierdzony** (czeka na Evaluatora i FC, ECHO-314). Film `montaz/E01_SCENA07_v9_zastepcze_UJ8-09.mp4` (17,4 MB, 147,792 s, SHA-256 3feaaf12…), kopia w `E01_ADAM_do_testow` (ten sam hash). Podstawa v8; jedyna zmiana to materiał biurka z lampką przy drzwiach (kanon ECHO-349: szare).

## Metoda
Korekta barwy tylko w ręcznie rysowanej masce na meblu: chroma (Lab) sprowadzona do szarego jak w UJ8-07, jasność, światło, cień i ziarno bez zmian. Wyłączone krzesła i podstawa lampki; bramka kolorystyczna chroni włosy i ubrania. Postacie nietknięte (arkusze różnic). UJ8-17: śledzenie dryfu kamery. Poza maską 0 pikseli zmienionych (RGB przed kodowaniem). Skrypt: `montaz/retusz_biurko_v9.py`.

## Biurko w każdym ujęciu
| Czas (s) | Ujęcie | Przed | Po |
|---|---|---|---|
| 0-20,1 | 01-03 | blat szary, szafki brązowe | szafki szare |
| 25-28 | 04 (wide) | szafki brązowe | szare |
| 28,9-34,9 | 05/06 | szafki brązowe | szare |
| 34,9-39,9 | 07 | szare stalowe | bez zmian (wzorzec) |
| 39,9-44,8 | 08, 09 | drewniane brązowe, blat drewniany | szare, blat szary |
| 44,8-51,8 | 10 | skraj blatu drewniany | szary |
| 51,8-55,8 | 11 | drewniane | szare |
| 55,8-60,1 | 12 | blat szary, szafka brązowa | szafka szara |
| 60,1-65 | 13 | drewniane | szare |
| 65-69 | 14 | szafki brązowe | szare |
| 69-81 | 15, 16 | lewa szafka szara, prawa brązowa | prawa szara |
| 81-86,9 | 17 | szafki brązowe | szare |
| 86,9-91,9 | 18 | szafki brązowe | szare |
| 91,9-95,9 | 19 | szafka brązowa | szara |
| 95,9-147,8 | 20-30 | kuchnia, n/d | bez zmian |

Chroma w masce: 10-24 przed, 5-11 po (UJ8-07: 7).

## Ograniczenia
Ciemne partie w cieniu zachowują lekko ciepły ton; w UJ8-12 kolanówka i belka pod blatem pozostały ciemniejsze.

## Bez zmian i testy
Audio: PCM identyczne z v8. Wyjście Very, synchron kuchni i napis zastępczy bez zmian; kuchnia obrazem identyczna z v8. Obraz różni się od v8 tylko w maskach biurka. Macierz DIFF RAZEM = 0, skan kod 0.
