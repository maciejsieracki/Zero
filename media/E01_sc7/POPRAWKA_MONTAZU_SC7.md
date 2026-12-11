# Poprawka montazu sc. 7 (zastrzezenie FC SC7 START)

Przyczyna: `zloz_sc7.sh --dry-run` (montaz/) dopasowywal wiersze "1/5 FAIL" ze STATUS sek. D po samym ID. To wpisy historyczne zastapionych wersji klatek (UJ8-03, 08, 09, 13, 15-18), wiec kontrola konczyla sie kodem 1.
Poprawka: jak w 5c52872, o wejsciu decyduje biezacy odbior z `BR.odbior()` (wiersz SC7_ZAMKNIECIE, plik, pelny SHA-256), a plik klatki ze spec musi byc plikiem odbioru. Klatka bez waznego odbioru blokuje; odbior tylko ze STATUS przy FAIL nadal blokuje. UJ8-09 (blokada twarda Q25): w dry-run uwaga, w trybie pelnym blad. Limity kosztow i montaz bez zmian; zbuduj_spec_sc7.py i bramka_klatek.py nietkniete.
Testy (MontazDryRun w test_bramka_klatek.py, bez sieci): dry-run kod 0; zepsuta kopia klatki kod 1; brak wiersza zamkniecia kod 1.
