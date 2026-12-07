# Ocena klatek startowych — scena 6 (PSE, Marta), runda 6 „pełna obsada” — Evaluator (AutoBot)

Data: 2026-12-07. Temat: ZERO-E01-S6-KLATKI-006-pelna-obsada. GOAL (ECHO-170 + ECHO-160 + ECHO-167): na każdej z 15 klatek
każde widoczne krzesło przy biurku zajęte przez pracującego operatora, poza jednym ustalonym wolnym miejscem (biurko obok
Marty; na `S6-stanowisko_ref` puste krzesło Marty), nikt nie stoi, pierwszy plan i geografia bez zmian, nikt w tle nie
przypomina Marty ani Tomka.

Oceniłem wyłącznie obrazy z `media/scena5/klatki/` (pełne pliki 1708×960 w powiększeniach ×1,5–5 i mapy różnic PIL/numpy,
próg 30, względem zestawu z rundy 5). Nie czytałem `*.meta.json`, logów kosztów, skryptów `gen_obrazy_S6_r6*.py` ani raportów
Operatora. Współrzędne w pikselach klatki (x od lewej, y od góry). Wycinki i mapy różnic: scratchpad `ewaluator6/`.
Zasada: kształt pustego oparcia bez głowy nad nim = wolne krzesło, także w rozmytym tle; wątpliwości nie rozstrzygam na korzyść
obrazu.

## Pomiar pierwszego planu (mapa różnic względem rundy 5)

| Nowa wersja | Zmienione piksele | Przesunięcie Marty / pierwszego planu | Charakter |
|---|---|---|---|
| `S6-stanowisko_ref_v5` vs v2 | 0,5 % | 0 px, reszta 0,1 | łatka lokalna tylko w tle (x 1258–1708, y 338–664) |
| `UJ7-02_v6` vs v3 | 0,2 % | 0 px, reszta 0,4 | łatka lokalna tylko w tle (x 929–991, y 367–486) |
| `S6-stanowisko_ref_v3` / `v4` vs v2 | 11,3 % / 4,7 % | 8 / 2 px | cały kadr przerysowany, także biurko i krzesło |
| `UJ7-01_v3` vs v2 | 16,9 % | 4 px | cały kadr przerysowany |
| `UJ7-02_v4` / `v5` vs v3 | 9,6 % / 3,6 % | 2–4 px / 0 px, reszta 5,9 | cały kadr przerysowany |
| `UJ7-03_v4` vs v3 | 13,2 % | **16 px** | Marta przesunięta i przerysowana |
| `UJ7-08_v4` / `v5` vs v3 | 10,4 % / 13,6 % | 6 / **12 px** | Marta przerysowana (pasma włosów, kąt telefonu) |
| `UJ7-09-10_v5` / `v6` vs v4 | 13,2 % / 21,2 % | 12 / 10 px, reszta 13 | twarz przerysowana; w v6 zmieniona mimika |
| `UJ7-11_v4` vs v3 | 8,5 % | 6 px | Marta lekko przerysowana |

Pikselowo nietknięty pierwszy plan mają tylko dwie łatki lokalne: `ref_v5` i `02_v6`. Wszystkie pozostałe nowe wersje to
przerysowania całego kadru, więc formalnie łamią warunek „pierwszy plan bez zmian”. Tożsamość Marty i rekwizyty są w nich
zachowane (jeden telefon stacjonarny przy prawym monitorze, telefon w prawej ręce przy prawym uchu, beżowy telefon, jeden
telebim po lewej).

## Werdykty per klatka

| Klatka | Wersje | Wolne krzesła | Werdykt | Co widzę / jedna poprawka |
|---|---|---|---|---|
| **S6-stanowisko_ref** | v2, v3, v4, **v5** | v5: tylko krzesło Marty (z założenia) | **v5 OK-Z-UWAGĄ**; v3, v4 NIEUDANE | v5: kobieta z kokiem i telefonem przy uchu z v2 (x 1550–1708), podobna do Marty, zastąpiona rudą operatorką w zielonym swetrze (siedzi, pisze); za monitorami dodany siwy operator (x 1290–1350, y 340–400), siedzi. Szwów brak. **Uwaga:** ten operator jest ostrzejszy od sąsiadów i zwrócony twarzą do kamery, czyli tyłem do telebimu. Plik to prawdziwy JPEG, a pozostałe klatki to PNG z rozszerzeniem .jpg (bez wpływu na obraz). v3 i v4 przerysowały biurko i krzesło Marty. |
| **UJ7-01** | v2, **v3** | v3: wyznaczone (x 730–900, y 630–890, na lewo od Marty) **+ 1 w trzecim rzędzie** (x 775–820, y 525–560, oparcie między dwoma mężczyznami, nad nim pusto; widać w ×5). v2: dodatkowo 2 puste krzesła na pierwszym planie (x 0–220, y 700–960 i x 1130–1370, y 700–960) | **v3 NIEUDANA (drobna)**; v2 NIEUDANA | v3 zapełnił oba krzesła na pierwszym planie (mężczyzna z papierami po lewej, siwy z papierami po prawej). Obaj siedzą, ale są blisko kamery i ostrzy, co jest sprzeczne z CHECKLISTĄ A1 („statyści daleko”). Lewy (jasnobrązowe włosy, jasnoniebieska koszula) lekko przypomina Tomka. Siwy mężczyzna z pierwszego planu powtarza siwego sąsiada Marty. Nikt nie stoi; drzwi zamknięte. **Poprawka:** łatka lokalna na v3 (maska tylko x 760–830, y 515–565): siedzący operator na pustym krześle w trzecim rzędzie. |
| **UJ7-02** | v3, v4, v5, **v6** | v6: 0 | **v6 OK**; v4, v5 NIEUDANE | v6 = v3 plus jedna operatorka (krótkie włosy, beżowy sweter) na krześle x 930–990, które w v3 było puste. Rozmycie i kolor pasują do tła; szwu nie widać w ×4. Krzesło przy kobiecie x 450–475 to jej własne (stoi za jej plecami). v4 i v5 przerysowały kadr. |
| **UJ7-03** | **v3**, v4 | v3: 0 (1 nierozstrzygalne: x 575–620, y 555–620, za plecami blondynki, prawdopodobnie jej) | **v3 OK**; v4 NIEUDANA | v4 nic nie poprawia (to samo nierozstrzygalne krzesło, z prawej mężczyznę zastąpiła blondynka), a Martę przesunął o 16 px i przerysował. |
| **UJ7-04** | v3 | nie dotyczy (detal blatu) | **OK** | bez zmian, krzeseł brak |
| **UJ7-05** | v4 | 0 (oparcie x 150–240, y 556–580 za plecami mężczyzny, prawdopodobnie jego) | **OK** | wszyscy siedzą; siwy z telefonem z prawej |
| **UJ7-06** | v3 | 0 | **OK** | krzesła x 670–755 i x 767–802 należą do siedzących (za ich plecami) |
| **UJ7-07** | v3 | 0 | **NIEUDANA (drobna)** | Krzesła zajęte, ale z prawej (x 1590–1708, y 460–640) siedzi kobieta z **ciemnobrązowym niskim kokiem**, w słuchawkach i z telefonem przy uchu, czyli sylwetka Marty (ECHO-160: „nikt w tle nie przypomina Marty”). W 05 i 06 na tym miejscu siedzi siwy mężczyzna, więc w tym kierunku tło sobie przeczy. **Poprawka:** łatka lokalna (maska x 1580–1708, y 440–660): w miejscu kobiety siwy operator z 05 i 06. |
| **UJ7-08** | v3, v4, **v5** | v3: 2 (prawa krawędź x 1610–1700, y 490–760; x 1390–1460, y 465–510). v4: 1 (x 1387–1463, y 465–508). v5: 0 (oparcie x 1472–1540 za plecami nowego operatora) | **v5 OK-Z-UWAGĄ**; v3, v4 NIEUDANE | v5: brązowowłosy operator w jasnej koszuli z prawej, siedzi i pisze. Ten sam typ postaci co w 11_v4, więc ciągłość między 08 i 11 jest zachowana. **Uwagi:** Marta przesunięta o 12 px i lekko przerysowana; nowy operator patrzy w prawo, czyli tyłem do telebimu (podobnie jak kobieta z v3); lekko przypomina Tomka (brązowe włosy, jasnoniebieska koszula), ale jest rozmyty. v4: siwa kobieta wyraźnie ostrzejsza niż tło, wygląda na wklejoną; 1 krzesło dalej puste. |
| **UJ7-09-10** | **v4**, v5, v6 | v4: 1 wyraźne (x 0–120, y 560–900) + 1 nierozstrzygalne (zaokrąglone oparcie x 300–540, y 893–960, nad nim pusto). v5: 0 wyraźnych + to samo nierozstrzygalne. v6: 0 wyraźnych + to samo nierozstrzygalne | **wszystkie NIEUDANE**; baza do łatki: v4 | v5 jest ostrzejsza w tle i znów widać zielony ekran z mapą (x 405–540, y 395–490), czyli regres względem rundy 5 (tło całkowicie nieostre, bez mapy). v6 nie ma mapy, a z lewej siedzi siwy z telefonem, ale twarz jest przerysowana (inne spojrzenie, brwi mniej ściągnięte): w dużym zbliżeniu to zmiana mimiki zatwierdzonej w r5. **Poprawka:** łatka lokalna na v4 (maska x 0–700, y 330–960, bez twarzy i dłoni): siedzący, nieostry operator na krześle z lewej, a oparcie u dołu zamienione w krawędź biurka. Bez mapy, rozmycie jak w v4. |
| **UJ7-11** | v3, **v4** | v3: 1 (prawa krawędź x 1610–1708, y 490–780). v4: 0 (oparcia x 1380–1430 i 1490–1526 za plecami siedzących) | **v4 OK-Z-UWAGĄ**; v3 NIEUDANA | v4: operator w słuchawkach i jasnoniebieskiej koszuli z prawej, siedzi i pisze. **Uwagi:** Marta przesunięta o 6 px i lekko przerysowana; nowy operator patrzy w prawo; lekko przypomina Tomka. Siwa kobieta z kokiem (x 1450–1500) jest siwa, więc nie myli się z Martą. |
| **UJ7-12** | v4 | 0 (oparcie x 115–206 za plecami mężczyzny) | **OK** | siwa kobieta z prawej, siedzi |
| **UJ7-13** | v3 | 0 | **OK** | krzesło x 910–953 należy do kobiety z telefonem |
| **UJ7-14** | v3 | nie dotyczy | **OK** | detal blatu |
| **UJ7-15** | v3 | 0 (oparcia x 1263–1337 za plecami mężczyzn zwróconych w prawo) | **OK-Z-UWAGĄ** | stara uwaga z r4 (ciągłość siwego sąsiada) bez zmian |

**Nikt nie stoi** na żadnej ocenianej wersji. **Wolne biurko obok Marty** widać tylko w 01 (x 730–900, po lewej stronie
Marty). W ujęciach z przodu z lewej (02, 03, 05–13, 15) wypada po stronie kamery, poza kadrem, więc sprzeczności nie ma.

## FINALNY zestaw (rekomendacja)

| # | Plik | Status |
|---|---|---|
| 1 | `S6-stanowisko_ref_v5.jpg` | OK-Z-UWAGĄ |
| 2 | `UJ7-01_start_v3.jpg` | **do łatki** (1 wolne krzesło w 3. rzędzie) |
| 3 | `UJ7-02_start_v6.jpg` | OK |
| 4 | `UJ7-03_start_v3.jpg` | OK |
| 5 | `UJ7-04_start_v3.jpg` | OK |
| 6 | `UJ7-05_start_v4.jpg` | OK |
| 7 | `UJ7-06_start_v3.jpg` | OK |
| 8 | `UJ7-07_start_v3.jpg` | **do łatki** (kobieta z kokiem → siwy operator) |
| 9 | `UJ7-08_start_v5.jpg` | OK-Z-UWAGĄ (Marta przerysowana, przesunięcie 12 px) |
| 10 | `UJ7-09-10_start_v4.jpg` | **do łatki** (krzesło z lewej + oparcie u dołu) |
| 11 | `UJ7-11_start_v4.jpg` | OK-Z-UWAGĄ (Marta przerysowana, przesunięcie 6 px) |
| 12 | `UJ7-12_start_v4.jpg` | OK |
| 13 | `UJ7-13_start_v3.jpg` | OK |
| 14 | `UJ7-14_start_v3.jpg` | OK |
| 15 | `UJ7-15_start_v3.jpg` | OK-Z-UWAGĄ (r4) |

GOAL jest dziś spełniony na 12 z 15 klatek: 8 OK i 4 OK-Z-UWAGĄ (ref, 08, 11, 15; 04 i 14 to detale blatu bez krzeseł).
Trzy klatki (01, 07, 09-10) wymagają jeszcze jednej łatki lokalnej tą samą metodą co `ref_v5` i `02_v6`: maska tylko na
fragmencie tła, pierwszy plan pikselowo nietknięty. Gdyby właściciel nie przyjął przerysowania Marty w 08 i 11, ta sama
łatka lokalna na `08_v3` (dwa krzesła) i `11_v3` (jedno krzesło).

## Do `odrzucone/`

`S6-stanowisko_ref_v2.jpg`, `S6-stanowisko_ref_v3.jpg`, `S6-stanowisko_ref_v4.jpg`, `UJ7-01_start_v2.jpg`,
`UJ7-02_start_v3.jpg`, `UJ7-02_start_v4.jpg`, `UJ7-02_start_v5.jpg`, `UJ7-03_start_v4.jpg`, `UJ7-08_start_v3.jpg`,
`UJ7-08_start_v4.jpg`, `UJ7-09-10_start_v5.jpg`, `UJ7-09-10_start_v6.jpg`, `UJ7-11_start_v3.jpg`.
(`08_v3` i `11_v3` przenieść, ale nie usuwać: to bazy na wypadek łatki ściśle lokalnej.)

## Zdanie dla właściciela

Sala jest teraz pełna na 12 z 15 klatek, nikt nie stoi; zostały trzy drobne poprawki tła: jedno puste krzesło daleko
w planie ogólnym, kobieta z kokiem podobna do Marty w ujęciu 7 i puste krzesło w rozmytym tle dużego zbliżenia 9-10.
