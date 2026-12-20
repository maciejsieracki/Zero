# ZERO — wybory trwale i granice nienaruszalne

## Parametry procesu

| Parametr | Wartosc | Skad |
|---|---|---|
| Limit rund na temat | 3 | domyslny bezpieczny; orkiestrator decyduje i informuje |
| Limit objetosci raportu terminalnego | 400 slow (wytwor w pliku nie jest limitowany) | domyslny |
| Pula tematow rownoleglych | 2 | ECHO-002 |
| Etapy w ID tematow | BAZA, ANALIZA, RESEARCH, PROCES | orkiestrator, informacja |
| Modele | Opus 5.5 dla Operatora, Evaluatora i Final Control | ECHO-006 |
| Prog zwisu (ZWIS) | 40 min bez zadnego postepu; orkiestrator sprawdza przebieg zamiast restartowac | orkiestrator, informacja |
| Jezyk dokumentow | polski; nazwy techniczne, pola i sciezki po angielsku bez diakrytykow | orkiestrator |
| Miejsce pracy | `docs/analiza/<ID>/` (jedna przestrzen na temat); import: `scenariusze/` | orkiestrator |
| Baza | HEAD galezi `claude/friendly-franklin-mn4e88` (po imporcie: commit z hashami) | ECHO-001 |
| Integracja | commit orkiestratora + push na galaz robocza | ECHO-004 |
| Backup i odtworzenie | historia git; przed kazda zmiana scenariusza osobny commit-kopia | handoff 2026-10-11 |

## Granice nienaruszalne (naruszenie = natychmiastowy FAIL)

Zrodlo: zasady wlasciciela z handoffu 2026-10-11 i z rozmowy. **Do potwierdzenia przez wlasciciela jednym zdaniem; zmiana wymaga ECHO.**

- **G1** Zaden plik w `scenariusze/` nie zmienia sie w tematach analizy (hash przed i po).
- **G2** Tresci dialogow nie zmieniamy samowolnie; propozycje nowego brzmienia sa wylacznie w raporcie i oznaczone PROPOZYCJA (ECHO-003).
- **G3** Kanon (postacie, fakty, os czasu) rozstrzyga wylacznie wlasciciel; analiza proponuje warianty, nie rozstrzyga.
- **G4** Backup przed kazda zmiana scenariusza (w temacie poprawek).
- **G5** Zadnych wartosci sekretow w zapisach; push tylko na galaz robocza w `origin` (ECHO-004).
- **G6** Materialy zrodlowe (paczka `Zero.rar`, wewnetrzne ZIP-y) nie sa modyfikowane.
- **G7** Poza zakresem: E03, Planify, pliki spoza allowlisty tematu.

## Zasady oceny klatek graficznych (ECHO-290, ECHO-291; polecenie wlasciciela 2026-12-11)

Obowiazuja Evaluatora, Final Control i orkiestratora przy kazdej klatce. Zrodlo: polecenie wlasciciela („Zapisz sobie to w zasadach”).

- **Nie poprawiamy wszystkiego bez konca.** Orkiestrator sam rozstrzyga kwestie, ktore nie zmieniaja wygladu pomieszczen ani osob (decyduje i informuje, nie pyta).
- **Ciaglosc pomieszczen — do zachowania:** uklad i rozmieszczenie mebli, okna, drzwi, elementy stale i wazne (kolory scian, zaslony/firanki, podloga, wykonczenie). Widz nie moze zauwazyc, ze to inne pomieszczenie.
- **Wolno sie roznic:** drobne wyposazenie dodatkowe (kubki, papiery, drobne przedmioty, dolozone rzeczy).
- **Ciaglosc osob:** rozpoznawalnosc, wyglad, stroj i anatomia zachowane.
- **Pomijalne (uwaga kosmetyczna, PWN — nie FAIL/ZWROT, bez kolejnej platnej rundy):** skala i kadr, odleglosc postaci od mebli, drobna mimika, gest i kierunek wzroku, odchylenia od karty w tych kwestiach.
- **Powod kolejnej rundy:** wylacznie niespojnosc pomieszczenia (wg listy wyzej), wady anatomii lub nierozpoznawalna postac.
- **Po wyczerpaniu rund (ECHO-280)** orkiestrator przyjmuje wariant najlepszy ciagloscia i informuje wlasciciela; bez cichego resetu licznika.
- **Do wlasciciela trafiaja tylko:** zmiana wygladu pomieszczenia lub osoby (nowy kanon wygladu), pieniadze, prawo, zakres.

## Czego swiadomie nie robimy

Nie poprawiamy scenariuszy w analizie; nie analizujemy E03; nie generujemy wideo; nie budujemy budzetu; nie gonimy parytetu z cudzymi narzedziami. Pomysl spoza GOAL = nowy temat, nie poszerzenie allowlisty.

## Wybory otwarte

| # | Wybor | Stan |
|---|---|---|
| 1 | Decyzje kanoniczne D4-D16 (Wolska, Zofia, reveal Agi, os milczenia Ares, metraz...) | otwarte, do podjecia po raportach analizy |
| 2 | Kanal i model wydania serialu | otwarte |
| 3 | Potwierdzenie granic G1-G7 jednym zdaniem | oczekuje na wlasciciela |

## Kontekst przy każdym zdjęciu pokazywanym właścicielowi (ECHO-306, 2026-12-11)
- **Polecenie właściciela:** „W ogóle do każdych zdjęć powinieneś mi kontekst pokazywać. Jak mam ocenić zdjęcie i co tam jest dobrze, a co źle, jak nie znam kontekstu? Ja nie mam scenariusza w głowie.”
- **Zasada:** każde zdjęcie wysyłane właścicielowi do oceny dostaje krótki kontekst: kto jest w kadrze, co dzieje się w scenie i co widz ma poczuć, jak ma wyglądać wg karty, na co patrzeć (co ma być, czego nie ma być), oraz co w obrazie jest dobrze, a co źle. Zwykły język, bez ścieżek i ID w zdaniach. Czego nie ma w źródłach, zapisujemy jako „brak w źródłach”.

## Opis zlecenia (prompt) przy każdym zdjęciu pokazywanym właścicielowi (ECHO-307, 2026-12-11)
- **Polecenie właściciela:** „Proszę o podanie zawsze opisu tego, co podajecie do generatora zdjęć, żebym wiedział, jakie było oczekiwanie, i wtedy mogę ocenić, czy to jest zgodne, czy nie, czy przepuszczamy.”
- **Zasada:** do każdego zdjęcia wysyłanego właścicielowi do oceny dołączam polskie streszczenie tego, co zamówiono u generatora (kto, gdzie, poza, światło, kadr, czego unikać, które obrazy odniesienia), oraz informację, który model i która runda. Pełny tekst zlecenia (prompt) leży w pliku meta obok obrazu i podaję go na życzenie. Streszczenie idzie razem z kontekstem z ECHO-306.

## Najpierw poprawka lokalna, potem płatna generacja (ECHO-309, 2026-12-11)
- **Polecenie właściciela:** „Jeżeli możesz coś lokalnie poprawić, to spróbuj poprawić i daj ponownie do oceny. Wtedy nas to mniej kosztuje. Być może walidacja zaakceptuje poprawkę bez generowania nowego zdjęcia. Zapisz do zasad.”
- **Zasada:** gdy obraz ma wadę, którą da się usunąć retuszem lokalnym (0 USD, nowy plik `_lokalny`, bez nadpisywania), najpierw robię retusz i oddaję go do niezależnej oceny (Evaluator, potem właściciel). Płatna runda generatora dopiero, gdy retusz odpada albo ocena go odrzuci. Retusz anatomii (dłonie, palce, twarz) próbuję też lokalnie; jeśli wychodzi nienaturalnie, zgłaszam właścicielowi wybór, nie generuję na własną rękę.

## Pełna ścieżka AutoBot dla każdego wytworu (ECHO-314, 2026-12-11)
- Wszystko: Operator → Evaluator → Final Control → włączenie. Dotyczy zdjęć, filmów, scenariuszy, kart, wytycznych, skilli, rejestrów. Bez niezależnej oceny wytwór ma status „niezatwierdzony” i nie jest używany przez innych agentów.

## Retusz → ocena → dopiero potem pytanie (ECHO-316, 2026-12-11)
- Nie pytam właściciela o wadę, którą da się naprawić lokalnie. Retuszuję, oddaję do niezależnej oceny; pytam (A/B/C: kolejna generacja lub akceptacja) tylko po negatywnym werdykcie albo po wyczerpaniu retuszu.

## Format pytań do właściciela (ECHO-347, 2026-12-11)
- Każde pytanie: „P<n> · Scena <numer filmowy> · <m:ss> (wersja filmu) — treść”; numer sceny filmowy (nie numer ujęcia/karty), czas w wersji, którą właściciel ma; przy całej scenie „cała scena”, przy kilku momentach wszystkie czasy.
- Wiele pytań naraz = jedna numerowana lista; opcje A/B/C pod numerem pytania, z dwoma argumentami za i dwoma przeciw oraz rekomendacją; odpowiedź zapisywana „P<n> = <litera>”. Odpowiedź bez numeru przy kilku otwartych pytaniach — dopytuję, nie zgaduję.

## Modele językowe wg ról (ECHO-355)
- Evaluator i Final Control: model wyższej klasy (wskazany przez właściciela w czacie); Operator i obrona: model standardowy. Orkiestrator wskazuje model w każdym zleceniu; identyfikatorów modeli nie zapisujemy w repozytorium.
- Poziom wysiłku (effort): medium dla wszystkich ról (ECHO-356), ustawiany w każdym zleceniu agenta.

## Pokoje: rzut z góry i numerowane ściany (ECHO-360)
- Każdy pokój ma dokładny schemat (rzut z góry: meble, drzwi, okna) oraz klatki referencyjne każdej ściany, ściany numerowane (W1…Wn) z listą tego, co jest i czego nie ma. Generator dostaje schemat i numer ściany; Evaluator sprawdza zgodność.
- Nowy pokój: cztery zdjęcia referencyjne ścian z oddali, z skrajami sąsiednich ścian (ECHO-361).
- Przed wideo sceny pokazuję właścicielowi wszystkie klatki po kolei, referencje pomieszczenia i wszystkie postacie (ECHO-362).
- Każda ściana nowego pomieszczenia: osobna klatka referencyjna bez postaci, ściana główna na pierwszym planie, kadr zahacza o lewą i prawą ścianę sąsiednią (ECHO-366).
- Prace AutoBot prowadzę jako workflow: Operator → Evaluator → Obrona → Evaluator → Final Control, automatycznie (ECHO-368); granice kosztów, blokad środowiska i bramki pokazania (ECHO-362) bez zmian.
- W workflow każdy etap dostaje w prompcie pełne wymogi i wytyczne swojego etapu (zadanie, kryteria, skille/pliki wytycznych, limity, zakazy, format raportu) — ECHO-368.
- Poprawka klipu startuje od dokładnie ostatniej klatki poprzedzającego ujęcia z zatwierdzonego montażu; klatkę pierwszą i końcową pokazać właścicielowi (ECHO-385).
- Błąd ciągłości w ujęciu: wyciąć wadliwy fragment i dograć ciąg dalszy od ostatniej dobrej klatki jako pierwszej klatki nowego klipu, bez generowania całego ujęcia (ECHO-387).
- OBOWIAZEK (ECHO-388): gdy scena i widok sie nie zmieniaja, nowy klip kontynuacyjny zaczyna sie ostatnia dobra klatka poprzedniego ujecia jako pierwsza klatka generacji; generowanie z samych referencji tylko przy zmianie sceny/widoku, z uzasadnieniem.

## ZERO · Pierwsza paczka referencji do każdej sceny

1. Najpierw postacie i pomieszczenia. Dla każdej powracającej osoby odszukaj zatwierdzone zdjęcia z wcześniejszych scen i użyj dokładnie tych samych plików. Zachowaj źródło, scenę, wersję i SHA. Bez ponownego generowania portretu. Brak pliku lub niepewny kanon zgłoś jako BLOCK dla tej pozycji.
2. Dla każdego pomieszczenia przygotuj jeden rzut z kamerami i cztery spójne widoki, po jednym na ścianę. Zweryfikuj wzajemne położenie wyposażenia, otworów, oświetlenia i widok za oknami. Nowe grafiki wykonuje Operator tylko przez projektowe API. Bez generatora czatu.
3. W każdym dispatchu niezależnego Ewaluatora umieść pełną, wypełnioną dla danego zdjęcia checklistę z pkt 6 skilla zero-weryfikacja-zdjec. Dodaj porównanie SHA powracających postaci z zatwierdzonymi oryginałami oraz porównanie czterech stron z rzutem. Ewaluator szuka błędów także poza obszarem poprawki. Wszystkie uwagi wracają do Operatora w Obronie, potem pełna ponowna ocena. Limit pięciu poprawek na zdjęcie po oryginale. Bez resetowania licznika. Po wyczerpaniu bez PASS zgłoś blokadę bez obrazu.
4. Tylko czysty PASS kieruj do osobnego Final Control. Pokaż właścicielowi kompletną paczkę zatwierdzonych wersji po FC. Dopiero potem przejdź do kadrów ujęć.


## ZERO • Obowiązkowa kontrola produkcji P1–P5

Scenę 12 (M15, salon Marty), w tym jej korekty i dogrywki, kończymy dotychczasową metodą. Zachowaj rzut, zatwierdzone referencje, kontrolę ciągłości, niezależną ocenę i Final Control. Nie wymagaj makiety 3D ani animowanej prewizualizacji. Ich brak w tej scenie nie powoduje WAIT ani FAIL. Od następnego bloku po scenie 12, w tym T−5 oraz sceny 13 (13A i 13B), stosuj pełny proces P1–P5. Nie otwieraj ponownie zakończonych prac.

[Standard P1–P5](../docs/produkcja/ZERO_P1_P5.md) i [karta ujęcia](../docs/produkcja/KARTA_P1_P5.md) obowiązują od kolejnego bloku po scenie 12. Dla zdjęć obowiązuje limit pięciu ocenionych poprawek po oryginale. Git przechowuje dokumentację i pliki. Przydziały prowadzi jeden koordynator bez zależności od Git i Hooks.
