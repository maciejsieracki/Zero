# ZERO — E01 ADAM — SCENA P2 / BLOK PRZESZLOSCI P2 — podzial na ujecia (UJ08)

> **Nota (ZERO-E01-UJECIA-014, 2026-12-07):** w filmie: scena 7. Obowiązuje karta `docs/produkcja/wideo/KARTY_UJEC_P2.md`, sek. A0 (przegląd po scenach 0–6 i T−10: GPT do obrazów, pełna sala, rekwizyty, czasy mowy z pomiaru, muzyka Q18 B, ECHO-111) — przy sprzeczności z tym planem rozstrzyga karta [`DECYZJE_karty_ujec.md`; ECHO-141, ECHO-171, ECHO-180, ECHO-182, ECHO-201].

Temat: ZERO-UJECIA-007-blok-p2 (ECHO-044). Rola: Operator (model Sonnet 5.5, ECHO-042). Data: 2026-11-28; zrodla i hashe sprawdzone ponownie 2026-12-03.
Status: plan podzialu na ujecia w sekundach (ms zostaja na pozniej, ECHO-044 pkt 4) z warstwa wykonania aktorskiego (ECHO-047, S-J7). Niczego nie wygenerowano, nie wywolano API ani MCP, nie zalozono kont ani kluczy. Brak rankingu i wyboru narzedzia (ECHO-027); plan jest niezalezny od narzedzia (ECHO-046 pkt 4, ECHO-048).

**Zastrzezenie nadrzedne.** Kanon tresci = scenariusz E01 (rzad 1). Polskie kwestie sa przepisane doslownie (G2). Angielskie brzmienie kwestii jest wylacznie PROPOZYCJA (ECHO-003). Wszystko, czego nie ma w scenariuszu (kadry bez postaci, przejscia, oddech, pozycje L/P, dzwieki zdarzen, tembr i akcent glosu, mimika), jest oznaczone PROPOZYCJA, PROPOZYCJA REZYSERSKA albo ZALOZENIE i nie jest kanonem (G3). Czasy sa policzone z tresci, nie dociagniete do czasu deklarowanego; rozbieznosc jest jawna (sek. 4 i 7). **Zastrzezenie wykonania (ECHO-047 pkt 4):** model nie gwarantuje identycznego tembru i akcentu w kolejnych klipach; polska sciezka dubbingowa daje kontrole.

---

## 1. Naglowek

| Pole | Wartosc |
|---|---|
| ID | UJ08 (temat ZERO-UJECIA-007-blok-p2) |
| Data | 2026-11-28 |
| Sekwencja | SCENA P2 / BLOK PRZESZLOSCI P2, odcinek E01 ADAM (SCEN L423-L528; naglowek bloku L423-L424, scena od L427); wg kolejnosci scenariusza po Scenie 5 (SCEN L369-L419), przed Scena 6 (SCEN L531) |
| Miejsce | INT. LABORATORIUM UW / MIESZKANIE -- PRZESZLOSC (SCEN L428): laboratorium, "późny wieczór" (L434); potem mala kuchnia, "Inny dzień" (L495-L497); Vera ma okolo 35 lat (L429) |
| Postacie w sekwencji | Vera Strand (ok. 35 l., SCEN L429), Marek Dabrowski (w kwestiach: DĄBROWSKI; w didaskaliach: Marek; wiek w P2: SCEN nie podaje, RZ-04), Aga (mala, "może 4-5 lat", SCEN L511). Nikt wiecej w kadrze (SCEN) |
| Czas wg scenariusza (etykieta CZAS) | `[CZAS: ok. 4 min]` (SCEN L427) = 240 s |
| Czas wg tabeli rozpiski | 4 min 00 s = 240 s (ROZP L1528 i L578 "PRZYJĘTY CZAS P2: 240s"); deklaracja w tej samej sekcji: "CZAS P2: 93s" (ROZP L574); suma pol "Czas ujęcia" siedmiu ujec rozpiski: 113 s (AN3 R-16) |
| Czas wg ANALIZA-001 | 4 min (AN1 d1, wiersz P2: start 17:15, koniec 21:15; AN1T L16); PROPOZYCJA analizy d4: 3,5 min, zalezna od scalenia polowek (AN1 d4, E01-03) |
| Czas tego podzialu | 125 s w 30 ujeciach (suma i rozbicie: sek. 4.3; liczby wyliczone skryptem pomocniczym w scratchpadzie) |

### 1.1 Zrodla i skroty (tylko odczyt; SHA-256 policzone w dniu 2026-12-03)

Hierarchia (zlecenie): SCEN (rzad 1) > ECHO (decyzje wlasciciela) > dokumenty produkcyjne i raport ANALIZA-003 (rzad 4). Sprzecznosci zrodel sa zapisane z dwoma cytatami i nie sa rozstrzygane (G3).

| Skrot | Plik | SHA-256 |
|---|---|---|
| SCEN | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (SCENA P2: L423-L528; zgodny z `MANIFEST.sha256`) | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` |
| MANIF | `scenariusze/MANIFEST.sha256` | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` |
| AN1 | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` |
| AN1T | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md` | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` (rzad 4) | `f5a9a43c127a00d64f3a1889ce390a4808cbc87c864141cef6cf61a7b153dbe1` |
| ROZP | archiwum `ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` (sekcja P2: L484-L578; tabela: L1528) | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` |
| BEAT | archiwum `ZERO_produkcja_flow/ZERO_E01_BlokP2_beaty_7s_ENG.md` (BEAT 0-24; w AN3: BP2) | `e83d2855963f30d078ea2ca1f4ac5193697b839146a665a59b9539e0940288dd` |
| NOTA | archiwum `ZERO_E01_produkcja/01_nota_rezyserska.md` | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` |
| POST | `.../02_charakterystyki_postaci.md` | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` |
| OPIS | `.../03_opisy_wizualne_scen.md` (identyczny hash z kopia wgrana przez wlasciciela) | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` |
| DZW | `.../04_dzwiek_i_muzyka.md` (identyczny z wgranym) | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` |
| INS | `.../05_inserty_closeup.md` (identyczny z wgranym; brak wpisu dla P2) | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` |
| PRZ | `.../06_przejscia_scen.md` (identyczny z wgranym) | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` |
| POD | `.../07_podtekst_dialogowy.md` (identyczny z wgranym) | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` |
| NTECH | `.../08_noty_techniczne.md` | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` |
| PROD2 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` (wzor formatu; L72 wiersz "Jezyk mowy", L102 Z8) | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` |
| ECHO | `autobot/DECYZJE.md` (ECHO-003, 020, 027, 036, 037, 040, 041, 044, 046, 047, 048; plik zywy, hash z chwili odczytu) | `ab5e996342eeec12b140e6bafc550de9ed73349be6a33e0ab8517d80db32cf1e` |

Katalog archiwum: `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/` (poza repozytorium; tylko odczyt). Pliki OPIS, DZW, INS, PRZ, POD z archiwum i wgrane przez wlasciciela maja identyczne SHA-256 (porownane). ECHO-020 (widz wie od E01, ze Vera jest matka Agi) dotyczy tej sekwencji: Aga mowi "Mamma!" (SCEN L514); notatka w NOTA i BEAT zakladajaca niewiedze widza jest sprzeczna z ECHO-020 (RZ-11).

### 1.2 Znaczniki pochodzenia i konwencje

| Znacznik | Znaczenie |
|---|---|
| [SCEN] | tresc z tekstu scenariusza (rzad 1) z numerem linii |
| [ROZP] / [BEAT] / [OPIS] / [INS] / [DZW] / [PRZ] / [POD] / [NTECH] / [NOTA] | szczegol z dokumentu produkcyjnego (rzad 4); nie jest kanonem |
| PROPOZYCJA | propozycja rezyserska lub brzmienie EN; nie jest kanonem; wymaga akceptacji wlasciciela |
| PROPOZYCJA REZYSERSKA | element spoza scenariusza w warstwie wykonania (tembr, mimika, oddech, niedoskonalosc mowy); nie jest kanonem |
| ZALOZENIE | wartosc przyjeta na potrzeby planu, do zmierzenia; zrodla milcza |
| BRAK DANYCH | zrodla milcza; rozstrzygna arkusze (sek. 8) albo odpowiedz wlasciciela (sek. 7.3) |

- **Typy ujec:** `z postaciami` (w kadrze Vera i/lub Dabrowski i/lub Aga), `insert` (detal bez postaci), `bez postaci`, `ekran-grafika`. W tej sekwencji wystepuja typy `z postaciami` i `insert`.
- **Czas:** sekundy calkowite liczone od poczatku sekwencji (0 = pierwsza klatka); kazdy "krok" w sek. 3.4 trwa najwyzej 3 s; ujecie ma najmniej 3 s (ZALOZENIE planu, jak w UJ03). Przejscia wewnatrz sekwencji to twarde ciecie (0 s), chyba ze zapisano inaczej (SCEN L495 "Cięcie." jest jedynym wpisem; reszta: ZALOZENIE).
- **Tempo mowy:** laboratorium 2,5 slowa/s, mieszkanie 3,0 slowa/s (dolna i gorna granica ROZP L5 "~2,5–3 słowa/sekundę"). Uzasadnienie: w laboratorium mowa naukowa z namyslem (SCEN L446 "patrzy, milczy przez chwilę", L472 "cicho"), w kuchni potoczna i automatyczna (SCEN L502 "nie odrywając wzroku od papieru", L516 "automatycznie, bez zastanowienia"). Czas ujecia dialogowego = wejscie (lub pauza) + mowa + reakcja, zaokraglone w gore do pelnej sekundy, najmniej 3 s (sek. 4.2); do mowy brana jest dluzsza z wersji PL (kanon) i EN (PROPOZYCJA), bo klip z mowa EN musi sie w ujeciu zmiescic. Test wrazliwosci tempa: sek. 4.4.
- **Pozycje L/P:** SCEN ich nie podaje (BRAK DANYCH). PROPOZYCJA stala dla tej sekwencji, ciaglosc z UJ03: w kadrze Vera i Dabrowski: Vera po LEWEJ, Dabrowski po PRAWEJ; w ujeciach pojedynczych Vera patrzy w prawo, Dabrowski w lewo (os 180 stopni). Kuchnia: Vera przy kuchence po LEWEJ, Marek przy stole po PRAWEJ, wyjscie do pokoju w glebi kadru po PRAWEJ (PROPOZYCJA; LK-02).
- **Cytaty:** znak " / " w cytacie kanonu oznacza koniec linii w SCEN (tekst bez zmian). Fragmenty w cudzyslowie z oznaczeniem pliku sa cytatami doslownymi.
- **Jezyk w tekscie roboczym:** polski bez diakrytykow; kanon polski cytowany doslownie z diakrytykami; prompty i dialogi EN do wklejenia po angielsku.
- **Wykonanie (ECHO-047):** sek. 3D (glos, per kwestia) i 3E (obraz, per ujecie z postacia); kazdy wpis w dwoch formach: opis do promptu EN i rezyseria dla polskiej sciezki dubbingowej.

---

## 2. Lista zdarzen i kwestii sekwencji (wyciagnieta od zera ze scenariusza)

Podstawa kontroli pelnosci. Kolumna "Ujecie" wskazuje, gdzie pozycja trafia w sek. 3. Frazy kanonu w cudzyslowie sa doslowne. Wskazowki przy nazwie mowcy (np. "(wskazując na równanie)") sa didaskaliami kwestii i trafiaja do tego samego ujecia co kwestia. Etykieta `[CZAS: ok. 4 min]` (L427) jest oznaczeniem metrazu, nie zdarzeniem w obrazie.

| ID | Linie SCEN | Tresc (kanon doslownie) | Ujecie |
|---|---|---|---|
| Z01 | 423-424 | Naglowek bloku: `BLOK PRZESZŁOŚCI (2) -- WARSZAWA, KILKA LAT PO PRZYJEŹDZIE` (miejsce i czas bloku; wszystko miedzy liniami `---`) | UJ8-01 |
| Z02 | 427-428 | Naglowek: `SCENA P2  [CZAS: ok. 4 min]` / `INT. LABORATORIUM UW / MIESZKANIE -- PRZESZŁOŚĆ` | UJ8-01 |
| Z03 | 429 | `(VERA MA OKOŁO 35 LAT)` | UJ8-01 |
| Z04 | 431 | `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."` | UJ8-01 |
| Z05 | 432 | "Vera swobodniejsza, pewniejsza. Polski prawie bez akcentu." (wskazowka dla wszystkich ujec z Vera) | UJ8-02...UJ8-18, UJ8-20...UJ8-30 |
| Z06 | 434-436 | "Laboratorium, późny wieczór. Vera i Marek przy tej samej tablicy. / On pisze, ona poprawia, on kiwa głową. Para, która przez kilkanaście / lat nauczyła się myśleć razem." | UJ8-02 |
| Z07 | 438 | "Na tablicy: wspólny schemat. Dwa kolory pisma -- jej i jego." | UJ8-01, UJ8-02 |
| K01 | 440-443 | VERA (wskazując na równanie): "Tu jest problem. Wektor przy tej sekwencji nie jest / wystarczająco selektywny -- zadziała na XY, ale też / na część XX z anomalią chromosomową." | UJ8-03 |
| K02 | 445-447 | DĄBROWSKI (patrzy, milczy przez chwilę): "Masz rację. Diabeł tkwi w wariancie rs1799945." | UJ8-04 |
| K03 | 449-450 | VERA: "Właśnie. Więc musimy --" | UJ8-05 |
| K04 | 452-453 | DĄBROWSKI: "-- wbudować drugi filtr. Tak." | UJ8-06 |
| Z08 | 455 | "Kończą zdania wzajemnie. Nie zauważają, że to robią." | UJ8-05, UJ8-06 |
| Z09 | 457-458 | "Vera siada. Marek siada obok. Blisko -- ale to jest normalne, / tyle razy siedzieli tak przy tej tablicy." | UJ8-07 |
| K05 | 460-461 | DĄBROWSKI (patrząc na schemat): "Wiesz, co jest w tym niezwykłe?" | UJ8-08 |
| K06 | 463-464 | VERA: "Co?" | UJ8-09 |
| K07 | 466-468 | DĄBROWSKI: "Że zaczęłaś ten projekt jako doktorantka i teraz / ty wyjaśniasz mi rzeczy, których ja nie widziałem." | UJ8-10 |
| Z10 | 470 | "Vera patrzy na niego. On patrzy na tablicę." | UJ8-11 |
| K08 | 472-473 | VERA (cicho): "Pracowałam nad tym od wielu lat." | UJ8-12 |
| K09 | 475-476 | DĄBROWSKI: "Dlatego mówię." (tekst wg ECHO-209) | UJ8-13 |
| Z11 | 478 | "Chwila ciszy. On odwraca się. Ich twarze blisko." | UJ8-13 (patrz RZ-13), UJ8-14 |
| Z12 | 480-481 | "Coś jest w tej ciszy -- nie po raz pierwszy, widz to czuje. / Ale ani jedno, ani drugie nie robi nic." | UJ8-14 |
| Z13 | 483 | "Marek wstaje. Zbiera papiery." | UJ8-15, UJ8-16 |
| K10 | 485-486 | DĄBROWSKI: "Jest późno. Jutro o ósmej mamy radę wydziału." | UJ8-16 |
| K11 | 488-489 | VERA: "Będę na ósmą. Dobranoc." (tekst wg ECHO-209) | UJ8-17 |
| Z14 | 491 | "Wychodzi. On patrzy za nią przez chwilę." | UJ8-17 (wyjscie), UJ8-18 |
| Z15 | 492 | "Potem patrzy na tablicę. Na dwa kolory pisma." | UJ8-19 |
| Z16 | 495 | "Cięcie. Mieszkanie. Inny dzień." | przejscie UJ8-19 -> UJ8-20 (sek. 5) |
| Z17 | 497 | "Mała kuchnia. Vera przy kuchence, Marek czyta przy stole." | UJ8-20 |
| Z18 | 498-500 | "Przy ścianie -- krzesełko dziecięce. Puste -- dziecko gdzieś / w pokoju, słychać zabawę. Codzienność, która się zrosła / z codziennością i nie pamięta początku." | UJ8-20 |
| K12 | 502-503 | DĄBROWSKI (nie odrywając wzroku od papieru): "Vera -- gdzie jest wydruk z serii trzeciej?" | UJ8-21 |
| K13 | 505-506 | VERA (miesza coś na kuchence): "Na twoim biurku, pod czerwonym segregatorem." | UJ8-22 |
| K14 | 508-509 | DĄBROWSKI: "Pod czerwonym. (wstaje, idzie) Już widzę." | UJ8-23 |
| Z19 | 509 | didaskalium w K14: "(wstaje, idzie)" (Marek wstaje od stolu i odchodzi) | UJ8-23 |
| Z20 | 511 | "Z pokoju: AGA (mała, może 4-5 lat) wybiega do kuchni." | UJ8-24 |
| K15 | 513-514 | AGA (po polsku, bez napisów): "Mamma! Pappa powiedział, że możemy jutro do parku!" [ECHO-318: zmiana SCEN, było „po norwesku -- napisy polskie”] | UJ8-25 |
| K16 | 516-517 | VERA (po polsku, automatycznie, bez zastanowienia): "Powiedział? To znaczy, że idziemy." [ECHO-318: zmiana SCEN, było „po norwesku”] | UJ8-26 |
| Z21 | 519 | didaskalium: AGA (do Marka, który wraca z wydrukiem) — Marek wraca z wydrukiem | UJ8-27 |
| K17 | 519-520 | AGA: "Pappaaaaa. Jutro park?" | UJ8-27 |
| K18 | 522-523 | DĄBROWSKI (po polsku, bierze ją na ręce): "Jutro park. Obiecuję." | UJ8-28 |
| Z22 | 525 | "Aga się śmieje." | UJ8-28, UJ8-29 |
| Z23 | 525-526 | "Vera patrzy na nich przez chwilę / z łyżką w ręce. Zwykła scena. Zupełnie zwykła." | UJ8-29, UJ8-30 |
| Z24 | 528 | "Koniec bloku przeszłości." | UJ8-30 (koniec sekwencji; przejscie wyjsciowe: sek. 5.2) |

Kontrola pelnosci: kazda pozycja listy (Z i K) ma co najmniej jedno ujecie w kolumnie "Ujecie" i odpowiedni wpis w sek. 3B (kolumny "akcja" i "kwestie"); liczba kwestii w sek. 4.1 jest wyliczona z tej samej listy.

---

## 3. TABELA UJEC

Ujecia sa ponumerowane w kolejnosci scenariusza (UJ8-01...). Tabela jest podzielona na czesci 3A, 3B, 3C (komplet pol ujecia), 3D i 3E (wykonanie aktorskie, ECHO-047) o wspolnym id; sek. 3.4 rozbija kazde ujecie na kroki po najwyzej 3 s. Czasy: sekundy od poczatku sekwencji. ROZP U1-U7 = ujecia rozpiski; BEAT 0-24 = beaty 7 s. W tej sekwencji kadry bez postaci ze zrodel to dwa inserty tablicy (UJ8-01 wg OPIS i SCEN L438; UJ8-19 wg SCEN L492); reszte stanowia PROPOZYCJE w sek. 6.2.

### 3A. Typ, czas, plan i kamera, obsada i pozycje

| id | typ | czas od-do (s) | dl. (s) | plan i kamera | obsada i pozycje (L/P: PROPOZYCJA) |
|---|---|---|---|---|---|
| UJ8-01 | insert | 0-3 | 3 | Insert na tablice z rownaniami: dwa kolory pisma obok siebie, kadr bez postaci, zanim zobaczymy Vere i Marka ([OPIS] L72 "Kadr otwierający: Tablice z równaniami — DWA kolory pisma obok siebie. INSERT na tablicę zanim zobaczymy Verę i Marka."; [SCEN] L438); kamera statyczna lub bardzo wolny dojazd (ZALOZENIE); na ekranie napis z L431 (sek. 5.3) | bez postaci; na tablicy wspolny schemat, dwa kolory pisma "jej i jego" (SCEN L438); ktory kolor jest czyj, narzedzie pisania i tresc rownan: BRAK DANYCH (tresc rownan nieczytelna lub abstrakcyjna: PROPOZYCJA; tekst w kadrze: AN3 R-45) |
| UJ8-02 | z postaciami | 3-7 | 4 | Plan szeroki laboratorium, kamera z reki ([BEAT] 0 "Wide shot laboratorium UW, późny wieczór"; [ROZP] U1 L492 "Plan średni, kamera z ręki"; rozbieznosc planu RZ-15); swiatlo: sztuczne biurowe, wieczor ([BEAT] L15) | Vera L i Marek P przy tablicy: on pisze, ona poprawia, on kiwa glowa (SCEN L435; BEAT 0) |
| UJ8-03 | z postaciami | 7-18 | 11 | Plan sredni tablicy z Vera wskazujaca rownanie ([BEAT] 1 "Medium shot tablicy z Verą wskazującą równanie"; [ROZP] U2 "Plan zbliżony naprzemiennie, z planami szerokimi tablicy") | Vera L, przy tablicy, wskazuje rownanie (SCEN L440); Dabrowski P-kadru (profil lub plecy), patrzy na tablice ([BEAT] 1) |
| UJ8-04 | z postaciami | 18-23 | 5 | Zblizenie (close-up) Dabrowskiego ([BEAT] 2 "Close-up Dąbrowskiego"; [ROZP] U2 8-15) | Dabrowski P-kadru, patrzy na tablice i milczy przez chwile (SCEN L446); Vera L-kadru, nieostro, kiwa glowa ([BEAT] 2) |
| UJ8-05 | z postaciami | 23-26 | 3 | Zblizona dwojka (close two-shot) przy tablicy ([BEAT] 3 "Close two-shot przy tablicy"; [ROZP] U2 15-17) | Vera L mowi szybko i urywa; Dabrowski P wchodzi jej w slowo ([BEAT] 3) |
| UJ8-06 | z postaciami | 26-30 | 4 | Zblizona dwojka ([BEAT] 4 "Close two-shot"; [ROZP] U2 17-24) | Dabrowski P konczy zdanie; Vera L; oboje patrza na tablice, nie zauwazaja, ze konczą zdania wzajemnie (SCEN L455) |
| UJ8-07 | z postaciami | 30-33 | 3 | Plan sredni, kamera statyczna ([BEAT] 5 "Medium shot"; [ROZP] U3 0-3 "Plan zbliżony, kamera statyczna"; rozbieznosc planu RZ-15) | Vera L siada przy tablicy, Marek P siada obok, blisko (SCEN L457); miejsca do siedzenia: BRAK DANYCH (LK-02) |
| UJ8-08 | z postaciami | 33-37 | 4 | Plan sredni Dabrowskiego patrzacego na tablice, nie na Vere ([BEAT] 6; [ROZP] U3 3-8) | Dabrowski P, siedzi, patrzy na schemat (SCEN L460); Vera L-kadru, patrzy na niego ([BEAT] 6) |
| UJ8-09 | z postaciami | 37-40 | 3 | Zblizenie (close-up) Very ([BEAT] 7; [ROZP] U3 8-10) | Vera (patrzy w prawo, na niego); Dabrowski poza kadrem lub nieostro P |
| UJ8-10 | z postaciami | 40-50 | 10 | Zblizenie (close-up) Dabrowskiego, patrzy na tablice, nie na Vere ([BEAT] 8; [ROZP] U3 10-18) | Dabrowski P (patrzy w lewo, na tablice); Vera L-kadru, nieostro, patrzy na niego ([BEAT] 8) |
| UJ8-11 | z postaciami | 50-53 | 3 | Plan zblizony na dwojke, cisza ([ROZP] U3 18-20; SCEN L470) | Vera L patrzy na niego; Dabrowski P patrzy na tablice (SCEN L470) |
| UJ8-12 | z postaciami | 53-58 | 5 | Zblizenie (close-up) Very ([BEAT] 9 "Cicho, poważnie"; [ROZP] U4 0-4 "Zbliżony na dwójkę") | Vera (patrzy w prawo); Dabrowski P-kadru, nieostro, patrzy na tablice ([BEAT] 9) |
| UJ8-13 | z postaciami | 58-62 | 4 | Zblizenie (close-up) Dabrowskiego ([BEAT] 10; [ROZP] U4 4-7); odwrocenie sie: RZ-13 | Dabrowski P; po kwestii odwraca sie ku Verze (SCEN L478); Vera L-kadru, nieostro |
| UJ8-14 | z postaciami | 62-66 | 4 | Plan zblizony na dwojke, twarze blisko, kamera statyczna ([ROZP] U4 7-11; [BEAT] 11 "Medium shot"; [BEAT] L155 "Cisza w Beacie 10–11: najważniejszy moment sceny — nie rozegrać dramatycznie") | Vera L i Dabrowski P, twarze blisko, zadne nic nie robi (SCEN L478-L481) |
| UJ8-15 | z postaciami | 66-69 | 3 | Plan sredni Marka wstajacego ([ROZP] U4 11-14; [BEAT] 11 koniec) | Dabrowski P wstaje i zbiera papiery (SCEN L483); Vera L siedzi, w kadrze lub nieostro |
| UJ8-16 | z postaciami | 69-74 | 5 | Plan sredni Marka zbierajacego papiery, odwroconego ([BEAT] 12; [ROZP] U4 14-17) | Dabrowski P, odwrocony, zbiera papiery; Vera L przy tablicy ([BEAT] 12) |
| UJ8-17 | z postaciami | 74-78 | 4 | Zblizenie (close-up) Very, wstaje i wychodzi z kadru ([BEAT] 13 "Close-up Very. Spokojnie, wstaje"; [ROZP] U4 17-19) | Vera L-kadru, wstaje, wychodzi (kierunek wyjscia: BRAK DANYCH; PROPOZYCJA: w lewo, poza kadr) |
| UJ8-18 | z postaciami | 78-81 | 3 | Plan sredni Dabrowskiego patrzacego za Vera ([BEAT] 14; [ROZP] U4 17-19 "Marek patrzy za nią") | Dabrowski P, patrzy w lewo, w strone wyjscia Very (SCEN L491); Vera poza kadrem |
| UJ8-19 | insert | 81-84 | 3 | Insert na tablice: dwa kolory pisma, kadr bez postaci, spojrzenie Dabrowskiego ([SCEN] L492 "Potem patrzy na tablicę. Na dwa kolory pisma."; [BEAT] 14 koniec; [ROZP] U4 L534 "potem na tablicę — dwa kolory pisma") | bez postaci; tablica z UJ8-01, ten sam stan (ciaglosc: PC-01) |
| UJ8-20 | z postaciami | 84-88 | 4 | Plan szeroki malej kuchni, kamera statyczna ([BEAT] 15 "Wide shot małej kuchni"; [ROZP] U5 "Plan średni, kamera statyczna"; rozbieznosc planu RZ-15); ciepłe światło kuchni ([BEAT] L16) | Vera L przy kuchence (miesza), Marek P przy stole (czyta papier), krzesełko dziecięce puste przy ścianie (strona: BRAK DANYCH), dziecko poza kadrem (SCEN L497-L499) |
| UJ8-21 | z postaciami | 88-92 | 4 | Plan sredni Marka przy stole ([BEAT] 16; [ROZP] U6 "Plan zbliżony na Dąbrowskiego") | Dabrowski P, siedzi, nie odrywa wzroku od papieru (SCEN L502); Vera L, przy kuchence, nieostro w tle |
| UJ8-22 | z postaciami | 92-96 | 4 | Plan sredni Very przy kuchence ([BEAT] 17; [ROZP] U6 "potem na Verę") | Vera L, miesza (SCEN L505); Dabrowski poza kadrem lub nieostro P; wstaje wg BEAT 17, wg SCEN dopiero w K14 (RZ-14) |
| UJ8-23 | z postaciami | 96-100 | 4 | Plan sredni Dabrowskiego wstajacego i odchodzacego do pokoju, przez ramie ([BEAT] 18; [ROZP] U6 10-14 "Wstaje, idzie.") | Dabrowski P wstaje od stolu, idzie w glab kadru po PRAWEJ (kierunek: PROPOZYCJA, LK-02); Vera L, miesza |
| UJ8-24 | z postaciami | 100-103 | 3 | Plan sredni z kamera podazajaca za dzieckiem ([BEAT] 19; [ROZP] U7 "Plan pełny/średni, kamera śledzący dziecko") | Aga wybiega z pokoju do kuchni (SCEN L511); Vera L przy kuchence, w kadrze lub tle; Marek poza kadrem (poszedl po wydruk) |
| UJ8-25 | z postaciami | 103-108 | 5 | Zblizona dwojka Aga-Vera ([BEAT] 20 "Close two-shot Aga–Vera"; [ROZP] U7 2-7) | Aga P-kadru (chwyta fartuch mamy wg BEAT 20: poza SCEN), Vera L-kadru, przy kuchence z lyzka (BEAT 20) |
| UJ8-26 | z postaciami | 108-111 | 3 | Zblizenie (close-up) Very ([BEAT] 21; [ROZP] U7 7-12) | Vera (patrzy w prawo, w dol, na Age); Aga nieostro P-kadru; po kwestii Aga odwraca sie do taty ([BEAT] 21) |
| UJ8-27 | z postaciami | 111-114 | 3 | Plan sredni: Marek wraca z wydrukiem, Aga biegnie do niego ([BEAT] 22; [ROZP] U7 12-18) | Dabrowski P wchodzi z wydrukiem (SCEN L519); Aga biegnie do niego; Vera L-kadru w tle |
| UJ8-28 | z postaciami | 114-118 | 4 | Zblizona dwojka Marek-Aga na rekach ([BEAT] 23 "Close two-shot Marek–Aga na rękach"; [ROZP] U7 18-23) | Dabrowski P bierze Age na rece (SCEN L522); Aga na rekach, smieje sie (SCEN L525) |
| UJ8-29 | z postaciami | 118-121 | 3 | Plan szeroki: troje w jednym kadrze ([OPIS] L74 "Kluczowy kadr: ... szeroki plan: troje w jednym kadrze, Marek z Agą na rękach, Vera z łyżką"; SCEN L525-L526) | Vera L z lyzka w reku, Marek P z Aga na rekach; kuchnia jak w UJ8-20 |
| UJ8-30 | z postaciami | 121-125 | 4 | Plan sredni Very przy kuchence, spojrzenie na nich ([BEAT] 24 "Medium shot Very przy kuchence ... Koniec bloku"; [ROZP] U7 23-28) | Vera L przy kuchence, z lyzka w reku, patrzy w prawo na Marka i Age (SCEN L525-L526); sekwencja konczy sie na tym kadrze |

### 3B. Akcja, kwestie, dzwiek

Kwestie: mowca; PL = kanon doslownie; EN = PROPOZYCJA (z [BEAT], rzad 4, G2). Dzwiek wspolny: laboratorium (UJ8-01...UJ8-19) "cisza robocza, szum wentylacji" ([BEAT] L20); mieszkanie (UJ8-20...UJ8-30) "dźwięki kuchni, dziecięca zabawa w tle z pokoju" ([BEAT] L21; [SCEN] L498-L499 "słychać zabawę"). Muzyka: SCEN dla P2 milczy; w klipie brak ([BEAT] L22 "Brak muzyki"; PROD2 L102 Z8 "brak muzyki w klipach"), natomiast [DZW] L25 przewiduje delikatny temat przeszlosci i [DZW] L49 opisuje ten temat: rozbieznosc RZ-16, wybor: Q-07. SFX zdarzen = ZALOZENIE, jesli nie wskazano zrodla.

| id | akcja | kwestie | dzwiek |
|---|---|---|---|
| UJ8-01 | [SCEN] naglowek bloku "BLOK PRZESZŁOŚCI (2) -- WARSZAWA, KILKA LAT PO PRZYJEŹDZIE" (L423), naglowek sceny "INT. LABORATORIUM UW / MIESZKANIE -- PRZESZŁOŚĆ" i "(VERA MA OKOŁO 35 LAT)" (L428-L429); napis `"WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."` (L431; Z04); tablica: "wspólny schemat. Dwa kolory pisma -- jej i jego." (L438); [OPIS] L72 insert przed pokazaniem postaci | brak (nikt nie mowi) | cisza robocza, szum wentylacji ([BEAT] L20); SFX: brak; muzyka: brak w klipie (RZ-16); cisza: bez mowy |
| UJ8-02 | [SCEN] "Laboratorium, późny wieczór. Vera i Marek przy tej samej tablicy." "On pisze, ona poprawia, on kiwa głową." (L434-L435); "Vera swobodniejsza, pewniejsza." (L432); [BEAT] 0 pracuja razem | brak (nikt nie mowi) | szum wentylacji; SFX: dzwiek pisania i ocierania po tablicy (narzedzie: BRAK DANYCH; ZALOZENIE); muzyka: brak; cisza: bez mowy |
| UJ8-03 | [SCEN] Vera wskazuje rownanie i wskazuje problem selektywnosci wektora (L440-L443); [BEAT] 1 Dabrowski patrzy na tablice | VERA (wskazując na równanie) PL: "Tu jest problem. Wektor przy tej sekwencji nie jest / wystarczająco selektywny -- zadziała na XY, ale też / na część XX z anomalią chromosomową." / EN: "Here's the problem. The vector at this sequence isn't selective enough — it'll work on XY, but also on some XX with chromosomal anomaly." | szum wentylacji; glos Very; SFX: stuk lub dotkniecie tablicy przy wskazywaniu (ZALOZENIE); muzyka: brak; cisza: brak |
| UJ8-04 | [SCEN] Dabrowski patrzy i milczy przez chwile, potem przyznaje racje (L446-L447); [BEAT] 2 Vera kiwa glowa | DĄBROWSKI (patrzy, milczy przez chwilę) PL: "Masz rację. Diabeł tkwi w wariancie rs1799945." / EN: "You're right. The devil's in variant rs1799945." | szum wentylacji; glos Dabrowskiego; SFX: brak; muzyka: brak; cisza: ok. 1 s bez mowy przed kwestia (SCEN L446 "przez chwilę", ZALOZENIE) |
| UJ8-05 | [SCEN] Vera zaczyna zdanie i urywa, Dabrowski wchodzi w slowo (L450, L453); "Kończą zdania wzajemnie" (L455); [BEAT] 3 | VERA PL: "Właśnie. Więc musimy --" / EN: "Exactly. So we need to —" | szum wentylacji; glos Very; SFX: brak; muzyka: brak; cisza: brak (zdanie urwane, SCEN L450 "--") |
| UJ8-06 | [SCEN] Dabrowski konczy zdanie Very (L453); oboje patrza na tablice, nie zauwazaja, ze to robia (L455; [BEAT] 4) | DĄBROWSKI PL: "-- wbudować drugi filtr. Tak." / EN: "— build in a second filter. Yes." | szum wentylacji; glos Dabrowskiego; SFX: brak; muzyka: brak; cisza: ok. 1 s po kwestii (oboje patrza na tablice, ZALOZENIE) |
| UJ8-07 | [SCEN] "Vera siada. Marek siada obok. Blisko -- ale to jest normalne, tyle razy siedzieli tak przy tej tablicy." (L457-L458); [BEAT] 5 | brak (nikt nie mowi) | szum wentylacji; SFX: dwa krzesla, szelest ubran (ZALOZENIE); muzyka: brak; cisza: bez mowy |
| UJ8-08 | [SCEN] Dabrowski patrzy na schemat i pyta, co jest niezwykle (L460-L461); [BEAT] 6 Vera patrzy na niego | DĄBROWSKI (patrząc na schemat) PL: "Wiesz, co jest w tym niezwykłe?" / EN: "You know what's remarkable about this?" | szum wentylacji; glos Dabrowskiego; SFX: brak; muzyka: brak; cisza: brak |
| UJ8-09 | [SCEN] Vera odpowiada pytaniem (L463-L464); [BEAT] 7 "Krótkie. Spokojne." | VERA PL: "Co?" / EN: "What?" | szum wentylacji; glos Very; SFX: brak; muzyka: brak; cisza: ok. 2 s bez mowy po kwestii (reakcja, ZALOZENIE) |
| UJ8-10 | [SCEN] Dabrowski mowi, ze zaczela projekt jako doktorantka, a teraz ona tlumaczy jemu (L466-L468); [BEAT] 8 patrzy na tablice, nie na Vere | DĄBROWSKI PL: "Że zaczęłaś ten projekt jako doktorantka i teraz / ty wyjaśniasz mi rzeczy, których ja nie widziałem." / EN: "That you started this project as a doctoral student, and now you're explaining things to me that I didn't see." | szum wentylacji; glos Dabrowskiego; SFX: brak; muzyka: brak; cisza: brak |
| UJ8-11 | [SCEN] "Vera patrzy na niego. On patrzy na tablicę." (L470) | brak (nikt nie mowi) | szum wentylacji; SFX: brak; muzyka: brak; cisza: 3 s bez mowy (cala dl. ujecia) |
| UJ8-12 | [SCEN] Vera odpowiada cicho (L472-L473); [BEAT] 9 "Cicho, poważnie"; Dabrowski patrzy na tablice | VERA (cicho) PL: "Pracowałam nad tym od wielu lat." / EN: "I've been working on this for many years." | szum wentylacji; glos Very (cicho); SFX: brak; muzyka: brak; cisza: brak |
| UJ8-13 | [SCEN] Dabrowski odpowiada (L475-L476); [SCEN] "On odwraca się." (L478) po kwestii (RZ-13) | DĄBROWSKI PL: "Dlatego mówię." (tekst wg ECHO-209) / EN: "That's why I'm saying it." | szum wentylacji; glos Dabrowskiego; SFX: brak; muzyka: brak; cisza: brak |
| UJ8-14 | [SCEN] "Chwila ciszy. On odwraca się. Ich twarze blisko." (L478); "Coś jest w tej ciszy -- nie po raz pierwszy, widz to czuje. Ale ani jedno, ani drugie nie robi nic." (L480-L481) | brak (nikt nie mowi) | szum wentylacji; SFX: brak; muzyka: brak (DZW L25: temat w montazu, Q-07); cisza: 4 s bez mowy, "nie rozegrać dramatycznie" ([BEAT] L155) |
| UJ8-15 | [SCEN] "Marek wstaje. Zbiera papiery." (L483); [ROZP] U4 11-14 | brak (nikt nie mowi) | szum wentylacji; SFX: krzeslo odsuwane, szelest papierow (ZALOZENIE); muzyka: brak; cisza: bez mowy |
| UJ8-16 | [SCEN] Dabrowski konczy wieczor, przypomina o radzie wydzialu (L485-L486); [BEAT] 12 zbiera papiery, odwrocony; Vera przy tablicy | DĄBROWSKI PL: "Jest późno. Jutro o ósmej mamy radę wydziału." / EN: "It's late. Tomorrow at eight we have the faculty council." | szum wentylacji; glos Dabrowskiego; SFX: szelest papierow (ZALOZENIE); muzyka: brak; cisza: brak |
| UJ8-17 | [SCEN] Vera odpowiada i wychodzi (L488-L489, L491); [BEAT] 13 spokojnie, wstaje | VERA PL: "Będę na ósmą. Dobranoc." (tekst wg ECHO-209) / EN: "I'll be there at eight. Good night." | szum wentylacji; glos Very; SFX: krzeslo, kroki, drzwi (ZALOZENIE; ROZP U4 L536 "z 2s ciszą po wyjściu Very"); muzyka: brak; cisza: brak |
| UJ8-18 | [SCEN] "On patrzy za nią przez chwilę." (L491); [ROZP] U4 L534; cisza po wyjsciu | brak (nikt nie mowi) | szum wentylacji; SFX: brak; muzyka: brak; cisza: 3 s bez mowy (w tym ok. 2 s ciszy po wyjsciu, ROZP L536) |
| UJ8-19 | [SCEN] "Potem patrzy na tablicę. Na dwa kolory pisma." (L492) | brak (nikt nie mowi) | szum wentylacji (cichnie na koncu laboratorium: ZALOZENIE); SFX: brak; muzyka: brak (RZ-16); cisza: bez mowy |
| UJ8-20 | [SCEN] "Cięcie. Mieszkanie. Inny dzień." (L495); "Mała kuchnia. Vera przy kuchence, Marek czyta przy stole." (L497); krzesełko dziecięce puste przy ścianie, słychać zabawę (L498-L499); [BEAT] 15 | brak (nikt nie mowi) | dzwieki kuchni (kuchenka, lyzka o garnek: ZALOZENIE), dzieciece odglosy zabawy z pokoju w tle ([BEAT] L21; SCEN L499); muzyka: brak w klipie; cisza: brak |
| UJ8-21 | [SCEN] Dabrowski pyta o wydruk nie odrywajac wzroku od papieru (L502-L503); [BEAT] 16 | DĄBROWSKI (nie odrywając wzroku od papieru) PL: "Vera -- gdzie jest wydruk z serii trzeciej?" / EN: "Vera — where's the printout from series three?" | dzwieki kuchni, zabawa w tle; glos Dabrowskiego; SFX: szelest papieru (ZALOZENIE); muzyka: brak; cisza: brak |
| UJ8-22 | [SCEN] Vera odpowiada, mieszajac na kuchence (L505-L506); [BEAT] 17 | VERA (miesza coś na kuchence) PL: "Na twoim biurku, pod czerwonym segregatorem." / EN: "On your desk, under the red binder." | dzwieki kuchni (mieszanie), zabawa w tle; glos Very; SFX: lyzka o garnek (ZALOZENIE); muzyka: brak; cisza: brak |
| UJ8-23 | [SCEN] Dabrowski powtarza, wstaje i idzie (L508-L509); [BEAT] 18 odchodzi do pokoju przez ramie | DĄBROWSKI PL: "Pod czerwonym. (wstaje, idzie) Już widzę." / EN: "Red binder. Got it." | dzwieki kuchni, zabawa w tle; glos Dabrowskiego; SFX: krzeslo odsuwane, kroki (ZALOZENIE); muzyka: brak; cisza: brak |
| UJ8-24 | [SCEN] "Z pokoju: AGA (mała, może 4-5 lat) wybiega do kuchni." (L511); [BEAT] 19 zywa, radosna | brak (nikt nie mowi) | dzwieki kuchni; SFX: bieg dziecka po podlodze (ZALOZENIE), zabawa z pokoju cichnie; muzyka: brak; cisza: brak |
| UJ8-25 | [SCEN] Aga mowi mamie o parku (L513-L514); [BEAT] 20 chwyta fartuch mamy (poza SCEN), Vera z lyzka | AGA (po polsku, bez napisów; ECHO-318, było „po norwesku -- napisy polskie”): "Mamma! Pappa powiedział, że możemy jutro do parku!" (EN tylko jako opis dla generatora: "Mamma! Pappa said we can go to the park tomorrow!") | dzwieki kuchni; glos Agi; SFX: brak; muzyka: brak; cisza: brak |
| UJ8-26 | [SCEN] Vera odpowiada automatycznie po polsku (L516-L517; ECHO-318, było „po norwesku”); [BEAT] 21; Aga odwraca sie do taty | VERA (po polsku, automatycznie, bez zastanowienia; bez napisów; ojciec polskiego pochodzenia): "Powiedział? To znaczy, że idziemy." (EN tylko jako opis dla generatora: "He did? Then we're going.") | dzwieki kuchni; glos Very; SFX: brak; muzyka: brak; cisza: brak |
| UJ8-27 | [SCEN] Marek wraca z wydrukiem; Aga biegnie do niego i pyta (L519-L520); [BEAT] 22 | AGA (do Marka, który wraca z wydrukiem) PL: "Pappaaaaa. Jutro park?" / EN: "Pappa! Park tomorrow?" (jezyk kwestii: SCEN milczy, RZ-09) | dzwieki kuchni; glos Agi; SFX: kroki Marka, szelest wydruku (ZALOZENIE); muzyka: brak; cisza: brak |
| UJ8-28 | [SCEN] Dabrowski bierze Age na rece i obiecuje (L522-L523); "Aga się śmieje." (L525); [BEAT] 23 | DĄBROWSKI (po polsku, bierze ją na ręce) PL: "Jutro park. Obiecuję." / EN: "Park tomorrow. I promise." (SCEN: "po polsku", BEAT: po angielsku, RZ-08) | dzwieki kuchni; glos Dabrowskiego; SFX: smiech dziecka (SCEN L525); muzyka: brak; cisza: brak |
| UJ8-29 | [SCEN] "Aga się śmieje. Vera patrzy na nich przez chwilę z łyżką w ręce." (L525-L526); [OPIS] L74 kluczowy kadr | brak (nikt nie mowi) | dzwieki kuchni; SFX: smiech dziecka cichnie (ZALOZENIE); muzyka: brak; cisza: bez mowy |
| UJ8-30 | [SCEN] "Vera patrzy na nich przez chwilę z łyżką w ręce. Zwykła scena. Zupełnie zwykła." (L525-L526); "Koniec bloku przeszłości." (L528); [BEAT] 24 | brak (nikt nie mowi) | dzwieki kuchni (cichna), zabawa; SFX: brak; muzyka: brak w klipie (RZ-16; Q-07); cisza: ok. 1 s bez mowy na koncu ujecia (ZALOZENIE) |

### 3C. Przejscie wyjsciowe, zrodlo, uwagi ciaglosci

Przejscia wewnatrz sekwencji: SCEN L495 opisuje jedno (lab -> kuchnia: "Cięcie."); pozostale w SCEN i dokumentach rzedu 4 nie sa opisane (BRAK DANYCH); zakladamy twarde ciecie (CUT), ZALOZENIE. Przejscie ostatniego ujecia: sek. 5.2. Liczby slow i czasy kwestii: tylko w sek. 4.1. Elementy ciaglosci: PC-01 tablica (dwa kolory pisma, ten sam stan we wszystkich ujeciach laboratorium); PC-02 papiery Marka (od UJ8-15); PC-03 wydruk z serii trzeciej (od powrotu Marka, UJ8-27); PC-04 lyzka w rece Very (UJ8-20...UJ8-30); PC-05 wyglad epoki (Vera ok. 35 l., Dabrowski, Aga 4-5 l.; arkusze postaci, sek. 8).

| id | przejscie wyjsciowe | zrodlo (SCEN; rozpiska; beat) | uwagi ciaglosci |
|---|---|---|---|
| UJ8-01 | CUT do UJ8-02 (ZALOZENIE); wejscie do sekwencji: sek. 5.1 | SCEN L423-L432, L438; OPIS L72; BEAT 0 (czesc) | PC-01: dwa kolory pisma; napis (sek. 5.3: tresc i miejsce RZ-02, Q-02, Q-03); barwa P2 w SCEN nie podana, BEAT L17 "pośrednia — cieplejsza niż Oslo, chłodniejsza niż dzisiejsza Warszawa" (rzad 4; w SCEN L185 to wskazowka P1) |
| UJ8-02 | CUT do UJ8-03 (ZALOZENIE) | SCEN L434-L436; ROZP U1 0-4 (L494); BEAT 0 | czas 4 s = ROZP U1; BEAT 0 ok. 7 s lacznie z insertem UJ8-01; ubior i fryzura Very i Dabrowskiego: BEAT L10-L11 (rzad 4), wiek Dabrowskiego: RZ-04; PC-01, PC-05 |
| UJ8-03 | CUT do UJ8-04 (ZALOZENIE) | SCEN L440-L443; ROZP U2 0-8 (L503); BEAT 1 | najdluzsza kwestia sekwencji; wykonanie EN 23 slowa; rs1799945 i selektywnosc wektora: tresc naukowa NIEPOTWIERDZONA (LK-08); dlugosc 11 s > ROZP 8 s (sek. 4.2) |
| UJ8-04 | CUT do UJ8-05 (ZALOZENIE) | SCEN L445-L447; ROZP U2 8-15 (L504); BEAT 2 | pauza ok. 1 s (ZALOZENIE: "przez chwilę" bez czasu); ROZP 7 s vs 5 s w tym podziale (kwestia 7 slow) |
| UJ8-05 | CUT do UJ8-06 (ZALOZENIE) | SCEN L449-L450, L455; ROZP U2 15-17 (L505); BEAT 3 | ujecie 3 s = minimum planu; zdanie urwane ("--") jest w SCEN; ciaglosc dzwieku miedzy UJ8-05 i UJ8-06: kwestia K04 zaczyna sie od razu po urwaniu |
| UJ8-06 | CUT do UJ8-07 (ZALOZENIE) | SCEN L452-L455; ROZP U2 17-24 (L506-L507); BEAT 4 | ROZP daje 7 s na K04 i kontynuacje, ten podzial 4 s (kwestia 4 slow PL, 6 EN); oboje patrza na tablice |
| UJ8-07 | CUT do UJ8-08 (ZALOZENIE) | SCEN L457-L458; ROZP U3 0-3 (L516); BEAT 5 | 3 s = ROZP U3 0-3; BEAT 5 ok. 7 s; wspolne siedzenie przy tablicy: pozycje krzesel BRAK DANYCH (LK-02) |
| UJ8-08 | CUT do UJ8-09 (ZALOZENIE) | SCEN L460-L461; ROZP U3 3-8 (L517); BEAT 6 | 4 s = czas z tresci (sek. 4.2); ROZP 5 s; "patrząc na schemat" (SCEN L460) = nie patrzy na Vere |
| UJ8-09 | CUT do UJ8-10 (ZALOZENIE) | SCEN L463-L464; ROZP U3 8-10 (L518); BEAT 7 | ujecie 3 s = minimum planu; ROZP 2 s |
| UJ8-10 | CUT do UJ8-11 (ZALOZENIE) | SCEN L466-L468; ROZP U3 10-18 (L519); BEAT 8 | "mi" (SCEN L468) vs "mnie" (ROZP L519): RZ-07; kwestia kluczowa dla podtekstu ([POD] L89-L90) |
| UJ8-11 | CUT do UJ8-12 (ZALOZENIE) | SCEN L470; ROZP U3 18-20 (L520) | ujecie bez mowy; 3 s = minimum planu (ROZP 2 s) |
| UJ8-12 | CUT do UJ8-13 (ZALOZENIE) | SCEN L472-L473; ROZP U4 0-4 (L529); BEAT 9 | "od wielu lat" (SCEN) vs "od trzech lat" (ROZP L529): RZ-06 |
| UJ8-13 | CUT do UJ8-14 (ZALOZENIE) | SCEN L475-L476, L478; ROZP U4 4-7 (L530); BEAT 10 | moment odwrocenia: SCEN po kwestii (L478), BEAT 10 przed lub w trakcie (RZ-13); ROZP 3 s |
| UJ8-14 | CUT do UJ8-15 (ZALOZENIE) | SCEN L478-L481; ROZP U4 7-11 (L531); BEAT 11 | "najważniejszy moment sceny" ([BEAT] L155); 4 s = ROZP U4 7-11; stan relacji pary: RZ-12, Q-10 |
| UJ8-15 | CUT do UJ8-16 (ZALOZENIE) | SCEN L483; ROZP U4 11-14 (L532); BEAT 11 koniec | PC-02: papiery; 3 s = ROZP U4 11-14 |
| UJ8-16 | CUT do UJ8-17 (ZALOZENIE) | SCEN L485-L486; ROZP U4 14-17 (L533); BEAT 12 | ROZP 3 s vs 5 s w tym podziale (kwestia 8 slow PL, 10 EN przy 2,5 sl/s) |
| UJ8-17 | CUT do UJ8-18 (ZALOZENIE) | SCEN L488-L489, L491; ROZP U4 17-19 (L534); BEAT 13 | ROZP 2 s vs 4 s; kierunek wyjscia Very: BRAK DANYCH |
| UJ8-18 | CUT do UJ8-19 (ZALOZENIE) | SCEN L491; ROZP U4 (L534, L536 "z 2s ciszą po wyjściu Very"); BEAT 14 | "przez chwilę" bez czasu: 3 s (ZALOZENIE; PK3 w sek. 6.2 moze poszerzyc oddech) |
| UJ8-19 | CUT do UJ8-20 po "Cięcie." (SCEN L495); PRZ nie opisuje przejscia wewnatrz bloku; PROPOZYCJE PTW-W1..W2 w sek. 5.4 | SCEN L492, L495; ROZP U4 L534; BEAT 14 koniec | PC-01: ta sama tablica co w UJ8-01; "Inny dzień" (L495): zmiana dnia bez znacznika czasu w obrazie (LK-07) |
| UJ8-20 | CUT do UJ8-21 (ZALOZENIE) | SCEN L497-L500; ROZP U5 (L543); BEAT 15 | 4 s = ROZP U5; BEAT 15 ok. 7 s; krzesełko puste: [BEAT] L154 "Dla widza to niespodzianka"; PC-04: lyzka; kuchnia i jej uklad: LK-02 |
| UJ8-21 | CUT do UJ8-22 (ZALOZENIE) | SCEN L502-L503; ROZP U6 0-5 (L552); BEAT 16 | ROZP 5 s vs 4 s (kwestia 7 slow) |
| UJ8-22 | CUT do UJ8-23 (ZALOZENIE) | SCEN L505-L506; ROZP U6 5-10 (L553); BEAT 17 | "Dąbrowski wstaje, idzie" w BEAT 17 vs w K14 w SCEN (RZ-14); w tym podziale wstaje w UJ8-23 |
| UJ8-23 | CUT do UJ8-24 (ZALOZENIE) | SCEN L508-L509; ROZP U6 10-14 (L554); BEAT 18 | "(wstaje, idzie)" jest w srodku kwestii (SCEN L509); ruch w UJ8-23 trwa po koncu kwestii (reakcja 1,5 s) |
| UJ8-24 | CUT do UJ8-25 (ZALOZENIE) | SCEN L511; ROZP U7 0-2 (L563); BEAT 19 | 3 s = minimum planu (ROZP 2 s); wiek Agi: RZ-10; Marek poza kadrem (poszedl po wydruk) |
| UJ8-25 | CUT do UJ8-26 (ZALOZENIE) | SCEN L513-L514; ROZP U7 2-7 (L564); BEAT 20 | bez napisów, po polsku (ECHO-318; było: napisy polskie, SCEN L513); "fartuch" tylko w BEAT 20 (poza SCEN, nie kanon); jezyk: RZ-08 |
| UJ8-26 | CUT do UJ8-27 (ZALOZENIE) | SCEN L516-L517; ROZP U7 7-12 (L565); BEAT 21 | ROZP 5 s vs 3 s; "automatycznie, bez zastanowienia" (SCEN L516) |
| UJ8-27 | CUT do UJ8-28 (ZALOZENIE) | SCEN L519-L520; ROZP U7 12-18 (L566); BEAT 22 | PC-03: wydruk w rece Marka; jezyk kwestii: RZ-09; ROZP 6 s vs 3 s |
| UJ8-28 | CUT do UJ8-29 (ZALOZENIE) | SCEN L522-L523, L525; ROZP U7 18-23 (L567); BEAT 23 | "po polsku" (SCEN L522) vs po angielsku (BEAT 23): RZ-08; Aga na rekach: pozycja i strona: BRAK DANYCH |
| UJ8-29 | CUT do UJ8-30 (ZALOZENIE) | SCEN L525-L526; OPIS L74 | kluczowy kadr [OPIS] (rzad 4): szeroki plan trojga; razem z UJ8-30 ok. 7 s wobec ROZP U7 23-28 = 5 s |
| UJ8-30 | wg kolejnosci SCEN (P2 -> Scena 6): `CUT TO` (PRZ L67-L70); PROPOZYCJE PTO-A..C w sek. 5.2, wybor: Q-09 | SCEN L525-L528; ROZP U7 23-28 (L568); BEAT 24 | PC-04: lyzka; ostatni kadr: Vera z lyzka, "Zwykła scena. Zupełnie zwykła." (SCEN L526) |

### 3D. Wykonanie: glos i wypowiedz (per kwestia; ECHO-047, S-J7)

Skrot: **PR** = PROPOZYCJA REZYSERSKA (nie kanon). Zrodla opisujace glos tych postaci: SCEN L432 (Vera: "Polski prawie bez akcentu"), didaskalia kwestii, [POD] L89-L92 (jedyny wpis podtekstu dla P2), [BEAT] L10-L12 (opis postaci). Tembr i akcent w wersji EN klipu: BRAK DANYCH w zrodlach, wszystkie wartosci ponizej to PR; wybor wlasciciela: Q-15, Q-16. Niedoskonalosci mowy (zaciecie, oddech, urwane zdanie) sa wpisane tylko tam, gdzie wynikaja ze SCEN (oznaczone [SCEN]); pozostale to PR i podlegaja Q-14. Wersje: **EN** = opis do promptu modelu (po angielsku), **PL** = rezyseria glosu dla polskiej sciezki dubbingowej (emocja, tempo, pauzy).

| postac | akcent | tembr i rejestr (PR) | podstawa |
|---|---|---|---|
| Vera (ok. 35 l.) | PL: "prawie bez akcentu" [SCEN L432]; EN klipu: lekki skandynawski slad (PR; SCEN akcentu EN nie okresla); K16: po polsku, bez napisów (ECHO-318; ojciec polskiego pochodzenia; było: norweski, jezyk ojczysty) | glos dojrzalej kobiety, srednio-niski rejestr, rowny, spokojny, bez uczniowskiej sztywnosci z P1 (BRAK DANYCH w zrodlach); przy tablicy rejestr rzeczowy, w kuchni rejestr prywatny i miekszy | SCEN L432 "swobodniejsza, pewniejsza"; BEAT L10 "pewniejsza niż w P1" |
| Dabrowski (ok. 41 l., RZ-04) | PL: standardowy; EN klipu: bez wyraznego akcentu lub lekki slad polski (decyzja: Q-16) | glos mezczyzny po czterdziestce, cieply, srednio-niski, "mniej roztrzepany, bardziej ugruntowany" [BEAT L11]; w laboratorium zamyslony, w kuchni cichszy i domowy | BEAT L11; SCEN L446 "patrzy, milczy przez chwilę" |
| Aga (4-5 l.) | K15: po polsku, bez napisów (ECHO-318; było: norweski [SCEN L513]); K17: po polsku jak nagranie (RZ-09) | glos dziecka, wysoki, jasny, zywy, tempo szybkie, niepelna dykcja malego dziecka (PR); "Pappaaaaa" przeciagniete [SCEN L520] | SCEN L511; BEAT L123 "Żywa, radosna" |

| id | wymowa i tempo (pauzy, akcenty zdaniowe, intonacja, oddech) | akcent, tembr, rejestr | stan emocjonalny i podtekst (zrodlo) | sytuacja | opis do promptu EN | rezyseria glosu PL (dubbing) |
|---|---|---|---|---|---|---|
| K01 | tempo 2,5 sl/s; akcent zdaniowy na "problem", "XY", "XX"; krotka pauza po "problem."; "--" = zawieszenie przed "zadziała" [SCEN L442]; intonacja opadajaca na koncu; oddech (PR) przed "zadziała" | Vera: PL prawie bez akcentu; EN lekki slad skandynawski (PR); rejestr rzeczowy | skupienie, pewnosc osoby, ktora widzi blad w konstrukcji i wie, jak go nazwac; podtekst: partnerka intelektualna ("ona poprawia", SCEN L435); [POD] nie opisuje tej kwestii (PR z SCEN) | pozno wieczorem, koniec dlugiej pracy (L434), mowi do Marka przy tablicy, wskazuje rownanie (L440) | Vera, at the board, points at an equation and speaks calmly and precisely, with a slight stress on "problem" and "XY", a brief pause after "problem", a short breath before "but also"; level confident voice, light Scandinavian accent in English | Rzeczowo i spokojnie, jak do rownego sobie. Tempo srednie. Akcent na "problem", krotkie zawieszenie przy "--", oddech po "selektywny". Bez dramatyzmu, bez pospiechu |
| K02 | tempo 2,5 sl/s; pauza ok. 1 s przed pierwszym slowem [SCEN L446 "milczy przez chwilę"]; akcent na "rację" i "Diabeł"; zdanie konczy sie lekkim opadnieciem, bez kropki dramatycznej | Dabrowski: PL standardowy; tembr cieply, nizszy; rejestr cichy, zamyslony | uznanie jej racji bez walki o pozycje; podtekst: szacunek, brak rywalizacji ([POD] L90 o K07 wskazuje ten sam kierunek) | patrzy na schemat, przetwarza argument, Vera obok kiwa glowa (BEAT 2) | Dabrowski studies the board in silence for a moment, then says quietly and warmly, "You're right", with a faint exhale before "The devil's in variant" and a slight stress on "devil" | Najpierw cisza, potem cicho i cieplo "Masz rację", lekki oddech przed "Diabeł tkwi". Przyznanie racji bez ironii |
| K03 | tempo 2,5 sl/s; "Właśnie." zywo, szybciej; "Więc musimy --" urwane w pol zdania [SCEN L450 "--"]; intonacja rosnaca na "musimy"; oddech wdech przed "Więc" | Vera: rejestr ozywiony | ozywienie, mysl biegnie szybciej niz slowa; podtekst: oboje maja ten sam tok mysli ([SCEN] L455; [POD] L92) | w trakcie rozumowania, mowi szybko, a Dabrowski wchodzi w slowo | Vera speaks quickly and eagerly, "Exactly. So we need to —", the sentence cut off mid-thought by the other voice; rising intonation on "need" | Zywo, odrobine szybciej: "Właśnie. Więc musimy --" i urwanie bez domykania. Nie konczyc intonacji |
| K04 | tempo 2,5 sl/s; wchodzi bez przerwy po urwaniu (dopelnienie jej zdania) [SCEN L453]; "Tak." krotkie, potwierdzajace; naturalna zgodnosc rytmu | Dabrowski: rejestr rowny | dokonczenie cudzej mysli bez zauwazenia tego; podtekst: bliskosc intelektualna ([SCEN] L455 "Nie zauważają, że to robią"; [POD] L92) | oboje patrza na tablice, nie na siebie | Dabrowski finishes her sentence at once, calmly, "— build in a second filter. Yes.", eyes on the board, no sign that he notices he is finishing her thought | Gladko, bez zdziwienia, jakby to byla jedna mysl: "-- wbudować drugi filtr. Tak." Rytm ciagly z poprzednia kwestia |
| K05 | tempo 2,5 sl/s; pytanie z lekka intonacja rosnaca; akcent na "niezwykłe"; delikatnie zwolnione tempo (PR) | Dabrowski: rejestr zamyslony, lekko zawieszony | refleksja, preludium do uznania jej pozycji; podtekst: [POD] L89-L90 (zdanie K05-K07 laczy sie z podtekstem K07) | siedzi obok niej, patrzy na schemat, nie na nia ([SCEN] L460) | Dabrowski, looking at the schematic and not at her, asks slowly and thoughtfully, "You know what's remarkable about this?", gently rising intonation, stress on "remarkable" | Zamyslenie, tempo nieco wolniejsze, akcent na "niezwykłe", lekko rosnaca intonacja pytania. Nie patrzy na nia |
| K06 | jedno slowo, krotko; tempo naturalne; intonacja pytajaca lekko rosnaca; lekki oddech przed odpowiedzia (PR) | Vera: rejestr spokojny | ciekawosc bez napiecia ([BEAT] 7 "Krótkie. Spokojne."); podtekst: zaufanie do niego | siedzi blisko, patrzy na niego | Vera asks a single calm word, "What?", turning her face towards him, short and open, no tension | Krotko i spokojnie, "Co?", lekko w gore, bez nacisku |
| K07 | tempo 2,5 sl/s; pauza po "doktorantka"; akcent na "ty" i "ja nie widziałem"; opadajaca intonacja na koncu; cichy wydech po zakonczeniu | Dabrowski: rejestr cichy, szczery | oddaje jej intelektualna wyzszosc, bez problemu z ta zmiana rol; podtekst wprost w [POD] L90: "Dąbrowski oddaje jej intelektualną wyższość ... On jej nie pomniejsza. Przynajmniej nie teraz." | siedzi, patrzy na tablice, nie na nia ([BEAT] 8); mowi do niej z uznaniem | Dabrowski, eyes on the board, speaks quietly and sincerely, with a pause after "doctoral student", stress on "you" and on "didn't see", and ends on a soft falling tone; a small breath afterwards; no irony | Cicho i szczerze, bez ironii. Krotka pauza po "doktorantka". Akcent na "ty" i "ja nie widziałem", opadajaco. Cichy oddech na koncu |
| K08 | tempo 2,5 sl/s; "cicho" [SCEN L472]; mowa wolniejsza i spokojniejsza; pauza po "tym"; akcent na "wielu" | Vera: rejestr przyciszony, poważny ([BEAT] 9 "Cicho, poważnie") | spokojna duma i przypomnienie wlasnego wkladu; podtekst: nie skarga, lecz fakt (PR); [BEAT] 9 | patrzy na niego; on patrzy na tablice | Vera speaks softly and gravely, a little slower, "I've been working on this for many years", with a short pause after "this" and weight on "many"; steady gaze at him | Cicho i powaznie, nieco wolniej. Krotka pauza po "tym". Akcent na "wielu". Bez zalu, bez dumy na pokaz |
| K09 | tempo 2,5 sl/s; "Wiem." krotkie, potwierdzajace; mikropauza; "Dlatego mówię." miekko, opadajaco | Dabrowski: rejestr cichy, blisko | potwierdzenie, ze jej pracowitosc jest dla niego oczywista; podtekst: powod, dla ktorego mowi (SCEN L476); poprzedza chwile ciszy [SCEN L478-L481] | po tych slowach odwraca sie ku niej (SCEN L478; RZ-13) | Dabrowski answers quietly, "I know." then, after a half-beat, "That's why I'm saying it", gently and with warmth, falling tone, voice dropping as he finishes | Cicho i cieplo. "Wiem." krotko, mikropauza, "Dlatego mówię." miekko, opadajaco, glos gasnie |
| K10 | tempo 2,5 sl/s; mowa praktyczna, odrobine szybsza (PR); akcent na "późno" i "ósmej"; bez pauz | Dabrowski: rejestr zwykly, zawodowy | powrot do spraw praktycznych po ciszy ([SCEN L480-L481]); podtekst: unik przed zblizeniem (PR; AN1 E01-03 czyta ciszę jako "nie po raz pierwszy") | zbiera papiery, odwrocony, Vera przy tablicy | Dabrowski, turned away and gathering papers, says in a plain practical tone, a touch brisker, "It's late. Tomorrow at eight we have the faculty council", with stress on "late" and "eight" | Rzeczowo, nieco szybciej niz dotad. Akcent na "późno" i "ósmej". Ton przytomny, lekko uciekajacy w obowiazki |
| K11 | tempo 2,5 sl/s; "Wiem." krotkie, spokojne; "Idę." cicho, opadajaco (PR) | Vera: rejestr spokojny, zamkniety | zgoda i wycofanie sie z chwili; podtekst: nic nie zostaje powiedziane (SCEN L481; AN1 E01-03) | wstaje i wychodzi ([BEAT] 13 "Spokojnie, wstaje") | Vera says quietly and evenly, "I know. I'm going.", rising from her chair, a short exhale on "I'm going", no emphasis | Spokojnie i zamknieto. "Wiem." krotko, "Idę." ciszej i opadajaco. Bez dramatyzmu |
| K12 | tempo 3,0 sl/s; mowa zajeta, na pol uwagi; myslnik "--" = krotka pauza po "Vera"; intonacja pytajaca; wzrok na papierze | Dabrowski: rejestr domowy, cichszy | codziennosc "zrosnieta z codziennoscia" ([SCEN] L499-L500); podtekst: pewnosc, ze ona wie, gdzie jest wszystko (PR) | siedzi przy stole, nie odrywa wzroku od papieru ([SCEN] L502) | Dabrowski, eyes still on the paper, asks absently and casually, "Vera — where's the printout from series three?", a short pause after "Vera", mild questioning tone, half his attention elsewhere | Mimochodem, na pol uwagi. Krotka pauza po "Vera". Domowy, cichszy ton, bez nacisku |
| K13 | tempo 3,0 sl/s; odpowiedz natychmiastowa, automatyczna; akcent na "twoim" i "czerwonym"; opadajaca intonacja | Vera: rejestr domowy, miekki; PL prawie bez akcentu (L432) | pewna odpowiedz osoby, ktora wie wszystko o jego papierach; podtekst: wspolne zycie ([SCEN] L499-L500) | stoi przy kuchence i miesza ([SCEN] L505) | Vera, stirring at the stove without turning, answers instantly and automatically, "On your desk, under the red binder", with weight on "your" and "red", falling tone | Od razu, odruchowo, z lekkim akcentem na "twoim" i "czerwonym". Miekko, po domowemu |
| K14 | tempo 3,0 sl/s; powtorzenie "Pod czerwonym." z lekka zmiana intonacji (potwierdzenie), "(wstaje, idzie)" w srodku [SCEN L509]; "Już widzę." szybciej, oddalajac sie od mikrofonu (PR) | Dabrowski: rejestr domowy | domowa rutyna; podtekst: ufnosc w jej pamiec (PR) | wstaje od stolu i idzie do pokoju | Dabrowski repeats "Red binder.", then rises and walks off, adding "Got it." a little faster over his shoulder, voice moving slightly away | Powtorzenie "Pod czerwonym." jak pokiwanie glowa, potem wstaje i idzie: "Już widzę." nieco szybciej, glos oddala sie |
| K15 | tempo 3,0 sl/s (liczone z tekstu PL); mowa dziecka bardzo szybka, jednym tchem; akcent na "Mamma!" i "jutro"; wykrzyknik; oddech po "parku" | Aga: glos dziecka 4-5 l.; po polsku, bez napisów (ECHO-318; było: norweski [SCEN L513]) | radosna ekscytacja; podtekst: pewnosc, ze tata obiecal ([BEAT] 19 "Żywa, radosna") | wbiega do kuchni, chwyta fartuch mamy (BEAT 20; PR) | Aga, a small child, bursts in breathless and thrilled, calling "Mamma!" first and then rushing the rest in one breath, stress on "Mamma" and "tomorrow", spoken in Polish | Dziecieca radosc, jednym tchem. Mocny akcent na "Mamma!" i "jutro", krotki oddech po "parku". (po polsku, bez napisów; ECHO-318) |
| K16 | tempo 3,0 sl/s; odpowiedz odruchowa, bez namyslu [SCEN L516]; "Powiedział?" z lekkim zdziwieniem, "To znaczy, że idziemy." ciepło, krotko | Vera: po polsku, bez napisów (ECHO-318; było: norweski [SCEN L516]), rejestr czuly | automatyzm opiekunki; podtekst (PROPOZYCJA): ufnosc w slowo Marka i naturalny ton matki (SCEN L516; BEAT 21); stan cywilny pary scenariusz w P2 nie podaje, bez rozstrzygania (G3) | stoi przy kuchence, patrzy na Age, nie przerywa mieszania | Vera answers the child at once, without thinking, in Polish, "He did? Then we're going.", a warm and matter-of-fact tone, a small smile in the voice | Odruchowo i czule, bez zastanowienia. "Powiedział?" lekko zdziwiona, "To znaczy, że idziemy." cieplo i krotko |
| K17 | tempo 3,0 sl/s plus przeciagniecie "Pappaaaaa" ok. 1 s [SCEN L520]; rosnaca intonacja, szybkie "Jutro park?"; oddech po bieganiu (PR) | Aga: jezyk BRAK DANYCH (RZ-09); glos dziecka | blagalna radosc; podtekst: szuka potwierdzenia od taty ([SCEN] L519 "do Marka") | biegnie do taty, ktory wraca z wydrukiem | Aga runs to her father and calls out, drawing out the "Pappaaaaa" with eager rising pitch, then quickly, "Park tomorrow?", slightly out of breath | Przeciagle "Pappaaaaa", potem szybkie, blagajace "Jutro park?" z intonacja w gore, lekko zdyszana |
| K18 | tempo 3,0 sl/s; "Jutro park." powtorzone dla pewnosci; "Obiecuję." wolniej i cieplej, opadajaco; smiech dziecka [SCEN L525] | Dabrowski: PL ("po polsku", SCEN L522); rejestr cieply, ojcowski | obietnica ojca; podtekst: prostota i szczerosc ([BEAT] 23 "ciepło") | bierze Age na rece ([SCEN] L522) | Dabrowski lifts the child into his arms and says warmly, "Park tomorrow. I promise.", repeating the first words to reassure her, slowing on "promise", falling tone, the child laughing | Cieplo, jak do dziecka: "Jutro park." pewnie, "Obiecuję." wolniej i miekko, opadajaco. Smiech Agi pod koniec |

### 3E. Wykonanie: obraz (per ujecie z postacia; ECHO-047, S-J7)

Czasy w kolumnie "mimika" liczone od poczatku danego ujecia (s); poczatek i koniec mowy z sek. 4.1 (znaczniki czasu kwestii sa te same co w 3D). Wszystko w tej tabeli, czego nie ma w SCEN (mimika, gest, oddech), to PR; zrodlo ruchu glownego (SCEN lub BEAT) podano w 3A i 3B. Ujecia bez mowy: kolumna "rezyseria PL" opisuje oddech i cisze dla sciezki dubbingowej (bez tekstu).

| id | mimika z czasem (oczy, brwi, usta, wzrok, oddech) | gest i postawa | opis do promptu EN | rezyseria dla sciezki PL (emocja, tempo, pauzy, oddech) |
|---|---|---|---|---|
| UJ8-02 | 0-4 s: Vera i Marek patrza na tablice, brwi lekko sciagniete w skupieniu, usta zamkniete; oddech spokojny; Marek kiwa glowa ok. 2-3 s [SCEN L435] | Marek pisze, Vera poprawia reka [SCEN L435]; wyprostowana, swobodna postawa pewnej siebie kobiety [SCEN L432] | Wide shot of a university laboratory late in the evening: Vera on the left and Marek on the right work together at a blackboard, he writes, she corrects, he nods; both absorbed, relaxed, breathing calmly | Bez mowy. Spokojny, rowny oddech obojga, cisza robocza; napiecie zero, skupienie |
| UJ8-03 | 0-0,5 s: Vera patrzy na rownanie; 0,5-9,7 s: mowi, brwi unosza sie na "problem", oczy sledza rownanie i na chwile (ok. 1 s) wracaja do Marka (PR), usta wyraznie artykuluja, krotki wdech przed "zadziała" (PR); po 9,7 s: usta zamkniete, wzrok na Marku, oczekuje | Vera wskazuje rownanie reka [SCEN L440]; druga reka opuszczona; postawa wyprostowana, pewna | Medium shot: Vera at the board points at an equation, explains it precisely and calmly, eyebrows rising slightly on the key word, her gaze moving from the formula to Marek and back; a short breath mid-sentence; when she finishes she waits, lips closed, watching him | Glos wg K01 (3D). Oddech po "selektywny"; po zakonczeniu ok. 1 s ciszy bez mowy, spokojny wydech |
| UJ8-04 | 0-1,0 s: Marek milczy, patrzy na tablice, oczy przesuwaja sie po schemacie, brwi lekko sciagniete [SCEN L446]; 1,0-3,8 s: mowi, brwi unosza sie na "Masz rację", kacik ust lekko w gore (PR); po 3,8 s: oddech, wzrok na tablicy; Vera nieostro: kiwa glowa ok. 3,8 s [BEAT 2] | Marek stoi lub siedzi nieruchomo, reka z papierem lub bez (BRAK DANYCH); Vera obok kiwa glowa | Close-up of Marek studying the board in silence, brows slightly furrowed, eyes tracing the formula; then he concedes, brows lifting, the corner of his mouth easing; out of focus beside him Vera gives a small nod | Glos wg K02. Najpierw ok. 1 s ciszy i oddech, potem przyznanie racji bez ironii; po kwestii cichy wydech |
| UJ8-05 | 0-0,5 s: Vera wdech, oczy zywe; 0,5-2,5 s: mowi szybko, brwi uniesione, usta otwarte na "musimy" i urwane [SCEN L450]; po 2,5 s: usta lekko otwarte, wzrok na tablicy, Marek zaczyna otwierac usta (PR) | Vera przed tablica, reka w gore w polowie gestu (PR), cialo zwrocone ku tablicy; Marek P wychyla sie lekko do przodu | Close two-shot at the board: Vera speaks eagerly and quickly, eyes bright, brows raised, her sentence breaking off mid-thought as Marek, beside her, already draws breath to finish it | Glos wg K03; zdanie urwane bez domkniecia intonacji; oddech zywy, szybki |
| UJ8-06 | 0-0,2 s: Marek zaczyna od razu; 0,2-2,6 s: mowi, wzrok na tablicy, brwi proste, usta wyraznie artykuluja; po 2,6 s: oboje w skupieniu, Vera kiwa glowa, Marek wydech; brak kontaktu wzrokowego [SCEN L455] | oboje blisko siebie przed tablica, ramiona prawie sie stykaja (PR); Marek moze wskazac miejsce na schemacie (PR) | Close two-shot at the board: Marek completes her sentence without pause, eyes on the formula, Vera nodding in agreement; neither looks at the other nor seems to notice they are finishing each other's thoughts | Glos wg K04; rytm ciagly z K03; po kwestii ok. 1 s wspolnej ciszy, rowny oddech |
| UJ8-07 | 0-1,5 s: Vera siada, wzrok na tablicy; 1-2,5 s: Marek siada obok, wzrok na schemacie; mimika neutralna, bez usmiechu (normalnosc, SCEN L457); oddech spokojny, wolniejszy | blisko siebie, barki prawie sie stykaja [SCEN L457 "Blisko"]; swobodne siadanie, bez sztucznej uwagi na bliskosc | Medium shot: Vera sits down at the board, Marek sits next to her, close, completely at ease; neutral faces, calm breathing, no self-consciousness about the closeness | Bez mowy. Oddech wolniejszy, szelest krzesel i ubran, ciche westchnienie zmeczenia po dlugim dniu (PR) |
| UJ8-08 | 0-0,5 s: Marek patrzy na schemat; 0,5-2,9 s: mowi, brwi lekko uniesione na "niezwykłe", wzrok na tablicy, nie na Vere [SCEN L460]; po 2,9 s: nadal na tablicy, usta zamkniete; Vera L-kadru patrzy na niego | Marek siedzi, glowa lekko uniesiona ku schematowi, dlon moze spoczywac na papierach (PR) | Medium shot of Marek looking at the schematic, not at Vera, asking thoughtfully, brows lightly raised; at the edge of the frame Vera watches him | Glos wg K05; po kwestii pauza ok. 1 s; oddech zamyslony |
| UJ8-09 | 0-0,3 s: Vera odwraca twarz ku niemu; 0,3-0,7 s: mowi, brwi lekko uniesione, oczy otwarte; potem czeka: usta lekko rozchylone, oddech wstrzymany na krotko (PR) | siedzi blisko, glowa lekko przechylona w jego strone (PR) | Close-up of Vera turning toward him and asking one calm word, brows slightly raised, eyes open and trusting, lips parted as she waits, a held breath | Glos wg K06; po kwestii ok. 2 s ciszy i oczekiwania, oddech wstrzymany na chwile |
| UJ8-10 | 0-0,5 s: Marek patrzy na tablice; 0,5-8,5 s: mowi, wzrok caly czas na tablicy [BEAT 8], po "doktorantka" krotka pauza, kacik ust lekko cieplejszy przy "ty wyjaśniasz" (PR), brwi opuszczaja sie lekko na "nie widziałem"; po 8,5 s: wydech, milknie; Vera L-kadru patrzy na niego | siedzi nieruchomo, dlonie spokojne; postawa otwarta, bez obrony [POD L90] | Close-up of Marek, eyes fixed on the board, speaking quietly and sincerely, a small pause after "doctoral student", a hint of warmth at the corner of his mouth, brows lowering on "didn't see"; he exhales and falls silent | Glos wg K07; pauza po "doktorantka"; opadajaca intonacja; po kwestii cichy wydech i ok. 1 s ciszy |
| UJ8-11 | 0-1,5 s: Vera patrzy na niego, oczy miekkie, usta zamkniete, oddech przytrzymany [SCEN L470]; Marek patrzy na tablice, mimika neutralna; 1,5-3 s: nic sie nie zmienia, Vera trzyma spojrzenie | oboje nieruchomo, siedza blisko [SCEN L457-L458] | Two-shot in silence: Vera looks at him with soft eyes, lips closed, holding her breath; Marek keeps looking at the board; nothing moves | Bez mowy. Cisza, ledwie slyszalny oddech Very |
| UJ8-12 | 0-0,5 s: wdech; 0,5-3,7 s: mowi cicho, wzrok na nim, brwi proste, oczy powazne [BEAT 9], pauza po "tym"; po 3,7 s: usta zamkniete, wzrok trzyma; Marek nieostro, patrzy na tablice | nieruchoma poza, ramiona rozluznione, minimalny ruch glowy | Close-up of Vera speaking softly and gravely, steady gaze on him, brows level, a brief pause mid-sentence; afterwards her lips close and she holds his gaze; Marek out of focus keeps looking at the board | Glos wg K08; po "tym" mikropauza; po kwestii ok. 1 s ciszy; bez zalu i bez dumy na pokaz |
| UJ8-13 | 0-0,5 s: Marek patrzy na tablice; 0,5-3,3 s: mowi; po 3,3 s: zaczyna odwracac twarz ku Verze [SCEN L478], brwi rozluznione, oczy lagodne; oddech wolniejszy | ruch glowy powolny, ramiona w bezruchu | Close-up of Marek answering quietly and warmly, then slowly turning his face toward her, brows relaxed, eyes gentle, breathing slowing | Glos wg K09; po kwestii cisza, oddech wolniejszy; ruch glowy bez dzwieku |
| UJ8-14 | 0-1 s: Vera i Marek twarze blisko, oczy spotykaja sie (PR); 1-3 s: nikt sie nie rusza, oddech cichy i nieco plytszy (PR), mikromimika minimalna, bez usmiechu i bez gestu [SCEN L481]; 3-4 s: oboje trzymaja chwile | brak dotyku; ramiona i dlonie spokojne; "nie rozegrać dramatycznie" [BEAT L155] | Close two-shot, faces near each other, eyes meeting; a long still silence with barely visible breathing; neither moves, neither speaks, expressions restrained and quiet | Bez mowy. Cisza, oddechy ledwie slyszalne; bez muzyki w klipie (Q-07) |
| UJ8-15 | 0-0,5 s: Marek odrywa wzrok od Very; 0,5-1,5 s: wstaje; 1,5-3 s: zbiera papiery, wzrok na papierach, mimika neutralna, oddech normalny; Vera L-kadru patrzy w dol na stol | Marek wstaje i zbiera papiery [SCEN L483]; Vera siedzi | Medium shot of Marek rising from his seat and gathering papers, eyes on the papers, neutral face; Vera, seated at the edge of the frame, looks down at the table | Bez mowy. Odglosy: krzeslo, papiery; oddech normalny |
| UJ8-16 | 0-0,3 s: Marek odwrocony zbiera papiery; 0,3-4,3 s: mowi, nie patrzy na Vere, brwi proste; po 4,3 s: konczy zbieranie; Vera L: patrzy na niego, brwi lekko uniesione, usta zamkniete [BEAT 12] | odwrocony plecami lub profilem, zajety papierami; Vera przy tablicy | Medium shot of Marek turned away, gathering papers, saying in a plain practical tone that it is late and there is a council in the morning, not looking at Vera; she watches him, lips closed | Glos wg K10; ton rzeczowy, lekko uciekajacy w obowiazki; oddech krotki po kwestii |
| UJ8-17 | 0-0,5 s: wdech; 0,5-2,1 s: mowi, wzrok krotko na nim, potem w dol (PR), brwi proste; po 2,1 s: wstaje, odwraca sie i wychodzi z kadru; ostatnie ok. 0,5 s: kadr pusty | wstaje spokojnie, bez pospiechu [BEAT 13]; postawa wyprostowana, zamknieta | Close-up of Vera, calm and even, answering "I know", glancing at him briefly and then down, then rising and leaving the frame without hurry; her face stays composed | Glos wg K11; "Idę." ciszej; wydech przy wstawaniu; kroki oddalajace sie |
| UJ8-18 | 0-1,5 s: Marek patrzy w lewo za wychodzaca Vera [SCEN L491], brwi lekko uniesione, usta zamkniete, oddech wstrzymany krotko (PR); 1,5-3 s: wzrok zatrzymuje sie, powoli wraca ku przodowi | stoi z papierami w reku, nieruchomo; ramiona opuszczone | Medium shot of Marek watching Vera leave, brows slightly raised, lips closed, a held breath; his gaze lingers on the empty doorway, then slowly turns away | Bez mowy. Cisza po wyjsciu (ok. 2 s, ROZP L536), cichy wydech Marka |
| UJ8-20 | 0-4 s: Vera przy kuchence miesza, wzrok na garnku, usta zamkniete, oddech spokojny; Marek przy stole czyta, wzrok na papierze, brwi lekko sciagniete w czytaniu | codzienne, powtarzalne ruchy; Vera miesza lyzka (PC-04), Marek przewraca kartke (PR) | Wide shot of a small kitchen in the evening: Vera at the stove stirring, Marek at the table reading a paper, an empty child's chair against the wall, the sound of a child playing in the next room; ordinary, warm, unhurried | Bez mowy. Spokojny oddech, dzwieki kuchni, w tle zabawa dziecka |
| UJ8-21 | 0-0,3 s: wzrok na papierze; 0,3-2,6 s: mowi, nie podnosi wzroku [SCEN L502], brwi lekko sciagniete, krotka pauza po "Vera"; po 2,6 s: czeka, wzrok nadal na papierze | siedzi przy stole, jedna reka na papierze; Vera L nieostro w tle | Medium shot of Marek at the kitchen table, eyes on the paper, asking absently for the printout, brows slightly drawn from reading, a short pause after her name; he does not look up | Glos wg K12; pauza po "Vera"; ton domowy, mimochodem |
| UJ8-22 | 0-0,5 s: Vera miesza, wzrok na garnku; 0,5-2,8 s: odpowiada, nie odwracajac sie, kacik ust lekko cieply (PR); po 2,8 s: dalej miesza | miesza lyzka, drugie reka przy garnku lub blacie (PR) | Medium shot of Vera stirring at the stove, answering without turning, instantly and from memory, a faint warmth at the corner of her mouth; she goes on stirring | Glos wg K13; od razu, odruchowo; dzwiek lyzki o garnek |
| UJ8-23 | 0-0,5 s: wzrok na papierze; 0,5-1,8 s: mowi, wstaje [SCEN L509]; po 1,8 s: odchodzi, wzrok w kierunku pokoju, brwi rozluznione; Vera L w tle miesza | wstaje od stolu, odsuwa krzeslo, idzie w glab kadru (PROPOZYCJA kierunku: P); papier zostaje na stole lub w reku (BRAK DANYCH) | Medium shot over the shoulder as Marek rises from the table repeating the words and walks off toward the other room, eyes on where he is heading, brows relaxed; Vera keeps stirring in the background | Glos wg K14; krok i oddalanie sie glosu; oddech normalny |
| UJ8-24 | 0-1 s: Aga wybiega z pokoju, oczy blyszczace, usta rozchylone w usmiechu, brwi uniesione z podniecenia; 1-3 s: biegnie do Very, oddech szybki; Vera: 1-2 s odwraca glowe ku dziecku, lagodny usmiech (PR) | Aga biegnie, rece lekko uniesione; Vera przy kuchence, miesza lub przerywa na chwile | Medium shot, camera follows a small girl of four or five as she runs out of the next room into the kitchen, eyes shining, mouth open in a delighted smile, breathless; Vera at the stove turns her head toward her with a soft smile | Bez mowy. Dzwiek biegu dziecka, szybki oddech, radosne piski i smiech w tle (PR); zabawa z pokoju cichnie |
| UJ8-25 | 0-0,5 s: Aga chwyta fartuch [BEAT 20]; 0,5-3,8 s: mowi, patrzy w gore na mame, oczy szeroko, brwi uniesione; po 3,8 s: oddech; Vera patrzy w dol na Age, brwi lekko uniesione, polusmiech [SCEN L498-L500] | Aga trzyma sie fartucha, buja sie na piotach (PR); Vera z lyzka w reku (BEAT 20), glowa pochylona ku dziecku | Close two-shot of a small girl tugging her mother's apron and speaking breathlessly up at her in Norwegian, eyes wide, brows high, while Vera, spoon in hand, looks down at her with a soft half-smile | Glos wg K15 (norweski, napisy PL); oddech dziecka po "parku"; Vera cicho slucha |
| UJ8-26 | 0-0,3 s: patrzy na Age; 0,3-2,0 s: odpowiada, brwi lekko uniesione na "Powiedział?", ciepla mimika, usmiech ledwie widoczny w oczach (PR); po 2,0 s: wzrok idzie za Aga, ktora odwraca sie do taty [BEAT 21] | nie przerywa mieszania, lyzka w reku; postawa miekka | Close-up of Vera answering the child at once, without thinking, brows lifting slightly, a smile just visible in her eyes, her gaze then following the girl as she turns to her father | Glos wg K16 (norweski, napisy PL); naturalnosc, brak teatralnosci; oddech miekki |
| UJ8-27 | 0-0,5 s: Aga biegnie do taty; Marek wchodzi z wydrukiem; 0,5-2,5 s: Aga woła, przeciagajac "Pappaaaaa", oczy jasne, brwi w gore; po 2,5 s: Marek patrzy na nia, usmiech szerszy, brwi uniesione, schyla sie | Aga rozklada rece; Marek trzyma wydruk jedna reka, druga wolna do chwytu (PR) | Medium shot of a small girl running to her father as he comes back into the kitchen with a printout, calling out with a drawn-out cry, eyes bright, then asking eagerly; his smile widens as he bends to her | Glos wg K17; zdyszana; po kwestii radosny dzwiek, krok Marka |
| UJ8-28 | 0-0,3 s: Marek schyla sie i bierze Age na rece [SCEN L522]; 0,3-1,6 s: mowi, patrzy na nia, oczy cieple, usmiech; po 1,6 s: Aga smieje sie, oczy zmruzone, glowa lekko odchylona [SCEN L525]; Marek slucha jej smiechu | Marek trzyma Age przy sobie jedna reka na plecach, druga pod nia (PR); Aga obejmuje go za szyje (PR) | Close two-shot of Marek lifting the child into his arms and promising warmly, eyes soft, smiling at her; she bursts into laughter, eyes screwed up, head thrown back | Glos wg K18; po kwestii smiech Agi (dzwiek dziecka); oddech Marka lekko usmiechniety |
| UJ8-29 | 0-3 s: Aga smieje sie na rekach Marka; Marek usmiechniety; Vera L z lyzka, wzrok na nich, usta w spokojnym polusmiechu (PR); oddech rowny | Vera nieruchoma przy kuchence; Marek z Aga na rekach; trzy osoby w jednym kadrze [OPIS L74] | Wide shot, three figures in the kitchen: Marek holding a laughing child, Vera by the stove with a spoon in hand, watching them with a calm half-smile; an ordinary evening | Bez mowy. Smiech dziecka cichnie, dzwieki kuchni, oddech Very spokojny |
| UJ8-30 | 0-1 s: Vera patrzy na nich, oczy miekkie; 1-3 s: utrzymuje spojrzenie, polusmiech powoli zanika do spokoju (PR; "Zwykła scena", SCEN L526); 3-4 s: oddech, wzrok pozostaje; bez interpretacji w mimice | lyzka w reku, nieruchoma poza przy kuchence; kamera zostaje na twarzy | Medium shot of Vera at the stove, spoon in hand, looking toward Marek and the child; her soft half-smile fades slowly into stillness; she keeps looking, breathing calmly, with no hint of anything beyond the ordinary moment | Bez mowy. Cichy oddech, dzwieki kuchni cichna, ok. 1 s ciszy na koncu ujecia |

Vera patrzy na dziecko tulone przez ojca; ciepły, miękki uśmiech pojawia się w pierwszej sekundzie i jest utrzymany do końca ujęcia (ulga i czułość, bez żałoby).

### 3.4 Kroki czasowe (kazdy krok najwyzej 3 s)

Starty mowy z sek. 4.1 (czasy bezwzgledne od poczatku sekwencji, w sekundach). Przejscia miedzy krokami to ciaglosc obrazu w obrebie ujecia; ciecia miedzy ujeciami wg 3C.

| id | krok (s) | co sie dzieje w kroku | zrodlo |
|---|---|---|---|
| UJ8-01 | 0-3 | insert na tablice: wspolny schemat, dwa kolory pisma; napis na ekranie (ZALOZENIE: caly insert) | SCEN L431, L438; OPIS L72 |
| UJ8-02 | 3-6 | laboratorium wieczorem, Vera L i Marek P przy tablicy; on pisze, ona poprawia | SCEN L434-L435; BEAT 0 |
| UJ8-02 | 6-7 | Marek kiwa glowa; oboje pracuja razem, rowny oddech | SCEN L435; ROZP U1 |
| UJ8-03 | 7-10 | Vera przy tablicy wskazuje rownanie; K01 zaczyna sie ok. 7,5 s | SCEN L440; BEAT 1 |
| UJ8-03 | 10-13 | K01 trwa (miejsce akcentow: "problem", "XY", "XX") | SCEN L441-L443 |
| UJ8-03 | 13-16 | K01 trwa | SCEN L442-L443 |
| UJ8-03 | 16-18 | K01 konczy sie (PL ok. 16,3 s, EN ok. 16,7 s); Vera czeka, Marek patrzy na tablice | BEAT 1; sek. 4.1 |
| UJ8-04 | 18-21 | Marek milczy i patrzy na tablice; K02 od ok. 19,0 s | SCEN L446-L447; BEAT 2 |
| UJ8-04 | 21-23 | K02 konczy sie (PL i EN ok. 21,8 s); Vera kiwa glowa | BEAT 2; sek. 4.1 |
| UJ8-05 | 23-26 | K03 od ok. 23,5 s (PL do ok. 24,7 s, EN do ok. 25,5 s), zdanie urwane; Marek zaczyna otwierac usta | SCEN L449-L450; BEAT 3 |
| UJ8-06 | 26-29 | K04 od ok. 26,2 s (PL do ok. 27,8 s, EN do ok. 28,6 s), bez przerwy po urwaniu | SCEN L452-L453; BEAT 4 |
| UJ8-06 | 29-30 | oboje patrza na tablice, nie zauwazaja, ze koncza swoje zdania | SCEN L455 |
| UJ8-07 | 30-33 | Vera siada przy tablicy, Marek siada obok, blisko | SCEN L457-L458; ROZP U3 0-3; BEAT 5 |
| UJ8-08 | 33-36 | Marek patrzy na schemat; K05 od ok. 33,5 s (PL i EN do ok. 35,9 s) | SCEN L460-L461; BEAT 6 |
| UJ8-08 | 36-37 | Marek patrzy dalej na tablice; Vera patrzy na niego | BEAT 6 |
| UJ8-09 | 37-40 | Vera odwraca twarz; K06 od ok. 37,3 s (do ok. 37,7 s); reakcja i oczekiwanie | SCEN L463-L464; BEAT 7 |
| UJ8-10 | 40-43 | Marek patrzy na tablice; K07 od ok. 40,5 s | SCEN L466-L468; BEAT 8 |
| UJ8-10 | 43-46 | K07 trwa, krotka pauza po "doktorantka" | SCEN L467 |
| UJ8-10 | 46-49 | K07 trwa (PL do ok. 46,9 s, EN do ok. 48,5 s) | BEAT 8; sek. 4.1 |
| UJ8-10 | 49-50 | wydech, cisza; Vera patrzy na niego | BEAT 8 |
| UJ8-11 | 50-53 | Vera patrzy na niego, on patrzy na tablice; cisza | SCEN L470; ROZP U3 18-20 |
| UJ8-12 | 53-56 | Vera wdech; K08 od ok. 53,5 s, cicho | SCEN L472-L473; BEAT 9 |
| UJ8-12 | 56-58 | K08 konczy sie (PL ok. 55,9 s, EN ok. 56,7 s); Vera trzyma wzrok | BEAT 9; sek. 4.1 |
| UJ8-13 | 58-61 | Marek patrzy na tablice; K09 od ok. 58,5 s (PL do ok. 59,7 s, EN do ok. 61,3 s) | SCEN L475-L476; BEAT 10 |
| UJ8-13 | 61-62 | Marek odwraca twarz ku Verze, twarze blisko | SCEN L478 |
| UJ8-14 | 62-65 | chwila ciszy, twarze blisko, nikt nie mowi i nie robi nic | SCEN L478-L481; ROZP U4 7-11 |
| UJ8-14 | 65-66 | trzymanie kadru, cisza | BEAT L155 |
| UJ8-15 | 66-69 | Marek wstaje i zbiera papiery; Vera siedzi | SCEN L483; ROZP U4 11-14 |
| UJ8-16 | 69-72 | Marek odwrocony zbiera papiery; K10 od ok. 69,3 s | SCEN L485-L486; BEAT 12 |
| UJ8-16 | 72-74 | K10 konczy sie (PL ok. 72,5 s, EN ok. 73,3 s); Vera patrzy na niego | BEAT 12; sek. 4.1 |
| UJ8-17 | 74-77 | K11 od ok. 74,5 s (PL do ok. 75,3 s, EN do ok. 76,1 s); Vera wstaje | SCEN L488-L489; BEAT 13 |
| UJ8-17 | 77-78 | Vera wychodzi z kadru; kadr pusty ok. 0,5 s | SCEN L491; ROZP U4 17-19 |
| UJ8-18 | 78-81 | Marek patrzy za Vera przez chwile; cisza po wyjsciu | SCEN L491; ROZP U4 L536; BEAT 14 |
| UJ8-19 | 81-84 | insert na tablice: dwa kolory pisma, kadr bez postaci | SCEN L492; BEAT 14 |
| UJ8-20 | 84-87 | ciecie na mieszkanie (SCEN L495); mala kuchnia, Vera przy kuchence, Marek czyta przy stole | SCEN L495-L497; BEAT 15 |
| UJ8-20 | 87-88 | krzesełko dzieciece puste przy scianie; zabawa dziecka slyszalna z pokoju | SCEN L498-L499; BEAT 15 |
| UJ8-21 | 88-91 | Marek nie odrywa wzroku od papieru; K12 od ok. 88,3 s (PL i EN do ok. 90,6 s) | SCEN L502-L503; BEAT 16 |
| UJ8-21 | 91-92 | Marek czeka na odpowiedz, wzrok na papierze | BEAT 16 |
| UJ8-22 | 92-95 | Vera miesza; K13 od ok. 92,5 s (PL do ok. 94,5 s, EN do ok. 94,8 s) | SCEN L505-L506; BEAT 17 |
| UJ8-22 | 95-96 | Vera dalej miesza | BEAT 17 |
| UJ8-23 | 96-99 | K14 od ok. 96,5 s (PL i EN do ok. 97,8 s); Marek wstaje | SCEN L508-L509; BEAT 18 |
| UJ8-23 | 99-100 | Marek odchodzi do pokoju; Vera miesza | BEAT 18; ROZP U6 L554 |
| UJ8-24 | 100-103 | Aga wybiega z pokoju do kuchni; Vera odwraca glowe ku niej | SCEN L511; BEAT 19; ROZP U7 0-2 |
| UJ8-25 | 103-106 | Aga chwyta fartuch mamy; K15 od ok. 103,5 s | SCEN L513-L514; BEAT 20 |
| UJ8-25 | 106-108 | K15 konczy sie (PL ok. 106,2 s, EN ok. 106,8 s); Vera slucha | BEAT 20; sek. 4.1 |
| UJ8-26 | 108-111 | K16 od ok. 108,3 s (PL i EN do ok. 110,0 s); Aga odwraca sie do taty | SCEN L516-L517; BEAT 21 |
| UJ8-27 | 111-114 | Marek wraca z wydrukiem; Aga biegnie do niego; K17 od ok. 111,5 s (do ok. 113,5 s z przeciagnieciem) | SCEN L519-L520; BEAT 22 |
| UJ8-28 | 114-117 | Marek bierze Age na rece; K18 od ok. 114,3 s (PL do ok. 115,3 s, EN do ok. 115,6 s) | SCEN L522-L523; BEAT 23 |
| UJ8-28 | 117-118 | Aga sie smieje | SCEN L525 |
| UJ8-29 | 118-121 | plan szeroki: Marek z Aga na rekach, Vera z lyzka; Aga sie smieje | SCEN L525-L526; OPIS L74 |
| UJ8-30 | 121-124 | Vera patrzy na nich z lyzka w reku; zwykla scena | SCEN L525-L526; BEAT 24 |
| UJ8-30 | 124-125 | trzymanie kadru do konca sekwencji; koniec bloku | SCEN L528; BEAT 24 |

## 4. Sumy czasow i porownanie z czasem deklarowanym

### 4.1 Tempo mowy i czas kwestii

Tempo: laboratorium 2,5 sl/s, mieszkanie 3,0 sl/s (uzasadnienie: sek. 1.2); slowa liczone jako tokeny alfanumeryczne (bez myslnikow, nawiasow i didaskaliow); "XY", "XX" i "rs1799945" liczone po jednym slowie; "Pappaaaaa" jako jedno slowo z rozciagnieciem +1,0 s (ZALOZENIE; pisownia SCEN L520). Czas = slowa / tempo; ostatnia kolumna: start i koniec w sekwencji, z dluzsza z wersji PL i EN. Dla kwestii norweskich (K15, K16) i K17 liczone sa slowa napisow PL i EN, bo tekst norweski nie jest znany (LK-05); czas mowy po norwesku moze sie roznic: BRAK DANYCH. Liczba kwestii: 18 (w laboratorium 11, w mieszkaniu 7); suma czasu mowy (dluzsza wersja) ok. 53,1 s. W kazdej chwili mowi najwyzej jedna osoba: kwestie leza w osobnych ujeciach i nie nakladaja sie w czasie (K03 i K04: zdanie urwane w UJ8-05 jest dokonczone w UJ8-06 bez nakladki).

| id | mowca | slowa PL | slowa EN | tempo (sl/s) | czas PL (s) | czas EN (s) | start-koniec w sekwencji (s; dluzsza z wersji) | ujecie |
|---|---|---|---|---|---|---|---|---|
| K01 | VERA | 22 | 23 | 2,5 | 8,8 | 9,2 | 7,5-16,7 | UJ8-03 |
| K02 | DĄBROWSKI | 7 | 7 | 2,5 | 2,8 | 2,8 | 19,0-21,8 | UJ8-04 |
| K03 | VERA | 3 | 5 | 2,5 | 1,2 | 2,0 | 23,5-25,5 | UJ8-05 |
| K04 | DĄBROWSKI | 4 | 6 | 2,5 | 1,6 | 2,4 | 26,2-28,6 | UJ8-06 |
| K05 | DĄBROWSKI | 6 | 6 | 2,5 | 2,4 | 2,4 | 33,5-35,9 | UJ8-08 |
| K06 | VERA | 1 | 1 | 2,5 | 0,4 | 0,4 | 37,3-37,7 | UJ8-09 |
| K07 | DĄBROWSKI | 16 | 20 | 2,5 | 6,4 | 8,0 | 40,5-48,5 | UJ8-10 |
| K08 | VERA | 6 | 8 | 2,5 | 2,4 | 3,2 | 53,5-56,7 | UJ8-12 |
| K09 | DĄBROWSKI | 3 | 7 | 2,5 | 1,2 | 2,8 | 58,5-61,3 | UJ8-13 |
| K10 | DĄBROWSKI | 8 | 10 | 2,5 | 3,2 | 4,0 | 69,3-73,3 | UJ8-16 |
| K11 | VERA | 2 | 4 | 2,5 | 0,8 | 1,6 | 74,5-76,1 | UJ8-17 |
| K12 | DĄBROWSKI | 7 | 7 | 3,0 | 2,3 | 2,3 | 88,3-90,6 | UJ8-21 |
| K13 | VERA | 6 | 7 | 3,0 | 2,0 | 2,3 | 92,5-94,8 | UJ8-22 |
| K14 | DĄBROWSKI | 4 | 4 | 3,0 | 1,3 | 1,3 | 96,5-97,8 | UJ8-23 |
| K15 | AGA | 8 | 10 | 3,0 | 2,7 | 3,3 | 103,5-106,8 | UJ8-25 |
| K16 | VERA | 5 | 5 | 3,0 | 1,7 | 1,7 | 108,3-110,0 | UJ8-26 |
| K17 | AGA | 3 | 3 | 3,0 | 2,0 (+1,0 s rozciagniecie) | 2,0 (+1,0 s rozciagniecie) | 111,5-113,5 | UJ8-27 |
| K18 | DĄBROWSKI | 3 | 4 | 3,0 | 1,0 | 1,3 | 114,3-115,6 | UJ8-28 |

### 4.2 Dlugosc ujecia z tresci

Ujecia z kwestia: dlugosc = wejscie (lub pauza, "reakcja" przed) + mowa (dluzsza wersja) + reakcja po kwestii, zaokraglone w gore do pelnej sekundy, najmniej 3 s. Wejscie i reakcja to ZALOZENIA; zrodla podaja tylko pauzy "przez chwilę" bez dlugosci (LK-04). Pozostale ujecia (bez mowy): czas ze zrodel (ROZP, BEAT, SCEN) i minimum 3 s; podstawa przy kazdym w 3C. Ujecia z kwestia: 18; bez kwestii: 12.

| id | podstawa dlugosci | wejscie (s) | mowa (dluzsza wersja, s) | po kwestii (s) | suma (s) | dl. po zaokragleniu w gore, min 3 s (s) |
|---|---|---|---|---|---|---|
| UJ8-01 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 3 |
| UJ8-02 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 4 |
| UJ8-03 | wejscie + mowa K01 + reakcja | 0,5 | 9,2 | 0,5 | 10,2 | 11 |
| UJ8-04 | wejscie + mowa K02 + reakcja | 1,0 | 2,8 | 0,5 | 4,3 | 5 |
| UJ8-05 | wejscie + mowa K03 + reakcja | 0,5 | 2,0 | 0,5 | 3,0 | 3 |
| UJ8-06 | wejscie + mowa K04 + reakcja | 0,2 | 2,4 | 1,0 | 3,6 | 4 |
| UJ8-07 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 3 |
| UJ8-08 | wejscie + mowa K05 + reakcja | 0,5 | 2,4 | 1,0 | 3,9 | 4 |
| UJ8-09 | wejscie + mowa K06 + reakcja | 0,3 | 0,4 | wg minimum 3 s | 3,0 | 3 |
| UJ8-10 | wejscie + mowa K07 + reakcja | 0,5 | 8,0 | 1,0 | 9,5 | 10 |
| UJ8-11 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 3 |
| UJ8-12 | wejscie + mowa K08 + reakcja | 0,5 | 3,2 | 0,5 | 4,2 | 5 |
| UJ8-13 | wejscie + mowa K09 + reakcja | 0,5 | 2,8 | 0,5 | 3,8 | 4 |
| UJ8-14 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 4 |
| UJ8-15 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 3 |
| UJ8-16 | wejscie + mowa K10 + reakcja | 0,3 | 4,0 | 0,5 | 4,8 | 5 |
| UJ8-17 | wejscie + mowa K11 + reakcja | 0,5 | 1,6 | 1,4 | 3,5 | 4 |
| UJ8-18 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 3 |
| UJ8-19 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 3 |
| UJ8-20 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 4 |
| UJ8-21 | wejscie + mowa K12 + reakcja | 0,3 | 2,3 | 0,5 | 3,1 | 4 |
| UJ8-22 | wejscie + mowa K13 + reakcja | 0,5 | 2,3 | 0,5 | 3,3 | 4 |
| UJ8-23 | wejscie + mowa K14 + reakcja | 0,5 | 1,3 | 1,5 | 3,3 | 4 |
| UJ8-24 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 3 |
| UJ8-25 | wejscie + mowa K15 + reakcja | 0,5 | 3,3 | 0,5 | 4,3 | 5 |
| UJ8-26 | wejscie + mowa K16 + reakcja | 0,3 | 1,7 | 1,0 | 3,0 | 3 |
| UJ8-27 | wejscie + mowa K17 + reakcja | 0,5 | 2,0 | 0,5 | 3,0 | 3 |
| UJ8-28 | wejscie + mowa K18 + reakcja | 0,3 | 1,3 | 1,5 | 3,1 | 4 |
| UJ8-29 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 3 |
| UJ8-30 | bez mowy: czas ze zrodel i ZALOZENIE (patrz 3C) | - | - | - | - | 4 |

### 4.3 Os czasu sekwencji i suma

Os czasu jest ciagla: ujecie nastepne zaczyna sie w sekundzie konca poprzedniego (3A). Suma: 3 + 4 + 11 + 5 + 3 + 4 + 3 + 4 + 3 + 10 + 3 + 5 + 4 + 4 + 3 + 5 + 4 + 3 + 3 + 4 + 4 + 4 + 4 + 3 + 5 + 3 + 3 + 4 + 3 + 4 = **125 s**.

| grupa | ujecia | liczba | suma (s) |
|---|---|---|---|
| Laboratorium (UJ8-01...UJ8-19) | UJ8-01..UJ8-19 | 19 | 84 |
| Mieszkanie (UJ8-20...UJ8-30) | UJ8-20..UJ8-30 | 11 | 41 |
| razem | UJ8-01..UJ8-30 | 30 | 125 |
| w tym typ `z postaciami` | 28 ujec | 28 | 119 |
| w tym typ `insert` (bez postaci) | UJ8-01, UJ8-19 | 2 | 6 |

Insert UJ8-01 pochodzi z OPIS L72 (rzad 4) i SCEN L438; insert UJ8-19 ze SCEN L492. Bez insertow (tylko ujecia z postaciami): 119 s. Dodatkowe kadry PROPOZYCJA z sek. 6.2 nie sa wliczone do sumy.

### 4.4 Porownanie z czasem deklarowanym (jawna rozbieznosc)

| zrodlo | czas (s) | zrodlo minus ten podzial (s) | uwagi |
|---|---|---|---|
| SCEN etykieta CZAS (L427) | 240 | +115 | "ok. 4 min"; tresc scenariusza daje mniej (patrz nizej) |
| ROZP tabela, przyjety czas (L1528, L578) | 240 | +115 | przyjety, nie wyliczony z ujec |
| ROZP deklaracja sekcji (L574) | 93 | -32 | "CZAS P2: 93s ≈ 1 min 33s"; wewnetrznie sprzeczna z suma pol "Czas ujęcia" |
| ROZP suma pol "Czas ujęcia" U1-U7 (L496, L509, L522, L536, L545, L556, L570) | 113 | -12 | wartosci 4, 24, 20, 19, 4, 14, 28; zgodne z AN3 R-16 (113 wobec deklarowanych 93) |
| ANALIZA-001 d1 (P2: 17:15-21:15) | 240 | +115 | AN1 d4 PROPOZYCJA: 3,5 min = 210 s (zalezna od scalenia polowek, E01-03) |
| BEAT (25 beatow po ok. 7 s) | 175 | +50 | beaty to szacunek ~7 s na beat, nie czas ujec; dlugosc planu wg BEAT jest wieksza o czas pauz i oddechu |
| ten podzial (30 ujec) | 125 | 0 | suma z 4.3 |

**Luka wzgledem etykiety CZAS: 115 s.** Scenariusz ma mniej tresci niz deklarowany czas; nie dopisuje zdarzen ani kwestii, by go dociagnac (regula przeciw samooszukiwaniu). Co moze luke zmniejszyc, bez zmiany kanonu (PROPOZYCJA): (a) dodatkowe kadry bez postaci i oddech PK1-PK6 z sek. 6.2 (+18 s, lacznie 143 s); (b) wolniejsze tempo mowy: test wrazliwosci przy 2,0 sl/s (laboratorium) i 2,4 sl/s (mieszkanie) daje 137 s (przy tempie bazowym 125 s; przy 3,0 sl/s i 3,5 sl/s: 116 s); (c) nowa tresc scenariusza, ktora wymaga osobnej decyzji wlasciciela (G2, G3; Q-01). Po wszystkich PK pozostaje wzgledem etykiety CZAS luka ok. 97 s.

## 5. Przejscia wejsciowe i wyjsciowe

Kolejnosc segmentow wg SCEN: Scena 5 (L369-L419) -> SCENA P2 (L423-L528) -> Scena 6 (L531). PRZ opisuje te same pary (Scena 5 -> P2: L59-L63; P2 -> Scena 6: L67-L70). Plik zapisuje, co mowia zrodla, i nie rozstrzyga (G3). Czas przejscia 0 s = twarde ciecie, bez wplywu na os z sek. 4.3.

### 5.1 Wejscie: Scena 5 -> P2 (do UJ8-01)

| zrodlo | co mowi |
|---|---|
| SCEN L410-L419 | koniec Sceny 5: "Rozłączenie. Marta patrzy przez chwilę przed siebie. / Potem wraca do monitorów."; potem SMS "Aga, jutro możesz pogadać? Przepraszam, że znowu / o złej porze. M."; "Chowa telefon. Wraca do monitorów." |
| SCEN L422-L424 | `---` / `BLOK PRZESZŁOŚCI (2) -- WARSZAWA, KILKA LAT PO PRZYJEŹDZIE` / `---`; typ przejscia nie jest wskazany |
| PRZ L59-L63 | `SCENA 5 → SCENA P2` `DISSOLVE` "Marta po rozmowie z Karoliną (wspomina Piotra, patrzy przed siebie) → Laboratorium UW, Vera i Marek przy tablicy."; "Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."" |
| NOTA L28 | "Przejścia między blokami przeszłości a teraźniejszością nie są płynne — są cięciami. Widz ma poczuć skok." (sprzeczne z `DISSOLVE` w PRZ L60) |
| NOTA L38; OPIS L66 | NOTA: P2 "wywołany przez scenę 5: Marta mówi o Piotrze"; OPIS: kluczowy kadr Sceny 5 = Marta patrzy przed siebie, kamera trzyma twarz bez ciecia |
| OPIS L72 | kadr otwierajacy P2: insert na tablice z dwoma kolorami pisma, zanim zobaczymy Vere i Marka |

Rozbieznosc RZ-03: typ przejscia (SCEN: brak wskazania; PRZ: `DISSOLVE`; NOTA: ciecie) oraz ostatni obraz Sceny 5 (PRZ i OPIS: spojrzenie przed siebie; SCEN: dalej SMS i powrot do monitorow). Zapis w UJ08: wejscie = BRAK W SCEN; PROPOZYCJE (wybor: Q-08): **PTW-A** DISSOLVE jak PRZ L59-L63: pierwsze klatki UJ8-01 naplywaja na koniec Sceny 5 (czas przenikania BRAK DANYCH; ZALOZENIE: wewnatrz UJ8-01, os z sek. 4.3 bez zmian); **PTW-B** CUT twardy na pierwsza klatke UJ8-01 (zgodnie z NOTA L28); **PTW-C** CUT ze zmiana temperatury barwnej (barwa P2 w SCEN nie podana; BEAT L17: "pośrednia — cieplejsza niż Oslo, chłodniejsza niż dzisiejsza Warszawa", rzad 4) i dzwieku: szum sali Sceny 5 urywa sie na ostatniej klatce, szum wentylacji laboratorium wchodzi z pierwsza klatka UJ8-01 (ZALOZENIE; BEAT L20). Wspolne dla A-C: UJ8-01 trwa 3 s i niesie napis (sek. 5.3).

### 5.2 Wyjscie: P2 -> Scena 6 (po UJ8-30)

| zrodlo | co mowi |
|---|---|
| SCEN L525-L528 | koniec P2: "Aga się śmieje. Vera patrzy na nich przez chwilę / z łyżką w ręce. Zwykła scena. Zupełnie zwykła."; "Koniec bloku przeszłości." |
| SCEN L531-L545 | `SCENA 6  [CZAS: ok. 2 min]` / `INT. CENTRUM PSE -- POPOŁUDNIE` / `T MINUS 9 DNI`; "Normalna popołudniowa zmiana."; telefon od dyzurnej dopiero w L540-L545 ("Marta -- masz pilny na wewnętrznym. Numer trzy.") |
| PRZ L67-L70 | `SCENA P2 → SCENA 6` `CUT TO` "Mieszkanie Vera/Marek/mała Aga → sala PSE, telefon wewnętrzny. Powrót do teraźniejszości. Twarde cięcie." |
| NOTA L28 | przejscia przeszlosc -> terazniejszosc sa ciecia (zgodne z PRZ) |

Rozbieznosc RZ-17: PRZ jako cel ciecia podaje "telefon wewnętrzny", a w SCEN pierwszy obraz Sceny 6 to zwykla zmiana przy konsolach, telefon dopiero kilka linii dalej. Zapis w UJ08: wyjscie UJ8-30 wg kolejnosci SCEN = `CUT TO` na pierwszy obraz Sceny 6 (PRZ L67-L70; 0 s). PROPOZYCJE (wybor: Q-09): **PTO-A** CUT twardy na pierwsze ujecie Sceny 6 (ostatnia klatka UJ8-30: Vera z lyzka; zmiana barwy z posredniej, chlodniejszej niz dzis (przeszlosc) ku cieplej, zlocistej (terazniejszosc), NOTA L24-L25; skok jako ciecie, NOTA L28); **PTO-B** CUT jak PTO-A z dzwiekiem: dzwieki kuchni urywaja sie na ostatniej klatce, wchodzi szum sali PSE (ZALOZENIE; bez muzyki); **PTO-C** CUT na obraz telefonu wewnetrznego zgodnie z PRZ (wymaga zmiany kolejnosci obrazow Sceny 6 wzgledem SCEN: decyzja nalezy do pliku Sceny 6 i do wlasciciela, G2). Dla A i B pierwsze ujecie Sceny 6 jest zapisane w osobnym pliku sekwencji; ten plik podaje tylko jego sciezke (sek. 8).

### 5.3 Napis bloku

| zrodlo | co mowi |
|---|---|
| SCEN L423 | naglowek bloku: "WARSZAWA, KILKA LAT PO PRZYJEŹDZIE" |
| SCEN L431 | `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."` |
| SCEN L435-L436 | "Para, która przez kilkanaście / lat nauczyła się myśleć razem." |
| ROZP L486; BEAT L3 | po polsku "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE." (ROZP); po angielsku "WARSAW. APPROX. 11 YEARS AFTER ARRIVAL." w kadrze (BEAT) |
| PRZ L63 | "WARSZAWA. CZTERY LATA PÓŹNIEJ." |
| AN3 R-03 | "Obowiązuje SC; U06 do aktualizacji osobnym tematem" (decyzja raportu, nie wlasciciela); przy napisie z PRZ wiek Very (35) i Agi (4-5) przestaje sie zgadzac |
| AN3 R-45 | napisy w obrazie czy w montazu, po polsku czy po angielsku: "Napisy tylko w montażu, po polsku [PRODUKT]" (propozycja analizy) |
| AN1 N-09 | trzy systemy napisow w blokach (L186, L431, L869): "widz musi liczyć" |

Zapis w UJ08 (rozbieznosc RZ-02): tresc napisu wg SCEN L431 (kanon, rzad 1), umieszczony w UJ8-01 (ZALOZENIE: caly insert, 3 s; czas wejscia i wyjscia napisu BRAK DANYCH, LK-09); naglowek L423 ("KILKA LAT") i "kilkanascie lat" (L435) maja inna skale niz "11 lat" (L431) i sa tu tylko odnotowane. Tresc napisu: Q-02; miejsce (obraz czy montaz) i jezyk: Q-03. Napis nie zmienia czasow ujec.

### 5.4 Przejscie wewnatrz sekwencji: laboratorium -> kuchnia (UJ8-19 -> UJ8-20)

SCEN L495: "Cięcie. Mieszkanie. Inny dzień." jest jedynym opisanym przejsciem wewnatrz bloku. PRZ nie opisuje przejscia wewnatrz bloku (BRAK DANYCH); NOTA L28 dotyczy granic bloku. Zapis: CUT 0 s (SCEN L495). PROPOZYCJE (wybor: Q-13): **PTW-W1** CUT twardy bez znacznika (jak SCEN L495; zmiana dnia widoczna w swietle i stroju: LK-07); **PTW-W2** CUT z mostem dzwiekowym: szum wentylacji laboratorium cichnie na ostatnich 0,5 s UJ8-19, dzwieki kuchni i zabawy dziecka wchodza z pierwsza klatka UJ8-20 (ZALOZENIE; BEAT L21). Opcjonalny kadr pomocniczy PK4 (sek. 6.2) lezy miedzy UJ8-19 i UJ8-20 jako most obrazowy (+3 s, poza suma).
## 6. Kadry bez postaci i inserty

### 6.1 Ze zrodel (wlaczone do tabeli sek. 3)

| ujecie | zrodlo | co |
|---|---|---|
| UJ8-01 | OPIS L72; SCEN L438; BEAT 0 | insert na tablice z rownaniami: dwa kolory pisma obok siebie, zanim zobaczymy Vere i Marka (OPIS: "Widzimy ich pracę zanim zobaczymy ich"); nosnik napisu bloku (sek. 5.3) |
| UJ8-19 | SCEN L492; BEAT 14; ROZP U4 L534 | po wyjsciu Very Marek patrzy "na tablicę. Na dwa kolory pisma": kadr na te sama tablice, bez postaci (ZALOZENIE: osobne ujecie z obiektywnej perspektywy Marka) |

INS (`05_inserty_closeup.md`) nie ma wpisu dla P2. Poza UJ8-01 i UJ8-19 zadne zrodlo nie wskazuje kadru bez postaci w tej sekwencji. Pusty kadr po wyjsciu Very (ok. 0,5 s na koncu UJ8-17, SCEN L491) jest czescia ujecia z postacia (sek. 3.4). Liczba i suma insertow: sek. 4.3 (2 ujecia, 6 s).

### 6.2 PROPOZYCJE REZYSERSKIE (nie kanon; nie wliczone do sumy z sek. 4.3)

Wszystkie bez Very, Dabrowskiego i Agi, bez nowych lokacji, postaci i faktow kanonu, bez czytelnego tekstu w kadrze. Czas kazdego: 3 s (minimum planu, sek. 1.2). Wykonanie: osobny klip 3 s bez dialogu. Kazdy PK mozna przyjac osobno (Q-01). Dzwiek: tylko to, co zrodla przewiduja dla danej lokacji (laboratorium: szum wentylacji, BEAT L20; mieszkanie: dzwieki kuchni i zabawa z pokoju, BEAT L21, SCEN L499); bez muzyki w klipie (RZ-16). Przy przyjeciu wszystkich: UJ8-01, PK1, UJ8-02...UJ8-14, PK2, UJ8-15...UJ8-17, PK3, UJ8-18, UJ8-19, PK4, UJ8-20, PK5, UJ8-21...UJ8-23, PK6, UJ8-24...UJ8-30 (razem +18 s, lacznie 143 s, wciaz mniej niz etykieta CZAS: sek. 4.4).

| id | typ | miejsce w osi | opis do promptu (EN, PROPOZYCJA) | rola narracyjna i zrodlo inspiracji |
|---|---|---|---|---|
| PK1 | bez postaci (ujecie ustanawiajace) | po UJ8-01, przed UJ8-02 | "Static wide shot of an empty university laboratory late in the evening, cool fluorescent office light, a large blackboard in the far background with two colors of handwriting, desks with loose papers, nobody in frame, slightly warm film tone, no readable text, 16:9." | oddech miedzy insertem i dialogiem; pokazuje przestrzen pracy dwojga (SCEN L434, L438; BEAT 0 "Wide shot laboratorium UW, późny wieczór"; BEAT L15 swiatlo biurowe) |
| PK2 | insert (detal) | po UJ8-14, przed UJ8-15 | "Static close shot of loose sheets of paper and a pen on a laboratory table, cool office light, shallow depth of field, nobody and no hands in frame, no readable text, 16:9." | most do "Marek wstaje. Zbiera papiery." (SCEN L483); ciaglosc PC-02; przedluza cisze po UJ8-14 o 3 s (efekt na rytm: ocena rezysera, Q-01) |
| PK3 | bez postaci (pusty kadr) | po UJ8-17, przed UJ8-18 | "Static shot of an empty laboratory doorway seen from inside the room, the edge of the blackboard in soft focus at the side, cool office light, nobody in frame, no readable text, 16:9." | pusty kadr po wyjsciu Very, zanim Marek spojrzy za nia (SCEN L491; ROZP U4 L536 "z 2s ciszą po wyjściu Very"; BEAT 14); poszerza oddech UJ8-18 |
| PK4 | insert (detal, most do mieszkania) | po UJ8-19, przed UJ8-20 | "Static close shot of a pot on a stove in a small home kitchen, light steam rising, a spoon resting beside it, warm kitchen light, faint sounds of a child playing in another room, nobody in frame, 16:9." | most obrazowy i dzwiekowy przez "Cięcie. Mieszkanie. Inny dzień." (SCEN L495); lyzka i kuchenka z SCEN L497, L526 (PC-04); alternatywa dla PTW-W2 |
| PK5 | insert (detal) | po UJ8-20, przed UJ8-21 | "Static close shot of a small child's chair standing against a kitchen wall, empty, warm kitchen light, soft sounds of play from another room, nobody in frame, 16:9." | wprost z SCEN L498-L499 ("Przy ścianie -- krzesełko dziecięce. Puste"); BEAT L154: dla widza niespodzianka (RZ-11: ECHO-020 mowi, ze widz wie od E01, wiec to nie jest ujawnienie) |
| PK6 | bez postaci (pusty prog) | po UJ8-23, przed UJ8-24 | "Static shot of an open doorway between a small kitchen and a room, warm kitchen light, nobody in frame, sounds of a child playing in the room, 16:9." | oddech po wyjsciu Marka i zapowiedz wejscia Agi (SCEN L509, L511 "Z pokoju: AGA ... wybiega do kuchni") |

Swiadomie pominiete (wprowadzalyby nowy fakt kanonu lub tekst w kadrze): kadr budynku uniwersytetu lub okna na miasto (nowa lokacja i znacznik czasu), czytelne rownania lub nazwy na tablicy (tekst w kadrze: AN3 R-45), zegar, kalendarz lub zdjecia na scianach kuchni (nowe fakty o rodzinie), kadr pokoju Agi (nowa lokacja), rysunki dziecka (nowe rekwizyty).
## 7. Luki, rozbieznosci i pytania do wlasciciela

### 7.1 Rozbieznosci zrodel (nie rozstrzygam; G3)

Kazda pozycja ma dwa cytaty i zapis w tym podziale. Hierarchia: SCEN (rzad 1) > decyzje ECHO > dokumenty produkcyjne i AN3 (rzad 4). Wskazanie "przyjeto" oznacza wybor roboczy tego planu, nie decyzje kanoniczna.

| id | sprawa | zrodlo A (cytat) | zrodlo B (cytat) | zapis w UJ08 |
|---|---|---|---|---|
| RZ-01 | czas bloku | SCEN L427 "[CZAS: ok. 4 min]"; ROZP L578 "PRZYJĘTY CZAS P2: 240s" | ROZP L574 "CZAS P2: 93s ≈ 1 min 33s"; suma pol "Czas ujęcia" U1-U7 = 113 s (AN3 R-16); BEAT: 25 beatow po ok. 7 s | podzial liczony z tresci: 125 s (sek. 4); luka 115 s nie jest wypelniana trescia; Q-01 |
| RZ-02 | napis bloku (tresc i miejsce) | SCEN L431 "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."; BEAT L3 po angielsku w kadrze | PRZ L63 "WARSZAWA. CZTERY LATA PÓŹNIEJ."; SCEN L423 "KILKA LAT PO PRZYJEŹDZIE"; SCEN L435 "kilkanaście lat" | w UJ8-01 tresc wg SCEN L431 (rzad 1); sek. 5.3; Q-02, Q-03 |
| RZ-03 | przejscie Scena 5 -> P2 | PRZ L60 `DISSOLVE` | NOTA L28 "są cięciami"; SCEN L419-L424: SMS i powrot do monitorow, typ przejscia nie podany | sek. 5.1, PTW-A..C; Q-08 |
| RZ-04 | wiek Dabrowskiego w P2 | BEAT L11 "Marek Dąbrowski (ok. 41 lat)" (zgodne z 30 lat w P1 + ok. 11 lat, AN3 R-06) | NTECH L93 "P2 (34 lata)"; SCEN wieku w P2 nie podaje | wiek poza kadrem i poza tekstem; wyglad wg arkusza; Q-04 |
| RZ-05 | wiek i wyglad Very w P2 | SCEN L429 "(VERA MA OKOŁO 35 LAT)"; BEAT L10 "włosy spięte luźniej" | NOTA L38 "P2 (Vera 28 lat)"; NTECH L86 "28 lat", "Włosy może krótsze" | obowiazuje SCEN (35; AN3 R-05); wlosy: LK-03; Q-04 |
| RZ-06 | "od wielu lat" | SCEN L472-L473 "Pracowałam nad tym od wielu lat." | ROZP L529 "Pracowałam nad tym od trzech lat."; BEAT 9 "for many years" | K08 doslownie wg SCEN; "trzech lat" nie przenosze |
| RZ-07 | "ty wyjaśniasz mi" | SCEN L467-L468 "ty wyjaśniasz mi rzeczy, których ja nie widziałem." | ROZP L519 i POD L89 "wyjaśniasz mnie rzeczy których" | K07 doslownie wg SCEN; wariant "mnie" odnotowany |
| RZ-08 | jezyk K15, K16, K18 | SCEN L513 "AGA (po norwesku -- napisy polskie)"; L516 "VERA (po norwesku, ...)"; L522 "DĄBROWSKI (po polsku, ...)" | BEAT L25 "Dialog mówiony po ANGIELSKU (lip-sync); polskie napisy w poście."; BEAT 23 po angielsku; AN3 R-46 | PL w tabeli = kanon, EN = PROPOZYCJA; jezyk wykonania: ROZSTRZYGNIETE ECHO-318 (wlasciciel): K15 i K16 po polsku, bez napisów, SCEN zmieniony (Vera: ojciec polskiego pochodzenia) |
| RZ-09 | jezyk K17 | SCEN L519-L520 "AGA (do Marka, który wraca z wydrukiem)" bez oznaczenia jezyka | ROZP U7 12-18 "po norwesku (NAPISY ...)"; BEAT 22 "po angielsku"; BEAT L12 "po polsku do taty" i BEAT L26 "Aga z tatą: po angielsku" (BEAT sprzeczny wewnetrznie) | tekst PL i EN jak w sek. 3B; jezyk wykonania: ECHO-318 (po polsku, jak nagranie) |
| RZ-10 | wiek Agi | SCEN L511 "AGA (mała, może 4-5 lat)" | ROZP L560 "UJĘCIE 7 — Aga (5 lat)" vs ROZP L486 "Aga ok. 4–5 lat" | "4-5 lat" wg SCEN; Q-05 |
| RZ-11 | wiedza widza o Verze i Adze | ECHO-020: "Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie." | BEAT L154 "Dla widza to niespodzianka"; AN3 R-48 | plan wykonania nie ukrywa relacji (K15 "Mamma!" SCEN L514); zapis w SCEN dopiero osobnym tematem (ECHO-020) |
| RZ-12 | stan relacji pary w czesci laboratoryjnej | SCEN L435 "Para, która przez kilkanaście lat nauczyła się myśleć razem."; L457-L458 "Blisko -- ale to jest normalne" | SCEN L480-L481 "Coś jest w tej ciszy -- nie po raz pierwszy ... ani jedno, ani drugie nie robi nic"; AN1 E01-03 i D-04 | w UJ8-14 aktorzy nie dostaja instrukcji ponad tekst SCEN; Q-10 |
| RZ-13 | moment odwrocenia Dabrowskiego | SCEN L475-L478 K09 "Dlatego mówię." (tekst wg ECHO-209) potem "Chwila ciszy. On odwraca się."; ROZP U4 4-11 tak samo | BEAT 10 (L79) "Odwraca się — ich twarze blisko:" razem z kwestia | w UJ8-13 odwrocenie po kwestii (SCEN); Q-11 |
| RZ-14 | kiedy wstaje Dabrowski | SCEN L509 "Pod czerwonym. (wstaje, idzie) Już widzę."; ROZP U6 10-14 po kwestii | BEAT 17 (L112-L115) "Dąbrowski wstaje, idzie" przy kwestii Very | w UJ8-23 wg SCEN; Q-12 |
| RZ-15 | plan i kamera | ROZP U1 "Plan średni, kamera z ręki"; U3 "Plan zbliżony"; U5 "Plan średni, kamera statyczna" | BEAT 0 "Wide shot laboratorium"; BEAT 5 "Medium shot"; BEAT 15 "Wide shot małej kuchni" | w 3A podany plan z BEAT (opis szczegolowy per beat) z oznaczeniem ROZP; plan nie zmienia kanonu |
| RZ-16 | muzyka | DZW L25 "✓ Delikatna — ten sam temat przeszłości"; DZW L49 "piano lub skrzypce solo" | BEAT L22 "Brak muzyki."; SCEN dla P2 milczy | w klipach brak muzyki; temat w montazu: Q-07 |
| RZ-17 | cel ciecia P2 -> Scena 6 | PRZ L69 "sala PSE, telefon wewnętrzny" | SCEN L535-L545 normalna zmiana, telefon dopiero potem | sek. 5.2, PTO-A..C; Q-09 |

### 7.2 Luki (BRAK DANYCH w zrodlach; nie wypelniam kanonem)

| id | luka | gdzie wplywa | tymczasowy zapis |
|---|---|---|---|
| LK-01 | rok terazniejszosci i technika epoki P2 niepodane (AN1 E01-26) | rekwizyty laboratorium (sprzet, ekrany), kuchnia | brak sprzetu datujacego w kadrze (ZALOZENIE); arkusze lokacji |
| LK-02 | uklad laboratorium (tablica, krzesla, drzwi) i kuchni; strony L/P | pozycje, wyjscia, kierunek patrzenia | pozycje L/P to PROPOZYCJA (sek. 1.2) |
| LK-03 | wyglad Very i Dabrowskiego w P2 (ubior, wlosy), ubior Agi; nazewnictwo ("Marek" w didaskaliach, DĄBROWSKI przy kwestiach) | 3A, 3E; ciaglosc PC-05 | tylko BEAT L10-L11 (rzad 4); arkusze postaci |
| LK-04 | dlugosc pauz ("przez chwilę", "Chwila ciszy"); ROZP daje tylko "2s ciszą" (L536) | UJ8-04, UJ8-14, UJ8-18, UJ8-30 | ZALOZENIA w sek. 4.2 |
| LK-05 | tekst norweski K15, K16 i ew. K17 (SCEN podaje tylko napisy PL) | czas mowy, 3B, 3D | ZAMKNIETE ECHO-318: kwestie po polsku, tekst norweski niepotrzebny; czas mowy z nagran |
| LK-06 | tembr i akcent glosow (SCEN: tylko L432 "Polski prawie bez akcentu") | 3D | wszystkie wartosci PROPOZYCJA REZYSERSKA; Q-15, Q-16 |
| LK-07 | pora dnia i odstep miedzy laboratorium i kuchnia ("Inny dzień", SCEN L495); BEAT L105 "Zwykły wieczór" | 3C UJ8-19, UJ8-20; sek. 5.4 | SCEN: bez pory dnia; Q-13 |
| LK-08 | tresc naukowa K01, K02 ("rs1799945", selektywnosc wektora) NIEPOTWIERDZONA (AN1 E01-25); sposob czytania identyfikatora | 3D, K02 | kwestia doslownie wg SCEN; wymowa: PROPOZYCJA REZYSERSKA (3D) |
| LK-09 | napis: czas wejscia i wyjscia, krój i pozycja (AN3 L-10) | UJ8-01 | ZALOZENIE: caly insert |
| LK-10 | wyglad rekwizytow: kolory pisma jej i jego, wydruk z serii trzeciej, czerwony segregator (poza kadrem), lyzka, krzeselko | PC-01, PC-03, PC-04 | tylko to, co w SCEN; arkusz rekwizytow |

### 7.3 Pytania ABC (odpowiedz wlasciciela = wpis ECHO; plik niczego nie rozstrzyga)

Rekomendacje sa PROPOZYCJAMI; decyzja nalezy do wlasciciela (G3).

| id | pytanie | A | B | C | rekomendacja (PROPOZYCJA) |
|---|---|---|---|---|---|
| Q-01 | luka 115 s wzgledem etykiety CZAS (RZ-01) | przyjac czas z tresci (125 s) i skorygowac etykiete CZAS i ROZP osobnym tematem | przyjac tresc plus PK1-PK6 (143 s) | dopisac nowa tresc do scenariusza (wymaga decyzji kanonicznej, G2) | A lub B; luki nie dociagac na sile |
| Q-02 | tresc napisu bloku (RZ-02) | SCEN L431 "OK. 11 LAT PO PRZYJEŹDZIE" | PRZ L63 "CZTERY LATA PÓŹNIEJ" | inna tresc podana przez wlasciciela | A (zgodne z AN3 R-03) |
| Q-03 | miejsce i jezyk napisu (RZ-02) | w montazu, po polsku (AN3 R-45) | w obrazie, po polsku | w obrazie, po angielsku (BEAT L3) | A |
| Q-04 | wiek Dabrowskiego i Very w P2 (RZ-04, RZ-05) | Dabrowski ok. 41, Vera ok. 35 (SCEN, BEAT) | Dabrowski 34, Vera 28 (NTECH; sprzeczne z SCEN L429) | bez liczb, wyglad z arkuszy | A |
| Q-05 | wiek Agi (RZ-10) | 4 lata | 5 lat | "4-5 lat" bez wyboru | jedna liczba w arkuszu; 5 (ROZP U7) |
| Q-06 | jezyk wykonania K15-K18 (RZ-08, RZ-09; PROD2 L72 pyt. P-2) | EN z lip-sync, napisy PL w montazu (BEAT L25-L26) | jak SCEN: K15, K16 po norwesku z napisami PL, K18 po polsku, K17 po polsku (SCEN milczy) | wszystko po polsku, bez norweskiego | B w tresci, A w wykonaniu klipu; decyzja wlasciciela; ROZSTRZYGNIETE ECHO-318: wszystko po polsku, bez napisów i bez norweskiego w scenie kuchennej |
| Q-07 | muzyka w P2 (RZ-16) | bez muzyki w klipach, temat w montazu (DZW L25) | temat w klipach | bez muzyki w calym bloku (BEAT L22) | A |
| Q-08 | wejscie Scena 5 -> P2 (RZ-03) | PTW-A DISSOLVE (PRZ) | PTW-B CUT (NOTA L28) | PTW-C CUT z barwa i dzwiekiem | B lub C (spojnosc z PRZ L67-L70) |
| Q-09 | wyjscie P2 -> Scena 6 (RZ-17) | PTO-A CUT na pierwszy obraz Sceny 6 | PTO-B CUT z dzwiekiem | PTO-C CUT na telefon wg PRZ | B |
| Q-10 | stan relacji pary w UJ8-14 (RZ-12; AN1 D-04) | gra "juz para" | gra "przed zwiazkiem" | tylko tekst SCEN, bez dodatkowych wskazowek | C do czasu D-04 |
| Q-11 | moment odwrocenia Dabrowskiego (RZ-13) | po K09 (SCEN, ROZP) | w trakcie K09 (BEAT 10) | ciecie na odwrocenie | A |
| Q-12 | moment wstania Dabrowskiego (RZ-14) | w trakcie K14 (SCEN) | pod koniec K13 (BEAT 17) | po K14 (ROZP U6) | A |
| Q-13 | znacznik "Inny dzien" w ciecie lab -> kuchnia (LK-07) | PTW-W1 bez znacznika | PTW-W2 z mostem dzwiekowym | dodatkowy napis (nowa tresc: decyzja wlasciciela) | B |
| Q-14 | niedoskonalosci mowy (3D) | tylko te ze SCEN (urwane zdanie K03, "cicho" K08, "automatycznie" K16) | plus drobne PR (oddech, zawahanie) | pelny zestaw PR z 3D | A |
| Q-15 | tembr glosow w klipie EN (LK-06) | opisy PR z 3D | opisy z arkuszy glosow (A04) po ich zamknieciu | probki glosu wskazane przez wlasciciela | B, gdy A04 gotowy; inaczej A |
| Q-16 | akcent EN Very i Dabrowskiego (LK-06) | Vera bez akcentu, Dabrowski bez akcentu | Vera lekki slad skandynawski, Dabrowski lekki slad polski | Vera wyrazny norweski | B (SCEN L432 "prawie bez akcentu") |

## 8. Powiazania z plikami pakietu

Tylko sciezki i tematy; wartosci oznaczone ZALOZENIE i BRAK DANYCH w tym pliku nalezy uzgodnic z tymi plikami.

| plik | czego dotyczy w tej sekwencji |
|---|---|
| `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | wzor formatu ujec; pytanie P-2 (jezyk mowy) obejmuje te sekwencje (Q-06) |
| `docs/produkcja/ujecia/UJ07_scena5.md` | Scena 5, sekwencja poprzedzajaca wg SCEN; jej ostatnie ujecie wyznacza wejscie (sek. 5.1) |
| `docs/produkcja/ujecia/UJ03_blok_p1.md` | blok P1: wzor formatu i ciaglosc wygladu epoki, osi 180 stopni i pozycji L/P (sek. 1.2) |
| plik sekwencji Sceny 6 (zlecenie poza tym tematem; sciezka BRAK DANYCH) | pierwsze ujecie Sceny 6 wyznacza wyjscie z P2 (sek. 5.2) |
| `docs/produkcja/pakiet/A01_biblia_serialu.md` | zasady stale, kolejnosc segmentow, przejscia i napisy (RZ-02, RZ-03, sek. 5) |
| `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` | paleta "przeszlosc", swiatlo laboratorium i kuchni (BEAT L15-L17; LK-01) |
| `docs/produkcja/pakiet/A03_biblia_postaci.md` | Vera (ok. 35 l.), Dabrowski, Aga (4-5 l.): wyglad, wlosy, ubior (RZ-04, RZ-05, RZ-10, LK-03) |
| `docs/produkcja/pakiet/A04_arkusze_glosow.md` | glosy Very, Dabrowskiego i Agi (LK-06, Q-15, Q-16) |
| `docs/produkcja/pakiet/A05_biblia_lokacji.md` | laboratorium UW i mala kuchnia: uklad, tablica, stol (LK-02, PK1-PK6) |
| `docs/produkcja/pakiet/A06_biblia_rekwizytow_i_ciaglosci.md` | tablica z dwoma kolorami pisma, papiery, wydruk, lyzka, krzeselko (PC-01...PC-04, LK-10) |
| `docs/produkcja/pakiet/A07_biblia_dzwieku.md` | ambient laboratorium i kuchni, SFX, muzyka (RZ-16, Q-07) |
| `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` | decyzje dotyczace tej sekwencji (ECHO-020; Q-02, Q-04, Q-10) |
| tabela zbiorcza (ZERO-UJECIA-023) | do tabeli zbiorczej: liczba ujec i suma sekund z sek. 4.3 (bez PK) |

## 9. Zakres i bezpieczenstwo tego pliku

- Zmieniony jest tylko ten plik (allowlista tematu ZERO-UJECIA-007-blok-p2). Pliki wejsciowe (scenariusze, docs, archiwum, uploads) tylko czytane; ich SHA-256 w sek. 1.1. DEPLOY/PUSH: NIE WYKONANO.
- Plik jest niezalezny od narzedzia wideo (ECHO-046 pkt 4, ECHO-048): nie zawiera twierdzen o mozliwosciach zadnego narzedzia; parametry klipu (dlugosc, mowcy, jezyk) rozstrzygaja pliki klipow pod wybrane narzedzie. Brak rankingu i wyboru narzedzia (ECHO-027).
- Warstwa wykonania (sek. 3D i 3E, ECHO-047): wartosci poza SCEN to PROPOZYCJA REZYSERSKA. Model nie gwarantuje identycznego tembru i akcentu glosu ani identycznej mimiki w kolejnych klipach.
- Brak odczytow sieci, kont, kluczy, wywolan API i MCP, brak generowania wideo, brak sekretow. E03 poza zakresem. Jedna sekwencja E01. Kanon (SCEN) i dialogi nie zostaly zmienione (G1, G2).
- Liczby (slowa, czasy, sumy, liczba ujec i kwestii) przeliczone skryptem pomocniczym w scratchpadzie sesji (poza repozytorium) tuz przed oddaniem: 30 ujec, 18 kwestii, suma 125 s.
