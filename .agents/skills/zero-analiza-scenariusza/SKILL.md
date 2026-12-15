---
name: zero-analiza-scenariusza
description: Analizuj scenariusz filmowy przed zdjęciami i generowaniem wideo. Stosuj do rozpisania sceny na ujęcia, ustalenia kanonu i zależności, sprawdzenia dialogów, referencji, ruchu, dźwięku, kosztu i gotowości montażu. Zawiera profil projektu ZERO i kontrolę osi czasu.
---

# Od scenariusza do planu zdjęć

Wynikiem jest analiza, karta każdego ujęcia, plan dźwięku, macierz materiałów i lista decyzji z dowodami. Nie zmieniaj scenariusza ani nie uruchamiaj produkcji na podstawie samego zlecenia analizy. Pracuj w języku projektu. Nie przenoś osobistych danych, kluczy ani treści innych projektów.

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
