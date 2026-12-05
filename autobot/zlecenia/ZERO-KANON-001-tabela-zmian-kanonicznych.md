# ZERO-KANON-001-tabela-zmian-kanonicznych

WYZWALACZ:  decyzje wlasciciela ECHO-050..058 i ECHO-060 (2026-12-05, odpowiedzi 1A, 2A, 3B, 4A, 5A, 6A, 7A, 8A, 9A, 11A); ECHO-045 (E01/E02 podstawa produkcji z wyjatkiem rozstrzygnietych decyzji).
GOAL:       Istnieje zweryfikowany plik `docs/produkcja/kanon/KANON_ZMIANY_E01_E02.md`: wiazaca tabela zmian kanonicznych E01/E02 wynikajacych z decyzji ECHO-050..058 i ECHO-060 (pyt. 1-9 i 11): dla kazdej decyzji lista miejsc w scenariuszach i plikach produkcyjnych (plik, linia, cytat), minimalne nowe brzmienie oznaczone PROPOZYCJA ZMIANY, mapa wplywu na pliki produkcyjne i sprawdzenie konfliktow miedzy decyzjami; scenariusze nie sa zmieniane.
KONIEC:     PRAWDA gdy scenariusze S-K1..S-K7 z `autobot/SCENARIUSZE.md` (sekcja "Temat ZERO-KANON-001-tabela-zmian-kanonicznych") przechodza; zadna zmiana poza allowlista.

WEJSCIA (tylko odczyt; hierarchia: decyzje ECHO-050..058, ECHO-060 > scenariusze E01/E02 `_rev` > raporty analizy i dokumenty produkcyjne):
 - `autobot/DECYZJE.md` — ECHO-045, ECHO-050..058, ECHO-060 (cytaty i odczyty), ECHO-061 (wypelnienia: nie dotyczy tego tematu);
 - `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`, `ZERO_mini_serial_E02_EWA_rev.md`, `MANIFEST.sha256`; E03 tylko odczyt, bez analizy (G7);
 - `docs/analiza/ZERO-ANALIZA-001-*` i `-002-*` (raporty, tabele scen), `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/` (raport, tabela_rozbieznosci);
 - pliki produkcyjne: `docs/produkcja/ujecia/UJ*.md`, `docs/produkcja/pakiet/A0*.md`, `E01_rejestr_decyzji_kanonicznych.md` (tylko odczyt; niektore sa jeszcze w rundzie, nie zmieniaj ich);
 - kopia archiwum /tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/ (przed odczytem sprawdz `find -size 0`) i pliki wgrane przez wlasciciela w /root/.claude/uploads/3337db06-529b-5b00-81d6-a0a7013a451d/ (tylko odczyt, nie uruchamiaj skryptow).

ZADANIE: utworz plik `docs/produkcja/kanon/KANON_ZMIANY_E01_E02.md` (po polsku; nazwy techniczne bez znakow diakrytycznych; ewentualne nowe brzmienia napisow i kwestii dodatkowo po angielsku tylko, jesli plik sceny ma je w EN). Struktura: naglowek (ID tematu, data 2026-12-05, zakres, zrodla z hashami SHA-256, legenda: PROPOZYCJA ZMIANY, BRAK DANYCH, DO_DECYZJI, WYLICZENIE); jedna sekcja na decyzje w kolejnosci ECHO-050, -051, -052, -053, -054, -055, -056, -057, -058, -060: (a) tresc decyzji doslownie z DECYZJE.md; (b) tabela miejsc zmian: plik, linia, cytat aktualny (do 25 slow), nowe brzmienie jako PROPOZYCJA ZMIANY (minimalne), uzasadnienie wynikajace z decyzji; (c) wplyw na pliki produkcyjne (lista z licznikami); (d) uwagi (np. E03 wymaga zgodnosci przy pyt. 3 i 8). Na koncu: sekcja "Konflikty miedzy decyzjami" (S-K7), "Kolejnosc wdrozenia" (jak wlaczyc zmiany do plikow scen i kiedy edytowac `scenariusze/`: po zamknieciu plikow produkcyjnych, z backupem G4) oraz "Co jeszcze dolozyc".
Znaczenie decyzji: 1A Aga w E02 sc. 3 rozpoznaje oboje rodzicow; 2A jedna os (P2 Vera 35, P3 Vera 49, rok tylko jesli wynika ze zrodel, inaczej wzor wzgledny i BRAK DANYCH — rok terazniejszosci jest nadal otwarta decyzja); 3B Wolska = Anna 51 lat, zmiana w E02; 4A Pawel umiera T0 04:14, naglowki sc. 12-13 przesuniete, Dabrowski z ujeciem z Vera; 5A przebudowa montazy 1 i 7 w E02; 6A prolog E02 = T+9 ze zdaniem o zgubionym kursie; 7A zasada "bez mezczyzn" w E02 (wyjatki: zmarli z E01, zdjecia); 8A w E02 "oddzwonie rano", przyjecie w E03; 9A E01 = 60 min z czolowka i Scena 15; 11A Karolina = ciemne wlosy do ramion, zielona kurtka (zmiana A03 i innych plikow, gdzie jest "jasne wlosy"). Szczegolowe brzmienie opcji bierz z DECYZJE.md i z raportow analizy; nie dopisuj wlasnych.

REGULA PRZECIW SAMOOSZUKIWANIU:
 - Zakaz dopisywania faktow kanonu (imion, dat, zdarzen, dialogow) ponad decyzje; nowe brzmienia tylko jako PROPOZYCJA ZMIANY, minimalne (G2, G3).
 - Kazde miejsce ma plik, linie i doslowny cytat; liczby (wystapienia kluczowych slow) licz grepem, nie z pamieci.
 - Sprzecznosci miedzy decyzjami lub zrodlami zapisuj z dwoma cytatami i DO_DECYZJI; nie rozstrzygaj.
 - Zakaz edycji `scenariusze/`, plikow wejsciowych i plikow poza allowlista; zakaz sieci, kont, kluczy; skrypty pomocnicze tylko w scratchpadzie; pisz plik etapami.
 - Zakaz rankingu narzedzi (ECHO-027); narzedzie docelowe Seedance 2.5 (ECHO-048).

PROCEDURA NAPRAWCZA PRZY FAIL: Evaluator numeruje zarzuty (miejsce, punkt listy, reprodukcja); Operator (w obronie) odpowiada PRZYJMUJE/ODRZUCAM z dowodem; po werdykcie NAPRAW poprawia tylko wskazane miejsca.

ALLOWLISTA:
  - `docs/produkcja/kanon/KANON_ZMIANY_E01_E02.md` (nowy plik)
ZAKAZANE BEZWZGLEDNIE: `scenariusze/`, `autobot/`, `docs/analiza/`, `docs/research/*`, `docs/audiobook/`, `docs/proces/`, `docs/przeglad-2026-11-27/`, `docs/rozbieznosci/`, wszystkie inne pliki `docs/produkcja/` (tylko odczyt), pliki wejsciowe (uploads, archiwum), polecenia git zmieniajace stan (poza rola Integration), sekrety, siec.

MIEJSCE PRACY: `docs/produkcja/kanon/`
BAZA:          HEAD galezi roboczej
OBIEG:         Operator -> Evaluator (10 punktow) -> Obrona przy zarzutach -> Final Control (per zarzut) -> Integration (osobny commit na temat)

RUNDA: rundy 1-3 z 3, Sonnet 5.5 (ECHO-042); licznik w rejestrze aktualizuje orkiestrator po zakonczeniu workflow.
