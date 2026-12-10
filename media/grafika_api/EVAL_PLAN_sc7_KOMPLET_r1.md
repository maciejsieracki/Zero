# EVAL PLAN-sc7-KOMPLET r1 (wytwór f10cf94)

**STATUS:** FAIL

**TEMAT:** PLAN-sc7-KOMPLET, runda 1, `docs/produkcja/grafika/PLAN_KOMPLET_sc7.md`.

**GOAL (ze zlecenia):** jeden plik planu z listą wszystkich 35 klatek sceny 7 (UJ8-*), dla każdej: stan, następny krok, zależności, wejścia/referencje, narzędzie, szacowany koszt i kolejność realizacji. Do tego doprecyzowanie właściciela: klatek przyjętych albo w toku u grafika nie powielać.

**ZMIANY:** tylko ten plik.

**TESTY (sprawdzone niezależnie):**
- (1) PASS. 35 wierszy zgodnych z INWENTARZ. Bilans 5/17/2/3/2/6 = 35.
- (2) FAIL. Plan wpisuje „brak” i „nasza generacja” przy klatkach, które są w kolejce grafika:
  - UJ8-28 (wiersz 33): POPRAWKI_PACZKA_01 (e89b437, maciejsieracki) mówi, że UJ8-25, -27 i -28 robi grafik według tabeli A. Grafik zrobił już UJ8-25 (bad0bba) i UJ8-27 (a2a15e7).
  - UJ8-24 S (wiersz 27): jest w łańcuchu dyspozycji grafika (5): 23 S → 23 K → 24 S (§3.8). Grafik prowadzi ją w swoim rejestrze jako K-010 (801b23d).
  - UJ8-03, -08, -15 S, -16, -17 S, -18 (wiersze 3, 8, 15, 17, 18, 20): pochodzą z paczki 02 grafika (de4b822), mają status „gotowy” w jego tabeli A, a PRZEKAZANIE pkt 2 kieruje FAIL do Obrony tego samego operatora. Wpis STATUS D „bez nowej wersji” stoi w sprzeczności z tą kolejką. Plan nie zapisał obu wartości, co narusza procedurę naprawczą.
  - Klatki KONIEC UJ8-07, -15, -17 i -27 (wiersze 7, 16, 19, 32) należą do tej samej tabeli A grafika.
  - Wiersze 10, 24, 29, 30 i 35: PRZEKAZANIE wymienia dokładnie tych pięć klatek jako „niezależnie przyjęte”, czyli „pięć zdjęć grafika” z ECHO-269. Plan wpisuje „brak”, a powinien „przyjęta”. Bilans 1/14/20 jest przez to błędny.
- (3) PASS z uwagą. Wszystkie zależności wskazują ID klatek i zgadzają się z macierzą 5.0. Wyjątek: UJ8-24 S → UJ8-23 K/S. Ta zależność jest spoza macierzy (tam „—”) i brakuje jej w sekcji 5.
- (4) PASS z uwagą. Przeliczyłem: 14 × 0,108 + 0,183 = 1,695 USD; budżet 5,988; wariant skrajny 6,750, nadwyżka 0,762. Pilot UJ8-16 ma wpisane 4 referencje, czyli 0,067 USD, a nie 0,075. Flash nie dostaje nic w trybie edycji z postaciami: UJ8-15 S i -24 S są warunkowe, zależą od DU-3.
- (5) PASS. Jeden plik dodany (111/0), bez sekretów, bez ID urządzeń, bez wieku liczbowego.
- (6) PASS. DIFF RAZEM = 0; skan: polecenie (błąd) 0.
- (7) PASS.

**BLOKADY:** DT-PILOT-sc7 (aaf63bc) już opiera się na tym planie. Pilot obejmuje UJ8-16, czyli klatkę z kolejki grafika.

**NASTĘPNY KROK:** Operator r2 poprawia:
- wiersze 3, 7, 8, 15–20, 27, 32 i 33: „w kolejce grafika”, obie wartości ze źródłami, koszt 0, nasza generacja dopiero po pisemnym potwierdzeniu u grafika;
- wiersze 10, 24, 29, 30 i 35: „przyjęta (lista grafika)”;
- sekcje 3 i 4: przeliczyć bilanse i koszt;
- sekcję 5: dopisać UJ8-24 S.

Orkiestrator wstrzymuje pilot UJ8-16, dopóki grafik nie potwierdzi, że go nie robi.

**DEPLOY/PUSH:** NIE WYKONANO
