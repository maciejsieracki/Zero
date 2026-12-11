# RAPORT MONTAZ SC8 V6 (Operator, 0 USD, niezatwierdzony: Evaluator i FC)

`montaz/E01_SCENA08_v6_z_dzwiekiem.mp4` (10,4 MB, 77,042 s) + `media/E01_ADAM_do_testow/E01_SCENA08_ADAM_podglad_v6.mp4` (5,1 MB). v5 nietkniete. Skrypt `zloz_sc8_v6_dzwiek.py`, mapa klatek v6.

## Zmiana
Usunięta wstawka planu ogólnego (UJ9-03, kl. 138-168) w UJ9-06; zbliżenie idzie ciągle jak w v4. Audio bit w bit jak v5 (MD5 strumienia identyczny; -24,2 LUFS, mowa -20,0, TP -3,4 dBTP), obraz = audio, 1849 kl. Kwestie 001-008 i usta bez zmian. test_sc8.py: exit 0 (bez zmian w teście), macierz DIFF RAZEM 0, skan 0.

## Inwentaryzacja biurka (A = biurko z telefonem z planu ogólnego; B = przy podwójnych monitorach, telefon na stoliku przed nimi; odczyt z klatek, nie z karty)
| Ujęcie | Biurko | Klatki kontrolne |
|---|---|---|
| 03 plan ogólny | Marta pracuje przy stanowisku z podwójnymi monitorami, idzie w lewo do A (telefon przy lewym końcu) | 0, 100, 168 |
| 04 średnie | B (telefon na stoliku przed podwójnymi monitorami, klawiatura) | 0, 30, 100 |
| 05 zbliżenie | tło rozmyte, biurko niewidoczne | 20, 80 |
| 06 zbliżenie | brak biurka | 20, 100 |
| 07 średnie | B (jak 04) | 10, 100 |
| 08 plan ogólny | jedno biurko z podwójnymi monitorami, telefon po stronie Tomka | 0, 60 |
| 09, 10, 13 zbliżenia | podwójne monitory w tle (B), telefon niewidoczny | 20, 60 |
| 14 plan ogólny | Marta wraca do stanowiska z podwójnymi monitorami (B) i siada | 0, 100, 143 |
| 15, 17 zbliżenia | telefon dolny lewy, B w tle | 20, 60 |

## Dlaczego nie da się lokalnie
- Tło zbliżeń 04/07 nie jest kadrem UJ9-03: mapa ma tam 310 px, w planie ogólnym 415 px (inna perspektywa); crop planu ogólnego daje powiększenie ok. 2x, miękkie.
- Plan ogólny nie ma słuchawki przy uchu ani mowy; okna ust 002, 003, 004 wymagają ruchu ust (zbliżenia 04, 06, 07). Crop zabrałby usta albo rozjechał synchron.
- Rytm trzech zbliżeń Marty: bez wstawki zostaje uwaga kosmetyczna (cięcie kątem niemożliwe bez nowego materiału).

## Opcje dla właściciela
A. Zostawić v6 (jedno biurko nierozwiązane, kosmetyka).
B. Płatna regeneracja UJ9-04 i UJ9-07 z klatką UJ9-03 jako referencją (zgoda i kwota po stronie właściciela; limit 3 rund bywa wyczerpany).
C. Przeciąć plan: zmienić ujęcie początkowe UJ9-03 (płatne).
