# Wytyczne dla agentów: generacja grafiki

> **ZERO-DOC-12/R1** · Sprawdź cztery ściany, kamery, strony rekwizytów i kontakt palców. Porównaj pierwszą, środkową i ostatnią klatkę oraz momenty przesłonięć. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Do wklejenia w prompt. Wpisy BG-xxx: `REJESTR_BLEDOW_GENERACJI_sc7_sc8.md`, `REJESTR_BLEDOW_GENERACJI_sc9_sc10_PROCES.md`. Przed pisaniem karty czytaj `LISTA_KONTROLNA_KARTY_UJECIA.md`.

## Zasady wspólne
- Nie obchodź żadnej blokady, bramki, limitu ani odmowy kontroli. Zatrzymaj się i opisz w raporcie (BG-524, 523).
- Nie zmieniaj fabuły ani karty po cichu. Zmiana wymaga decyzji; propozycje idą na listę dla właściciela (BG-527).
- Cudzych raportów i obrazów nie nadpisuj; nowe wersje jako `_vN` lub `_lokalny` (BG-521).
- Żadnych kluczy, nazw urządzeń ani identyfikatorów modeli w plikach.

## Operator
- Prompt maks. 650 słów; kadr w pierwszym zdaniu; raport terminalny maks. 400 słów, wytwór w pliku nie jest limitowany. Policz `wc -w` przed commitem (BG-522, 503).
- Najpierw retusz lokalny (0 USD, nowy plik `_lokalny`), niezależna ocena, dopiero potem płatna runda (ECHO-309). Retusz anatomii też spróbuj lokalnie; jeśli wygląda nienaturalnie, zgłoś wybór, nie generuj na własną rękę (BG-523, 510).
- Płatne wywołania tylko skryptem z bramką, z kompletem przyjętych referencji obrazem (BG-524, 526).
- Limit 3 rund na klatkę; po 3/3 stop i zgłoszenie; licznika nie zerować (BG-527, 017).
- Ocena własnego wyniku nie liczy się (BG-525).

## Evaluator
- Kolejność: karta, obraz, hash, dopiero raport operatora. Zapisz w EVAL linię "Kolejność" (BG-520).
- Raport maks. 250 słów, werdykt i wady na początku; `wc -w` przed commitem (BG-522).
- Pisz tylko pliki `EVAL_*`; nie rusz raportów operatora ani obrazów (BG-521).
- Wymogi karty (kadr, wzrok, skala, liczba osób i rekwizytów) oceniaj osobno od kosmetyki; nie spłaszczaj ich (BG-525).
- Retusz oceniaj przy jasności x3; szukaj szwów i mglistych prostokątów (BG-016, 509).
- Po zmianie bazy sprawdź klatki zależne (BG-512).
- Wady pomijalne (ECHO-290/291): skala, kadr, gest, spojrzenie, drobny wyraz. Liczą się: układ pokoi, okna, drzwi, elementy stałe, wygląd osób, kostium, anatomia. Wymogi karty z pierwszej grupy zgłoś, ale nie odrzucaj klatki tylko z ich powodu.

## Ścieżka zatwierdzenia
- ECHO-314: każdy wytwór przechodzi pełną ścieżkę Operator, Evaluator, FC. Bez niej jest "niezatwierdzony" i nie trafia do właściciela jako gotowy.

## Orkiestrator
- Zdjęcie dla właściciela zawsze z kontekstem: kto w kadrze, co się dzieje, na co patrzeć, co dobrze, co źle; zwykły język, bez ścieżek i ID (ECHO-306).
- Do każdego zdjęcia polskie streszczenie zlecenia dla generatora: kto, gdzie, poza, światło, kadr, czego unikać, referencje, model i runda; pełny prompt na życzenie (ECHO-307).
- Odpowiedź typu "okej, super" bez litery wyboru odczytaj jawnie i zapisz odczyt (BG-528).
- Start generacji tylko po jawnym "odblokowane"; przy ON HOLD nie generuj (BG-523).
- Ocenę zleca niezależnemu Evaluatorowi; FC sprawdza EVAL (BG-525).

## Drzwi (karta i prompt)
Podaj: stronę klamki i stronę zawiasów (przeciwną niż klamka), kierunek otwarcia (do wnętrza / na zewnątrz; krawędź z klamką idzie ku osobie ciągnącej), którą ręką otwiera i zamyka oraz ruch ręki i ciała. Gdy scena nie wymaga ruchu skrzydła, tnij na drzwi otwarte lub zamknięte. Szczegóły: skill `zero-budowanie-scenariuszy` §12.

## Pomieszczenia: każda ściana sfotografowana (ECHO-366)
- Przy pierwszym wystąpieniu pomieszczenia każda ściana ma własną klatkę referencyjną bez postaci. Ściana główna na pierwszym planie, kadr zawsze lekko zahacza o lewą i prawą ścianę sąsiednią.
- Ściany numerowane W1…Wn, rzut z góry, listy „JEST / NIE MA”. Generator dostaje rzut i numer ściany (karta: „kamera patrzy na ścianę Wn”).
- Operator tworzy rzut i klatki ścian przed klatkami z postaciami; Evaluator sprawdza referencje ścian i zgodność z rzutem.
- Orkiestrator przed wideo pokazuje właścicielowi wszystkie klatki sceny, referencje pomieszczenia i wszystkie postacie (ECHO-362). Szczegóły: skill `zero-budowanie-scenariuszy` §4a.

## Dogrywanie z kontynuacji (ECHO-388, obowiązek)
- Scena i widok bez zmian: klip kontynuacyjny zaczyna się OSTATNIĄ DOBRĄ klatką poprzedniego ujęcia jako PIERWSZĄ klatką generacji (bez przetwarzania, z SHA); referencje tylko uzupełniają. Generowanie z samych referencji/opisu tylko przy zmianie sceny lub widoku, z uzasadnieniem w raporcie. Wada tej klatki idzie do raportu i właściciela, bez cichej podmiany. Evaluator/FC: SHA pierwszej klatki = SHA ostatniej klatki poprzedniego ujęcia lub opisany wyjątek.
