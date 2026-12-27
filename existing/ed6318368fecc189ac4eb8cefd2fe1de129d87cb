# Kontrola produkcji ZERO po dwóch odcinkach

Zastosuj przy rozpisywaniu scenariusza, przy odbiorze zdjęć, w montażu i po kodowaniu. [Mapa wersji i decyzji](ODCINKI_01_02_MONTAZ.md). To rozszerzenie dotychczasowych B-001–B-264 i R01–R16. Numery Q są lokalne dla tego dokumentu. Przy każdym teście wpisz identyfikator ujęcia, plik, SHA, wersję, klatki lub próbki, dowód, wynik, przyczynę, korektę, właściciela i wynik ponownego sprawdzenia. Oddziel status techniczny od akceptacji Macieja.

## Karta i obrazy

| Test | Błąd źródłowy | Parametry przed generowaniem i dowód odbioru |
|---|---|---|
| Q01 | S08 biurka z prostych stają się łamane. S10 zmienia się ściana z drzwiami. S11 pojawia się drugi otwór. | Plan z góry z wymiarami względnymi, widok każdej z czterech ścian, numer kamery, oś, kierunek spojrzenia, pozycje i zawiasy drzwi, podział szyb i stały widok za oknem. Nanieś przejście postaci i obrys otwartych drzwiczek. Porównaj z każdej kamery co najmniej trzy wspólne punkty, o ile są widoczne. Przy mniejszej liczbie użyj dodatkowej referencji. |
| Q02 | S10 zmienia się liczba frontów i szczelina między szafami, firanka zasłania okno, lodówka obraca się. | Rejestr modułów z liczbą drzwi, szuflad, stroną uchwytów, odstępami, stopniem odsłonięcia i szerokością w odniesieniu do stałej krawędzi. Wybierz kanoniczne ujęcie dla każdej cechy. W kuchni punktem odniesienia jest 17, ujęcie 22 ma wyjątek w [dzienniku](ODCINKI_01_02_MONTAZ.md). |
| Q03 | S11 znika krzesło, ekran powstaje na tylnej klapie i szarzeje przy wyłączeniu. S10 pojawia się druga lampa. | ID każdego krzesła i źródła światła. Stan widoczne / przesłonięte przez konkretny obiekt / poza kadrem. Kierunek klawiatury, zawias i płaszczyzna ekranu laptopa. Zmienia się tylko widoczny ekran. Porównaj liczbę i orientację przed akcją, w środku i po niej, także po odsłonięciu. |
| Q04 | Druga Vera zamiast Agi, obca dłoń na szybie, lewa dłoń Marka wyrasta z tułowia, znikający Marek w 25. | Lista osób z referencją wieku, włosów i stroju, miejsce, wejście, wyjście, wzrok. Śledź każdą rękę od barku do palców i sprawdź przesłonięcia. Dla Marka w ciasnym planie przy zlewie widać prawą dłoń, lewa jest ukryta. W 25 widoczny fragment postaci jak w kolejnym ujęciu. |
| Q05 | Wariant odrzucony powraca do PDF lub filmu, poprawka lokalna zmienia resztę tła. | Zapisz SHA bazy i wyniku, rolę START/END, ścieżkę maski, rozmiar, skalę i polaryzację z metadanych. Na tym samym rastrze policz liczbę chronionych pikseli, zmienionych pikseli i największy skok kanału. Przy wymaganiu blokady dokładnej wynik to 0 zmian. Brak bazy pośredniej, pusty obszar ochrony lub niejasne 128–255 → WAIT. JPG i eksport wideo wymagają odrębnej metody. Sprawdź obrazy pełnej rozdzielczości, kolejność i komplet PDF/ZIP względem manifestu. |

## Ruch i montaż

| Test | Błąd źródłowy | Procedura |
|---|---|---|
| Q06 | Falujące tło S07, jeżdżące biurko S10 i wyginająca się ściana. | Zmierz ruch kamery na nieruchomym tle, potem położenie nóg mebli, krawędzi i długości odcinków względem podłogi po wyrównaniu. Rejestruj błąd w pikselach i % szerokości kadru. Gdy krawędź się wygina, stabilizacja samego przedmiotu nie wystarcza. Przejrzyj każdą klatkę zdarzenia. Wybór naprawy: maska na stabilnym tle, zmiana kadru bez utraty treści albo dogrywka od ostatniej dobrej klatki. |
| Q07 | S08 słuchawka materializuje się i trafia w klawiaturę, S09 kartki układają się same, S10 talerz przesuwa się z garnkiem. | Rozpisz stan początkowy → dojście dłoni → domknięcie palców → ruch przedmiotu → kontakt → zwolnienie. Przed uchwytem przedmiot jest w kadrze lub ma uzasadnione wejście. Sprawdź podparcie, chwyt, rękę i tor przewodu. Talerz, łyżka oraz podkładka mają osobne punkty odniesienia. Zaznacz liczbę kontaktów, klatkę każdego z nich i odpowiadający impuls dźwięku. |
| Q08 | Teleportacja Agi, przechodzenie przez biurka, pulsujące drzwi i rozbłysk wielu okien. | Przy ciągłym planie END poprzedniego ujęcia staje się START następnego. Przy zmianie osi udokumentuj zgodność fazy i kierunku. Sprawdź ruch z pustego progu do pozycji docelowej. Drzwi przed Verą są ostatnie na jej drodze, uchylone do środka. Śledź maski i jasność każdej lampy oraz okna oddzielnie. Raportuj jednoczesne skoki bez przyczyny. |
| Q09 | Zastygła poza, szeroki grymas, potakiwanie zamiast smutku, opóźniony lekarz na telebimie. | Rozpisz początek, szczyt, podtrzymanie i koniec gestu. W S10 jedna sekwencja opuszczenia głowy Very, 48 klatek w dole przy 24 kl./s, powrót. Bez dodatkowego cyklu. Sprawdź spojrzenie, kąciki ust, przejście od ramienia do dłoni. Przy cięciu w połowie zdania dźwięk i artykulacja są ciągłe w obu wielkościach planu. |

## Głos, efekty i odbiór

| Test | Błąd źródłowy | Procedura |
|---|---|---|
| Q10 | Marta brzmi męsko, polski akcent w EN, zmieniony szept norweski. | Dla każdej kwestii zapisz postać, voice_id z zatwierdzonego dubla, język, sposób wymowy, adresata, emocję, czas i nazwę pliku. Nagrywaj osobno w ElevenLabs, angielski brytyjski. Odsłuchaj z sąsiednimi kwestiami i sprawdź nazwiska, liczby, WHO i znaczenie dialogu. S01 norweski i CNN w T−7 zostają oryginalne. |
| Q11 | Robotyczny lekarz, metaliczne „Co?”, krzyk, podwójne słowo, duszenie, głos z drugiej linii. | Odsłuchaj każdy oryginał, osobny dubel, scenę i eksport. Porównaj transkrypcję z kartą, oznacz dodane, powtórzone, ucięte i pominięte wyrazy. Przy zbyt krótkim oknie skracaj tekst z zachowaniem sensu lub nagraj ponownie. Nie ratować barwy sztucznym przestrajaniem. Oddziel oddech, śmiech i głos spoza kadru. |
| Q12 | Drgania i rozmycie warg, nieme usta asystentki, myśl Agi, niewidoczna przyczyna „Co?”. | Oznacz tryb mowa widoczna / telefon poza kadrem / celowo niesłyszalna artykulacja / myśl / reakcja. Prowadź Seedance dokładnym WAV referencyjnym i tekstem. Osobno zamów efekty bez mowy. Przy myśli usta zamknięte. Porównaj oryginalne klatki z wynikiem z zachowaniem podbródka, policzków, zębów i pauz. Nie nakładaj kolejnych poprawek na zniekształcony efekt. |
| Q13 | „It's my mum” przed ustami, „Go on, pick up” po nich. | Wpisz start/koniec widocznej artykulacji, mowy PL i EN oraz akcentowane sylaby w środku. Raportuj Δ = audio minus obraz w ms i klatkach. Sprawdź np. domknięcia p/b/m. Przy 24 kl./s 1 klatka to 41,67 ms. Proponowany próg przeglądu to przesunięcie powyżej 2 klatek. Długość PL nie daje dowodu zgodności z ustami. Przy zakryciu oznacz niewidoczne i sprawdź rytm reakcji. Na zbliżeniu oglądaj 1× i klatkami. |
| Q14 | Ulewa przy słabym deszczu, brak kroków, podwójny stuk, muzyka zagłusza dialog. | Zachowaj osobne głosy, efekty i muzykę. Zaznacz kroki przy kontakcie z podłogą, klik przy faktycznym odłożeniu. Muzyka odpowiada dramaturgii ujęcia, bez zbędnych restartów. Od pierwszej do ostatniej kwestii mnożnik amplitudy 0,50 (−6,02 dB), poza dialogiem do 1,00. Wskazówki lokalne S09 deszcz ok. 0,20 poprzedniej amplitudy, S10 szept po obniżeniu o 60% = 0,40. To cele reżyserskie, nie wynik pomiaru eksportu. Zapisz LUFS, dBTP i poziom tła względem mowy. |
| Q15 | Zły plik, zgubione ujęcie, narastający dryf lub brak dostępu. | Zamknij manifest PL i EN osobno. Sprawdź kolejność, złącza ±2 s, synchronizację PTS, dekodowanie do końca, prędkość, proporcje, jasność i brak obcięcia sygnału. Przy 24 kl./s i 48 kHz na klatkę przypada 2000 próbek na kanał przed kodowaniem. Przy wymianie samego audio porównaj strumień obrazu. Po zapisie pobierz wynik i porównaj rozmiar oraz SHA. Link do oglądania prowadzi do właściwego MP4. |

## Wpis do karty

`scena / ujęcie / postać / test Q / wersja / baza / start–koniec / kryterium / pomiar / dowód / wynik / poprawka / ponowna kontrola / właściciel`

PASS wymaga dowodu, PASS-WITH-NOTES wskazuje konkretną pozostałość, FAIL opisuje błąd i zakres naprawy, WAIT wymienia brak i warunek odblokowania. Formalne HOLD i decyzje właściciela zachowaj oddzielnie. Przy teście spoza zakresu podaj przyczynę. Przed wysłaniem sprawdź ponownie także sąsiednie cięcia i niezmienione obszary.


## ZERO • Obowiązkowa kontrola produkcji P1–P5

Scenę 12 (M15, salon Marty), w tym jej korekty i dogrywki, kończymy dotychczasową metodą. Zachowaj rzut, zatwierdzone referencje, kontrolę ciągłości, niezależną ocenę i Final Control. Nie wymagaj makiety 3D ani animowanej prewizualizacji. Ich brak w tej scenie nie powoduje WAIT ani FAIL.

[Standard P1–P5](ZERO_P1_P5.md) i [karta ujęcia](KARTA_P1_P5.md) obowiązują od kolejnego bloku po scenie 12. Przed Q01–Q15 odnotuj P1 i P2. W razie usterki zastosuj P4 i w razie potrzeby P3. Po montażu zweryfikuj P5 na całym eksporcie. Każdy punkt wymaga wyniku i dowodu lub uzasadnionego N/D.
