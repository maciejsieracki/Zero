# EVAL montażu sceny 7 v11b (runda 2)

**Werdykt całości: FAIL** jako wersja końcowa (S7-05, S7-08 otwarte). Jako wersja pośrednia v11b może zastąpić v11: S7-02 naprawione z uwagami.

Film `montaz/E01_SCENA07_v11b_zastepcze_UJ8-09.mp4`, SHA-256 eb42e815…, sprawdzony od zera.

## Pomiary
- 3547 kl., 147,792 s, 854x480, 24 kl./s = v11.
- AAC i PCM: hash = v9 (20dcdf8f…), synchronizacja bez zmian.
- −21,7 LUFS: 1,2 LU poniżej celu −20,5 (zgłoszone; wyjątek zasadny, +1,2 dB daje TP −0,7). TP −1,9 dBTP: OK.
- Obraz różni się od v11 tylko w kl. 958–1075 (UJ8-08, 09); w kl. 907–957 tylko szum kodowania.

## Punkty z EVAL v11
| ID / pkt | Werdykt | Uzasadnienie |
|---|---|---|
| S7-02 (pkt 1) | PWN | Drzwi ciągłe, bez szwu i przesuniętego prostokąta; stabilne w czasie. Zostaje: jaśniejszy pas przy prawej krawędzi drzwi z prostokątnym uskokiem na wysokości klamki, słabe poziome smugi; w pełnym kadrze mało widoczne |
| W3 (pkt 2) | PWN | Klatka v2: szczelina i plama usunięte. Zostaje: pas cienia i oliwkowy pasek lamperii na pilastrze, uskok listwy |
| S7-03 UJ8-12 (pkt 3) | niewykonane | uzasadnienie operatora przyjęte (inny fragment tablicy); do rundy płatnej |
| P23 (pkt 4) | PASS | szafki W4 szare w kl. 1248, 1390, 1800; ciepło blatu od lampy |
| S7-05 | FAIL | bez zmian: drzwi i biurko za Verą (kl. 1390) |
| S7-08 | FAIL | bez zmian: Marek przy biurku obok drzwi (kl. 1800, 1:14) |
| S7-01, 06, 09, 10–13 | jak v11 | klatki identyczne |

Kanon W3 w UJ8-08, 09 spełniony; wzorzec kl. 1248 zgodny.

## Do zrobienia
Lokalnie: wygładzić uskok przy drzwiach UJ8-08; usunąć pasek lamperii z pilastra W3.
Płatnie, za zgodą (ECHO-362): S7-08 ok. 0,52 USD, S7-05 ok. 0,31 USD, S7-03.
