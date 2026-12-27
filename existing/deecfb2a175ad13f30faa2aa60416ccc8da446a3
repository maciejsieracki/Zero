# ZERO • Pięć zasad produkcji każdego ujęcia

Scenę 12 (M15, salon Marty), w tym jej korekty i dogrywki, kończymy dotychczasową metodą. Zachowaj rzut, zatwierdzone referencje, kontrolę ciągłości, niezależną ocenę i Final Control. Nie wymagaj makiety 3D ani animowanej prewizualizacji. Ich brak w tej scenie nie powoduje WAIT ani FAIL.

Od następnego bloku po scenie 12, w tym T−5 oraz sceny 13 (13A i 13B), stosuj pełny proces P1–P5. Nie otwieraj ponownie zakończonych prac. Zasada dotyczy także wersji językowych, wstawek i dogrywek. Przy wznowieniu użyj zatwierdzonych materiałów. Nowsza decyzja właściciela ma pierwszeństwo. Nie otwieraj zamkniętych ujęć bez zlecenia.

## P1. Jedna przestrzeń i cztery kamery

Przed zdjęciami sporządź rzut z góry i prostą makietę 3D w jednej skali. Zapisz wersję, osie W1–W4, wysokość, pozycję i kierunek kamer, pole widzenia, ruch i pola zasłonięte. Określ położenie oraz zwrot mebli, urządzeń i drobnych przedmiotów. Oznacz drzwi, zawiasy, otwarcie, widok do sąsiedniego pokoju, okna, światło, pogodę i odbicia. Zaznacz obszar podparcia każdego mebla oraz drogę postaci i dłoni. Użyj jednej geometrii do wszystkich perspektyw. Nie wymyślaj nieznanych wymiarów jako pomiarów.

Operator dostarcza widoki z czterech kamer, rzut i referencje postaci. Ponownie użyj zaakceptowanych portretów. Ewaluator porównuje każdy kadr z rzutem, każdą osobę z jej wzorcem, pary osi przeciwległych i sąsiednich oraz narożniki, liczbę przedmiotów i ich zwrot. Przy zmianie ustawienia popraw także rzut i makietę. W ujęciach bez wnętrza sprawdź równoważny plan przestrzeni i osi.

## P2. Próba montażowa z dialogiem przed generacją wideo

Zmontuj tanią animowaną próbę z makiety i zatwierdzonych referencji w docelowym FPS. Dodaj docelową ścieżkę dialogową ElevenLabs. Dla każdej kwestii oznacz postać, głos, język, intencję, klatki początku i końca, pauzy, oddech oraz reakcję słuchacza. Rozpisz ruch kamery, spojrzenie, wejście, kontakt, chwyt i puszczenie obiektu. Myśl i głos spoza kadru nie uruchamiają artykulacji osoby w kadrze. Zachowaj chronione nagrania, w tym oryginalny norweski szept.

Przy kontynuacji ostatnia dobra klatka staje się wejściową następnego ujęcia. Nie dubluj jej w montażu. Zmianę osi lub wielkości planu uzasadnij. Sprawdź próbę w czasie rzeczywistym i klatka po klatce przy kontaktach i cięciach. Bez zatwierdzonej próby wstrzymaj płatne nagranie. Sprawdź obsługę referencji w wybranym trybie Seedance. Jeśli wideo referencyjne jest niedostępne, użyj obsługiwanych klatek, rozpiski czasu i próby jako wzorca kontroli. Seedance dostarcza obraz i efekty, dialog pochodzi z oddzielnej ścieżki. Akceptacja próby nie stanowi zgody na koszt.

## P3. Zmiana tylko w określonym miejscu

Pracuj na czystym źródle. Przypnij SHA, klatki od–do, obiekt, wzorzec, maskę oraz listę elementów chronionych. W poleceniu dla GPT wymień konkretny fragment, co zmienić i co zachować. Zakaz odtwarzania całego zdjęcia dla zmiany detalu. Dla wideo śledź maskę przez cały zakres z uwzględnieniem perspektywy, cieni, zasłonięć i odbić. Dobierz C++, OpenCV lub FFmpeg do zadania. Zachowaj oryginał do odbioru.

Nałóż porównanie przed/po na wspólnej osi czasu. Sprawdź różnice wewnątrz i poza maską, kontur, migotanie oraz obie granice korekty. Poza dozwolonym obszarem wymagaj niezmienionych pikseli na bezstratnym materiale przy stałej kamerze. Dla ruchu i kompresji uzgodnij tolerancję z materiałem kontrolnym przed oceną. Nieoczekiwana zmiana poza maską oznacza FAIL.

## P4. Klasyfikacja błędu i wybór naprawy

| Objaw | Pierwsza czynność | Dowód po naprawie |
|---|---|---|
| Napis, kolor, lampa, lokalny obiekt | Śledzona podmiana lub korekta barwy | Brak zmian poza maską, także w oknach |
| Talerz lub krzesło przesuwa się | Zmierz ruch tła w kilku punktach, następnie ruch przedmiotu względem tła | Stałe punkty styku bez pulsowania |
| Falują ściany, zmienia się geometria lub tożsamość | Wróć do P1 i P2, dograj tylko wadliwy fragment od dobrej klatki | Proste linie, obie granice i zgodność postaci |
| Dodatkowa dłoń, brak chwytu | Przy stałym tle rozważ maskę. Przy błędnym ruchu przećwicz kontakt i dograj fragment | Naturalna anatomia w każdej fazie |
| Głos wyprzedza gest lub się spóźnia | Zmierz początek, koniec i narastanie przesunięcia w klatkach. Popraw czas | Pierwsza i ostatnia sylaba zgodne z obrazem |
| Emocja, akcent lub głos są błędne | Nagraj ponownie samą kwestię właściwym głosem | Odsłuch z kwestią poprzednią i następną |
| Drżenie lub rozmycie ust | Wróć do czystego nagrania i właściwego audio. Po kontroli czasu popraw tylko mowę widocznego mówcy | Bez drżenia, twarz słuchacza bez artykulacji |

Wykrywanie automatyczne podaje zakres, pomiar i proponowaną klasę. Ewaluator sprawdza wynik. Przy niepewności wstrzymaj automatyczną naprawę i rozstrzygnij przyczynę. Zapisz błąd, metodę, wynik i test chroniący kolejne ujęcia.

## P5. Kolejność produkcji i odpowiedzialność

Scenariusz → rzut pomieszczenia 2D → makieta 3D → kamery i trajektorie ruchu → zdjęcia referencyjne GPT → dialogi ElevenLabs → animowana prewizualizacja → kontrola AutoBot → generacja Seedance → porównanie z prewizualizacją → lokalne poprawki C++ / OpenCV według diagnozy P4, jeśli potrzebne → montaż i udźwiękowienie → Final Control pełnego eksportu. Wcześniejsze referencje sprawdź względem makiety przed użyciem. Zachowaj zgodne materiały i istniejące wstrzymania. Muzyka odpowiada dramaturgii ujęć. Od pierwszej do ostatniej kwestii poziom 50% amplitudy, także w pauzach. Poza tym odcinkiem do 100%.

Do każdego przydziału dołącz wypełnioną [kartę](KARTA_P1_P5.md), pełną checklistę właściwego etapu i obowiązujące [testy Q01–Q15](QA_ODCINKI_01_02.md). Brak dowodu oznacza WAIT. Dla nieistotnego kryterium zapisz N/D wraz z uzasadnieniem. Nie zatwierdzaj brakującego widoku. Jedyny koordynator rezerwuje klucz projektu, ujęcia, etapu i rundy. Sygnał i ACK rejestruje osobno od START z UTC i pierwszą czynnością.

Operator → niezależny Ewaluator → przy uwagach Obrona w tej samej sesji Operatora → pełna reocena. Po czystym PASS zapisz wynik, zakończ turę i po potwierdzonym sygnale przydziel odrębny Final Control raz. Nie wznawiaj utraconego Operatora pod tym samym aliasem. Po pięciu nieudanych ocenionych poprawkach zdjęcia zatrzymaj dalsze próby do decyzji właściciela. Nie licz awarii technicznej ani samej Obrony. Sprawdź osobno obraz, ruch i audio, SHA eksportu, sąsiednie cięcia i odtworzenie do końca. Integruj tylko ocenioną wersję.

Wydawaj osobno każdą lokalizację z opisem, rzutem i widokami W1–W4 w jednym PDF. Na życzenie przeglądu roboczego oznacz braki. Po potwierdzeniu trwałego odczytu i zamknięciu prac usuń odrzucone kopie robocze, zachowaj wzorce i rejestr. Porównuj liczbę ponowień, czas korekt i koszt zaakceptowanej sekundy.

## Przypadki kontrolne

- M15. W1 stolik poziomy i pełna ściana za fotelem. Szafka W2 odpowiada W1 łącznie z uchwytami. W3 zachowuje wnętrze widoczne w przejściu W2. W każdym widoku tylko stolik na dywanie. Sofa i fotel na parkiecie. Sprawdzić kierunek widelca i położenie książki.
- M19 W2. Sprawdzić w makiecie pojedynczy monitor, klawiaturę i taboret na lewym poprzecznym ramieniu L, siedzącego zwróconego do W1 oraz profil monitora z W2. Zachować wstrzymanie po wyczerpaniu limitu.
