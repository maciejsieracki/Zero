# RAPORT POPRAWA SC7 G5 — UJ8-28 START (Operator, 0 USD)

Zakres: polecenie właściciela (ECHO-297), klatka z zastrzeżeniem. Lektura: FC_UJ8-28_START_r1, EVAL v3, kanon M10, zaakceptowane UJ8-24/27/29, obraz v3 w 1:1 i w powiększeniu.

## Co zrobiono
Nowy plik `wyniki/przejecie/UJ8-28_START_5.5_r6_lokalny_v4.png` (baza v3, nienaruszona), skrypt `retusz_UJ8-28_v4.py`, `.meta.json`.
Wada z FC: panel ściany na lewo od lodówki płaski, brunatny, drobne ziarno, szary pas przy rogu. Retusz w Lab, tylko w masce panelu i pasa: ocieplenie tonu do żółci tynku, plamy jasności i ziarno przeniesione ze ściany nad lodówką, miękka maska. Kontury, lodówka, półka, deska i pojemnik bez zmian.

## Weryfikacja
- SHA-256 wejścia (v3): 6826598a…789526; wyniku: 93b3e255…737595 (zgodne z meta).
- Bbox zmian: x 195–391, y 556–928. Pikseli zmienionych: 49 904.
- Poza maską: 0. W obwiedni Marka i Agi: 0.
- Obejrzane w całości i w powiększeniu: panel czyta się jak ciepły cień lodówki z fakturą tynku, bez płaskiej plamy, klonu i szwu. Szary pas przy rogu ocieplony.

## Kanon M10
Zgodny: żółte ściany z gzymsem, parkiet z dywanem, firanka i brązowa zasłona, jeden obraz, kremowa lodówka ze złotym pojemnikiem i koszykiem, goły tynk za kuchenką i lodówką, płytki tylko za zlewem, brak grzejnika. Kredens nie występuje w kadrze (cecha kadru, bez zmian).

## Wady do rejestru
- Brak miski na półce (UJ8-24/27/29 mają): drobne wyposazenie, dozwolone.
- Brak kredensu: cecha kadru; uwaga montażowa przy cięciu 27→28→29.
- 1552 px tła w obwiedni postaci odziedziczone z v2 (nie z v4).
- Panel nadal minimalnie ciemniejszy od ściany na wprost (to cień lodówki).

Samoocena nie jest werdyktem: następny krok to niezależny Evaluator. Koszt 0 USD, runda nie liczona jako płatna.
