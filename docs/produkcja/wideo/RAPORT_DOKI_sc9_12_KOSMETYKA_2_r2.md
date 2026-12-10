# Raport Operatora — DOKI-sc9-12-KOSMETYKA-2, runda 2

**Wejście:** zlecenie (sekcja „Runda 2”), FC 7faed5c (ODRZUCONA: N1, N2).

## Zmiany
Plik `docs/produkcja/DECYZJE_DO_WLASCICIELA_sc9-12.md`, tylko dwa dopiski przy Q38:
- wiersz tabeli Q38 (l. 36);
- sekcja Q38, akapit „Skutek wg ECHO-223” (l. 186).

Nowa treść: „wzorce A–D zatwierdzone (DEC l. 1271); UJ8-25, -27, -28 odblokowane (l. 1275, zawężone l. 1338); UJ8-24 KONIEC i UJ8-29 czekają na przyjęcie UJ8-24 START v2 (l. 1330, 1338)”. Ślad „[popr. … r2 …; było „…”]” zawiera pełny poprzedni tekst. Pozostałe zmiany r1 są nietknięte.

## Numery linii DEC (sprawdzone grepem/sed w r2)
- l. 1271: „ECHO-246 (2026-12-10, właściciel) — wzorce małej Agi A–D zatwierdzone”.
- l. 1275: „Klatki D2 sc7 (UJ8-24 KONIEC, -25, -27, -28, -29) są odblokowane do przygotowania.”
- l. 1330: „Status bloku 28 zostaje WSTRZYMANY do przyjęcia UJ8-24 START v2.”
- l. 1338: „Bloki 23 koniec i 28 (UJ8-24 KONIEC, UJ8-29) czekają na przyjęcie UJ8-24 START v2.”

N2 jest usunięte, bo fakt o wzorcach A–D przypisano teraz do l. 1271.

## Wpisy po l. 1338
Grep „UJ8-24 / 24 START / K-010 / blok 23” od l. 1339 do końca pliku daje jedno trafienie: l. 1356. To ODCZYT, który tylko wskazuje wykonawcę: „Od teraz to ona jest wykonawcą poprawek klatek: … UJ8-24 START v2 (K-010)”. Ten wpis nie przyjmuje UJ8-24 START v2, więc stan z l. 1338 nadal obowiązuje. Dlatego nie dopisałem go do arkusza.

## Testy
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) 0.

## Blokady
Brak.
