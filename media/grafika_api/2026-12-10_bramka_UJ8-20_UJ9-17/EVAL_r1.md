# EVAL r1: BRAMKA-ODBIORY-UJ8-20-UJ9-17

**STATUS:** PASS-WITH-NOTES

**TEMAT:** BRAMKA-ODBIORY-UJ8-20-UJ9-17 (runda 1, Evaluator), wytwór 7ac1fc0.

**GOAL:** Zgodny ze zleceniem co do treści (2 wpisy ODBIORY z pełnym sha256 i rolą „start”, po jednym wierszu w sek. A z ID w pierwszej komórce). Spełniony.

## ZMIANY (sprawdzone od zera)
- Diff STATUS: dokładnie 2 nowe wiersze w sek. A, istniejące bez zmian. Treść zgodna z FC a9c44f8.
- SHA-256 z dysku: 7d3b8421…4af8 (UJ8-20) i 7858145e…ada0 (UJ9-17), równe wpisom i FC. Rola „start” z nazwy pliku.
- Bramka: wiersze 22/25/28/31/34 bez zmian (diff +6/-0).
- Cytowania STATUS w obu skryptach: 90 par (stary numer, nowy numer) sprawdzone mechanicznie, wszystkie przesunięte o +2 i wskazują ten sam tekst wiersza.
- JSON G: po normalizacji numerów różni się tylko MARTA_SC2 (istnieje False→True; plik jest w repo od 24cad66). Ukrytej zmiany treści poleceń brak.

## TESTY
- Bramka: 8/8 ZEZWOLENIE (6 starych + 2 nowe). Kopia z 1 bajtem zmienionym, dla obu klatek: ODMOWA.
- test_zlecenia_G.sh: 7ac1fc0^ = 8 FAIL, 7ac1fc0 = 2 FAIL (UJ9-06 653 słowa, UJ9-07 670 słów, limit 650). Potwierdzone.
- „Brak kotwicy” w sc7_sc8: istniało na 7ac1fc0^ („STATUS w. 99”). Potwierdzone.
- Macierz: DIFF RAZEM = 0. Skan: błąd 0.
- Sekrety, ID urządzeń, wiek liczbowy dziecka w diffie: brak.

## BLOKADY / ZARZUTY
1. Rozszerzenie allowlisty (2 skrypty + JSON) nie wynika wprost ze zlecenia (klauzula dotyczy wierszy bramki, nie STATUS). Przesunięcie było jednak nieuniknione, więc uznaję je za uzasadnione, ale Operator powinien był to zgłosić jako decyzję.
2. zlecenia_seedream_G.py:16: „STATUS w. 306-335”, koniec nieprzesunięty (G_LINIE = 306-337).
3. zlecenia_seedream_sc7_sc8.py:249: „STATUS w. 106-105” (zepsuty zakres; stary 104-105 też zły).
4. ZLECENIA_sc7_sc8.json: 54 cytaty ≥27 nieaktualne, nieprzegenerowany.
5. Nieaktualne poza allowlistą: bramka_klatek.py:43 i media/E01_sc7/spec_sc7_flash480.json:472 („w. 370”→372), seedream README.md (w. 31, 70, 126), PROMPTY_PILOT_G.md, INWENTARZ_REF_sc7_sc8.md (w. 290–366), autobot/DECYZJE.md:1643.
6. Test UJ9-06/07 oczekuje „MARTA_SC2 brak pliku”, a plik już istnieje; przechodzi tylko dzięki limitowi słów.
7. Główne drzewo ma niezatwierdzone zmiany tych samych skryptów (PODPIECIE): ryzyko konfliktu.

## NASTĘPNY KROK
Final Control; osobny temat na porządek cytowań (pkt 2–6) i limit słów UJ9-06/07.

## DEPLOY/PUSH: NIE WYKONANO
