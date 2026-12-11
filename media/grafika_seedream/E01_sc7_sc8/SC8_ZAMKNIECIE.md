# Zamknięcie sceny 8 (UJ9-01…17), stan po ECHO-302/303

Podstawa: EVAL_UJ9-*, FC_SC8_r2.md, ECHO-297/298/302/303. Pliki w `wyniki/przejecie/` (poza 15 i 17). Starsze wersje zostają w repo. Werdykty Evaluatora: PASS, PWN (PASS z uwagami).

| Klatka | Plik obowiązujący | Werdykt |
|---|---|---|
| 01 START | UJ9-01_START_5.5_r3 | PASS |
| 02 START | UJ9-02_START_5.5_r3 | PASS |
| 03 START | UJ9-03_START_5.5_r1_lokalny | PWN |
| 03 KONIEC | UJ9-03_KONIEC_5.5_r2 | PWN |
| 04 START | UJ9-04_START_5.5_r2 | PWN |
| 05 START | UJ9-05_START_5.5_r1 | PWN |
| 06 START | UJ9-06_START_5.5_r3 | PASS |
| 07 START | UJ9-07_START_5.5_r2_lokalny | PWN |
| 08 START | UJ9-08_START_5.5_r3_lokalny_v2 | PWN |
| 08 KONIEC | UJ9-08_KONIEC_5.5_r2 | PWN |
| 09 START | UJ9-09_START_5.5_r1_lokalny_v3 | PWN |
| 10 START | UJ9-10_START_5.5_r1 | PWN |
| 11/12 START | UJ9-11-12_START_5.5_r1 | PWN |
| 13 START | UJ9-13_START_5.5_r2 (r3 FAIL, odrzucona) | PWN |
| 14 START | UJ9-14_START_5.5_r1_lokalny | PWN |
| 14 KONIEC | UJ9-14_KONIEC_5.5_r2_lokalny (EVAL: r1_lokalny) | PWN |
| 15 START | E01_SC08_UJ9-15_start_v2 (starszy potok) | CLEAR |
| 16 START | UJ9-16_START_5.5_r2 | PWN |
| 17 START | E01_SC08_UJ9-17_start_v4 (starszy potok) | PASS |

Klatki 15 i 17 leżą w `media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/`, a ich EVAL/FC w starszym potoku (AUDYT_KOMPLETU_SC7-10).

## Uwagi pozostałe (pomijalne wg ECHO-290/291)
- 09: słaba poziomość pasów ściany po lewej, retusz ust przy mocnym powiększeniu; ryzyko w wideo.
- 13: gest i kadr tylko częściowo wg karty; licznik 3/3.
- 07: wyświetlacz aparatu szary, w 04 zielony; przy montażu 04 do 07 wyrównać kolor.
- 03, 14: okna w miejscu szklanych drzwi po retuszu.
- Wąska turkusowa wnęka przy lewej krawędzi (07, 10, 13) dziedziczona z 04; nie blokuje.
- 08 KONIEC: wyrównanie Tomka w montażu.

## Koszt
Płatne po audycie: 0,276 (RAPORT_SC8_RUNDA_P1) + 0,067 (RAPORT_POPRAWA_SC8_G2) = 0,343 USD; retusze lokalne 0 USD. **Suma sc. 8: 2,053 USD (34 wywołania)**; rejestr 13,225 USD.

## Wniosek
Wszystkie 19 klatek sc. 8 zatwierdzone (ECHO-303). Liczniki 01, 02, 06, 13 wyczerpane (3/3); dalsze rundy tylko decyzją właściciela. Sc. 9 rusza wg ECHO-298.
