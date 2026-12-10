# RAPORT BRAMKA-ROLA-STATUS — runda 2 (Operator)

**STATUS: DONE** (do oceny Evaluatora). Zmiana zgodna z DT-BRAMKA-ROLA (wariant 2).

## Zmiana: `media/E01_wspolne/bramka_klatek.py`

- `rola_z_nazwy(plik)`: rola z nazwy pliku (`_start` / `_koniec`, bez rozróżniania wielkości liter). Gdy w nazwie nie ma roli albo są obie, zwraca None.
- `role_jawne_status(uid, wiersze)`: role podane jawnie po ID w wierszach STATUS sek. A (np. „UJ8-25 START”).
- `odbior()` odmawia, gdy:
  - roli nie ma w nazwie pliku albo nie jest jednoznaczna;
  - rola wpisu ODBIORY różni się od roli z nazwy;
  - dopasowany wiersz sek. A podaje rolę jawnie i jest ona inna.

  Pozostałe warunki (wiersz sek. A, `status_wpis`, SHA w źródle, SHA pliku) bez zmian.
- Docstring (w. 4–7) opisuje regułę roli. Liczba linii jest ta sama. Uwagę o MANIFEST przeniosłem do komentarza pod ODBIORY.

## Reguła przeciw samooszukiwaniu

- Wiersze 21–44 (`ODBIORY`) przed i po zmianie: `diff` jest pusty.
- Wiersze 22/25/28/31/34 cytowane przez `zlecenia_seedream_G.py` i `zlecenia_seedream_sc7_sc8.py` nadal wskazują UJ8-22/-25/-26/-30/UJ9-15. Sprawdziłem grepem przed zmianą i po niej.
- STATUS, zlecenie, rejestr ani DECYZJE nie zostały zmienione.

## Testy (scratchpad `test_bramka_rola.py`, scenariusze ze zlecenia)

- 6/6 przyjętych daje PASS.
- 3/3 wstrzyknięte KONIEC (UJ8-22, UJ8-10, UJ8-25) dają ODMOWĘ. Powód: „rola wpisu ODBIORY != rola z nazwy pliku (start)”.
- 7/7 FAIL/WAIT/WSTRZYMANA dają ODMOWĘ.
- Nowy przypadek: kopia prawdziwego UJ8-22 START (ten sam SHA) bez roli w nazwie daje ODMOWĘ. Powód: „brak jednoznacznej roli”. Kontrola (nieliczona): ta sama kopia z `_START` w nazwie daje PASS, więc odmowę powoduje tylko nazwa.
- **Wynik: 17/17.**
- Sprawdzenie doraźne: wpis UJ8-25 KONIEC z kopią nazwaną `_koniec` daje ODMOWĘ, bo STATUS podaje jawnie START.

## Kontrole

- Macierz: DIFF RAZEM = 0.
- Skan: polecenie (błąd) 0.

## NASTĘPNY KROK

Evaluator: ocena r2 (dowód, ponowne uruchomienie testu, odporność na wstrzyknięcia).
