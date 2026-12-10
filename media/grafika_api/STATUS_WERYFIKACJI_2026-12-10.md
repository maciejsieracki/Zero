# Status weryfikacji klatek E01 sc. 7–8 — lista poprawek (2026-12-10)

**Dla kogo:** dla wykonawcy poprawek, czyli drugiej sesji właściciela, i dla orkiestratora.
**Kto weryfikuje:** sesja graficzna, według zasad AutoBot i ZERO: osobny Evaluator, potem osobny Final Control (FC). Ocena dotyczy obrazu.
**Źródło werdyktu:** plik `FC.md` we wskazanym katalogu `media/grafika_api/…`. Bloki FIX w tych plikach są wiążące. Poniżej jest ich streszczenie.
**Licznik:** liczą się tylko przebiegi ocenione, próby wewnętrzne wykonawcy się nie liczą. Limit to 5 przebiegów na klatkę. Po piątym nieudanym przebiegu: STOP i raport do orkiestratora.

## Zasady wspólne dla każdej poprawki
1. **Paczka (DECYZJE 695da97):** plik natywny z generatora, maski i łaty (jeśli były), prompt i negatyw dosłownie, parametry (model, seed, ustawienia), skala eksportu, SHA-256 każdego pliku. Brak któregokolwiek elementu daje WAIT procesowy, a klatka nie idzie dalej.
2. **Skala eksportu:** ≤ ×1,5 (581464d). Liczona jako bok eksportu / bok użytego wycinka natywnego. Zalecany jest eksport z całego kadru natywnego (np. 1672×941 → 1920×1080 = ×1,148, Lanczos).
3. **Retusz maską:** maska obejmuje cały ślad z marginesem i ma kształt konturu, nie prostokąta. Nie zostawiać pasa starego tła przy konturze. Po retuszu sprawdzić powiększenie ×3–×4 krawędzi maski (B-234, B-190, B-236).
4. **Metoda:** jeśli paczka poprawek każe zrobić pełną regenerację bez masek (np. §3.3(c) „No masks”), nie wolno łatać wcześniejszego przebiegu.
5. **Usta:** mierzy się szerokość od kącika do kącika. Próg to ok. 40 px, a w ujęciach dwuosobowych z „usta małe” ok. 29 px (48eb079). Na klatce START poza oknem mowy usta mają być zamknięte.
6. **Mała Aga:** „young child”, nigdy liczba lat. Bez kokard i spinek. Proporcje jak na wzorcu B (`AGA_P2_mala_sylwetka.png`, ok. 4 głowy wzrostu).

---

## Układ współrzędnych (ważne)
Wszystkie współrzędne x/y w tym pliku i w blokach FIX plików FC dotyczą **eksportu HD 1920×1080**, chyba że wprost napisano „natywne”. Przy pracy na pliku natywnym 1672×941 przelicz: x_nat = x_HD × 1672/1920 (≈0,8708), y_nat = y_HD × 941/1080 (≈0,8713).

## A. Przyjęte, gotowe
| Klatka | Wersja | Źródło |
|---|---|---|
| UJ8-25 START | v2 | `2026-12-10_weryfikacja_D2_eksporty/FC.md`. Przyjęta przez orkiestratora. Mała Aga zgodna z wzorcami A–D |
| Eksporty HD UJ8-22, UJ8-26, UJ8-30 | ab355d7 | FC GRAF-API-012: CLEAR, manifest kompletny. Eksport UJ8-10 v2: **CLEAR (FC GRAF-API-014 r3)**. PNG z f2aa429/171aca7, SHA eed8e95e…b474, metadane poprawione |
| UJ9-15 START | v2 (przebieg 2/5) | FC GRAF-API-012: CLEAR. Krawędź tła usunięta, eksport z pełnego kadru ×1,148. Uwaga formalna: skala tylko w `.md`, w manifeście jej brak |

## B. Obraz dobry, brakuje tylko danych w paczce (WAIT procesowy)
| Klatka | Co dostarczyć | Źródło |
|---|---|---|
| UJ8-14 START (P02) | Plik natywny i maski. Obraz OK: krzesła zgodne z f1a8ded, drzwi po wschodniej stronie (17309b6) | `2026-12-10_weryfikacja_P02/FC_P02_r2_UJ8-14.md` |

---

## C. Do poprawki: klatki, nad którymi pracuje druga sesja

### UJ8-12 START: v3 = przebieg 3/5, następny 4/5
- **Co jest OK:** Vera, drzwi, tablica, kreda, lampa, kartki, kadr. Kremowy fragment szafki przy Verze usunięty. Paczka kompletna poza parametrami. Eksport ×1,148.
- **Do poprawki (tylko to, reszta bez zmian):**
  1. Blat x 872–1705, y 610–700, także wokół podstawy lampy, kabla i kartek oraz pas pod listwą przyścienną: jeden ciągły jasny ciepłoszary blat jak w M09, z ciepłą plamą światła wokół podstawy lampy. Bez niebieskoszarego odcienia, bez pomarańczowych wysp starego blatu, bez krawędzi maski.
  2. Styk listwy i blatu x 1565–1610, y 668–680: prosta, czysta krawędź. Ten obszar musi być w masce (dziś 169 px zmian poza maskami).
  3. Ściana x 1440–1560, y 485–510 i szew przy x≈1442: wygładzić do otaczającego gradientu.
  - **KOREKTA FIX (obowiązuje zamiast punktów 1–3 powyżej):** obszary wyznaczone ponownie przez osobny FC: wielokąt blatu łącznie z przednią krawędzią (do natywnego y≈673), pomarańczowe wyspy, plama światła lampy, styk listwy na całej długości (natywnie x 1310–1487), szew ściany (natywnie y 390–452). Do tego obszary chronione: narożnik półki tablicy (stary prostokąt nachodził na niego o ok. 16 px natywnie / 18 px HD), lampa, kartki, Vera. Współrzędne w obu układach i blok FIX: `2026-12-10_weryfikacja_UJ8-12v3_UJ8-02v2/FC_FIX_UJ8-12_korekta.md`.
  - *(Historycznie, zastąpione korektą)* **Te same obszary w natywnym `start_v3_native` (1672×941):** blat x≈759–1485, y≈531–610; styk listwy i blatu x≈1363–1402, y≈582–592; ściana x≈1254–1358, y≈423–444, szew x≈1256. Przeliczenie sprawdzone przez sesję graficzną (zgłoszenie: EVAL_PORZADKI_sc7_sc8_05_r4, 3aefdca).
  - **Status:** UJ8-12 jest wstrzymana przez orkiestratora do poprawy paczki 01 (PORZADKI-05 r5).
- **Nie ruszać:** Very, lampy, kartek, drzwi, tablicy, kadru. Nie skalować ponownie bazy.
- **Wejście:** `E01_SC07_UJ8-12_start_v3_native.png` + `M09_UW_LABORATORIUM_TABLICA_glowny.jpg`.
- **Paczka:** maski każdego zmienionego obszaru (łącznie względem P01), parametry liczbowe albo skrypt, SHA-256.
- **Źródło:** `2026-12-10_weryfikacja_UJ8-12v3_UJ8-02v2/FC.md` §6.

### UJ8-02 START: v2 = przebieg 2/5, następny 3/5
- **Co jest OK:** krzesła stoją już za Verą, nie między nią a tablicą. Tablica w stanie A. Dłonie OK, usta zamknięte. Paczka kompletna, skala ×1,148.
- **Do poprawki:**
  1. Vera po LEWEJ kadru w zasięgu ręki od tablicy: ok. 0,5 m od jej powierzchni (dziś ok. 1,0–1,1 m), naprzeciw przerwy między dwoma środkowymi prostokątami, tak żeby ręką z kredą dosięgła tablicy. Krzesła zostają za nią.
  2. Geografia kamery K1: kamera stoi w narożniku przy oknie, na PRAWYM końcu tablicy, i patrzy UKOŚNIE w głąb sali (dwa punkty zbiegu). Długi blat z szufladami biegnie wzdłuż dalszej ściany, która w dalekim narożniku styka się ze ścianą tablicy. Jedyne drewniane drzwi, zamknięte, są w ścianie po LEWEJ kadru, naprzeciw tablicy, bliżej kamery niż środek tej ściany; klamka po prawej, zawiasy po lewej. Dziś drzwi i blat są zamienione ścianami.
- **Nie robić:** drzwi na ścianie stykającej się z tablicą; blatu naprzeciw tablicy; drugich drzwi.
- **Wzór układu ścian:** UJ8-12 v3, który ten układ pokazuje poprawnie.
- **Źródło:** tamże, §6.

### UJ8-11 START: v2 = przebieg 2/5, następny 3/5
- **Co jest OK:** drzwi po LEWEJ (zgodnie z 17309b6). Usta neutralne, ok. 41 px. SHA zgodne, skala ×1,148.
- **Do poprawki:**
  1. **Pełna regeneracja** dokładnie według paczki 01 §3.3 (d)(e)(f), **bez maski i bez łatania** wcześniejszego przebiegu. Neutralne, poziome usta Very mają powstać w samej generacji. Dziś pod łatą ust widać resztki starej wargi (x≈587, y≈433 oraz x≈575, y≈438).
  2. Drzwi: futryna od strony zawiasów x≈450, futryna od strony klamki x≈860, klamka x≈800 na wysokości y≈510. Dziś ≈470 / ≈935 / ≈850 przy y≈473, czyli ok. 45 px za bardzo w prawo, a klamka za wysoko. Szerokość skrzydła ≈410 px (±35).
  3. Wszystko, co w v2 jest TRUE, zostaje.
- **Paczka:** plik natywny, prompt i negatyw dosłownie, model/seed/ustawienia przebiegu, który dał tę klatkę, skala, SHA-256. Dziś brak promptu, negatywu i parametrów.
- **Źródło:** `2026-12-10_weryfikacja_UJ8-11v2_UJ9-01v2/FC.md` §6.

### UJ9-01 START: v2 = przebieg 2/5, następny 3/5
- **Co jest OK:** zarzuty FC_P02 usunięte. Na pierwszym planie operator z papierami po lewej i operator w bieli po prawej, jak w kanonie `UJ7-01_start_v5`. Biurka po lewej stronie przejścia zajęte. Roślina na niskiej szafce. Telefon zgodny z ECHO-224. Skala ×1,148.
- **Do poprawki:**
  1. Czarny długopis przenieść z LEWEJ ręki Marty do PRAWEJ (karta UJ9-01, blok 30, V-22). Prawe przedramię wychodzi zza tułowia, długopis nad kartką. Lewa ręka na krawędzi biurka albo na klawiaturze. Maska obejmuje całe ramię aż do barku.
  2. Blat x≈1095–1140, y≈720–745: usunąć przewód kończący się w powietrzu i ciemną smugę po usuniętym telefonie. Blat czysty; kabel schowany za podstawą monitora albo żadnego. Maska obejmuje cały ślad z cieniem.
  3. Słuchawki, smartfon i mysz Marty (brief w. 138) mają być widoczne albo ich brak wyjaśniony w raporcie.
- **Paczka:** parametry R8/R9 (model, seed, ustawienia). Dziś ich brak.
- **Źródło:** tamże, §6.

### UJ8-04 START: v2 = przebieg 2/5, następny 3/5
- **Co jest OK:** SHA, skala ×1,148, 0 zmian poza maską, usta zamknięte (≈92 px).
- **Do poprawki:**
  1. Widoczne ślady maski: jasna obwódka po starym filarze przy lewym barku, pionowe smugi, „duch” starego słupka w lewym oknie, resztki ramy przy prawym barku, ściana w szczelinie kępki włosów. Do wyboru: pełna regeneracja bloku 4 albo nowa maska dokładnie do konturu, **bez pasa 4–6 px starego tła**.
  2. Proporcja filar/okno w KAŻDYM oknie 0,27–0,36, mierzona natywnie przy y=20 (K-004). Dziś prawe okno ma 0,41–0,45.
- **Uwaga procesowa:** ślady wynikają z instrukcji paczki 01 §3.2(c), która każe zostawić pas starego tła przy konturze. Przekazano to orkiestratorowi do poprawki paczki.
- **Źródło:** `2026-12-10_weryfikacja_UJ8-04v2_UJ8-27r8/FC.md` §6 i EVAL_a.md.

### UJ8-27 START: r8 = przebieg 2/5, następny 3/5
- **Co jest OK:** kamera KA szeroka, kuchenka w całości po lewej, nikt blisko kamery, nikt nie patrzy w obiektyw. Paczka kompletna, skala ×1,148.
- **Do poprawki (kadr, kamera, Vera, kuchnia i światło bez zmian):**
  1. Aga jako young child dokładnie jak na wzorcu B: WIĘKSZA głowa względem ciała, cała postać ok. 4 głowy wzrostu (dziś ≈5,2, po korekcie pozy 4,8–5,0), dół swetra ok. 2,4 wysokości głowy pod czubkiem głowy. Ta sama twarz, włosy, ubranie i poza, wzrok w górę na Verę.
  2. Na okrągłym stole talerz na podkładce z widelcem, jak w M10 i UJ8-24 START v2, obok trzech kartek i kubka z ołówkami (decyzja orkiestratora Q1 = TAK; brief bloku 26 jest właśnie poprawiany w PORZADKI-sc7-sc8-03).
  3. Pod oprawą stołu (prawa strona kadru, x≈1313–1440, y≈812–822): bez śladu usuniętego krzesła. Podłoga i cień ciągłe, bez szarych drobin, bez schodkowej krawędzi, bez jasnego pasa przy prawej nodze stołu. Maska z marginesem (K-43).
- **Nie robić:** zmieniać kamery ani Very; dodawać kokardy, spinki, tekstu.
- **Wejście:** r8 + `AGA_P2_mala_sylwetka` + `AGA_P2_mala_glowny` + `M10_mirrored`.
- **Ciągłość z UJ8-24 START v2:** WAIT, dopóki UJ8-24 v2 nie zostanie przyjęta.
- **Źródło:** `2026-12-10_weryfikacja_UJ8-04v2_UJ8-27r8/FC.md` §6.

### UJ8-01 START: v3 = przebieg 3/5, następny 4/5 (+ WAIT procesowy)
- **Co jest OK:** szary pas pod kredą usunięty; górna i prawa krawędź ramy czyste.
- **Do poprawki:** na lewej krawędzi ramy tablicy (kolumna x=75, odcinki y 241–431, 548–722, 855–954) została jasna szarokremowa linia. **Pełna regeneracja klatki** według paczki 01 §3.1(c): przy widocznym szwie edycję odrzuca się i całą klatkę generuje od nowa. Druga maska na tym samym śladzie jest niedozwolona (B-234).
- **Paczka:** maski, prompt i negatyw, parametry, skala.
- **Źródło:** `2026-12-10_weryfikacja_zalegle_1434/FC.md`.

### UJ8-20 START: v2 = przebieg 2/5 — obraz OK, WAIT procesowy
- Obraz bez błędu: Marek patrzy w dół i w prawo, w górną część kartek. Zmiany tylko w obszarze głowy, eksport ×1,148.
- **Dostarczyć:** plik maski, prompt i negatyw, parametry edycji. Po uzupełnieniu przejdzie bez ponownej oceny obrazu.

### UJ8-21 START: v2 = przebieg 2/5, następny 3/5
- **Co jest OK:** eksport z pełnego kadru ×1,148. Usta zamknięte (START jest przed oknem mowy, 1,27–4,56 s).
- **Do poprawki:** Marek ma siedzieć na TYLNYM krześle przed kredensem, jak w UJ8-20 v2 i UJ8-23 v2 (karta P2 §3; B-240). Krzesło od strony przejścia puste. Ściana lodówka–przejście w proporcji jak w UJ8-23 v2 (≈0,8; teraz ≈1,5, bo ściana jest rozciągnięta). Krzesełko dziecięce na PRAWO od makaty, jak w UJ8-20/-23 (K-36). Zalecenie: usta Marka ≥ ok. 40 px szerokości (w klipie z mową).
- **Paczka:** parametry (K-52).

### UJ8-23 START: v2 = przebieg 2/5, następny 3/5
- **Co jest OK:** kadr ciaśniejszy jak w paczce (≈1,75× względem UJ8-20), usta OK, paczka kompletna, skala ×1,148.
- **Do poprawki:** Marek patrzy na kartki, które leżą z boku, w prawej części kadru na wysokości piersi. Teraz patrzy na wprost w dół, na blat (V-20/V-51, regresja względem P01). Przy okazji wyczyścić tabliczkę na lodówce (x≈422–447, y≈263–270) z kresek podobnych do znaków (uwaga B-187).

### UJ9-17 START: v2 = przebieg 2/5, następny 3/5 (+ WAIT procesowy)
- **Co jest OK:** krawędź tła usunięta (baza UJ9-15 v2), zmiany tylko w masce oczu, 0 px poza nią.
- **Do poprawki:** pod dolną krawędzią maski w obu oczach zostały piksele obrysu starej tęczówki: lewe oko y=433, x 1019–1025; prawe oko y=426, x 1126–1132. Maskę poszerzyć o 2–3 px w dół i domalować ciągłą linię dolnej powieki (B-234/B-190).
- **Paczka:** prompt i negatyw, parametry edycji, `_produkcja.md`.

### UJ8-05-06 START: v2 = przebieg 2/5, następny 3/5
- **Co jest OK:** Vera i Marek, twarze, ubrania, pozy, kreda w prawych rękach, zamknięte usta (START jest przed oknem mowy), tablica w stanie B (WAIT do przyjęcia UJ8-01), paczka kompletna, skala ×1,148.
- **Do poprawki:**
  1. Układ sali z kamery K1 jak przy UJ8-02: długi blat z szufladami, lampą i kartkami na dalszej ścianie, która w dalekim narożniku styka się ze ścianą tablicy. Jedyne drzwi (klamka po prawej, zawiasy po lewej) w ścianie po LEWEJ kadru, równoległej do tablicy, bliżej kamery niż jej środek. Teraz drzwi i blat są zamienione ścianami (B-228).
  2. Dwa puste krzesła ok. 1,5 m przed tablicą, siedzeniami do niej, za postaciami (teraz ok. 3 m).
- **Nie robić:** nie kopiować układu z UJ8-02 v2. **Nie dołączać żadnej klatki z FAIL/BLOCK jako wzoru.** Wejście: v2 (tylko postacie i tablica) + M09.
- **Źródło:** `2026-12-10_weryfikacja_UJ8-05-06v2/FC.md` §5.

---

## D. Do poprawki: pozostałe klatki paczki 02 (FC_P02, jeszcze bez nowej wersji)

UJ8-10: eksport v2 trafił do repo uszkodzony. Patrz sekcja A i KOMUNIKACJA (ponowny push i kontrola SHA).

Źródło wszystkich pozycji: `2026-12-10_weryfikacja_P02/FC_P02.md`, tabela. Wspólny układ laboratorium według kamery K1 opisano wyżej przy UJ8-02.

| Klatka | Przebieg | Co poprawić |
|---|---|---|
| UJ8-03 | 1/5 FAIL | Usunąć drugą białą kredę z półki (x≈1518–1571, y≈785–815), bo Marek trzyma swoją w UJ8-05/06. Drzwi i blat na osobnych ścianach, jak w układzie K1. Schemat na tablicy taki sam jak w UJ8-02 |
| UJ8-08 | 1/5 FAIL | Krzesło Very tuż obok krzesła Marka (ok. 0,5 m między środkami siedzisk, z wąską szczeliną, f1a8ded), oba ok. 1,5 m od tablicy. Tablica w stanie B: biała strzałka i żółty ✓ (B-239). Vera w płaskich butach, nie w czółenkach |
| UJ8-09 | 1/5 FAIL | Usunąć puste krzesło Marka (x 1185–1490, y 620–1040) razem z cieniem. Marek siedzi poza kadrem (B-010) |
| UJ8-13 | 1/5 FAIL | Usunąć puste oparcie krzesła Very przy tablicy (x 225–350, y 930–1080) i domalować ścianę (B-010) |
| UJ8-15 | 1/5 FAIL | Dodać stolik z lampką przed oknami w lewej części kadru (x 0–540, y 480–900), jak w UJ8-14 i M09 (B-022). Rozstaw krzeseł jak w UJ8-14 |
| UJ8-16 | 1/5 FAIL | Krzesła ok. 1,5 m od ściany z tablicą (dziś 0,3–0,4 m). Vera w płaskich butach. Usta Marka zmierzyć szerokością (próg ok. 40 px; dziś ≈30 px) |
| UJ8-17 | 1/5 FAIL | Na wschodniej ścianie dwa okna zamiast trzech (B-228). Tablica w stanie B (✓ i strzałka, bez pseudoznaków). Krzesło Marka obok krzesła Very, krzesła ok. 1,5 m od tablicy |
| UJ8-18 | 1/5 FAIL | Usunąć brązową, schodkową łatę zasłaniającą biodro i nogę Very (x≈1565–1675, y 500–700) (B-234). Stolik w tym samym miejscu co w UJ8-16. Krzesła ok. 1,5 m od tablicy |
| UJ9-03 | 1/5 FAIL | Marta z krzesłem na wprost swoich monitorów (środek pary monitorów x≈1140; dziś głowa przy x≈1630). Jej telefon po jej PRAWEJ, jak w UJ9-01. Usunąć kartkę z pustego biurka (x 475–590) |

---

## E. Otwarte sprawy techniczne u orkiestratora
- Paczka 01 §3.2(c) (UJ8-04): pas starego tła przy konturze powoduje halo. Wymaga zmiany instrukcji.
- UJ8-11: czy przebieg R5 (dobre drzwi i poza) wolno dołączyć w (f) jako wzór kadru przy pełnej regeneracji (§0.4)?
- Brief bloku 26: talerz na stole (PORZADKI-sc7-sc8-03, w toku).
- Do tematu reguł: dopis do B-227 (zmiana kadru po to, żeby osiągnąć próg ust); dopis wystąpienia do B-185 (pomylona ręka, UJ9-01); kandydat na nowy błąd: wykonawca zmienia metodę zapisaną w paczce poprawek (maska zamiast pełnej regeneracji).

Plik aktualizuje sesja graficzna po każdym FC. Ostatnia aktualizacja: GRAF-API-012 (zaległe klatki z 14:34–14:44) i GRAF-API-013 (reguły B-243, K-53…K-55).


## Aktualizacja 2026-12-10 19:10: UJ9-17 START R3 (GRAF-API-015)
- **Werdykt FC:** BLOCK + WAIT procesowy, przebieg 3/5 FAIL. HD 60dfb966…d93e, natywny 4c3dbda8…1509 (7995666).
- **Prawe oko:** jasna przerwa w linii dolnej powieki. Natywnie x 1133–1136, y 425–426; HD x 1301–1304, y 488–489. Prawa tęczówka nie ma odblasku. Lewe oko poprawione.
- **WAIT:** brak promptu i negatywu dawcy tęczówek.
- **FIX:** FIX 4/5 w `2026-12-10_weryfikacja_UJ9-17_R3/FC.md`.
- **Klasyfikacja ECHO-252:** do wykorzystania po drobnej poprawce.
- **ECHO-252:** wykonawca GPT nie dostaje już nowych poprawek. FIX przejmie wykonawca braków.
