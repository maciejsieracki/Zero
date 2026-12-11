# EVAL montażu sceny 7 v10

**Werdykt całości: FAIL**: dwie nowe wady lokalne, dwie poprawki niewykonane.

Kolejność: karty, film (klatki, różnice, x2,5, ebur128), raport. SHA-256 5ac708ed…

## Pomiary
Obraz zmieniony tylko w sześciu zakresach poprawek. 3547 kl., 147,792 s = v9. PCM i AAC: hash = v9 (20dcdf8f…). −21,7 LUFS: o 1,2 LU poniżej celu −20,5 (ECHO-199), poza ±1; jak v9. TP −1,9 dBTP (OK).

## Poprawki
| ID | Werdykt | Uzasadnienie |
|---|---|---|
| S7-01 | PWN | W3 bez biurka; na prawo od drzwi rozmazany pas, brak listwy (x2,5) |
| S7-02 | **FAIL** | podłoga to płaska jasna płyta z twardą krawędzią („podest”), ściana gładkim gradientem, schodki przy krześle; mglisty prostokąt (BG-509) widoczny 3,8 s |
| S7-03 | PWN | schemat UJ8-07 stabilny, bledszy; UJ8-12, 13, 16 nadal inna treść |
| S7-05 | FAIL | niewykonane: drzwi i biurko za Verą |
| S7-06 | PASS | tablica nie wyłania się, płyta czysta, migotanie 0,45 |
| S7-08 | FAIL | niewykonane: biurko przy drzwiach 7 s |
| S7-09 | **FAIL** | Vera już nie znika (kuchenka poza kadrem), ale kl. 2457: jedna przybliżona klatka zbliżenia Very, skok skali |
| S7-10 | PASS | Vera stała, ok. 300 px; Aga rośnie z perspektywą |
| S7-11 | PASS | mgiełki przy „Powiedział?” brak, bez śladu |
| S7-12 | PWN | Aga jest, krawędzie czyste, ale nieruchoma 4 s (zmiana 0,09 wobec 0,66 u Very): naklejka |
| S7-13 | PWN | serdeczny uśmiech, usta zamknięte, płynnie; ten sam kadr co UJ8-26 po 20 s |

## Czy S7-05/08 blokują
Tak: właściciel napisał „poprawki są źle zrobione”, a biurko przy drzwiach zostaje w dwóch ujęciach. Po naprawie S7-02 i S7-09 v11 można pokazać jako pośrednią z listą otwartych punktów. UJ8-16 ma zgodę P20=A (ECHO-367) i czeka na pokazanie klatek (ECHO-362).

## Do zrobienia
Lokalnie, 0 USD:
1. S7-09: koniec przybliżenia na kl. 2456.
2. S7-02: płyta W3 i podłogi z UJ8-07_lokalny_v1 (ta sama kamera) przez homografię, z fakturą i listwą; wygładzić krawędź krzesła.
3. S7-01: listwa, usunąć pas.
4. S7-12: mikroruch Agi albo pętla klatek UJ8-25.
5. S7-03: schemat na UJ8-12, 13, 16.
6. LUFS: +1,2 dB na mowie bez limitera albo jawny wyjątek.

Płatnie:
1. S7-08: klip 7 s, ok. 0,52 USD/runda (P20=A).
2. S7-05: runda UJ8-12, ok. 0,31 USD, za zgodą.
3. S7-02: ok. 0,31 USD, gdy retusz zawiedzie.
