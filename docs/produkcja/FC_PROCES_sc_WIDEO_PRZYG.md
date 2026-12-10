# FC PROCES-sc-WIDEO-PRZYG, runda 1

Final Control. Odniesienie: diff 6918539, sprawdzony własnymi poleceniami.

## Wynik kontroli
| # | Punkt | Wynik | Dowód |
|---|---|---|---|
| 1 | Zlecenie przed startem, GOAL bez zmian | PRAWDA | Zlecenie: jeden commit 379b5b2 (15:39:26), przodek 6918539 (15:40:14). GOAL w raporcie i EVAL identyczny. |
| 2 | ID jednolite | PRAWDA | To samo ID wszędzie; B-244 i BG-08 po 1 wierszu. |
| 3 | EVAL oparty na artefaktach | PRAWDA | Zgodny z diffem (0 usunięć, 5 kolumn, ☐). Powtórzone: `DIFF RAZEM = 0`, skan 0. |
| 4 | PASS-WITH-NOTES nie ukrywa zakresu | PRAWDA | Uwaga jawna w raporcie i EVAL; rozstrzygnięcie niżej. |
| 5 | Licznik rund = 1 | PRAWDA | Jeden raport, jeden EVAL r1. |
| 6 | Wiersz REJESTR_TEMATOW | NIEAKTUALNY | W. 162: „w toku, runda 1 (Operator)”. Nie jest to błąd wytworu; po FC Orkiestrator wpisuje „zamknięty (FC PRZYJĘTA)”. |

## Licznik w podsumowaniu rejestru
Dwa wiersze licznika (kategoria +1, „Razem … (3) (B-244) = 244”) są **dopuszczalną konsekwencją** wpisu B-244 i nie wymagają rundy 2. Powody:
- to wyłącznie dodania, które niczego nie nadpisują;
- powtarzają wzór dopisu B-243;
- usunięcie ich procedurą naprawczą zostawiłoby rejestr niespójny (243 w podsumowaniu przy 244 pozycjach), czyli wbrew celowi zlecenia;
- Operator je ujawnił.

Dotyczy to też nagłówka sekcji nad B-244. Nota procesowa dla zlecającego: allowlista każdego nowego B-nnn ma jawnie obejmować nagłówek sekcji i licznik podsumowania.

## BG-08: czy zatrzyma scenę
Tak. Wiersz kończy się regułą „Brak któregokolwiek pliku lub dowodu = NIE”, a §0 mówi, że jedno NIE blokuje bramkę. Scena bez spec lub skryptu montażu nie przejdzie. Dowody (1), (2) i (4) są binarne: równość liczb z tolerancją 1 klatki, kod wyjścia 0, ścieżka z kwotą. Do dalszej pracy, poza zakresem tej rundy (treść jest zgodna z dosłownym tekstem zlecenia):
- (a) dowód (3) dopuszcza „wskazanie warunku w kodzie” zamiast wyniku uruchomienia, więc jest słabszy niż test;
- (b) §0 obowiązuje „zanim powstanie … audio”, a BG-08 sprawdza się dopiero „razem z kartami i audio, przed przyjęciem paczki klatek”, bo oś audio musi już istnieć. Moment kontroli BG-08 różni się więc od pozostałych punktów i warto to dopisać w §0;
- (c) dowód nie wskazuje pliku, z którego bierze się długość osi audio.

## Werdykt
**PRZYJĘTA.** Bez rundy 2. Uwagi (a)–(c) i aktualizacja wiersza w REJESTR_TEMATOW należą do Orkiestratora lub do osobnego tematu.
