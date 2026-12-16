# Checklisty kontroli E01 — klatki, wideo, audio, montaż

> **ZERO-DOC-12/R1** · Dołącz Q01–Q15 do odbioru. Każdy wynik powiąż z plikiem, wersją i dowodem. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Stan: 2026-12-07. Podstawa: `docs/produkcja/REJESTR_BLEDOW_E01.md` (pozycje B-nnn). Lektura obowiązkowa dla Operatora i Evaluatora.

**Zasady:**

<a id="kontrola-ciaglosci"></a>

**Obowiązkowo przed odbiorem.** Każdy punkt oceniaj na właściwym materiale. Zapisz ID, wersję i SHA-256, wynik OK albo FAIL, zakres, dowód oraz osobę sprawdzającą. Jeśli cecha nie występuje, udokumentuj jej brak. Puste pole, brak dowodu lub niezgodność oznacza FAIL i blokuje odbiór. Po poprawce niezależny Ewaluator powtarza test, sprawdza skutki uboczne i przekazuje te same bajty do osobnego Final Control. Wynik cząstkowy nie zamyka całości.

Aktualizacja 14.12.2026 · W każdej scenie stosuj również §5a K-56–61, §5b W-34–38, §5c A-28–32 i §5d T-11–14. [Rejestr mechanizmów i napraw](REJESTR_BLEDOW_E01.md#kontrola-ciaglosci).


- Każdy punkt ma wynik **OK** albo **FAIL** — nie ma „prawie”. Jeden FAIL = wynik nie idzie do właściciela.
- Pytania są ogólne: obowiązują w każdej scenie, nie tylko tam, gdzie błąd wystąpił (np. „krzesło za daleko” → „Sprawdź, czy mebel stoi w odległości do siadania”).
- Kontrola zawsze w pełnej rozdzielczości, cały klip od 0 s do końca; powiększenia „×2/×3” = wycinek fragmentu powiększony 2–3 razy.
- Evaluator dołącza dowody (wycinki, liczby z pomiarów) do każdego FAIL i do punktów geografii.
- Sekcja GEOGRAFIA MIEJSCA jest obowiązkowa przy klatkach ORAZ przy wideo każdego ujęcia, w którym widać pomieszczenie.

## 0. BRAMKA GOTOWOŚCI przed generowaniem (ECHO-227) — obowiązkowa

Obowiązuje przed KAŻDĄ sceną/paczką, zanim powstanie pierwszy obraz, wideo lub audio i zanim instrukcja trafi do czatu lub generatora. Rejestr: B-238. Nowy agent nie może jej pominąć ani zastąpić oznaczeniem „wstrzymane” czy wariantem domyślnym.

**Zasada:** każdy punkt ma wynik **TAK** albo **NIE** i wskazany dowód (plik w repo albo wynik polecenia). Punkt bez dowodu = **NIE**. Bramka **NIE przechodzi**, jeśli którykolwiek punkt ma NIE — wtedy nie wolno generować ani wysyłać instrukcji. Wypełniona tabela (z linkami do dowodów) jest zapisywana w repo przed pierwszym promptem paczki.

| ID | Sprawdź | Dowód (gdzie) | Rejestr | TAK/NIE |
|---|---|---|---|---|
| BG-01 | (a) Jest lista decyzji właściciela blokujących scenę i każda jest rozstrzygnięta z numerem ECHO; pytania zadane osobno i od razu, nie w zbiorczej liście. | Tabela „decyzja → ECHO-nnn” w briefie sceny; każdy numer istnieje w `autobot/DECYZJE.md` (`grep -n "## ECHO-nnn"`). Decyzja bez ECHO = NIE. | B-238 | ☐ TAK ☐ NIE |
| BG-02 | (b) Karty ujęć są ostateczne: okna ust i ruchy zgodne z zaakceptowanym audio (plik, który wchodzi do miksu), inscenizacja zgodna z decyzjami. | Plik karty (`KARTY_UJEC_*`) z nazwą i sha256 audio + odsyłacz do zapisanej oceny FC kart wobec tego audio (plik `FC_*` z werdyktem PASS). | B-238 | ☐ TAK ☐ NIE |
| BG-03 | (c) Wszystkie referencje wymienione w briefie istnieją w repo i odpowiadają raw URL z kodem 200. | Lista referencji z wynikiem `curl -s -o /dev/null -w "%{http_code}"` dla każdego raw URL (same 200), wklejona do tabeli bramki. | B-238 | ☐ TAK ☐ NIE |
| BG-04 | (d) Brief i instrukcja dla czatu zawierają wyłącznie ujęcia gotowe; ujęć czekających na decyzję lub referencję NIE ma w instrukcji (ani jako „wstrzymane”, ani z wariantem domyślnym). | `grep -n -i "wstrzym\|HOLD\|HELD\|domyśln\|czeka"` na briefie i instrukcji = 0 wierszy dotyczących ujęć do generowania; lista ujęć instrukcji = lista ujęć z BG-01/BG-02 ze statusem gotowe. | B-238 | ☐ TAK ☐ NIE |
| BG-05 | (e) Macierz zależności bloków jest spójna: każdy blok dziedziczy statusy bloków, które dołącza (blok zależny od wstrzymanego = wstrzymany). | Macierz „blok → dołączane bloki → status” w briefie; sprawdzenie, że żaden blok „gotowy” nie zależy od bloku niegotowego (wynik kontroli wpisany w ocenie Evaluatora bramki). | B-238 | ☐ TAK ☐ NIE |
| BG-06 | (f) Bramka ma niezależną ocenę Evaluatora i Final Control przed przekazaniem instrukcji na zewnątrz lub przed własnym generowaniem; wynik zapisany w rejestrze. | Pliki oceny Evaluatora i FC bramki w repo (werdykt PASS), z commitem wcześniejszym niż pierwszy prompt/obraz paczki (`git log` obu plików). | B-238 | ☐ TAK ☐ NIE |
| BG-07 | (g) Lekcje z poprzedniej sceny: błędy z ocen i FC poprzedniej paczki są wpisane do rejestru błędów i do checklist, a nowe wytyczne pokazują, jak każdy z nich uwzględniono. | Tabela „błąd poprzedniej paczki (B-nnn / plik FC) → zapis w nowym briefie lub prompcie (blok/linia)” w briefie sceny; każdy błąd z plików `OCENA_*`/`FC_*` poprzedniej paczki ma wiersz i numer B-nnn w `REJESTR_BLEDOW_E01.md`. | B-238 | ☐ TAK ☐ NIE |
| BG-08 | (h) Przygotowanie wideo i montażu sceny (ECHO-251): w `media/E01_scNN/` istnieją (1) `zbuduj_spec_scNN.py` i wygenerowany przez niego `spec_scNN_*.json` z jednym wpisem na każde ujęcie z kart i sumą długości równą osi audio (tolerancja 1 klatka); (2) `montaz/zloz_scNN.sh` z trybem `--dry-run`; (3) README z kosztem generacji wideo do zgody właściciela. Kiedy: razem z kartami i audio, przed przyjęciem paczki klatek sceny. | (1) Liczba wpisów w spec = liczba ujęć w karcie (wynik zliczenia obu stron) oraz suma długości wpisów wobec długości osi audio (różnica ≤ 1 klatka); (2) wynik `bash montaz/zloz_scNN.sh --dry-run` z kodem wyjścia 0; (3) dowód, że skrypty nie wysyłają żądań bez flagi `--generuj` (wynik uruchomienia bez flagi lub wskazanie warunku w kodzie); (4) ścieżka README z kwotą. Brak któregokolwiek pliku lub dowodu = NIE. | B-244 | ☐ TAK ☐ NIE |

## 1. Klatki startowe, końcowe i referencyjne (przed jakimkolwiek wideo)

| ID | Sprawdź | Jak sprawdzić | Rejestr | OK/FAIL |
|---|---|---|---|---|
| | **Postacie i stroje** | | | |
| K-01 | Sprawdź, czy każda postać wygląda jak na referencji (kolor i krój stroju, warstwy, buty, dodatki), a opis stroju w prompcie jest przepisany z obrazu, nie ze scenariusza. | Klatka obok referencji postaci, w pełnej rozdzielczości; próbnik koloru na ubraniu; prompt czytany zdanie po zdaniu wobec obrazu. | B-003, B-004, B-005, B-013 | ☐ OK ☐ FAIL |
| K-02 | Sprawdź, czy elementy kanonu stroju są widoczne z KAŻDEJ strony, z której widać postać (przód, tył, profil) — w tej samej wielkości i z tymi samymi detalami. | Plansza wszystkich widoków postaci; wycinek elementu ×3 (naszywka, okulary, logo) w każdym widoku. | B-001, B-002, B-003, B-014 | ☐ OK ☐ FAIL |
| K-03 | Sprawdź, czy w kadrze jest dokładnie tyle osób, ile wymienia karta (wszystkie obecne w pomieszczeniu i widoczne z tego kąta), każda raz, nikt przy krawędzi blisko obiektywu. | Policz głowy w pełnej klatce; z mapy miejsca wyznacz, kto powinien być w kadrze z tej kamery; przejrzyj krawędzie, drzwi, szyby, lustra. | B-006, B-007, B-008, B-010, B-011, B-012 | ☐ OK ☐ FAIL |
| K-04 | Sprawdź, czy żadna osoba w tle nie przypomina postaci głównej (fryzura, kolor włosów, strój). | Wycinek ×2 każdej osoby w tle, porównanie z referencjami bohaterów. | B-009 | ☐ OK ☐ FAIL |
| | **Anatomia** | | | |
| K-05 | Sprawdź, czy każda osoba ma jedną głowę, dwie ręce, dwie dłonie po pięć palców i dwie nogi, a każda dłoń należy do właściwego ramienia. | Wycinek każdej dłoni ×3; policz kończyny w pełnej klatce; dziwny kształt przy krawędzi = podejrzenie duplikatu. | B-015, B-017, B-018 | ☐ OK ☐ FAIL |
| K-06 | Sprawdź, czy proporcje przedmiotów do ludzi są realne (łóżko ok. 2 m z zarysem nóg, drzwi ok. 0,5× wysokości osoby szerokości, krzesło na wysokość kolan). | Zmierz w px wysokość stojącej osoby i długość/szerokość przedmiotu; porównaj proporcję z realną. | B-016, B-038, B-047 | ☐ OK ☐ FAIL |
| | **Rekwizyty i ciągłość** | | | |
| K-07 | Sprawdź, czy stan każdego rekwizytu na tej klatce (gdzie leży/wisi, w której ręce, jak trzymany, otwarty/pełny) jest identyczny z końcem poprzedniego ujęcia i z tabelą ciągłości. | Ostatnia klatka N−1 obok klatki startowej N; lista rekwizytów z tabeli ciągłości odhaczana pozycja po pozycji; wycinek dłoni ×2. | B-019, B-021, B-024, B-025, B-027, B-030, B-033 | ☐ OK ☐ FAIL |
| K-08 | Sprawdź, czy ten sam rekwizyt ma ten sam kształt, kolor i materiał we wszystkich ujęciach sceny (kubek, telefon, pojazd, monitor). | Wycinki rekwizytu ×2 ze wszystkich ujęć sceny ułożone w rząd. | B-014, B-020, B-032, B-061 | ☐ OK ☐ FAIL |
| K-09 | Sprawdź, czy postawa każdej postaci (stoi/siedzi/przytulona/osobno) zgadza się z poprzednim i następnym ujęciem. | Tabela postaw sceny; ostatnia klatka N−1, startowa N, pierwsza N+1 obok siebie. | B-028, B-093 | ☐ OK ☐ FAIL |
| K-10 | Sprawdź, czy ręka, która ma otwierać drzwi/sięgać po coś, jest wolna, a rekwizyt jest w drugiej ręce (zgodnie z geometrią drzwi). | Z mapy miejsca wyznacz rękę otwierającą; wycinek dłoni ×2 na klatce. | B-029 | ☐ OK ☐ FAIL |
| K-11 | Sprawdź, czy żaden przedmiot ani osoba nie zasłania więcej niż 1/4 kadru, jeśli karta tego nie przewiduje. | Oszacuj powierzchnię obiektu na pierwszym planie w siatce 4×4. | B-031 | ☐ OK ☐ FAIL |
| | **Ekrany, napisy, format** | | | |
| K-12 | Sprawdź, czy treść każdego ekranu/mapy pasuje do miejsca i etapu (właściwy kraj, kolor mapy wg karty, brak wyróżnień niezapisanych w karcie) i czy użyto tylko referencji w wersji właściwej. | Wycinek ekranu ×2; porównanie z kartą sceny (kolor mapy) i z nazwą pliku referencji (`_PL_`). | B-058, B-059, B-064 | ☐ OK ☐ FAIL |
| K-13 | Sprawdź, czy w obrazie nie ma czytelnego tekstu, flag ani logo poza tekstem dosłownie zapisanym w karcie (tytuły — litera po literze). | Powiększenie ×3 szyldów, ekranów, kartek; tytuły czytane litera po literze w pełnej rozdzielczości. | B-060, B-062, B-063 | ☐ OK ☐ FAIL |
| K-14 | Sprawdź, czy klatka jest pełnym kadrem 16:9 bez czarnych pasów, a tło jest w tych samych pikselach co w klatkach sąsiednich z tej samej kamery. | Krawędzie klatki; różnica obrazów (nałożenie) z klatką sąsiednią z tej samej kamery. | B-103, B-105 | ☐ OK ☐ FAIL |
| | **Kadr i usta** | | | |
| K-15 | Sprawdź, czy kąt i wysokość kamery na klatce są zgodne z kartą, a zmiana ujęcia zmienia kąt (ok. 60°) lub plan — nie tylko odległość. | Ostatnia klatka N−1 vs startowa N: inne linie zbiegu tła; linia horyzontu; wysokość postaci w px / wysokość kadru. | B-094, B-095, B-101 | ☐ OK ☐ FAIL |
| K-16 | Sprawdź, czy plan zdjęciowy sceny nie ma trzech kolejnych ujęć o tym samym planie i kącie i czy nie powtarzają się prawie identyczne kadry. | Wypisz plan/kąt każdego ujęcia; klatki środkowe wszystkich ujęć w jednej planszy. | B-096, B-104 | ☐ OK ☐ FAIL |
| K-17 | Sprawdź, czy usta są zamknięte na klatce startowej i będą widoczne (nie zasłonięte, ≥ ok. 40 px szerokości ust od kącika do kącika w eksporcie 1920×1080; ok. 29 px w ujęciach dwuosobowych z „usta małe” w karcie (ECHO-226)) w oknie mowy. Ślad: było „i będą widoczne (nie zasłonięte, ≥ ok. 40 px) w oknie mowy.” → jest „i będą widoczne (nie zasłonięte, ≥ ok. 40 px szerokości ust od kącika do kącika w eksporcie 1920×1080; ok. 29 px w ujęciach dwuosobowych z „usta małe” w karcie (ECHO-226)) w oknie mowy.” (decyzja orkiestratora 2026-12-10, nota 48eb079 (K-17/K-51, wariant C)). | Wycinek ust ×3 na klatce startowej; z karty okna mowy i plan kadru. | B-112, B-113 | ☐ OK ☐ FAIL |
| K-18 | Sprawdź, czy klatka startowa przeszła tę checklistę, zanim zlecono z niej wideo (także klatka będąca kontynuacją poprzedniego klipu) i czy łańcuch kontynuacji ma najwyżej 2–3 ogniwa. | Raport Evaluatora dla klatki; pochodzenie klatki (czysta / ostatnia klatka klipu, który ogniwo). | B-098, B-100, B-169 | ☐ OK ☐ FAIL |
| K-19 | Sprawdź, czy prompt zawiera wszystkie ustalenia karty (strój, rekwizyty, postawy, drzwi, epoka, liczba osób) i nie ma starych, sprzecznych zdań. | Prompt obok karty, pozycja po pozycji; grep starych sformułowań (np. liczba naszywek, epoka „years ago”). | B-027, B-178, B-180 | ☐ OK ☐ FAIL |
| | **MIMIKA i emocje (klatki)** | | | |
| K-20 | Sprawdź, czy opis mimiki w karcie ujęcia zgadza się z emocją kwestii w scenariuszu i z tonem nagrania (np. miękko/ciepło → rozluźniona twarz, półuśmiech). | Scenariusz (emocja kwestii) + odsłuch nagrania + karta; na klatce wycinek twarzy ×2: kąciki ust, oczy, brwi. | B-069, B-072, B-073 | ☐ OK ☐ FAIL |
| K-21 | Sprawdź, czy postawa i dystans postaci oddają relację z karty (bliskość, dotyk, rozluźnienie), a nie pozę „do zdjęcia”. | Pełna klatka: odległość między postaciami, dotyk, napięcie ramion i szyi. | B-065, B-066 | ☐ OK ☐ FAIL |
| K-22 | Sprawdź, czy kierunek i wysokość spojrzenia każdej postaci trafiają w rozmówcę (siedzący patrzy w górę na stojącego itd.). | Wycinek oczu ×2; pozycja rozmówcy z mapy miejsca i sąsiedniego kadru. | B-070 | ☐ OK ☐ FAIL |

## GEOGRAFIA MIEJSCA — sekcja obowiązkowa (dla klatek ORAZ wideo)

Przed pierwszą klatką sceny wypełnij **mapę miejsca** (plan z góry) z polami: liczba i położenie drzwi na każdej ścianie; strona zawiasów i klamki z każdej strony; typ klamki; drzwi otwarte/zamknięte w każdym ujęciu; kierunek otwierania; szerokość (ok. 90 cm, jedno skrzydło); okna — ściana i strona; rozstawienie mebli z odległościami; skąd postacie wchodzą i dokąd wychodzą; pozycje kamer i oś akcji (kto z lewej, kto z prawej). Każda klatka i każdy klip są sprawdzane względem tej mapy.

| ID | Sprawdź | Jak sprawdzić | Rejestr | OK/FAIL |
|---|---|---|---|---|
| G-01 | Sprawdź, czy istnieje mapa miejsca (plan z góry) z wymiarami, pozycjami kamer i wszystkimi elementami poniżej, zanim powstanie pierwsza klatka sceny. | Plik planu w folderze sceny; każda klatka ma przypisaną pozycję kamery z planu. | B-044, B-049, B-056 | ☐ OK ☐ FAIL |
| G-02 | Sprawdź, czy liczba drzwi na każdej ścianie w klatce/wideo zgadza się z mapą co do sztuki (żadnych drugich drzwi za otwartym skrzydłem). | Policz drzwi, skrzydła, ościeżnice i klamki w każdej klatce miejsca; porównaj z innymi ujęciami tego miejsca. | B-038, B-040, B-042 | ☐ OK ☐ FAIL |
| G-03 | Sprawdź, czy strona zawiasów i strona klamki każdych drzwi zgadza się z mapą — a z drugiej strony tych samych drzwi jest lustrzanym odbiciem. | Wycinek drzwi ×2; zestaw klatkę z korytarza i z wnętrza: zawias po przeciwnej stronie kadru. | B-034, B-035, B-036 | ☐ OK ☐ FAIL |
| G-04 | Sprawdź, czy typ klamki (dźwignia/gałka/pochwyt) i wygląd drzwi (kolor, szybka, naklejki, tablica) są identyczne w każdym ujęciu i przed/po otwarciu. | Wycinek klamki ×3 i całych drzwi ×2 z każdego ujęcia w jednym rzędzie. | B-026, B-037, B-043 | ☐ OK ☐ FAIL |
| G-05 | Sprawdź, czy drzwi są w stanie z tabeli ciągłości (otwarte/zamknięte), otwierają się w kierunku z mapy (do środka/na zewnątrz), a otwarte skrzydło stoi przy właściwej ścianie jako wąski pas po stronie zawiasów. | Klatka z otwartymi drzwiami + mapa; ostatnia klatka poprzedniego ujęcia (stan drzwi). | B-039, B-040, B-041 | ☐ OK ☐ FAIL |
| G-06 | Sprawdź, czy szerokość otworu drzwiowego jest stała przez cały klip (ok. 90 cm, jedno skrzydło) i proporcjonalna do postaci. | Zmierz szerokość otworu w px na pierwszej, środkowej i ostatniej klatce (różnica < 5 %). | B-038, B-041 | ☐ OK ☐ FAIL |
| G-07 | Sprawdź, czy ręka otwierająca i zamykająca drzwi wynika z geometrii (klamka po prawej → lewa ręka otwiera, obrót, prawa zamyka; od drugiej strony odwrotnie) i jest zapisana w karcie, a kamera przy otwieraniu stoi na wprost drzwi. | Z mapy: strona klamki + kierunek przejścia → ręka; karta; kąt kamery do płaszczyzny drzwi na klatce startowej. | B-029, B-034, B-082, B-102 | ☐ OK ☐ FAIL |
| G-08 | Sprawdź, czy okna są na tej ścianie i po tej stronie kadru, którą wyznacza mapa dla danej pozycji kamery, i czy za każdą postacią/meblem widać to, co mówi mapa (okno/regał/ściana). | Z planu wyznacz, co jest na lewo/prawo/za postacią z tej kamery; OK/FAIL dla okna, regału, ściany. | B-044, B-045, B-057 | ☐ OK ☐ FAIL |
| G-09 | Sprawdź, czy rozstawienie mebli (biurko, krzesła, fotele, łóżka, regały) jest identyczne we wszystkich ujęciach i ilość mebli się zgadza (np. jedno łóżko). | Każda klatka z zaznaczeniem mebli na planie; policz łóżka/krzesła; porównanie kąt po kącie. | B-022, B-044, B-049 | ☐ OK ☐ FAIL |
| G-10 | Sprawdź, czy meble, na których ktoś ma usiąść, stoją w odległości do siadania (krzesło przy krawędzi biurka, ≤ ok. 0,3 m), a za biurkiem/obok łóżka jest miejsce na osobę (≥ ok. 0,8 m). | Oszacuj odległości względem szerokości barków postaci; sprawdź, czy postać zmieści się tam, gdzie karta ją prowadzi. | B-046, B-048, B-049 | ☐ OK ☐ FAIL |
| G-11 | Sprawdź, czy skala pomieszczenia (odległości mebel–ściana) jest taka sama na klatkach z różnych kamer. | Porównaj odległości w odniesieniu do wzrostu postaci na klatkach K1/K2. | B-047 | ☐ OK ☐ FAIL |
| G-12 | Sprawdź, czy postacie wchodzą i wychodzą tam, gdzie wskazuje mapa (właściwe drzwi, właściwa krawędź kadru), a początek ruchu jest w miejscu z poprzedniego ujęcia. | Klatki co 0,25 s: krawędź wejścia/wyjścia; ostatnia klatka N−1 vs pierwsza N (miejsce w pomieszczeniu). | B-051, B-084, B-092 | ☐ OK ☐ FAIL |
| G-13 | Sprawdź, czy oś akcji jest stała (kto z lewej, kto z prawej) we wszystkich ujęciach rozmowy, a zamiana stron wynika z widoku od tyłu. | Tabela ujęć: lewa/prawa strona każdej postaci i kierunek patrzenia. | B-050 | ☐ OK ☐ FAIL |
| G-14 | Sprawdź, czy przeszkody (murek, tory, biurka) są po stronie z mapy i czy na referencji miejsca nie ma elementu, którego nie może być w ujęciu. | Lista elementów zakazanych spisana z referencji przed wideo; klatki co 0,25 s, czy nic nie wyrasta. | B-053, B-055 | ☐ OK ☐ FAIL |
| G-15 | Sprawdź, czy otoczenie (budynki, szyldy, sala) jest tym samym miejscem co na referencji, a nie wymyślonym. | Tło klatki obok referencji miejsca: liczba pięter, szyldy, układ. | B-054, B-056 | ☐ OK ☐ FAIL |
| G-16 | Sprawdź, czy zagęszczenie ludzi w miejscu zgadza się z kartą i z tłem dźwiękowym (gwar = większość stanowisk zajęta). | Policz zajęte stanowiska w klatce ogólnej; porównaj z kartą i z planem audio. | B-052 | ☐ OK ☐ FAIL |

## 2. Wygenerowane wideo

| ID | Sprawdź | Jak sprawdzić | Rejestr | OK/FAIL |
|---|---|---|---|---|
| | **Kontrola ogólna** | | | |
| W-01 | Sprawdź, czy kontrola obejmuje CAŁY klip od 0 s do końca, krok 0,25 s, a przy drzwiach, meblach i przejściach krok 0,1 s, w pełnej rozdzielczości. | Raport kontroli: zakres czasu, krok, liczba klatek; arkusze klatek dołączone. | B-162, B-163 | ☐ OK ☐ FAIL |
| W-02 | Sprawdź, czy liczba osób i kończyn jest poprawna na początku, w środku i na końcu klipu (nikt się nie dubluje, nie znika, nie pojawia). | Pełne klatki 0 s, połowa, koniec + co 0,25 s; policz głowy i dłonie. | B-006, B-007, B-008, B-011, B-015, B-087 | ☐ OK ☐ FAIL |
| W-03 | Sprawdź, czy wszystkie postacie z karty są widoczne w całości aż do ostatniej klatki. | Ostatnie 10 klatek klipu. | B-010, B-087 | ☐ OK ☐ FAIL |
| | **Ruch i fizyka** | | | |
| W-04 | Sprawdź, czy nikt nie przechodzi przez meble, ściany ani drzwi i nie wyłania się z muru — stopy zawsze na widocznej podłodze. | Klatki co 0,25 s (przy meblach 0,1 s) + wycinek stóp ×2; sylwetka nie nachodzi na zarys mebla. | B-053, B-076, B-077 | ☐ OK ☐ FAIL |
| W-05 | Sprawdź, czy drzwi otwierają się na zawiasach (krawędź z zawiasami nieruchoma, widoczna szerokość skrzydła maleje), nie przesuwają się i nie przenikają. | Klatki co 0,1 s przez cały ruch skrzydła. | B-040, B-080 | ☐ OK ☐ FAIL |
| W-06 | Sprawdź, czy każdy ruch drzwi jest poprzedzony kontaktem ręki postaci (brak samozamykacza), a otwarcie i zamknięcie są pokazane, jeśli postać przechodzi przez drzwi. | Klatki co 0,1 s wokół drzwi: odczytaj sekundę otwarcia i zamknięcia, ręka na klamce/skrzydle. | B-079, B-081 | ☐ OK ☐ FAIL |
| W-07 | Sprawdź, czy ręka na klamce jest zgodna z kartą i chwyt jest naturalny (dłoń nad dźwignią, postać po stronie klamki, której dotyka). | Wycinek dłoni ×3 przy otwarciu i zamknięciu. | B-082, B-083 | ☐ OK ☐ FAIL |
| W-08 | Sprawdź, czy strona klamki i zawiasu nie zmienia się w trakcie klipu ani między ujęciami. | Klatki co 0,1 s; porównanie z klatką startową i poprzednim ujęciem. | B-034, B-036, B-037 | ☐ OK ☐ FAIL |
| W-09 | Sprawdź, czy siadanie/wstawanie pokazuje odsunięcie i dosunięcie krzesła ręką, a mebel nie zmienia położenia skokiem ani nie traci podłokietników. | Klatki co 0,25 s: położenie krzesła (bez skoku między klatkami), liczba podłokietników, ciało nie przenika. | B-023, B-089 | ☐ OK ☐ FAIL |
| W-10 | Sprawdź, czy wszystkie meble i rekwizyty z mapy i tabeli ciągłości zostają na miejscu przez cały klip (nic nie znika, nie pojawia się, nie zmienia ręki). | Klatki co 0,5 s i ostatnia: lista mebli/rekwizytów odhaczana; wycinki dłoni ×2. | B-019, B-022, B-024, B-025, B-026, B-030 | ☐ OK ☐ FAIL |
| W-11 | Sprawdź, czy pojazdy jadą po torach/jezdni zgodnie z ich przebiegiem (koła na szynach, bez skręcania przez budynki). | Wycinek dołu kadru ×2 co 0,25 s. | B-085, B-086 | ☐ OK ☐ FAIL |
| W-12 | Sprawdź, czy zachowanie ludzi ma sens życiowy: rozmówcy podchodzą i stoją w dystansie rozmowy, statyści robią swoje, reakcja na zdarzenie przychodzi w ≤ 0,5 s. | Obejrzyj w czasie rzeczywistym + klatki co 0,5 s; zmierz w klatkach zdarzenie i reakcję. | B-067, B-078, B-088 | ☐ OK ☐ FAIL |
| W-13 | Sprawdź, czy akcja dłoni jest dokładnie ta z karty (która ręka, jaki ruch, gdzie) i czy nie ma gestów niezapisanych w karcie (wskazywanie palcem). | Wycinek dłoni ×2 co 0,25 s. | B-018, B-068, B-090 | ☐ OK ☐ FAIL |
| W-14 | Sprawdź, czy informacja, której nie ma w dialogu, jest pokazana akcją (rekwizyt zwrócony do odbiorcy, odbiorca na niego patrzy). | Klatki co 0,5 s w momencie z karty. | B-091 | ☐ OK ☐ FAIL |
| W-15 | Sprawdź, czy każda zmiana pozy względem poprzedniego ujęcia (np. odsunięcie z objęcia) jest pokazana akcją w kadrze. | Ostatnia klatka N−1 vs pierwsza N i przebieg N. | B-028, B-093 | ☐ OK ☐ FAIL |
| | **Kamera i cięcia** | | | |
| W-16 | Sprawdź, czy kamera robi to, co karta (statyczna = tło nieruchome; ruch = zgodny kierunek), a plan nie zmienia się w trakcie klipu (brak przenikania). | Klatki 0 s, 1,5 s i końcowa; klatki co 0,1 s pod kątem półprzezroczystego nakładania. | B-096, B-097, B-101 | ☐ OK ☐ FAIL |
| W-17 | Sprawdź, czy ostatnia sekunda klipu nie ma skoku do klatki końcowej i czy jakość obrazu nie spada względem poprzedniego ujęcia (plamy, szum). | Ostatnia sekunda klatka po klatce; gładkie powierzchnie ×3 w pierwszych klatkach kolejnych ujęć. | B-098, B-099 | ☐ OK ☐ FAIL |
| W-18 | Sprawdź, czy cięcie z poprzedniego ujęcia nie wygląda jak urwana klatka (zmienia się perspektywa tła, nie tylko wielkość postaci). | Ostatnia klatka N−1 i pierwsza N obok siebie. | B-094, B-095 | ☐ OK ☐ FAIL |
| W-19 | Sprawdź, czy tło w kolejnych ujęciach rozmowy to ten sam fragment miejsca, zgodny z kierunkiem kamery. | Klatki środkowe ujęć rozmowy obok planu miejsca. | B-054, B-057 | ☐ OK ☐ FAIL |
| | **Usta (obraz)** | | | |
| W-20 | Sprawdź, czy usta rusza wyłącznie osoba przypisana do kwestii, a pozostałe mają usta zamknięte poza swoimi oknami. | Wycinek ust każdej osoby (ok. 130×70 px) co 0,1 s w oknie każdej kwestii. | B-106, B-111, B-113 | ☐ OK ☐ FAIL |
| W-21 | Sprawdź, czy start ruchu ust jest zmierzony na wycinku ust (nie głowy) i czy długość ruchu ust zgadza się z mową netto w naturalnym tempie (±0,2 s). | Arkusz wycinków ust co 0,1 s; mowa netto z `E01_czasy_realne.json`. | B-107, B-108, B-109, B-132 | ☐ OK ☐ FAIL |
| | **MIMIKA i emocje (wideo)** | | | |
| W-22 | Sprawdź, czy mimika zmienia się płynnie i w momencie podanym w karcie (zmierz w klatkach). | Klatki co 0,1 s wokół momentu z karty; wycinek twarzy ×2; brak skoku między dwiema klatkami; ±0,3 s. | B-075 | ☐ OK ☐ FAIL |
| W-23 | Sprawdź, czy postać słuchająca reaguje (oczy, brwi, oddech), a nie jest nieruchoma jak manekin, chyba że karta każe zastygnąć. | Wycinek twarzy słuchacza co 0,5 s w oknach mowy rozmówcy. | B-065, B-071 | ☐ OK ☐ FAIL |
| W-24 | Sprawdź, czy emocja nie jest przesadzona (łzy, melodramatyczne gesty), gdy karta tego zabrania. | Klatki co 0,25 s; wycinek twarzy ×2; gesty rąk. | B-067, B-074 | ☐ OK ☐ FAIL |
| W-25 | Sprawdź spójność emocji między sąsiednimi ujęciami (ta sama emocja na cięciu, chyba że zmiana jest w akcji). | Wycinek twarzy z ostatniej klatki N−1 i pierwszej N. | B-073, B-075 | ☐ OK ☐ FAIL |
| W-26 | Sprawdź, czy ciało i gesty są rozluźnione i czułe tam, gdzie karta mówi o bliskości (objęcie, dłoń na barku), a nie sztywne i na odległość. | Klatki co 0,25 s w czasie gestu; dystans i kontakt. | B-065, B-066 | ☐ OK ☐ FAIL |
| W-27 | Sprawdź, czy wyraz twarzy w oknie mowy pasuje do tonu nagrania i do dźwięków niewerbalnych (śmiech, westchnienie — właściwa osoba, właściwa reakcja). | Odsłuch kwestii + klatki co 0,25 s okna mowy: kąciki ust, oczy, brwi. | B-069, B-072, B-073 | ☐ OK ☐ FAIL |
| W-28 | Sprawdź, czy spojrzenie trafia w rozmówcę przez cały klip. | Wycinek oczu ×2 co 0,5 s. | B-070 | ☐ OK ☐ FAIL |

## 3. Audio sceny (i audio względem obrazu)

| ID | Sprawdź | Jak sprawdzić | Rejestr | OK/FAIL |
|---|---|---|---|---|
| | **Tekst i wymowa** | | | |
| A-01 | Sprawdź, czy tekst każdego nagrania zgadza się słowo w słowo (z końcówkami rodzaju) ze scenariuszem, bez powtórzeń i bez narracji spoza kwestii. | STT (scribe_v1) każdego pliku i ścieżki sceny; porównanie tekst w tekst; liczba wystąpień kwestii = 1. | B-120, B-121, B-122, B-125, B-129, B-130 | ☐ OK ☐ FAIL |
| A-02 | Sprawdź, czy język nagrania jest językiem z karty, a głos pochodzi z ElevenLabs (dźwięk generatora wideo wyciszony). | STT z wykrywaniem języka; ffprobe mapowania strumieni w złożeniu. | B-123, B-124 | ☐ OK ☐ FAIL |
| A-03 | Sprawdź, czy głos należy do postaci (ID głosu z tabeli głosów) i jest czysty, bez pogłosu i „pudełka”. | Nazwa/ID głosu z logu generacji vs tabela; odsłuch na słuchawkach, porównanie z innymi kwestiami postaci. | B-126, B-127 | ☐ OK ☐ FAIL |
| A-04 | Sprawdź, czy ostatnie słowo nie jest ucięte (cisza ≥ 0,1 s na końcu pliku). | silencedetect + odsłuch końcówki. | B-128 | ☐ OK ☐ FAIL |
| | **MIMIKA i emocje (audio względem obrazu)** | | | |
| A-05 | Sprawdź, czy ton kwestii odpowiada sytuacji i relacji postaci (troska, nie euforia; skromnie wobec profesora; neutralnie w sprawach codziennych; spokojnie w sprawach rzeczowych). | Odsłuch całej kwestii do końca; porównanie z opisem emocji w karcie i relacją w scenariuszu. | B-115, B-117, B-118, B-119 | ☐ OK ☐ FAIL |
| A-06 | Sprawdź, czy dźwięki niewerbalne (śmiech, westchnienie) mają natężenie i długość z karty i są tej osoby, która w obrazie reaguje. | Odsłuch; długość (np. śmiech ≤ 1,5 s); poziom nie wyższy niż kwestie; zestaw z klatkami twarzy. | B-069, B-116 | ☐ OK ☐ FAIL |
| A-07 | Sprawdź, czy emocja nagrania zgadza się z mimiką w obrazie w tym samym oknie (miękko/ciepło → rozluźniona twarz, półuśmiech). | Odsłuch + klatki co 0,25 s okna mowy. | B-072, B-073 | ☐ OK ☐ FAIL |
| | **Tempo** | | | |
| A-08 | Sprawdź, czy żadna kwestia nie jest przyspieszona ani zwolniona (tempo 1,0; długość w miksie = długość pliku ±1 %). | Skrypt miksu: filtry atempo; pomiar długości kwestii w miksie i w pliku. | B-131, B-132 | ☐ OK ☐ FAIL |
| A-09 | Sprawdź, czy odstępy między kwestiami wynoszą ≤ 1 s, a każdy dłuższy ma uzasadnienie w karcie. | silencedetect: koniec kwestii → start następnej; tabela odstępów. | B-133, B-134 | ☐ OK ☐ FAIL |
| | **Synchronizacja dźwięku z obrazem** | | | |
| A-10 | Sprawdź, czy start każdej kwestii (i szeptu) jest dokładnie w klatce otwarcia ust (\|Δ\| ≤ 0,05–0,1 s), a koniec nie wychodzi poza ruch ust. | Arkusz wycinków ust co 0,1 s vs start mowy w osi miksu. | B-106, B-107, B-108, B-110, B-114 | ☐ OK ☐ FAIL |
| A-11 | Sprawdź, czy każdy efekt (drzwi, telefon, krzesło, kroki, pióro) startuje na zmierzonej klatce zdarzenia, a efektu nie ma bez zdarzenia w kadrze. | Lista zdarzeń z klatkami; start efektu w osi (\|Δ\| ≤ 0,1 s). | B-110, B-142, B-143, B-144 | ☐ OK ☐ FAIL |
| A-12 | Sprawdź, czy rodzaj efektu pasuje do przedmiotu w kadrze (drewniane krzesło po podłodze, fotel na kółkach, spokojny chód bez kroków) i nie ma kliknięć. | Odsłuch; szczyty < 5 ms w widmie/oscylogramie; porównanie z kadrem. | B-142, B-145 | ☐ OK ☐ FAIL |
| A-13 | Sprawdź, czy każde ważne zdarzenie dźwiękowe w kadrze (pojazd, drzwi, telefon) ma efekt albo zapisaną decyzję „bez”. | Lista zdarzeń z kadru vs lista efektów w miksie. | B-143, B-147 | ☐ OK ☐ FAIL |
| | **Tła i poziomy** | | | |
| A-14 | Sprawdź, czy tło brzmi jak to miejsce (biuro, nie transformator; cichy oddział; laboratorium bez ulicy) i nie ma ciągłego buczenia. | volumedetect lowpass=200 vs highpass=200 (niskie ≥ 15 dB ciszej); silencedetect −65 dB (tło ma przerwy); odsłuch. | B-139, B-140, B-141 | ☐ OK ☐ FAIL |
| A-15 | Sprawdź, czy przewidziane tła z inwentarza audio zostały użyte albo jest zapisana decyzja. | Inwentarz audio vs lista ścieżek w miksie. | B-146 | ☐ OK ☐ FAIL |
| A-16 | [Próg tła ZASTĄPIONY przez A-21 / B-202 (ECHO-185/188/199): tło ≥ 27 LU pod mową; część o efektach i rozrzucie kwestii obowiązuje; odsyłacz: B-202] Sprawdź, czy tło jest ≥ 15–20 dB poniżej kwestii, drobne efekty ≥ 20 dB poniżej mowy, a kwestie są wyrównane (rozrzut ≤ 2 LU). | ebur128/volumedetect: kwestie, tło w oknach bez mowy, efekty osobno. | B-135, B-136, B-137, B-202 | ☐ OK ☐ FAIL |
| A-17 | Sprawdź, czy plik ma strumień audio i dźwięk w każdym ujęciu (> −60 dB). | ffprobe + volumedetect w oknie każdego ujęcia. | B-138 | ☐ OK ☐ FAIL |

## 4. Montaż i plik dla właściciela (oraz proces)

| ID | Sprawdź | Jak sprawdzić | Rejestr | OK/FAIL |
|---|---|---|---|---|
| | **Złożenie** | | | |
| M-01 | Sprawdź, czy złożenie zawiera sceny w kolejności z tabeli NUMERACJA_SCEN (bloki P jako sceny) i tylko zaakceptowane wersje klipów i dźwięków. | Lista wejść skryptu montażu vs tabela numeracji i lista zaakceptowanych `_vN`. | B-153, B-157, B-167 | ☐ OK ☐ FAIL |
| M-02 | Sprawdź, czy po złożeniu przesunięcie audio względem obrazu jest takie samo jak w plikach scen (0,000 s) — co 5 s i na początku każdej sceny. | Porównanie złożenia z plikami scen; odsłuch początku każdej sceny i pierwszej kwestii. | B-148, B-156 | ☐ OK ☐ FAIL |
| M-03 | Sprawdź, czy poprawka zmieniła tylko poprawiany element, a reszta jest bitowo/strumieniowo taka sama jak w poprzedniej wersji. | Sumy kontrolne lub porównanie strumieni niezmienianych klipów i audio. | B-154 | ☐ OK ☐ FAIL |
| M-04 | Sprawdź, czy długość sceny (ffprobe) zgadza się z poleceniem właściciela, a przy niejasnej liczbie wysłano wcześniej zdanie potwierdzenia. | ffprobe; cytat polecenia i potwierdzenia w raporcie. | B-149, B-165 | ☐ OK ☐ FAIL |
| | **Napisy w filmie** | | | |
| M-05 | Sprawdź, czy plansze tytułowe i napisy czasu są w miejscu z polecenia (ZERO na początku, ADAM na końcu; „T−N” na początku sceny; retrospekcje „CITY. N YEARS AGO” po angielsku) i mają poprawny tekst znak po znaku. | Klatki 0–5 s każdej sceny i ostatnie 6 s filmu; tekst czytany znak po znaku (minus U+2212). | B-063, B-150, B-151, B-152 | ☐ OK ☐ FAIL |
| | **Plik i raport dla właściciela** | | | |
| M-06 | Sprawdź, czy nazwy plików układają się alfabetycznie w kolejności filmu, wg wzoru `E01_SCENANN_ADAM_<Tytuł>.mp4`, z nową numeracją, a w raporcie każde ujęcie ma folder lub nową nr sceny z dawną w nawiasie. | `ls` posortowany; przegląd odwołań w raporcie. | B-159, B-160 | ☐ OK ☐ FAIL |
| M-07 | Sprawdź, czy plansze i zestawienia pokazują tylko najnowsze wersje, a podpisy są duże, białe na czarnym pasku, ze statusem słowem. | Plansza w pomniejszeniu do 50 %; nazwy plików z najwyższym `_vN`. | B-158, B-161, B-175 | ☐ OK ☐ FAIL |
| M-08 | Sprawdź, czy każdy plik jest w repozytorium (commit + push) i ma ≤ 90 MB. | `git status` czysty; `kontrola_rozmiaru.sh`. | B-155 | ☐ OK ☐ FAIL |
| M-09 | Sprawdź, czy wynik przeszedł niezależną kontrolę Evaluatora z dowodami przed wysłaniem, a FAIL nie trafił do właściciela. | Raport Evaluatora z wycinkami; brak pozycji FAIL. | B-162, B-163 | ☐ OK ☐ FAIL |
| | **Proces i komunikacja** | | | |
| M-10 | Sprawdź, czy każda uwaga właściciela od ostatniej wysyłki ma pozycję na liście zmian, a każda decyzja ECHO dla sceny jest wdrożona w pliku albo oznaczona jako otwarta. | Lista uwag z czatu obok listy zmian; decyzje ECHO vs zawartość pliku (STT, klatki). | B-027, B-164, B-168 | ☐ OK ☐ FAIL |
| M-11 | Sprawdź, czy przed każdym płatnym wywołaniem jest zatwierdzona plansza/klatka, zdanie „co zmieniam” i zgoda właściciela z nazwą ujęcia i kwotą, a ujęcia generowane są po jednym. | Cytat zgody w raporcie; link do zaakceptowanej klatki; log kosztów. | B-165, B-169, B-170, B-171, B-181 | ☐ OK ☐ FAIL |
| M-12 | Sprawdź, czy raport podaje koszt każdego wywołania, sumę i źródło liczby. | Raport vs log kosztów. | B-172 | ☐ OK ☐ FAIL |
| M-13 | Sprawdź, czy wiadomość do właściciela jest po polsku, na „ty”, z pytaniami A/B/C, instrukcje mają jeden krok z pełną ścieżką, a nazwy narzędzi i projektów są cytowane dosłownie. | Przegląd wiadomości przed wysłaniem. | B-166, B-173, B-174, B-175 | ☐ OK ☐ FAIL |
| M-14 | Sprawdź, czy dokumentacja (scenopis wg filmu, karty, REGENERACJA) odpowiada temu, co jest w filmie, a nowe błędy są dopisane do rejestru. | Scenopis vs złożona scena (czasy, ujęcia, akcje); nowe uwagi → pozycje B-nnn. | B-176, B-177 | ☐ OK ☐ FAIL |
| M-15 | Sprawdź, czy wynik skryptów pomocniczych (dopasowanie kwestii do ujęć) przypisuje każdą kwestię do dokładnie jednego ujęcia. | Lista kwestii sceny vs wynik skryptu. | B-179 | ☐ OK ☐ FAIL |

## 5. Checklisty tematyczne — uzupełnienie PROCES-013 (ECHO-150…201, sceny 5–6, T−10, miks, części)

Dopisane 2026-12-07 (ZERO-E01-PROCES-013). Obowiązują RAZEM z sekcjami 1–4 (nie zamiast nich). Każdy punkt: wynik **OK** albo **FAIL**, odsyła do pozycji B-nnn w `REJESTR_BLEDOW_E01.md`. Wzorce liczbowe: mowa −20,5 LUFS (odcinki mowy), muzyka względem pliku −18,8 / −23,2 / −18,8 dB, tło ≥ 27 LU pod mową, TP ≤ −1 dBTP, bez limitera.

### 5a. Generowanie i weryfikacja klatek / zdjęć (także przyszłe generowanie przez API GPT)

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| K-23 | Sprawdź, czy każde widoczne krzesło przy biurku jest zajęte przez siedzącego, pracującego człowieka, a wolne jest tylko jedno ustalone miejsce (w planie ogólnym) — w zbliżeniach zero wolnych. | Pełna klatka + wycinek ×3–5 każdego krzesła; liczba wolnych: 1 (plan ogólny) / 0 (reszta); krzesło nierozstrzygalne = FAIL do wyjaśnienia. | B-182 | ☐ OK ☐ FAIL |
| K-24 | Sprawdź, czy nikt w tle nie stoi i nikt nie przypomina bohaterów (kok, kolor włosów, telefon przy uchu, strój). | Głowa wyżej niż linia głów siedzących na tej samej głębokości = stoi; wycinek ×2 każdej osoby obok referencji bohaterów. | B-182 | ☐ OK ☐ FAIL |
| K-25 | Sprawdź, czy liczba sztuk każdego rekwizytu (kartki, telefony, monitory, kubki) jest równa liczbie z tabeli rekwizytów — w każdym ujęciu, w którym miejsce jest w kadrze. | Tabela rekwizytów z liczbą sztuk; policz na pełnej klatce + wycinek ×3 blatu; każda różnica = FAIL. | B-183 | ☐ OK ☐ FAIL |
| K-26 | Sprawdź, czy rekwizyt ma ten sam model, orientację i elementy we wszystkich ujęciach (ekranem w dół/do góry, telefon ekranem do policzka, słuchawki z mikrofonem, przycisk home). | Wycinki ×3 rekwizytu ze wszystkich ujęć w jednym rzędzie, porównane z tabelą rekwizytów. | B-184 | ☐ OK ☐ FAIL |
| K-27 | Sprawdź, czy strony (ręka, ucho, mikrofon, położenie na blacie) zgadzają się z kartą po przeliczeniu z układu kadru na układ postaci, a polecenie opisuje strony w układzie kadru. | Wycinek twarzy ×2: które ucho widać (bliższe kamerze), skąd wchodzi ramię; tabela lewo/prawo w raporcie; w poleceniu słowa „frame-left/right”. | B-185 | ☐ OK ☐ FAIL |
| K-28 | Sprawdź, czy w kadrze jest dokładnie tyle ekranów/telebimów z mapą, ile w mapie miejsca, po właściwej stronie, a tło zbliżenia pochodzi z klatki kanonicznej sceny (w dużym zbliżeniu tło nieostre, bez czytelnej mapy). | Policz ekrany z mapą (np. = 1); strona telebimu i okien vs mapa miejsca dla tej kamery; plik tła w poleceniu = klatka kanoniczna. | B-186 | ☐ OK ☐ FAIL |
| K-29 | Sprawdź, czy na klawiaturach, ekranach i kartkach nie ma czytelnych znaków, cyfr ani logo marek. | Wycinek ×3 każdej klawiatury i ekranu; resztki 1–5 px niewidoczne w 480p = UWAGA; w poleceniu „blank keys, no letters, no digits, no logos”. | B-187 | ☐ OK ☐ FAIL |
| K-30 | Sprawdź, czy kolejność planów od kamery jest fizycznie możliwa (nic, co stoi „za”, nie leży bliżej kamery) i czy opis kadru detalu mówi, co jest przy której krawędzi. | Plan ułożenia blatu/sali obok klatki; kolejność warstw od kamery. | B-188 | ☐ OK ☐ FAIL |
| K-31 | Sprawdź, czy poprawka zmieniła tylko zatwierdzone obszary: kadr nieprzesunięty, postać nieprzerysowana, wcześniejsze elementy „OK” nadal OK, a sąsiednie ujęcia nadal różnią się planem. | Dwie mapy różnic w natywnych współrzędnych: względem kanonicznego mastera poza sumą zatwierdzonych masek oraz względem poprzedniego wariantu poza maską bieżącej poprawki. Dla każdej: liczba zmienionych pikseli, obwiednia zmian i średnia różnica poza maską ≤ 0,5/255. Sprawdź przesunięcie górnej części kadru: 0,0 (±2 px); różnica jasności sąsiednich ujęć (427×240) ≤ ok. 20 = ten sam kadr = FAIL. | B-189, B-191 | ☐ OK ☐ FAIL |
| K-32 | Sprawdź, czy po edycji nie ma śladów łatki: przezroczystych postaci/mebli, „duchów” usuniętych przedmiotów, smug, obcych odcieni. | Mapa różnic + wycinki ×3–6 z autokontrastem; profil jasności w poprzek łatki (spadek > ok. 20 = smuga); R−G blatu/podłogi ±2 od oryginału. | B-190 | ☐ OK ☐ FAIL |
| | **Generowanie przez API GPT (od ECHO-201)** | | | |
| K-33 | Sprawdź, czy pierwsza seria nowym narzędziem zaczęła się od testu na jednym obrazie, a koszt/limit dostawcy był potwierdzony przed serią i każda wersja (także w pętli poprawek z limitem według instrukcji klatek) przeszła Evaluatora. | Raport: plik testowy, potwierdzenie kosztu, raport Evaluatora dla każdej wersji `_vN`. | B-189, B-190 | ☐ OK ☐ FAIL |
| K-34 | Sprawdź, czy polecenie dla generatora obrazu zawiera: referencję postaci i klatkę kanoniczną sceny jako wejście, liczbę osób i liczbę sztuk rekwizytów („exactly N”), strony w układzie kadru, zakaz tekstów/logo, zakaz stojących statystów i sobowtórów — i nie zawiera starych, sprzecznych zdań. | Polecenie obok karty i tabeli rekwizytów, pozycja po pozycji (jak K-19). | B-182, B-183, B-185, B-186, B-187 | ☐ OK ☐ FAIL |
| K-35 | Sprawdź, czy teksty, które mają być czytelne (napis czasu, pasek, nazwa na wyświetlaczu), NIE są generowane w obrazie, tylko dodawane w montażu. | Lista napisów sceny: każdy oznaczony „montaż”; obraz bez czytelnego tekstu (K-29). | B-187, B-216 | ☐ OK ☐ FAIL |

#### Dowód dla klatki: plik natywny, eksport i regresje (ECHO-215)

1. **Dwa tory.** Zachowaj plik kandydata w natywnej rozdzielczości do kontroli pikseli oraz dokładny eksport według briefu, np. 1920×1080, pełne 16:9 bez ramek dla sc. 7–8. Podaj dla każdego nazwę, wersję, rozmiar i SHA-256. Gdy pliki się różnią, zapisz prostokąt kadrowania w pikselach `[x0,y0,x1,y1)`, proporcjonalną skalę, metodę próbkowania i wersję narzędzia. Niezależnie odtwórz eksport i porównaj piksele; nie rozciągaj obrazu ani nie maskuj formatu ramką. Jeżeli transformacja nie zachodzi, odnotuj to.
2. **Lokalność (K-31).** Podaj wersję i SHA-256 kanonicznego mastera, poprzedniego wariantu i masek użytych do porównań. Podaj współrzędne, rozmiar, użyty kanał i definicję pikseli maski. Nie wyznaczaj maski dopiero z mapy różnic. Przy zamrożonym historycznym tle wymagaj zera zmian poza dozwolonym obszarem. Pierwszą lokalną edycję porównaj z masterem w obu rolach; gdy odrębna baza nie ma zastosowania, odnotuj to z uzasadnieniem. Nawet przy spełnionym progu widoczna nowa regresja = FAIL.
3. **Mikroregresje i cała kompozycja.** Obejrzyj w 100% oraz w wycinkach ×3–6 obszar poprawki, jego brzeg i sąsiedztwo. Sprawdź ciągłość cienkich przewodów, ich punkty mocowania i zasłonięcia, dłonie/chwyt i styk z rekwizytem oraz szwy, obwódki i przenikanie warstw. Następnie osobno obejrzyj cały eksport, także brzegi po kadrowaniu: porównaj z kartą ujęcia, mapą miejsca, klatką kanoniczną i właściwymi sąsiadami. Sprawdź plan, kąt, postacie, scenografię, rekwizyty i światło; zgodność maski nie zastępuje zgodności kompozycji.
4. **Raport per zarzut.** Dla każdego stałego ID zapisz: oczekiwane → zaobserwowane → dowód (plik/wersja/SHA-256 sprawdzanej klatki, położenie/wycinek albo pomiar) → werdykt. Do kolejnej roli przekazuj dokładnie sprawdzony wariant. Nowe bajty wymagają nowego hasha i ponownej kontroli, nie odziedziczonego CLEAR.

#### Uzupełnienie 2026-12-09: wykryte błędy ZERO sc. 7–8

Stosuj razem z K-31/K-32 i dowodem natywnej klatki. Dla istniejącego miejsca obowiązują prawdziwe sąsiednie ujęcia; decyzja o prowizorycznej wersji nie zmienia kanonu.

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| K-36 | Porównaj co najmniej trzy odpowiadające sobie widoczne stałe punkty, które nie leżą na jednej linii, oraz relacje głębi i kierunki zbiegu. To kontrola wizualna, nie dowód odtworzenia projekcji; przy niedostatecznych dowodach geometria pozostaje WAIT. Ustaw właściwą stronę, wysokość i skalę. Dla tego samego miejsca użyj wcześniejszych lub późniejszych prawidłowych ujęć, nie nowej scenografii. | Porównanie pełnych PNG: horyzont i kierunki zbiegu, pozycje kotwic względem osób i obiekty ucięte przez kadr. Sama zmiana skali postaci nie dowodzi zmiany osi. | B-227, V-55 | ☐ OK ☐ FAIL |
| K-37 | Zachowaj jeden rzut pomieszczenia, kotwice widoczne w M09/B1, mapę kamer i orientację drzwi/okien. Dla znanej sali odtwórz brakujący kąt z rzeczywistych sąsiednich klatek; projekt od zera tylko dla niewystępującego miejsca. | Na rzucie i parze klatek zaznacz N/E/S/W, wzajemne położenie drzwi, tablicy, blatu i otworów, rzeczywiście widoczne kotwice oraz niewiadome. Brak rozpoznawalnych dowodów geometrii = WAIT, nie PASS. | B-228, V-56 | ☐ OK ☐ FAIL |
| K-38 | Zapisz w tabeli sztukę, położenie i anatomiczną dłoń właściciela. W D3 dokładnie trzy puste luźne kartki w lewej dłoni Marka; prawa na stole, łyżka Very w prawej. | Wycinek w natywnej rozdzielczości/×2: trzy dające się prześledzić krawędzie, ręka połączona przez nadgarstek do właściwego ramienia. Niejednoznaczność = nie zaliczaj. | B-229, V-57 | ☐ OK ☐ FAIL |
| K-39 | Zamroź dokładny START, wpisz dozwolone zmiany pozy/rekwizytów i obszary odsłonięcia. Dalsza klatka może użyć dokładnego szkicu do produkcji roboczej, lecz weryfikacja ciągłości wymaga przyjętego poprzednika. | Zestaw START/END na tej samej siatce, checklistę ruchów i tabelę pozostałych kotwic/rekwizytów. Brak poprzednika = WAIT; rzeczywiście usunięty lub przesunięty obiekt poza opisanym ruchem = FAIL. | B-230, V-58 | ☐ OK ☐ FAIL |
| K-40 | Spisz widoczne miejsca i ich obsadę; tylko wyraźnie dozwolone w karcie krzesło jest puste. Przy usunięciu oparcia pokaż odsłonięty istniejący ekran lub neutralną geometrię, nie domalowany tablet. | W każdym miejscu pokaż siedzącą pracującą postać albo uzasadniony wyjątek, zarys oparcia/podstawy, monitor z ramką i relację do biurka w natywnej skali. Ujęcie z jedną osobą z przodu nie oznacza pustej sali. | B-231, V-59 | ☐ OK ☐ FAIL |
| K-41 | Sprawdź jedną ścianę czołową, zweryfikowaną kolejność ściana–panel–telefon–okno, cechy aparatu i stan widełek; brakujący fragment może pozostać poza kadrem, jeśli karta to dopuszcza. Pięć przycisków jest cechą obecnej prowizorki, nie decyzją D6. | Porównaj powiększenia faktycznego modelu, liczbę widocznych przycisków, tę samą stronę i stan słuchawki oraz przebieg przewodu. Nie używaj innego roboczego donora jako kanonu; D6 oceniaj oddzielnie. | B-232, V-60 | ☐ OK ☐ FAIL |
| K-42 | Tam, gdzie karta wymaga tylko krawędzi, cofnij obudowę za policzek do dalszego prawego ucha i trzymaj prawą dłonią. Nie przenoś automatycznie wymogu B35 na inne plany. Zachowaj bliższe ucho, usta i pojedynczy ciągły przewód. | Wycinek anatomii i całego przewodu: dłoń od ramienia, punkt styku, widoczna część słuchawki zgodna z danym blokiem, ostre i ciągłe granice dłoni/ubrania lub naturalne zasłonięcie. | B-233, V-61 | ☐ OK ☐ FAIL |
| K-43 | Przed generacją wskaż kółkiem/obrysem pełny ślad, w tym cień, odbicie i odsłonięte tło aż do brzegu. Mała maska to najwęższy obszar obejmujący CAŁY problem, nie jego fragment. Przy powtórce z tym samym śladem zaplanuj inną geometrię maski, zamiast przesuwać prostą granicę. | Oceń przy normalnej skali i w 1:1 oraz wycinku ×2–3. Sprawdź ciągłość fug/światła/włókien, kontrolny profil po obu stronach granicy i naturalny mechanizm odsłonięcia; same liczby lub 0 zmian poza maską nie zaliczają treści. | B-234, V-62 | ☐ OK ☐ FAIL |
| K-44 | Wybieraj osobne zaznaczenie pomocnicze (nie do wyjścia) i zamrożony oryginał. O ile donor daje się wyrównać, przenieś tylko zatwierdzone piksele przez maskę; nigdy nie przeskalowuj zamrożonej bazy. Uzgodnij rzeczywistą alpha i definicję zera w jej natywnej głębi. | Zapisz SHA PNG bazowego/donora/maski/wyniku, siatkę i kanały, obwiednię/obszar zmienionych RGB poza i wewnątrz, a także 0 zmian w istotnych polach wyłączonych (np. usta, oczy, ręka, schemat, kreda). Rozbieżna siatka nie dowodzi V04; obrys nie trafia do wyniku. | B-235, V-63 | ☐ OK ☐ FAIL |
| K-45 | Rozmywaj spójnie dwa istniejące tylne okna/parapety według głębi; miękka granica po stronie tła, oddzielona od włosów, karku i ramienia. Nie przestawiaj geometrii ani nie dodawaj niewidocznych elementów. | Zobacz pełną klatkę i crop ×2 przy głowie, parapecie i skraju szprosów: bez skoku ostrości w tej samej płaszczyźnie. Zgodne tło pozostaje miękkie, a twarz i sylwetka są ostre bez nowego halo. | B-236, V-64 | ☐ OK ☐ FAIL |
| K-46 | Przed wywołaniem potwierdź obsługiwany tor pełnego zapisu/odczytu. Chroń zachowany wynik; nie powtarzaj bez nowej zdolności zapisu i braku istniejącego pliku. Zapisuj role/etapy i ponowną zgodę osobno; 5 ocenionych korekt w puli, suma nie zeruje się. | Dowód START to realne wywołanie, dowód pliku to pełny, dekodowalny PNG z SHA po odczycie, dowód rundy to nowy oceniony obraz. Eksport ma odrębny SHA/transformację; szkic D2/D6 i jego kontrola nigdy nie są kanonem, Final Control ani zgodą do Git. | B-237, V-65 | ☐ OK ☐ FAIL |

#### Uzupełnienie 2026-12-10: błędy z weryfikacji paczki 02 (GRAF-API-002)

Źródło: `media/grafika_api/2026-12-10_weryfikacja_P02/FC_P02.md` p. 7 (claude/grafika-api f566db1); decyzja orkiestratora 2026-12-10 (f1a8ded). Stosuj razem z K-07, K-17, K-31/K-32 i dowodem natywnej klatki (ECHO-215).

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| K-47 | Sprawdź, czy rysunek na tablicy jest w stanie wymaganym dla tej klatki: stan A w UJ8-01 i na klatce startowej UJ8-02; przejście A→B w klipie UJ8-02; stan B na końcu UJ8-02 i na każdej klatce od UJ8-03 do UJ8-19 (karta P2 §3, wiersz „Schemat na tablicy”; brief §4.1 „Ciągłość” i blok 2 „tablica w stanie A na starcie”). | Wycinek tablicy ×3 sprawdzony z opisem stanu B z briefu (blok 18): jedna krótka biała strzałka między dwoma środkowymi prostokątami, jeden mały żółty znak poprawki obok niej, brak liter/pseudo-znaków; liczba i układ prostokątów jednakowe na wycinkach wszystkich klatek stanu B paczki (obok siebie) i zgodne z UJ8-01 przyjętą przez FC (brak przyjętej = ten element WAIT). Wzorcem nie jest żadna klatka z BLOCK. Każda różnica = FAIL; tablica nieczytelna = WAIT. W poleceniu: opis stanu B z briefu dosłownie. | B-239 (K-07) | ☐ OK ☐ FAIL |
| K-48 | Sprawdź, czy każda postać jest w miejscu z karty (kotwica), z którego akcja z karty jest wykonalna, a rekwizyty są po właściwej stronie postaci. | Tabela „postać → kotwica → co za plecami / po lewej / po prawej (anatomicznie)” obok sąsiedniego ujęcia tego miejsca; pomiar x środka głowy vs środek kotwicy (para monitorów, krzesło): odchyłka > ½ szerokości monitora lub krzesła = FAIL; mebel między postacią a obiektem akcji (np. krzesła między postacią a tablicą) = FAIL; rekwizyt po innej stronie postaci niż w karcie = FAIL. Wskazówka K4 (decyzja orkiestratora 2026-12-10 (f1a8ded)): „ok. 0,5 m od siebie” = odstęp środków siedzisk, krzesła prawie obok siebie z wąską szczeliną; „barki prawie się stykają” = siedzące postacie, nie krzesła. | B-240 | ☐ OK ☐ FAIL |
| K-49 | Sprawdź, czy eksport nie jest cyfrowym zbliżeniem małego wycinka, chyba że karta ujęcia wprost to przewiduje. | Rozmiar pliku natywnego vs eksport i rekord transformacji: współczynnik skali = szerokość eksportu / szerokość wycinka. Eksport z cyfrowego zbliżenia małego wycinka bez przewidzenia w karcie ujęcia = BLOCK (decyzja orkiestratora 2026-12-10 (f1a8ded)). Próg (decyzja orkiestratora 2026-12-10, wariant A (autobot/DECYZJE.md, commit 581464d)): skala > ×1,5 przy cyfrowym zbliżeniu albo wycinku, którego karta nie przewiduje = BLOCK; skala od ×1 do ×1,5 dozwolona pod warunkiem, że w paczce jest zapisana skala i dołączony plik natywny — jeśli ich brak, WAIT procesowy (ECHO-215) do czasu uzupełnienia paczki (decyzja orkiestratora 17309b6 pkt 4 oraz KOREKTA 2 zlecenia GRAF-API-003; K-52); skala = długość boku eksportu / długość boku użytego wycinka natywnego. Uzasadnienie: natywne wyjście generatora (np. 1536×1024) wymaga ok. ×1,25 do 1920×1080. Kontrola niezależna „zmniejsz ×1,5 i wróć”: obraz w odcieniach szarości (PIL `convert('L')`), zmniejszenie 1920×1080 → 1280×720 i powiększenie z powrotem do 1920×1080 filtrem Lanczos (PIL `Image.LANCZOS`) w obu krokach; wskaźnik = średnia \|eksport − wynik\| w skali 0–255; < ok. 0,5 = obraz przeskalowany (P02 tą metodą: klatki natywne 0,74–2,05; UJ8-21 0,39; UJ9-15/-17 0,29–0,30 — pomiar powtórzony w GRAF-API-003 r2). | B-241 | ☐ OK ☐ FAIL |
| K-50 | Sprawdź (Final Control / kontrola oceny), czy żaden CLEAR nie zawiera uwagi z numerem rejestru lub checklisty, która jest widoczna na obrazie. | W każdym raporcie z CLEAR wyszukaj „B-” i „K-” w uwagach; każde trafienie obejrzyj na wskazanym wycinku (położenie i powiększenie z raportu). Ślad potwierdzony przy CLEAR = FAIL oceny, werdykt klatki → BLOCK (ECHO-215 pkt 2); wielkość powiększenia potrzebnego do zobaczenia śladu nie obniża wagi. | B-242 | ☐ OK ☐ FAIL |
| K-51 | Doprecyzowanie K-17 dla planów średnich (decyzja orkiestratora 2026-12-10 (f1a8ded)): sprawdź szerokość ust (od kącika do kącika) w klatkach z mową i stan ust w klatkach bez mowy. | Zmierz w px szerokość ust od kącika do kącika ≥ ok. 40 px w eksporcie 1920×1080; ok. 29 px w ujęciach dwuosobowych, w których karta przewiduje „usta małe” (ECHO-226) (wycinek ×3). Klatka z mową (okno mowy z karty) i usta poniżej progu = BLOCK (B-112). Klatka bez mowy i usta poniżej progu: sprawdź tylko, czy usta są zamknięte i nieruchome (na START/END i w sąsiednich klatkach bez zmiany kształtu). Ślad: było „sprawdź wysokość wycinka ust w klatkach z mową i stan ust w klatkach bez mowy.” oraz „Zmierz wysokość obszaru ust w px w eksporcie 1920×1080 (od górnej krawędzi wargi górnej do dolnej krawędzi wargi dolnej, wycinek ×3). Klatka z mową (okno mowy z karty) i usta < ok. 40 px = BLOCK (B-112). Klatka bez mowy i usta < ok. 40 px: sprawdź tylko, czy usta są zamknięte i nieruchome (na START/END i w sąsiednich klatkach bez zmiany kształtu).” → jest brzmienie powyżej (decyzja orkiestratora 2026-12-10, nota 48eb079 (K-17/K-51, wariant C)). | B-112 (dopis 2026-12-10) | ☐ OK ☐ FAIL |
| K-52 | Sprawdź, czy paczka od wykonawcy zawiera komplet dowodu (lista elementów: decyzja orkiestratora 2026-12-10 (f1a8ded)): plik natywny prosto z generatora (przed eksportem), maski i łaty retuszu (jeśli były), prompt i negatyw dosłownie, parametry, SHA-256 każdego pliku. | Lista plików paczki odhaczona pozycja po pozycji; `sha256sum -c` dla każdego pliku; rozmiar pliku natywnego ≠ eksport → rekord transformacji (K-49). Brak któregokolwiek elementu = WAIT procesowy (ECHO-215, klatka niezweryfikowalna) do czasu uzupełnienia paczki, niezależnie od oceny obrazu (decyzja orkiestratora 17309b6 pkt 4 oraz KOREKTA 2 zlecenia GRAF-API-003). | B-241, B-242 (ECHO-215) | ☐ OK ☐ FAIL |

#### Uzupełnienie 2026-12-10 (2): GRAF-API-013

Źródło: temat GRAF-API-013-reguly-metoda-reka-kadr; GRAF-API-006 EVAL_a N1 (566bfe0) i FC §6 (9d8979f); GRAF-API-009 FC §2b, §3a, §5 (4fc22ab); paczka poprawek 01 §0.4, §0.5 i §3.3(c); decyzja orkiestratora 2026-12-10 (PORZADKI-sc7-sc8-04, zlecenie 00a6b04: pełna regeneracja, R5 UJ8-11 tylko jako wzór kadru); reguła FAIL za metodę: według wiadomości orkiestratora do sesji graficznej 2026-12-10 (zlecenie GRAF-API-013 pkt 3). Przykład naruszenia: UJ8-11 v2 i przekazanie Dot 21ffa34 („wyłącznie w masce ust”). Rejestr: dopisy 2026-12-10 do B-227 i B-185 oraz B-243. K-55 stosuj jako pierwszy, przed oceną pikseli; razem z K-52.

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| K-53 | Sprawdź, czy plan i skala kadru są takie jak w karcie i czy kadru nie zbliżono ani nie przycięto po to, żeby usta spełniły próg K-17/K-51. | Pełny PNG obok karty i bloku: kto stoi najbliżej kamery, na jakiej wysokości kadr przecina każdą postać (np. uda, kolana, pełna sylwetka), czy obiekty wymagane w całości są w całości (np. „stove fully in frame”). Wykonany prompt zdanie po zdaniu wobec bloku: każde dodane zdanie o kamerze, planie lub inscenizacji bez noty orkiestratora = FAIL (V-51/K-19). Plan lub skala inne niż w karcie = FAIL, niezależnie od tego, czy usta spełniają próg; próg nieosiągalny w planie z karty = DECISION_REQUIRED, nie zmiana kadru. Na START/END bez okna mowy próg ust nie obowiązuje (dopis do B-112). | B-227 (dopis 2026-12-10, GRAF-API-013) | ☐ OK ☐ FAIL |
| K-54 | Sprawdź, czy rekwizyt jest w ręce anatomicznie zgodnej z kartą, ustalonej od strony twarzy bliższej kamerze i barku, z którego wychodzi ramię. | (1) Które ucho widać, czyli która strona twarzy jest bliżej kamery; (2) z którego barku wychodzi ramię z rekwizytem (bark od strony kamery = strona widocznego ucha); (3) wycinek ×3 ramię–łokieć–dłoń, w raporcie współrzędne barku, łokcia i dłoni; (4) tabela „ucho → strona bliższa kamerze → bark → ręka anatomiczna → karta”. Niezgodność z kartą = FAIL; ciąg bark–łokieć–dłoń nieprześledzalny = WAIT. FC sprawdza rękę niezależnie także przy BLOCK z innego powodu. | B-185 (dopis 2026-12-10, GRAF-API-013), K-27 | ☐ OK ☐ FAIL |
| K-55 | Przed oceną pikseli sprawdź, czy metoda wykonania jest zgodna z metodą zapisaną w paczce poprawek (albo w późniejszej decyzji orkiestratora z commitem, która ją jawnie zmienia; dokument wykonawcy, np. przekazanie, nie zmienia metody). | (1) Metoda z paczki: typ poprawki w tabeli, punkt (c) klatki, §0.4, decyzje orkiestratora z commitem; (2) metoda podana w MANIFEST i `_produkcja.md`; (3) pliki: przy „full regeneration, no masks” brak maski, łaty, bazy do edycji i zdania EDIT SCOPE, a porównanie z poprzednim przebiegiem tej klatki nie pokazuje kadru identycznego poza małym obszarem; przy lokalnej edycji obecne baza, maska i diff według §0.4 paczki. Niezgodność = FAIL (BLOCK) niezależnie od wyglądu (według wiadomości orkiestratora do sesji graficznej 2026-12-10 (zlecenie GRAF-API-013 pkt 3)); przykład: UJ8-11 v2 (łata ust, cd04f9a) oraz kolejna poprawka „wyłącznie w masce ust” zapowiedziana w przekazaniu Dot 21ffa34 = FAIL; brak zapisu metody = WAIT procesowy (K-52). Bez decyzji orkiestratora dozwolona tylko zmiana przewidziana w paczce (§0.5 i punkty (c)/(g) klatki: przejście z lokalnej edycji na pełną regenerację). | B-243 | ☐ OK ☐ FAIL |
| K-56 | Weryfikuj źródło, dawcę i poprzednika po identyfikatorze, fazie, wersji i SHA, również po zmianie numeracji. | Zestaw manifest z ostatnimi decyzjami. Wyklucz wycofane pochodne i przebuduj zależne kadry z przyjętej bazy. | B-245 | ☐ OK ☐ FAIL |
| K-57 | Porównaj każdy kierunek kamery z rzutem i dwiema stałymi kotwicami przestrzennymi. | Zaznacz ściany, otwory, zawiasy, kierunek ruchu i dostęp do stanowiska. Przy sprzeczności zmień ustawienie kamery lub odbuduj kadr. | B-246 | ☐ OK ☐ FAIL |
| K-58 | Zablokuj model, proporcje, materiał, front, uchwyty i kolor wyposażenia we wszystkich planach. | Porównaj wycinki 1:1 w świetle i cieniu z bazą. Przy zmianie konstrukcji odtwórz przedmiot z referencji zamiast zmieniać tylko kolor. | B-247 | ☐ OK ☐ FAIL |
| K-59 | Rozpisz obsadę, pozycje, kierunki spojrzeń i fazy czynności przed i po zdarzeniu. | Nałóż kierunek spojrzenia na cel. Sprawdź cień, odbicie i przedmioty pozostałe po wyjściu. Przywróć właściwy stan i sprawdź sąsiednie plany. | B-248 | ☐ OK ☐ FAIL |
| K-60 | Przed animacją sprawdź, czy w docelowej skali da się obserwować wargi i żuchwę przez wymagane frazy. | Pokaż wycinek twarzy po eksporcie oraz plan zasłonięć. Zmień kąt lub skalę. Mowę spoza kadru uznaj tylko zgodnie z kartą. | B-249 | ☐ OK ☐ FAIL |
| K-61 | Zapisz stan otwarcia, położenie, orientację, zawartość, liczbę i rękę właściciela dla każdego rekwizytu czynnego. | Zestaw END z następnym START. Każda różnica wymaga akcji lub uzasadnionego upływu czasu. Odtwórz zgodny stan po obu stronach. | B-250 | ☐ OK ☐ FAIL |

### 5b. Wideo z klatek

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| W-29 | Sprawdź, czy zwolnienie obrazu (≤ ok. 30%, tylko w oknie mowy) jest zrobione interpolacją ruchu, a nie powtarzaniem klatek. | numpy: różnice kolejnych klatek — brak zer co N klatek poza statyką; ruch głowy i mrugnięcie klatka po klatce bez zdublowanych konturów. | B-194 | ☐ OK ☐ FAIL |
| W-30 | Sprawdź, czy na końcu i na początku ujęcia nie ma ust otwartych lub ruchomych bez dźwięku. | Wycinek ust co 0,1 s; odcinek bez dźwięku przy otwartych/ruchomych ustach ≥ 0,4 s = FAIL. | B-195 | ☐ OK ☐ FAIL |
| W-31 | Sprawdź, czy ruch ust w każdej kwestii pokrywa nagranie: \|Δ start\| ≤ 0,15 s i brak odcinka niezgodności ≥ 0,4 s (wyjątek: kwestia z decyzją o równym rozkładzie nadwyżki). | Arkusz wycinków ust co 0,1 s vs obwiednia mowy w miksie. | B-196 | ☐ OK ☐ FAIL |
| W-32 | Sprawdź PRZED generowaniem, czy okna ust w karcie i specyfikacji są policzone z pliku audio, który faktycznie wchodzi do miksu (próg −35 dBFS, ≥ 3 ramki 10 ms) i różnią się od pomiaru o ≤ 40 ms. | Skrypt Δ start/Δ koniec dla każdej kwestii; nazwa pliku w karcie = plik w skrypcie miksu. | B-197 | ☐ OK ☐ FAIL |
| W-33 | Sprawdź PRZED generowaniem, czy długość klipu ≥ wycinek z mową + 1 s zapasu. | Tabela ujęć: długość_generowana − wycinek ≥ 1,0 s. | B-198 | ☐ OK ☐ FAIL |
| W-34 | Po wyrównaniu tła śledź w całym klipie wysokość głowy, szerokość barków i punkty podparcia względem dwóch stałych elementów. | Pokaż przebieg i skrajne klatki. Odróżnij perspektywę i zmianę pozy od rozciągania. Ustabilizuj warstwę lub dograj bez deformacji. | B-251 | ☐ OK ☐ FAIL |
| W-35 | Śledź każdą wymaganą postać i jej czynność od pierwszej do ostatniej klatki, również przy zmianie głównego bohatera. | Zapisz momenty zasłonięcia i powrotu. Brak uzasadnionej trajektorii lub wymaganego ruchu wymaga odtworzenia ruchomej warstwy albo dogrywki. | B-252 | ☐ OK ☐ FAIL |
| W-36 | Sprawdź każdą fazę chwytu, kontaktu, okluzji, przeniesienia ciężaru i puszczenia przedmiotu lub osoby. | Przejrzyj zbliżenie klatka po klatce. Popraw razem dłoń, obiekt, przesłonięcie i cień. Sprawdź krawędzie maski, rozmycie i liczbę palców. | B-253 | ☐ OK ☐ FAIL |
| W-37 | Dla każdej frazy i krótkiej odpowiedzi porównaj wargi mówiącego oraz słuchaczy z rzeczywistym miksem na początku, w środku, w pauzach i na końcu. | Dołącz wycinki z czasami i obwiednię dźwięku. Przy braku ruchu dograj obraz. Przy błędnym czasie dopasuj lokalnie i sprawdź ponownie, bez przesuwania całej sceny. | B-254 | ☐ OK ☐ FAIL |
| W-38 | Oddziel ruch kamery od ruchu postaci i tła. Porównaj wykonanie z czasownikami w karcie ujęcia. | Po wyrównaniu kadru sprawdź gesty, oddech i kierunek ruchu. Usuń pętle, cofanie ruchu i zamrożenia. Statyczny plan oznacz jawnie i dopuść tylko przy zgodnej intencji. | B-255 | ☐ OK ☐ FAIL |

### 5c. Audio i miks

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| A-18 | Sprawdź, czy każdy plik kwestii ma głos postaci z tabeli głosów i tekst kwestii (nie cudzy plik, nie inna kwestia, dziecko nie dorosłym głosem). | `media/elevenlabs_historia/indeks.json`: voice_name i text dla każdej kwestii; 100% zgodności. | B-199 | ☐ OK ☐ FAIL |
| A-19 | Sprawdź, czy muzyka (i dżingiel) ma względem pliku muzyki ok. −18,8 dB przed pierwszą i po ostatniej kwestii oraz ok. −23,2 dB pod dialogiem (±0,5 dB), z rampami 0,5 s na starcie 1. i końcu ostatniej kwestii. Wyjątki: patrz A-27. | Stem = miks − wersja bez muzyki; regresja względem pliku muzyki w oknach 0,25–0,5 s; różnica przed−pod 4,3–4,6 dB. | B-200 | ☐ OK ☐ FAIL |
| A-20 | Sprawdź, czy rampa wejścia jest liczona od faktycznego początku dźwięku (pierwsza próbka > −60 dBFS): 0,5 s dla muzyki tła, ok. 20 ms dla dżingla z uderzeniem, bez skoku i bez trzasku. | Pierwsze 0,25 s stemu dżingla ≤ 1 dB pod korpusem; muzyka bez skoku > 6 dB w 50 ms; pierwsze próbki ~0. | B-201 | ☐ OK ☐ FAIL |
| A-21 | Sprawdź, czy tło (ambient, klawiatura, gwar) jest cichym szumem: mowa − tło ≥ 27 LU (wyjątek tylko zapisany w karcie/ECHO), a efekty zdarzeń zostały bez zmian. **Zastępuje próg tła z A-16.** | ebur128/RMS tła w oknach ≥ 0,5 s od mowy vs mowa; przy zmianie: regresja tło −6,0 ±0,1 dB, dialog ±0,1 dB. | B-202, B-135 | ☐ OK ☐ FAIL |
| A-22 | Sprawdź, czy mowa sceny ma −20,5 LUFS ±1,0 LU na odcinkach mowy (wzorzec sc. 5), podniesiona przy złożeniu skryptem sceny, bez dublowania. | ebur128 na odcinkach mowy (detektor −35 dBFS); korelacja różnicy nowa−stara z maksimum na 0 próbek, cepstrum bez grzebienia. | B-203 | ☐ OK ☐ FAIL |
| A-23 | Sprawdź, czy szczyt po KAŻDYM renderze/kodowaniu (scena i część) jest ≤ −1 dBTP i żadna próbka nie jest obcięta. | ebur128 TP + nadpróbkowanie ×8; 0 próbek \|x\| ≥ 0,999. | B-204 | ☐ OK ☐ FAIL |
| A-24 | Sprawdź, czy charakter muzyki pasuje do każdej części sceny (miejsce, nastrój), a zmiana utworu wypada na cięciu. | Tabela części sceny vs utwór; przejście ±0,1 s od cięcia; odsłuch. | B-205 | ☐ OK ☐ FAIL |
| A-25 | Sprawdź, czy dżingiel/sygnał ma charakter z decyzji (np. serwis TV: rytmiczne sygnały 3–4 s, bez motywów realnych stacji), wybór właściciela jest zapisany, a plik źródłowy nie przesterowuje miksu. | Opis charakteru w raporcie + ECHO z wyborem; szczyt źródła po dekodowaniu; 0 próbek ≥ 0,999 w miksie. | B-206 | ☐ OK ☐ FAIL |
| A-26 | Sprawdź, czy w miksie nie ma limitera ani normalizacji (poziomy ustawione stałym wzmocnieniem). | Szczyt stemu = szczyt pliku + wzmocnienie (±0,2 dB); log skryptu miksu bez `alimiter`/`loudnorm`/`dynaudnorm`. | B-200, B-203, B-204 | ☐ OK ☐ FAIL |
| A-27 | Sprawdź, czy wyjątki od wzorca muzyki są zastosowane i NIE zgłoszone jako FAIL: scena 1 — muzyka celowo cicha pod szeptem (ok. −29,5 dB wzgl. pliku, ECHO-199); scena 0 (czołówka) — bez zmian, wzorca wzgl. pliku nie stosuje się (ECHO-199). Nowy wyjątek tylko z ECHO. | Lista wyjątków z ECHO obok wyników A-19; scena z wyjątkiem mierzona względem swojego zaakceptowanego poziomu (±0,5 dB). | B-200 | ☐ OK ☐ FAIL |
| A-28 | Odsłuchaj eksport bez podpowiedzi, zapisz słowa i mówcę, porównaj z ostatnią decyzją i tym, co postać widzi lub wie. | Podaj plik głosu i czas. Usuń poprzednią frazę, dopasuj nową do pauzy i sprawdź brak podwójnego głosu, także po scaleniu części. | B-256 | ☐ OK ☐ FAIL |
| A-29 | Porównaj głos mówiący, oddech i reakcję z zatwierdzonym głosem tej samej postaci na danym etapie historii. | Przeprowadź odsłuch porównawczy bez tekstu. Gdy słowa są niezrozumiałe lub barwa zmienia wiek, popraw interpretację i nagraj ponownie. Sam pomiar wysokości nie rozstrzyga. | B-257 | ☐ OK ☐ FAIL |
| A-30 | Przed nagraniem określ bodziec, intencję, siłę i wygaszenie reakcji. Odsłuchaj z poprzednią kwestią i następnym gestem. | Porównaj moment wdechu, akcent i wybrzmienie z mimiką. Usuń powtórzony akcent lub wymień wykonanie, jeśli odbiorca rozpoznaje inną emocję. | B-258 | ☐ OK ☐ FAIL |
| A-31 | Po każdym cięciu zestaw wszystkie efekty, ich początki i pogłosy z widoczną akcją lub uzasadnionym źródłem poza kadrem. | Odsłuchaj osobne ścieżki i miks po obu stronach cięcia. Usuń osierocony efekt z wybrzmieniem, zachowaj atmosferę i muzykę. | B-259 | ☐ OK ☐ FAIL |
| A-32 | Sprawdź ciągłość oddechu i obwiedni po połączeniu próbek oraz głośność względem sąsiednich wypowiedzi. | Porównaj solo i miks w słuchawkach. Usuń sztuczne luki, trzaski, pętle i zbyt długi ogon. Skontroluj oba kanały i poziomy po kodowaniu. | B-260 | ☐ OK ☐ FAIL |

### 5d. Montaż i timing

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| T-01 | Sprawdź, czy każda odpowiedź w dialogu zaczyna się ≤ 1,0 s po końcu poprzedniej kwestii (dłużej tylko przy akcji/ciszy zapisanej w scenariuszu). | Obwiednia RMS 10 ms: luka przy progu −35 dB i do końca wybrzmienia; > 1,0 s bez zapisu = FAIL; 0,95–1,0 s = UWAGA. | B-209 | ☐ OK ☐ FAIL |
| T-02 | Sprawdź, czy NIE skrócono żadnego fragmentu bez dialogu (przejście, chodzenie, czynność, odejście, zapisana dłuższa przerwa) bez wyraźnego polecenia właściciela. | Dopasowanie klatek nowa ↔ poprzednia (MSE + DP): wycięcia tylko między kwestią a odpowiedzią; odcinki bez dialogu = poprzednia ±1 klatka. | B-208 | ☐ OK ☐ FAIL |
| T-03 | Sprawdź, czy wstawka/scena w stylu TV nie ma za długiego ujęcia przed pierwszym słowem (pierwsze słowo ≤ ok. 3,5 s od startu; ok. 0,5 s po cięciu na mówiącą) — skrócenie istniejącego ujęcia tylko na polecenie. | Obwiednia −35 dB: czas do pierwszej sylaby; obraz i mowa przesunięte o tę samą liczbę klatek. | B-211 | ☐ OK ☐ FAIL |
| T-04 | Sprawdź, czy paski i napisy informacyjne są tylko tam, gdzie decyzja (np. pasek WHO znika na cięciu do zbliżenia), a obraz pod zdjętym paskiem jest czysty. | Odchyłka od wzorca paska klatka po klatce: ostatnia klatka z paskiem = ostatnia przed cięciem. | B-210 | ☐ OK ☐ FAIL |
| T-05 | Sprawdź, czy ujęcie kończy się przed pierwszym ruchem niezapisanym w karcie (obrót głowy, spojrzenie w bok, wyjście z pozy). | Ostatnie 2 s co 0,1 s: przesunięcie twarzy ≤ 2 px w ostatnich 0,5 s; spadek dopasowania twarzy = początek ruchu. | B-212 | ☐ OK ☐ FAIL |
| T-06 | Sprawdź PRZED generowaniem, czy karta ujęć ma okna mowy, długości klipów i momenty gestów policzone ze zmierzonego audio (gest ≥ moment wywołującego dźwięku, akcje poza wycinkiem oznaczone), a suma wycinków = długość sceny. | Skrypt kontroli czasów (jak `KONTROLA_czasow_scena6.md`): Δ ≤ 40 ms, zapas ≥ 1 s, suma wycinków. | B-197, B-198, B-217 | ☐ OK ☐ FAIL |
| T-07 | Sprawdź, czy wyciszenie końca zaczyna się po szczycie ostatniego efektu zdarzenia, a każde zdarzenie w kadrze ma dźwięk. | Szczyt efektu (pasmo > 3 kHz) = poprzednia wersja ±0,5 dB; start wyciszenia > czas szczytu; ostatnie próbki ~0. | B-213 | ☐ OK ☐ FAIL |
| T-08 | Sprawdź, czy synchronizacja A/V jest co do klatki: audio = obraz (±1 ms) w każdej scenie, a w złożeniu przesunięcie audio względem źródła = 0 próbek na początku i końcu każdej sceny. | ffprobe długości; korelacja audio część ↔ źródło; SSIM klatka do klatki przy przesunięciu 0 i ±1. | B-214, B-215 | ☐ OK ☐ FAIL |
| T-09 | Sprawdź, czy każdy tekst ekranu wymagany przez scenariusz (wyświetlacz, pasek, napis czasu) jest w filmie, czytelny, w granicach ekranu, obrócony zgodnie z urządzeniem i znika przed zasłonięciem. | Lista napisów scenariusza vs klatki co 0,2 s; kąt ±2°. | B-216 | ☐ OK ☐ FAIL |
| T-10 | Sprawdź, czy źródła (sceny) mają ciągłe znaczniki czasu: każda klatka co 1/24 s, bez zdublowanych/wydłużonych klatek, przed złożeniem. | ffprobe `pts_time` klatka po klatce: liczba odstępów ≠ 1/24 s = 0; luki wyrównane `fps=24`. | B-214 | ☐ OK ☐ FAIL |
| T-11 | Obejrzyj sekwencję w normalnym tempie. Dla każdego cięcia nazwij nową informację i potwierdź czas na jej odczyt. | Zapisz długości planów. Scal zbędne przebitki lub wydłuż plan w istniejącym oknie. Przy zmianie długości przelicz muzykę, efekty i dialogi. | B-261 | ☐ OK ☐ FAIL |
| T-12 | Porównaj ostatnią fazę gestu przed cięciem i pierwszą po nim, z uwzględnieniem zmiany osi i skali. | Dołącz parę klatek i fragment w ruchu. Dopasuj kierunek, prędkość, punkty podparcia i stan otoczenia. Przesuń cięcie lub odbuduj brakujący gest. | B-262 | ☐ OK ☐ FAIL |
| T-13 | Przed montażem sprawdź SHA bazy i listę przyjętych poprawek. Po eksporcie porównaj zakres zmian z planem. | Porównaj klatki, próbki, czas i synchronizację poza edycją. Przy ponownym kodowaniu udokumentuj różnice. Cofnij niezamierzoną zmianę i sprawdź cały eksport. | B-263 | ☐ OK ☐ FAIL |
| T-14 | Otwórz dostarczony plik z miejsca docelowego, sprawdź wersję, rozmiar, dekodowanie obrazu i audio oraz zgodność SHA z oceną. | Zastąp niedziałający link, sprawdź odczyt ponownie. Oddziel wynik fragmentu, całej sceny, publikacji i odbioru zewnętrznego. Bez dowodu nie zamykaj etapu. | B-264 | ☐ OK ☐ FAIL |

### 5e. Wymowa

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| WY-01 | Sprawdź, czy „WHO” w każdej kwestii jest w polu „TEKST DO WKLEJENIA” zapisane fonetycznie „wu-ha-o”, a na pasku/w napisach zostaje „WHO”. | grep pola do wklejenia; T−10 zrobione (v3), **E01-S07-005** („WHO i Interpol…”) — do nagrania tak samo. | B-207 | ☐ OK ☐ FAIL |
| WY-02 | Sprawdź przed nagraniem każdy skrót, symbol i liczbę z listy E01 (zapis fonetyczny w polu do wklejenia; wariant „do testu” = decyzja przed nagraniem): **R-17** (E01-S05-001, „er siedemnaście”; sc. 6 już nagrana — sprawdzić odsłuchem), **Y** („igrek”: E01-P1-007, S07-003, W05-001), **XY / XX** („iks-igrek”, „iks-iks”: E01-P2-001), **rs1799945** (słownie: E01-P2-002), **Ares IV** („Ares cztery”) i **ESA** („Esa” albo „E-S-A” — do decyzji: E01-S06-006), **HYV-1** (E01-S14-001; wariant EN literowany „H-Y-V-one”, wariant PL — do decyzji). | Lista z `docs/produkcja/audio/E01_elevenlabs_kwestie.txt` (pola „Wymowa:”) odhaczona kwestia po kwestii. | B-207 | ☐ OK ☐ FAIL |
| WY-03 | Sprawdź po nagraniu każdą kwestię ze skrótem: odsłuch samego fragmentu przez właściciela przed zamknięciem tematu + pomiar spółgłoski (np. „w” = przewężenie ok. 20–25 dB i szum 2,5–8 kHz; brak = „ł” = FAIL). | Fragment audio wysłany osobno; widmo/obwiednia w paśmie 2,5–8 kHz vs < 1 kHz. | B-207 | ☐ OK ☐ FAIL |

### 5f. Kultura i kanon

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| KK-01 | Sprawdź, czy nikt nie kłania się po azjatycku (Polska — powitanie bez ukłonu), także prezenterzy i rozmówcy; w poleceniu „no bow, no head bow”. | Klatki co 0,1 s pierwszych i ostatnich 2 s każdego ujęcia z postacią zwróconą do kamery/rozmówcy: pochylenie i powrót > ok. 5% wysokości twarzy = FAIL. | B-193 | ☐ OK ☐ FAIL |
| KK-02 | Sprawdź, czy napisy czasu retrospekcji są po angielsku („WARSAW. 40 YEARS AGO”, „WARSAW. 29 YEARS AGO”, „WARSAW. 15 YEARS AGO”, „OSLO. 12 YEARS AGO”), a polecenia dla generatora podają właściwą epokę (scena 5: ok. 40 lat przed teraźniejszością, nie „about 15 years ago”). | Klatki 0,5–4,5 s sceny (tekst znak po znaku); grep „years ago” w poleceniach. | B-152, B-180 | ☐ OK ☐ FAIL |
| KK-03 | Sprawdź przed edycją hurtową, czy każdy plik ma przypisaną scenę i kanon, a reguła nie łamie kanonu innej sceny (np. sala Zero Day ma być pusta). | Tabela plik → scena → kanon w raporcie; liczba plików z kanonem sprzecznym z regułą = 0. | B-192 | ☐ OK ☐ FAIL |
| KK-04 | Sprawdź, czy wyjątki zaakceptowane przez właściciela NIE są zgłaszane jako błąd ani poprawiane: uśmiech prezenterki w T−10 UJ6-02 zostaje (Q31 = A, ECHO-193/196). | Lista wyjątków z ECHO w raporcie Evaluatora; zgłoszenie wyjątku jako FAIL lub zlecenie poprawki = FAIL raportu. | B-193 | ☐ OK ☐ FAIL |

### 5g. Dostarczenie

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| D-01 | Sprawdź, czy plik do recenzji ma pełną jakość (bez limitu 25 MB): stream copy przy identycznych SPS/PPS, inaczej kodowanie wizualnie bezstratne; audio AAC wysokiej jakości. | SSIM część ↔ źródło klatka do klatki: średnio ≥ 0,999, min. ≥ 0,996; ffprobe parametrów. | B-226 | ☐ OK ☐ FAIL |
| D-02 | Sprawdź, czy części mają ok. 4 min, są cięte na granicy scen, a żadna scena nie jest skrócona. | Liczba klatek części = suma klatek scen; każda scena raz, w kolejności filmu. | B-226 | ☐ OK ☐ FAIL |
| D-03 | Sprawdź, czy nic nie zostało nadpisane: każda nowa wersja pliku i planszy ma nową nazwę `_vN`, stara zostaje (lub `git mv` do `odrzucone/`), a plansza pokazuje status z oceny. | `git log --follow` każdego zmienionego pliku: jedna treść na nazwę; `git show --name-status` bez „M” na plikach mediów. | B-225 | ☐ OK ☐ FAIL |
| D-04 | Sprawdź, czy mierzono i składano wersje obowiązujące wg ostatniego ECHO (tabela scena → plik → ECHO). | Tabela w raporcie vs `autobot/DECYZJE.md`. | B-224 | ☐ OK ☐ FAIL |
| D-05 | Sprawdź, czy każdy plik w repo ma ≤ 90 MB, `moov` przed `mdat` (faststart) i dekoduje się w całości bez błędów. | `kontrola_rozmiaru.sh`; ffprobe kolejności atomów; `ffmpeg -v error -i plik -f null -`. | B-226, B-155 | ☐ OK ☐ FAIL |

### 5h. Proces (orkiestrator i subagenci)

| ID | Sprawdź | Jak sprawdzić (próg, narzędzie) | Rejestr | OK/FAIL |
|---|---|---|---|---|
| PR-01 | Sprawdź, czy każde pytanie do właściciela ma numer Qnn i warianty A/B/C. | Przegląd wiadomości przed wysłaniem. | B-221 | ☐ OK ☐ FAIL |
| PR-02 | Sprawdź, czy prace wykonawcze robi subagent (Operator/Evaluator/Final Control), a orkiestrator tylko zleca, zapisuje ECHO i kontroluje repo. | Commity plików wykonawczych z tematów subagentów. | B-222 | ☐ OK ☐ FAIL |
| PR-03 | Sprawdź przed startem tematu, czy wszystkie wcześniejsze pozycje filmu (także wstawki bez numeru) są gotowe albo świadomie odłożone. | `NUMERACJA_SCEN_E01.md` + status każdej pozycji w raporcie startu. | B-220 | ☐ OK ☐ FAIL |
| PR-04 | Sprawdź, czy płatne materiały (muzyka, głos, obraz, wideo) są tylko dla scen gotowych/w produkcji, a przed generowaniem muzyki przejrzano bibliotekę `media/muzyka/E01/`. | Lista scen zlecenia vs numeracja; lista sprawdzonych plików biblioteki w raporcie. | B-218, B-219 | ☐ OK ☐ FAIL |
| PR-05 | Sprawdź, czy każda blokada „brak materiału/skryptu” ma w raporcie polecenie wyszukiwania i wynik (Evaluator je powtarza). | Powtórzenie wyszukiwania; znalezienie = FAIL raportu. | B-223 | ☐ OK ☐ FAIL |
| PR-06 | Sprawdź zakres płatnych generacji: zdjęcia (klatki, referencje) tylko przez API GPT po odnowieniu limitu (ECHO-201); płatnie zlecane wyłącznie wideo, za zgodą z kosztem; od ECHO-202: audio (głosy, efekty, muzyka) dozwolone po zakończeniu i ocenie tematów PROCES-013 i UJECIA-014, a wideo i grafika wstrzymane do odwołania. Płatna generacja obrazu u innego dostawcy albo wideo/grafika przed odwołaniem = FAIL. | Log kosztów i zlecenie vs ECHO-201/202; nazwa dostawcy przy każdym obrazie. | B-218, B-219 | ☐ OK ☐ FAIL |


## Tabela pokrycia: pozycja rejestru → punkty checklist

Każda pozycja rejestru ma co najmniej jeden punkt kontrolny (trzecia kolumna = kolumna „Punkty checklist” rejestru; zgodność obu stron, istnienie punktów i pokrycie 226/226 sprawdzone skryptem spójności w PROCES-013 runda 2; B-182…B-226 dopisane w PROCES-013).

| Rejestr | Kategoria | Punkty checklist |
|---|---|---|
| B-001 | OBRAZ-postać | K-02 |
| B-002 | OBRAZ-postać | K-02 |
| B-003 | OBRAZ-postać | K-01, K-02 |
| B-004 | OBRAZ-postać | K-01 |
| B-005 | OBRAZ-postać | K-01 |
| B-006 | OBRAZ-postać | K-03, W-02 |
| B-007 | OBRAZ-postać | K-03, W-02 |
| B-008 | OBRAZ-postać | K-03, W-02 |
| B-009 | OBRAZ-postać | K-04 |
| B-010 | OBRAZ-postać | K-03, W-03 |
| B-011 | OBRAZ-postać | K-03, W-02 |
| B-012 | OBRAZ-postać | K-03 |
| B-013 | OBRAZ-postać | K-01 |
| B-014 | OBRAZ-postać | K-02, K-08 |
| B-015 | OBRAZ-anatomia | K-05, W-02 |
| B-016 | OBRAZ-anatomia | K-06 |
| B-017 | OBRAZ-anatomia | K-05 |
| B-018 | OBRAZ-anatomia | K-05, W-13 |
| B-019 | OBRAZ-rekwizyty i ciągłość | K-07, W-10 |
| B-020 | OBRAZ-rekwizyty i ciągłość | K-08 |
| B-021 | OBRAZ-rekwizyty i ciągłość | K-07 |
| B-022 | OBRAZ-rekwizyty i ciągłość | G-09, W-10 |
| B-023 | OBRAZ-rekwizyty i ciągłość | W-09 |
| B-024 | OBRAZ-rekwizyty i ciągłość | K-07, W-10 |
| B-025 | OBRAZ-rekwizyty i ciągłość | K-07, W-10 |
| B-026 | OBRAZ-rekwizyty i ciągłość | G-04, W-10 |
| B-027 | OBRAZ-rekwizyty i ciągłość | K-07, K-19, M-10 |
| B-028 | OBRAZ-rekwizyty i ciągłość | K-09, W-15 |
| B-029 | OBRAZ-rekwizyty i ciągłość | K-10, G-07 |
| B-030 | OBRAZ-rekwizyty i ciągłość | K-07, W-10 |
| B-031 | OBRAZ-rekwizyty i ciągłość | K-11 |
| B-032 | OBRAZ-rekwizyty i ciągłość | K-08 |
| B-033 | OBRAZ-rekwizyty i ciągłość | K-07 |
| B-034 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-03, G-07, W-08 |
| B-035 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-03 |
| B-036 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-03, W-08 |
| B-037 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-04, W-08 |
| B-038 | OBRAZ-geografia: drzwi, okna, meble, wejścia | K-06, G-02, G-06 |
| B-039 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-05 |
| B-040 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-02, G-05, W-05 |
| B-041 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-05, G-06 |
| B-042 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-02 |
| B-043 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-04 |
| B-044 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-01, G-08, G-09 |
| B-045 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-08 |
| B-046 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-10 |
| B-047 | OBRAZ-geografia: drzwi, okna, meble, wejścia | K-06, G-11 |
| B-048 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-10 |
| B-049 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-01, G-09, G-10 |
| B-050 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-13 |
| B-051 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-12 |
| B-052 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-16 |
| B-053 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-14, W-04 |
| B-054 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-15, W-19 |
| B-055 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-14 |
| B-056 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-01, G-15 |
| B-057 | OBRAZ-geografia: drzwi, okna, meble, wejścia | G-08, W-19 |
| B-058 | OBRAZ-ekrany i napisy | K-12 |
| B-059 | OBRAZ-ekrany i napisy | K-12 |
| B-060 | OBRAZ-ekrany i napisy | K-13 |
| B-061 | OBRAZ-ekrany i napisy | K-08 |
| B-062 | OBRAZ-ekrany i napisy | K-13 |
| B-063 | OBRAZ-ekrany i napisy | K-13, M-05 |
| B-064 | OBRAZ-ekrany i napisy | K-12 |
| B-065 | MIMIKA i emocje | K-21, W-23, W-26 |
| B-066 | MIMIKA i emocje | K-21, W-26 |
| B-067 | MIMIKA i emocje | W-12, W-24 |
| B-068 | MIMIKA i emocje | W-13 |
| B-069 | MIMIKA i emocje | K-20, W-27, A-06 |
| B-070 | MIMIKA i emocje | K-22, W-28 |
| B-071 | MIMIKA i emocje | W-23 |
| B-072 | MIMIKA i emocje | K-20, W-27, A-07 |
| B-073 | MIMIKA i emocje | K-20, W-25, W-27, A-07 |
| B-074 | MIMIKA i emocje | W-24 |
| B-075 | MIMIKA i emocje | W-22, W-25 |
| B-076 | WIDEO-ruch i fizyka | W-04 |
| B-077 | WIDEO-ruch i fizyka | W-04 |
| B-078 | WIDEO-ruch i fizyka | W-12 |
| B-079 | WIDEO-ruch i fizyka | W-06 |
| B-080 | WIDEO-ruch i fizyka | W-05 |
| B-081 | WIDEO-ruch i fizyka | W-06 |
| B-082 | WIDEO-ruch i fizyka | G-07, W-07 |
| B-083 | WIDEO-ruch i fizyka | W-07 |
| B-084 | WIDEO-ruch i fizyka | G-12 |
| B-085 | WIDEO-ruch i fizyka | W-11 |
| B-086 | WIDEO-ruch i fizyka | W-11 |
| B-087 | WIDEO-ruch i fizyka | W-02, W-03 |
| B-088 | WIDEO-ruch i fizyka | W-12 |
| B-089 | WIDEO-ruch i fizyka | W-09 |
| B-090 | WIDEO-ruch i fizyka | W-13 |
| B-091 | WIDEO-ruch i fizyka | W-14 |
| B-092 | WIDEO-ruch i fizyka | G-12 |
| B-093 | WIDEO-ruch i fizyka | K-09, W-15 |
| B-094 | WIDEO-kamera i cięcia | K-15, W-18 |
| B-095 | WIDEO-kamera i cięcia | K-15, W-18 |
| B-096 | WIDEO-kamera i cięcia | K-16, W-16 |
| B-097 | WIDEO-kamera i cięcia | W-16 |
| B-098 | WIDEO-kamera i cięcia | K-18, W-17 |
| B-099 | WIDEO-kamera i cięcia | W-17 |
| B-100 | WIDEO-kamera i cięcia | K-18 |
| B-101 | WIDEO-kamera i cięcia | K-15, W-16 |
| B-102 | WIDEO-kamera i cięcia | G-07 |
| B-103 | WIDEO-kamera i cięcia | K-14 |
| B-104 | WIDEO-kamera i cięcia | K-16 |
| B-105 | WIDEO-kamera i cięcia | K-14 |
| B-106 | USTA-synchronizacja | W-20, A-10 |
| B-107 | USTA-synchronizacja | W-21, A-10 |
| B-108 | USTA-synchronizacja | W-21, A-10 |
| B-109 | USTA-synchronizacja | W-21 |
| B-110 | USTA-synchronizacja | A-10, A-11 |
| B-111 | USTA-synchronizacja | W-20 |
| B-112 | USTA-synchronizacja | K-17 |
| B-113 | USTA-synchronizacja | K-17, W-20 |
| B-114 | USTA-synchronizacja | A-10 |
| B-115 | AUDIO-tekst i wymowa | A-05 |
| B-116 | AUDIO-tekst i wymowa | A-06 |
| B-117 | AUDIO-tekst i wymowa | A-05 |
| B-118 | AUDIO-tekst i wymowa | A-05 |
| B-119 | AUDIO-tekst i wymowa | A-05 |
| B-120 | AUDIO-tekst i wymowa | A-01 |
| B-121 | AUDIO-tekst i wymowa | A-01 |
| B-122 | AUDIO-tekst i wymowa | A-01 |
| B-123 | AUDIO-tekst i wymowa | A-02 |
| B-124 | AUDIO-tekst i wymowa | A-02 |
| B-125 | AUDIO-tekst i wymowa | A-01 |
| B-126 | AUDIO-tekst i wymowa | A-03 |
| B-127 | AUDIO-tekst i wymowa | A-03 |
| B-128 | AUDIO-tekst i wymowa | A-04 |
| B-129 | AUDIO-tekst i wymowa | A-01 |
| B-130 | AUDIO-tekst i wymowa | A-01 |
| B-131 | AUDIO-tempo | A-08 |
| B-132 | AUDIO-tempo | W-21, A-08 |
| B-133 | AUDIO-tempo | A-09 |
| B-134 | AUDIO-tempo | A-09 |
| B-135 | AUDIO-poziomy | A-16, A-21 |
| B-136 | AUDIO-poziomy | A-16 |
| B-137 | AUDIO-poziomy | A-16 |
| B-138 | AUDIO-poziomy | A-17 |
| B-139 | AUDIO-efekty i tła | A-14 |
| B-140 | AUDIO-efekty i tła | A-14 |
| B-141 | AUDIO-efekty i tła | A-14 |
| B-142 | AUDIO-efekty i tła | A-11, A-12 |
| B-143 | AUDIO-efekty i tła | A-11, A-13 |
| B-144 | AUDIO-efekty i tła | A-11 |
| B-145 | AUDIO-efekty i tła | A-12 |
| B-146 | AUDIO-efekty i tła | A-15 |
| B-147 | AUDIO-efekty i tła | A-13 |
| B-148 | MONTAŻ | M-02 |
| B-149 | MONTAŻ | M-04 |
| B-150 | MONTAŻ | M-05 |
| B-151 | MONTAŻ | M-05 |
| B-152 | MONTAŻ | M-05, KK-02 |
| B-153 | MONTAŻ | M-01 |
| B-154 | MONTAŻ | M-03 |
| B-155 | MONTAŻ | M-08, D-05 |
| B-156 | MONTAŻ | M-02 |
| B-157 | MONTAŻ | M-01 |
| B-158 | NAPISY i etykiety dla właściciela | M-07 |
| B-159 | NAPISY i etykiety dla właściciela | M-06 |
| B-160 | NAPISY i etykiety dla właściciela | M-06 |
| B-161 | NAPISY i etykiety dla właściciela | M-07 |
| B-162 | PROCES i komunikacja | W-01, M-09 |
| B-163 | PROCES i komunikacja | W-01, M-09 |
| B-164 | PROCES i komunikacja | M-10 |
| B-165 | PROCES i komunikacja | M-04, M-11 |
| B-166 | PROCES i komunikacja | M-13 |
| B-167 | PROCES i komunikacja | M-01 |
| B-168 | PROCES i komunikacja | M-10 |
| B-169 | PROCES i komunikacja | K-18, M-11 |
| B-170 | PROCES i komunikacja | M-11 |
| B-171 | PROCES i komunikacja | M-11 |
| B-172 | PROCES i komunikacja | M-12 |
| B-173 | PROCES i komunikacja | M-13 |
| B-174 | PROCES i komunikacja | M-13 |
| B-175 | PROCES i komunikacja | M-07, M-13 |
| B-176 | PROCES i komunikacja | M-14 |
| B-177 | PROCES i komunikacja | M-14 |
| B-178 | PROCES i komunikacja | K-19 |
| B-179 | PROCES i komunikacja | M-15 |
| B-180 | PROCES i komunikacja | K-19, KK-02 |
| B-181 | PROCES i komunikacja | M-11 |
| B-182 | PROCES-013: ZDJĘCIA | K-23, K-24, K-34 |
| B-183 | PROCES-013: ZDJĘCIA | K-25, K-34 |
| B-184 | PROCES-013: ZDJĘCIA | K-26 |
| B-185 | PROCES-013: ZDJĘCIA | K-27, K-34 |
| B-186 | PROCES-013: ZDJĘCIA | K-28, K-34 |
| B-187 | PROCES-013: ZDJĘCIA | K-29, K-34, K-35 |
| B-188 | PROCES-013: ZDJĘCIA | K-30 |
| B-189 | PROCES-013: ZDJĘCIA | K-31, K-33 |
| B-190 | PROCES-013: ZDJĘCIA | K-32, K-33 |
| B-191 | PROCES-013: ZDJĘCIA | K-31 |
| B-192 | PROCES-013: KULTURA-KANON | KK-03 |
| B-193 | PROCES-013: KULTURA-KANON | KK-01, KK-04 |
| B-194 | PROCES-013: WIDEO | W-29 |
| B-195 | PROCES-013: WIDEO | W-30 |
| B-196 | PROCES-013: WIDEO | W-31 |
| B-197 | PROCES-013: WIDEO | W-32, T-06 |
| B-198 | PROCES-013: WIDEO | W-33, T-06 |
| B-199 | PROCES-013: AUDIO | A-18 |
| B-200 | PROCES-013: AUDIO | A-19, A-26, A-27 |
| B-201 | PROCES-013: AUDIO | A-20 |
| B-202 | PROCES-013: AUDIO | A-21, A-16 |
| B-203 | PROCES-013: AUDIO | A-22, A-26 |
| B-204 | PROCES-013: AUDIO | A-23, A-26 |
| B-205 | PROCES-013: AUDIO | A-24 |
| B-206 | PROCES-013: AUDIO | A-25 |
| B-207 | PROCES-013: WYMOWA | WY-01, WY-02, WY-03 |
| B-208 | PROCES-013: MONTAŻ | T-02 |
| B-209 | PROCES-013: MONTAŻ | T-01 |
| B-210 | PROCES-013: MONTAŻ | T-04 |
| B-211 | PROCES-013: MONTAŻ | T-03 |
| B-212 | PROCES-013: MONTAŻ | T-05 |
| B-213 | PROCES-013: MONTAŻ | T-07 |
| B-214 | PROCES-013: MONTAŻ | T-08, T-10 |
| B-215 | PROCES-013: MONTAŻ | T-08 |
| B-216 | PROCES-013: MONTAŻ | T-09, K-35 |
| B-217 | PROCES-013: MONTAŻ | T-06 |
| B-218 | PROCES-013: PROCES | PR-04, PR-06 |
| B-219 | PROCES-013: PROCES | PR-04, PR-06 |
| B-220 | PROCES-013: PROCES | PR-03 |
| B-221 | PROCES-013: PROCES | PR-01 |
| B-222 | PROCES-013: PROCES | PR-02 |
| B-223 | PROCES-013: PROCES | PR-05 |
| B-224 | PROCES-013: PROCES | D-04 |
| B-225 | PROCES-013: DOSTARCZENIE | D-03 |
| B-226 | PROCES-013: DOSTARCZENIE | D-01, D-02, D-05 |

| B-227 | ZERO sc. 7–8: WIDEO-kamera i kadrowanie | K-36 |
| B-228 | ZERO sc. 7–8: OBRAZ-geografia | K-37 |
| B-229 | ZERO sc. 7–8: OBRAZ-rekwizyty i dłonie | K-38 |
| B-230 | ZERO sc. 7–8: OBRAZ-ciągłość START → END | K-39 |
| B-231 | ZERO sc. 7–8: OBRAZ-obsada i rozpoznawanie obiektów | K-40 |
| B-232 | ZERO sc. 7–8: OBRAZ-rekwizyt między ujęciami | K-41 |
| B-233 | ZERO sc. 7–8: OBRAZ-anatomia / ułożenie rekwizytu | K-42 |
| B-234 | ZERO sc. 7–8: OBRAZ-maskowanie: ślady i łata | K-43 |
| B-235 | ZERO sc. 7–8: OBRAZ-maskowanie: zamrożenie siatki | K-44 |
| B-236 | ZERO sc. 7–8: OBRAZ-kamera: nieciągła głębia ostrości | K-45 |
| B-237 | ZERO sc. 7–8: PROCES: zapis, liczenie prób i status | K-46 |
| B-238 | PROCES: generowanie przed bramką gotowości | sekcja 0: BG-01…BG-07 |
| B-239 | P02 (2026-12-10): OBRAZ-ciągłość: stan rysunku na tablicy | K-47, K-07 |
| B-240 | P02 (2026-12-10): OBRAZ-inscenizacja: postać poza przypisanym miejscem | K-48 |
| B-241 | P02 (2026-12-10): OBRAZ-eksport: cyfrowe zbliżenie z małego wycinka | K-49, K-52 |
| B-242 | P02 (2026-12-10): PROCES-ocena: CLEAR mimo uwag przypisanych do rejestru | K-50, K-52 |
| B-112 (dopis 2026-12-10) | USTA-synchronizacja: próg ust w planach średnich | K-51 |
| B-227 (dopis 2026-12-10, GRAF-API-013) | ZERO sc. 7–8: WIDEO-kamera i kadrowanie: kadr zbliżony lub przycięty pod próg ust | K-53 |
| B-185 (dopis 2026-12-10, GRAF-API-013) | PROCES-013: ZDJĘCIA: pomylona ręka (ramię od strony kamery) | K-54, K-27 |
| B-243 | GRAF-API-013 (2026-12-10): PROCES: metoda poprawki inna niż zapisana w paczce | K-55 |
| B-244 | PROCES-sc-WIDEO-PRZYG (2026-12-10): PROCES: brak specyfikacji wideo i skryptu montażu przed etapem filmu | sekcja 0: BG-08 |
| B-245 | Powrót wycofanego źródła | K-56 |
| B-246 | Fałszywy rewers | K-57 |
| B-247 | Zmiana materiału lub modelu | K-58 |
| B-248 | Błędny stan po wyjściu | K-59 |
| B-249 | Niewykonalna artykulacja | K-60 |
| B-250 | Sprzeczny stan rekwizytu | K-61 |
| B-251 | Zmiana skali podczas ruchu | W-34 |
| B-252 | Zanik czynności w tle | W-35 |
| B-253 | Przenikanie w ruchu | W-36 |
| B-254 | Zanik mowy wewnątrz frazy | W-37 |
| B-255 | Pozorna animacja | W-38 |
| B-256 | Nieaktualna kwestia w miksie | A-28 |
| B-257 | Niespójny wiek i dykcja | A-29 |
| B-258 | Niewłaściwa przyczyna emocji | A-30 |
| B-259 | Efekt po wyciętej akcji | A-31 |
| B-260 | Nierówny rytm reakcji | A-32 |
| B-261 | Nadmiar krótkich planów | T-11 |
| B-262 | Skok fazy akcji na cięciu | T-12 |
| B-263 | Regresja po wymianie fragmentu | T-13 |
| B-264 | Nieweryfikowalny odbiór | T-14 |

## Dla nowego agenta — 10 najczęstszych błędów E01

Przeczytaj, zanim cokolwiek wygenerujesz lub zmontujesz. Każdy punkt odsyła do rejestru i do punktów kontrolnych.

**Najpierw bramka:** nie generuj niczego, dopóki sekcja 0 „BRAMKA GOTOWOŚCI” (BG-01…BG-07) nie ma TAK z dowodem w każdym punkcie oraz oceny Evaluatora i FC. (B-238, ECHO-227)

1. **Geografia miejsca i drzwi** — liczba drzwi, strona zawiasów i klamki, okna, meble zmieniają się między ujęciami. Najpierw mapa miejsca z góry. (B-034…B-049; G-01…G-16)
2. **Usta a mowa** — okna ust liczone z innego pliku lub progiem −40 dB, usta krótsze od nagrania, otwarte bez dźwięku. Prawdą jest plik audio, który wchodzi do miksu. (B-106…B-110, B-195, B-196, B-197; W-20, W-21, W-30…W-32, A-10)
3. **Liczba ludzi i przedmiotów** — dubel osoby, puste krzesła w pełnej sali, 3 kartki zamiast 2, dwa telefony zamiast jednego. Licz wszystko na pełnej klatce. (B-007, B-011, B-182, B-183; K-03, K-23, K-25)
4. **Rekwizyt zmienia miejsce, stan lub model** — plecak, kubek, telefon ekranem do góry, słuchawki bez mikrofonu. Tabela rekwizytów z liczbą, orientacją i modelem. (B-019…B-030, B-184; K-07, K-08, K-26, W-10)
5. **Lewo/prawo i tło lustrzane** — generator czyta strony w układzie kadru; drugi telebim, odwrócona sala w zbliżeniach. Strony w poleceniu w układzie kadru, tło z klatki kanonicznej. (B-050, B-185, B-186; K-27, K-28, G-13)
6. **Poprawka psuje to, co było dobre** — przerysowany kadr, przesunięcie, „duchy” i smugi po łatce, fałszywe „naprawione”. Porównuj z poprzednią wersją piksel do piksela i powtarzaj całą checklistę. (B-154, B-162, B-163, B-189, B-190, B-191, B-223; K-31, K-32, M-03, M-09, PR-05)
7. **Poziomy dźwięku** — muzyka za głośna pod dialogiem, tło/klawiatura jako główny element, mowa nierówna o 7 dB, rampa gasząca uderzenie, szczyt przy −1 dBTP. Wzorzec: mowa −20,5 LUFS; muzyka −18,8 / −23,2 / −18,8 dB względem pliku; tło ≥ 27 LU pod mową; TP ≤ −1 dBTP; bez limitera. (B-200…B-204, B-135; A-19…A-23, A-26)
8. **Timing montażu** — odpowiedź > 1 s po pytaniu, a z drugiej strony skracanie ujęć bez dialogu (przejścia, odejścia) bez polecenia; audio dłuższe od obrazu; zdublowana klatka w źródle. (B-133, B-134, B-208, B-209, B-214, B-215; T-01, T-02, T-08, T-10)
9. **Niechciany ruch i kultura** — ukłon „azjatycki”, obrót głowy na końcu ujęcia, gesty spoza karty, za długie ujęcie przed mową, pasek dłużej niż trzeba. Tnij przed ruchem; w Polsce bez ukłonów. (B-068, B-193, B-210, B-211, B-212; KK-01, T-03, T-04, T-05, W-13)
10. **Tekst i wymowa** — WHO czytane „łu-ha-o” (ma być „wu-ha-o”), kwestia cudzym głosem, powtórzone słowa, zły język; czytelne litery/logo w obrazie. Lista skrótów z WY-02 przed każdym nagraniem, odsłuch fragmentu przez właściciela. (B-120…B-123, B-187, B-199, B-207; A-01, A-18, K-29, WY-01…WY-03)

## Obowiązkowa kontrola ciągłości po scenach 7–10

- [ ] Przed nagraniem opisz oczekiwane stany i wyjątki. Po montażu rozlicz każdy test R01–R16 na rzeczywistym eksporcie. Dołącz pomiar stałych punktów, sprawdzenie prostych linii, zgodności dialogu i gestów, pauz oraz ostatnich sylab. Brak dowodu oznacza WAIT. Zobacz [przykłady, procedurę i narzędzie pomiarowe](wideo/REGRESJE_SC07_SC10.md).
