# Zlecenie: INWENTARZ-UJ8-10-SYNC

- **Wyzwalacz:** ECHO-262; zastrzeżenie FC d403413 (SPEC-sc7-UJ8-10-ODSWIEZ), EVAL 8612c7e N1.
- **GOAL:** media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md nie opisuje już UJ8-10 START jako WAIT ani nie odsyła do FC_r2 jako ostatniego stanu — w. 8, 40, 92, 109 zgodne z w. 12 i 113 (przyjęcie: FC GRAF-API-014 r3, wpis ODBIORY w media/E01_wspolne/bramka_klatek.py).
- **Allowlista:** tylko ten plik + raport media/grafika_api/RAPORT_INWENTARZ_UJ8-10_SYNC_r1.md. Operator nie zmienia zlecenia.
- **Reguła przeciw samooszukiwaniu:** przed edycją grep całego pliku po „UJ8-10” i wypisanie w raporcie każdego wystąpienia z oceną aktualne/nieaktualne — nie ograniczać się do 4 numerów z FC; każdą zmianę oprzeć na pliku źródłowym (FC r3, STATUS sek. A) z numerem wiersza; ślad „[popr. …]”.
- **Kryterium binarne:** żadne wystąpienie UJ8-10 START w pliku nie przeczy przyjęciu; diff dotyczy tylko wierszy o UJ8-10; macierz DIFF = 0, skan błąd = 0.
- **Procedura naprawcza:** jeśli któreś wystąpienie dotyczy UJ8-10 KONIEC lub innej roli — nie zmieniać, zgłosić.

## Runda 2 (po EVAL 4f7fa1e FAIL — przyczyna: zbyt wąskie kryterium orkiestratora)
- **Wyzwalacz:** powrót po FAIL, runda 2/3, ten sam ID.
- **Zakres (rozszerzony przez orkiestratora, korekta własnego błędu zlecenia):** dodatkowo w. 91 (tabela podsumowania: „PRZYJĘTA | 5” → 6 z dopisanym UJ8-10) i w. 101 („Gotowe do wideo: 5” → 6), jeśli po sprawdzeniu dotyczą tego samego bilansu. Zmiany r1 zostają.
- **Reguła przeciw samooszukiwaniu:** po edycji przeliczyć skryptem sumę każdej tabeli bilansowej w pliku i porównać z wierszem „Razem” oraz z w. 113/116; wynik w raporcie.
- **Kryterium binarne:** wszystkie tabele bilansowe sumują się do 54 i podają PRZYJĘTA = 6 / gotowe = 6; żadne wystąpienie UJ8-10 nie przeczy przyjęciu; diff r2 tylko w. 91, 101 (+ raport r2); macierz DIFF = 0, skan błąd = 0.
