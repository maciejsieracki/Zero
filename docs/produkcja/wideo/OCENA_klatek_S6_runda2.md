# Ocena klatek startowych — scena 6 (PSE, Marta), runda 2 — Evaluator (AutoBot)

Data: 2026-12-07. Oceniono 15 obrazów z `media/scena5/klatki/`: niezmienione `S6-stanowisko_ref.jpg`, `UJ7-01_start.jpg`,
`UJ7-06_start.jpg` (ostatni commit tych plików = runda 1, bez zmian) oraz poprawione `UJ7-02, 03, 04, 05, 07, 08, 09-10, 11,
12, 13, 14, 15 _start_v2.jpg`. Każdą v2 porównano z oryginałem w `odrzucone/` (wykrywanie regresji).
Podstawa: `CHECKLISTA_klatek_scena6.md` (A, B, C), `CHECKLISTY_KONTROLI_E01.md` (K-01…K-22 z mimiką, G-01…G-16),
`KARTY_UJEC_scena5.md` §1–§4 (aktualne), `DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` (pierwszeństwo: mikrofon od strony
kamery = poprawny; jeden telefon stacjonarny przy prawym monitorze; kanon tła = telebim z LEWEJ, okna w głębi/z prawej;
telefon ekranem do policzka; drzwi szklane), `OCENA_klatek_S6_runda1.md`, referencje `MARTA_38_*`, `S6_ref_sc3_marta_*`.
Nie czytałem plików `*.meta.json`, `S6_kontrola_*`, `S6_koszt_log.json`, raportów ani commitów Operatora.
Każda klatka oglądana w całości z siatką 100 px i w wycinkach ×1,4–8 (twarz/usta/oczy, dłonie, telefony, klawiatura,
telebim, okna, drzwi, blat). Współrzędne w pikselach klatki 1708×960 (x od lewej, y od góry).
Podobieństwo kadrów policzone jako średnia różnica jasności (obrazy 427×240): różne ujęcia ≈ 44–47, UJ7-08/11/12 ≈ 15–18.

## Ucho i ręka z telefonem — ustalenie anatomiczne (UJ7-05…UJ7-13)

Marta patrzy w lewo kadru (lub prawie en face). Ucho widoczne przy koku, po PRAWEJ stronie twarzy w kadrze = jej LEWE
(bliższe kamerze). Telefon przy policzku po LEWEJ stronie twarzy w kadrze (strona dalsza) = PRAWE ucho; ramię wchodzi od
lewego dołu = PRAWA ręka. W każdej klatce:

| Klatka | Telefon (x, y) | Widoczne, wolne ucho (x, y) = LEWE | Wynik |
|---|---|---|---|
| UJ7-05_v2 | 800–945, 430–665, po lewej stronie twarzy; ramię od dołu x 640–900 | 1200–1300, 310–450, odsłonięte | PRAWA ręka, PRAWE ucho — zgodne |
| UJ7-06 | 845–950, 340–510 | 1110–1170, 230–330 | zgodne |
| UJ7-07_v2 | 690–880, 440–770; palce 640–790, 450–620 | 1220–1320, 320–500 | zgodne |
| UJ7-08_v2 | 840–945, 320–515; ramię 720–860, 520–720 | 1150–1200, 255–360 | zgodne |
| UJ7-09-10_v2 (en face) | 790–960, 300–795; 3 palce na krawędzi 730–885, 380–560 | 1470–1560, 260–480 (prawa strona kadru = jej lewe) | zgodne |
| UJ7-11_v2 | 865–970, 310–490 | 1150–1200, 250–350 | zgodne |
| UJ7-12_v2 | 835–940, 310–485 | 1130–1185, 250–350 | zgodne |
| UJ7-13_v2 | w prawej dłoni 765–905, 420–575 (przed tułowiem), tyłem z obiektywami do kamery | — | prawa ręka, ekranem do niej — zgodne |

Ani razu telefon przy widocznym (lewym) uchu ani w lewej ręce. Orientacja: ekranem na zewnątrz (widoczny przycisk home)
nadal w UJ7-06 (x 850–950, y 340–510), UJ7-07_v2 (przycisk x 770–790, y 690–710) i UJ7-09-10_v2 (x ≈ 885, y ≈ 690) — wbrew
decyzji pkt 4; w UJ7-05_v2, 08_v2, 11_v2, 12_v2 widać gładki ciemny tył/bok, bez przycisku — zgodne.

## Tabela werdyktów

| Klatka | Werdykt | Co widzę (miejsce w kadrze) | Polecenie kolejnej poprawki (EN) / opis dla właściciela |
|---|---|---|---|
| S6-stanowisko_ref | **UWAGA** | Bez zmian od rundy 1: pseudo-cyfry pod osią wykresu (x 690–850, y 575–585) nieczytelne; ciemny pochylony panel z lewej od lewego monitora (x 270–345, y 560–710). 1 telebim z lewej (x 0–435, y 0–385), okna z prawej, 1 telefon stacjonarny przy prawym monitorze (x 930–1100, y 505–600), czarny smartfon przy myszy (x 995–1115, y 615–640), beżowy tyłem do góry (x 525–672, y 735–778), puste krzesło. | — |
| UJ7-01 | **UWAGA** | Bez zmian: statyści ostrzy przy krawędziach (x 0–100, y 510–690; x 1640–1708, y 500–620), Marta z boku-tyłu zamiast „z tyłu w 3/4”. Mikrofon od strony kamery — zgodny z decyzją pkt 1. 1 telebim (zielona Polska), drzwi szklane zamknięte (x 1510–1708). | — |
| UJ7-02_v2 | **OK** | Naprawione: zielona płaszczyzna z prawej usunięta (x 1590–1708 — tylko szkło i rozmyte biurka); czarny smartfon przeniesiony z przedniej krawędzi na miejsce przy myszy, między dłońmi (x 645–810, y 722–752), ekran ciemny; lewa dłoń opiera się o jego dolną krawędź (drobne). Mikrofon od strony kamery, koniec przy kąciku ust (x 995–1020, y 318–335), usta zamknięte i odsłonięte. Prawa dłoń na myszy, lewa na blacie, 1 telefon stacjonarny (x 460–655, y 555–665), beżowy tyłem do góry (x 225–435, y 835–885), 1 telebim z lewej (x 0–140, y 20–360), okna za Martą. Monitory bez czytelnego tekstu. | — |
| UJ7-03_v2 | **OK** | Naprawione: drugi telebim za Martą zastąpiony oknami (x 860–1708, y 140–500); jedyny telebim przy lewej krawędzi (x 0–195, y 0–520). Mikrofon od strony kamery przy kąciku ust (x 1025–1060, y 320–345), nie zasłania ust. Dłonie na klawiaturze (x 400–860, y 830–950), palce poprawne, klawisze bez liter. Plan zbliżony, lekko z dołu, mimika rzeczowa. | — |
| UJ7-04_v2 | **NIEUDANA** | Monitory z dolnej części kadru usunięte (blat do dolnej krawędzi) — naprawione; mysz dodana (x 1360–1575, y 255–450). **Nadal krytyczne (K-13):** czytelne litery „Z X C V B N M” (x 600–910, y 25–45), „Ctrl”, „Alt”, logo Windows (x 570–590, y 75–90), strzałki (x 1205–1330, y 50–135). Nadal jasnoszara płyta w prawym górnym rogu (x 1615–1708, y 0–185). OK: czarny smartfon środek-prawo, ekran ciemny (x 895–1150, y 248–600; ma wycięcie i przycisk home — inny model niż na ref), słuchawki z mikrofonem z lewej (x 205–770, y 170–520), beżowy tyłem do góry w lewym górnym rogu (x 40–378, y 0–210), brak dłoni i telefonu stacjonarnego. | EN: „Edit UJ7-04_start_v2.jpg. Keep every pixel identical except: 1) the keyboard — make EVERY keycap completely blank and plain dark grey: no letters (Z, X, C, V, B, N, M), no Ctrl/Alt labels, no Windows logo, no arrow symbols, no printed marks of any kind; 2) the pale grey slab in the top-right corner — replace it with the bare desk surface in the same sunlight. Top-down view, same light, nothing else changes.” PL: Na klawiaturze nadal są czytelne litery i logo Windows — trzeba wyczyścić klawisze. |
| UJ7-05_v2 | **UWAGA** | Naprawione: drugi telebim za głową usunięty (x 1340–1708 — okna i rozmyte biurka), jedyny telebim z lewej (x 0–245, y 30–470); telefon pokazuje ciemny tył bez przycisku home. Telefon w PRAWEJ ręce przy PRAWYM uchu (tabela wyżej), usta zamknięte i odsłonięte, bez słuchawek. **Regresja mimiki (K-20):** w v1 ciepły półuśmiech w oczach i kącikach; w v2 brwi niżej i bardziej płasko, pionowa zmarszczka między brwiami (x 900–925, y 285–330), kąciki ust neutralne (x 1000–1040, y 530–545) — twarz poważna zamiast „miękko, ciepło” przed „Hej. Co tam?”. Uśmiech zaczyna się dopiero w 0,5–1,3 s klipu, więc start jest dopuszczalny. | — (opcjonalnie: „Edit UJ7-05_start_v2: relax the brows, remove the vertical crease between them, add a faint warm smile in the eyes and mouth corners; mouth closed; everything else identical.”) |
| UJ7-06 | **UWAGA** | Bez zmian: brwi lekko ściągnięte (x 860–1060, y 230–320) zamiast zaciekawienia; telefon ekranem na zewnątrz. Reszta zgodna (prawa ręka/prawe ucho, 1 telebim z lewej, okna, 1 telefon stacjonarny x 160–380, y 750–890). | — |
| UJ7-07_v2 | **UWAGA** | Naprawione: brak drugiego telebimu (tło: okna i rozmyte monitory; telebimu nie ma w ogóle — dopuszczalne); zbliżenie prawie en face, z poziomu oczu/lekko z dołu, wyraźnie inne niż UJ7-05 (różnica 44); półuśmiech zgodny z „Tej w Zachęcie?”; usta zamknięte. Telefon w PRAWEJ ręce przy PRAWYM uchu. **Nie wykonano:** telefon nadal ekranem na zewnątrz — przycisk home (x 770–790, y 690–710). Twarz w prawej połowie (środek twarzy x ≈ 950) — na granicy. | — (opcjonalnie: „Turn the phone so its screen faces her cheek; the camera sees only the plain black back and edge; keep the hand and face identical.”) |
| UJ7-08_v2 | **UWAGA** | Naprawione: jeden telefon stacjonarny (x 540–725, y 565–670), lewy usunięty; plan zbliżony od piersi; tułów obrócony ku kamerze. Beżowy tyłem do góry z obiektywami (x 155–330, y 790–830). Spokojna twarz z lekkim półuśmiechem. **Uwagi:** drzwi w prawej ścianie szare, nieprzezroczyste z klamką (x 1590–1635, y 300–450) — decyzja pkt 9 niewykonana; płaski szarobrązowy prostokąt za myszą (x 650–750, y 683–700) — nie da się rozstrzygnąć, czy to notes czy trzeci telefon (ten sam przedmiot w 11 i 12, więc spójny); kadr prawie identyczny z UJ7-11 (różnica 15,4; nie sąsiadują — K-16 UWAGA). | — |
| UJ7-09-10_v2 | **UWAGA** | Naprawione: brak zielonej mapy (tło całkowicie nieostre, x 0–700); duże zbliżenie en face, twarz w prawej połowie (x 860–1600), od czoła (y ≈ 100) do brody (y ≈ 755). Telefon przy PRAWYM uchu, dłoń nie zasłania ust, oczy suche, usta zamknięte. **Uwagi:** mimika — wewnętrzne końce brwi uniesione, dwie pionowe zmarszczki (x 1040–1110, y 200–260), kąciki ust w dół — troska/smutek; karta na start: „twarz nieruchoma, brwi rozluźnione” (K-20). Wzrok prosto w obiektyw (źrenice na środku oczu, x 955 i 1250, y 315) zamiast „tuż obok obiektywu z lewej” (K-22) — w v1 wzrok w lewo, więc lekka regresja. Telefon ekranem na zewnątrz (przycisk home x ≈ 885, y ≈ 690). Jasne okna z lewej tła (x 0–200) — bez telebimu nie da się ocenić lustra; akceptowalne przy pełnym rozmyciu. | — (opcjonalnie: „Edit UJ7-09-10_start_v2: relax the brows completely (no raised inner ends, no creases), keep the face still; move her gaze slightly to the left of the lens; keep phone, hand and mouth identical.”) |
| UJ7-11_v2 | **UWAGA** | Naprawione: beżowy telefon dodany ekranem w dół z obiektywami (x 145–325, y 785–825), w tym samym miejscu co w 08/13. Telefon w PRAWEJ ręce przy PRAWYM uchu, gładki tył bez przycisku. 1 telefon stacjonarny (x 580–760, y 565–665), 1 telebim z lewej (x 0–395, y 0–395), okna za nią. **Nie wykonano:** ciemny płaski przedmiot za myszą nadal jest (x 655–735, y 680–697). Drzwi w prawej ścianie szare (x 1580–1635, y 260–450). | — |
| UJ7-12_v2 | **NIEUDANA** | Naprawione: sala już nie lustrzana — telebim z LEWEJ (x 0–355, y 10–395), okna za Martą. **Nowe błędy:** 1) brak beżowego telefonu — lewa przednia część blatu widoczna i pusta (x 0–280, y 760–850), a w UJ7-11_v2 tuż przed nim leży tam (x 145–325, y 785–825) (K-07, §3: „leży”); 2) kadr zmienił się z zbliżenia „od ramion” (v1, karta: „jak UJ7-05”) na plan zbliżony od piersi prawie identyczny z sąsiednim UJ7-11_v2 (różnica 18,3; głowa y 40–465 w obu; ta sama poza, biurko, tło) — cięcie 11→12 będzie skokiem w miejscu (K-15, K-16); 3) mimika poważna, brwi lekko ściągnięte (x 880–1000, y 250–275) — v1 była ciepła (regresja K-20, kwestia „cicho, ciepło”). OK: prawa ręka/prawe ucho, usta zamknięte. | EN (wariant bez kosztu): przyciąć `UJ7-12_start_v2.jpg` do x 460–1368, y 0–510 (16:9; twarz wypada w ok. 56 % szerokości — prawa połowa) i przeskalować do 1708×960 — zbliżenie od ramion, biurko (a z nim brak beżowego telefonu) wypada z kadru. EN (edycja): „Edit UJ7-12_start_v2.jpg: reframe to a close-up from the shoulders up (head and shoulders fill the frame, like UJ7-05), Marta in the right half, the desk out of frame; keep the face, the phone in her RIGHT hand at her RIGHT ear, the left-side green map and the windows behind her. Warm, calm expression: relaxed brows, a faint gentle smile, mouth closed.” PL: Klatka 12 zrobiła się kopią klatki 11 i zgubiła beżowy telefon z biurka — trzeba ją zbliżyć do kadru od ramion (najtaniej przez przycięcie). |
| UJ7-13_v2 | **UWAGA** | Naprawione: jeden telefon stacjonarny (x 465–665, y 545–640), lewy usunięty; biały prostokąt zastąpiony beżowym telefonem ekranem w dół z obiektywami (x 135–320, y 750–790). Czarny telefon w PRAWEJ dłoni, tyłem z dwoma obiektywami do kamery = ekranem ku niej. Lewa dłoń na udzie (x 780–1080, y 780–880), 4 palce widoczne. Plan średni, prawie en face, lekko z góry; twarz neutralna, bez łez. **Uwagi:** telefon trzymany jeszcze wyżej niż w v1 (y 420–575, na wysokości ramienia/brody y ≈ 340–450), nie „przy piersi” — polecenie obniżenia niewykonane; słuchawki pojawiły się na blacie (zgodnie z §3), ale leżą NA klawiaturze (x 265–505, y 620–695), a w UJ7-04/14 obok, z lewej — drobna niespójność położenia; drzwi w prawej ścianie szare, nieprzezroczyste (x 1440–1505, y 260–420) — decyzja pkt 9 niewykonana. | — |
| UJ7-14_v2 | **NIEUDANA** | Piksele identyczne z UJ7-04_v2 poza miejscem po czarnym telefonie (różnica tylko x 870–1151, y 247–604) — ciągłość 04→14 zachowana, puste miejsce czyste. **Nadal krytyczne:** te same czytelne litery, Ctrl/Alt, logo Windows i strzałki na klawiaturze (x 470–1555, y 0–150) oraz jasnoszara płyta w prawym górnym rogu. | EN: „Apply exactly the same blank-keycap and top-right-corner edit as UJ7-04 v3, OR start from UJ7-04 v3 and remove only the black smartphone; the desk where it lay stays clean and empty; everything else pixel-identical.” PL: Ten sam błąd co w klatce 4 (litery i logo na klawiszach) — poprawić razem z nią. |
| UJ7-15_v2 | **UWAGA** | Naprawione: czarny smartfon leży ekranem w dół — widać tył z obiektywem (x 655–800, y 708–742); słuchawki na blacie mają teraz mikrofon na pałąku (x 295–545, y 750–820), jak w 04/14; ciemny panel z lewej od lewego monitora usunięty. Beżowy telefon w OBU dłoniach na wysokości piersi (x 840–1010, y 570–700), 1 telefon stacjonarny (x 585–730, y 550–640), 1 telebim z lewej (x 0–295, y 20–400), okna za nią, smutna zamyślona twarz bez łez, usta zamknięte. **Uwagi:** na tyle czarnego telefonu jasny znak w kształcie logo (x 712–728, y 717–725, ok. 16×6 px — przy 480p raczej niewidoczny, ale K-13); biała kartka na blacie (x 695–875, y 635–670) bez czytelnego tekstu; drzwi w prawej ścianie szare z klamką (x 1460–1510, y 250–420) — decyzja pkt 9 niewykonana. | — (opcjonalnie: „Remove the small light logo mark from the back of the black phone on the desk; plain black back with camera lens only.”) |

## Regresje względem rundy 1 (coś było dobrze i się zepsuło)

| Klatka | Regresja | Waga |
|---|---|---|
| UJ7-12_v2 | Plan „od ramion” (v1, zgodny z kartą) → plan od piersi identyczny z sąsiednim UJ7-11_v2 | krytyczna (K-15/K-16) |
| UJ7-12_v2 | W kadrze pojawił się blat bez beżowego telefonu (w v1 blatu nie było) — nowy błąd ciągłości | krytyczna (K-07) |
| UJ7-12_v2 | Mimika: ciepła, spokojna (v1) → poważna, brwi ściągnięte | UWAGA (K-20) |
| UJ7-05_v2 | Mimika: ciepły półuśmiech (v1) → poważna twarz, zmarszczka między brwiami | UWAGA (K-20) |
| UJ7-09-10_v2 | Wzrok w lewo (v1) → prosto w obiektyw; brwi silniej uniesione wewnętrznie | UWAGA (K-22, K-20) |
| UJ7-13_v2 | Telefon przeniesiony wyżej (ramię/broda) zamiast niżej; słuchawki leżą na klawiaturze | UWAGA |
| UJ7-15_v2 | Nowy drobny znak w kształcie logo na tylnej ściance czarnego telefonu | UWAGA (K-13) |

Bez regresji: UJ7-02, 03, 04, 07, 08, 11, 14 (w 04/14 zmiany tylko na plus: usunięte monitory, cyfry klawiatury numerycznej
zniknęły; litery zostały).

## Spójność serii (sekcja C)

| Pozycja | Wynik |
|---|---|
| Ta sama Marta | **OK.** Twarz, brązowe oczy, ciemnobrązowy niski kok z pasmami, grafitowa kurtka ze stójką i zamkiem, ciemna koszulka — zgodne z `MARTA_38_glowny` i między klatkami. W v2 rysunek oczu nieco mocniejszy (grubsza kreska rzęs, w 09-10) — drobne. Nigdzie drugiej Marty. |
| Biurko, monitory, krzesło | **OK.** Te same dwa monitory (lewy rozmyta mapa, prawy wykres), szary blat, czarne krzesło z podłokietnikami (02, 08, 11, 12, 13, 15). |
| Telefon stacjonarny | **OK.** Wszędzie jeden, przy prawym monitorze (ref, 02, 03, 06, 08, 11, 12, 13, 15); brak w detalach 04/14. |
| Telebim / geografia | **OK.** Tylko jeden telebim, zawsze z LEWEJ kadru (02, 03, 05, 08, 11, 12, 13, 15; ref); w 07 i 09-10 brak telebimu w nieostrym tle (dopuszczalne). Okna za Martą/z prawej. Nigdzie lustra ani drugiej mapy. |
| Czarny smartfon | Położenie: ref — przy myszy; 02 — przy myszy między dłońmi; 04 — środek-prawo; 05–13 — w prawej dłoni; 14 — brak; 15 — na blacie ekranem w dół. **OK.** Model: w 04, 06, 07, 09-10 z przyciskiem home, w ref/02/15 bez — UWAGA K-08 (przy 480p mało widoczne). |
| Beżowy smartfon | ref, 02, 04, 08, 11, 13, 14 — ekranem w dół z obiektywami; 15 — w dłoniach. **Brak w 12_v2** (blat widoczny) — błąd. W 13 na tylnej ściance słaby okrągły znak (x ≈ 205, y ≈ 763) — drobne. |
| Słuchawki | na głowie 01–03 (mikrofon od strony kamery — kanon wg decyzji pkt 1); na blacie z mikrofonem w 04, 13, 14, 15. W 13 leżą na klawiaturze, w 04/14/15 obok — UWAGA. |
| Ręka/ucho z telefonem | **OK** w 05–13 (tabela na początku). |
| Obrót krzesła (§3) | 05, 06 — przodem do monitorów (3/4 w lewo); 07_v2, 08_v2 — obrócona ku kamerze; 09-10 en face; 11_v2, 12_v2 — 3/4 w lewo (karta tak każe dla kadru, tułów nieco mniej obrócony niż w 08 — UWAGA ciągłości obrotu, mała); 13 — obrócona ku kamerze; 15 — w trakcie powrotu. Bez skoku „powrotu do monitorów” jak w rundzie 1. |
| Plan i kąt sąsiadów (K-16) | 02→03→04→05→06→07: różne. 08 ≈ 11 (nie sąsiadują — UWAGA). **11 ≈ 12 (sąsiadują) — FAIL**, do poprawy w UJ7-12. |
| Drzwi | 01 — szklane, zamknięte. 08, 11, 13, 15 — w prawej ścianie (strona zgodna z geografią), zamknięte, ale szare/nieprzezroczyste — decyzja pkt 9 niewykonana (UWAGA, tło nieostre). |
| Światło | **OK.** Chłodna sala + ciepłe smugi z okien, ten sam kierunek słońca. |
| Usta / łzy | Usta zamknięte we wszystkich 15 klatkach; łez nigdzie (oczy w wycinkach suche). |
| Format | Wszystkie 1708×960, styl zgodny z serialem. |

## Odwołania do CHECKLISTY_KONTROLI_E01 (FAIL / UWAGA)

| Klatka | Punkty |
|---|---|
| S6-stanowisko_ref | K-13 UWAGA (pseudo-cyfry), K-07 UWAGA (panel z lewej) |
| UJ7-01 | K-03 UWAGA (statyści przy krawędziach), K-15 UWAGA (kąt) |
| UJ7-02_v2 | wszystkie OK |
| UJ7-03_v2 | wszystkie OK |
| UJ7-04_v2 | **K-13 FAIL** (litery, logo Windows), K-07 UWAGA (płyta w rogu), K-08 UWAGA (model telefonu) |
| UJ7-05_v2 | K-20 UWAGA (regresja ciepła) |
| UJ7-06 | K-20 UWAGA, K-08 UWAGA |
| UJ7-07_v2 | K-08 UWAGA (ekran na zewnątrz) |
| UJ7-08_v2 | G-04 UWAGA (drzwi), K-07 UWAGA (prostokąt za myszą), K-16 UWAGA (≈ UJ7-11) |
| UJ7-09-10_v2 | K-20 UWAGA (brwi), K-22 UWAGA (wzrok w obiektyw), K-08 UWAGA |
| UJ7-11_v2 | K-07 UWAGA (prostokąt za myszą), G-04 UWAGA |
| UJ7-12_v2 | **K-07 FAIL** (brak beżowego telefonu), **K-15/K-16 FAIL** (kadr = UJ7-11), K-20 UWAGA |
| UJ7-13_v2 | K-07 UWAGA (wysokość telefonu, słuchawki na klawiaturze), G-04 UWAGA |
| UJ7-14_v2 | **K-13 FAIL** (jak 04) |
| UJ7-15_v2 | K-13 UWAGA (znak na telefonie), G-04 UWAGA |

K-18, K-19 — nie oceniono (wymagają plików meta/poleceń, których Evaluator nie czyta). G-01 — bez zmian względem rundy 1.

## Podsumowanie

- **OK:** 2 — UJ7-02_v2, UJ7-03_v2
- **UWAGA:** 10 — S6-stanowisko_ref, UJ7-01, UJ7-05_v2, UJ7-06, UJ7-07_v2, UJ7-08_v2, UJ7-09-10_v2, UJ7-11_v2, UJ7-13_v2, UJ7-15_v2
- **NIEUDANA:** 3 — UJ7-04_v2, UJ7-14_v2 (czytelne litery i logo Windows na klawiaturze — błąd z rundy 1 nienaprawiony),
  UJ7-12_v2 (nowe: kadr identyczny z sąsiednim UJ7-11 i brak beżowego telefonu na blacie)

Z 12 klatek poprawianych w rundzie 1: 9 przeszło do OK/UWAGA, 3 nieudane. Wszystkie błędy geograficzne (drugi telebim,
lustrzana sala) i błędy liczby telefonów stacjonarnych zostały usunięte.

Kolejna runda poprawek wymaga zgody właściciela (ECHO-155). Jeśli zgoda będzie: 04 → 14 (jedna edycja klawiatury, 14 z 04
bez czarnego telefonu) oraz 12 — najpierw wariant bez kosztu (przycięcie do zbliżenia od ramion), edycja dopiero gdy
przycięcie nie wystarczy. Uwagi (drzwi nieprzezroczyste, telefon ekranem na zewnątrz w 06/07/09-10, mimika 05/09-10) — do
decyzji, bez blokowania.
