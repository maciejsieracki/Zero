# ZERO — E01 ADAM — Rejestr decyzji kanonicznych i produktowych

| Pole | Wartosc |
|---|---|
| ID tematu | ZERO-PAKIET-011-rejestr-decyzji (pozycja pakietu E01: "Rejestr decyzji kanonicznych"; ECHO-040, fala 1) |
| Plik | `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` |
| Data | 2026-11-28 |
| Rola, runda | Operator (Sonnet 5.5, ECHO-042), runda 3 z 3 (poprawki E-2-1..E-2-6 po werdykcie NAPRAW Final Control; poprawiono tylko wskazane miejsca, patrz sek. 12.5) |
| Narzedzie docelowe | Kling 4.0 (ECHO-037); rejestr nie wybiera i nie ocenia narzedzi (ECHO-027) |
| Zakres | odcinek E01 (E03 poza zakresem, ECHO-005); szczegolowo tylko Scena 1 (tam, gdzie decyzja jej dotyczy); inne sceny tylko na poziomie wymaganym przez dana pozycje |
| Charakter pliku | Rejestr PYTAN i stanu decyzji. Nie rozstrzyga kanonu ani produktu za wlasciciela (G2, G3). Warianty A/B/C to PROPOZYCJE do wyboru; odpowiedz wlasciciela staje sie wpisem ECHO. Kolejnosc rozstrzygania to PROPOZYCJA, nie decyzja. |
| Czego plik nie robi | nie zmienia scenariusza ani innych plikow wejsciowych; nie zawiera nowych faktow kanonu (imion, dat, zdarzen, kwestii); nie generuje obrazow, glosow ani wideo; nie uzywa sieci, kont, kluczy ani API |

**Spis tresci:** 0 naglowek i legenda; 1 decyzje juz podjete (ECHO) i ustalenia archiwalne; 2 indeks zbiorczy, poziomy zaleznosci i kolejnosc, mapowanie zrodel; 3 karty decyzji kanonicznych; 4 karty decyzji produktowych; 5 granice modelu (Kling 4.0); 6 kadry bez postaci i przejscia (ECHO-041); 7 rozbieznosci zrodel; 8 E02 i E03 (informacyjnie); 9 pytania ABC do wlasciciela; 10 powiazania z plikami pakietu; 11 co jeszcze dolozyc; 12 kontrola zakresu i hashe (12.1 hashe, 12.2 zgloszenia, 12.3 BRAK DANYCH, 12.4 i 12.5 poprawki rund 2 i 3).

---

## 0. Zrodla, hierarchia i legenda

### 0.1 Hierarchia przy sprzecznosci (zlecenie)

scenariusz E01 (rzad 1) > decyzje wlasciciela ECHO (rzad 2) > raport ANALIZA-003, ANALIZA-001 i dokumenty produkcyjne (rzad 4). Sprzecznosci zrodel sa zapisane jawnie z dwoma cytatami (oznaczenie ROZBIEZNOSC ZRODEL, zbiorczo w sek. 7) i NIE sa rozstrzygane: wlasciciel decyduje (G3). Raport ANALIZA-003 jest po kontroli Evaluatora, ale bez formalnego zamkniecia i niezacommitowany; uzyty jako wejscie rzedu 4 (jego otwarte decyzje: pytania Q1..Q20 oraz wszystkie pozycje R z polem Decyzja oznaczonym [KANON] lub [PRODUKT], w tym R-08, R-41, R-50, R-54, R-62, oraz luki L-02 i L-03 z oznaczeniem [KANON, lekki] i [PRODUKT], sa zebrane w sek. 2-4).

### 0.2 Lista plikow wejsciowych (tylko odczyt) z hashami SHA-256

Hashe policzone `sha256sum` 2026-11-28 przed praca i ponownie po pracy (sek. 12). Skroty uzywane w cytatach: SC = scenariusz E01; RT = `autobot/REJESTR_TEMATOW.md`; PKA01 = `docs/produkcja/pakiet/A01_biblia_serialu.md` (zatwierdzony plik pakietu A01); DEC = `autobot/DECYZJE.md`; N01, N02, N08 = pliki 01, 02, 08 z `ZERO_E01_produkcja` (w ANALIZA-003 nazwane A01, A02, A08); U03..U07 = pliki 03..07 z uploadow; P2 = PROD-002. Cytat `SC L16` oznacza linie 16 pliku SC; tekst w odwrotnych apostrofach jest doslownym fragmentem tej jednej linii (zweryfikowany skryptem pomocniczym w scratchpadzie sesji). `AN1`, `AN2`, `AN3` = raporty ANALIZA-001, -002, -003, powolania wedlug ID punktu (np. AN1 E01-02, AN3 R-07, AN3 Q8). `PL` = PLAN_WDROZENIA_ZERO.md (D1-D16). `R1K`, `R2K`, `R3K` = pliki `kling.md` badan RESEARCH-001, -002, -003; `R5` = zestawienie zbiorcze; `R8` = omni_vs_kling.md.

| ID | Plik | Rzad | Rola | Zakres odczytu | SHA-256 |
|---|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | 1 | scenariusz E01 (tresc rozstrzygajaca) | calosc | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` |
| MF | `scenariusze/MANIFEST.sha256` | 1 | manifest hashy scenariuszy | calosc (zgodnosc hasha SC) | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` |
| DEC | `autobot/DECYZJE.md` | 2 | decyzje wlasciciela ECHO-001..045 | calosc (stan do ECHO-042; ECHO-043, ECHO-044 i ECHO-045 odczytane po zmianach pliku, patrz sek. 12) | `598d7a438b537ac1dc316fe2ee341a83a6125afc2c0a9c4da03598b700d43aab` |
| WT | `autobot/WYBORY_TRWALE.md` | 2 | granice G1-G7, parametry procesu, wybory otwarte | calosc | `ee45294c95ca493afaa6ef61a6ba2c4edf0dc53699fbf46d0adff0aa05e97f7b` |
| SCN | `autobot/SCENARIUSZE.md` | proces | kryteria S-D1..S-D7, S-U8, S-U9 | calosc | `0b53bd1801882cdd9bcc065df7a095d330dae6626a7834f659fcd648a6ff1e13` |
| ZL | `autobot/zlecenia/ZERO-PAKIET-011-rejestr-decyzji.md` | proces | zlecenie tego tematu | calosc | `e01a3e97c7474cfab8cd9327b5d37ba54c2e4a2b13967d18c0de386d24ffd306` |
| PL | `PLAN_WDROZENIA_ZERO.md` | 4 | plan wdrozenia, decyzje D1-D16 | calosc | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` |
| AN1 | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | 4 | analiza E01: logika, timing, napiecie (D-01..D-15) | sek. (a), (b), (f); (c), (d), (e) tylko naglowki | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` |
| AN1T | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md` | 4 | tabela scen E01 | tylko hash (tresc nie byla potrzebna) | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` |
| AN2 | `docs/analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md` | 4 | analiza E02 (D-01..D-17), informacyjnie | sek. (f) i naglowki | `8bc020602acf7676af78f7c4baace96ee0054a08cf710962383c2b6aca596fcd` |
| AN2T | `docs/analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md` | 4 | tabela scen E02 | tylko hash | `209481c8ec979f72c35bd42866c888daad7ae1de0eb7ac3a327bc6dd7d626ee0` |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | 4 | spojnosc materialow produkcyjnych E01 (R-01..R-67, L-01..L-17, Q1..Q20); po kontroli Evaluatora, bez formalnego zamkniecia, niezacommitowany | sek. 1 (czesc), 2 (pelny tekst R-01..R-13, R-21..R-28, R-41, R-50, R-54, R-62, R-65, R-67 oraz pola Decyzja wszystkich R-01..R-67), 3, 4, 5, 6, 8 | `f5a9a43c127a00d64f3a1889ce390a4808cbc87c864141cef6cf61a7b153dbe1` |
| AN3T | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | 4 | tabela rozbieznosci R-01..R-67 | tylko hash (tresc raportu sek. 2 jest ta sama wg AN3) | `34cf3a787b4a69ce4d9f0422cac8648596f25b955d0723bb18a37a2cbe47bd66` |
| RT | `autobot/REJESTR_TEMATOW.md` | proces | rejestr tematow procesu (tylko sprawdzenie twierdzenia AN3 sek. 8 o L9; RZ-19) | L9 i L15 (w rundzie 2 wiersz ANALIZA-003 byl w L13; Orkiestrator dodal wiersze) oraz `git show 413af0c:autobot/REJESTR_TEMATOW.md` (grep) | `082db084bf300ca8ccc8b976ccadef0cceda75e55b3a2fcd6606c5ed9e8a7cbb` |
| PKA01 | `docs/produkcja/pakiet/A01_biblia_serialu.md` | pakiet (zatwierdzony, commit cbe558f) | biblia serialu E01 (plik pakietu zatwierdzony po rundzie 2 rejestru); nie jest zrodlem faktow rejestru | wyrywkowo: sek. 8 (tabela plikow pakietu), sek. 11 (rozbieznosci RK, odsylacze), T-numery sc. 3-7, ECHO-020 | `c336c7ed79a7731e9f8872db5982fc0625e73a2649f1069453ffd427ea29d684` |
| PRZ | `docs/przeglad-2026-11-27/decyzje_i_konsultacje.md` | 4 | notatka przegladu: decyzje podjete, status wdrozenia, pytania otwarte | sek. 2, 3, 11 | `b797d3e1d1a71a3e7a04b226bed904ebb9bd34166b325cc7352c0b0789bb056f` |
| R1K | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/kling.md` | badanie | Kling: cennik, rachunek | tabela modeli, rachunek | `acfa1275f3c927908d6946a81309f452072584132df7e948fbf01ba9d3d019f0` |
| R2K | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/kling.md` | badanie | Kling: audio i jezyk polski | sek. 1 (tabela pol 1-8) | `a6742ebf2a36c0dab9eea06cadfe5cf6cc31a5ff0e0f843cf3eba3e509ca2671` |
| R3K | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/kling.md` | badanie | Kling: API, MCP, limity, zakres | sek. 2, 3, 4 | `7f0058f7e38511cad68e53d2f349c00cac4f726bc8773c7e27d0e170a69ca670` |
| R5 | `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | badanie | zestawienie zbiorcze (tylko najnowsze wersje) | naglowki i wiersze Kling 4.0 | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` |
| R8 | `docs/research/ZERO-RESEARCH-008-omni-vs-kling-jakosc/omni_vs_kling.md` | badanie (wpisy rzedu 4 = NIEPOTWIERDZONE) | Omni 1.2 Flash vs Kling 4.0: jakosc, synchronizacja, polski | sek. B.2, C.2, 5.2 | `d5f4a5b558c94a9e1d3b5860fd7700b913fa5650c1160679509b5dd1940afbc3` |
| P2 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | produkcja (zamkniety, format pliku sceny) | plik Sceny 1 dla Kling 4.0: parametry, os czasu w ms, prompty, pytania P-1..P-11 | sek. 0-4.2, 5.1, 6-9 | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` |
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
| UAF | `uploads: ee92a910-ZERO_instrukcje_dla_agenta_Flow.md` | 4 (narzedzie Flow, nie Kling) | stale zasady dla agenta Flow | wybrane linie (grep) | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` |
| UIF | `uploads: 9db824e4-ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` | 4 (narzedzie Flow) | instrukcja Flow Sceny 1 | wybrane linie (grep) | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` |
| UAB | `uploads: 949ae02c-ZERO_metoda_AB_montaz.md` | 4 (narzedzie Flow) | metoda A/B | calosc | `adfc08d896d22cdfdabe9bb949dd6db80febb4c5ee871270e39e75ed2bdd46c4` |
| UVK | `uploads: 618926d1-ZERO_porownanie_Veo_vs_Kling.md` | 4 (nieaktualne: Kling 2.6/3.0) | porownanie Veo vs Kling | calosc | `4159997a99842772df9f75af5bc242c183e74cd6fcc04515ae58f92653e71b2b` |

Pliki `docs/analiza/ZERO-ANALIZA-003-*` sa niezacommitowane (nieobjete sledzeniem w git) i niezamkniete formalnie; ich tresc moze sie zmienic po zamknieciu tematu ANALIZA-003.

### 0.3 Legenda oznaczen

| Oznaczenie | Znaczenie |
|---|---|
| PROPOZYCJA | wariant lub sformulowanie spoza zrodel, do wyboru przez wlasciciela; nie jest kanonem ani decyzja (ECHO-003, G2, G3) |
| PROPOZYCJA REZYSERSKA | element "od rezysera" spoza scenariusza (kadry uzupelniajace, przejscia, rytm); nie zmienia kanonu (ECHO-041) |
| BRAK DANYCH | zatwierdzone badania milcza lub zrodla nie podaja wartosci; podany sposob sprawdzenia albo odsylacz |
| ROZBIEZNOSC ZRODEL | dwa zrodla mowia co innego; zapisane z dwoma cytatami, bez rozstrzygniecia |
| NIEPOTWIERDZONE | zrodlo rzedu 4-5, wniosek lub odczyt posredni |
| OTWARTA | brak odpowiedzi wlasciciela w DECYZJE.md |
| ROZSTRZYGNIETA (ECHO-nnn) | wlasciciel odpowiedzial jednoznacznie; numer wpisu w DECYZJE.md |
| [KANON] / [PRODUKT] | rodzaj decyzji: kanoniczna (postacie, fakty, os czasu, tresc scen) albo produktowa/kosztowa/techniczna (jak wykonujemy) |
| poziom zaleznosci | liczba okreslajaca, ile kolejnych odpowiedzi poprzedza dana pozycje: 0 = nie zalezy od innej pozycji rejestru (sek. 2.2) |
| PK-xx | planowany plik pakietu produkcyjnego (np. PK-A03 = A03_biblia_postaci.md) |
| RD-Knn, RD-Pnn | identyfikator pozycji w tym rejestrze (K = kanon, P = produkt) |
| ms, klatki | czas w milisekundach to plan i kryterium kontroli; precyzja do milisekundy nie jest gwarantowana przez model (patrz sek. 5) |

### 0.4 Skala poziomow zaleznosci

Skala poziomow zaleznosci (zastepuje skale tematyczna E1-E4 z rundy 1, ktora nie odpowiadala kolejnosci): poziom 0 = pozycja nie zalezy od zadnej innej pozycji rejestru i wlasciciel moze na nia odpowiedziec od razu; poziom n = pozycja zalezy od pozycji, z ktorych najwyzsza ma poziom n-1. Kolejnosc 1..58 w sek. 2 jest sortowaniem topologicznym pola "zalezy od" (kazda pozycja po pozycjach, od ktorych zalezy; zasada i kontrola w sek. 2.2) i jest PROPOZYCJA, nie decyzja. Pole "powiazana z" jest miekkie i nie narzuca kolejnosci.

---

## 1. Decyzje juz podjete

Zasada (DEC L3): wpis w DECYZJE.md powstaje wylacznie po jednoznacznej odpowiedzi wlasciciela; rekomendacja nie staje sie decyzja przez brak sprzeciwu. Kolumna "granice" pokazuje, czego dana decyzja NIE rozstrzyga, zeby rejestr nie rozstrzygal za wlasciciela.

### 1.1 Wpisy ECHO wymagane przez zlecenie (020, 027, 030/031, 036/037)

| ECHO | Data | Co rozstrzyga (cytat z DEC) | Granice (czego nie rozstrzyga) | Skutek dla E01 i pakietu |
|---|---|---|---|---|
| ECHO-020 | 2026-11-27 | `DEC L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` (odpowiedz "2a") | zapis w scenariuszu odroczony: `DEC L26` `zapis w scenariuszach dopiero osobnym tematem poprawek`; nie rozstrzyga, jak E01 to realizuje (nota, obsada, podobienstwo twarzy) | kierunek dla pakietu: Aga nie wie, widz wie; ROZBIEZNOSC ZRODEL z SC L16 i L41 (sek. 7, RZ-01); otwarta konsekwencja: RD-K02 |
| ECHO-027 | 2026-11-27 | `DEC L33` `zebym mogl sam wybrac` (bez rankingu, pelna charakterystyka) | nie wskazuje narzedzia; wybor narzedzia (D2) zostaje przy wlascicielu | w rejestrze: zadnego rankingu ani rekomendacji narzedzia; warianty RD-P10 i RD-P20 podaja charakterystyke, nie ocene |
| ECHO-030 | 2026-11-28 | `DEC L36` `tylko najnowsza wersja kazdego systemu to co jest aktualnie dostepne` | dotyczy zestawienia zbiorczego (RESEARCH-005/-007), nie wskazuje narzedzia | w rejestrze Kling 4.0 i jego wariant Flash opisane wg najnowszych zatwierdzonych badan; starsze generacje Klinga (2.x, 3.0) tylko jako zrodlo rozbieznosci (RZ-22) |
| ECHO-031 | 2026-11-28 | `DEC L37` `tylko te ktore sa w grze i ich najnowsze wersje` | dotyczy zestawienia zbiorczego; modele niedostepne znikaja z jego tresci | w rejestrze nie ma modeli niedostepnych ani wygasajacych jako opcji |
| ECHO-036 | 2026-11-28 | `DEC L42` `co do milisekundy` (os czasu dla Sceny 1; pkt 3: plan wzorcowy, nie gwarancja) | precyzja do ms nie jest gwarantowana przez zadne narzedzie; tolerancja i tempo nie sa ustalone (RD-P09) | os czasu w ms jest planem i kryterium kontroli (sek. 5); wariant B pytania 12 = plik Sceny 1 (PROD-002) |
| ECHO-037 | 2026-11-28 | `DEC L43` `Nie dla Seedance, tylko dla Kling mowilem.` | pkt 4: `DEC L43` `droga uruchomienia Klinga (MCP z konta aplikacji albo API z kluczem) pozostaje wyborem wlasciciela` | narzedzie docelowe plikow pakietu = Kling 4.0; droga uruchomienia = RD-P12; wpis ANALIZA-003 w `autobot/REJESTR_TEMATOW.md` opisuje juz Kling 4.0: `RT L15` `przenoszalnosc na Kling 4.0 (ECHO-037)` (twierdzenie AN3 sek. 8 o L9 jest przestarzale, RZ-19) |

### 1.2 Inne wpisy ECHO, od ktorych zalezy rejestr

| ECHO | Data | Co rozstrzyga | Granice (czego nie rozstrzyga) | Skutek dla rejestru |
|---|---|---|---|---|
| ECHO-003 | 2026-11-27 | `DEC L9` `propozycje nowego brzmienia kwestii` tylko w raporcie, jako PROPOZYCJA | nic nie trafia do plikow scenariuszy | wszystkie warianty tekstowe w kartach to PROPOZYCJE; scenariusz niezmieniony |
| ECHO-005 | 2026-11-27 | `DEC L11` `tylko E01 i E02`; E03 poza zakresem | E03 do przebudowy przez wlasciciela | E03 tylko w sek. 8 (informacyjnie) |
| ECHO-008 | 2026-11-27 | `DEC L14` `jezyk polski jest bardzo wazny`; system wideo ma generowac obraz i dzwiek | `DEC L14` `ostateczna regula audio zostaje do decyzji wlasciciela`; wymog dzwieku nie uchyla zasady "bez muzyki w klipach" z handoffu | regula audio i strategia dialogow pozostaja otwarte (RD-P03, RD-P04) |
| ECHO-022 | 2026-11-27 | `DEC L28` `Potwierdzone bez poprawek` (granice G1-G7) | granice dotycza tematow; zmiana wymaga ECHO | G2 i G3 sa podstawa rejestru; ROZBIEZNOSC ZRODEL procesowa z WT: sek. 7, RZ-17 |
| ECHO-023 | 2026-11-27 | `DEC L29` `Temat warunkow komercyjnych i filtrow tresci` jako osobny temat po badaniach | temat nie zostal jeszcze wykonany | filtry tresci i prawa do twarzy/glosu: BRAK DANYCH (RD-P11, RD-P15, RD-K15) |
| ECHO-034 | 2026-11-28 | `DEC L40` `na razie rozwazamy wylacznie Gemini Omni 1.2 Flash` i Kling 4.0 | pozostale systemy odlozone, nie skasowane; wybor u wlasciciela | RD-P20 uwzglednia tylko te dwa systemy |
| ECHO-038 | 2026-11-28 | `DEC L44` `drugi plik o tej samej tresci` w formie tekstowej (.txt) dla Sceny 1 | temat PROD-003 w kolejce | nie wymaga decyzji w rejestrze (pytanie "Word zamiast .txt" w ECHO-038 pkt 4 dotyczy PROD-003) |
| ECHO-040 | 2026-11-28 | `DEC L46` `tylko i wylacznie szczegolowo pierwszej sceny` | inne sceny tylko w zakresie wymaganym | w rejestrze Scena 1 szczegolowo tylko tam, gdzie decyzja jej dotyczy (RD-P02, P05, P16-P18, P24) |
| ECHO-041 | 2026-11-28 | `DEC L47` `kadry bez postaci` i przejscia maja byc zachowane; kadry spoza SC = PROPOZYCJA REZYSERSKA | nie wskazuje ilosci ani zatwierdzajacego | sek. 6 oraz RD-P21, RD-P22, RD-P23 |
| ECHO-042 | 2026-11-28 | `DEC L48` `Dzialaj na Sonet piec i pol` | dotyczy modelu rol w nowych tematach pakietu | metadane tematu (naglowek) |
| ECHO-044 | 2026-11-28 | `DEC L50` `sceny pociete na ujecia` (odczyt Orkiestratora: podzial sekwencji E01 na ujecia, tematy ZERO-UJECIA; luki w czasie jako PROPOZYCJA kadrow, `DEC L50` `PROPOZYCJA REZYSERSKA do Twojej akceptacji`) | dopisek "do Twojej akceptacji" jest ODCZYTEM Orkiestratora, nie odpowiedzia wlasciciela na RD-P21..P23; os w ms dla innych scen odlozona | wplyw na RD-P01 (luki metrazu), RD-P21, RD-P22, RD-P23; ZERO-UJECIA jako pliki zalezne (sek. 10) |
| ECHO-043 | 2026-11-28 | `DEC L49` `Pula rownoleglych tematow = 4` | pytanie 13 (przejscie zamykajace ANALIZA-003) nadal bez odpowiedzi | ANALIZA-003 jako wejscie rzedu 4 bez formalnego zamkniecia (sek. 0.1) |
| ECHO-045 | 2026-11-28 | `DEC L51` `Tresc pierwszego i drugiego serialu jest zaakceptowana` (odczyt Orkiestratora w DEC L51: scenariusze E01 i E02 w wersjach `_rev` sa podstawa produkcji; E03 poza zakresem) | wg odczytu Orkiestratora w DEC L51 akceptacja tresci NIE rozstrzyga decyzji kanonicznych z ANALIZA-001 (D-01..D-15) i ANALIZA-002 (D-01..D-17) ani sprzecznosci wewnatrz scenariuszy; wymagaja one jednoznacznej odpowiedzi wlasciciela; wskazanie luk z gory = ten rejestr | rejestr zbiera te decyzje jako pytania ABC (sek. 2-4, 9); zadna pozycja nie zostaje uznana za rozstrzygnieta przez ECHO-045; scenariusz E01 pozostaje podstawa (rzad 1) |

Pozostale wpisy ECHO (001-002, 004, 006-007, 009-019, 021, 024-026, 028-029, 032-033, 035, 039) dotycza procesu, badan dostawcow lub pakietu jako calosci i nie zawieraja decyzji kanonicznych ani produktowych dla E01.

### 1.3 Lista decyzji podjetych w skrocie (tylko pozycje rozstrzygajace tresc rejestru)

| Nr | Decyzja | ECHO | Pozycje rejestru, na ktore wplywa |
|---|---|---|---|
| 1 | Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie | ECHO-020 | RD-K01 (rozstrzygnieta), RD-K02, RD-K10, RD-K26 |
| 2 | Brak rankingu i rekomendacji narzedzi; wybor u wlasciciela | ECHO-027 | RD-P10, RD-P12, RD-P20 |
| 3 | W porownaniach tylko najnowsze wersje systemow w grze | ECHO-030, ECHO-031 | RD-P10 (Kling 4.0 i 4.0 Flash) |
| 4 | Os czasu w milisekundach dla Sceny 1 jako plan wzorcowy | ECHO-036 | RD-P09, RD-P14 |
| 5 | Narzedziem docelowym jest Kling (nie Seedance); droga uruchomienia u wlasciciela | ECHO-037 | RD-P12, RD-P20 |

### 1.4 Ustalenia archiwalne bez wpisu ECHO (rzad 4) — NIE sa liczone jako podjete

Log decyzji rewizyjnych z archiwum (ADR, bez dat) zawiera ustalenia z wczesniejszych sesji. Wedlug zasady DEC L3 nie sa decyzjami zapisanymi w DECYZJE.md; wedlug przegladu (PRZ sek. 2) czesc z nich zostala wdrozona do scenariuszy. Rejestr podaje je jako material, a potwierdzenie jednym zdaniem to pytanie Q-H w sek. 9. Dotyczy tylko tego, co wplywa na E01.

| ID | Ustalenie (ADR) | Stan w SC (rzad 1) | Uwagi |
|---|---|---|---|
| RD-H01 | `ADR L12` `Nazwa wirusa = „wirus Y"` (klinicznie HYV-1) | zgodne: `SC L593` `WIRUS Y (HYV-1)` | "ADAM-1" nadal w materialach produkcyjnych (RZ-20) |
| RD-H02 | `ADR L16` `„Adam" zostaje WYŁĄCZNIE jako:` kryptonim projektu Very i tytul E01 | zgodne: `SC L273` `Napis pod nią: "Adam".` oraz `SC L919` `Jedno słowo: "Adam."` | wplywa na RD-P08 (tekst w obrazie) |
| RD-H03 | `ADR L22` `Sugerowane: **„Tomasz Kamiński"**.` (pacjent zero) | E01 nie podaje pacjenta zero (brak nazwiska w SC) | dotyczy E02; informacyjnie |
| RD-H04 | os Very i Agi: `ADR L25` `Vera urodziła Agę w wieku 30 lat.`; napisy P1-P4 | zgodne: `SC L186` `WARSZAWA. 40 LAT WCZEŚNIEJ`, `SC L431` `OK. 11 LAT PO PRZYJEŹDZIE`, `SC L615` `OK. 25 LAT PO PRZYJEŹDZIE`, `SC L869` `DWA LATA PO WYJEŹDZIE Z WARSZAWY` | materialy produkcyjne maja stare napisy (RZ-04, RZ-05, RZ-06) |
| RD-H05 | `ADR L42` `Zasiać przyjaźń Marta–Aga` | wdrozone czesciowo i budzi zastrzezenia: `SC L164` `Słuchaj -- ta koleżanka Agi Bryk ze studiów, Marta` | patrz RD-K13 |
| RD-H06 | `ADR L44` `Metraż realny ~52 min + czołówka (62 s)` | niewdrozone, sprzeczne: `SC L3` `Format: ok. 60 minut` | patrz RD-P01 |
| RD-H07 | `ADR L31` `Usunąć Idę i wszystkie poboczne wątki Very.` | E01 nie zawiera postaci Idy (brak w SC) | dotyczy E02; informacyjnie |
| RD-H08 | `ADR L7` `Załoga Ares IV = 55 osób` | E01 nie podaje liczby zalogi; sprzecznosc zrodel E03: `UKS L11` `Liczebność załogi Ares IV — 6 czy 55?` | E03 poza zakresem (ECHO-005); informacyjnie |

---

## 2. Indeks zbiorczy, kolejnosc rozstrzygania i mapowanie zrodel

Rejestr laczy w jedna liste wszystkie otwarte decyzje z: ANALIZA-001 (D-01..D-15), ANALIZA-003 (Q1..Q20, pola Decyzja R-01..R-67 oraz luki L-02 i L-03), PLAN_WDROZENIA (D1-D16), ZERO-PROD-002 (P-1..P-11 i sek. 7), konsultacji scenariuszowej (UKS), przegladu 2026-11-27 (PRZ sek. 11) oraz ANALIZA-002 (D-01..D-17, dla E02, informacyjnie, sek. 8). Pozycje powtarzajace sie w kilku zrodlach sa scalone w jedna z numerem RD. Liczba pozycji z kartami: 30 kanonicznych (RD-K02..RD-K31) i 28 produktowych (RD-P01..RD-P28; RD-P21..P23 w sek. 6) = 58; plus RD-K01 rozstrzygnieta (ECHO-020). Runda 2 dodala RD-K27 (AN3 R-08), RD-K28 (R-50), RD-K29 (R-54), RD-K30 (R-62), RD-P25 (PROD-002 P-7, napis ZERO) i RD-P26 (PROD-002 P-8, muzyka Sceny 1). Runda 3 dodala RD-K31 (AN3 L-02: mieszkanie Very i Marka w dwoch epokach), RD-P27 (PL D2 i PRZ pyt. 8: narzedzie produkcyjne) i RD-P28 (AN3 L-03: look serialu). Dla kazdej karty: pytanie, kontekst z cytatami, warianty A/B/C po dwa plusy i dwa minusy (PROPOZYCJE), wplyw na pakiet i klipy, status, kolejnosc.

### 2.1 Indeks zbiorczy (wszystkie pozycje)

| ID | Typ | Pytanie (skrot) | Status | Poziom zaleznosci | Kolejnosc | Zrodla (odpowiedniki) | Karta |
|---|---|---|---|---|---|---|---|
| RD-K01 | KANON | Czy widz wie w E01, ze Aga jest corka Very? | ROZSTRZYGNIETA (ECHO-020) | - | - (podjeta) | AN1 D-01, PL D10, AN2 D-01 | sek. 1 |
| RD-K02 | KANON | Jak E01 ma zrealizowac ECHO-020 (widz wie od E01, ze Vera jest matka Agi, a Aga jeszcze nie): co z nota i obsada, ktore mowia odwrotnie, i czy wsad ... | OTWARTA | 0 | 7 | AN1 E01-01, E01-14, E01-32 (D-01 rozstrzygnieta ECHO-020); ... | sek. 3 |
| RD-K03 | KANON | Kiedy zaczyna sie milczenie Ares IV w E01 (od T-11, od T0, czy awaria a potem zerwanie) i jak ma je liczyc E03? | OTWARTA | 0 | 1 | AN1 D-02, E01-02, E01-11; ... | sek. 3 |
| RD-K04 | KANON | Co robi Vera w sc. 3 (niszczy ostatnia probke, rozsyla wirusa czy pozostaje to tajemnica) i jak wirus trafia z Oslo do Warszawy? | OTWARTA | 0 | 2 | AN1 D-03, E01-13, E01-24; ... | sek. 3 |
| RD-K05 | KANON | Kiedy Vera i Marek zostali para: przed scena przy tablicy w P2 (dlugoletnie malzenstwo) czy w jej trakcie? | OTWARTA | 3 | 28 | AN1 D-04, E01-03; ... | sek. 3 |
| RD-K06 | KANON | W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14? | OTWARTA | 3 | 8 | AN1 D-05, E01-16, E01-04; ... | sek. 3 |
| RD-K07 | KANON | Czy smierc Dabrowskiego ma ujecie lub sygnal w E01? | OTWARTA | 5 | 29 | AN1 D-06, E01-12; ... | sek. 3 |
| RD-K08 | KANON | Czy Piotr ma w E01 imie lub twarz (w dialogu, na zdjeciu, oba, czy bez zmian)? | OTWARTA | 1 | 9 | AN1 D-07, E01-11, E01-34; ... | sek. 3 |
| RD-K09 | KANON | Czy los Michala jest w E01 potwierdzony (niedopowiedzenie, ujecie ekranu telefonu, czy dopiero E02)? | OTWARTA | 2 | 30 | AN1 D-08, N-08; ... | sek. 3 |
| RD-K10 | KANON | Jaka jest regula jezykowa Very i Agi w E01 (norweski, polski) i w jakim jezyku w klipie maja zabrzmiec kwestie norweskie i polskie kwestie Very w P1? | OTWARTA | 1 | 18 | AN1 D-10, E01-15; ... | sek. 3 |
| RD-K11 | KANON | Czy Dabrowski jest bylym mezem czy bylym partnerem Very i jakie nazwisko nosi Aga? | OTWARTA | 0 | 31 | AN1 D-11, E01-39; ... | sek. 3 |
| RD-K12 | KANON | Czy podajemy rok teraznosci (i tym samym epoke blokow przeszlosci), czy zostaje "bez roku"? | OTWARTA | 0 | 5 | AN1 D-12, E01-25, E01-26, N-09 | sek. 3 |
| RD-K13 | KANON | Jakie jest zrodlo przyjazni Marty i Agi ("ze studiow", "z akademika", inne) i czy E01 ma ja czytelnie zasiac? | OTWARTA | 2 | 32 | AN1 D-13, E01-10, E01-40, E01-31; ... | sek. 3 |
| RD-K14 | KANON | Jaka jest logika sc. 15 (T+8, stan zalogi gazowca) i czy sc. 15 wchodzi do E01 i do wsadu? | OTWARTA | 5 | 33 | AN1 D-14, E01-29, E01-17; ... | sek. 3 |
| RD-K15 | KANON | Czy realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, PSE, Szpital Bielanski, UW, Gazoport Swinoujscie) zostaja, czy zastepujemy je fikcyjnymi? | OTWARTA | 0 | 13 | AN1 D-15, E01-23, E01-28, E01-45; ... | sek. 3 |
| RD-K16 | KANON | Jakie wlosy (kolor, dlugosc, fryzura) ma Karolina w calym E01: jasne czy ciemnobrazowe do ramion? | OTWARTA | 0 | 10 | AN3 Q1, R-07, L-01; ... | sek. 3 |
| RD-K17 | KANON | Czy dinozaur na swetrze Michala ma okulary i jaki ma kolor? | OTWARTA | 0 | 11 | AN3 Q2, R-09; ... | sek. 3 |
| RD-K18 | KANON | Ktora kolejnosc obowiazuje na poczatku odcinka: sc. 2, P1, sc. 3 (scenariusz) czy sc. 2, sc. 3, P1 (materialy produkcyjne)? | OTWARTA | 2 | 22 | AN3 Q9, R-02; ... | sek. 3 |
| RD-K19 | KANON | Jak konczy sie odcinek: wedlug scenariusza (Aga "To niemozliwe", Vera, czern, sc. 15) czy wedlug noty (Marta z zolta teczka i zdjeciem Piotra, Aga ... | OTWARTA | 4 | 12 | AN3 Q10, R-26, R-28; ... | sek. 3 |
| RD-K20 | KANON | Jaki stroj i wyglad ma Marta (bluza PSE, marynarka, "mundur") i Vera w kazdej epoce? | OTWARTA | 1 | 16 | AN3 Q15, R-11, R-12, L-01 | sek. 3 |
| RD-K21 | KANON | Gdzie lezy sweter w sc. 10 i 14: na krzesle czy na fotelu, i czy to "pokoj" czy "mieszkanie" Karoliny? | OTWARTA | 1 | 23 | AN3 Q16, R-13, L-02; ... | sek. 3 |
| RD-K22 | KANON | Czy kolega z PSE w sc. 11 nadal ma sie nazywac "Marek" (zmiana imienia to zmiana kwestii)? | OTWARTA | 0 | 34 | AN3 Q17, R-59; ... | sek. 3 |
| RD-K23 | KANON | Czy porzadkujemy os T w E01 (trzy cofniecia kolejnosci i SMS-y Michala), przestawiajac segmenty, zmieniajac etykiety, czy zostawiamy jak jest? | OTWARTA | 2 | 4 | AN1 E01-08, E01-07, N-04, E01-06, N-06 (kolejnosc poprawek: AN1 f1 krok 2-3; bez numeru D); ... | sek. 3 |
| RD-K24 | KANON | Jakie imie i wiek ma Wolska (E01 pokazuje tylko "Wicepremier Wolska", bez imienia i bez zblizenia twarzy)? | OTWARTA | 0 | 35 | PL D4, sek. 4B; ... | sek. 3 |
| RD-K25 | KANON | Ile lat temu opublikowal Dabrowski artykul (ok. 12 czy 18) i co z liczba "pieciu plus trzynastu lat" w P4? | OTWARTA | 0 | 36 | PL D7; ... | sek. 3 |
| RD-K26 | KANON | Co oznacza "dwie sekwencje genetyczne / To niemozliwe" w Zero Day i czy rozwijamy watek odpornosci ("ocalaly chlopiec")? | OTWARTA | 1 | 37 | PL D8; ... | sek. 3 |
| RD-K27 | KANON | Jaki plan kostiumow ma Karolina per scena i dzien (sc. 1, sc. 9 w T-6, sc. 10 w T-5, sc. 14 w T0): jeden staly stroj, kostium zmienny w ... | OTWARTA | 4 | 38 | AN3 R-08, L-01; UAF L25; N02 L24; ... | sek. 3 |
| RD-K28 | KANON | Jaki plan stanow mapy PSE na osi T przyjmujemy: wedlug scenariusza (sc. 5: telebimy spokojne, bez zmiany mapy) czy wedlug U03 i U05 (sc. 5: ... | OTWARTA | 4 | 39 | AN3 R-50, R-51, L-06; U03 L64; U05 L68-L72; ... | sek. 3 |
| RD-K29 | KANON | Czy przypis o V. Strand w artykule Dabrowskiego ma miec jedno brzmienie w calym E01, czy zostaja dwa rozne brzmienia w dwoch scenach (sc. 8 ... | OTWARTA | 0 | 40 | AN3 R-54; AN1 E01-27; U05 L77; SC L819, L889; ... | sek. 3 |
| RD-K30 | KANON | Ktory dzien osi T maja sceny 1 i 2 (SC nie podaje T; beaty dopisuja T-14) i czy potwierdzamy go jako dzien sc. 1-2? | OTWARTA | 3 | 19 | AN3 R-62; AN1 N-10; SC L12, L63, L127; ... | sek. 3 |
| RD-K31 | KANON | Czy mieszkanie Very i Marka w P2 (ok. 11 lat po przyjezdzie) i w P3 (ok. 25 lat po przyjezdzie) to jedno mieszkanie pokazane w dwoch ... | OTWARTA | 0 | 41 | AN3 L-02; SC L428, L495, L612, L634; ... | sek. 3 |
| RD-P01 | PRODUKT | Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim? | OTWARTA | 1 | 3 | AN1 D-09, E01-30, sek. d4; ... | sek. 4 |
| RD-P02 | PRODUKT | Ktora wersja Sceny 1 jest baza produkcji i jaki jest jej metraz (75 s z PROD-002, ok. 210 s z SC, 84 s z rozpiski)? | OTWARTA | 3 | 24 | AN3 Q3, R-34, R-38, R-40; ... | sek. 4 |
| RD-P03 | PRODUKT | Czy regula audio to "dwie warstwy" (w klipie dialog, ambient i efekty bez muzyki, muzyka w montazu) i czy dopuszczamy muzyke diegetyczna (kawiarnia, ... | OTWARTA | 0 | 14 | AN3 Q4, R-21, R-22, R-24, R-43, R-57, L-11; ... | sek. 4 |
| RD-P04 | PRODUKT | Jaka strategia dialogow: angielski w klipie z polskimi napisami, angielski w klipie z polskim glosem w montazu, czy najpierw test polskiej mowy w ... | OTWARTA | 2 | 25 | AN3 Q5, L-05; ... | sek. 4 |
| RD-P05 | PRODUKT | Czy w jednym klipie Klinga moze mowic kilka osob kolejno (jedna naraz), czy zostaje zasada "jedna osoba na klip"? | OTWARTA | 1 | 42 | AN3 Q7, R-35; ... | sek. 4 |
| RD-P06 | PRODUKT | Jaki rytm i czas ma montaz Zero Day (3-4 s, 5 s czy ok. 7 s na ujecie) i jak konczy sie muzyka sc. 14? | OTWARTA | 5 | 20 | AN3 Q12, R-24, R-25; ... | sek. 4 |
| RD-P07 | PRODUKT | Jaki typ i czas maja oba czarne ekrany sc. 14 (ciecie czy fade; ile ms)? | OTWARTA | 6 | 43 | AN3 Q13, R-27, L-08; ... | sek. 4 |
| RD-P08 | PRODUKT | Gdzie realizujemy napisy T i P1-P4, paski TV, SMS-y i ekrany: w montazu czy w obrazie, i po polsku? | OTWARTA | 1 | 17 | AN3 Q14, R-45, L-10; ... | sek. 4 |
| RD-P09 | PRODUKT | Jaka tolerancje czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL i EN przyjmujemy do osi? | OTWARTA | 2 | 44 | AN3 Q18, L-09, R-18; ... | sek. 4 |
| RD-P10 | PRODUKT | Wariant i rozdzielczosc: Kling 4.0 (do 30 s, first i last frame, glosy) czy Kling 4.0 Flash (do 20 s, 720p), 1080p czy inna, i jaki budzet prob? | OTWARTA | 1 | 45 | AN3 Q19, R-29, R-33, L-04, L-15; ... | sek. 4 |
| RD-P11 | PRODUKT | Czy przed pelnym wsadem robimy test scen ryzykownych dla filtrow tresci (wysypka, martwi marynarze, laboratorium z fiolka, marki)? | OTWARTA | 0 | 26 | AN3 Q20, L-17; ... | sek. 4 |
| RD-P12 | PRODUKT | Jaka droga uruchomienia Klinga: MCP z konta aplikacji, API Open Platform, czy MCP do testu zerowego i API do serii? | OTWARTA | 1 | 46 | P2 P-11; ... | sek. 4 |
| RD-P13 | PRODUKT | Jaki jest kanal i model wydania serialu (platforma, odcinki co tydzien czy calosc, pokaz zamkniety)? | OTWARTA | 0 | 47 | PL D16, F7; ... | sek. 4 |
| RD-P14 | PRODUKT | Co z liczba klatek na sekunde (fps) Klinga 4.0, ktorej zatwierdzone badania nie podaja: przyjac zmierzona, wymusic 24 fps czy zostawic zalozenie? | OTWARTA | 1 | 27 | P2 P-9, sek. 1 i sek. 6 krok 2; ... | sek. 4 |
| RD-P15 | PRODUKT | Skad biora sie referencje twarzy (Elements), plansze tla i probki glosow, skoro w repozytorium nie ma zadnych obrazow ani nagran? | OTWARTA | 2 | 21 | P2 sek. 3 i sek. 7 poz. 1, 2, 3; ... | sek. 4 |
| RD-P16 | PRODUKT | Jak zapewnic ciaglosc klatek przy Elements: Omni 4.0 z first_frame (jesli test potwierdzi), I2V 4.0 z first_frame bez Elements, czy Omni z Elements i ... | OTWARTA | 3 | 48 | P2 P-3, sek. 3 (Kxx_last_frame.png), R5 tab. 3b; ... | sek. 4 |
| RD-P17 | PRODUKT | Jak realizujemy glos Marty w Scenie 1 (kwestie L08 i L10 przez telefon): profil glosu w klipie, cisza w klipie i glos w montazu, czy glos bez profilu? | OTWARTA | 3 | 49 | P2 P-4, sek. 3 (VOICE_MARTA); ... | sek. 4 |
| RD-P18 | PRODUKT | Jak dlugi ma byc insert swetra w Scenie 1: 3 s (jak wygenerowany), 2 s (przyciety) czy usuniety? | OTWARTA | 1 | 50 | P2 P-6, T3; ... | sek. 4 |
| RD-P19 | PRODUKT | Jakie jest zrodlo muzyki (kompozytor, biblioteka z licencja komercyjna, generator z licencja) dla warstwy montazu? | OTWARTA | 6 | 51 | PL D14, F5; ... | sek. 4 |
| RD-P20 | PRODUKT | Czy przed pelnym wsadem robimy test zerowy (jeden klip) i czy test obejmuje tylko Kling 4.0, czy tez Gemini Omni 1.2 Flash? | OTWARTA | 0 | 6 | PL D2 (czesc: zakres testu; narzedzie: RD-P27), D3 (czesc: test); ... | sek. 4 |
| RD-P21 | PRODUKT | Czy dopuszczamy kadry uzupelniajace spoza scenariusza (establishing, detale, kadry przejsciowe, puste kadry, atmosfera, przebitki)? | OTWARTA | 2 | 15 | ECHO-041; ... | sek. 6 |
| RD-P22 | PRODUKT | W jakiej ilosci dopuszczamy kadry uzupelniajace spoza scenariusza (limit na sekwencje, na minute ekranowa, czy limit czasu)? | OTWARTA | 3 | 52 | ECHO-041; ... | sek. 6 |
| RD-P23 | PRODUKT | Kto zatwierdza kadry uzupelniajace spoza scenariusza: wlasciciel kazdy, wlasciciel katalog a kontrola jakosci pojedyncze, czy operator pakietu te ... | OTWARTA | 3 | 53 | ECHO-041; ... | sek. 6 |
| RD-P24 | PRODUKT | Czy Karolina ma w Scenie 1 plecak (lub torbe)? | OTWARTA | 1 | 54 | P2 sek. 7 poz. 10; ... | sek. 4 |
| RD-P25 | PRODUKT | Czy tytul "ZERO" pojawia sie w Scenie 1 (w montazu na K01 w 6000-8000 ms albo na poczatku K02), czy tylko w czolowce odcinka? | OTWARTA | 4 | 55 | P2 P-7, T9, E014-E019; AN3 R-41; PL D12; ... | sek. 4 |
| RD-P26 | PRODUKT | Jaka muzyka w Scenie 1: brak muzyki w calej scenie (tylko ambient), muzyka "ciepla, ambientowa, miejska" w montazu, czy tylko diegetyczna ... | OTWARTA | 1 | 56 | P2 P-8, sek. 7 poz. 13; AN3 R-21, R-43, R-57; SC L65; ... | sek. 4 |
| RD-P27 | PRODUKT | Ktore narzedzie jest narzedziem produkcyjnym (glownym) dla E01: Kling 4.0, Gemini Omni 1.2 Flash, czy wybor zapada dopiero po tescie ... | OTWARTA | 0 | 57 | PL D2, L118; PRZ pyt. 8; ECHO-007, ECHO-027, ECHO-034, ECHO-037; ... | sek. 4 |
| RD-P28 | PRODUKT | Jak zatwierdzamy look serialu (paleta, swiatlo i korekcja barwna na osi T i w epokach): tabela proponowana w pakiecie, referencje looku od ... | OTWARTA | 0 | 58 | AN3 L-03; SC L13, L23, L66, L262; N01 L12, L14, L24; U03 L88; ... | sek. 4 |

### 2.2 Kolejnosc rozstrzygania (PROPOZYCJA wynikajaca z zaleznosci, nie decyzja)

Zasada kolejnosci (jedyna): numer w kolumnie "Kolejnosc" wynika wylacznie z pola "zalezy od" w tej tabeli i w kartach. Kazda pozycja stoi PO wszystkich pozycjach rejestru, od ktorych zalezy (sortowanie topologiczne); w obrebie pozycji dostepnych jako nastepne pierwsza jest ta, od ktorej zalezy (bezposrednio i posrednio) najwiecej innych pozycji, przy remisie kanon przed produktem i wedlug numeru RD. "Poziom zaleznosci" = 0, gdy pozycja nie zalezy od innej pozycji rejestru (mozna odpowiedziec od razu), a n = 1 + najwyzszy poziom pozycji, od ktorych zalezy. Relacja "powiazana z" jest miekka (odpowiedzi warto dac razem) i nie narzuca kolejnosci. Zaleznosci od ECHO, od tematow poza rejestrem (RESEARCH-004, E03, pilot) i od wlasciciela nie sa pozycjami rejestru i nie wchodza do numeracji; sa podane jako warunek zewnetrzny. Kolumna "blokuje" jest wyprowadzona z odwrocenia pol "zalezy od" (plus pliki pakietu, ktore czekaja na odpowiedz). Kontrola mechaniczna (skrypt w scratchpadzie sesji): dla kazdej pary (X zalezy od Y) numer Y jest mniejszy niz numer X; liczba naruszen: 0; liczba pozycji: 58; numery 1..58 bez powtorzen i luk. Runda 3: RD-K31, RD-P27 i RD-P28 maja poziom 0 i nie blokuja zadnej pozycji, wiec wg tej zasady stoja na koncu (RD-K31 po RD-K29 jako kanon przed produktem, RD-P27 i RD-P28 po RD-P26); pozycje RD-P05..RD-P26 maja przez to numery o jeden wyzsze niz w rundzie 2. Dwie pary, ktore w rundzie 1 zalezaly od siebie nawzajem (RD-K16 i RD-P15; RD-K12 i RD-P08), maja teraz jeden kierunek: RD-K16 przed RD-P15 (wyglad Karoliny jest wejsciem do referencji) oraz RD-K12 przed RD-P08 (decyzja o roku w kadrze jest wejsciem do decyzji o miejscu napisow); to PROPOZYCJA kolejnosci. Wlasciciel moze odpowiadac w dowolnej kolejnosci, ale odpowiedz na pozycje zalezna ma sens dopiero po odpowiedzi na te, od ktorych zalezy. Decyzje pojedynczo (PL sek. 5): kazda odpowiedz = wpis ECHO. Poprawki tekstu scenariusza wg kolejnosci AN1 f1 to osobny temat poprawek i nie sa podstawa numeracji tego rejestru.

| Kolejnosc | ID | Poziom zaleznosci | Pytanie (skrot) | Zalezy od / blokuje / powiazana z |
|---|---|---|---|---|
| 1 | RD-K03 | 0 | Kiedy zaczyna sie milczenie Ares IV w E01 (od T-11, od T0, czy awaria a potem zerwanie) i jak ma je liczyc E03? | zalezy od: decyzji o E03 (poza zakresem pakietu); blokuje: RD-P01, RD-K23, RD-K08, RD-K19 |
| 2 | RD-K04 | 0 | Co robi Vera w sc. 3 (niszczy ostatnia probke, rozsyla wirusa czy pozostaje to tajemnica) i jak wirus trafia z Oslo do Warszawy? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-P01, RD-K23, RD-K26; powiazana z: RD-K15 (bez wymogu kolejnosci) |
| 3 | RD-P01 | 1 | Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim? | zalezy od: RD-K03, RD-K04; blokuje: RD-K23, RD-P21, RD-P06, RD-K18, RD-P02, RD-K05, RD-P22, RD-P25, budzet |
| 4 | RD-K23 | 2 | Czy porzadkujemy os T w E01 (trzy cofniecia kolejnosci i SMS-y Michala), przestawiajac segmenty, zmieniajac etykiety, czy zostawiamy jak jest? | zalezy od: RD-K03, RD-K04, RD-P01; blokuje: RD-K06, RD-K30, RD-K28, spis przejsc |
| 5 | RD-K12 | 0 | Czy podajemy rok teraznosci (i tym samym epoke blokow przeszlosci), czy zostaje "bez roku"? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-K20, RD-P08; powiazana z: RD-K25 (bez wymogu kolejnosci) |
| 6 | RD-P20 | 0 | Czy przed pelnym wsadem robimy test zerowy (jeden klip) i czy test obejmuje tylko Kling 4.0, czy tez Gemini Omni 1.2 Flash? | zalezy od: wlasciciela (ECHO-027); blokuje: RD-P04, RD-P14, RD-P05, RD-P09, RD-P10, RD-P12, RD-P16; powiazana z: RD-P27, RD-P28 (bez wymogu kolejnosci) |
| 7 | RD-K02 | 0 | Jak E01 ma zrealizowac ECHO-020 (widz wie od E01, ze Vera jest matka Agi, a Aga jeszcze nie): co z nota i obsada, ktore mowia odwrotnie, i czy wsad ... | zalezy od: ECHO-020 (podjeta); blokuje: RD-K20, RD-K10, arkusz A03 Aga |
| 8 | RD-K06 | 3 | W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14? | zalezy od: RD-K23; blokuje: RD-K19 |
| 9 | RD-K08 | 1 | Czy Piotr ma w E01 imie lub twarz (w dialogu, na zdjeciu, oba, czy bez zmian)? | zalezy od: RD-K03; blokuje: RD-K19 |
| 10 | RD-K16 | 0 | Jakie wlosy (kolor, dlugosc, fryzura) ma Karolina w calym E01: jasne czy ciemnobrazowe do ramion? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-K20, RD-P15, RD-K27, RD-P24, arkusz Karoliny i Elements |
| 11 | RD-K17 | 0 | Czy dinozaur na swetrze Michala ma okulary i jaki ma kolor? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-P15, RD-K21, RD-P18, arkusz Michala |
| 12 | RD-K19 | 4 | Jak konczy sie odcinek: wedlug scenariusza (Aga "To niemozliwe", Vera, czern, sc. 15) czy wedlug noty (Marta z zolta teczka i zdjeciem Piotra, Aga ... | zalezy od: RD-K03, RD-K06, RD-K08; blokuje: RD-P06, RD-K07, RD-K14, RD-P07 |
| 13 | RD-K15 | 0 | Czy realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, PSE, Szpital Bielanski, UW, Gazoport Swinoujscie) zostaja, czy zastepujemy je fikcyjnymi? | zalezy od: ECHO-023 (RESEARCH-004); blokuje: RD-P08; powiazana z: RD-K04 (bez wymogu kolejnosci) |
| 14 | RD-P03 | 0 | Czy regula audio to "dwie warstwy" (w klipie dialog, ambient i efekty bez muzyki, muzyka w montazu) i czy dopuszczamy muzyke diegetyczna (kawiarnia, ... | zalezy od: ECHO-008 (regula audio u wlasciciela); blokuje: RD-P06, RD-P19, RD-P26 |
| 15 | RD-P21 | 2 | Czy dopuszczamy kadry uzupelniajace spoza scenariusza (establishing, detale, kadry przejsciowe, puste kadry, atmosfera, przebitki)? | zalezy od: RD-P01; blokuje: RD-P02, RD-P22, RD-P23, PK-A09, PK-B07; powiazana z: RD-K28 (bez wymogu kolejnosci) |
| 16 | RD-K20 | 1 | Jaki stroj i wyglad ma Marta (bluza PSE, marynarka, "mundur") i Vera w kazdej epoce? | zalezy od: RD-K12, RD-K02, RD-K16; blokuje: RD-P15, arkusze Marty i Very; powiazana z: RD-K27 (bez wymogu kolejnosci) |
| 17 | RD-P08 | 1 | Gdzie realizujemy napisy T i P1-P4, paski TV, SMS-y i ekrany: w montazu czy w obrazie, i po polsku? | zalezy od: RD-K12, RD-K15; blokuje: RD-K09, RD-K13, RD-P25; powiazana z: RD-K29 (bez wymogu kolejnosci) |
| 18 | RD-K10 | 1 | Jaka jest regula jezykowa Very i Agi w E01 (norweski, polski) i w jakim jezyku w klipie maja zabrzmiec kwestie norweskie i polskie kwestie Very w P1? | zalezy od: RD-K02, ECHO-020 (RD-K01 rozstrzygnieta); blokuje: RD-P04 |
| 19 | RD-K30 | 3 | Ktory dzien osi T maja sceny 1 i 2 (SC nie podaje T; beaty dopisuja T-14) i czy potwierdzamy go jako dzien sc. 1-2? | zalezy od: RD-K23; blokuje: RD-K27, RD-K28, PK-B01 (dzien sceny 1) |
| 20 | RD-P06 | 5 | Jaki rytm i czas ma montaz Zero Day (3-4 s, 5 s czy ok. 7 s na ujecie) i jak konczy sie muzyka sc. 14? | zalezy od: RD-P01, RD-K19, RD-P03; blokuje: RD-P07, RD-P19 |
| 21 | RD-P15 | 2 | Skad biora sie referencje twarzy (Elements), plansze tla i probki glosow, skoro w repozytorium nie ma zadnych obrazow ani nagran? | zalezy od: RD-K16, RD-K17, RD-K20, ECHO-023 (RESEARCH-004); blokuje: RD-P16, RD-P17, PK-B06 |
| 22 | RD-K18 | 2 | Ktora kolejnosc obowiazuje na poczatku odcinka: sc. 2, P1, sc. 3 (scenariusz) czy sc. 2, sc. 3, P1 (materialy produkcyjne)? | zalezy od: RD-P01; blokuje: RD-K05, spis przejsc (sek. 6) |
| 23 | RD-K21 | 1 | Gdzie lezy sweter w sc. 10 i 14: na krzesle czy na fotelu, i czy to "pokoj" czy "mieszkanie" Karoliny? | zalezy od: RD-K17; blokuje: RD-K09; powiazana z: RD-K31 (bez wymogu kolejnosci) |
| 24 | RD-P02 | 3 | Ktora wersja Sceny 1 jest baza produkcji i jaki jest jej metraz (75 s z PROD-002, ok. 210 s z SC, 84 s z rozpiski)? | zalezy od: RD-P01, RD-P21; blokuje: RD-P25, PK-B07 |
| 25 | RD-P04 | 2 | Jaka strategia dialogow: angielski w klipie z polskimi napisami, angielski w klipie z polskim glosem w montazu, czy najpierw test polskiej mowy w ... | zalezy od: RD-P20, RD-K10; blokuje: RD-P17, PK-D02, PK-B03 |
| 26 | RD-P11 | 0 | Czy przed pelnym wsadem robimy test scen ryzykownych dla filtrow tresci (wysypka, martwi marynarze, laboratorium z fiolka, marki)? | zalezy od: ECHO-023 (RESEARCH-004); blokuje: RD-K14, czesc PK-A09 |
| 27 | RD-P14 | 1 | Co z liczba klatek na sekunde (fps) Klinga 4.0, ktorej zatwierdzone badania nie podaja: przyjac zmierzona, wymusic 24 fps czy zostawic zalozenie? | zalezy od: RD-P20; blokuje: RD-P09 |
| 28 | RD-K05 | 3 | Kiedy Vera i Marek zostali para: przed scena przy tablicy w P2 (dlugoletnie malzenstwo) czy w jej trakcie? | zalezy od: RD-P01, RD-K18; blokuje: brak; powiazana z: RD-K11, RD-K25 (bez wymogu kolejnosci) |
| 29 | RD-K07 | 5 | Czy smierc Dabrowskiego ma ujecie lub sygnal w E01? | zalezy od: RD-K19; blokuje: brak; powiazana z: RD-K26 (bez wymogu kolejnosci) |
| 30 | RD-K09 | 2 | Czy los Michala jest w E01 potwierdzony (niedopowiedzenie, ujecie ekranu telefonu, czy dopiero E02)? | zalezy od: RD-P08, RD-K21; blokuje: brak |
| 31 | RD-K11 | 0 | Czy Dabrowski jest bylym mezem czy bylym partnerem Very i jakie nazwisko nosi Aga? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K05 (bez wymogu kolejnosci) |
| 32 | RD-K13 | 2 | Jakie jest zrodlo przyjazni Marty i Agi ("ze studiow", "z akademika", inne) i czy E01 ma ja czytelnie zasiac? | zalezy od: RD-P08; blokuje: brak |
| 33 | RD-K14 | 5 | Jaka jest logika sc. 15 (T+8, stan zalogi gazowca) i czy sc. 15 wchodzi do E01 i do wsadu? | zalezy od: RD-K19, RD-P11; blokuje: PK-A09 w czesci sc. 15 |
| 34 | RD-K22 | 0 | Czy kolega z PSE w sc. 11 nadal ma sie nazywac "Marek" (zmiana imienia to zmiana kwestii)? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak |
| 35 | RD-K24 | 0 | Jakie imie i wiek ma Wolska (E01 pokazuje tylko "Wicepremier Wolska", bez imienia i bez zblizenia twarzy)? | zalezy od: decyzji dla E02 i E03 (poza zakresem); blokuje: brak |
| 36 | RD-K25 | 0 | Ile lat temu opublikowal Dabrowski artykul (ok. 12 czy 18) i co z liczba "pieciu plus trzynastu lat" w P4? | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K12, RD-K05, RD-K29 (bez wymogu kolejnosci) |
| 37 | RD-K26 | 1 | Co oznacza "dwie sekwencje genetyczne / To niemozliwe" w Zero Day i czy rozwijamy watek odpornosci ("ocalaly chlopiec")? | zalezy od: RD-K04, ECHO-020 (RD-K01, wariant A); blokuje: brak; powiazana z: RD-K07 (bez wymogu kolejnosci) |
| 38 | RD-K27 | 4 | Jaki plan kostiumow ma Karolina per scena i dzien (sc. 1, sc. 9 w T-6, sc. 10 w T-5, sc. 14 w T0): jeden staly stroj, kostium zmienny w ... | zalezy od: RD-K16, RD-K30; blokuje: PK-A03 (kostiumy), PK-B06; powiazana z: RD-K20, RD-P24 (bez wymogu kolejnosci) |
| 39 | RD-K28 | 4 | Jaki plan stanow mapy PSE na osi T przyjmujemy: wedlug scenariusza (sc. 5: telebimy spokojne, bez zmiany mapy) czy wedlug U03 i U05 (sc. 5: ... | zalezy od: RD-K23, RD-K30; blokuje: PK-A06 (stany mapy); powiazana z: RD-P21, RD-P28 (bez wymogu kolejnosci) |
| 40 | RD-K29 | 0 | Czy przypis o V. Strand w artykule Dabrowskiego ma miec jedno brzmienie w calym E01, czy zostaja dwa rozne brzmienia w dwoch scenach (sc. 8 ... | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: PK-A06 (przypis); powiazana z: RD-P08, RD-K25 (bez wymogu kolejnosci) |
| 41 | RD-K31 | 0 | Czy mieszkanie Very i Marka w P2 (ok. 11 lat po przyjezdzie) i w P3 (ok. 25 lat po przyjezdzie) to jedno mieszkanie pokazane w dwoch ... | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K21 (bez wymogu kolejnosci) |
| 42 | RD-P05 | 1 | Czy w jednym klipie Klinga moze mowic kilka osob kolejno (jedna naraz), czy zostaje zasada "jedna osoba na klip"? | zalezy od: RD-P20; blokuje: plan klipow dialogowych |
| 43 | RD-P07 | 6 | Jaki typ i czas maja oba czarne ekrany sc. 14 (ciecie czy fade; ile ms)? | zalezy od: RD-K19, RD-P06; blokuje: brak |
| 44 | RD-P09 | 2 | Jaka tolerancje czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL i EN przyjmujemy do osi? | zalezy od: RD-P20, RD-P14; blokuje: brak |
| 45 | RD-P10 | 1 | Wariant i rozdzielczosc: Kling 4.0 (do 30 s, first i last frame, glosy) czy Kling 4.0 Flash (do 20 s, 720p), 1080p czy inna, i jaki budzet prob? | zalezy od: RD-P20; blokuje: budzet PK-C03 |
| 46 | RD-P12 | 1 | Jaka droga uruchomienia Klinga: MCP z konta aplikacji, API Open Platform, czy MCP do testu zerowego i API do serii? | zalezy od: RD-P20; blokuje: brak |
| 47 | RD-P13 | 0 | Jaki jest kanal i model wydania serialu (platforma, odcinki co tydzien czy calosc, pokaz zamkniety)? | zalezy od: wyniku pilota (PL G1: pilot Sceny 1); blokuje: brak |
| 48 | RD-P16 | 3 | Jak zapewnic ciaglosc klatek przy Elements: Omni 4.0 z first_frame (jesli test potwierdzi), I2V 4.0 z first_frame bez Elements, czy Omni z Elements i ... | zalezy od: RD-P20, RD-P15; blokuje: brak |
| 49 | RD-P17 | 3 | Jak realizujemy glos Marty w Scenie 1 (kwestie L08 i L10 przez telefon): profil glosu w klipie, cisza w klipie i glos w montazu, czy glos bez profilu? | zalezy od: RD-P15, RD-P04; blokuje: brak |
| 50 | RD-P18 | 1 | Jak dlugi ma byc insert swetra w Scenie 1: 3 s (jak wygenerowany), 2 s (przyciety) czy usuniety? | zalezy od: RD-K17; blokuje: brak |
| 51 | RD-P19 | 6 | Jakie jest zrodlo muzyki (kompozytor, biblioteka z licencja komercyjna, generator z licencja) dla warstwy montazu? | zalezy od: RD-P03, RD-P06; blokuje: brak; powiazana z: RD-P26 (bez wymogu kolejnosci) |
| 52 | RD-P22 | 3 | W jakiej ilosci dopuszczamy kadry uzupelniajace spoza scenariusza (limit na sekwencje, na minute ekranowa, czy limit czasu)? | zalezy od: RD-P01, RD-P21; blokuje: brak |
| 53 | RD-P23 | 3 | Kto zatwierdza kadry uzupelniajace spoza scenariusza: wlasciciel kazdy, wlasciciel katalog a kontrola jakosci pojedyncze, czy operator pakietu te ... | zalezy od: RD-P21; blokuje: brak |
| 54 | RD-P24 | 1 | Czy Karolina ma w Scenie 1 plecak (lub torbe)? | zalezy od: RD-K16; blokuje: brak; powiazana z: RD-K27 (bez wymogu kolejnosci) |
| 55 | RD-P25 | 4 | Czy tytul "ZERO" pojawia sie w Scenie 1 (w montazu na K01 w 6000-8000 ms albo na poczatku K02), czy tylko w czolowce odcinka? | zalezy od: RD-P01, RD-P08, RD-P02; blokuje: tor napis w PROD-002 i PK-D01 |
| 56 | RD-P26 | 1 | Jaka muzyka w Scenie 1: brak muzyki w calej scenie (tylko ambient), muzyka "ciepla, ambientowa, miejska" w montazu, czy tylko diegetyczna ... | zalezy od: RD-P03; blokuje: PK-A07, PK-B04; powiazana z: RD-P19 (bez wymogu kolejnosci) |
| 57 | RD-P27 | 0 | Ktore narzedzie jest narzedziem produkcyjnym (glownym) dla E01: Kling 4.0, Gemini Omni 1.2 Flash, czy wybor zapada dopiero po tescie ... | zalezy od: wlasciciela (ECHO-027); blokuje: brak; powiazana z: RD-P20 (bez wymogu kolejnosci) |
| 58 | RD-P28 | 0 | Jak zatwierdzamy look serialu (paleta, swiatlo i korekcja barwna na osi T i w epokach): tabela proponowana w pakiecie, referencje looku od ... | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-P20, RD-K28 (bez wymogu kolejnosci) |

### 2.3 Mapowanie zrodel na pozycje rejestru

**AN1 D-01..D-15 (ANALIZA-001):** D-01 -> RD-K01 (ECHO-020), RD-K02; D-02 -> RD-K03; D-03 -> RD-K04; D-04 -> RD-K05; D-05 -> RD-K06; D-06 -> RD-K07; D-07 -> RD-K08; D-08 -> RD-K09; D-09 -> RD-P01; D-10 -> RD-K10; D-11 -> RD-K11; D-12 -> RD-K12; D-13 -> RD-K13; D-14 -> RD-K14; D-15 -> RD-K15.

**AN3 Q1..Q20 (ANALIZA-003, sek. 5; Q-numery pytan ABC w sek. 9 sa osobne):** Q1 -> RD-K16; Q2 -> RD-K17; Q3 -> RD-P02; Q4 -> RD-P03; Q5 -> RD-P04; Q6 -> RD-K10; Q7 -> RD-P05; Q8 -> RD-K02; Q9 -> RD-K18; Q10 -> RD-K19; Q11 -> RD-P01; Q12 -> RD-P06; Q13 -> RD-P07; Q14 -> RD-P08; Q15 -> RD-K20; Q16 -> RD-K21; Q17 -> RD-K22; Q18 -> RD-P09; Q19 -> RD-P10; Q20 -> RD-P11.

**AN3 R-01..R-67, pola Decyzja z oznaczeniem [KANON] lub [PRODUKT] (odczyt Operatora 2026-11-28; lista punktow zrodlowych bez osobnej decyzji dla AN3):** R-01 -> RD-K14; R-02 -> RD-K18; R-05, R-06, R-11, R-12 -> RD-K20 (wyglad w epokach; wiek jako [TECH] bez pytania); R-07 -> RD-K16; R-08 -> RD-K27; R-09 -> RD-K17; R-13 -> RD-K21; R-14 -> RD-P01; R-21, R-43, R-57 -> RD-P03; R-22 -> RD-P03, RD-P06; R-24, R-25 -> RD-P06; R-26, R-28 -> RD-K19; R-27 -> RD-P07; R-29, R-33 -> RD-P10; R-35 -> RD-P05; R-38 -> RD-P02; R-41 -> RD-P25; R-45, R-67 -> RD-P08; R-46, R-47 -> RD-K10, RD-P04; R-48 -> RD-K02; R-49 -> RD-K23; R-50 -> RD-K28; R-52, R-59 -> RD-K22; R-54 -> RD-K29; R-62 -> RD-K30; R-65 -> RD-K25. Punkty AN3 bez osobnej decyzji wlasciciela (decyzja [TECH] albo "obowiazuje SC"; korekta materialow rzedu 4 to osobny temat po decyzjach, G6; nie sa pytaniami rejestru): R-03, R-04, R-15, R-16, R-17, R-19, R-20, R-23, R-30, R-31, R-32, R-34, R-36, R-37, R-39, R-40, R-42, R-44, R-53, R-55, R-56, R-58, R-60, R-61, R-63, R-64, R-66; R-10 (AN3: obowiazuje SC, [KANON] tylko jesli wlasciciel chce zmiany nazwiska); R-18 (tempo mowy [TECH]) -> RD-P09; R-51 (stan mapy w sc. 11 i 14 [TECH]) -> RD-K28. Karty RD-K27, RD-K28, RD-K29, RD-K30 (R-08, R-50, R-54, R-62) i RD-P25, RD-P26 (PROD-002 P-7, P-8) dodano w rundzie 2, bo w rundzie 1 te decyzje byly tylko wspomniane w tekscie innych kart.

**AN3 L-01..L-17 (luki, sek. 4; pola z oznaczeniem [KANON] lub [PRODUKT]; odczyt Operatora, runda 3):** L-01 -> RD-K16, RD-K17, RD-K20, RD-K27, RD-K02 (R-07, R-09, R-11, R-12, R-08, R-48); L-02 -> RD-K31 (mieszkanie Very i Marka w dwoch epokach) i RD-K21 (pokoj i mieszkanie Karoliny); L-03 -> RD-P28 (look serialu); L-04 -> RD-P10 (rozdzielczosc) i RD-P08 (grafika i paski wstawek w montazu); L-05 -> RD-P04; L-06 -> RD-K17, RD-K21, RD-K19 (R-09, R-13, R-28); L-07 -> RD-K19 (R-26); L-08 -> RD-K18 (R-02) i RD-P07 (typ czerni); L-09 -> RD-P09 (tolerancja i tempo); L-10 -> RD-P08; L-11 -> RD-P03, RD-P06; L-13 -> RD-K15, RD-P08; L-14 -> RD-P15, RD-P04, RD-P17; L-15 -> RD-P10 (wariant i rozdzielczosc); L-17 -> RD-P11. Luki L-12 i L-16 AN3 oznacza jako [TECH] bez decyzji i nie sa pytaniami rejestru. Pozycje L-02 i L-03 nie mialy karty w rundach 1-2 (zarzut E-2-4); maja teraz karty RD-K31 i RD-P28.

**PL D1..D16 (PLAN_WDROZENIA, sek. 5):** D1 -> RD-P01 (E01; skala serialu 3 x ok. 65 min i E02/E03 poza zakresem, sek. 8); D2 -> RD-P27 (wybor narzedzia produkcyjnego) i RD-P20 (zakres testu zerowego); D3 -> RD-P04; D4 -> RD-K24; D5 -> sek. 8 (E02/E03); D6 -> sek. 8 (E03); D7 -> RD-K25; D8 -> RD-K26; D9 -> RD-K07, RD-K08, RD-K19; D10 -> RD-K01, RD-K02; D11 -> RD-K10; D12 -> RD-P02, RD-K17; D13 -> sek. 8 (E03); D14 -> RD-P19, RD-P03; D15 -> RD-K15; D16 -> RD-P13.

**PROD-002 P-1..P-11 i sek. 7:** P-1 -> RD-P02; P-2 -> RD-P04; P-3 -> RD-P16; P-4 -> RD-P17; P-5 -> RD-K16; P-6 -> RD-P18; P-7 -> RD-P25 (napis ZERO w Scenie 1; miejsce realizacji innych napisow: RD-P08); P-8 -> RD-P26 (muzyka Sceny 1; regula ogolna odcinka: RD-P03); P-9 -> RD-P14; P-10 -> RD-P09; P-11 -> RD-P12; sek. 7 poz. 1 i 2 -> RD-P15; poz. 4 -> RD-P20; poz. 5 -> RD-P10; poz. 10 -> RD-P24; poz. 11 -> RD-P05; poz. 12 -> RD-P02, RD-P21; poz. 13 -> RD-P19; poz. 15 -> RD-P08.

**ANALIZA-002 D-01..D-17 (E02, informacyjnie):** D-01 -> RD-K01, RD-K02; D-02 -> RD-K02 (rozpoznanie matki w E02 sc. 3: E02); D-03 -> RD-K24; D-04 -> RD-K25; D-05 -> RD-K14 (prolog E02); D-06..D-17 -> sek. 8.

**Konsultacja scenariuszowa (UKS) i przeglad (PRZ sek. 11):** UKS B4 (zasiew przyjazni) -> RD-K13; UKS A5 (os Very i Agi) -> wdrozone w SC (RD-H04); UKS A1-A4, A6, A7, B3, B5, C1, C3-C5, D1, D2 -> E03 (sek. 8); UKS B1 i B2 (nazwa "Adam", nazwisko pacjenta zero) -> nieaktualne wobec SC i ADR (RD-H01..H03; AN3 R-63); UKS C2 (Ida) -> E02. PRZ pyt. 1 -> RD-K24; 3 -> RD-K25; 5 -> RD-K01/K02; 7 -> RD-K26; 8 -> RD-P27; 11 -> RD-P01; 12 -> RD-P02; pozostale (2, 4, 6, 9, 10, 13, 14, 15) -> sek. 8.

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
| Kolejnosc rozstrzygania | podjeta; konsekwencja do rozstrzygniecia: RD-K02 (kolejnosc 7 w sek. 2.2) |

#### RD-K02 — Jak E01 ma zrealizowac ECHO-020 (widz wie od E01, ze Vera jest matka Agi, a Aga jeszcze nie): co z nota i ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 E01-01, E01-14, E01-32 (D-01 rozstrzygnieta ECHO-020); AN3 Q8, R-48, L-01; PL D10 (czesc E01); AN2 D-01 i D-02 (E02, informacyjnie) |
| Pytanie | Jak E01 ma zrealizowac ECHO-020 (widz wie od E01, ze Vera jest matka Agi, a Aga jeszcze nie): co z nota i obsada, ktore mowia odwrotnie, i czy wsad (arkusze postaci, kadry) ma to wspierac widocznym podobienstwem Very i Agi? |
| Kontekst (cytaty) | `SC L16` `Widz nie wie jeszcze, że Aga jest córką Very.` ; `SC L41` `Widz tego jeszcze nie wie.` ; `DEC L26` `Widz wie od E01, ze Vera jest matka Agi` (DEC L26, ECHO-020). Sceny pokazuja relacje wprost: `SC L514` `Mamma! Pappa powiedział, że możemy jutro do parku!` (P2) oraz `SC L824` `Kontakt: "Aga". Zdjęcie profilowe -- Aga z dwiema małymi` + `SC L825` `dziewczynkami, wszyscy w parku, słońce.` (sc. 8). Dokumenty produkcyjne zakladaja stan sprzed ECHO-020: `N02 L68` `Aga jest córką Very. Widz nie wie.` ; `N02 L64` `Podobna do Very`. ROZBIEZNOSC ZRODEL: SC L16 (rzad 1, tresc scenariusza) vs DEC L26 (decyzja wlasciciela); ECHO-020 odracza zapis w scenariuszu do osobnego tematu poprawek, wiec w pakiecie obowiazuje ECHO-020 jako kierunek, a tekst SC L16 i L41 pozostaje do poprawienia. |
| Wariant A | A (PROPOZYCJA). Tylko nota i obsada: poprawic SC L16 i L41 na zgodne z ECHO-020, sceny P2, P3, sc. 8 bez zmian, bez celowego podobienstwa twarzy w wsadzie. Plusy: (1) zero zmian w dialogach i scenach (G2); (2) najtanszy zapis decyzji w SC. Minusy: (1) wizualnie relacja jest tylko w kwestiach i zdjeciu (AN1 sek. e: wartosc P2-P3 zalezy od wiedzy widza), ironia sc. 7, 12, 13, 14 grana slabiej; (2) N02 L64 mowi o podobienstwie do Very, wiec arkusz postaci Agi pozostaje niejednoznaczny. |
| Wariant B | B (PROPOZYCJA). Nota i obsada oraz swiadome podobienstwo Very i Agi (wspolna cecha wygladu w arkuszach postaci i w zdjeciu profilowym sc. 8). Plusy: (1) widz odczytuje relacje takze obrazem, w zgodzie z ECHO-020; (2) wspiera ironie dramatyczna w sc. 7, 12, 13, 14. Minusy: (1) zalezy od RD-K20 (wyglad Very i Agi) i dokladki do arkuszy A03; (2) spojnosc dwoch twarzy z referencji w Klingu: BRAK DANYCH w badaniach, relacje rzedu 4 zglaszaja dryf twarzy (R8 sek. A.2, NIEPOTWIERDZONE). |
| Wariant C | C (PROPOZYCJA). Wiedza widza tylko z kwestii i napisow (bez rozwiazan wizualnych): wlasciciel wskazuje, w ktorym segmencie widz ma pewnosc (np. P2 albo sc. 8) i reszta jest neutralna wizualnie. Plusy: (1) precyzyjna kontrola momentu ujawnienia bez ingerencji w wyglad postaci; (2) pasuje do ECHO-020 (Aga nie wie, widz wie) przy minimalnym wsadzie. Minusy: (1) wymaga decyzji, ktory segment jest punktem pewnosci (G3) i ewentualnej zmiany didaskaliow (G2); (2) czesc dokumentow (N02 L68, beaty P2/P3) trzeba osobno zaktualizowac. |
| Wplyw na pakiet i klipy | PK-A01 biblia serialu (zasady narracji), PK-A03 biblia postaci (arkusze Very i Agi, pole "podobienstwo"), PK-B03 dialogi (Mamma w P2 poza Scena 1), PK-E02 plan testow; klipy: zdjecie profilowe sc. 8 (insert telefonu); Scena 1 bez wplywu |
| Blokuje / zalezy od | zalezy od: ECHO-020 (podjeta); blokuje: RD-K20, RD-K10, arkusz A03 Aga |
| Status | OTWARTA (konsekwencja ECHO-020; zapis w scenariuszu odroczony do tematu poprawek) |
| Kolejnosc rozstrzygania | 7 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Blokuje / zalezy od | zalezy od: decyzji o E03 (poza zakresem pakietu); blokuje: RD-P01, RD-K23, RD-K08, RD-K19 |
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
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-P01, RD-K23, RD-K26; powiazana z: RD-K15 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 2 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Blokuje / zalezy od | zalezy od: RD-P01, RD-K18; blokuje: brak; powiazana z: RD-K11, RD-K25 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 28 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 8 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 29 (poziom zaleznosci 5; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 9 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 30 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K10 — Jaka jest regula jezykowa Very i Agi w E01 (norweski, polski) i w jakim jezyku w klipie maja zabrzmiec ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-10, E01-15; AN3 Q6, R-46, R-47; PL D11; ECHO-008 (polski bardzo wazny) |
| Pytanie | Jaka jest regula jezykowa Very i Agi w E01 (norweski, polski) i w jakim jezyku w klipie maja zabrzmiec kwestie norweskie i polskie kwestie Very w P1? |
| Kontekst (cytaty) | `SC L52` `Vera mówi po polsku przez cały E01 -- z wyraźnym norweskim akcentem.` ; `SC L56` `Z Agą rozmawiały po norwesku -- ale w E01 nie ma ich wspólnej sceny.` ; a sceny robia co innego: `SC L432` `Polski prawie bez akcentu` ; `SC L639` `AGA (po polsku, naturalnie)` ; `SC L711` `AGA (po norwesku -- napisy polskie)` ; `SC L900` `VERA (do siebie, bardzo cicho, po norwesku -- napisy)`. Kling: norweski i polski nie sa na liscie 9 jezykow mowy (`R2K L21` `portugalski, niemiecki, francuski, hindi`), status polskiego BRAK DANYCH (`R2K L22` `BRAK DANYCH`); test polskiej mowy 4.0 to relacja rzedu 4, NIEPOTWIERDZONE (R8 sek. C.2). ROZBIEZNOSC ZRODEL: SC L52 vs SC L711 (i L900). |
| Wariant A | A (PROPOZYCJA). Norweski w chwilach intymnych i sama ze soba, polski w pracy i przy ludziach, akcent wraca w Oslo (AN1 wariant 1 i 3). Plusy: (1) porzadkuje istniejace sceny bez zmiany dialogow; (2) daje regule dla arkusza glosow (PK-A04). Minusy: (1) nota SC L52 i L56 do przepisania; (2) w klipie nadal trzeba wybrac technike dla norweskiego (RD-P04). |
| Wariant B | B (PROPOZYCJA). Wszystko po polsku (z akcentem w P1 i Oslo). Plusy: (1) jedna regula, brak napisow dla norweskiego; (2) polski "bardzo wazny" (ECHO-008). Minusy: (1) zmienia kwestie SC L281, L513-L520, L711-L756, L900 (G2, G3); (2) polski jako jezyk mowy w Klingu to BRAK DANYCH. |
| Wariant C | C (PROPOZYCJA). Wszystko wedlug sceny (jak jest: kwestie norweskie z napisami polskimi), regula opisana w nocie. Plusy: (1) SC bez zmian; (2) zachowuje intymnosc norweskiego. Minusy: (1) norweski spoza listy jezykow Klinga (wymaga strategii RD-P04); (2) nota SC L52 pozostaje do poprawienia. |
| Wplyw na pakiet i klipy | PK-A04 arkusze glosow (jezyk, akcent), PK-A08 przewodnik promptow (jezyk w cudzyslowie), PK-B03 dialogi, PK-D02 plan polskiego glosu; klipy: P1-P4, sc. 3, 8 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-K02, ECHO-020 (RD-K01 rozstrzygnieta); blokuje: RD-P04 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 18 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 31 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K12 — Czy podajemy rok teraznosci (i tym samym epoke blokow przeszlosci), czy zostaje "bez roku"?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-12, E01-25, E01-26, N-09 |
| Pytanie | Czy podajemy rok teraznosci (i tym samym epoke blokow przeszlosci), czy zostaje "bez roku"? |
| Kontekst (cytaty) | `SC L186` `WARSZAWA. 40 LAT WCZEŚNIEJ` ; `SC L431` `OK. 11 LAT PO PRZYJEŹDZIE` ; `SC L869` `DWA LATA PO WYJEŹDZIE Z WARSZAWY` (trzy systemy napisow, AN1 N-09); `SC L447` `rs1799945` ; `SC L213` `Departament wirusologii`. E01 nie podaje roku teraznosci (AN1: grep lat 19xx/20xx bez wynikow); "P1 = ok. 1986" to zalozenie (AN1 E01-26, NIEPOTWIERDZONE). |
| Wariant A | A (PROPOZYCJA). Wlasciciel podaje rok teraznosci, epoka kazdego bloku wynika z niego (tylko w dokumentacji, nie w kadrze). Plusy: (1) pozwala dobrac kostiumy, rekwizyty i technike epoki w PK-A02 i PK-A06; (2) usuwa anachronizmy z checklisty. Minusy: (1) nowy fakt kanonu (G3); (2) wymaga weryfikacji tresci technicznych (identyfikator rs1799945: NIEPOTWIERDZONE). |
| Wariant B | B (PROPOZYCJA). Bez roku: unikamy w kadrze techniki datujacej i identyfikatora (AN1 wariant 2 dla E01-26 i 1 dla E01-25). Plusy: (1) zero faktow do wymyslenia; (2) prostsze prompty bez datowania. Minusy: (1) ryzyko niezamierzonych datowan w kostiumach generowanych przez model (BRAK DANYCH); (2) zmiana SC L447 wymaga zgody (G2). |
| Wariant C | C (PROPOZYCJA). Rok w kadrze jako napis lub system "X LAT WCZESNIEJ" (P1 40, P2 29, P3 15, P4 12; AN1 N-09). Plusy: (1) jeden czytelny system napisow; (2) widz nie musi liczyc. Minusy: (1) zmienia trzy napisy SC (L186, L431, L869; G2); (2) napisy w obrazie lub montazu (RD-P08). |
| Wplyw na pakiet i klipy | PK-A02 przewodnik wizualny (epoki), PK-A06 rekwizyty (telefony, laptopy w P4), PK-A08; klipy: P1-P4 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-K20, RD-P08; powiazana z: RD-K25 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 5 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 32 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 33 (poziom zaleznosci 5; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K15 — Czy realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, PSE, Szpital Bielanski, UW, Gazoport Swinoujscie) ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN1 D-15, E01-23, E01-28, E01-45; PL D15, sek. 4E; AN3 L-13, L-17; ECHO-023 |
| Pytanie | Czy realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, PSE, Szpital Bielanski, UW, Gazoport Swinoujscie) zostaja, czy zastepujemy je fikcyjnymi? |
| Kontekst (cytaty) | `SC L593` `Pasek TVN` ; `SC L364` `WHO -- POSIEDZENIE KRYZYSOWE` ; `SC L1188` `ARES IV -- SIGNAL INTERRUPTED` ; `SC L127` `CENTRUM DYSPOZYTORSKIE PSE` ; `SC L293` `SZPITAL BIELAŃSKI` ; `SC L1251` `GAZOPORT`. Ocena prawna: NIEPOTWIERDZONE (AN1 E01-45); temat warunkow komercyjnych i filtrow (ECHO-023: `DEC L29` `Temat warunkow komercyjnych i filtrow tresci`) jeszcze nie wykonany. |
| Wariant A | A (PROPOZYCJA). Realne marki i instytucje z zastrzezeniem w napisach koncowych. Plusy: (1) brak zmian w tekscie SC; (2) realizm. Minusy: (1) ryzyko wizerunkowe i prawne (PL sek. 4E, NIEPOTWIERDZONE); (2) modele wideo moga odrzucac realne marki (BRAK DANYCH, RD-P11). |
| Wariant B | B (PROPOZYCJA). Wszystko fikcyjne (nazwy zamienione). Plusy: (1) najmniejsze ryzyko prawne; (2) prompty bez realnych logo. Minusy: (1) zmienia paski i napisy SC (L364, L593-L595, L1188; G2, G3); (2) traci rozpoznawalnosc WHO i ESA. |
| Wariant C | C (PROPOZYCJA). Marki medialne zastepowane fikcyjnymi (TVN, TVN24, CNN), instytucje po konsultacji prawnej (wariant z PL D15). Plusy: (1) usuwa najwieksze ryzyko mniejszym kosztem; (2) decyzja o instytucjach odlozona do ECHO-023. Minusy: (1) zmienia paski SC L593-L595 (G2); (2) decyzja o instytucjach nadal otwarta. |
| Wplyw na pakiet i klipy | PK-C04 prawa i licencje, PK-A02, PK-A06 (teksty ekranowe), PK-A08; klipy: wstawki medialne, sc. 14 (ESA, WHO), sc. 4, 15; Scena 1: tylko ogolny zolty tramwaj (P2 sek. 3 REF_TRAMWAJ) |
| Blokuje / zalezy od | zalezy od: ECHO-023 (RESEARCH-004); blokuje: RD-P08; powiazana z: RD-K04 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 13 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K16 — Jakie wlosy (kolor, dlugosc, fryzura) ma Karolina w calym E01: jasne czy ciemnobrazowe do ramion?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 Q1, R-07, L-01; P2 P-5 |
| Pytanie | Jakie wlosy (kolor, dlugosc, fryzura) ma Karolina w calym E01: jasne czy ciemnobrazowe do ramion? |
| Kontekst (cytaty) | scenariusz nie opisuje wlosow Karoliny (AN3 R-07; obsada `SC L35` `Karolina Kowalska          19 lat. Córka Marty i Piotra. Studentka informatyki.`). Materialy produkcyjne sa sprzeczne: `N02 L24` `Jasne włosy, niski kucyk lub luźno` vs `UAF L26` `Dark brown shoulder-length`; handoff: `HO L241` `ciemne włosy, zielona kurtka`. ROZBIEZNOSC ZRODEL (oba rzad 4): N02 L24 vs UAF L26. Waga w AN3: KRYTYCZNA (postac glowna zmienialaby wyglad miedzy sc. 1 a sc. 9, 10, 14). |
| Wariant A | A (PROPOZYCJA). Ciemnobrazowe wlosy do ramion (wersja Flow, na ktorej powstal CLIP 0). Plusy: (1) zgodne z jedynymi istniejacymi referencjami Michala i Karoliny we Flow (poza repozytorium, P2 sek. 3); (2) przyjete tymczasowo w ZERO-PROD-002 (P2 Z3). Minusy: (1) sprzeczne z N02 i beatami sc. 9-10 ("jasne wlosy", AN3 R-07), ktore trzeba poprawic; (2) wymaga zapisu kanonu o wygladzie postaci (G3). |
| Wariant B | B (PROPOZYCJA). Jasne wlosy, niski kucyk lub luzno (N02). Plusy: (1) zgodne z N02 i beatami sc. 9-10; (2) rozni Karoline od Marty (ciemne wlosy, N02 L10). Minusy: (1) sprzeczne z CLIP 0 i przyjetym tymczasowo opisem w PROD-002 (zmiana Z3); (2) wymaga ponownych referencji Elements. |
| Wariant C | C (PROPOZYCJA). Wlasciciel podaje inny opis (np. po obejrzeniu referencji z archiwalnych klipow lub nowych obrazow). Plusy: (1) pelna kontrola nad kanonem wygladu; (2) jeden opis dla wszystkich plikow. Minusy: (1) dodatkowy krok (referencje do zatwierdzenia) opozni arkusz A03; (2) rozbieznosc z CLIP 0 i beatami pozostaje do poprawienia. |
| Wplyw na pakiet i klipy | PK-A03 biblia postaci (arkusz Karoliny), PK-B06 paczka referencji, PK-A08 (opis w prompcie), PROD-002 (stale zasady Z3, Elements EL_KAROLINA); klipy: Scena 1 (K02, K04-K07) oraz sc. 9, 10, 14 |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: RD-K20, RD-P15, RD-K27, RD-P24, arkusz Karoliny i Elements |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 10 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 11 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Blokuje / zalezy od | zalezy od: RD-P01; blokuje: RD-K05, spis przejsc (sek. 6) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 22 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Blokuje / zalezy od | zalezy od: RD-K03, RD-K06, RD-K08; blokuje: RD-P06, RD-K07, RD-K14, RD-P07 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 12 (poziom zaleznosci 4; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K20 — Jaki stroj i wyglad ma Marta (bluza PSE, marynarka, "mundur") i Vera w kazdej epoce?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 Q15, R-11, R-12, L-01 |
| Pytanie | Jaki stroj i wyglad ma Marta (bluza PSE, marynarka, "mundur") i Vera w kazdej epoce? |
| Kontekst (cytaty) | Marta: `N02 L10` `ciemne spodnie, bluza firmowa PSE` vs (wg AN3 R-11) `AN3 L225` `Profesjonalny strój: ciemna marynarka, koszula`. Vera: `N02 L50` `Wysoka, siwa, krótko ostrzyżona` vs `N08 L87` `Ciemniejsze włosy, może pierwsze siwe`. SC opisuje Verę tylko wiekiem i ogolnie (`SC L188` `Korytarz wydziału. Vera -- 24 lata, jasna, nieśmiała pewność siebie`). ROZBIEZNOSC ZRODEL (rzad 4 wewnatrz): N02 L10 vs BS2 L10 (cytowane w AN3 R-11), N02 L50 vs BS8 L12 (AN3 R-12). |
| Wariant A | A (PROPOZYCJA). Jeden kostium Marty (bluza firmowa PSE, N02) i arkusz Very w pieciu epokach wg N02 i N08. Plusy: (1) zgodne z istniejacymi opisami postaci; (2) minimalny koszt arkuszy. Minusy: (1) sprzeczne z beatami (marynarka, "mundur") do poprawy; (2) N08 L87 daje dla P3 wiek 46 lat (nieaktualny wobec SC, AN3 R-05). |
| Wariant B | B (PROPOZYCJA). Kostium Marty zmienny w czasie (np. marynarka w sc. 2, bluza lub inny stroj w sc. 11, 14) i oddzielny wyglad Very per epoka. Plusy: (1) oddaje upadek ladu w sc. 11 i 14 (A08 ewolucja sali); (2) wiecej informacji dla Elements per scena. Minusy: (1) wymaga planu kostiumow per scena i dzien (AN3 R-08); (2) duzo dodatkowych referencji (RD-P15). |
| Wariant C | C (PROPOZYCJA). Wlasciciel opisuje Marte i Vere w kazdej epoce samodzielnie. Plusy: (1) pelna kontrola kanonu; (2) usuwa sprzecznosci rzedu 4. Minusy: (1) najdluzszy czas przygotowania arkusza A03; (2) blokuje Elements dla Very (piec wizerunkow). |
| Wplyw na pakiet i klipy | PK-A03 biblia postaci (arkusze Marty i Very w 5 epokach), PK-B06, PK-A08; klipy: Marta w sc. 2, 5, 6, 11, 14 i telefon w Scenie 1 (tylko glos); Vera w sc. 3, 8, P1-P4 |
| Blokuje / zalezy od | zalezy od: RD-K12, RD-K02, RD-K16; blokuje: RD-P15, arkusze Marty i Very; powiazana z: RD-K27 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 16 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 23 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 34 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Blokuje / zalezy od | zalezy od: RD-K03, RD-K04, RD-P01; blokuje: RD-K06, RD-K30, RD-K28, spis przejsc |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 4 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 35 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K25 — Ile lat temu opublikowal Dabrowski artykul (ok. 12 czy 18) i co z liczba "pieciu plus trzynastu lat" w P4?

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | PL D7; AN2 D-04 (informacyjnie); AN1 E01-09; AN3 R-65 |
| Pytanie | Ile lat temu opublikowal Dabrowski artykul (ok. 12 czy 18) i co z liczba "pieciu plus trzynastu lat" w P4? |
| Kontekst (cytaty) | `SC L885` `To są jej wyniki. Jej metodologia. Jej pięć lat pracy` + `SC L886` `przed wyjazdem i trzynaście lat przed tym.` ; `SC L867` `(VERA MA OKOŁO 52 LATA)` ; `SC L869` `Napis: "OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY."`. 5 + 13 = 18 lat pracy (AN1 E01-09), a z osi P4 (Vera 52, dzis 64) publikacja byla ok. 12 lat temu; E02 mowi "osiemnascie lat temu" (odczyt AN1 "na podstawie fragmentu"). ROZBIEZNOSC ZRODEL: SC L885-L886 (18 lat) vs SC L867 i napis L869 (ok. 12 lat); wewnatrz SC: `SC L869` `DWA LATA PO WYJEŹDZIE` i wiek `SC L867` `52 LATA`. |
| Wariant A | A (PROPOZYCJA). Ok. 12 lat: zmiana liczby w SC L885-L886 (np. "cwierc wieku pracy", PROPOZYCJA AN1) i w E02. Plusy: (1) zgodne z osia P4 i z HO A3; (2) zgodne z PL D7 (kierunek z PL D7, nie decyzja). Minusy: (1) zmiana kwestii/didaskaliow (G2); (2) wymaga zmiany w E02 (poza zakresem). |
| Wariant B | B (PROPOZYCJA). 18 lat: zmiana wieku Very w P4 lub napisu (AN2 D-04 wariant B). Plusy: (1) E02 bez zmian; (2) SC L885-L886 bez zmian. Minusy: (1) psuje os P4 i logike "ukradl po jej wyjezdzie" (HO A3); (2) zmiana napisu SC L869 lub wieku L867 (G2). |
| Wariant C | C (PROPOZYCJA). Bez liczby w E01 ("cale jej zycie zawodowe", PROPOZYCJA AN1), E02 do uzgodnienia. Plusy: (1) usuwa liczbe sprzeczna; (2) jedna drobna zmiana tekstu. Minusy: (1) E02 nadal sprzeczne; (2) nie rozstrzyga osi czasu. |
| Wplyw na pakiet i klipy | PK-A03 (wiek Very w P4), PK-A06 (artykul, przypis), PK-B03; klipy: P4 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K12, RD-K05, RD-K29 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 36 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 37 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K27 — Jaki plan kostiumow ma Karolina per scena i dzien (sc. 1, sc. 9 w T-6, sc. 10 w T-5, sc. 14 w T0): jeden ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 R-08, L-01 (decyzja [KANON, lekki]); UAF L25; N02 L24 |
| Pytanie | Jaki plan kostiumow ma Karolina per scena i dzien (sc. 1, sc. 9 w T-6, sc. 10 w T-5, sc. 14 w T0): jeden staly stroj, kostium zmienny w czasie czy plan podany przez wlasciciela? |
| Kontekst (cytaty) | AN3 R-08 (ŚREDNIA): `UAF L25` `KAROLINA: a GREEN jacket over a cream/light top.` (reguła Flow, pisana jak stala dla wszystkich klipow) vs `N02 L24` `Ubranie studenckie` (A02 w AN3). `AN3 L205` `żaden dokument nie mówi, co Karolina nosi w sc. 9, 10 i 14`. Dni w SC: `SC L928` `T MINUS 6 DNI` (sc. 9), `SC L977` `T MINUS 5 DNI` (sc. 10), `SC L1158` `MONTAŻ -- T ZERO` (sc. 14, w niej `SC L1178` `Mieszkanie Karoliny.`); sc. 1 nie ma T w SC (patrz RD-K30). Wyszukiwanie Operatora w SC (kurtka, bluza, ubranie, stroj, kostium) nie daje opisu stroju Karoliny: BRAK DANYCH w rzedzie 1; scenariusz nie rozstrzyga. ROZBIEZNOSC ZRODEL: UAF L25 (zielona kurtka na jasnym topie) vs N02 L24 (ubranie studenckie), sek. 7, RZ-26; oba rzad 4, scenariusz milczy. |
| Wariant A | A (PROPOZYCJA). Jeden staly stroj we wszystkich dniach i scenach (jak regula UAF L25: zielona kurtka na jasnym topie), zapis w arkuszu Karoliny. Plusy: (1) jeden arkusz i jeden zestaw referencji Elements, najprostsza ciaglosc klipow; (2) zgodne z regula Flow, z ktorej pochodza materialy rzedu 4. Minusy: (1) nierealistyczne przy dniach od T-14 do T0 (sc. 1, 9, 10, 14 to rozne dni wg SC); (2) UAF L25 to material rzedu 4 dla Flow, nie scenariusz ani decyzja wlasciciela. |
| Wariant B | B (PROPOZYCJA). Plan kostiumow per scena i dzien: osobny stroj dla sc. 1, sc. 9 (T-6), sc. 10 (T-5) i sc. 14 (T0), wpisany do arkusza Karoliny (stroje podaje lub zatwierdza wlasciciel). Plusy: (1) realizm uplywu dni i czytelna ciaglosc w obrebie sceny; (2) stroj sc. 14 moze wspierac zmiane stanu postaci (bez nowych kwestii). Minusy: (1) wiecej referencji Elements i prob (RD-P15); (2) kazdy stroj to nowy fakt wizualny spoza SC (G3), wymaga zatwierdzenia wlasciciela. |
| Wariant C | C (PROPOZYCJA). Jeden stroj w dniach zwyklych (sc. 1, 9, 10) i osobny stroj tylko w sc. 14 (T0). Plusy: (1) mniej arkuszy niz w wariancie B; (2) akcent wizualny na Zero Day. Minusy: (1) sc. 9 (T-6) i sc. 10 (T-5) to rozne dni, wiec jeden stroj pozostaje uproszczeniem; (2) stroj sc. 14 jest nowym faktem wizualnym spoza SC (G3). |
| Wplyw na pakiet i klipy | PK-A03 biblia postaci (arkusz Karoliny: pole kostiumy per scena i dzien), PK-A06 ciaglosc, PK-B05 ciaglosc Sceny 1, PK-B06 referencje; klipy: Scena 1 (stroj Karoliny w promptach klipow z Karolina), sc. 9, 10, 14 poza Scena 1 |
| Blokuje / zalezy od | zalezy od: RD-K16, RD-K30; blokuje: PK-A03 (kostiumy), PK-B06; powiazana z: RD-K20, RD-P24 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 38 (poziom zaleznosci 4; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 39 (poziom zaleznosci 4; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 40 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K30 — Ktory dzien osi T maja sceny 1 i 2 (SC nie podaje T; beaty dopisuja T-14) i czy potwierdzamy go jako dzien ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 R-62 (decyzja [KANON, lekki]); AN1 N-10; SC naglowki sc. 1-3; AN3 L-06 |
| Pytanie | Ktory dzien osi T maja sceny 1 i 2 (SC nie podaje T; beaty dopisuja T-14) i czy potwierdzamy go jako dzien sc. 1-2? |
| Kontekst (cytaty) | SC: `SC L12` `T-14 do T=0` (Tor A), `SC L63` `RANEK, ZWYKŁY DZIEŃ` (sc. 1), `SC L127` `TO SAMO RANO` (sc. 2), pierwszy napis osi dopiero w sc. 3: `SC L259` `T MINUS 14 DNI`. AN3 R-62: beaty dopisuja dzien: `AN3 L581` `(T-14 pośrednio; brak markera ekranowego)` (BS2 L3 wg AN3; plik beatow nie byl odczytany bezposrednio). `AN3 L583` `SC nie podaje T dla sc. 1–2`. SC (rzad 1) milczy o dniu sc. 1-2 (BRAK DANYCH w SC); beaty (rzad 4) mowia T-14 posrednio. AN1 N-10 opisuje ten sam brak (`AN1 L362` `sc. 1 i 2 nie mają oznaczenia T`) i podaje dwie propozycje oznaczenia: `AN1 L362` `nagłówek „T MINUS 14 DNI” w sc. 1–2 albo „T MINUS 15 DNI”` (pierwsza odpowiada wariantowi A; druga jest bliska wariantowi B, z ta roznica, ze AN1 podaje numer dnia; rejestr nie wybiera, G3). Wplyw: plan stanow mapy PSE (RD-K28), kostiumy (RD-K27), statysci i swiatlo dnia; bez wplywu na obraz sc. 1 w klipie. |
| Wariant A | A (PROPOZYCJA). Sc. 1-2 = T-14 (jak w beatach), zapisane tylko w dokumentacji, bez napisu w kadrze. Plusy: (1) zgodne z beatami i z poczatkiem Toru A (SC L12); (2) jeden dzien dla kostiumu, mapy i swiatla w sc. 1-3. Minusy: (1) potwierdzenie T-14 to nowy fakt osi czasu w SC (G3), jesli SC milczy; (2) sc. 3 ma napis T MINUS 14 DNI, a sc. 1-2 "zwykly dzien": czytelnik moze odczytac to jako dwa rozne dni. |
| Wariant B | B (PROPOZYCJA). Sc. 1-2 sa dniem wczesniejszym niz T-14 (dzien przed osia, bez numeru T w dokumentacji). Plusy: (1) napis T MINUS 14 DNI w sc. 3 pozostaje pierwszym znacznikiem osi (SC L259); (2) sc. 1-2 jako "zwykly dzien" sprzed osi (SC L63). Minusy: (1) nowy fakt osi czasu spoza SC (G3); (2) niezgodne z beatami (T-14 posrednio) i wymaga ich korekty. |
| Wariant C | C (PROPOZYCJA). Sc. 1-2 bez przypisanego dnia T (jak w SC): stan mapy, statysci i swiatlo wg ogolnego "zwyklego dnia", plan stanow tylko od sc. 3. Plusy: (1) zero nowych faktow i zgodne z SC; (2) brak zmian w beatach poza usunieciem dopisku T-14 z dokumentow. Minusy: (1) brak punktu odniesienia dla planow stanow mapy (RD-K28) i kostiumow (RD-K27) w sc. 1-2; (2) przy zmianie osi T (RD-K23) sc. 1-2 pozostaja bez dnia. |
| Wplyw na pakiet i klipy | PK-A03 (kostiumy sc. 1), PK-A05 i PK-A06 (swiatlo dnia, mapa), PK-B01 karta Sceny 1 (pole "dzien T"), PK-B05; klipy: Scena 1 i sc. 2 (dzien w opisie scenografii, bez napisu w kadrze) |
| Blokuje / zalezy od | zalezy od: RD-K23; blokuje: RD-K27, RD-K28, PK-B01 (dzien sceny 1) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 19 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-K31 — Czy mieszkanie Very i Marka w P2 (ok. 11 lat po przyjezdzie) i w P3 (ok. 25 lat po przyjezdzie) to jedno ...

| Pole | Wartosc |
|---|---|
| Typ | KANON |
| Zrodla i odpowiedniki | AN3 L-02 (decyzja [KANON, lekki]); SC L428, L495, L612, L634 |
| Pytanie | Czy mieszkanie Very i Marka w P2 (ok. 11 lat po przyjezdzie) i w P3 (ok. 25 lat po przyjezdzie) to jedno mieszkanie pokazane w dwoch epokach, czy dwa rozne mieszkania? |
| Kontekst (cytaty) | P2: `SC L428` `INT. LABORATORIUM UW / MIESZKANIE -- PRZESZŁOŚĆ` i `SC L431` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."`; w bloku `SC L495` `Cięcie. Mieszkanie. Inny dzień.`, `SC L497` `Mała kuchnia. Vera przy kuchence, Marek czyta przy stole.`, `SC L498` `Przy ścianie -- krzesełko dziecięce.`. P3: `SC L612` `INT. KORYTARZ WYDZIAŁU / GABINET / MIESZKANIE -- PRZESZŁOŚĆ` i `SC L615` `Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."`; w bloku `SC L634` `Cięcie. Mieszkanie. Wieczór.`, `SC L636` `Vera siedzi przy stole. Aga (19 lat) właśnie wróciła --`, `SC L637` `odrzuca plecak przy drzwiach, otwiera lodówkę.` oraz kuchnia: `SC L672` `Vera i Marek w kuchni. Aga śpi. Cisza między nimi`. SC nie mowi, czy to to samo mieszkanie w obu epokach (BRAK DANYCH w SC; sprawdzono haslo mieszkanie). ANALIZA-003 wymienia te lokacje jako wymagajace decyzji: `AN3 L638` `mieszkanie Very i Marka (kuchnia — P2 i P3, gabinet przy pakowaniu)` oraz `AN3 L640` `dla mieszkania Very/Marka w dwóch epokach i dla pokoju/mieszkania Karoliny` ([KANON, lekki]); czesc o pokoju i mieszkaniu Karoliny obejmuje RD-K21. Mieszkanie Very w Oslo (sc. 8) to inna lokacja i nie dotyczy tej pozycji. |
| Wariant A | A (PROPOZYCJA). To samo mieszkanie w P2 i P3: jedna karta lokacji z dwoma stanami epoki (stale elementy ukladu kuchni i stolu, zmienne elementy wg tekstu SC: P2 krzeselko dzieciece SC L498, P3 plecak przy drzwiach i lodowka SC L637). Plusy: (1) jedna referencja ukladu wnetrza utrzymuje tlo miedzy klipami obu blokow (AN3 L-02: refer_image i first_frame przenosza tlo miedzy klipami, odnosnik AN3 do R003); (2) widz moze czytac wnetrze jako ten sam dom rodziny po ok. 14 latach (napisy SC L431 i SC L615). Minusy: (1) dwa stany wnetrza do opisania (co zmienilo sie po latach) to nowe fakty wizualne spoza SC, do zatwierdzenia przez wlasciciela (G3); (2) jeden uklad wnetrza musi pasowac do obu epok i do wszystkich ujec, wiec rosnie ryzyko niespojnosci tla (AN3 L-02: bez stalych elementow lokacja "dryfuje", rzad 4). |
| Wariant B | B (PROPOZYCJA). Dwa rozne mieszkania: P2 i P3 jako osobne lokacje bez wspolnych stalych elementow. Plusy: (1) kazda epoka ma wnetrze opisane niezaleznie, bez ograniczen stalymi elementami (napisy SC L431 i SC L615 dziela bloki o ok. 14 lat); (2) brak ryzyka widocznej niespojnosci ukladu miedzy epokami. Minusy: (1) widz moze odczytac zmiane mieszkania jako zdarzenie fabularne (np. przeprowadzke), ktorego SC nie podaje (G3); (2) dwie karty lokacji i dwa zestawy referencji zamiast jednego (PK-A05, PK-B06). |
| Wariant C | C (PROPOZYCJA). Wlasciciel okresla, ktore stale elementy sa wspolne w obu epokach i co zmienia sie po latach; reszta wg epoki. Plusy: (1) pelna kontrola kanonu w zakresie, ktory ANALIZA-003 oznacza jako [KANON, lekki]; (2) kazdy element wnetrza ma zrodlo w decyzji wlasciciela, a nie w domyslie pakietu. Minusy: (1) czeka na dostarczenie opisu przez wlasciciela; (2) kazdy dodany element to nowy fakt wizualny spoza SC (G3), wymaga zatwierdzenia. |
| Wplyw na pakiet i klipy | PK-A05 biblia lokacji (karta: mieszkanie Very i Marka, jeden lub dwa stany), PK-A06 rekwizyty i ciaglosc (krzeselko dzieciece w P2, stol i lodowka w P3), PK-A02 przewodnik wizualny (wnetrza P2 i P3); klipy: P2 i P3 (poza Scena 1); Scena 1 bez wplywu |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-K21 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 41 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 3 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P02 — Ktora wersja Sceny 1 jest baza produkcji i jaki jest jej metraz (75 s z PROD-002, ok. 210 s z SC, 84 s z ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q3, R-34, R-38, R-40; PL D12, sek. 4A pkt 2; P2 P-1 i T1; przeglad-2026-11-27/decyzje_i_konsultacje.md sek. 11 pkt 12 |
| Pytanie | Ktora wersja Sceny 1 jest baza produkcji i jaki jest jej metraz (75 s z PROD-002, ok. 210 s z SC, 84 s z rozpiski)? |
| Kontekst (cytaty) | `SC L62` `SCENA 1  [CZAS: ok. 3,5 min]` vs plan K01-K08 = 75 s (`P2 L154` `SUMA`); w materialach: 7 klipow vs 12 klipow (AN3 R-40), plik "aktywny" pusty (AN3 R-38), kwestie Marty bez tekstu (AN3 R-36). PROD-002 dodaje kwestie "Moja mama." wg SC L93 i pelne kwestie Marty (P2 T5, T6). ROZBIEZNOSC ZRODEL: SC L62 (ok. 3,5 min) vs P2 sek. 4.1 (75 s); PROD-002 wskazuje to jawnie (T1) i pyta wlasciciela (P-1). |
| Wariant A | A (PROPOZYCJA). Baza = PROD-002 (K01-K08, 75 s; dialog i zdarzenia SC bez dodatkowego montazu miejskiego). Plusy: (1) gotowy plik z osia czasu w ms, zweryfikowany przez AutoBot (P2); (2) brak dopisanych tresci. Minusy: (1) 75 s to ok. 36% czasu z etykiety SC L62 (3,5 min); (2) SC L62 pozostaje niespelnione. |
| Wariant B | B (PROPOZYCJA). Rozszerzenie do ok. 210 s klipami miejskimi wylacznie z elementow SC L68-L70 (P2 sek. 7 poz. 12). Plusy: (1) zgodne z etykieta SC L62; (2) kadry miejskie bez postaci buduja realny wyglad (ECHO-041). Minusy: (1) 6 dodatkowych klipow = wyzszy koszt (P2 sek. 7 poz. 12); (2) kadry spoza dialogu to PROPOZYCJA REZYSERSKA (G3). |
| Wariant C | C (PROPOZYCJA). Dociagniecie do 84 s wg rozpiski (dluzsze U2 i U6 bez nowych kwestii). Plusy: (1) zgodne z rozpiska ARS (rzad 4); (2) male wydluzenie, bez nowych klipow. Minusy: (1) rozpiska opiera sie na starszej wersji scenariusza (AN3 R-20); (2) U2 w SC nie ma kwestii, wiec wydluzenie to martwa cisza lub dopisek (P2 T2). |
| Wplyw na pakiet i klipy | PK-B01 karta Sceny 1, PK-B03 dialogi, PK-B04 sygnaly, PK-B05 ciaglosc, PK-B06 referencje, PK-B07 kadry uzupelniajace, PROD-002 (os czasu), PROD-003 (wersja tekstowa); klipy: K01-K08 i ewentualne klipy miejskie |
| Blokuje / zalezy od | zalezy od: RD-P01, RD-P21; blokuje: RD-P25, PK-B07 |
| Status | OTWARTA (plan PROD-002 istnieje, brak wpisu ECHO o bazie i metrazu Sceny 1) |
| Kolejnosc rozstrzygania | 24 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P03 — Czy regula audio to "dwie warstwy" (w klipie dialog, ambient i efekty bez muzyki, muzyka w montazu) i czy ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q4, R-21, R-22, R-24, R-43, R-57, L-11; P2 sek. 7 poz. 13 (pytanie P-8 o muzyke Sceny 1, w tym wariant "brak muzyki w calej scenie", jest osobna pozycja RD-P26); PL D14 (czesc); ECHO-008 |
| Pytanie | Czy regula audio to "dwie warstwy" (w klipie dialog, ambient i efekty bez muzyki, muzyka w montazu) i czy dopuszczamy muzyke diegetyczna (kawiarnia, jingle TV) w klipie? |
| Kontekst (cytaty) | `UAF L50` `birds). NO music, NO score.` vs `SC L65` `Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.` i `U04 L18` `ciepła, ambientowa, miejska` oraz `SC L1160` `Muzyka: narasta od zera. Smyczki, cisza, smyczki.`. Wlasciciel (ECHO-008): `DEC L14` `ostateczna regula audio zostaje do decyzji wlasciciela`. Kling 4.0: muzyke wylacza sie tylko zdaniem w prompcie (`R2K L26` `no background music`); relacje rzedu 4 o muzyce mimo zakazu (`R8 L97` `mimo prosby o jej brak`, NIEPOTWIERDZONE). ROZBIEZNOSC ZRODEL: UAF L50 (bez muzyki) vs SC L65 i SC L1160 (muzyka w scenariuszu). |
| Wariant A | A (PROPOZYCJA). Dwie warstwy: klip bez muzyki (zakaz w kazdym prompcie), cala muzyka (takze diegetyczna) dochodzi w montazu wg jednej mapy. Plusy: (1) pogodzi UAF L50 z SC L65 i SC L1160; (2) muzyka z modelu nie jest "nie do usuniecia" (R2K L26: calego audio wylaczyc sie nie da). Minusy: (1) wymaga zapisu jednej mapy muzycznej (RD-P06, PK-D03); (2) mapa muzyczna wymaga licencji (RD-P19). |
| Wariant B | B (PROPOZYCJA). Dwie warstwy, ale muzyka diegetyczna (kawiarnia, jingle TV) dopuszczona w klipie. Plusy: (1) realizm ambientu miejskiego (U04 L18: "moze byc diegetic"); (2) mniej pracy w montazu. Minusy: (1) model moze dodac muzyke nie tylko diegetyczna (BRAK DANYCH, R8 sek. B.2 rzad 4); (2) utrudnia kontrole klipu (PK-C02: jakakolwiek melodia = odrzucenie wg PROD-002 sek. 6 krok 6). |
| Wariant C | C (PROPOZYCJA). Muzyka z klipu dopuszczona tam, gdzie SC ja podaje (sc. 1 i 14), bez zakazu w prompcie. Plusy: (1) najblizej tekstu SC L65 i L1160; (2) zero pracy w montazu dla muzyki. Minusy: (1) model nie gwarantuje stylu ani synchronizacji z ciecieniem (BRAK DANYCH); (2) lamie zasade "bez muzyki w klipach" z handoffu (DEC L14). |
| Wplyw na pakiet i klipy | PK-A07 biblia dzwieku, PK-A08 przewodnik promptow (zdanie "no background music"), PK-B04 sygnaly, PK-D03 muzyka/grade/eksport, PK-C02 kontrola jakosci; klipy: wszystkie (zdanie w prompcie); Scena 1: zastosowanie reguly w RD-P26 |
| Blokuje / zalezy od | zalezy od: ECHO-008 (regula audio u wlasciciela); blokuje: RD-P06, RD-P19, RD-P26 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 14 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P04 — Jaka strategia dialogow: angielski w klipie z polskimi napisami, angielski w klipie z polskim glosem w ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q5, L-05; PL D3; P2 P-2; ECHO-008, ECHO-036 pkt 4 |
| Pytanie | Jaka strategia dialogow: angielski w klipie z polskimi napisami, angielski w klipie z polskim glosem w montazu, czy najpierw test polskiej mowy w Klingu? |
| Kontekst (cytaty) | ECHO-036 pkt 4: `DEC L42` `wersja angielska do promptow jako PROPOZYCJA (G2), polski glos w montazu`; ECHO-008: polski "bardzo wazny" (`DEC L14` `jezyk polski jest bardzo wazny`). Kling 4.0: dialog w jezyku zapisanym w cudzyslowie (`R8 L140` `write the dialogue in that language directly inside quotation marks`); polski poza lista 9 jezykow (`R2K L22` `BRAK DANYCH`); test polskiej mowy 3 z 3 bez bledu to relacja jednego autora, rzad 4 (`R8 L142` `3 z 3 polskich kwesti`, NIEPOTWIERDZONE). Obejscia (osobny glos, lip-sync z wlasnym nagraniem): R8 sek. C.4, jakosc dla polskiego BRAK DANYCH. |
| Wariant A | A (PROPOZYCJA). Klip po angielsku, polskie napisy z kanonu. Plusy: (1) kanon PL bez zmian na ekranie (G2); (2) angielski jest oficjalnie wspierany. Minusy: (1) ECHO-008 stawia polski jako bardzo wazny (glos angielski); (2) napisy w obrazie lub montazu (RD-P08). |
| Wariant B | B (PROPOZYCJA). Klip po angielsku, polski glos wstawiony w montazu w oknach kwestii (tempo wg RD-P09). Plusy: (1) glos polski zgodny z ECHO-008 i ECHO-036 pkt 4; (2) PROD-002 ma tabele dlugosci PL w oknach EN (sek. 4.2). Minusy: (1) ruch ust bedzie angielski, nie polski (PROD-002 sek. 6 krok 11); (2) przy tempie 2,5 sl/s cztery kwestie przekraczaja okno (PROD-002 sek. 6 krok 11). |
| Wariant C | C (PROPOZYCJA). Najpierw test polskiej mowy w Klingu (kwestie kanonu PL w cudzyslowie), wybor po tescie, zapas: bez ruchu ust i glos w montazu (PL D3 wariant c). Plusy: (1) sprawdza pozytywny, lecz niezalezny test (rzad 4) na wlasnym klipie; (2) moze dac polski lip-sync bez dubbingu. Minusy: (1) jakosc polskiego BRAK DANYCH w badaniach (oficjalnie); (2) koszt dodatkowego testu (RD-P10, RD-P20). |
| Wplyw na pakiet i klipy | PK-A04 arkusze glosow, PK-A08, PK-B03 arkusz dialogow (kolumny PL i EN), PK-D02 plan polskiego glosu, PK-E02 plan testow; klipy: wszystkie z dialogiem; Scena 1: PROD-002 P-2 |
| Blokuje / zalezy od | zalezy od: RD-P20, RD-K10; blokuje: RD-P17, PK-D02, PK-B03 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 25 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P05 — Czy w jednym klipie Klinga moze mowic kilka osob kolejno (jedna naraz), czy zostaje zasada "jedna osoba na ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q7, R-35; P2 sek. 7 poz. 11, R4 |
| Pytanie | Czy w jednym klipie Klinga moze mowic kilka osob kolejno (jedna naraz), czy zostaje zasada "jedna osoba na klip"? |
| Kontekst (cytaty) | `UIF L11` `w jednym klipie mówi tylko jedna osoba` (Flow); Kling: przyklad producenta z kilkoma mowcami (`R2K L25` `One speaker at a time`), limit liczbowy BRAK DANYCH (`R2K L25` `limit liczbowy BRAK DANYCH`). PROD-002 przyjmuje kilku mowcow w K04 i K05 (P2 T10). |
| Wariant A | A (PROPOZYCJA). Kilku mowcow kolejno w jednym klipie (jak w PROD-002 K04 i K05), zawsze jeden naraz. Plusy: (1) mniej klipow i mniej ciec (P2 sek. 2 Z10); (2) zgodne z przykladem producenta (R2K L25). Minusy: (1) bledy ust i nakladania mowcow nie sa opisane liczbowo (BRAK DANYCH); (2) dluzsze klipy = wiecej ryzyka dryfu (R8 sek. B.2, rzad 4). |
| Wariant B | B (PROPOZYCJA). Jedna kwestia = jeden klip (3-5 s), jak w beatach Flow (P2 sek. 7 poz. 11). Plusy: (1) najmniejsze ryzyko pomylki mowcy; (2) latwiejsza kontrola QA. Minusy: (1) wiecej klipow i wiecej zlaczen z first_frame (RD-P16); (2) wyzszy koszt (liczba klipow). |
| Wariant C | C (PROPOZYCJA). Decyzja po tescie zerowym (np. K05) mierzacym blad przy kilku mowcach (P2 sek. 7 poz. 4). Plusy: (1) opiera wybor na pomiarze, nie na zalozeniu; (2) zgodne z uczciwymi granicami modelu. Minusy: (1) czas i koszt testu (RD-P20); (2) opoznia plan klipow PK-B05. |
| Wplyw na pakiet i klipy | PK-A08, PK-B03, PK-B05 ciaglosc, PK-C02 kontrola jakosci; klipy: K04, K05 (Scena 1), sc. 11, 14 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-P20; blokuje: plan klipow dialogowych |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 42 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P06 — Jaki rytm i czas ma montaz Zero Day (3-4 s, 5 s czy ok. 7 s na ujecie) i jak konczy sie muzyka sc. 14?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q12, R-24, R-25; AN1 N-03 |
| Pytanie | Jaki rytm i czas ma montaz Zero Day (3-4 s, 5 s czy ok. 7 s na ujecie) i jak konczy sie muzyka sc. 14? |
| Kontekst (cytaty) | `SC L1157` `SCENA 14 -- ZERO DAY  [CZAS: ok. 4 min]` ; rytm: `U03 L106` `Każde ujęcie trwa dokładnie tyle samo — 3–4 sekundy` ; `U03 L113` `Każdy kadr trwa 5 sekund` ; `N08 L105` `Ok. 5 sekund` ; rozpiska: `ARS L1507` `**CZAS SCENY 14 (ZERO DAY): 104s**` oraz `ARS L1511` `**PRZYJĘTY CZAS SCENY 14: 240s = 4 min 00s**`; muzyka: `SC L1160` `Muzyka: narasta od zera. Smyczki, cisza, smyczki.` ; `U03 L113` `Muzyka wygasa po pierwszym` vs `U04 L54` `4–5 sekund zanim czarny ekran`. Klip Klinga 4.0 ma minimum 3 s (`R3K L54` `3-30 s (liczby calkowite`), wiec krotsze ujecia sa ciete z dluzszych klipow. |
| Wariant A | A (PROPOZYCJA). Ujecia 3-4 s, muzyka wygasa, koniec w ciszy (U03). Plusy: (1) rytm mechaniczny zgodny z U03 L106; (2) zgodne z kierunkiem rozpiski (ok. 104 s). Minusy: (1) ujecia krotsze niz klip Klinga trzeba ciac w montazu; (2) sprzeczne z etykieta SC L1157 (ok. 4 min), jesli nie zostanie dodany material. |
| Wariant B | B (PROPOZYCJA). Ujecia ok. 5 s, motyw glowny 4-5 s przed czernia (U04 L54). Plusy: (1) zgodne z N08 L105 i U03 L113; (2) etykieta SC (ok. 4 min) blizej spelnienia. Minusy: (1) motyw glowny w E01 to nowy element dzwiekowy (RD-P03); (2) wymaga licencji muzyki (RD-P19). |
| Wariant C | C (PROPOZYCJA). Ujecia ok. 7 s (beaty), ostatni smyczek urwany (beaty). Plusy: (1) ujecia zgodne z beatami 7 s i klipem >= 3 s; (2) dluzszy oddech sceny. Minusy: (1) suma ok. 112 s (16 beatow po ok. 7 s, AN3 R-25) nie zgadza sie z etykieta 4 min; (2) zalezy od RD-P03 (muzyka w klipie). |
| Wplyw na pakiet i klipy | PK-D01 plan montazu, PK-D03 muzyka/grade/eksport, PK-A09 (przejscia 14-15), PK-A07; klipy: sc. 14 (poza Scena 1) |
| Blokuje / zalezy od | zalezy od: RD-P01, RD-K19, RD-P03; blokuje: RD-P07, RD-P19 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 20 (poziom zaleznosci 5; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Wplyw na pakiet i klipy | PK-A09 katalog przejsc (HARD CUT TO BLACK), PK-D01, PK-A07 (cisza po czerni); klipy: czern to montaz, nie klip (brak klipu Klinga) |
| Blokuje / zalezy od | zalezy od: RD-K19, RD-P06; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 43 (poziom zaleznosci 6; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P08 — Gdzie realizujemy napisy T i P1-P4, paski TV, SMS-y i ekrany: w montazu czy w obrazie, i po polsku?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q14, R-45, R-67, L-10; P2 sek. 6 krok 12, sek. 7 poz. 15 (pytanie P-7 o napis ZERO jest osobna pozycja RD-P25); AN1 E01-27 |
| Pytanie | Gdzie realizujemy napisy T i P1-P4, paski TV, SMS-y i ekrany: w montazu czy w obrazie, i po polsku? |
| Kontekst (cytaty) | napisy SC: `SC L186` `Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."` ; `SC L289` `Napis: T MINUS 14 DNI` ; paski: `SC L364` `Pasek na dole: "WHO -- POSIEDZENIE KRYZYSOWE."` ; SMS: `SC L417` `"Aga, jutro możesz pogadać? Przepraszam, że znowu` ; `SC L853` `Wiadomość od Michała, godzina 09:47:` ; ekran: `SC L1188` `Miga ekran: "ARES IV -- SIGNAL INTERRUPTED."`. Kling 4.0 moze sam dodac napisy, jesli sie tego nie zabroni (`R2K L26` `subtitles`); czytelnosc tekstu w obrazie Kling 4.0: BRAK DANYCH w badaniach (AN3 L-10). Napis "ZERO" w Scenie 1 (P2 T9, P-7) nie ma go w scenariuszu i ma wlasne warianty: RD-P25 (ta pozycja dotyczy napisow T, P1-P4, paskow, SMS-ow i ekranow). Powiazana pozycja AN3 R-67 (format wstawek medialnych): `U03 L88` `16:9 → kadr telewizyjny z paskiem` vs `N08 L48` `16:9 z paskiem dolnym`, decyzja [PRODUKT] "klip + grafika w montazu" rozstrzyga sie razem z ta pozycja, bo dotyczy podzialu na to, co jest w klipie, a co w montazu. |
| Wariant A | A (PROPOZYCJA). Wszystkie napisy i teksty w montazu (po polsku), klip bez tekstu ("no subtitles, no on-screen text"). Plusy: (1) pelna kontrola kroju i polskich znakow; (2) zgodne z zasada UAF (brak tekstu w wideo). Minusy: (1) wiecej pracy w montazu (PK-D01); (2) teksty w scenografii (krzywa "Adam", tablica) wymagaja osobnego ujecia. |
| Wariant B | B (PROPOZYCJA). Teksty w scenografii generowane w kadrze (np. krzywa "Adam", wydruki), reszta (napisy T i P, paski, SMS-y) w montazu. Plusy: (1) zachowuje naturalny wyglad rekwizytow; (2) mniej nakladek w montazu. Minusy: (1) czytelnosc tekstu w obrazie BRAK DANYCH, wymaga testu; (2) ryzyko znieksztalconych liter (P2 sek. 7 poz. 15). |
| Wariant C | C (PROPOZYCJA). Wszystko w obrazie (model generuje napisy i paski). Plusy: (1) brak pracy w montazu; (2) jeden etap. Minusy: (1) model moze dodac niechciane napisy i znieksztalcic polskie znaki (BRAK DANYCH); (2) sprzeczne z zasada "no on-screen text" (UAF, P2 Z8). |
| Wplyw na pakiet i klipy | PK-A02 przewodnik wizualny (typografia), PK-A06 (lista tekstow), PK-D01, PK-A08 (zdanie w prompcie); klipy: wstawki, sc. 3, 8, P1-P4, 14; Scena 1: insert ekranu telefonu (P2 sek. 7 poz. 15); napis "ZERO" osobno w RD-P25 |
| Blokuje / zalezy od | zalezy od: RD-K12, RD-K15; blokuje: RD-K09, RD-K13, RD-P25; powiazana z: RD-K29 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 17 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P09 — Jaka tolerancje czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL i EN przyjmujemy do osi?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q18, L-09, R-18; P2 P-10, sek. 4.0 i sek. 6 |
| Pytanie | Jaka tolerancje czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL i EN przyjmujemy do osi? |
| Kontekst (cytaty) | tolerancja w PROD-002: `P2 L934` `+/- 2 klatki` (P-10: `P2 L1008` `+/- 2 klatki`); tempo: `P2 L138` `Tempo mowy: 2,8`; rozpiska: `ARS L5` `Tempo dialogu: ~2,5–3 słowa/sekundę (polski, naturalny)`. Zastrzezenie: precyzja do milisekundy to plan i kryterium kontroli, nie gwarancja modelu (PROD-002 zastrzezenie nadrzedne; API nie ma parametru czasu zdarzenia i nie ma `seed`: `R3K L56` `nie zawieraja`). fps Kling 4.0: BRAK DANYCH (RD-P14). |
| Wariant A | A (PROPOZYCJA). +/- 2 klatki (+/- 83 ms przy 24 fps) dla startu kwestii, tempo 2,8 sl/s. Plusy: (1) zgodne z PROD-002 sek. 6; (2) wymagajace kryterium kontrolne. Minusy: (1) przy braku `seed` i parametru czasu wiecej powtorek klipu (R3K L56; koszt); (2) 24 fps to ZALOZENIE (BRAK DANYCH). |
| Wariant B | B (PROPOZYCJA). +/- 6 klatek (+/- 250 ms). Plusy: (1) mniej odrzuconych klipow; (2) wystarcza do montazu z napisami. Minusy: (1) widoczny rozjazd w scenach z szybkim dialogiem (ocena PROPOZYCJA); (2) luzniejsze od zapisu ECHO-036 ("co do milisekundy") ze wzgledu na brak gwarancji. |
| Wariant C | C (PROPOZYCJA). Inna wartosc lub tempo podane przez wlasciciela (po tescie zerowym K05). Plusy: (1) oparte na pomiarze; (2) moze rozroznic dialog (ciasna) i ambient (luzna) tolerancje. Minusy: (1) wymaga testu zerowego przed zatwierdzeniem (RD-P20); (2) opoznia kryteria PK-C02. |
| Wplyw na pakiet i klipy | PK-C02 kontrola jakosci (kryteria), PK-B03, PK-B04, PK-A08; klipy: wszystkie; Scena 1: sek. 6 PROD-002 |
| Blokuje / zalezy od | zalezy od: RD-P20, RD-P14; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 44 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P10 — Wariant i rozdzielczosc: Kling 4.0 (do 30 s, first i last frame, glosy) czy Kling 4.0 Flash (do 20 s, 720p), ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q19, R-29, R-33, L-04, L-15; P2 sek. 7 poz. 5; ECHO-027, ECHO-037 |
| Pytanie | Wariant i rozdzielczosc: Kling 4.0 (do 30 s, first i last frame, glosy) czy Kling 4.0 Flash (do 20 s, 720p), 1080p czy inna, i jaki budzet prob? |
| Kontekst (cytaty) | Kling 4.0: 3-30 s, `720p`/`1080p`/`4k` (`R3K L54` `3-30 s (liczby calkowite`, `R3K L53` `dynamic_range`); Flash: 3-20 s, 720p, tylko first_frame (`R3K L49` `Only first-frame-to-video`); brak parametru `seed` (`R3K L56` `nie zawieraja`). Koszt 4.0 przy 1080p: `R1K L40` `$13.846/min` (cena jednostki z pakietu, NIEPOTWIERDZONE); koszt Sceny 1 i prob: P2 sek. 7 poz. 5. Wybor nalezy do wlasciciela (ECHO-027); ECHO-037 wskazuje Kling 4.0 dla plikow sceny. Wartosci cen to dane badania, nie rekomendacja. |
| Wariant A | A (PROPOZYCJA). Kling 4.0, 1080p. Plusy: (1) pelny zestaw trybow (first_frame i last_frame, glosy, Elements) wg R3K; (2) rozdzielczosc Full HD (cel produkcyjny). Minusy: (1) wyzszy koszt za sekunde niz wariant Flash (R1K, NIEPOTWIERDZONE); (2) brak `seed` powieksza liczbe prob (R3K L56). |
| Wariant B | B (PROPOZYCJA). Kling 4.0: 720p do prob ustawienia i testow, 1080p do klipow finalnych. Plusy: (1) tanie proby, pelny zestaw trybow; (2) ten sam model w probach i finale. Minusy: (1) dwie rozdzielczosci to wiecej plikow i wiecej dyscypliny (PK-C01); (2) roznice jakosci miedzy 720p i 1080p w ocenie klipu: BRAK DANYCH. |
| Wariant C | C (PROPOZYCJA). Kling 4.0 Flash, 720p. Plusy: (1) nizszy koszt za sekunde niz 4.0 przy 1080p (R1K, NIEPOTWIERDZONE; dane, nie ocena); (2) zgodne z probami szybkimi. Minusy: (1) tylko first_frame, bez glosow elementu i bez klonowania glosu (R2K L27); (2) klip do 20 s, 720p, brak 1080p. |
| Wplyw na pakiet i klipy | PK-C03 budzet i koszty, PK-A08, PK-B05, PK-C01; klipy: wszystkie; Scena 1: PROD-002 sek. 1 i sek. 7 poz. 5 |
| Blokuje / zalezy od | zalezy od: RD-P20; blokuje: budzet PK-C03 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 45 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P11 — Czy przed pelnym wsadem robimy test scen ryzykownych dla filtrow tresci (wysypka, martwi marynarze, ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 Q20, L-17; ECHO-023; PL sek. 4C i sek. 8 (ryzyko filtrow) |
| Pytanie | Czy przed pelnym wsadem robimy test scen ryzykownych dla filtrow tresci (wysypka, martwi marynarze, laboratorium z fiolka, marki)? |
| Kontekst (cytaty) | sceny: `SC L318` `mężczyzna, około 45 lat` oraz `SC L319` `wysypka` (sc. 4), `SC L1242` `Na pokładzie, pod nadbudówką, leżą postacie. Mężczyźni. Nieruchomi.` (martwi mezczyzni, sc. 15), `SC L266` `fiolka z bezbarwnym płynem` (sc. 3). Badania RESEARCH-001..008 tego nie opisuja; wiadomo tylko, ze API ma kod bledu polityki bezpieczenstwa tresci (`R3K L39` `polityka bezpieczenstwa tresci`). Temat ECHO-023 (`DEC L29` `Temat warunkow komercyjnych i filtrow tresci`) nie zostal wykonany. |
| Wariant A | A (PROPOZYCJA). Test sciezki ryzykownych scen przed pelnym wsadem. Plusy: (1) wczesne wykrycie blokad, zanim powstanie reszta; (2) wynik wchodzi do PK-E02. Minusy: (1) koszt kilku prob niezwiazanych z gotowymi klipami; (2) wynik moze zmienic sc. 15 i sc. 4 (kanon: RD-K14). |
| Wariant B | B (PROPOZYCJA). Test dopiero przy generowaniu danej sceny. Plusy: (1) brak oddzielnego kosztu testu; (2) proste planowanie. Minusy: (1) blokada w srodku produkcji wymusza przerobienie planu klipow; (2) ryzyko odkrycia problemu po wykonaniu innych prac zaleznych od sceny. |
| Wariant C | C (PROPOZYCJA). Bez testu, ryzyko zablokowanych klipow przyjete. Plusy: (1) najszybszy start; (2) zero kosztu testu. Minusy: (1) ryzyko przerobek (PL sek. 8); (2) brak podstawy do planu klipow dla sc. 15 (PK-A09). |
| Wplyw na pakiet i klipy | PK-C04 prawa i licencje, PK-E02 plan testow, PK-A09 (sc. 15), PK-A08; klipy: sc. 3, 4, 15, wstawki z markami |
| Blokuje / zalezy od | zalezy od: ECHO-023 (RESEARCH-004); blokuje: RD-K14, czesc PK-A09 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 26 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P12 — Jaka droga uruchomienia Klinga: MCP z konta aplikacji, API Open Platform, czy MCP do testu zerowego i API do ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-11; ECHO-037 pkt 4; R3K sek. 6.1, 8a, 8b |
| Pytanie | Jaka droga uruchomienia Klinga: MCP z konta aplikacji, API Open Platform, czy MCP do testu zerowego i API do serii? |
| Kontekst (cytaty) | ECHO-037 pkt 4: `DEC L43` `droga uruchomienia Klinga (MCP z konta aplikacji albo API z kluczem) pozostaje wyborem wlasciciela`. PROD-002 opisuje obie: `P2 L49` `Linki wynikow w MCP wygasaja po 24 h` ; `P2 L56` `przechowywany 30 dni`. MCP rozlicza sie kredytami aplikacji, API pakietami Units (R3K sek. 4, uwaga pod tabela); plik nie rekomenduje zadnej drogi (ECHO-027). |
| Wariant A | A (PROPOZYCJA). MCP z konta aplikacji (kredyty aplikacji, linki 24 h). Plusy: (1) bez oddzielnego klucza API (logowanie OAuth, P2 sek. 0); (2) narzedzia tylko dla Claude Code (who_am_i, element_create). Minusy: (1) linki wynikow wygasaja po 24 h (pobierac od razu); (2) przelicznik kredytow dla 4.0: BRAK DANYCH (P2 sek. 1). |
| Wariant B | B (PROPOZYCJA). API Open Platform (pakiet Units, klucz, linki 30 dni, webhook). Plusy: (1) dluzsze przechowanie wyniku i callback (R3K sek. 2); (2) znane koszty w Units (R1K). Minusy: (1) wymaga zakupu pakietu lub doladowania salda i klucza (zakres: konto i sekrety poza rejestrem); (2) brak oficjalnego SDK (R3K sek. 5), wywolania curl lub skryptem. |
| Wariant C | C (PROPOZYCJA). MCP do testu zerowego, API do serii. Plusy: (1) tani start bez zakupu pakietu; (2) migracja na API po wiedzy o fps i tempie (RD-P14). Minusy: (1) dwie sciezki do utrzymania (PK-C01); (2) kredyty aplikacji i Units to dwa rozne rozliczenia (R3K sek. 4). |
| Wplyw na pakiet i klipy | PK-A08 przewodnik promptow (opakowanie wywolania), PK-C01 tracker, PK-C03 budzet, PK-E02; klipy: wszystkie (tresc promptu taka sama; zmienia sie opakowanie) |
| Blokuje / zalezy od | zalezy od: RD-P20; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 46 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 47 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P14 — Co z liczba klatek na sekunde (fps) Klinga 4.0, ktorej zatwierdzone badania nie podaja: przyjac zmierzona, ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-9, sek. 1 i sek. 6 krok 2; AN3 L-04, L-09 |
| Pytanie | Co z liczba klatek na sekunde (fps) Klinga 4.0, ktorej zatwierdzone badania nie podaja: przyjac zmierzona, wymusic 24 fps czy zostawic zalozenie? |
| Kontekst (cytaty) | PROD-002: `P2 L81` `ZALOZENIE: 24 fps` (zadne z badan R001, R002, R003, R005, R008 nie podaje liczby klatek na sekunde dla Kling 4.0); wyszukiwanie "fps" w badaniach Klinga (RESEARCH-001, -002, -003, -008, -005) nie zwraca liczby dla Kling 4.0. Bez fps os w ms nie ma przeliczenia na klatki (AN3 L-04). |
| Wariant A | A (PROPOZYCJA). Przyjac fps zmierzony w tescie zerowym i przeliczyc klatki (ms bez zmian). Plusy: (1) oparte na pomiarze pierwszego pliku (ffprobe, P2 sek. 6 krok 2); (2) ms pozostaja wartoscia nadrzedna. Minusy: (1) wymaga wykonania testu zerowego (koszt, RD-P20); (2) klatki w osi czasu do przeliczenia po tescie. |
| Wariant B | B (PROPOZYCJA). Wymusic 24 fps w montazu (konwersja klatek). Plusy: (1) jedna siatka klatek (125 ms = 3 klatki) dla calego odcinka; (2) stala os czasu, niezalezna od modelu. Minusy: (1) konwersja moze wprowadzic artefakty ruchu (ocena PROPOZYCJA, BRAK DANYCH); (2) 24 fps pozostaje zalozeniem do czasu pomiaru. |
| Wariant C | C (PROPOZYCJA). Zostawic 24 fps jako zalozenie do konca serii, sprawdzac tylko ms. Plusy: (1) zero pracy konwersji; (2) prosta dokumentacja. Minusy: (1) ryzyko przesuniec klatek, gdy model da inny fps; (2) kryterium w klatkach (RD-P09) moze byc bledne. |
| Wplyw na pakiet i klipy | PK-B04 sygnaly (klatki), PK-B05 ciaglosc (klatki first_frame i last_frame), PK-C02, PK-D01 (ustawienie projektu montazowego); klipy: wszystkie (kolumny klatek w osi czasu); Scena 1: sek. 4 PROD-002 |
| Blokuje / zalezy od | zalezy od: RD-P20; blokuje: RD-P09 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 27 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P15 — Skad biora sie referencje twarzy (Elements), plansze tla i probki glosow, skoro w repozytorium nie ma zadnych ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 sek. 3 i sek. 7 poz. 1, 2, 3; AN3 L-01, L-14; PL D2 (czesc) |
| Pytanie | Skad biora sie referencje twarzy (Elements), plansze tla i probki glosow, skoro w repozytorium nie ma zadnych obrazow ani nagran? |
| Kontekst (cytaty) | `P2 L110` `w repozytorium nie ma zadnych obrazow`; jedyne istniejace referencje to postacie Michal i Karolina w panelu Flow, poza repozytorium (AN3 L-01). Kling 4.0: Elements (`R3K L50` `image_refer`), profil glosu z probki 5-30 s (`R2K L27` `maks. 3 glosy`); wplyw polskiej probki glosu na mowe: BRAK DANYCH (`R8 L162` `BRAK DANYCH`). Realistyczne twarze i prawa do glosu: temat ECHO-023 (nie wykonany). |
| Wariant A | A (PROPOZYCJA). Referencje twarzy z klatek istniejacych poza repozytorium (CLIP 0 z Flow), probki glosu nagrane przez aktorow lub wlasciciela. Plusy: (1) postacie Michal i Karolina juz zapisane w Flow; (2) glos naturalny i prawnie czysty przy zgodach (PK-C04). Minusy: (1) klatki nie maja okularow dinozaura (RD-K17) i maja wlosy wg Flow (RD-K16); (2) wymagaja wydobycia plikow z narzedzia Flow (poza repozytorium). |
| Wariant B | B (PROPOZYCJA). Referencje wygenerowane od nowa innym generatorem obrazu, glosy syntetyczne. Plusy: (1) pelna zgodnosc z decyzjami RD-K16, RD-K17, RD-K20; (2) brak osob trzecich. Minusy: (1) warunki komercyjne i filtry realistycznych twarzy BRAK DANYCH (ECHO-023); (2) spojnosc dwoch twarzy z roznych zrodel nie jest opisana w badaniach. |
| Wariant C | C (PROPOZYCJA). Zdjecia i glosy realnych osob (aktorzy, modele) za zgoda. Plusy: (1) wieksza kontrola nad wygladem i glosem; (2) referencje wielokatne (przod, 3/4, sylwetka; P2 sek. 3). Minusy: (1) prawa i zgody (PK-C04), koszt; (2) ograniczenie prawdziwych twarzy u niektorych dostawcow: BRAK DANYCH dla Klinga w badaniach. |
| Wplyw na pakiet i klipy | PK-A03 biblia postaci (kolumna "zrodlo referencji"), PK-A04 arkusze glosow, PK-B06 paczka referencji, PK-C04; klipy: wszystkie z postaciami; Scena 1: EL_MICHAL, EL_KAROLINA, VOICE_*, REF_TLO_* (P2 sek. 3) |
| Blokuje / zalezy od | zalezy od: RD-K16, RD-K17, RD-K20, ECHO-023 (RESEARCH-004); blokuje: RD-P16, RD-P17, PK-B06 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 21 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P16 — Jak zapewnic ciaglosc klatek przy Elements: Omni 4.0 z first_frame (jesli test potwierdzi), I2V 4.0 z ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-3, sek. 3 (Kxx_last_frame.png), R5 tab. 3b; AN3 R-32 |
| Pytanie | Jak zapewnic ciaglosc klatek przy Elements: Omni 4.0 z first_frame (jesli test potwierdzi), I2V 4.0 z first_frame bez Elements, czy Omni z Elements i obrazem referencyjnym ostatniej klatki? |
| Kontekst (cytaty) | `P2 L76` `use the Omni reference-to-video API` (I2V 4.0 nie przyjmuje Elements); `P2 L77` `BRAK DANYCH` (first_frame w Omni 4.0); przedluzania 4.0 w API brak (`R3K L51` `Video Extension (Coming Soon)`); first_frame i last_frame w I2V 4.0 (`R3K L49` `last_frame`). |
| Wariant A | A (PROPOZYCJA). Omni 4.0 z Elements i first_frame, jesli test potwierdzi obsluge (nazwy argumentow przez who_am_i, P2 sek. 0). Plusy: (1) postac z Elements i klatka startowa naraz; (2) pelniejsza ciaglosc, jesli dostepne. Minusy: (1) first_frame w Omni 4.0: BRAK DANYCH (P2 sek. 1); (2) wymaga testu zerowego K04 (P2 sek. 7 poz. 4). |
| Wariant B | B (PROPOZYCJA). I2V 4.0 z first_frame (i last_frame), bez Elements. Plusy: (1) oficjalnie opisane first_frame i last_frame (R3K L49); (2) proste zlaczenia klip do klipu. Minusy: (1) spojnosc postaci tylko z klatki, glos bez profilu (P2 P-3); (2) brak Elements dla twarzy w kolejnych ujeciach. |
| Wariant C | C (PROPOZYCJA). Omni z Elements i refer_image ostatniej klatki zamiast first_frame. Plusy: (1) zachowuje Elements i glos elementu; (2) nie wymaga first_frame w Omni. Minusy: (1) refer_image to referencja stylu, nie gwarancja kontynuacji klatki (ocena PROPOZYCJA, BRAK DANYCH); (2) slabsza ciaglosc ruchu niz first_frame. |
| Wplyw na pakiet i klipy | PK-B05 arkusz ciaglosci Sceny 1 (para klatek K02-K04, K05-K06), PK-A08, PK-B06; klipy: K04 i K06 (Scena 1), pozostale sceny |
| Blokuje / zalezy od | zalezy od: RD-P20, RD-P15; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 48 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P17 — Jak realizujemy glos Marty w Scenie 1 (kwestie L08 i L10 przez telefon): profil glosu w klipie, cisza w ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-4, sek. 3 (VOICE_MARTA); AN3 R-36 |
| Pytanie | Jak realizujemy glos Marty w Scenie 1 (kwestie L08 i L10 przez telefon): profil glosu w klipie, cisza w klipie i glos w montazu, czy glos bez profilu? |
| Kontekst (cytaty) | `SC L101` `MARTA (przez telefon, słychać, że jest w pośpiechu)` + `SC L102` `Karolina, czy wzięłaś klucze od piwnicy, bo --` ; `SC L107` `MARTA` + `SC L108` `Tak, tak, dobrze, to do wieczora.`. W materialach Flow kwestie Marty byly tylko "cichym glosem" bez tekstu (AN3 R-36); PROD-002 wpisuje pelny tekst z SC (P2 T6). Marta wraca w Scenie 2 (ten sam glos). Profil glosu: probka 5-30 s (`R2K L27` `maks. 3 glosy`). |
| Wariant A | A (PROPOZYCJA). Glos z telefonu generowany w klipie z profilem voice (ten sam profil w Scenie 2). Plusy: (1) jedna barwa glosu Marty w calym odcinku; (2) kwestie zgodne z SC w osi czasu. Minusy: (1) wymaga probki glosu Marty (RD-P15); (2) profile glosu w klipie: maks. 3 na zadanie (R2K L27), a K05 ma tez glosy Karoliny i Michala. |
| Wariant B | B (PROPOZYCJA). Cisza w oknach L08 i L10 w klipie, glos Marty wstawiony w montazu. Plusy: (1) tylko dwa glosy w klipie K05; (2) pelna kontrola czasu w montazu. Minusy: (1) dodatkowa praca montazowa (PK-D01); (2) Karolina musi "sluchac" ciszy (ruch ust i reakcja bez dzwieku). |
| Wariant C | C (PROPOZYCJA). Glos generowany bez profilu, podmieniany w montazu. Plusy: (1) brak koniecznosci probki; (2) klip ma "glos telefonu" jako punkt odniesienia. Minusy: (1) glos moze byc inny w kazdym klipie (P2 sek. 7 poz. 2); (2) podmiana wymaga dopasowania szumu telefonu. |
| Wplyw na pakiet i klipy | PK-A04 arkusze glosow (Marta), PK-B03 dialogi (L08, L10), PK-B04 sygnaly (glos z telefonu), PK-D02; klipy: K05 (Scena 1), sc. 2, 5, 6 (Marta) |
| Blokuje / zalezy od | zalezy od: RD-P15, RD-P04; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 49 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P18 — Jak dlugi ma byc insert swetra w Scenie 1: 3 s (jak wygenerowany), 2 s (przyciety) czy usuniety?

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-6, T3; U05 (insert swetra: 2 s); AN3 R-13 |
| Pytanie | Jak dlugi ma byc insert swetra w Scenie 1: 3 s (jak wygenerowany), 2 s (przyciety) czy usuniety? |
| Kontekst (cytaty) | PROD-002 K03 = 3 s, bo klip Klinga 4.0 ma minimum 3 s (`R3K L54` `3-30 s (liczby calkowite`); wg U05: `U05 L24` `INSERT na nadruk gdy Karolina patrzy z uśmiechem. 2 sekundy`. Sweter: `SC L73` `On ma sweter -- jasnożółty, z nadrukiem dinozaura w okularach.`. ROZBIEZNOSC ZRODEL: U05 L22 (2 s) vs ROZP (3 s, P2 T3). |
| Wariant A | A (PROPOZYCJA). 3 s jak wygenerowany klip K03. Plusy: (1) zgodne z minimum klipu 4.0 (3 s); (2) brak ciecia w montazu. Minusy: (1) dluzszy niz 2 s z U05; (2) 1 s wiecej w scenie (75 s bez zmian). |
| Wariant B | B (PROPOZYCJA). Przyciety do 2 s w montazu, reszta sceny przesuwa sie o -1000 ms (P2 P-6). Plusy: (1) zgodne z U05 L22; (2) krotszy rytm sceny. Minusy: (1) przyciecie wymaga przeliczenia osi czasu o -1000 ms; (2) zmarnowana sekunda wygenerowanego klipu (koszt). |
| Wariant C | C (PROPOZYCJA). Insert usuniety. Plusy: (1) krotsza scena, mniej klipow; (2) brak ryzyka dryfu nadruku (R-09). Minusy: (1) traci "kotwice" swetra (U05: sweter to Michal) wymagana dla sc. 10 i 14; (2) zmienia rozpiske i U05 (rzad 4). |
| Wplyw na pakiet i klipy | PK-B01 karta Sceny 1, PK-B05 (insert), PK-A06 (sweter), PROD-002 (os czasu K03 i dalsze klipy o -1000 ms przy wariancie B); klipy: K03 |
| Blokuje / zalezy od | zalezy od: RD-K17; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 50 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 51 (poziom zaleznosci 6; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P20 — Czy przed pelnym wsadem robimy test zerowy (jeden klip) i czy test obejmuje tylko Kling 4.0, czy tez Gemini ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | PL D2 (czesc: zakres testu; narzedzie: RD-P27), D3 (czesc: test); P2 sek. 7 poz. 4 (test zerowy), P-2; ECHO-027, ECHO-034, ECHO-037 |
| Pytanie | Czy przed pelnym wsadem robimy test zerowy (jeden klip) i czy test obejmuje tylko Kling 4.0, czy tez Gemini Omni 1.2 Flash? |
| Kontekst (cytaty) | ECHO-037: `DEC L43` `Nie dla Seedance, tylko dla Kling mowilem.`; ECHO-034: rozwazamy wylacznie Omni 1.2 Flash i Kling 4.0 (`DEC L40` `na razie rozwazamy wylacznie Gemini Omni 1.2 Flash`); ECHO-027: wybor narzedzia u wlasciciela. PL zawiera starszy stan: `PL L118` `Flow (Veo 3.1 + Omni Flash) jako baza`. ROZBIEZNOSC ZRODEL: PL L118 (D2: Flow baza, Kling backup, 2026-11-27) vs DEC L43 (ECHO-037, 2026-11-28: plik Sceny 1 dla Klinga). Test zerowy odpowiada na BRAK DANYCH: fps, tempo mowy EN, first_frame w Omni 4.0, kilku mowcow w klipie, nazwy argumentow MCP (P2 sek. 7 poz. 4). Pytanie o to, ktore narzedzie jest narzedziem produkcyjnym (PL D2, PRZ pyt. 8): RD-P27. |
| Wariant A | A (PROPOZYCJA). Test zerowy tylko w Kling 4.0 (jeden klip, np. K05). Plusy: (1) odpowiada na BRAK DANYCH (fps, tempo, kilku mowcow); (2) najmniejszy koszt. Minusy: (1) nie porownuje z Gemini Omni 1.2 Flash (ECHO-034); (2) wynik dotyczy jednego klipu. |
| Wariant B | B (PROPOZYCJA). Test porownawczy Kling 4.0 i Gemini Omni 1.2 Flash na tym samym klipie (bez rankingu i rekomendacji, ECHO-027). Plusy: (1) wlasciciel widzi oba wyniki obok siebie; (2) zgodne z ECHO-034 (zawezenie do dwoch). Minusy: (1) dwa razy wiecej kosztow i pracy; (2) plik Sceny 1 jest przygotowany pod Kling (ECHO-037), nie pod Omni. |
| Wariant C | C (PROPOZYCJA). Bez testu, wsad pod Kling 4.0 od razu. Plusy: (1) najszybszy start; (2) zgodne z ECHO-037. Minusy: (1) os czasu pozostaje planem bez pomiaru (fps, tempo); (2) ryzyko przerobienia plikow po pierwszych klipach. |
| Wplyw na pakiet i klipy | PK-E02 wersje i plan testow (pilot, scena 1, odcinek), PK-C03 budzet (koszt testu), PK-A08, PK-C01 tracker; klipy: pierwszy klip testowy Sceny 1 (K05 lub K04) |
| Blokuje / zalezy od | zalezy od: wlasciciela (ECHO-027); blokuje: RD-P04, RD-P14, RD-P05, RD-P09, RD-P10, RD-P12, RD-P16; powiazana z: RD-P27, RD-P28 (bez wymogu kolejnosci) |
| Status | OTWARTA (kierunek: ECHO-037 dla plikow Sceny 1; wybor koncowy narzedzia u wlasciciela, ECHO-027) |
| Kolejnosc rozstrzygania | 6 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Blokuje / zalezy od | zalezy od: RD-K16; blokuje: brak; powiazana z: RD-K27 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 54 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P25 — Czy tytul "ZERO" pojawia sie w Scenie 1 (w montazu na K01 w 6000-8000 ms albo na poczatku K02), czy tylko w ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | P2 P-7 (sek. 8.2), P2 T9, os czasu E014-E019; AN3 R-41 ([PRODUKT]); PL D12 |
| Pytanie | Czy tytul "ZERO" pojawia sie w Scenie 1 (w montazu na K01 w 6000-8000 ms albo na poczatku K02), czy tylko w czolowce odcinka? |
| Kontekst (cytaty) | pytanie P-7 z PROD-002: `P2 L1005` `A) w montazu na K01, 6000-8000 ms`; `P2 L1005` `B) bez napisu w Scenie 1 (tytul tylko w czolowce 62 s)`; `P2 L1005` `C) na poczatku K02`. Plan PROD-002 zaklada wariant A: `P2 L170` `napis "ZERO" (BEAT, Clip00, VEO: tylko rzad 4, nie SCEN)` oraz `P2 L367` `Napis "ZERO" NIE jest w prompcie`. W SC sc. 1 nie ma tytulu (AN3 R-41, `AN3 L436` `SC sc. 1 nie ma tytułu`); w AN3 R-41 cztery czasy wejscia tytulu w materialach (6 s, 6-7 s, 7 s, 9-10 s) i `AN3 L437` `Tytuł w montażu, nie w klipie [PRODUKT].` (wskazanie raportu, nie decyzja wlasciciela). Plan wdrozeniowy: `PL L128` `tytuł w CapCut` (D12). Czolowka 62 s: `ADR L44` `czołówka (62 s)` (RD-P01). Ta pozycja dotyczy samego napisu "ZERO"; miejsce realizacji innych napisow (T, P1-P4, paski, SMS-y) to RD-P08. ROZBIEZNOSC ZRODEL: P2 L170 (napis w Scenie 1 tylko z rzedu 4) vs UAF L45 (zakaz wypalania tekstu w wideo), sek. 7, RZ-25. |
| Wariant A | A (PROPOZYCJA). Napis "ZERO" w montazu na K01 w 6000-8000 ms (wejscie fade in 6000-6500 ms, stoi 6500-7500 ms, wyjscie 7500-8000 ms wg osi PROD-002 E014-E019). Plusy: (1) zgodne z plikiem PROD-002 bez zmiany osi czasu; (2) zachowuje wyglad z materialow Flow (Clip00), gdzie tytul wchodzil w pierwszym klipie (AN3 R-41). Minusy: (1) w SC (rzad 1) sc. 1 nie ma tytulu: element spoza scenariusza, PROPOZYCJA REZYSERSKA; (2) nakladka na ujecie otwierajace scene (K01) wymaga zgody wlasciciela (G3). |
| Wariant B | B (PROPOZYCJA). Bez napisu w Scenie 1; tytul tylko w czolowce odcinka (62 s wg ADR). Plusy: (1) zgodne z SC (brak tytulu w sc. 1); (2) K01 i K02 bez nakladek, prostszy tor napis. Minusy: (1) zalezy od RD-P01 (czy czolowka w ogole jest w E01); (2) PROD-002 wymaga korekty toru napis (E006, E014, E016, E019, E020). |
| Wariant C | C (PROPOZYCJA). Napis "ZERO" na poczatku K02 (po zakonczeniu K01, czyli od 9000 ms osi sceny). Plusy: (1) K01 bez nakladki; (2) napis wchodzi po ujeciu otwierajacym, nie nakladajac sie na nie. Minusy: (1) K02 ma postac (Michal wg P2 T2), wiec napis pada na ujecie z postacia; (2) PROD-002 wymaga przesuniecia toru napis z K01 do K02. |
| Wplyw na pakiet i klipy | PK-B01 karta Sceny 1 (pole napis ZERO), PK-D01 plan montazu (tor napis), PK-A02 przewodnik wizualny (typografia tytulu), PK-D03 (czolowka i eksport); klipy: K01 i K02 Sceny 1 (tor napis w montazu; prompt klipu bez tekstu w kazdym wariancie) |
| Blokuje / zalezy od | zalezy od: RD-P01, RD-P08, RD-P02; blokuje: tor napis w PROD-002 i PK-D01 |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 55 (poziom zaleznosci 4; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Kolejnosc rozstrzygania | 56 (poziom zaleznosci 1; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P27 — Ktore narzedzie jest narzedziem produkcyjnym (glownym) dla E01: Kling 4.0, Gemini Omni 1.2 Flash, czy wybor ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | PL D2 (PL L118); PRZ pyt. 8 (PRZ L290); ECHO-007, ECHO-027, ECHO-034, ECHO-037; R5 tab. 1-3 |
| Pytanie | Ktore narzedzie jest narzedziem produkcyjnym (glownym) dla E01: Kling 4.0, Gemini Omni 1.2 Flash, czy wybor zapada dopiero po tescie zerowym? |
| Kontekst (cytaty) | PL sek. 5, D2 "Narzedzia": `PL L118` `Flow (Veo 3.1 + Omni Flash) jako baza, Kling jako backup do dialogów (test)`. Przeglad: `PRZ L290` `Kling: adoptować jako model główny (porownanie) czy backup (handoff)? Test potrzebny.` (PRZ pyt. 8). Decyzje wlasciciela: ECHO-007 `DEC L13` `decyzja D2 z planu (narzedzia) pozostaje otwarta do wyniku zestawienia i testu`; ECHO-027 `DEC L33` `decyzja o narzedziu (D2) zostaje wylacznie przy wlascicielu`; ECHO-034 `DEC L40` `na razie rozwazamy wylacznie Gemini Omni 1.2 Flash` (i Kling 4.0); ECHO-037 `DEC L43` `Nie dla Seedance, tylko dla Kling mowilem.` (pliki Sceny 1 powstaja dla Klinga). ROZBIEZNOSC ZRODEL: PL L118 (Flow baza, Kling backup, 2026-11-27) vs DEC L43 (ECHO-037, 2026-11-28), sek. 7, RZ-19. ECHO-037 wskazuje narzedzie PLIKOW Sceny 1 (kierunek), a nie koncowy wybor narzedzia produkcyjnego dla E01; wybor koncowy zostaje u wlasciciela (ECHO-027 pkt 3). RD-P20 pyta tylko o zakres testu zerowego; ta pozycja pyta o samo narzedzie. Dane badan do wlasnej oceny (bez rankingu, ECHO-027): Kling 4.0: klip `R5 L62` `30 s (3-30 s, domyslnie 10 s)`, przedluzanie 4.0 `R5 L62` `obecnie NIE`, koszt 1 min 1080p `R5 L62` `13.85` USD, profile glosu `R5 L94` `do 3 profili glosu`, jezyki mowy `R5 L94` `ZH, EN, JA, KO, ES, PT, DE, FR, HI` (polski: BRAK DANYCH oficjalnie). Gemini Omni 1.2 Flash: klip `R5 L60` `15 s (3-15 s co 1 s; 3-10 s przy pierwszej+ostatniej klatce)`, koszt 1 min 1080p `R5 L60` `6.26` USD (z upscalingu, nie natywna generacja), referencje `R5 L139` `do 6 obrazow (do 3 na postac, do 2 postaci)`, polski: `R5 L92` `English (EN) is fully supported, but other languages have not been evaluated`. |
| Wariant A | A (PROPOZYCJA). Kling 4.0 jest narzedziem produkcyjnym glownym dla calego E01; pliki pakietu i Sceny 1 zostaja pod Kling (kierunek ECHO-037); Gemini Omni 1.2 Flash tylko jako ewentualny backup lub test porownawczy (RD-P20). Plusy: (1) zgodne z kierunkiem ECHO-037 i z istniejacym plikiem Sceny 1 (K01-K08, PROD-002): os czasu i prompty bez przerabiania; (2) parametry Klinga 4.0 udokumentowane w badaniach: klip 3-30 s (R5 L62), do 3 profili glosu na zadanie (R5 L94), first i last frame oraz do 7 elementow (R5 L141). Minusy: (1) polski jako jezyk mowy: BRAK DANYCH oficjalnie (R5 L94), a jakosc polskiej mowy tylko NIEPOTWIERDZONE (G-M10); (2) przedluzania klipu 4.0 w API brak (R5 L62; G-M13), a filtry tresci dla scen E01 sa BRAK DANYCH (G-M22, RD-P11). |
| Wariant B | B (PROPOZYCJA). Gemini Omni 1.2 Flash jest narzedziem glownym, a Kling 4.0 backupem do dialogow (uklad PL D2 zawezony do dwoch systemow wg ECHO-034); pliki Sceny 1 i pakietu wymagaja wtedy przeliczenia pod Omni. Plusy: (1) wg badan klip 3-15 s z przedluzaniem do 30 s lacznie i do 6 obrazow referencyjnych (R5 L60, L139); (2) koszt 1 min 1080p wg R5 L60: 6.26 USD (z upscalingu, nie natywna generacja); dane badania, nie rekomendacja. Minusy: (1) plik Sceny 1 (K01-K08, os w ms) i prompty sa przygotowane pod Kling (ECHO-037), wiec wymagaja przerobienia; (2) polski: BRAK DANYCH, a dokumentacja podaje "English (EN) is fully supported, but other languages have not been evaluated" (R5 L92); wlasne nagranie audio jako wejscie: NIE dla zwyklego konta, a zrodla R002 i R003 sie rozchodza (R5 L92). |
| Wariant C | C (PROPOZYCJA). Bez narzedzia glownego do czasu testu zerowego (RD-P20): pliki Sceny 1 zostaja pod Kling (ECHO-037) jako robocze, a wybor narzedzia produkcyjnego wlasciciel zapisuje po obejrzeniu wynikow. Plusy: (1) wybor na zmierzonych wynikach tam, gdzie badania daja BRAK DANYCH (fps G-M15, polska mowa G-M8 i G-M10); (2) zgodne z ECHO-007 (D2 otwarta do testu) i ECHO-027 (wybor u wlasciciela). Minusy: (1) do czasu wyboru prompty i os czasu sa robocze, wiec ryzyko powtorzenia generacji i kosztu prob (PK-C03); (2) jeden klip testowy nie rozstrzyga o calym odcinku (dlugie klipy i dryf postaci: relacje NIEPOTWIERDZONE, G-M18). |
| Wplyw na pakiet i klipy | PK-A08 przewodnik promptow (szablon pod narzedzie produkcyjne), PK-C03 budzet i koszty (stawki wybranego narzedzia), PK-C04 prawa i licencje (warunki narzedzia), PK-C01 tracker, PK-E02 wersje i plan testow; klipy: wszystkie klipy odcinka, w tym K01-K08 Sceny 1 (pliki PROD-002 przygotowane pod Kling wg ECHO-037) |
| Blokuje / zalezy od | zalezy od: wlasciciela (ECHO-027); blokuje: brak; powiazana z: RD-P20 (bez wymogu kolejnosci) |
| Status | OTWARTA (kierunek: ECHO-037 dla plikow Sceny 1; wybor koncowy narzedzia produkcyjnego u wlasciciela, ECHO-027) |
| Kolejnosc rozstrzygania | 57 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

#### RD-P28 — Jak zatwierdzamy look serialu (paleta, swiatlo i korekcja barwna na osi T i w epokach): tabela proponowana w ...

| Pole | Wartosc |
|---|---|
| Typ | PRODUKT |
| Zrodla i odpowiedniki | AN3 L-03 (decyzja [TECH] z akceptacja wlasciciela jako look serialu [PRODUKT]); SC L13, L23-L24, L66, L262; N01 L12, L14, L24; U03 L88 |
| Pytanie | Jak zatwierdzamy look serialu (paleta, swiatlo i korekcja barwna na osi T i w epokach): tabela proponowana w pakiecie, referencje looku od wlasciciela, czy dopiero po tescie zerowym? |
| Kontekst (cytaty) | AN3 L-03: w materialach sa `AN3 L643` `trzy palety`; brakuje `AN3 L644` `wartości per segment (pora dnia, kierunek i temperatura światła, nasycenie, ziarno`; decyzja: `AN3 L645` `z akceptacją właściciela jako look serialu` ([PRODUKT]). SC (rzad 1) daje tylko kierunki: Tor A `SC L13` `Ciepłe barwy.`; Tor B `SC L23` `Barwa: pośrednia -- cieplejsza niż Oslo Very, chłodniejsza` (SC L24 dopelnia zdanie); Scena 1 `SC L66` `Barwy: złociste, nasycone.`; Oslo `SC L262` `Barwa spada natychmiast: fluorescencja, czerń, biel.`. Materialy rzedu 4: `N01 L12` `Ciepło barw opada o kilka stopni.` (sc. 7-11); `N01 L14` `kamera chłodna, stabilna, statyczna.` (sc. 12-14); `N01 L24` `Ciepła, złocista, nasycona.` (paleta terazniejszosci Warszawy); wstawki medialne: `U03 L88` `Jakość obrazu gorsza o jeden stopień niż główna narracja.`. Wartosci liczbowe (temperatura, nasycenie, ziarno) nie maja zrodla w SC i nie sa decyzja wlasciciela. Wplyw opisu palety i swiatla w prompcie Klinga na wynik: BRAK DANYCH w zatwierdzonych badaniach (wyszukanie hasel palet, grading, colour, kolorystyk, korekcj w kling.md RESEARCH-001, -002, -003, w zestawieniu zbiorczym R5 i w R8 nie zwrocilo trafien). Zgodnosc looku ze stanami mapy PSE: RD-K28 (AN3 R-50, R-51). |
| Wariant A | A (PROPOZYCJA). Wlasciciel akceptuje tabele looku proponowana w pakiecie (segment x T x pora x paleta x swiatlo x grade, z jednym zdaniem EN do promptu; wartosci liczbowe to PROPOZYCJA REZYSERSKA) jako look serialu przed pierwszym wsadem. Plusy: (1) jeden dokument sluzy promptom (zdanie EN per segment) i wspolnej korekcji barwnej w montazu (AN3 L-03); (2) opiera sie na trzech paletach z SC (cieple Tor A SC L13, posrednie Tor B SC L23, zimne Oslo SC L262). Minusy: (1) wartosci (temperatura, nasycenie, ziarno, stopien opadania ciepla) nie maja zrodla w SC i sa PROPOZYCJA REZYSERSKA do akceptacji; (2) wplyw opisu palety i swiatla w prompcie Klinga na wynik: BRAK DANYCH, wiec akceptacja przed testem moze wymagac poprawek. |
| Wariant B | B (PROPOZYCJA). Wlasciciel dostarcza referencje looku (zdjecia, kadry, opis), a tabela jest do nich dopasowana. Plusy: (1) look zgodny z wizja wlasciciela, a nie z domyslem pakietu; (2) referencje moga zasilic przewodnik wizualny (PK-A02) i paczke referencji (PK-B06). Minusy: (1) wymaga materialow, ktorych w repozytorium nie ma (P2 L110: brak obrazow; RD-P15); (2) opoznia tabele palet i prompty do czasu dostarczenia referencji. |
| Wariant C | C (PROPOZYCJA). Tabela looku jest robocza do testu zerowego (RD-P20); look zatwierdza wlasciciel po obejrzeniu pierwszych klipow. Plusy: (1) akceptacja na obrazie, a nie na opisie; (2) mniejsze ryzyko przerobienia calej tabeli po wygenerowaniu pierwszych klipow. Minusy: (1) pierwsze prompty powstaja na roboczym looku, wiec ewentualne powtorki generacji kosztuja (PK-C03); (2) zalezy od zgody na test zerowy (RD-P20). |
| Wplyw na pakiet i klipy | PK-A02 przewodnik wizualny (tabela palet i swiatla na osi T), PK-A08 przewodnik promptow (zdanie look w prompcie), PK-D03 muzyka, grade i eksport (wspolna korekcja barwna), PK-B01 karta Sceny 1 (paleta Sceny 1, SC L66); klipy: wszystkie klipy odcinka (zdanie look w kazdym prompcie), w tym K01-K08 Sceny 1 |
| Blokuje / zalezy od | zalezy od: brak (nie zalezy od innych pozycji rejestru); blokuje: brak; powiazana z: RD-P20, RD-K28 (bez wymogu kolejnosci) |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 58 (poziom zaleznosci 0; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

---

## 5. Granice modelu (Kling 4.0) uzyte w kartach

Kazde twierdzenie o mozliwosciach lub ograniczeniach Klinga w tym pliku pochodzi z zatwierdzonych badan (plik i sekcja albo linia) albo jest oznaczone BRAK DANYCH. Pewnosc: wg oznaczen w badaniach (R4/B = odczyt bezposredni dokumentacji dostawcy; rzad 4 = NIEPOTWIERDZONE). Pozycje nie sa porownaniem z innymi systemami i nie sa rekomendacja (ECHO-027).

| Nr | Granica lub parametr | Wartosc wg badan | Zrodlo (plik, linia) | Pewnosc / uwaga |
|---|---|---|---|---|
| G-M1 | Dlugosc klipu Kling 4.0 | 3-30 s, liczby calkowite, domyslnie 10 s | `R3K L54` `3-30 s (liczby calkowite` (R3K sek. 4) | wysoka (odczyt bezposredni) |
| G-M2 | Kling 4.0 Flash | 3-20 s, 720p, I2V tylko first_frame | `R3K L54` `4.0 Flash: 3-20 s` ; `R3K L49` `Only first-frame-to-video` | wysoka |
| G-M3 | Rozdzielczosc 4.0 | 720p, 1080p, 4k; dynamic_range sdr/hdr (hdr tylko 1080p/4k) | `R3K L53` `hdr tylko 1080p/4k` | wysoka |
| G-M4 | Proporcje | 4.0 T2V m.in. 16:9; Omni dodatkowo adaptive | `R3K L55` `21:9` (R3K sek. 4) | wysoka |
| G-M5 | Klatki kluczowe | I2V 4.0: first_frame, middle_frame, last_frame, do 10 obrazow; Flash tylko first_frame | `R3K L49` `up to 10 images per request` | wysoka; first_frame w Omni 4.0: BRAK DANYCH (P2 L77) |
| G-M6 | Elements (spojnosc postaci) | Element Management 4.0: image_refer i video_refer, element_voice_id; uzycie w Omni | `R3K L50` `element_voice_id` | wysoka; ile zdjec na Element: BRAK DANYCH (P2 sek. 3) |
| G-M7 | Profil glosu | do 3 glosow na zadanie, probka 5-30 s; Flash bez klonowania glosu | `R2K L27` `maks. 3 glosy` ; `R2K L27` `probka 5-30 s` | wysoka; wplyw polskiej probki na mowe: BRAK DANYCH (`R8 L162` `BRAK DANYCH`) |
| G-M8 | Jezyki mowy | 9 jezykow (ZH, EN, JA, KO, ES, PT, DE, FR, HI) i "other languages" bez nazw | `R2K L21` `portugalski, niemiecki, francuski, hindi` | polski: BRAK DANYCH oficjalnie (`R2K L22` `BRAK DANYCH`); norweski spoza listy |
| G-M9 | Jezyk dialogu w klipie | dialog zapisany w cudzyslowie w jezyku, w ktorym ma paść | `R8 L140` `write the dialogue in that language directly inside quotation marks` | rzad 1 (dokumentacja dostawcy) |
| G-M10 | Polski w praktyce (4.0) | test jednego autora: 3 z 3 polskich kwestii bez bledu, klipy 720p, recznie na kling.ai | `R8 L142` `3 z 3 polskich kwesti` | NIEPOTWIERDZONE (rzad 4); akcent i naturalnosc: BRAK DANYCH |
| G-M11 | Mowcy w klipie | przyklad producenta z kilkoma mowcami, jedna osoba naraz; limit liczbowy nieznany | `R2K L25` `One speaker at a time` | limit: BRAK DANYCH |
| G-M12 | Muzyka | calego audio nie da sie wylaczyc; muzyke wylacza sie zdaniem w prompcie | `R2K L26` `no background music` ; relacje o muzyce mimo zakazu: `R8 L97` `mimo prosby o jej brak` | prompt: rzad 1; relacje: NIEPOTWIERDZONE |
| G-M13 | Przedluzanie klipu 4.0 | brak w API ("Coming Soon"), brak narzedzia extend w MCP | `R3K L51` `Video Extension (Coming Soon)` | wysoka |
| G-M14 | Seed | parametru brak; powtorzenie klipu nie odtworzy wyniku | `R3K L56` `nie zawieraja` | srednia (dowod z braku) |
| G-M15 | Klatki na sekunde (fps) | BRAK DANYCH w badaniach RESEARCH-001, -002, -003, -005, -008; 24 fps to ZALOZENIE PROD-002 | `P2 L81` `ZALOZENIE: 24 fps` | sprawdzenie: pomiar pierwszego pliku (P2 sek. 6 krok 2), RD-P14 |
| G-M16 | Limit dlugosci pola promptu | BRAK DANYCH w zatwierdzonych badaniach (wyszukanie hasel o limicie promptu w docs/research nie zwrocilo trafien) | brak wpisu | sprawdzic w aplikacji lub w opisie endpointu przed dlugimi promptami (ECHO-038 pkt 3) |
| G-M17 | Precyzja czasu zdarzen | zadnego parametru czasu zdarzenia (kwestia, dzwiek) w API; synchronizacja AV to deklaracja dostawcy | `P2 L6` `plan i kryterium kontroli, a nie gwarancja generatora` | os w ms = plan i kryterium kontroli; precyzje daje montaz i weryfikacja (P2 sek. 6) |
| G-M18 | Dlugie klipy, dryf, ciecia | relacje o brakujacych akcjach, niechcianych cieciach, dryfie postaci i problemach z audio w dlugich klipach | `R8 L100` `a completed 30-second` | NIEPOTWIERDZONE (rzad 4) |
| G-M19 | Ruch kamery | deklaracja dostawcy o poprawie "complex camera movements" | `R8 L47` `complex camera movements` | deklaracja dostawcy (rzad 1); skutecznosc opisu ruchu w prompcie: BRAK DANYCH (plan PROD-002, niezweryfikowany testem) |
| G-M20 | Linki wynikow | MCP: wygasaja po 24 h; API: wynik przechowywany 30 dni | `P2 L49` `Linki wynikow w MCP wygasaja po 24 h` ; `P2 L56` `przechowywany 30 dni` | R3K sek. 2 (odczyt bezposredni); wybor drogi: RD-P12 |
| G-M21 | Koszt 1 min przy 1080p, Kling 4.0 | 13.85 USD (1.5 Units x 0.153846 USD z pakietu x 60 s); katalogowo 0.235 USD/s | `R1K L40` `$13.846/min` | cena pakietu NIEPOTWIERDZONE (R1K); dane badania, nie rekomendacja |
| G-M22 | Filtry tresci i realistyczne twarze | zadne badanie RESEARCH-001..008 nie opisuje filtrow dla scen z tego odcinka; API ma kod bledu polityki tresci | `R3K L39` `polityka bezpieczenstwa tresci` | BRAK DANYCH; temat ECHO-023 nie wykonany (RD-P11) |

---

## 6. Kadry bez postaci i przejscia (ECHO-041)

### 6.1 Podstawa i zasada

ECHO-041 (`DEC L47` `kadry bez postaci`): pakiet ma zachowac kadry bez postaci i rozne przejscia, ktore nadaja filmowi realny wyglad; kadry uzupelniajace spoza scenariusza sa PROPOZYCJA REZYSERSKA i nie zmieniaja kanonu (G2, G3). Ta sekcja ma dwie funkcje: (a) zebrac decyzje wymagane do kadrow uzupelniajacych (RD-P21, RD-P22, RD-P23: czy dopuszczamy kadry spoza scenariusza, w jakiej ilosci, kto je zatwierdza) jako pytania ABC; (b) wskazac, ktore kadry bez postaci i przejscia sa JUZ w scenariuszu i od ktorych decyzji z rejestru zaleza. Kadr bez postaci = bez postaci fabularnych z obsady; statysci i tlo (przechodnie, tlum bez twarzy) moga byc w kadrze (wg SC L68-L70, U03 L8).

Wzorce wykonania w Klingu uzyte w tabelach (podstawa: sek. 5):

| Wzorzec | Opis | Podstawa |
|---|---|---|
| W-A | text_to_video: kadr bez Elements postaci (Elements to mechanizm postaci w Omni); dlugosc 3-30 s calkowita; ruch kamery opisany w prompcie; dzwiek: ambient z promptu i zdanie "no background music" | G-M1, G-M6, G-M12, G-M19; R3K L48 |
| W-B | image_to_video 4.0 z first_frame (opcjonalnie last_frame): kadr budowany z istniejacej klatki (np. ostatnia klatka poprzedniego klipu albo plansza lokacji); I2V nie przyjmuje Elements, wiec bez postaci | G-M5; `P2 L76` `use the Omni reference-to-video API` |
| W-C | tekst, grafika ekranu, mapa, pasek: realizacja w montazu (nie w klipie) albo osobny test czytelnosci tekstu w obrazie | G-M22 (brak danych), RD-P08 |
| W-M | przejscie (CUT, DISSOLVE, czern, most dzwiekowy): operacja montazowa, nie generowana przez model; ciaglosc klatek miedzy klipami przez last_frame i first_frame tam, gdzie kadr ma "przejsc" w nastepny | G-M5, G-M13 (brak przedluzania 4.0) |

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
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 15 (poziom zaleznosci 2; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Wplyw na pakiet i klipy | PK-A09 (rytm uzycia), PK-B07, PK-C03 budzet (liczba sekund i klipow), PK-D01; klipy: kadry bez postaci (koszt wg ceny za sekunde, R1K, NIEPOTWIERDZONE) |
| Blokuje / zalezy od | zalezy od: RD-P01, RD-P21; blokuje: brak |
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 52 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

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
| Status | OTWARTA |
| Kolejnosc rozstrzygania | 53 (poziom zaleznosci 3; PROPOZYCJA kolejnosci wynikajaca z pola zalezy od, nie decyzja) |

### 6.3 Kadry bez postaci

Legenda typow (z ECHO-041): establishing (otwierajacy i ustanawiajacy miejsce), detal/insert (rekwizyt), przejsciowy (ulica, drzwi, okno, ekran), pusty kadr po wyjsciu postaci, atmosfera (miasto, pogoda, tlum bez twarzy), przebitka (cutaway). Kolumna "zrodlo" rozroznia: SC (jest w scenariuszu), U03/U05/U06 (dokumenty produkcyjne rzedu 4), PROPOZYCJA REZYSERSKA (spoza SC).

| ID | Typ | Zrodlo (cytat, miejsce) | Opis do promptu (EN, PROPOZYCJA) | Rola narracyjna | Miejsce uzycia | Wykonanie w Klingu | Decyzje zalezne |
|---|---|---|---|---|---|---|---|
| KB-01 | establishing | SC: `SC L68` `Tramwaj na Nowym Świecie` ; U03: `U03 L8` `Ujęcie z góry — tramwaj na Nowym Świecie` | Aerial establishing shot of Nowy Swiat in Warsaw descending to street level, a yellow tram, a mixed crowd, no named characters | miejsce i czas: zwykly ranek, swiat dziala | Scena 1, K01 (0-9000 ms), PROD-002 sek. 5.1 | W-A (T2V, 9 s); ruch kamery w prompcie (zejscie z gory); bez Elements | RD-P02, RD-K15 (znaki tramwaju) |
| KB-02 | pusty kadr po wyjsciu | SC: `SC L122` `Kamera zostaje na pustym murku przez chwilę.` + `SC L123` `Świat trwa. Ciepło. Kompletność.` ; U03: `U03 L14` `Pusty murek po wyjściu obojga` | Static wide shot of an empty low stone wall in front of a university building, the street carries on behind it | czas i oddech: swiat trwa po wyjsciu postaci | Scena 1, K08 (70000-75000 ms) | W-B (I2V z first_frame = plansza pustego murka, kamera statyczna); bez Elements | RD-P02, RD-P07 (cieciem do sc. 2) |
| KB-03 | detal/insert (rekwizyt) | SC: `SC L73` `z nadrukiem dinozaura w okularach` ; U05: `U05 L24` `INSERT na nadruk gdy Karolina patrzy z uśmiechem` | Extreme close-up of a bright yellow knitted sweater with a cartoon dinosaur print (glasses per decision) | symbol: sweter to Michal; wraca w sc. 10 i 14 | Scena 1, K03 (15000-18000 ms) | plan PROD-002: omni_ref_video z refer_image nadruku (P2 sek. 4.1, K03); alternatywa: W-B; first_frame w Omni 4.0: BRAK DANYCH | RD-K17, RD-P18, RD-P16 |
| KB-04 | detal/insert | SC: `SC L154` `żółta teczka` + `SC L158` `Marta odkłada teczkę do szafy` ; U05: `U05 L12` `teczka leży na biurku zakryta papierami` | Close-up of a hard yellow folder lying flat on a desk, half covered with papers | symbol: zycie prywatne Marty; zasiew E02 i E03 | sc. 2 (poza Scena 1) | W-A lub W-B z plansza biurka; bez Elements | RD-K19, RD-K08 |
| KB-05 | przebitka/insert | SC: `SC L582` `Tylko raz -- przez jedną sekundę -- patrzy na szafę` + `SC L583` `gdzie leży żółta teczka.` ; U05: `U05 L13` `INSERT na drzwi szafy` | Insert of a closed office cupboard door in a control room, then back to the room | napiecie po wiadomosci o Aresie IV | sc. 6 po SC L582 | W-A (static); bez Elements | RD-K03, RD-K08, RD-K19 (czy szafa wraca w sc. 14: U05 L14) |
| KB-06 | establishing | SC: `SC L131` `Ogromna sala operacyjna` ; U03: `U03 L20` `SZEROKIE UJĘCIE całej sali operacyjnej PSE` | Wide shot of a large power-grid control room: rows of consoles, a wall display with a green map, people at work | miejsce, normalnosc infrastruktury | sc. 2 (otwarcie) | W-A, statysci kobiety i mezczyzni (N08 L34 wg AN3 L-12); bez Elements | RD-K15 (PSE), RD-K22 (epizody) |
| KB-07 | detal/ekran (mapa PSE, stany) | SC: `SC L1042` `Mapa za nią -- więcej pomarańczowych punktów niż tydzień temu.` ; `SC L1201` `Mapa za nią prawie cała pomarańczowa.` ; U05: `U05 L67` `INSERT na mapę: zielona, spokojna` i `U05 L70` `Trzy czerwone punkty pulsują` | Close-up of a wall display with a network map: green, then orange, then orange with red points | uplyw czasu i skala katastrofy | sc. 2, 5, 11, 14 | W-C (mapa i punkty w montazu) lub W-A; stany mapy sprzeczne w dokumentach (AN3 R-50, R-51) | RD-P08, RD-K23 |
| KB-08 | pusty kadr po wyjsciu + detal | SC: `SC L286` `Wychodzi. Kamera zostaje przy pustym boksie.` + `SC L287` `Fiolka jest pusta.` ; U03: `U03 L38` `Pusty boks laminarny` | Static shot of an empty laminar flow cabinet in a BSL-4 laboratory, an empty vial on the bench | czyn nieodwracalny, cisza | sc. 3 (koniec) | W-A lub W-B, kamera statyczna; bez Elements | RD-K04, RD-P11 |
| KB-09 | detal/insert | SC: `SC L276` `Zasłania obiektyw` ; U05: `U05 L47` `INSERT na kamerę przemysłową` | Close-up of a ceiling security camera with a small yellow sticky note over the lens | plan Very: slepa kamera | sc. 3 | W-A, bez Elements (reka Very to postac, wiec PROPOZYCJA: sam obiektyw z karteczka, bez reki) | RD-K04 |
| KB-10 | detal/ekran (tekst) | SC: `SC L273` `krzywa wzrostu` ; `SC L919` `Jedno słowo: "Adam."` | Close-up of a hand-drawn growth curve on a wall, a single handwritten word below it | symbol i klamra: "Adam" | sc. 3 i P4 | W-C lub W-A (czytelnosc tekstu w obrazie: BRAK DANYCH) | RD-P08, RD-H02 |
| KB-11 | atmosfera (okno, noc, deszcz) | SC: `SC L831` `Oslo w nocy -- spokojne, nieświadome` ; `SC L898` `Oslo w deszczu. Jej miasto. Jej okno.` | Empty window view over Oslo at night, rain on the glass, no people (PROPOZYCJA: wykonanie bez Very) | miejsce, samotnosc, czas | sc. 8 (koniec), P4 | W-A, bez Elements; wersja bez postaci = PROPOZYCJA REZYSERSKA | RD-K12 (epoka), RD-P21, RD-P22, RD-P23 |
| KB-12 | atmosfera | SC: `SC L1169` `Ulice Warszawy. Puste. Jeden pies bez smyczy.` | Empty street in Warsaw, one dog without a leash, no people | koniec swiata: Zero Day | sc. 14 (montaz) | W-A, bez Elements | RD-K19, RD-P06 |
| KB-13 | pusty kadr / przebitka | SC: `SC L1172` `Osiemdziesiąt procent stanowisk pustych.` + `SC L1173` `Zostawione kubki. Krzesło przewrócone.` | Control room with most workstations empty, abandoned mugs, an overturned chair | skutek: puste stanowiska | sc. 14 (montaz) | W-A, bez Elements; liczba pustych miejsc sprzeczna (AN3 R-52) | RD-K22, RD-P06 |
| KB-14 | ekran/mapa swiata | SC: `SC L1162` `Mapa świata. Pomarańczowa -- od brzegów ku środkowi.` + `SC L1163` `sygnał syreny alarmowej` | World map turning orange from the edges toward the centre, first red points, distant siren | skala globalna | sc. 14 (poczatek) | W-C (mapa w montazu) lub W-A; syreny jako ambient | RD-P06, RD-P08 |
| KB-15 | establishing (sc. 15, UJECIE 1) | SC: `SC L1234` `UJĘCIE 1 -- bardzo szeroko, z góry.` + `SC L1238` `Żadnej sylwetki na pokładzie` | Very wide aerial shot of a large LNG carrier on flat steel-grey water at dawn, mist, a wake, nobody on deck | groza spokojna; maszyna plynie dalej | sc. 15, U1 | W-A (T2V); bez Elements | RD-K14, RD-P11 |
| KB-16 | detal (sc. 15, UJECIE 3) | SC: `SC L1248` `Na pulpicie miga czerwona lampka -- w pustkę. Ekran nawigacji:` + `SC L1251` `GAZOPORT` | Close-up of an empty ship bridge console, a red light blinking, a navigation screen | nikt tego nie czyta | sc. 15, U3 | W-A; tekst ekranu w montazu (W-C) | RD-K14, RD-P08 |
| KB-17 | przebitka/koniec (sc. 15, UJECIE 4) | SC: `SC L1254` `Gazowiec wychodzi z kadru, dziób wycelowany w cienką kreskę lądu na` + `SC L1258` `Cisza trzyma się dłużej, niż jest wygodnie.` | The carrier leaves the frame, bow toward a thin line of land and terminal lights; silence | koniec odcinka | sc. 15, U4 | W-A | RD-K14, RD-K19, RD-P07 |
| KB-18 | establishing zewnetrzny | PROPOZYCJA REZYSERSKA; odniesienie: `SC L293` `SZPITAL BIELAŃSKI` | Exterior of a hospital building in the morning, ambulances, no named characters | miejsce przed sc. 4 | przed sc. 4 | W-A; realna nazwa instytucji: RD-K15 | RD-P21, RD-P22, RD-P23, RD-K15 |
| KB-19 | pusty kadr po wyjsciu | PROPOZYCJA REZYSERSKA; odniesienie: `SC L1137` `Nie odwraca się.` | Empty hospital corridor at dawn, the sound of footsteps fading | oddech po stracie; czas | po sc. 13 | W-A lub W-B (first_frame z ostatniej klatki korytarza) | RD-P21, RD-P22, RD-P23, RD-K06 |
| KB-20 | establishing zewnetrzny | PROPOZYCJA REZYSERSKA; odniesienie: `SC L258` `INT. LABORATORIUM BIOSAFETY LEVEL 4, OSLO -- TERAŹNIEJSZOŚĆ` | Exterior of a cold modern research building in Oslo, dusk, no people | miejsce przed sc. 3 (zimny kontrast po SMASH CUT) | przed sc. 3 | W-A | RD-P21, RD-P22, RD-P23, RD-K18 |

Wpisy KB-01..KB-17 wynikaja z tekstu SC (z kontrolnym odniesieniem do rozpiski, U03 i U05); KB-11 (okno bez postaci), KB-18, KB-19, KB-20 sa PROPOZYCJA REZYSERSKA i zaleza od RD-P21. Zadne kadry uzupelniajace dla Sceny 1 poza K01, K03 i K08 z PROD-002 nie sa tu planowane (to zakres PK-B07, S-U9); rejestr podaje tylko decyzje, od ktorych zalezy ich powstanie (RD-P02 wariant B, RD-P21, RD-P22, RD-P23).

### 6.4 Przejscia

Typy z ECHO-041: CUT, SMASH CUT, DISSOLVE, HARD CUT TO BLACK, match cut, mosty dzwiekowe L/J. Przejscia sa operacjami montazowymi (W-M); Kling dostarcza klipy. Dlugosc przenikania DISSOLVE i dokladne czasy mostow dzwiekowych w ms: BRAK DANYCH w zrodlach (AN3 L-08), do ustalenia w PK-A09 i PK-D01.

| ID | Typ | Para (od -> do) | Uzasadnienie (zrodlo) | Wykonanie | Dzwiek | Decyzje zalezne |
|---|---|---|---|---|---|---|
| PR-01 | CUT | sc. 1 -> sc. 2 | `U06 L16` `SCENA 1 → SCENA 2` ; pusty murek (`SC L122` `Kamera zostaje na pustym murku przez chwilę.`) -> sala PSE (`SC L127` `INT. CENTRUM DYSPOZYTORSKIE PSE, WARSZAWA -- TO SAMO RANO`) | W-M: ostatnia klatka K08 (pusty murek), pierwsza sc. 2 = szerokie ujecie sali (KB-06) | ambient miasta konczy sie na cieciu, ambient sali zaczyna (przenikanie 250 ms wg PROD-002 sek. 6 krok 11) | RD-P02, RD-K15 |
| PR-02 | CUT (typ PROPOZYCJA REZYSERSKA; U06 nie opisuje tej pary) | sc. 2 -> P1 (kolejnosc SC) | `SC L177` `BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ` ; kontrast barwy: `SC L185` `Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa.` | W-M: twarde ciecie, zmiana temperatury barwy; napis P1 w montazu lub obrazie (RD-P08) | zmiana ambientu: PROPOZYCJA REZYSERSKA (ms: BRAK DANYCH) | RD-K18, RD-P08, RD-K12 |
| PR-03 | SMASH CUT | sc. 2 -> sc. 3 (wariant kolejnosci materialow) | `U06 L24` `SCENA 2 → SCENA 3` ; `SC L261` `Pierwsze zimne ujęcie w całym odcinku.` | W-M: bez przejscia, uderzajaca zmiana temperatury barwnej | cisza zamiast miejskiego halasu, szum wentylacji (`SC L263` `Cisza zamiast miejskiego hałasu. Szum wentylacji.`) | RD-K18 (wariant B) |
| PR-04 | DISSOLVE | sc. 3 -> P1 (wariant kolejnosci materialow) | `U06 L31` `SCENA 3 → SCENA P1` ; napis `SC L186` `WARSZAWA. 40 LAT WCZEŚNIEJ` | W-M: powolne przenikanie klipow (zakladka); dlugosc w ms: BRAK DANYCH | szum wentylacji przechodzi w ambient korytarza | RD-K18, RD-K12 |
| PR-05 | DISSOLVE | sc. 5 -> P2 | `U06 L59` `SCENA 5 → SCENA P2` ; `SC L410` `Marta patrzy przez chwilę przed siebie` | W-M; napis P2 wg SC L431 (U06 L63 ma stary napis: RZ-04) | ambient PSE -> cisza laboratorium (ms: BRAK DANYCH) | RD-K05, RD-K12, RD-P08 |
| PR-06 | DISSOLVE | wstawka T-7 -> P3 | `U06 L81` `WSTAWKA T-7 → SCENA P3` ; ekran telefonu `SC L600` `Kadr: telefon Karoliny. Wiadomość od Michała, godzina 18:23:` | W-M: ekran telefonu (W-C) przenika w korytarz UW; napis wg SC L615 (U06 L85 ma stary: RZ-05) | dzwiek ekranu telefonu -> cisza korytarza (PROPOZYCJA) | RD-K23, RD-P08, RD-K12 |
| PR-07 | most dzwiekowy (L/J) | sc. 11 -> sc. 12 | `U06 L141` `Rozważyć SOUND BRIDGE` ; U06 L138 | W-M (montaz dzwieku): beep monitora EKG wchodzi pod koniec sc. 11 | beep EKG: start ms BRAK DANYCH (do PK-B04); rytm i moment milkniecia w sc. 12 | RD-K06, RD-P03 |
| PR-08 | CUT | sc. 12 -> sc. 13 | `U06 L145` `SCENA 12 → SCENA 13` ; `SC L1103` `Monitor bije. Bije. Bije.` -> `SC L1106` `SCENA 13` | W-M: ciecie po ostatnim uderzeniu monitora; smierc nie jest pokazana | milknacy monitor (ms: BRAK DANYCH) | RD-K06, RD-K23 |
| PR-09 | CUT (dwa) | sc. 13 -> wstawka T-1 -> sc. 14 | `U06 L152` `SCENA 13 → WSTAWKA T-1` ; `U06 L158` `WSTAWKA T-1 → SCENA 14 (ZERO DAY)` | W-M: twarde ciecia; wstawka w kadrze telewizyjnym (SC L1140) | cisza korytarza -> ambient studia -> syreny mapy | RD-K23, RD-P06 |
| PR-10 | czern: HARD CUT TO BLACK lub fade (do decyzji) | sc. 14 -> sc. 15 | `SC L1224` `Czarny ekran.` -> `SC L1226` `SCENA 15 -- STATEK WIDMO` ; `U06 L168` `Nie fade out. Nie dissolve. Natychmiastowe cięcie w czerń.` | W-M; typ i czas w ms: BRAK DANYCH (RD-P07) | cisza (U06 L169: min. 3 s po ciecie; sc. 15 bez muzyki: `SC L1230` `Reżysersko: bez muzyki.`) | RD-P07, RD-K19, RD-K14 |
| PR-11 | czern (koniec odcinka) | sc. 15 -> napisy koncowe | `SC L1260` `Czarny ekran.` ; `SC L1263` `KONIEC ODCINKA 1` | W-M | cisza, ktora trwa (`SC L1258` `Cisza trzyma się dłużej, niż jest wygodnie.`) | RD-K19, RD-P07 |
| PR-12 | DISSOLVE | wstawka T-5 -> P4 | `U06 L109` `WSTAWKA T-5 → SCENA P4` ; P4: `SC L865` `SCENA P4` | W-M: przenikanie; kolejnosc zalezna od RD-K23 (AN1 E01-18: P4 po wydruku z sc. 8) | "slyszymy skutek -> widzimy przyczyne": ambient studia -> deszcz Oslo (PROPOZYCJA) | RD-K23, RD-K12 |

Match cut (ta sama kompozycja w dwoch kolejnych klipach) wykonuje sie w Klingu przez last_frame klipu A = first_frame klipu B w I2V 4.0 (G-M5); w Omni 4.0 first_frame: BRAK DANYCH. Przedluzania 4.0 w API brak (G-M13), wiec ciaglosc ruchu pomiedzy klipami wymaga first_frame, nie Extend.

### 6.5 Zaleznosci kadrow i przejsc od decyzji rejestru (skrot)

Tabela jest wygenerowana mechanicznie z kolumn "Decyzje zalezne" tabel 6.3 i 6.4 (jedno zrodlo prawdy; kontrola skryptem w scratchpadzie, runda 3: kazda para decyzja-kadr z tej tabeli jest w kolumnie wlasciwego wpisu i odwrotnie). Poza tabelami 6.3 i 6.4 RD-P21, RD-P22 i RD-P23 dotycza dodatkowo wszystkich nowych kadrow uzupelniajacych z PK-A09 i PK-B07.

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
| RD-P02 | KB-01, KB-02, PR-01 |
| RD-P03 | PR-07 |
| RD-P06 | KB-12, KB-13, KB-14, PR-09 |
| RD-P07 | KB-02, KB-17, PR-10, PR-11 |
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
| RZ-01 | wiedza widza o Verze i Adze | `SC L16` `Widz nie wie jeszcze, że Aga jest córką Very.` | `DEC L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` | KRYTYCZNA (AN3 R-48); scenariusz (rzad 1) vs decyzja wlasciciela (rzad 2); ECHO-020 odracza zapis w SC | RD-K01, RD-K02 |
| RZ-02 | poczatek milczenia Ares IV | `SC L569` `Ares IV milczy od czterdziestu ośmiu godzin.` | `SC L1188` `Miga ekran: "ARES IV -- SIGNAL INTERRUPTED."` | KRYTYCZNA (AN1 E01-02); wewnatrz rzedu 1 | RD-K03 |
| RZ-03 | Dabrowski: maz czy partner | `SC L45` `Były mąż Very,` | `HO L82` `były partner Very` | rzad 1 vs rzad 2 (HO zawiera bledy wg PL sek. 4A) | RD-K11 |
| RZ-04 | napis bloku P2 | `SC L431` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."` | `U06 L63` `Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."` | WYSOKA (AN3 R-03); stary napis w materiale rzedu 4 | RD-K12, RD-K05 |
| RZ-05 | napis bloku P3 | `SC L615` `Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."` | `U06 L85` `Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."` | WYSOKA (AN3 R-04) | RD-K12 |
| RZ-06 | wiek Very w P2 i P3 | `SC L429` `VERA MA OKOŁO 35 LAT` oraz `SC L613` `VERA MA OKOŁO 49 LAT` | `N01 L38` `Vera 28 lat` oraz `N01 L39` `Vera 46 lat` | WYSOKA (AN3 R-05); materialy produkcyjne nieaktualne | RD-K20, RD-K12 |
| RZ-07 | wlosy Karoliny | `N02 L24` `Jasne włosy, niski kucyk lub luźno` | `UAF L26` `Dark brown shoulder-length` | KRYTYCZNA (AN3 R-07); SC milczy | RD-K16 |
| RZ-08 | nadruk swetra Michala | `SC L73` `z nadrukiem dinozaura w okularach` | `UAF L22` `EXACTLY ONE green cartoon dinosaur` | WYSOKA (AN3 R-09); w SC dodatkowo krotsze `SC L1181` `Żółty. Z dinozaurem.` bez "w okularach" | RD-K17 |
| RZ-09 | metraz E01 | `SC L3` `Format: ok. 60 minut` | `ARS L1554` `52 min 15s` oraz `HO L42` `~65 min` | WYSOKA (AN3 R-14: suma 52:15 to blad rachunkowy) | RD-P01 |
| RZ-10 | muzyka w klipach | `UAF L50` `birds). NO music, NO score.` | `SC L65` `Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.` | WYSOKA (AN3 R-21); do pogodzenia tylko jako dwie warstwy | RD-P03 |
| RZ-11 | kolejnosc sc. 2, P1, sc. 3 | `SC L177` `BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ` oraz `SC L257` `SCENA 3  [CZAS: ok. 2,5 min]` | `U06 L24` `SCENA 2 → SCENA 3` oraz `U06 L31` `SCENA 3 → SCENA P1` | WYSOKA (AN3 R-02) | RD-K18 |
| RZ-12 | cliffhanger z noty | `SC L27` `teczką i zdjęciem Piotra` | `SC L1200` `Powrót do Marty. Siedzi sama przy głównej konsoli.` | SREDNIA (AN3 R-28); wewnatrz rzedu 1 | RD-K19 |
| RZ-13 | typ czerni | `U06 L168` `Nie fade out. Nie dissolve. Natychmiastowe cięcie w czerń.` | `ARS L1499` `**Typ:** Fade do czerni` | WYSOKA (AN3 R-27) | RD-P07 |
| RZ-14 | mebel ze swetrem | `SC L993` `Na krześle w kącie pokoju -- zostawiony sweter.` | `SC L1180` `Sweter Michała leży na fotelu.` | SREDNIA (AN3 R-13); wewnatrz rzedu 1 | RD-K21 |
| RZ-15 | regula jezykowa Very | `SC L52` `Vera mówi po polsku przez cały E01 -- z wyraźnym norweskim akcentem.` | `SC L711` `AGA (po norwesku -- napisy polskie)` | WYSOKA (AN3 R-46); wewnatrz rzedu 1 | RD-K10 |
| RZ-16 | "Tata dzwonil" a wspolny dom | `SC L654` `Tata dzwonił. Pyta, czy przyjdę w sobotę na obiad.` | `SC L672` `Vera i Marek w kuchni. Aga śpi. Cisza między nimi` | WYSOKA (AN1 E01-05); wewnatrz rzedu 1; poprawka tresci po RD-K05 | temat poprawek |
| RZ-17 | potwierdzenie granic G1-G7 (proces) | `WT L41` `Potwierdzenie granic G1-G7 jednym zdaniem` | `DEC L28` `Potwierdzone bez poprawek` | NISKA, procesowa: WT nie odnotowuje ECHO-022; poza zakresem rejestru (zglaszam) | brak |
| RZ-18 | pula tematow i model rol (proces) | `WT L9` `Pula tematow rownoleglych` oraz `WT L11` `Opus 5.5 dla Operatora` | `DEC L49` `Pula rownoleglych tematow = 4` oraz `DEC L48` `Dzialaj na Sonet piec i pol` | NISKA, procesowa: WT starszy niz ECHO-042 i ECHO-043; poza zakresem (zglaszam) | brak |
| RZ-19 | narzedzie bazowe | `PL L118` `Flow (Veo 3.1 + Omni Flash) jako baza` | `DEC L43` `Nie dla Seedance, tylko dla Kling mowilem.` | PL (rzad 4) z 2026-11-27 vs ECHO-037. Uwaga o zrodle rzedu 4: AN3 sek. 8 twierdzi, ze wpis ANALIZA-003 w REJESTR_TEMATOW (L9) nadal opisuje Seedance (`AN3 L864` `przenoszalnosc na Seedance`); sprawdzenie Operatora 2026-11-28 pokazuje, ze twierdzenie jest PRZESTARZALE: wpis jest w `RT L15` `przenoszalnosc na Kling 4.0 (ECHO-037)` i zawiera `RT L15` `naprawiony w tym zapisie`, a `git show 413af0c:autobot/REJESTR_TEMATOW.md` ma 0 trafien frazy `przenoszalnosc na Seedance`; L9 to wiersz PAKIET-002. AN3 sek. 8 wymaga oznaczenia jako przestarzala przy zamknieciu ANALIZA-003 (raport poza allowlista) | RD-P27, RD-P20 |
| RZ-20 | nazwa wirusa w materialach | `U05 L33` `wirus ADAM-1` | `SC L593` `WIRUS Y (HYV-1)` | SREDNIA (AN3 R-53); ADR L14 nakazuje zamiane | RD-H01 |
| RZ-21 | "pliki beatow dzialaja 1:1" w Klingu | `UVK L35` `działają 1:1` | `R3K L54` `3-30 s (liczby calkowite` | SREDNIA (AN3 R-32): beaty ~7 s i klipy 3-30 s wymagaja przeksztalcenia | RD-P05, RD-P06 |
| RZ-22 | wersja Klinga w porownaniu produkcyjnym | `UVK L5` `Kling 2.6 / 3.0` | `R3K L51` `Video Extension (Coming Soon)` | WYSOKA (AN3 R-30): UVK dotyczy Kling 2.6/3.0, a 4.0 nie ma przedluzania w API; UVK nie jest podstawa zadnego twierdzenia o 4.0 (ECHO-030, ECHO-031) | RD-P16, RD-P20 |
| RZ-23 | mapa PSE w sc. 5 | `SC L373` `Telebimy spokojne.` | `U05 L68` `INSERT na mapę: więcej pomarańczowego` | SREDNIA (AN3 R-50); SC (rzad 1) vs material rzedu 4 (U03 L64, U05 L68) | RD-K28 |
| RZ-24 | przypis w artykule Dabrowskiego | `SC L889` `Dane wstępne: V. Strand (materiały niepublikowane).` | `U05 L77` `V. Strand (dane własne, niepublikowane)` | WYSOKA (AN3 R-54); dodatkowo wewnatrz rzedu 1: `SC L819` `V. Strand (dane własne, niepublikowane).` vs SC L889 | RD-K29 |
| RZ-25 | napis ZERO w Scenie 1 | `P2 L170` `napis "ZERO" (BEAT, Clip00, VEO: tylko rzad 4, nie SCEN)` | `UAF L45` `never burn` | SREDNIA (AN3 R-41); w SC sc. 1 nie ma tytulu, a regula Flow zakazuje wypalania tekstu w wideo | RD-P25 |
| RZ-26 | stroj Karoliny | `UAF L25` `KAROLINA: a GREEN jacket over a cream/light top.` | `N02 L24` `Ubranie studenckie` | SREDNIA (AN3 R-08); oba rzad 4, SC milczy o stroju Karoliny | RD-K27 |

Rozbieznosci miedzy dokumentami rzedu 4 a scenariuszem, ktore AN3 oznacza jako czysto techniczne (np. napisy P2 i P3 w U06, wiek Very w N01) rejestr tylko odnotowuje; ich korekta w materialach to osobny temat (G6: materialy zrodlowe nie sa modyfikowane).

---

## 8. E02 i E03 (informacyjnie, poza zakresem pakietu E01)

Pozycje ponizej pochodza z ANALIZA-002 (D-01..D-17), PLAN_WDROZENIA (D1, D5, D6, D13), konsultacji (UKS) i przegladu (PRZ). Sa zebrane, zeby lista decyzji kanonicznych byla kompletna, ale NIE sa rozstrzygane ani rozwijane (ECHO-005: E03 poza zakresem; E02 informacyjnie). Warianty A/B/C sa w zrodle wskazanym w kolumnie "Warianty" (nie sa powtarzane, bo nie dotycza pakietu E01). Status wszystkich: OTWARTA (brak wpisu ECHO), poza RD-K01 (ECHO-020).

| ID zrodla | Pytanie (skrot) | Warianty (zrodlo) | Wplyw na E01 i pakiet E01 | Status |
|---|---|---|---|---|
| PL D1 (czesc) | metraz i format calego serialu (3 x ok. 65 min), czy skracac | PL sek. 5 (decyzja po pilocie) | E01: RD-P01; E02 i E03 poza zakresem | OTWARTA |
| PL D5 | los Zofii: nazwisko, "wuj" | PL sek. 5; AN2 D-09 | brak (Zofia nie wystepuje w E01) | OTWARTA |
| PL D6 | 8:40 jako czas oczekiwania na odpowiedz; napis 78,3 mln km | PL sek. 5 | brak (E03) | OTWARTA |
| PL D13 | "szczepionka" zamiast "antidotum"; test na ochotniku | PL sek. 5 | brak (E03) | OTWARTA |
| AN2 D-02 | czy Aga w sc. 3 E02 rozpoznaje matke i ojca | AN2 f2 D-02 (A/B/C) | RD-K02 (konsekwencja ECHO-020), RD-K25 | OTWARTA |
| AN2 D-06 | zasada "bez mezczyzn" w E02: zakres i wyjatki | AN2 f2 D-06 | wyjatki dotycza zmarlych z E01 i zdjec Pawla i Piotra (RD-K08) | OTWARTA |
| AN2 D-07 | docelowy metraz E02 | AN2 f2 D-07 | brak | OTWARTA |
| AN2 D-08 | struktura montazy 1 i 7 E02 | AN2 f2 D-08 | brak | OTWARTA |
| AN2 D-09 | Zofia: nazwisko, maz, los | AN2 f2 D-09 | brak | OTWARTA |
| AN2 D-10 | kiedy Aga przyjmuje wezwanie i skad ma telefon | AN2 f2 D-10 | RD-K13 (zasiew przyjazni) | OTWARTA |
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

Zasada (DEC L3, PL sek. 5): decyzje pojedynczo; rekomendacja nie staje sie decyzja przez brak sprzeciwu; odpowiedz wlasciciela = wpis ECHO. Format odpowiedzi: `RD-K02 = B` (litera wariantu) plus ewentualna uwaga; wariant "inny" opisuje wlasciciel wlasnym zdaniem (wtedy odpowiedz: `RD-xx = C` z opisem albo `RD-xx = wlasny`). Wyjatek: karta RD-K08 (Q-09) ma cztery warianty A-D, bo pytanie obejmuje odpowiedz "bez zmian" (wariant D z AN1 D-07). Pelny opis kazdego wariantu (plusy, minusy, kontekst z cytatami) jest w kartach (sek. 3, 4, 6); ponizsza lista to skrot do szybkiego odpowiadania w proponowanej kolejnosci (sek. 2.2; numer Q-nn = numer w kolumnie "Kolejnosc" i wynika z pola "zalezy od": pytanie zalezne stoi po pytaniach, od ktorych zalezy). RD-K01 jest juz rozstrzygnieta (ECHO-020), wiec nie ma pytania. Liczba pytan: 58 kart + Q-H = 59. Numeracja Q-01..Q-58 wynika z kolejnosci w sek. 2.2; w rundzie 3 doszly trzy pytania (RD-K31, RD-P27, RD-P28), wiec pytania od dawnego Q-41 maja numery o jeden wyzsze (Q-41 to teraz RD-K31).

| Nr | ID | Pytanie | A | B | C |
|---|---|---|---|---|---|
| Q-01 | RD-K03 | Kiedy zaczyna sie milczenie Ares IV w E01 (od T-11, od T0, czy awaria a potem zerwanie) i jak ma je liczyc E03? | Milczenie zaczyna sie od T0 (telefon z sc. 6 przeniesiony na T-1 lub T0 i polaczony z ujeciem ESA) | Awaria na T-11, lacznosc wraca (jedna linia w sc. 11), zerwanie na T0 | Milczenie ciagle od T-11, ekran w sc. 14 zmieniony na "NO CONTACT: DAY 11" |
| Q-02 | RD-K04 | Co robi Vera w sc. 3 (niszczy ostatnia probke, rozsyla wirusa czy pozostaje to tajemnica) i jak wirus trafia z Oslo do Warszawy? | Sc. 3 to zniszczenie ostatniej probki, a uwolnienie nastapilo wczesniej i wieloogniskowo | Vera rozsyla wirusa (jedno ujecie w sc. 3 lub 8: bilety, lista adresow, paczki) | Tajemnica zostaje, w E02 lub E03 jedna linia o dlugim okresie bezobjawowym |
| Q-03 | RD-P01 | Jaki jest docelowy metraz E01 (60, 65 czy 52-55 min, z czolowka czy bez) i czy sc. 15 miesci sie w nim? | Cel 60 min (SC L3) z redystrybucja metrazu wg AN1 d4 | Cel ok. 65 min (HO) | Cel ok. 52-55 min (ADR, ARS) z czolowka 62 s |
| Q-04 | RD-K23 | Czy porzadkujemy os T w E01 (trzy cofniecia kolejnosci i SMS-y Michala), przestawiajac segmenty, zmieniajac etykiety, czy zostawiamy jak jest? | Przestawic segmenty: wstawka T-10 przed sc. 4, sc. 8 przed sc. 7, sc. 9 przed wstawka T-5 (AN1 E01-08 wariant 1) | Zmienic etykiety T (wstawka T-10 jako T-9, sc. 8 jako T-7, sc. 9 jako T-5 rano; AN1 E01-08 wariant 2) | Zostawic kolejnosc i etykiety (cofniecia wyczuwalne tylko czesciowo, AN1) |
| Q-05 | RD-K12 | Czy podajemy rok teraznosci (i tym samym epoke blokow przeszlosci), czy zostaje "bez roku"? | Wlasciciel podaje rok teraznosci, epoka kazdego bloku wynika z niego (tylko w dokumentacji, nie w kadrze) | Bez roku: unikamy w kadrze techniki datujacej i identyfikatora (AN1 wariant 2 dla E01-26 i 1 dla E01-25) | Rok w kadrze jako napis lub system "X LAT WCZESNIEJ" (P1 40, P2 29, P3 15, P4 12; AN1 N-09) |
| Q-06 | RD-P20 | Czy przed pelnym wsadem robimy test zerowy (jeden klip) i czy test obejmuje tylko Kling 4.0, czy tez Gemini Omni 1.2 Flash? | Test zerowy tylko w Kling 4.0 (jeden klip, np. K05) | Test porownawczy Kling 4.0 i Gemini Omni 1.2 Flash na tym samym klipie (bez rankingu i rekomendacji, ECHO-027) | Bez testu, wsad pod Kling 4.0 od razu |
| Q-07 | RD-K02 | Jak E01 ma zrealizowac ECHO-020 (widz wie od E01, ze Vera jest matka Agi, a Aga jeszcze nie): co z nota i obsada, ktore mowia odwrotnie, i czy wsad (arkusze postaci, kadry) ma to wspierac widocznym podobienstwem Very i Agi? | Tylko nota i obsada: poprawic SC L16 i L41 na zgodne z ECHO-020, sceny P2, P3, sc. 8 bez zmian, bez celowego podobienstwa twarzy w wsadzie | Nota i obsada oraz swiadome podobienstwo Very i Agi (wspolna cecha wygladu w arkuszach postaci i w zdjeciu profilowym sc. 8) | Wiedza widza tylko z kwestii i napisow (bez rozwiazan wizualnych): wlasciciel wskazuje, w ktorym segmencie widz ma pewnosc (np. P2 albo sc. 8) i reszta jest neutralna wizualnie |
| Q-08 | RD-K06 | W ktorym dniu umiera Pawel: T-1 (jak jest) czy T0 o 04:14? | T-1 jak jest, kwestia E03 dostosowana | T0 o 04:14: naglowki sc. 12-13 przesuniete, montaz Zero Day zaczyna sie od Agi (AN1 wariant 2) | "W pierwszym dniu" jako subiektywny skrot Agi, daty bez zmian (AN1 wariant 3) |
| Q-09 | RD-K08 | Czy Piotr ma w E01 imie lub twarz (w dialogu, na zdjeciu, oba, czy bez zmian)? Cztery warianty: A, B, C w kolumnach oraz D = bez zmian (E01 bez imienia i bez zdjecia Piotra, AN1 D-07 wariant D; opis w karcie RD-K08) | Imie w dialogu (np. krotkie pytanie Tomka i odpowiedz Marty w sc. 6, AN1 wariant 1) | Zdjecie Piotra jako tapeta prywatnego telefonu Marty w sc. 5 (AN1 wariant 2, insert bez dialogu) | Oba: imie w dialogu i zdjecie (AN1 D-07 wariant C) |
| Q-10 | RD-K16 | Jakie wlosy (kolor, dlugosc, fryzura) ma Karolina w calym E01: jasne czy ciemnobrazowe do ramion? | Ciemnobrazowe wlosy do ramion (wersja Flow, na ktorej powstal CLIP 0) | Jasne wlosy, niski kucyk lub luzno (N02) | Wlasciciel podaje inny opis (np. po obejrzeniu referencji z archiwalnych klipow lub nowych obrazow) |
| Q-11 | RD-K17 | Czy dinozaur na swetrze Michala ma okulary i jaki ma kolor? | Okulary tak (SC L73), kolor zielony z archiwalnych promptow | Okulary tak, kolor wskazuje wlasciciel (SC milczy) | Bez okularow (zmiana SC L73 i L994) |
| Q-12 | RD-K19 | Jak konczy sie odcinek: wedlug scenariusza (Aga "To niemozliwe", Vera, czern, sc. 15) czy wedlug noty (Marta z zolta teczka i zdjeciem Piotra, Aga przy zwlokach, Vera ostatnia) i czy Marta ma w sc. 14 teczke lub zdjecie Piotra? | Zakonczenie wedlug scenariusza (Aga, Vera, czern, sc. 15), nota poprawiona | Zakonczenie wedlug noty (trzy kadry; Marta z teczka i zdjeciem Piotra; Aga przy zwlokach; Vera) | Wedlug scenariusza plus jedno mikroujecie: Marta otwiera szafe, patrzy na teczke i nie otwiera jej (AN1 E01-04 wariant 2) |
| Q-13 | RD-K15 | Czy realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, PSE, Szpital Bielanski, UW, Gazoport Swinoujscie) zostaja, czy zastepujemy je fikcyjnymi? | Realne marki i instytucje z zastrzezeniem w napisach koncowych | Wszystko fikcyjne (nazwy zamienione) | Marki medialne zastepowane fikcyjnymi (TVN, TVN24, CNN), instytucje po konsultacji prawnej (wariant z PL D15) |
| Q-14 | RD-P03 | Czy regula audio to "dwie warstwy" (w klipie dialog, ambient i efekty bez muzyki, muzyka w montazu) i czy dopuszczamy muzyke diegetyczna (kawiarnia, jingle TV) w klipie? | Dwie warstwy: klip bez muzyki (zakaz w kazdym prompcie), cala muzyka (takze diegetyczna) dochodzi w montazu wg jednej mapy | Dwie warstwy, ale muzyka diegetyczna (kawiarnia, jingle TV) dopuszczona w klipie | Muzyka z klipu dopuszczona tam, gdzie SC ja podaje (sc. 1 i 14), bez zakazu w prompcie |
| Q-15 | RD-P21 | Czy dopuszczamy kadry uzupelniajace spoza scenariusza (establishing, detale, kadry przejsciowe, puste kadry, atmosfera, przebitki)? | Nie: tylko kadry bez postaci wprost wynikajace z tekstu SC (sekcja 6.3, wpisy z SC), bez dodatkowych | Tak, w obrebie typow z ECHO-041, kazdy kadr jako PROPOZYCJA REZYSERSKA zatwierdzany osobno | Tak, szeroko: katalog kadrow (PK-A09) zatwierdzany zbiorczo, wlasciciel odrzuca pojedyncze pozycje |
| Q-16 | RD-K20 | Jaki stroj i wyglad ma Marta (bluza PSE, marynarka, "mundur") i Vera w kazdej epoce? | Jeden kostium Marty (bluza firmowa PSE, N02) i arkusz Very w pieciu epokach wg N02 i N08 | Kostium Marty zmienny w czasie (np. marynarka w sc. 2, bluza lub inny stroj w sc. 11, 14) i oddzielny wyglad Very per epoka | Wlasciciel opisuje Marte i Vere w kazdej epoce samodzielnie |
| Q-17 | RD-P08 | Gdzie realizujemy napisy T i P1-P4, paski TV, SMS-y i ekrany: w montazu czy w obrazie, i po polsku? | Wszystkie napisy i teksty w montazu (po polsku), klip bez tekstu ("no subtitles, no on-screen text") | Teksty w scenografii generowane w kadrze (np. krzywa "Adam", wydruki), reszta (napisy T i P, paski, SMS-y) w montazu | Wszystko w obrazie (model generuje napisy i paski) |
| Q-18 | RD-K10 | Jaka jest regula jezykowa Very i Agi w E01 (norweski, polski) i w jakim jezyku w klipie maja zabrzmiec kwestie norweskie i polskie kwestie Very w P1? | Norweski w chwilach intymnych i sama ze soba, polski w pracy i przy ludziach, akcent wraca w Oslo (AN1 wariant 1 i 3) | Wszystko po polsku (z akcentem w P1 i Oslo) | Wszystko wedlug sceny (jak jest: kwestie norweskie z napisami polskimi), regula opisana w nocie |
| Q-19 | RD-K30 | Ktory dzien osi T maja sceny 1 i 2 (SC nie podaje T; beaty dopisuja T-14) i czy potwierdzamy go jako dzien sc. 1-2? | Sc. 1-2 = T-14 (jak w beatach), zapisane tylko w dokumentacji, bez napisu w kadrze | Sc. 1-2 sa dniem wczesniejszym niz T-14 (dzien przed osia, bez numeru T w dokumentacji) | Sc. 1-2 bez przypisanego dnia T (jak w SC): stan mapy, statysci i swiatlo wg ogolnego "zwyklego dnia", plan stanow tylko od sc. 3 |
| Q-20 | RD-P06 | Jaki rytm i czas ma montaz Zero Day (3-4 s, 5 s czy ok. 7 s na ujecie) i jak konczy sie muzyka sc. 14? | Ujecia 3-4 s, muzyka wygasa, koniec w ciszy (U03) | Ujecia ok. 5 s, motyw glowny 4-5 s przed czernia (U04 L54) | Ujecia ok. 7 s (beaty), ostatni smyczek urwany (beaty) |
| Q-21 | RD-P15 | Skad biora sie referencje twarzy (Elements), plansze tla i probki glosow, skoro w repozytorium nie ma zadnych obrazow ani nagran? | Referencje twarzy z klatek istniejacych poza repozytorium (CLIP 0 z Flow), probki glosu nagrane przez aktorow lub wlasciciela | Referencje wygenerowane od nowa innym generatorem obrazu, glosy syntetyczne | Zdjecia i glosy realnych osob (aktorzy, modele) za zgoda |
| Q-22 | RD-K18 | Ktora kolejnosc obowiazuje na poczatku odcinka: sc. 2, P1, sc. 3 (scenariusz) czy sc. 2, sc. 3, P1 (materialy produkcyjne)? | Obowiazuje kolejnosc SC (sc. 2, P1, sc. 3); spis przejsc przepisany pod nia | Kolejnosc sc. 2, sc. 3, P1 (zgodna z U06 i N01; AN1 N-05 wariant 1) | Kolejnosc SC i teaser 10-15 s z sc. 3 przed sc. 1 (AN1 N-05 wariant 2) |
| Q-23 | RD-K21 | Gdzie lezy sweter w sc. 10 i 14: na krzesle czy na fotelu, i czy to "pokoj" czy "mieszkanie" Karoliny? | "Fotel" i "pokoj Karoliny" wszedzie (AN1 E01-37) | Dwa rozne miejsca swiadomie: krzeslo w pokoju (sc. 10), fotel w innym pomieszczeniu (sc. 14) | "Krzeslo" wszedzie |
| Q-24 | RD-P02 | Ktora wersja Sceny 1 jest baza produkcji i jaki jest jej metraz (75 s z PROD-002, ok. 210 s z SC, 84 s z rozpiski)? | Baza = PROD-002 (K01-K08, 75 s; dialog i zdarzenia SC bez dodatkowego montazu miejskiego) | Rozszerzenie do ok. 210 s klipami miejskimi wylacznie z elementow SC L68-L70 (P2 sek. 7 poz. 12) | Dociagniecie do 84 s wg rozpiski (dluzsze U2 i U6 bez nowych kwestii) |
| Q-25 | RD-P04 | Jaka strategia dialogow: angielski w klipie z polskimi napisami, angielski w klipie z polskim glosem w montazu, czy najpierw test polskiej mowy w Klingu? | Klip po angielsku, polskie napisy z kanonu | Klip po angielsku, polski glos wstawiony w montazu w oknach kwestii (tempo wg RD-P09) | Najpierw test polskiej mowy w Klingu (kwestie kanonu PL w cudzyslowie), wybor po tescie, zapas: bez ruchu ust i glos w montazu (PL D3 wariant c) |
| Q-26 | RD-P11 | Czy przed pelnym wsadem robimy test scen ryzykownych dla filtrow tresci (wysypka, martwi marynarze, laboratorium z fiolka, marki)? | Test sciezki ryzykownych scen przed pelnym wsadem | Test dopiero przy generowaniu danej sceny | Bez testu, ryzyko zablokowanych klipow przyjete |
| Q-27 | RD-P14 | Co z liczba klatek na sekunde (fps) Klinga 4.0, ktorej zatwierdzone badania nie podaja: przyjac zmierzona, wymusic 24 fps czy zostawic zalozenie? | Przyjac fps zmierzony w tescie zerowym i przeliczyc klatki (ms bez zmian) | Wymusic 24 fps w montazu (konwersja klatek) | Zostawic 24 fps jako zalozenie do konca serii, sprawdzac tylko ms |
| Q-28 | RD-K05 | Kiedy Vera i Marek zostali para: przed scena przy tablicy w P2 (dlugoletnie malzenstwo) czy w jej trakcie? | Para od dawna: didaskalia gra bliskosc pary (AN1 wariant 2) | Dopiero w trakcie: napis przed kuchnia, tablica "ok. 5 lat po przyjezdzie" (AN1 wariant 1) | Scena przy tablicy przeniesiona na koniec P1, w P2 tylko kuchnia (AN1 wariant 3) |
| Q-29 | RD-K07 | Czy smierc Dabrowskiego ma ujecie lub sygnal w E01? | Jedno ujecie bez dialogu: Vera w hotelu widzi nekrolog lub liste zmarlych z nazwiskiem (AN1 wariant 1) | Ujecie przy Adze: telefon bez dzwieku w laboratorium przerywa porownanie sekwencji (AN1 wariant 2) | Brak ujecia w E01, sygnal ze zywym Dabrowskim w sc. 8 (wywiad na portalu) lub zostawienie E02/E03 (AN1 wariant 3) |
| Q-30 | RD-K09 | Czy los Michala jest w E01 potwierdzony (niedopowiedzenie, ujecie ekranu telefonu, czy dopiero E02)? | Niedopowiedzenie zostaje, decyzja zapisana w nocie | Jedno ujecie ekranu telefonu Karoliny: nieodebrane polaczenie od mamy Michala (AN1 wariant 2) | Potwierdzenie dopiero w E02 |
| Q-31 | RD-K11 | Czy Dabrowski jest bylym mezem czy bylym partnerem Very i jakie nazwisko nosi Aga? | Partner: zmiana opisu w obsadzie SC L45 na zgodny z HO, nazwisko Agi bez zmian | Maz, a Aga nosi nazwisko matki: wyjasnienie w dokumentacji (SC L45 bez zmian) | Zostaje bez wyjasnienia: w pakiecie uzywane jest tylko "Vera i Marek" bez okreslenia statusu |
| Q-32 | RD-K13 | Jakie jest zrodlo przyjazni Marty i Agi ("ze studiow", "z akademika", inne) i czy E01 ma ja czytelnie zasiac? | "Ze studiow" jak jest, ale kwestia Marty przepisana tak, by czytala sie jako zasiew relacji (AN1 propozycja brzmienia zalezy od decyzji) | "Z akademika" (AN1 E01-40) | Inne zrodlo znajomosci podane przez wlasciciela, E01 pokazuje tylko SMS bez wyjasnienia (AN1 wariant 1: usuniecie wymiany SC L161-L171) |
| Q-33 | RD-K14 | Jaka jest logika sc. 15 (T+8, stan zalogi gazowca) i czy sc. 15 wchodzi do E01 i do wsadu? | Ostatnie zgony na pokladzie niedawno (dopuszczenie zgonow po T0, zmiana SC L1196 w razie potrzeby) i format "T PLUS 8 DNI" | Statek stal na kotwicy i ruszyl (np. zerwal sie) | Zmiana T+8 na T+1 lub T+2 (i przesuniecie prologu E02) |
| Q-34 | RD-K22 | Czy kolega z PSE w sc. 11 nadal ma sie nazywac "Marek" (zmiana imienia to zmiana kwestii)? | Zmiana imienia kolegi na inne (AN1 propozycja "Jacek") i "trzy miejsca puste" | Zostaje "Marek", rozroznienie tylko w dokumentacji ("Marek z PSE" vs "Marek Dabrowski") | Wlasciciel wskazuje inne imie lub inna liczbe nieobecnych |
| Q-35 | RD-K24 | Jakie imie i wiek ma Wolska (E01 pokazuje tylko "Wicepremier Wolska", bez imienia i bez zblizenia twarzy)? | Katarzyna, ok. 58 lat (jak w E02) | Anna, 51 lat (jak w E03), z konsekwencja zmiany generalicy Sowy (AN2 D-03) | W E01 bez imienia i wieku (tylko "Wolska" i sylwetka tylem), decyzja dla E02/E03 osobno |
| Q-36 | RD-K25 | Ile lat temu opublikowal Dabrowski artykul (ok. 12 czy 18) i co z liczba "pieciu plus trzynastu lat" w P4? | Ok. 12 lat: zmiana liczby w SC L885-L886 (np. "cwierc wieku pracy", PROPOZYCJA AN1) i w E02 | 18 lat: zmiana wieku Very w P4 lub napisu (AN2 D-04 wariant B) | Bez liczby w E01 ("cale jej zycie zawodowe", PROPOZYCJA AN1), E02 do uzgodnienia |
| Q-37 | RD-K26 | Co oznacza "dwie sekwencje genetyczne / To niemozliwe" w Zero Day i czy rozwijamy watek odpornosci ("ocalaly chlopiec")? | Druga sekwencja to stare dane osobiste (np. archiwum matki), "To niemozliwe" znaczy rozpoznanie (AN1 wariant 1; zalezny od RD-K01) | Dwie probki od roznych pacjentow, identyczne (AN1 wariant 2) | Watek odpornosci: sekwencje pokazuja ocalalego (zmiana SC L1196 "zadnego przypadku przezycia") |
| Q-38 | RD-K27 | Jaki plan kostiumow ma Karolina per scena i dzien (sc. 1, sc. 9 w T-6, sc. 10 w T-5, sc. 14 w T0): jeden staly stroj, kostium zmienny w czasie czy plan podany przez wlasciciela? | Jeden staly stroj we wszystkich dniach i scenach (jak regula UAF L25: zielona kurtka na jasnym topie), zapis w arkuszu Karoliny | Plan kostiumow per scena i dzien: osobny stroj dla sc. 1, sc. 9 (T-6), sc. 10 (T-5) i sc. 14 (T0), wpisany do arkusza Karoliny (stroje podaje lub zatwierdza wlasciciel) | Jeden stroj w dniach zwyklych (sc. 1, 9, 10) i osobny stroj tylko w sc. 14 (T0) |
| Q-39 | RD-K28 | Jaki plan stanow mapy PSE na osi T przyjmujemy: wedlug scenariusza (sc. 5: telebimy spokojne, bez zmiany mapy) czy wedlug U03 i U05 (sc. 5: wiecej pomaranczowego; sc. 11: pomarancz i czerwone punkty; sc. 14: prawie cala pomaranczowa) i na ktore dni T? | Obowiazuje SC: w sc. 5 telebimy spokojne i mapa bez zmiany stanu, U03 i U05 do poprawy w osobnym temacie, inserty sc. 11 i 14 wg SC i U05 | Plan stanow wg U05: zielona w sc. 2, wiecej pomaranczowego w sc. 5, pomarancz i kilka czerwonych punktow w sc. 11, prawie cala pomaranczowa z trzema pulsujacymi punktami w sc. 14 | Plan stanow na osi T podaje wlasciciel (tabela: dzien T i stan mapy, niezaleznie od U05 i beatow), wspolny dla sc. 2, 5, 6, 11, 14 |
| Q-40 | RD-K29 | Czy przypis o V. Strand w artykule Dabrowskiego ma miec jedno brzmienie w calym E01, czy zostaja dwa rozne brzmienia w dwoch scenach (sc. 8 i P4)? | Obowiazuje SC: dwa rozne przypisy w dwoch scenach (sc. 8 i P4), insert P4 w U05 poprawiony osobnym tematem na brzmienie SC L889 | Ujednolicic na brzmienie ze sc. 8 ("V. Strand (dane wlasne, niepublikowane)", jak w U05 L77) | Ujednolicic na brzmienie z P4 ("Dane wstepne: V. Strand (materialy niepublikowane)", strona czternasta) |
| Q-41 | RD-K31 | Czy mieszkanie Very i Marka w P2 (ok. 11 lat po przyjezdzie) i w P3 (ok. 25 lat po przyjezdzie) to jedno mieszkanie pokazane w dwoch epokach, czy dwa rozne mieszkania? | To samo mieszkanie w P2 i P3: jedna karta lokacji z dwoma stanami epoki (stale elementy ukladu kuchni i stolu, zmienne elementy wg tekstu SC: P2 krzeselko dzieciece SC L498, P3 plecak przy drzwiach i lodowka SC L637) | Dwa rozne mieszkania: P2 i P3 jako osobne lokacje bez wspolnych stalych elementow | Wlasciciel okresla, ktore stale elementy sa wspolne w obu epokach i co zmienia sie po latach; reszta wg epoki |
| Q-42 | RD-P05 | Czy w jednym klipie Klinga moze mowic kilka osob kolejno (jedna naraz), czy zostaje zasada "jedna osoba na klip"? | Kilku mowcow kolejno w jednym klipie (jak w PROD-002 K04 i K05), zawsze jeden naraz | Jedna kwestia = jeden klip (3-5 s), jak w beatach Flow (P2 sek. 7 poz. 11) | Decyzja po tescie zerowym (np. K05) mierzacym blad przy kilku mowcach (P2 sek. 7 poz. 4) |
| Q-43 | RD-P07 | Jaki typ i czas maja oba czarne ekrany sc. 14 (ciecie czy fade; ile ms)? | Ciecie w czern (bez fade), cisza min. 3 s po ciecie (U06) | Fade do czerni (ARS), czas w ms do ustalenia | Czern tylko na koncu odcinka (srodkowy usuniety, AN1 N-03 wariant 1), typ jak w A lub B |
| Q-44 | RD-P09 | Jaka tolerancje czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL i EN przyjmujemy do osi? | +/- 2 klatki (+/- 83 ms przy 24 fps) dla startu kwestii, tempo 2,8 sl/s | +/- 6 klatek (+/- 250 ms) | Inna wartosc lub tempo podane przez wlasciciela (po tescie zerowym K05) |
| Q-45 | RD-P10 | Wariant i rozdzielczosc: Kling 4.0 (do 30 s, first i last frame, glosy) czy Kling 4.0 Flash (do 20 s, 720p), 1080p czy inna, i jaki budzet prob? | Kling 4.0, 1080p | Kling 4.0: 720p do prob ustawienia i testow, 1080p do klipow finalnych | Kling 4.0 Flash, 720p |
| Q-46 | RD-P12 | Jaka droga uruchomienia Klinga: MCP z konta aplikacji, API Open Platform, czy MCP do testu zerowego i API do serii? | MCP z konta aplikacji (kredyty aplikacji, linki 24 h) | API Open Platform (pakiet Units, klucz, linki 30 dni, webhook) | MCP do testu zerowego, API do serii |
| Q-47 | RD-P13 | Jaki jest kanal i model wydania serialu (platforma, odcinki co tydzien czy calosc, pokaz zamkniety)? | Odcinki co tydzien (po jednym) | Caly serial naraz | Pokaz zamkniety przed publicznym (PL sek. 7 F7) |
| Q-48 | RD-P16 | Jak zapewnic ciaglosc klatek przy Elements: Omni 4.0 z first_frame (jesli test potwierdzi), I2V 4.0 z first_frame bez Elements, czy Omni z Elements i obrazem referencyjnym ostatniej klatki? | Omni 4.0 z Elements i first_frame, jesli test potwierdzi obsluge (nazwy argumentow przez who_am_i, P2 sek. 0) | I2V 4.0 z first_frame (i last_frame), bez Elements | Omni z Elements i refer_image ostatniej klatki zamiast first_frame |
| Q-49 | RD-P17 | Jak realizujemy glos Marty w Scenie 1 (kwestie L08 i L10 przez telefon): profil glosu w klipie, cisza w klipie i glos w montazu, czy glos bez profilu? | Glos z telefonu generowany w klipie z profilem voice (ten sam profil w Scenie 2) | Cisza w oknach L08 i L10 w klipie, glos Marty wstawiony w montazu | Glos generowany bez profilu, podmieniany w montazu |
| Q-50 | RD-P18 | Jak dlugi ma byc insert swetra w Scenie 1: 3 s (jak wygenerowany), 2 s (przyciety) czy usuniety? | 3 s jak wygenerowany klip K03 | Przyciety do 2 s w montazu, reszta sceny przesuwa sie o -1000 ms (P2 P-6) | Insert usuniety |
| Q-51 | RD-P19 | Jakie jest zrodlo muzyki (kompozytor, biblioteka z licencja komercyjna, generator z licencja) dla warstwy montazu? | Kompozytor (muzyka na zamowienie) | Biblioteka z licencja komercyjna | Generator muzyki z licencja |
| Q-52 | RD-P22 | W jakiej ilosci dopuszczamy kadry uzupelniajace spoza scenariusza (limit na sekwencje, na minute ekranowa, czy limit czasu)? | Do jednego kadru bez postaci na sekwencje (scene, blok przeszlosci lub wstawke) | Jeden do dwoch kadrow na minute ekranowa (PROPOZYCJA REZYSERSKA) | Bez limitu liczbowego, limit czasu: kadry uzupelniajace do ustalonego procentu czasu odcinka (procent do podania przez wlasciciela) |
| Q-53 | RD-P23 | Kto zatwierdza kadry uzupelniajace spoza scenariusza: wlasciciel kazdy, wlasciciel katalog a kontrola jakosci pojedyncze, czy operator pakietu te zgodne z tekstem SC? | Wlasciciel zatwierdza kazdy kadr spoza SC pojedynczo | Wlasciciel zatwierdza katalog zasad (typy, rytm), a pojedyncze kadry zgodne z katalogiem przechodza kontrole jakosci wg checklisty (PK-C02) | Operator pakietu zatwierdza kadry wynikajace z SC, wlasciciel tylko te spoza SC |
| Q-54 | RD-P24 | Czy Karolina ma w Scenie 1 plecak (lub torbe)? | Plecak tak (zgodnie z N02), teczka niewidoczna w E01 | Bez plecaka (reka wolna, telefon) | Torba zamiast plecaka |
| Q-55 | RD-P25 | Czy tytul "ZERO" pojawia sie w Scenie 1 (w montazu na K01 w 6000-8000 ms albo na poczatku K02), czy tylko w czolowce odcinka? | Napis "ZERO" w montazu na K01 w 6000-8000 ms (wejscie fade in 6000-6500 ms, stoi 6500-7500 ms, wyjscie 7500-8000 ms wg osi PROD-002 E014-E019) | Bez napisu w Scenie 1; tytul tylko w czolowce odcinka (62 s wg ADR) | Napis "ZERO" na poczatku K02 (po zakonczeniu K01, czyli od 9000 ms osi sceny) |
| Q-56 | RD-P26 | Jaka muzyka w Scenie 1: brak muzyki w calej scenie (tylko ambient), muzyka "ciepla, ambientowa, miejska" w montazu, czy tylko diegetyczna muzyka z kawiarni w montazu? | Brak muzyki w calej Scenie 1: tylko ambient miasta i dzwieki zdarzen (jak regula UAF L50) | Muzyka "ciepla, ambientowa, miejska" (SC L65) dodana w montazu pod klipami jako osobna sciezka | Tylko muzyka diegetyczna z kawiarni, cicho, dolozona w montazu |
| Q-57 | RD-P27 | Ktore narzedzie jest narzedziem produkcyjnym (glownym) dla E01: Kling 4.0, Gemini Omni 1.2 Flash, czy wybor zapada dopiero po tescie zerowym? | Kling 4.0 jest narzedziem produkcyjnym glownym dla calego E01; pliki pakietu i Sceny 1 zostaja pod Kling (kierunek ECHO-037); Gemini Omni 1.2 Flash tylko jako ewentualny backup lub test porownawczy (RD-P20) | Gemini Omni 1.2 Flash jest narzedziem glownym, a Kling 4.0 backupem do dialogow (uklad PL D2 zawezony do dwoch systemow wg ECHO-034); pliki Sceny 1 i pakietu wymagaja wtedy przeliczenia pod Omni | Bez narzedzia glownego do czasu testu zerowego (RD-P20): pliki Sceny 1 zostaja pod Kling (ECHO-037) jako robocze, a wybor narzedzia produkcyjnego wlasciciel zapisuje po obejrzeniu wynikow |
| Q-58 | RD-P28 | Jak zatwierdzamy look serialu (paleta, swiatlo i korekcja barwna na osi T i w epokach): tabela proponowana w pakiecie, referencje looku od wlasciciela, czy dopiero po tescie zerowym? | Wlasciciel akceptuje tabele looku proponowana w pakiecie (segment x T x pora x paleta x swiatlo x grade, z jednym zdaniem EN do promptu; wartosci liczbowe to PROPOZYCJA REZYSERSKA) jako look serialu przed pierwszym wsadem | Wlasciciel dostarcza referencje looku (zdjecia, kadry, opis), a tabela jest do nich dopasowana | Tabela looku jest robocza do testu zerowego (RD-P20); look zatwierdza wlasciciel po obejrzeniu pierwszych klipow |
| Q-H | RD-H01..H05 | Czy potwierdzasz jako kanon pakietu ustalenia archiwalne z ADR (wirus Y; "Adam" jako kryptonim; os Very i Agi i napisy P1-P4; zasiew przyjazni Marta-Aga)? | Tak, wszystkie (wpis ECHO) | Tylko wskazane numery RD-H (podaje wlasciciel) | Nie; traktowac jako material rzedu 4 bez mocy kanonu |

Odpowiedzi nie wywoluja zmian w scenariuszu ani w plikach pakietu: zmiany tresci wykonuje osobny temat poprawek (backup G4, hash G1), a pliki pakietu uzupelnia sie po odpowiedziach (sek. 10).

---

## 10. Powiazania z innymi plikami pakietu i dokumentami

Pliki pakietu produkcyjnego E01 (zlecenia ZERO-PAKIET-001..024; nazwy z zlecen). Stan na runde 3: zatwierdzony jest PK-A01 (commit cbe558f); pozostale pliki pakietu sa w toku, wstrzymane lub w kolejce, wiec ten rejestr nie opiera sie na zadnym pliku pakietu jako zrodle faktow (PK-A01 przejrzano wyrywkowo pod katem spojnosci: T-numery sc. 3-7, ECHO-020, nazwy plikow pakietu; brak sprzecznosci z rejestrem). Kolumna "pozycje rejestru" jest wygenerowana z pol "Wplyw na pakiet i klipy" kart (kontrola mechaniczna w rundzie 3: zbior RD w kazdym wierszu PK = zbior kart z tym PK w polu Wplyw, 0 rozbieznosci; w rundzie 2 byla jedna: RD-P26 i PK-B01, poprawiona w karcie RD-P26).

| Plik pakietu | Plik | Zlecenie | Stan w chwili pisania | Pozycje rejestru, ktore go dotycza | Co plik musi zrobic z odpowiedziami |
|---|---|---|---|---|---|
| PK-A01 | `A01_biblia_serialu.md` | ZERO-PAKIET-001 | zatwierdzony i zacommitowany (commit cbe558f, 2026-11-28 15:19, czyli po rundzie 2 tego rejestru); NIE uzyty jako zrodlo faktow tego rejestru; A01 odsyla do ID zrodlowych, nie do RD (PKA01 L888); RK-34 z A01 to AN1 E01-33, w sek. 2.3 jako punkt bez osobnej decyzji | RD-K02, RD-K03, RD-K04, RD-P01, RD-K23, RD-K06, RD-K14, RD-K26, RD-K11 | zasady narracji i swiata (RD-K01, K02, K03, K04, K14, P01); bez nowych faktow |
| PK-A02 | `A02_przewodnik_wizualny.md` | ZERO-PAKIET-002 | w toku (plik istnieje, nie zatwierdzony; NIE uzyty jako zrodlo tego rejestru) | RD-K18, RD-K12, RD-K15, RD-P08, RD-K28, RD-P25, RD-K31, RD-P28 | palety, epoki, typografia (RD-K12, K15, P08); look serialu (RD-P28); jedna konwencja napisow |
| PK-A03 | `A03_biblia_postaci.md` | ZERO-PAKIET-003 | w toku (plik istnieje, nie zatwierdzony; NIE uzyty jako zrodlo tego rejestru) | RD-K02, RD-K16, RD-K17, RD-K20, RD-K05, RD-K07, RD-K08, RD-K09, RD-K13, RD-K25, RD-K11, RD-K22, RD-K24, RD-P15, RD-P24, RD-K27, RD-K30 | arkusze postaci: wlosy, kostiumy, wiek, epoki, podobienstwo Very i Agi (RD-K02, K16, K17, K20, K22, K24) |
| PK-A04 | `A04_arkusze_glosow.md` | ZERO-PAKIET-004 | w kolejce (plik nie istnieje) | RD-K10, RD-P04, RD-P15, RD-P17 | jezyk, akcent i glos postaci (RD-K10, P04, P15, P17) |
| PK-A05 | `A05_biblia_lokacji.md` | ZERO-PAKIET-005 | w kolejce (plik nie istnieje) | RD-K04, RD-K05, RD-K14, RD-K21, RD-K28, RD-K30, RD-K31 | karty lokacji: pokoj Karoliny, mieszkanie Very i Marka, PSE, BSL-4, Oslo (RD-K15, K21, K31, K04) |
| PK-A06 | `A06_biblia_rekwizytow_i_ciaglosci.md` | ZERO-PAKIET-006 | w kolejce (plik nie istnieje) | RD-K03, RD-K04, RD-K17, RD-K19, RD-K08, RD-K09, RD-K13, RD-K25, RD-K26, RD-K12, RD-K21, RD-K15, RD-P08, RD-P18, RD-P24, RD-K27, RD-K28, RD-K29, RD-K30, RD-K31 | rejestr rekwizytow i tekstow ekranowych (RD-K17, K19, K21, K24, P08, P24) |
| PK-A07 | `A07_biblia_dzwieku.md` | ZERO-PAKIET-007 | w kolejce (plik nie istnieje) | RD-K03, RD-K04, RD-K07, RD-P03, RD-P06, RD-P07, RD-P19, RD-P26 | mapa dzwieku i muzyki w dwoch warstwach (RD-P03, P06, P19) |
| PK-A08 | `A08_przewodnik_promptow_kling.md` | ZERO-PAKIET-008 | w kolejce (plik nie istnieje) | RD-K16, RD-K17, RD-K20, RD-K10, RD-K12, RD-K15, RD-P04, RD-P03, RD-P10, RD-P12, RD-P20, RD-P11, RD-P09, RD-P05, RD-P08, RD-P16, RD-K29, RD-P27, RD-P28 | szablon promptu z zasadami stalymi (RD-K16, K17, P03, P04, P10, P12, P16) |
| PK-A09 | `A09_katalog_ujec_uzupelniajacych_i_przejsc.md` | ZERO-PAKIET-023 | w kolejce (plik nie istnieje) | RD-K18, RD-K23, RD-K19, RD-K14, RD-K26, RD-K24, RD-P11, RD-P21, RD-P22, RD-P23, RD-P06, RD-P07, RD-K28 | typologia kadrow bez postaci i spis przejsc (RD-P21, P22, P23, K18, K19, P07); sek. 6 tego rejestru jako wejscie |
| PK-B01 | `B01_karta_sceny1.md` | ZERO-PAKIET-012 | w kolejce (plik nie istnieje) | RD-P02, RD-P18, RD-K30, RD-P25, RD-P26, RD-P28 | karta Sceny 1 (RD-P02, P18) |
| PK-B03 | `B03_arkusz_dialogow_s1.md` | ZERO-PAKIET-013 | w kolejce (plik nie istnieje) | RD-K02, RD-K10, RD-K08, RD-K13, RD-K25, RD-K22, RD-P04, RD-P09, RD-P02, RD-P05, RD-P17 | tabela kwestii PL i EN (RD-P04, P05, P17) |
| PK-B04 | `B04_arkusz_sygnalow_dzwiekowych_s1.md` | ZERO-PAKIET-014 | w kolejce (plik nie istnieje) | RD-P03, RD-P14, RD-P09, RD-P02, RD-P17, RD-P26 | os dzwiekow w ms (RD-P09, P14, P03) |
| PK-B05 | `B05_arkusz_ciaglosci_s1.md` | ZERO-PAKIET-015 | w kolejce (plik nie istnieje) | RD-K21, RD-P10, RD-P14, RD-P02, RD-P05, RD-P16, RD-P18, RD-P24, RD-K27, RD-K30 | ciaglosc klatek i rekwizytow (RD-P14, P16, P24, K21) |
| PK-B06 | `B06_paczka_referencji_s1.md` | ZERO-PAKIET-016 | w kolejce (plik nie istnieje) | RD-K16, RD-K17, RD-K20, RD-P15, RD-P02, RD-P16, RD-K27 | referencje i Elements (RD-K16, K17, P15) |
| PK-B07 | `B07_kadry_uzupelniajace_i_przejscia_s1.md` | ZERO-PAKIET-024 | w kolejce (plik nie istnieje) | RD-K14, RD-P21, RD-P22, RD-P23, RD-P02 | kadry uzupelniajace Sceny 1 (RD-P21, P22, P23, P02) |
| PK-C01 | `C01_tracker_produkcji.md` | ZERO-PAKIET-017 | w kolejce (plik nie istnieje) | RD-P01, RD-K23, RD-K06, RD-P10, RD-P12, RD-P20, RD-P27 | tracker (decyzje jako zadania, RD wg kolejnosci z sek. 2.2) |
| PK-C02 | `C02_kontrola_jakosci.md` | ZERO-PAKIET-018 | w kolejce (plik nie istnieje) | RD-P03, RD-P14, RD-P09, RD-P23, RD-P05, RD-P26 | kryteria kontroli (RD-P09, P03, P05, P23) |
| PK-C03 | `C03_budzet_i_koszty.md` | ZERO-PAKIET-009 | w kolejce (plik nie istnieje) | RD-P01, RD-P10, RD-P12, RD-P20, RD-P21, RD-P22, RD-P19, RD-P27 | koszt wg RD-P01, P10, P12, P20, P22, P27 |
| PK-C04 | `C04_prawa_i_licencje.md` | ZERO-PAKIET-010 | w kolejce (plik nie istnieje) | RD-K15, RD-P11, RD-P15, RD-P19, RD-P13, RD-P27 | prawa i licencje (RD-K15, P11, P15, P19, P27; temat ECHO-023) |
| PK-D01 | `D01_plan_montazu.md` | ZERO-PAKIET-019 | w kolejce (plik nie istnieje) | RD-P01, RD-K18, RD-K23, RD-K19, RD-K05, RD-K07, RD-K09, RD-P14, RD-P21, RD-P22, RD-P08, RD-P06, RD-P07, RD-K29, RD-P25 | plan montazu (RD-K18, K23, P06, P07, P08) |
| PK-D02 | `D02_plan_polskiego_glosu.md` | ZERO-PAKIET-020 | w kolejce (plik nie istnieje) | RD-K10, RD-P04, RD-P17 | plan polskiego glosu (RD-K10, P04, P17) |
| PK-D03 | `D03_muzyka_grade_eksport.md` | ZERO-PAKIET-021 | w kolejce (plik nie istnieje) | RD-P03, RD-P06, RD-P19, RD-P13, RD-P25, RD-P26, RD-P28 | muzyka, grade i eksport (RD-P03, P06, P13, P19) |
| PK-E02 | `E02_wersje_i_plan_testow.md` | ZERO-PAKIET-022 | w kolejce (plik nie istnieje) | RD-K02, RD-P01, RD-P04, RD-P12, RD-P20, RD-P11, RD-P23, RD-P13, RD-P27 | plan testow: test zerowy i filtry (RD-P20, P11, P14, P09) |
| PK-E01 | `E01_rejestr_decyzji_kanonicznych.md` | ZERO-PAKIET-011 | ten plik | wszystkie | po odpowiedziach: aktualizacja statusow i wpisy ECHO |

Pozostale powiazania:

| Dokument | Powiazanie | Pozycje rejestru |
|---|---|---|
| ZERO-PROD-002 (`scena1_kling.md`; w pakiecie punkt "B02: lista ujec z osia ms") | plik Sceny 1 (K01-K08, 75 s) zamkniety; jego pytania P-1..P-11 sa wlaczone do rejestru (P-7 jako RD-P25, P-8 jako RD-P26, kazde z wlasnymi wariantami) | RD-K16, RD-K17, RD-P02, RD-P03, RD-P04, RD-P05, RD-P08, RD-P09, RD-P10, RD-P12, RD-P14, RD-P15, RD-P16, RD-P17, RD-P18, RD-P19, RD-P20, RD-P21, RD-P22, RD-P24, RD-P25, RD-P26 |
| ZERO-PROD-003 (wersja .txt Sceny 1) | po zamknieciu PROD-002 i po odpowiedziach na pytania Sceny 1; ECHO-038 | RD-P02, P04, P05, P08, P12, P16..P18, P24, P25, P26 |
| ZERO-UJECIA-001..023 (ECHO-044: podzial sekwencji E01 na ujecia; zlecenia w `autobot/zlecenia/`) | pliki zalezne: wykorzystaja odpowiedzi o kolejnosci segmentow, metrazu, kadrach bez postaci i przejsciach; luki w czasie sa tam jawne i nie wypelniane trescia | RD-K18, RD-K23, RD-P01, RD-P21, RD-P22, RD-P23 |
| ZERO-PLAN-002 (dokument zbiorczy pakietu, po fali 3) | korzysta z listy decyzji jako stanu "otwarte decyzje" | wszystkie |
| `scenariusze/` i temat poprawek scenariusza (task 13) | po odpowiedziach: backup (G4), edycja, regeneracja beatow, rozpiski i czytanek (task 14); G1 chroni scenariusze w tematach analizy i pakietu | RD-K02..RD-K31, RD-P01 |
| ZERO-ANALIZA-003 | wejscie rzedu 4 bez formalnego zamkniecia; po zamknieciu i ewentualnych zmianach raportu rejestr wymaga odswiezenia | wszystkie z zrodlem AN3 |
| ZERO-RESEARCH-004 (ECHO-023, warunki komercyjne i filtry) | rozstrzyga BRAK DANYCH o filtrach, prawach do twarzy i glosu | RD-K15, RD-P11, RD-P15, RD-P19 |

---

## 11. Co jeszcze dolozyc (PROPOZYCJE)

Wszystko ponizej to PROPOZYCJA Operatora (nie kanon). Kolumna "Decyzja wlasciciela" mowi, czy pozycja wymaga rozstrzygniecia.

| Nr | Co dolozyc | Uzasadnienie | Decyzja wlasciciela |
|---|---|---|---|
| 1 | Formularz odpowiedzi (lista "RD-xx = litera" z data) i zasada wpisu ECHO po kazdej odpowiedzi | DEC L3: wpis tylko po jednoznacznej odpowiedzi; rejestr latwiej aktualizowac z jednolitym zapisem | nie (technika) |
| 2 | Temat poprawek scenariusza E01 po decyzjach (kolejnosc wg AN1 f1: struktura, os informacji, logika blokow, watki, rytm konca, punktowe, fakty, dokumentacja) | G1-G4; scenariusz zmienia tylko osobny temat po backupie | tak (zlecenie tematu) |
| 3 | Aktualizacja dokumentow produkcyjnych rzedu 4 (U06 przejscia, N01, N02, N08, rozpiska) osobnym tematem po decyzjach | sprzecznosci z SC w RZ-04..RZ-06, RZ-20 powstaly ze starszych wersji scenariusza (AN3 R-20); G6 zabrania zmian w materialach zrodlowych w tym temacie | tak (zlecenie tematu) |
| 4 | Zamkniecie ANALIZA-003 (pytanie 13) i odswiezenie rejestru po zmianach raportu | rejestr opiera sie na raporcie bez formalnego zamkniecia (sek. 0.1) | tak (zgoda na dodatkowe przejscie, ECHO-043 pkt 4) |
| 5 | Oznaczenie jako przestarzalego twierdzenia AN3 sek. 8 (L860-L868) o sladzie Seedance w `autobot/REJESTR_TEMATOW.md` L9, przy zamknieciu ANALIZA-003 | sprawdzenie Operatora 2026-11-28: wpis ANALIZA-003 byl juz poprawiony (RT L15: Kling 4.0; w rundzie 2 wiersz byl w L13; commit 413af0c: 0 trafien "przenoszalnosc na Seedance"), wiec nie ma pozycji do wykonania w REJESTR_TEMATOW; do poprawy zostaje tylko sek. 8 raportu AN3 (poza allowlista, RZ-19) | nie (porzadek) |
| 6 | Macierz zaleznosci decyzji (graf RD -> pliki pakietu) jako osobny diagram | ulatwia wybor kolejnosci odpowiedzi; sek. 2.2 i 6.5 daja zalazek | nie (technika) |
| 7 | Rejestr decyzji E02 i E03 jako osobne tematy po decyzjach E01 | sek. 8 zbiera tylko informacyjnie; ECHO-005 wylacza E03 do odwolania | tak (zakres) |
| 8 | Wlaczenie wynikow RESEARCH-004 (filtry, prawa do twarzy i glosu, licencje) do kart RD-K15, RD-P11, RD-P15, RD-P19 | zamknie BRAK DANYCH o filtrach tresci (G-M22) | nie (po wykonaniu tematu) |
| 9 | Protokol testu zerowego (jeden klip, np. K05): pomiar fps, tempa mowy EN, kilku mowcow, first_frame w Omni 4.0 | odpowiada na BRAK DANYCH G-M5, G-M11, G-M15; zasila RD-P09, RD-P14, RD-P16 | tak (zgoda na koszt, RD-P20) |
| 10 | Dziennik zmian rejestru (wersja, data, hash) po kazdej odpowiedzi | PK-E02 (wersje i hashe); powtarzalne audyty | nie (technika) |
| 11 | Checklista zatwierdzania kadrow uzupelniajacych (zgodnosc z SC, brak nowych faktow, typ z ECHO-041) | zalezy od RD-P23; wejscie dla PK-C02 | tak (RD-P23) |
| 12 | Lista postaci epizodycznych bez arkuszy (Joanna, Beata, Agnieszka, Ela, dyzurna, Marcin glosem, prezenterka, epidemiolog, premier, lekarz z Berlina, rzeczniczka WHO, doktorantka, studentka, pacjent) | AN3 L-01; RD-K22 i RD-K24 dotycza czesci z nich | tak (zakres arkuszy, PK-A03) |
| 13 | Spis tekstow ekranowych z decyzja "w klipie / w montazu" | AN3 L-10; wejscie dla RD-P08 | tak (RD-P08) |

---

## 12. Kontrola zakresu i hashe

- **Pliki zmienione przez Operatora:** wylacznie `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` (nowy plik z allowlisty). Zadnego pliku wejsciowego (`scenariusze/`, `autobot/`, `docs/analiza/`, `docs/research/`, `docs/produkcja/ZERO-PROD-002-*`, `docs/przeglad-2026-11-27/`, uploads, kopia archiwum) nie edytowano.
- **Pliki pomocnicze:** skrypty generujace i weryfikujace (wstawianie cytatow z plikow zrodlowych z kontrola dopasowania, walidacja kart) leza w scratchpadzie sesji (`/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/p011/`), poza repozytorium. Zadne skrypty z archiwum ani z uploadow nie byly uruchamiane.
- **Siec i sekrety:** brak odczytow sieci, kont, kluczy, wywolan API i generowania obrazow, glosow lub wideo; brak sekretow w pliku.
- **Git:** brak polecen zmieniajacych stan (commit, push, add, checkout).
- **Cytaty:** wszystkie cytaty w odwrotnych apostrofach w formie `PLIK Lnn` sa wstawiane skryptem bezposrednio z linii pliku zrodlowego; skrypt przerywa zapis, gdy fragment nie wystepuje w podanej linii. Liczba takich cytatow w tym pliku: 548.
- **Kontrola mechaniczna kart:** kazda karta ma wszystkie pola (typ, zrodla, pytanie, kontekst, trzy warianty A/B/C po dwa plusy i dwa minusy (wyjatek: RD-K08 ma dodatkowo wariant D, neutralny z AN1 D-07), wplyw na pakiet i klipy, zaleznosci, status, kolejnosc); brak pustych komorek; liczba kart: 58 (30 kanonicznych RD-K02..RD-K31 i 28 produktowych RD-P01..RD-P28) plus RD-K01 rozstrzygnieta; numery kolejnosci 1..58 bez powtorzen i luk; dla kazdej pary "X zalezy od Y" (pole zalezy od kart i tabeli 2.2) numer Y jest mniejszy niz numer X (0 naruszen); wiersze indeksu 2.1 i pytania Q w sek. 9: po 58; zbior RD w wierszach sek. 10 = zbior kart z danym PK w polu Wplyw; sek. 6.5 = odwrocenie kolumn "Decyzje zalezne" tabel 6.3 i 6.4 (kontrola skryptem w scratchpadzie, runda 3).
- **Ranking i narzedzie (ECHO-027):** plik nie zawiera rankingu ani rekomendacji wyboru narzedzia lub wariantu; wartosci kosztow i parametrow to dane zatwierdzonych badan z oznaczeniem pewnosci.
- **E03:** poza zakresem (ECHO-005); pojawia sie tylko w sek. 8 jako informacja.

### 12.1 Hashe plikow wejsciowych przed i po pracy

Hashe "przed" policzono `sha256sum` na poczatku pracy (zapis w scratchpadzie), hashe "po" w chwili generowania tej sekcji.

| ID | Plik | SHA-256 przed praca | SHA-256 po pracy | Zgodnosc |
|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` | zgodny |
| MF | `scenariusze/MANIFEST.sha256` | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` | zgodny |
| DEC | `autobot/DECYZJE.md` | `2fcf6e47cc3f0cb1aa7d8b8345cae4a860616e2c0cc7ad32ad8d2e3f969d3866` | `598d7a438b537ac1dc316fe2ee341a83a6125afc2c0a9c4da03598b700d43aab` | ZMIENIONY |
| WT | `autobot/WYBORY_TRWALE.md` | `ee45294c95ca493afaa6ef61a6ba2c4edf0dc53699fbf46d0adff0aa05e97f7b` | `ee45294c95ca493afaa6ef61a6ba2c4edf0dc53699fbf46d0adff0aa05e97f7b` | zgodny |
| SCN | `autobot/SCENARIUSZE.md` | `d4da9697e1428b700f627daaee5a7ce01efdb41499ab4ab1961499738b9aa833` | `0b53bd1801882cdd9bcc065df7a095d330dae6626a7834f659fcd648a6ff1e13` | ZMIENIONY |
| ZL | `autobot/zlecenia/ZERO-PAKIET-011-rejestr-decyzji.md` | `e01a3e97c7474cfab8cd9327b5d37ba54c2e4a2b13967d18c0de386d24ffd306` | `e01a3e97c7474cfab8cd9327b5d37ba54c2e4a2b13967d18c0de386d24ffd306` | zgodny |
| PL | `PLAN_WDROZENIA_ZERO.md` | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` | zgodny |
| AN1 | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` | zgodny |
| AN1T | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md` | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` | zgodny |
| AN2 | `docs/analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/raport.md` | `8bc020602acf7676af78f7c4baace96ee0054a08cf710962383c2b6aca596fcd` | `8bc020602acf7676af78f7c4baace96ee0054a08cf710962383c2b6aca596fcd` | zgodny |
| AN2T | `docs/analiza/ZERO-ANALIZA-002-e02-logika-timing-napiecie/tabela_scen.md` | `209481c8ec979f72c35bd42866c888daad7ae1de0eb7ac3a327bc6dd7d626ee0` | `209481c8ec979f72c35bd42866c888daad7ae1de0eb7ac3a327bc6dd7d626ee0` | zgodny |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | `f5a9a43c127a00d64f3a1889ce390a4808cbc87c864141cef6cf61a7b153dbe1` | `f5a9a43c127a00d64f3a1889ce390a4808cbc87c864141cef6cf61a7b153dbe1` | zgodny |
| AN3T | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | `34cf3a787b4a69ce4d9f0422cac8648596f25b955d0723bb18a37a2cbe47bd66` | `34cf3a787b4a69ce4d9f0422cac8648596f25b955d0723bb18a37a2cbe47bd66` | zgodny |
| PRZ | `docs/przeglad-2026-11-27/decyzje_i_konsultacje.md` | `b797d3e1d1a71a3e7a04b226bed904ebb9bd34166b325cc7352c0b0789bb056f` | `b797d3e1d1a71a3e7a04b226bed904ebb9bd34166b325cc7352c0b0789bb056f` | zgodny |
| R1K | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/kling.md` | `acfa1275f3c927908d6946a81309f452072584132df7e948fbf01ba9d3d019f0` | `acfa1275f3c927908d6946a81309f452072584132df7e948fbf01ba9d3d019f0` | zgodny |
| R2K | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/kling.md` | `a6742ebf2a36c0dab9eea06cadfe5cf6cc31a5ff0e0f843cf3eba3e509ca2671` | `a6742ebf2a36c0dab9eea06cadfe5cf6cc31a5ff0e0f843cf3eba3e509ca2671` | zgodny |
| R3K | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/kling.md` | `7f0058f7e38511cad68e53d2f349c00cac4f726bc8773c7e27d0e170a69ca670` | `7f0058f7e38511cad68e53d2f349c00cac4f726bc8773c7e27d0e170a69ca670` | zgodny |
| R5 | `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` | zgodny |
| R8 | `docs/research/ZERO-RESEARCH-008-omni-vs-kling-jakosc/omni_vs_kling.md` | `d5f4a5b558c94a9e1d3b5860fd7700b913fa5650c1160679509b5dd1940afbc3` | `d5f4a5b558c94a9e1d3b5860fd7700b913fa5650c1160679509b5dd1940afbc3` | zgodny |
| P2 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` | zgodny |
| HO | `A0/ZERO_HANDOFF_2026-10-11.md` | `3440280c454cb911328fdbb5e109ff2e2796fddb65bcf366a51c5db8f039d713` | `3440280c454cb911328fdbb5e109ff2e2796fddb65bcf366a51c5db8f039d713` | zgodny |
| ADR | `A/ZERO_produkcja_flow/ZERO_decyzje_rewizja.md` | (nie liczony przed praca) | `97e2508fd3298463ffd8056977514e5ec454e5590a9ff9552e6bab4663f08b33` | n/d |
| ARS | `A/ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` | (nie liczony przed praca) | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` | n/d |
| N01 | `A/ZERO_E01_produkcja/01_nota_rezyserska.md` | (nie liczony przed praca) | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` | n/d |
| N02 | `A/ZERO_E01_produkcja/02_charakterystyki_postaci.md` | (nie liczony przed praca) | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` | n/d |
| N08 | `A/ZERO_E01_produkcja/08_noty_techniczne.md` | (nie liczony przed praca) | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` | n/d |
| U03 | `U/4582ead6-03_opisy_wizualne_scen.md` | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` | zgodny |
| U04 | `U/8d6c4388-04_dzwiek_i_muzyka.md` | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` | zgodny |
| U05 | `U/d029e8a1-05_inserty_closeup.md` | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` | zgodny |
| U06 | `U/4f2b6ba0-06_przejscia_scen.md` | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` | zgodny |
| U07 | `U/758ebb13-07_podtekst_dialogowy.md` | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` | zgodny |
| UKS | `U/85b2d98d-ZERO_konsultacja_scenariuszowa.md` | `147a2ac66f5d212b2672840b6266b483e2ac4d85af1a06bf7de44550de89ab22` | `147a2ac66f5d212b2672840b6266b483e2ac4d85af1a06bf7de44550de89ab22` | zgodny |
| UAF | `U/ee92a910-ZERO_instrukcje_dla_agenta_Flow.md` | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` | zgodny |
| UIF | `U/9db824e4-ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` | zgodny |
| UAB | `U/949ae02c-ZERO_metoda_AB_montaz.md` | `adfc08d896d22cdfdabe9bb949dd6db80febb4c5ee871270e39e75ed2bdd46c4` | `adfc08d896d22cdfdabe9bb949dd6db80febb4c5ee871270e39e75ed2bdd46c4` | zgodny |
| UVK | `U/618926d1-ZERO_porownanie_Veo_vs_Kling.md` | `4159997a99842772df9f75af5bc242c183e74cd6fcc04515ae58f92653e71b2b` | `4159997a99842772df9f75af5bc242c183e74cd6fcc04515ae58f92653e71b2b` | zgodny |
| RT | `autobot/REJESTR_TEMATOW.md` | (nie liczony przed praca rundy 1; odczyt rundy 2: `d553bab00ab694b232876498369ac5e35eb3bc91de1bb1c3430d95b2cf7770cb`) | `082db084bf300ca8ccc8b976ccadef0cceda75e55b3a2fcd6606c5ed9e8a7cbb` | n/d (plik procesu zmienia Orkiestrator; hash z odczytu rundy 3) |
| PKA01 | `docs/produkcja/pakiet/A01_biblia_serialu.md` | (nie liczony przed praca rundy 1; plik zatwierdzony po rundzie 2) | `c336c7ed79a7731e9f8872db5982fc0625e73a2649f1069453ffd427ea29d684` | n/d (odczyt rundy 3, plik zatwierdzonego pakietu) |

- `autobot/DECYZJE.md` zmienil sie w trakcie pracy (z `2fcf6e47cc3f...` na `2ea28a132ea0...`): Orkiestrator dopisal ECHO-043 (commit `5552923`) i ECHO-044 (commit `afdf4d3`); Operator nie edytowal tego pliku. Tresc ECHO-001..ECHO-042 uzyta w rejestrze nie zmienila sie; ECHO-043 i ECHO-044 odczytano po zmianie (sek. 1.2). Runda 2: plik zmienil sie ponownie (z `2ea28a132ea0...` na `598d7a438b53...`): Orkiestrator dopisal ECHO-045 (commit `1e583f0`); Operator nie edytowal tego pliku; tresc ECHO-001..044 uzyta w rejestrze nie zmienila sie, ECHO-045 odczytano i ujeto w sek. 1.2.
- `autobot/SCENARIUSZE.md` zmienil sie w trakcie pracy (z `d4da9697e142...` na `0b53bd180188...`): Orkiestrator dopisal sekcje tematow ZERO-UJECIA (ECHO-044, S-J1..S-J6); definicje S-D1..S-D7, S-U8, S-U9 uzyte jako kryteria rejestru nie zmienily sie (sprawdzone). Operator nie edytowal tego pliku.


### 12.2 Zgloszenia poza allowlista (do Orkiestratora; nie wykonywane przez Operatora)

- Twierdzenie AN3 sek. 8 (L860-L868), ze `autobot/REJESTR_TEMATOW.md` L9 nadal opisuje ANALIZE-003 przez Seedance, jest przestarzale (sprawdzone 2026-11-28, RZ-19): wpis jest w L15 (w rundzie 2: L13; Orkiestrator dodal wiersze do rejestru tematow) z tekstem Kling 4.0, a L9 to wiersz PAKIET-002; po stronie Orkiestratora nie ma korekty do wykonania. Sek. 8 raportu AN3 wymaga oznaczenia jako przestarzalej przy jego zamknieciu (poza allowlista).
- `autobot/WYBORY_TRWALE.md` jest starszy niz ECHO-022, ECHO-042, ECHO-043 (granice niepotwierdzone, pula 2, model Opus; RZ-17, RZ-18).
- Raport ANALIZA-003 jest niezacommitowany i niezamkniety formalnie; rejestr wymaga odswiezenia po jego zamknieciu.

### 12.3 Wykaz BRAK DANYCH uzytych w pliku

fps Klinga 4.0 (G-M15); limit dlugosci pola promptu (G-M16); polski jako jezyk mowy oficjalnie (G-M8) i jakosc polskiej mowy, akcent (G-M10); first_frame w Omni 4.0 (G-M5); limit liczby mowcow w klipie (G-M11); wplyw polskiej probki glosu na mowe (G-M7); skutecznosc sterowania ruchem kamery z promptu (G-M19); czytelnosc tekstu w obrazie (RD-P08); filtry tresci i realistyczne twarze dla scen tego odcinka (G-M22; RD-P11, RD-P15); zrodla muzyki i licencje (RD-P19); dlugosc przenikania DISSOLVE i czasy mostow dzwiekowych w ms (sek. 6.4); kanal wydania (RD-P13); poziomy i czas wejscia muzyki Sceny 1 wzgledem dialogu i ambientu w ms (RD-P26); czytelnosc przypisu w obrazie (RD-K29); wplyw opisu palety i swiatla w prompcie Klinga na wynik (RD-P28; wyszukanie hasel palet, grading, colour, kolorystyk, korekcj w badaniach nie zwrocilo trafien).

### 12.4 Poprawki rundy 2 (werdykt NAPRAW Final Control; tylko wskazany zakres)

| Zarzut | Co poprawiono | Gdzie |
|---|---|---|
| E-1-1 (cztery decyzje AN3 [KANON, lekki] bez kart) | dodano karty RD-K27 (R-08 plan kostiumow Karoliny), RD-K28 (R-50 plan stanow mapy PSE na osi T), RD-K29 (R-54 brzmienie przypisu), RD-K30 (R-62 dzien sc. 1-2); wiersze w indeksie 2.1, w kolejnosci 2.2 i pytania ABC Q w sek. 9; mapowanie wszystkich pol Decyzja AN3 w 2.3 (rowniez R-67 -> RD-P08); nowe rozbieznosci RZ-23, RZ-24, RZ-26 | sek. 2, 3, 7, 9 |
| E-1-2 (P-7 i P-8 bez wariantow ABC) | dodano karty RD-P25 (napis ZERO w Scenie 1: warianty A/B/C z PROD-002 P-7) i RD-P26 (muzyka Sceny 1: A brak muzyki, B muzyka w montazu, C diegetyczna, wg PROD-002 P-8); mapowanie P-7 -> RD-P25, P-8 -> RD-P26; RD-P08 i RD-P03 odsylaja do nich; rozbieznosc RZ-25 | sek. 2.3, 4, 7, 9 |
| E-1-3 (nieprawdziwe twierdzenie o REJESTR_TEMATOW L9) | usunieto twierdzenie i pozycje robocza; RZ-19, ECHO-037 (sek. 1.1), poz. 5 sek. 11 i sek. 12.2 opisuja stan sprawdzony 2026-11-28 (RT L13, od rundy 3 L15 = Kling 4.0; commit 413af0c: 0 trafien) i oznaczaja sek. 8 raportu AN3 jako przestarzala | sek. 1.1, 7, 11, 12.2 |
| E-1-4 (kolejnosc nie wynikala z zaleznosci) | kolejnosc (wtedy 1..55, od rundy 3 1..58) wyliczona jako sortowanie topologiczne pola "zalezy od"; skala E1-E4 zastapiona poziomem zaleznosci; usunieto dwa cykle w polach zalezy od (RD-K16 i RD-P15 oraz RD-K12 i RD-P08: zostal jeden kierunek, RD-P15 po RD-K16 i RD-P08 po RD-K12) i dwie niespojnosci blokuje/zalezy (RD-K04 i RD-K15, RD-K02 i RD-K10); przenumerowano Q-01..Q-55 (od rundy 3: Q-01..Q-58); pole zalezy od w kartach i w tabeli 2.2 jest generowane z jednej listy; 0 naruszen | sek. 0.4, 2.1, 2.2, 3, 4, 6, 9 |

### 12.5 Poprawki rundy 3 (werdykt NAPRAW Final Control; tylko wskazany zakres)

| Zarzut | Co poprawiono | Gdzie |
|---|---|---|
| E-2-1 (bledny odstep "cztery dni pozniej" w RD-K04) | Kontekst RD-K04: zdanie zastapione odstepami liczonymi z naglowkow T w SC: T-14 do wstawki T-10 = 4 dni (SC L289, L351, L360), do sc. 4 (T-9) = 5 dni (SC L294, L318), do sc. 7 (T-7) = 7 dni (SC L767, L791); odnosnik do AN1 E01-13 (4 dni ogniska, 5 dni przypadki w Warszawie, AN1 L200) | sek. 3 (RD-K04) |
| E-2-2 (mapowanie E01-27 i N-10) | sek. 2.3: E01-27 -> RD-K29, N-10 -> RD-K30 (poprzednio RD-P08 i RD-K23); RD-K29 i RD-K30 maja AN1 E01-27 i AN1 N-10 w polu zrodel, w kontekscie (cytaty AN1 L284-L286 i L362; warianty AN1 odniesione do wariantow kart) i w indeksie 2.1 | sek. 2.1, 2.3, 3 (RD-K29, RD-K30) |
| E-2-3 (PL D2 i PRZ pyt. 8 bez pytania ABC o narzedzie) | dodano karte RD-P27 (narzedzie produkcyjne: warianty A Kling 4.0 glowny, B Gemini Omni 1.2 Flash glowny z Klingiem jako backup, C wybor po tescie zerowym; dane badan bez rankingu, ECHO-027; rozbieznosc PL L118 vs DEC L43 opisana w karcie i w RZ-19); mapowanie D2 -> RD-P27 i RD-P20 (zakres testu), PRZ pyt. 8 -> RD-P27; RD-P20 odsyla do RD-P27 | sek. 2.1-2.3, 4, 7, 9 |
| E-2-4 (AN3 L-02 i L-03 bez kart) | dodano RD-K31 (L-02: mieszkanie Very i Marka w dwoch epokach; czesc o pokoju i mieszkaniu Karoliny zostaje w RD-K21, ktora ma teraz L-02 w zrodlach) i RD-P28 (L-03: look serialu); nowy akapit mapowania AN3 L-01..L-17 w sek. 2.3 (wszystkie luki z oznaczeniem [KANON] lub [PRODUKT]; L-12 i L-16 to [TECH]) | sek. 2.1-2.3, 3, 4, 9 |
| E-2-5 (niespojnosc sek. 10 i 6.5 z deklaracja generowania) | sek. 10: skrypt porownal zbior RD w wierszach PK ze zbiorem kart z PK w polu Wplyw; jedna rozbieznosc (RD-P26 i PK-B01) poprawiona w karcie RD-P26 (dopisano PK-B01), dodane pozycje trzech nowych kart; po poprawce 0 rozbieznosci. Sek. 6.5 wygenerowana z kolumn "Decyzje zalezne" tabel 6.3 i 6.4: do KB-11, KB-18, KB-19, KB-20 dopisano RD-P22 i RD-P23, do PR-11 dopisano RD-K19; pary, ktorych kolumny nie zawieraly (RD-P07 -> PR-02, RD-P11 -> KB-16), zniknely z 6.5; tabela ma teraz wszystkie decyzje z kolumn | sek. 4 (RD-P26), 6.3-6.5, 10 |
| E-2-6 (pytanie RD-K08 obiecuje "bez zmian", a warianty A-C nie) | dodano wariant D (neutralny: E01 bez zmian, z AN1 D-07 wariant D) w karcie RD-K08; Q-09 i wstep sek. 9 opisuja wyjatek (cztery warianty); pytanie bez zmian | sek. 3 (RD-K08), 9 |
| zmiany wymuszone stanem plikow (poza zarzutami) | (a) numeracja kolejnosci i Q po dodaniu trzech pozycji (1..58); (b) `autobot/REJESTR_TEMATOW.md` zmienil sie po rundzie 2 (hash `082db084...`, wiersz ANALIZA-003 w L15 zamiast L13): cytaty `RT L15` i opisy w sek. 0.2, 1.1, 7, 11, 12 zaktualizowane; (c) PK-A01 zostal zatwierdzony i zacommitowany (cbe558f): stan w sek. 10, wpis PKA01 w sek. 0.2 i 12.1, przeglad wyrywkowy spojnosci; zadne karty poza wskazanymi nie zostaly zmienione tresciowo | sek. 0.2, 1.1, 7, 10, 11, 12 |

*Koniec pliku.*
