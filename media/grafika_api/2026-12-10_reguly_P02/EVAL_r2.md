# EVAL r2 — GRAF-API-003-reguly-P02 (Evaluator, adwokat diabła)

Oceniany commit: 4418fda (baza d366f65, runda 1 = 29998be). Ocenę zrobiłem przed lekturą RAPORT_OPERATOR_r2.md.

## WERDYKT: **FAIL** (jedna poprawka merytoryczna w trzech miejscach: próg ×1,5 w K-49 / B-241 / §11)

## Punkty

**1. Poprawki z EVAL_r1: TRUE.**
- `\|` jest w K-49 (checklisty) i B-241 (rejestr). W §11 instrukcji tekst stoi poza tabelą, więc nie ma to znaczenia.
- Licznik: suma kategorii nad „Razem” wynosi 238, wiersz GRAF-API-003 (4) stoi pod nim, a „Razem po dopisie” to 242. Policzone skryptem. W rejestrze są 242 wiersze B-, bez duplikatów.
- Wzorzec stanu B to opis z briefu (blok 18, l. 706) i karta P2 §3. Wpisano „Wzorcem nie jest żadna klatka z BLOCK”.
- Początek stanu B sprawdziłem sam. Karta P2 l. 220: „UJ8-02: … → stan B”, potem stan B do UJ8-19. Brief l. 125 mówi „stan A tylko w UJ8-01; od UJ8-02 stan B”, a l. 286 (blok 2): „tablica w stanie A na starcie”. Zapis „A w UJ8-01 i na starcie UJ8-02, przejście w klipie, B od końca UJ8-02 do UJ8-19” jest zgodny z oboma źródłami.
- Zakres zakazu: „skala > 1” usunięto, a brzmienie decyzji przywrócono. Próg opisuję w pkt 4.
- Metoda interpolacji: PIL `L`, Lanczos w obu krokach, 1920×1080 → 1280×720 → 1920×1080. Odtworzyłem pomiar na 16 klatkach P02: UJ8-21 0,394, UJ9-15 0,294, UJ9-17 0,295, natywne 0,744–2,052. Wyniki są zgodne.
- B-230 jest wpisane jako pokrewne przy B-240.

**2. Tylko dopisy: TRUE.** `git diff d366f65 4418fda -- docs/ | grep '^-[^-]'` jest puste (0 wierszy).

**3. Kolumny tabel: TRUE.** Skrypt pomija `\|` i porównuje każdy dodany wiersz z nagłówkiem swojej tabeli. Rejestr: 8 wierszy, 0 błędów. Checklisty: 13 wierszy, 0 błędów.

**4. Próg ×1,5: FALSE.**
- Źródło liczby: FC_P02 l. 75 (NOWY-3): „nie powiększaj ponad skalę ustaloną przez właściciela (do decyzji każda skala > ×1,5 = ryzyko w raporcie)”. Dla FC ×1,5 to tymczasowa granica **ryzyka**, którą ma rozstrzygnąć właściciel, a nie definicja „małego wycinka” i nie próg BLOCK.
- f1a8ded nie podaje liczby. Zapis nie przeczy decyzji wprost, ale Operator przedstawia własny odczyt jako wynikający ze źródła. Powinien to oznaczyć jako odczyt roboczy do potwierdzenia przez orkiestratora.
- „Skala 1 < s ≤ ×1,5 nie jest BLOCK (FC_P02 p. 4)”: FC p. 4 („samo przeskalowanie nie jest FAIL”) dotyczyło skali ×1,667 i powstało **przed** f1a8ded. Nie jest więc źródłem dla przedziału ≤ ×1,5.
- „Rekord ECHO-215 … obowiązkowy” dla s ≤ ×1,5 ma źródło: checklisty §5, Dowód pkt 1 „Dwa tory” (l. 199) wymaga prostokąta, skali i metody przy każdej różnicy natywny/eksport. Odnośnik jest jednak zły, bo Operator cytuje FC p. 4.
- „Wpis ryzyka w raporcie obowiązkowy” dla s ≤ ×1,5 **nie ma źródła**. FC_P02 wymaga wpisu ryzyka dla s **> ×1,5**, a Operator odwrócił kierunek. To treść dodana bez źródła, więc wynik to FAIL.

**5. Sprawdzalność na obrazie: TRUE.**
- K-47: wycinek ×3 sprawdzany z opisem stanu B, zestawienie wycinków wszystkich klatek stanu B.
- K-48: pomiar x głowy i próg ½ szerokości.
- K-49: skala z rekordu i test Lanczos z progiem 0,5.
- K-50: wyszukanie wpisów i obejrzenie wycinka.
- K-51: pomiar w px.
- K-52: lista plików i `sha256sum -c`.
- Uwaga: UJ8-01 jest wstrzymana, więc element „prostokąty” w K-47 daje dziś WAIT. Jest to zapisane jawnie.

**6. Spójność: TRUE.**
- Liczniki są spójne (pkt 1).
- K-47…K-52 i B-239…B-242 występują bez duplikatów.
- grep dodanych wierszy (`lat|years|token|api key|secret|hasł`) daje 0 trafień.
- `--stat`: 3 pliki docs z allowlisty i media/ tego tematu. Pliki w 2026-12-10_weryfikacja_P02 pochodzą z GRAF-API-002 (2031710, a22456e), nie od tego Operatora. Brief, karty i autobot/ są bez zmian.

**7. GOAL raportu: TRUE z uwagą.** „GOAL: bez zmian względem r1” odsyła do zgodnego GOAL z r1, ale nie powtarza treści. Raport znowu podaje „bez commita”, choć zmiany są w 4418fda (kosmetyczne). Raport r2 potwierdza moje ustalenia: metoda się zgadza, a pkt 5 raportu zawiera błąd opisany w moim pkt 4.

## Poprawka wymagana (minimalna, tylko własne dopisy Operatora)

W trzech miejscach: `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` K-49 (kolumna „Jak sprawdzić”), `docs/produkcja/REJESTR_BLEDOW_E01.md` B-241 (kolumna „Test / dowód”) i `docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md` §11 B-241 („WERYFIKACJA — sprawdź”). Zdania od „Za „mały wycinek” przyjmij…” do „…są obowiązkowe.” zastąp tekstem:

> Za „mały wycinek” przyjmij roboczo skalę > ×1,5 (odczyt GRAF-API-003 do potwierdzenia przez orkiestratora: f1a8ded nie podaje liczby; FC_P02 p. 7 NOWY-3 wskazuje skalę > ×1,5 jako ryzyko do decyzji właściciela; przypadki P02: ×2 i ×1,667). Przy każdej skali > 1 wymagany jest rekord transformacji (prostokąt, skala, metoda, SHA pliku natywnego) wg §5 „Dowód” pkt 1 „Dwa tory” (ECHO-215); jego brak lub brak pliku natywnego = BLOCK dowodu (K-52).

## Zalecane (nie blokują)

- Raport: wpisać GOAL dosłownie i zamienić „bez commita” na numer commita.

DEPLOY/PUSH: NIE WYKONANO
