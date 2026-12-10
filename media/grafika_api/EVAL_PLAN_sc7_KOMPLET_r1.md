# EVAL PLAN-sc7-KOMPLET r1 (f10cf94)

**STATUS:** FAIL

**TEMAT:** PLAN-sc7-KOMPLET r1, `docs/produkcja/grafika/PLAN_KOMPLET_sc7.md`.

**GOAL (zlecenie):** jeden plik planu z listą wszystkich 35 klatek UJ8-*, dla każdej: stan, następny krok, zależności, wejścia/referencje, narzędzie, koszt, kolejność. Do tego doprecyzowanie właściciela: klatek przyjętych ani będących w toku u grafika nie powielamy.

**ZMIANY:** tylko ten plik.

**TESTY:**
- (1) PASS. 35 wierszy zgodnych z INWENTARZ, bilans 5/17/2/3/2/6 = 35.
- (2) FAIL. Plan oznacza jako „brak” i przydziela nam generację klatek, które są w kolejce grafika:
  - Wiersz 33, UJ8-28. POPRAWKI_PACZKA_01 (e89b437, maciejsieracki): UJ8-25, -27 i -28 robi grafik wg tabeli A. Dwie z nich już zrobił (bad0bba, a2a15e7).
  - Wiersz 27, UJ8-24 S. Jest w łańcuchu dyspozycji grafika (5) 23 S → 23 K → 24 S oraz w jego rejestrze K-010 (801b23d).
  - Wiersze 3, 8, 15, 17, 18, 20 (UJ8-03, -08, -15 S, -16, -17 S, -18). Pochodzą z paczki 02 grafika (de4b822) i mają status „gotowy” w jego tabeli A. PRZEKAZANIE pkt 2 kieruje FAIL do Obrony tego samego operatora. STATUS D podaje „bez nowej wersji”. Plan nie zapisał obu wartości, co narusza procedurę naprawczą.
  - Wiersze 7, 16, 19, 32 (klatki KONIEC UJ8-07, -15, -17, -27). To ta sama tabela A grafika.
  - Wiersze 10, 24, 29, 30, 35. PRZEKAZANIE wymienia dokładnie te pięć jako „niezależnie przyjęte”, czyli to „pięć zdjęć grafika” z ECHO-269. W planie stoi „brak”, więc bilans 1/14/20 jest błędny.
- (3) PASS z uwagą. Zależności wskazują ID klatek i są zgodne z macierzą 5.0. Wyjątek: UJ8-24 S → UJ8-23 K/S. W macierzy jest tam „—”, a sekcja 5 tego nie odnotowuje.
- (4) PASS z uwagą. Przeliczenie: 14 × 0,108 + 0,183 = 1,695 USD przy budżecie 5,988. Wariant skrajny 6,750, nadwyżka 0,762. Pilot UJ8-16 ma 4 referencje, czyli 0,067 USD, nie 0,075. Flash nie edytuje postaci: UJ8-15 S i -24 S są warunkowe, wg DU-3.
- (5) PASS. Jeden plik (111/0). Brak sekretów, ID urządzeń i wieku liczbowego.
- (6) PASS. DIFF RAZEM = 0, błąd skanu 0.
- (7) PASS.

**BLOKADY:** DT-PILOT-sc7 (aaf63bc) obejmuje UJ8-16, klatkę z kolejki grafika.

**NASTĘPNY KROK:** Operator r2:
- wiersze 3, 7, 8, 15–20, 27, 32, 33: „w kolejce grafika”, obie wartości, koszt 0, generacja dopiero po pisemnym potwierdzeniu grafika;
- wiersze 10, 24, 29, 30, 35: „przyjęta (lista grafika)”;
- sekcje 3–5: przeliczyć bilans, koszt i kolejność.

Orkiestrator wstrzymuje pilot UJ8-16 do potwierdzenia grafika.

**DEPLOY/PUSH:** NIE WYKONANO
