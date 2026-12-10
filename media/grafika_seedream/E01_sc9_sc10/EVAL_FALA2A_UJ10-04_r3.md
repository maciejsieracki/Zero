# EVAL UJ10-04 START v3 (Evaluator, niezależnie od Operatora)

**Werdykt: PASS-WITH-NOTES** (warunek: przycięcie prawej krawędzi, patrz niżej).

**SHA-256:** a2d73fd6...1ecd41 zgodny z log_wywolan.jsonl (wiersz 52, ref M11 widok_N). Obraz obejrzany przed czytaniem OCENA r3.

**Naprawione względem r1:** zero zieleni, oliwki i khaki (szary, granat, czarny, beż, brąz, jedna siwa głowa); nikt nie patrzy w kamerę, wszyscy w profilu lub 3/4 w lewo; fasada, daszek, słup, poręcz, zamknięte drzwi z kartkami i pusty plac zgodne z referencją; brak tekstu, masek, dziecka (ECHO-223).

**Niezależny pomiar:** osób 14 (13 plus czternasta przy samej krawędzi, widoczna częścią sylwetki). Telefony dokładnie dwa: osoba 5 (beżowa kurtka) i osoba 10 (siwy mężczyzna).

**Odstępstwa:**
1. 14 zamiast 13: dodatkowa osoba w brązowym płaszczu na pozycji 4, więc telefony wypadają u 5. i 10., nie u 4. i 9.
2. Ręka z telefonem w profilu nieweryfikowalna; bliższa kamery to raczej lewa.
3. Osoby 12 i 13 lekko 3/4 ku kamerze, twarze małe, tolerowalne.

**Naprawa bez generacji:** przycięcie prawej krawędzi do ok. x=2520 z 2560 (np. 2520x1417, skalowanie do 2560x1440) usuwa osobę 14, licznik 13, dwa telefony zostają. Przesunięcie numeracji (5 i 10) jest bez znaczenia, jeśli kolejne ujęcia nie odwołują się do „osoby 4 i 9"; jeśli tak, wystarczy przypisać role telefonów osobom 5 i 10 w kartach. Przesuwanie osób w montażu zbędne.

**Poprawka promptu:** nie dotyczy (runda 3 z 3 wyczerpana, werdykt nie jest FAIL).
