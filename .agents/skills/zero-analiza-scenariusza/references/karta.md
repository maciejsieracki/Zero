# Karta robocza do skopiowania dla każdego ujęcia

| Pole | Obowiązkowa zawartość |
|---|---|
| Identyfikacja | Odcinek, scena, blok, ID, wersja, wiersze scenariusza, decyzje, autor i źródła |
| Sens | Informacja dla widza, intencja i podtekst, impuls, reakcja, zmiana stanu, przejście dalej |
| Kadr | Lokalizacja i ściana, strona osi, plan, wysokość i ruch kamery, ostrość, światło, kolor, kierunek wzroku, pierwsza i ostatnia kompozycja |
| Wejścia | ID plików i skróty, rola i kolejność referencji, akceptacja START oraz END, maski i obszary chronione |
| Ciągłość | Osoby i przedmioty przed → działanie → po. Liczba, skala, ręka, kontakt, zasłonięcie, droga stóp, odbicia, drzwi i stan tła po zmianie kąta |
| Czas | FPS i rozdzielczość, sekundy źródła, IN włącznie i OUT wyłącznie, wejście i koniec na osi, zapas, typ cięcia i klatki sąsiednie |
| Gra | Dla każdego przedziału od–do opisz ruch, kierunek, tempo, gest, emocję, reakcję słuchacza, usta i stan końcowy |
| Głos | ID, plik, tekst, język, wymowa, wykonawca, emocja, lokalne i globalne okna mowy, pauzy, celowa cisza |
| Dźwięk | Efekt, moment kontaktu i wybrzmienie, źródło, natężenie, tło, motyw, przejście muzyczne i zakazane dźwięki |
| Generowanie | Model, tryb, wymiary, czas, polecenie i zakazy dosłownie, parametry, budżet, licznik, źródła, identyfikator zadania |
| Odbiór | Wada, czas, klatki dowodowe, naprawa, test powtórny, operator, ocena niezależna, kontrola końcowa, wersja wysłana i odczytana |

CSV UTF-8 z przecinkiem, kropka dziesiętna, czas w sekundach. Minimalny nagłówek i przykładowa oś dla 24 fps.

```csv
id,klip,in,out,start,koniec,kwestia,postac,tekst,usta_od,usta_do,mowa_od,mowa_do
A,4,0,2,0,2,,,,,,,
B,5,0.5,3.5,2,5,D01,Aga,Co?,1,1.42,2.5,2.92
```

## Warunki przejścia do produkcji ZERO

1. BG-01. Decyzje blokujące mają rozstrzygnięcie i ID. Nie wprowadzaj założeń jako decyzji.
2. BG-02. Tekst i akcja zgodne z kartą oraz zmierzonym głosem. Przypnij SHA nagrania i tabelę okien. Wykryj gesty poza IN/OUT.
3. BG-03. Sprawdź każdy odnośnik referencji, odpowiedź 200, zawartość, prawidłowy obraz i SHA. Wskaźnik LFS nie wystarcza.
4. BG-04. Do pakietu wykonawczego wchodzą tylko gotowe ujęcia. Otwarte kwestie pozostają w analizie.
5. BG-05. Każdy zależny element dziedziczy ograniczenia źródeł. Sprawdź macierz w obu kierunkach, brak cykli i duplikatów.
6. BG-06. Osobny Ewaluator i osobny Final Control kontrolują dokładnie te same pliki. Najpierw własny ogląd, potem raport. Przed wideo pokaż właścicielowi plansze miejsc, postaci i klatek zgodnie z bieżącymi decyzjami.
7. BG-07. Każdą istotną wadę poprzedniej sceny zamień na test i wskaż ujęcia narażone na powtórkę.
8. BG-08. Wymagaj generatora specyfikacji, JSON dla całej osi, skryptu montażu z testem bez wysyłania zadań, kosztorysu oraz kontroli, że bez jawnego uruchomienia nie powstanie opłata. Liczba ujęć zgodna z kartą, długość po cięciach w granicy jednej klatki. Koszt licz według długości zamawianych, modelu, rozdzielczości i liczby prób.

## Kontrola po realizacji

- Zdekoduj całość, sprawdź liczbę i kolejność klatek, PTS, czas ścieżek, kolory, ekspozycję, ostrość i czarne klatki. MediaKit lub narzędzia lokalne stosuj diagnostycznie. Wykryj zacięcia i powtórzenia z wyłączonymi naprawami. Oceń próbki co najwyżej co 0,8 s, oba brzegi każdego cięcia oraz wszystkie klatki gestów i alertów. Porównaj liczebność, dłonie, odbicia, geometrię, napisy i kierunek światła. Brak alertu nie jest odbiorem.
- Obejrzyj film z dźwiękiem 1×, obraz bez dźwięku i odsłuchaj osobne warstwy oraz miks. Porównaj usta co 0,1 s i klatka po klatce na granicach. Zmierz początek, środek, pauzy i koniec. Zweryfikuj szczyty efektów względem kontaktu, barwę głosu i głośność po kodowaniu.
- Przy rozjeździe przesuń najpierw głos o różnicę środków okien, o ile nie uszkodzi to dialogu. Potem cięcie, korekta ust lokalnie, krótki Lip Sync, ostatecznie dogrywka. Zachowaj ostatnią dobrą klatkę przed i pierwszą po wstawce jako granice. Usuń duble brzegowe. Nie interpoluj przez cięcie. Efekty płatne wymagają zakresu i limitu.
- Przy poprawce sprawdź różnicę poza maską przed kompresją, oba styki i pełny eksport. Zachowaj oryginały, metadane i liczniki. Publikuj wersjami, sprawdź binarny odczyt oraz SHA-256. Oddziel przyjęcie przez autora od wyników kontroli.
