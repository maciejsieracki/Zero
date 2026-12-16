# ZERO • Montaż scen 7–10 • uwagi Macieja

> **ZERO-DOC-12/R1** · Etap pośredni. Aktualny eksport PL to ZERO-02-PL. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.

Wszystkie czasy dotyczą montażu po skróceniu. Oryginał trwał 11 234 klatki. Wersja po zmianach ma 11 174 klatki przy 24 kl./s.

| Miejsce | Zgłoszenie i zmiana | Kryterium kontroli |
|---|---|---|
| 01:21–01:26,92 | Po „Będę na ósmą. Dobranoc” krzesło i tło falowały. Wstawka z SC07-v41 i cięcie na bliższy plan w 01:24,375 do końca ujęcia. | Krzesło poza kadrem podczas obrotu i przejścia Very. |
| 02:26,50–02:36,54 | T−9. Odbieranie na bazie zbliżenia Marty. Cofnięty ruch od słuchawki przy uchu, właściwy kierunek w montażu. | Słuchawka od początku na bazie, dłoń dotyka przed podniesieniem. |
| 02:36,54–02:41,21 | Chronione „Kowalska, słucham”. | 112 klatek zgodnych pikselowo po dekodowaniu. |
| do 02:47,75 | Po „Rozumiem, dziękuję” słuchawka wraca na aparat. Przesunięcie stuknięcia. | Jeden kontakt z widełkami, bez odkładania na klawiaturę. |
| 03:43,83 | Wycięto 96 klatek przekładania papierów, dodano 36 klatek czytania. | Stosy nie układają się same. Zachować deszcz. |
| 03:52,5 | Zastąpienie gwałtownego wdechu Very łagodnym wydechem. | Spokojny pojedynczy oddech na tle deszczu. |
| 04:30,5 | Zmniejszono szerokość i wysokość uśmiechu Dąbrowskiego. | Delikatny, ciepły gest, bez przesadnie uniesionego kącika. |
| 04:47,33 | Wejście Agi. Usunięcie plafonu, odtworzenie lampy wiszącej z późniejszej klatki. | Jedna oprawa od początku. Kontrola maski przy ruchu kamery. |
| 05:45,50–05:48,42 | Usunięcie lewej dłoni i mankietu nad zlewem. | Jedna widoczna prawa dłoń, ciągłość krawędzi zlewu. |
| 06:06,50–06:10,50 | Vera opuszcza głowę, pozostaje w dole 48 klatek i podnosi głowę. | Bez potakiwania. Nie zmieniać rytmu dialogu. |
| 07:13,3 | Aga odpowiada mamie „Co?”. Zmiękczenie ataku, obniżenie i ograniczenie wzrostu tonu. | Zwykłe pytanie, bez krzyku. Zachować głos i czas kwestii. |

Technika: lokalne maski i rekonstrukcja tła OpenCV w procesie montażu GitHub Actions, korekta intonacji Praat, montaż FFmpeg. Bez nowego nagrania aktorki i bez wywołania Media Kit dla lampy. Wersja do oceny, bez zmiany wcześniejszych akceptacji.

## Scena 11 i T−7
Scena 11 od 07:45,583 z SC11-PL-v8b. T−7 od 08:51,708. Skorygowano ruch ust na podstawie oryginalnych klatek i przebiegu dźwięku dla trzech wypowiedzi (Polsat, TVN24, CNN). Kontrola pauz i początku mowy. 13673 klatki po złączeniu porównano po dekodowaniu ze składnikami. SHA-256 filmu 08a49ed3aa50adbf942949d408e0ddd19fb639596058390744fff25c09dc9858