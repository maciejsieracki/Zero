# Raport montażu sceny 7 v8

Operator, 0 USD, lokalnie. **Status: niezatwierdzony** (czeka na Evaluatora i FC, ECHO-314). Film `montaz/E01_SCENA07_v8_zastepcze_UJ8-09.mp4` (17,8 MB, 147,792 s, SHA-256 338c889b…), kopia w `E01_ADAM_do_testow` (ten sam hash). Podstawa v7, decyzja P1 = A (ECHO-349).

## Karta pokoju
W `docs/produkcja/wideo/KARTY_UJEC_P2.md` (geografia laboratorium) dopisano akapit „Stały mebel przy drzwiach”: szare biurko z szufladami i lampką, stałe przez całą scenę. Wcześniejszego tekstu nie zmieniono.

## UJ8-07 (34,92-39,92 s)
Oryginał odpada: szary stolik na brzegu od klatki 0, ok. 2,75-3,5 s przenika w biurko z szufladami, które wsuwa się w kadr (stabilne dopiero od ok. 4 s). Przycięcie zostawia 1 s, wstawka nie pasuje (ruch postaci). Retusz v2: stan końcowy biurka (mediana klatek 104-116) wklejony w prawy brzeg przez cały klip; kamera statyczna, 0 pikseli zmienionych poza maską; przy jasności ×3 bez szwów. Retusz v1 (usunięcie mebla) wycofany.

## Biurko w każdym ujęciu (v8)
| Ujęcie | Czas (s) | Biurko |
|---|---|---|
| 01-03 | 0-20,1 | blat z lampką, przy drzwiach widoczny od 4 s |
| 04, 09, 10 (zbliżenia) | 20,1-28,9; 43,7-51,8 | lampka i skraj blatu |
| 05/06 | 28,9-34,9 | widoczne |
| 07 | 34,9-39,9 | widoczne przez cały czas (nowość) |
| 08 | 39,9-43,7 | z przodu, blat cieplejszy (światło lampki) |
| 11 (~0:54) | 51,8-55,8 | skraj z lampką na prawym brzegu; spójne |
| 12-17 | 55,8-86,9 | widoczne; Dąbrowski przy nim 69-87 s |
| 18 | 86,9-91,9 | widoczne |
| 19 | 91,9-95,9 | lampka i blat po lewej |
| 20-30 | 95,9-147,8 | kuchnia, n/d |

Lekka różnica odcienia blatu w UJ8-08 i 11 (ciepłe światło) zostaje.

## Wyjście Very
UJ8-18_lokalny_v4: Vera chwyta klamkę, potem Dąbrowski STOI w całej sekwencji: UJ8-16 kl. 140-165 (przycięcie, przy biurku), UJ8-17 kl. 0-25 (przycięcie), plan ogólny. Cięcia i dźwięk drzwi bez zmian.

## Dźwięk
Kuchnia bez zmian. Szczyt był w mowie P2-012 (−1,3 dBFS, 102,77 s); ta kwestia −0,7 dB (clip gain, bez limitera). Film: TP −1,9 dBTP (było −1,1), całość −21,7 LUFS; reszta audio bit w bit jak v7.

## Zmiany względem v7
1. UJ8-07 retusz v2. 2. UJ8-18 v4. 3. P2-012 −0,7 dB. 4. Napis „ZASTEPCZE UJ8-09 (Q25 otwarte)” zostaje.

## Testy
Obraz różni się od v7 tylko w 34,9-39,9 i 86,9-90,4 s (reszta: ponowne kodowanie, PSNR 47 dB). Audio = obraz. Macierz DIFF RAZEM = 0, skan kod 0.
