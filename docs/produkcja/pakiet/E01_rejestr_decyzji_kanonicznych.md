# ZERO — E01 ADAM — Rejestr decyzji kanonicznych i produktowych

| Pole | Wartosc |
|---|---|
| ID tematu | ZERO-PAKIET-011-rejestr-decyzji (pozycja pakietu E01: "Rejestr decyzji kanonicznych"; ECHO-040, fala 1) |
| Plik | `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` |
| Data | 2026-11-28 (utworzenie); poprawki: 2026-12-03 i 2026-12-05 (sek. 12.4-12.9) |
| Rola | Operator (Sonnet 5.5, ECHO-042); poprawki wskazanych zarzutow wg ECHO-049 (zakres: sek. 12.8) oraz aktualizacja rejestru o decyzje ECHO-050..070 wg ECHO-065 (zakres: sek. 1.5 i 12.9) |
| Narzedzie docelowe | Seedance 2.5 (ECHO-048, odpowiedz 16A; Kling 4.0 z ECHO-037 jest tylko historycznym zrodlem); rejestr nie wybiera wariantu ani drogi uruchomienia i nie ocenia narzedzi (ECHO-027) |
| Zakres | odcinek E01 (E03 poza zakresem, ECHO-005); szczegolowo tylko Scena 1 (tam, gdzie decyzja jej dotyczy); inne sceny tylko na poziomie wymaganym przez dana pozycje |
| Charakter pliku | Rejestr PYTAN i stanu decyzji. Nie rozstrzyga kanonu ani produktu za wlasciciela (G2, G3). Warianty A/B/C to PROPOZYCJE do wyboru; odpowiedz wlasciciela staje sie wpisem ECHO. Kolejnosc rozstrzygania to PROPOZYCJA, nie decyzja. |
| Czego plik nie robi | nie zmienia scenariusza ani innych plikow wejsciowych; nie zawiera nowych faktow kanonu (imion, dat, zdarzen, kwestii); nie generuje obrazow, glosow ani wideo; nie uzywa sieci, kont, kluczy ani API |

**Spis tresci:** 0 naglowek i legenda; 1 decyzje juz podjete (ECHO; 1.5 = ECHO-050..070 i pozycje rozstrzygniete) i ustalenia archiwalne; 2 indeks zbiorczy, poziomy zaleznosci i kolejnosc, mapowanie zrodel; 3 karty decyzji kanonicznych; 4 karty decyzji produktowych; 5 granice modelu (Seedance 2.5); 6 kadry bez postaci i przejscia (ECHO-041); 7 rozbieznosci zrodel; 8 E02 i E03 (informacyjnie); 9 pytania ABC do wlasciciela; 10 powiazania z plikami pakietu; 11 co jeszcze dolozyc; 12 kontrola zakresu i hashe (12.1 hashe, 12.2 zgloszenia, 12.3 BRAK DANYCH, 12.4-12.9 poprawki wg zarzutow Final Control, zakresy w tytulach sekcji).

---

## 0. Zrodla, hierarchia i legenda

### 0.1 Hierarchia przy sprzecznosci (zlecenie)

scenariusz E01 (rzad 1) > decyzje wlasciciela ECHO (rzad 2) > raport ANALIZA-003, ANALIZA-001 i dokumenty produkcyjne (rzad 4). Sprzecznosci zrodel sa zapisane jawnie z dwoma cytatami (oznaczenie ROZBIEZNOSC ZRODEL, zbiorczo w sek. 7) i NIE sa rozstrzygane: wlasciciel decyduje (G3). Raport ANALIZA-003 (`docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md`) jest wejsciem rzedu 4: rejestr korzysta z jego pytan Q1..Q31, pol Decyzja oznaczonych [KANON] lub [PRODUKT] (w tym [KANON, lekki] R-54 i R-62 oraz luk L-02 i L-03), ale zadna decyzja rejestru nie opiera sie na punktach R-36..R-39 (te punkty nie sa uzyte jako zrodlo).

### 0.2 Lista plikow wejsciowych (tylko odczyt) z hashami SHA-256

Hashe policzone `sha256sum` 2026-12-05 na poczatku pracy i tuz przed oddaniem pliku (sek. 12.1); wyjatek: pliki zywe (DEC = `autobot/DECYZJE.md`, SCN = `autobot/SCENARIUSZE.md`, ZL = zlecenie tematu) sa dopisywane w trakcie pracy, wiec nie maja hasha: DEC jest cytowany po identyfikatorze ECHO i numerze linii (stan 2026-12-05), SCN po identyfikatorach kryteriow (S-D1..S-D7, S-U8, S-U9), ZL po identyfikatorze tematu i adnotacjach ECHO. Skroty uzywane w cytatach: SC = scenariusz E01; DEC = `autobot/DECYZJE.md`; N01, N02, N08 = pliki 01, 02, 08 z `ZERO_E01_produkcja` (w ANALIZA-003 nazwane A01, A02, A08); U03..U07 = pliki 03..07 z uploadow; P2 = PROD-002. Cytat `SC L16` oznacza linie 16 pliku SC; tekst w odwrotnych apostrofach jest doslownym fragmentem tej jednej linii (zweryfikowany skryptem pomocniczym w scratchpadzie sesji). `AN1`, `AN2`, `AN3` = raporty ANALIZA-001, -002, -003, powolania wedlug ID punktu (np. AN1 E01-02, AN3 R-07, AN3 Q8). `PL` = PLAN_WDROZENIA_ZERO.md (D1-D16). `HO` = handoff z 2026-10-11 (wiersz HO w tabeli ponizej); odnosnik `HO sek. 4A pkt 3` oznacza sekcje 4, podsekcje A, punkt 3 handoffu, a numer linii podaje cytat `HO Lnn`. `BS2` i `BS8` = pliki beatow Sceny 2 i Sceny 8 z kopii archiwum (`ZERO_produkcja_flow/ZERO_E01_Scena2_beaty_7s_ENG.md` i `ZERO_produkcja_flow/ZERO_E01_Scena8_beaty_7s_ENG.md`); w rejestrze wystepuja tylko w cytatach posrednich wg ANALIZA-003 (numery linii z AN3 R-11, R-12 i R-62), nie sa wejsciem odczytanym bezposrednio i dlatego nie maja wiersza w tabeli ponizej. `A01`, `A02`, `A08` bez przedrostka PK- to wylacznie nazwy plikow 01, 02, 08 z `ZERO_E01_produkcja` w ANALIZA-003 (w rejestrze: N01, N02, N08); pliki pakietu zawsze maja przedrostek PK- (np. PK-A08 = `A08_przewodnik_promptow_kling.md`), wiec `A08` i `PK-A08` to rozne obiekty. `UJECIE n` = ujecie numer n w Scenie 15 scenariusza (naglowki UJECIE w SC, np. `SC L1234`). Oznaczenia wewnetrzne PROD-002 (P2): `P2 Pn` = pytanie ABC n z sek. 8.2, `P2 Tn` = wiersz n tabeli odstepstw od dokumentow o czasie z sek. 4.1, `P2 Zn` = stala zasada n z sek. 2, `P2 En` = zdarzenie n osi czasu z sek. 4.3 (E014-E019 = napis ZERO), `Kxx` = klip K01-K08 tego planu. `ROZP Un` i `Un` bez zera (np. U2, U6) = ujecie n rozpiski sekundowej ARS (odpowiada klipowi Kn w PROD-002); to nie sa pliki U03..U07 z uploadow. Nazwy wlasne i skroty z tresci scenariusza i raportow (PSE, UW, BSL-4, OIT, WHO, ESA, TVN, EKG oraz KSE z AN2 D-16) sa uzywane w brzmieniu zrodla; zrodla nie podaja ich rozwiniec i rejestr ich nie dopisuje (BRAK DANYCH w SC i AN2). `R1S`, `R2S`, `R3S` = pliki `seedance.md` badan RESEARCH-001, -002, -003; `R5` = zestawienie zbiorcze RESEARCH-005 (`zestawienie_zbiorcze.md`). Pozostale skroty w tabeli ponizej (SCN, WT, ZL, PRZ, PL, AN1T, AN2, AN2T, AN3T, HO, ADR, ARS, UKS, UAF, UIF, UAB, UVK, MF) oznaczaja pliki o podanej sciezce; kazdy skrot uzyty w cytatach `KEY Lnn` jest w tej tabeli albo zdefiniowany w tym akapicie (HO, BS2, BS8, A01, A02, A08, UJECIE).

| ID | Plik | Rzad | Rola | Zakres odczytu | SHA-256 |
|---|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | 1 | scenariusz E01 (tresc rozstrzygajaca) | calosc | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` |
| MF | `scenariusze/MANIFEST.sha256` | 1 | manifest hashy scenariuszy | calosc (zgodnosc hasha SC) | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` |
| DEC | `autobot/DECYZJE.md` | 2 | decyzje wlasciciela (wpisy ECHO) | calosc (w tym ECHO-046..049 w sek. 1.2 i ECHO-050..070 w sek. 1.5) | brak hasha (plik zywy; cytaty wg ID ECHO i linii) |
| WT | `autobot/WYBORY_TRWALE.md` | 2 | granice G1-G7, parametry procesu, wybory otwarte | calosc | `ee45294c95ca493afaa6ef61a6ba2c4edf0dc53699fbf46d0adff0aa05e97f7b` |
| SCN | `autobot/SCENARIUSZE.md` | proces | kryteria S-D1..S-D7, S-U8, S-U9 | sek. "Tematy ZERO-PAKIET-001..022" i "Tematy ZERO-PAKIET-023 i -024" | brak hasha (plik zywy; cytowany po identyfikatorach kryteriow S-D1..S-D7, S-U8, S-U9) |
| ZL | `autobot/zlecenia/ZERO-PAKIET-011-rejestr-decyzji.md` | proces | zlecenie tego tematu | calosc (w tym adnotacje ECHO-048, ECHO-049, ECHO-065) | brak hasha (plik zywy; cytowany po identyfikatorze tematu i adnotacjach ECHO) |
| PL | `PLAN_WDROZENIA_ZERO.md` | 4 | plan wdrozenia, decyzje D1-D16 | calosc | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` |
| AN1 | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | 4 | analiza E01: logika, timing, napiecie (D-01..D-15) | sek. (a), (b), (f); (c), (d), (e) tylko naglowki | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` |
| AN1T | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md` | 4 | tabela scen E01 | tylko hash (tresc nie byla potrzebna) | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` |
| AN2 | `docs/analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md` | 4 | analiza E02 (D-01..D-17), informacyjnie | sek. (f) i naglowki | `8bc020602acf7676af78f7c4baace96ee0054a08cf710962383c2b6aca596fcd` |
| AN2T | `docs/analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md` | 4 | tabela scen E02 | tylko hash | `209481c8ec979f72c35bd42866c888daad7ae1de0eb7ac3a327bc6dd7d626ee0` |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | 4 | spojnosc materialow produkcyjnych E01 pod Seedance 2.5 (R-01..R-67, L-01..L-17, Q1..Q31) | sek. 1 (czesc), 2 (pelny tekst wybranych punktow R oraz pola Decyzja), 3, 4, 5, 6; punkty R-36..R-39 nie sa uzyte (sek. 0.1) | `785f9e30f8a7491086aa04816791d0264c22f66819d3e52f153cd497fe01f43e` |
| AN3T | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | 4 | tabela rozbieznosci R-01..R-67 | tylko hash (tresc nie byla potrzebna) | `2126bfb0cc8a01916201121b6548ffdc69e3710ec964a233aa4cd0b5c846e8c3` |
| PRZ | `docs/przeglad-2026-11-27/decyzje_i_konsultacje.md` | 4 | notatka przegladu: decyzje podjete, status wdrozenia, pytania otwarte | sek. 2, 3, 11 | `b797d3e1d1a71a3e7a04b226bed904ebb9bd34166b325cc7352c0b0789bb056f` |
| R1S | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/seedance.md` | badanie | Seedance 2.5: cennik, tryby, parametry (RESEARCH-001) | wybrane linie (grep) | `8b96637c192a59720af293fada9c31fb811b73c4c79f88710f3ea10bb21a75a0` |
| R2S | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/seedance.md` | badanie | Seedance 2.5: audio i jezyk polski (RESEARCH-002) | wybrane linie (grep) | `7eb598b6da6a9eed173ca113ef64f93eec5048ded4d38d01fb3a020ab1ccf7dd` |
| R3S | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/seedance.md` | badanie | Seedance 2.5: API, CLI, MCP, tryby i limity (RESEARCH-003) | wybrane linie (grep) | `534edcb5f8c6e10c9ada819300b4ebcf5e6d7623db80255bd5a97ef5d8726239` |
| R5 | `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | badanie | zestawienie zbiorcze (tylko najnowsze wersje) | naglowki i wiersze Seedance 2.5 (flash) | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` |
| P2 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | produkcja (rzad 4; zrodlo formatu pliku sceny) | plik Sceny 1 z osia czasu w ms (pisany pod Kling 4.0, ECHO-037; historyczny po ECHO-048): parametry, prompty, pytania P-1..P-11 | sek. 0-4.2, 5.1, 6-9 | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` |
| HO | `kopia archiwum: ZERO_HANDOFF_2026-10-11.md` | 2 (zawiera bledy wg PL sek. 4A) | handoff z 2026-10-11 | sek. 2, 4, 5 | `3440280c454cb911328fdbb5e109ff2e2796fddb65bcf366a51c5db8f039d713` |
| ADR | `kopia archiwum: ZERO_DO_PRZENIESIENIA/ZERO_produkcja_flow/ZERO_decyzje_rewizja.md` | 4 | log decyzji rewizyjnych (bez dat) | calosc | `97e2508fd3298463ffd8056977514e5ec454e5590a9ff9552e6bab4663f08b33` |
| ARS | `kopia archiwum: .../ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` | 4 | rozpiska sekundowa E01 (2026-06-07) | wybrane linie (grep) | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` |
| N01 | `kopia archiwum: .../ZERO_E01_produkcja/01_nota_rezyserska.md` | 4 | nota rezyserska produkcyjna (w AN3: A01) | wybrane linie (grep) | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` |
| N02 | `kopia archiwum: .../ZERO_E01_produkcja/02_charakterystyki_postaci.md` | 4 | charakterystyki postaci (w AN3: A02) | wybrane linie (grep) | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` |
| N08 | `kopia archiwum: .../ZERO_E01_produkcja/08_noty_techniczne.md` | 4 | noty techniczne (w AN3: A08) | wybrane linie i naglowki | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` |
| U03 | `uploads: 4582ead6-03_opisy_wizualne_scen.md` | 4 | opisy wizualne scen (kadr otwierajacy, jezyk kamery) | calosc | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` |
| U04 | `uploads: 8d6c4388-04_dzwiek_i_muzyka.md` | 4 | dzwiek i muzyka (mapa muzyczna) | wybrane linie | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` |
| U05 | `uploads: d029e8a1-05_inserty_closeup.md` | 4 | inserty i close-upy | calosc | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` |
| U06 | `uploads: 4f2b6ba0-06_przejscia_scen.md` | 4 | przejscia miedzy scenami | calosc | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` |
| U07 | `uploads: 758ebb13-07_podtekst_dialogowy.md` | 4 | podtekst dialogowy | tylko hash | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` |
| UKS | `uploads: 85b2d98d-ZERO_konsultacja_scenariuszowa.md` | 4 | konsultacja scenariuszowa A-D (w czesci E01 nieaktualna wg AN3 R-63) | calosc | `147a2ac66f5d212b2672840b6266b483e2ac4d85af1a06bf7de44550de89ab22` |
| UAF | `uploads: ee92a910-ZERO_instrukcje_dla_agenta_Flow.md` | 4 (narzedzie Flow, nie Seedance) | stale zasady dla agenta Flow | wybrane linie (grep) | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` |
| UIF | `uploads: 9db824e4-ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` | 4 (narzedzie Flow) | instrukcja Flow Sceny 1 | wybrane linie (grep) | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` |
| UAB | `uploads: 949ae02c-ZERO_metoda_AB_montaz.md` | 4 (narzedzie Flow) | metoda A/B | calosc | `adfc08d896d22cdfdabe9bb949dd6db80febb4c5ee871270e39e75ed2bdd46c4` |
| UVK | `uploads: 618926d1-ZERO_porownanie_Veo_vs_Kling.md` | 4 (nieaktualne: Kling 2.6/3.0) | porownanie Veo vs Kling | calosc | `4159997a99842772df9f75af5bc242c183e74cd6fcc04515ae58f92653e71b2b` |

### 0.3 Legenda oznaczen

| Oznaczenie | Znaczenie |
|---|---|
| PROPOZYCJA | wariant lub sformulowanie spoza zrodel, do wyboru przez wlasciciela; nie jest kanonem ani decyzja (ECHO-003, G2, G3) |
| PROPOZYCJA REZYSERSKA | element "od rezysera" spoza scenariusza (kadry uzupelniajace, przejscia, rytm); nie zmienia kanonu (ECHO-041) |
| BRAK DANYCH | zatwierdzone badania milcza lub zrodla nie podaja wartosci; podany sposob sprawdzenia albo odsylacz |
| ROZBIEZNOSC ZRODEL | dwa zrodla mowia co innego; zapisane z dwoma cytatami, bez rozstrzygniecia |
| NIEPOTWIERDZONE | zrodlo rzedu 4-5, wniosek lub odczyt posredni |
| OTWARTA | brak odpowiedzi wlasciciela w DECYZJE.md |
| OTWARTA (czesciowo rozstrzygnieta: ECHO-nnn) | wlasciciel rozstrzygnal tylko wskazany fragment pytania (pole "Decyzje ECHO dotykajace pozycji" w karcie); reszta nadal wymaga odpowiedzi; pozycja ma numer w sek. 2.2 i pytanie w sek. 9 |
| OTWARTA (kontekst: ECHO-nnn) | wpis ECHO dotyczy tej samej sprawy, ale nie odpowiada na pytanie karty; pozycja jest w pelni otwarta (pole "Decyzje ECHO dotykajace pozycji") |
| ROZSTRZYGNIETA (ECHO-nnn) | wlasciciel odpowiedzial jednoznacznie; numer wpisu w DECYZJE.md; karta podaje wybrany wariant (albo "odpowiedz wlasna") i cytat odpowiedzi; litera odpowiedzi wlasciciela (np. "4a") jest litera jego listy pytan i moze byc inna niz litera wariantu karty; odczyt Orkiestratora zawarty we wpisie ECHO nie jest odpowiedzia wlasciciela i jest cytowany jako odczyt (jak w ECHO-044); pozycja ROZSTRZYGNIETA nie ma numeru w sek. 2.2 ani pytania w sek. 9 |
| WYPELNIENIE | etykieta z ECHO-061 dla kadru wypelniajacego powiazanego z scena; w rejestrze towarzyszy oznaczeniu PROPOZYCJA REZYSERSKA i nie jest nowym faktem kanonu |
| [KANON] / [PRODUKT] | rodzaj decyzji: kanoniczna (postacie, fakty, os czasu, tresc scen) albo produktowa/kosztowa/techniczna (jak wykonujemy) |
| poziom zaleznosci | liczba okreslajaca, ile kolejnych odpowiedzi poprzedza dana pozycje: 0 = nie zalezy od innej pozycji rejestru (sek. 2.2) |
| [TECH] | oznaczenie pola Decyzja w AN3 (`AN3 L13` `porządek techniczny, bez zmiany treści`); punkt AN3 z samym [TECH] nie jest pytaniem rejestru (sek. 2.3) |
| PK-xx | planowany plik pakietu produkcyjnego (np. PK-A03 = A03_biblia_postaci.md) |
| RD-Knn, RD-Pnn | identyfikator pozycji w tym rejestrze (K = kanon, P = produkt) |
| ms, klatki | czas w milisekundach to plan i kryterium kontroli; precyzja do milisekundy nie jest gwarantowana przez model (patrz sek. 5); jedna klatka przy 24 fps trwa 41,667 ms (1000 ms / 24) |
| F0..F7 | etapy planu wdrozenia w PL sek. 7 (`PL L187` `F5 — Post-produkcja E01`; `PL L193` `F7 — Wydanie`); w rejestrze wystepuja odnosniki F5 (muzyka, RD-P19) i F7 (wydanie, RD-P13) |
| T0, T-n, T+n | zapis dni osi fabuly uzywany w SC, AN1 i AN3: T0 = `SC L1158` `T ZERO`; T-n = `SC L259` `T MINUS 14 DNI` (n dni przed T0); T+n = `SC L1228` `T PLUS 8` (T+8 = osma jednostka po T0, zapis bez rozwiniecia jednostki w tej linii); rejestr nie rozstrzyga, ktory dzien jest czym (RD-K03, RD-K06, RD-K23, RD-K30) |

### 0.4 Skala poziomow zaleznosci

Skala poziomow zaleznosci (zastepuje skale tematyczna E1-E4 z rundy 1, ktora nie odpowiadala kolejnosci): poziom 0 = pozycja nie zalezy od zadnej innej pozycji rejestru i wlasciciel moze na nia odpowiedziec od razu; poziom n = pozycja zalezy od pozycji, z ktorych najwyzsza ma poziom n-1. Kolejnosc w sek. 2.2 jest sortowaniem topologicznym pola "zalezy od" (kazda pozycja po pozycjach, od ktorych zalezy; zasada i kontrola w sek. 2.2) i jest PROPOZYCJA, nie decyzja. Pole "powiazana z" jest miekkie i nie narzuca kolejnosci.

---

## 1. Decyzje juz podjete

Zasada (DEC L3): wpis w DECYZJE.md powstaje wylacznie po jednoznacznej odpowiedzi wlasciciela; rekomendacja nie staje sie decyzja przez brak sprzeciwu. Kolumna "granice" pokazuje, czego dana decyzja NIE rozstrzyga, zeby rejestr nie rozstrzygal za wlasciciela.

### 1.1 Wpisy ECHO wymagane przez zlecenie i jego adnotacje (020, 027, 030/031, 036/037, 048)

| ECHO | Data | Co rozstrzyga (cytat z DEC) | Granice (czego nie rozstrzyga) | Skutek dla E01 i pakietu |
|---|---|---|---|---|
| ECHO-020 | 2026-11-27 | `DEC L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` (odpowiedz "2a") | zapis w scenariuszu odroczony: `DEC L26` `zapis w scenariuszach dopiero osobnym tematem poprawek`; nie rozstrzyga, jak E01 to realizuje (nota, obsada, podobienstwo twarzy) | kierunek dla pakietu: Aga nie wie, widz wie; ROZBIEZNOSC ZRODEL z SC L16 i L41 (sek. 7, RZ-01); otwarta konsekwencja: RD-K02 |
| ECHO-027 | 2026-11-27 | `DEC L33` `zebym mogl sam wybrac` (bez rankingu, pelna charakterystyka) | nie wskazuje narzedzia; wybor narzedzia (D2) zostaje przy wlascicielu | w rejestrze: zadnego rankingu ani rekomendacji narzedzia; warianty RD-P10, RD-P12 i RD-P20 podaja charakterystyke z badan, nie ocene |
| ECHO-030 | 2026-11-28 | `DEC L36` `tylko najnowsza wersja kazdego systemu to co jest aktualnie dostepne` | dotyczy zestawienia zbiorczego (RESEARCH-005/-007), nie wskazuje narzedzia | w rejestrze Seedance 2.5 i jego wariant flash opisane wg najnowszych zatwierdzonych badan (R1S, R2S, R3S, R5); starsze generacje Klinga (2.x, 3.0) tylko jako zrodlo rozbieznosci (RZ-22) |
| ECHO-031 | 2026-11-28 | `DEC L37` `tylko te ktore sa w grze i ich najnowsze wersje` | dotyczy zestawienia zbiorczego; modele niedostepne znikaja z jego tresci | w rejestrze nie ma modeli niedostepnych ani wygasajacych jako opcji |
| ECHO-036 | 2026-11-28 | `DEC L42` `co do milisekundy` (os czasu dla Sceny 1; pkt 3: plan wzorcowy, nie gwarancja) | precyzja do ms nie jest gwarantowana przez zadne narzedzie; tolerancja i tempo nie sa ustalone (RD-P09) | os czasu w ms jest planem i kryterium kontroli (sek. 5); plik Sceny 1 z osia w ms (PROD-002) jest zrodlem formatu, nie narzedzia (ECHO-048) |
| ECHO-037 | 2026-11-28 | `DEC L43` `Nie dla Seedance, tylko dla Kling mowilem.` (wpis historyczny: zastapiony w tresci wytworu przez ECHO-048) | pkt 4: `DEC L43` `droga uruchomienia Klinga (MCP z konta aplikacji albo API z kluczem) pozostaje wyborem wlasciciela` | zrodlo historyczne: pliki PROD-002 powstaly pod Kling 4.0; po ECHO-048 narzedziem docelowym jest Seedance 2.5; droga uruchomienia = RD-P12 (rozstrzygnieta w ECHO-069); pozycja narzedzia RD-P27 rozstrzygnieta (ECHO-048); przy sprzecznosci PL L118 z ECHO-037 i ECHO-048: sek. 7, RZ-19 |
| ECHO-048 | 2026-12-03 | `DEC L54` `Narzedzie docelowe = Seedance 2.5 (16A)`; cytat wlasciciela: `DEC L54` `16A, 15A` | zakres mowy i dzwieku NIE jest decyzja: `DEC L54` `zakres mowy/dzwieku (pytanie wlasciciela o ElevenLabs i lip-sync, 2026-12-03) NIE jest decyzja`; wariant (2.5 czy flash) i droga uruchomienia nie byly rozstrzygniete w tym wpisie (droga: pozniej ECHO-069, sek. 1.5) | narzedzie docelowe wytworu = Seedance 2.5 (prompt po angielsku, klip 4-30 s, do 30 obrazow referencyjnych, 24 fps; glos polski poza modelem); RD-P27 rozstrzygnieta; strategia mowy: RD-P03, RD-P04; wariant: RD-P10; droga uruchomienia: RD-P12 (rozstrzygnieta w ECHO-069); limit rund i PASS z uwagami (15A) dotycza procesu, nie tresci rejestru |

### 1.2 Inne wpisy ECHO, od ktorych zalezy rejestr

| ECHO | Data | Co rozstrzyga | Granice (czego nie rozstrzyga) | Skutek dla rejestru |
|---|---|---|---|---|
| ECHO-003 | 2026-11-27 | `DEC L9` `propozycje nowego brzmienia kwestii` tylko w raporcie, jako PROPOZYCJA | nic nie trafia do plikow scenariuszy | wszystkie warianty tekstowe w kartach to PROPOZYCJE; scenariusz niezmieniony |
| ECHO-005 | 2026-11-27 | `DEC L11` `tylko E01 i E02`; E03 poza zakresem | E03 do przebudowy przez wlasciciela | E03 tylko w sek. 8 (informacyjnie) |
| ECHO-008 | 2026-11-27 | `DEC L14` `jezyk polski jest bardzo wazny`; system wideo ma generowac obraz i dzwiek | `DEC L14` `ostateczna regula audio zostaje do decyzji wlasciciela`; wymog dzwieku nie uchyla zasady "bez muzyki w klipach" z handoffu | regula audio i strategia dialogow pozostaja otwarte (RD-P03, RD-P04) |
| ECHO-022 | 2026-11-27 | `DEC L28` `Potwierdzone bez poprawek` (granice G1-G7) | granice dotycza tematow; zmiana wymaga ECHO | G2 i G3 sa podstawa rejestru; ROZBIEZNOSC ZRODEL procesowa z WT: sek. 7, RZ-17 |
| ECHO-023 | 2026-11-27 | `DEC L29` `Temat warunkow komercyjnych i filtrow tresci` jako osobny temat po badaniach | wyniki tematu nie sa wejsciem rejestru | filtry tresci i prawa do twarzy/glosu: BRAK DANYCH (RD-P11, RD-P15, RD-K15) |
| ECHO-034 | 2026-11-28 | `DEC L40` `na razie rozwazamy wylacznie Gemini Omni 1.2 Flash` i Kling 4.0 (zakres sprzed ECHO-048) | pozostale systemy odlozone, nie skasowane; wybor u wlasciciela | wpis historyczny; po ECHO-048 test zerowy w RD-P20 dotyczy Seedance 2.5 |
| ECHO-038 | 2026-11-28 | `DEC L44` `drugi plik o tej samej tresci` w formie tekstowej (.txt) dla Sceny 1 | temat PROD-003 | nie wymaga decyzji w rejestrze (pytanie "Word zamiast .txt" w ECHO-038 pkt 4 dotyczy PROD-003) |
| ECHO-040 | 2026-11-28 | `DEC L46` `tylko i wylacznie szczegolowo pierwszej sceny` | inne sceny tylko w zakresie wymaganym | w rejestrze Scena 1 szczegolowo tylko tam, gdzie decyzja jej dotyczy (RD-P02, P05, P16-P18, P24) |
| ECHO-041 | 2026-11-28 | `DEC L47` `kadry bez postaci` i przejscia maja byc zachowane; kadry spoza SC = PROPOZYCJA REZYSERSKA | nie wskazuje ilosci ani zatwierdzajacego | sek. 6 oraz RD-P21, RD-P22, RD-P23 |
| ECHO-042 | 2026-11-28 | `DEC L48` `Dzialaj na Sonet piec i pol` | dotyczy modelu rol w nowych tematach pakietu | metadane tematu (naglowek) |
| ECHO-044 | 2026-11-28 | `DEC L50` `sceny pociete na ujecia` (odczyt Orkiestratora: podzial sekwencji E01 na ujecia, tematy ZERO-UJECIA; luki w czasie jako PROPOZYCJA kadrow, `DEC L50` `PROPOZYCJA REZYSERSKA do Twojej akceptacji`) | dopisek "do Twojej akceptacji" jest ODCZYTEM Orkiestratora, nie odpowiedzia wlasciciela na RD-P21..P23 (odpowiedz wlasciciela: ECHO-061, sek. 1.5); os w ms dla innych scen odlozona | wplyw na RD-P01 (luki metrazu), RD-P21, RD-P22, RD-P23; ZERO-UJECIA jako pliki zalezne (sek. 10) |
| ECHO-043 | 2026-11-28 | `DEC L49` `Pula rownoleglych tematow = 4` | pytanie 13 (przejscie zamykajace ANALIZA-003) nadal bez odpowiedzi | ANALIZA-003 jest wejsciem rzedu 4 (sek. 0.1) |
| ECHO-045 | 2026-11-28 | `DEC L51` `Tresc pierwszego i drugiego serialu jest zaakceptowana` (odczyt Orkiestratora w DEC L51: scenariusze E01 i E02 w wersjach `_rev` sa podstawa produkcji; E03 poza zakresem) | wg odczytu Orkiestratora w DEC L51 akceptacja tresci NIE rozstrzyga decyzji kanonicznych z ANALIZA-001 (D-01..D-15) i ANALIZA-002 (D-01..D-17) ani sprzecznosci wewnatrz scenariuszy; wymagaja one jednoznacznej odpowiedzi wlasciciela; wskazanie luk z gory = ten rejestr | rejestr zbiera te decyzje jako pytania ABC (sek. 2-4, 9); zadna pozycja nie zostaje uznana za rozstrzygnieta przez ECHO-045; scenariusz E01 pozostaje podstawa (rzad 1) |
| ECHO-046 | 2026-12-03 | `DEC L52` `Tak, zeby nie trzeba bylo nic tlumaczyc, tylko wklejac konkretne sceny z podzialem na milisekundy.` (odczyt Orkiestratora w DEC L52: samowystarczalne pliki scen dla kazdej sekwencji) | `DEC L52` `milisekundowa precyzja zostaje planem wzorcowym i kryterium kontroli, nie gwarancja modelu` | wymog dotyczy plikow scen (inne tematy pakietu), nie tego rejestru; w rejestrze: RD-P09, RD-P14 (os w ms i siatka klatek), sek. 5 |
| ECHO-047 | 2026-12-03 | `DEC L53` `System musi znac dokladnie wszystko co ma nagrac` (odczyt Orkiestratora w DEC L53: warstwa wykonania aktorskiego dla kwestii i ujec) | `DEC L53` `model nie gwarantuje identycznego tembru i akcentu w kolejnych klipach`; nic nie dopisuje do kanonu | wymog dotyczy plikow scen; w rejestrze: RD-K10 (jezyk kwestii), RD-P04 (strategia dialogow), RD-P17 (glos Marty), RD-P05 (mowcy w klipie) |

Pozostale wpisy ECHO (001-002, 004, 006-007, 009-019, 021, 024-026, 028-029, 032-033, 035, 039, 049, 063-068, 070) dotycza procesu, badan dostawcow lub pakietu jako calosci i nie zawieraja decyzji kanonicznych ani produktowych dla pozycji rejestru (wpisy ECHO-050..070 sa omowione w sek. 1.5, wlacznie z tymi, ktore dotycza procesu).

### 1.3 Lista decyzji podjetych w skrocie (tylko pozycje rozstrzygajace tresc rejestru)

| Nr | Decyzja | ECHO | Pozycje rejestru, na ktore wplywa |
|---|---|---|---|
| 1 | Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie | ECHO-020 | RD-K01 (rozstrzygnieta), RD-K02, RD-K10, RD-K26 |
| 2 | Brak rankingu i rekomendacji narzedzi; wybor u wlasciciela | ECHO-027 | RD-P10, RD-P12, RD-P20 |
| 3 | W porownaniach tylko najnowsze wersje systemow w grze | ECHO-030, ECHO-031 | RD-P10 (Seedance 2.5 i 2.5 flash) |
| 4 | Os czasu w milisekundach dla Sceny 1 jako plan wzorcowy | ECHO-036 | RD-P09, RD-P14 |
| 5 | Narzedziem docelowym jest Seedance 2.5 (zastepuje Kling 4.0 z ECHO-037); wariant u wlasciciela, droga uruchomienia rozstrzygnieta w ECHO-069 (wiersz 12) | ECHO-048 | RD-P10, RD-P12 (rozstrzygnieta, ECHO-069), RD-P20, RD-P27 (rozstrzygnieta) |
| 6 | Pliki scen: samowystarczalne, z osia w ms i zsynchronizowanymi tekstami; warstwa wykonania aktorskiego (odczyt Orkiestratora; zakres mowy i dzwieku nie jest decyzja) | ECHO-046, ECHO-047 | RD-P04, RD-P09, RD-P14 |
| 7 | Wolska = Anna, 51 lat (zgodnie z E03) | ECHO-052 | RD-K24 (rozstrzygnieta) |
| 8 | Pawel umiera T0 04:14; dodane ujecie Dabrowskiego z Vera | ECHO-053 | RD-K06, RD-K07 (rozstrzygniete), RD-K23 (kontekst) |
| 9 | E01 = 60 min z czolowka i Scena 15 | ECHO-058 | RD-P01 (rozstrzygnieta), RD-K14 (czesciowo) |
| 10 | Karolina: ciemne wlosy do ramion, zielona kurtka | ECHO-060 | RD-K16 (rozstrzygnieta), RD-K27 (czesciowo) |
| 11 | Wypelnienia przygotowuje Operator sam, bez pytania wlasciciela; w kontekscie i powiazane z scena (etykieta WYPELNIENIE) | ECHO-061 | RD-P21, RD-P22, RD-P23 (rozstrzygniete) |
| 12 | Sterowanie generowaniem: lokalny skrypt Pythona na czystym REST API (nie MCP) | ECHO-069 | RD-P12 (rozstrzygnieta) |
| 13 | Aga w E02 sc. 3 rozpoznaje oboje rodzicow; jedna os czasu Very i Agi; zmiany E02 (montaze 1 i 7, prolog T+9, zasada "bez mezczyzn", telefon satelitarny) | ECHO-050, ECHO-051, ECHO-054..057 | RD-K02 (czesciowo), RD-K12 (kontekst), RD-K14 (czesciowo); sek. 8 |
| 14 | Ujecia w dwoch stylach (realistyczny i anime), wybor stylu pozniej | ECHO-059 | RD-P28 (kontekst); pytanie o styl nie ma karty |
| 15 | Glos polski generowany w ElevenLabs (zalozenie wlasciciela); instrukcje glosu z pelnym kontekstem | ECHO-062, ECHO-066..068 | RD-P04, RD-P15 (kontekst) |

### 1.4 Ustalenia archiwalne bez wpisu ECHO (rzad 4) — NIE sa liczone jako podjete

Log decyzji rewizyjnych z archiwum (ADR, bez dat) zawiera ustalenia z wczesniejszych sesji. Wedlug zasady DEC L3 nie sa decyzjami zapisanymi w DECYZJE.md; wedlug przegladu (PRZ sek. 2) czesc z nich zostala wdrozona do scenariuszy. Rejestr podaje je jako material, a potwierdzenie jednym zdaniem to pytanie Q-H w sek. 9. Dotyczy tylko tego, co wplywa na E01.

| ID | Ustalenie (ADR) | Stan w SC (rzad 1) | Uwagi |
|---|---|---|---|
| RD-H01 | `ADR L12` `Nazwa wirusa = „wirus Y"` (klinicznie HYV-1) | zgodne: `SC L593` `WIRUS Y (HYV-1)` | "ADAM-1" nadal w materialach produkcyjnych (RZ-20) |
| RD-H02 | `ADR L16` `„Adam" zostaje WYŁĄCZNIE jako:` kryptonim projektu Very i tytul E01 | zgodne: `SC L273` `Napis pod nią: "Adam".` oraz `SC L919` `Jedno słowo: "Adam."` | wplywa na RD-P08 (tekst w obrazie) |
| RD-H03 | `ADR L22` `Sugerowane: **„Tomasz Kamiński"**.` (pacjent zero) | E01 nie podaje pacjenta zero (brak nazwiska w SC) | dotyczy E02; informacyjnie |
| RD-H04 | os Very i Agi: `ADR L25` `Vera urodziła Agę w wieku 30 lat.`; napisy P1-P4 | zgodne: `SC L186` `WARSZAWA. 40 LAT WCZEŚNIEJ` [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”], `SC L431` `OK. 11 LAT PO PRZYJEŹDZIE`, `SC L615` `OK. 25 LAT PO PRZYJEŹDZIE`, `SC L869` `DWA LATA PO WYJEŹDZIE Z WARSZAWY` | materialy produkcyjne maja stare napisy (RZ-04, RZ-05, RZ-06); ECHO-051 (jedna os czasu Very i Agi, P2 Vera 35 lat, P3 Vera 49 lat) zgadza sie z wiekiem w SC (RZ-06) |
| RD-H05 | `ADR L42` `Zasiać przyjaźń Marta–Aga` | wdrozone czesciowo i budzi zastrzezenia: `SC L164` `Słuchaj -- ta koleżanka Agi Bryk ze studiów, Marta` | patrz RD-K13 |
| RD-H06 | `ADR L44` `Metraż realny ~52 min + czołówka (62 s)` | niewdrozone, sprzeczne: `SC L3` `Format: ok. 60 minut` | patrz RD-P01 (rozstrzygnieta w ECHO-058: 60 min z czolowka) |
| RD-H07 | `ADR L31` `Usunąć Idę i wszystkie poboczne wątki Very.` | E01 nie zawiera postaci Idy (brak w SC) | dotyczy E02; informacyjnie |
| RD-H08 | `ADR L7` `Załoga Ares IV = 55 osób` | E01 nie podaje liczby zalogi; sprzecznosc zrodel E03: `UKS L11` `Liczebność załogi Ares IV — 6 czy 55?` | E03 poza zakresem (ECHO-005); informacyjnie |

### 1.5 Decyzje ECHO-050..070 i ich skutek dla rejestru (stan na 2026-12-05)

Zasada czytania wpisow: status ROZSTRZYGNIETA opiera sie na slowach wlasciciela (pole "Cytat" we wpisie ECHO) i na tresci wpisu. Fragmenty oznaczone we wpisie jako ODCZYT ORKIESTRATORA (do sprostowania jednym zdaniem) sa cytowane jako odczyty, nie jako odpowiedzi wlasciciela (tak samo jak ECHO-044). Litery odpowiedzi wlasciciela ("1a", "11a") sa literami jego listy pytan; karty rejestru nazywaja wlasciwy wariant (A, B, C) albo "odpowiedz wlasna". Wykonanie zmian w scenariuszach E01 i E02 (ECHO-070) nie jest dzielem tego rejestru. Pozycje, do ktorych wlasciciel sie nie odniosl, zostaja OTWARTE (DEC L78: otwarte nadal m.in. Piotr, Michal, Dabrowski maz lub partner, rok terazniejszosci, Marta i Aga, logika Sceny 15, instytucje, kolejnosc poczatku, zakonczenie).

| ECHO | Odpowiedz wlasciciela (cytat) | Pozycje rejestru i sek. 8 | Stan pozycji po wpisie | Granice (czego wpis nie rozstrzyga) |
|---|---|---|---|---|
| ECHO-050 | `DEC L56` `Cytat: "1a"` (Aga w E02 sc. 3 rozpoznaje oboje rodzicow) | RD-K02; AN2 D-02 (sek. 8) | AN2 D-02 ROZSTRZYGNIETA (wariant A); RD-K02 OTWARTA, czesciowo rozstrzygnieta (nota i obsada) | podobienstwo Very i Agi (wariant B karty) i konkretne zmiany tekstu: tabela zmian (ZERO-KANON-001), nie rejestr |
| ECHO-051 | `DEC L57` `Cytat: "2a"` (jedna os czasu Very i Agi; P2 Vera 35 lat, P3 Vera 49 lat) | RD-K12 (kontekst) | RD-K12 OTWARTA (kontekst) | rok bezwzgledny zalezy od roku terazniejszosci, ktory nie jest rozstrzygniety (odczyt Orkiestratora w tym wpisie) |
| ECHO-052 | `DEC L58` `Cytat: "3b"` (Wolska = Anna, 51 lat) | RD-K24; AN2 D-03 | ROZSTRZYGNIETA (wariant B); AN2 D-03 ROZSTRZYGNIETA | konsekwencja dla generalicy Sowy nie jest wymieniona; funkcja Wolskiej wg E03, o ile E03 ja okresla |
| ECHO-053 | `DEC L59` `Cytat: "4a"` (Pawel umiera T0 04:14; Dabrowski z ujeciem z Vera) | RD-K06, RD-K07, RD-K23 | RD-K06 (wariant B) i RD-K07 (wariant A) ROZSTRZYGNIETE; RD-K23 OTWARTA (kontekst) | tresc ujecia Dabrowskiego z Vera (nowy element, WYPELNIENIE wg odczytu Orkiestratora) |
| ECHO-054 | `DEC L60` `Cytat: "5a"` (przebudowa montazy 1 i 7 w E02) | AN2 D-08 (sek. 8) | AN2 D-08 ROZSTRZYGNIETA (wariant A); brak pozycji E01 | E02 poza zakresem pakietu E01 |
| ECHO-055 | `DEC L61` `Cytat: "a"` (prolog E02 = T+9 ze zdaniem o zgubionym kursie) | AN2 D-05; RD-K14 (czesc) | ROZSTRZYGNIETA wg odczytu Orkiestratora (litera "a" bez numeru, odczyt: `DEC L61` `odpowiedz "a" bez numeru czytam jako 6A`); RD-K14 OTWARTA, czesciowo rozstrzygnieta | logika sc. 15 w E01 pozostaje otwarta |
| ECHO-056 | `DEC L62` `Cytat: "7a"` (zasada "bez mezczyzn" w E02 absolutna) | AN2 D-06 (sek. 8) | AN2 D-06 ROZSTRZYGNIETA (wariant A) | E02 poza zakresem; wyjatki: zmarli z E01 i zdjecia (wg wpisu) |
| ECHO-057 | `DEC L63` `Cytat: "8a"` (telefon satelitarny: w E02 "oddzwonie rano", przyjecie w E03) | AN2 D-10 (sek. 8) | AN2 D-10 ROZSTRZYGNIETA (wariant A) | E03 poza zakresem (ECHO-005) |
| ECHO-058 | `DEC L64` `Cytat: "9a"` (E01 = 60 min z czolowka i Scena 15) | RD-P01, RD-K14 (czesc); PL D1 (czesc E01) | RD-P01 ROZSTRZYGNIETA (wariant A); RD-K14 OTWARTA, czesciowo rozstrzygnieta | metraz E02: wpis mowi tylko `DEC L64` `E02 po ECHO`; faktyczny metraz E01 wynika z plikow scen (odczyt Orkiestratora) |
| ECHO-059 | `DEC L65` `10 wariant a + b będziemy realizować ujęcia zarówno w jednym jak i w drugim stylu` | RD-P28 (kontekst); pytanie o styl nie ma karty w rejestrze | RD-P28 OTWARTA (kontekst) | ostateczny wybor stylu to pozniejsza decyzja wlasciciela |
| ECHO-060 | `DEC L66` `Cytat: "11a"` (Karolina: ciemne wlosy do ramion, zielona kurtka) | RD-K16, RD-K27 | RD-K16 ROZSTRZYGNIETA (wariant A); RD-K27 OTWARTA, czesciowo rozstrzygnieta | plan kostiumow per scena i dzien |
| ECHO-061 | `DEC L67` `12a - Wypełnienia sam przygotowujesz, nie pytasz się mnie.` | RD-P21, RD-P22, RD-P23 | wszystkie trzy ROZSTRZYGNIETE (odpowiedz wlasna) | kto kontroluje wypelnienia poza wlascicielem: wpis tego nie okresla |
| ECHO-062 | `DEC L68` `Cidens może się połączyć z Eleven Labs i tak będziemy to generować, więc pytanie bezzasadne.` (pyt. 13 uchylone) | RD-P04, RD-P15 (kontekst) | RD-P04 i RD-P15 OTWARTE (kontekst) | szczegoly techniczne audio: NIEPOTWIERDZONE (wg wpisu do testu zerowego) |
| ECHO-063 | `DEC L69` `Cytat: "14a"` (RESEARCH-004 przed PROCES-004) | brak pozycji rejestru (kolejnosc tematow) | bez wplywu na statusy | filtry tresci i prawa (RD-K15, RD-P11, RD-P15, RD-P19) zaleza od wynikow tematu ECHO-023, ktore nie sa wejsciem rejestru |
| ECHO-064 | `DEC L70` `Cytat: "15a"` (warstwa wykonania aktorskiego jako osobne tematy UJECIA-006b..011b) | brak pozycji rejestru | bez wplywu na statusy | rozwija ECHO-047 dla plikow ujec |
| ECHO-065 | `DEC L71` `Tak, zatwierdzam rundę dla tych pięciu` | caly rejestr (aktualizacja o ECHO-050..064 wg zakresu wpisu) | podstawa tej aktualizacji | zakres: poprawki wskazanych zarzutow; bez dalszych rund |
| ECHO-066 | `DEC L72` `musze zobaczyć, jak krok po kroku spiąć Seedance 2.5 z Lip Sync w ElevenLabs? Tak` | RD-P04 (kontekst) | RD-P04 OTWARTA (kontekst) | `DEC L72` `wybor sciezki pozostaje Twoj` |
| ECHO-067, ECHO-068 | zlecenie instrukcji audio ElevenLabs dla E01 i wymog pola KONTEKST dla glosu (`DEC L74` `Instrukcje do głosu muszą zawierać wszystkie elementy związane z kontekstem`) | brak pozycji rejestru | bez wplywu na statusy | nie wybiera glosow z biblioteki ani nie zaklada kont (wg wpisu ECHO-067) |
| ECHO-069 | `DEC L75` `każ Claude Code napisać lokalny skrypt Pythona na czystym REST API (Podejście 2)` | RD-P12 | ROZSTRZYGNIETA (wariant A) | miejsce pierwszego uruchomienia; konto i klucze po stronie wlasciciela |
| ECHO-070 | `DEC L76` `Przygotuj dopiero, jak wprowadzisz wszystkie zmiany, które wcześniej były w pytaniach` | brak pozycji rejestru (kolejnosc i zgoda na edycje scenariuszy E01 i E02 przez ZERO-KANON-002) | bez wplywu na statusy | E03 pozostaje nietkniety (ECHO-005) |

Tabela pozycji, ktorych status sie zmienil, i liczniki: sek. 2.1. Pozycje rozstrzygniete maja w karcie pole "Rozstrzygniecie" z cytatem i wybranym wariantem; pozycje czesciowo rozstrzygniete lub z kontekstem ECHO maja pole "Decyzje ECHO dotykajace pozycji".


---

## 2. Indeks zbiorczy, kolejnosc rozstrzygania i mapowanie zrodel

Rejestr laczy w jedna liste wszystkie otwarte decyzje z: ANALIZA-001 (D-01..D-15), ANALIZA-003 (Q1..Q31, pola Decyzja R-01..R-67 oraz luki L-02 i L-03), PLAN_WDROZENIA (D1-D16), ZERO-PROD-002 (P-1..P-11 i sek. 7), konsultacji scenariuszowej (UKS), przegladu 2026-11-27 (PRZ sek. 11) oraz ANALIZA-002 (D-01..D-17, dla E02, informacyjnie, sek. 8). Pozycje powtarzajace sie w kilku zrodlach sa scalone w jedna z numerem RD. Pozycje z kartami: RD-K02..RD-K32 (kanon), RD-P01..RD-P29 (produkt; RD-P21..P23 w sek. 6); pozycje rozstrzygniete wpisami ECHO (RD-K01, RD-P27 oraz dalsze, sek. 1.5) maja status ROZSTRZYGNIETA w indeksie 2.1 i w kartach, nie maja numeru w sek. 2.2 ani pytania w sek. 9. Pozycje RD-K32 (AN3 Q31, R-10) i RD-P29 (AN3 Q23, R-67) odpowiadaja pytaniom AN3 Q21..Q31, ktorych wczesniejsza wersja rejestru nie obejmowala. Dla kazdej karty: pytanie, kontekst z cytatami, warianty A/B/C po dwa plusy i dwa minusy (PROPOZYCJE), wplyw na pakiet i klipy, status, kolejnosc. Karty pozycji rozstrzygnietych po 2026-12-03 zachowuja pelna tresc i maja dodatkowo pola "Rozstrzygniecie" i "Co zostaje otwarte".

### 2.1 Indeks zbiorczy (wszystkie pozycje)

Liczniki statusow (wyliczone z kolumny "Status" ponizszego indeksu; ta sama liczba pozycji OTWARTA ma numer w sek. 2.2 i pytanie w sek. 9; ustalenia archiwalne RD-H01..RD-H08 z sek. 1.4 nie sa liczone):

| Status | Liczba | Pozycje |
|---|---|---|
| wszystkie pozycje z kartami | 61 | RD-K01..RD-K32 i RD-P01..RD-P29 |
| ROZSTRZYGNIETA | 11 | RD-K01, RD-K06, RD-K07, RD-K16, RD-K24, RD-P01, RD-P12, RD-P21, RD-P22, RD-P23, RD-P27 |
| ZAMKNIETA (ECHO-319) | 1 | RD-K10 |
| OTWARTA (razem) | 49 | wszystkie pozostale |
| w tym OTWARTA, czesciowo rozstrzygnieta | 3 | RD-K02, RD-K14, RD-K27 |
| w tym OTWARTA, z kontekstem ECHO bez rozstrzygniecia | 5 | RD-K12, RD-K23, RD-P04, RD-P15, RD-P28 |
| w tym OTWARTA, bez zmian | 41 | pozostale |

Rozstrzygniete przed 2026-12-05: RD-K01 (ECHO-020), RD-P27 (ECHO-048); rozstrzygniete wpisami ECHO-050..070: RD-K06, RD-K07, RD-K16, RD-K24, RD-P01, RD-P12, RD-P21, RD-P22, RD-P23 (sek. 1.5).

| ID | Typ | Pytanie (skrot) | Status | Poziom zaleznosci | Kolejnosc | Zrodla (odpowiedniki) | Karta |
|---|---|---|---|---|---|---|---|
| RD-K01 | KANON | Czy widz wie w E01, ze Aga jest corka Very? | ROZSTRZYGNIETA (ECHO-020) | - | - (podjeta) | AN1 D-01, PL D10, AN2 D-01 | sek. 1 |
| RD-K02 | KANON | Jak E01 ma zrealizowac ECHO-020 (widz wie od E01, ze Vera jest matka Agi, a Aga jeszcze nie): co z nota i obsada, ktore mowia odwrotnie, i czy wsad ... | OTWARTA (czesc: ECHO-050) | 0 | 4 | AN1 E01-01, E01-14, E01-32 (D-01 rozstrzygnieta ECHO-020); ... | sek. 3 |
| RD-K03 | KANON | Kiedy zaczyna sie milczenie Ares IV w E01 (od T-11, od T0, czy awaria a potem zerwanie) i jak ma je liczyc E03? | OTWARTA | 0 | 1 | AN1 D-02, E01-02, E01-11; ... | sek. 3 |
| RD-K04 | KANON | Co robi Vera w sc. 3 (niszczy ostatnia probke, rozsyla wirusa czy pozostaje to tajemnica) i jak wirus trafia z Oslo do Warszawy? | OTWARTA | 0 | 6 | AN1 D-03, E01-13, E01-24; ... | sek. 3 |
| RD-K05 | KANON | Kiedy Vera i Marek zostali para: przed scena przy tablicy w P2 (dlugoletnie malzenstwo) czy w jej trakcie? | OTWARTA | 1 | 24 | AN1 D-04, E01-03; ... | sek. 3 |
| RD-K06 | KANON | W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14? | ROZSTRZYGNIETA (ECHO-053) | - | - (podjeta) | AN1 D-05, E01-16, E01-04; ... | sek. 3 |
| RD-K07 | KANON | Czy smierc Dabrowskiego ma ujecie lub sygnal w E01? | ROZSTRZYGNIETA (ECHO-053) | - | - (podjeta) | AN1 D-06, E01-12; ... | sek. 3 |
| RD-K08 | KANON | Czy Piotr ma w E01 imie lub twarz (w dialogu, na zdjeciu, oba, czy bez zmian)? | OTWARTA | 1 | 7 | AN1 D-07, E01-11, E01-34; ... | sek. 3 |
| RD-K09 | KANON | Czy los Michala jest w E01 potwierdzony (niedopowiedzenie, ujecie ekranu telefonu, czy dopiero E02)? | OTWARTA | 2 | 25 | AN1 D-08, N-08; ... | sek. 3 |
| RD-K10 | KANON | Jaka jest regula jezykowa Very i Agi w E01 (norweski, polski) i w jakim jezyku w klipie maja zabrzmiec kwestie norweskie i polskie kwestie Very w P1? | ZAMKNIETA (ECHO-319) | - | - (zamknieta) | AN1 D-10, E01-15; ... | sek. 3 |
| RD-K11 | KANON | Czy Dabrowski jest bylym mezem czy bylym partnerem Very i jakie nazwisko nosi Aga? | OTWARTA | 0 | 26 | AN1 D-11, E01-39; ... | sek. 3 |
| RD-K12 | KANON | Czy podajemy rok teraznosci (i tym samym epoke blokow przeszlosci), czy zostaje "bez roku"? | OTWARTA (kontekst: ECHO-051) | 0 | 2 | AN1 D-12, E01-25, E01-26, N-09 | sek. 3 |
| RD-K13 | KANON | Jakie jest zrodlo przyjazni Marty i Agi ("ze studiow", "z akademika", inne) i czy E01 ma ja czytelnie zasiac? | OTWARTA | 2 | 27 | AN1 D-13, E01-10, E01-40, E01-31; ... | sek. 3 |
| RD-K14 | KANON | Jaka jest logika sc. 15 (T+8, stan zalogi gazowca) i czy sc. 15 wchodzi do E01 i do wsadu? | OTWARTA (czesc: ECHO-055, ECHO-058) | 3 | 28 | AN1 D-14, E01-29, E01-17; ... | sek. 3 |
| RD-K15 | KANON | Czy realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, PSE, Szpital Bielanski, UW, Gazoport Swinoujscie) zostaja, czy zastepujemy je fikcyjnymi? | OTWARTA | 0 | 8 | AN1 D-15, E01-23, E01-28, E01-45; ... | sek. 3 |
| RD-K16 | KANON | Jakie wlosy (kolor, dlugosc, fryzura) ma Karolina w calym E01: jasne czy ciemnobrazowe do ramion? | ROZSTRZYGNIETA (ECHO-060) | - | - (podjeta) | AN3 Q1, R-07, L-01; ... | sek. 3 |
| RD-K17 | KANON | Czy dinozaur na swetrze Michala ma okulary i jaki ma kolor? | OTWARTA | 0 | 5 | AN3 Q2, R-09; ... | sek. 3 |
| RD-K18 | KANON | Ktora kolejnosc obowiazuje na poczatku odcinka: sc. 2, P1, sc. 3 (scenariusz) czy sc. 2, sc. 3, P1 (materialy produkcyjne)? | OTWARTA | 0 | 18 | AN3 Q9, R-02; ... | sek. 3 |
| RD-K19 | KANON | Jak konczy sie odcinek: wedlug scenariusza (Aga "To niemozliwe", Vera, czern, sc. 15) czy wedlug noty (Marta z zolta teczka i zdjeciem Piotra, Aga ... | OTWARTA | 2 | 9 | AN3 Q10, R-26, R-28; ... | sek. 3 |
| RD-K20 | KANON | Jaki stroj i wyglad ma Marta (bluza PSE, marynarka, "mundur") i Vera w kazdej epoce? | OTWARTA | 1 | 12 | AN3 Q15, R-11, R-12, L-01 | sek. 3 |
| RD-K21 | KANON | Gdzie lezy sweter w sc. 10 i 14: na krzesle czy na fotelu, i czy to "pokoj" czy "mieszkanie" Karoliny? | OTWARTA | 1 | 19 | AN3 Q16, R-13, L-02; ... | sek. 3 |
| RD-K22 | KANON | Czy kolega z PSE w sc. 11 nadal ma sie nazywac "Marek" (zmiana imienia to zmiana kwestii)? | OTWARTA | 0 | 29 | AN3 Q17, R-59; ... | sek. 3 |
| RD-K23 | KANON | Czy porzadkujemy os T w E01 (trzy cofniecia kolejnosci i SMS-y Michala), przestawiajac segmenty, zmieniajac etykiety, czy zostawiamy jak jest? | OTWARTA (kontekst: ECHO-053) | 1 | 13 | AN1 E01-08, E01-07, N-04, E01-06, N-06 (kolejnosc poprawek: AN1 f1 krok 2-3; bez numeru D); ... | sek. 3 |
| RD-K24 | KANON | Jakie imie i wiek ma Wolska (E01 pokazuje tylko "Wicepremier Wolska", bez imienia i bez zblizenia twarzy)? | ROZSTRZYGNIETA (ECHO-052) | - | - (podjeta) | PL D4, sek. 4B; ... | sek. 3 |
| RD-K25 | KANON | Ile lat temu opublikowal Dabrowski artykul (ok. 12 czy 18) i co z liczba "pieciu plus trzynastu lat" w P4? | OTWARTA | 0 | 30 | PL D7; ... | sek. 3 |
| RD-K26 | KANON | Co oznacza "dwie sekwencje genetyczne / To niemozliwe" w Zero Day i czy rozwijamy watek odpornosci ("ocalaly chlopiec")? | OTWARTA | 1 | 31 | PL D8; ... | sek. 3 |
| RD-K27 | KANON | Jaki plan kostiumow ma Karolina per scena i dzien (sc. 1, sc. 9 w T-6, sc. 10 w T-5, sc. 14 w T0): jeden staly stroj, kostium zmienny w ... | OTWARTA (czesc: ECHO-060) | 3 | 32 | AN3 R-08, L-01; UAF L25; N02 L24; ... | sek. 3 |
| RD-K28 | KANON | Jaki plan stanow mapy PSE na osi T przyjmujemy: wedlug scenariusza (sc. 5: telebimy spokojne, bez zmiany mapy) czy wedlug U03 i U05 (sc. 5: ... | OTWARTA | 3 | 33 | AN3 R-50, R-51, L-06; U03 L64; U05 L68-L72; ... | sek. 3 |
| RD-K29 | KANON | Czy przypis o V. Strand w artykule Dabrowskiego ma miec jedno brzmienie w calym E01, czy zostaja dwa rozne brzmienia w dwoch scenach (sc. 8 ... | OTWARTA | 0 | 34 | AN3 R-54; AN1 E01-27; U05 L77; SC L819, L889; ... | sek. 3 |
| RD-K30 | KANON | Ktory dzien osi T maja sceny 1 i 2 (SC nie podaje T; beaty dopisuja T-14) i czy potwierdzamy go jako dzien sc. 1-2? | OTWARTA | 2 | 15 | AN3 R-62; AN1 N-10; SC L12, L63, L127; ... | sek. 3 |
| RD-K31 | KANON | Czy mieszkanie Very i Marka w P2 (ok. 11 lat po przyjezdzie) i w P3 (ok. 25 lat po przyjezdzie) to jedno mieszkanie pokazane w dwoch ... | OTWARTA | 0 | 35 | AN3 L-02; SC L428, L495, L612, L634; ... | sek. 3 |
| RD-K32 | KANON | Czy nazwisko Michala w materialach ma byc zgodne z SC (Zawadzki), czy zmiana nazwiska jest zamierzona (N02: Wisniewski)? | OTWARTA | 0 | 36 | AN3 Q31, R-10 | sek. 3 |
| RD-P01 | PRODUKT | Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim? | ROZSTRZYGNIETA (ECHO-058) | - | - (podjeta) | AN1 D-09, E01-30, sek. d4; ... | sek. 4 |
| RD-P02 | PRODUKT | Ktora wersja Sceny 1 jest baza produkcji i jaki jest jej metraz (75 s z PROD-002, ok. 210 s z SC, 84 s z rozpiski)? | OTWARTA | 0 | 20 | AN3 Q3, R-34, R-40; ... | sek. 4 |
| RD-P03 | PRODUKT | Czy regula audio to "dwie warstwy" (w klipie dialog, ambient i efekty bez muzyki, muzyka w montazu) i czy dopuszczamy muzyke diegetyczna (kawiarnia, ... | OTWARTA | 0 | 10 | AN3 Q4, R-21, R-22, R-24, R-43, R-57, L-11; ... | sek. 4 |
| RD-P04 | PRODUKT | Jaka strategia dialogow przy polskim glosie powstajacym poza modelem (ECHO-048): ruch ust w klipie wg angielskiej kwestii z promptu i dopasowanie w ... | OTWARTA (kontekst: ECHO-062, ECHO-066) | 2 | 21 | AN3 Q5, L-05; ... | sek. 4 |
| RD-P05 | PRODUKT | Czy w jednym klipie Seedance 2.5 moze mowic kilka osob kolejno (jedna naraz), czy zostaje zasada "jedna osoba na klip"? | OTWARTA | 1 | 37 | AN3 Q7, R-35; ... | sek. 4 |
| RD-P06 | PRODUKT | Jaki rytm i czas ma montaz Zero Day (3-4 s, 5 s czy ok. 7 s na ujecie) i jak konczy sie muzyka sc. 14? | OTWARTA | 3 | 16 | AN3 Q12, R-24, R-25; ... | sek. 4 |
| RD-P07 | PRODUKT | Jaki typ i czas maja oba czarne ekrany sc. 14 (ciecie czy fade; ile ms)? | OTWARTA | 4 | 38 | AN3 Q13, R-27, L-08; ... | sek. 4 |
| RD-P08 | PRODUKT | Gdzie realizujemy napisy T i P1-P4, paski TV, SMS-y i ekrany: w montazu czy w obrazie, i po polsku? | OTWARTA | 1 | 11 | AN3 Q14, R-45, L-10; ... | sek. 4 |
| RD-P09 | PRODUKT | Jaka tolerancje czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL i EN przyjmujemy do osi? | OTWARTA | 2 | 39 | AN3 Q18, L-09, R-18; ... | sek. 4 |
| RD-P10 | PRODUKT | Wariant i rozdzielczosc: Seedance 2.5 (4-30 s, do 4k, klatka koncowa, do 30 obrazow referencyjnych) czy Seedance 2.5 flash (4-30 s, maks. 720p, do 10 ... | OTWARTA | 1 | 40 | AN3 Q19, R-29, R-33, L-04, L-15; ... | sek. 4 |
| RD-P11 | PRODUKT | Czy przed pelnym wsadem robimy test scen ryzykownych dla filtrow tresci (wysypka, martwi marynarze, laboratorium z fiolka, marki)? | OTWARTA | 0 | 22 | AN3 Q20, L-17; ... | sek. 4 |
| RD-P12 | PRODUKT | Jaka droga uruchomienia Seedance 2.5: API BytePlus ModelArk (klucz API), oficjalne CLI arkcli, czy serwer MCP spoza dostawcy? | ROZSTRZYGNIETA (ECHO-069) | - | - (podjeta) | ECHO-037 pkt 4 (zasada: droge wybiera wlasciciel); ... | sek. 4 |
| RD-P13 | PRODUKT | Jaki jest kanal i model wydania serialu (platforma, odcinki co tydzien czy calosc, pokaz zamkniety)? | OTWARTA | 0 | 41 | PL D16, F7; ... | sek. 4 |
| RD-P14 | PRODUKT | Jak traktujemy siatke klatek 24 fps (41,667 ms na klatke) wobec osi czasu w ms: os w ms zaokraglona do klatek, os w ms jako plan z kontrola na ... | OTWARTA | 1 | 23 | P2 P-9, sek. 1 i sek. 6 krok 2; ... | sek. 4 |
| RD-P15 | PRODUKT | Skad biora sie obrazy referencyjne postaci (reference_image), plansze tla i probki glosu, skoro w repozytorium nie ma zadnych obrazow ani nagran? | OTWARTA (kontekst: ECHO-062) | 2 | 17 | P2 sek. 3 i sek. 7 poz. 1, 2, 3; ... | sek. 4 |
| RD-P16 | PRODUKT | Jak zapewnic ciaglosc postaci i kadru miedzy klipami: klatka startowa (i koncowa) bez obrazow referencyjnych, obrazy referencyjne (reference_image) ... | OTWARTA | 3 | 42 | P2 P-3, sek. 3 (Kxx_last_frame.png); ... | sek. 4 |
| RD-P17 | PRODUKT | Jak realizujemy glos Marty w Scenie 1 (kwestie L08 i L10 przez telefon): glos w klipie z referencja barwy, cisza w klipie i glos w montazu, czy glos ... | OTWARTA | 3 | 43 | P2 P-4, sek. 3 (VOICE_MARTA); ... | sek. 4 |
| RD-P18 | PRODUKT | Jak dlugi ma byc insert swetra w Scenie 1: 4 s (pelny klip, minimum Seedance 2.5), 2 s (przyciety w montazu) czy usuniety? | OTWARTA | 1 | 44 | P2 P-6, T3; ... | sek. 4 |
| RD-P19 | PRODUKT | Jakie jest zrodlo muzyki (kompozytor, biblioteka z licencja komercyjna, generator z licencja) dla warstwy montazu? | OTWARTA | 4 | 45 | PL D14, F5; ... | sek. 4 |
| RD-P20 | PRODUKT | Czy przed pelnym wsadem robimy test zerowy (jeden klip) i czy test obejmuje tylko Seedance 2.5, czy tez wariant 2.5 flash? | OTWARTA | 0 | 3 | PL D2 (czesc: zakres testu), D3 (czesc: test); ... | sek. 4 |
| RD-P21 | PRODUKT | Czy dopuszczamy kadry uzupelniajace spoza scenariusza (establishing, detale, kadry przejsciowe, puste kadry, atmosfera, przebitki)? | ROZSTRZYGNIETA (ECHO-061) | - | - (podjeta) | ECHO-041; ... | sek. 6 |
| RD-P22 | PRODUKT | W jakiej ilosci dopuszczamy kadry uzupelniajace spoza scenariusza (limit na sekwencje, na minute ekranowa, czy limit czasu)? | ROZSTRZYGNIETA (ECHO-061) | - | - (podjeta) | ECHO-041; ... | sek. 6 |
| RD-P23 | PRODUKT | Kto zatwierdza kadry uzupelniajace spoza scenariusza: wlasciciel kazdy, wlasciciel katalog a kontrola jakosci pojedyncze, czy operator pakietu te ... | ROZSTRZYGNIETA (ECHO-061) | - | - (podjeta) | ECHO-041; ... | sek. 6 |
| RD-P24 | PRODUKT | Czy Karolina ma w Scenie 1 plecak (lub torbe)? | OTWARTA | 0 | 46 | P2 sek. 7 poz. 10; ... | sek. 4 |
| RD-P25 | PRODUKT | Czy tytul "ZERO" pojawia sie w Scenie 1 (w montazu na K01 w 6000-8000 ms albo na poczatku K02), czy tylko w czolowce odcinka? | OTWARTA | 2 | 47 | P2 P-7, T9, E014-E019; AN3 R-41; PL D12; ... | sek. 4 |
| RD-P26 | PRODUKT | Jaka muzyka w Scenie 1: brak muzyki w calej scenie (tylko ambient), muzyka "ciepla, ambientowa, miejska" w montazu, czy tylko diegetyczna ... | OTWARTA | 1 | 48 | P2 P-8, sek. 7 poz. 13; AN3 R-21, R-43, R-57; SC L65; ... | sek. 4 |
| RD-P27 | PRODUKT | Ktore narzedzie jest narzedziem produkcyjnym (glownym) dla E01? | ROZSTRZYGNIETA (ECHO-048) | - | - (podjeta) | PL D2, L118; PRZ pyt. 8; ECHO-007, ECHO-027, ECHO-034, ECHO-037, ECHO-048 | sek. 4 |
| RD-P28 | PRODUKT | Jak zatwierdzamy look serialu (paleta, swiatlo i korekcja barwna na osi T i w epokach): tabela proponowana w pakiecie, referencje looku od ... | OTWARTA (kontekst: ECHO-059) | 0 | 49 | AN3 L-03; SC L13, L23, L66, L262; N01 L12, L14, L24; U03 L88; ... | sek. 4 |
| RD-P29 | PRODUKT | Jak realizujemy wstawki medialne (T-10, T-7, T-5, T-1): pelny kadr 16:9 z grafika i paskiem dodawanymi w montazu, czy klip z ekranem telewizora w ... | OTWARTA | 2 | 50 | AN3 Q23, R-67, L-04, L-13; ... | sek. 4 |

### 2.2 Kolejnosc rozstrzygania (PROPOZYCJA wynikajaca z zaleznosci, nie decyzja)

Zasada kolejnosci (jedyna): numer w kolumnie "Kolejnosc" wynika wylacznie z pola "zalezy od" w tej tabeli i w kartach. Kazda pozycja stoi PO wszystkich pozycjach rejestru, od ktorych zalezy (sortowanie topologiczne); w obrebie pozycji dostepnych jako nastepne pierwsza jest ta, od ktorej zalezy (bezposrednio i posrednio) najwiecej innych pozycji, przy remisie kanon przed produktem i wedlug numeru RD. "Poziom zaleznosci" = 0, gdy pozycja nie zalezy od innej pozycji rejestru (mozna odpowiedziec od razu), a n = 1 + najwyzszy poziom pozycji, od ktorych zalezy. Relacja "powiazana z" jest miekka (odpowiedzi warto dac razem) i nie narzuca kolejnosci. Zaleznosci od ECHO, od tematow poza rejestrem (RESEARCH-004, E03, pilot) i od wlasciciela nie sa pozycjami rejestru i nie wchodza do numeracji; sa podane jako warunek zewnetrzny. Kolumna "blokuje" jest wyprowadzona z odwrocenia pol "zalezy od" (plus pliki pakietu, ktore czekaja na odpowiedz). Kontrola mechaniczna (skrypt w scratchpadzie sesji): dla kazdej pary (X zalezy od Y) numer Y jest mniejszy niz numer X, a numery kolejnosci nie powtarzaja sie i nie maja luk. Pozycje bez zaleznosci i bez pozycji zaleznych (poziom 0, nie blokuja niczego) stoja wg tej zasady na koncu. Pary, ktore w pierwszej wersji zalezaly od siebie nawzajem (RD-K16 i RD-P15; RD-K12 i RD-P08), maja jeden kierunek: RD-K16 przed RD-P15 (wyglad Karoliny jest wejsciem do referencji) oraz RD-K12 przed RD-P08 (decyzja o roku w kadrze jest wejsciem do decyzji o miejscu napisow); to PROPOZYCJA kolejnosci. Wlasciciel moze odpowiadac w dowolnej kolejnosci, ale odpowiedz na pozycje zalezna ma sens dopiero po odpowiedzi na te, od ktorych zalezy. Decyzje pojedynczo (PL sek. 5): kazda odpowiedz = wpis ECHO. Poprawki tekstu scenariusza wg kolejnosci AN1 f1 to osobny temat poprawek i nie sa podstawa numeracji tego rejestru. Stan po wpisach ECHO-050..070: pozycje ROZSTRZYGNIETA (sek. 2.1) nie maja numeru; zaleznosc od pozycji rozstrzygnietej jest zapisana jako "ECHO-nnn (RD-xx rozstrzygnieta)" i nie podnosi poziomu; numeracja, poziomy i numery pytan Q-nn sa wyliczone od nowa ta sama zasada po zdjeciu pozycji rozstrzygnietych (RD-K16 jest rozstrzygnieta, wiec RD-P15 zalezy od niej tylko jako od ECHO-060).

| Kolejnosc | ID | Poziom zaleznosci | Pytanie (skrot) | Zalezy od / blokuje / powiazana z |
|---|---|---|---|---|
| 1 | RD-K03 | 0 | Kiedy zaczyna sie milczenie Ares IV w E01 (od T-11, od T0, czy awaria a potem zerwanie) i jak ma je liczyc E03? | zalezy od: decyzji o E03 (poza zakresem pakietu); blokuje: RD-K23, RD-K08, RD-K19 |
| 2 | RD-K12 | 0 | Czy podajemy rok teraznosci (i tym samym epoke blokow przeszlosci), czy zostaje "bez roku"? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-P08, RD-K20; powiazana z: RD-K25 (bez wymogu kolejnosci) |
| 3 | RD-P20 | 0 | Czy przed pelnym wsadem robimy test zerowy (jeden klip) i czy test obejmuje tylko Seedance 2.5, czy tez wariant 2.5 flash? | zalezy od: wlasciciela (ECHO-027); blokuje: RD-P04, RD-P14, RD-P05, RD-P09, RD-P10, RD-P16; powiazana z: RD-P28 (bez wymogu kolejnosci) |
| 4 | RD-K02 | 0 | Jak E01 ma zrealizowac ECHO-020 (widz wie od E01, ze Vera jest matka Agi, a Aga jeszcze nie): co z nota i obsada, ktore mowia odwrotnie, i czy wsad ... | zalezy od: ECHO-020 (podjeta); blokuje: RD-K20, RD-K10, arkusz Agi w PK-A03 |
| 5 | RD-K17 | 0 | Czy dinozaur na swetrze Michala ma okulary i jaki ma kolor? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-P15, RD-K21, RD-P18, arkusz Michala |
| 6 | RD-K04 | 0 | Co robi Vera w sc. 3 (niszczy ostatnia probke, rozsyla wirusa czy pozostaje to tajemnica) i jak wirus trafia z Oslo do Warszawy? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-K23, RD-K26; powiazana z: RD-K15 (bez wymogu kolejnosci) |
| 7 | RD-K08 | 1 | Czy Piotr ma w E01 imie lub twarz (w dialogu, na zdjeciu, oba, czy bez zmian)? | zalezy od: RD-K03; blokuje: RD-K19 |
| 8 | RD-K15 | 0 | Czy realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, PSE, Szpital Bielanski, UW, Gazoport Swinoujscie) zostaja, czy zastepujemy je fikcyjnymi? | zalezy od: ECHO-023 (RESEARCH-004); blokuje: RD-P08; powiazana z: RD-K04 (bez wymogu kolejnosci) |
| 9 | RD-K19 | 2 | Jak konczy sie odcinek: wedlug scenariusza (Aga "To niemozliwe", Vera, czern, sc. 15) czy wedlug noty (Marta z zolta teczka i zdjeciem Piotra, Aga ... | zalezy od: RD-K03, ECHO-053 (RD-K06 rozstrzygnieta), RD-K08; blokuje: RD-P06, RD-K14, RD-P07 |
| 10 | RD-P03 | 0 | Czy regula audio to "dwie warstwy" (w klipie dialog, ambient i efekty bez muzyki, muzyka w montazu) i czy dopuszczamy muzyke diegetyczna (kawiarnia, ... | zalezy od: ECHO-008 (regula audio u wlasciciela); blokuje: RD-P06, RD-P19, RD-P26 |
| 11 | RD-P08 | 1 | Gdzie realizujemy napisy T i P1-P4, paski TV, SMS-y i ekrany: w montazu czy w obrazie, i po polsku? | zalezy od: RD-K12, RD-K15; blokuje: RD-K09, RD-K13, RD-P25, RD-P29; powiazana z: RD-K29 (bez wymogu kolejnosci) |
| 12 | RD-K20 | 1 | Jaki stroj i wyglad ma Marta (bluza PSE, marynarka, "mundur") i Vera w kazdej epoce? | zalezy od: RD-K12, RD-K02, ECHO-060 (RD-K16 rozstrzygnieta); blokuje: RD-P15, arkusze Marty i Very; powiazana z: RD-K27 (bez wymogu kolejnosci) |
| 13 | RD-K23 | 1 | Czy porzadkujemy os T w E01 (trzy cofniecia kolejnosci i SMS-y Michala), przestawiajac segmenty, zmieniajac etykiety, czy zostawiamy jak jest? | zalezy od: RD-K03, RD-K04, ECHO-058 (RD-P01 rozstrzygnieta); blokuje: RD-K30, RD-K28, spis przejsc |
| 14 | RD-K10 | 1 | Jaka jest regula jezykowa Very i Agi w E01 (norweski, polski) i w jakim jezyku w klipie maja zabrzmiec kwestie norweskie i polskie kwestie Very w P1? | zalezy od: RD-K02, ECHO-020 (RD-K01 rozstrzygnieta); blokuje: RD-P04; ZAMKNIETA (ECHO-319), pozycja zostaje dla zachowania numeracji |
| 15 | RD-K30 | 2 | Ktory dzien osi T maja sceny 1 i 2 (SC nie podaje T; beaty dopisuja T-14) i czy potwierdzamy go jako dzien sc. 1-2? | zalezy od: RD-K23; blokuje: RD-K27, RD-K28, PK-B01 (dzien sceny 1) |
| 16 | RD-P06 | 3 | Jaki rytm i czas ma montaz Zero Day (3-4 s, 5 s czy ok. 7 s na ujecie) i jak konczy sie muzyka sc. 14? | zalezy od: ECHO-058 (RD-P01 rozstrzygnieta), RD-K19, RD-P03; blokuje: RD-P07, RD-P19 |
| 17 | RD-P15 | 2 | Skad biora sie obrazy referencyjne postaci (reference_image), plansze tla i probki glosu, skoro w repozytorium nie ma zadnych obrazow ani nagran? | zalezy od: ECHO-060 (RD-K16 rozstrzygnieta), RD-K17, RD-K20, ECHO-023 (RESEARCH-004); blokuje: RD-P16, RD-P17, PK-B06 |
| 18 | RD-K18 | 0 | Ktora kolejnosc obowiazuje na poczatku odcinka: sc. 2, P1, sc. 3 (scenariusz) czy sc. 2, sc. 3, P1 (materialy produkcyjne)? | zalezy od: ECHO-058 (RD-P01 rozstrzygnieta); blokuje: RD-K05, spis przejsc (sek. 6) |
| 19 | RD-K21 | 1 | Gdzie lezy sweter w sc. 10 i 14: na krzesle czy na fotelu, i czy to "pokoj" czy "mieszkanie" Karoliny? | zalezy od: RD-K17; blokuje: RD-K09; powiazana z: RD-K31 (bez wymogu kolejnosci) |
| 20 | RD-P02 | 0 | Ktora wersja Sceny 1 jest baza produkcji i jaki jest jej metraz (75 s z PROD-002, ok. 210 s z SC, 84 s z rozpiski)? | zalezy od: ECHO-058 (RD-P01 rozstrzygnieta), ECHO-061 (RD-P21 rozstrzygnieta); blokuje: RD-P25, PK-B07 |
| 21 | RD-P04 | 2 | Jaka strategia dialogow przy polskim glosie powstajacym poza modelem (ECHO-048): ruch ust w klipie wg angielskiej kwestii z promptu i dopasowanie w ... | zalezy od: RD-P20, RD-K10; blokuje: RD-P17, PK-D02, PK-B03 |
| 22 | RD-P11 | 0 | Czy przed pelnym wsadem robimy test scen ryzykownych dla filtrow tresci (wysypka, martwi marynarze, laboratorium z fiolka, marki)? | zalezy od: ECHO-023 (RESEARCH-004); blokuje: RD-K14, czesc PK-A09 |
| 23 | RD-P14 | 1 | Jak traktujemy siatke klatek 24 fps (41,667 ms na klatke) wobec osi czasu w ms: os w ms zaokraglona do klatek, os w ms jako plan z kontrola na ... | zalezy od: RD-P20; blokuje: RD-P09 |
| 24 | RD-K05 | 1 | Kiedy Vera i Marek zostali para: przed scena przy tablicy w P2 (dlugoletnie malzenstwo) czy w jej trakcie? | zalezy od: ECHO-058 (RD-P01 rozstrzygnieta), RD-K18; blokuje: brak; powiazana z: RD-K11, RD-K25 (bez wymogu kolejnosci) |
| 25 | RD-K09 | 2 | Czy los Michala jest w E01 potwierdzony (niedopowiedzenie, ujecie ekranu telefonu, czy dopiero E02)? | zalezy od: RD-P08, RD-K21; blokuje: brak |
| 26 | RD-K11 | 0 | Czy Dabrowski jest bylym mezem czy bylym partnerem Very i jakie nazwisko nosi Aga? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K05 (bez wymogu kolejnosci) |
| 27 | RD-K13 | 2 | Jakie jest zrodlo przyjazni Marty i Agi ("ze studiow", "z akademika", inne) i czy E01 ma ja czytelnie zasiac? | zalezy od: RD-P08; blokuje: brak |
| 28 | RD-K14 | 3 | Jaka jest logika sc. 15 (T+8, stan zalogi gazowca) i czy sc. 15 wchodzi do E01 i do wsadu? | zalezy od: RD-K19, RD-P11; blokuje: PK-A09 w czesci sc. 15 |
| 29 | RD-K22 | 0 | Czy kolega z PSE w sc. 11 nadal ma sie nazywac "Marek" (zmiana imienia to zmiana kwestii)? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak |
| 30 | RD-K25 | 0 | Ile lat temu opublikowal Dabrowski artykul (ok. 12 czy 18) i co z liczba "pieciu plus trzynastu lat" w P4? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K12, RD-K05, RD-K29 (bez wymogu kolejnosci) |
| 31 | RD-K26 | 1 | Co oznacza "dwie sekwencje genetyczne / To niemozliwe" w Zero Day i czy rozwijamy watek odpornosci ("ocalaly chlopiec")? | zalezy od: RD-K04, ECHO-020 (RD-K01, wariant A); blokuje: brak; powiazana z: RD-K07 (bez wymogu kolejnosci) |
| 32 | RD-K27 | 3 | Jaki plan kostiumow ma Karolina per scena i dzien (sc. 1, sc. 9 w T-6, sc. 10 w T-5, sc. 14 w T0): jeden staly stroj, kostium zmienny w czasie czy ... | zalezy od: ECHO-060 (RD-K16 rozstrzygnieta), RD-K30; blokuje: PK-A03 (kostiumy), PK-B06; powiazana z: RD-K20, RD-P24 (bez wymogu kolejnosci) |
| 33 | RD-K28 | 3 | Jaki plan stanow mapy PSE na osi T przyjmujemy: wedlug scenariusza (sc. 5: telebimy spokojne, bez zmiany mapy) czy wedlug U03 i U05 (sc. 5: wiecej ... | zalezy od: RD-K23, RD-K30; blokuje: PK-A06 (stany mapy); powiazana z: RD-P21, RD-P28 (bez wymogu kolejnosci) |
| 34 | RD-K29 | 0 | Czy przypis o V. Strand w artykule Dabrowskiego ma miec jedno brzmienie w calym E01, czy zostaja dwa rozne brzmienia w dwoch scenach (sc. 8 i P4)? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: PK-A06 (przypis); powiazana z: RD-P08, RD-K25 (bez wymogu kolejnosci) |
| 35 | RD-K31 | 0 | Czy mieszkanie Very i Marka w P2 (ok. 11 lat po przyjezdzie) i w P3 (ok. 25 lat po przyjezdzie) to jedno mieszkanie pokazane w dwoch epokach, czy dwa ... | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K21 (bez wymogu kolejnosci) |
| 36 | RD-K32 | 0 | Czy nazwisko Michala w materialach ma byc zgodne z SC (Zawadzki), czy zmiana nazwiska jest zamierzona (N02: Wisniewski)? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: arkusz Michala (PK-A03) |
| 37 | RD-P05 | 1 | Czy w jednym klipie Seedance 2.5 moze mowic kilka osob kolejno (jedna naraz), czy zostaje zasada "jedna osoba na klip"? | zalezy od: RD-P20; blokuje: plan klipow dialogowych |
| 38 | RD-P07 | 4 | Jaki typ i czas maja oba czarne ekrany sc. 14 (ciecie czy fade; ile ms)? | zalezy od: RD-K19, RD-P06; blokuje: brak |
| 39 | RD-P09 | 2 | Jaka tolerancje czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL i EN przyjmujemy do osi? | zalezy od: RD-P20, RD-P14; blokuje: brak |
| 40 | RD-P10 | 1 | Wariant i rozdzielczosc: Seedance 2.5 (4-30 s, do 4k, klatka koncowa, do 30 obrazow referencyjnych) czy Seedance 2.5 flash (4-30 s, maks. 720p, do 10 ... | zalezy od: RD-P20; blokuje: budzet PK-C03 |
| 41 | RD-P13 | 0 | Jaki jest kanal i model wydania serialu (platforma, odcinki co tydzien czy calosc, pokaz zamkniety)? | zalezy od: wyniku pilota (PL G1: pilot Sceny 1); blokuje: brak |
| 42 | RD-P16 | 3 | Jak zapewnic ciaglosc postaci i kadru miedzy klipami: klatka startowa (i koncowa) bez obrazow referencyjnych, obrazy referencyjne (reference_image) ... | zalezy od: RD-P20, RD-P15; blokuje: brak |
| 43 | RD-P17 | 3 | Jak realizujemy glos Marty w Scenie 1 (kwestie L08 i L10 przez telefon): glos w klipie z referencja barwy, cisza w klipie i glos w montazu, czy glos ... | zalezy od: RD-P15, RD-P04; blokuje: brak |
| 44 | RD-P18 | 1 | Jak dlugi ma byc insert swetra w Scenie 1: 4 s (pelny klip, minimum Seedance 2.5), 2 s (przyciety w montazu) czy usuniety? | zalezy od: RD-K17; blokuje: brak |
| 45 | RD-P19 | 4 | Jakie jest zrodlo muzyki (kompozytor, biblioteka z licencja komercyjna, generator z licencja) dla warstwy montazu? | zalezy od: RD-P03, RD-P06; blokuje: brak; powiazana z: RD-P26 (bez wymogu kolejnosci) |
| 46 | RD-P24 | 0 | Czy Karolina ma w Scenie 1 plecak (lub torbe)? | zalezy od: ECHO-060 (RD-K16 rozstrzygnieta); blokuje: brak; powiazana z: RD-K27 (bez wymogu kolejnosci) |
| 47 | RD-P25 | 2 | Czy tytul "ZERO" pojawia sie w Scenie 1 (w montazu na K01 w 6000-8000 ms albo na poczatku K02), czy tylko w czolowce odcinka? | zalezy od: ECHO-058 (RD-P01 rozstrzygnieta), RD-P08, RD-P02; blokuje: tor napis w PROD-002 i PK-D01 |
| 48 | RD-P26 | 1 | Jaka muzyka w Scenie 1: brak muzyki w calej scenie (tylko ambient), muzyka "ciepla, ambientowa, miejska" w montazu, czy tylko diegetyczna muzyka z ... | zalezy od: RD-P03; blokuje: PK-A07, PK-B04; powiazana z: RD-P19 (bez wymogu kolejnosci) |
| 49 | RD-P28 | 0 | Jak zatwierdzamy look serialu (paleta, swiatlo i korekcja barwna na osi T i w epokach): tabela proponowana w pakiecie, referencje looku od ... | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-P20, RD-K28 (bez wymogu kolejnosci) |
| 50 | RD-P29 | 2 | Jak realizujemy wstawki medialne (T-10, T-7, T-5, T-1): pelny kadr 16:9 z grafika i paskiem dodawanymi w montazu, czy klip z ekranem telewizora w ... | zalezy od: RD-P08; blokuje: PK-A09 (wstawki), PK-D01 |

### 2.3 Mapowanie zrodel na pozycje rejestru

**AN1 D-01..D-15 (ANALIZA-001):** D-01 -> RD-K01 (ECHO-020), RD-K02; D-02 -> RD-K03; D-03 -> RD-K04; D-04 -> RD-K05; D-05 -> RD-K06; D-06 -> RD-K07; D-07 -> RD-K08; D-08 -> RD-K09; D-09 -> RD-P01; D-10 -> RD-K10; D-11 -> RD-K11; D-12 -> RD-K12; D-13 -> RD-K13; D-14 -> RD-K14; D-15 -> RD-K15.

**AN3 Q1..Q31 (ANALIZA-003, sek. 5; Q-numery pytan ABC w sek. 9 sa osobne):** Q1 -> RD-K16; Q2 -> RD-K17; Q3 -> RD-P02; Q4 -> RD-P03; Q5 -> RD-P04; Q6 -> RD-K10; Q7 -> RD-P05; Q8 -> RD-K02; Q9 -> RD-K18; Q10 -> RD-K19; Q11 -> RD-P01; Q12 -> RD-P06; Q13 -> RD-P07; Q14 -> RD-P08; Q15 -> RD-K20; Q16 -> RD-K21; Q17 -> RD-K22; Q18 -> RD-P09; Q19 -> RD-P10; Q20 -> RD-P11; Q21 -> RD-P16; Q22 -> RD-P15; Q23 -> RD-P29; Q24 -> RD-K27; Q25 -> RD-K28; Q26 -> RD-K30; Q27 -> RD-K23; Q28 -> RD-K22; Q29 -> RD-K29; Q30 -> RD-K25; Q31 -> RD-K32.

**AN3 R-01..R-67, pola Decyzja z oznaczeniem [KANON] lub [PRODUKT] (odczyt Operatora; punkty R-36..R-39 pominiete, sek. 0.1):** R-01 -> RD-K14; R-02 -> RD-K18; R-05, R-06, R-11, R-12 -> RD-K20 (wyglad w epokach; wiek jako [TECH] bez pytania); R-07 -> RD-K16; R-08 -> RD-K27; R-09 -> RD-K17; R-13 -> RD-K21; R-14 -> RD-P01; R-21, R-43, R-57 -> RD-P03; R-22 -> RD-P03, RD-P06; R-24, R-25 -> RD-P06; R-26, R-28 -> RD-K19; R-27 -> RD-P07; R-29, R-33 -> RD-P10; R-35 -> RD-P05; R-41 -> RD-P25; R-45 -> RD-P08; R-67 -> RD-P29, RD-P08; R-46, R-47 -> RD-K10, RD-P04; R-48 -> RD-K02; R-10 -> RD-K32; R-49 -> RD-K23; R-50 -> RD-K28; R-52, R-59 -> RD-K22; R-54 -> RD-K29; R-62 -> RD-K30; R-65 -> RD-K25; R-30 -> RD-P16 (decyzja [PRODUKT] przez Q21); R-34 -> RD-P02 (decyzja [PRODUKT] przez Q3). Punkty AN3 bez osobnej decyzji wlasciciela (decyzja [TECH] albo "obowiazuje SC"; korekta materialow rzedu 4 to osobny temat po decyzjach, G6; nie sa pytaniami rejestru): R-03, R-04, R-15, R-16, R-17, R-19, R-20, R-23, R-31, R-32, R-40, R-42, R-44, R-53, R-55, R-56, R-58, R-60, R-61, R-63, R-64, R-66; R-18 (tempo mowy [TECH]) -> RD-P09; R-51 (stan mapy w sc. 11 i 14 [TECH]) -> RD-K28. Karty RD-K27, RD-K28, RD-K29, RD-K30, RD-K32 (R-08, R-50, R-54, R-62, R-10) oraz RD-P25, RD-P26 (PROD-002 P-7, P-8) i RD-P29 (R-67) maja osobne pytania, bo AN3 lub PROD-002 oznaczaja te punkty jako decyzje wlasciciela.

**AN3 L-01..L-17 (luki, sek. 3; pola z oznaczeniem [KANON] lub [PRODUKT]; odczyt Operatora):** L-01 -> RD-K16, RD-K17, RD-K20, RD-K27, RD-K02, RD-P15, RD-P16 (R-07, R-09, R-11, R-12, R-08, R-48; obrazy referencyjne: Q21, Q22); L-02 -> RD-K31 (mieszkanie Very i Marka w dwoch epokach) i RD-K21 (pokoj i mieszkanie Karoliny); L-03 -> RD-P28 (look serialu); L-04 -> RD-P10 (rozdzielczosc) i RD-P08 (grafika i paski wstawek w montazu); L-05 -> RD-P04; L-06 -> RD-K17, RD-K21, RD-K19 (R-09, R-13, R-28); L-07 -> RD-K19 (R-26); L-08 -> RD-K18 (R-02) i RD-P07 (typ czerni); L-09 -> RD-P09 (tolerancja i tempo); L-10 -> RD-P08; L-11 -> RD-P03, RD-P06; L-13 -> RD-P29, RD-P08, RD-K15; L-14 -> RD-P15, RD-P04, RD-P17; L-15 -> RD-P10 (wariant i rozdzielczosc), RD-P18 (minimum klipu); L-17 -> RD-P11. Luki L-12 i L-16 AN3 oznacza jako [TECH] bez decyzji i nie sa pytaniami rejestru. Pozycje L-02 i L-03 maja karty RD-K31 i RD-P28.

**PL D1..D16 (PLAN_WDROZENIA, sek. 5):** D1 -> RD-P01 (E01; skala serialu 3 x ok. 65 min i E02/E03 poza zakresem, sek. 8); D2 -> RD-P27 (rozstrzygnieta w ECHO-048: Seedance 2.5) i RD-P20 (zakres testu zerowego); D3 -> RD-P04; D4 -> RD-K24; D5 -> sek. 8 (E02/E03); D6 -> sek. 8 (E03); D7 -> RD-K25; D8 -> RD-K26; D9 -> RD-K07, RD-K08, RD-K19; D10 -> RD-K01, RD-K02; D11 -> RD-K10; D12 -> RD-P02, RD-K17; D13 -> sek. 8 (E03); D14 -> RD-P19, RD-P03; D15 -> RD-K15; D16 -> RD-P13.

**PROD-002 P-1..P-11 i sek. 7:** P-1 -> RD-P02; P-2 -> RD-P04; P-3 -> RD-P16; P-4 -> RD-P17; P-5 -> RD-K16; P-6 -> RD-P18; P-7 -> RD-P25 (karta ma warianty A/B/C z P-7 dla napisu ZERO w Scenie 1; napisy T, P1-P4, paski i ekrany: RD-P08; wstawki medialne: RD-P29); P-8 -> RD-P26 (muzyka Sceny 1; regula ogolna odcinka: RD-P03); P-9 -> RD-P14; P-10 -> RD-P09; P-11 -> RD-P12; sek. 7 poz. 1 i 2 -> RD-P15; poz. 4 -> RD-P20; poz. 5 -> RD-P10; poz. 10 -> RD-P24; poz. 11 -> RD-P05; poz. 12 -> RD-P02, RD-P21; poz. 13 -> RD-P19; poz. 15 -> RD-P08.

**ANALIZA-002 D-01..D-17 (E02, informacyjnie):** D-01 -> RD-K01, RD-K02; D-02 -> RD-K02 (rozpoznanie matki w E02 sc. 3: E02); D-03 -> RD-K24; D-04 -> RD-K25; D-05 -> RD-K14 (prolog E02); D-06..D-17 -> sek. 8.

**Konsultacja scenariuszowa (UKS) i przeglad (PRZ sek. 11):** UKS B4 (zasiew przyjazni) -> RD-K13; UKS A5 (os Very i Agi) -> wdrozone w SC (RD-H04); UKS A1-A4, A6, A7, B3, B5, C1, C3-C5, D1, D2 -> E03 (sek. 8); UKS B1 i B2 (nazwa "Adam", nazwisko pacjenta zero) -> nieaktualne wobec SC i ADR (RD-H01..H03; AN3 R-63); UKS C2 (Ida) -> E02. PRZ pyt. 1 -> RD-K24; 3 -> RD-K25; 5 -> RD-K01/K02; 7 -> RD-K26; 8 -> RD-P27 (rozstrzygnieta, ECHO-048); 11 -> RD-P01; 12 -> RD-P02; pozostale (2, 4, 6, 9, 10, 13, 14, 15) -> sek. 8.

**Punkty ANALIZA-001 bez osobnej decyzji (poprawki tekstu po decyzjach; nie sa pytaniami rejestru):** E01-05 (kwestia SC L654) -> temat poprawek po RD-K05; E01-06 (paski 100%) -> RD-K23; E01-07 -> RD-K23; E01-14 -> RD-K02; E01-17, E01-19 (nota, obsada) -> temat poprawek; E01-18 -> RD-K18; E01-20 -> RD-K22; E01-21 -> temat poprawek; E01-22 -> RD-K23; E01-23 -> RD-K04, RD-K15; E01-24 -> RD-K04, RD-K26; E01-25, E01-26 -> RD-K12; E01-27 -> RD-K29 (dwie wersje przypisu); E01-28 -> RD-K15; E01-29 -> RD-K14; E01-30 -> RD-P01; E01-31 -> RD-K13; E01-32 -> RD-K26; E01-37 -> RD-K21; E01-39 -> RD-K11; E01-40 -> RD-K13; E01-33..E01-36, E01-38, E01-41..E01-45 -> temat poprawek (drobne); N-02, N-04, N-06 -> RD-K23; N-10 -> RD-K30 (brak T w sc. 1-2); N-03 -> RD-K19, RD-P07; N-05 -> RD-K18; N-08 -> RD-K09; N-09 -> RD-K12; N-01, N-07 -> bez decyzji. Poprawki tresci scenariusza wykonuje osobny temat (backup G4, hash G1), po decyzjach; ten rejestr ich nie wykonuje.

---

## 3. Karty decyzji kanonicznych [KANON] (E01)

Kazda karta: pytanie, kontekst z cytatami, trzy warianty (PROPOZYCJE) po dwa plusy i dwa minusy, wplyw na pakiet i klipy, status i kolejnosc. Wskazania raportow zrodlowych (np. kolumna "Rekomendacja analizy" w AN1 f2) w tekscie kart nie sa moimi rekomendacjami ani decyzjami; rejestr nie rozstrzyga za wlasciciela (G3). Wartosci spoza zrodel (np. sugerowane brzmienia) sa oznaczone PROPOZYCJA lub opisane jako wariant.

#### RD-K01 — Czy widz wie w E01, ze Aga jest corka Very?

| Pole | Wartosc |
|---|---|
| Status | ROZSTRZYGNIETA (ECHO-020): `DEC L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` |
| Zrodla i odpowiedniki | AN1 D-01 (wariant A "ironia w E01"), PL D10, AN2 D-01 (E02), AN3 R-48 |
| Co zostaje otwarte | zapis w scenariuszu (SC L16, L41) i konsekwencje w E01: patrz RD-K02; w E02 rozpoznanie matki w sc. 3 (E02, poza zakresem rejestru) |
| Kolejnosc rozstrzygania | podjeta; konsekwencja do rozstrzygniecia: RD-K02 (kolejnosc w sek. 2.2) |

#### RD-K02 — Jak E01 ma zrealizowac ECHO-020 (widz wie od E01, ze Vera jest matka Agi, a Aga jeszcze nie): co z nota i ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 E01-01, E01-14, E01-32 (D-01 rozstrzygnieta ECHO-020); AN3 Q8, R-48, L-01; PL D10 (czesc E01); AN2 D-01 i D-02 (E02, informacyjnie) |
| Pytanie | Jak E01 ma zrealizowac ECHO-020 (widz wie od E01, ze Vera jest matka Agi, a Aga jeszcze nie): co z nota i obsada, ktore mowia odwrotnie, i czy wsad (arkusze postaci, kadry) ma to wspierac widocznym podobienstwem Very i Agi? |
| Kontekst (cytaty) | `SC L16` `Widz nie wie jeszcze, że Aga jest córką Very.` ; `SC L41` `Widz tego jeszcze nie wie.` ; `DEC L26` `Widz wie od E01, ze Vera jest matka Agi` (DEC L26, ECHO-020). Sceny pokazuja relacje wprost: `SC L514` `Mamma! Pappa powiedział, że możemy jutro do parku!` (P2) oraz `SC L824` `Kontakt: "Aga". Zdjęcie profilowe -- Aga z dwiema małymi` + `SC L825` `dziewczynkami, wszyscy w parku, słońce.` (sc. 8). Dokumenty produkcyjne zakladaja stan sprzed ECHO-020: `N02 L68` `Aga jest córką Very. Widz nie wie.` ; `N02 L64` `Podobna do Very`. ROZBIEZNOSC ZRODEL: SC L16 (rzad 1, tresc scenariusza) vs DEC L26 (decyzja wlasciciela); ECHO-020 odracza zapis w scenariuszu do osobnego tematu poprawek, wiec w pakiecie obowiazuje ECHO-020 jako kierunek, a tekst SC L16 i L41 pozostaje do poprawienia. |
| Wariant A | A (PROPOZYCJA). Tylko nota i obsada: poprawic SC L16 i L41 na zgodne z ECHO-020, sceny P2, P3, sc. 8 bez zmian, bez celowego podobienstwa twarzy w wsadzie. Plusy: (1) zero zmian w dialogach i scenach (G2); (2) najtanszy zapis decyzji w SC. Minusy: (1) wizualnie relacja jest tylko w kwestiach i zdjeciu (AN1 sek. e: wartosc P2-P3 zalezy od wiedzy widza), ironia sc. 7, 12, 13, 14 grana slabiej; (2) N02 L64 mowi o podobienstwie do Very, wiec arkusz postaci Agi pozostaje niejednoznaczny. |
| Wariant B | B (PROPOZYCJA). Nota i obsada oraz swiadome podobienstwo Very i Agi (wspolna cecha wygladu w arkuszach postaci i w zdjeciu profilowym sc. 8). Plusy: (1) widz odczytuje relacje takze obrazem, w zgodzie z ECHO-020; (2) wspiera ironie dramatyczna w sc. 7, 12, 13, 14. Minusy: (1) zalezy od RD-K20 (wyglad Very i Agi) i dokladki do arkuszy w PK-A03; (2) spojnosc dwoch twarzy z obrazow referencyjnych w Seedance 2.5: BRAK DANYCH w badaniach. |
| Wariant C | C (PROPOZYCJA). Wiedza widza tylko z kwestii i napisow (bez rozwiazan wizualnych): wlasciciel wskazuje, w ktorym segmencie widz ma pewnosc (np. P2 albo sc. 8) i reszta jest neutralna wizualnie. Plusy: (1) precyzyjna kontrola momentu ujawnienia bez ingerencji w wyglad postaci; (2) pasuje do ECHO-020 (Aga nie wie, widz wie) przy minimalnym wsadzie. Minusy: (1) wymaga decyzji, ktory segment jest punktem pewnosci (G3) i ewentualnej zmiany didaskaliow (G2); (2) czesc dokumentow (N02 L68, beaty P2/P3) trzeba osobno zaktualizowac. |
| Wplyw na pakiet i klipy | PK-A01 biblia serialu (zasady narracji), PK-A03 biblia postaci (arkusze Very i Agi, pole "podobienstwo"), PK-B03 dialogi (Mamma w P2 poza Scena 1), PK-E02 plan testow; klipy: zdjecie profilowe sc. 8 (insert telefonu); Scena 1 bez wplywu |
| Blokuje / zalezy od | zalezy od: ECHO-020 (podjeta); blokuje: RD-K20, RD-K10, arkusz Agi w PK-A03 |
| Decyzje ECHO dotykajace pozycji | CZESC ROZSTRZYGNIETA (nota i obsada, czesc wspolna wariantow A i B): ECHO-050 `DEC L56` `Cytat: "1a"` `DEC L56` `Zmieniamy zapis "widz jeszcze nie wie"` (w AN2 D-02 to wariant A: `AN2 L875` `A: rozpoznaje oboje`); zgoda na edycje scenariusza wg ECHO-050..058 i ECHO-060: `DEC L76` `zgode na edycje plikow` (temat ZERO-KANON-002). NIEROZSTRZYGNIETE: czy wsad wspiera widoczne podobienstwo Very i Agi (wariant B) albo wiedza widza ma pochodzic tylko z kwestii i napisow (wariant C); sam zapis w SC L16 i L41 zmienia osobny temat, nie rejestr |
| Status | OTWARTA (czesciowo rozstrzygnieta: ECHO-050; konsekwencja ECHO-020; zapis w scenariuszu odroczony do tematu poprawek) |
| Kolejnosc rozstrzygania | 4 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K03 — Kiedy zaczyna sie milczenie Ares IV w E01 (od T-11, od T0, czy awaria a potem zerwanie) i jak ma je liczyc ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-02, E01-02, E01-11; AN2 D-05 (prolog E02, informacyjnie); E03 poza zakresem (ECHO-005) |
| Pytanie | Kiedy zaczyna sie milczenie Ares IV w E01 (od T-11, od T0, czy awaria a potem zerwanie) i jak ma je liczyc E03? |
| Kontekst (cytaty) | `SC L569` `Ares IV milczy od czterdziestu ośmiu godzin.` oraz `SC L570` `ESA nie ma kontaktu.` (sc. 6, naglowek `SC L533` `T MINUS 9 DNI`); na T0: `SC L1188` `Miga ekran: "ARES IV -- SIGNAL INTERRUPTED."`. 48 godzin przed T-9 to T-11 (AN1 E01-02), wiec na T0 nie ma czego "przerywac" lub milczenie ma wiecej dni niz wynika z E03 (E03 poza zakresem, odczyt AN1 "na podstawie fragmentu"). ROZBIEZNOSC ZRODEL wewnatrz scenariusza: SC L569 vs SC L1188. |
| Wariant A | A (PROPOZYCJA). Milczenie zaczyna sie od T0 (telefon z sc. 6 przeniesiony na T-1 lub T0 i polaczony z ujeciem ESA). Plusy: (1) jedna spojna os dla E03; (2) ujecie ESA na T0 staje sie jedynym zdarzeniem Ares IV w montazu. Minusy: (1) przesuwa jedyne zdarzenie Ares IV na sam koniec i oslabia watek Marty w srodku odcinka (AN1); (2) wymaga zmiany tresci sc. 6 (G2, G3). |
| Wariant B | B (PROPOZYCJA). Awaria na T-11, lacznosc wraca (jedna linia w sc. 11), zerwanie na T0. Plusy: (1) zachowuje niepokoj Marty od sc. 6; (2) napis "SIGNAL INTERRUPTED" pozostaje prawdziwy. Minusy: (1) dodaje nowa linie dialogu w sc. 11 (G2); (2) wymaga uzgodnienia z E03 (poza zakresem tego rejestru). |
| Wariant C | C (PROPOZYCJA). Milczenie ciagle od T-11, ekran w sc. 14 zmieniony na "NO CONTACT: DAY 11". Plusy: (1) sc. 6 bez zmian; (2) najprostszy montaz Zero Day. Minusy: (1) zmienia tekst ekranu SC L1188 (kanon); (2) E03 musi wyjasnic dlugi okres ciszy. |
| Wplyw na pakiet i klipy | PK-A06 rekwizyty (ekran ESA, telefon wewnetrzny), PK-A07 dzwiek (telefon sc. 6, sygnal), PK-A01; klipy: sc. 6 i ujecie ESA w sc. 14 (poza Scena 1); Scena 1 bez wplywu |
| Blokuje / zalezy od | zalezy od: decyzji o E03 (poza zakresem pakietu); blokuje: RD-K23, RD-K08, RD-K19 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 1 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K04 — Co robi Vera w sc. 3 (niszczy ostatnia probke, rozsyla wirusa czy pozostaje to tajemnica) i jak wirus trafia ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-03, E01-13, E01-24; AN2 (E02 pacjent zero, informacyjnie) |
| Pytanie | Co robi Vera w sc. 3 (niszczy ostatnia probke, rozsyla wirusa czy pozostaje to tajemnica) i jak wirus trafia z Oslo do Warszawy? |
| Kontekst (cytaty) | `SC L282` `Już po wszystkim.` pada przed `SC L284` `Otwiera fiolkę. Praca trwa krótko. Zamknięta. Skończone.`; `SC L287` `Fiolka jest pusta.`. Odstepy w SC liczone z naglowkow T: od sc. 3 (`SC L289` `T MINUS 14 DNI`) do wstawki (`SC L351` `T MINUS 10 DNI`, w niej `SC L360` `zachorowania wśród mężczyzn w Niemczech, Francji`) jest 4 dni; do sc. 4 (`SC L294` `T MINUS 9 DNI`, w niej `SC L318` `mężczyzna, około 45 lat`) jest 5 dni; do sc. 7 (`SC L767` `T MINUS 7 DNI`, w niej `SC L791` `WHO i Interpol prowadzą śledztwo.`) jest 7 dni (AN1 E01-13: `AN1 L200` `w ciągu 4 dni powstają ogniska w trzech krajach, a po 5 dniach są trzy przypadki` na oddziale w Warszawie). Tekst nie daje drogi zakazenia; epidemiologiczna wiarygodnosc dynamiki ognisk: NIEPOTWIERDZONE (AN1 E01-13). Wlasna wewnetrzna niejasnosc SC: kwestia L282 pada przed czynnoscia z L284. |
| Wariant A | A (PROPOZYCJA). Sc. 3 to zniszczenie ostatniej probki, a uwolnienie nastapilo wczesniej i wieloogniskowo. Plusy: (1) T-14 przestaje byc dniem zero zakazen, co pasuje do ognisk w kilku krajach; (2) sc. 3 bez nowych ujec. Minusy: (1) wczesniejsze uwolnienie to nowa informacja kanoniczna do zapisania w E01 lub E02 (G3); (2) zmienia znaczenie gestu zaslonietej kamery SC L275-L276 (ocena PROPOZYCJA). |
| Wariant B | B (PROPOZYCJA). Vera rozsyla wirusa (jedno ujecie w sc. 3 lub 8: bilety, lista adresow, paczki). Plusy: (1) wyjasnia droge Oslo do Warszawy; (2) wzmacnia odpowiedzialnosc Very i spojnosc z tropem do niej (AN1 E01-24). Minusy: (1) dodaje zdarzenie spoza SC (G3); (2) ujecie rozsylki to dodatkowe ryzyko filtrow tresci (RD-P11, BRAK DANYCH w badaniach). |
| Wariant C | C (PROPOZYCJA). Tajemnica zostaje, w E02 lub E03 jedna linia o dlugim okresie bezobjawowym. Plusy: (1) SC prawie bez zmian (przestawienie L282 za L284); (2) zachowuje niedopowiedzenie. Minusy: (1) luka logiczna zostaje dla widza E01 (AN1); (2) okres utajenia staje sie faktem fikcji (nie nauki; NIEPOTWIERDZONE) do zapisania poza E01. |
| Wplyw na pakiet i klipy | PK-A01, PK-A05 lokacja BSL-4 (boks, fiolka), PK-A06 rekwizyty (fiolka pelna do pustej, karteczka), PK-A07 dzwiek (szum wentylacji); klipy: sc. 3 (poza Scena 1); Scena 1 bez wplywu |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-K23, RD-K26; powiazana z: RD-K15 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 6 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K05 — Kiedy Vera i Marek zostali para: przed scena przy tablicy w P2 (dlugoletnie malzenstwo) czy w jej trakcie?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-04, E01-03; AN2 D-04 (dotyczy daty publikacji, patrz RD-K25) |
| Pytanie | Kiedy Vera i Marek zostali para: przed scena przy tablicy w P2 (dlugoletnie malzenstwo) czy w jej trakcie? |
| Kontekst (cytaty) | `SC L431` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."` ; `SC L457` `Vera siada. Marek siada obok. Blisko -- ale to jest normalne,` ; `SC L480` `Coś jest w tej ciszy -- nie po raz pierwszy, widz to czuje.` ; `SC L481` `Ale ani jedno, ani drugie nie robi nic.` ; kolejna czesc P2: `SC L495` `Cięcie. Mieszkanie. Inny dzień.` i `SC L498` `Przy ścianie -- krzesełko dziecięce`. AN1 E01-03: zawezone z KRYTYCZNEJ; tekst nigdzie nie mowi, ze nie sa jeszcze para, problem dotyczy odbioru. |
| Wariant A | A (PROPOZYCJA). Para od dawna: didaskalia gra bliskosc pary (AN1 wariant 2). Plusy: (1) bez nowego napisu i bez nowego wieku Very w charakteryzacji; (2) laczy obie polowy P2. Minusy: (1) "nie po raz pierwszy" (SC L480) musi byc czytane jako powracajaca iskra; (2) wymaga zmiany didaskaliow (G2, G3). |
| Wariant B | B (PROPOZYCJA). Dopiero w trakcie: napis przed kuchnia, tablica "ok. 5 lat po przyjezdzie" (AN1 wariant 1). Plusy: (1) zachowuje napiecie sceny przy tablicy; (2) wyraznie rozdziela dwa momenty czasu. Minusy: (1) dodaje napis i dodatkowy wiek Very (ok. 29) w arkuszu postaci; (2) zmienia napis SC L431 (kanon). |
| Wariant C | C (PROPOZYCJA). Scena przy tablicy przeniesiona na koniec P1, w P2 tylko kuchnia (AN1 wariant 3). Plusy: (1) P2 staje sie jednorodne; (2) P1 zyskuje dalszy ciag lat pracy. Minusy: (1) zmienia strukture P1 (koniec `SC L254` `Zaczynają.`); (2) zmienia metraz P1 i P2 (RD-P01). |
| Wplyw na pakiet i klipy | PK-A03 (wiek Very i Dabrowskiego w epokach), PK-A05 (laboratorium UW, mieszkanie), PK-D01 plan montazu; klipy: P2 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: ECHO-058 (RD-P01 rozstrzygnieta), RD-K18; blokuje: brak; powiazana z: RD-K11, RD-K25 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 24 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K06 — W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-05, E01-16, E01-04; AN3 R-28 (czesc); E03 poza zakresem |
| Pytanie | W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14? |
| Kontekst (cytaty) | `SC L27` `Aga przy zwłokach Pawła` (nota); `SC L1108` `T MINUS 1 DZIEŃ` ; `SC L1119` `O czwartej czternaście.` ; `SC L43` `Umrze w tym odcinku.`. AN1 E01-16: kwestia w E03 mowi "w pierwszym dniu" (odczyt AN1 "na podstawie fragmentu", E03 poza zakresem). ROZBIEZNOSC ZRODEL: SC L27 (nota: Aga przy zwlokach na T0) vs SC L1108 (sc. 13 na T minus 1 dzien). |
| Wariant A | A (PROPOZYCJA). T-1 jak jest, kwestia E03 dostosowana. Plusy: (1) SC E01 bez zmian; (2) brak przestawiania scen. Minusy: (1) nota L27 musi byc poprawiona (Aga nie jest "przy zwlokach" na T0); (2) wymaga zmiany kwestii w E03 (poza zakresem). |
| Wariant B | B (PROPOZYCJA). T0 o 04:14: naglowki sc. 12-13 przesuniete, montaz Zero Day zaczyna sie od Agi (AN1 wariant 2). Plusy: (1) nota i E03 zgodne bez zmiany ich tresci; (2) osobista strata w dniu globalnej katastrofy. Minusy: (1) zmienia naglowki (T MINUS) i rozpiske sc. 12-13; (2) przesuwa os informacji (RD-K23). |
| Wariant C | C (PROPOZYCJA). "W pierwszym dniu" jako subiektywny skrot Agi, daty bez zmian (AN1 wariant 3). Plusy: (1) zadnych zmian w E01 i E03; (2) najmniejszy koszt. Minusy: (1) pozostaje niejednoznacznosc dla widza i dla nota L27; (2) decyzja o nocie nadal potrzebna. |
| Wplyw na pakiet i klipy | PK-A01 (os czasu T), PK-C01 tracker; klipy: sc. 12-13 i montaz sc. 14 (poza Scena 1); Scena 1 bez wplywu |
| Blokuje / zalezy od | zalezy od: RD-K23; blokuje: RD-K19 |
| Rozstrzygniecie | wariant B tej karty (T0 o 04:14; w AN1 D-05 to wariant B: `AN1 L804` `A T-1 (jak jest) / B T0, 04:14`). Litera "a" w cytacie wlasciciela jest litera jego listy pytan (pyt. 4), nie litera wariantu tej karty. Tresc wpisu: `DEC L59` `Nota i E03 zgodne; przesuniecie naglowkow sc. 12-13`. |
| Co zostaje otwarte | wykonanie zmiany w scenariuszu (naglowki sc. 12-13): zgoda wlasciciela na edycje w ECHO-070 (`DEC L76` `zgode na edycje plikow`; temat ZERO-KANON-002), nie jest dzielem rejestru; wplyw na os T: RD-K23 (OTWARTA); kwestia w E03 poza zakresem (ECHO-005) |
| Status | ROZSTRZYGNIETA (ECHO-053): `DEC L59` `Cytat: "4a"` `DEC L59` `Pawel umiera T0 04:14` |
| Kolejnosc rozstrzygania | - (podjeta, ECHO-053; karta zachowana jako zapis wariantow i kontekstu) |

#### RD-K07 — Czy smierc Dabrowskiego ma ujecie lub sygnal w E01?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-06, E01-12; PL D9 (czesc: smierc Dabrowskiego); HO sek. 4 pkt 11 |
| Pytanie | Czy smierc Dabrowskiego ma ujecie lub sygnal w E01? |
| Kontekst (cytaty) | `SC L46` `ojciec Agi. Pojawia się tylko w scenach przeszłości` ; `SC L47` `i umiera poza kadrem w Zero Day.` ; w montazu sc. 14 brak ujecia i informacji (AN1 E01-12: grep w teraznosci daje tylko wydruki `SC L818` `Nazwisko autora: prof. Marek Dąbrowski.`). |
| Wariant A | A (PROPOZYCJA). Jedno ujecie bez dialogu: Vera w hotelu widzi nekrolog lub liste zmarlych z nazwiskiem (AN1 wariant 1). Plusy: (1) ironia "krzywdziciel ginie od jej wirusa" jednym obrazem; (2) spina dwa ujecia Very w montazu. Minusy: (1) nowy element spoza SC (G3); (2) dopisek do montazu sc. 14 (czas sceny rosnie, RD-P06). |
| Wariant B | B (PROPOZYCJA). Ujecie przy Adze: telefon bez dzwieku w laboratorium przerywa porownanie sekwencji (AN1 wariant 2). Plusy: (1) wiaze smierc ojca z osobista linia Agi; (2) krotkie. Minusy: (1) nowy element spoza SC (G3); (2) zmienia znaczenie sceny "To niemozliwe" (RD-K26). |
| Wariant C | C (PROPOZYCJA). Brak ujecia w E01, sygnal ze zywym Dabrowskim w sc. 8 (wywiad na portalu) lub zostawienie E02/E03 (AN1 wariant 3). Plusy: (1) montaz sc. 14 bez zmian; (2) zachowuje niewiedze widza. Minusy: (1) nota SC L47 pozostaje bez pokrycia, do poprawienia; (2) zmienia tresc naglowka SC L813 (kanon). |
| Wplyw na pakiet i klipy | PK-A03 (czy Dabrowski zyje w teraznosci), PK-A07 dzwiek, PK-D01; klipy: sc. 14 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-K19; blokuje: brak; powiazana z: RD-K26 (bez wymogu kolejnosci) |
| Rozstrzygniecie | wariant A tej karty (ujecie z Vera; w AN1 D-06 to wariant A: `AN1 L805` `A tak, ujęcie z Verą / B tak, z Agą / C nie`). Litera "a" w cytacie wlasciciela jest litera jego listy pytan (pyt. 4), nie litera wariantu tej karty. Jeden wpis rozstrzyga dwie pozycje rejestru: dzien smierci Pawla (RD-K06) i ujecie Dabrowskiego z Vera (ta karta). |
| Co zostaje otwarte | tresc i miejsce ujecia nie sa okreslone przez wlasciciela; opis wariantu A (nekrolog lub lista zmarlych z nazwiskiem) zostaje PROPOZYCJA; wg odczytu Orkiestratora ujecie jest nowym elementem spoza scenariusza i `DEC L59` `powstaje jako WYPELNIENIE (ECHO-061) powiazane ze scena`; dopisek do montazu sc. 14 wplywa na RD-P06 (rytm montazu) |
| Status | ROZSTRZYGNIETA (ECHO-053): `DEC L59` `Cytat: "4a"` `DEC L59` `Dabrowski z ujeciem z Vera` |
| Kolejnosc rozstrzygania | - (podjeta, ECHO-053; karta zachowana jako zapis wariantow i kontekstu) |

#### RD-K08 — Czy Piotr ma w E01 imie lub twarz (w dialogu, na zdjeciu, oba, czy bez zmian)?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-07, E01-11, E01-34; PL D9 (czesc: wprowadzenie Piotra w sc. 6) |
| Pytanie | Czy Piotr ma w E01 imie lub twarz (w dialogu, na zdjeciu, oba, czy bez zmian)? |
| Kontekst (cytaty) | `SC L34` `Żona Piotra Kowalskiego -- astronauty Ares IV.` (tylko obsada); w scenach imie nie pada (AN1: grep, tylko nota i obsada); `SC L396` `i Michał powiedział, że mu przypomina tatę.` ; `SC L559` `Rozumiem. Przekażę dalej.`. Widz nie wie, ze maz Marty jest na Ares IV (AN1 E01-11). |
| Wariant A | A (PROPOZYCJA). Imie w dialogu (np. krotkie pytanie Tomka i odpowiedz Marty w sc. 6, AN1 wariant 1). Plusy: (1) ustawia watek Ares dla E02 i E03; (2) male zmiany tekstowe. Minusy: (1) nowa kwestia, G2/G3; (2) zalezy od RD-K03 (kiedy zaczyna sie milczenie). |
| Wariant B | B (PROPOZYCJA). Zdjecie Piotra jako tapeta prywatnego telefonu Marty w sc. 5 (AN1 wariant 2, insert bez dialogu). Plusy: (1) brak nowych kwestii; (2) nadaje sens spojrzeniu na szafe z teczka. Minusy: (1) dodaje insert, ktorego SC nie opisuje (G3); (2) wymaga referencji Piotra w arkuszach (PK-A03). |
| Wariant C | C (PROPOZYCJA). Oba: imie w dialogu i zdjecie (AN1 D-07 wariant C). Plusy: (1) najmocniej ustawia watek Ares w E01; (2) dwa niezalezne zasiewy. Minusy: (1) dwie zmiany w SC i dwa nowe elementy (G2, G3); (2) wiekszy zakres poprawek scenariusza. |
| Wariant D | D (PROPOZYCJA; wariant neutralny z AN1 D-07: `AN1 L806` `D nie`). E01 bez zmian: Piotr nie ma imienia ani twarzy w E01 (jak w SC). Plusy: (1) zero zmian w SC i w montazu (G2); (2) brak dodatkowych referencji i arkusza Piotra w PK-A03. Minusy: (1) widz E01 nadal nie wie, ze maz Marty jest na Ares IV (AN1 E01-11), wiec zasiew watku Ares dla E02 i E03 w E01 nie powstaje; (2) obsada `SC L34` `Żona Piotra Kowalskiego -- astronauty Ares IV.` podaje Piotra z imienia i nazwiska, a w scenach E01 imie nie pada i twarzy nie ma (AN1: grep, tylko nota i obsada). |
| Wplyw na pakiet i klipy | PK-A03 (czy Piotr ma arkusz postaci), PK-A06 (zdjecie, teczka), PK-B03; klipy: sc. 5, 6 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-K03; blokuje: RD-K19 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 7 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K09 — Czy los Michala jest w E01 potwierdzony (niedopowiedzenie, ujecie ekranu telefonu, czy dopiero E02)?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-08, N-08; HO sek. 2 (Michal "ginie w pandemii"); PL sek. 4B |
| Pytanie | Czy los Michala jest w E01 potwierdzony (niedopowiedzenie, ujecie ekranu telefonu, czy dopiero E02)? |
| Kontekst (cytaty) | obsada nie mowi o jego smierci: `SC L36` `Michał Zawadzki            22 lata. Chłopak Karoliny. Zwykły, ciepły, żywy.` (w odroznieniu od Pawla `SC L43` `Umrze w tym odcinku.`). Sceny sugeruja: `SC L989` `Numer jest chwilowo niedostępny` ; `SC L1179` `Telefon w ręce. Czarny ekran.` ; `SC L1180` `Sweter Michała leży na fotelu.`. Handoff (rzad 2, zawiera bledy) mowi wprost: `HO L79` `ginie w pandemii`. ROZBIEZNOSC ZRODEL: HO L79 (Michal ginie) vs SC L36 (obsada milczy). |
| Wariant A | A (PROPOZYCJA). Niedopowiedzenie zostaje, decyzja zapisana w nocie. Plusy: (1) zadnych nowych ujec; (2) zgodne z powsciagliwym tonem odcinka. Minusy: (1) Karolina nie ma jednoznacznego punktu kulminacyjnego (AN1 N-08); (2) wymaga zapisu w nocie SC (kanon). |
| Wariant B | B (PROPOZYCJA). Jedno ujecie ekranu telefonu Karoliny: nieodebrane polaczenie od mamy Michala (AN1 wariant 2). Plusy: (1) najtansze domkniecie bez dialogu; (2) wiaze sie z insertami telefonu (U05). Minusy: (1) dodaje element spoza SC (G3); (2) tekst ekranu: realizacja w montazu (RD-P08). |
| Wariant C | C (PROPOZYCJA). Potwierdzenie dopiero w E02. Plusy: (1) E01 bez zmian; (2) zostawia napiecie na kolejny odcinek. Minusy: (1) widz konczy E01 bez pewnosci przy trzech ujeciach swetra (SC L993, L1180, L1208); (2) wymaga uzgodnienia z E02 (poza zakresem). |
| Wplyw na pakiet i klipy | PK-A03 (czy Michal pojawia sie w arkuszu jako zmarly), PK-A06 rekwizyty (sweter, telefon), PK-D01; klipy: sc. 10 i 14 (poza Scena 1); Scena 1: Michal zywy, bez wplywu |
| Blokuje / zalezy od | zalezy od: RD-P08, RD-K21; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 25 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K10 — Jaka jest regula jezykowa Very i Agi w E01 (norweski, polski) i w jakim jezyku w klipie maja zabrzmiec ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-10, E01-15; AN3 Q6, R-46, R-47; PL D11; ECHO-008 (polski bardzo wazny) |
| Pytanie | Jaka jest regula jezykowa Very i Agi w E01 (norweski, polski) i w jakim jezyku w klipie maja zabrzmiec kwestie norweskie i polskie kwestie Very w P1? |
| Kontekst (cytaty) | `SC L52` `Vera mówi po polsku przez cały E01 -- z wyraźnym norweskim akcentem.` ; `SC L56` `Z Agą rozmawiały po norwesku -- ale w E01 nie ma ich wspólnej sceny.` ; a sceny robia co innego: `SC L432` `Polski prawie bez akcentu` ; `SC L639` `AGA (po polsku, naturalnie)` ; `SC L711` `AGA (po norwesku -- napisy polskie)` ; `SC L900` `VERA (do siebie, bardzo cicho, po norwesku -- napisy)`. Seedance 2.5: lista 11 jezykow mowy nie zawiera ani polskiego, ani norweskiego (`R2S L23` `chinski, angielski, hiszpanski, indonezyjski, malajski, tajski, arabski, portugalski, wietnamski, japonski, koreanski`); status polskiego BRAK DANYCH (`R2S L24` `nie ma go na liscie 11 jezykow`). ROZBIEZNOSC ZRODEL: SC L52 vs SC L711 (i L900). [ECHO-319: cytaty SC L56, L711, L900 nieaktualne — SC zmieniony; norweski tylko sc. 1.] |
| Wariant A | A (PROPOZYCJA). Norweski w chwilach intymnych i sama ze soba, polski w pracy i przy ludziach, akcent wraca w Oslo (AN1 wariant 1 i 3). Plusy: (1) porzadkuje istniejace sceny bez zmiany dialogow; (2) daje regule dla arkusza glosow (PK-A04). Minusy: (1) nota SC L52 i L56 do przepisania; (2) w klipie nadal trzeba wybrac technike dla norweskiego (RD-P04). |
| Wariant B | B (PROPOZYCJA). Wszystko po polsku (z akcentem w P1 i Oslo). Plusy: (1) jedna regula, brak napisow dla norweskiego; (2) polski "bardzo wazny" (ECHO-008). Minusy: (1) zmienia kwestie SC L281, L513-L520, L711-L756, L900 (G2, G3); (2) polski jako jezyk mowy w Seedance 2.5 to BRAK DANYCH (R2S L24). |
| Wariant C | C (PROPOZYCJA). Wszystko wedlug sceny (jak jest: kwestie norweskie z napisami polskimi), regula opisana w nocie. Plusy: (1) SC bez zmian; (2) zachowuje intymnosc norweskiego. Minusy: (1) norweski spoza listy 11 jezykow Seedance 2.5 (R2S L23; wymaga strategii RD-P04); (2) nota SC L52 pozostaje do poprawienia. |
| Wplyw na pakiet i klipy | PK-A04 arkusze glosow (jezyk, akcent), PK-A08 przewodnik promptow (jezyk w cudzyslowie), PK-B03 dialogi, PK-D02 plan polskiego glosu; klipy: P1-P4, sc. 3, 8 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-K02, ECHO-020 (RD-K01 rozstrzygnieta); blokuje: RD-P04 |
| Status | ZAMKNIETA (ECHO-319): Vera i Aga mowia po polsku, bez napisow, we wszystkich scenach poza pierwsza w laboratorium; tam szept Very po norwesku „Nå er alt over.” bez napisow zostaje (ECHO-109). Nota SC przepisana, sc. 10 i 13 zmienione; sc. 7 wg ECHO-318. Warianty A-C ponizej to stan przed decyzja (rozstrzygnieto wg wariantu B z wyjatkiem sc. 1). |
| Kolejnosc rozstrzygania | 14 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K11 — Czy Dabrowski jest bylym mezem czy bylym partnerem Very i jakie nazwisko nosi Aga?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-11, E01-39; HO sek. 2; AN3 (R-10 dotyczy Michala, nie tej decyzji) |
| Pytanie | Czy Dabrowski jest bylym mezem czy bylym partnerem Very i jakie nazwisko nosi Aga? |
| Kontekst (cytaty) | `SC L45` `Były mąż Very,` ; `SC L39` `z d. Strand` ; handoff: `HO L82` `były partner Very`. ROZBIEZNOSC ZRODEL: SC L45 (rzad 1: opis obsady) vs HO L82 (rzad 2: opis w handoffie); obowiazuje SC, dopoki wlasciciel nie zdecyduje. |
| Wariant A | A (PROPOZYCJA). Partner: zmiana opisu w obsadzie SC L45 na zgodny z HO, nazwisko Agi bez zmian. Plusy: (1) zgodne z nazwiskiem matki "z d. Strand"; (2) zgodne z HO. Minusy: (1) zmienia tekst obsady (G2, G3); (2) w kadrze i tak nie pada slowo "maz" ani "partner", wiec zmiana jest czysto dokumentacyjna. |
| Wariant B | B (PROPOZYCJA). Maz, a Aga nosi nazwisko matki: wyjasnienie w dokumentacji (SC L45 bez zmian). Plusy: (1) SC bez zmian; (2) rzad 1 zgodny z pakietem. Minusy: (1) wymaga zapisu kanonu o nazwisku Agi (G3); (2) HO L82 do poprawienia. |
| Wariant C | C (PROPOZYCJA). Zostaje bez wyjasnienia: w pakiecie uzywane jest tylko "Vera i Marek" bez okreslenia statusu. Plusy: (1) nic do ustalenia teraz; (2) brak wplywu na klipy (w dialogach nie pada status). Minusy: (1) rozbieznosc pozostaje otwarta w dokumentach; (2) ryzyko niespojnosci w E02 i E03 (poza zakresem). |
| Wplyw na pakiet i klipy | PK-A03 (karta Dabrowskiego i Very, pole "relacja"), PK-A01; klipy: P1-P3 (poza Scena 1), brak wplywu na dialogi |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K05 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 26 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K12 — Czy podajemy rok teraznosci (i tym samym epoke blokow przeszlosci), czy zostaje "bez roku"?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-12, E01-25, E01-26, N-09 |
| Pytanie | Czy podajemy rok teraznosci (i tym samym epoke blokow przeszlosci), czy zostaje "bez roku"? |
| Kontekst (cytaty) | `SC L186` `WARSZAWA. 40 LAT WCZEŚNIEJ` [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] ; `SC L431` `OK. 11 LAT PO PRZYJEŹDZIE` ; `SC L869` `DWA LATA PO WYJEŹDZIE Z WARSZAWY` (trzy systemy napisow, AN1 N-09); `SC L447` `rs1799945` ; `SC L213` `Departament wirusologii`. E01 nie podaje roku teraznosci (AN1: grep lat 19xx/20xx bez wynikow); "P1 = ok. 1986" to zalozenie (AN1 E01-26, NIEPOTWIERDZONE). |
| Wariant A | A (PROPOZYCJA). Wlasciciel podaje rok teraznosci, epoka kazdego bloku wynika z niego (tylko w dokumentacji, nie w kadrze). Plusy: (1) pozwala dobrac kostiumy, rekwizyty i technike epoki w PK-A02 i PK-A06; (2) usuwa anachronizmy z checklisty. Minusy: (1) nowy fakt kanonu (G3); (2) wymaga weryfikacji tresci technicznych (identyfikator rs1799945: NIEPOTWIERDZONE). |
| Wariant B | B (PROPOZYCJA). Bez roku: unikamy w kadrze techniki datujacej i identyfikatora (AN1 wariant 2 dla E01-26 i 1 dla E01-25). Plusy: (1) zero faktow do wymyslenia; (2) prostsze prompty bez datowania. Minusy: (1) ryzyko niezamierzonych datowan w kostiumach generowanych przez model (BRAK DANYCH); (2) zmiana SC L447 wymaga zgody (G2). |
| Wariant C | C (PROPOZYCJA). Rok w kadrze jako napis lub system "X LAT WCZESNIEJ" (P1 40, P2 29, P3 15, P4 12; AN1 N-09). Plusy: (1) jeden czytelny system napisow; (2) widz nie musi liczyc. Minusy: (1) zmienia trzy napisy SC (L186, L431, L869; G2); (2) napisy w obrazie lub montazu (RD-P08). |
| Wplyw na pakiet i klipy | PK-A02 przewodnik wizualny (epoki), PK-A06 rekwizyty (telefony, laptopy w P4), PK-A08; klipy: P1-P4 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-P08, RD-K20; powiazana z: RD-K25 (bez wymogu kolejnosci) |
| Decyzje ECHO dotykajace pozycji | DECYZJA ECHO DOTYKA POZYCJI, NIE ROZSTRZYGAJAC JEJ: ECHO-051 `DEC L57` `Cytat: "2a"` `DEC L57` `jedna os czasu Very i Agi` (P2 Vera 35 lat, P3 Vera 49 lat, podany rok; poprawic napisy w E01 i E02; wiek zgodny z SC L429 i L613, RZ-06). Rok bezwzgledny: `DEC L57` `rok bezwzgledny zalezy od otwartej decyzji o roku terazniejszosci (nie rozstrzygnieta)`; rok terazniejszosci wlasciciel nadal wymienia wsrod otwartych: `DEC L78` `rok terazniejszosci`. Pytanie karty (rok terazniejszosci, warianty A, B, C) zostaje OTWARTE |
| Status | OTWARTA (kontekst: ECHO-051; pytanie karty nierozstrzygniete) |
| Kolejnosc rozstrzygania | 2 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K13 — Jakie jest zrodlo przyjazni Marty i Agi ("ze studiow", "z akademika", inne) i czy E01 ma ja czytelnie zasiac?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-13, E01-10, E01-40, E01-31; UKS B4; ADR sek. E01; HO sek. 2 |
| Pytanie | Jakie jest zrodlo przyjazni Marty i Agi ("ze studiow", "z akademika", inne) i czy E01 ma ja czytelnie zasiac? |
| Kontekst (cytaty) | `SC L164` `Słuchaj -- ta koleżanka Agi Bryk ze studiów, Marta` + `SC L165` `ma na imię jak ja, dzwoniła ostatnio?` ; `SC L167` `TOMEK (nie rozumiejąc pytania)` ; SMS: `SC L417` `"Aga, jutro możesz pogadać? Przepraszam, że znowu` + `SC L418` `o złej porze. M."` ; obsada: `SC L33` `Dr Marta Kowalska          38 lat. Analityczka sieci PSE. Skupiona, pragmatyczna.` oraz `SC L35` `Karolina Kowalska          19 lat. Córka Marty i Piotra. Studentka informatyki.`. Dokumenty rzedu 2 i 4: `HO L74` `Przyjaciółka Marty ze studiów` ; `ADR L42` `Zasiać przyjaźń Marta–Aga`. AN1 E01-40: Marta rodzi w wieku 19 lat, wiec "ze studiow" jest watpliwe. |
| Wariant A | A (PROPOZYCJA). "Ze studiow" jak jest, ale kwestia Marty przepisana tak, by czytala sie jako zasiew relacji (AN1 propozycja brzmienia zalezy od decyzji). Plusy: (1) zachowuje kanon HO L74; (2) zasiew w 4. minucie (AN1 wariant 2). Minusy: (1) zmiana kwestii SC L164-L165 (G2); (2) wiek Marty i Agi pozostaje trudny do pogodzenia ze "studiami". |
| Wariant B | B (PROPOZYCJA). "Z akademika" (AN1 E01-40). Plusy: (1) lepiej pasuje do roznicy wieku i roznych kierunkow; (2) brzmi naturalnie w insercie kontaktu telefonu. Minusy: (1) zmienia HO i ADR (dokumenty) oraz ewentualny kanon w E02; (2) nowy fakt kanonu (G3). |
| Wariant C | C (PROPOZYCJA). Inne zrodlo znajomosci podane przez wlasciciela, E01 pokazuje tylko SMS bez wyjasnienia (AN1 wariant 1: usuniecie wymiany SC L161-L171). Plusy: (1) usuwa niezrozumiale pytanie o "druga Marte"; (2) SMS SC L417-L418 wystarcza. Minusy: (1) usuwa scene wymiany (zmiana tekstu, G2); (2) E02 musi splacic zrodlo (poza zakresem). |
| Wplyw na pakiet i klipy | PK-A03 (pole "relacje"), PK-A06 (kontakt w telefonie Marty), PK-B03; klipy: sc. 2 i 5 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-P08; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 27 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K14 — Jaka jest logika sc. 15 (T+8, stan zalogi gazowca) i czy sc. 15 wchodzi do E01 i do wsadu?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-14, E01-29, E01-17; AN3 R-01 (potwierdzenie sc. 15 w E01); AN2 D-05 (prolog E02, informacyjnie) |
| Pytanie | Jaka jest logika sc. 15 (T+8, stan zalogi gazowca) i czy sc. 15 wchodzi do E01 i do wsadu? |
| Kontekst (cytaty) | `SC L1226` `SCENA 15 -- STATEK WIDMO  [CZAS: ok. 1,5 min]` ; `SC L1228` `T PLUS 8` ; `SC L1244` `jakby przysnął` ; `SC L1249` `autopilot trzyma linię` ; `SC L1196` `sto procent. Nie odnotowano żadnego przypadku przeżycia.`. Materialy produkcyjne konczyly sie na sc. 14 i nie opisuja sc. 15 (AN3 R-01). Wyliczenia nawigacyjne i zachowanie autopilota: NIEPOTWIERDZONE (AN1 E01-29). |
| Wariant A | A (PROPOZYCJA). Ostatnie zgony na pokladzie niedawno (dopuszczenie zgonow po T0, zmiana SC L1196 w razie potrzeby) i format "T PLUS 8 DNI". Plusy: (1) zgodne z obrazem "jakby przysnal"; (2) zachowuje autopilot i trase. Minusy: (1) dopuszcza zgony po T0 i zmienia teze "stu procent" (G3); (2) wymaga zapisu w E02 (poza zakresem). |
| Wariant B | B (PROPOZYCJA). Statek stal na kotwicy i ruszyl (np. zerwal sie). Plusy: (1) martwa zaloga od dawna jest spojna z T+8; (2) sc. 15 bez zmian wizualnych. Minusy: (1) nowy fakt (kotwicowisko, ruszenie) do zapisania w E01 (G3); (2) zmienia opis SC L1249 (autopilot trzyma linie). |
| Wariant C | C (PROPOZYCJA). Zmiana T+8 na T+1 lub T+2 (i przesuniecie prologu E02). Plusy: (1) usuwa sprzecznosc czasowa; (2) sc. 15 blizej T0. Minusy: (1) zmienia naglowek SC L1228 i prolog E02 (poza zakresem); (2) zalezy od RD-K03. |
| Wplyw na pakiet i klipy | PK-A01, PK-A05 lokacja Baltyk/gazowiec (czy w ogole potrzebna), PK-A09 katalog kadrow (sc. 15: ujecia bez postaci), PK-B07 (poza Scena 1); klipy: sc. 15 (wymaga testu filtrow tresci: RD-P11) |
| Blokuje / zalezy od | zalezy od: RD-K19, RD-P11; blokuje: PK-A09 w czesci sc. 15 |
| Decyzje ECHO dotykajace pozycji | CZESC ROZSTRZYGNIETA: (1) czy sc. 15 wchodzi do E01: ECHO-058 `DEC L64` `Cytat: "9a"` `DEC L64` `E01 = 60 min z czolowka i Scena 15`; (2) prolog E02 = T+9 (AN2 D-05 wariant A, E02 poza zakresem): ECHO-055 `DEC L61` `prolog E02 = T+9 ze zdaniem o zgubionym kursie`. NIEROZSTRZYGNIETE: logika sc. 15 (T+8, stan zalogi gazowca; warianty A, B, C karty): `DEC L78` `logika Sceny 15`; udzial sc. 15 we wsadzie zalezy od testu filtrow tresci (RD-P11) |
| Status | OTWARTA (czesciowo rozstrzygnieta: ECHO-055, ECHO-058) |
| Kolejnosc rozstrzygania | 28 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K15 — Czy realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, PSE, Szpital Bielanski, UW, Gazoport Swinoujscie) ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-15, E01-23, E01-28, E01-45; PL D15, sek. 4E; AN3 L-13, L-17; ECHO-023 |
| Pytanie | Czy realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, PSE, Szpital Bielanski, UW, Gazoport Swinoujscie) zostaja, czy zastepujemy je fikcyjnymi? |
| Kontekst (cytaty) | `SC L593` `Pasek TVN` ; `SC L364` `WHO -- POSIEDZENIE KRYZYSOWE` ; `SC L1188` `ARES IV -- SIGNAL INTERRUPTED` ; `SC L127` `CENTRUM DYSPOZYTORSKIE PSE` ; `SC L293` `SZPITAL BIELAŃSKI` ; `SC L1251` `GAZOPORT`. Ocena prawna: NIEPOTWIERDZONE (AN1 E01-45); temat warunkow komercyjnych i filtrow (ECHO-023: `DEC L29` `Temat warunkow komercyjnych i filtrow tresci`): jego wyniki nie sa wejsciem rejestru. |
| Wariant A | A (PROPOZYCJA). Realne marki i instytucje z zastrzezeniem w napisach koncowych. Plusy: (1) brak zmian w tekscie SC; (2) realizm. Minusy: (1) ryzyko wizerunkowe i prawne (PL sek. 4E, NIEPOTWIERDZONE); (2) modele wideo moga odrzucac realne marki (BRAK DANYCH, RD-P11). |
| Wariant B | B (PROPOZYCJA). Wszystko fikcyjne (nazwy zamienione). Plusy: (1) najmniejsze ryzyko prawne; (2) prompty bez realnych logo. Minusy: (1) zmienia paski i napisy SC (L364, L593-L595, L1188; G2, G3); (2) traci rozpoznawalnosc WHO i ESA. |
| Wariant C | C (PROPOZYCJA). Marki medialne zastepowane fikcyjnymi (TVN, TVN24, CNN), instytucje po konsultacji prawnej (wariant z PL D15). Plusy: (1) usuwa najwieksze ryzyko mniejszym kosztem; (2) decyzja o instytucjach odlozona do ECHO-023. Minusy: (1) zmienia paski SC L593-L595 (G2); (2) decyzja o instytucjach nadal otwarta. |
| Wplyw na pakiet i klipy | PK-C04 prawa i licencje, PK-A02, PK-A06 (teksty ekranowe), PK-A08; klipy: wstawki medialne, sc. 14 (ESA, WHO), sc. 4, 15; Scena 1: tylko ogolny zolty tramwaj (P2 sek. 3 REF_TRAMWAJ) |
| Blokuje / zalezy od | zalezy od: ECHO-023 (RESEARCH-004); blokuje: RD-P08; powiazana z: RD-K04 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 8 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K16 — Jakie wlosy (kolor, dlugosc, fryzura) ma Karolina w calym E01: jasne czy ciemnobrazowe do ramion?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 Q1, R-07, L-01; P2 P-5 |
| Pytanie | Jakie wlosy (kolor, dlugosc, fryzura) ma Karolina w calym E01: jasne czy ciemnobrazowe do ramion? |
| Kontekst (cytaty) | scenariusz nie opisuje wlosow Karoliny (AN3 R-07; obsada `SC L35` `Karolina Kowalska          19 lat. Córka Marty i Piotra. Studentka informatyki.`). Materialy produkcyjne sa sprzeczne: `N02 L24` `Jasne włosy, niski kucyk lub luźno` vs `UAF L26` `Dark brown shoulder-length`; handoff: `HO L241` `ciemne włosy, zielona kurtka`. ROZBIEZNOSC ZRODEL (oba rzad 4): N02 L24 vs UAF L26. Waga w AN3: KRYTYCZNA (postac glowna zmienialaby wyglad miedzy sc. 1 a sc. 9, 10, 14). |
| Wariant A | A (PROPOZYCJA). Ciemnobrazowe wlosy do ramion (wersja Flow, na ktorej powstal CLIP 0). Plusy: (1) zgodne z jedynymi istniejacymi referencjami Michala i Karoliny we Flow (poza repozytorium, P2 sek. 3); (2) przyjete tymczasowo w ZERO-PROD-002 (P2 Z3). Minusy: (1) sprzeczne z N02 i beatami sc. 9-10 ("jasne wlosy", AN3 R-07), ktore trzeba poprawic; (2) wymaga zapisu kanonu o wygladzie postaci (G3). |
| Wariant B | B (PROPOZYCJA). Jasne wlosy, niski kucyk lub luzno (N02). Plusy: (1) zgodne z N02 i beatami sc. 9-10; (2) rozni Karoline od Marty (ciemne wlosy, N02 L10). Minusy: (1) sprzeczne z CLIP 0 i przyjetym tymczasowo opisem w PROD-002 (zmiana Z3); (2) wymaga ponownych obrazow referencyjnych. |
| Wariant C | C (PROPOZYCJA). Wlasciciel podaje inny opis (np. po obejrzeniu referencji z archiwalnych klipow lub nowych obrazow). Plusy: (1) pelna kontrola nad kanonem wygladu; (2) jeden opis dla wszystkich plikow. Minusy: (1) dodatkowy krok (referencje do zatwierdzenia) opozni arkusz w PK-A03; (2) rozbieznosc z CLIP 0 i beatami pozostaje do poprawienia. |
| Wplyw na pakiet i klipy | PK-A03 biblia postaci (arkusz Karoliny), PK-B06 paczka referencji, PK-A08 (opis w prompcie), PROD-002 (stale zasady Z3 i referencja EL_KAROLINA; plan historyczny); klipy: Scena 1 (K02, K04-K07) oraz sc. 9, 10, 14 |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-K20, RD-P15, RD-K27, RD-P24, arkusz Karoliny i obrazy referencyjne |
| Rozstrzygniecie | wariant A tej karty (ciemnobrazowe wlosy do ramion). Litera "a" w cytacie wlasciciela jest litera jego listy pytan (pyt. 11), nie litera wariantu tej karty. Tresc wpisu: `DEC L66` `Zgodne z instrukcja produkcyjna; poprawic A03 (charakterystyki mowily jasne wlosy)`. Pytanie karty dotyczylo calego E01, wpis nie wprowadza wyjatkow. Rozbieznosc RZ-07 (N02 L24 vs UAF L26) ma rozstrzygniecie wlasciciela; cytaty w sek. 7 zostaja jako zapis zrodel. |
| Co zostaje otwarte | zielona kurtka: wplyw na RD-K27 (plan kostiumow per scena i dzien, OTWARTA); poprawa arkusza Karoliny w PK-A03 oraz dokumentow rzedu 4 (N02, beaty sc. 9-10) to osobne tematy (G6), nie rejestr |
| Status | ROZSTRZYGNIETA (ECHO-060): `DEC L66` `Cytat: "11a"` `DEC L66` `ciemne wlosy do ramion, zielona kurtka` |
| Kolejnosc rozstrzygania | - (podjeta, ECHO-060; karta zachowana jako zapis wariantow i kontekstu) |

#### RD-K17 — Czy dinozaur na swetrze Michala ma okulary i jaki ma kolor?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 Q2, R-09; PL D12 (czesc: okulary dinozaura); P2 Z2 |
| Pytanie | Czy dinozaur na swetrze Michala ma okulary i jaki ma kolor? |
| Kontekst (cytaty) | `SC L73` `On ma sweter -- jasnożółty, z nadrukiem dinozaura w okularach.` ; `SC L994` `Jasnożółty. Z dinozaurem w okularach.` ; w montazu sc. 14 krocej: `SC L1181` `Żółty. Z dinozaurem.`. Prompty Flow: `UAF L22` `EXACTLY ONE green cartoon dinosaur` (bez okularow). ROZBIEZNOSC ZRODEL: SC L73 (rzad 1: okulary) vs UAF L22 (rzad 4: zielony, bez okularow); kolor dinozaura SC nie okresla (AN3 R-09: "green" to dopisek spoza SC). |
| Wariant A | A (PROPOZYCJA). Okulary tak (SC L73), kolor zielony z archiwalnych promptow. Plusy: (1) zgodne z SC i z promptami Flow w kolorze; (2) jedna referencja dla sc. 1, 10, 14. Minusy: (1) kolor to nowy fakt spoza SC (G3); (2) referencje z CLIP 0 nie maja okularow, wiec trzeba je odtworzyc. |
| Wariant B | B (PROPOZYCJA). Okulary tak, kolor wskazuje wlasciciel (SC milczy). Plusy: (1) zgodne z SC L73 i L994; (2) kolor swiadomie wybrany do palety zoltej serii (`U05 L16` `Żółty kolor łączy`). Minusy: (1) dodatkowa decyzja o kolorze; (2) blokuje arkusz Michala do czasu odpowiedzi. |
| Wariant C | C (PROPOZYCJA). Bez okularow (zmiana SC L73 i L994). Plusy: (1) zgodne z wygenerowanym CLIP 0 w Flow; (2) prostszy nadruk dla modelu wideo (czytelnosc detalu: BRAK DANYCH w badaniach). Minusy: (1) zmienia kanon rzedu 1 (G2, G3); (2) sprzeczne z U05 L21 i L103 (rekwizyt "w okularach"). |
| Wplyw na pakiet i klipy | PK-A03 (Michal), PK-A06 rekwizyty (sweter), PK-B06 (REF_SWETER_DINOZAUR), PK-A08; klipy: Scena 1 (K03 insert swetra, K02, K04-K07), sc. 10 i 14 |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-P15, RD-K21, RD-P18, arkusz Michala |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 5 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K18 — Ktora kolejnosc obowiazuje na poczatku odcinka: sc. 2, P1, sc. 3 (scenariusz) czy sc. 2, sc. 3, P1 (materialy ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 Q9, R-02; AN1 N-05, E01-18 |
| Pytanie | Ktora kolejnosc obowiazuje na poczatku odcinka: sc. 2, P1, sc. 3 (scenariusz) czy sc. 2, sc. 3, P1 (materialy produkcyjne)? |
| Kontekst (cytaty) | kolejnosc w SC: `SC L177` `BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ` potem `SC L257` `SCENA 3  [CZAS: ok. 2,5 min]`; w materialach: `U06 L24` `**SCENA 2 → SCENA 3**` ; `U06 L31` `**SCENA 3 → SCENA P1**` ; `N01 L37` `wywołany przez scenę 3`. ROZBIEZNOSC ZRODEL: SC L177/L257 (rzad 1) vs U06 L31 i N01 L37 (rzad 4). AN1 N-05: 9 minut bez zagrozenia (sc. 1, sc. 2, P1), P1 nie ma wyzwalacza w teraznosci (`SC L21` `Cztery bloki przeszłości rozmieszczone przez cały odcinek,` + `SC L22` `każdy wyzwolony przez coś w teraźniejszości.`). |
| Wariant A | A (PROPOZYCJA). Obowiazuje kolejnosc SC (sc. 2, P1, sc. 3); spis przejsc przepisany pod nia. Plusy: (1) zero zmian w SC; (2) rzad 1 jest punktem odniesienia. Minusy: (1) P1 pozostaje bez wyzwalacza (AN1 N-05); (2) brakujace przejscia 2-P1, P1-3, 3-4 trzeba zaprojektowac od nowa (AN3 L-08). |
| Wariant B | B (PROPOZYCJA). Kolejnosc sc. 2, sc. 3, P1 (zgodna z U06 i N01; AN1 N-05 wariant 1). Plusy: (1) krzywa Adam i fiolka sa wyzwalaczem mlodej Very; (2) pierwszy "hak" w 4-5 minucie (AN1). Minusy: (1) przestawienie segmentow w SC (osobny temat poprawek); (2) zmienia metraz poczatku (RD-P01). |
| Wariant C | C (PROPOZYCJA). Kolejnosc SC i teaser 10-15 s z sc. 3 przed sc. 1 (AN1 N-05 wariant 2). Plusy: (1) sc. 1 bez zmian; (2) dodaje wczesny sygnal zagrozenia. Minusy: (1) nowy element spoza SC (G3); (2) koliduje z "pierwsze zimne ujecie w calym odcinku" (`SC L261` `Pierwsze zimne ujęcie w całym odcinku.`). |
| Wplyw na pakiet i klipy | PK-A09 katalog kadrow i przejsc (spis przejsc 2-P1-3), PK-D01 plan montazu, PK-A02 (kolor: ciepla sc. 2, zimna sc. 3); klipy: poczatek odcinka; Scena 1 bez wplywu (jej koniec i poczatek sc. 2 zachowane) |
| Blokuje / zalezy od | zalezy od: ECHO-058 (RD-P01 rozstrzygnieta); blokuje: RD-K05, spis przejsc (sek. 6) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 18 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K19 — Jak konczy sie odcinek: wedlug scenariusza (Aga "To niemozliwe", Vera, czern, sc. 15) czy wedlug noty (Marta ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 Q10, R-26, R-28; AN1 E01-04, N-03; PL D9; AN1 E01-16 |
| Pytanie | Jak konczy sie odcinek: wedlug scenariusza (Aga "To niemozliwe", Vera, czern, sc. 15) czy wedlug noty (Marta z zolta teczka i zdjeciem Piotra, Aga przy zwlokach, Vera ostatnia) i czy Marta ma w sc. 14 teczke lub zdjecie Piotra? |
| Kontekst (cytaty) | nota: `SC L26` `Odcinek kończy się Zero Day. Cliffhanger: Marta z żółtą` + `SC L27` `teczką i zdjęciem Piotra. Aga przy zwłokach Pawła.` + `SC L28` `Vera w hotelu patrzy na mapę świata.`; montaz: `SC L1200` `Powrót do Marty. Siedzi sama przy głównej konsoli.` ; `SC L1211` `Czarny ekran.` ; `SC L1213` `Aga -- przy stole w laboratorium.` ; `SC L1219` `To niemożliwe.` ; `SC L1224` `Czarny ekran.` ; `SC L1226` `SCENA 15 -- STATEK WIDMO  [CZAS: ok. 1,5 min]`; produkcja: `N01 L73` `Ostatni kadr to Vera` ; `U05 L14` `INSERT na zamkniętą szafę w tle`. ROZBIEZNOSC ZRODEL wewnatrz rzedu 1: SC L26-L27 (nota) vs SC L1200 (montaz bez teczki i zdjecia) oraz N01 L73 vs SC L1226 (sc. 15). |
| Wariant A | A (PROPOZYCJA). Zakonczenie wedlug scenariusza (Aga, Vera, czern, sc. 15), nota poprawiona. Plusy: (1) zgodne z tym, co faktycznie jest w montazu i w sc. 15; (2) sc. 15 jako ostatni obraz (AN1 sek. e6 i e7). Minusy: (1) Marta bez teczki w sc. 14 (U05 L14 do aktualizacji); (2) zmiana noty SC L26-L28 (kanon). |
| Wariant B | B (PROPOZYCJA). Zakonczenie wedlug noty (trzy kadry; Marta z teczka i zdjeciem Piotra; Aga przy zwlokach; Vera). Plusy: (1) spelnia obietnice noty; (2) silny osobisty cliffhanger. Minusy: (1) wymaga nowych ujec (zdjecie Piotra: RD-K08; Aga przy zwlokach: RD-K06) i zmiany sc. 14-15 (G3); (2) sc. 15 przestaje byc koncem odcinka. |
| Wariant C | C (PROPOZYCJA). Wedlug scenariusza plus jedno mikroujecie: Marta otwiera szafe, patrzy na teczke i nie otwiera jej (AN1 E01-04 wariant 2). Plusy: (1) splaca zasiew SC L158 i L582-L583; (2) nie wymaga zdjecia Piotra. Minusy: (1) dodaje ujecie spoza SC (G3, ok. 5 s w sc. 14); (2) nota SC L26-L28 nadal do poprawy. |
| Wplyw na pakiet i klipy | PK-A06 rekwizyty (teczka, mapa), PK-A09 (przejscia 14-15, czern), PK-D01 plan montazu; klipy: sc. 14 i 15 (poza Scena 1); Scena 1 bez wplywu |
| Blokuje / zalezy od | zalezy od: RD-K03, ECHO-053 (RD-K06 rozstrzygnieta), RD-K08; blokuje: RD-P06, RD-K14, RD-P07 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 9 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K20 — Jaki stroj i wyglad ma Marta (bluza PSE, marynarka, "mundur") i Vera w kazdej epoce?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 Q15, R-11, R-12, L-01 |
| Pytanie | Jaki stroj i wyglad ma Marta (bluza PSE, marynarka, "mundur") i Vera w kazdej epoce? |
| Kontekst (cytaty) | Marta: `N02 L10` `ciemne spodnie, bluza firmowa PSE` vs (wg AN3 R-11) `AN3 L288` `Profesjonalny strój: ciemna marynarka, koszula`. Vera: `N02 L50` `Wysoka, siwa, krótko ostrzyżona` vs `N08 L87` `Ciemniejsze włosy, może pierwsze siwe`. SC opisuje Verę tylko wiekiem i ogolnie (`SC L188` `Korytarz wydziału. Vera -- 24 lata, jasna, nieśmiała pewność siebie`). ROZBIEZNOSC ZRODEL (rzad 4 wewnatrz): N02 L10 vs BS2 L10 (cytowane w AN3 R-11), N02 L50 vs BS8 L12 (AN3 R-12). |
| Wariant A | A (PROPOZYCJA). Jeden kostium Marty (bluza firmowa PSE, N02) i arkusz Very w pieciu epokach wg N02 i N08. Plusy: (1) zgodne z istniejacymi opisami postaci; (2) minimalny koszt arkuszy. Minusy: (1) sprzeczne z beatami (marynarka, "mundur") do poprawy; (2) N08 L87 daje dla P3 wiek 46 lat (nieaktualny wobec SC, AN3 R-05). |
| Wariant B | B (PROPOZYCJA). Kostium Marty zmienny w czasie (np. marynarka w sc. 2, bluza lub inny stroj w sc. 11, 14) i oddzielny wyglad Very per epoka. Plusy: (1) oddaje upadek ladu w sc. 11 i 14 (N08, ewolucja sali PSE); (2) wiecej informacji dla obrazow referencyjnych per scena. Minusy: (1) wymaga planu kostiumow per scena i dzien (AN3 R-08); (2) duzo dodatkowych referencji (RD-P15). |
| Wariant C | C (PROPOZYCJA). Wlasciciel opisuje Marte i Vere w kazdej epoce samodzielnie. Plusy: (1) pelna kontrola kanonu; (2) usuwa sprzecznosci rzedu 4. Minusy: (1) najdluzszy czas przygotowania arkusza w PK-A03; (2) blokuje obrazy referencyjne Very (piec wizerunkow). |
| Wplyw na pakiet i klipy | PK-A03 biblia postaci (arkusze Marty i Very w 5 epokach), PK-B06, PK-A08; klipy: Marta w sc. 2, 5, 6, 11, 14 i telefon w Scenie 1 (tylko glos); Vera w sc. 3, 8, P1-P4 |
| Blokuje / zalezy od | zalezy od: RD-K12, RD-K02, ECHO-060 (RD-K16 rozstrzygnieta); blokuje: RD-P15, arkusze Marty i Very; powiazana z: RD-K27 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 12 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K21 — Gdzie lezy sweter w sc. 10 i 14: na krzesle czy na fotelu, i czy to "pokoj" czy "mieszkanie" Karoliny?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 Q16, R-13, L-02 (czesc: pokoj i mieszkanie Karoliny; mieszkanie Very i Marka: RD-K31); AN1 E01-37 |
| Pytanie | Gdzie lezy sweter w sc. 10 i 14: na krzesle czy na fotelu, i czy to "pokoj" czy "mieszkanie" Karoliny? |
| Kontekst (cytaty) | `SC L976` `INT. POKÓJ KAROLINY -- POPOŁUDNIE` + `SC L993` `Na krześle w kącie pokoju -- zostawiony sweter.` ; w sc. 14 `SC L1178` `Mieszkanie Karoliny. Karolina siedzi na podłodze pod oknem.` + `SC L1180` `Sweter Michała leży na fotelu.`. Produkcja: `U05 L25` `sweter na fotelu w pokoju Karoliny`. ROZBIEZNOSC ZRODEL wewnatrz rzedu 1: SC L993 (krzeslo, pokoj) vs SC L1180 (fotel, mieszkanie). |
| Wariant A | A (PROPOZYCJA). "Fotel" i "pokoj Karoliny" wszedzie (AN1 E01-37). Plusy: (1) jedna lokacja i jeden mebel dla sc. 10 i 14 (first_frame i referencje); (2) zgodne z U05 L25. Minusy: (1) zmienia SC L993 (G2); (2) zmienia naglowek "mieszkanie" w SC L1178. |
| Wariant B | B (PROPOZYCJA). Dwa rozne miejsca swiadomie: krzeslo w pokoju (sc. 10), fotel w innym pomieszczeniu (sc. 14). Plusy: (1) SC bez zmian; (2) dwie lokacje daja ruch w montazu. Minusy: (1) widz moze odczytac to jako blad ciaglosci; (2) nowe zalozenie o przeniesieniu swetra (G3). |
| Wariant C | C (PROPOZYCJA). "Krzeslo" wszedzie. Plusy: (1) zgodne z SC L993 i ARS; (2) prosty rekwizyt. Minusy: (1) zmienia SC L1180 i U05 (G2); (2) w sc. 14 fotel jest zrodlem koloru zoltego w ciemnym kadrze (`U05 L26` `Żółty kolor w ciemnym kadrze`), do ponownego opisania. |
| Wplyw na pakiet i klipy | PK-A05 biblia lokacji (pokoj Karoliny), PK-A06 rekwizyty (sweter), PK-B05 ciaglosc; klipy: sc. 10, 14 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-K17; blokuje: RD-K09; powiazana z: RD-K31 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 19 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K22 — Czy kolega z PSE w sc. 11 nadal ma sie nazywac "Marek" (zmiana imienia to zmiana kwestii)?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 Q17, R-59; AN1 E01-20 |
| Pytanie | Czy kolega z PSE w sc. 11 nadal ma sie nazywac "Marek" (zmiana imienia to zmiana kwestii)? |
| Kontekst (cytaty) | `SC L1009` `Sala normalnie wyglądająca -- ale dwa miejsca są puste.` ; `SC L1012` `Gdzie jest Tomek?` ; `SC L1016` `I Marek też nie będzie. I Kacper powiedział, że...`; "Marek" to rowniez imie Dabrowskiego (`SC L45` `Prof. Marek Dąbrowski      70 lat. Polski wirusolog, UW. Były mąż Very,`). Rozjazd liczby: trzy nieobecne osoby (Tomek, Marek, Kacper) przy "dwoch miejscach pustych" (AN1 E01-20). |
| Wariant A | A (PROPOZYCJA). Zmiana imienia kolegi na inne (AN1 propozycja "Jacek") i "trzy miejsca puste". Plusy: (1) usuwa dublet imienia; (2) poprawia liczbe pustych miejsc. Minusy: (1) zmienia dwie kwestie SC (L1009, L1016; G2); (2) nowe imie to nowy fakt (G3). |
| Wariant B | B (PROPOZYCJA). Zostaje "Marek", rozroznienie tylko w dokumentacji ("Marek z PSE" vs "Marek Dabrowski"). Plusy: (1) SC bez zmian; (2) zero dodatkowych kosztow. Minusy: (1) widz moze skojarzyc dwoch Markow; (2) "dwa miejsca" vs trzy osoby pozostaje do poprawy. |
| Wariant C | C (PROPOZYCJA). Wlasciciel wskazuje inne imie lub inna liczbe nieobecnych. Plusy: (1) pelna kontrola; (2) rozwiazuje oba drobne bledy naraz. Minusy: (1) czeka na odpowiedz; (2) zmienia tekst SC (G2). |
| Wplyw na pakiet i klipy | PK-A03 (postac epizodyczna Marek z PSE, Beata, Agnieszka, Ela), PK-B03 dialogi; klipy: sc. 11 (poza Scena 1); brak wplywu na Scene 1 |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 29 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K23 — Czy porzadkujemy os T w E01 (trzy cofniecia kolejnosci i SMS-y Michala), przestawiajac segmenty, zmieniajac ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 E01-08, E01-07, N-04, E01-06, N-06 (kolejnosc poprawek: AN1 f1 krok 2-3; bez numeru D); AN3 R-49 |
| Pytanie | Czy porzadkujemy os T w E01 (trzy cofniecia kolejnosci i SMS-y Michala), przestawiajac segmenty, zmieniajac etykiety, czy zostawiamy jak jest? |
| Kontekst (cytaty) | cofniecia: `SC L294` `T MINUS 9 DNI` -> `SC L351` `WSTAWKA MEDIALNA -- T MINUS 10 DNI  [CZAS: ok. 0,75 min]` (sc. 4 T-9, wstawka T-10); `SC L767` `T MINUS 7 DNI` -> `SC L808` `T MINUS 8 DNI` (sc. 7 T-7, sc. 8 T-8); `SC L837` `WSTAWKA MEDIALNA -- T MINUS 5 DNI  [CZAS: ok. 1 min]` -> `SC L928` `T MINUS 6 DNI` (wstawka T-5, sc. 9 T-6). SMS: `SC L854` `"Jestem w szpitalu, to pewnie nic. Przyjdź dzisiaj?"` (09:47, T-5) vs `SC L986` `Po wczoraj: nic.` (sc. 10, T-5) i `SC L984` `Ostatnia wiadomość od Michała: "Gorączka trochę spada.`. Tylko T-14 ma napis ekranowy (`SC L289` `Napis: T MINUS 14 DNI`); pozostale T sa w naglowkach (AN1 E01-08, ZAWEZONE). |
| Wariant A | A (PROPOZYCJA). Przestawic segmenty: wstawka T-10 przed sc. 4, sc. 8 przed sc. 7, sc. 9 przed wstawka T-5 (AN1 E01-08 wariant 1). Plusy: (1) nie zmienia tresci scen; (2) P4 trafia bezposrednio po wydruku z sc. 8 (AN1). Minusy: (1) zmiana struktury SC i rozpiski (osobny temat poprawek, G4 backup); (2) zmienia przejscia i kolejnosc klipow w calym odcinku. |
| Wariant B | B (PROPOZYCJA). Zmienic etykiety T (wstawka T-10 jako T-9, sc. 8 jako T-7, sc. 9 jako T-5 rano; AN1 E01-08 wariant 2). Plusy: (1) kolejnosc plikow bez zmian; (2) male zmiany w naglowkach. Minusy: (1) zmienia naglowki SC (G2); (2) SMS Michala (09:47 vs "wczoraj") nadal wymaga osobnej decyzji. |
| Wariant C | C (PROPOZYCJA). Zostawic kolejnosc i etykiety (cofniecia wyczuwalne tylko czesciowo, AN1). Plusy: (1) zero zmian w SC; (2) zero kosztu przebudowy. Minusy: (1) krzywa informacji i napiecia pozostaje oslabiona (AN1 N-04, N-06); (2) SMS Michala 09:47 i "Po wczoraj: nic" nadal koliduja. |
| Wplyw na pakiet i klipy | PK-A09 (spis przejsc w kolejnosci SC), PK-D01 plan montazu, PK-A01 (os czasu T), PK-C01 tracker; klipy: cala os odcinka poza Scena 1 |
| Blokuje / zalezy od | zalezy od: RD-K03, RD-K04, ECHO-058 (RD-P01 rozstrzygnieta); blokuje: RD-K30, RD-K28, spis przejsc |
| Decyzje ECHO dotykajace pozycji | DECYZJA ECHO DOTYKA POZYCJI, NIE ROZSTRZYGAJAC JEJ: ECHO-053 `DEC L59` `przesuniecie naglowkow sc. 12-13` (dzien smierci Pawla, RD-K06) zmienia naglowki T dwoch scen osi; pytanie karty (trzy cofniecia kolejnosci i SMS-y Michala) zostaje OTWARTE |
| Status | OTWARTA (kontekst: ECHO-053; pytanie karty nierozstrzygniete) |
| Kolejnosc rozstrzygania | 13 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K24 — Jakie imie i wiek ma Wolska (E01 pokazuje tylko "Wicepremier Wolska", bez imienia i bez zblizenia twarzy)?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | PL D4, sek. 4B; AN2 D-03 (informacyjnie); AN1 E01-44 |
| Pytanie | Jakie imie i wiek ma Wolska (E01 pokazuje tylko "Wicepremier Wolska", bez imienia i bez zblizenia twarzy)? |
| Kontekst (cytaty) | `SC L1151` `Za plecami premiera -- kobieta. Wicepremier Wolska.` ; `SC L1153` `Kamera ani razu nie trafia na jej twarz z bliska.`; w E01 nie pada imie ani wiek (AN1 E01-44: wiek z beatow NIEZBADANY). Niespojnosc dotyczy E02 i E03 (poza zakresem): PL sek. 4B: "Katarzyna ~58" (E02) vs "Anna, 51" (E03). |
| Wariant A | A (PROPOZYCJA). Katarzyna, ok. 58 lat (jak w E02). Plusy: (1) unika trzech postaci o imieniu Anna (Wolska, Sowa, Ford; PL sek. 4B); (2) w E01 wystarczy sylwetka starszej kobiety. Minusy: (1) wymaga zmian w E03 (poza zakresem); (2) nowy fakt kanonu w dokumentach pakietu (G3). |
| Wariant B | B (PROPOZYCJA). Anna, 51 lat (jak w E03), z konsekwencja zmiany generalicy Sowy (AN2 D-03). Plusy: (1) zgodne z E03; (2) mlodsza sylwetka w W-T1. Minusy: (1) trzy Anny lub zmiana innej postaci (poza zakresem); (2) wymaga zmian w E02. |
| Wariant C | C (PROPOZYCJA). W E01 bez imienia i wieku (tylko "Wolska" i sylwetka tylem), decyzja dla E02/E03 osobno. Plusy: (1) E01 niezalezne od sporu; (2) kamera i tak nie pokazuje twarzy z bliska (SC L1153). Minusy: (1) arkusz postaci Wolskiej niepelny; (2) decyzja nadal potrzebna dla E02 i E03. |
| Wplyw na pakiet i klipy | PK-A03 (karta Wolskiej, wiek sylwetki), PK-A09 (ujecie za plecami premiera); klipy: wstawka T-1 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: decyzji dla E02 i E03 (poza zakresem); blokuje: brak |
| Rozstrzygniecie | wariant B tej karty (Anna, 51 lat; w AN2 D-03 to wariant B: `AN2 L876` `B: Anna 51 (+ zmiana gen. Sowy)`). Litera "b" w cytacie wlasciciela jest litera jego listy pytan (pyt. 3), nie litera wariantu tej karty. Odczyt Orkiestratora w tym wpisie: `DEC L58` `E01 bez zmian, o ile nie wystepuje imie`. |
| Co zostaje otwarte | konsekwencja wariantu B dla generalicy Sowy (AN2 D-03) nie jest wymieniona we wpisie ECHO-052; funkcja Wolskiej w E02 (AN2 D-12): `DEC L58` `funkcja (p.o. premiera od T+2) wg E03, o ile E03 ja okresla`; zmiany w E02 i E03 poza zakresem (ECHO-005) |
| Status | ROZSTRZYGNIETA (ECHO-052): `DEC L58` `Cytat: "3b"` `DEC L58` `Wolska = Anna, 51 lat (zgodnie z E03)` |
| Kolejnosc rozstrzygania | - (podjeta, ECHO-052; karta zachowana jako zapis wariantow i kontekstu) |

#### RD-K25 — Ile lat temu opublikowal Dabrowski artykul (ok. 12 czy 18) i co z liczba "pieciu plus trzynastu lat" w P4?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | PL D7; AN2 D-04 (informacyjnie); AN1 E01-09; AN3 R-65 |
| Pytanie | Ile lat temu opublikowal Dabrowski artykul (ok. 12 czy 18) i co z liczba "pieciu plus trzynastu lat" w P4? |
| Kontekst (cytaty) | `SC L885` `To są jej wyniki. Jej metodologia. Jej pięć lat pracy` + `SC L886` `przed wyjazdem i trzynaście lat przed tym.` ; `SC L867` `(VERA MA OKOŁO 52 LATA)` ; `SC L869` `Napis: "OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY."`. 5 + 13 = 18 lat pracy (AN1 E01-09), a z osi P4 (Vera 52, dzis 64) publikacja byla ok. 12 lat temu; E02 mowi "osiemnascie lat temu" (odczyt AN1 "na podstawie fragmentu"). ROZBIEZNOSC ZRODEL: SC L885-L886 (18 lat) vs SC L867 i napis L869 (ok. 12 lat); wewnatrz SC: `SC L869` `DWA LATA PO WYJEŹDZIE` i wiek `SC L867` `52 LATA`. |
| Wariant A | A (PROPOZYCJA). Ok. 12 lat: zmiana liczby w SC L885-L886 (np. "cwierc wieku pracy", PROPOZYCJA AN1) i w E02. Plusy: (1) zgodne z osia P4 i z HO sek. 4A pkt 3 (`HO L158` `Data publikacji Dąbrowskiego.`); (2) zgodne z PL D7 (kierunek z PL D7, nie decyzja). Minusy: (1) zmiana kwestii/didaskaliow (G2); (2) wymaga zmiany w E02 (poza zakresem). |
| Wariant B | B (PROPOZYCJA). 18 lat: zmiana wieku Very w P4 lub napisu (AN2 D-04 wariant B). Plusy: (1) E02 bez zmian; (2) SC L885-L886 bez zmian. Minusy: (1) psuje os P4 i logike "ukradl po jej wyjezdzie" (HO sek. 4A pkt 3); (2) zmiana napisu SC L869 lub wieku L867 (G2). |
| Wariant C | C (PROPOZYCJA). Bez liczby w E01 ("cale jej zycie zawodowe", PROPOZYCJA AN1), E02 do uzgodnienia. Plusy: (1) usuwa liczbe sprzeczna; (2) jedna drobna zmiana tekstu. Minusy: (1) E02 nadal sprzeczne; (2) nie rozstrzyga osi czasu. |
| Wplyw na pakiet i klipy | PK-A03 (wiek Very w P4), PK-A06 (artykul, przypis), PK-B03; klipy: P4 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K12, RD-K05, RD-K29 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 30 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K26 — Co oznacza "dwie sekwencje genetyczne / To niemozliwe" w Zero Day i czy rozwijamy watek odpornosci ("ocalaly ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | PL D8; AN1 E01-32, N-07; HO sek. 4 pkt 9; AN2 (E02 sc. 3, informacyjnie) |
| Pytanie | Co oznacza "dwie sekwencje genetyczne / To niemozliwe" w Zero Day i czy rozwijamy watek odpornosci ("ocalaly chlopiec")? |
| Kontekst (cytaty) | `SC L1214` `Na ekranie dwie sekwencje genetyczne, ułożone obok siebie.` ; `SC L1219` `To niemożliwe.` ; wniosek "zaprojektowany" pada wczesniej: `SC L787` `Ktoś to zaprojektował.` ; `SC L1196` `sto procent. Nie odnotowano żadnego przypadku przeżycia.`. HO: `HO L175` `Dwie sekwencje / To niemożliwe`; `HO L176` `Pomysł z handoffu (ocalały chłopiec / naturalna odporność) w scenariuszach` `HO L177` `nie istnieje` (HO sek. 4 pkt 9). AN1 E01-32: w E01 nie wiadomo, co jest porownywane. |
| Wariant A | A (PROPOZYCJA). Druga sekwencja to stare dane osobiste (np. archiwum matki), "To niemozliwe" znaczy rozpoznanie (AN1 wariant 1; zalezny od RD-K01). Plusy: (1) osobisty cliffhanger spojny z ECHO-020; (2) bez zmiany SC L1196. Minusy: (1) nowy element fabuly (G3); (2) wymaga ujecia/rekwizytu pokazujacego druga sekwencje. |
| Wariant B | B (PROPOZYCJA). Dwie probki od roznych pacjentow, identyczne (AN1 wariant 2). Plusy: (1) wzmacnia teze "zaprojektowany" bez nowych postaci; (2) prosty do pokazania obraz. Minusy: (1) nic nie dodaje wobec SC L787 (AN1); (2) niezalezne od wiedzy widza o Verze. |
| Wariant C | C (PROPOZYCJA). Watek odpornosci: sekwencje pokazuja ocalalego (zmiana SC L1196 "zadnego przypadku przezycia"). Plusy: (1) otwiera dalsza fabule (E02, E03; PL D8); (2) wiaze sie z listem w teczce i pojemnikiem Very (PL sek. 4B). Minusy: (1) zmienia kluczowa informacje T0 (G3); (2) wymaga trzech elementow w E02 i E03 (poza zakresem). |
| Wplyw na pakiet i klipy | PK-A01 (zasady swiata), PK-A06 rekwizyty (ekran z sekwencjami), PK-A09; klipy: sc. 14 ujecie Agi (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-K04, ECHO-020 (RD-K01, wariant A); blokuje: brak; powiazana z: RD-K07 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 31 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K27 — Jaki plan kostiumow ma Karolina per scena i dzien (sc. 1, sc. 9 w T-6, sc. 10 w T-5, sc. 14 w T0): jeden ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 R-08, L-01 (decyzja [KANON, lekki]); UAF L25; N02 L24 |
| Pytanie | Jaki plan kostiumow ma Karolina per scena i dzien (sc. 1, sc. 9 w T-6, sc. 10 w T-5, sc. 14 w T0): jeden staly stroj, kostium zmienny w czasie czy plan podany przez wlasciciela? |
| Kontekst (cytaty) | AN3 R-08 (ŚREDNIA): `UAF L25` `KAROLINA: a GREEN jacket over a cream/light top.` (reguła Flow, pisana jak stala dla wszystkich klipow) vs `N02 L24` `Ubranie studenckie` (A02 w AN3). `AN3 L268` `żaden dokument nie mówi, co Karolina nosi w sc. 9, 10 i 14`. Dni w SC: `SC L928` `T MINUS 6 DNI` (sc. 9), `SC L977` `T MINUS 5 DNI` (sc. 10), `SC L1158` `MONTAŻ -- T ZERO` (sc. 14, w niej `SC L1178` `Mieszkanie Karoliny.`); sc. 1 nie ma T w SC (patrz RD-K30). Wyszukiwanie Operatora w SC (kurtka, bluza, ubranie, stroj, kostium) nie daje opisu stroju Karoliny: BRAK DANYCH w rzedzie 1; scenariusz nie rozstrzyga. ROZBIEZNOSC ZRODEL: UAF L25 (zielona kurtka na jasnym topie) vs N02 L24 (ubranie studenckie), sek. 7, RZ-26; oba rzad 4, scenariusz milczy. |
| Wariant A | A (PROPOZYCJA). Jeden staly stroj we wszystkich dniach i scenach (jak regula UAF L25: zielona kurtka na jasnym topie), zapis w arkuszu Karoliny. Plusy: (1) jeden arkusz i jeden zestaw obrazow referencyjnych, najprostsza ciaglosc klipow; (2) zgodne z regula Flow, z ktorej pochodza materialy rzedu 4. Minusy: (1) nierealistyczne przy dniach od T-14 do T0 (sc. 1, 9, 10, 14 to rozne dni wg SC); (2) UAF L25 to material rzedu 4 dla Flow, nie scenariusz ani decyzja wlasciciela. |
| Wariant B | B (PROPOZYCJA). Plan kostiumow per scena i dzien: osobny stroj dla sc. 1, sc. 9 (T-6), sc. 10 (T-5) i sc. 14 (T0), wpisany do arkusza Karoliny (stroje podaje lub zatwierdza wlasciciel). Plusy: (1) realizm uplywu dni i czytelna ciaglosc w obrebie sceny; (2) stroj sc. 14 moze wspierac zmiane stanu postaci (bez nowych kwestii). Minusy: (1) wiecej obrazow referencyjnych i prob (RD-P15); (2) kazdy stroj to nowy fakt wizualny spoza SC (G3), wymaga zatwierdzenia wlasciciela. |
| Wariant C | C (PROPOZYCJA). Jeden stroj w dniach zwyklych (sc. 1, 9, 10) i osobny stroj tylko w sc. 14 (T0). Plusy: (1) mniej arkuszy niz w wariancie B; (2) akcent wizualny na Zero Day. Minusy: (1) sc. 9 (T-6) i sc. 10 (T-5) to rozne dni, wiec jeden stroj pozostaje uproszczeniem; (2) stroj sc. 14 jest nowym faktem wizualnym spoza SC (G3). |
| Wplyw na pakiet i klipy | PK-A03 biblia postaci (arkusz Karoliny: pole kostiumy per scena i dzien), PK-A06 ciaglosc, PK-B05 ciaglosc Sceny 1, PK-B06 referencje; klipy: Scena 1 (stroj Karoliny w promptach klipow z Karolina), sc. 9, 10, 14 poza Scena 1 |
| Blokuje / zalezy od | zalezy od: ECHO-060 (RD-K16 rozstrzygnieta), RD-K30; blokuje: PK-A03 (kostiumy), PK-B06; powiazana z: RD-K20, RD-P24 (bez wymogu kolejnosci) |
| Decyzje ECHO dotykajace pozycji | CZESC ROZSTRZYGNIETA: kurtka Karoliny jest zielona (ECHO-060 `DEC L66` `Cytat: "11a"` `DEC L66` `ciemne wlosy do ramion, zielona kurtka`; wpis: `DEC L66` `Zgodne z instrukcja produkcyjna`). NIEROZSTRZYGNIETE: plan kostiumow per scena i dzien (sc. 1, 9, 10, 14) i reszta stroju; wpis nie wybiera wariantow A, B ani C |
| Status | OTWARTA (czesciowo rozstrzygnieta: ECHO-060) |
| Kolejnosc rozstrzygania | 32 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K28 — Jaki plan stanow mapy PSE na osi T przyjmujemy: wedlug scenariusza (sc. 5: telebimy spokojne, bez zmiany ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 R-50, R-51, L-06 (decyzja [KANON, lekki]); U03, U05 (insert mapy PSE) |
| Pytanie | Jaki plan stanow mapy PSE na osi T przyjmujemy: wedlug scenariusza (sc. 5: telebimy spokojne, bez zmiany mapy) czy wedlug U03 i U05 (sc. 5: wiecej pomaranczowego; sc. 11: pomarancz i czerwone punkty; sc. 14: prawie cala pomaranczowa) i na ktore dni T? |
| Kontekst (cytaty) | scenariusz: `SC L131` `Na telebimie mapa sieci energetycznej` (sc. 2), `SC L371` `T MINUS 9 DNI` oraz `SC L373` `Telebimy spokojne.` (sc. 5). Materialy rzedu 4: `U05 L68` `INSERT na mapę: więcej pomarańczowego` (sc. 5), `U05 L69` `INSERT na mapę: dominuje pomarańcz, kilka czerwonych punktów` (sc. 11), `U05 L70` `Trzy czerwone punkty pulsują.` (sc. 14), `U03 L64` `Zbliżenie na mapę PSE — więcej pomarańczowego niż rano.`; funkcja: `U05 L72` `Mapa PSE to wizualny wykres katastrofy.` AN3 R-50: stan mapy w sc. 5 przesuwa krzywa o 5 dni; beaty sa zgodne z SC, U03 i U05 nie. ROZBIEZNOSC ZRODEL: SC L373 (telebimy spokojne) vs U05 L68 (wiecej pomaranczowego), sek. 7, RZ-23; scenariusz (rzad 1) i decyzje wlasciciela obowiazuja do czasu odpowiedzi (RD-K28). |
| Wariant A | A (PROPOZYCJA). Obowiazuje SC: w sc. 5 telebimy spokojne i mapa bez zmiany stanu, U03 i U05 do poprawy w osobnym temacie, inserty sc. 11 i 14 wg SC i U05. Plusy: (1) zero zmian w SC (G2), zgodne z beatami; (2) jedno zrodlo prawdy dla sc. 5 (rzad 1). Minusy: (1) krzywa katastrofy (U05 L72) traci jeden stopien w sc. 5 (T-9); (2) U03 i U05 wymagaja korekty osobnym tematem (G6). |
| Wariant B | B (PROPOZYCJA). Plan stanow wg U05: zielona w sc. 2, wiecej pomaranczowego w sc. 5, pomarancz i kilka czerwonych punktow w sc. 11, prawie cala pomaranczowa z trzema pulsujacymi punktami w sc. 14. Plusy: (1) zachowuje "wykres katastrofy" w czterech stopniach; (2) widz sledzi zmiane koloru jak temperature (U05 L72). Minusy: (1) sprzeczne z SC L373 (telebimy spokojne) bez zmiany didaskaliow (G2); (2) kazdy insert mapy to osobny rekwizyt i kadr do kontroli ciaglosci (RD-P21). |
| Wariant C | C (PROPOZYCJA). Plan stanow na osi T podaje wlasciciel (tabela: dzien T i stan mapy, niezaleznie od U05 i beatow), wspolny dla sc. 2, 5, 6, 11, 14. Plusy: (1) stan mapy wynika z dnia T, nie ze sceny, spojny z RD-K30 i RD-K23; (2) wlasciciel kontroluje krzywa katastrofy. Minusy: (1) wlasciciel dostarcza stany (nowe fakty wizualne spoza SC, G3); (2) wymaga wczesniej odpowiedzi o dniu sc. 1-2 i osi T. |
| Wplyw na pakiet i klipy | PK-A06 biblia rekwizytow i ciaglosci (rekwizyt: mapa PSE, stany na osi T), PK-A05 (karta lokacji PSE), PK-A02 (kolory ostrzegawcze), PK-A09 (inserty bez postaci); klipy: inserty mapy w sc. 2, 5, 11, 14 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-K23, RD-K30; blokuje: PK-A06 (stany mapy); powiazana z: RD-P21, RD-P28 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 33 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K29 — Czy przypis o V. Strand w artykule Dabrowskiego ma miec jedno brzmienie w calym E01, czy zostaja dwa rozne ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 R-54 (decyzja [KANON, lekki]); AN1 E01-27; U05 (insert artykulu Dabrowskiego); SC sc. 8 i P4 |
| Pytanie | Czy przypis o V. Strand w artykule Dabrowskiego ma miec jedno brzmienie w calym E01, czy zostaja dwa rozne brzmienia w dwoch scenach (sc. 8 i P4)? |
| Kontekst (cytaty) | w SC dwa brzmienia: sc. 8 `SC L819` `V. Strand (dane własne, niepublikowane).` oraz P4 `SC L888` `na stronie czternastej`: `SC L889` `Dane wstępne: V. Strand (materiały niepublikowane).`. Materiał rzedu 4 dla P4: `U05 L77` `V. Strand (dane własne, niepublikowane)` (brzmienie ze sc. 8, nie z P4); wymog czytelnosci: `U05 L82` `jedna linijka drobnym drukiem`. ROZBIEZNOSC ZRODEL: SC L889 (P4) vs U05 L77 (insert P4), sek. 7, RZ-24; wewnatrz rzedu 1 dwa brzmienia (SC L819 i SC L889) bez wyjasnienia, czy to ten sam przypis. AN1 E01-27 (`AN1 L284` `Dwie wersje przypisu`, status audytu `AN1 L285` `POTWIERDZONE`) zapisuje te same dwa brzmienia i podaje dwa warianty: `AN1 L286` `(1) w sc. 8 przyjąć brzmienie z P4 i „wydruk otwarty na stronie czternastej”; (2) świadomie dwa dokumenty.` (odpowiadaja wariantom C i A tej karty; wskazanie rekomendacji w AN1 nie jest rekomendacja rejestru ani decyzja). Rejestr nie rozstrzyga, ktore brzmienie jest wlasciwe (G3). |
| Wariant A | A (PROPOZYCJA). Obowiazuje SC: dwa rozne przypisy w dwoch scenach (sc. 8 i P4), insert P4 w U05 poprawiony osobnym tematem na brzmienie SC L889. Plusy: (1) zero zmian w SC (G2) w obu miejscach; (2) insert zgodny z tekstem P4 (rzad 1). Minusy: (1) widz moze odczytac dwa brzmienia jako blad ciaglosci jednego artykulu; (2) U05 wymaga korekty osobnym tematem (G6). |
| Wariant B | B (PROPOZYCJA). Ujednolicic na brzmienie ze sc. 8 ("V. Strand (dane wlasne, niepublikowane)", jak w U05 L77). Plusy: (1) jeden przypis w calym E01 i zgodnosc z U05; (2) prostszy tekst do czytelnego insertu. Minusy: (1) zmiana didaskaliow SC L889 (G2) i utrata "Dane wstepne" oraz strony czternastej; (2) wymaga zatwierdzenia nowego brzmienia P4 przez wlasciciela. |
| Wariant C | C (PROPOZYCJA). Ujednolicic na brzmienie z P4 ("Dane wstepne: V. Strand (materialy niepublikowane)", strona czternasta). Plusy: (1) jedno brzmienie z dluzsza fraza, czytelna jako insert nad przypisem; (2) zachowuje wskazanie strony czternastej z SC L888. Minusy: (1) zmiana didaskaliow SC L819 (G2) i korekta U05 L77; (2) zmienia brzmienie, ktore widz zobaczyl juz w sc. 8. |
| Wplyw na pakiet i klipy | PK-A06 (rekwizyt: artykul i przypis, tekst ekranowy), PK-A08 (tekst w obrazie: czytelnosc BRAK DANYCH), PK-D01 plan montazu (insert); klipy: insert artykulu w sc. 8 i P4 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: PK-A06 (przypis); powiazana z: RD-P08, RD-K25 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 34 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K30 — Ktory dzien osi T maja sceny 1 i 2 (SC nie podaje T; beaty dopisuja T-14) i czy potwierdzamy go jako dzien ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 R-62 (decyzja [KANON, lekki]); AN1 N-10; SC naglowki sc. 1-3; AN3 L-06 |
| Pytanie | Ktory dzien osi T maja sceny 1 i 2 (SC nie podaje T; beaty dopisuja T-14) i czy potwierdzamy go jako dzien sc. 1-2? |
| Kontekst (cytaty) | SC: `SC L12` `T-14 do T=0` (Tor A), `SC L63` `RANEK, ZWYKŁY DZIEŃ` (sc. 1), `SC L127` `TO SAMO RANO` (sc. 2), pierwszy napis osi dopiero w sc. 3: `SC L259` `T MINUS 14 DNI`. AN3 R-62: beaty dopisuja dzien: `AN3 L644` `(T-14 pośrednio; brak markera ekranowego)` (BS2 L3 wg AN3; plik beatow nie byl odczytany bezposrednio). `AN3 L646` `SC nie podaje T dla sc. 1–2`. SC (rzad 1) milczy o dniu sc. 1-2 (BRAK DANYCH w SC); beaty (rzad 4) mowia T-14 posrednio. AN1 N-10 opisuje ten sam brak (`AN1 L362` `sc. 1 i 2 nie mają oznaczenia T`) i podaje dwie propozycje oznaczenia: `AN1 L362` `nagłówek „T MINUS 14 DNI” w sc. 1–2 albo „T MINUS 15 DNI”` (pierwsza odpowiada wariantowi A; druga jest bliska wariantowi B, z ta roznica, ze AN1 podaje numer dnia; rejestr nie wybiera, G3). Wplyw: plan stanow mapy PSE (RD-K28), kostiumy (RD-K27), statysci i swiatlo dnia; bez wplywu na obraz sc. 1 w klipie. |
| Wariant A | A (PROPOZYCJA). Sc. 1-2 = T-14 (jak w beatach), zapisane tylko w dokumentacji, bez napisu w kadrze. Plusy: (1) zgodne z beatami i z poczatkiem Toru A (SC L12); (2) jeden dzien dla kostiumu, mapy i swiatla w sc. 1-3. Minusy: (1) potwierdzenie T-14 to nowy fakt osi czasu w SC (G3), jesli SC milczy; (2) sc. 3 ma napis T MINUS 14 DNI, a sc. 1-2 "zwykly dzien": czytelnik moze odczytac to jako dwa rozne dni. |
| Wariant B | B (PROPOZYCJA). Sc. 1-2 sa dniem wczesniejszym niz T-14 (dzien przed osia, bez numeru T w dokumentacji). Plusy: (1) napis T MINUS 14 DNI w sc. 3 pozostaje pierwszym znacznikiem osi (SC L259); (2) sc. 1-2 jako "zwykly dzien" sprzed osi (SC L63). Minusy: (1) nowy fakt osi czasu spoza SC (G3); (2) niezgodne z beatami (T-14 posrednio) i wymaga ich korekty. |
| Wariant C | C (PROPOZYCJA). Sc. 1-2 bez przypisanego dnia T (jak w SC): stan mapy, statysci i swiatlo wg ogolnego "zwyklego dnia", plan stanow tylko od sc. 3. Plusy: (1) zero nowych faktow i zgodne z SC; (2) brak zmian w beatach poza usunieciem dopisku T-14 z dokumentow. Minusy: (1) brak punktu odniesienia dla planow stanow mapy (RD-K28) i kostiumow (RD-K27) w sc. 1-2; (2) przy zmianie osi T (RD-K23) sc. 1-2 pozostaja bez dnia. |
| Wplyw na pakiet i klipy | PK-A03 (kostiumy sc. 1), PK-A05 i PK-A06 (swiatlo dnia, mapa), PK-B01 karta Sceny 1 (pole "dzien T"), PK-B05; klipy: Scena 1 i sc. 2 (dzien w opisie scenografii, bez napisu w kadrze) |
| Blokuje / zalezy od | zalezy od: RD-K23; blokuje: RD-K27, RD-K28, PK-B01 (dzien sceny 1) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 15 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K31 — Czy mieszkanie Very i Marka w P2 (ok. 11 lat po przyjezdzie) i w P3 (ok. 25 lat po przyjezdzie) to jedno ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 L-02 (decyzja [KANON, lekki]); SC L428, L495, L612, L634 |
| Pytanie | Czy mieszkanie Very i Marka w P2 (ok. 11 lat po przyjezdzie) i w P3 (ok. 25 lat po przyjezdzie) to jedno mieszkanie pokazane w dwoch epokach, czy dwa rozne mieszkania? |
| Kontekst (cytaty) | P2: `SC L428` `INT. LABORATORIUM UW / MIESZKANIE -- PRZESZŁOŚĆ` i `SC L431` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."`; w bloku `SC L495` `Cięcie. Mieszkanie. Inny dzień.`, `SC L497` `Mała kuchnia. Vera przy kuchence, Marek czyta przy stole.`, `SC L498` `Przy ścianie -- krzesełko dziecięce.`. P3: `SC L612` `INT. KORYTARZ WYDZIAŁU / GABINET / MIESZKANIE -- PRZESZŁOŚĆ` i `SC L615` `Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."`; w bloku `SC L634` `Cięcie. Mieszkanie. Wieczór.`, `SC L636` `Vera siedzi przy stole. Aga (19 lat) właśnie wróciła --`, `SC L637` `odrzuca plecak przy drzwiach, otwiera lodówkę.` oraz kuchnia: `SC L672` `Vera i Marek w kuchni. Aga śpi. Cisza między nimi`. SC nie mowi, czy to to samo mieszkanie w obu epokach (BRAK DANYCH w SC; sprawdzono haslo mieszkanie). ANALIZA-003 wymienia te lokacje jako wymagajace decyzji: `AN3 L701` `mieszkanie Very i Marka (kuchnia — P2 i P3, gabinet przy pakowaniu)` oraz `AN3 L703` `dla mieszkania Very/Marka w dwóch epokach i dla pokoju/mieszkania Karoliny` ([KANON, lekki]); czesc o pokoju i mieszkaniu Karoliny obejmuje RD-K21. Mieszkanie Very w Oslo (sc. 8) to inna lokacja i nie dotyczy tej pozycji. |
| Wariant A | A (PROPOZYCJA). To samo mieszkanie w P2 i P3: jedna karta lokacji z dwoma stanami epoki (stale elementy ukladu kuchni i stolu, zmienne elementy wg tekstu SC: P2 krzeselko dzieciece SC L498, P3 plecak przy drzwiach i lodowka SC L637). Plusy: (1) jedna referencja ukladu wnetrza utrzymuje tlo miedzy klipami obu blokow (AN3 L-02: obrazy referencyjne i klatka startowa przenosza tlo miedzy klipami; tryby klatek i referencji nie lacza sie w jednym zadaniu, G-M5); (2) widz moze czytac wnetrze jako ten sam dom rodziny po ok. 14 latach (napisy SC L431 i SC L615). Minusy: (1) dwa stany wnetrza do opisania (co zmienilo sie po latach) to nowe fakty wizualne spoza SC, do zatwierdzenia przez wlasciciela (G3); (2) jeden uklad wnetrza musi pasowac do obu epok i do wszystkich ujec, wiec rosnie ryzyko niespojnosci tla (AN3 L-02: bez stalych elementow lokacja "dryfuje", rzad 4). |
| Wariant B | B (PROPOZYCJA). Dwa rozne mieszkania: P2 i P3 jako osobne lokacje bez wspolnych stalych elementow. Plusy: (1) kazda epoka ma wnetrze opisane niezaleznie, bez ograniczen stalymi elementami (napisy SC L431 i SC L615 dziela bloki o ok. 14 lat); (2) brak ryzyka widocznej niespojnosci ukladu miedzy epokami. Minusy: (1) widz moze odczytac zmiane mieszkania jako zdarzenie fabularne (np. przeprowadzke), ktorego SC nie podaje (G3); (2) dwie karty lokacji i dwa zestawy referencji zamiast jednego (PK-A05, PK-B06). |
| Wariant C | C (PROPOZYCJA). Wlasciciel okresla, ktore stale elementy sa wspolne w obu epokach i co zmienia sie po latach; reszta wg epoki. Plusy: (1) pelna kontrola kanonu w zakresie, ktory ANALIZA-003 oznacza jako [KANON, lekki]; (2) kazdy element wnetrza ma zrodlo w decyzji wlasciciela, a nie w domyslie pakietu. Minusy: (1) czeka na dostarczenie opisu przez wlasciciela; (2) kazdy dodany element to nowy fakt wizualny spoza SC (G3), wymaga zatwierdzenia. |
| Wplyw na pakiet i klipy | PK-A05 biblia lokacji (karta: mieszkanie Very i Marka, jeden lub dwa stany), PK-A06 rekwizyty i ciaglosc (krzeselko dzieciece w P2, stol i lodowka w P3), PK-A02 przewodnik wizualny (wnetrza P2 i P3); klipy: P2 i P3 (poza Scena 1); Scena 1 bez wplywu |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K21 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 35 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K32 — Czy nazwisko Michala w materialach ma byc zgodne z SC (Zawadzki), czy zmiana nazwiska jest zamierzona (N02: ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 Q31, R-10 |
| Pytanie | Czy nazwisko Michala w materialach ma byc zgodne z SC (Zawadzki), czy zmiana nazwiska jest zamierzona (N02: Wisniewski)? |
| Kontekst (cytaty) | `SC L36` `Michał Zawadzki` (SC, rzad 1); `N02 L34` `MICHAŁ WIŚNIEWSKI` (N02, rzad 4); `SC L44` `Tomek Wiśniewski` (inna postac). AN3 R-10: `AN3 L282` `Nazwisko nie pada w dialogu`. ROZBIEZNOSC ZRODEL: SC L36 vs N02 L34 (sek. 7, RZ-27). |
| Wariant A | A (PROPOZYCJA). Obowiazuje SC: Michal Zawadzki; materialy produkcyjne (N02) do poprawy osobnym tematem po decyzjach (G6). Plusy: (1) zgodne z SC (rzad 1), bez zmiany kanonu; (2) nazwisko nie powtarza nazwiska Tomka (SC L44). Minusy: (1) wymaga korekty materialow rzedu 4 (osobny temat); (2) jesli zmiana nazwiska byla zamierzona, zostanie odrzucona bez pytania. |
| Wariant B | B (PROPOZYCJA). Zmiana nazwiska Michala na Wisniewski (zmiana SC osobnym tematem po backupie, G1 i G4). Plusy: (1) zgodne z N02 i materialami opartymi na N02; (2) jedno nazwisko w materialach produkcyjnych. Minusy: (1) zmienia kanon scenariusza (SC L36; G2, G3) wylacznie na decyzje wlasciciela; (2) nazwisko pokrywa sie z nazwiskiem Tomka (SC L44). |
| Wariant C | C (PROPOZYCJA). Nazwisko Michala nie jest uzywane w tekstach ekranowych, napisach koncowych ani w nazwach zestawow referencji E01 (zestawy nazywane imieniem). Plusy: (1) unika konfliktu bez zmiany SC; (2) minimalna praca w pakiecie. Minusy: (1) nazwisko moze byc potrzebne w napisach koncowych (AN3 R-10); (2) nie usuwa sprzecznosci w materialach rzedu 4. |
| Wplyw na pakiet i klipy | PK-A03 biblia postaci (arkusz Michala), PK-B06 paczka referencji (nazwy zestawow), PK-D01 plan montazu (napisy koncowe); klipy: brak (nazwisko nie pada w dialogu) |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: arkusz Michala (PK-A03) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 36 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

---

## 4. Karty decyzji produktowych [PRODUKT]

Pozycje RD-P21, RD-P22, RD-P23 (kadry uzupelniajace spoza scenariusza: czy, ile, kto zatwierdza) maja karty w sek. 6, razem z lista kadrow bez postaci i przejsc. Granice modelu uzyte w kartach: sek. 5. Zadna karta nie wskazuje narzedzia ani wariantu jako lepszego (ECHO-027); podane koszty i parametry to dane zatwierdzonych badan (z oznaczeniem pewnosci), a nie rekomendacje.

#### RD-P01 — Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN1 D-09, E01-30, sek. d4; AN3 Q11, R-14, R-15; PL D1 (czesc E01); ADR sek. E01; uwaga: AN1 klasyfikuje D-09 jako decyzje kanoniczna, tu produktowa, bo dotyczy czasu i kosztu |
| Pytanie | Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim? |
| Kontekst (cytaty) | `SC L3` `Format: ok. 60 minut` ; suma etykiet CZAS scenariusza to 60,5 min (AN1 sek. d, policzone od zera); rozpiska: `ARS L1554` `52 min 15s` (blad rachunkowy, AN3 R-14); handoff: `HO L42` `- **E01 — ADAM** (~65 min)`; log decyzji rewizyjnych: `ADR L44` `- Metraż realny ~52 min + czołówka (62 s); patrz plik ZERO_czolowka.md.`. ECHO-044 pkt 3 (odczyt Orkiestratora): `DEC L50` `brakujacego czasu nie wypelniam wymyslona trescia`. Scena 1: `SC L62` `SCENA 1  [CZAS: ok. 3,5 min]` vs plan 75 s w PROD-002 (`P2 L162` `CZAS: ok. 3,5 min`). ROZBIEZNOSC ZRODEL: SC L3 (60 min) vs ARS L1554 (52 min 15 s) vs HO L42 (~65 min); AN3 R-14: suma 52:15 jest bledem rachunkowym, wiec wniosek "odcinek krotszy o 7-8 min" nie ma podstawy. |
| Wariant A | A (PROPOZYCJA). Cel 60 min (SC L3) z redystrybucja metrazu wg AN1 d4. Plusy: (1) zgodne z SC i z suma etykiet CZAS (60,5 min); (2) miesci sc. 15 i ewentualne dodatki z RD-K07 i RD-K19. Minusy: (1) wymaga redystrybucji czasu scen (AN1 d4); (2) koszt generacji rosnie liniowo z sekundami (P2 sek. 7 poz. 5: cena za sekunde, NIEPOTWIERDZONE co do pakietu). |
| Wariant B | B (PROPOZYCJA). Cel ok. 65 min (HO). Plusy: (1) zostawia miejsce na dodatkowe ujecia (kadry uzupelniajace, RD-P21); (2) zgodne z HO (rzad 2). Minusy: (1) wyzszy koszt i wiecej klipow do kontroli jakosci (PK-C02); (2) HO zawiera bledy, a 65 min nie wynika z tekstu SC. |
| Wariant C | C (PROPOZYCJA). Cel ok. 52-55 min (ADR, ARS) z czolowka 62 s. Plusy: (1) nizszy koszt generacji; (2) zgodne z ADR (log decyzji rewizyjnych). Minusy: (1) podstawa liczbowa (ARS 52:15) to blad rachunkowy (AN3 R-14); (2) wymaga skrocenia scen lub wyciecia (zmiana tresci, G2, G3). |
| Wplyw na pakiet i klipy | PK-A01 biblia serialu (format), PK-C03 budzet (liczba sekund), PK-C01 tracker, PK-D01 plan montazu, PK-E02 plan testow; klipy: liczba i dlugosc klipow calego odcinka; Scena 1 (RD-P02) |
| Blokuje / zalezy od | zalezy od: RD-K03, RD-K04; blokuje: RD-K23, RD-P21, RD-P06, RD-K18, RD-P02, RD-K05, RD-P22, RD-P25, budzet |
| Rozstrzygniecie | wariant A tej karty (cel 60 min, SC L3), z czolowka i ze Scena 15 w odcinku. Litera "a" w cytacie wlasciciela jest litera jego listy pytan (pyt. 9), nie litera wariantu tej karty. Odczyt Orkiestratora w tym wpisie (do sprostowania przez wlasciciela): `DEC L64` `60 min to cel produkcyjny; faktyczny metraz wyniknie z plikow scen`. |
| Co zostaje otwarte | rozklad metrazu na sceny (redystrybucja wg AN1 d4) nie jest we wpisie okreslony i wynika z plikow scen; baza Sceny 1 i jej metraz: RD-P02 (OTWARTA); logika sc. 15: RD-K14 (czesciowo, OTWARTA); luki czasu wypelnia sie wg ECHO-061 (RD-P21, RD-P22, RD-P23) |
| Status | ROZSTRZYGNIETA (ECHO-058): `DEC L64` `Cytat: "9a"` `DEC L64` `E01 = 60 min z czolowka i Scena 15` |
| Kolejnosc rozstrzygania | - (podjeta, ECHO-058; karta zachowana jako zapis wariantow i kontekstu) |

#### RD-P02 — Ktora wersja Sceny 1 jest baza produkcji i jaki jest jej metraz (75 s z PROD-002, ok. 210 s z SC, 84 s z ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q3, R-34, R-40; PL D12, sek. 4A pkt 2; P2 P-1 i T1; przeglad-2026-11-27/decyzje_i_konsultacje.md sek. 11 pkt 12 |
| Pytanie | Ktora wersja Sceny 1 jest baza produkcji i jaki jest jej metraz (75 s z PROD-002, ok. 210 s z SC, 84 s z rozpiski)? |
| Kontekst (cytaty) | `SC L62` `SCENA 1  [CZAS: ok. 3,5 min]` vs plan K01-K08 = 75 s (`P2 L154` `SUMA`); w materialach: 7 klipow vs 12 klipow (AN3 R-40). PROD-002 dodaje kwestie "Moja mama." wg SC L93 i pelne kwestie Marty (P2 T5, T6). ROZBIEZNOSC ZRODEL: SC L62 (ok. 3,5 min) vs P2 sek. 4.1 (75 s); PROD-002 wskazuje to jawnie (T1) i pyta wlasciciela (P-1). |
| Wariant A | A (PROPOZYCJA). Baza = PROD-002 (K01-K08, 75 s; dialog i zdarzenia SC bez dodatkowego montazu miejskiego). Plusy: (1) gotowy plik z osia czasu w ms, zweryfikowany przez AutoBot (P2); (2) brak dopisanych tresci. Minusy: (1) 75 s to ok. 36% czasu z etykiety SC L62 (3,5 min); (2) SC L62 pozostaje niespelnione. |
| Wariant B | B (PROPOZYCJA). Rozszerzenie do ok. 210 s klipami miejskimi wylacznie z elementow SC L68-L70 (P2 sek. 7 poz. 12). Plusy: (1) zgodne z etykieta SC L62; (2) kadry miejskie bez postaci buduja realny wyglad (ECHO-041). Minusy: (1) 6 dodatkowych klipow = wyzszy koszt (P2 sek. 7 poz. 12); (2) kadry spoza dialogu to PROPOZYCJA REZYSERSKA (G3). |
| Wariant C | C (PROPOZYCJA). Dociagniecie do 84 s wg rozpiski (dluzsze ujecia U2 i U6 rozpiski ARS bez nowych kwestii). Plusy: (1) zgodne z rozpiska ARS (rzad 4); (2) male wydluzenie, bez nowych klipow. Minusy: (1) rozpiska opiera sie na starszej wersji scenariusza (AN3 R-20); (2) ujecie U2 rozpiski ARS nie ma w SC kwestii, wiec wydluzenie to martwa cisza lub dopisek (P2 T2). |
| Wplyw na pakiet i klipy | PK-B01 karta Sceny 1, PK-B03 dialogi, PK-B04 sygnaly, PK-B05 ciaglosc, PK-B06 referencje, PK-B07 kadry uzupelniajace, PROD-002 (os czasu), PROD-003 (wersja tekstowa); klipy: K01-K08 i ewentualne klipy miejskie |
| Blokuje / zalezy od | zalezy od: ECHO-058 (RD-P01 rozstrzygnieta), ECHO-061 (RD-P21 rozstrzygnieta); blokuje: RD-P25, PK-B07 |
| Status | OTWARTA (brak wpisu ECHO o bazie i metrazu Sceny 1; plik Sceny 1: `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md`) |
| Kolejnosc rozstrzygania | 20 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P03 — Czy regula audio to "dwie warstwy" (w klipie dialog, ambient i efekty bez muzyki, muzyka w montazu) i czy ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q4, R-21, R-22, R-24, R-43, R-57, L-11; P2 sek. 7 poz. 13 (pytanie P-8 o muzyke Sceny 1, w tym wariant "brak muzyki w calej scenie", jest osobna pozycja RD-P26); PL D14 (czesc); ECHO-008 |
| Pytanie | Czy regula audio to "dwie warstwy" (w klipie dialog, ambient i efekty bez muzyki, muzyka w montazu) i czy dopuszczamy muzyke diegetyczna (kawiarnia, jingle TV) w klipie? |
| Kontekst (cytaty) | `UAF L50` `birds). NO music, NO score.` vs `SC L65` `Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.` i `U04 L18` `ciepła, ambientowa, miejska` oraz `SC L1160` `Muzyka: narasta od zera. Smyczki, cisza, smyczki.`. Wlasciciel (ECHO-008): `DEC L14` `ostateczna regula audio zostaje do decyzji wlasciciela`. Seedance 2.5: muzyke wylacza sie promptem (`R2S L27` `no BGM`), z zastrzezeniem dostawcy (`R2S L27` `dostawca opisuje przypadki, gdy zakaz BGM nie dziala w pelni`); osobnego parametru wylaczenia samej muzyki brak (`R3S L64` `Brak osobnego parametru wylaczenia samej muzyki`); calego audio (mowa, efekty, muzyka) dotyczy parametr `generate_audio`. ROZBIEZNOSC ZRODEL: UAF L50 (bez muzyki) vs SC L65 i SC L1160 (muzyka w scenariuszu). |
| Wariant A | A (PROPOZYCJA). Dwie warstwy: klip bez muzyki (zakaz "no BGM" w kazdym prompcie), cala muzyka (takze diegetyczna) dochodzi w montazu wg jednej mapy. Plusy: (1) pogodzi UAF L50 z SC L65 i SC L1160; (2) zakaz muzyki w prompcie jest opisany przez dostawce (R2S L27), a ewentualny slad muzyki mozna usunac w montazu (ocena PROPOZYCJA). Minusy: (1) wymaga zapisu jednej mapy muzycznej (RD-P06, PK-D03); (2) mapa muzyczna wymaga licencji (RD-P19). |
| Wariant B | B (PROPOZYCJA). Dwie warstwy, ale muzyka diegetyczna (kawiarnia, jingle TV) dopuszczona w klipie. Plusy: (1) realizm ambientu miejskiego (U04 L18: "moze byc diegetic"); (2) mniej pracy w montazu. Minusy: (1) zakaz BGM nie zawsze dziala (R2S L27), wiec rowniez granica muzyki diegetycznej jest niepewna (BRAK DANYCH); (2) utrudnia kontrole klipu (PK-C02: jakakolwiek melodia = odrzucenie wg PROD-002 sek. 6 krok 6). |
| Wariant C | C (PROPOZYCJA). Muzyka z klipu dopuszczona tam, gdzie SC ja podaje (sc. 1 i 14), bez zakazu w prompcie. Plusy: (1) najblizej tekstu SC L65 i L1160; (2) zero pracy w montazu dla muzyki. Minusy: (1) model nie gwarantuje stylu ani synchronizacji z ciecieniem (BRAK DANYCH); (2) lamie zasade "bez muzyki w klipach" z handoffu (DEC L14). |
| Wplyw na pakiet i klipy | PK-A07 biblia dzwieku, PK-A08 przewodnik promptow (zdanie "no BGM"), PK-B04 sygnaly, PK-D03 muzyka/grade/eksport, PK-C02 kontrola jakosci; klipy: wszystkie (zdanie w prompcie); Scena 1: zastosowanie reguly w RD-P26 |
| Blokuje / zalezy od | zalezy od: ECHO-008 (regula audio u wlasciciela); blokuje: RD-P06, RD-P19, RD-P26 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 10 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P04 — Jaka strategia dialogow przy polskim glosie powstajacym poza modelem (ECHO-048): ruch ust w klipie wg ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q5, L-05; PL D3; P2 P-2; ECHO-008, ECHO-036 pkt 4, ECHO-047, ECHO-048 |
| Pytanie | Jaka strategia dialogow przy polskim glosie powstajacym poza modelem (ECHO-048): ruch ust w klipie wg angielskiej kwestii z promptu i dopasowanie w montazu, klipy bez ruchu ust w mowie (glos PL jako off), czy proba polskiej mowy wprost w Seedance 2.5? |
| Kontekst (cytaty) | ECHO-036 pkt 4: `DEC L42` `wersja angielska do promptow jako PROPOZYCJA (G2), polski glos w montazu`; ECHO-008: polski "bardzo wazny" (`DEC L14` `jezyk polski jest bardzo wazny`); ECHO-048: zakres mowy i dzwieku nie jest decyzja (`DEC L54` `NIE jest decyzja: czeka na odpowiedz o temacie badawczym`). Pytanie AN3 Q5 (zrodlo rzedu 4) zaklada polski glos powstajacy poza modelem (`AN3 L860` `Przy polskim głosie powstającym poza modelem (ECHO-048)`). Seedance 2.5: angielski jest na liscie 11 jezykow mowy, polski nie (`R2S L24` `nie ma go na liscie 11 jezykow`; BRAK DANYCH, `R2S L42` `zaden dokument rzedu 1 nie wymienia polskiego`); lip-sync opisany przez dostawce (`R2S L46` `word-level lip synchronization`); wplyw polskiej probki glosu na mowe: BRAK DANYCH. |
| Wariant A | A (PROPOZYCJA). Ruch ust wg kwestii EN z promptu (lip-sync w klipie), polski glos wstawiony w montazu w oknach kwestii (tempo wg RD-P09). Plusy: (1) angielski jest na oficjalnej liscie jezykow, a lip-sync opisal dostawca (R2S L46); (2) glos polski zgodny z ECHO-008 i ECHO-036 pkt 4. Minusy: (1) ruch ust jest angielski, nie polski (rozjazd wzgledem polskiego glosu; PROD-002 sek. 6 krok 11, plan historyczny); (2) przy tempie 2,5 sl/s czesc kwestii moze nie miescic sie w oknie klipu (RD-P09). |
| Wariant B | B (PROPOZYCJA). Klipy bez widocznego ruchu ust w mowie (postac odwrocona, mowa jako off lub przez telefon), glos PL jako off wstawiony w montazu. Plusy: (1) brak rozjazdu ust i glosu; (2) nie wymaga polskiego lip-sync (polski: BRAK DANYCH). Minusy: (1) zmienia rezyserie ujec dialogowych wzgledem scenariusza (G2 chroni tekst kwestii, nie ujecia; zmiana ujec to PROPOZYCJA REZYSERSKA do zatwierdzenia); (2) wymaga ujec zastepczych dla kwestii, ktore SC pokazuje z postacia w kadrze. |
| Wariant C | C (PROPOZYCJA). Proba polskiej mowy wprost w Seedance 2.5 (kwestie kanonu PL w prompcie), wybor po tescie; zapas: wariant A lub B. Plusy: (1) moze dac polski lip-sync bez dubbingu; (2) test na wlasnym klipie zamyka BRAK DANYCH o polskim. Minusy: (1) polski nie jest na liscie 11 jezykow (R2S L24); jakosc i akcent: BRAK DANYCH; (2) koszt testu (RD-P10, RD-P20) i niezgodnosc z zalozeniem polskiego glosu poza modelem (AN3 L860). |
| Wplyw na pakiet i klipy | PK-A04 arkusze glosow, PK-A08, PK-B03 arkusz dialogow (kolumny PL i EN), PK-D02 plan polskiego glosu, PK-E02 plan testow; klipy: wszystkie z dialogiem; Scena 1: PROD-002 P-2 (plan historyczny) |
| Blokuje / zalezy od | zalezy od: RD-P20, RD-K10; blokuje: RD-P17, PK-D02, PK-B03 |
| Decyzje ECHO dotykajace pozycji | DECYZJE ECHO DOTYKAJA POZYCJI, NIE ROZSTRZYGAJAC JEJ: zalozenie wlasciciela o zrodle polskiego glosu (ECHO-062, `DEC L68` `Cidens może się połączyć z Eleven Labs i tak będziemy to generować`); odczyt Orkiestratora: `DEC L68` `pliki scen zakladaja generowanie polskiego glosu przez ElevenLabs podlaczone do Seedance (zalozenie wlasciciela)`; szczegoly techniczne (format audio, znaczniki czasu, lip-sync): `DEC L68` `NIEPOTW. do sprawdzenia w tescie zerowym`; sciezka polaczenia z Seedance (ECHO-066): `DEC L72` `wybor sciezki pozostaje Twoj`. Wybor strategii dialogow (warianty A, B, C karty) zostaje OTWARTY |
| Status | OTWARTA (kontekst: ECHO-062, ECHO-066; pytanie karty nierozstrzygniete) |
| Kolejnosc rozstrzygania | 21 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P05 — Czy w jednym klipie Seedance 2.5 moze mowic kilka osob kolejno (jedna naraz), czy zostaje zasada "jedna osoba ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q7, R-35; P2 sek. 7 poz. 11; ECHO-048 |
| Pytanie | Czy w jednym klipie Seedance 2.5 moze mowic kilka osob kolejno (jedna naraz), czy zostaje zasada "jedna osoba na klip"? |
| Kontekst (cytaty) | `UIF L11` `w jednym klipie mówi tylko jedna osoba` (Flow); Seedance 2.5: mowcow w klipie co najmniej 2 (`R2S L26` `co najmniej 2 (przyklady z dwoma mowcami; limitu nie podano)`), limit liczbowy BRAK DANYCH. PROD-002 (plan historyczny pod Kling) przyjmuje kilku mowcow w K04 i K05 (P2 T10). Klip Seedance 2.5 trwa 4-30 s (`R3S L66` `2.5: 4-30 s lub`). |
| Wariant A | A (PROPOZYCJA). Kilku mowcow kolejno w jednym klipie (jak w planie PROD-002 K04 i K05), zawsze jeden naraz. Plusy: (1) mniej klipow i mniej ciec; (2) zgodne z przykladami dwoch mowcow w dokumentacji (R2S L26). Minusy: (1) bledy ust i nakladania mowcow nie sa opisane liczbowo (BRAK DANYCH); (2) dluzsze klipy = wiecej ryzyka dryfu postaci (BRAK DANYCH w badaniach zatwierdzonych). |
| Wariant B | B (PROPOZYCJA). Jedna kwestia = jeden klip (minimum klipu 4 s, R3S L66), jak w beatach Flow (P2 sek. 7 poz. 11). Plusy: (1) najmniejsze ryzyko pomylki mowcy; (2) latwiejsza kontrola QA. Minusy: (1) wiecej klipow i wiecej zlaczen (RD-P16); krotkie kwestie dostaja klip nie krotszy niz 4 s; (2) wyzszy koszt (liczba klipow i limit 3 zadan rownoleglych na koncie indywidualnym, R1S L59). |
| Wariant C | C (PROPOZYCJA). Decyzja po tescie zerowym mierzacym blad przy kilku mowcach (P2 sek. 7 poz. 4). Plusy: (1) opiera wybor na pomiarze, nie na zalozeniu; (2) zgodne z uczciwymi granicami modelu (BRAK DANYCH o limicie mowcow). Minusy: (1) czas i koszt testu (RD-P20); (2) opoznia plan klipow PK-B05. |
| Wplyw na pakiet i klipy | PK-A08, PK-B03, PK-B05 ciaglosc, PK-C02 kontrola jakosci; klipy: K04, K05 (Scena 1), sc. 11, 14 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-P20; blokuje: plan klipow dialogowych |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 37 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P06 — Jaki rytm i czas ma montaz Zero Day (3-4 s, 5 s czy ok. 7 s na ujecie) i jak konczy sie muzyka sc. 14?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q12, R-24, R-25; AN1 N-03 |
| Pytanie | Jaki rytm i czas ma montaz Zero Day (3-4 s, 5 s czy ok. 7 s na ujecie) i jak konczy sie muzyka sc. 14? |
| Kontekst (cytaty) | `SC L1157` `SCENA 14 -- ZERO DAY  [CZAS: ok. 4 min]` ; rytm: `U03 L106` `Każde ujęcie trwa dokładnie tyle samo — 3–4 sekundy` ; `U03 L113` `Każdy kadr trwa 5 sekund` ; `N08 L105` `Ok. 5 sekund` ; rozpiska: `ARS L1507` `**CZAS SCENY 14 (ZERO DAY): 104s**` oraz `ARS L1511` `**PRZYJĘTY CZAS SCENY 14: 240s = 4 min 00s**`; muzyka: `SC L1160` `Muzyka: narasta od zera. Smyczki, cisza, smyczki.` ; `U03 L113` `Muzyka wygasa po pierwszym` vs `U04 L54` `4–5 sekund zanim czarny ekran`. Klip Seedance 2.5 ma minimum 4 s (`R3S L66` `2.5: 4-30 s lub`), wiec ujecia krotsze niz 4 s sa ciete z dluzszych klipow. |
| Wariant A | A (PROPOZYCJA). Ujecia 3-4 s, muzyka wygasa, koniec w ciszy (U03). Plusy: (1) rytm mechaniczny zgodny z U03 L106; (2) zgodne z kierunkiem rozpiski (ok. 104 s). Minusy: (1) ujecia krotsze niz minimum klipu Seedance 2.5 (4 s, R3S L66) trzeba ciac w montazu; (2) sprzeczne z etykieta SC L1157 (ok. 4 min), jesli nie zostanie dodany material. |
| Wariant B | B (PROPOZYCJA). Ujecia ok. 5 s, motyw glowny 4-5 s przed czernia (U04 L54). Plusy: (1) zgodne z N08 L105 i U03 L113; (2) etykieta SC (ok. 4 min) blizej spelnienia. Minusy: (1) motyw glowny w E01 to nowy element dzwiekowy (RD-P03); (2) wymaga licencji muzyki (RD-P19). |
| Wariant C | C (PROPOZYCJA). Ujecia ok. 7 s (beaty), ostatni smyczek urwany (beaty). Plusy: (1) ujecia zgodne z beatami 7 s i klipem >= 4 s; (2) dluzszy oddech sceny. Minusy: (1) suma ok. 112 s (16 beatow po ok. 7 s, AN3 R-25) nie zgadza sie z etykieta 4 min; (2) zalezy od RD-P03 (muzyka w klipie). |
| Wplyw na pakiet i klipy | PK-D01 plan montazu, PK-D03 muzyka/grade/eksport, PK-A09 (przejscia 14-15), PK-A07; klipy: sc. 14 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: ECHO-058 (RD-P01 rozstrzygnieta), RD-K19, RD-P03; blokuje: RD-P07, RD-P19 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 16 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P07 — Jaki typ i czas maja oba czarne ekrany sc. 14 (ciecie czy fade; ile ms)?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q13, R-27, L-08; AN1 N-03 |
| Pytanie | Jaki typ i czas maja oba czarne ekrany sc. 14 (ciecie czy fade; ile ms)? |
| Kontekst (cytaty) | `U06 L168` `Nie fade out. Nie dissolve. Natychmiastowe cięcie w czerń.` ; `U06 L169` `Cisza po cięciu: minimum 3 sekundy przed napisami.` ; `ARS L1499` `**Typ:** Fade do czerni` ; w SC `SC L1211` `Czarny ekran.` ; `SC L1224` `Czarny ekran.` ; `SC L1260` `Czarny ekran.`. ROZBIEZNOSC ZRODEL: U06 L168 (natychmiastowe ciecie w czern) vs ARS L1499 (fade do czerni); trzeci czarny ekran konczy sc. 15 (SC L1260). |
| Wariant A | A (PROPOZYCJA). Ciecie w czern (bez fade), cisza min. 3 s po ciecie (U06). Plusy: (1) spojne z U06 i zasada "twardych ciec" (N01 L28); (2) ms jednoznaczne w osi czasu. Minusy: (1) wymaga decyzji, czy srodkowy czarny ekran SC L1211 zostaje (RD-K19); (2) cisza 3 s jest PROPOZYCJA z dokumentu rzedu 4. |
| Wariant B | B (PROPOZYCJA). Fade do czerni (ARS), czas w ms do ustalenia. Plusy: (1) zgodne z ARS L1499; (2) lagodniejsze zamkniecie miedzy sc. 14 i 15. Minusy: (1) sprzeczne z U06 L168 ("Nie fade out"); (2) czas fade (ms) BRAK DANYCH, wymaga ustalenia. |
| Wariant C | C (PROPOZYCJA). Czern tylko na koncu odcinka (srodkowy usuniety, AN1 N-03 wariant 1), typ jak w A lub B. Plusy: (1) usuwa falszywe zakonczenie w montazu (AN1); (2) prostszy montaz. Minusy: (1) zmienia SC L1211 (G2, G3); (2) zalezy od RD-K19. |
| Wplyw na pakiet i klipy | PK-A09 katalog przejsc (HARD CUT TO BLACK), PK-D01, PK-A07 (cisza po czerni); klipy: czern to montaz, nie klip (brak klipu generowanego) |
| Blokuje / zalezy od | zalezy od: RD-K19, RD-P06; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 38 (poziom zaleznosci 4; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P08 — Gdzie realizujemy napisy T i P1-P4, paski TV, SMS-y i ekrany: w montazu czy w obrazie, i po polsku?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q14, R-45, R-67, L-10; P2 sek. 6 krok 12, sek. 7 poz. 15 (pytanie P-7 o napis ZERO jest osobna pozycja RD-P25); AN1 E01-27 |
| Pytanie | Gdzie realizujemy napisy T i P1-P4, paski TV, SMS-y i ekrany: w montazu czy w obrazie, i po polsku? |
| Kontekst (cytaty) | napisy SC: `SC L186` `Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."` [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] ; `SC L289` `Napis: T MINUS 14 DNI` ; paski: `SC L364` `Pasek na dole: "WHO -- POSIEDZENIE KRYZYSOWE."` ; SMS: `SC L417` `"Aga, jutro możesz pogadać? Przepraszam, że znowu` ; `SC L853` `Wiadomość od Michała, godzina 09:47:` ; ekran: `SC L1188` `Miga ekran: "ARES IV -- SIGNAL INTERRUPTED."`. Seedance 2.5 obsluguje zakaz napisow w prompcie (`R2S L48` `no subtitles`); czytelnosc tekstu w obrazie Seedance 2.5: BRAK DANYCH w badaniach (AN3 L-10). Napis "ZERO" w Scenie 1 (P2 T9, P-7) nie ma go w scenariuszu i ma wlasne warianty: RD-P25 (ta pozycja dotyczy napisow T, P1-P4, paskow, SMS-ow i ekranow). Powiazana pozycja AN3 R-67 (format wstawek medialnych): `U03 L88` `16:9 → kadr telewizyjny z paskiem` vs `N08 L48` `16:9 z paskiem dolnym`, decyzja [PRODUKT] "klip + grafika w montazu" rozstrzyga sie razem z ta pozycja, bo dotyczy podzialu na to, co jest w klipie, a co w montazu. |
| Wariant A | A (PROPOZYCJA). Wszystkie napisy i teksty w montazu (po polsku), klip bez tekstu ("no subtitles, no on-screen text"). Plusy: (1) pelna kontrola kroju i polskich znakow; (2) zgodne z zasada UAF (brak tekstu w wideo). Minusy: (1) wiecej pracy w montazu (PK-D01); (2) teksty w scenografii (krzywa "Adam", tablica) wymagaja osobnego ujecia. |
| Wariant B | B (PROPOZYCJA). Teksty w scenografii generowane w kadrze (np. krzywa "Adam", wydruki), reszta (napisy T i P, paski, SMS-y) w montazu. Plusy: (1) zachowuje naturalny wyglad rekwizytow; (2) mniej nakladek w montazu. Minusy: (1) czytelnosc tekstu w obrazie BRAK DANYCH, wymaga testu; (2) ryzyko znieksztalconych liter (P2 sek. 7 poz. 15). |
| Wariant C | C (PROPOZYCJA). Wszystko w obrazie (model generuje napisy i paski). Plusy: (1) brak pracy w montazu; (2) jeden etap. Minusy: (1) model moze dodac niechciane napisy i znieksztalcic polskie znaki (BRAK DANYCH); (2) sprzeczne z zasada "no on-screen text" (UAF, P2 Z8). |
| Wplyw na pakiet i klipy | PK-A02 przewodnik wizualny (typografia), PK-A06 (lista tekstow), PK-D01, PK-A08 (zdanie w prompcie); klipy: wstawki, sc. 3, 8, P1-P4, 14; Scena 1: insert ekranu telefonu (P2 sek. 7 poz. 15); napis "ZERO" osobno w RD-P25 |
| Blokuje / zalezy od | zalezy od: RD-K12, RD-K15; blokuje: RD-K09, RD-K13, RD-P25, RD-P29; powiazana z: RD-K29 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 11 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P09 — Jaka tolerancje czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL i EN przyjmujemy do osi?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q18, L-09, R-18; P2 P-10, sek. 4.0 i sek. 6 |
| Pytanie | Jaka tolerancje czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL i EN przyjmujemy do osi? |
| Kontekst (cytaty) | tolerancja w PROD-002: `P2 L934` `+/- 2 klatki` (P-10: `P2 L1008` `+/- 2 klatki`); tempo: `P2 L138` `Tempo mowy: 2,8`; rozpiska: `ARS L5` `Tempo dialogu: ~2,5–3 słowa/sekundę (polski, naturalny)`. Zastrzezenie: precyzja do milisekundy to plan i kryterium kontroli, nie gwarancja modelu (ECHO-036 pkt 3, ECHO-046 pkt 3); w badaniach zatwierdzonych nie opisano parametru czasu zdarzenia (BRAK DANYCH); `seed` istnieje, ale daje tylko podobny wynik (`R3S L68` `ten sam seed daje`). Klatka przy 24 fps (`R1S L27` `Frame rate = 24 fps`) trwa 41,667 ms (1000 ms / 24); fps pliku wyjsciowego do potwierdzenia pomiarem (RD-P14). |
| Wariant A | A (PROPOZYCJA). +/- 2 klatki (+/- 83,3 ms przy 24 fps) dla startu kwestii, tempo 2,8 sl/s. Plusy: (1) zgodne z kryterium PROD-002 sek. 6 (plan historyczny); (2) wymagajace, jednoznaczne kryterium kontrolne. Minusy: (1) seed nie gwarantuje identycznego wyniku (R3S L68), wiec wiecej powtorek klipu i kosztu; (2) 24 fps pochodzi z deklaracji dostawcy (R1S L27), nie z pomiaru pliku. |
| Wariant B | B (PROPOZYCJA). +/- 6 klatek (+/- 250 ms). Plusy: (1) mniej odrzuconych klipow; (2) wystarcza do montazu z napisami. Minusy: (1) widoczny rozjazd w scenach z szybkim dialogiem (ocena PROPOZYCJA); (2) luzniejsze od zapisu ECHO-036 ("co do milisekundy") ze wzgledu na brak gwarancji. |
| Wariant C | C (PROPOZYCJA). Inna wartosc lub tempo podane przez wlasciciela (po tescie zerowym K05). Plusy: (1) oparte na pomiarze; (2) moze rozroznic dialog (ciasna) i ambient (luzna) tolerancje. Minusy: (1) wymaga testu zerowego przed zatwierdzeniem (RD-P20); (2) opoznia kryteria PK-C02. |
| Wplyw na pakiet i klipy | PK-C02 kontrola jakosci (kryteria), PK-B03, PK-B04, PK-A08; klipy: wszystkie; Scena 1: sek. 6 PROD-002 |
| Blokuje / zalezy od | zalezy od: RD-P20, RD-P14; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 39 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P10 — Wariant i rozdzielczosc: Seedance 2.5 (4-30 s, do 4k, klatka koncowa, do 30 obrazow referencyjnych) czy ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q19, R-29, R-33, L-04, L-15; P2 sek. 7 poz. 5; ECHO-027, ECHO-048 |
| Pytanie | Wariant i rozdzielczosc: Seedance 2.5 (4-30 s, do 4k, klatka koncowa, do 30 obrazow referencyjnych) czy Seedance 2.5 flash (4-30 s, maks. 720p, do 10 obrazow), 720p, 1080p czy 4k, i jaki budzet prob? |
| Kontekst (cytaty) | ECHO-048 wskazuje Seedance 2.5 jako narzedzie, ale nie wariant ani rozdzielczosc. Seedance 2.5: klip `R1S L18` `30 s (4-30 s)`, rozdzielczosci 480p..4k, domyslnie 720p (`R3S L65` `domyslnie 720p`), koszt 1080p `R1S L18` `34,12 USD @1080p` za minute (dane badania, nie rekomendacja). Wariant flash: `R1S L23` `4-30 s, maks. 720p`, `R1S L23` `9,07 USD/min @720p`; do 10 obrazow referencyjnych (`R3S L62` `2.5 flash: 1-10`); klatka koncowa: `R5 L152` `BRAK DANYCH (R003: obie klatki dla "Seedance 2.5" — flash niewymieniony)`. Limit rownoleglych zadan konta indywidualnego: `R1S L59` `3 zadania rownolegle`. Wybor wariantu nalezy do wlasciciela (ECHO-027). |
| Wariant A | A (PROPOZYCJA). Seedance 2.5, 1080p. Plusy: (1) pelny zestaw trybow wg R3S (klatka startowa i koncowa, do 30 obrazow referencyjnych, przedluzanie) i rozdzielczosc Full HD; (2) klip do 30 s w jednym zadaniu (R3S L66). Minusy: (1) wyzszy koszt za sekunde niz wariant flash (34,12 USD/min wobec 9,07 USD/min @720p; R1S; dane, nie ocena); (2) seed nie gwarantuje powtorzenia wyniku (R3S L68) i limit 3 zadan rownoleglych (R1S L59) podnosza koszt i czas prob. |
| Wariant B | B (PROPOZYCJA). Seedance 2.5: 720p do prob ustawienia i testow, 1080p do klipow finalnych. Plusy: (1) tansze proby (720p jest rozdzielczoscia domyslna, R3S L65) przy pelnym zestawie trybow; (2) ten sam model w probach i finale. Minusy: (1) dwie rozdzielczosci to wiecej plikow i dyscypliny (PK-C01); (2) roznice jakosci miedzy 720p i 1080p w ocenie klipu: BRAK DANYCH. |
| Wariant C | C (PROPOZYCJA). Seedance 2.5 flash, 720p. Plusy: (1) nizszy koszt za sekunde niz 2.5 przy 1080p (R1S L23; dane, nie ocena); (2) klip 4-30 s jak w serii 2.5. Minusy: (1) maks. 720p, 1080p nie wspierane (R1S L23); do 10 obrazow referencyjnych (R3S L62); klatka koncowa: BRAK DANYCH (R5 L152); (2) jakosc flash wzgledem 2.5: BRAK DANYCH w badaniach. |
| Wplyw na pakiet i klipy | PK-C03 budzet i koszty, PK-A08, PK-B05, PK-C01; klipy: wszystkie; Scena 1: PROD-002 sek. 1 i sek. 7 poz. 5 (plan historyczny) |
| Blokuje / zalezy od | zalezy od: RD-P20; blokuje: budzet PK-C03 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 40 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P11 — Czy przed pelnym wsadem robimy test scen ryzykownych dla filtrow tresci (wysypka, martwi marynarze, ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q20, L-17; ECHO-023; PL sek. 4C i sek. 8 (ryzyko filtrow) |
| Pytanie | Czy przed pelnym wsadem robimy test scen ryzykownych dla filtrow tresci (wysypka, martwi marynarze, laboratorium z fiolka, marki)? |
| Kontekst (cytaty) | sceny: `SC L318` `mężczyzna, około 45 lat` oraz `SC L319` `wysypka` (sc. 4), `SC L1242` `Na pokładzie, pod nadbudówką, leżą postacie. Mężczyźni. Nieruchomi.` (martwi mezczyzni, sc. 15), `SC L266` `fiolka z bezbarwnym płynem` (sc. 3). Badania RESEARCH-001..003 i -005 nie opisuja filtrow tresci Seedance dla scen tego odcinka (BRAK DANYCH); wiadomo tylko, ze Seedance 2.5 nie przyjmuje bezposrednio obrazow referencyjnych z prawdziwymi twarzami (`R3S L29` `nie przyjmuja bezposrednio obrazow/wideo referencyjnych z prawdziwymi twarzami`). Temat ECHO-023 (`DEC L29` `Temat warunkow komercyjnych i filtrow tresci`) nie zostal wykonany. |
| Wariant A | A (PROPOZYCJA). Test sciezki ryzykownych scen przed pelnym wsadem. Plusy: (1) wczesne wykrycie blokad, zanim powstanie reszta; (2) wynik wchodzi do PK-E02. Minusy: (1) koszt kilku prob niezwiazanych z gotowymi klipami; (2) wynik moze zmienic sc. 15 i sc. 4 (kanon: RD-K14). |
| Wariant B | B (PROPOZYCJA). Test dopiero przy generowaniu danej sceny. Plusy: (1) brak oddzielnego kosztu testu; (2) proste planowanie. Minusy: (1) blokada w srodku produkcji wymusza przerobienie planu klipow; (2) ryzyko odkrycia problemu po wykonaniu innych prac zaleznych od sceny. |
| Wariant C | C (PROPOZYCJA). Bez testu, ryzyko zablokowanych klipow przyjete. Plusy: (1) najszybszy start; (2) zero kosztu testu. Minusy: (1) ryzyko przerobek (PL sek. 8); (2) brak podstawy do planu klipow dla sc. 15 (PK-A09). |
| Wplyw na pakiet i klipy | PK-C04 prawa i licencje, PK-E02 plan testow, PK-A09 (sc. 15), PK-A08; klipy: sc. 3, 4, 15, wstawki z markami |
| Blokuje / zalezy od | zalezy od: ECHO-023 (RESEARCH-004); blokuje: RD-K14, czesc PK-A09 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 22 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P12 — Jaka droga uruchomienia Seedance 2.5: API BytePlus ModelArk (klucz API), oficjalne CLI arkcli, czy serwer MCP ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | ECHO-037 pkt 4 (zasada: droge wybiera wlasciciel); ECHO-048; R3S sek. 1, 2, 5, 6; P2 P-11 (plan historyczny) |
| Pytanie | Jaka droga uruchomienia Seedance 2.5: API BytePlus ModelArk (klucz API), oficjalne CLI arkcli, czy serwer MCP spoza dostawcy? |
| Kontekst (cytaty) | ECHO-037 pkt 4: `DEC L43` `droga uruchomienia Klinga (MCP z konta aplikacji albo API z kluczem) pozostaje wyborem wlasciciela`; ECHO-048 nie rozstrzyga drogi uruchomienia. Seedance 2.5: API REST istnieje (`R3S L20` `Video Generation API`); aktywacja BytePlus wymaga progu salda (`R3S L25` `saldo konta > **30 USD**`), Volcengine ma inny prog (`R3S L22` `saldo konta >= **200 CNY**`); wynik: `R3S L41` `wazny 24 h`; oficjalny serwer MCP: `R3S L92` `Oficjalny serwer MCP Seedance: NIE ISTNIEJE`; oficjalne CLI: `R3S L79` `Ark CLI is the official command-line tool for BytePlus ModelArk`. Plik nie rekomenduje zadnej drogi (ECHO-027). |
| Wariant A | A (PROPOZYCJA). API BytePlus ModelArk bezposrednio (REST lub SDK, klucz API). Plusy: (1) droga udokumentowana przez dostawce (R3S sek. 1, wysoka pewnosc); (2) zadania asynchroniczne z pollingiem i callbackiem (R3S L39). Minusy: (1) wymaga konta BytePlus, aktywacji modelu, salda (R3S L25) i klucza API (konto i sekrety poza rejestrem); (2) adres wyniku wazny 24 h (R3S L41), wiec wynik trzeba pobierac od razu. |
| Wariant B | B (PROPOZYCJA). Oficjalne CLI dostawcy (arkcli) uruchamiane z powloki. Plusy: (1) narzedzie dostawcy (R3S L79), bez wlasnego kodu klienta; (2) wywolanie mozna zapisac jako powtarzalne polecenie (ocena PROPOZYCJA). Minusy: (1) wymaga Node.js i logowania (R3S L79); (2) pelna lista opcji CLI wzgledem API (np. klatka koncowa, przedluzanie): BRAK DANYCH w badaniach. |
| Wariant C | C (PROPOZYCJA). Serwer MCP spoza dostawcy (spolecznosciowy lub polooficjalny) do sterowania z Claude Code. Plusy: (1) sterowanie generowaniem z poziomu Claude Code przez narzedzia MCP (R3S L129); (2) czesc serwerow dziala na kluczu BytePlus (R3S L132). Minusy: (1) brak oficjalnego serwera MCP (R3S L92); wszystkie rzad 4, NIEPOTWIERDZONE co do jakosci (R3S L132); (2) kod osob trzecich z dostepem do klucza API (ocena PROPOZYCJA). |
| Wplyw na pakiet i klipy | PK-A08 przewodnik promptow (opakowanie wywolania), PK-C01 tracker, PK-C03 budzet, PK-C04 prawa i licencje, PK-E02; klipy: wszystkie (tresc promptu taka sama; zmienia sie opakowanie) |
| Blokuje / zalezy od | zalezy od: RD-P20; blokuje: brak |
| Rozstrzygniecie | wariant A tej karty (API BytePlus ModelArk bezposrednio, REST, klucz API); wlasciciel wskazal droge na czystym REST API. Odczyt Orkiestratora w tym wpisie (do sprostowania): `DEC L75` `wlasny skrypt Python (tylko biblioteka standardowa) wolajacy bezposrednio REST API BytePlus ModelArk (Seedance 2.5) i ElevenLabs, a NIE serwer MCP`; wariant C karty (serwer MCP spoza dostawcy) jest tym odczytem wykluczony. |
| Co zostaje otwarte | wariant B karty (oficjalne CLI arkcli) nie jest we wpisie wymieniony; konto BytePlus, aktywacja modelu, saldo i klucz API (konto i sekrety poza rejestrem, R3S L25) to kroki po stronie wlasciciela, klucze: `DEC L75` `klucze wylacznie ze zmiennych srodowiskowych (nigdy w plikach i czacie)`; miejsce pierwszego uruchomienia skryptu: pytanie ABC w runbooku (`DEC L75` `wybor miejsca pierwszego testu jest Twoj`); wariant i rozdzielczosc: RD-P10; zakres testu zerowego: RD-P20 (pole zalezy od: RD-P20 w tej karcie jest tylko zapisem zrodlowym) |
| Status | ROZSTRZYGNIETA (ECHO-069): `DEC L75` `lokalny skrypt Pythona na czystym REST API (Podejście 2)` |
| Kolejnosc rozstrzygania | - (podjeta, ECHO-069; karta zachowana jako zapis wariantow i kontekstu) |

#### RD-P13 — Jaki jest kanal i model wydania serialu (platforma, odcinki co tydzien czy calosc, pokaz zamkniety)?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | PL D16, F7; WT wybory otwarte pkt 2 |
| Pytanie | Jaki jest kanal i model wydania serialu (platforma, odcinki co tydzien czy calosc, pokaz zamkniety)? |
| Kontekst (cytaty) | `PL L132` `Kanał i model wydania` (PL: ustalic przy G1); `WT L40` `Kanal i model wydania serialu` (stan: otwarte). Wydanie to etap F7 planu (PL sek. 7: opis, miniatury, trailer, oznaczenie tresci AI, dokumentacja praw). Zadne badanie z RESEARCH-001..008 nie dotyczy kanalu wydania (BRAK DANYCH w pakiecie). |
| Wariant A | A (PROPOZYCJA). Odcinki co tydzien (po jednym). Plusy: (1) rozklada koszt i tempo produkcji w czasie (PL sek. 6); (2) zgodne z modelem serialowym. Minusy: (1) wymaga gotowych odcinkow z wyprzedzeniem (E02, E03 poza zakresem tego rejestru); (2) dluzszy czas do pelnej historii. |
| Wariant B | B (PROPOZYCJA). Caly serial naraz. Plusy: (1) widz dostaje komplet wraz z koncem E03; (2) prostsze planowanie promocji. Minusy: (1) najdluzszy czas bez przychodu i bez reakcji publicznosci; (2) wymaga ukonczenia E02 i E03 (poza zakresem). |
| Wariant C | C (PROPOZYCJA). Pokaz zamkniety przed publicznym (PL sek. 7 F7). Plusy: (1) zbiera reakcje 2-3 osob przed wydaniem; (2) pozwala poprawic E01 przed premiera. Minusy: (1) dodatkowy krok i czas; (2) nie rozstrzyga modelu publicznego. |
| Wplyw na pakiet i klipy | PK-D03 muzyka, grade i eksport (format wyjsciowy, napisy koncowe), PK-C04 prawa i licencje (oznaczenie AI), PK-E02 plan testow; klipy: brak; wplyw na eksport, nie na generowanie |
| Blokuje / zalezy od | zalezy od: wyniku pilota (PL G1: pilot Sceny 1); blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 41 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P14 — Jak traktujemy siatke klatek 24 fps (41,667 ms na klatke) wobec osi czasu w ms: os w ms zaokraglona do ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-9, sek. 1 i sek. 6 krok 2; AN3 L-04, L-09; ECHO-036, ECHO-046, ECHO-048 |
| Pytanie | Jak traktujemy siatke klatek 24 fps (41,667 ms na klatke) wobec osi czasu w ms: os w ms zaokraglona do klatek, os w ms jako plan z kontrola na zmierzonym pliku, czy os w klatkach jako jednostka podstawowa? |
| Kontekst (cytaty) | ECHO-048 podaje `DEC L54` `24 fps` dla Seedance 2.5; model-list: `R1S L27` `Frame rate = 24 fps` (wzor kosztu), wiec jedna klatka trwa 41,667 ms (1000 ms / 24; wartosc wyliczona). Os czasu w ms z numerami klatek wymaga ECHO-046 (`DEC L52` `potem os czasu w milisekundach z numerami klatek`), a ECHO-036 traktuje ms jako plan, nie gwarancje. Plan historyczny PROD-002 przyjmowal `P2 L81` `ZALOZENIE: 24 fps` dla Klinga. Rzeczywisty fps pliku wyjsciowego: potwierdzenie pomiarem pierwszego pliku (RD-P20). |
| Wariant A | A (PROPOZYCJA). Os w ms zaokraglona do pelnych klatek (wielokrotnosci 41,667 ms; 3 klatki = 125 ms). Plusy: (1) kazdy start i koniec zdarzenia wypada na granicy klatki pliku; (2) kontrola klatkowa prosta (RD-P09). Minusy: (1) zmienia czasy w ms o najwyzej pol klatki (ok. 21 ms) wzgledem wartosci wzorcowych; (2) przy fps pliku innym niz 24 siatka wymaga przeliczenia. |
| Wariant B | B (PROPOZYCJA). Os w ms jako plan bez zaokraglania; kontrola na zmierzonym pliku po pierwszym klipie. Plusy: (1) zgodne z ECHO-036 i ECHO-046 (ms jako wartosc wzorcowa); (2) niezalezne od fps pliku. Minusy: (1) czasy nie wypadaja na granicach klatek (kolumna klatek zaokraglona); (2) wymaga pomiaru pierwszego pliku (RD-P20). |
| Wariant C | C (PROPOZYCJA). Os w klatkach 24 fps jako jednostka podstawowa, ms wyliczane (klatka x 41,667 ms). Plusy: (1) jedna siatka dla klipow i montazu; (2) zgodne z kolumna numerow klatek wymagana w ECHO-046. Minusy: (1) ms staja sie wartoscia pochodna (odwrocenie priorytetu z ECHO-036); (2) konwersja przy eksporcie w innym fps (PK-D03). |
| Wplyw na pakiet i klipy | PK-B04 sygnaly (klatki), PK-B05 ciaglosc (klatki first_frame i last_frame), PK-C02, PK-D01 (ustawienie projektu montazowego); klipy: wszystkie (kolumny klatek w osi czasu); Scena 1: sek. 4 PROD-002 (plan historyczny) |
| Blokuje / zalezy od | zalezy od: RD-P20; blokuje: RD-P09 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 23 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P15 — Skad biora sie obrazy referencyjne postaci (reference_image), plansze tla i probki glosu, skoro w ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 sek. 3 i sek. 7 poz. 1, 2, 3; AN3 Q22, L-01, L-14, L-17; PL D2 (czesc); ECHO-048 |
| Pytanie | Skad biora sie obrazy referencyjne postaci (reference_image), plansze tla i probki glosu, skoro w repozytorium nie ma zadnych obrazow ani nagran? |
| Kontekst (cytaty) | `P2 L110` `w repozytorium nie ma zadnych obrazow`; jedyne istniejace referencje to postacie Michal i Karolina w panelu Flow, poza repozytorium (AN3 L-01). Seedance 2.5: do 30 obrazow referencyjnych (`R3S L62` `Seedance 2.5: 1-30 obrazow`); prawdziwe twarze tylko przez zasoby `asset://` lub wyniki wygenerowane na tym samym koncie (`R3S L29` `nie przyjmuja bezposrednio obrazow/wideo referencyjnych z prawdziwymi twarzami`); referencja barwy glosu: `R2S L28` `do 10 klipow, 2-30 s, lacznie do 30 s`; wplyw polskiej probki glosu na mowe: BRAK DANYCH. Realistyczne twarze i prawa do glosu: temat ECHO-023 (jego wyniki nie sa wejsciem rejestru). |
| Wariant A | A (PROPOZYCJA). Obrazy referencyjne generowane na koncie narzedzia (Seedance 2.x, Seedream 5.0) i uzywane jako referencje. Plusy: (1) dokumentacja opisuje taki wynik jako zaufany przez 30 dni (R3S L29); (2) bez osob trzecich i bez zgod na wizerunek (PK-C04). Minusy: (1) warunki komercyjne i filtry realistycznych twarzy: BRAK DANYCH (ECHO-023); (2) spojnosc twarzy miedzy generacjami nie jest opisana w badaniach (RD-P16). |
| Wariant B | B (PROPOZYCJA). Obrazy wygenerowane gdzie indziej (inny generator obrazu, klatki istniejace poza repozytorium) oraz probki glosu nagrane przez aktorow lub wlasciciela. Plusy: (1) pelna zgodnosc z decyzjami RD-K16, RD-K17, RD-K20 (obrazy robione pod nie); (2) glos naturalny i prawnie czysty przy zgodach (PK-C04). Minusy: (1) obrazy o twarzach realistycznych moga wymagac drogi przez zasoby `asset://` (R3S L29); skutecznosc: BRAK DANYCH; (2) klatki z Flow nie maja okularow dinozaura (RD-K17) i maja wlosy wg Flow (RD-K16). |
| Wariant C | C (PROPOZYCJA). Zasoby `asset://`: gotowe "digital characters" lub zasoby prawdziwych osob (aktorzy, modele) po weryfikacji i autoryzacji. Plusy: (1) droga opisana przez dostawce dla prawdziwych twarzy (R3S L29); (2) wieksza kontrola nad wygladem i referencje wielokatne (przod, 3/4, sylwetka; P2 sek. 3). Minusy: (1) prawa i zgody (PK-C04), koszt i procedura autoryzacji osoby (szczegoly: BRAK DANYCH); (2) dostepnosc dla konta wlasciciela i poza Chinami: NIEPOTWIERDZONE (R3S L28). |
| Wplyw na pakiet i klipy | PK-A03 biblia postaci (kolumna "zrodlo referencji"), PK-A04 arkusze glosow, PK-B06 paczka referencji, PK-C04; klipy: wszystkie z postaciami; Scena 1: referencje postaci Michal i Karolina, plansze tla i probki glosu (P2 sek. 3, nazwy zestawow historyczne) |
| Blokuje / zalezy od | zalezy od: ECHO-060 (RD-K16 rozstrzygnieta), RD-K17, RD-K20, ECHO-023 (RESEARCH-004); blokuje: RD-P16, RD-P17, PK-B06 |
| Decyzje ECHO dotykajace pozycji | DECYZJE ECHO DOTYKAJA POZYCJI, NIE ROZSTRZYGAJAC JEJ: probki glosu - zalozenie wlasciciela, ze glosy generuje ElevenLabs (ECHO-062, `DEC L68` `Cidens może się połączyć z Eleven Labs i tak będziemy to generować`); wyglad Karoliny rozstrzygniety (RD-K16, ECHO-060). Zrodlo obrazow referencyjnych i plansz tla (warianty A, B, C karty) zostaje OTWARTE |
| Status | OTWARTA (kontekst: ECHO-062; pytanie karty nierozstrzygniete) |
| Kolejnosc rozstrzygania | 17 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P16 — Jak zapewnic ciaglosc postaci i kadru miedzy klipami: klatka startowa (i koncowa) bez obrazow referencyjnych, ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-3, sek. 3 (Kxx_last_frame.png); R5 tab. 3b; AN3 Q21, L-01, L-15, R-30 |
| Pytanie | Jak zapewnic ciaglosc postaci i kadru miedzy klipami: klatka startowa (i koncowa) bez obrazow referencyjnych, obrazy referencyjne (reference_image) bez klatki startowej, czy przedluzanie (extend) z wideo wejsciowym? |
| Kontekst (cytaty) | Tryby klatek, referencji i przedluzania wykluczaja sie w jednym zadaniu (`R2S L54` `mutually exclusive scenarios and cannot be mixed`; `R3S L62` `nie lacza sie`). Klatka startowa i koncowa: `R3S L61` `Seedance 2.5 (obie)`; ostatnia klatka klipu z API: `R3S L41` `URL ostatniej klatki (24 h) do lancuchowania klipow`; obrazy referencyjne: `R3S L62` `Seedance 2.5: 1-30 obrazow`; przedluzanie: `R3S L63` `Laczna dlugosc wideo wejsciowych: 2.5 <= 30 s`, proporcje w trybach I2V i extend: `R3S L67` `w 2.5 dla I2V/extend/edit tylko` adaptive. Klatka startowa nie laczy sie z referencja audio (`R2S L30` `klatki startowej nie mozna laczyc z` reference_audio). |
| Wariant A | A (PROPOZYCJA). Klatka startowa (i opcjonalnie koncowa) bez obrazow referencyjnych; klatka startowa nastepnego klipu = ostatnia klatka poprzedniego. Plusy: (1) first_frame i last_frame opisane dla 2.5 (R3S L61); (2) ostatnia klatka klipu dostepna z API (R3S L41). Minusy: (1) tozsamosc postaci wynika wylacznie z obrazu klatki (AN3 Q21), bez obrazow referencyjnych w tym zadaniu (R3S L62); (2) proporcje wynikaja z obrazu (ratio tylko adaptive, R3S L67), a klatka startowa nie laczy sie z referencja audio (R2S L30). |
| Wariant B | B (PROPOZYCJA). Obrazy referencyjne (reference_image, do 30) bez klatki startowej; ciaglosc kadru opisana w prompcie i dopasowana w montazu. Plusy: (1) do 30 obrazow referencyjnych (twarze, ubrania, lokacje; R3S L62); (2) tozsamosc postaci z kompletu referencji, a nie z jednej klatki. Minusy: (1) brak klatki startowej: ciaglosc kadru miedzy klipami nie jest gwarantowana (ocena PROPOZYCJA, BRAK DANYCH); (2) prawdziwe twarze tylko przez zasoby `asset://` (R3S L29; RD-P15). |
| Wariant C | C (PROPOZYCJA). Przedluzanie (extend) z wideo wejsciowym zamiast osobnych klipow tam, gdzie scena ma byc ciagla. Plusy: (1) dostawca opisuje ciaglosc obrazu i dzwieku przy przedluzaniu (R2S L31); (2) mniej zlaczen miedzy klipami. Minusy: (1) laczna dlugosc wideo wejsciowych do 30 s i ratio tylko adaptive (R3S L63); (2) wejscie wideo ma minimalne zuzycie i licz sie od sumy czasu wejscia i wyjscia (R1S L56). |
| Wplyw na pakiet i klipy | PK-B05 arkusz ciaglosci Sceny 1 (pary klatek wg PROD-002: K02-K04, K05-K06; plan historyczny), PK-A08, PK-B06; klipy: K04 i K06 (Scena 1), pozostale sceny |
| Blokuje / zalezy od | zalezy od: RD-P20, RD-P15; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 42 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P17 — Jak realizujemy glos Marty w Scenie 1 (kwestie L08 i L10 przez telefon): glos w klipie z referencja barwy, ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-4, sek. 3 (VOICE_MARTA); ECHO-047, ECHO-048 |
| Pytanie | Jak realizujemy glos Marty w Scenie 1 (kwestie L08 i L10 przez telefon): glos w klipie z referencja barwy, cisza w klipie i glos w montazu, czy glos bez referencji? |
| Kontekst (cytaty) | `SC L101` `MARTA (przez telefon, słychać, że jest w pośpiechu)` + `SC L102` `Karolina, czy wzięłaś klucze od piwnicy, bo --` ; `SC L107` `MARTA` + `SC L108` `Tak, tak, dobrze, to do wieczora.`. PROD-002 (plan historyczny) wpisuje pelny tekst z SC (P2 T6). Marta wraca w Scenie 2 (ten sam glos). Seedance 2.5: referencja barwy glosu (`R2S L28` `do 10 klipow, 2-30 s, lacznie do 30 s`) nie laczy sie z klatka startowa (`R2S L30` `klatki startowej nie mozna laczyc z` reference_audio); polski jako jezyk mowy: BRAK DANYCH (R2S L24). |
| Wariant A | A (PROPOZYCJA). Glos z telefonu generowany w klipie z referencja barwy glosu (reference_audio; ta sama referencja w Scenie 2). Plusy: (1) jedna barwa glosu Marty w calym odcinku; (2) kwestie zgodne z SC w osi czasu. Minusy: (1) wymaga probki glosu Marty (RD-P15), a tryb referencji nie laczy sie z klatka startowa (R2S L30; RD-P16); (2) polska wersja glosu i tak powstaje w montazu, wiec referencja sluzy tylko barwie EN (RD-P04). |
| Wariant B | B (PROPOZYCJA). Cisza w oknach L08 i L10 w klipie, glos Marty wstawiony w montazu. Plusy: (1) mniej glosow do prowadzenia w klipie K05; (2) pelna kontrola czasu w montazu. Minusy: (1) dodatkowa praca montazowa (PK-D01); (2) Karolina musi "sluchac" ciszy (ruch ust i reakcja bez dzwieku). |
| Wariant C | C (PROPOZYCJA). Glos generowany bez referencji barwy, podmieniany w montazu. Plusy: (1) brak koniecznosci probki; (2) klip ma "glos telefonu" jako punkt odniesienia. Minusy: (1) glos moze byc inny w kazdym klipie (P2 sek. 7 poz. 2); (2) podmiana wymaga dopasowania szumu telefonu. |
| Wplyw na pakiet i klipy | PK-A04 arkusze glosow (Marta), PK-B03 dialogi (L08, L10), PK-B04 sygnaly (glos z telefonu), PK-D02; klipy: K05 (Scena 1), sc. 2, 5, 6 (Marta) |
| Blokuje / zalezy od | zalezy od: RD-P15, RD-P04; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 43 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P18 — Jak dlugi ma byc insert swetra w Scenie 1: 4 s (pelny klip, minimum Seedance 2.5), 2 s (przyciety w montazu) ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-6, T3; U05 (insert swetra: 2 s); AN3 R-13; ECHO-048 |
| Pytanie | Jak dlugi ma byc insert swetra w Scenie 1: 4 s (pelny klip, minimum Seedance 2.5), 2 s (przyciety w montazu) czy usuniety? |
| Kontekst (cytaty) | Klip Seedance 2.5 ma minimum 4 s (`R3S L66` `2.5: 4-30 s lub`); plan PROD-002 (pod Kling, minimum 3 s) ma insert K03 = 3 s (P2 T3); wg U05: `U05 L24` `INSERT na nadruk gdy Karolina patrzy z uśmiechem. 2 sekundy`. Sweter: `SC L73` `On ma sweter -- jasnożółty, z nadrukiem dinozaura w okularach.`. ROZBIEZNOSC ZRODEL: U05 L24 (2 s) vs P2 T3 (3 s). |
| Wariant A | A (PROPOZYCJA). Pelny klip 4 s (minimum Seedance 2.5). Plusy: (1) zgodne z minimum klipu 2.5 (R3S L66); (2) brak ciecia w montazu. Minusy: (1) dluzszy niz 2 s z U05 i niz 3 s z planu PROD-002; (2) 2 s wiecej w scenie wzgledem U05 (os czasu Sceny 1 do przeliczenia). |
| Wariant B | B (PROPOZYCJA). Klip 4 s przyciety w montazu do 2 s (U05 L24), reszta sceny liczona od przyciecia. Plusy: (1) zgodne z U05 L24; (2) krotszy rytm sceny. Minusy: (1) przyciecie wymaga przeliczenia osi czasu wzgledem klipu 4 s (-2000 ms); (2) zmarnowane 2 s wygenerowanego klipu (koszt). |
| Wariant C | C (PROPOZYCJA). Insert usuniety. Plusy: (1) krotsza scena, mniej klipow; (2) brak ryzyka dryfu nadruku (R-09). Minusy: (1) traci "kotwice" swetra (U05: sweter to Michal) wymagana dla sc. 10 i 14; (2) zmienia rozpiske i U05 (rzad 4). |
| Wplyw na pakiet i klipy | PK-B01 karta Sceny 1, PK-B05 (insert), PK-A06 (sweter), PROD-002 (os czasu K03 i dalsze klipy; plan historyczny); klipy: K03 |
| Blokuje / zalezy od | zalezy od: RD-K17; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 44 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P19 — Jakie jest zrodlo muzyki (kompozytor, biblioteka z licencja komercyjna, generator z licencja) dla warstwy ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | PL D14, F5; P2 sek. 7 poz. 13; AN3 L-11 |
| Pytanie | Jakie jest zrodlo muzyki (kompozytor, biblioteka z licencja komercyjna, generator z licencja) dla warstwy montazu? |
| Kontekst (cytaty) | `PL L130` `kompozytor / biblioteka z licencją komercyjną / generator z licencją`; muzyka diegetyczna i mapa muzyczna: U04 L18, U04 L39, SC L65, SC L1160. Zadne badanie RESEARCH nie dotyczy zrodel muzyki (BRAK DANYCH w pakiecie); temat praw: PK-C04, ECHO-023. |
| Wariant A | A (PROPOZYCJA). Kompozytor (muzyka na zamowienie). Plusy: (1) prawa jednoznaczne w umowie; (2) muzyka dopasowana do mapy (U04). Minusy: (1) koszt i czas (poza budzetem pakietu: PK-C03); (2) wymaga briefu i mapy muzycznej (RD-P03, RD-P06). |
| Wariant B | B (PROPOZYCJA). Biblioteka z licencja komercyjna. Plusy: (1) szybki dostep, znany koszt licencji; (2) latwa wymiana utworu. Minusy: (1) dopasowanie do obrazu ograniczone; (2) licencja do sprawdzenia (PK-C04). |
| Wariant C | C (PROPOZYCJA). Generator muzyki z licencja. Plusy: (1) niski koszt jednostkowy (wartosc: BRAK DANYCH w pakiecie); (2) dowolna liczba wariantow. Minusy: (1) warunki licencji i prawa do utworow: BRAK DANYCH w pakiecie; (2) nie gwarantuje spojnosci motywow miedzy odcinkami. |
| Wplyw na pakiet i klipy | PK-D03 muzyka, grade i eksport, PK-A07 biblia dzwieku, PK-C04 prawa i licencje, PK-C03 budzet; klipy: brak (muzyka poza klipem, o ile RD-P03 = A) |
| Blokuje / zalezy od | zalezy od: RD-P03, RD-P06; blokuje: brak; powiazana z: RD-P26 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 45 (poziom zaleznosci 4; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P20 — Czy przed pelnym wsadem robimy test zerowy (jeden klip) i czy test obejmuje tylko Seedance 2.5, czy tez ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | PL D2 (czesc: zakres testu), D3 (czesc: test); P2 sek. 7 poz. 4 (test zerowy), P-2; ECHO-027, ECHO-048 |
| Pytanie | Czy przed pelnym wsadem robimy test zerowy (jeden klip) i czy test obejmuje tylko Seedance 2.5, czy tez wariant 2.5 flash? |
| Kontekst (cytaty) | ECHO-048: `DEC L54` `Pliki scen powstaja pod Seedance 2.5`; ECHO-027: wybor narzedzia u wlasciciela (narzedzie wskazal ECHO-048; wariant i droga: RD-P10, RD-P12). PL zawiera starszy stan: `PL L118` `Flow (Veo 3.1 + Omni Flash) jako baza`. ROZBIEZNOSC ZRODEL: PL L118 (D2: Flow baza, 2026-11-27) vs DEC L54 (ECHO-048, 2026-12-03). Test zerowy odpowiada na BRAK DANYCH: tempo mowy EN, kilku mowcow w klipie (`R2S L26` `limitu nie podano`), polski jako jezyk mowy (R2S L24), fps pliku (RD-P14), roznica miedzy 2.5 i 2.5 flash (RD-P10). |
| Wariant A | A (PROPOZYCJA). Test zerowy tylko w Seedance 2.5 (jeden klip dialogowy, np. K05 wg PROD-002). Plusy: (1) odpowiada na BRAK DANYCH (tempo, kilku mowcow, polski); (2) najmniejszy koszt. Minusy: (1) nie sprawdza wariantu flash (RD-P10); (2) wynik dotyczy jednego klipu. |
| Wariant B | B (PROPOZYCJA). Test porownawczy Seedance 2.5 i 2.5 flash na tym samym klipie (bez rankingu i rekomendacji, ECHO-027). Plusy: (1) wlasciciel widzi oba wyniki obok siebie; (2) odpowiada tez na pytanie o wariant (RD-P10). Minusy: (1) dwa razy wiecej kosztow i pracy; (2) flash ma maks. 720p (R1S L23), wiec porownanie dotyczy 720p. |
| Wariant C | C (PROPOZYCJA). Bez testu, wsad pod Seedance 2.5 od razu. Plusy: (1) najszybszy start; (2) zgodne z ECHO-048. Minusy: (1) os czasu pozostaje planem bez pomiaru (fps, tempo); (2) ryzyko przerobienia plikow po pierwszych klipach. |
| Wplyw na pakiet i klipy | PK-E02 wersje i plan testow (pilot, scena 1, odcinek), PK-C03 budzet (koszt testu), PK-A08, PK-C01 tracker; klipy: pierwszy klip testowy Sceny 1 (K05 lub K04 wg PROD-002) |
| Blokuje / zalezy od | zalezy od: wlasciciela (ECHO-027); blokuje: RD-P04, RD-P14, RD-P05, RD-P09, RD-P10, RD-P16; powiazana z: RD-P28 (bez wymogu kolejnosci) |
| Status | OTWARTA (narzedzie: ECHO-048; zakres testu u wlasciciela, ECHO-027) |
| Kolejnosc rozstrzygania | 3 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P24 — Czy Karolina ma w Scenie 1 plecak (lub torbe)?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 sek. 7 poz. 10; N02 (Karolina) |
| Pytanie | Czy Karolina ma w Scenie 1 plecak (lub torbe)? |
| Kontekst (cytaty) | scenariusz milczy o plecaku (`SC L73` `On ma sweter -- jasnożółty, z nadrukiem dinozaura w okularach.` opisuje tylko sweter Michala); `N02 L24` `Żółta teczka w plecaku` (teczka "noszona od zawsze", widziana dopiero w E02 i E03). PROD-002 oznacza to jako decyzje kostiumowa, nie fakt SC (P2 sek. 7 poz. 10). |
| Wariant A | A (PROPOZYCJA). Plecak tak (zgodnie z N02), teczka niewidoczna w E01. Plusy: (1) zgodne z N02 L24 i spojne z E02/E03; (2) rekwizyt studentki (tlo). Minusy: (1) plecak to dodatkowy rekwizyt do pilnowania w klipach (PK-B05); (2) nowy element wizualny spoza SC (G3). |
| Wariant B | B (PROPOZYCJA). Bez plecaka (reka wolna, telefon). Plusy: (1) mniej rekwizytow do ciaglosci; (2) zgodne z SC, ktory plecaka nie opisuje. Minusy: (1) sprzeczne z N02 L24 (dokument rzedu 4); (2) E02 i E03 moga zalozyc plecak (poza zakresem). |
| Wariant C | C (PROPOZYCJA). Torba zamiast plecaka. Plusy: (1) latwiejsza do ukrycia w kadrze; (2) brak konfliktu z kurtka. Minusy: (1) nowy wymysl spoza SC i N02; (2) wymaga referencji i opisu w arkuszu. |
| Wplyw na pakiet i klipy | PK-A06 rekwizyty, PK-A03 (Karolina), PK-B05 ciaglosc; klipy: K02, K04-K07 (Scena 1) |
| Blokuje / zalezy od | zalezy od: ECHO-060 (RD-K16 rozstrzygnieta); blokuje: brak; powiazana z: RD-K27 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 46 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P25 — Czy tytul "ZERO" pojawia sie w Scenie 1 (w montazu na K01 w 6000-8000 ms albo na poczatku K02), czy tylko w ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-7 (sek. 8.2), P2 T9, os czasu E014-E019; AN3 R-41 ([PRODUKT]); PL D12 |
| Pytanie | Czy tytul "ZERO" pojawia sie w Scenie 1 (w montazu na K01 w 6000-8000 ms albo na poczatku K02), czy tylko w czolowce odcinka? |
| Kontekst (cytaty) | pytanie P-7 z PROD-002: `P2 L1005` `A) w montazu na K01, 6000-8000 ms`; `P2 L1005` `B) bez napisu w Scenie 1 (tytul tylko w czolowce 62 s)`; `P2 L1005` `C) na poczatku K02`. Plan PROD-002 zaklada wariant A: `P2 L170` `napis "ZERO" (BEAT, Clip00, VEO: tylko rzad 4, nie SCEN)` oraz `P2 L367` `Napis "ZERO" NIE jest w prompcie`. W SC sc. 1 nie ma tytulu (AN3 R-41, `AN3 L499` `SC sc. 1 nie ma tytułu`); w AN3 R-41 cztery czasy wejscia tytulu w materialach (6 s, 6-7 s, 7 s, 9-10 s) i `AN3 L500` `Tytuł w montażu, nie w klipie [PRODUKT].` (wskazanie raportu, nie decyzja wlasciciela). Plan wdrozeniowy: `PL L128` `tytuł w CapCut` (D12). Czolowka 62 s: `ADR L44` `czołówka (62 s)` (RD-P01). Ta pozycja dotyczy samego napisu "ZERO"; miejsce realizacji innych napisow (T, P1-P4, paski, SMS-y) to RD-P08. ROZBIEZNOSC ZRODEL: P2 L170 (napis w Scenie 1 tylko z rzedu 4) vs UAF L45 (zakaz wypalania tekstu w wideo), sek. 7, RZ-25. |
| Wariant A | A (PROPOZYCJA). Napis "ZERO" w montazu na K01 w 6000-8000 ms (wejscie fade in 6000-6500 ms, stoi 6500-7500 ms, wyjscie 7500-8000 ms wg osi PROD-002 E014-E019). Plusy: (1) zgodne z plikiem PROD-002 bez zmiany osi czasu; (2) zachowuje wyglad z materialow Flow (Clip00), gdzie tytul wchodzil w pierwszym klipie (AN3 R-41). Minusy: (1) w SC (rzad 1) sc. 1 nie ma tytulu: element spoza scenariusza, PROPOZYCJA REZYSERSKA; (2) nakladka na ujecie otwierajace scene (K01) wymaga zgody wlasciciela (G3). |
| Wariant B | B (PROPOZYCJA). Bez napisu w Scenie 1; tytul tylko w czolowce odcinka (62 s wg ADR). Plusy: (1) zgodne z SC (brak tytulu w sc. 1); (2) K01 i K02 bez nakladek, prostszy tor napis. Minusy: (1) zalezy od RD-P01 (czy czolowka w ogole jest w E01); (2) PROD-002 wymaga korekty toru napis (E006, E014, E016, E019, E020). |
| Wariant C | C (PROPOZYCJA). Napis "ZERO" na poczatku K02 (po zakonczeniu K01, czyli od 9000 ms osi sceny). Plusy: (1) K01 bez nakladki; (2) napis wchodzi po ujeciu otwierajacym, nie nakladajac sie na nie. Minusy: (1) K02 ma postac (Michal wg P2 T2), wiec napis pada na ujecie z postacia; (2) PROD-002 wymaga przesuniecia toru napis z K01 do K02. |
| Wplyw na pakiet i klipy | PK-B01 karta Sceny 1 (pole napis ZERO), PK-D01 plan montazu (tor napis), PK-A02 przewodnik wizualny (typografia tytulu), PK-D03 (czolowka i eksport); klipy: K01 i K02 Sceny 1 (tor napis w montazu; prompt klipu bez tekstu w kazdym wariancie) |
| Blokuje / zalezy od | zalezy od: ECHO-058 (RD-P01 rozstrzygnieta), RD-P08, RD-P02; blokuje: tor napis w PROD-002 i PK-D01 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 47 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P26 — Jaka muzyka w Scenie 1: brak muzyki w calej scenie (tylko ambient), muzyka "ciepla, ambientowa, miejska" w ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-8 (sek. 8.2), sek. 7 poz. 13; AN3 R-21, R-43, R-57; SC L65; U04 L18; UAF L50 |
| Pytanie | Jaka muzyka w Scenie 1: brak muzyki w calej scenie (tylko ambient), muzyka "ciepla, ambientowa, miejska" w montazu, czy tylko diegetyczna muzyka z kawiarni w montazu? |
| Kontekst (cytaty) | pytanie P-8 z PROD-002: `P2 L1006` `A) brak muzyki w calej scenie (tylko ambient)`; `P2 L1006` `B) muzyka "ciepla, ambientowa, miejska" (SCEN l. 65) dodana w montazu pod klipami`; `P2 L1006` `C) tylko diegetyczna muzyka z kawiarni, cicho, w montazu`. SC: `SC L65` `Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.`; materialy: `U04 L18` `Może być diegetic`; regula Flow: `UAF L50` `NO music, NO score.`; plan PROD-002 dla klipow: `P2 L102` `w kazdym prompcie jawnie "no background music"` (muzyka Sceny 1 tylko w montazu, sek. 7 poz. 13). Wariant "brak muzyki w calej scenie" nie wystepuje wsrod wariantow regul ogolnych RD-P03; RD-P03 rozstrzyga regule dla calego odcinka, ta pozycja jej zastosowanie w Scenie 1. ROZBIEZNOSC ZRODEL: UAF L50 (bez muzyki) vs SC L65 (muzyka w scenariuszu), sek. 7, RZ-10. |
| Wariant A | A (PROPOZYCJA). Brak muzyki w calej Scenie 1: tylko ambient miasta i dzwieki zdarzen (jak regula UAF L50). Plusy: (1) zgodne z zasada "bez muzyki w klipach" bez dodatkowej sciezki w montazu; (2) os dzwiekowa PROD-002 bez zmian. Minusy: (1) sprzeczne z SC L65 (rzad 1: muzyka ciepla, ambientowa, miejska) bez zmiany didaskaliow (G2); (2) wymaga swiadomej decyzji wlasciciela o odstepstwie od SC. |
| Wariant B | B (PROPOZYCJA). Muzyka "ciepla, ambientowa, miejska" (SC L65) dodana w montazu pod klipami jako osobna sciezka. Plusy: (1) spelnia SC L65 bez lamania zakazu muzyki w klipach; (2) jedna mapa muzyczna wspolna z wariantem A RD-P03. Minusy: (1) wymaga zrodla muzyki i licencji (RD-P19); (2) poziomy i czas wejscia muzyki wzgledem dialogu i ambientu w ms: BRAK DANYCH (do ustalenia w PK-B04, PK-D03). |
| Wariant C | C (PROPOZYCJA). Tylko muzyka diegetyczna z kawiarni, cicho, dolozona w montazu. Plusy: (1) zgodne z uwaga U04 L18 (muzyka moze byc diegetyczna); (2) subtelniejsze niz ciagla warstwa muzyczna pod rozmowa. Minusy: (1) spelnia SC L65 tylko czesciowo (SC nie wymienia kawiarni w sc. 1); (2) wymaga rozstrzygniecia regul muzyki diegetycznej (RD-P03 wariant A lub B). |
| Wplyw na pakiet i klipy | PK-A07 biblia dzwieku (mapa muzyczna Sceny 1), PK-B01 karta Sceny 1 (pole muzyka Sceny 1), PK-B04 arkusz sygnalow dzwiekowych (os w ms), PK-D03 muzyka, grade i eksport, PK-C02 kontrola jakosci (brak muzyki w klipie); klipy: K01-K08 Sceny 1 (prompty bez muzyki w kazdym wariancie; muzyka tylko w montazu) |
| Blokuje / zalezy od | zalezy od: RD-P03; blokuje: PK-A07, PK-B04; powiazana z: RD-P19 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 48 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P27 — Ktore narzedzie jest narzedziem produkcyjnym (glownym) dla E01?

| Pole | Wartosc |
|---|---|
| Status | ROZSTRZYGNIETA (ECHO-048, odpowiedz 16A): `DEC L54` `Narzedzie docelowe = Seedance 2.5 (16A)` |
| Zrodla i odpowiedniki | PL D2 (PL L118); PRZ pyt. 8 (PRZ L290); ECHO-007, ECHO-027, ECHO-034, ECHO-037, ECHO-048 |
| Kontekst historyczny | PL sek. 5, D2: `PL L118` `Flow (Veo 3.1 + Omni Flash) jako baza, Kling jako backup do dialogów (test)`; PRZ: `PRZ L290` `Kling: adoptować jako model główny (porownanie) czy backup (handoff)? Test potrzebny.`; ECHO-037: `DEC L43` `Nie dla Seedance, tylko dla Kling mowilem.` (Kling zastapiony przez ECHO-048 jako narzedzie docelowe w tresci wytworu). ROZBIEZNOSC ZRODEL: PL L118 vs DEC L54 (sek. 7, RZ-19). |
| Co zostaje otwarte | wariant i rozdzielczosc (RD-P10), droga uruchomienia (RD-P12), zakres testu zerowego (RD-P20); zakres mowy i dzwieku NIE jest decyzja (`DEC L54` `NIE jest decyzja: czeka na odpowiedz o temacie badawczym`); filtry tresci: BRAK DANYCH (RD-P11) |
| Kolejnosc rozstrzygania | podjeta; konsekwencje do rozstrzygniecia: RD-P10, RD-P12, RD-P20 (kolejnosc w sek. 2.2) |

#### RD-P28 — Jak zatwierdzamy look serialu (paleta, swiatlo i korekcja barwna na osi T i w epokach): tabela proponowana w ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 L-03 (decyzja [TECH] z akceptacja wlasciciela jako look serialu [PRODUKT]); SC L13, L23-L24, L66, L262; N01 L12, L14, L24; U03 L88 |
| Pytanie | Jak zatwierdzamy look serialu (paleta, swiatlo i korekcja barwna na osi T i w epokach): tabela proponowana w pakiecie, referencje looku od wlasciciela, czy dopiero po tescie zerowym? |
| Kontekst (cytaty) | AN3 L-03: w materialach sa `AN3 L706` `trzy palety`; brakuje `AN3 L707` `wartości per segment (pora dnia, kierunek i temperatura światła, nasycenie, ziarno`; decyzja: `AN3 L708` `z akceptacją właściciela jako look serialu` ([PRODUKT]). SC (rzad 1) daje tylko kierunki: Tor A `SC L13` `Ciepłe barwy.`; Tor B `SC L23` `Barwa: pośrednia -- cieplejsza niż Oslo Very, chłodniejsza` (SC L24 dopelnia zdanie); Scena 1 `SC L66` `Barwy: złociste, nasycone.`; Oslo `SC L262` `Barwa spada natychmiast: fluorescencja, czerń, biel.`. Materialy rzedu 4: `N01 L12` `Ciepło barw opada o kilka stopni.` (sc. 7-11); `N01 L14` `kamera chłodna, stabilna, statyczna.` (sc. 12-14); `N01 L24` `Ciepła, złocista, nasycona.` (paleta terazniejszosci Warszawy); wstawki medialne: `U03 L88` `Jakość obrazu gorsza o jeden stopień niż główna narracja.`. Wartosci liczbowe (temperatura, nasycenie, ziarno) nie maja zrodla w SC i nie sa decyzja wlasciciela. Wplyw opisu palety i swiatla w prompcie Seedance 2.5 na wynik: BRAK DANYCH w zatwierdzonych badaniach (wyszukanie hasel palet, grading, colour, kolorystyk, korekcj w seedance.md RESEARCH-001, -002, -003 i w zestawieniu zbiorczym R5 nie zwrocilo trafien). Zgodnosc looku ze stanami mapy PSE: RD-K28 (AN3 R-50, R-51). |
| Wariant A | A (PROPOZYCJA). Wlasciciel akceptuje tabele looku proponowana w pakiecie (segment x T x pora x paleta x swiatlo x grade, z jednym zdaniem EN do promptu; wartosci liczbowe to PROPOZYCJA REZYSERSKA) jako look serialu przed pierwszym wsadem. Plusy: (1) jeden dokument sluzy promptom (zdanie EN per segment) i wspolnej korekcji barwnej w montazu (AN3 L-03); (2) opiera sie na trzech paletach z SC (cieple Tor A SC L13, posrednie Tor B SC L23, zimne Oslo SC L262). Minusy: (1) wartosci (temperatura, nasycenie, ziarno, stopien opadania ciepla) nie maja zrodla w SC i sa PROPOZYCJA REZYSERSKA do akceptacji; (2) wplyw opisu palety i swiatla w prompcie Seedance 2.5 na wynik: BRAK DANYCH, wiec akceptacja przed testem moze wymagac poprawek. |
| Wariant B | B (PROPOZYCJA). Wlasciciel dostarcza referencje looku (zdjecia, kadry, opis), a tabela jest do nich dopasowana. Plusy: (1) look zgodny z wizja wlasciciela, a nie z domyslem pakietu; (2) referencje moga zasilic przewodnik wizualny (PK-A02) i paczke referencji (PK-B06). Minusy: (1) wymaga materialow, ktorych w repozytorium nie ma (P2 L110: brak obrazow; RD-P15); (2) opoznia tabele palet i prompty do czasu dostarczenia referencji. |
| Wariant C | C (PROPOZYCJA). Tabela looku jest robocza do testu zerowego (RD-P20); look zatwierdza wlasciciel po obejrzeniu pierwszych klipow. Plusy: (1) akceptacja na obrazie, a nie na opisie; (2) mniejsze ryzyko przerobienia calej tabeli po wygenerowaniu pierwszych klipow. Minusy: (1) pierwsze prompty powstaja na roboczym looku, wiec ewentualne powtorki generacji kosztuja (PK-C03); (2) zalezy od zgody na test zerowy (RD-P20). |
| Wplyw na pakiet i klipy | PK-A02 przewodnik wizualny (tabela palet i swiatla na osi T), PK-A08 przewodnik promptow (zdanie look w prompcie), PK-D03 muzyka, grade i eksport (wspolna korekcja barwna), PK-B01 karta Sceny 1 (paleta Sceny 1, SC L66); klipy: wszystkie klipy odcinka (zdanie look w kazdym prompcie), w tym K01-K08 Sceny 1 |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-P20, RD-K28 (bez wymogu kolejnosci) |
| Decyzje ECHO dotykajace pozycji | DECYZJA ECHO DOTYKA POZYCJI, NIE ROZSTRZYGAJAC JEJ: ECHO-059 `DEC L65` `realizujemy ujecia w OBU stylach, decyzja pozniej` (odczyt Orkiestratora: `DEC L65` `styl A = realistyczny film, styl B = manga/anime`; `DEC L65` `A02 przewodnik wizualny, A03/A05 (wyglad) i A08 (przewodnik promptow) dostaja wariant anime`). Sposob zatwierdzania looku (warianty A, B, C karty) oraz ostateczny wybor stylu (`DEC L65` `ostateczny wybor stylu to pozniejsza decyzja wlasciciela`) zostaja OTWARTE |
| Status | OTWARTA (kontekst: ECHO-059; pytanie karty nierozstrzygniete) |
| Kolejnosc rozstrzygania | 49 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P29 — Jak realizujemy wstawki medialne (T-10, T-7, T-5, T-1): pelny kadr 16:9 z grafika i paskiem dodawanymi w ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q23, R-67, L-04, L-13; ECHO-048 |
| Pytanie | Jak realizujemy wstawki medialne (T-10, T-7, T-5, T-1): pelny kadr 16:9 z grafika i paskiem dodawanymi w montazu, czy klip z ekranem telewizora w kadrze? |
| Kontekst (cytaty) | `U03 L88` `16:9 → kadr telewizyjny z paskiem` (U03) vs `N08 L48` `16:9 z paskiem dolnym` (N08). Wstawki w SC: `SC L351` `WSTAWKA MEDIALNA -- T MINUS 10 DNI`, `SC L1140` `WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ`. Seedance 2.5 przyjmuje jedno ratio na zadanie (`R3S L67` `w 2.5 dla I2V/extend/edit tylko` adaptive); AN3 R-67: `AN3 L681` `Niejasne, czy wstawki`. Czytelnosc tekstu paska generowanego w obrazie: BRAK DANYCH. ROZBIEZNOSC ZRODEL: U03 L88 vs N08 L48 (niska waga). |
| Wariant A | A (PROPOZYCJA). Pelny kadr 16:9 z grafika i paskiem dodawanymi w montazu (tlo lub ujecie z klipu, tekst poza klipem). Plusy: (1) czytelny tekst paska i napisow niezalezny od generowania tekstu w obrazie (BRAK DANYCH); (2) jedno ratio 16:9 dla wszystkich klipow. Minusy: (1) praca montazowa i spojnosc grafiki (PK-D01, RD-P08); (2) wstawka nie ma wygladu ekranu telewizora z samego klipu. |
| Wariant B | B (PROPOZYCJA). Klip z ekranem telewizora w kadrze, pasek i napisy generowane w obrazie. Plusy: (1) wyglad nadawczy (kompresja, artefakty wg N08 L48) bezposrednio z generacji; (2) mniej pracy w montazu. Minusy: (1) czytelnosc tekstu paska w obrazie: BRAK DANYCH; (2) ekran w kadrze zmienia kompozycje wstawki wzgledem pelnego kadru nadawczego (ocena PROPOZYCJA). |
| Wariant C | C (PROPOZYCJA). Hybryda: klip 16:9 z efektem kadru telewizyjnego bez tekstu, pasek i napisy w montazu. Plusy: (1) wyglad nadawczy bez zaleznosci od tekstu w obrazie; (2) tekst pod pelna kontrola montazu. Minusy: (1) dwa elementy do zsynchronizowania w osi czasu (PK-B04); (2) skutecznosc opisu "lekkiej kompresji" w prompcie: BRAK DANYCH. |
| Wplyw na pakiet i klipy | PK-A09 katalog (wstawki), PK-D01 plan montazu, PK-B04 sygnaly, PK-A02 przewodnik wizualny (format wstawek); klipy: wstawki T-10, T-7, T-5, T-1 |
| Blokuje / zalezy od | zalezy od: RD-P08; blokuje: PK-A09 (wstawki), PK-D01 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 50 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

---

## 5. Granice modelu (Seedance 2.5) uzyte w kartach

Kazde twierdzenie o mozliwosciach lub ograniczeniach Seedance 2.5 w tym pliku pochodzi z zatwierdzonych badan RESEARCH-001, -002, -003, -005 (skroty R1S, R2S, R3S, R5; plik i linia) albo jest oznaczone BRAK DANYCH. Pewnosc podana w badaniach: wysoka = odczyt dokumentacji dostawcy; tam, gdzie badania milcza, wpis ma BRAK DANYCH i sposob sprawdzenia. Pozycje nie sa porownaniem z innymi systemami i nie sa rekomendacja (ECHO-027).

| Nr | Granica lub parametr | Wartosc wg badan | Zrodlo (plik, linia) | Pewnosc / uwaga |
|---|---|---|---|---|
| G-M1 | Dlugosc klipu | 2.5: 4-30 s lub auto (-1); flash: 4-30 s; minimum 4 s | `R3S L66` `2.5: 4-30 s lub` ; `R1S L23` `4-30 s, maks. 720p` | wysoka; klip krotszy niz 4 s nie jest wyjsciem modelu (RD-P18) |
| G-M2 | Wariant 2.5 flash | maks. 720p (1080p: "Not supported"), audio tak; obrazy referencyjne 1-10; klatka koncowa: BRAK DANYCH | `R1S L23` `1080p: "Not supported"` ; `R5 L152` `flash niewymieniony` | wysoka; klatka koncowa flash: BRAK DANYCH (RD-P10) |
| G-M3 | Rozdzielczosc | 2.5: 480p, 720p, 1080p, 4k (domyslnie 720p); flash: 480p i 720p | `R3S L65` `(domyslnie 720p)` | wysoka |
| G-M4 | Proporcje | 16:9, 4:3, 1:1, 3:4, 9:16, 21:9, adaptive; w 2.5 w trybach klatek, przedluzania i edycji tylko adaptive | `R3S L67` `w 2.5 dla I2V/extend/edit tylko` | wysoka |
| G-M5 | Klatka startowa i koncowa | 2.5: obie (role first_frame i last_frame); flash: klatka koncowa BRAK DANYCH; tryby klatek, referencji i wlasnego audio wykluczaja sie w jednym zadaniu | `R3S L61` `Seedance 2.5 (obie)` ; `R2S L54` `mutually exclusive scenarios and cannot be mixed` | wysoka; flash: BRAK DANYCH |
| G-M6 | Obrazy referencyjne (spojnosc postaci) | reference_image: 2.5 1-30 obrazow, flash 1-10; prawdziwe twarze tylko przez zasoby asset:// i obejscia | `R3S L62` `Seedance 2.5: 1-30 obrazow, 2.5 flash: 1-10` ; `R3S L29` `nie przyjmuja bezposrednio obrazow/wideo referencyjnych z prawdziwymi twarzami` | wysoka; skutecznosc utrzymania wygladu miedzy klipami: BRAK DANYCH (RD-P15, RD-P16) |
| G-M7 | Wlasny glos (reference_audio) | do 10 klipow, 2-30 s, razem do 30 s; referencja barwy glosu; klatki startowej nie mozna laczyc z reference_audio | `R2S L28` `do 10 klipow, 2-30 s` ; `R2S L30` `klatki startowej nie mozna laczyc z` | wysoka; wplyw polskiej probki glosu na mowe: BRAK DANYCH |
| G-M8 | Jezyki mowy | 11 jezykow (zh, en, es, id, ms, th, ar, pt, vi, ja, ko; nazwy w badaniu po polsku); polskiego nie ma na liscie | `R2S L23` `11: chinski, angielski, hiszpanski` ; `R2S L24` `BRAK DANYCH` | polski: BRAK DANYCH oficjalnie (nie "NIE"); norweski spoza listy |
| G-M9 | Lip-sync | przyklad producenta z promptem "precise lip sync"; poprawnosc ruchu ust dla jezykow spoza listy: BRAK DANYCH | `R2S L46` `precise lip sync` | wysoka dla przykladu; dla polskiego i norweskiego: BRAK DANYCH (RD-P04) |
| G-M10 | Polski w praktyce | zaden dokument rzedu 1 nie wymienia polskiego ani nie stwierdza, ze jest nieobslugiwany; akcent i naturalnosc: BRAK DANYCH | `R2S L42` `zaden dokument rzedu 1 nie wymienia polskiego` | BRAK DANYCH; ECHO-048: glos polski powstaje poza modelem (RD-P04) |
| G-M11 | Mowcy w klipie | co najmniej 2 (przyklady z dwoma mowcami); limit liczbowy nie podany | `R2S L26` `co najmniej 2` | limit: BRAK DANYCH |
| G-M12 | Muzyka i audio | calosc audio: generate_audio false; sama muzyke wylacza sie zdaniem w prompcie ("no BGM"); osobnego parametru wylaczenia samej muzyki brak; dostawca opisuje przypadki, gdy zakaz BGM nie dziala w pelni | `R2S L27` `no BGM` ; `R2S L27` `zastrzezenie: dostawca opisuje przypadki, gdy zakaz BGM nie dziala w pelni` ; `R3S L64` `Brak osobnego parametru wylaczenia samej muzyki` | wysoka; skutecznosc zdania w naszych scenach: BRAK DANYCH (test, RD-P20) |
| G-M13 | Przedluzanie klipu | tak: tryb extend z wideo wejsciowym, laczna dlugosc wideo wejsciowych 2.5 do 30 s, ratio tylko adaptive; ciaglosc audio i obrazu deklarowana przez dostawce | `R3S L63` `Laczna dlugosc wideo wejsciowych: 2.5 <= 30 s` ; `R2S L31` `seamless visual and audio continuity` | wysoka (deklaracja dostawcy); wynik na naszych kadrach: BRAK DANYCH |
| G-M14 | Seed | parametr seed istnieje; ten sam seed daje wyniki podobne, bez gwarancji identycznosci | `R3S L68` `bez gwarancji identycznosci` | wysoka |
| G-M15 | Klatki na sekunde | 24 fps; jedna klatka = 41,667 ms (1000 ms / 24, wartosc wyliczona) | `R1S L27` `Frame rate = 24 fps` ; ECHO-048 (`DEC L54` `24 fps`) | wysoka; siatka klatek wobec osi w ms: RD-P14 |
| G-M16 | Limit dlugosci pola promptu | BRAK DANYCH w zatwierdzonych badaniach (wyszukanie hasel o limicie promptu w docs/research nie zwrocilo trafien) | brak wpisu | sprawdzic w dokumentacji dostawcy lub testem przed dlugimi promptami (ECHO-038 pkt 3) |
| G-M17 | Precyzja czasu zdarzen | BRAK DANYCH: badania nie opisuja parametru czasu zdarzenia (kwestia, dzwiek); synchronizacja AV to deklaracja dostawcy | `P2 L6` `plan i kryterium kontroli, a nie gwarancja generatora` | os w ms = plan i kryterium kontroli (ECHO-046); precyzje daje montaz i weryfikacja |
| G-M18 | Dlugie klipy, dryf postaci, ciecia | BRAK DANYCH: zatwierdzone badania nie zawieraja relacji o dryfie postaci i niechcianych cieciach w dlugich klipach Seedance 2.5 | brak wpisu | sprawdzenie: test zerowy i test dlugiego klipu (RD-P20) |
| G-M19 | Ruch kamery | BRAK DANYCH: skutecznosc opisu ruchu kamery w prompcie niezweryfikowana (plan PROD-002, niesprawdzony testem) | brak wpisu | sprawdzenie: test zerowy (RD-P20) |
| G-M20 | Wynik i ostatnia klatka | adres wyniku wazny 24 h; opcja return_last_frame zwraca adres ostatniej klatki (24 h) do lancuchowania klipow | `R3S L41` `wazny 24 h` ; `R3S L41` `URL ostatniej klatki (24 h)` | wysoka; wybor drogi: RD-P12 |
| G-M21 | Koszt 1 min | 2.5 przy 1080p: 34,12 USD; flash przy 720p: 9,07 USD; dane badania, nie rekomendacja | `R1S L18` `34,12 USD @1080p` ; `R1S L23` `9,07 USD/min @720p` | wysoka (cennik dostawcy z badania) |
| G-M22 | Filtry tresci i realistyczne twarze | zadne badanie nie opisuje filtrow tresci dla scen tego odcinka; prawdziwe twarze: G-M6 | brak wpisu (filtry); `R3S L29` `nie przyjmuja bezposrednio obrazow/wideo referencyjnych z prawdziwymi twarzami` | BRAK DANYCH o filtrach; wyniki tematu ECHO-023 nie sa wejsciem rejestru (RD-P11) |
| G-M23 | Zadania rownolegle | konto indywidualne: 3 zadania rownolegle | `R1S L59` `3 zadania rownolegle` | wysoka; wplyw na plan prob: RD-P10 |
| G-M24 | Droga uruchomienia | API REST ModelArk: tak; oficjalne CLI arkcli: tak; oficjalny serwer MCP: nie istnieje (serwery spoza dostawcy: rzad 4) | `R3S L20` `Video Generation API` ; `R3S L79` `Ark CLI is the official command-line tool for BytePlus ModelArk` ; `R3S L92` `Oficjalny serwer MCP Seedance: NIE ISTNIEJE` | wysoka; wybor drogi: RD-P12 |
| G-M25 | Prog aktywacji | BytePlus: saldo powyzej 30 USD lub plan albo pakiet o tej wartosci; Volcengine: 200 CNY | `R3S L25` `If you are verified to use Pay by Credits` ; `R3S L22` `200 CNY` | wysoka; budzet: RD-P10, RD-P12 |

---

## 6. Kadry bez postaci i przejscia (ECHO-041)

### 6.1 Podstawa i zasada

ECHO-041 (`DEC L47` `kadry bez postaci`): pakiet ma zachowac kadry bez postaci i rozne przejscia, ktore nadaja filmowi realny wyglad; kadry uzupelniajace spoza scenariusza sa PROPOZYCJA REZYSERSKA i nie zmieniaja kanonu (G2, G3). Ta sekcja ma dwie funkcje: (a) zebrac decyzje wymagane do kadrow uzupelniajacych (RD-P21, RD-P22, RD-P23: czy dopuszczamy kadry spoza scenariusza, w jakiej ilosci, kto je zatwierdza) jako pytania ABC; (b) wskazac, ktore kadry bez postaci i przejscia sa JUZ w scenariuszu i od ktorych decyzji z rejestru zaleza. Kadr bez postaci = bez postaci fabularnych z obsady; statysci i tlo (przechodnie, tlum bez twarzy) moga byc w kadrze (wg SC L68-L70, U03 L8).

Stan po ECHO-061: RD-P21, RD-P22 i RD-P23 sa ROZSTRZYGNIETE (odpowiedz wlasna wlasciciela, `DEC L67` `nie pytasz się mnie`); karty w sek. 6.2 zachowuja pytania i warianty jako zapis, a pole "Rozstrzygniecie" podaje, co wlasciciel odpowiedzial i co zostaje otwarte. Funkcja (a) tej sekcji jest wiec historyczna; funkcja (b) i tabele 6.3-6.5 obowiazuja bez zmian. Kadry uzupelniajace spoza scenariusza sa oznaczane WYPELNIENIE i PROPOZYCJA REZYSERSKA (sek. 0.3); nie wprowadzaja nowych faktow kanonu.

Wzorce wykonania w Seedance 2.5 uzyte w tabelach (podstawa: sek. 5):

| Wzorzec | Opis | Podstawa |
|---|---|---|
| W-A | zadanie tylko z promptem (bez klatek i bez obrazow referencyjnych): kadr bez postaci; dlugosc 4-30 s; ruch kamery opisany w prompcie; dzwiek: ambient z promptu i zdanie wylaczajace muzyke ("no BGM") | G-M1, G-M12, G-M19; `R3S L59` `TAK — wszystkie modele`; `R2S L48` `No BGM; generate only environmental sounds and action sounds` |
| W-B | klatka startowa (first_frame), opcjonalnie koncowa (last_frame): kadr budowany z istniejacej klatki (np. ostatnia klatka poprzedniego klipu albo plansza lokacji); w tym trybie bez obrazow referencyjnych (tryby wykluczaja sie), wiec bez postaci | G-M5, G-M20; `R2S L54` `mutually exclusive scenarios and cannot be mixed` |
| W-C | tekst, grafika ekranu, mapa, pasek: realizacja w montazu (nie w klipie), z zakazem napisow w prompcie klipu ("no subtitles"), albo osobny test czytelnosci tekstu w obrazie | G-M22 (brak danych), RD-P08; `R2S L48` `no subtitles` |
| W-M | przejscie (CUT, DISSOLVE, czern, most dzwiekowy): operacja montazowa, nie generowana przez model; ciaglosc miedzy klipami przez klatke startowa = ostatnia klatka poprzedniego klipu albo przez przedluzanie (extend) | G-M5, G-M13, G-M20 |

Wszystkie opisy EN do promptow w tabelach to PROPOZYCJA (G2); kanon polski bez zmian. Odnosniki do osi czasu Sceny 1: PROD-002 sek. 4 (K01 0-9000 ms, K03 15000-18000 ms, K08 70000-75000 ms).

### 6.2 Decyzje wymagane do kadrow uzupelniajacych (pytania ABC)

#### RD-P21 — Czy dopuszczamy kadry uzupelniajace spoza scenariusza (establishing, detale, kadry przejsciowe, puste kadry, ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | ECHO-041; AN3 L-07, L-08 (spis przejsc); P2 sek. 7 poz. 12; SCN S-D7, S-U8, S-U9 |
| Pytanie | Czy dopuszczamy kadry uzupelniajace spoza scenariusza (establishing, detale, kadry przejsciowe, puste kadry, atmosfera, przebitki)? |
| Kontekst (cytaty) | `DEC L47` `kadry bez postaci` (ECHO-041: kadry uzupelniajace spoza scenariusza sa PROPOZYCJA REZYSERSKA i nie zmieniaja kanonu, G2, G3). W scenariuszu jest juz kilkanascie kadrow bez postaci (sekcja 6.3: np. `SC L122` `Kamera zostaje na pustym murku przez chwilę.`, `SC L286` `Wychodzi. Kamera zostaje przy pustym boksie.`, `SC L1169` `Ulice Warszawy. Puste. Jeden pies bez smyczy.`, `SC L1254` `Gazowiec wychodzi z kadru`). PROD-002 ma w osi czasu kilka kadrow ze scenariusza i rozpiski (pusty murek, insert swetra, ujecie z gory). Wariant rozszerzenia Sceny 1 do ok. 210 s klipami miejskimi to P2 sek. 7 poz. 12 (RD-P02). |
| Wariant A | A (PROPOZYCJA). Nie: tylko kadry bez postaci wprost wynikajace z tekstu SC (sekcja 6.3, wpisy z SC), bez dodatkowych. Plusy: (1) zero nowej tresci poza SC (G2, G3); (2) najmniejsza liczba klipow i najnizszy koszt. Minusy: (1) film moze wygladac "teatralnie" (ECHO-041 chce realnego wygladu); (2) luki w SC (np. przejscia 2-P1, P1-3, 3-4) zostaja bez kadru laczacego. |
| Wariant B | B (PROPOZYCJA). Tak, w obrebie typow z ECHO-041, kazdy kadr jako PROPOZYCJA REZYSERSKA zatwierdzany osobno. Plusy: (1) realny wyglad filmu przy kontroli kazdego dodatku; (2) zgodne z ECHO-041 (typologia kadrow). Minusy: (1) wiecej decyzji do podjecia przez wlasciciela (RD-P23); (2) kazdy dodatek wydluza metraz (RD-P01). |
| Wariant C | C (PROPOZYCJA). Tak, szeroko: katalog kadrow (PK-A09) zatwierdzany zbiorczo, wlasciciel odrzuca pojedyncze pozycje. Plusy: (1) najszybsza droga do pelnego katalogu; (2) jedna sesja decyzyjna. Minusy: (1) ryzyko dodania zbyt wielu elementow spoza SC (G3); (2) trudniej utrzymac metraz i koszt (RD-P01, PK-C03). |
| Wplyw na pakiet i klipy | PK-A09 katalog ujec uzupelniajacych i przejsc (zakres), PK-B07 kadry uzupelniajace Sceny 1, PK-D01 plan montazu, PK-C03 budzet; klipy: kadry bez postaci w calym odcinku, ze Scena 1 wlacznie |
| Blokuje / zalezy od | zalezy od: RD-P01; blokuje: RD-P02, RD-P22, RD-P23, PK-A09, PK-B07; powiazana z: RD-K28 (bez wymogu kolejnosci) |
| Rozstrzygniecie | odpowiedz wlasna wlasciciela (nie litera A, B ani C): tak, dopuszczamy kadry uzupelniajace (wypelnienia), wlasciciel ich nie zatwierdza, przygotowuje je Operator; warunek: `DEC L67` `Muszą mieścić się w kontekście i być powiązane z daną sceną.` Odpowiedz zgadza sie z ta czescia wariantow B i C, ktora mowi "tak", i nie jest wariantem A (nie). Odczyt Orkiestratora w tym wpisie (do sprostowania): `DEC L67` `oznaczam je w plikach etykieta WYPELNIENIE` oraz `DEC L67` `nie wprowadza nowych faktow kanonu ani nowych postaci/wydarzen`. |
| Co zostaje otwarte | rejestr zachowuje oznaczenie PROPOZYCJA REZYSERSKA dla kadrow spoza SC (ECHO-041, legenda 0.3) i dodaje etykiete WYPELNIENIE (ECHO-061); ilosc: RD-P22; zatwierdzanie: RD-P23; konkretne wypelnienia powstaja w plikach scen i w tabeli zbiorczej, nie w rejestrze (sek. 6.3 zostaje zapisem kadrow z SC i propozycji) |
| Status | ROZSTRZYGNIETA (ECHO-061): `DEC L67` `Wypełnienia sam przygotowujesz, nie pytasz się mnie.` |
| Kolejnosc rozstrzygania | - (podjeta, ECHO-061; karta zachowana jako zapis wariantow i kontekstu) |

#### RD-P22 — W jakiej ilosci dopuszczamy kadry uzupelniajace spoza scenariusza (limit na sekwencje, na minute ekranowa, ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | ECHO-041; SCN S-U8 (rytm uzycia jako PROPOZYCJA); P2 sek. 7 poz. 12 |
| Pytanie | W jakiej ilosci dopuszczamy kadry uzupelniajace spoza scenariusza (limit na sekwencje, na minute ekranowa, czy limit czasu)? |
| Kontekst (cytaty) | Zadne zatwierdzone badanie ani decyzja ECHO nie podaje liczby; liczby ponizej to PROPOZYCJA REZYSERSKA (BRAK DANYCH o rytmie uzycia dla tego serialu). Przyklad rozmiaru: wariant PROD-002 z ok. 6 klipami miejskimi po 20-25 s (P2 sek. 7 poz. 12, ok. 135 s dodatkowego czasu w Scenie 1). |
| Wariant A | A (PROPOZYCJA). Do jednego kadru bez postaci na sekwencje (scene, blok przeszlosci lub wstawke). Plusy: (1) prosta zasada do weryfikacji (22 sekwencje E01 wg SCN S-U8); (2) male zwiekszenie metrazu. Minusy: (1) moze byc za malo dla scen dlugich (np. P3 ok. 5 min); (2) nie rozroznia miejsc o roznej potrzebie (sc. 1 vs wstawki). |
| Wariant B | B (PROPOZYCJA). Jeden do dwoch kadrow na minute ekranowa (PROPOZYCJA REZYSERSKA). Plusy: (1) proporcjonalne do czasu sceny; (2) rytm filmowy zalezny od metrazu (RD-P01). Minusy: (1) liczba do zatwierdzenia, nieoparta na zrodle (BRAK DANYCH); (2) dluga scena dostaje wiele dodatkow. |
| Wariant C | C (PROPOZYCJA). Bez limitu liczbowego, limit czasu: kadry uzupelniajace do ustalonego procentu czasu odcinka (procent do podania przez wlasciciela). Plusy: (1) kontrola nad metrazem i kosztem; (2) swoboda rozmieszczenia. Minusy: (1) wymaga decyzji o procencie (PROPOZYCJA, BRAK DANYCH); (2) trudniejszy audyt zgodnosci. |
| Wplyw na pakiet i klipy | PK-A09 (rytm uzycia), PK-B07, PK-C03 budzet (liczba sekund i klipow), PK-D01; klipy: kadry bez postaci (koszt wg ceny za sekunde z R1S L18, G-M21; klip trwa min. 4 s, G-M1) |
| Blokuje / zalezy od | zalezy od: RD-P01, RD-P21; blokuje: brak |
| Rozstrzygniecie | odpowiedz wlasna wlasciciela (nie litera A, B ani C): wlasciciel nie ustala limitu liczbowego, procentu ani rytmu wypelnien i nie chce byc o to pytany; ilosc wynika z kontekstu sceny (`DEC L67` `Muszą mieścić się w kontekście i być powiązane z daną sceną.`). Odczyt Orkiestratora w tym wpisie (do sprostowania): luki wzgledem celu metrazu wypelnia sie wypelnieniami (`DEC L67` `luki czasu (Scena 1: 84 s z 210 s; E01: 22:12 min w ujeciach wobec ok. 59-60 min) wypelniam ujeciami wypelniajacymi`). Zadna z liczb wariantow A, B i C nie zostala wybrana. |
| Co zostaje otwarte | brak limitu liczbowego w decyzji wlasciciela (to nie jest BRAK DANYCH w badaniach, tylko brak limitu); kontrola ilosci przez cel metrazu E01 (RD-P01, ECHO-058); koszt generowania wypelnien w budzecie (PK-C03) |
| Status | ROZSTRZYGNIETA (ECHO-061): `DEC L67` `Wypełnienia sam przygotowujesz, nie pytasz się mnie.` |
| Kolejnosc rozstrzygania | - (podjeta, ECHO-061; karta zachowana jako zapis wariantow i kontekstu) |

#### RD-P23 — Kto zatwierdza kadry uzupelniajace spoza scenariusza: wlasciciel kazdy, wlasciciel katalog a kontrola jakosci ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | ECHO-041; ECHO-003; G2, G3 |
| Pytanie | Kto zatwierdza kadry uzupelniajace spoza scenariusza: wlasciciel kazdy, wlasciciel katalog a kontrola jakosci pojedyncze, czy operator pakietu te zgodne z tekstem SC? |
| Kontekst (cytaty) | G3: `DEC L9` `wylacznie w raporcie` i granica G3 w WT: `WT L25` `Kanon (postacie, fakty, os czasu) rozstrzyga wylacznie wlasciciel`; ECHO-041: kadry spoza SC to PROPOZYCJA REZYSERSKA (DEC L47). ECHO-044 pkt 3 (ODCZYT Orkiestratora, nie odpowiedz wlasciciela na to pytanie): `DEC L50` `PROPOZYCJA REZYSERSKA do Twojej akceptacji`. Kadry wynikajace z tekstu SC (sekcja 6.3) nie zmieniaja kanonu. |
| Wariant A | A (PROPOZYCJA). Wlasciciel zatwierdza kazdy kadr spoza SC pojedynczo. Plusy: (1) pelna kontrola kanonu (G3); (2) brak niespodzianek w montazu. Minusy: (1) wiele drobnych decyzji (kazdy kadr = pytanie); (2) spowalnia fale PAKIET-023 i -024. |
| Wariant B | B (PROPOZYCJA). Wlasciciel zatwierdza katalog zasad (typy, rytm), a pojedyncze kadry zgodne z katalogiem przechodza kontrole jakosci wg checklisty (PK-C02). Plusy: (1) mniej decyzji niz w A przy zachowaniu granicy G3 dla zasad; (2) powtarzalna kontrola. Minusy: (1) kontrola jakosci musi znac granice kanonu (PK-C02, wymaga checklisty); (2) kadr z drobnym faktem fikcji moze przejsc niezauwazony. |
| Wariant C | C (PROPOZYCJA). Operator pakietu zatwierdza kadry wynikajace z SC, wlasciciel tylko te spoza SC. Plusy: (1) szybka praca nad kadrami z SC (sekcja 6.3); (2) wlasciciel widzi tylko prawdziwe wyjatki. Minusy: (1) Evaluator pakietu nie ma pelnej wiedzy o ewentualnych zmianach kanonu; (2) granica "z SC / spoza SC" bywa sporna (np. KB-11: okno bez Very). |
| Wplyw na pakiet i klipy | PK-A09, PK-B07, PK-C02 kontrola jakosci, PK-E02 wersje i plan testow; klipy: kadry bez postaci w calym odcinku |
| Blokuje / zalezy od | zalezy od: RD-P21; blokuje: brak |
| Rozstrzygniecie | odpowiedz wlasna wlasciciela (nie litera A, B ani C): wlasciciel NIE zatwierdza ani pojedynczych wypelnien, ani ich katalogu (`DEC L67` `nie pytasz się mnie`); przygotowuje je Operator. Wczesniejszy odczyt Orkiestratora `DEC L50` `PROPOZYCJA REZYSERSKA do Twojej akceptacji` (ECHO-044, sek. 1.2) jest starszy i nie byl odpowiedzia wlasciciela na to pytanie. |
| Co zostaje otwarte | kto kontroluje wypelnienia poza wlascicielem: wpis tego nie okresla (BRAK DANYCH w ECHO); w procesie kryteria S-D2 (brak nowych faktow kanonu) i S-D7 (kadry bez postaci, oznaczenie PROPOZYCJA REZYSERSKA) obowiazuja dla kazdego pliku pakietu; checklista kontroli wypelnien (sek. 11 poz. 11) jest technika, nie decyzja |
| Status | ROZSTRZYGNIETA (ECHO-061): `DEC L67` `Wypełnienia sam przygotowujesz, nie pytasz się mnie.` |
| Kolejnosc rozstrzygania | - (podjeta, ECHO-061; karta zachowana jako zapis wariantow i kontekstu) |

### 6.3 Kadry bez postaci

Legenda typow (z ECHO-041): establishing (otwierajacy i ustanawiajacy miejsce), detal/insert (rekwizyt), przejsciowy (ulica, drzwi, okno, ekran), pusty kadr po wyjsciu postaci, atmosfera (miasto, pogoda, tlum bez twarzy), przebitka (cutaway). Kolumna "zrodlo" rozroznia: SC (jest w scenariuszu), U03/U05/U06 (dokumenty produkcyjne rzedu 4), PROPOZYCJA REZYSERSKA (spoza SC).

| ID | Typ | Zrodlo (cytat, miejsce) | Opis do promptu (EN, PROPOZYCJA) | Rola narracyjna | Miejsce uzycia | Wykonanie w Seedance 2.5 | Decyzje zalezne |
|---|---|---|---|---|---|---|---|
| KB-01 | establishing | SC: `SC L68` `Tramwaj na Nowym Świecie` ; U03: `U03 L8` `Ujęcie z góry — tramwaj na Nowym Świecie` | Aerial establishing shot of Nowy Swiat in Warsaw descending to street level, a yellow tram, a mixed crowd, no named characters | miejsce i czas: zwykly ranek, swiat dziala | Scena 1, K01 (0-9000 ms), PROD-002 sek. 5.1 | W-A (tylko prompt, 9 s); ruch kamery w prompcie (zejscie z gory); bez obrazow referencyjnych postaci | RD-P02, RD-K15 (znaki tramwaju) |
| KB-02 | pusty kadr po wyjsciu | SC: `SC L122` `Kamera zostaje na pustym murku przez chwilę.` + `SC L123` `Świat trwa. Ciepło. Kompletność.` ; U03: `U03 L14` `Pusty murek po wyjściu obojga` | Static wide shot of an empty low stone wall in front of a university building, the street carries on behind it | czas i oddech: swiat trwa po wyjsciu postaci | Scena 1, K08 (70000-75000 ms) | W-B (first_frame = plansza pustego murka, kamera statyczna); bez obrazow referencyjnych postaci | RD-P02 (przejscie do sc. 2 to PR-01, tabela 6.4) |
| KB-03 | detal/insert (rekwizyt) | SC: `SC L73` `z nadrukiem dinozaura w okularach` ; U05: `U05 L24` `INSERT na nadruk gdy Karolina patrzy z uśmiechem` | Extreme close-up of a bright yellow knitted sweater with a cartoon dinosaur print (glasses per decision) | symbol: sweter to Michal; wraca w sc. 10 i 14 | Scena 1, K03 (15000-18000 ms) | plan PROD-002 (historyczny, pod Kling 4.0): klip K03 z referencja wideo i obrazem nadruku (P2 sek. 4.1); w Seedance 2.5: W-B (klatka startowa z nadrukiem swetra) albo obrazy referencyjne (G-M6, RD-P16); klip min. 4 s (G-M1, RD-P18) | RD-K17, RD-P18, RD-P16 |
| KB-04 | detal/insert | SC: `SC L154` `żółta teczka` + `SC L158` `Marta odkłada teczkę do szafy` ; U05: `U05 L12` `teczka leży na biurku zakryta papierami` | Close-up of a hard yellow folder lying flat on a desk, half covered with papers | symbol: zycie prywatne Marty; zasiew E02 i E03 | sc. 2 (poza Scena 1) | W-A lub W-B z plansza biurka; bez obrazow referencyjnych postaci | RD-K19, RD-K08 |
| KB-05 | przebitka/insert | SC: `SC L582` `Tylko raz -- przez jedną sekundę -- patrzy na szafę` + `SC L583` `gdzie leży żółta teczka.` ; U05: `U05 L13` `INSERT na drzwi szafy` | Insert of a closed office cupboard door in a control room, then back to the room | napiecie po wiadomosci o Aresie IV | sc. 6 po SC L582 | W-A (static); bez obrazow referencyjnych postaci | RD-K03, RD-K08, RD-K19 (czy szafa wraca w sc. 14: U05 L14) |
| KB-06 | establishing | SC: `SC L131` `Ogromna sala operacyjna` ; U03: `U03 L20` `SZEROKIE UJĘCIE całej sali operacyjnej PSE` | Wide shot of a large power-grid control room: rows of consoles, a wall display with a green map, people at work | miejsce, normalnosc infrastruktury | sc. 2 (otwarcie) | W-A, statysci kobiety i mezczyzni (N08 L34 wg AN3 L-12); bez obrazow referencyjnych postaci | RD-K15 (PSE), RD-K22 (epizody) |
| KB-07 | detal/ekran (mapa PSE, stany) | SC: `SC L1042` `Mapa za nią -- więcej pomarańczowych punktów niż tydzień temu.` ; `SC L1201` `Mapa za nią prawie cała pomarańczowa.` ; U05: `U05 L67` `INSERT na mapę: zielona, spokojna` i `U05 L70` `Trzy czerwone punkty pulsują` | Close-up of a wall display with a network map: green, then orange, then orange with red points | uplyw czasu i skala katastrofy | sc. 2, 5, 11, 14 | W-C (mapa i punkty w montazu) lub W-A; stany mapy sprzeczne w dokumentach (AN3 R-50, R-51) | RD-P08, RD-K23, RD-K28 (plan stanow mapy PSE) |
| KB-08 | pusty kadr po wyjsciu + detal | SC: `SC L286` `Wychodzi. Kamera zostaje przy pustym boksie.` + `SC L287` `Fiolka jest pusta.` ; U03: `U03 L38` `Pusty boks laminarny` | Static shot of an empty laminar flow cabinet in a BSL-4 laboratory, an empty vial on the bench | czyn nieodwracalny, cisza | sc. 3 (koniec) | W-A lub W-B, kamera statyczna; bez obrazow referencyjnych postaci | RD-K04, RD-P11 |
| KB-09 | detal/insert | SC: `SC L276` `Zasłania obiektyw` ; U05: `U05 L47` `INSERT na kamerę przemysłową` | Close-up of a ceiling security camera with a small yellow sticky note over the lens | plan Very: slepa kamera | sc. 3 | W-A, bez obrazow referencyjnych postaci (reka Very to postac, wiec PROPOZYCJA: sam obiektyw z karteczka, bez reki) | RD-K04 |
| KB-10 | detal/ekran (tekst) | SC: `SC L273` `krzywa wzrostu` ; `SC L919` `Jedno słowo: "Adam."` | Close-up of a hand-drawn growth curve on a wall, a single handwritten word below it | symbol i klamra: "Adam" | sc. 3 i P4 | W-C lub W-A (czytelnosc tekstu w obrazie: BRAK DANYCH) | RD-P08, RD-H02 |
| KB-11 | atmosfera (okno, noc, deszcz) | SC: `SC L831` `Oslo w nocy -- spokojne, nieświadome` ; `SC L898` `Oslo w deszczu. Jej miasto. Jej okno.` | Empty window view over Oslo at night, rain on the glass, no people (PROPOZYCJA: wykonanie bez Very) | miejsce, samotnosc, czas | sc. 8 (koniec), P4 | W-A, bez obrazow referencyjnych postaci; wersja bez postaci = PROPOZYCJA REZYSERSKA | RD-K12 (epoka), RD-P21, RD-P22, RD-P23 |
| KB-12 | atmosfera | SC: `SC L1169` `Ulice Warszawy. Puste. Jeden pies bez smyczy.` | Empty street in Warsaw, one dog without a leash, no people | koniec swiata: Zero Day | sc. 14 (montaz) | W-A, bez obrazow referencyjnych postaci | RD-K19, RD-P06 |
| KB-13 | pusty kadr / przebitka | SC: `SC L1172` `Osiemdziesiąt procent stanowisk pustych.` + `SC L1173` `Zostawione kubki. Krzesło przewrócone.` | Control room with most workstations empty, abandoned mugs, an overturned chair | skutek: puste stanowiska | sc. 14 (montaz) | W-A, bez obrazow referencyjnych postaci; liczba pustych miejsc sprzeczna (AN3 R-52) | RD-K22, RD-P06 |
| KB-14 | ekran/mapa swiata | SC: `SC L1162` `Mapa świata. Pomarańczowa -- od brzegów ku środkowi.` + `SC L1163` `sygnał syreny alarmowej` | World map turning orange from the edges toward the centre, first red points, distant siren | skala globalna | sc. 14 (poczatek) | W-C (mapa w montazu) lub W-A; syreny jako ambient | RD-P06, RD-P08 |
| KB-15 | establishing (sc. 15, UJECIE 1) | SC: `SC L1234` `UJĘCIE 1 -- bardzo szeroko, z góry.` + `SC L1238` `Żadnej sylwetki na pokładzie` | Very wide aerial shot of a large LNG carrier on flat steel-grey water at dawn, mist, a wake, nobody on deck | groza spokojna; maszyna plynie dalej | sc. 15, UJECIE 1 (SC L1234) | W-A (tylko prompt); bez obrazow referencyjnych postaci | RD-K14, RD-P11 |
| KB-16 | detal (sc. 15, UJECIE 3) | SC: `SC L1248` `Na pulpicie miga czerwona lampka -- w pustkę. Ekran nawigacji:` + `SC L1251` `GAZOPORT` | Close-up of an empty ship bridge console, a red light blinking, a navigation screen | nikt tego nie czyta | sc. 15, UJECIE 3 (SC L1248) | W-A; tekst ekranu w montazu (W-C) | RD-K14, RD-P08 |
| KB-17 | przebitka/koniec (sc. 15, UJECIE 4) | SC: `SC L1254` `Gazowiec wychodzi z kadru, dziób wycelowany w cienką kreskę lądu na` + `SC L1258` `Cisza trzyma się dłużej, niż jest wygodnie.` | The carrier leaves the frame, bow toward a thin line of land and terminal lights; silence | koniec odcinka | sc. 15, UJECIE 4 (SC L1254) | W-A | RD-K14, RD-K19, RD-P07 |
| KB-18 | establishing zewnetrzny | PROPOZYCJA REZYSERSKA; odniesienie: `SC L293` `SZPITAL BIELAŃSKI` | Exterior of a hospital building in the morning, ambulances, no named characters | miejsce przed sc. 4 | przed sc. 4 | W-A; realna nazwa instytucji: RD-K15 | RD-P21, RD-P22, RD-P23, RD-K15 |
| KB-19 | pusty kadr po wyjsciu | PROPOZYCJA REZYSERSKA; odniesienie: `SC L1137` `Nie odwraca się.` | Empty hospital corridor at dawn, the sound of footsteps fading | oddech po stracie; czas | po sc. 13 | W-A lub W-B (klatka startowa z ostatniej klatki korytarza) | RD-P21, RD-P22, RD-P23, RD-K06 |
| KB-20 | establishing zewnetrzny | PROPOZYCJA REZYSERSKA; odniesienie: `SC L258` `INT. LABORATORIUM BIOSAFETY LEVEL 4, OSLO -- TERAŹNIEJSZOŚĆ` | Exterior of a cold modern research building in Oslo, dusk, no people | miejsce przed sc. 3 (zimny kontrast po SMASH CUT) | przed sc. 3 | W-A | RD-P21, RD-P22, RD-P23, RD-K18 |

Wpisy KB-01..KB-17 wynikaja z tekstu SC (z kontrolnym odniesieniem do rozpiski, U03 i U05); KB-11 (okno bez postaci), KB-18, KB-19, KB-20 sa PROPOZYCJA REZYSERSKA i zaleza od RD-P21. Zadne kadry uzupelniajace dla Sceny 1 poza K01, K03 i K08 z PROD-002 nie sa tu planowane (to zakres PK-B07, S-U9); rejestr podaje tylko decyzje, od ktorych zalezy ich powstanie (RD-P02 wariant B, RD-P21, RD-P22, RD-P23).

### 6.4 Przejscia

Typy z ECHO-041: CUT, SMASH CUT, DISSOLVE, HARD CUT TO BLACK, match cut, mosty dzwiekowe L/J. Przejscia sa operacjami montazowymi (W-M); Seedance 2.5 dostarcza klipy. Dlugosc przenikania DISSOLVE i dokladne czasy mostow dzwiekowych w ms: BRAK DANYCH w zrodlach (AN3 L-08), do ustalenia w PK-A09 i PK-D01.

| ID | Typ | Para (od -> do) | Uzasadnienie (zrodlo) | Wykonanie | Dzwiek | Decyzje zalezne |
|---|---|---|---|---|---|---|
| PR-01 | CUT | sc. 1 -> sc. 2 | `U06 L16` `SCENA 1 → SCENA 2` ; pusty murek (`SC L122` `Kamera zostaje na pustym murku przez chwilę.`) -> sala PSE (`SC L127` `INT. CENTRUM DYSPOZYTORSKIE PSE, WARSZAWA -- TO SAMO RANO`) | W-M: ostatnia klatka K08 (pusty murek), pierwsza sc. 2 = szerokie ujecie sali (KB-06) | ambient miasta konczy sie na cieciu, ambient sali zaczyna (przenikanie 250 ms wg PROD-002 sek. 6 krok 11) | RD-P02, RD-K15 |
| PR-02 | CUT (typ PROPOZYCJA REZYSERSKA; U06 nie opisuje tej pary) | sc. 2 -> P1 (kolejnosc SC) | `SC L177` `BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ` ; kontrast barwy: `SC L185` `Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa.` | W-M: twarde ciecie, zmiana temperatury barwy; napis P1 w montazu lub obrazie (RD-P08) | zmiana ambientu: PROPOZYCJA REZYSERSKA (ms: BRAK DANYCH) | RD-K18, RD-P08, RD-K12 |
| PR-03 | SMASH CUT | sc. 2 -> sc. 3 (wariant kolejnosci materialow) | `U06 L24` `SCENA 2 → SCENA 3` ; `SC L261` `Pierwsze zimne ujęcie w całym odcinku.` | W-M: bez przejscia, uderzajaca zmiana temperatury barwnej | cisza zamiast miejskiego halasu, szum wentylacji (`SC L263` `Cisza zamiast miejskiego hałasu. Szum wentylacji.`) | RD-K18 (wariant B) |
| PR-04 | DISSOLVE | sc. 3 -> P1 (wariant kolejnosci materialow) | `U06 L31` `SCENA 3 → SCENA P1` ; napis `SC L186` `WARSZAWA. 40 LAT WCZEŚNIEJ` [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] | W-M: powolne przenikanie klipow (zakladka); dlugosc w ms: BRAK DANYCH | szum wentylacji przechodzi w ambient korytarza | RD-K18, RD-K12 |
| PR-05 | DISSOLVE | sc. 5 -> P2 | `U06 L59` `SCENA 5 → SCENA P2` ; `SC L410` `Marta patrzy przez chwilę przed siebie` | W-M; napis P2 wg SC L431 (U06 L63 ma stary napis: RZ-04) | ambient PSE -> cisza laboratorium (ms: BRAK DANYCH) | RD-K05, RD-K12, RD-P08 |
| PR-06 | DISSOLVE | wstawka T-7 -> P3 | `U06 L81` `WSTAWKA T-7 → SCENA P3` ; ekran telefonu `SC L600` `Kadr: telefon Karoliny. Wiadomość od Michała, godzina 18:23:` | W-M: ekran telefonu (W-C) przenika w korytarz UW; napis wg SC L615 (U06 L85 ma stary: RZ-05) | dzwiek ekranu telefonu -> cisza korytarza (PROPOZYCJA) | RD-K23, RD-P08, RD-K12 |
| PR-07 | most dzwiekowy (L/J) | sc. 11 -> sc. 12 | `U06 L141` `Rozważyć SOUND BRIDGE` ; U06 L138 | W-M (montaz dzwieku): beep monitora EKG wchodzi pod koniec sc. 11 | beep EKG: start ms BRAK DANYCH (do PK-B04); rytm i moment milkniecia w sc. 12 | RD-K06, RD-P03 |
| PR-08 | CUT | sc. 12 -> sc. 13 | `U06 L145` `SCENA 12 → SCENA 13` ; `SC L1103` `Monitor bije. Bije. Bije.` -> `SC L1106` `SCENA 13` | W-M: ciecie po ostatnim uderzeniu monitora; smierc nie jest pokazana | milknacy monitor (ms: BRAK DANYCH) | RD-K06, RD-K23 |
| PR-09 | CUT (dwa) | sc. 13 -> wstawka T-1 -> sc. 14 | `U06 L152` `SCENA 13 → WSTAWKA T-1` ; `U06 L158` `WSTAWKA T-1 → SCENA 14 (ZERO DAY)` | W-M: twarde ciecia; wstawka w kadrze telewizyjnym (SC L1140) | cisza korytarza -> ambient studia -> syreny mapy | RD-K23, RD-P06 |
| PR-10 | czern: HARD CUT TO BLACK lub fade (do decyzji) | sc. 14 -> sc. 15 | `SC L1224` `Czarny ekran.` -> `SC L1226` `SCENA 15 -- STATEK WIDMO` ; `U06 L168` `Nie fade out. Nie dissolve. Natychmiastowe cięcie w czerń.` | W-M; typ i czas w ms: BRAK DANYCH (RD-P07) | cisza (U06 L169: min. 3 s po ciecie; sc. 15 bez muzyki: `SC L1230` `Reżysersko: bez muzyki.`) | RD-P07, RD-K19, RD-K14 |
| PR-11 | czern (koniec odcinka) | sc. 15 -> napisy koncowe | `SC L1260` `Czarny ekran.` ; `SC L1263` `KONIEC ODCINKA 1` | W-M | cisza, ktora trwa (`SC L1258` `Cisza trzyma się dłużej, niż jest wygodnie.`) | RD-K19, RD-P07 |
| PR-12 | DISSOLVE | wstawka T-5 -> P4 | `U06 L109` `WSTAWKA T-5 → SCENA P4` ; P4: `SC L865` `SCENA P4` | W-M: przenikanie; kolejnosc zalezna od RD-K23 (AN1 E01-18: P4 po wydruku z sc. 8) | "slyszymy skutek -> widzimy przyczyne": ambient studia -> deszcz Oslo (PROPOZYCJA) | RD-K23, RD-K12 |

Match cut (ta sama kompozycja w dwoch kolejnych klipach) wykonuje sie w Seedance 2.5 przez klatke startowa klipu B = ostatnia klatka klipu A (first_frame i last_frame, G-M5; adres ostatniej klatki: G-M20) albo przez przedluzanie klipu A (extend, G-M13); obie drogi sa PROPOZYCJA do wyboru w RD-P16. Skutecznosc obu na naszych kadrach: BRAK DANYCH (test, RD-P20).

### 6.5 Zaleznosci kadrow i przejsc od decyzji rejestru (skrot)

Tabela jest wygenerowana mechanicznie z kolumn "Decyzje zalezne" tabel 6.3 i 6.4 (jedno zrodlo prawdy; kontrola skryptem w scratchpadzie: kazda para decyzja-kadr z tej tabeli jest w kolumnie wlasciwego wpisu i odwrotnie). Poza tabelami 6.3 i 6.4 RD-P21, RD-P22 i RD-P23 dotycza dodatkowo wszystkich nowych kadrow uzupelniajacych z PK-A09 i PK-B07.

| Decyzja | Dotkniete kadry i przejscia |
|---|---|
| RD-K03 | KB-05 |
| RD-K04 | KB-08, KB-09 |
| RD-K05 | PR-05 |
| RD-K06 | KB-19, PR-07, PR-08 |
| RD-K08 | KB-04, KB-05 |
| RD-K12 | KB-11, PR-02, PR-04, PR-05, PR-06, PR-12 |
| RD-K14 | KB-15, KB-16, KB-17, PR-10 |
| RD-K15 | KB-01, KB-06, KB-18, PR-01 |
| RD-K17 | KB-03 |
| RD-K18 | KB-20, PR-02, PR-03, PR-04 |
| RD-K19 | KB-04, KB-05, KB-12, KB-17, PR-10, PR-11 |
| RD-K22 | KB-06, KB-13 |
| RD-K23 | KB-07, PR-06, PR-08, PR-09, PR-12 |
| RD-K28 | KB-07 |
| RD-P02 | KB-01, KB-02, PR-01 |
| RD-P03 | PR-07 |
| RD-P06 | KB-12, KB-13, KB-14, PR-09 |
| RD-P07 | KB-17, PR-10, PR-11 |
| RD-P08 | KB-07, KB-10, KB-14, KB-16, PR-02, PR-05, PR-06 |
| RD-P11 | KB-08, KB-15 |
| RD-P16 | KB-03 |
| RD-P18 | KB-03 |
| RD-P21 | KB-11, KB-18, KB-19, KB-20 |
| RD-P22 | KB-11, KB-18, KB-19, KB-20 |
| RD-P23 | KB-11, KB-18, KB-19, KB-20 |

---

## 7. Rozbieznosci zrodel (zbiorczo, bez rozstrzygania)

Kazda pozycja ma dwa cytaty (doslowne fragmenty linii wskazanego pliku). Hierarchia (sek. 0.1) mowi, co obowiazuje do czasu decyzji wlasciciela, ale nie zastepuje tej decyzji. Waga wg skali ANALIZA-003 (wplyw na generowanie klipu), gdy pozycja jest tam opisana.

| ID | Temat | Cytat A | Cytat B | Waga / uwaga | Pozycja rejestru |
|---|---|---|---|---|---|
| RZ-01 | wiedza widza o Verze i Adze | `SC L16` `Widz nie wie jeszcze, że Aga jest córką Very.` | `DEC L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` | KRYTYCZNA (AN3 R-48); scenariusz (rzad 1) vs decyzja wlasciciela (rzad 2); ECHO-020 odracza zapis w SC; STAN PO ECHO-050: `DEC L56` `Zmieniamy zapis "widz jeszcze nie wie"` (E02 sc. 3: wlasciciel wybral rozpoznanie obojga rodzicow); zapis w SC wykonuje osobny temat (ECHO-070), rejestr cytuje SC bez zmian | RD-K01, RD-K02 |
| RZ-02 | poczatek milczenia Ares IV | `SC L569` `Ares IV milczy od czterdziestu ośmiu godzin.` | `SC L1188` `Miga ekran: "ARES IV -- SIGNAL INTERRUPTED."` | KRYTYCZNA (AN1 E01-02); wewnatrz rzedu 1 | RD-K03 |
| RZ-03 | Dabrowski: maz czy partner | `SC L45` `Były mąż Very,` | `HO L82` `były partner Very` | rzad 1 vs rzad 2 (HO zawiera bledy wg PL sek. 4A) | RD-K11 |
| RZ-04 | napis bloku P2 | `SC L431` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."` | `U06 L63` `Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."` | WYSOKA (AN3 R-03); stary napis w materiale rzedu 4 | RD-K12, RD-K05 |
| RZ-05 | napis bloku P3 | `SC L615` `Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."` | `U06 L85` `Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."` | WYSOKA (AN3 R-04) | RD-K12 |
| RZ-06 | wiek Very w P2 i P3 | `SC L429` `VERA MA OKOŁO 35 LAT` oraz `SC L613` `VERA MA OKOŁO 49 LAT` | `N01 L38` `Vera 28 lat` oraz `N01 L39` `Vera 46 lat` | WYSOKA (AN3 R-05); materialy produkcyjne nieaktualne; STAN PO ECHO-051: `DEC L57` `P2 Vera 35 lat, P3 Vera 49 lat` (zgodne z SC; N01 jest materialem rzedu 4) | RD-K20, RD-K12 |
| RZ-07 | wlosy Karoliny | `N02 L24` `Jasne włosy, niski kucyk lub luźno` | `UAF L26` `Dark brown shoulder-length` | KRYTYCZNA (AN3 R-07); SC milczy; STAN PO ECHO-060: wlasciciel wybral `DEC L66` `ciemne wlosy do ramion, zielona kurtka` (wg wpisu: `DEC L66` `charakterystyki mowily jasne wlosy`) | RD-K16 (rozstrzygnieta, ECHO-060) |
| RZ-08 | nadruk swetra Michala | `SC L73` `z nadrukiem dinozaura w okularach` | `UAF L22` `EXACTLY ONE green cartoon dinosaur` | WYSOKA (AN3 R-09); w SC dodatkowo krotsze `SC L1181` `Żółty. Z dinozaurem.` bez "w okularach" | RD-K17 |
| RZ-09 | metraz E01 | `SC L3` `Format: ok. 60 minut` | `ARS L1554` `52 min 15s` oraz `HO L42` `~65 min` | WYSOKA (AN3 R-14: suma 52:15 to blad rachunkowy); STAN PO ECHO-058: `DEC L64` `E01 = 60 min z czolowka i Scena 15` (zgodne z SC L3); rozbieznosc dotyczy zrodel starszych (ARS, HO) | RD-P01 (rozstrzygnieta, ECHO-058) |
| RZ-10 | muzyka w klipach | `UAF L50` `birds). NO music, NO score.` | `SC L65` `Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.` | WYSOKA (AN3 R-21); do pogodzenia tylko jako dwie warstwy | RD-P03 |
| RZ-11 | kolejnosc sc. 2, P1, sc. 3 | `SC L177` `BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ` oraz `SC L257` `SCENA 3  [CZAS: ok. 2,5 min]` | `U06 L24` `SCENA 2 → SCENA 3` oraz `U06 L31` `SCENA 3 → SCENA P1` | WYSOKA (AN3 R-02) | RD-K18 |
| RZ-12 | cliffhanger z noty | `SC L27` `teczką i zdjęciem Piotra` | `SC L1200` `Powrót do Marty. Siedzi sama przy głównej konsoli.` | SREDNIA (AN3 R-28); wewnatrz rzedu 1 | RD-K19 |
| RZ-13 | typ czerni | `U06 L168` `Nie fade out. Nie dissolve. Natychmiastowe cięcie w czerń.` | `ARS L1499` `**Typ:** Fade do czerni` | WYSOKA (AN3 R-27) | RD-P07 |
| RZ-14 | mebel ze swetrem | `SC L993` `Na krześle w kącie pokoju -- zostawiony sweter.` | `SC L1180` `Sweter Michała leży na fotelu.` | SREDNIA (AN3 R-13); wewnatrz rzedu 1 | RD-K21 |
| RZ-15 | regula jezykowa Very | `SC L52` `Vera mówi po polsku przez cały E01 -- z wyraźnym norweskim akcentem.` | `SC L711` `AGA (po norwesku -- napisy polskie)` | WYSOKA (AN3 R-46); wewnatrz rzedu 1 | RD-K10 |
| RZ-16 | "Tata dzwonil" a wspolny dom | `SC L654` `Tata dzwonił. Pyta, czy przyjdę w sobotę na obiad.` | `SC L672` `Vera i Marek w kuchni. Aga śpi. Cisza między nimi` | WYSOKA (AN1 E01-05); wewnatrz rzedu 1; poprawka tresci po RD-K05 | temat poprawek |
| RZ-17 | potwierdzenie granic G1-G7 (proces) | `WT L41` `Potwierdzenie granic G1-G7 jednym zdaniem` | `DEC L28` `Potwierdzone bez poprawek` | NISKA, procesowa: WT nie odnotowuje ECHO-022; poza zakresem rejestru (zglaszam) | brak |
| RZ-18 | pula tematow i model rol (proces) | `WT L9` `Pula tematow rownoleglych` oraz `WT L11` `Opus 5.5 dla Operatora` | `DEC L49` `Pula rownoleglych tematow = 4` oraz `DEC L48` `Dzialaj na Sonet piec i pol` | NISKA, procesowa: WT starszy niz ECHO-042 i ECHO-043; poza zakresem (zglaszam) | brak |
| RZ-19 | narzedzie bazowe | `PL L118` `Flow (Veo 3.1 + Omni Flash) jako baza` | `DEC L54` `Narzedzie docelowe = Seedance 2.5 (16A)` | PL (rzad 4, plan z 2026-11-27) vs ECHO-048 (rzad 2, 2026-12-03); ECHO-037 (Kling 4.0) jest zastapiony przez ECHO-048 (sek. 1.1); plik PL nie jest zmieniany (G6) | RD-P27 (rozstrzygnieta), RD-P20 |
| RZ-20 | nazwa wirusa w materialach | `U05 L33` `wirus ADAM-1` | `SC L593` `WIRUS Y (HYV-1)` | SREDNIA (AN3 R-53); ADR L14 nakazuje zamiane | RD-H01 |
| RZ-21 | "pliki beatow dzialaja 1:1" a minimum klipu | `UVK L35` `działają 1:1` | `R3S L66` `2.5: 4-30 s lub` | SREDNIA (AN3 R-32): UVK dotyczy narzedzi Kling 2.6/3.0; klip Seedance 2.5 trwa 4-30 s, wiec beat krotszy niz 4 s (np. insert 2 s wg U05 L24) wymaga przeksztalcenia | RD-P05, RD-P06, RD-P18 |
| RZ-22 | wersja narzedzia w porownaniu produkcyjnym | `UVK L5` `Kling 2.6 / 3.0` | `DEC L54` `Narzedzie docelowe = Seedance 2.5 (16A)` | WYSOKA (AN3 R-30): UVK dotyczy Klinga 2.6/3.0, a narzedziem docelowym jest Seedance 2.5 (przedluzanie: G-M13); UVK nie jest podstawa zadnego twierdzenia o Seedance 2.5 (ECHO-030, ECHO-031, ECHO-048) | RD-P16, RD-P20 |
| RZ-23 | mapa PSE w sc. 5 | `SC L373` `Telebimy spokojne.` | `U05 L68` `INSERT na mapę: więcej pomarańczowego` | SREDNIA (AN3 R-50); SC (rzad 1) vs material rzedu 4 (U03 L64, U05 L68) | RD-K28 |
| RZ-24 | przypis w artykule Dabrowskiego | `SC L889` `Dane wstępne: V. Strand (materiały niepublikowane).` | `U05 L77` `V. Strand (dane własne, niepublikowane)` | WYSOKA (AN3 R-54); dodatkowo wewnatrz rzedu 1: `SC L819` `V. Strand (dane własne, niepublikowane).` vs SC L889 | RD-K29 |
| RZ-25 | napis ZERO w Scenie 1 | `P2 L170` `napis "ZERO" (BEAT, Clip00, VEO: tylko rzad 4, nie SCEN)` | `UAF L45` `never burn` | SREDNIA (AN3 R-41); w SC sc. 1 nie ma tytulu, a regula Flow zakazuje wypalania tekstu w wideo | RD-P25 |
| RZ-26 | stroj Karoliny | `UAF L25` `KAROLINA: a GREEN jacket over a cream/light top.` | `N02 L24` `Ubranie studenckie` | SREDNIA (AN3 R-08); oba rzad 4, SC milczy o stroju Karoliny; STAN PO ECHO-060: wlasciciel wybral `DEC L66` `zielona kurtka` (zgodne z UAF L25); plan kostiumow per scena i dzien i reszta stroju zostaja otwarte (RD-K27) | RD-K27 |
| RZ-27 | nazwisko Michala | `SC L36` `Michał Zawadzki` | `N02 L34` `MICHAŁ WIŚNIEWSKI` | SREDNIA (AN3 R-10); SC (rzad 1) vs charakterystyki postaci (rzad 4); nazwisko nie pada w dialogu E01 | RD-K32 |
| RZ-28 | dzien smierci Pawla | `SC L1108` `T MINUS 1 DZIEŃ` | `DEC L59` `Pawel umiera T0 04:14` | scenariusz (rzad 1) vs decyzja wlasciciela (rzad 2); ECHO-070 daje zgode na edycje scenariusza (temat ZERO-KANON-002), do tego czasu SC mowi inaczej; nota `SC L27` `Aga przy zwłokach Pawła` (RD-K06) | RD-K06 (rozstrzygnieta, ECHO-053), RD-K23 |

Wiersze RZ-01, RZ-06, RZ-07, RZ-09 i RZ-26 maja dopisek "STAN PO ECHO": cytaty A i B pozostaja, a dopisek podaje, co wlasciciel wybral; dopisek nie zmienia plikow zrodlowych (G6).

Rozbieznosci miedzy dokumentami rzedu 4 a scenariuszem, ktore AN3 oznacza jako czysto techniczne (np. napisy P2 i P3 w U06, wiek Very w N01) rejestr tylko odnotowuje; ich korekta w materialach to osobny temat (G6: materialy zrodlowe nie sa modyfikowane).

---

## 8. E02 i E03 (informacyjnie, poza zakresem pakietu E01)

Pozycje ponizej pochodza z ANALIZA-002 (D-01..D-17), PLAN_WDROZENIA (D1, D5, D6, D13), konsultacji (UKS) i przegladu (PRZ). Sa zebrane, zeby lista decyzji kanonicznych byla kompletna, ale NIE sa rozstrzygane ani rozwijane (ECHO-005: E03 poza zakresem; E02 informacyjnie). Warianty A/B/C sa w zrodle wskazanym w kolumnie "Warianty" (nie sa powtarzane, bo nie dotycza pakietu E01). Status: OTWARTA (brak wpisu ECHO), poza RD-K01 (ECHO-020) i pozycjami z odpowiedzia wlasciciela w ECHO-050..058 (AN2 D-02, D-03, D-05, D-06, D-08, D-10 oraz czesc E01 pozycji PL D1; sek. 1.5). Ich status ROZSTRZYGNIETA dotyczy wylacznie wyboru wariantu; wykonanie zmian w E02 jest poza zakresem pakietu E01 (ECHO-005).

| ID zrodla | Pytanie (skrot) | Warianty (zrodlo) | Wplyw na E01 i pakiet E01 | Status |
|---|---|---|---|---|
| PL D1 (czesc) | metraz i format calego serialu (3 x ok. 65 min), czy skracac | PL sek. 5 (decyzja po pilocie) | E01: RD-P01; E02 i E03 poza zakresem | CZESC E01 ROZSTRZYGNIETA (ECHO-058: `DEC L64` `Cytat: "9a"`); E02 i E03 OTWARTA |
| PL D5 | los Zofii: nazwisko, "wuj" | PL sek. 5; AN2 D-09 | brak (Zofia nie wystepuje w E01) | OTWARTA |
| PL D6 | 8:40 jako czas oczekiwania na odpowiedz; napis 78,3 mln km | PL sek. 5 | brak (E03) | OTWARTA |
| PL D13 | "szczepionka" zamiast "antidotum"; test na ochotniku | PL sek. 5 | brak (E03) | OTWARTA |
| AN2 D-02 | czy Aga w sc. 3 E02 rozpoznaje matke i ojca | AN2 f2 D-02 (A/B/C) | RD-K02 (konsekwencja ECHO-020), RD-K25 | ROZSTRZYGNIETA (ECHO-050, wariant A: `AN2 L875` `A: rozpoznaje oboje`) |
| AN2 D-03 | imie i wiek Wolskiej | AN2 f2 D-03 (A/B) | RD-K24 (rozstrzygnieta) | ROZSTRZYGNIETA (ECHO-052, wariant B: `AN2 L876` `B: Anna 51 (+ zmiana gen. Sowy)`); zmiana gen. Sowy: wpis jej nie wymienia |
| AN2 D-05 | prolog: T+8 czy T+9; dryf czy kurs | AN2 f2 D-05 (A/B/C) | RD-K14 (czesc: logika sc. 15 w E01 zostaje otwarta) | ROZSTRZYGNIETA wg odczytu Orkiestratora (ECHO-055, wariant A: `AN2 L878` `A: T+9 + zdanie o zgubionym kursie`; odczyt: `DEC L61` `odpowiedz "a" bez numeru czytam jako 6A`) |
| AN2 D-06 | zasada "bez mezczyzn" w E02: zakres i wyjatki | AN2 f2 D-06 | wyjatki dotycza zmarlych z E01 i zdjec Pawla i Piotra (RD-K08) | ROZSTRZYGNIETA (ECHO-056, wariant A: `AN2 L879` `A: żaden żywy mężczyzna w kadrze i dźwięku`) |
| AN2 D-07 | docelowy metraz E02 | AN2 f2 D-07 | brak | OTWARTA |
| AN2 D-08 | struktura montazy 1 i 7 E02 | AN2 f2 D-08 | brak | ROZSTRZYGNIETA (ECHO-054, wariant A: `AN2 L881` `A: montaż 1 do T+2 + komunikat po 1A`) |
| AN2 D-09 | Zofia: nazwisko, maz, los | AN2 f2 D-09 | brak | OTWARTA |
| AN2 D-10 | kiedy Aga przyjmuje wezwanie i skad ma telefon | AN2 f2 D-10 | RD-K13 (zasiew przyjazni) | ROZSTRZYGNIETA (ECHO-057, wariant A: `AN2 L883` `A: w E03, w E02 „Oddzwonię rano”`) |
| AN2 D-11 | teczka i list (E02) | AN2 f2 D-11 | RD-K19 (teczka w E01) | OTWARTA |
| AN2 D-12 | tytul Wolskiej w E02 | AN2 f2 D-12 | RD-K24 (E01 pokazuje "Wicepremier Wolska") | OTWARTA |
| AN2 D-13 | trzecia kobieta w PSE w E02 (Ela z E01 lub Ania) | AN2 f2 D-13 | E01: Ela w sc. 11 (`SC L1037` `Agnieszka -- bierz R-dziewiętnaście. Ela -- R-dwadzieścia dwa.`); RD-K22 | OTWARTA |
| AN2 D-14 | plansza "E W A" w E02 | AN2 f2 D-14 | brak | OTWARTA |
| AN2 D-15 | numeracja scen E02 | AN2 f2 D-15 | brak | OTWARTA |
| AN2 D-16 | konsultacja branzowa KSE | AN2 f2 D-16 | brak (dotyczy tez E01: AN1 E01-23, E01-28: RD-K15) | OTWARTA |
| AN2 D-17 | watek Piotra w E02 | AN2 f2 D-17 | RD-K08 (Piotr w E01) | OTWARTA |
| UKS A1-A4, A6, A7, B3, B5, C1, C3-C5, D1, D2 | liczebnosc zalogi Ares IV, probka w teczce, mezczyzna z gazeta, czas sygnalu, naglowek sc. 12, czas E03, logika szczepionki, sweter w E03, Wolska w epilogu, skrocenie E03 | UKS sek. A-D | brak (E03) | OTWARTA |
| UKS B1, B2 | pochodzenie nazwy "Adam"; nazwisko pacjenta zero | UKS sek. B | nieaktualne wobec SC i ADR (RD-H01..H03; AN3 R-63) | do potwierdzenia (Q-H) |
| UKS C2 | motywacja Very i postac Idy | UKS sek. C | postac Idy usunieta wg ADR (RD-H07); E02 | OTWARTA |
| PRZ 2, 4, 6, 9, 10, 13, 14, 15 | los Zofii; dystans Mars; pojemnik i list; sweter w E03; antidotum; liczba mezczyzn z Ares IV; Karolina-Koranczyk; zamrazarka i skrocenie E03 | PRZ sek. 11 | brak (E02, E03) | OTWARTA |

---

## 9. Pytania ABC do wlasciciela

Zasada (DEC L3, PL sek. 5): decyzje pojedynczo; rekomendacja nie staje sie decyzja przez brak sprzeciwu; odpowiedz wlasciciela = wpis ECHO. Format odpowiedzi: `RD-K02 = B` (litera wariantu) plus ewentualna uwaga; wariant "inny" opisuje wlasciciel wlasnym zdaniem (wtedy odpowiedz: `RD-xx = C` z opisem albo `RD-xx = wlasny`). Wyjatek: karta RD-K08 (Q-07) ma cztery warianty A-D, bo pytanie obejmuje odpowiedz "bez zmian" (wariant D z AN1 D-07). Pelny opis kazdego wariantu (plusy, minusy, kontekst z cytatami) jest w kartach (sek. 3, 4, 6); ponizsza lista to skrot do szybkiego odpowiadania w proponowanej kolejnosci (sek. 2.2; numer Q-nn = numer w kolumnie "Kolejnosc" i wynika z pola "zalezy od": pytanie zalezne stoi po pytaniach, od ktorych zalezy). Pozycje ROZSTRZYGNIETE (sek. 2.1: RD-K01, RD-P27 i pozycje z sek. 1.5) nie maja pytan: pytanie zostalo zamkniete wpisem ECHO, a ich karty zachowuja warianty jako zapis. Pytania do pozycji czesciowo rozstrzygnietych (RD-K02, RD-K14, RD-K27) i z kontekstem ECHO (RD-K12, RD-K23, RD-P04, RD-P15, RD-P28) maja na poczatku komorki "Pytanie" dopisek w nawiasie kwadratowym; sama tresc pytania i warianty A, B, C sa bez zmian. Numery Q-nn zostaly wyliczone od nowa po zdjeciu pozycji rozstrzygnietych (numer Q-nn z wczesniejszych wersji pliku nie obowiazuje). Numer Q-nn jest numerem z kolumny "Kolejnosc" w sek. 2.2 (jedna zasada, bez osobnego licznika); Q-H dotyczy ustalen archiwalnych (sek. 1.4).

| Nr | ID | Pytanie | A | B | C |
|---|---|---|---|---|---|
| Q-01 | RD-K03 | Kiedy zaczyna sie milczenie Ares IV w E01 (od T-11, od T0, czy awaria a potem zerwanie) i jak ma je liczyc E03? | Milczenie zaczyna sie od T0 (telefon z sc. 6 przeniesiony na T-1 lub T0 i polaczony z ujeciem ESA) | Awaria na T-11, lacznosc wraca (jedna linia w sc. 11), zerwanie na T0 | Milczenie ciagle od T-11, ekran w sc. 14 zmieniony na "NO CONTACT: DAY 11" |
| Q-02 | RD-K12 | [KONTEKST ECHO-051 (`DEC L57` `jedna os czasu Very i Agi`); pytanie o rok teraznosci zostaje OTWARTE (`DEC L78` `rok terazniejszosci`).] Czy podajemy rok teraznosci (i tym samym epoke blokow przeszlosci), czy zostaje "bez roku"? | Wlasciciel podaje rok teraznosci, epoka kazdego bloku wynika z niego (tylko w dokumentacji, nie w kadrze) | Bez roku: unikamy w kadrze techniki datujacej i identyfikatora (AN1 wariant 2 dla E01-26 i 1 dla E01-25) | Rok w kadrze jako napis lub system "X LAT WCZESNIEJ" (P1 40, P2 29, P3 15, P4 12; AN1 N-09) |
| Q-03 | RD-P20 | Czy przed pelnym wsadem robimy test zerowy (jeden klip) i czy test obejmuje tylko Seedance 2.5, czy tez wariant 2.5 flash? | Test zerowy tylko w Seedance 2.5 (jeden klip dialogowy, np. K05 wg PROD-002) | Test porownawczy Seedance 2.5 i 2.5 flash na tym samym klipie (bez rankingu i rekomendacji, ECHO-027) | Bez testu, wsad pod Seedance 2.5 od razu |
| Q-04 | RD-K02 | [CZESCIOWO ROZSTRZYGNIETA wpisem ECHO-050 (`DEC L56` `Cytat: "1a"`): zapis "widz jeszcze nie wie" w nocie i obsadzie zostaje zmieniony (temat poprawek); otwarte zostaje, czy wsad wspiera widoczne podobienstwo Very i Agi (B) albo wiedza widza ma wynikac tylko z kwestii i napisow (C).] Jak E01 ma zrealizowac ECHO-020 (widz wie od E01, ze Vera jest matka Agi, a Aga jeszcze nie): co z nota i obsada, ktore mowia odwrotnie, i czy wsad (arkusze postaci, kadry) ma to wspierac widocznym podobienstwem Very i Agi? | Tylko nota i obsada: poprawic SC L16 i L41 na zgodne z ECHO-020, sceny P2, P3, sc. 8 bez zmian, bez celowego podobienstwa twarzy w wsadzie | Nota i obsada oraz swiadome podobienstwo Very i Agi (wspolna cecha wygladu w arkuszach postaci i w zdjeciu profilowym sc. 8) | Wiedza widza tylko z kwestii i napisow (bez rozwiazan wizualnych): wlasciciel wskazuje, w ktorym segmencie widz ma pewnosc (np. P2 albo sc. 8) i reszta jest neutralna wizualnie |
| Q-05 | RD-K17 | Czy dinozaur na swetrze Michala ma okulary i jaki ma kolor? | Okulary tak (SC L73), kolor zielony z archiwalnych promptow | Okulary tak, kolor wskazuje wlasciciel (SC milczy) | Bez okularow (zmiana SC L73 i L994) |
| Q-06 | RD-K04 | Co robi Vera w sc. 3 (niszczy ostatnia probke, rozsyla wirusa czy pozostaje to tajemnica) i jak wirus trafia z Oslo do Warszawy? | Sc. 3 to zniszczenie ostatniej probki, a uwolnienie nastapilo wczesniej i wieloogniskowo | Vera rozsyla wirusa (jedno ujecie w sc. 3 lub 8: bilety, lista adresow, paczki) | Tajemnica zostaje, w E02 lub E03 jedna linia o dlugim okresie bezobjawowym |
| Q-07 | RD-K08 | Czy Piotr ma w E01 imie lub twarz (w dialogu, na zdjeciu, oba, czy bez zmian)? Cztery warianty: A, B, C w kolumnach oraz D = bez zmian (E01 bez imienia i bez zdjecia Piotra, AN1 D-07 wariant D; opis w karcie RD-K08) | Imie w dialogu (np. krotkie pytanie Tomka i odpowiedz Marty w sc. 6, AN1 wariant 1) | Zdjecie Piotra jako tapeta prywatnego telefonu Marty w sc. 5 (AN1 wariant 2, insert bez dialogu) | Oba: imie w dialogu i zdjecie (AN1 D-07 wariant C) |
| Q-08 | RD-K15 | Czy realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, PSE, Szpital Bielanski, UW, Gazoport Swinoujscie) zostaja, czy zastepujemy je fikcyjnymi? | Realne marki i instytucje z zastrzezeniem w napisach koncowych | Wszystko fikcyjne (nazwy zamienione) | Marki medialne zastepowane fikcyjnymi (TVN, TVN24, CNN), instytucje po konsultacji prawnej (wariant z PL D15) |
| Q-09 | RD-K19 | Jak konczy sie odcinek: wedlug scenariusza (Aga "To niemozliwe", Vera, czern, sc. 15) czy wedlug noty (Marta z zolta teczka i zdjeciem Piotra, Aga przy zwlokach, Vera ostatnia) i czy Marta ma w sc. 14 teczke lub zdjecie Piotra? | Zakonczenie wedlug scenariusza (Aga, Vera, czern, sc. 15), nota poprawiona | Zakonczenie wedlug noty (trzy kadry; Marta z teczka i zdjeciem Piotra; Aga przy zwlokach; Vera) | Wedlug scenariusza plus jedno mikroujecie: Marta otwiera szafe, patrzy na teczke i nie otwiera jej (AN1 E01-04 wariant 2) |
| Q-10 | RD-P03 | Czy regula audio to "dwie warstwy" (w klipie dialog, ambient i efekty bez muzyki, muzyka w montazu) i czy dopuszczamy muzyke diegetyczna (kawiarnia, jingle TV) w klipie? | Dwie warstwy: klip bez muzyki (zakaz "no BGM" w kazdym prompcie), cala muzyka (takze diegetyczna) dochodzi w montazu wg jednej mapy | Dwie warstwy, ale muzyka diegetyczna (kawiarnia, jingle TV) dopuszczona w klipie | Muzyka z klipu dopuszczona tam, gdzie SC ja podaje (sc. 1 i 14), bez zakazu w prompcie |
| Q-11 | RD-P08 | Gdzie realizujemy napisy T i P1-P4, paski TV, SMS-y i ekrany: w montazu czy w obrazie, i po polsku? | Wszystkie napisy i teksty w montazu (po polsku), klip bez tekstu ("no subtitles, no on-screen text") | Teksty w scenografii generowane w kadrze (np. krzywa "Adam", wydruki), reszta (napisy T i P, paski, SMS-y) w montazu | Wszystko w obrazie (model generuje napisy i paski) |
| Q-12 | RD-K20 | Jaki stroj i wyglad ma Marta (bluza PSE, marynarka, "mundur") i Vera w kazdej epoce? | Jeden kostium Marty (bluza firmowa PSE, N02) i arkusz Very w pieciu epokach wg N02 i N08 | Kostium Marty zmienny w czasie (np. marynarka w sc. 2, bluza lub inny stroj w sc. 11, 14) i oddzielny wyglad Very per epoka | Wlasciciel opisuje Marte i Vere w kazdej epoce samodzielnie |
| Q-13 | RD-K23 | [KONTEKST ECHO-053 (przesuniecie naglowkow sc. 12-13); pytanie o os T zostaje OTWARTE.] Czy porzadkujemy os T w E01 (trzy cofniecia kolejnosci i SMS-y Michala), przestawiajac segmenty, zmieniajac etykiety, czy zostawiamy jak jest? | Przestawic segmenty: wstawka T-10 przed sc. 4, sc. 8 przed sc. 7, sc. 9 przed wstawka T-5 (AN1 E01-08 wariant 1) | Zmienic etykiety T (wstawka T-10 jako T-9, sc. 8 jako T-7, sc. 9 jako T-5 rano; AN1 E01-08 wariant 2) | Zostawic kolejnosc i etykiety (cofniecia wyczuwalne tylko czesciowo, AN1) |
| Q-14 | RD-K10 | [ZAMKNIETA ECHO-319, pytanie nieaktualne] Jaka jest regula jezykowa Very i Agi w E01 (norweski, polski) i w jakim jezyku w klipie maja zabrzmiec kwestie norweskie i polskie kwestie Very w P1? | Norweski w chwilach intymnych i sama ze soba, polski w pracy i przy ludziach, akcent wraca w Oslo (AN1 wariant 1 i 3) | Wszystko po polsku (z akcentem w P1 i Oslo) | Wszystko wedlug sceny (jak jest: kwestie norweskie z napisami polskimi), regula opisana w nocie |
| Q-15 | RD-K30 | Ktory dzien osi T maja sceny 1 i 2 (SC nie podaje T; beaty dopisuja T-14) i czy potwierdzamy go jako dzien sc. 1-2? | Sc. 1-2 = T-14 (jak w beatach), zapisane tylko w dokumentacji, bez napisu w kadrze | Sc. 1-2 sa dniem wczesniejszym niz T-14 (dzien przed osia, bez numeru T w dokumentacji) | Sc. 1-2 bez przypisanego dnia T (jak w SC): stan mapy, statysci i swiatlo wg ogolnego "zwyklego dnia", plan stanow tylko od sc. 3 |
| Q-16 | RD-P06 | Jaki rytm i czas ma montaz Zero Day (3-4 s, 5 s czy ok. 7 s na ujecie) i jak konczy sie muzyka sc. 14? | Ujecia 3-4 s, muzyka wygasa, koniec w ciszy (U03) | Ujecia ok. 5 s, motyw glowny 4-5 s przed czernia (U04 L54) | Ujecia ok. 7 s (beaty), ostatni smyczek urwany (beaty) |
| Q-17 | RD-P15 | [KONTEKST ECHO-062 (probki glosu: zalozenie ElevenLabs) i ECHO-060 (wyglad Karoliny rozstrzygniety, RD-K16); zrodlo obrazow referencyjnych i plansz tla zostaje OTWARTE.] Skad biora sie obrazy referencyjne postaci (reference_image), plansze tla i probki glosu, skoro w repozytorium nie ma zadnych obrazow ani nagran? | Obrazy referencyjne generowane na koncie narzedzia (Seedance 2.x, Seedream 5.0) i uzywane jako referencje | Obrazy wygenerowane gdzie indziej (inny generator obrazu, klatki istniejace poza repozytorium) oraz probki glosu nagrane przez aktorow lub wlasciciela | Zasoby `asset://`: gotowe "digital characters" lub zasoby prawdziwych osob (aktorzy, modele) po weryfikacji i autoryzacji |
| Q-18 | RD-K18 | Ktora kolejnosc obowiazuje na poczatku odcinka: sc. 2, P1, sc. 3 (scenariusz) czy sc. 2, sc. 3, P1 (materialy produkcyjne)? | Obowiazuje kolejnosc SC (sc. 2, P1, sc. 3); spis przejsc przepisany pod nia | Kolejnosc sc. 2, sc. 3, P1 (zgodna z U06 i N01; AN1 N-05 wariant 1) | Kolejnosc SC i teaser 10-15 s z sc. 3 przed sc. 1 (AN1 N-05 wariant 2) |
| Q-19 | RD-K21 | Gdzie lezy sweter w sc. 10 i 14: na krzesle czy na fotelu, i czy to "pokoj" czy "mieszkanie" Karoliny? | "Fotel" i "pokoj Karoliny" wszedzie (AN1 E01-37) | Dwa rozne miejsca swiadomie: krzeslo w pokoju (sc. 10), fotel w innym pomieszczeniu (sc. 14) | "Krzeslo" wszedzie |
| Q-20 | RD-P02 | Ktora wersja Sceny 1 jest baza produkcji i jaki jest jej metraz (75 s z PROD-002, ok. 210 s z SC, 84 s z rozpiski)? | Baza = PROD-002 (K01-K08, 75 s; dialog i zdarzenia SC bez dodatkowego montazu miejskiego) | Rozszerzenie do ok. 210 s klipami miejskimi wylacznie z elementow SC L68-L70 (P2 sek. 7 poz. 12) | Dociagniecie do 84 s wg rozpiski (dluzsze ujecia U2 i U6 rozpiski ARS bez nowych kwestii) |
| Q-21 | RD-P04 | [KONTEKST ECHO-062 i ECHO-066 (glos PL przez ElevenLabs podlaczone do Seedance jako zalozenie wlasciciela; szczegoly techniczne NIEPOTW.); wybor strategii dialogow zostaje OTWARTY.] Jaka strategia dialogow przy polskim glosie powstajacym poza modelem (ECHO-048): ruch ust w klipie wg angielskiej kwestii z promptu i dopasowanie w montazu, klipy bez ruchu ust w mowie (glos PL jako off), czy proba polskiej mowy wprost w Seedance 2.5? | Ruch ust wg kwestii EN z promptu (lip-sync w klipie), polski glos wstawiony w montazu w oknach kwestii (tempo wg RD-P09) | Klipy bez widocznego ruchu ust w mowie (postac odwrocona, mowa jako off lub przez telefon), glos PL jako off wstawiony w montazu | Proba polskiej mowy wprost w Seedance 2.5 (kwestie kanonu PL w prompcie), wybor po tescie; zapas: wariant A lub B |
| Q-22 | RD-P11 | Czy przed pelnym wsadem robimy test scen ryzykownych dla filtrow tresci (wysypka, martwi marynarze, laboratorium z fiolka, marki)? | Test sciezki ryzykownych scen przed pelnym wsadem | Test dopiero przy generowaniu danej sceny | Bez testu, ryzyko zablokowanych klipow przyjete |
| Q-23 | RD-P14 | Jak traktujemy siatke klatek 24 fps (41,667 ms na klatke) wobec osi czasu w ms: os w ms zaokraglona do klatek, os w ms jako plan z kontrola na zmierzonym pliku, czy os w klatkach jako jednostka podstawowa? | Os w ms zaokraglona do pelnych klatek (wielokrotnosci 41,667 ms; 3 klatki = 125 ms) | Os w ms jako plan bez zaokraglania; kontrola na zmierzonym pliku po pierwszym klipie | Os w klatkach 24 fps jako jednostka podstawowa, ms wyliczane (klatka x 41,667 ms) |
| Q-24 | RD-K05 | Kiedy Vera i Marek zostali para: przed scena przy tablicy w P2 (dlugoletnie malzenstwo) czy w jej trakcie? | Para od dawna: didaskalia gra bliskosc pary (AN1 wariant 2) | Dopiero w trakcie: napis przed kuchnia, tablica "ok. 5 lat po przyjezdzie" (AN1 wariant 1) | Scena przy tablicy przeniesiona na koniec P1, w P2 tylko kuchnia (AN1 wariant 3) |
| Q-25 | RD-K09 | Czy los Michala jest w E01 potwierdzony (niedopowiedzenie, ujecie ekranu telefonu, czy dopiero E02)? | Niedopowiedzenie zostaje, decyzja zapisana w nocie | Jedno ujecie ekranu telefonu Karoliny: nieodebrane polaczenie od mamy Michala (AN1 wariant 2) | Potwierdzenie dopiero w E02 |
| Q-26 | RD-K11 | Czy Dabrowski jest bylym mezem czy bylym partnerem Very i jakie nazwisko nosi Aga? | Partner: zmiana opisu w obsadzie SC L45 na zgodny z HO, nazwisko Agi bez zmian | Maz, a Aga nosi nazwisko matki: wyjasnienie w dokumentacji (SC L45 bez zmian) | Zostaje bez wyjasnienia: w pakiecie uzywane jest tylko "Vera i Marek" bez okreslenia statusu |
| Q-27 | RD-K13 | Jakie jest zrodlo przyjazni Marty i Agi ("ze studiow", "z akademika", inne) i czy E01 ma ja czytelnie zasiac? | "Ze studiow" jak jest, ale kwestia Marty przepisana tak, by czytala sie jako zasiew relacji (AN1 propozycja brzmienia zalezy od decyzji) | "Z akademika" (AN1 E01-40) | Inne zrodlo znajomosci podane przez wlasciciela, E01 pokazuje tylko SMS bez wyjasnienia (AN1 wariant 1: usuniecie wymiany SC L161-L171) |
| Q-28 | RD-K14 | [CZESCIOWO ROZSTRZYGNIETA: sc. 15 jest w E01 (ECHO-058, `DEC L64` `E01 = 60 min z czolowka i Scena 15`) i prolog E02 = T+9 (ECHO-055); otwarta zostaje logika sc. 15 (`DEC L78` `logika Sceny 15`).] Jaka jest logika sc. 15 (T+8, stan zalogi gazowca) i czy sc. 15 wchodzi do E01 i do wsadu? | Ostatnie zgony na pokladzie niedawno (dopuszczenie zgonow po T0, zmiana SC L1196 w razie potrzeby) i format "T PLUS 8 DNI" | Statek stal na kotwicy i ruszyl (np. zerwal sie) | Zmiana T+8 na T+1 lub T+2 (i przesuniecie prologu E02) |
| Q-29 | RD-K22 | Czy kolega z PSE w sc. 11 nadal ma sie nazywac "Marek" (zmiana imienia to zmiana kwestii)? | Zmiana imienia kolegi na inne (AN1 propozycja "Jacek") i "trzy miejsca puste" | Zostaje "Marek", rozroznienie tylko w dokumentacji ("Marek z PSE" vs "Marek Dabrowski") | Wlasciciel wskazuje inne imie lub inna liczbe nieobecnych |
| Q-30 | RD-K25 | Ile lat temu opublikowal Dabrowski artykul (ok. 12 czy 18) i co z liczba "pieciu plus trzynastu lat" w P4? | Ok. 12 lat: zmiana liczby w SC L885-L886 (np. "cwierc wieku pracy", PROPOZYCJA AN1) i w E02 | 18 lat: zmiana wieku Very w P4 lub napisu (AN2 D-04 wariant B) | Bez liczby w E01 ("cale jej zycie zawodowe", PROPOZYCJA AN1), E02 do uzgodnienia |
| Q-31 | RD-K26 | Co oznacza "dwie sekwencje genetyczne / To niemozliwe" w Zero Day i czy rozwijamy watek odpornosci ("ocalaly chlopiec")? | Druga sekwencja to stare dane osobiste (np. archiwum matki), "To niemozliwe" znaczy rozpoznanie (AN1 wariant 1; zalezny od RD-K01) | Dwie probki od roznych pacjentow, identyczne (AN1 wariant 2) | Watek odpornosci: sekwencje pokazuja ocalalego (zmiana SC L1196 "zadnego przypadku przezycia") |
| Q-32 | RD-K27 | [CZESCIOWO ROZSTRZYGNIETA: kurtka Karoliny jest zielona (ECHO-060, `DEC L66` `zielona kurtka`); otwarty plan kostiumow per scena i dzien.] Jaki plan kostiumow ma Karolina per scena i dzien (sc. 1, sc. 9 w T-6, sc. 10 w T-5, sc. 14 w T0): jeden staly stroj, kostium zmienny w czasie czy plan podany przez wlasciciela? | Jeden staly stroj we wszystkich dniach i scenach (jak regula UAF L25: zielona kurtka na jasnym topie), zapis w arkuszu Karoliny | Plan kostiumow per scena i dzien: osobny stroj dla sc. 1, sc. 9 (T-6), sc. 10 (T-5) i sc. 14 (T0), wpisany do arkusza Karoliny (stroje podaje lub zatwierdza wlasciciel) | Jeden stroj w dniach zwyklych (sc. 1, 9, 10) i osobny stroj tylko w sc. 14 (T0) |
| Q-33 | RD-K28 | Jaki plan stanow mapy PSE na osi T przyjmujemy: wedlug scenariusza (sc. 5: telebimy spokojne, bez zmiany mapy) czy wedlug U03 i U05 (sc. 5: wiecej pomaranczowego; sc. 11: pomarancz i czerwone punkty; sc. 14: prawie cala pomaranczowa) i na ktore dni T? | Obowiazuje SC: w sc. 5 telebimy spokojne i mapa bez zmiany stanu, U03 i U05 do poprawy w osobnym temacie, inserty sc. 11 i 14 wg SC i U05 | Plan stanow wg U05: zielona w sc. 2, wiecej pomaranczowego w sc. 5, pomarancz i kilka czerwonych punktow w sc. 11, prawie cala pomaranczowa z trzema pulsujacymi punktami w sc. 14 | Plan stanow na osi T podaje wlasciciel (tabela: dzien T i stan mapy, niezaleznie od U05 i beatow), wspolny dla sc. 2, 5, 6, 11, 14 |
| Q-34 | RD-K29 | Czy przypis o V. Strand w artykule Dabrowskiego ma miec jedno brzmienie w calym E01, czy zostaja dwa rozne brzmienia w dwoch scenach (sc. 8 i P4)? | Obowiazuje SC: dwa rozne przypisy w dwoch scenach (sc. 8 i P4), insert P4 w U05 poprawiony osobnym tematem na brzmienie SC L889 | Ujednolicic na brzmienie ze sc. 8 ("V. Strand (dane wlasne, niepublikowane)", jak w U05 L77) | Ujednolicic na brzmienie z P4 ("Dane wstepne: V. Strand (materialy niepublikowane)", strona czternasta) |
| Q-35 | RD-K31 | Czy mieszkanie Very i Marka w P2 (ok. 11 lat po przyjezdzie) i w P3 (ok. 25 lat po przyjezdzie) to jedno mieszkanie pokazane w dwoch epokach, czy dwa rozne mieszkania? | To samo mieszkanie w P2 i P3: jedna karta lokacji z dwoma stanami epoki (stale elementy ukladu kuchni i stolu, zmienne elementy wg tekstu SC: P2 krzeselko dzieciece SC L498, P3 plecak przy drzwiach i lodowka SC L637) | Dwa rozne mieszkania: P2 i P3 jako osobne lokacje bez wspolnych stalych elementow | Wlasciciel okresla, ktore stale elementy sa wspolne w obu epokach i co zmienia sie po latach; reszta wg epoki |
| Q-36 | RD-K32 | Czy nazwisko Michala w materialach ma byc zgodne z SC (Zawadzki), czy zmiana nazwiska jest zamierzona (N02: Wisniewski)? | Obowiazuje SC: Michal Zawadzki; materialy produkcyjne (N02) do poprawy osobnym tematem po decyzjach (G6) | Zmiana nazwiska Michala na Wisniewski (zmiana SC osobnym tematem po backupie, G1 i G4) | Nazwisko Michala nie jest uzywane w tekstach ekranowych, napisach koncowych ani w nazwach zestawow referencji E01 (zestawy nazywane imieniem) |
| Q-37 | RD-P05 | Czy w jednym klipie Seedance 2.5 moze mowic kilka osob kolejno (jedna naraz), czy zostaje zasada "jedna osoba na klip"? | Kilku mowcow kolejno w jednym klipie (jak w planie PROD-002 K04 i K05), zawsze jeden naraz | Jedna kwestia = jeden klip (minimum klipu 4 s, R3S L66), jak w beatach Flow (P2 sek. 7 poz. 11) | Decyzja po tescie zerowym mierzacym blad przy kilku mowcach (P2 sek. 7 poz. 4) |
| Q-38 | RD-P07 | Jaki typ i czas maja oba czarne ekrany sc. 14 (ciecie czy fade; ile ms)? | Ciecie w czern (bez fade), cisza min. 3 s po ciecie (U06) | Fade do czerni (ARS), czas w ms do ustalenia | Czern tylko na koncu odcinka (srodkowy usuniety, AN1 N-03 wariant 1), typ jak w A lub B |
| Q-39 | RD-P09 | Jaka tolerancje czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL i EN przyjmujemy do osi? | +/- 2 klatki (+/- 83,3 ms przy 24 fps) dla startu kwestii, tempo 2,8 sl/s | +/- 6 klatek (+/- 250 ms) | Inna wartosc lub tempo podane przez wlasciciela (po tescie zerowym K05) |
| Q-40 | RD-P10 | Wariant i rozdzielczosc: Seedance 2.5 (4-30 s, do 4k, klatka koncowa, do 30 obrazow referencyjnych) czy Seedance 2.5 flash (4-30 s, maks. 720p, do 10 obrazow), 720p, 1080p czy 4k, i jaki budzet prob? | Seedance 2.5, 1080p | Seedance 2.5: 720p do prob ustawienia i testow, 1080p do klipow finalnych | Seedance 2.5 flash, 720p |
| Q-41 | RD-P13 | Jaki jest kanal i model wydania serialu (platforma, odcinki co tydzien czy calosc, pokaz zamkniety)? | Odcinki co tydzien (po jednym) | Caly serial naraz | Pokaz zamkniety przed publicznym (PL sek. 7 F7) |
| Q-42 | RD-P16 | Jak zapewnic ciaglosc postaci i kadru miedzy klipami: klatka startowa (i koncowa) bez obrazow referencyjnych, obrazy referencyjne (reference_image) bez klatki startowej, czy przedluzanie (extend) z wideo wejsciowym? | Klatka startowa (i opcjonalnie koncowa) bez obrazow referencyjnych; klatka startowa nastepnego klipu = ostatnia klatka poprzedniego | Obrazy referencyjne (reference_image, do 30) bez klatki startowej; ciaglosc kadru opisana w prompcie i dopasowana w montazu | Przedluzanie (extend) z wideo wejsciowym zamiast osobnych klipow tam, gdzie scena ma byc ciagla |
| Q-43 | RD-P17 | Jak realizujemy glos Marty w Scenie 1 (kwestie L08 i L10 przez telefon): glos w klipie z referencja barwy, cisza w klipie i glos w montazu, czy glos bez referencji? | Glos z telefonu generowany w klipie z referencja barwy glosu (reference_audio; ta sama referencja w Scenie 2) | Cisza w oknach L08 i L10 w klipie, glos Marty wstawiony w montazu | Glos generowany bez referencji barwy, podmieniany w montazu |
| Q-44 | RD-P18 | Jak dlugi ma byc insert swetra w Scenie 1: 4 s (pelny klip, minimum Seedance 2.5), 2 s (przyciety w montazu) czy usuniety? | Pelny klip 4 s (minimum Seedance 2.5) | Klip 4 s przyciety w montazu do 2 s (U05 L24), reszta sceny liczona od przyciecia | Insert usuniety |
| Q-45 | RD-P19 | Jakie jest zrodlo muzyki (kompozytor, biblioteka z licencja komercyjna, generator z licencja) dla warstwy montazu? | Kompozytor (muzyka na zamowienie) | Biblioteka z licencja komercyjna | Generator muzyki z licencja |
| Q-46 | RD-P24 | Czy Karolina ma w Scenie 1 plecak (lub torbe)? | Plecak tak (zgodnie z N02), teczka niewidoczna w E01 | Bez plecaka (reka wolna, telefon) | Torba zamiast plecaka |
| Q-47 | RD-P25 | Czy tytul "ZERO" pojawia sie w Scenie 1 (w montazu na K01 w 6000-8000 ms albo na poczatku K02), czy tylko w czolowce odcinka? | Napis "ZERO" w montazu na K01 w 6000-8000 ms (wejscie fade in 6000-6500 ms, stoi 6500-7500 ms, wyjscie 7500-8000 ms wg osi PROD-002 E014-E019) | Bez napisu w Scenie 1; tytul tylko w czolowce odcinka (62 s wg ADR) | Napis "ZERO" na poczatku K02 (po zakonczeniu K01, czyli od 9000 ms osi sceny) |
| Q-48 | RD-P26 | Jaka muzyka w Scenie 1: brak muzyki w calej scenie (tylko ambient), muzyka "ciepla, ambientowa, miejska" w montazu, czy tylko diegetyczna muzyka z kawiarni w montazu? | Brak muzyki w calej Scenie 1: tylko ambient miasta i dzwieki zdarzen (jak regula UAF L50) | Muzyka "ciepla, ambientowa, miejska" (SC L65) dodana w montazu pod klipami jako osobna sciezka | Tylko muzyka diegetyczna z kawiarni, cicho, dolozona w montazu |
| Q-49 | RD-P28 | [KONTEKST ECHO-059 (ujecia w obu stylach: realistycznym i anime, wybor pozniej); sposob zatwierdzania looku zostaje OTWARTY.] Jak zatwierdzamy look serialu (paleta, swiatlo i korekcja barwna na osi T i w epokach): tabela proponowana w pakiecie, referencje looku od wlasciciela, czy dopiero po tescie zerowym? | Wlasciciel akceptuje tabele looku proponowana w pakiecie (segment x T x pora x paleta x swiatlo x grade, z jednym zdaniem EN do promptu; wartosci liczbowe to PROPOZYCJA REZYSERSKA) jako look serialu przed pierwszym wsadem | Wlasciciel dostarcza referencje looku (zdjecia, kadry, opis), a tabela jest do nich dopasowana | Tabela looku jest robocza do testu zerowego (RD-P20); look zatwierdza wlasciciel po obejrzeniu pierwszych klipow |
| Q-50 | RD-P29 | Jak realizujemy wstawki medialne (T-10, T-7, T-5, T-1): pelny kadr 16:9 z grafika i paskiem dodawanymi w montazu, czy klip z ekranem telewizora w kadrze? | Pelny kadr 16:9 z grafika i paskiem dodawanymi w montazu (tlo lub ujecie z klipu, tekst poza klipem) | Klip z ekranem telewizora w kadrze, pasek i napisy generowane w obrazie | Hybryda: klip 16:9 z efektem kadru telewizyjnego bez tekstu, pasek i napisy w montazu |
| Q-H | RD-H01..H05 | Czy potwierdzasz jako kanon pakietu ustalenia archiwalne z ADR (wirus Y; "Adam" jako kryptonim; os Very i Agi i napisy P1-P4; zasiew przyjazni Marta-Aga)? | Tak, wszystkie (wpis ECHO) | Tylko wskazane numery RD-H (podaje wlasciciel) | Nie; traktowac jako material rzedu 4 bez mocy kanonu |

Odpowiedzi nie wywoluja zmian w scenariuszu ani w plikach pakietu: zmiany tresci wykonuje osobny temat poprawek (backup G4, hash G1), a pliki pakietu uzupelnia sie po odpowiedziach (sek. 10).

---

## 10. Powiazania z innymi plikami pakietu i dokumentami

Pliki pakietu produkcyjnego E01 (zlecenia ZERO-PAKIET-001..024; nazwy plikow z zlecen; zlecenie PAKIET-008 ma w nazwie "kling", a narzedziem docelowym jest Seedance 2.5, ECHO-048). Rejestr nie opiera sie na zadnym pliku pakietu jako zrodle faktow. Dwie kolumny pozycji sa wygenerowane z pol "Wplyw na pakiet i klipy" kart (kontrola skryptem w scratchpadzie: suma zbioru OTWARTYCH i zbioru ROZSTRZYGNIETYCH w kazdym wierszu PK = zbior kart z tym PK w polu Wplyw; pozycje otwarte w kolejnosci z sek. 2.2, rozstrzygniete wg numeru; kolumna "Co plik musi zrobic z odpowiedziami" powoluje wylacznie RD z tych dwoch kolumn tego samego wiersza). Pozycje ROZSTRZYGNIETE plik stosuje wg pola "Rozstrzygniecie" karty i wpisu ECHO (sek. 1.5), nie wg wariantow karty; wykonanie zmian w scenariuszach nalezy do osobnego tematu (ECHO-070).

| Plik pakietu | Plik | Zlecenie | Pozycje OTWARTE, ktore go dotycza (kolejnosc wg sek. 2.2) | Pozycje ROZSTRZYGNIETE, ktore go dotycza (wg numeru) | Co plik musi zrobic z odpowiedziami |
|---|---|---|---|---|---|
| PK-A01 | `A01_biblia_serialu.md` | ZERO-PAKIET-001 | RD-K03, RD-K02, RD-K04, RD-K23, RD-K11, RD-K14, RD-K26 | RD-K06, RD-P01 | zasady narracji i swiata (RD-K02, K03, K04, K14, P01; kierunek z ECHO-020); bez nowych faktow |
| PK-A02 | `A02_przewodnik_wizualny.md` | ZERO-PAKIET-002 | RD-K12, RD-K15, RD-P08, RD-K18, RD-K28, RD-K31, RD-P25, RD-P28, RD-P29 | brak | palety, epoki, typografia (RD-K12, K15, P08); look serialu (RD-P28); jedna konwencja napisow |
| PK-A03 | `A03_biblia_postaci.md` | ZERO-PAKIET-003 | RD-K02, RD-K17, RD-K08, RD-K20, RD-K30, RD-P15, RD-K05, RD-K09, RD-K11, RD-K13, RD-K22, RD-K25, RD-K27, RD-K32, RD-P24 | RD-K07, RD-K16, RD-K24 | arkusze postaci: wlosy, kostiumy, wiek, epoki, podobienstwo Very i Agi (RD-K02, K16, K17, K20, K22, K24) |
| PK-A04 | `A04_arkusze_glosow.md` | ZERO-PAKIET-004 | RD-K10, RD-P15, RD-P04, RD-P17 | brak | jezyk, akcent i glos postaci (RD-K10, P04, P15, P17) |
| PK-A05 | `A05_biblia_lokacji.md` | ZERO-PAKIET-005 | RD-K04, RD-K30, RD-K21, RD-K05, RD-K14, RD-K28, RD-K31 | brak | karty lokacji: pokoj Karoliny, mieszkanie Very i Marka, PSE, BSL-4, Oslo (RD-K21, K31, K04) |
| PK-A06 | `A06_biblia_rekwizytow_i_ciaglosci.md` | ZERO-PAKIET-006 | RD-K03, RD-K12, RD-K17, RD-K04, RD-K08, RD-K15, RD-K19, RD-P08, RD-K30, RD-K21, RD-K09, RD-K13, RD-K25, RD-K26, RD-K27, RD-K28, RD-K29, RD-K31, RD-P18, RD-P24 | brak | rejestr rekwizytow i tekstow ekranowych (RD-K17, K19, K21, P08, P24) |
| PK-A07 | `A07_biblia_dzwieku.md` | ZERO-PAKIET-007 | RD-K03, RD-K04, RD-P03, RD-P06, RD-P07, RD-P19, RD-P26 | RD-K07 | mapa dzwieku i muzyki w dwoch warstwach (RD-P03, P06, P19) |
| PK-A08 | `A08_przewodnik_promptow_kling.md` | ZERO-PAKIET-008 | RD-K12, RD-P20, RD-K17, RD-K15, RD-P03, RD-P08, RD-K20, RD-K10, RD-P04, RD-P11, RD-K29, RD-P05, RD-P09, RD-P10, RD-P16, RD-P28 | RD-K16, RD-P12 | szablon promptu z zasadami stalymi (RD-K16, K17, P03, P04, P10, P12, P16) |
| PK-A09 | `A09_katalog_ujec_uzupelniajacych_i_przejsc.md` | ZERO-PAKIET-023 | RD-K19, RD-K23, RD-P06, RD-K18, RD-P11, RD-K14, RD-K26, RD-K28, RD-P07, RD-P29 | RD-K24, RD-P21, RD-P22, RD-P23 | typologia kadrow bez postaci i spis przejsc (RD-P21, P22, P23, K18, K19, P07); sek. 6 tego rejestru jako wejscie |
| PK-B01 | `B01_karta_sceny1.md` | ZERO-PAKIET-012 | RD-K30, RD-P02, RD-P18, RD-P25, RD-P26, RD-P28 | brak | karta Sceny 1 (RD-P02, P18) |
| PK-B03 | `B03_arkusz_dialogow_s1.md` | ZERO-PAKIET-013 | RD-K02, RD-K08, RD-K10, RD-P02, RD-P04, RD-K13, RD-K22, RD-K25, RD-P05, RD-P09, RD-P17 | brak | tabela kwestii PL i EN (RD-P04, P05, P17) |
| PK-B04 | `B04_arkusz_sygnalow_dzwiekowych_s1.md` | ZERO-PAKIET-014 | RD-P03, RD-P02, RD-P14, RD-P09, RD-P17, RD-P26, RD-P29 | brak | os dzwiekow w ms (RD-P09, P14, P03) |
| PK-B05 | `B05_arkusz_ciaglosci_s1.md` | ZERO-PAKIET-015 | RD-K30, RD-K21, RD-P02, RD-P14, RD-K27, RD-P05, RD-P10, RD-P16, RD-P18, RD-P24 | brak | ciaglosc klatek i rekwizytow (RD-P14, P16, P24, K21) |
| PK-B06 | `B06_paczka_referencji_s1.md` | ZERO-PAKIET-016 | RD-K17, RD-K20, RD-P15, RD-P02, RD-K27, RD-K32, RD-P16 | RD-K16 | referencje i obrazy referencyjne (RD-K16, K17, P15) |
| PK-B07 | `B07_kadry_uzupelniajace_i_przejscia_s1.md` | ZERO-PAKIET-024 | RD-P02, RD-K14 | RD-P21, RD-P22, RD-P23 | kadry uzupelniajace Sceny 1 (RD-P21, P22, P23, P02) |
| PK-C01 | `C01_tracker_produkcji.md` | ZERO-PAKIET-017 | RD-P20, RD-K23, RD-P10 | RD-K06, RD-P01, RD-P12 | tracker (decyzje jako zadania, RD wg kolejnosci z sek. 2.2) |
| PK-C02 | `C02_kontrola_jakosci.md` | ZERO-PAKIET-018 | RD-P03, RD-P14, RD-P05, RD-P09, RD-P26 | RD-P23 | kryteria kontroli (RD-P09, P03, P05, P23) |
| PK-C03 | `C03_budzet_i_koszty.md` | ZERO-PAKIET-009 | RD-P20, RD-P10, RD-P19 | RD-P01, RD-P12, RD-P21, RD-P22 | koszt wg RD-P01, P10, P12, P20, P22 |
| PK-C04 | `C04_prawa_i_licencje.md` | ZERO-PAKIET-010 | RD-K15, RD-P15, RD-P11, RD-P13, RD-P19 | RD-P12 | prawa i licencje (RD-K15, P11, P15, P19; temat ECHO-023) |
| PK-D01 | `D01_plan_montazu.md` | ZERO-PAKIET-019 | RD-K19, RD-P08, RD-K23, RD-P06, RD-K18, RD-P14, RD-K05, RD-K09, RD-K29, RD-K32, RD-P07, RD-P25, RD-P29 | RD-K07, RD-P01, RD-P21, RD-P22 | plan montazu (RD-K18, K23, P06, P07, P08) |
| PK-D02 | `D02_plan_polskiego_glosu.md` | ZERO-PAKIET-020 | RD-K10, RD-P04, RD-P17 | brak | plan polskiego glosu (RD-K10, P04, P17) |
| PK-D03 | `D03_muzyka_grade_eksport.md` | ZERO-PAKIET-021 | RD-P03, RD-P06, RD-P13, RD-P19, RD-P25, RD-P26, RD-P28 | brak | muzyka, grade i eksport (RD-P03, P06, P13, P19) |
| PK-E02 | `E02_wersje_i_plan_testow.md` | ZERO-PAKIET-022 | RD-P20, RD-K02, RD-P04, RD-P11, RD-P13 | RD-P01, RD-P12, RD-P23 | plan testow: test zerowy i filtry (RD-P20, P11) |
| PK-E01 | `E01_rejestr_decyzji_kanonicznych.md` | ZERO-PAKIET-011 | wszystkie OTWARTE | wszystkie ROZSTRZYGNIETE | po odpowiedziach: aktualizacja statusow i wpisy ECHO |

Pozostale powiazania:

| Dokument | Powiazanie | Pozycje rejestru |
|---|---|---|
| ZERO-PROD-002 (`scena1_kling.md`; w pakiecie punkt "B02: lista ujec z osia ms") | plik Sceny 1 (K01-K08, 75 s) pisany pod Kling 4.0, zrodlo formatu (ECHO-048); jego pytania P-1..P-11 sa wlaczone do rejestru (P-7 jako RD-P25, P-8 jako RD-P26, kazde z wlasnymi wariantami) | RD-K16, RD-K17, RD-P02, RD-P03, RD-P04, RD-P05, RD-P08, RD-P09, RD-P10, RD-P12, RD-P14, RD-P15, RD-P16, RD-P17, RD-P18, RD-P19, RD-P20, RD-P21, RD-P22, RD-P24, RD-P25, RD-P26 |
| ZERO-PROD-003 (wersja .txt Sceny 1) | po odpowiedziach na pytania Sceny 1; ECHO-038 | RD-P02, P04, P05, P08, P12, P16..P18, P24, P25, P26 |
| ZERO-UJECIA-001..023 (ECHO-044: podzial sekwencji E01 na ujecia; zlecenia w `autobot/zlecenia/`) | pliki zalezne: wykorzystaja odpowiedzi o kolejnosci segmentow, metrazu, kadrach bez postaci i przejsciach; luki w czasie sa tam jawne i nie wypelniane trescia | RD-K18, RD-K23, RD-P01, RD-P21, RD-P22, RD-P23 |
| ZERO-KANON-001 (tabela zmian kanonicznych; temat wskazany w ECHO-050, ECHO-051, ECHO-053 i ECHO-070) | miejsca zmian w scenariuszach wynikajace z ECHO-050..058 i ECHO-060; wedlug wpisow tabela nie wpisuje nowych faktow ponad decyzje | RD-K02, RD-K06, RD-K07, RD-K12, RD-K14, RD-K16, RD-K23, RD-K24, RD-K27, RD-P01 |
| ZERO-KANON-002 (wdrozenie zmian w scenariuszach; ECHO-070) | edycja plikow scenariuszy E01 i E02 po backupie (G4) zgodnie z ECHO-050..058 i ECHO-060; po edycji numery linii `SC Lnn` cytowane w rejestrze i hash SC (sek. 12.1) wymagaja odswiezenia (sek. 11 poz. 14) | te same pozycje co ZERO-KANON-001 |
| ZERO-PAKIET-025 (wariant anime; ECHO-059) | wedlug wpisu pliki A02, A03, A05 i A08 dostaja wariant anime obok realistycznego; ostateczny wybor stylu to pozniejsza decyzja wlasciciela | RD-P28 |
| ZERO-PAKIET-026 (instrukcja audio ElevenLabs dla E01; ECHO-067, ECHO-068, ECHO-070) | instrukcja glosu z polem KONTEKST wg ECHO-068; zalozenie wlasciciela o glosie z ElevenLabs: ECHO-062 | RD-P04, RD-P15 |
| ZERO-RESEARCH-009 (Seedance 2.5 i ElevenLabs krok po kroku; ECHO-066) | wedlug wpisu wybor sciezki pozostaje wlasciciela (`DEC L72` `wybor sciezki pozostaje Twoj`); rejestr nie wybiera sciezki (ECHO-027) | RD-P04, RD-P12 |
| ZERO-INTEG-001 (skrypt REST Seedance i ElevenLabs; ECHO-069) | wybor drogi na czystym REST API jest ECHO-069 (RD-P12); klucze wylacznie ze zmiennych srodowiskowych | RD-P12 |
| ZERO-UJECIA-006b..011b (warstwa wykonania aktorskiego; ECHO-064) | rozwija ECHO-047 dla plikow ujec; brak pozycji rejestru | brak |
| ZERO-PLAN-002 (dokument zbiorczy pakietu, po fali 3) | korzysta z listy decyzji jako stanu "otwarte decyzje" | wszystkie |
| `scenariusze/` i temat poprawek scenariusza | po odpowiedziach: backup (G4), edycja, regeneracja beatow, rozpiski i czytanek; G1 chroni scenariusze w tematach analizy i pakietu; zgoda wlasciciela na edycje scenariuszy E01 i E02 w zakresie ECHO-050..058 i ECHO-060: `DEC L76` `zgode na edycje plikow` (temat ZERO-KANON-002; E03 nietkniety, ECHO-005) | RD-K02..RD-K32, RD-P01 |
| ZERO-ANALIZA-003 (`docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md`) | wejscie rzedu 4; po ewentualnych zmianach raportu rejestr wymaga odswiezenia | wszystkie z zrodlem AN3 |
| ZERO-RESEARCH-004 (ECHO-023, warunki komercyjne i filtry) | rozstrzyga BRAK DANYCH o filtrach, prawach do twarzy i glosu | RD-K15, RD-P11, RD-P15, RD-P19 |

---

## 11. Co jeszcze dolozyc (PROPOZYCJE)

Wszystko ponizej to PROPOZYCJA Operatora (nie kanon). Kolumna "Decyzja wlasciciela" mowi, czy pozycja wymaga rozstrzygniecia.

| Nr | Co dolozyc | Uzasadnienie | Decyzja wlasciciela |
|---|---|---|---|
| 1 | Formularz odpowiedzi (lista "RD-xx = litera" z data) i zasada wpisu ECHO po kazdej odpowiedzi | DEC L3: wpis tylko po jednoznacznej odpowiedzi; rejestr latwiej aktualizowac z jednolitym zapisem | nie (technika) |
| 2 | Temat poprawek scenariusza E01 po decyzjach (kolejnosc wg AN1 f1: struktura, os informacji, logika blokow, watki, rytm konca, punktowe, fakty, dokumentacja); dla ECHO-050..058 i ECHO-060 zgoda jest w ECHO-070 (ZERO-KANON-002), dla pozycji nadal OTWARTYCH najpierw odpowiedzi | G1-G4; scenariusz zmienia tylko osobny temat po backupie | zgoda: ECHO-070 (pozycje rozstrzygniete); pozostale: tak (zlecenie tematu po odpowiedziach) |
| 3 | Aktualizacja dokumentow produkcyjnych rzedu 4 (U06 przejscia, N01, N02, N08, rozpiska) osobnym tematem po decyzjach | sprzecznosci z SC w RZ-04..RZ-06, RZ-20 powstaly ze starszych wersji scenariusza (AN3 R-20); G6 zabrania zmian w materialach zrodlowych w tym temacie | tak (zlecenie tematu) |
| 4 | Odswiezenie rejestru po ewentualnych zmianach raportu ANALIZA-003 (wejscie rzedu 4; punkty R-36..R-39 raportu nie sa uzyte w rejestrze) | rejestr korzysta z pytan Q1..Q31 i pol Decyzja raportu (sek. 0.1) | nie (porzadek procesu) |
| 5 | Dostosowanie do Seedance 2.5 dokumentow pakietu pisanych pod Kling 4.0, po odpowiedzi na RD-P10 (droga uruchomienia RD-P12 jest rozstrzygnieta w ECHO-069) | ECHO-048 pkt 16A: dokumenty pakietu pisane pod Klinga do dostosowania; wariant i rozdzielczosc nie sa rozstrzygniete | nie (zakres zlecen pakietu) |
| 6 | Macierz zaleznosci decyzji (graf RD -> pliki pakietu) jako osobny diagram | ulatwia wybor kolejnosci odpowiedzi; sek. 2.2 i 6.5 daja zalazek | nie (technika) |
| 7 | Rejestr decyzji E02 i E03 jako osobne tematy po decyzjach E01 | sek. 8 zbiera tylko informacyjnie; ECHO-005 wylacza E03 do odwolania | tak (zakres) |
| 8 | Wlaczenie wynikow RESEARCH-004 (filtry, prawa do twarzy i glosu, licencje) do kart RD-K15, RD-P11, RD-P15, RD-P19 | zamknie BRAK DANYCH o filtrach tresci (G-M22) | nie (po wykonaniu tematu) |
| 9 | Protokol testu zerowego pod Seedance 2.5 (jeden klip, np. K05, minimum 4 s): zgodnosc siatki 24 fps z osia w ms, tempo mowy EN i ruch ust (pod glos polski poza modelem, RD-P04), dwoch mowcow w klipie, skutecznosc zdania "no BGM", klatki startowej i koncowej oraz przedluzania (extend) | odpowiada na BRAK DANYCH G-M9, G-M11, G-M12, G-M13, G-M17, G-M18, G-M19; zasila RD-P04, RD-P09, RD-P14, RD-P16 | tak (zgoda na koszt, RD-P20) |
| 10 | Dziennik zmian rejestru (wersja, data, hash) po kazdej odpowiedzi | PK-E02 (wersje i hashe); powtarzalne audyty | nie (technika) |
| 11 | Checklista zatwierdzania kadrow uzupelniajacych (zgodnosc z SC, brak nowych faktow, typ z ECHO-041) | RD-P23 jest rozstrzygnieta (ECHO-061, odpowiedz wlasna); wejscie dla PK-C02; kryteria S-D2 i S-D7 obowiazuja dla kazdego pliku pakietu | nie (technika; wlasciciel nie zatwierdza wypelnien, ECHO-061) |
| 12 | Lista postaci epizodycznych bez arkuszy (Joanna, Beata, Agnieszka, Ela, dyzurna, Marcin glosem, prezenterka, epidemiolog, premier, lekarz z Berlina, rzeczniczka WHO, doktorantka, studentka, pacjent) | AN3 L-01; RD-K22 i RD-K24 dotycza czesci z nich | tak (zakres arkuszy, PK-A03) |
| 13 | Spis tekstow ekranowych z decyzja "w klipie / w montazu" | AN3 L-10; wejscie dla RD-P08 | tak (RD-P08) |
| 14 | Odswiezenie numerow linii `SC Lnn` i hasha SC w rejestrze po wdrozeniu zmian w scenariuszach (ECHO-070) | cytaty rejestru wskazuja linie obecnej wersji scenariusza (hash w sek. 12.1); po edycji pliku numery linii i hash sie zmienia | nie (porzadek procesu) |
| 15 | Wpis ECHO do sprostowania odczytow Orkiestratora uzytych jako podstawa kart (ECHO-050, -053, -055, -058, -069) | karty cytuja odczyty jako odczyty (sek. 1.5); sprostowanie wlasciciela zmienia status odpowiedniej karty | tak (jedno zdanie wlasciciela, jesli odczyt jest bledny) |

---

## 12. Kontrola zakresu i hashe

- **Pliki zmienione przez Operatora:** wylacznie `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` (plik z allowlisty). Zadnego pliku wejsciowego (`scenariusze/`, `autobot/`, `docs/analiza/`, `docs/research/`, `docs/produkcja/ZERO-PROD-002-*`, `docs/przeglad-2026-11-27/`, uploads, kopia archiwum) nie edytowano.
- **Pliki pomocnicze:** skrypty edytujace i weryfikujace (wstawianie cytatow z plikow zrodlowych z kontrola dopasowania, walidacja kart, kontrola zaleznosci) leza w scratchpadzie sesji (`/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/p011r4/`, `.../scratchpad/p011r6/` i `.../scratchpad/p011r7/`), poza repozytorium. Zadne skrypty z archiwum ani z uploadow nie byly uruchamiane.
- **Siec i sekrety:** brak odczytow sieci, kont, kluczy, wywolan API i generowania obrazow, glosow lub wideo; brak sekretow w pliku.
- **Git:** brak polecen zmieniajacych stan (commit, push, add, checkout).
- **Cytaty:** kazdy cytat w odwrotnych apostrofach w formie `PLIK Lnn` jest doslownym fragmentem wskazanej linii pliku zrodlowego; skrypt kontrolny w scratchpadzie sprawdza to dla calego pliku (tez dla cytatow wpisanych recznie) i zglasza kazde niedopasowanie.
- **Kontrola mechaniczna kart:** kazda karta ma wszystkie pola (typ, zrodla, pytanie, kontekst, trzy warianty A/B/C po dwa plusy i dwa minusy (wyjatek: RD-K08 ma dodatkowo wariant D, neutralny z AN1 D-07), wplyw na pakiet i klipy, zaleznosci, status, kolejnosc); karty RD-K01 i RD-P27 maja pola Status, Zrodla, Kontekst historyczny, Co zostaje otwarte i Kolejnosc; karty rozstrzygniete wpisami ECHO-050..070 zachowuja pelna tresc (warianty A/B/C) i maja dodatkowo pola Rozstrzygniecie i Co zostaje otwarte; karty czesciowo rozstrzygniete i z kontekstem ECHO maja pole Decyzje ECHO dotykajace pozycji; liczniki w sek. 2.1 sa wyliczone z kolumny Status; brak pustych komorek; numery kolejnosci pozycji OTWARTYCH nie powtarzaja sie i nie maja luk (pozycje ROZSTRZYGNIETE nie maja numeru); dla kazdej pary "X zalezy od Y" numer Y jest mniejszy niz numer X; wiersze indeksu 2.1, tabeli 2.2 i pytan Q w sek. 9 odpowiadaja kartom; suma kolumn pozycji otwartych i rozstrzygnietych w wierszach sek. 10 = zbior kart z danym PK w polu Wplyw, a RD powolane w ostatniej kolumnie wiersza naleza do jednej z tych dwoch kolumn; sek. 6.5 = odwrocenie kolumn "Decyzje zalezne" tabel 6.3 i 6.4. Liczby w tych kontrolach nie sa wpisane do pliku, bo wynikaja z jego tresci.
- **Pliki zywe:** DEC (`autobot/DECYZJE.md`), SCN (`autobot/SCENARIUSZE.md`), ZL (zlecenie tematu) i pliki w rundach nie maja hasha w pliku; sa cytowane po identyfikatorach (ECHO-nnn z numerem linii wg stanu 2026-12-05; S-D1..S-D7, S-U8, S-U9; ID tematu), zgodnie z ECHO-065 pkt 4.
- **Ranking i narzedzie (ECHO-027):** plik nie zawiera rankingu ani rekomendacji wyboru narzedzia lub wariantu; wartosci kosztow i parametrow to dane zatwierdzonych badan z oznaczeniem pewnosci.
- **E03:** poza zakresem (ECHO-005); pojawia sie tylko w sek. 8 jako informacja.

### 12.1 Hashe plikow wejsciowych

Hashe policzone `sha256sum` 2026-12-05: pierwsza kolumna na poczatku pracy nad ta sekcja, druga w kontroli koncowej tuz przed oddaniem pliku. Te same hashe sa w sek. 0.2. Zgodnosc = oba hashe takie same (pliki wejsciowe nie byly edytowane przez Operatora). Pliki zywe (DEC, SCN, ZL) nie maja hasha w tej tabeli ani w sek. 0.2: DEC jest cytowany po ECHO-nnn i numerze linii (stan 2026-12-05), SCN po identyfikatorach scenariuszy S-D1..S-D7, S-U8, S-U9, ZL po identyfikatorze tematu. Hashe AN3 i AN3T (raport.md i tabela_rozbieznosci.md raportu ANALIZA-003) sa zgodne z wartosciami wskazanymi przez Orkiestratora: AN3 `785f9e30f8a7491086aa04816791d0264c22f66819d3e52f153cd497fe01f43e`, AN3T `2126bfb0cc8a01916201121b6548ffdc69e3710ec964a233aa4cd0b5c846e8c3`.

| ID | Plik | SHA-256 przy edycji sekcji 12 | SHA-256 w kontroli koncowej | Zgodnosc |
|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` | zgodny |
| MF | `scenariusze/MANIFEST.sha256` | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` | zgodny |
| DEC | `autobot/DECYZJE.md` | brak hasha (plik zmienia sie w trakcie pracy) | brak hasha | nie dotyczy (cytaty wg ID ECHO i linii) |
| WT | `autobot/WYBORY_TRWALE.md` | `ee45294c95ca493afaa6ef61a6ba2c4edf0dc53699fbf46d0adff0aa05e97f7b` | `ee45294c95ca493afaa6ef61a6ba2c4edf0dc53699fbf46d0adff0aa05e97f7b` | zgodny |
| SCN | `autobot/SCENARIUSZE.md` | brak hasha (plik zywy) | brak hasha (plik zywy) | nie dotyczy (cytowany po identyfikatorach) |
| ZL | `autobot/zlecenia/ZERO-PAKIET-011-rejestr-decyzji.md` | brak hasha (plik zywy) | brak hasha (plik zywy) | nie dotyczy (cytowany po identyfikatorach) |
| PL | `PLAN_WDROZENIA_ZERO.md` | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` | zgodny |
| AN1 | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` | zgodny |
| AN1T | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md` | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` | zgodny |
| AN2 | `docs/analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md` | `8bc020602acf7676af78f7c4baace96ee0054a08cf710962383c2b6aca596fcd` | `8bc020602acf7676af78f7c4baace96ee0054a08cf710962383c2b6aca596fcd` | zgodny |
| AN2T | `docs/analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md` | `209481c8ec979f72c35bd42866c888daad7ae1de0eb7ac3a327bc6dd7d626ee0` | `209481c8ec979f72c35bd42866c888daad7ae1de0eb7ac3a327bc6dd7d626ee0` | zgodny |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | `785f9e30f8a7491086aa04816791d0264c22f66819d3e52f153cd497fe01f43e` | `785f9e30f8a7491086aa04816791d0264c22f66819d3e52f153cd497fe01f43e` | zgodny |
| AN3T | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | `2126bfb0cc8a01916201121b6548ffdc69e3710ec964a233aa4cd0b5c846e8c3` | `2126bfb0cc8a01916201121b6548ffdc69e3710ec964a233aa4cd0b5c846e8c3` | zgodny |
| PRZ | `docs/przeglad-2026-11-27/decyzje_i_konsultacje.md` | `b797d3e1d1a71a3e7a04b226bed904ebb9bd34166b325cc7352c0b0789bb056f` | `b797d3e1d1a71a3e7a04b226bed904ebb9bd34166b325cc7352c0b0789bb056f` | zgodny |
| R1S | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/seedance.md` | `8b96637c192a59720af293fada9c31fb811b73c4c79f88710f3ea10bb21a75a0` | `8b96637c192a59720af293fada9c31fb811b73c4c79f88710f3ea10bb21a75a0` | zgodny |
| R2S | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/seedance.md` | `7eb598b6da6a9eed173ca113ef64f93eec5048ded4d38d01fb3a020ab1ccf7dd` | `7eb598b6da6a9eed173ca113ef64f93eec5048ded4d38d01fb3a020ab1ccf7dd` | zgodny |
| R3S | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/seedance.md` | `534edcb5f8c6e10c9ada819300b4ebcf5e6d7623db80255bd5a97ef5d8726239` | `534edcb5f8c6e10c9ada819300b4ebcf5e6d7623db80255bd5a97ef5d8726239` | zgodny |
| R5 | `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` | zgodny |
| P2 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` | zgodny |
| HO | `kopia archiwum: ZERO_HANDOFF_2026-10-11.md` | `3440280c454cb911328fdbb5e109ff2e2796fddb65bcf366a51c5db8f039d713` | `3440280c454cb911328fdbb5e109ff2e2796fddb65bcf366a51c5db8f039d713` | zgodny |
| ADR | `kopia archiwum: ZERO_DO_PRZENIESIENIA/ZERO_produkcja_flow/ZERO_decyzje_rewizja.md` | `97e2508fd3298463ffd8056977514e5ec454e5590a9ff9552e6bab4663f08b33` | `97e2508fd3298463ffd8056977514e5ec454e5590a9ff9552e6bab4663f08b33` | zgodny |
| ARS | `kopia archiwum: .../ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` | zgodny |
| N01 | `kopia archiwum: .../ZERO_E01_produkcja/01_nota_rezyserska.md` | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` | zgodny |
| N02 | `kopia archiwum: .../ZERO_E01_produkcja/02_charakterystyki_postaci.md` | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` | zgodny |
| N08 | `kopia archiwum: .../ZERO_E01_produkcja/08_noty_techniczne.md` | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` | zgodny |
| U03 | `uploads: 4582ead6-03_opisy_wizualne_scen.md` | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` | zgodny |
| U04 | `uploads: 8d6c4388-04_dzwiek_i_muzyka.md` | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` | zgodny |
| U05 | `uploads: d029e8a1-05_inserty_closeup.md` | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` | zgodny |
| U06 | `uploads: 4f2b6ba0-06_przejscia_scen.md` | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` | zgodny |
| U07 | `uploads: 758ebb13-07_podtekst_dialogowy.md` | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` | zgodny |
| UKS | `uploads: 85b2d98d-ZERO_konsultacja_scenariuszowa.md` | `147a2ac66f5d212b2672840b6266b483e2ac4d85af1a06bf7de44550de89ab22` | `147a2ac66f5d212b2672840b6266b483e2ac4d85af1a06bf7de44550de89ab22` | zgodny |
| UAF | `uploads: ee92a910-ZERO_instrukcje_dla_agenta_Flow.md` | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` | zgodny |
| UIF | `uploads: 9db824e4-ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` | zgodny |
| UAB | `uploads: 949ae02c-ZERO_metoda_AB_montaz.md` | `adfc08d896d22cdfdabe9bb949dd6db80febb4c5ee871270e39e75ed2bdd46c4` | `adfc08d896d22cdfdabe9bb949dd6db80febb4c5ee871270e39e75ed2bdd46c4` | zgodny |
| UVK | `uploads: 618926d1-ZERO_porownanie_Veo_vs_Kling.md` | `4159997a99842772df9f75af5bc242c183e74cd6fcc04515ae58f92653e71b2b` | `4159997a99842772df9f75af5bc242c183e74cd6fcc04515ae58f92653e71b2b` | zgodny |

### 12.2 Zgloszenia poza allowlista (do Orkiestratora; nie wykonywane przez Operatora)

- Dokumenty pakietu i zlecenia pisane pod Kling 4.0 (np. `autobot/zlecenia/ZERO-PAKIET-008-przewodnik-promptow-kling.md`, `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md`) wymagaja dostosowania do ECHO-048 pkt 16A; rejestr ich nie zmienia (RZ-19, RZ-21, RZ-22).
- `autobot/WYBORY_TRWALE.md` jest zrodlem rozbieznosci RZ-17 i RZ-18 (granice G1-G7, pula tematow, model rol) wobec ECHO-022, ECHO-042 i ECHO-043; aktualizacja pliku nalezy do Orkiestratora.
- Rejestr wymaga odswiezenia po kazdej zmianie raportu ANALIZA-003 (sek. 11, poz. 4).
- Po wdrozeniu ECHO-070 (ZERO-KANON-002) scenariusze E01 i E02 zostana zmienione; numery linii `SC Lnn` i hash SC w rejestrze wymagaja wtedy odswiezenia (sek. 11, poz. 14). Rejestr scenariuszy nie zmienia.
- Wpisy ECHO-050, -053, -055, -058 i -069 zawieraja odczyty Orkiestratora do sprostowania jednym zdaniem; rejestr cytuje je jako odczyty (sek. 1.5), a sprostowanie zmienilaby status kart RD-K02, RD-K06, RD-K07, RD-K14, RD-P01 lub RD-P12 (sek. 11, poz. 15).

### 12.3 Wykaz BRAK DANYCH uzytych w pliku

limit dlugosci pola promptu (G-M16); polski jako jezyk mowy oficjalnie (G-M8) i jakosc polskiej mowy, akcent (G-M10); poprawnosc ruchu ust dla polskiego i norweskiego (G-M9); klatka koncowa w wariancie flash (G-M2, G-M5); limit liczby mowcow w klipie (G-M11); wplyw polskiej probki glosu na mowe (G-M7); skutecznosc zdania wylaczajacego muzyke w naszych scenach (G-M12); skutecznosc klatek kluczowych i przedluzania na naszych kadrach (G-M5, G-M13); utrzymanie wygladu postaci z obrazow referencyjnych miedzy klipami (G-M6); dryf postaci i niechciane ciecia w dlugich klipach (G-M18); skutecznosc sterowania ruchem kamery z promptu (G-M19); parametr czasu zdarzenia (G-M17); czytelnosc tekstu w obrazie (RD-P08); filtry tresci i realistyczne twarze dla scen tego odcinka (G-M22; RD-P11, RD-P15); zrodla muzyki i licencje (RD-P19); dlugosc przenikania DISSOLVE i czasy mostow dzwiekowych w ms (sek. 6.4); kanal wydania (RD-P13); rok terazniejszosci (rok bezwzgledny osi Very i Agi, RD-K12, ECHO-051); format audio, znaczniki czasu i lip-sync przy glosie z ElevenLabs podlaczonym do Seedance (NIEPOTW. wg ECHO-062; RD-P04); tresc ujecia Dabrowskiego z Vera (RD-K07, ECHO-053); funkcja Wolskiej wg E03 (RD-K24, ECHO-052); konsekwencja zmiany Wolskiej dla generalicy Sowy (AN2 D-03, ECHO-052); poziomy i czas wejscia muzyki Sceny 1 wzgledem dialogu i ambientu w ms (RD-P26); czytelnosc przypisu w obrazie (RD-K29); wplyw opisu palety i swiatla w prompcie na wynik (RD-P28).

### 12.4 Poprawki rundy 2 (werdykt NAPRAW Final Control; tylko wskazany zakres)

| Zarzut | Co poprawiono | Gdzie |
|---|---|---|
| E-1-1 | dodano karty RD-K27, RD-K28, RD-K29, RD-K30 dla decyzji AN3 [KANON, lekki] (R-08, R-50, R-54, R-62); mapowanie pol Decyzja AN3 w 2.3 | sek. 2, 3, 7, 9 |
| E-1-2 | dodano karty RD-P25 (napis ZERO w Scenie 1, warianty z PROD-002 P-7) i RD-P26 (muzyka Sceny 1, wg P-8) | sek. 2.3, 4, 7, 9 |
| E-1-3 | twierdzenie o pliku spoza rejestru usuniete; opisy stanu innych plikow nie naleza do rejestru (patrz 12.6) | sek. 1.1, 7, 11, 12.2 |
| E-1-4 | kolejnosc wyliczona jako sortowanie topologiczne pola "zalezy od"; poziom zaleznosci zastapil skale tematyczna; usuniete dwa cykle zaleznosci | sek. 0.4, 2, 3, 4, 6, 9 |

### 12.5 Poprawki rundy 3 (werdykt NAPRAW Final Control; tylko wskazany zakres)

| Zarzut | Co poprawiono | Gdzie |
|---|---|---|
| E-2-1 | odstepy w czasie w RD-K04 liczone z naglowkow T w SC (cytaty z numerami linii) | sek. 3 (RD-K04) |
| E-2-2 | mapowanie AN1 E01-27 na RD-K29 i N-10 na RD-K30 | sek. 2.1, 2.3, 3 |
| E-2-3 | dodana karta o narzedziu produkcyjnym (RD-P27; od rundy 4 rozstrzygnieta, ECHO-048) i mapowanie PL D2, PRZ pyt. 8 | sek. 2, 4, 7, 9 |
| E-2-4 | dodane karty RD-K31 (AN3 L-02) i RD-P28 (AN3 L-03) | sek. 2-4, 9 |
| E-2-5 | sek. 10 i 6.5 generowane z pol kart i kolumn tabel (jedno zrodlo prawdy) | sek. 6.5, 10 |
| E-2-6 | dodany wariant D (neutralny) w RD-K08 | sek. 3, 9 |

### 12.6 Poprawki rundy 4 (wznowienie po ECHO-048; zarzuty rund 1-3 o spojnosc)

| Zakres | Co poprawiono | Gdzie |
|---|---|---|
| Narzedzie docelowe Seedance 2.5 (ECHO-048) | naglowek, sek. 0-1, karty o dialogu, dzwieku, klatkach, obrazach referencyjnych, wariancie, drodze uruchomienia, tescie zerowym i minimum klipu przepisane pod Seedance 2.5; sek. 5 przepisana wg R1S, R2S, R3S, R5 z BRAK DANYCH tam, gdzie badania milcza (limit promptu, filtry tresci, parametr czasu zdarzenia, polski); wzorce wykonania W-A..W-M i tabele 6.3-6.4 dostosowane; RD-P27 rozstrzygnieta (ECHO-048) | sek. 0, 1, 3-7, 10-12 |
| Nowe pytania AN3 Q21..Q31 | karty RD-K32 (AN3 Q31, R-10) i RD-P29 (AN3 Q23, R-67); RD-P15 i RD-P16 wg Q22 i Q21; mapowanie 2.3 rozszerzone; kolejnosc, indeks 2.1, tabela 2.2 i pytania Q wygenerowane na nowo z jednej listy zaleznosci | sek. 2, 3, 4, 9 |
| Spojnosc wewnetrzna (zarzuty rund 1-3) | z tekstu usuniete twarde liczby, ktore wynikaja z tresci (liczby kart, pytan, cytatow, zakresy numerow); numery linii AN3 odswiezone wg biezacego raportu; kazdy skrot uzyty w cytatach ma definicje w sek. 0.2; odnosniki RD-, RZ-, KB-, PR-, G-M i Q- sprawdzone skryptem | caly plik |
| Stan innych plikow | usuniete opisy stanu plikow spoza rejestru (rejestr tematow, plik A01, status raportu ANALIZA-003, kolumna "stan" w sek. 10); punkty AN3 R-36..R-39 nie sa uzyte jako zrodlo | sek. 0.1, 0.2, 1, 2.3, 10-12 |
| [KANON, lekki] R-54 i R-62; P-7 | R-54 i R-62 maja karty RD-K29 i RD-K30; P-7 (napis ZERO) -> RD-P25, a napisy T, P1-P4, paski i wstawki -> RD-P08 i RD-P29 | sek. 2.3, 3, 4 |

### 12.7 Poprawki rundy 5 (werdykt NAPRAW Final Control po rundzie 4; tylko wskazany zakres)

| Zarzut | Co poprawiono | Gdzie |
|---|---|---|
| E-4-1 | w wariancie C karty RD-P06 minimum klipu wynosi 4 s (G-M1; zgodnie z wariantem A tej karty); pozostalosc po Klingu usunieta | RD-P06, wariant C |
| E-4-2 | KB-02 nie wskazuje RD-P07 (RD-P07 dotyczy czarnych ekranow sc. 14); przejscie do sc. 2 to PR-01; KB-07 wskazuje RD-K28 (plan stanow mapy PSE); tabela 6.5: wiersz RD-K28 dodany, KB-02 usuniety z wiersza RD-P07; zgodnosc tabeli 6.5 z kolumnami tabel 6.3 i 6.4 sprawdzona skryptem w obie strony | sek. 6.3, 6.5 |
| E-4-3 | definicje w sek. 0.2: HO (adres `HO sek. 4A pkt 3`), BS2 i BS8, A01/A02/A08 wobec PK-xx, UJECIE n, oznaczenia P2 (Pn, Tn, Zn, En, Kxx), Un rozpiski ARS, nazwy wlasne ze zrodel; w RD-K20 `A08` zastapione przez N08; w RD-K25 `HO A3` zastapione przez `HO sek. 4A pkt 3`; w RD-K02, RD-K16 i RD-K20 oznaczenie `A03` samo zastapione przez `PK-A03` (a `arkusz A03 Aga` przez `arkusz Agi w PK-A03`); w RD-P02 U2 i U6 opisane jako ujecia rozpiski; w KB-15..KB-17 `U1`, `U3`, `U4` zastapione przez `UJECIE n` z cytatem linii SC | sek. 0.2, RD-K02, RD-K16, RD-K20, RD-K25, RD-P02, sek. 6.3 |

### 12.8 Poprawki wskazanych zarzutow (jednorazowa dodatkowa runda, ECHO-049; tylko wskazany zakres)

| Zarzut | Co poprawiono | Gdzie |
|---|---|---|
| 1 (kosmetyczny) | spis tresci wymienia 12.1-12.8 (stary zapis konczyl sie na 12.6) | spis tresci |
| 2 (sek. 10, kolumna 5) | z ostatniej kolumny usunieto RD niepowolane w kolumnie "Pozycje rejestru" tego samego wiersza: RD-K15 (PK-A05) i RD-K24 (PK-A06) wg zarzutu oraz, jako ta sama klasa niezgodnosci wykryta skryptem kontrolnym, RD-K01 (PK-A01; kierunek ECHO-020 zapisany jako "kierunek z ECHO-020") i RD-P14, RD-P09 (PK-E02); karty RD-K15 i RD-K24 bez zmian (pole Wplyw nie wskazuje PK-A05 ani PK-A06); opis metody sek. 10 i punkt kontrolny sek. 12 doprecyzowane (kolumna 5 jest podzbiorem kolumny 4) | sek. 10, 12 |
| 3 (kosmetyczny) | legenda 0.3 definiuje [TECH], F0..F7 (odnosniki F5 i F7) oraz T0, T-n, T+n | sek. 0.3 |
| 4 (kosmetyczny) | opisy stanu innych plikow lub tematow zastapione neutralnym odsylaczem do sciezki lub formula "wyniki tematu nie sa wejsciem rejestru": wiersz P2 w sek. 0.2, wpis ECHO-023 w sek. 1.2, karta RD-K15 (kontekst), karta RD-P02 (status), karta RD-P15 (kontekst), G-M22 w sek. 5 | sek. 0.2, 1.2, 3, 4, 5 |
| Hashe wejsc | hashe AN3 i AN3T przeliczone `sha256sum` 2026-12-05 i zgodne z wartosciami wskazanymi przez Orkiestratora (sek. 12.1); ZL przeliczony; DEC bez hasha (plik zmienia sie w trakcie pracy), cytaty wg ID ECHO i linii; mapowanie punktow AN3 po przeliczeniu: R-30 (Q21) i R-34 (Q3) przeniesione z listy "bez osobnej decyzji" do mapowania na RD-P16 i RD-P02 (zgodnie z polami Zrodla tych kart) | sek. 0.2, 2.3, 12.1 |
| Naglowek | licznik rundy usuniety z naglowka; wpisy ECHO-049 dodane do listy pozostalych wpisow w sek. 1.2 | naglowek, sek. 1.2 |

### 12.9 Poprawki wskazanych zarzutow i aktualizacja o ECHO-050..070 (ECHO-065; tylko wskazany zakres)

| Zarzut | Co poprawiono | Gdzie |
|---|---|---|
| E-6-1 (merytoryczny) | pozycje rozstrzygniete wpisami ECHO-050..070 maja status ROZSTRZYGNIETA z numerem ECHO i wybranym wariantem (cytat odpowiedzi wlasciciela; odczyty Orkiestratora oznaczone jako odczyty): RD-K06, RD-K07, RD-K16, RD-K24, RD-P01, RD-P12, RD-P21, RD-P22, RD-P23; czesciowo rozstrzygniete (OTWARTA, czesc): RD-K02, RD-K14, RD-K27; z kontekstem ECHO bez rozstrzygniecia: RD-K12, RD-K23, RD-P04, RD-P15, RD-P28; pozostale karty bez decyzji zostaja OTWARTE; zaktualizowane: liczniki i legenda statusow, indeks 2.1, numeracja i poziomy zaleznosci 2.2 (wyliczone od nowa ta sama zasada), pytania Q-nn w sek. 9, sek. 6.1-6.2, 7 (RZ-28 i dopiski STAN PO ECHO), 8, 10 (zaleznosci od plikow pakietu i dokumentow), 11 i 12; nowa sek. 1.5 (wpisy ECHO-050..070 i ich skutek); bez nowych faktow ponad decyzje | sek. 0.3, 1.5, 2, 3, 4, 6-12 |
| E-6-2 (kosmetyczny) | hash `autobot/SCENARIUSZE.md` usuniety z sek. 0.2 i 12.1 (plik zywy); SCN cytowany po identyfikatorach scenariuszy S-D1..S-D7, S-U8, S-U9; ten sam zapis dla DEC i ZL | sek. 0.2, 12.1 |
| Hashe stabilnych plikow | przeliczone `sha256sum` tuz przed oddaniem pliku (sek. 12.1 i 0.2); hashe AN3 i AN3T zgodne z wartosciami wskazanymi przez Orkiestratora; plikow zywych, plikow w rundach i zlecen nie hashowano | sek. 0.2, 12.1 |
| Naglowek | bez licznika rundy; zakres aktualizacji podany jako ECHO-065 | naglowek |

*Koniec pliku.*
