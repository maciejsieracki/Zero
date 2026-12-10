# EVAL PORZADKI-sc7-sc8-02 — rundy 1–3 (Evaluator, niezależny)

Zakres oceny: commity Operatora 420f265 (r1), 0b00ea6 (r2), 556099f (r3) względem zlecenia `autobot/zlecenia/PORZADKI-sc7-sc8-02.md` (17309b6) i not w `autobot/DECYZJE.md` (17309b6, 22baea7, 1300876). Wszystko sprawdziłem sam od zera. Raport Operatora przeczytałem dopiero na końcu.

**WERDYKT: PASS-WITH-NOTES.** Cel zlecenia (GOAL) i pozycje 2–3 są spełnione w granicach allowlisty. Jest jedna istotna uwaga, która nie należy do allowlisty: N1, czyli rejestr K-005.

## 1. Kanon — obraz `M09_UW_LABORATORIUM_TABLICA_widok_S.jpg` (2560×1440, obejrzany narzędziem Read)
- Okna z nocnym miastem są po LEWEJ stronie kadru. To ściana wschodnia, więc kamera patrzy na S i wschód wypada po lewej. Blaty są po prawej (zachód). Zgadza się z kartą.
- Ściana tylna (S) zajmuje x ≈ 1020–2050, jej środek ≈ 1535. Drzwi zajmują x ≈ 1150–1415, ich środek ≈ 1280, czyli ok. 250 px na lewo od środka ściany. **Drzwi są na wschód od środka.** Kanon z noty 17309b6 jest potwierdzony.
- Klamka jest po prawej stronie skrzydła, zawiasy po lewej. Zgadza się z kartą (w. 164).
- Na prawej (zachodniej) ścianie obrazu wisi tablica, która nie obowiązuje (karta sek. 5). Załącznik w paczce ma to zastrzeżenie.

## 2. Karta P2 (r1)
- W. 163: „nieco na zachód” → „nieco na wschód od środka (`widok_S`)”, ze śladem. Zmieniło się tylko słowo strony. Diff karty to 1 wiersz.
- Pozostałe opisy oceniłem ręcznie, z uwzględnieniem kierunku kamery:
  - w. 166 i 537: od krzesła Very (wschodniego) prosto na S do drzwi. Zgodne.
  - w. 171 i 173 (K1 patrzy na SW, K2 na SE) oraz w. 176 i 345 (K4 patrzy na S: z lewej okna, z prawej blat): strona drzwi nie jest podana. Zgodne.
  - w. 395–396 (UJ8-17, K1) i w. 408 (UJ8-18, K2): drzwi „w głębi na środku”. Przy ujęciu z rogu to przybliżenie, nie strona. Nie są sprzeczne.
- Brief sc7/sc8 (w. 121–125 i prompty laboratorium w. 268–706): podaje „door in the wall opposite the blackboard”, a w K4 „behind them” (za obojgiem) i „in the centre” (K2). Żaden opis nie podaje strony, więc nie ma sprzeczności. Brief słusznie nie był zmieniany.

## 3. Paczka 01 §3.3 (UJ8-11, K4)
- Drzwi stoją po LEWEJ:
  - (b) podaje x 400–820 z 1920, klamkę na x 760, y 510;
  - za Markiem (x 960–1920) jest gładka ściana;
  - prompt mówi „THE DOOR in the LEFT half … behind Vera”;
  - negatyw zawiera „door behind the man, door on the right side of the frame, door frame on the right half”;
  - checklista (g) sprawdza lewą połowę i brak drzwi czy futryny po prawej.
  Żaden element nie dopuszcza prawych drzwi. Plik z paczki 01 jest opisany jako „NOT a base; its door at frame-right is wrong”.
- Przejście na pełną regenerację jest uzasadnione. Przeniesienie drzwi na drugą połowę kadru oznacza przemalowanie tła wzdłuż obu głów i całej prawej połowy, czyli tam, gdzie maski zostawiały szwy (§0.4, B-234). Zdanie EDIT SCOPE usunięto zgodnie z §0 (w. 117). M1 i M2 przeniesiono do śladu.
- Poza zakresem nic się nie zmieniło. E2 (usta Very) jest nietknięte, a jego treść została w (b), w prompcie i w checkliście. Bez zmian zostały też opisy postaci, styl, światło, reguły oraz wyjście (h) `_v2`, RUN 2/5.
- Wymiary sprawdziłem na klatce z paczki 01 przeskalowanej do 1920×1080:
  - stara odległość od góry skrzydła do klamki to 390 px × 1,148 ≈ 448 px. Przy stosunku 0,9 (UJ8-12: 260/300) daje to szerokość ≈ 403 px, a paczka podaje ≈ 410 px (± 35). Spójne;
  - wysokość 2 m przy klamce na y 510 daje górę skrzydła przy y ≈ 60, czyli w kadrze;
  - głowa Very zajmuje x ≈ 340–690, głowa Marka x ≈ 1170–1500. Klamka na x 760 leży w przerwie między głowami, a krawędź zawiasów na x 400 jest za głową lub ramieniem Very. Drzwi kończą się przed środkiem kadru (820 < 960). Wszystko spójne;
  - E3 podaje „855–1565 of 1672, the whole door in the right half”. To prawda, bo 855 > 836.
- Załącznik `widok_S` ma zastrzeżenie „the blackboard on the RIGHT wall of this image is NOT valid” w (f) i w §0 w. 31.

## 4. Paczka 01 poza §3.3
- `git diff 17309b6 HEAD` dla paczki pokazuje zmiany poza §3.3 tylko w w. 31, 157 i 923, wyłącznie w wierszach UJ8-11 i ze śladem r3. Inne sekcje są nietknięte.
- W. 31, 157 i 923 nie zawierają „local edit”, M1 ani prawych drzwi.
- Własny skrypt sprawdził liczbę kolumn w każdej tabeli markdown paczki: 0 rozjechanych wierszy, w tym w nowym wierszu E3.
- W. 177 (priorytet wysyłki) nie podaje metody, więc może zostać bez zmian.

## 5. Skrypty i szeroki grep zestawu
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0, rc 0.
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) 0, rc 0.
- Przeszukałem wszystkie 38 plików tekstowych zestawu (lista `--lista`) i INDEKS.txt z ZIP-a pod kątem UJ8-11 razem z door/drzwi/local edit/M1. Wynik:
  - **N1 (istotna, poza allowlistą):** `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` w. 105 i 107, wpis WIDEO-E01-K-005. Ten plik należy do zestawu, bo paczka 01 do niego linkuje. Warunek zaliczenia brzmi tam: „klamka przy x≈1490 bez zmian, krawędź zawiasowa przy x≈1210, pas x≈855–1210 gładka ściana”, czyli drzwi po PRAWEJ, za Markiem. Stan brzmi: „edycja lokalna drzwi i ust Very”. Wpis jest sprzeczny z kanonem i z nowym §3.3. Wideo albo Grafika, sprawdzając v2 według K-005, odrzuci poprawną klatkę. Nota 22baea7 twierdzi, że „za zachodem przemawiają tylko” karta i §3.3, a to nie jest prawda. Operator nie mógł tego poprawić, bo plik jest spoza allowlisty. Potrzebny jest osobny temat lub nota przed wysyłką UJ8-11.
  - `ANALIZA_gotowosci_scena7_P2.md` w. 119: „closed wooden door behind”, bez strony. Neutralne.
  - `OCENA_KLATEK…P01_a_r1.md` i FC P01: zapisy historyczne. Nie są poleceniem.

## 6. Diff, allowlista, kolejność not
- Operator zmienił tylko trzy pliki: kartę P2 (420f265), paczkę 01 (0b00ea6, 556099f) i raport (wszystkie trzy commity). Mieści się to w allowliście razem z poszerzeniem z not. Brief, obrazy i DECYZJE nie były zmieniane przez Operatora. PRZEKAZANIE.md zmienił orkiestrator w e2bee62, poza tematem.
- Kolejność not:
  - 22baea7 (13:13:48) powstał PRZED 0b00ea6 (13:15:33);
  - 1300876 (13:15:52) powstał PRZED 556099f (13:16:30).
  Kolejność topologiczna w `git log` też się zgadza.
- W dodanych liniach nie ma wieku dziecka podanego liczbą. Wiek dorosłych („about 35”, „about 41”) był już wcześniej w prompcie. Nie ma sekretów, tokenów ani kluczy.

## 7. Raport Operatora (czytany na końcu)
- Pomiary w raporcie zgadzają się z moimi: drzwi x ≈ 1135–1415 wobec środka ściany ≈ 1530. Opis zmian r1–r3 jest rzetelny.
- Raport pomija N1 (REJESTR K-005). Przeszukanie w r3 objęło tylko paczkę, a nie cały zestaw.

## Uwagi
- **N1** (do orkiestratora, przed wysyłką UJ8-11): wpis WIDEO-E01-K-005 w `REJESTR_UWAG_WIDEO_DO_KLATEK.md` ma warunek zaliczenia z drzwiami po prawej i metodę „edycja lokalna”. Trzeba go zaktualizować do §3.3 (drzwi po lewej, pełna regeneracja).
- **N2** (drobna): w (b) krawędź zawiasów ma x ≈ 400, tuż przy ościeżu okna (≈ 300–380 w paczce 01). W `widok_S` drzwi stoją dalej od narożnika. W ciasnej dwójce jest to akceptowalne, ale wykonawca nie powinien wciskać futryny w okno.

---

# Runda 4 (zakres z noty DECYZJE 62e8e2d; commit Operatora 7045501)

**WERDYKT r4: PASS.** Nota 62e8e2d (13:22:15) powstała PRZED commitem 7045501 (13:23:43). Przed pracą ani przed commitem nie było MERGE_HEAD.

## 1. Wpis K-005 (`REJESTR_UWAG_WIDEO_DO_KLATEK.md` w. 104–107)
- Warunek zaliczenia odpowiada checkliście §3.3 (g) w każdym punkcie:
  - drzwi w LEWEJ połowie kadru: zawiasy x≈450, krawędź klamki x≈860, klamka x≈800, y≈510, między głowami;
  - pas ściany ≥≈60 px od okna;
  - skrzydło 410 px ± 35, stosunek ≈0,9;
  - za Markiem gładka ściana;
  - usta Very neutralne;
  - nowa generacja, eksport 1920×1080.
- Stan wpisu to „pełna regeneracja” zamiast „edycja lokalna”. Dodano `widok_S` z zastrzeżeniem o tablicy. Przy każdej zmianie jest ślad „było → jest”.
- Historia jest nietknięta. Wiersze „Klatka”, „Klip”, „Co widać”, „Priorytet” i „Wynik Grafiki/FC = ODRZUCONA” są bez zmian. Diff obejmuje tylko w. 104, 105 i 107.

## 2. Przesunięcie N2 o +50 px
- Zmierzyłem jasność klatki z paczki 01 przeskalowanej do 1920×1080 w wierszu y 150. Ościeże okna kończy się przy x≈375–380, a od x≈380 zaczyna się ściana.
- Przy starej wartości x 400 zostawało ok. 20 px ściany, czyli mniej niż tolerancja ±35. Groziła kolizja futryny z oknem, więc zmiana była uzasadniona.
- Nowa wartość x 450 daje ok. 70 px ściany, co spełnia warunek ≥60.
- Wartości są spójne w §3.3 (b), (d) i (g) oraz w K-005: 450, 860, 800/510, ≥60 px.
- Szerokość 860−450 = 410 px się nie zmieniła. Odległość klamki od krawędzi to 60 px, jak przed zmianą.
- Drzwi kończą się na 860, czyli przed środkiem kadru (960).
- Klamka na x 800 leży między głowami. Głowa Very kończy się przy x≈690, głowa Marka zaczyna przy x≈1170.
- W §3.3 nie zostały stare współrzędne 400, 820 ani 760 poza śladami.

## 3. Szeroki grep w `media/grafika_brief/` i `docs/produkcja/`
Szukałem UJ8-11 razem z: door, drzwi, local, lokaln, M1, 1490, 1210, 855, prawej, right. Żaden plik z instrukcjami ani kryteriami nie utrzymuje dla UJ8-11 prawych drzwi ani edycji lokalnej. Zostały tylko:
- ślady „was/było”;
- zapisy historyczne w OCENA/FC P01;
- neutralne „closed wooden door behind” w ANALIZA_gotowosci_scena7_P2.
Trafienia 1490 i 1210 poza śladami dotyczą szafek w UJ8-12 i sceny 6, a nie drzwi.

## 4. Skrypty i zakres
- Macierz: DIFF RAZEM = 0. Skan zestawu: polecenie (błąd) 0.
- Commit 7045501 zmienia tylko 3 pliki: paczkę 01 §3.3 (N2), wpis K-005 w REJESTR_UWAG i raport. Mieści się to w zakresie noty 62e8e2d.

Otwarte uwagi z r1–r3: N1 jest zamknięta, N2 też jest zamknięta.

---

# Runda 5 (FC ODRZUCONA b5b9a8a, W1 i W2; nota 16a46ab; commit Operatora 899da76)

**WERDYKT r5: PASS.** Nota 16a46ab (13:27:25) powstała PRZED commitem 899da76 (13:28:08). MERGE_HEAD nie było.

**Samokrytyka.** W r1–r4 sprawdziłem treść promptów, ale nie sprawdziłem śladu „było” przy zastąpionym tekście promptu (W1). Nie oceniłem też zakresu wiersza §6 w. 923 względem noty 1300876 (W2). Zarzuty FC są słuszne. W2 rozstrzygnęła nota 16a46ab: zatwierdzenie po fakcie z adnotacją odchylenia.

## 1. Ślady pod (d) i (e) (sprawdzone skryptem: difflib i porównanie podciągów)
- Oba ślady r5 leżą poza blokami ```text```. Wewnątrz bloków promptów nie ma żadnego znacznika PORZADKI.
- Ślad r2 pod (d) cytuje dosłownie trzy fragmenty. Każdy z nich jest podciągiem promptu z 17309b6 i nie występuje w obecnym prompcie:
  - (1) zdanie EDIT SCOPE;
  - (2) „looking into the room … the window at the LEFT side of the frame.”;
  - (3) pełny opis „THE DOOR behind Marek …” z x 1490, x 1210 i pasem 855–1210.
- Każde zdanie promptu z 17309b6, którego nie ma w wersji r2, ma pokrycie w śladzie: 8 z 8 segmentów.
- Ślad pod (e) też się zgadza. Negatyw r2 to dokładnie negatyw z 17309b6 z frazą „door behind the man, door on the right side of the frame, door frame on the right half, ” wstawioną po „second door, ”. Ślad „added … (after „second door,”)” podaje to dosłownie.

## 2. Bloki promptów bez zmian
- Bloki (d) i (e) w 899da76 są identyczne znak po znaku z wersją z 208662d.
- Commit 899da76 to same dopisy: paczka +4/−0, raport +17/−0. Reszta zakresu 208662d..899da76 to pliki orkiestratora i FC.

## 3. Ślad „było” przy KAŻDYM zastąpionym tekście promptu w §3.3 (r2–r4)
- **r2, (d):** pokryte w całości śladem r5 (pkt 1). Wstawki nowej treści, takie jak opis drzwi po lewej czy zdanie o framing guide, nie wymagają śladu „was”.
- **r2, (e):** dopis oznaczony jako „added”.
- **r4, (d):** skrypt potwierdził, że prompt r4 to prompt r2 z trzema zmienionymi liczbami (400→450, 820→860, 760→800) i jedną wstawką („with a clear strip of plain wall …”). Ślad r4 ma formę z wielokropkami. Wszystkie jego człony są podciągami promptu r2, a wielokropki pomijają wyłącznie tekst niezmieniony. Zapis „no wall strip named” opisuje wstawkę. To jest wystarczające.
- **Proza §3.3:** TRUE, (b), (c), (f) oraz (g) mają ślady r2 i r4. Wiersz E3 ma znacznik „added”.

## 4. Skrypty
- Macierz: DIFF RAZEM = 0. Skan zestawu: polecenie (błąd) 0.
