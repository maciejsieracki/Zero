# FC klatka UJ9-07 START r3 lokalny

**Werdykt: Z ZASTRZEŻENIEM** (klatka dobra; zatwierdzenie w bramce NIE zapisane, patrz niżej).

**Niezależna kontrola wytworu (0 USD):**
- SHA-256 pliku = `wyjscie_sha256` z meta (de2cc4e1…edcd); wejście r3 = 74cf60ae…b476, zgodne z meta.
- Porównanie z r3 piksel po pikselu: zmienione 10205 px, wszystkie w bbox 813-1026 x 255-320 (meta: 813,254-1026,321); poza maską 0. Reszta kadru, postać, dłoń, telefon bez zmian.
- Wzmocniony kontrast x3 na łatce: brak liter i ducha napisu, brak szwu i mglistego prostokąta; szew paneli ciągły, linie sieci spójne. Zastrzeżenia kosmetyczne zgodne z EVAL (jaśniejszy placek przy węźle, gładsza łatka); nie blokują.
- Zgodność z UJ9-05 (ten sam telebim, mapa, sieć) i UJ9-03 KONIEC r2 (jasne biurko, czarny telefon ze sprężynowym przewodem, zielony wyświetlacz, układ sali): zachowana.
- ECHO-339: brak jakiegokolwiek nowego tekstu w obrazie.
- EVAL (PWN) rzetelny: werdykt nie zbyt łagodny, kolejność zapisana.

**Licznik rund:** LICZNIK_RUND_P0.json, UJ9-07_START = 3 (bez zmian, plik niemodyfikowany od 8cb7b6e); retusz lokalny nie liczony (ECHO-280).

**Odbiór w bramce: ZATRZYMANE (poza zakresem).** Klucz (UJ9-07, start) ma już odbiór dla r2_lokalny. Podmiana na r3_lokalny wymaga: zmiany wpisu ODBIORY (zamiast nowego), zmiany wiersza „07 START” w SC8_ZAMKNIECIE.md (bramka porównuje nazwę pliku) oraz spec_sc8_flash480.json (first_frame i źródło odbioru). To cudze pliki i zmiana już przyjętego odbioru; decyzja orkiestratora. Testy bez zmian: test_bramka_klatek 37 OK, test_sc8 31 OK.
