---
name: zero-analiza-scenariusza
description: Analizuj scenariusz filmowy przed zdjęciami i generowaniem wideo. Stosuj do rozpisania sceny na ujęcia, ustalenia kanonu i zależności, sprawdzenia dialogów, referencji, ruchu, dźwięku, kosztu i gotowości montażu. Zawiera profil projektu ZERO i kontrolę osi czasu.
---

# Od scenariusza do planu zdjęć

Wynikiem jest analiza, karta każdego ujęcia, plan dźwięku, macierz materiałów i lista decyzji z dowodami. Nie zmieniaj scenariusza ani nie uruchamiaj produkcji na podstawie samego zlecenia analizy. Pracuj w języku projektu. Nie przenoś osobistych danych, kluczy ani treści innych projektów.

## 0. Obowiązkowa próba sceny na papierze

Po ustaleniu wersji, przed zamówieniem pierwszej klatki, przejdź scenę jako widz, aktor i montażysta. Dla każdej zmiany zapisz w scenariuszu widoczną przyczynę, działanie i skutek. W karcie technicznej umieść pozycje, czas, ograniczenia i dowód. Rozdziel decyzje autora od propozycji realizacyjnych. Przeczytaj rejestry od ostatniej aktualizacji. Każdy nowy błąd przypisz do testu poniżej lub dodaj test wraz z przykładem niepowodzenia.

| Ryzyko z rejestrów E01 | Test przed zdjęciami i powód zatrzymania |
|---|---|
| B001–018, 182, 192, 231, 233, 251–252, BG001–003, 012–014, 500, 510, 512–514, R01–02 | Wypisz osoby widoczne, poza polem i w odbiciach. Podaj wiek w tej osi czasu, sylwetkę względem stałego obiektu, strój, zajęte dłonie, wzrok i czynność w tle aż do wyjścia. Zablokuj duplikat, nieuzasadnione zniknięcie i sprzeczne użycie ręki. Liczbę pustych miejsc wyprowadź z danej sceny. |
| B019–057, 183–185, 228–230, 232, 239–240, 247–248, BG004–011, 501–506, R03–08 | Narysuj plan z góry z osią kamery, stroną zawiasów, łukiem otwarcia, przejściem i linią widzenia. Sprawdź każdy widok na tym samym planie. Wpisz liczbę frontów, odstępy, materiał, stałe punkty styku i stan drzwi przed wejściem. Jeśli bohater widzi przez drzwi, szczelina musi być przed nim już w podejściu. |
| B058–064, 186–188, BG507–508 | Rozdziel ekran, odbicie i nakładkę. Zapisz dokładny tekst, godzinę, czytelny czas ekspozycji i moment reakcji. Próba czytania w czasie montażowym. Bez przypadkowych liter i drugiego urządzenia. |
| B065–093, 193, 249, 253, 257–258, 262, R09–11 | Opisz intencję wobec partnera, rytm gestu, kontakt, pauzę i puszczenie. Przejdź trasę fizycznie na planie. Dla smutnego „nie wiem” rozpisz opuszczenie głowy, bezruch i powrót. Odrzuć potakiwanie sprzeczne z sensem kwestii. |
| B094–105, 148–157, 194, 208–217, 227, 236, 245–246, 250, 260–261, BG015, R06–07, 16 | Porównaj ostatnią używaną klatkę z pierwszą kolejną. Przy kontynuacji przekaż ją jako START, przy wstawce również zakotwicz END w następnym ujęciu. Usuń podwójny kontakt i zdublowaną klatkę. Przy zmianie osi opisz nowe projekcje stałych punktów. Przelicz akcję po cięciu, nie według długości surowego pliku. |
| B106–134, 195–199, 207, 254–256, R10–13 | Przeczytaj dialog w rolach. Kto do kogo, skąd wie, gdzie mieszka, czego oczekuje i dlaczego odpowiada właśnie tak? Zapisz wiążące brzmienie, wymowę, wiek głosu, emocję, osobę w kadrze, pauzy i okna ust z nagrania. Rozróżnij szept, niemą artykulację, głos spoza kadru i myśl. Nie planuj odpowiedzi bez bodźca. |
| B135–147, 200–206, 259, R14–15 | Przypisz każdy krok, trzask, klik i szelest do źródła i fazy ruchu. Po usunięciu akcji usuń efekt. Podaj tło, perspektywę, głośność względem mowy i dozwolone zmiany światła. Seedance tylko efekty, dialog oddzielnie. |
| B189–191, 234–235, 263, BG016, 509 | Zaplanuj czyste tło, obszar ruchu, zasłonięcia i chronione piksele. Dla nieruchomego talerza dopuszczaj stabilizację względem stołu po teście krawędzi. Dla pulsujących drzwi sprawdź perspektywę całej ściany. Nie deformuj ściany, żeby ratować mebel. |
| B158–181, 218–226, 237–238, 241–244, 264, BG017–018, 511, 520–528 | Przypnij wersję, właściciela, zgodę, wejścia i dowód niezależnej kontroli. Zachowaj HOLD i decyzje historyczne. Przy zmianie wskazuj zależne kadry, dialog, efekty i eksport. Nie ponawiaj płatnego zadania o nieznanym wyniku. |

**Warunek przejścia** — każda pozycja ma dowód w tekście, planie lub pomiarze albo uzasadnienie braku zastosowania. Nierozstrzygnięta sprzeczność blokuje ujęcie i jego zależności. Po renderze osobno sprawdź anatomię, dryf, migotanie, synchronizację początku, środka i ostatniej sylaby, poziomy oraz odtworzenie pliku. Sam plan nie potwierdza jakości wyniku.

## 1. Ustal wersję i zakres

1. Zapisz repozytorium, gałąź, pełny commit i SHA-256 scenariusza. Przeczytaj scenę poprzednią, badaną i następną oraz wstawki między nimi. Zmapuj numer emisyjny, dawny numer, miejsce, czas fabularny, prefiksy ujęć, głosów i plików. Sprawdź nagłówki wewnątrz plików.
2. Zbierz decyzje właściciela, rewizje, raporty logiki i napięcia, biblie postaci, lokacji, głosów i rekwizytów, plan, karty, pomiary zaakceptowanego dźwięku, obrazy, protokoły ocen, rejestry błędów i koszty. W ZERO użyj [mapy źródeł](references/zero.md).
3. Zapisz każdą sprzeczność i zakres decyzji. Najnowsza jednoznaczna decyzja rozstrzyga jej zakres. Oddziel treść scenariusza, technikę realizacji, pomiar pliku i własną propozycję. Historyczny raport ani nazwa vN nie dowodzą odbioru. Przy braku rozstrzygnięcia zatrzymaj tylko zależne elementy.

## 2. Przeczytaj scenę jak widz

- Dla każdej zmiany sytuacji zapisz, co postać wie przed i po, czego chce, co jej przeszkadza, co uruchamia reakcję i jaki szczegół widz musi zobaczyć lub usłyszeć. Sprawdź chronologię, wiek, relacje, wiarygodność kwestii, podtekst i sprzeczności z późniejszymi scenami.
- Zaznacz punkt zwrotny, pauzy znaczące, elipsy i wyjście do kolejnej sceny. Oddziel wskazówki dla aktora od tekstu do wypowiedzenia. Dla myśli wewnętrznej zaproponuj gest, spojrzenie lub cięcie. Nie dopisuj narratora. Oceń tempo na tle odcinka. Wyjaśnij różnicę między szacunkiem, sumą długości klipów i montażem netto.
- Sprawdź pokrycie w obie strony. Każda kwestia, czynność, napis i ważny stan ciszy ma ID realizacji. Każdy dodatek ma uzasadnienie i status akceptacji.

## 3. Zbuduj plan przestrzeni i zdjęć

- Dla każdego miejsca i epoki ustal rzut, ściany W1…Wn bez ludzi z widocznymi narożnikami, kierunki patrzenia, wejścia, drogi, światło, porę, pogodę oraz listy obecności i wykluczeń. Opisz stronę ekranu osobno od anatomicznej strony aktora. Pokaż ruch drzwi względem zawiasów, klamkę, rękę, kierunek, zakres i stan po ruchu.
- Wypisz osoby w kadrze, poza nim i w odbiciach. Przypnij odpowiednią wersję twarzy, wieku, włosów, sylwetki, stroju, głosu i skali względem stałego punktu. Ustal liczbę, położenie, orientację i właściciela każdego rekwizytu. Każdy transfer wymaga kontaktu lub uzasadnionej elipsy.
- Zbuduj zależności baza miejsca → referencja postaci i rekwizytów → START → ewentualny KONIEC → klip. Każdy plik ma ścieżkę, rozmiar, SHA, werdykt, uwagi i następną czynność. Nie używaj cofniętego wariantu. KONIEC opieraj na przyjętym START. Przy dwóch obrazach porównaj perspektywę, oświetlenie i stałe punkty. Rozróżnij natywną klatkę, eksport i podgląd.

## 4. Rozpisz grę, mowę i dźwięk

Dla każdego ujęcia wypełnij [kartę i protokół](references/karta.md). Rozpisz sekunda po sekundzie pozycję wyjściową, gest, reakcję i bezruch. Zbyt wiele ruchów rozdziel w naturalnym punkcie. Zostaw zapas przed i po akcji oraz sprawdź, co naprawdę pozostanie po cięciu.

1. Przepisz dosłowną kwestię z ID, mówcą, adresatem, wymową nazw i liczb, językiem, intencją, oddechem i przerwaniem. Oznacz szept, śmiech, mowę spoza kadru oraz celową niemą artykulację. Zweryfikuj tekst z wybranym dublem i odsłuchem. Nie podstawiaj pliku o tym samym imieniu z innej epoki.
2. Zmierz aktywną mowę na zatwierdzonym materiale. Zapisz osobno czas w scenie i klipie. Czas sceny = początek ujęcia na osi + czas lokalny − IN. Skrócenie zmienia kolejne pozycje. Zawsze przelicz dalszą oś. Nie przyspieszaj głosu. Przy braku nagrania podaj szacunek i oznacz okna jako niezmierzone.
3. Dla każdej osoby rozpisz stan ust przed, w trakcie, podczas pauz i po kwestii. Pilnuj żuchwy z profilu, krótkich słów i osoby słuchającej. Nie łącz przełykania, picia ani nabierania jedzenia z początkiem fonacji. Przy niejasnej reakcji zaplanuj osobne zbliżenie słuchacza.
4. Oddziel dialog, efekty, tło i muzykę. Dla każdego efektu określ źródło, punkt kontaktu, długość, perspektywę i stan po cięciu. Jeden gest ma jeden dźwięk kontaktu. Uwzględnij intencjonalną ciszę. Jeśli model daje efekty, użyj zatwierdzonej mowy jako prowadzenia czasowego, odrzuć dodatkowe głosy i muzykę. Dopiero po weryfikacji składaj miks.

## 5. Sprawdź gotowość

Przygotuj CSV według karty. Uruchom `python3 scripts/sprawdz_os.py os.csv --fps 24 --czas 201.167` z wartościami badanego filmu. Narzędzie liczy jedno okno na wiersz ujęcia. Przy wielu kwestiach sprawdź każdą oddzielnie na tej samej osi. Nie łącz nakładających się głosów. Walidator nie ocenia treści, obrazu ani fonemów.

Wykonaj bramki z karty. Każdy wynik oznacz jako potwierdzony, błąd, wyjątek właściciela, brak dowodu lub nie dotyczy z powodem. Przy błędzie podaj przyczynę, zakres, naprawę, wykonawcę i mierzalny test. Odseparuj zgodę na scenariusz, zgodę na koszt i odbiór pliku. Zwróć raport, oś, wykaz braków i pierwszy wykonalny krok. Nie ogłaszaj odbioru filmu na podstawie samej analizy.

## Obowiązkowa kontrola ciągłości po scenach 7–10

- [ ] Przed nagraniem opisz oczekiwane stany i wyjątki. Po montażu rozlicz każdy test R01–R16 na rzeczywistym eksporcie. Dołącz pomiar stałych punktów, sprawdzenie prostych linii, zgodności dialogu i gestów, pauz oraz ostatnich sylab. Brak dowodu oznacza WAIT. Zobacz [przykłady, procedurę i narzędzie pomiarowe](../../../docs/produkcja/wideo/REGRESJE_SC07_SC10.md).

## ZERO · Kontrola po montażu odcinków 1–2

Przed rozpisaniem ujęć porównaj kolejność dystrybucyjną z numeracją scen i wstawkami. Zsumuj czasy po cięciach, osobno policz czerń i ciszę. Usunięta czerń ma 0 klatek. Rozróżnij czas generacji, czas w montażu i pomiar eksportu. Zgłoś rozbieżność wraz z identyfikatorem wiersza.

Dla każdego działania opisz stan przed i po, rękę, punkt kontaktu oraz drogę między pozycjami. Sprawdź czy drzwi przed postacią są właściwymi drzwiami i czy można otworzyć sprzęt. Przy zmianie osi zachowaj strony ciała, położenie przedmiotów i kierunek spojrzeń. Dla myśli, głosu spoza kadru i telewizora oddziel słyszaną osobę od widocznej twarzy.

Stosuj [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md) oraz [mapę wersji](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md). Przy każdym błędzie zapisz ID ujęcia, wersję, objaw, pomiar, poprawkę, dowód po poprawce i wynik ponownego testu. Bez dowodu pozostaw WAIT. Akceptację właściciela odnotuj osobno. [Arkusz odcinka 3](../../../docs/produkcja/ODCINEK_03/KONTROLA_UJEC.tsv) służy jako wzór.
