# EVAL R2: poprawka planu i skryptu klatek gabinetu Very (commit 1092f5c)

Evaluator niezależny. Kolejność: karta, baza BV4 i wycinek obejrzane, skrypt, dopiero raport operatora. Nic płatnego, bez API.

## Werdykt: PASS

## Sprawdzone samodzielnie
- U1: UJ11-36 ma bazę BV4 (ref 1: wycinek BV4 1300,640,2300,1202; ref 2: pełna BV4, SHA c59362fb0cba). Wyciąłem wycinek i obejrzałem: koniec biurka, drewniane krzesło, pudło A, uchylone drzwi z jasnym korytarzem z prawej. Zgodne z opisem tła i tabelą karty.
- U2: 10 testów OK. Własne próby na kopii w katalogu tymczasowym odrzucają: brak argumentu, brak pliku, brak meta, status KANDYDAT (także małymi literami), pusty, same spacje, brak klucza, inną parę (UJ11-36_START), zły SHA. Poprawny wariant przechodzi. Meta zapisywana przez generator ma status KANDYDAT, więc bramka domyślnie zamyka. CLI: odmowa kodem 2.
- U3: plan opisuje wpis „blad”.
- U4: w STYLE brak dodatniej wzmianki o oknie; plan jej nie zawiera, okno tylko w negatywie.

## Regresje
- Zakres zmian względem 9ab4549: plan, skrypt, test, raport, EVAL; reszta to cudze pliki sc7.
- zlecenia_seedream_G.py i test_zlecenia_G.sh bez zmian; rejestr wydatków nietknięty.
- Brak kluczy (stały Bearer proxy-injected), nazw urządzeń i liczbowego wieku.
- Prompty 370–564 słów (limit 650), plan 349 (limit 400); dry-run kod 0, 20 klatek.
- Koszty bez zmian: 0,36 / 1,08 / maks. 4,50 USD.
- macierz_zaleznosci check: DIFF RAZEM = 0. skan_zestawu: kod 0.

## Uwaga procesowa
FC (ECHO-314) jeszcze nie sprawdził tego EVAL; plan pozostaje „po operatorze”, do czasu FC. Przy generowaniu zapis przyjęcia START w meta robi operator ręcznie, co jest opisane.

## Zalecenie
Dopuścić pilot Flash UJ11-26…44 po FC.
