---
name: zero-weryfikacja
description: "Weryfikuj klatki ilustracji ZERO, makiety, prewizualizacje, nagrania, audio i eksporty wszystkich odcinków: porównaj brief, referencje postaci, scenografię i kamery, sprawdź różnice pikselowe w chronionej strefie, wydaj werdykt i przygotuj kontrolę kompletnej sceny w AutoBot. Użyj także przy ocenie gotowości klatki lub maski i przekazaniach AutoBot."
---

# ZERO: weryfikacja klatek

1. Przed przydziałem użyj §2A checklisty i aktualnego briefu. Potwierdź dokładne referencje, zgody i nazwane punkty ciągłości. Korekty wcześniej sprawdzonych klatek mają pierwszeństwo, ale ich blokada zatrzymuje tylko dany slot i jego zależności. Na wolny tor wybierz najwyższą naprawdę gotową pozycję; nie dubluj trwających lub nierozstrzygniętych prób. Zapisz WAIT/HELD/DECISION_REQUIRED z dowodem, właścicielem i następnym krokiem.
2. Przeczytaj właściwy blok aktualnego briefu oraz [kanoniczną checklistę ZERO](references/weryfikacja-e01.md). Zweryfikuj wersje repozytorium i aktualne decyzje dla ujęcia; zapisany egzemplarz checklisty nie uchyla nowszej decyzji. Przypnij ID, START/END, SHA obrazu, wymiary, dokładne użyte referencje, ujęcie/kamerę, zatwierdzone tło i obszar dozwolonej zmiany. Jeżeli kluczowego wejścia nie ma, zwróć WAIT z konkretnym brakiem, nie zgaduj.
3. Oceniaj od zera jako niezależny Ewaluator, nie jako autor. Sprawdź najpierw styl, liczbę i wiek postaci, zgodność twarzy/ubioru z ich własnymi referencjami, ręce i usta, obiekty, drzwi/okna, oś kamery, tło i ciągłość sąsiednich klatek. Materiał stylu jest wzorcem stylu, nie wyglądu postaci. Sprawdź czytelność akcji, 16:9, brak niezatwierdzonego tekstu, logo i ukłonów. Ustawienie kamery i geografia to wymagania mierzalne, nie ocena wrażenia.
4. Przy korekcie ograniczonej maską porównaj ten sam zatwierdzony raster, wymiary, kadr i przestrzeń pikselową. Wskaż ROI, liczbę zmienionych pikseli poza maską, czy zmieniły się chronione elementy, i czy krawędzie, prześwity i zasłonięcia zachowano. Odczyt pikseli, szkic wektorów albo nakładka kontrolna to nie pełna maska i nie zmieniona klatka. Nie orzekaj zgodności lub różnicy poza maską, jeżeli nie istnieje rzeczywisty wynik do porównania.
5. Wydaj PASS / PASS-WITH-NOTES / FAIL dla dokładnej wersji albo WAIT, jeśli brak dowodu. Do każdego FAIL dołącz konkretny wycinek/pomiar, regułę, źródło i dopuszczalny kierunek poprawy. Przekaż wynik przez AutoBot od razu; ten sam Operator poprawia potwierdzony błąd, niezależny Ewaluator ocenia nowy obraz, a osobny Final Control odbiera dokładnie tę samą wersję po czystej ocenie. Wstępny PASS nie jest akceptacją. Brak pliku, wynik częściowy albo wynik bez zmiany bajtów nie podnosi licznika. Rola oceniająca nie uruchamia operatorów samodzielnie: przekazuje werdykt orkiestratorowi od razu; osobny Final Control otrzymuje te same bajty tylko po CLEAR. Oceniaj faktycznie dostarczony obraz — nie naliczaj awarii, braku pliku lub szkicu jako rundy. Po pięciu nieudanych ocenionych poprawkach zatrzymaj dalszą pracę nad tą wersją i przedstaw poprzednie oraz ostatnie błędy do decyzji, chyba że właściciel dał konkretną zgodę na następny obieg.
6. Oddziel sceny. Nie cofaj zatwierdzonych ujęć dla wygody i nie obchodź wstrzymań z briefu. Po komplecie aktywnych klatek danej sceny sprawdź exact PNG + raporty oraz odrębny rzut pomieszczeń z kamerami każdego START/END, źródłami, legendą i niewiadomymi. Nie zmieniaj bramki publikacji; osobne przekazanie części wymaga osobnej zgody. Formalnie wstrzymane ujęcia opisuj osobno. Trzymaj odrębnie własny wynik kontroli, kontrolę Wideo i ostateczną akceptację.

## Obowiązkowa kontrola ciągłości po scenach 7–10

- [ ] Przed nagraniem opisz oczekiwane stany i wyjątki. Po montażu rozlicz każdy test R01–R16 na rzeczywistym eksporcie. Dołącz pomiar stałych punktów, sprawdzenie prostych linii, zgodności dialogu i gestów, pauz oraz ostatnich sylab. Brak dowodu oznacza WAIT. Zobacz [przykłady, procedurę i narzędzie pomiarowe](../../../docs/produkcja/wideo/REGRESJE_SC07_SC10.md).

## ZERO · Kontrola po montażu odcinków 1–2

Utwórz trzy osobne wyniki dla zdjęcia, ruchu i audio. Porównaj kadr wejściowy, fazę kontaktu, kadr wyjściowy i oba sąsiednie cięcia. Wykryj ruch tła względem kilku stałych punktów, potem ruch obiektu względem tła. Sprawdź pulsowanie konturów i zmiany w obszarach chronionych. Na błędnym ujęciu ustal zakres wadliwych klatek.

Zapisz dla każdej kwestii postać, ID głosu, język, początek i koniec mowy i artykulacji oraz obie różnice w klatkach. Odsłuchaj kwestie w kontekście. Zweryfikuj myśli bez ruchu ust, głosy w tle i języki chronione. Sprawdź ponownie gotowy plik, kolejność i sumę klatek, PTS, dekodowanie do końca, LUFS, dBTP oraz SHA. Pomiar techniczny nie zastępuje oceny gestu, głosu ani mimiki.

Stosuj [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md) oraz [mapę wersji](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md). Przy każdym błędzie zapisz ID ujęcia, wersję, objaw, pomiar, poprawkę, dowód po poprawce i wynik ponownego testu. Bez dowodu pozostaw WAIT. Akceptację właściciela odnotuj osobno. [Arkusz odcinka 3](../../../docs/produkcja/ODCINEK_03/KONTROLA_UJEC.tsv) służy jako wzór.


## ZERO • Obowiązkowa kontrola produkcji P1–P5

Scenę 12 (M15, salon Marty), w tym jej korekty i dogrywki, kończymy dotychczasową metodą. Zachowaj rzut, zatwierdzone referencje, kontrolę ciągłości, niezależną ocenę i Final Control. Nie wymagaj makiety 3D ani animowanej prewizualizacji. Ich brak w tej scenie nie powoduje WAIT ani FAIL.

[Standard P1–P5](../../../docs/produkcja/ZERO_P1_P5.md) i [karta ujęcia](../../../docs/produkcja/KARTA_P1_P5.md) obowiązują od kolejnego bloku po scenie 12. Weryfikuj makietę i referencje, próbę z docelową mową, maskę oraz klasyfikację usterki. Porównaj eksport i próbę klatka w klatkę. Przy braku dowodu wpisz WAIT.
