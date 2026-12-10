# FC GRAF-API-016: sekcja F (lista FIX dla Seedream)

Final Control, nie byłem Operatorem. Bez commita, bez płatnego API. Źródła: najnowsze FC/EVAL klatek, INWENTARZ, DECYZJE (origin @ 631a8b0, w tym 1d48255 i f3a3673, nowsze od zlecenia), POPR01, FC P01-b/c/d.

## WERDYKT: BLOCK
15 poprawek, część zmienia treść promptu. Dopiski „Korekta FC:” są na końcu sekcji F w STATUS (20 linii, 0 usunięć).

## 1. Zgodność i liczby
- 32 wiersze zgodne z INWENTARZEM: 20 FAIL + UJ8-14, UJ8-20 + 9 FAIL P01 + UJ8-29. Żadna klatka z obrazem bez odbioru nie została pominięta. UJ8-10, -22, -25, -26, -30, UJ9-15 (przyjęte) nie występują w F.
- Bilans 19 od nowa + 11 drobnych + 2 bez poprawki = 32, zgodny z tabelą.
- Wszystkie ścieżki plików (36 z natywnymi i DOWOD R5) istnieją w `git cat-file -e` w gałęzi produkcyjnej.
- Sprawdziłem ponad 30 przeliczeń HD↔nat. (x×0,8708, y×0,8713): wszystkie poprawne, jedno odchylenie: UJ8-27 pod stołem (z EVAL, nie z przeliczenia).

## 2. C i dopiski „zastąpiony”
Sześć dopisków (UJ8-12, -04, -27, -23, UJ9-17, UJ8-05-06) stoi pod właściwymi nagłówkami. `git diff 4482dfb~1 4482dfb`: 57 dopisanych linii, 0 usuniętych. Uwaga: UJ8-01, -02, -11, -21, UJ9-01 i sekcja D mają starszą treść bez wskaźnika do F.

## 3. Poprawki (15)
1. Wspólne: DO USTALENIA rozstrzygnięte (ECHO-253 pkt 1: obraz danej klatki + zaakceptowane referencje). „Dopis do B-228” to tylko propozycja FC-011. 1d48255 pkt 1: M10_mirrored i Marta bez referencji.
2. UJ8-02: nie dołączać UJ8-12 v3 (FAIL).
3. UJ8-21: nie dołączać UJ8-23 v2 (PORZADKI-05 r3 pkt 1); M10_mirrored brak.
4. UJ8-18: nie dołączać UJ8-16.
5. UJ8-11: P01 UJ8-12 odrzucona, nie wejście.
6. UJ8-15: rozstaw krzeseł nie jest zarzutem FC (EVAL: wtórne), tylko stolik.
7. UJ8-16: usta ≈30 px nie są powodem poprawki (48eb079, START przed oknem mowy 1,30 s, karta bez „usta małe”).
8. UJ8-17: krzesło Marka obok Very to UWAGA EVAL, nie zarzut FC.
9. UJ8-27: kubek rozstrzygnięty (f755fe2: kubek ze sztućcami); współrzędne pod stołem; M10_mirrored.
10. UJ8-29: dodane współrzędne stołu (OCENA P01-c).
11. UJ9-03: dodane y kartki (EVAL_P02_d).
12. UJ8-08: spojrzenia i położenie krzesła Very.
13. UJ8-12, UJ9-17: 1d48255 pkt 3 (edycja lokalna, nie Seedream); R4 jest w repo od f3a3673, czeka na EVAL/FC.
14. UJ8-14, UJ8-20: 1d48255 pkt 2 (wypadają z Seedream).
15. UJ8-23 KONIEC, UJ8-24, UJ8-29: kolejność wg PORZADKI-05 r3 pkt 3.

## 4. DO USTALENIA
Rozstrzygnięte: wspólne (ECHO-253 pkt 1), UJ8-02 i UJ8-21 (jw.), UJ8-16 (48eb079), UJ8-27 (f755fe2), UJ8-23 K/UJ8-24 (PORZADKI-05 r3), UJ9-17 (1d48255 pkt 3, f3a3673), UJ9-03 (POPR01 r4, nowa klatka).
Otwarte (realne): Pałac Kultury w oknie UJ9-04/-05/-10 (właściciel, brak w DECYZJE); UJ9-10 „eksport” (FC P01-d) wobec „nowa klatka” (POPR01 r4); pomiar rozstawu krzeseł UJ8-15 (f1a8ded); zdjęcie wstrzymania UJ8-29 przez ECHO-254.

## 5. Obrazy
Nie oceniałem od nowa; żaden wiersz nie zaprzeczył FC na tyle, by otwierać wycinek.
