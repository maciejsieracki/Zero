# Raport: paczka płatna regeneracji (sceny 7 i 8, gabinet Very)

Status: niezatwierdzony do czasu Evaluatora i FC (ECHO-314). Klatki oglądane tylko pod kątem awarii. Jedno wywołanie na ID, sufiks `_r2`, bez nadpisań.

## Zmiany w kodzie (0 USD)
- `zbuduj_spec_sc7.py`: dopiski przy sufiksie dla UJ8-02, 03, 18, 29, 30. `zbuduj_spec_sc8.py`: dopisek dla UJ9-10. Bramki, SHA i ECHO-263 bez zmian.
- Testy bez sieci: `test_bramka_klatek.py` 36 OK (exit 0), `test_sc8.py` 30 OK (exit 0). Macierz: DIFF RAZEM = 0. Skan zestawu: exit 0.
- Dry-run: skrypt bez `--generuj` (bramka OK) przed każdą serią.

## Lista, koszt, pliki
| ID | s | USD | SHA-256 (16) |
|---|---|---|---|
| UJ8-02_r2 | 4 | 0,270 | 0963b491ba451ad8 |
| UJ8-03_r2 | 14 | 0,945 | a8e8e444ac51ddf9 |
| UJ8-18_r2 | 5 | 0,3375 | 8ae3f6dbd6e40514 |
| UJ8-29_r2 | 4 | 0,270 | f935bc0c1b6fd0d1 |
| UJ8-30_r2 | 4 | 0,270 | e5ddc43754f64102 |
| UJ9-10_r2 | 8 | 0,540 | 2064a1b00572c858 |
| UJ11-35_KONIEC (klatka) | | 0,018 | 1e2ff907f51ab7ab |

Razem 2,6505 USD (limit 3,20). Wszystkie klipy: 854x480, 24 kl./s, bez audio, długość = zlecona + 0,04 s. UJ9-10: spec i karta mają 8 s (okno do 7,65 s), więc 0,54 USD, nie 0,41-0,47; krótszy klip uciąłby okno mowy.

## Uwagi o awariach (z klatek, bez oceny)
- UJ8-02: jedna osoba z każdej strony, ta sama tablica, brak cięcia; brak widocznej awarii.
- UJ8-03: od ok. 8 s na tablicy pojawia się żółty prostokąt z ukośną kreską (podobny do „X”), dłoń z kredą przy tablicy. Dopisek mógł nie zadziałać; do decyzji Evaluatora.
- UJ8-18: drzwi nadal pokazane w ruchu (otwarte ok. 1,0-3,0 s), kadr nie jest ciasny na Marku. Dopisek wariantu zastępczego nie zadziałał; strona zawiasów w ruchu do sprawdzenia klatkami co 0,1-0,2 s. Wariant lokalny (cięcie) pozostaje dostępny.
- UJ8-29, UJ8-30: ten sam pokój, liczba osób zgodna, brak cięcia; brak widocznej awarii.
- UJ9-10: jeden kadr, ten sam pokój, bez cięcia; usta wyglądają na zamknięte do ok. 2,5 s, ruch widoczny od ok. 3,0 s, czyli start mowy nadal późny (ok. 1,5 s po oknie karty). Do pomiaru Evaluatora na zbliżeniach ust.
- UJ11-35 KONIEC: dwie osoby, gabinet zgodny z bazą; brak widocznej awarii.

## Pliki
Nowe: `media/E01_sc7/wideo/UJ8-{02,03,18,29,30}_r2.mp4`, `media/E01_sc8/wideo/UJ9-10_r2.mp4`, klatka i meta UJ11-35 koniec. Zmienione przez skrypt: rejestr wydatków Seedream, log wywołań sc9/10. Pliki `*.task.json` nie commitowane.
