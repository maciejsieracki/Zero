# FC P02 — Final Control (GRAF-API-002-weryfikacja-P02), runda 1

Final Control, osobny agent (nie Evaluator, nie zlecający). Baza: kopia de4b822, `sha256sum -c` 16/16 OK. Każdą klatkę obejrzałem w całości i we własnych wycinkach ×1–×6 (`scratchpad/fc/`), policzyłem mapę różnic UJ9-15↔17 i porównałem z kanonem `UJ7-01_start_v5.jpg` (jest w roboczym repo, nie w kopii de4b822). Raporty wykonawcy czytałem po werdyktach, tylko w sprawie skalowania. Bez READY_FOR_DEPLOY.

## Werdykt całości: **PRZYJĘTA Z KOREKTĄ FC** (bez powtórki węzłów)

Główne zarzuty BLOCK potwierdzone na obrazie. Zmienione 4 werdykty (2× WAIT→BLOCK, 2× CLEAR→BLOCK). Powtórka węzła nie zmieniłaby wyniku, ale ocena nie była w całości rzetelna (węzeł d).

**Wynik paczki 02: 15 BLOCK, 1 WAIT, 0 CLEAR.** Żadna klatka nie jest gotowa.

## Tabela 16 klatek

| Klatka | EVAL | FC | Powód / dowód FC |
|---|---|---|---|
| UJ8-02 | a BLOCK | **BLOCK** — potwierdzony | Vera stoi w x 540–700, stopy y≈1010, a krzesła (x 750–1190) są między nią a tablicą. Dodatkowo G-08/K-37: drzwi i blat na jednej ścianie, przyległej do tablicy (`02_wall`, listwa ciągła bez narożnika) |
| UJ8-03 | a BLOCK | **BLOCK** — potwierdzony | Biała kreda na półce w x≈1518–1571, y≈785–815 (`03_ledge` ×4). Ta sama wada ściany z drzwiami co w UJ8-02. Uwaga: schemat tablicy narysowany inaczej niż w UJ8-02 |
| UJ8-05-06 | a WAIT | **BLOCK** — zmieniony | Do rozstrzygnięcia wystarcza karta, rzut nie jest potrzebny. Karta §1 K1: „tło: blat zachodni, ściana południowa z drzwiami”, czyli dwie ściany z narożnikiem między nimi. Na obrazie (`05_wall`) drzwi x 30–310 i blat stoją na jednej ścianie z ciągłą listwą, a ta ściana styka się narożnikiem ze ścianą tablicy, więc nie może to być ściana S. UJ8-09 i UJ8-17 z tej samej kamery K1 pokazują osobne ściany. Powrót B-228 |
| UJ8-08 | a BLOCK | **BLOCK** — potwierdzony | Krzesło Very przy ścianie okien i tablicy, wysokość głowy ≈140 px wobec ≈250 px u Marka. Tablica w stanie A (`08_board` ×3: kreska bez strzałki i bez ✓). K-01 podnoszę z UWAGI do FALSE: czółenka na obcasie zamiast płaskich butów (`08_vera`) |
| UJ8-09 | b BLOCK | **BLOCK** — potwierdzony | Puste krzesło w x 1185–1490, y 620–1040. Marek ma siedzieć (B-010) |
| UJ8-13 | b BLOCK | **BLOCK** — potwierdzony | Puste oparcie krzesła w x 225–350, y 930–1080, a nad nim nie ma Very |
| UJ8-14 | b WAIT | **WAIT** — potwierdzony | Krzesła stykają się (`14_srodek` ×2). Brief („about 0.5 m apart”) przeczy karcie UJ8-07 („barki prawie się stykają”). Drzwi leżą nieco na wschód od środka ściany (środek drzwi x≈950, środek ściany ≈1072), a karta mówi „na zachód” |
| UJ8-15 | b BLOCK | **BLOCK** — potwierdzony | W x 0–540, y 480–900 brak stolika z lampką, który jest w UJ8-14 i w M09. Odstęp krzeseł ≈180 px, a w UJ8-14 ≈0 |
| UJ8-16 | c WAIT | **BLOCK** — zmieniony | (1) G-09/K-09: oba krzesła stoją ≈0,3–0,4 m od ściany z tablicą (`16_chairs`), a §4.1 i karta wymagają ok. 1,5 m. (2) K-01: Vera w czółenkach na obcasie (`16_vfeet` ×3), a EVAL c błędnie zapisał „czarne baleriny”. (3) K-17: usta ≈30 px, potwierdzone (`16_mouth`) — to pytanie z p. 5 |
| UJ8-17 | c BLOCK | **BLOCK** — potwierdzony | Trzy okna (`17_windows`). Tablica bez ✓ i białej strzałki, z pseudo-znakami (`17_board` ×2). Krzesła ≥3 m od tablicy |
| UJ8-18 | c BLOCK | **BLOCK** — potwierdzony | Brązowa schodkowa obwódka w x≈1565–1675, y 500–700 zasłania biodro i nogę Very (`18_patch` ×3). Stolik przesunięty o ok. 200 px względem UJ8-16. Krzesła przy ścianie z tablicą, jak w UJ8-16 |
| UJ8-21 | c BLOCK | **BLOCK** — potwierdzony | Marek na krześle od strony przejścia, krzesło tylne przed kredensem puste. Eksport to wycinek 960×540 powiększony ×2 (mój wskaźnik detalu 0,39, a klatki natywne 0,74–2,05). Usta ≈31 px |
| UJ9-01 | d BLOCK | **BLOCK** — potwierdzony | Wobec `UJ7-01_start_v5`: brak 5. rzędu, czyli operatora w bieli i operatora z papierami na pierwszym planie. Po lewej stronie przejścia zamiast obsadzonych biurek jest pusta podłoga. Roślina stoi na szafie |
| UJ9-03 | d BLOCK | **BLOCK** — potwierdzony | Głowa Marty w x≈1630, środek pary monitorów x≈1140. Jej telefon (x 1315–1430) wypada po jej LEWEJ stronie. Kartka na pustym biurku w x 475–590 |
| UJ9-15 | d CLEAR z uw. | **BLOCK** — zmieniony | K-45/K-32 (B-236): prosta, ostra, schodkowa krawędź w rozmytym tle przy włosach, x≈995–1045, y≈520–645 (`915_seam` ×3), widoczna już w pełnym kadrze. To skok ostrości w jednej płaszczyźnie i ślad łaty, co potwierdza raport („twarde odcięcie nad włosami” było poprawiane). ECHO-215 pkt 2: widoczna regresja = FAIL. Do tego eksport z wycinka 1152×648 ×1,667 bez pliku natywnego w paczce |
| UJ9-17 | d CLEAR z uw. | **BLOCK** — zmieniony | Ta sama krawędź tła co w UJ9-15. Mapa różnic 15↔17: 1452 px w dwóch prostokątach oczu (1159–1186 × 469–497 oraz 1279–1317 × 459–488), lokalność potwierdzona. Na brzegu maski są jednak poszarpane ciemne punkty pod tęczówką lewego oka i ubytek obrysu tęczówki prawego (`917_eyes` ×3, `917_eyes5` ×6), czyli B-234/B-190. EVAL d sam je tak zaklasyfikował, a mimo to dał CLEAR |

**Minimalne poprawki FC:** UJ8-02/-03/-05-06 — ściana z drzwiami pod kątem do ściany z blatem, z narożnikiem między nimi (jak w UJ8-09/-17); UJ8-16 — krzesła ok. 1,5 m od tablicy, Vera w płaskich butach; UJ9-15/-17 — zmiękczyć krawędź tła w x 990–1045, y 520–645, w UJ9-17 oczyścić brzegi maski oczu, dostarczyć pliki natywne i maski.

## Punkty 1–8

**1. Zlecenie i GOAL.** ZLECENIE.md powstało w commicie c5a3c9d (12:41:12), czyli przed wszystkimi EVAL: b o 12:46, a o 12:48, d o 12:48, c o 12:50. Uzupełnienie d0567af (12:43:25) tylko dopisuje 8 wierszy, bez zmian w GOAL, KONIEC, WĘZŁY i ALLOWLISTA. Ma oznaczenie „Ślad korekty” i powód, więc to jawne rozszerzenie zakresu, nie zmiana GOAL. WAIT obok CLEAR/BLOCK wynika z reguły „nie da się stwierdzić = WAIT”.

**2. ID.** Węzły i przypisanie klatek są spójne we wszystkich plikach, SHA 16/16 zgodne.
- ID tematu „GRAF-API-002” jest w ZLECENIE, w EVAL a (z dopiskiem „-a”) i w EVAL b. Brakuje go w nagłówkach EVAL c i d, które mają tylko „EVAL P02”. To usterka formalna.
- Kolizja nazw: w zleceniu „B2” to Blok 2 (UJ8-02), a w briefie „Blok B2” to baza kuchni. Węzeł d pisze „blok 30”, pozostałe „B…”. Do ujednolicenia, na przykład jako „Blok 2”.

**3. Dowody.** Wszystkie 16 klatek obejrzałem sam. Potwierdzam główne zarzuty BLOCK z 12 klatek (kreda, krzesła, łata, okna, rzędy, telefon). Obalam: „baleriny” w UJ8-16 i TRUE dla krzeseł w UJ8-16/-18 (EVAL c). Dodaję przeoczone: geometria K1 (UJ8-02/-03/-05-06), obcasy (UJ8-08/-16), krzesła przy tablicy (UJ8-16/-18), a w klatkach CLEAR krawędź tła i ślady maski w oczach. Przeskalowanie potwierdziłem pomiarem (zmniejszenie ×1,5 i powrót): 0,29–0,30 dla UJ9-15/-17 i 0,39 dla UJ8-21, wobec 0,74–2,05 dla pozostałych.

**4. „CLEAR z uwagami”.** Oba CLEAR węzła d ukrywały uwagi o dowodzie i śladach maski: smuga w tle (K-45, B-236), brzegi maski w oczach (K-32, B-234/B-190), brak pliku natywnego i masek (ECHO-215 pkt 1–2), eksport ×1,667 z wycinka o wysokości 648 px. Zmieniam oba na BLOCK. Samo przeskalowanie nie jest FAIL (ECHO-215 dopuszcza udokumentowany wycinek), ale bez pliku natywnego nie da się niezależnie odtworzyć eksportu.

**5. WAIT-y.**
- **UJ8-05-06 (a): nieuczciwy** — karta rozstrzyga sprawę bez rzutu z góry, więc → BLOCK.
- **UJ8-14 (b): uczciwy** — brief przeczy karcie. Rozstrzyga orkiestrator z właścicielem. **Q:** „Rozstaw krzeseł w K4 (UJ8-11/14/15): A — styk (karta UJ8-07; poprawić UJ8-15), B — ok. 0,5 m (brief; regenerować UJ8-14)? Drzwi w K4 na zachód od środka ściany?”
- **UJ8-16 (c), K-17: uczciwy** co do sprzeczności między kartą (plan średni) a checklistą (usta ≥ ok. 40 px), ale klatka jest BLOCK z innych powodów. Rozstrzyga właściciel. **Q:** „Czy K-17 obowiązuje w planach średnich z karty (≈29–33 px w UJ8-16, -17, -21)? A — wyjątek; B — ciaśniejszy kadr.”
- **Procesowe we wszystkich EVAL** (ECHO-215, K-31/K-44, K-19/K-33/K-34): **uczciwe**, bo w paczce brak pliku natywnego, masek i promptów. Dostarcza wykonawca na zlecenie orkiestratora. **Q:** „Dołączać do paczek pliki natywne, maski i prompty z SHA?”

**6. Pokrycie (a)–(f).** Wszyscy deklarują (a)–(f). Luki: **a** — K-16/K-18 odesłane do FC, brak INSTRUKCJI, obcasy tylko jako UWAGA; **b** — K-18/K-19 do FC, bez kontroli skalowania; **c** — G-09 (krzesła przy tablicy w UJ8-16/-18) i błędne K-01; **d** — (f) z `KARTY_UJEC_scena6.md` (zasadne, P2 nie ma UJ9), ale „10 błędów” bez rozpisania, a K-32/K-45 nie przełożone na werdykt. Wspólnie: brak pliku natywnego (ECHO-215 pkt 1).

**7. Nowe błędy.** Scalenia: a-N2 + c-2 → NOWY-1; a-N1 + c-1 + d-N-d1 → NOWY-2. Już w rejestrze: b-1 = B-010; b-2 = B-022/B-044; b-3 = wariant B-022; c-3 = B-190/B-234, B-228, B-044/B-057; d-N-d2 = B-182 + B-044; d-3 = B-234/B-190, B-236, B-187. Własne FC: geometria K1 = B-228; krzesła przy tablicy = B-022/B-044; obcasy = B-004; nowe: NOWY-3 i NOWY-4.

**8. Najsłabszy węzeł: d.** Jako jedyny przepuścił klatki: dał CLEAR dwóm klatkom z widocznymi śladami maski i skoku ostrości, które sam przypisał do B-234 i B-236, oraz przyjął eksport z wycinka 648 px bez pliku natywnego.

## Nowe błędy — do wpisania do REJESTR_BLEDOW_E01 (osobny temat)

**NOWY-1 | OBRAZ-ciągłość: stan rysunku na tablicy**
- **Opis i klatki:** schemat wraca do stanu A (UJ8-08), traci ✓ i strzałkę i ma pseudo-znaki (UJ8-17) albo zmienia układ prostokątów (UJ8-03 wobec UJ8-02).
- **Przyczyna:** tablica generowana z opisu, bez wzorca stanu B. Blok 7 nie wymienia stanu B.
- **Generowanie:** RÓB — od UJ8-03 dołączaj wycinek przyjętej tablicy w stanie B i opis „white short arrow + small yellow check between the two central rectangles”. NIE RÓB — nie generuj tablicy bez wzorca.
- **Weryfikacja:** wycinek tablicy ×3 obok wzorca: liczba prostokątów, strzałka, ✓, brak znaków. Różnica = FAIL K-07.

**NOWY-2 | OBRAZ-inscenizacja: postać poza przypisanym miejscem**
- **Opis i klatki:** UJ8-02 — Vera ≥2 m od tablicy, za krzesłami; UJ8-21 — Marek na krześle od przejścia zamiast tylnego; UJ9-03 — Marta na końcu blatu, jej telefon po lewej. Akcja z karty jest niewykonalna albo rekwizyt zmienia stronę.
- **Przyczyna:** prompt podaje odległość od kamery albo ogólnik („facing her monitors”) zamiast kotwicy. Pokrewne B-051, B-078.
- **Generowanie:** RÓB — podawaj kotwicę miejsca, np. „within arm's reach of the board, chairs behind them”, „back chair, dresser directly behind him”, „centred in front of her two monitors, own phone to her RIGHT”. NIE RÓB — nie podawaj samej odległości od kamery.
- **Weryfikacja:** tabela „postać → kotwica → co za plecami i po bokach”. Odchyłka > ½ szerokości monitora lub krzesła albo akcja z karty niewykonalna z tego miejsca = FAIL.

**NOWY-3 | OBRAZ-eksport: cyfrowe zbliżenie z małego wycinka**
- **Opis i klatki:** eksport 1920×1080 powstał z wycinka 960×540 ×2 (UJ8-21) albo 1152×648 ×1,667 (UJ9-15/-17). Detal o połowę mniejszy, plan uzyskany kadrowaniem.
- **Przyczyna:** plan docelowy nie wygenerowany natywnie, pliku natywnego brak w paczce.
- **Generowanie:** RÓB — generuj plan natywnie, a przy wycinku zapisz prostokąt, skalę, metodę i SHA pliku natywnego i dołącz go do paczki. NIE RÓB — nie powiększaj ponad skalę ustaloną przez właściciela (do decyzji każda skala > ×1,5 = ryzyko w raporcie).
- **Weryfikacja:** test „zmniejsz ×1,5 i wróć”: średnia < ok. 0,5 oznacza przeskalowanie. Zgodność z rekordem ECHO-215. Brak pliku natywnego = WAIT procesowy.

**NOWY-4 | PROCES-ocena: CLEAR mimo uwag przypisanych do rejestru**
- **Opis i klatki:** Evaluator wpisuje uwagę z numerem B-xxx i daje CLEAR (UJ9-15, UJ9-17, EVAL d).
- **Przyczyna:** wagę uwagi ocenia się po tym, od jakiego powiększenia ślad jest widoczny, a nie wg ECHO-215 pkt 2 (widoczna regresja = FAIL).
- **Reguła oceny:** RÓB — widoczna uwaga przypisana do rejestru daje FAIL danego punktu. NIE RÓB — nie obniżaj wagi z powodu potrzebnego powiększenia.
- **Weryfikacja (FC):** w każdym CLEAR wyszukaj „B-” i „K-” w uwagach, sprawdź każde trafienie na wycinku.

DEPLOY/PUSH: NIE WYKONANO
