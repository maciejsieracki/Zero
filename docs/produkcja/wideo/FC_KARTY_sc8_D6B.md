# FC — KARTY-sc8-D6B-telefon-biurkowy

Final Control, 2026-12-09. Wytwór: 8c3754e, c54609d, cacf422, f576db8. **Werdykt: ODRZUCONA** (tylko pkt 5; treść przechodzi).

1. **GOAL, ID, rundy.** ID i GOAL są te same w trzech ocenach i commitach. Licznik 3/3. OK.
2. **Rozszerzenie r2.** Sek. 4.3 (4. rząd, krzesło) oraz sek. 0 pkt 5, sek. 6 i nagłówki 23–28 dotyczą tylko powodu wstrzymania, z którego macierz BG-05 bierze status. Mieści się w GOAL. OK.
3. **Artefakty (sprawdzone samodzielnie).** Skrypt `check`: DIFF = 0. Mój grep trzech tabel (56 wierszy): identyczne. Pola „Dołącz” 30–45 zgodne z macierzą. Grep negacji: 19 promptów pozytywnych 30–45 i 3 w `_poprawki`, 0 trafień. `UJ7-01_start_v5`: przed konsolą Marty są 3 rzędy, za nią 1 rząd. Puste stanowisko po lewej, telefon na lewym końcu, krzesło odsunięte, zgodnie z A0.5. OK.
4. **Uwagi „poza tematem”.** (a) Prompty 23–28 w briefie łamią BG-04 dla sc. 7. Instrukcja je wyklucza, blok sc. 8 od nich nie zależy; osobny temat. (b) 11,46 s: karta wypełnia przerwę zmierzonymi efektami stemu v3 (UJ9-03). Tempo to decyzja o audio, nie o karcie. (c) Sek. 6: zapis „D2 … rozstrzygnięte ECHO-223” trzeba zsynchronizować z FC_REF_MALA_AGA, gdzie BG-01 rozdziela decyzję od odczytu. Bloki zostają wstrzymane.
5. **Allowlista — NIE.** Plikowo zgodne. Brak sekretów i identyfikatorów modeli. Skrypt używa tylko `re` i `sys`, bez sieci. Ale 8c3754e zmienia w briefie sekcje spoza przekazanej allowlisty i spoza rozszerzenia r2: sek. 0 (l. 6, pkt 2), sek. 1 (lista „Dołącz”), sek. 3 (wiersze Marta i Tomek), bloki B3/B4 (usunięte), sek. 7 i sek. 8. Zmiany są minimalne, ze śladami, wynikają z ECHO-224 i mieszczą się w GOAL, ale nie obejmuje ich żadna decyzja. Oceny sprawdzały tylko listę plików.

**Poprawka (bez zmian w plikach):** orkiestrator zapisuje w rejestrze rozszerzenie allowlisty na sekcje z pkt 5. Po tym wpisie FC przyjmuje temat bez nowej rundy. Licznik 3/3, więc decyzja należy do orkiestratora.
