# Rejestr błędów generacji sc. 9–10 i błędów procesu (BG-500…)

> **ZERO-DOC-12/R1** · S09. Usuń przekładanie dokumentów, wydłuż czytanie o 36 klatek. Spokojny wydech. S10. Zachowaj pierwotne 22, jedną lampę wiszącą i widoczną tylko prawą dłoń przy zlewie w zbliżeniu. Wejście Agi od tyłu ramki, biurko nieruchome. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Stan 2026-12-11 (ECHO-293, -313). Źródła: `E01_sc9_sc10/` (EVAL, FC, RAPORT), `autobot/DECYZJE.md`. Sc. 7–8: osobny rejestr. [S] = obserwacja sesji bez pliku źródłowego.

## A. Obraz

| ID | Objaw (klatki) | Przyczyna; co pomogło | Rada dla piszącego kartę/prompt |
|---|---|---|---|
| BG-500 | Obce nogi, buty, sylwetka za krzesłem (UJ13-03 v1, UJ13-08 v1, UJ11-09 r1) | Rozmyte tło czytane jako osoba. Retusz lokalny usunął nogi (UJ13-03). | „Pod biurkiem pusta wykładzina”, dokładnie jedna osoba; negatyw: nogi, buty, sylwetka. |
| BG-501 | Dryf mebli bazy: stolik z rośliną, za długie biurko, zniknął stos książek (B1 r1, B2 v1–v2) | Model dorysowuje z referencji. Pomogła baza jako referencja. | Wypisz stałe elementy lewo→prawo; dodaj, czego MA NIE być. |
| BG-502 | Pas podłogi 1 m vs 0,8 m; Vera przy nodze biurka, skala 1/2 zamiast 1/3 (UJ13-10) | Karta sprzeczna z bazą, zmieniona po cichu. | Zmierz pas w bazie przed kartą; skala jako ułamek wysokości kadru. |
| BG-503 | Plan szerszy niż karta, tło ostre mimo „rozmyte” (UJ13-01, -06; UJ11-09, -11, -22) | Kadr w środku promptu ignorowany. | Kadr w pierwszym zdaniu: „cięcie w pasie, twarz 40% wysokości, tło silnie nieostre”. |
| BG-504 | Elementy innej kuchni: krzesełko, kamera KA zamiast KC, jasna lampa (FALA0 K1–K3) | Referencja z błędem przeniosła błąd (K1 v1 jako wejście K2). | Nie używaj odrzuconej klatki jako referencji; kamerę nazwij na początku. |
| BG-505 | Lewo/prawo: kuchenka po prawej, zawiasy lodówki, okno, dwudrzwiowa lodówka (UJ11-06, UJ11-11 r2, UJ11-08a v2) | Odbicie lustrzane nie naprawia osi. | Osie zdaniem: „zlew pod oknem po PRAWEJ jak w obrazie 1”; liczba drzwi lodówki. |
| BG-506 | Dubel rekwizytów: dwie łyżki, dwie kartki, spinacz zamiast zszywki (UJ11-05, -11, -02 r3; UJ13-05 v2–v3, 3/3) | Model dubluje drobiazg. | „Dokładnie jedna X”; drobiazg bez akcji pomiń lub nazwij tolerowanym. |
| BG-507 | Pseudo-napisy, ikony: pasek przeglądarki, „kody” na naklejkach (UJ13-02 r1, UJ10-06, BV) | Negatyw ignorowany; retusz pasa pomógł. | Opisz ekran pozytywnie: „pusty szary pas, bloki, prostokąt”. |
| BG-508 | Nowy szklany element: odbicie ekranu na szybie (UJ13-11), szklane drzwi (UJ9-10) | Wzmianka o szkle/odbiciu przywołuje je. | Nie wspominaj szkła, jeśli karta go nie wymaga; „czyste okno z widokiem”. |
| BG-509 | Retusz „mglisty prostokąt”: UJ13-11 v2_lokalny, UJ13-04 (rozmycie jednorodne), owalny cień po bucie (UJ13-03) | Gładkie wypełnienie bez ziarna. Pomógł v2_lokalny_v2 (ziarno z otoczenia). | Oceniaj retusz przy jasności ×3; usuwaj, nie rozmywaj. |
| BG-510 | Anatomia: półprzezroczyste palce, palec spod telefonu (UJ10-07 r1); retusz kciuka = „walec bez stawu” (UJ13-07 FAIL); dłonie zamienione (UJ13-01 v1) | Retusz anatomii pogarsza. Pomogła nowa runda z opisem ułożenia. | Telefon ekranem odwróconym lub w dół; rola lewej/prawej dłoni. |
| BG-511 | Tryb próbny (tani): abażur stożkowy zamiast kopułki, kciuk bokiem (UJ13-07, -09); FA: dziewczynki starsze, bliźniaczki, Aga nie kuca | tryb próbny (tani) gubi detal tła; abażur naprawił retusz. | Dla trybu próbnego (taniego): baza pokoju jako referencja, nazwij kształty; dzieci: „małe, głowa wyraźnie mniejsza od dorosłej, różne fryzury”. |
| BG-512 | Spójność z B2: UJ13-03 ma dwa krzesła; klatki z B2 v2 po zmianie na v3 | Baza zmieniona po klatkach. | Po zmianie bazy oceń zależne klatki (krzesło, klamka, włącznik, stos książek). |
| BG-513 | Tłum: oliwkowa kurtka (kolor zarezerwowany), twarze do kamery, telefony nie u tych osób, 11 z 13 (UJ10-04 r1) | | Numeruj osoby z rolą; „wszyscy profilem/tyłem”; paleta dozwolona. |
| BG-514 | Wzrok ku oknu (UJ13-06); flashback zbyt ciepły (UJ11-02 r3) | | „Oczy na ekran”; „wyblakły” w 1. zdaniu. |

## B. Proces agentów

| ID | Objaw | Przyczyna / skutek | Wytyczna |
|---|---|---|---|
| BG-520 | Evaluator czyta raport operatora przed obrazem (UJ13-09, UJ8-27, UJ13-01; UJ8-18 realny wpływ) | Ocena kotwiczona cudzą opinią. | Kolejność: karta, obraz, hash, dopiero raport; zapisz „Kolejność” w EVAL. |
| BG-521 [S] | Evaluator nadpisał raport operatora | | Evaluator pisze tylko `EVAL_*`; cudzych raportów i obrazów nie rusza; nowe pliki `_vN`. |
| BG-522 | Raport ponad limit słów (EVAL UJ13-09, commit „skrót do limitu”) | Brak kontroli przed commitem. | `wc -w` przed commitem; werdykt i wady najpierw. |
| BG-523 [S] | Operator generuje mimo „ON HOLD” lub na własną rękę | | Start tylko po ECHO „odblokowane”; gdy retusz anatomii zawodzi (ECHO-308), zgłoś wybór. |
| BG-524 | Pełny test bramki G zapisał błędy do rejestru wydatków i licznika (RAPORT_WYJATEK_RUND_ECHO285); [S] obejście bramki | Test uderza w realne klatki. | Płatne wywołania wyłącznie przez skrypt z bramką (limit słów, komplet referencji); nie omijaj. |
| BG-525 | Agent ocenia własny wynik; PWN spłaszcza wymóg karty (UJ13-10 koniec, UJ13-06 wzrok; FC_SC9_r1) | EVAL zbyt łagodny. | Ocenia niezależny Evaluator; wymogi karty (kadr, wzrok, skala) osobno od kosmetyki; FC sprawdza EVAL. |
| BG-526 | Płatna runda bez referencji obrazem (UJ9-04…07 bez Marty; K2 z wadliwą K1) | | Komplet przyjętych referencji przed płatnym wywołaniem (ECHO-259). |
| BG-527 | Karta zmieniona po cichu przed generacją (pas 1 m→0,8 m); limit 3 rund i licznik (B2, UJ13-05 3/3; ECHO-294) | Tryb próbny (tani) myli licznik. | Zmiana karty tylko z decyzją; po 3/3 STOP i zgłoszenie; licznika nie zerować. |
| BG-528 | Zdjęcie dla właściciela bez kontekstu i zlecenia; „Okej, super” bez litery (ECHO-306/307, 312) | | Kontekst + polskie streszczenie zlecenia + runda; odczyt orkiestratora zapisz jawnie. |

<a id="sc10-47"></a>

## SC10 — historia kontroli 47 plansz i kolejnych prób

Numery w pierwszej kolumnie odpowiadają [spisowi](../grafika_wyniki/E01_sc10/korekty_po_audycie_6d615682/KLATKI.tsv). Źródła obejmują pierwszą ocenę zdjęć, kolejne odrzuty EVAL i uwagi właściciela do 21, 22, 25, 26 i 29. Status historyczny dotyczy pierwszej oceny. Ostatnia kolumna ma pierwszeństwo przy rozbieżności. Wzorce i wyjątki nie są błędami. Nowy wariant wymaga osobnego odbioru według [checklisty](../grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md#sc-continuity).

| Plansza | Ujęcie | Pierwsza ocena | Obserwacja i zalecenie historyczne | Dalsze próby i wiążące ustalenia |
|---|---|---|---|---|
| 01 | UJ11-01 START | błąd | Szpara i klamka drugich drzwi po lewej odwrotnie niż w 02 i 04. Zachować teczkę w lewej dłoni, odwrócić skrzydło, zawiasy na lewo. | Zła strona klamki zmienia kierunek ruchu drzwi. |
| 02 | UJ11-02 START | uwaga | Dwie osoby, skrzydło po lewej. Wzrok Marka skierować na papier. | — |
| 03 | UJ11-03 START | uwaga | Reakcja Very czytelna, drzwi za nią dublują cel spojrzenia. Zbliżyć twarz na tle okien. | — |
| 04 | UJ11-04 START | uwaga | Drzwi i teczka zgodne, kadr skrócić od kolan. | — |
| 05 | UJ11-05 START | wzorzec / zgodne | Kubek Very, trzy krzesła, przejście wolne, garnek na płycie. | — |
| 06 | UJ11-06 START | uwaga | Plecak pod włącznikiem. Lodówka odwrotnie i dwa kubki dopuszczone ECHO-278. Nie przenosić do kolejnych planów. | — |
| 07 | UJ11-07 START | uwaga | Chwyt kubka i wzrok zgodne, okno po przeciwnej stronie kredensu niż 05. Zawęzić tło. | — |
| 08 | UJ11-08a START | uwaga | Prawa ręka na uchwycie. Przesunięte przejście i brak przedmiotów na lodówce. Ograniczyć tylną ścianę. | W kolejnych próbach zabrakło szczeliny przed domknięciem lodówki, a później złote uchwyty garnka zastąpiły czarne. Porównać obie fazy. |
| 09 | UJ11-08b START | błąd | Brak plecaka pod włącznikiem w porównaniu z 06. Przywrócić na obu końcach. | — |
| 10 | UJ11-08b END | błąd | Garnek, ścierka, siad zgodne. Plecak nie wrócił. Przywrócić zgodnie z 06. | Sprawdzić obrys podstawki także w 13 i 17. Sama perspektywa nie dowodzi zmiany kształtu. |
| 11 | UJ11-09 START | błąd | Drugi stół, puste miejsce Very, garnek znowu na kuchence. Zbliżyć Agę w miejscu z końca 08b. | — |
| 12 | UJ11-10 START | uwaga | Usta i kubek prawidłowe, odwrócone tło jak w 07. Dopasować do 12 i 14. | — |
| 13 | UJ11-11 START | błąd | Puste miejsce Very i odstawiony kubek. Zawęzić na Agę, prawą dłoń z chochlą, garnek i talerz. | — |
| 14 | UJ11-12 START | wzorzec / zgodne | Vera trzyma kubek, wzrok w dół. Utrzymać bliski plan. | — |
| 15 | UJ11-13 START | błąd | Puste miejsce Very, brak garnka, podstawki, ścierki i kubka. Zbliżyć na Agę z łyżką lub wyrównać do 15. | — |
| 16 | UJ11-14 START | uwaga | Spojrzenie w dół, duże zbliżenie. Zachować wiek Very zgodnie z wyjątkiem ECHO-275. | — |
| 17 | UJ11-15 START | wzorzec / zgodne | Obie przy stole, Aga trzyma łyżkę w prawej dłoni, Vera kubek. Wzorzec po nalaniu zupy. | Wzorzec szafki pomiędzy kredensem a zlewem. Jedna płytka szuflada z pojedynczą okrągłą gałką nad jednymi drzwiczkami z płyciną. Nie kopiować zastawy do późniejszej rozmowy. |
| 18 | UJ11-16 START | błąd | Vera na krześle Agi. Przenieść na tylne przed kredensem. Zachować splecione dłonie i Marka przy zlewie. | Sprawdzić nogi siedzącej Very i ciągłość podparcia. |
| 19 | UJ11-17 START | wzorzec / zgodne | Vera sama, patrzy w prawo. Strój i światło zgodne. | — |
| 20 | UJ11-18 START | błąd | Oba możliwe miejsca Very puste. Zawęzić na Marka, zlew, policzek i żuchwę. | W poprawce dalsza ręka wisiała nad zlewem. Obie dłonie muszą dotykać ceramiki. |
| 21 | UJ11-19 START | błąd | Pusty zlew mimo obecności Marka. Wyłączyć prawy skraj, zachować dłonie Very. | Decyzja właściciela zastępuje wcześniejszą propozycję kadrowania. Za Verą za szeroki moduł i zbyt zasłonięte okno. Odsłonić szybę jak w 18, zachować szafkę 17 i od razu zlew. W próbie R1 Marek przeszedł na drugą stronę kranu. Ma być po jego lewej jak w 22. |
| 22 | UJ11-20 START | błąd | Pusty stół i krzesła. Zawęzić na Marka z miejscem na obrót w lewo. | Wariant kończył kuchnię ścianą tuż za szafką. Poszerzyć w lewo do kredensu z ręcznikami i fragmentu stołu. Vera może pozostać poza wycinkiem. Bateria ma mieć dwa pokrętła zamiast jednego. |
| 23 | UJ11-21 START | wzorzec / zgodne | Twarz w lewo na tle okna. Przełykanie zakończyć przed 2,367 s. | — |
| 24 | UJ11-22 START | wzorzec / zgodne | Bliższy plan, wzrok w prawo, usta zamknięte. | — |
| 25 | UJ11-23 START | uwaga | ECHO-292 dopuszcza czwarte krzesło i pełne v3. Pusty zlew, zachować Marka na skraju albo ukryć zlew i sprawdzić trasę wyjścia. | Według właściciela obowiązkowo pokazać część Marka opartego o zlew jak w 26. Nie zasłaniać go kadrowaniem. Usunąć zdublowany pojemnik z przyborami. Dłonie Very już na blacie przed wstaniem. |
| 26 | UJ11-24 START | uwaga | Marek oparty o zlew, ponownie trzy krzesła. Zawęzić na Marka i okno. | Brak szuflady z gałką nad drzwiczkami. Przywrócić front 17 bez zmiany oparcia Marka. |
| 27 | UJ11-25 START | wzorzec / zgodne | Noc za oknem, odbicie lampy, brak postaci i czytelnego tekstu. | — |
| 28 | UJ11-26 START | uwaga | Prawa dłoń na regale, trzy ramki, pudło na biurku. Sprawdzić drogę do pudła i zasięg dłoni. | Grzbiet był przyklejony do boku regału, później zniknęła walizka za pudłem B. Sprawdzić oba elementy po każdej korekcie. |
| 29 | UJ11-27 START | uwaga | Ramka tyłem w obu dłoniach już zdjęta. Brzeg pudła A niepewny. Pokazać odłożenie i uzasadnić drugą zdjętą ramkę przed 30. | Biurko przecinało oś drzwi. Powtórzyć 30 sprzed wejścia Agi. Biurko wzdłuż lewej ściany, otwarte drzwi na prawej prostopadłej ścianie. Zachować tył ramki blisko gwoździa. |
| 30 | UJ11-28 START | wzorzec / zgodne | Aga w otwartym progu, ręce opuszczone, wzrok w lewo. Wzorzec wejścia. | — |
| 31 | UJ11-29 START | błąd | Wysunięta stopa i pełna postać. Wrócić do pozycji z 28 i kadru do pasa. | — |
| 32 | UJ11-30 START | błąd | Pusty próg mimo obecności Agi. Pokazać twarz i dłonie Very z książką przy pudle. | Dłoń nad książkami bez połączenia z ciałem. Prześledzić przedramię. |
| 33 | UJ11-31 START | błąd | Pełna postać mniejsza niż w 29. Zbliżyć od piersi, utrzymać próg i wzrok w lewo. | — |
| 34 | UJ11-32 START | błąd | Vera za biurkiem i pusty próg. Przywrócić lewy koniec biurka, średni plan z góry, książka w prawej dłoni. | Powtórne wkładanie tej samej zielonej książki. Pokazać kolejną, granatową, nad szczeliną. Tekst K17 zmieniony na „Dostałam dofinansowanie.” |
| 35 | UJ11-33 START | błąd | Aga przed pustym wejściem mimo pozycji w progu do 35. Zbliżyć twarz i ukryć pusty próg. | — |
| 36 | UJ11-34 START | błąd | Vera daleko przed biurkiem, pusty próg. Przywrócić pozycję przy pudle, wyłączyć wejście. | Dłonie i przedwczesny zwrot wzroku w próbie. Wrócić do fazy sprzed reakcji. |
| 37 | UJ11-35 START | wzorzec / zgodne | Aga w progu, Vera z lewej, wolna trasa do krzesła. Baza pary. | — |
| 38 | UJ11-35 END | błąd | Zmiana perspektywy regału i drzwi, przesunięcie Very i pudeł, nowy włącznik. Zachować tło START, przemieścić tylko Agę i krzesło. | Wzrok Very ponad siedzącą Agą. Sprawdzić linię oczu w dół. |
| 39 | UJ11-36 START | uwaga | Aga sama, wzrok w górę w lewo. Miękki kadr, sprawdzić szczegół ust. | — |
| 40 | UJ11-37 START | błąd | Pełna sylwetka Very i puste krzesło Agi. Kadr do pasa z wysokości oczu Agi bez krzesła. | — |
| 41 | UJ11-38 START | błąd | Kolana Agi i puste krzesło w tle. Duże zbliżenie przed „Co?”. Dotyczy wyłącznie Git. | — |
| 42 | UJ11-39 START | błąd | Mała twarz i puste krzesło. Zbliżyć do pasa z dłońmi przy pudle A. | — |
| 43 | UJ11-40 START | błąd | Plan ogólny, wzrok ku Adze, dłonie na książkach. Zbliżyć dwójkę, zachować dłonie na blacie po 39, wzrok Very na pudło. | — |
| 44 | UJ11-41 START | uwaga | Wzrok niemal poziomy, tło sugeruje odsunięcie od biurka. Spojrzenie w lewo w górę, ograniczyć tło. | — |
| 45 | UJ11-42 START | błąd | Puste krzesło, pudło daleko za Verą. Zbliżenie przy blacie z dostępem do pudła po zwrocie w lewo. | — |
| 46 | UJ11-43 START | błąd | Plan ogólny, Vera zwrócona ku Adze. Zbliżyć z wyższego kąta, wzrok na pudło, dłonie na brzegu. | Wariant odmładzał Verę. Porównać zmarszczki oczu, policzka i czoła. |
| 47 | UJ11-44 START | uwaga | Pozycje i bagaż zgodne. Regał poza zasięgiem, ustalić źródło książki. | W odrzuconym wariancie około 500 px do półki przy ramieniu około 260 px. Sprawdzić dosięgnięcie w tej samej płaszczyźnie. |

**Kontrola procesu.** Nie zamieniać opisu usterki w polecenie generatora. Sformułowanie „brak X” w rejestrze wymaga ustalenia, czy X ma wrócić. Nie utożsamiać numeru planszy z numerem ujęcia. Nie stosować wyjątku dotyczącego pojedynczej wersji do całej sceny. Każdy odrzucony wariant wykluczyć z referencji.

### Kontrola po korektach v2

29 → 30 pozostaje do kontroli przed montażem. Na 29 widać jasny ślad i gwóźdź. Na 30 nie są czytelne. Przy podobnym ustawieniu drzwi karton wypada o ok. 4% szerokości kadru bardziej w lewo. Sprawdzić projekcję na wspólnych punktach. Porównać obrys śladu z ramką. Przy braku zgodności ograniczyć pole widzenia detalu 29. Zachować 30 jako wzorzec.

25 → 26 wymaga porównania parapetu. W 26 przy firance widać pojemnik z dwiema łyżkami, w 25 go nie widać. Sprawdzić przesłonięcie i odtworzyć przedmiot przy braku przesłony. W 26 zmiany pikseli wychodzą poza szafkę. Odbiór dotyczy wyglądu szafki i pozy Marka. Nie potwierdzono identyczności tła.

### SC10 · zabudowa kuchenna v3

Na 20 zabrakło boku kredensu przy końcu blatu. Na 22 szeroki front sprawiał wrażenie podwójnego modułu. Na 25 między zabudową a kredensem było widać ścianę aż do podłogi. EVAL i FC potwierdziły styk w trzech wersjach v3. Na 20 front częściowo poza kadrem i różnice pikseli także poza lewym pasem. Na 25 przywrócono dwie łyżki, Vera częściowo zasłania układ szuflad kredensu. Obowiązuje jedna wąska szafka z szufladą i pojedynczymi drzwiczkami jak na 17, dosunięta do kredensu i zlewu. [Porównanie](../grafika_wyniki/E01_sc10/korekty_po_audycie_6d615682/POROWNANIE-v3.md).
