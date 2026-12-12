# POKÓJ KUCHNIA v4: kuchnia Very i Marka, scena 7 (ECHO-360, korekty ECHO-380 i ECHO-383, etap 0C)

**Status: po operatorze, niezatwierdzone** (ponowny EVAL i FC, ECHO-314). 0 USD, bez generowania obrazów.
Zastępuje wersję 3 (`POKOJ_KUCHNIA_sc7_v3.md/.svg`, nietknięta; kopia w `backup_przed_ECHO383_v4/`), wersję 2 (`backup_przed_ECHO383/`) i wersję 1 (`backup_przed_ECHO380/`). Rzut: [`POKOJ_KUCHNIA_sc7_v4.svg`](POKOJ_KUCHNIA_sc7_v4.svg). Geometria i zgodność list z promptami: `kontrola_wachlarzy_v4.py` (wynik w `GEOMETRIA_KUCHNIA_V4_ECHO383.txt`).

## 0. Co zmieniono w v2 i dlaczego (uwagi właściciela, ECHO-380)
Rzut v1 NIE przewidywał trzech rzeczy, bo listy mieszały „na ścianie” z „widać w kadrze”:
1. **W1 bez stolika z krzesłami.** Stół i trzy krzesła stoją w pokoju ok. 2,4 m przed W1 (rzut v1 je miał), ale lista W1 wpisywała „NIE MA stołu”, a prompt W1 zakazywał stołu. Błąd list i promptu, geometria dobra. Teraz: stół i krzesła są w kadrze W1 na pierwszym planie (dolna prawa część).
2. **W2 bez komody z drzwiczkami, krzesełka i kawałka lodówki.** Z miejsca kamery W2 (v3: przy W3, skośnie na róg W1/W2) lewa część kadru to ściana W1 w skrócie: od skraju bok lodówki, krzesełko dziecięce, futryna, kredens z drzwiczkami w rogu W1/W2. W v1 prompt W2 kazał tam dać „pusty tynk, bez kredensu”, a Evaluator (EVAL R2 pkt 2) już zauważył niezgodność z rzutem. Teraz skos W1 jest jawnie opisany.
3. **W4: lodówka zasłonięta, szafka zakrzywiona.** W v1 szafka (y 245-320) stykała się z frontem lodówki (front y = 242) i stała przed jej dolną częścią; M10 i klatka W4 miały narożny blat w kształcie L. Fizycznie lodówka nie miała wolnego frontu. Teraz: szafka PROSTA (jedna prosta zabudowa, bez narożnika, skosu i L), przesunięta o 0,6 m od lodówki; lodówka w rogu W4/W1 stoi na podłodze przy ścianie, cała widoczna.

## 0a. Zmiany v3 (ECHO-383, punkty z EVAL i FC etapu 0)
Rozstrzygnięcia właściciela: lodówka w rogu przy W1 (jak w UJ8-20…29); na W2 kredens z rogu W1/W2 z widocznymi drzwiczkami i dziecięce krzesełko; trzecia plansza = W4 (szafka prosta, lodówka na ścianie, nie schowana).
1. **Referencje.** Klatki ścian dostają tylko M10, i to wyłącznie jako wzór kształtu pokoju i stylu; prompt mówi, że meble, ich miejsca i liczba pochodzą z tekstu. Usunięte: klatki ścian v1 (narożny blat L, pusty W2) i polecenie „exact room, same furniture”.
2. **Kamera R2** przestawiona z (225, 600) na (300, 655), przy W3, skośnie na róg W1/W2. Kąty od pionu: front lodówki ok. -8° do 0°, krzesełko 2-10°, futryna 14-22°, kredens 23-31°, róg W1/W2 34°, okno 40-49°, kosz ok. 58°; brzeg prawy 61° (ok. 69° wachlarza, szeroki kąt).
3. **Wachlarze R1 i R4.** R1 (420, 655): lewy brzeg na W4 do y=360 (przerwa i szafka), prawy na W2 do y=300 (skraj firanki). R4 (610, 560): lewy brzeg na W4 do y=650 (tynk za kuchenką), prawy na W1 do x=390 (gobelin, obraz, krzesełko). Prompty opisują tylko to, co wachlarz obejmuje (stąd w W1 bez kuchenki, w W4 bez futryny i włącznika).
4. **W1:** prompt opisuje prostą szafkę w pasie W4 (za lodówką, z przerwą i tynkiem).
5. **Przerwa lodówka-szafka = 0,6 m**, jedna wartość: rzut (front lodówki y=242, szafka od y=302, 60 px) i wszystkie prompty („about 0.6 m, sixty centimetres”). Wcześniejsze „half a metre” usunięte.

## 0b. Zmiany v4 (etap 0C: błędy z EVAL i FC etapu 0B)
1. **R1 a kuchenka.** Wachlarz R1 (kamera 420,655; lewy brzeg +37,9 st od pionu) obejmuje front kuchenki: kąty kuchenki 31,6-50,2 st, czyli ok. 6 st frontu przy brzegu (palnik 243/405 jest w kadrze, drugi rząd palników już nie). Geometrię zostawiam i opisuję skraj: lista i prompt W1 mają teraz „na samym skraju przód kuchenki ucięty ramką, z czajnikiem”. Zgodne z kadrem KA klatek UJ8-24/28 (lewy brzeg KA +34,0 st, kuchenka 32,1-50,9 st): R1 widzi z kuchenki co najmniej tyle, co KA.
2. **R4 a stół.** Kamera R4 przeniesiona z (610,560) na (450,655), przy W3, patrzy wzdłuż W4 na lodówkę (kąty 17,5 do 62,0 st). Stół i krzesła są poza wachlarzem; promienie na front i bok lodówki (31 punktów) nie przechodzą przez stół ani krzesła (0/31, odstęp od okręgu stołu +68 px, linia na środek frontu mija środek stołu o 150 px przy promieniu 55; w v3 było 31/31 i 37 px). Szafka W4 zasłania w planie 6 z 31 punktów, czyli wąski pas frontu przy ścianie.
3. **Kontrola R1/R2/R4 i KA (UJ8-24/28) z SVG** wykryła jeszcze niezgodności list z wachlarzami, poprawione: w R1 jest też tył zlewu i firanka na prawym skraju (prompt i lista W1 je opisują); w R2 są też gobelin, obraz i włącznik na W1 (dopisane do listy i promptu W2; kontrola R2 zwężona z lewej o 1,1 st, aby szafka W4 była poza kadrem); w R4 jest dywanik na podłodze (dopisany), a gobelin, obraz i krzesełko poza kadrem (usunięte z listy i promptu W4). Klatki UJ8-24/28 dostały w opisie kadru gobelin, obraz, włącznik, półkę nad szafką i tył zlewu (KA je obejmuje). Wynik końcowy: 0 niezgodności we wszystkich pięciu wachlarzach.

## 1. Zasady odczytu (bez zmian względem v1)
- Baza kuchni: `M10_mirrored.png`. Ściany od tylnej zgodnie z ruchem wskazówek zegara: **W1 tył, W2 prawa, W3 przód (za kamerą), W4 lewa**.
- Oś akcji: Vera przy kuchence po LEWEJ, Marek przy stole i w przejściu po PRAWEJ.
- Lodówka: tył przy W1, bok przy W4, drzwi zwrócone ku W3 (jak w UJ8-20…29).

## 2. Tabela ścian v3
Kolumny: NA ŚCIANIE = stoi/wisi przy tej ścianie. W KADRZE = widać w klatce referencyjnej, ale nie jest na tej ścianie.

| Ściana | NA ŚCIANIE (JEST) | W KADRZE (JEST) | NIE MA |
|---|---|---|---|
| **W1** | lodówka (róg W4), kosz wiklinowy i garnek na niej; gobelin; obraz; włącznik; futryna przejścia (sama futryna, w głębi zamknięte drzwi); krzesełko dziecięce PUSTE; kredens (górna lewa połowa z drzwiczkami, otwarta półka z pościelą, szuflady, dwie dolne drzwiczki) w rogu z W2 | okrągły stół z talerzem, kubkiem i kartkami oraz dokładnie 3 krzesła, dolny prawy plan, ok. 2,4 m przed ścianą, nie zasłaniają futryny ani kredensu; dywanik; lewy skraj: W4 (przerwa 0,6 m gładkiego tynku, prosta szafka z półką, na samym brzegu przód kuchenki ucięty ramką, z czajnikiem); prawy skraj: W2 (tył zlewu na szafce, firanka) | skrzydeł drzwi w przejściu; okna, kuchenki i zlewu NA tej ścianie (kuchenka i zlew tylko na skrajach kadru); czwartego krzesła |
| **W2** | okno (firanka biała, zasłona brązowa); zlew z szafką; kosz na śmieci | stół z 3 krzesłami przed ścianą, dywanik. **Lewy skraj = W1 w skrócie, od brzegu:** kawałek lodówki (bok i wąski pas frontu z uchwytem, ucięty ramką), gobelin, krzesełko dziecięce pod obrazem, włącznik, futryna przejścia, kredens z drzwiczkami w rogu W1/W2. Prawy skraj: W3, gładki tynk | drzwi, kuchenki, obrazu, kredensu, lodówki i krzesełka NA W2 (stoją tylko na W1, widać je na skraju po lewej); płytek; drugiego okna |
| **W3** | NIE POKAZYWANA (P17 = A) | nic | nic nie ustalane |
| **W4** | od frontu: kuchenka (ciemnoszary front, spiralne palniki, czajnik, garnek z pokrywką); PROSTA szafka z szufladami i drzwiczkami, prosty blat, deski, kubek z łyżkami; wysoko półka z deskami i miską; przerwa 0,6 m gładkiej ściany; lodówka w rogu W1 (kosz i garnek na wierzchu) | prawy skraj: sam gładki tynk W1 za lodówką; lewy skraj: koniec W4 za kuchenką, gładki tynk; na podłodze dywanik | okna, drzwi, krzesełka, gazu, okapu, szafek wiszących, płytek, szafki narożnej, L-kształtu, skosu lub krzywizny frontu; niczego przed lodówką; stołu i krzeseł (poza kadrem, nie zasłaniają lodówki); gobelinu, obrazu i futryny (poza kadrem) |

Podłoga: parkiet z dywanikiem. Światło: lampa sufitowa, w oknie dzień.

## 3. Kamery
| Kamera | Pozycja i kierunek | Ujęcia / klatki |
|---|---|---|
| KA | jak v1 | UJ8-20, 23, 24, 27, 29 |
| KB | jak v1 | UJ8-21, 28 (karta); klatka startowa UJ8-28 ma geometrię KA, decyzja FC (EVAL R2) |
| KC | jak v1 | UJ8-22, 25, 26, 30 |
| R1 | (420, 655) przy W3, na W1, szeroki kąt; lewy skraj W4 do y=360 (kuchenka tylko przód, +37,9 st), prawy W2 do y=300 (-30,6 st) | klatka referencyjna W1 |
| R2 | (300, 655) przy W3, skośnie na róg W1/W2; lewy brzeg do (240, 170), +7,1 st (bok lodówki, szafka W4 poza kadrem), prawy na W2 do y=470 | klatka referencyjna W2 |
| R4 | (450, 655) przy W3, wzdłuż W4 ku rogowi z W1; lewy brzeg W4 do y=517 (+62,0 st), prawy W1 do x=297 (+17,5 st); stół i krzesła poza kadrem | klatka referencyjna W4 |

## 4. Niejasności odczytu (do sprostowania przez właściciela)
- **„W3 kuchni” = W4?** Właściciel widział trzy plansze: W1, W2 i trzecią. W schemacie trzecia ściana to W4 (W3 jest za kamerą i nie jest pokazywana). Odczyt: uwaga o lodówce i szafce dotyczy W4. Gdyby chodziło o ścianę za kamerą, trzeba by ją najpierw zaprojektować (decyzja P17).
- **„Komoda” na W2 = kredens z W1?** Odczyt: tak (jedyna komoda w kuchni, stoi w rogu W1/W2). Gdyby chodziło o szafkę pod zlewem, jej drzwiczki już są na W2.
- **„Małe krzesełko” = krzesełko dziecięce z W1?** Odczyt: tak.
- **Lodówka „na ścianie”:** odczyt = stoi w rogu przy ścianie, drzwi ku W3 (zgodnie z UJ8-20…29), bez zasłaniania; alternatywa (front ku pokojowi w rzędzie W4) zmieniłaby wszystkie klatki z W1.
- **R4 przestawiona** na (450,655) i wąski pas frontu lodówki przy ścianie zasłania szafka (6/31 punktów w planie); do oceny właściciela, czy to przeszkadza.
- **Przerwa 0,6 m** między lodówką a szafką jest decyzją operatora (potrzebna na otwarcie drzwi lodówki); do potwierdzenia.
- Rozstrzygnięte w ECHO-383: lodówka w rogu przy W1, kredens z drzwiczkami i krzesełko na skraju W2, trzecia plansza = W4.

## 5. Skutek dla ujęć
Klatki startowe UJ8-24 i UJ8-28 (kadr KA) pokazują W1, lewy brzeg W4 i prawy W2: muszą mieć prostą szafkę W4, wolną lodówkę (0,6 m od szafki), kredens z drzwiczkami i stół z krzesłami w dolnym prawym rogu. Karty ujęć zaktualizowane (uwaga ECHO-380 w sekcji kuchni i przy UJ8-24, UJ8-28).
Źródła: `POKOJ_KUCHNIA_sc7.md`, `EVAL_KLATKI_KUCHNIA_SC7_R2.md`, `FC_KLATKI_SC7_ETAP1C.md`, `EVAL_KUCHNIA_SCIANY_ETAP0B.md`, `FC_KUCHNIA_SCIANY_ETAP0B.md`, `autobot/DECYZJE.md` ECHO-380/381/383.
