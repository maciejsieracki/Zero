# OCENA — PORZADKI-sc7-sc8-kosmetyka, runda 3/3

Evaluator. Commit `ad7033f`. Zakres r3 wg `FC_PORZADKI_sc7_sc8.md`. **WERDYKT: FAIL**

| # | Punkt | Wynik | Dowód (sprawdzone samodzielnie) |
|---|---|---|---|
| 1 | UJ8-23 krzesło | TAK | Karta w. 457: 3,90–5,26, ślad „było 3,90–5,30”. Oś `os_v6.json` daje 3,90–5,26. |
| 2 | UJ8-15 kartki | **sprzeczne** | W osi efekt kończy się 5,06, ale `out_s` ujęcia UJ8-15 wynosi 5,0, więc koniec wypada już w UJ8-16. ECHO-222 (Q86 A) ustaliło: „koniec kartek wg sygnału (ok. 4,2 s, w obrębie out 5,0)”. Nawias „3,46–5,06, słyszalny do ok. 4,2” zamienia liczbę ustaloną przez właściciela na liczbę z osi, która wychodzi poza out. Zmiana leży też poza allowlistą (karta: tylko UJ8-17, -20, -23) i poza zakresem r3 z FC. Sek. 6 oznacza ten wiersz „tak”, choć 5,06 > out 5,0. |
| 3 | Pozostałe nawiasy karty sc7 | zgodne | Mój skrypt (oś → s klipu, wszystkie 26 efektów v6): UJ8-20 kartka 2,38–3,08 (szczyt 2,52 = kontrola); UJ8-23 kartki 3,46–4,26, krzesło 3,90–5,26. Innych nawiasów z czasem efektu w karcie nie ma. |
| 4 | Sek. 6 | TAK (poza UJ8-15) | Jedna metoda: kolumna z osi JSON. Jest zdanie o źródle i osobna kolumna „Kontrola”. 16 wierszy osi = moje przeliczenie `os_v6`/`os_v3`. Ślad „było” jest kompletny: stary opis metody i stare wartości wszystkich 16 wierszy. |
| 5 | Paczka | TAK | `OPIS` bez `UJ7-02` (0 trafień). INDEKS w ZIP = INDEKS w repo. Lista ZIP względem INDEKS: diff 0. „B3”: 0 trafień w INDEKS, skrypcie, ZIP i jego INDEKS. ZIP: 27 987 113 B (< 90 MB). |
| 6 | Allowlista / sekrety | częściowo | Sek. 6 i `OPIS` mieszczą się w zakresie z FC. Karta UJ8-15 jest poza allowlistą (pkt 2). Sekretów i identyfikatorów modeli w diffie: 0. |

## Dlaczego FAIL
GOAL (UJ8-17/20/23, B3) jest spełniony. Runda wprowadziła jednak nową sprzeczność: z decyzją właściciela ECHO-222 i z out ujęcia UJ8-15. Zrobiła to poza allowlistą i bez pytania. Wynik oparty na osi nie może po cichu nadpisać decyzji właściciela.

## Naprawa (wymaga decyzji, rundy wyczerpane)
- W karcie UJ8-15 przywrócić „3,46–4,22 (sygnał, ECHO-222)”. Oś można podać tylko jako dopisek: „oś 3,46–5,06, ucięta na out 5,0”.
- W sek. 6, w wierszu UJ8-15, oznaczyć, że koniec według osi wykracza poza out.

**Najsłabsze ogniwo:** UJ8-15, 5,06 > out 5,0 wbrew ECHO-222.
**BLOKADY:** temat po 3/3 rundach. Dalej decyduje właściciel (ABC).
