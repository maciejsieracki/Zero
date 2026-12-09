# FC — KARTY-sc8-D6B-telefon-biurkowy

Final Control, 2026-12-09. Wytwór: 8c3754e, c54609d, cacf422, f576db8. **Werdykt: ODRZUCONA** (tylko pkt 5; treść przechodzi).

1. **GOAL, ID, rundy.** ID i GOAL są te same w trzech ocenach i commitach. Licznik 3/3. OK.
2. **Rozszerzenie r2.** Sek. 4.3 (4. rząd, krzesło) oraz sek. 0 pkt 5, sek. 6 i nagłówki 23–28 dotyczą tylko powodu wstrzymania, z którego macierz BG-05 bierze status. Mieści się w GOAL. OK.
3. **Artefakty (sprawdzone samodzielnie).** Skrypt `check`: DIFF = 0. Mój grep trzech tabel (56 wierszy): identyczne. Pola „Dołącz” 30–45 zgodne z macierzą. Grep negacji: 19 promptów pozytywnych 30–45 i 3 w `_poprawki`, 0 trafień. `UJ7-01_start_v5`: przed konsolą Marty są 3 rzędy, za nią 1 rząd. Puste stanowisko po lewej, telefon na lewym końcu, krzesło odsunięte, zgodnie z A0.5. OK.
4. **Uwagi „poza tematem”.** (a) Prompty 23–28 w briefie łamią BG-04 dla sc. 7. Instrukcja je wyklucza, blok sc. 8 od nich nie zależy; osobny temat. (b) 11,46 s: karta wypełnia przerwę zmierzonymi efektami stemu v3 (UJ9-03). Tempo to decyzja o audio, nie o karcie. (c) Sek. 6: zapis „D2 … rozstrzygnięte ECHO-223” trzeba zsynchronizować z FC_REF_MALA_AGA, gdzie BG-01 rozdziela decyzję od odczytu. Bloki zostają wstrzymane.
5. **Allowlista — NIE.** Plikowo zgodne. Brak sekretów i identyfikatorów modeli. Skrypt używa tylko `re` i `sys`, bez sieci. Ale 8c3754e zmienia w briefie sekcje spoza przekazanej allowlisty i spoza rozszerzenia r2: sek. 0 (l. 6, pkt 2), sek. 1 (lista „Dołącz”), sek. 3 (wiersze Marta i Tomek), bloki B3/B4 (usunięte), sek. 7 i sek. 8. Zmiany są minimalne, ze śladami, wynikają z ECHO-224 i mieszczą się w GOAL, ale nie obejmuje ich żadna decyzja. Oceny sprawdzały tylko listę plików.

**Poprawka (bez zmian w plikach):** orkiestrator zapisuje w rejestrze rozszerzenie allowlisty na sekcje z pkt 5. Wtedy FC przyjmuje temat bez nowej rundy (licznik 3/3).

## Ponowna kontrola (nota orkiestratora f9cf85b)

**Werdykt: ODRZUCONA** (nota jest niepełna; treść bez zarzutów).

- **Pokrycie.** Porównałem `git show 8c3754e` z notą. Nota obejmuje sek. 0, 1, 3, 7, 8 i B3/B4. Nie obejmuje trzech miejsc, które 8c3754e też zmienił. Moja lista w pkt 5 ich nie miała, to mój błąd. Brakuje: (1) nagłówka pliku, l. 6 (liczba obrazów bazowych, przed sek. 0); (2) sek. 4.3 poza geometrią sali (referencje, układ, ciągłość), bo rozszerzenie r2 dotyczyło tylko geometrii; (3) sek. 6, wierszy D6, D7 i D9, bo rozszerzenie r2 dotyczyło tylko powodu wstrzymania (D2).
- **GOAL.** Wszystkie zmiany to wykonanie ECHO-224 i ECHO-225. Jedyny wyjątek to dopisane w sek. 8 „-223”, wpis na liście źródeł bez zmiany treści. Nic nie wykracza poza GOAL.
- **Poprawka.** Dopisać do noty (1)–(3). Po tym wpisie FC przyjmuje temat.

## Ponowna kontrola 2 (nota 81a5a91)

**Werdykt: PRZYJĘTA.**

Sprawdziłem skryptem: `git diff -U0 8c3754e~1 8c3754e` briefu, każdą zmienioną linię przypisałem do nagłówka sekcji, potem odjąłem bloki 30–45 i wstawkę 5.0. Zostały: nagłówek l. 6; sek. 0 (l. 12); sek. 1 (l. 26); sek. 3 (l. 111–112); sek. 4.3 (l. 135–138); B3 i B4; sek. 6 (l. 1385–1388 = D6, D7, D9); sek. 7 (l. 1394, 1397); sek. 8 (l. 1405). Nota z f9cf85b i 81a5a91 obejmuje każdą z tych pozycji. Nie ma zmian, których nota nie obejmuje. Treść mieści się w ECHO-224 i ECHO-225. Wyjątkiem jest „-223” na liście źródeł, ujęte w nocie. Temat przyjęty.
