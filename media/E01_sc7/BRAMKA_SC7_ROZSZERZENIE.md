# Rozszerzenie bramki klatek sc. 7 (ECHO-318 pkt 4)

Zakres: wariant kosztu A (29 klipów, 172 s, 11,61 USD, rezerwa do ok. 25 USD). Nic nie wygenerowano, 0 USD.

## Co się zmieniło
`media/E01_wspolne/bramka_klatek.py` znał 6 z 35 klatek sceny 7. Dodano pozostałe 29 (razem 35: 29 START i 6 KONIEC dla UJ8-07, 15, 17, 23, 24, 27).
- Źródłem odbioru jest wiersz w `SC7_ZAMKNIECIE.md` (klatka, plik, werdykt A/PWN/PASS). Nazwa pliku i rola S/K muszą się zgadzać.
- Każda klatka ma przypięty pełny SHA-256, który musi być równy SHA pliku na dysku i występować w dokumencie źródłowym (meta, EVAL lub RAPORT).
- Klatka spoza listy, zmieniony plik, zła suma, werdykt inny niż odbiór albo brak wiersza dają odmowę (kod 2) przed importem modułów sieciowych.
- Dotychczasowa ścieżka (STATUS sek. A, 6 klatek) działa bez zmian.

## UJ8-09 (Q25)
Ujęcie pozostaje zablokowane dwiema niezależnymi blokadami: kartą (A0.2) i nową blokadą w kodzie bramki. Klatka ma odbiór, ale bramka odmawia. Zdjęcie blokady wymaga zmiany kodu po decyzji właściciela.

## Zabezpieczenia kosztów (bez zmian)
`--generuj` wymaga jawnych ID oraz `--limit-usd`. Bez ID żadne zadanie nie startuje (koszt 0). Przekroczenie limitu daje odmowę. `--audio-echo218` nadal podlega bramce. Skryptu `zbuduj_spec_sc7.py` nie zmieniano.

## Uwaga
UJ8-14 START ma odbiór z wyjątkiem K-52 (brak pliku natywnego i masek), zgodnie z `SC7_ZAMKNIECIE.md`; starszy FC UJ8-28 pisał o braku odbioru formalnego. Przyjęto późniejszy dokument. UJ8-25...27 blokuje wyłącznie karta (decyzja o języku).

## Testy
`python3 -I media/E01_wspolne/test_bramka_klatek.py` (22 testy, bez sieci): pokrycie 35 klatek, zła suma SHA, zmieniony plik, odmowy przed siecią, limit kosztu, UJ8-09.
