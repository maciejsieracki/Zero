# ZERO E01 · Odbiór nagranego filmu z użyciem AI MediaKit

> **ZERO-DOC-12/R1** · Sprawdź cztery ściany, kamery, strony rekwizytów i kontakt palców. Porównaj pierwszą, środkową i ostatnią klatkę oraz momenty przesłonięć. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


## Synchronizacja dialogów — decyzja Macieja po scenie 11

Zaakceptowana wersja sceny 11 to [SC11-PL-v8b.mp4](../../../media/film11/SC11-PL-v8b.mp4). Zachować bez zmian. [Przykład korekty czasu w montażu](../../../.github/workflows/zero-sc11-sync8c.yml). Poniższa kolejność ma pierwszeństwo przy korekcie ust w animacji ZERO.

- [ ] Przed generacją zatwierdzić ostateczny głos, tekst, wymowę, emocje i naturalne pauzy. Zmierzyć rzeczywisty początek i koniec każdej frazy oraz przerw w pliku dialogowym, przeliczyć na klatki i zapisać w karcie ujęcia. Nie szacować długości na podstawie liczby znaków.
- [ ] Seedance odpowiada przede wszystkim za naturalną artykulację. Dostarczyć najlepsze kadry z czytelnymi ustami, właściwego mówcę, język, dokładny tekst, ruchy i czasy fraz. Jeśli tryb obsługuje audio referencyjne, dołączyć czysty głos jako wzorzec. W przeciwnym razie przekazać rozpisane czasy z audio. W miksie z Seedance zostawić tylko sprawdzone efekty. Wykluczyć zdublowany głos. Myśli i słuchacze bez artykulacji.
- [ ] Sprawdzić oryginał z właściwym dźwiękiem w normalnym tempie i na granicach słów. Przy zmianie planu zachować jedną ciągłą wypowiedź, również na telebimie. Przy kontynuacji bez zmiany kadru przenieść ostatnią klatkę na początek następnego klipu.
- [ ] Przy stałym przesunięciu skorygować położenie dialogu, jeśli nie naruszy innych zdarzeń. Przy zmiennym rozjeździe stosować metodę 8B. Z oryginału Seedance dobrać zakresy klatek i zmieniać tempo całego ujęcia odcinkami według początku, pauz i końca mowy. Zachować rysunek twarzy i naturalne tempo głosu. Nie przenosić numerów klatek z innego ujęcia.
- [ ] Sprawdzić drżenie, utratę ostrości, zastygnięcia, skoki gestów, efekty i końcówki słów. Jeżeli brakuje artykulacji, poprawić najpierw materiał dla Seedance. MediaKit Lip Sync wyłącznie jako próbka porównawcza po wyczerpaniu prostszych metod. Odrzucić przy rozmyciu lub drżeniu, wrócić do oryginału.

14.12.2026 · uzupełnienie [checklist §§2–5](../CHECKLISTY_KONTROLI_E01.md) i [procedury §§21–22](INSTRUKCJA_unikanie_bledow_generowania_wideo.md). [Rejestr błędów](../REJESTR_BLEDOW_E01.md) · [kontrola referencji](../../../media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md).

Każdy punkt wymaga wyniku i dowodu. N/D wymaga powodu. Brak danych oznacza NIEZWERYFIKOWANE. Nie wymagamy płatnej usługi, jeśli ten sam test da się przeprowadzić lokalnie. Błąd blokuje odbiór sprawdzanego zakresu do usunięcia lub jawnej decyzji właściciela.

## 1. Przed analizą

- [ ] Przypnij scenę, ID ujęć, wersję, SHA-256, kartę, scenariusz, referencje postaci i miejsca, START/END oraz decyzje właściciela. Odrzucone wersje wyklucz z wejść. Pracuj na kopii.
- [ ] Zdekoduj cały plik. Sprawdź FPS, znaczniki czasu, liczbę klatek, rozdzielczość, proporcje, kodeki, czas i zgodność końców audio i wideo. Porównaj eksport z osią montażową i wybranym miksem.
- [ ] Obejrzyj całość w 1× z dźwiękiem, następnie obraz bez dźwięku i odsłuchaj sam miks. Zaznacz cięcia, kwestie, pauzy i zdarzenia. Wróć do podejrzanych miejsc klatka po klatce.

## 2. MediaKit · co można zbadać na istniejącym MP4

| Test | Narzędzie i dowód | Warunek odbioru |
|---|---|---|
| [ ] Płynność | Video Smoothness Enhancement. Dla detekcji okresowych zacięć oraz powtórzonych klatek jawnie wyłącz obie naprawy. Sprawdź zwrócone pozycje w oryginale. | Brak przypadkowych powtórek, zatrzymań i nierównego ruchu. Zamierzoną pauzę animacji opisz. Nie interpoluj przez cięcie. |
| [ ] Ciągłość | Frame Extraction lub FFmpeg. Arkusz co ok. 0,8 s, początek i koniec każdego ujęcia, obie strony cięć. Podejrzane odcinki rozwiń do wszystkich klatek. | Pozycje, kierunek ruchu, światło i stan obiektów wynikają z akcji. Próbki nie wystarczają do wykluczenia pojedynczego błysku. |
| [ ] Treść | Video Understanding opcjonalnie wskazuje podejrzane momenty. Porównaj z kartą ujęcia i listą postaci w każdej fazie. | Obserwator potwierdza każde zgłoszenie. Brak alertu nie potwierdza ciągłości. |
| [ ] Dialog | Preferuj oryginalny stem mowy. Przy samym miksie użyj pomocniczo separacji głosu i tła. Transkrypcję porównaj ze scenariuszem i odsłuchem. | Właściwa postać, tekst, język, akcent, wiek, barwa, emocja i wyraźne końcówki. Bez pozostałości poprzedniego dubla. |

[Tryb detekcji](https://docs.byteplus.com/en/docs/byteplus-vod/ai-mediakit-video-smoothness-enhancement) może być płatny. Domyślna konfiguracja może naprawiać materiał. Przed zleceniem potwierdź tryb, dostęp, [koszt](https://docs.byteplus.com/en/docs/byteplus-vod/ai-mediakit-pricing), limit prób i zgodę. Bez zgody stosuj narzędzia lokalne.

## 3. Obowiązkowa ocena obrazu i odsłuch

- [ ] Dla każdej kwestii zmierz początek i koniec mowy oraz artykulacji w ms. Obserwuj same usta co 0,1 s i klatka po klatce na granicach. Sprawdź pierwszą głoskę, środek, pauzy, ostatnią sylabę, oddech i spoczynek. Przy profilu sprawdź żuchwę. Przy niewidocznych ustach oznacz ograniczenie lub uzasadniony głos spoza kadru. Start różniący się o ponad ok. 200 ms wymaga decyzji według procedury ZERO. Mniejszy błąd widoczny w ruchu też zgłoś.
- [ ] Zmierz przesunięcie głosu jako środek okna ust minus środek okna mowy. Dodatnia wartość opóźnia głos. Przesuwaj wyłącznie dialog. Ponownie zmierz oba końce. Gdy usta stoją, samo przesunięcie nie wystarczy. Śmiech i okrzyki dopasuj do gestu i czasu reakcji. Podaj niepewność obrazu, przy 24 fps jedna klatka trwa 41,67 ms.
- [ ] Sprawdź wzrost i proporcje względem stałego punktu na tej samej głębokości, po uwzględnieniu ruchu kamery. Wyklucz pulsowanie, zmianę twarzy, stroju, liczby kończyn, przenikanie dłoni i znikanie osób w tle.
- [ ] Porównaj z mapą pomieszczenia ściany, drzwi, okna, meble i sprzęt. Śledź pozycję, kolor i liczbę rekwizytów, cienie, odbicia, wzrok oraz kierunek wejścia i wyjścia. Po wyjściu postać nie wraca bez uzasadnienia.
- [ ] Sprawdź rytm w normalnym tempie, zbyt krótkie przebitki, powtórzenia, migotanie, ekspozycję i kolor względem sąsiednich planów. Nie wyrównuj celowej zmiany pory lub oświetlenia.
- [ ] Zestaw kroki z kontaktem stopy, przesunięcie krzesła z ruchem, trzask drzwi z zamknięciem. Po cięciu usuń osierocone efekty. Zweryfikuj zamierzone J/L-cut, ciągłość tła, muzyki i pogłosu.
- [ ] Zmierz poziom mowy na odcinkach dialogowych według ECHO-199 (ok. −20,5 LUFS ±1), szczyt po kodowaniu ≤ −1 dBTP. Sprawdź zrozumiałość nad muzyką, trzaski, przesterowanie i różnice między scenami.

## 4. Naprawa i odbiór

- [ ] Najpierw lokalny montaż, potem odpowiedni efekt MediaKit na najmniejszym wycinku, na końcu dogrywka. Lip Sync naprawia ruch ust. Nie wydaje werdyktu o synchronizacji. Sprawdź maskę, zęby, brodę, kontur i brak zmian poza celem przed kompresją. Po skalowaniu sprawdź styl i detale.
- [ ] Przy wstawce użyj ostatniej dobrej klatki poprzedzającej jako START i pierwszej dobrej następującej jako END. W montażu każda kotwica występuje raz. Skontroluj oba szwy osobno. Zachowaj świadome cięcia.
- [ ] Po eksporcie powtórz testy na docelowym MP4. Sprawdź korelację lub identyczność ścieżki z wybranym miksem, potem odsłuchaj słowa. Operator zapisuje wersję i dowody. Niezależny Ewaluator ogląda kartę i film przed raportem. Odrębny Final Control sprawdza ten sam SHA, wszystkie poprawki, oba szwy i próbki poza zmianami. Odbiór właściciela zapisuj oddzielnie. Wady dopisz do rejestru z identyfikatorem i kryterium naprawy.

## 5. Scena 7 · punkty ponownego sprawdzenia

Podstawą jest [zaakceptowana v40](../../../media/E01_sc7/montaz/OBOWIAZUJACA_SCENA07.md). Poniższe miejsca są punktami kontroli regresji. Lista nie cofa akceptacji ani nie oznacza nowego przebiegu testów.

| Czas lub kwestia | Co porównać |
|---|---|
| 00:14, „9:45”, „Co?”, „doktorantka”, „dobranoc” | Ostatnie sylaby, krótkie odpowiedzi, widoczność ust i mówca po cięciu |
| 00:31–00:33 oraz 00:57,75–01:00,08 | Profil profesora, pauza, obie części kwestii Wery i domknięcie ok. 00:59,92 |
| 01:16 i ok. 01:30 | Położenie biurka, artykulacja, rytm, puste drzwi i zgodność efektu zamknięcia |
| 01:50–02:07 | „Już wiem”, kroki, skala Wery przy lodówce, stabilność córki na zbliżeniu |
| 02:08–02:20 | Pytanie o park, obecność Wery przy kuchni, naturalność „Hura!”, stałość papierów i talerza na łączeniu |

## Karta wyniku · powiel dla każdego testu

| ID / SHA | Czas i klatki | Oczekiwane / zaobserwowane | Pomiar i dowód | Werdykt | Naprawa i właściciel | Ponowny test / EVAL / FC |
|---|---|---|---|---|---|---|
| | | | | | | |

## Obowiązkowa kontrola ciągłości po scenach 7–10

- [ ] Przed nagraniem opisz oczekiwane stany i wyjątki. Po montażu rozlicz każdy test R01–R16 na rzeczywistym eksporcie. Dołącz pomiar stałych punktów, sprawdzenie prostych linii, zgodności dialogu i gestów, pauz oraz ostatnich sylab. Brak dowodu oznacza WAIT. Zobacz [przykłady, procedurę i narzędzie pomiarowe](REGRESJE_SC07_SC10.md).
