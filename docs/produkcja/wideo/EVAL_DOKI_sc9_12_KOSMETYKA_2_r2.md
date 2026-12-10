# EVAL — DOKI-sc9-12-KOSMETYKA-2, runda 2

**Oceniany commit:** 812f68b. **Werdykt: PASS-WITH-NOTES**

## Sprawdzenia
1. **Zakres diffu:** zmienione są 2 pliki. W `DECYZJE_DO_WLASCICIELA_sc9-12.md` zmieniły się tylko 2 linie: wiersz tabeli Q38 (l. 36) i akapit „Skutek” w sekcji Q38 (l. 186). Doszedł też raport r2. Oba dopiski mają ślad „było „…”” z pełnym tekstem r1. OK.
2. **Linie DEC, odczytane w tej ocenie:**
   - l. 1271: nagłówek ECHO-246, „wzorce małej Agi A–D zatwierdzone”.
   - l. 1275: odblokowanie UJ8-24 KONIEC, -25, -27, -28, -29.
   - l. 1330: „blok 28 … WSTRZYMANY do przyjęcia UJ8-24 START v2”.
   - l. 1338: sygnał D2 obejmuje UJ8-25, -27, -28, a UJ8-24 KONIEC i UJ8-29 czekają.
   Każdy fakt w dopisku ma swoją linię. OK.
3. **Wpisy po l. 1338:** UJ8-24/UJ8-29 pojawiają się tylko w l. 1356. To ODCZYT, który wskazuje wykonawcę, a nie przyjęcie. W STATUS UJ8-24 START ma stan „ODRZUCONA (FC P01-b)” i „WSTRZYMANA” (w. 204, 323), a UJ8-29 ma stan „WSTRZYMANA” (w. 206, 325, 370). Bramka ODBIORY ma 6 wpisów: UJ8-22, -25, -26, -30, -10, UJ9-15. UJ8-24 wśród nich nie ma. Stan z l. 1338 nadal obowiązuje. OK.
4. **Reszta pliku:** w sek. 6, przy Q39 ani nigdzie indziej nie ma zapisu o odblokowaniu D2 bez zawężenia. OK.
5. **Kontrole:** macierz DIFF RAZEM = 0, skan polecenie (błąd) 0. OK.

## Uwagi (nie blokują)
- **N1.** Słowo „odblokowane” dla UJ8-27 jest zgodne z DEC l. 1338. STATUS (w. 205, 324) podaje jednak FAIL 2/5 i WAIT na ciągłość z UJ8-24 v2. Odblokowanie oznacza więc sygnał do przygotowania, a nie gotowość klatki.
- **N2.** UJ8-25 START v2 jest już PRZYJĘTY (DEC l. 1348, bramka). Dopisek opisuje stan sprzed tego przyjęcia. Nie ma tu sprzeczności.
- **N3.** W tekście bazowym zostało „następny krok: obraz wzorcowy … do akceptacji”. Ślad jest poprawny, a dopisek prostuje stan.
