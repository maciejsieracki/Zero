# EVAL REF P4 — tablica M09, stan B, r1

**Werdykt: PASS-WITH-NOTES. Wybrany wariant: `M09_UW_LABORATORIUM_tablica_B_v3.jpg` (TYMCZASOWA, ECHO-261).**

## Wzorzec ze źródeł
- KP2 §3, wiersz „Schemat na tablicy”: stan A tylko w UJ8-01. W UJ8-02 Marek dopisuje białą strzałkę, a Vera dodaje żółty znak. Od UJ8-02 do UJ8-19 obowiązuje stan B.
- BR §4.1: stan B = stan A + biała strzałka + żółty znak.
- ST w. 309 i 317: krótka biała strzałka i żółty ✓ między środkowymi prostokątami, bez pseudoznaków.
- KP2 §3: na półce 1 biała i 1 żółta kreda. ST w. 306 każe usunąć drugą białą.
- Stan A pochodzi z `TABLICA_glowny` (DEC w. 1643).

## Cechy (v1 / v2 / v3)
| Cecha | v1 | v2 | v3 |
|---|---|---|---|
| Schemat A zachowany | CZĘŚCIOWO (brak żółtej strzałki w lewo, lewy dół) | TAK | TAK |
| Jedna nowa krótka biała strzałka | CZĘŚCIOWO (dwa haczyki w dwie strony) | NIE | TAK |
| Żółty ✓ między środkowymi prostokątami | TAK | TAK | TAK |
| Brak innych nowych znaków | NIE | TAK | TAK |
| Brak zmyślonego tekstu i wzorów | CZĘŚCIOWO | CZĘŚCIOWO | CZĘŚCIOWO |
| Kreda na półce 1+1 | TAK | NIE (kilka kred i gąbek) | NIE (2 białe, 2 żółte, gąbki) |
| Spójność z M09 (rama, ochra, światło) | TAK | CZĘŚCIOWO (dwie lampy symetrycznie, inaczej niż w M09) | TAK |
| Insert K3 na wprost | TAK | TAK | TAK |

**Uwaga do wiersza „Brak zmyślonego tekstu i wzorów”:** żaden wariant nie ma czytelnych liter ani cyfr. Pseudopismo w prostokątach pochodzi ze stanu A. W v3 znak w dużym prostokącie przypomina ideogram. Nowe znaki stanu B są czyste.

## SHA i wejścia
- SHA-256 wszystkich trzech JPG zgadza się z meta (`sha256sum`).
- Jedynym wejściem jest `TABLICA_glowny.jpg`, SHA `ad7fd961…f1d3`, zgodne z meta. Plik ma status PRZYJĘTA (INWENTARZ §2).

## Uwagi (warunki użycia v3)
1. Z v3 bierzemy tylko treść tablicy. Liczbę kred na półce bierzemy z KP2: 1 biała i 1 żółta, od UJ8-07 na półce. W promptach klatek opisujemy to słowami.
2. Pseudopismo ze stanu A zostawiamy bez zmian. Znak przypominający ideogram zgłosić FC jako drobiazg.
3. Nowa strzałka jest jaśniejsza od starej kredy, bo to świeży ślad. Tak samo ma wyglądać w UJ8-02…19.
4. v1 i v2 są odrzucone. v1 ma dwa nowe białe znaki i ubytek w schemacie A. W v2 brakuje nowej strzałki.
