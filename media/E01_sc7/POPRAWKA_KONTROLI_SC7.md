# Poprawka kontroli sc. 7 (EVAL_BRAMKA_SC7: PWN)

Przyczyna: `status_fail()` dopasowywał wiersze "1/5 FAIL" w STATUS sek. D po samym ID. To wpisy historyczne zastąpionych wersji klatek (UJ8-03, 08, 09, 13, 15, 16, 17, 18). Ich nowsze wersje są odebrane w SC7_ZAMKNIECIE (A/PWN/PASS) i przypięte SHA w bramce. Realnego problemu nie było, ale `--generuj` kończył się kodem 1.

Poprawka (`zbuduj_spec_sc7.py`, `kontrole()`): o wejściu decyduje bieżący odbiór z `BR.odbior()` (wiersz zamknięcia, plik, rola, pełny SHA-256). Klatka bez ważnego odbioru blokuje, a FAIL tylko to dopisuje. Klatka odebrana wyłącznie ze STATUS, mająca FAIL, nadal blokuje. Nic nie poluzowano: UJ8-09 (blokada twarda i karta), ECHO-263 i limity kosztów bez zmian. Treść scenariusza i kart nietknięta.

Testy (`test_bramka_klatek.py`, KontrolaCLI, bez sieci, spec do katalogu tymczasowego): kontrole bez błędów i 34 klatki przechodzą bramkę; UJ8-09 kod 2; klatka zmieniona w kopii tymczasowej kod 1; brak wiersza zamknięcia kod 1.

`spec_sc7_flash480.json` przegenerowany bez API (28 klipów gotowych).
