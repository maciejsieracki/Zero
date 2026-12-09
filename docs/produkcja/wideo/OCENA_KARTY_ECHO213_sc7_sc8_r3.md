# OCENA KARTY ECHO-213 sc. 7–8, runda 3 (fdf3f5d)

Evaluator, 2026-12-09. Efekty: stemy efektów sc7 v6 / sc8 v3, ramki 10 ms, próg szczyt −20 dB, czas klipu. Okna ust: pomiar r1.

## Werdykt: **FAIL**

**Pozycja:** UJ8-23 w `KARTY_UJEC_P2.md`. Sek. 4 i A0.2: wstaje po kwestii, zgodnie z audio. Bez oznaczenia przeczą temu:
- wiersz w sek. 0 (l. 146): „wstaje w pauzie wewnątrz nagrania, »Już widzę.« na stojąco”;
- nagłówek „Pod czerwonym. (wstaje, idzie) Już widzę.”, który stawia wstanie między frazami.

Kolejność różni się od opisu (pkt 5).

**Poprawka:** w nagłówku i w wierszu l. 146 dopisać ślad „[ECHO-213 r3: obowiązuje Q-12 C: obie frazy na siedząco, wstaje 3,9–5,3]”.

## Kontrole

| # | Wynik |
|---|---|
| 1 | Pozycje z r2 są zamknięte: UJ9-10 (nagłówek, ślad, 1,50–7,65, pauza 6,38–6,80), UJ8-17 (3,5–4,9) i UJ8-23 w sek. 4. Drobne uwagi też: ślad UJ8-27 w OKNA_UST i linie „było”. |
| 2 | Moje pomiary efektów są niżej. |
| 3 | Okna A0.4 i okna w opisach są nietknięte i zgodne z r1. |
| 4 | Diff dotyka tylko 2 kart i OKNA_UST, czyli plików z allowlisty. Zmienia tylko czasy, ruchy i ślady. Prompty bez zmian, sekretów brak. |
| 5 | Ruch 5,3–6,8 mieści się przed out 7,0. Nagłówek przeczy opisowi, patrz wyżej. |

## Efekty: mój pomiar i karta

| Ujęcie | Sygnał [s klipu] | Karta |
|---|---|---|
| UJ8-17 krzesło | 3,50–4,13 | wstaje 3,5–4,9: ok |
| UJ8-20 kartka | **2,42** | „ok. 2,3”: o 0,12 s za wcześnie |
| UJ8-23 kartki / krzesło | 3,64–4,27 / 3,90–5,27 | 3,6–4,3 / 3,9–5,3: ok |
| UJ9-03 długopis / krzesło | 3,00–3,22 / 3,80–4,61 | 2,5–3,3 / 3,3–4,3: krzesło odjeżdża po wstaniu, ok |
| UJ9-14 krzesło | 3,00–3,81 | siada 2,6–3,6: ok |
| UJ8-18 klamka / drzwi | 0,80 / 2,70 | 0,8 / 2,7: ok |
| UJ9-07 słuchawka | 4,80 | 4,5–5,0: ok |
| UJ8-27 wydruk | 2,10 | 2,0–2,8: ok |
| UJ8-15 kartki | 3,60–4,17 | tabela Operatora podaje 3,60–5,16, a koniec przekracza out 5,0 |

## Uwagi

1. UJ8-17: karta podaje dźwięk krzesła „3,50–4,86”. To JSON; sygnał kończy się w 4,13. Ruch poprawny.
2. UJ8-20: Operator: 2,28; mój pomiar 2,42, JSON 2,38. Lepiej „ok. 2,4”.
3. UJ8-23: przejście 5,3–6,3 trwa 1,0 s (wcześniej 2,2 s). Ciasno: pilnować tempa przy generowaniu.
