# E01 — Analiza gotowości: scena 8 (dawna scena 6, PSE, „Ares IV milczy”, T−9), UJ9

Temat: ZERO-E01-UJECIA-014 (runda 1), 2026-12-07. Wyzwalacz: polecenie właściciela w pauzie ECHO-201. Koszt 0, nic nie
generowano. Obowiązuje karta `docs/produkcja/wideo/KARTY_UJEC_scena6.md`: najpierw sek. A0, potem sek. 1–7. Plan
`docs/produkcja/ujecia/UJ09_scena6.md` jest podrzędny.

## 1. Dlaczego ta sekwencja jest druga

- Po scenie 7 (dawny P2, `ANALIZA_gotowosci_scena7_P2.md`) w filmie stoi **scena 8 = dawna scena 6** (scenariusz
  L1354: „SCENA 8 [dawniej: SCENA 6]”, nagłówek T−9).
- Między scenami 7 i 8 nie ma wstawki. Wstawka T−7 jest dopiero po scenie 9 (`NUMERACJA_SCEN_E01.md`, ECHO-157).
- Scena 8 dzieje się tego samego popołudnia T−9 i w tej samej sali co zaakceptowana scena 6. Ciągłość z nią jest
  najważniejszym kryterium.

## 2. Stan gotowości w skrócie

| Element | Stan | Źródło |
|---|---|---|
| Karta ujęć (16 klipów) | jest; sek. A0 dodana w tym temacie | `KARTY_UJEC_scena6.md` |
| Audio | [D6B r2: było „8 nagrań. **S06-006 bez „Z Piotrem też.”** (kanon po ECHO-111 8A) — brak audio pełnej kwestii”] → jest: 8 nagrań w zaakceptowanym audio `media/audio_scen/E01/E01_SCENA08_audio_v3` (Final Control: PASS); S06-006 = `E01-S06-006_v4.mp3` **z „Z Piotrem też.”** (STT: „… nie ma kontaktu. Z Piotrem też.”), okno ust 1,50–7,65 (karta A0.4) | `docs/produkcja/audio/FC_AUDIO_sc7_sc8.md` (PASS, punkt odniesienia `E01_SCENA08_audio_v3`); `OCENA_AUDIO_sc7_sc8_r3_r4.md` pkt 6 (korelacja z `E01-S06-006_v4.mp3` 0,936); `PELNE_AUDIO_sc7_sc8_runda3.md`; oś `E01_SCENA08_os_v3.json` |
| Głosy | Marta (Alicja), Tomek (Maciej, plik 031 z historii dla „Co?”), dyżurna (Ania). Zgodne ze specyfikacją | `spec_tts_E01_brakujace.json` |
| Referencje sali | pełna sala `M02_PSE_SALA_PL_*_v6` (PASS runda 5). [było: „Plansza czeka na akceptację”] **Plansza `REF_sala_pelna_FINAL_do_akceptacji.jpg` przyjęta jako baza sc. 8 (ECHO-225 = Q40 A)** | `OCENA_referencji_sali_pelnej_runda5.md`; ECHO-201 |
| Telefon (ECHO-224 = Q39 B) | było: „Telefon ścienny — nie ma go na żadnej referencji; do dodania przez GPT na pełnej sali” → jest: **telefon biurkowy na pustym stanowisku bezpośrednio po LEWEJ Marty** — jest już na referencji `media/scena5/klatki/UJ7-01_start_v5.jpg`; sala bez zmian jak w sc. 3 i 6 | karta A0.5; ECHO-224 |
| Stanowisko Marty | kanon ze sceny 6: `media/scena5/klatki/S6-stanowisko_ref_v6.jpg`, tło `UJ7-11_start_v5.jpg` | `DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` |
| Postacie | `MARTA_38_*`, `TOMEK_35_*`, `DYZURNA_30_*` — komplet | karta sek. 2 |
| Tło dźwiękowe | stem tła sceny 6 v4 (wzorzec) | `POMIAR_poziomow_E01_sc0-6.md` |
| Muzyka | brak pliku dla sceny 8; w bibliotece TM-01 sceny 6 | `MUZYKA_E01_opis_scen.md` (tam stare „NIE”) |

Wniosek:
- **14 z 16 ujęć można zacząć od klatek** [było: „po akceptacji planszy pełnej sali i obrazu z telefonem ściennym” → jest (ECHO-224, ECHO-225): plansza przyjęta, obraz z telefonem niepotrzebny; kolejność wg macierzy zależności w karcie A0.5].
- [D6B r2: było „UJ9-10 czeka na nowe nagranie z „Z Piotrem też.””] → jest: UJ9-10 gotowe do klatek — pełna kwestia jest w audio v3
  (`E01-S06-006_v4.mp3`, FC audio PASS), okno 1,50–7,65, klip 8 s, montaż 1,083–8,000 (karta A0.4).
- UJ9-13 jest gotowe, ale jego start zależy od końca UJ9-10 tylko w montażu.

## 3. Lista ujęć (16 klipów, 98 s generowania)

| Ujęcie | Treść | Plan | Tryb | Klip [s] | Kwestia | Gotowe do klatek? |
|---|---|---|---|---|---|---|
| UJ9-01 | sala, Marta przy konsoli, Tomek przy mapie (gestem, usta zamknięte) | ogólny od szklanych drzwi | S | 4 | — | po akceptacji pełnej sali |
| UJ9-02 | dyżurna woła przez salę | średni, dyżurna sama | S | 8 | S06-001 | tak |
| UJ9-03 | Marta odkłada długopis, wstaje, dwa kroki do telefonu biurkowego na pustym stanowisku obok [ECHO-224; było: „idzie” przez salę] | średni szeroki z tyłu-z prawej | K | 7 | — | tak |
| UJ9-04 | „Kowalska, słucham.” | średni przy telefonie biurkowym pustego stanowiska [ECHO-224; było: „przy telefonie ściennym”] | S | 5 | S06-002 | tak, po klatce końcowej UJ9-03 [było: „po obrazie z telefonem”] |
| UJ9-05 | słucha, „coś w niej zatrzymuje się” | zbliżenie | S | 9 | — | tak, po klatce UJ9-04 [ECHO-224; było: „po obrazie z telefonem”] |
| UJ9-06 | „Kiedy?” i słucha | duże zbliżenie z dołu | S | 11 | S06-003 | tak |
| UJ9-07 | „Rozumiem. Przekażę dalej.”, odkłada słuchawkę | zbliżony z boku | S | 6 | S06-004 | tak, po klatce UJ9-04 [ECHO-224; było: „po obrazie z telefonem”] |
| UJ9-08 | stoi; Tomek podchodzi przejściem środkowym od lewego końca 3. rzędu, ok. 3 m [D6B r2: było „od telebimu” — 8–10 m w 2,8 s; Marta siedzi w 4. rzędzie wg `UJ7-01_start_v5`] | średni szeroki, dwójka z przejścia środkowego | K | 5 | — | tak, po klatce końcowej UJ9-03 i UJ9-01 [ECHO-224; było: „po obrazie z telefonem”] |
| UJ9-09 | Tomek: „Co?” | zbliżenie dwójki | S | 4 | S06-005 | tak |
| UJ9-10 | „Ares IV milczy… ESA nie ma kontaktu. Z Piotrem też.” | zbliżenie Marty | S | 8 [było: „8 (do przeliczenia)”] | S06-006 (`_v4`, audio v3) | **tak** [D6B r2: było „nie: brak audio pełnej kwestii” → jest: nagranie w audio v3, FC audio PASS; okno 1,50–7,65] |
| UJ9-11/12 | Tomek patrzy; „Pewnie zakłócenia. Zdarzało się.” | zbliżenie Tomka | S | 7 | S06-007 | tak |
| UJ9-13 | „Tak. Pewnie zakłócenia.”, odwraca się | zbliżony | S | 6 | S06-008 | tak |
| UJ9-14 | wraca do konsoli i siada; 3 s ciszy | jak UJ9-03 | K | 6 | — | tak |
| UJ9-15 | praca; oczy idą ku szafie | zbliżenie przy monitorze | S | 4 | — | tak |
| UJ9-16 | insert: zamknięta szafa (w montażu 1 s) | zbliżony | S | 4 | — | tak (referencja: klatka 3,5 s z S2-H) |
| UJ9-17 | wraca do pracy | jak UJ9-15 | S | 4 | — | tak |

Ujęć nie dodaję i nie usuwam.

## 4. Klatki startowe: opis do polecenia GPT

Zasady wspólne:
- GPT na bazie pełnej sali `M02_PSE_SALA_PL_popoludnie_v6` [ECHO-141, ECHO-167, ECHO-201];
- strony w układzie kadru [`DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` pkt 3];
- „no text, letters or numbers on screens, walls or papers”;
- „no bowing” [ECHO-190];
- „present day Warsaw, late afternoon, cool working light with warm sun streaks from the windows”.

Kanon sali:
- **jeden** telebim z ZIELONĄ mapą Polski, z lewej kadru, w głębi; okna w głębi i z prawej
  [`DECYZJE_ORKIESTRATORA_klatki_S6_runda1.md` pkt 5, 7];
- szklane drzwi zamknięte [tamże, pkt 9];
- przy każdym biurku w kadrze pracujący operator. Wolne są tylko: biurko obok Marty, krzesło Marty od UJ9-03 do UJ9-14
  i krzesło dyżurnej, gdy ona stoi [ECHO-160, ECHO-167, ECHO-170];
- nikt w tle nie wygląda jak Marta (kok, grafitowa kurtka), Tomek (jasnoniebieska koszula) ani dyżurna (wysoki kucyk,
  kremowa koszula).

Postacie:
- **Marta (38):** „dark-brown hair in a low loose bun, a few loose strands; dark-graphite loose zip jacket with a stand-up
  collar, dark T-shirt underneath; dark straight trousers, dark shoes”. Wygląd identyczny jak w zaakceptowanej scenie 6.
  Prywatny telefon w beżowym etui w PRAWEJ kieszeni kurtki, niewidoczny.
- **Tomek (35):** „short slightly tousled brown hair; light-blue collared shirt, sleeves rolled to the elbows, top button
  open; navy trousers; brown shoes; empty hands”.
- **Dyżurna (ok. 30):** „long dark-brown hair in a HIGH ponytail; cream-white collared blouse; dark high-waisted trousers;
  black flats”.

Rekwizyty, liczby stałe:
- **na biurku Marty:** 2 monitory, 1 klawiatura, 1 mysz, JEDEN czarny telefon stacjonarny przy PRAWYM monitorze, 1 zestaw
  słuchawek nausznych z mikrofonem, 1 czarny smartfon służbowy, 1 czarny długopis (od UJ9-03 leży na blacie z prawej od
  klawiatury);
- **na pustym stanowisku obok Marty (po jej LEWEJ):** 1 czarny telefon biurkowy (ten sam model co na każdym biurku), na lewym końcu blatu przy lewym monitorze, słuchawka na widełkach wzdłuż lewego boku, czarny spiralny przewód, zielona lampka linii; puste krzesło odsunięte ok. 0,5 m od blatu, przodem do biurka, jak na `UJ7-01_start_v5` [D6B r3: było „krzesło wsunięte”]; [ECHO-224; było: „na ścianie czołowej: 1 telefon ścienny, jasnoszary …”];
- **szafa:** 1, szara, dwudrzwiowa, z lewej od telebimu, zamknięta.

| Ujęcie | Klatka startowa: rdzeń opisu pod GPT (EN) | Osoby w pierwszym planie | Ciągłość, na co patrzy Evaluator |
|---|---|---|---|
| UJ9-01 | wide shot of the full dispatch room from the glass doors toward the front wall: ONE large screen with a calm green map of Poland frame-left in the back; Marta seen from behind 3/4 at her desk in the fourth row counted from the screen, frame-right, pen in her right hand; Tomek standing on the free strip below the wall screen frame-left, gesturing at it [D6B r3: było „in the second row”, „on the free strip in front of the screen”]; every other desk occupied by a working operator; the desk next to Marta empty, its empty chair pulled back about 0.5 m | 2 + operatorzy | jeden telebim; jedno wolne biurko obok Marty; usta zamknięte |
| UJ9-02 | medium (waist-up) of the duty officer alone at her desk in the last row, standing next to her empty chair, 3/4 looking frame-left across the room; long interior window behind; glass doors NOT in frame | 1 + operatorzy w tle | kucyk, kremowa koszula |
| UJ9-03 (K) | [ECHO-224] first: from behind-right, Marta seated at her desk frame-right, pen in right hand, the empty neighbouring desk with its black desk phone centre-left; last: her chair pushed back 0.5 m, empty, pen on the desk right of the keyboard, Marta standing at the neighbour's desk facing its phone, right hand above the handset [było: „Marta out of frame right”] | 1 → 1 | telefon przy PRAWYM monitorze Marty nietknięty; telefon sąsiedniego stanowiska na lewym końcu blatu |
| UJ9-04 | [ECHO-224] medium of Marta alone standing at the empty neighbouring desk, facing its black desk phone, right hand just above the handset on the hook; camera in the central aisle at the left end of the console; windows far behind [było: opis przy aparacie na ścianie] | 1 | jeden telefon na stanowisku |
| UJ9-05 | close (shoulders) of Marta, 3/4 frame-left, handset at her RIGHT ear held in her RIGHT hand, earpiece to the ear and mouthpiece toward the mouth | 1 | prawe ucho; nie widać „dwóch słuchawek” |
| UJ9-06 | big close-up, slightly low angle, almost frontal, handset at the right ear | 1 | jak UJ9-05 |
| UJ9-07 | [ECHO-224] close (chest) from the side, desk phone on the desk at the lower frame-left with the hook empty, handset at the right ear, coiled cord down to the base [było: kadr przy ścianie z aparatem] | 1 | widełki puste; odłożenie 4,80 s |
| UJ9-08 (K) | [ECHO-224] first: from the central aisle toward the front wall, Marta standing at the neighbour's desk frame-right (handset on the hook), Tomek further back in the central aisle at the left end of the third row, about 3 m from her [D6B r3: było „Tomek far back in front of the screen”]; last: Tomek in the central aisle 1 m frame-left of Marta, facing frame-right [było: „Marta standing at the wall phone”] | 2 | Tomek startuje przy lewym końcu 3. rzędu, ok. 3 m (2,8 s marszu); od UJ9-01 zszedł tam poza kadrem [D6B r3: było „Tomek startuje tam, gdzie był w UJ9-01”] |
| UJ9-09 | tight two-shot from the side: Tomek frame-left facing right, Marta frame-right facing left | 2 | — |
| UJ9-10 | close of Marta alone, 3/4 frame-left (toward Tomek off-frame), windows with warm light behind, hands at her sides | 1 | — |
| UJ9-11/12 | close of Tomek alone, 3/4 frame-right, green screen softly behind | 1 | telebim zielony |
| UJ9-13 | close (chest) of Marta, shoulders tense, hands visible, 3/4 frame-left | 1 | = koniec UJ9-10 |
| UJ9-14 (K) | first: same set-up as UJ9-03, her chair pushed back and empty, pen on the desk; last: Marta seated and pulled in, hands at the keyboard | 0 → 1 | długopis leży, nikt go nie bierze |
| UJ9-15 | close of Marta's face at the monitors, frame-right, 3/4 frame-left, eyes on the screen | 1 | — |
| UJ9-16 | insert: grey metal two-door cabinet, both doors closed, two vertical handles; no folder visible | 0 | jak S2-H (klatka 3,5 s) |
| UJ9-17 | as UJ9-15, eyes still up-left at the start | 1 | — |

## 5. Dialogi i czasy z audio (pomiar 2026-12-07)

Metoda jak w `ANALIZA_gotowosci_scena7_P2.md` sek. 5 (−35 dBFS, ramki 10 ms; zgodna z `AUDYT_czasow_dialogow_E01.md`).
Pauza = przerwa między odcinkami mowy (mowa = ≥ 3 kolejne ramki > −35 dBFS), więc pojedyncze ramki ponad progiem nie
przerywają pauzy; stąd S06-006: 2,94–3,60 s, zgodnie z oceną Evaluatora [N6 oceny].

> **Aktualizacja ECHO-213, 2026-12-09:** okna z finalnego audio (stem mowy, silencedetect −35/−40 dB) dopisane w ostatniej kolumnie jako „→ jest”; pełna tabela: `docs/produkcja/audio/OKNA_UST_sc7_sc8.md`.

| Ujęcie | Kwestia (postać, głos) | Tekst (scenariusz) | Plik [s] | Mowa w pliku [s] | Pauzy w środku [s] | Okno w klipie [s] |
|---|---|---|---|---|---|---|
| UJ9-02 | S06-001 dyżurna (Ania) | „Marta -- masz pilny na wewnętrznym. Numer trzy.” | 3,60 | 0,13–3,60 (3,47), **do końca pliku** | 0,67–0,90; 2,31–2,94 | 1,50–4,97 → **1,50–5,03** (ECHO-213, 2026-12-09, sygnał; karta A0.4) |
| UJ9-04 | S06-002 Marta (Alicja) | „Kowalska, słucham.” | 1,36 | 0,12–1,35 (1,23), **do końca pliku** | — | 1,50–2,73 → **1,49–2,72** (ECHO-213, 2026-12-09, sygnał; karta A0.4) |
| UJ9-06 | S06-003 Marta | „Kiedy?” | 0,48 | 0,09–0,48 (0,39), **do końca pliku** | — | 1,50–1,89 → **1,51–1,94** (ECHO-213, 2026-12-09, sygnał; karta A0.4) |
| UJ9-07 | S06-004 Marta | „Rozumiem. Przekażę dalej.” | 2,32 | 0,14–2,09 (1,95) | 0,79–1,24 | 1,50–3,45 → **1,51–3,48** (ECHO-213, 2026-12-09, sygnał; karta A0.4) |
| UJ9-09 | S06-005 Tomek (Maciej, plik `media/elevenlabs_historia/031_…`) | „Co?” | 0,96 | 0,12–0,62 (0,50) | — | 1,50–2,00 → **1,47–2,10** (ECHO-213, 2026-12-09, sygnał; karta A0.4) |
| UJ9-10 | S06-006 Marta | „Ares IV milczy od czterdziestu ośmiu godzin. ESA nie ma kontaktu. Z Piotrem też.” | [D6B r2: było „obecny 5,12” — plik sprzed nagrania] → jest `E01-S06-006_v4.mp3` 6,35 (ffprobe) | [D6B r2: było „obecny 0,09–4,42 (4,33) bez „Z Piotrem też.”” → jest: pełna kwestia w audio v3; okno w klipie w ostatniej kolumnie] | 2,94–3,60 | **brak audio pełnej kwestii** → **1,50–7,65** (ECHO-213, 2026-12-09, sygnał; karta A0.4) |
| UJ9-11/12 | S06-007 Tomek | „Pewnie zakłócenia. Zdarzało się.” | 2,80 | 0,20–2,41 (2,21) | 1,28–1,63 | 3,00–5,21 (2 s spojrzenia przed) → **3,00–5,26** (ECHO-213, 2026-12-09, sygnał; karta A0.4) |
| UJ9-13 | S06-008 Marta | „Tak. Pewnie zakłócenia.” | 2,08 | 0,07–1,98 (1,91) | 0,52–1,00 | 1,50–3,41, potem odwrót od 3,5 s → **1,47–3,50** (ECHO-213, 2026-12-09, sygnał; karta A0.4) |

Mowa łącznie: 15,99 s, a po dograniu „Z Piotrem też.” ok. 17 s. Szacunek nowego S06-006: ok. 5,3–5,6 s mowy (+1,0–1,3 s).
UJ9-10 przy starcie 1,50 s kończy mowę ok. 6,8–7,1 s; klip 8 s mieści to z zapasem ok. 0,9 s. To szacunek, bo brak audio. **ECHO-213 r2 (2026-12-09): było szacunek 6,8–7,1 → jest pomiar 7,65 s** (`E01-S06-006_v4.mp3`, okno 1,50–7,65, zapas do końca montażu 0,35 s; karta A0.4).
Okno liczy się z pomiaru po nagraniu. [D6B r2: pomiar jest — powyżej i karta A0.4; szacunek „ok. 17 s” i „brak audio” w tym akapicie nieaktualne.]

**Q25:** w tej scenie nie ma kwestii złym głosem.
- Tomek „Co?” (031) to właściwy głos (Maciej = Tomek). Jest to jednak to samo wykonanie co w scenie 3 (zdziwienie), a tu
  scena wymaga niepokoju (karta sek. 5 pkt 6). Do odsłuchu.
- Wymowa w nowym nagraniu S06-006: „Ares cztery”, „Esa” — zapis fonetyczny w tekście dla generatora głosu [ECHO-189].

**Tempo (ECHO-172/176):**
- „Co?” → „Ares IV…” ≤ 1,0 s.
- „Pewnie zakłócenia. Zdarzało się.” → „Tak. Pewnie zakłócenia.” ≤ 1,0 s.
- Zapisane pauzy zostają:
  - po odłożeniu słuchawki („Stoi przez chwilę. Tomek podchodzi.”, UJ9-08);
  - „Tomek patrzy na nią.” — 2 s w UJ9-11/12;
  - 3 s ciszy po usiadnięciu (UJ9-14).
- Chodzenia i siadania nie skracamy.

## 6. Ryzyka

| Nr | Ryzyko | Skutek | Zapobieganie | Źródło |
|---|---|---|---|---|
| R1 | [ZAMKNIĘTE, D6B r2: nagranie `E01-S06-006_v4.mp3` w audio v3, FC audio PASS; okno przeliczone 1,50–7,65] było: S06-006 bez „Z Piotrem też.” | scena niezgodna z kanonem; puenta dla wątku Piotra znika | nowe nagranie (Alicja) przed UJ9-10; przeliczenie okna | ECHO-111 8A |
| R2 | [ZAMKNIĘTE ECHO-225 = Q40 A] było: plansza pełnej sali jeszcze niezaakceptowana | klatki z sali czekają | najpierw akceptacja `REF_sala_pelna_FINAL_do_akceptacji.jpg` | ECHO-164 Q02, ECHO-187, ECHO-201 |
| R3 | [ZAMKNIĘTE ECHO-224] było: „Telefon ścienny dodany do kanonicznej sali może zmienić ścianę czołową” → jest: telefonu na ścianie nie dodajemy; sala jak w sc. 3 i 6. Nowe ryzyko: generator dorysuje drugi telefon na stanowisku albo posadzi Martę na krześle sąsiadki | dwa telefony na jednym biurku; zła strona stanowiska | strona i telefon z `UJ7-01_start_v5`; „wall telephone, wall-mounted phone” w negative prompt; Evaluator liczy telefony na stanowisku | karta A0.5; brief 5.0 |
| R4 | Znane błędy generatora w tej sali: dwa telebimy, dwa telefony na biurku, sala w lustrze (telebim z prawej), telefon ekranem na zewnątrz, mikrofon słuchawek po złej stronie, ostry statysta przy krawędzi | odrzucenie klatek | jawne zakazy w poleceniu; Evaluator sprawdza każdy punkt | `OCENA_klatek_S6_runda1.md` |
| R5 | Sala za pusta (stare zapisy „2–3 operatorów”) | niezgodność ze scenami 3 i 6 | pełna sala, wolne tylko 3 miejsca (sek. 4) | ECHO-160, ECHO-167, ECHO-170 |
| R6 | Strój lub fryzura Marty inne niż w scenie 6 (to samo popołudnie) | błąd ciągłości | porównanie z klatkami sceny 6 | `KARTY_UJEC_scena5.md` sek. 3; ECHO-155 |
| R7 | Słuchawka przy złym uchu lub odwrócona | zasłonięte usta, pomiar niemożliwy | PRAWA ręka i PRAWE ucho, mikrofon przy ustach | karta sek. 0; DECYZJE_ORK pkt 4 |
| R8 | Dyżurna i Marta mają ciemne włosy (pomyłka postaci) | „druga Marta” | „high ponytail, cream-white blouse” wobec „low bun, graphite zip jacket” w każdym poleceniu | karta sek. 2 |
| R9 | Cztery ujęcia z rzędu przy telefonie (UJ9-04…07) | „urwana klatka” | cztery różne plany i kąty jak w karcie | INSTRUKCJA_unikanie §11 |
| R10 | Chodzenie (UJ9-03, -08, -14) między biurkami pełnej sali | przenikanie przez biurka | Marta: dwa kroki wzdłuż własnej konsoli, za oparciem odsuniętego pustego krzesła sąsiadki; Tomek: przejście środkowe od lewego końca 3. rzędu do lewego końca konsoli Marty (4. rząd); tryb klatek; kamera statyczna [D6B r3: było „wolne przejście przy oknach i wolny pas przed telebimem” — trasy sprzed ECHO-224] | B-051, B-076 |
| R11 | Trzy nagrania kończą się mową w ostatniej ramce (S06-001, -002, -003) | ucięte ostatnie słowo | odsłuch, ewentualnie ponowne nagranie | B-128 |
| R12 | Rozmowa Marty i Tomka w UJ9-01 z ruchem ust bez nagrania | usta bez dźwięku | tylko gest, usta zamknięte | karta sek. 0 |
| R13 | Muzyka: brak pliku dla sceny 8; stary opis „NIE” | scena bez muzyki wbrew Q18 B albo zły nastrój muzyki | decyzja 5 | ECHO-171, ECHO-173 |
| R14 | Szafa z teczką: teczka nie może być widoczna | zdradzenie fabuły | szafa zamknięta, „no folder visible” | karta UJ9-16 (RZ-09) |

## 7. Koszt

| Pozycja | Ilość | Koszt |
|---|---|---|
| Wideo, 16 klipów | 98 s × 0,0675 USD | **ok. 6,62 USD** |
| Zapas na powtórki 20–30 % | — | razem ok. 7,9–8,6 USD |
| [D6B r2: było „Ewentualne wydłużenie UJ9-10 po nowym nagraniu / 0–1 s / 0–0,07 USD (szacunek; brak audio)”] → jest: wydłużenie UJ9-10 | 0 s (mowa kończy się 7,65 s, klip 8 s) | 0 USD |
| Obrazy: [ECHO-224: było „telefon ścienny (2)” — skreślone] stanowisko (0–1, jest kanon ze sceny 6), klatki trybu K (5–6), tło dyżurnej (0–1) | 5–8 | GPT, opłacone z góry (wg karty 0,20–0,32 USD przy Seedream) |
| Nagranie S06-006 (pełna kwestia) [D6B r2: zrobione — `E01-S06-006_v4.mp3` w audio v3] | 1 | kredyty ElevenLabs (wydane) |
| Muzyka | wg decyzji 5 | 0 (biblioteka) albo kredyty ElevenLabs przy produkcji |

## 8. Decyzje do właściciela (propozycje)

1. [Rozstrzygnięte ECHO-225 = Q40 A: plansza przyjęta.] Akceptacja planszy pełnej sali. Bez niej nie ruszają klatki z salą: UJ9-01, -02, -03, -08, -14 i kadry z biurkami w tle.
2. [Rozstrzygnięte ECHO-224 = Q39 B — było: propozycja A poniżej; jest: Marta odbiera telefon biurkowy na pustym stanowisku obok, karta A0.5.] Było: dodanie telefonu ściennego do pełnej sali `_v6` przez GPT (po odnowieniu limitu GPT; grafika wstrzymana, ECHO-201, ECHO-202): jedno miejsce na ścianie czołowej, reszta obrazu bez zmian,
   plansza „przed / po” do akceptacji. Alternatywa: Marta odbiera na telefonie stacjonarnym przy pustym biurku obok.
   Wtedy jednak „Marta idzie do telefonu” traci sens.
3. (Nie jest pytaniem — rozstrzygnięte.) Nowe nagranie S06-006 z „Z Piotrem też.” głosem Alicji, z wymową „Ares cztery”,
   „Esa”, jest objęte zgodą ECHO-202 (audio tak; wideo i grafika wstrzymane). Lista nagrań: sek. 9. [N3 oceny `OCENA_UJECIA-014_przeglad_planow.md`]
4. Tomek „Co?”: zostaje plik 031 (ten sam co w scenie 3) albo nowe wykonanie z niepokojem, głosem Macieja.
5. Muzyka (Q18 B: TAK; kształt wg ECHO-173: 50 % do pierwszej kwestii S06-001 w UJ9-02, 30 % od S06-001 do końca S06-008,
   potem 50 %). Propozycja A: TM-01 ze sceny 6 `E01_M_scena06_TM01_popoludnie_telefon_v1_CS05.mp3` (ten sam plik co w
   karcie A0.2; to samo popołudnie, koszt 0) [N2 oceny]. Propozycja B: nowy wariant TM-01 z ciemniejszym
   zakończeniem przy produkcji, bo plik sceny 6 jest ciepły, w D-dur.
6. Napis „T−9” na początku sceny 8. Scenariusz ma ten nagłówek. To trzeci napis „T−9” w odcinku (sceny 4, 6, 8):
   potwierdzić albo pominąć po retrospekcji.
7. (Informacyjnie, bez pytania.) Odsłuch trzech nagrań z mową do końca pliku (S06-001, -002, -003); ucięte nagrywamy
   ponownie w ramach ECHO-202 (sek. 9, grupa B).

## 9. Lista nagrań audio do sesji dograń (scena 8)

Przelicznik kredytów: **ok. 0,5 kredytu na znak** tekstu wysłanego do generatora (ze znacznikami w nawiasach) — z logu `media/wstawkaT10/audio/WHO_T10_koszt_log.json`: 82 kredyty za 165 znaków, model `eleven_v4`, endpoint text-to-dialogue (82/165 = 0,497). Liczba znaków policzona dla tekstów jak w `media/elevenlabs_nowe/spec_tts_E01_brakujace.json` (znaczniki = propozycja z `docs/produkcja/audio/E01_elevenlabs_kwestie.txt`). Szacunek dla 1 próby; przy 3 próbach na kwestię ×3. Zakres: zgoda ECHO-202 (audio dwóch najbliższych sekwencji — tak; wideo i grafika wstrzymane). **Bez kwestii Q25** (czekają na odpowiedź na Q25, ECHO-202).

Głosy wg arkuszy `A04_arkusze_glosow.md` i specyfikacji TTS: Marta = G-MARTA (GL-03), „Alicja”; Tomek = G-TOMEK (GL-04),
„Maciej – Calm and Natural”; dyżurna = G-DYZURNA (DR-03), „Ania”.

**Grupa A — obowiązkowe (ECHO-111 8A, zgoda ECHO-202):**

| ID | Postać, głos | Tekst wg scenariusza | Tekst dla generatora | Wymowa | Znaki | Kredyty (1 próba) |
|---|---|---|---|---|---|---|
| E01-S06-006 | Marta, Alicja | „Ares IV milczy od czterdziestu ośmiu godzin. ESA nie ma kontaktu. Z Piotrem też.” | [quiet, controlled, factual] Ares cztery milczy od czterdziestu ośmiu godzin. Esa nie ma kontaktu. Z Piotrem też. | „Ares cztery”, „Esa” (wariant do testu: „E-S-A”) [ECHO-189; pole „Wymowa” w `E01_elevenlabs_kwestie.txt`]; ton jak obecny plik, by pasował do S06-002…008 | 113 | ok. 56 |

**Grupa B — warunkowe, tylko jeśli odsłuch potwierdzi ucięcie (B-128):**

| ID | Postać, głos | Tekst wg scenariusza | Tekst dla generatora (spec) | Wymowa | Znaki | Kredyty |
|---|---|---|---|---|---|---|
| E01-S06-001 | dyżurna, Ania | „Marta -- masz pilny na wewnętrznym. Numer trzy.” | [raised voice across a large room, businesslike, urgent but not alarmed] Marta -- masz pilny na wewnętrznym. Numer trzy. | bez trudności | 120 | ok. 60 |
| E01-S06-002 | Marta, Alicja | „Kowalska, słucham.” | [crisp, professional, picking up the phone] Kowalska, słucham. | bez trudności | 62 | ok. 31 |
| E01-S06-003 | Marta, Alicja | „Kiedy?” | [alert, short, listening] Kiedy? | bez trudności | 32 | ok. 16 |
| **Razem B** | | | | | **214** | **ok. 106** |

**Grupa C — tylko po decyzji właściciela (decyzja 4):**

| ID | Postać, głos | Tekst wg scenariusza | Tekst dla generatora | Uwagi | Znaki | Kredyty |
|---|---|---|---|---|---|---|
| E01-S06-005 | Tomek, Maciej | „Co?” | [uneasy, low, short] Co? (znaczniki = propozycja) | nowe wykonanie z niepokojem zamiast pliku 031 ze sceny 3 | 24 | ok. 12 |

Bez zmian (nagrania dobre, pomiar w sek. 5): S06-004, S06-007, S06-008. Kwestii Q25 w tej scenie nie ma.

**Suma scena 8 (1 próba):** A ok. 56 kredytów; A + B ok. 162; A + B + C ok. 174. Przy 3 próbach: ok. 169 / 486 / 522.
