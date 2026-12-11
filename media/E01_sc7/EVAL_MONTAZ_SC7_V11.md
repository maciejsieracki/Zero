# EVAL montażu sceny 7 v11

**Werdykt całości: FAIL**: S7-02 ma nową, widoczną wadę drzwi; S7-05/08 otwarte.

Kolejność: film (różnice v10/v11, x2,5, ebur128), klatki ścian, potem raport. SHA-256 e2eced8f….

## Pomiary
3547 kl., 147,792 s = v9/v10. PCM i strumień AAC: hash = v9 (20dcdf8f…), synchron bez zmian. −21,7 LUFS: 1,2 LU poniżej celu −20,5 (zgłoszone; wyjątek zasadny: +1,2 dB daje TP −0,7). TP −1,9 dBTP (OK). Obraz zmieniony tylko w kl. 838–1074, 1442–1559, 2398–2491, 2969–3066.

## Poprawki
| ID | Werdykt | Uzasadnienie |
|---|---|---|
| S7-01 | PASS | W3 goła, listwa ciągła, bez pasa (x2,5) |
| S7-02 | **FAIL** | biurko usunięte, ale dolna połowa drzwi to przesunięty prostokąt z szwem na wysokości klamki i inną fakturą; pas ściany w poziomych smugach. Widoczne bez powiększenia, ok. 4,9 s (UJ8-08, 09) |
| S7-03 | PWN | UJ8-13 schemat UJ8-07 stabilny (kl. 1445–1555); UJ8-08/09 blado jak v10; UJ8-12, 16 inna treść |
| S7-05 | FAIL | niewykonane: drzwi i biurko za Verą (kl. 1390) |
| S7-06 | PASS | bez zmian |
| S7-08 | FAIL | niewykonane: Marek przy biurku obok drzwi (kl. 1800) |
| S7-09 | PASS | Marek 2398–2456, Vera 2457–2491 w stałej skali, brak jednoklatkowego skoku |
| S7-10, S7-11 | PASS | bez zmian, mgiełki brak |
| S7-12 | PASS | Aga żyje: ruch 0,75 (v10 0,10; Vera 0,67), krawędzie czyste |
| S7-13 | PWN | bez zmian wobec v10 |

## Klatki ścian
- LAB_W3 r3 lokalny: blat usunięty; przy pilastrze twarda krawędź ze szczeliną, kikut i uskok listwy, plama: PWN.
- W4, W1 (UJ8-19), UJ8-11 szare: PASS; bez śladów maski. W filmie szafki W4 nieprzemalowane (P23 częściowo).

## Czy S7-05/08 blokują
Tak, jako wersja końcowa: biurko przy drzwiach (1:14) i za Verą zostaje. Jako wersja pośrednia dopiero po naprawie S7-02, bo nowa wada drzwi jest gorsza niż przed retuszem.

## Do zrobienia
Lokalnie, 0 USD:
1. S7-02: drzwi z jednej homografii w całości, bez dzielenia; pas ściany z faktury UJ8-07.
2. W3: dociągnąć ścianę do pilastra, ciągła listwa, usunąć plamę.
3. S7-03: schemat na UJ8-12 (częściowy).
4. P23 w filmie: szafki W4 tam, gdzie postać nie zasłania (UJ8-11, 15, 19).

Płatnie (po klatkach, ECHO-362):
1. S7-08: klip 7 s, ok. 0,52 USD/runda (P20=A).
2. S7-05: runda UJ8-12, ok. 0,31 USD, wymaga zgody.
3. S7-02: ok. 0,31 USD, gdy retusz znów zawiedzie.
