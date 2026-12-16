# A07 — Biblia dzwieku E01 ADAM (narzedzie docelowe: Seedance 2.5)

> **ZERO-DOC-12/R1** · Głos przypisz do postaci i języka w każdej kwestii. Porównaj oryginał z EN, oddechy, akcent i granice widocznej mowy. Szept norweski pozostaje. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


| Pole | Wartosc |
|---|---|
| ID tematu | ZERO-PAKIET-007-biblia-dzwieku (pozycja A07 pakietu, fundament serialu, fala 1; zlecenie: `autobot/zlecenia/ZERO-PAKIET-007-biblia-dzwieku.md`) |
| Data | 2026-11-28 (data zlecenia i pierwszej wersji pliku); ostatnia poprawka: 2026-12-03 |
| Rola, runda, model | Operator, runda 5 z 5 (wznowienie od rundy 4 wg ECHO-048, pkt 15A; licznik rund nie jest resetowany), Sonnet 5.5 (ECHO-042); zmiany rund 4 i 5: sekcja 20 |
| Zakres | Odcinek E01 (E03 poza zakresem, ECHO-005). Filozofia dzwieku i regula warstw (klip a montaz), granice Seedance 2.5 co do dzwieku, tlo dzwiekowe lokacji i segmentow, lista efektow (foley), mapa muzyczna i motywy (opis do licencjonowania), cisze (S3, S6, S10, S12) z dlugosciami, zasady poziomow i miksu, szczegolowe tlo Sceny 1 (warstwy, poziomy, ms i klatki), sekcja "Kadry bez postaci i przejscia" w dziedzinie dzwieku. Szczegolowo na poziomie ujec i ms tylko Scena 1; pozostale sceny tylko w zakresie wymaganym przez ta pozycje (nie sa rozpisane ujecie po ujeciu). |
| Status wytworu | Specyfikacja (opisy, tabele, brief muzyczny, frazy do promptow jako PROPOZYCJA). Niczego nie wygenerowano: zadnych obrazow, glosow, dzwiekow ani wideo; nie wywolano API ani MCP; zadnych odczytow sieci, kont ani kluczy. |
| Narzedzie docelowe | Seedance 2.5 wg decyzji wlasciciela ECHO-048 (pkt 16A): prompt po angielsku, klip 4-30 s, do 30 obrazow referencyjnych, 24 fps (1 klatka = 41,667 ms). Wytyczna wezla do ECHO-048 dodaje: glos polski spoza modelu; `DECYZJE L54` zastrzega przy tym `zakres mowy/dzwieku (pytanie wlasciciela o ElevenLabs i lip-sync, 2026-12-03) NIE jest decyzja`, wiec zadna regula dzwieku w tym pliku nie opiera sie na tym zalozeniu (Q7). Kling jest tylko historycznym zrodlem w wejsciach (plik Sceny 1 `P002`); twierdzen o mozliwosciach Klinga ten plik nie zawiera (RD-15 cytuje zapisy `A01` i `DECYZJE`, RD-16 zapis `P002` i badanie `R003 sek. 4`). Sprzecznosc ECHO-037 i ECHO-048: RD-15. Plik nie wybiera ani nie rekomenduje narzedzia, wariantu (2.5 albo 2.5 flash), rozdzielczosci ani drogi uruchomienia (ECHO-027); to decyzje wlasciciela. |

> **Zasada pliku.** Plik nie dopisuje faktow kanonu. Kazda informacja kanoniczna ma zrodlo (plik i linia). Wszystko "od rezysera" ma etykiete **PROPOZYCJA REZYSERSKA**. Decyzje wlasciciela (kanon, produkt) sa wylacznie pytaniami ABC (sekcja 17). Gdzie zrodla sie roznia, zapisane sa dwa cytaty bez rozstrzygniecia (sekcja 15). Kanon dialogow bez zmian (G2); ten plik nie zawiera zadnej kwestii dialogowej poza doslownymi cytatami z SC.

> **Zastrzezenie nadrzedne (precyzja).** Czasy w ms i klatkach w tym pliku (szczegolnie w sekcji 13) to **plan i kryterium kontroli, a nie gwarancja generatora**. Zatwierdzone badania nie podaja parametru, ktory kazalby Seedance 2.5 umiescic zdarzenie dzwiekowe w zadanej milisekundzie (`R003 sek. 4`: parametry zadania to tekst promptu, obrazy, wideo i audio referencyjne, dlugosc w sekundach, `seed` i inne bez parametru czasu zdarzenia; `seed` daje tylko `similar results`; `DECYZJE L42` `zadne dzis dostepne narzedzie wideo nie gwarantuje trafienia w milisekunde`). Dlatego sygnaly krytyczne dla synchronizacji sa dokladane lub korygowane w montazu.

---

## 1. Legenda oznaczen i konwencje

| Oznaczenie | Znaczenie |
|---|---|
| **PROPOZYCJA REZYSERSKA** | Element "od rezysera" spoza scenariusza E01: dlugosci ciszy, poziomy, rytm beepu, mosty dzwiekowe, warstwy dodatkowe, opisy muzyki, frazy EN do promptow. Nie jest kanonem (G2, G3); wymaga akceptacji wlasciciela. |
| **BRAK DANYCH** | Zrodla i zatwierdzone badania milcza. Przy wpisie podane, gdzie szukano i jak sprawdzic. |
| **ROZBIEZNOSC ZRODEL** (RD-nn) | Dwa zrodla mowia co innego: dwa cytaty z lokalizacja (sekcja 15), bez rozstrzygniecia. Obowiazuje scenariusz E01 (rzad 1), potem decyzje wlasciciela (ECHO), potem ANALIZA-003 i dokumenty produkcyjne (rzad 4). |
| **NIEPOTWIERDZONE** | Wpis rzedu 4 (opinia, test, relacja) albo twierdzenie dokumentu produkcyjnego nieweryfikowane w rzedzie 1. |
| **ZALOZENIE** | Przyjete na potrzeby planu, do zmierzenia odsluchem lub miernikiem (np. poziomy dB z sek. 11). |
| **[SC] / [R4] / [PROP]** | Status wpisu: [SC] = wynika z tekstu scenariusza E01 (rzad 1); [R4] = jest tylko w materialach produkcyjnych (rzad 4); [PROP] = propozycja rezyserska spoza zrodel. |
| **K / M / K+M** | Gdzie dzwiek powstaje: **K** = generowany w klipie (z promptu, przez Seedance 2.5); **M** = dokladany lub korygowany w montazu; **K+M** = model daje wersje wyjsciowa, montaz koryguje lub uzupelnia. |
| **dB** | Poziom wzgledny w montazie: dialog = 0 dB (odniesienie, `P002 sek. 4.0`); wartosci ujemne = ciszej od dialogu. Nie sa to wartosci przekazywane modelowi. |

**Prefiksy ID tego pliku:** `FD-nn` filozofia i zasady (sek. 3); `RW-nn` podzial warstw klip a montaz (sek. 4); `GD-nn` granice Seedance 2.5 co do dzwieku (sek. 5); `ML-nn` tlo lokacji (6.1); `FX-nn` efekty (7); `TM-nn` motywy (9); `CS-nn` cisze (10); `PM-nn` poziomy i miks (11); `S1-Wn` warstwy Sceny 1 (13.2); `S1-Zn` zdarzenia dzwiekowe Sceny 1 (13.3); `S1-Dn` dodatki Sceny 1 (13.6); `Z-n` punkty warstwy muzycznej Zero Day (8.2); `MU-nn` zasady muzyki (8.3); `KQ-nn` kontrola dzwieku po klipie (12); `KZ-nn` zasady kadrow bez postaci (14.1); `KD-nn` kadry bez postaci (14.2); `PD-nn` przejscia (14.3); `RD-nn` rozbieznosci (15); `BD-nn` brak danych (16); `ZERO-PAKIET-007-Qn` pytania ABC (17). **ID cudze (nie definiowane tutaj):** `ZS-nn`, `GM-nn`, `KB-nn`, `KP-nn`, `PR-nn`, `RK-nn` i numery `Nr` segmentow z `A01_biblia_serialu.md`; `Kn` (klipy) i `Enn`/`L0n` (zdarzenia i kwestie) z `P002`; `R-nn`, `L-nn` i `Qn` z raportu ANALIZA-003 (`Qn` zawsze z przedrostkiem `AN3`); `UJECIA-nnn` = tematy podzialu na ujecia (zlecenia `autobot/zlecenia/ZERO-UJECIA-nnn-*.md`); `ECHO-nnn` z `autobot/DECYZJE.md`.

**Skroty uzywane w tekscie.** `SC`, `U03`..`U06`, `ARCH-nn`, `UAF`, `F1`, `AHO`, `ARS`, `P002`, `AN1`, `AN3`, `AN3T`, `A01`, `BPn`, `BSn`, `BWn`, `BZD`, `R001`, `R002`, `R003`, `R005`, `DECYZJE`, `WYBORY`, `SCEN`, `ZLEC`, `MF` = pliki z tabeli w sekcji 2. **Slowa i skroty z dziedziny:** K/M/K+M, dB, [SC]/[R4]/[PROP] (tabela wyzej); `T2V` = tekst do wideo (tylko tekst promptu), `I2V` = obraz do wideo (klatka startowa `first_frame`, ewentualnie `last_frame`); `SFX` = efekt dzwiekowy; `foley` = efekty dzwiekowe odtwarzajace ruchy i rekwizyty; `room tone` = cichy podklad dzwiekowy samego pomieszczenia; `bed` = ciagly podklad dzwiekowy pod kilkoma klipami; `J-cut` i `L-cut` = patrz sek. 14.1 (Definicje); `SOUND BRIDGE EKG` = most dzwiekowy beepu monitora EKG (EKG = elektrokardiogram; monitor w S12), patrz sek. 14.1; `ms` = milisekunda; `fps` = klatki na sekunde; `LUFS` = jednostka glosnosci programu (wartosc docelowa: BD-03); `ABC` = format pytania z wariantami A, B, C (sek. 17); `G2`, `G3` = granice z `WYBORY`; `PSE` (`SC L127`), `OIT` (`SC L1049`), `ESA` (`SC L1187`), `WHO` (`SC L1166`) = nazwy instytucji i miejsc z scenariusza; `BSL-4` = `BIOSAFETY LEVEL 4` (`SC L258`); `TV` = telewizja; `TM-nn` = motywy (sek. 9); `A02`..`A06`, `A08`, `A09`, `B01`, `B03`, `B04`, `B05`, `B07`, `C01`..`C04`, `D01`..`D03` = pliki pakietu o tych prefiksach nazw z sekcji 18; `[GRAF]` = element graficzny lub napis dodany w montazu, nie z modelu (`A01 ZS-07`, `A01 GM-15`); `P-n` = numer pytania ABC w `P002 sek. 8.2` (P-1 metraz Sceny 1, P-2 jezyk mowy, P-4 glos Marty, P-10 tolerancja startu kwestii); `U2`, `U6` = numery ujec 2 i 6 w rozpisce sekundowej `ARS` (jak w `P002`); `PCM` = nieskompresowany zapis dzwieku (nazwa formatu z badan); `MB` = megabajt.

**Segmenty odcinka** (jak w `A01 sek. 3.1`): `S1`-`S15` sceny; `P1`-`P4` bloki przeszlosci; `W-10`, `W-7`, `W-5`, `W-1` wstawki medialne (liczba = dzien T minus).

**Konwencja cytatow.** `AN3 R-nn` i `AN3 L-nn` oznaczaja ID pozycji raportu ANALIZA-003 (nie numer linii). `SKROT Lnn` + fragment w odwroconych apostrofach = doslowny fragment linii nn pliku o tym skrocie (numer linii pliku, nie sceny). `R001`, `R002`, `R003` = pliki `seedance.md` zatwierdzonych badan (cytowane wg sekcji lub numeru pola: R002 ma tabele pol 1-9 i sekcje `Uzasadnienie pol` z tym samym numerowaniem, R003 sekcje 0-11, R001 `Tabela modeli` i `Rachunek kosztu`); `R005` = zestawienie zbiorcze (wg tabeli i sekcji). Cytaty kanonu zachowuja diakrytyki; tekst roboczy jest bez diakrytykow (styl repozytorium); frazy do wklejenia w prompty sa po angielsku. Sciezki: `A/` = `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/` (kopia archiwum, tylko odczyt); sciezki bez prefiksu = repozytorium.

---

## 2. Zrodla (pliki wejsciowe z SHA-256) i hierarchia

Hierarchia przy sprzecznosci (zlecenie): scenariusz E01 (rzad 1) > decyzje wlasciciela ECHO (rzad 2) > raport ANALIZA-003 i dokumenty produkcyjne (rzad 4). Sprzecznosci zapisano jawnie, nie rozstrzygnieto. Z plikow pakietu zrodlem tego dokumentu jest tylko `A01_biblia_serialu.md`; inne pliki katalogu `docs/produkcja/pakiet/` nie sa tu zrodlem faktow (sekcja 18 podaje tylko ich sciezki). Zatwierdzone badania Seedance (R001, R002, R003) i zestawienie zbiorcze R005 sa jedyna podstawa twierdzen o mozliwosciach Seedance 2.5; wpisy rzedu 4 wewnatrz badan to NIEPOTWIERDZONE. Dokumenty narzedziowe Flow i Veo (UAF, F1) opisuja inne narzedzia niz Seedance 2.5 i sluza wylacznie jako opis intencji dzwiekowej (rzad 4). `A01` i `P002` zostaly napisane pod Klinga 4.0; ten plik przejmuje z nich tylko tresc niezalezna od narzedzia (ID zasad, kadrow i przejsc; zdarzenia i czasy Sceny 1 w ms), a roznice zapisuje jako RD-15 i RD-16. Rzad pliku `AHO` (stan na 8.06.2026): `A01` przyjmuje 4; `autobot/00_PUNKT_STARTOWY.md` wymienia handoff z 2026-10-11 w rzedzie 2 — dla tego pliku nie rozstrzygam i nie opieram na nim zadnego faktu kanonicznego (tylko potwierdza regule produkcyjna "bez muzyki w klipach").

Decyzje ECHO uwzglednione (kazdy numer sprawdzony w `autobot/DECYZJE.md`): 003 (propozycje nowych brzmien tylko w oznaczonych miejscach), 005 (zakres E01), 008 (wymog dzwieku z modelu nie uchyla zasady bez muzyki w klipach; ostateczna regula audio nalezy do wlasciciela), 020 (wiedza widza o Verze i Adze nie zmienia zadnej pozycji dzwiekowej), 027 (brak rankingu i wyboru narzedzia), 030 i 031 (w zestawieniach tylko systemy w grze; ten plik nie opisuje innych narzedzi), 036 (ms jako plan), 037 i 048 (narzedzie docelowe; RD-15), 039 i 040 (pakiet, szczegoly tylko Sceny 1), 041 (sekcja 14), 042 (model), 045 (E01 jest podstawa produkcji; decyzje kanoniczne otwarte), 046 (pliki scen maja os w ms; ten plik nie jest plikiem sceny), 047 (warstwa wykonania aktorskiego: wymowa, akcent, tembr, mimika dotyczy plikow scen i tematow `UJECIA`; ten plik opisuje dzwiek i miks, nie wykonanie aktorskie).

SHA-256 policzone `sha256sum` 2026-12-03 przed poprawkami rundy 5 i ponownie po ich zakonczeniu (sekcja 20).

| Skrot | Plik (tylko odczyt) | SHA-256 | Rzad | Czytano / uzycie |
|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` | 1 | w calosci; rozstrzyga tresc; hash zgodny z MF |
| MF | `scenariusze/MANIFEST.sha256` | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` | kontrola | kontrola hasha SC |
| DECYZJE | `autobot/DECYZJE.md` | `ab5e996342eeec12b140e6bafc550de9ed73349be6a33e0ab8517d80db32cf1e` | 2 | w calosci; stosowane: ECHO z listy wyzej |
| WYBORY | `autobot/WYBORY_TRWALE.md` | `ee45294c95ca493afaa6ef61a6ba2c4edf0dc53699fbf46d0adff0aa05e97f7b` | granice | G1-G7 |
| SCEN | `autobot/SCENARIUSZE.md` | `d5212212efa6f38b819cc747b608f586b38f4fe17796a651088bcbc684230f4b` | kryteria | sekcje S-D1..S-D7 |
| ZLEC | `autobot/zlecenia/ZERO-PAKIET-007-biblia-dzwieku.md` | `92601368ba5a47c1dd7992956c49916ba37166fc1f9a2a58f238c591c393fe71` | zlecenie | obowiazujace zlecenie tego tematu |
| A01 | `docs/produkcja/pakiet/A01_biblia_serialu.md` | `c336c7ed79a7731e9f8872db5982fc0625e73a2649f1069453ffd427ea29d684` | pakiet (fundament) | ID zasad (ZS, GM), kadrow (KB, KP), przejsc (PR), segmentow; sek. 2, 3.1, 7 |
| P002 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` | produkt | sek. 1, 4 (os czasu, ID zdarzen E001-E118), 5 (prompty), 6, 7 |
| AN1 | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` | 4 | wyszukiwanie "cisz", "muzyk", "dzwi" (jedyny cytat: L654, tabela proporcji czasu) |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | `7980fb904f81d075754cf4795d1fc18893126e766179406a032672ffb04d4e3d` | 4 | rozbieznosci R-21..R-25, R-27, R-43, R-55, R-57; luki L-08, L-09, L-11 |
| AN3T | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | `e55166baa68c5dcad4e0a87efb50fe32c598a6f1b5912b75ca33f6441211e124` | 4 | wiersze R-21..R-27, R-43, R-55, R-57 |
| R001 | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/seedance.md` | `8b96637c192a59720af293fada9c31fb811b73c4c79f88710f3ea10bb21a75a0` | badanie zatw. | `Tabela modeli` (dlugosc 4-30 s), `Rachunek kosztu` (24 fps), `Audio, warianty i inne roznice cen` |
| R002 | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/seedance.md` | `7eb598b6da6a9eed173ca113ef64f93eec5048ded4d38d01fb3a020ab1ccf7dd` | badanie zatw. (rz.4 wewnatrz = NIEPOTWIERDZONE) | tabela pol 1-9 i `Uzasadnienie pol` 1-8 (audio, jezyki, lip-sync, muzyka, wejscie audio, eksport, tryby) |
| R003 | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/seedance.md` | `534edcb5f8c6e10c9ada819300b4ebcf5e6d7623db80255bd5a97ef5d8726239` | badanie zatw. | sek. 2 (wynik, `video_url` 24 h), sek. 4 (zakres API: audio, dlugosc, seed, przedluzanie, tryby) |
| R005 | `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` | badanie zatw. | sek. 2A i 2B (wiersze Seedance 2.5 i 2.5 flash), sek. 3 (tabela 2), sek. 4.1 (tabela 3b), sek. 5.2 (luki) |
| ARCH-01 | `A/ZERO_E01_produkcja/01_nota_rezyserska.md` | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` | 4 | w calosci |
| U03 | `A/ZERO_E01_produkcja/03_opisy_wizualne_scen.md` | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` | 4 | sekcja Sceny 14 (L104-116) |
| U04 | `A/ZERO_E01_produkcja/04_dzwiek_i_muzyka.md` | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` | 4 | w calosci; glowne zrodlo rzedu 4 tej biblii |
| U05 | `A/ZERO_E01_produkcja/05_inserty_closeup.md` | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` | 4 | w calosci |
| U06 | `A/ZERO_E01_produkcja/06_przejscia_scen.md` | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` | 4 (kolejnosc i napisy nieaktualne, AN3 R-01..R-04) | w calosci |
| ARCH-08 | `A/ZERO_E01_produkcja/08_noty_techniczne.md` | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` | 4 | w calosci |
| UAF | `A/ZERO_produkcja_flow/ZERO_instrukcje_dla_agenta_Flow.md` | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` | 4 (narzedzie Flow) | sekcja DIALOGUE & AUDIO (L45-50); identyczny z kopia w uploads |
| F1 | `A/ZERO_produkcja_flow/ZERO_VEO3_E01_Scena1_FULL_ENG.md` | `888eb9ca8845f3969d435720288eb2348c61654e20e1da80128af024e1179f88` | 4 (narzedzie Veo) | tylko sekcja 14. AUDIO (L194-203) i wyszukiwanie "music" |
| AHO | `A/ZERO_HANDOFF_przekazanie.md` | `0d9740dd31f397275576f4acc1b0f5a0659ae1baa727716745fc6f1d5a3040a8` | 4 | wyszukiwanie "muzyk" (L208, L215, L306) |
| ARS | `A/ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` | 4 | wyszukiwanie "muzyk" (L12, L1109, L1364) |

Pliki beatow (rzad 4; z kazdego czytana tylko linia `**Audio:**` i jej bezposrednie sasiedztwo; skroty jak w ANALIZA-003):

| Skrot | Plik (`A/ZERO_produkcja_flow/`) | SHA-256 | Linia Audio |
|---|---|---|---|
| BP1 | `ZERO_E01_BlokP1_beaty_7s_ENG.md` | `32a97427a95e99ce8303b167ff0ce6c880c7cbad5939ad2dd72cc3e45ccd750a` | L16 |
| BP2 | `ZERO_E01_BlokP2_beaty_7s_ENG.md` | `e83d2855963f30d078ea2ca1f4ac5193697b839146a665a59b9539e0940288dd` | L19 |
| BP3 | `ZERO_E01_BlokP3_beaty_7s_ENG.md` | `56546b754f9e23c22623501196cc8363f095b0605a3a516ba68592190f1fa8e6` | L19 |
| BP4 | `ZERO_E01_BlokP4_beaty_7s_ENG.md` | `04073e7326f84c3ce93fa0ba0a348aca926e73933e6ae3f34fe87870cd9123bf` | L16 |
| BS2 | `ZERO_E01_Scena2_beaty_7s_ENG.md` | `a8250b53ecb882f52b26575af8ec4ed32b5d08a936bbcc410a3f88dbe3439c87` | L15 |
| BS3 | `ZERO_E01_Scena3_beaty_7s_ENG.md` | `1f2d121f12ba7ebc7b58ee0cc87b889c68b7e018e46348a2e06b586310167955` | L14 |
| BS4 | `ZERO_E01_Scena4_beaty_7s_ENG.md` | `22b186d544448e7c9bc16ffea451ea1302849e96b98f413ee526f62997e59dc2` | L17 |
| BS5 | `ZERO_E01_Scena5_beaty_7s_ENG.md` | `42b4908c41cc8604ee819e7641524daf6d7057116e84a3f81a1993fe41da8615` | L16 |
| BS6 | `ZERO_E01_Scena6_beaty_7s_ENG.md` | `d3e0cfb99a2de5267e184be00b046339be50a37a980669c12b11f1d6d311dc7b` | L16 |
| BS7 | `ZERO_E01_Scena7_beaty_7s_ENG.md` | `5662cc20cce38f1fd25208dc71cbb18444b34cf8ae454b37e3dd267ab22fe9f4` | L19 |
| BS8 | `ZERO_E01_Scena8_beaty_7s_ENG.md` | `af13d7eb64396c4330691cf9fa7ffcaa93b19c843207c4985f65d5123a706c14` | L16 |
| BS9 | `ZERO_E01_Scena9_beaty_7s_ENG.md` | `d0be3797279dec876b5af6893cb5abe417846a1ffcd6df52d1d853b1df8692c0` | L17 |
| BS10 | `ZERO_E01_Scena10_beaty_7s_ENG.md` | `1959235d6a6e0295daf079f6f149109c6353f5e66564056de5f83ef33d5c0075` | L17 |
| BS11 | `ZERO_E01_Scena11_beaty_7s_ENG.md` | `9a54b90df436e1d7e9cbb382ae28c117b1bbbf0da6b5ef1c9822a0e15a986bad` | L18 |
| BS12 | `ZERO_E01_Scena12_beaty_7s_ENG.md` | `32373b6aecd78e4f541e7249d2ffa920795831c37634223e8c4d7714f053161b` | L17 |
| BW10 | `ZERO_E01_Wstawka_T-10_beaty_7s_ENG.md` | `4dec337105296386387276b3cc07833a119e1f1571ac81c96ef6828da9257444` | L14 |
| BW7 | `ZERO_E01_Wstawka_T-7_beaty_7s_ENG.md` | `6f8a343fef7c8ccbce564a62a50bb40c3fce0b090748475dcdeaa5c3c86f5581` | L16 |
| BW5 | `ZERO_E01_Wstawka_T-5_beaty_7s_ENG.md` | `b20285684a55a7c8a327ba4dee43b04b7f643202857357f00795575d18e04046` | L19 |
| BW1 | `ZERO_E01_Wstawka_T-1_beaty_7s_ENG.md` | `3c79b88acb244670e83b21ca27b93ed956dd997d22ab252e355057c1ff3f3ae9` | L18 |
| BZD | `ZERO_E01_ZeroDay_beaty_7s_ENG.md` | `afe204abfd4a9a5934f9b3989c97c320b22bb607c248573c75dc7e48c828e165` | L21 |

Pominiete swiadomie (nie czytane lub nieuzyte jako zrodlo faktow tego pliku): `docs/przeglad-2026-11-27/*` (ustalenia zweryfikowane w AN3), `PLAN_WDROZENIA_ZERO.md`, `E02`/`E03`, pozostale klipy i beaty Flow, `ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md`, metoda A/B, porownanie Veo vs Kling (dotyczy Kling 2.6/3.0, `P002` sekcja "Zrodla i skroty"), `docs/research/ZERO-RESEARCH-001..003-*/kling.md` i `docs/research/ZERO-RESEARCH-008-*/omni_vs_kling.md` (badania Klinga: Kling jest tylko zrodlem historycznym, ECHO-048), sekcje kosztow `R001` i `R005` (poza zakresem tej pozycji).

---

## 3. Filozofia dzwieku E01

Filozofia pochodzi z `U04` (rzad 4) i z regul scenariusza (rzad 1). Kolumna "Status" mowi, czym zasada jest teraz; kolumna "Otwarte" wskazuje, co czeka na decyzje wlasciciela.

| ID | Zasada | Zrodlo (plik i linia, cytat) | Status | Otwarte |
|---|---|---|---|---|
| FD-01 | **Muzyka tylko wtedy, gdy zycie jest normalne.** Gdy zycie sie konczy — cisza | `U04 L8` `Muzyka w E01 jest obecna tylko wtedy, gdy życie jest normalne.` | [R4] zasada na caly serial wg `U04 L8` | ROZBIEZNOSC RD-01, RD-04, RD-06 (scenariusz i `U04` opisuja muzyke tam, gdzie zasada jej nie przewiduje) |
| FD-02 | **Im gorzej, tym mniej muzyki.** Zero Day wg `U04` to cisza z sygnalami alarmowymi | `U04 L8` `im gorzej, tym mniej muzyki`; `U04 L8` `Zero Day to cisza z sygnałami alarmowymi.`; `SC L1163` `Przy każdym z nich -- sygnał syreny alarmowej.` | [R4] + [SC] (syreny) | RD-06: `SC L1160` `Muzyka: narasta od zera. Smyczki, cisza, smyczki.` |
| FD-03 | **Sound design zastepuje muzyke:** dzwieki miejsc sa emocjonalne bez melodii | `U04 L10` `Sound design zastępuje muzykę: szum wentylacji w laboratorium, beep monitora w OIT, statyczny sygnał radia w PSE.` | [R4] | radio statyczne w PSE: w `SC` radio wystepuje tylko w S5 (`SC L376` `MARCIN (przez radio)`); w innych scenach PSE tlo to hum i rozmowy (`U04 L74`) |
| FD-04 | **Cisza jest narzedziem, nie brakiem.** Cisze maja dlugosc i wykonanie (sekcja 10) | `SC L979` `Cisza. Bez muzyki.`; `SC L1198` `Sala bez pytań. Cisza zamiast pytań.`; `SC L1258` `Cisza trzyma się dłużej, niż jest wygodnie.` | [SC] | dlugosci w ms: BRAK DANYCH w SC (BD-01) |
| FD-05 | **Dzwiek niesie to, czego obraz nie pokazuje.** Smierci Pawla nie pokazujemy; monitor milknie jako most miedzy scenami | `ARCH-08 L75` `Monitor milknie jako sound bridge między scenami.`; `U04 L66` `Nie przyspiesza przy śmierci — milknie.` | [R4], zgodne z ZS-10 | moment milkniecia: Q6 |
| FD-06 | **Trzy swiaty brzmieniowe.** Warszawa dzis: zywe, warstwowe miasto. Warszawa przeszlosc: kameralnie, cieplej. Oslo Very: hermetycznie, zimno, monotonnie. Odpowiada trzem paletom barwnym (ZS-04) | `SC L263` `Cisza zamiast miejskiego hałasu. Szum wentylacji.`; `U04 L76` `Dźwięk hermetyczności.`; `ARCH-01 L20` `Trzy światy, trzy palety` | [SC] (Oslo) + [R4]; dzwiekowa analogia do palet: [PROP] | brak |
| FD-07 | **Gestosc dzwieku maleje wraz z eskalacja, a pustka robi sie glosna.** S1: pelne miasto. S11: hum sali jest glosniejszy, bo nie ma glosow, ktore by go tlumily | `U04 L74` `ten hum jest głośniejszy bo nie ma ludzkiego głosu który by go tłumił` | [R4]; krzywa gestosci jako zasada: [PROP] | brak |
| FD-08 | **Dzwiek diegetyczny ma pierwszenstwo.** Telewizor, telefon, radio, monitor, syreny, tramwaj sa zrodlami w swiecie; niediegetyczna jest tylko muzyka z mapy (sekcja 8) | `U04 L33` `Telewizor jako diegetic. Cisza między Martą a Karoliną.`; `U04 L29` `tylko głosy, może lekki reverb łącza` | [R4] | muzyka diegetyczna (kawiarnia S1, jingle W-10): Q1 |
| FD-09 | **Bez muzyki w klipach.** Klip niesie dialog, ambient i efekty; muzyka jest osobna warstwa w montazu | `UAF L50` `birds). NO music, NO score.`; `AHO L215` `muzyka jako osobna warstwa (NIE w klipach Flow).`; `A01 ZS-01` | regula robocza z handoffu; **ostateczna regula audio nalezy do wlasciciela** (ECHO-008) | Q1 (to samo pytanie co `ZERO-PAKIET-001-Q2`) |
| FD-10 | **Precyzja ms to plan i kryterium kontroli, nie gwarancja** | `DECYZJE L42` `zadne dzis dostepne narzedzie wideo nie gwarantuje trafienia w milisekunde`; `A01 ZS-15` | decyzja wlasciciela (ECHO-036 pkt 3) | tolerancja: `P002` P-10 |

**Rodzaje ciszy uzywane w tym pliku** (nazwy robocze; to PROPOZYCJA REZYSERSKA, znaczenie slowa "cisza" nie jest zdefiniowane w zadnym zrodle — Q4):

| Kod | Nazwa | Co slychac | Typowe uzycie |
|---|---|---|---|
| C1 | cisza dialogowa | brak mowy i muzyki; ambient lokacji zostaje na poziomie sceny | oddech miedzy kwestiami, spojrzenia |
| C2 | cisza obnizona | brak mowy i muzyki; ambient obnizony do room tone (sam podklad lokacji, bez zdarzen) | cisza po kluczowej kwestii, "cisza" z `U04` |
| C3 | cisza po cieciu | brak sygnalu (poza ewentualnym ogonem) przez zadany czas | po HARD CUT TO BLACK |

---

## 4. Podzial warstw: co powstaje w klipie, a co w montazu

Powod podzialu: zatwierdzone badania Seedance nie potwierdzaja osobnego eksportu sciezek dialogu, ambientu i efektow (GD-06), wiec dla planu audio klipu traktuje sie je jako **jedna sciezke robocza** (ZALOZENIE do sprawdzenia w tescie zerowym, BD-11). Cale audio klipu mozna wylaczyc parametrem `generate_audio: false` (GD-02), ale samej muzyki tylko promptem i bez gwarancji (GD-04, GD-05). Parametru czasu zdarzenia nie ma (GD-09); przedluzanie klipu jest, ale drozsze (GD-11). Montazowi zostaja wiec zadania, ktorych zrodla nie przypisuja modelowi (trafienie w ms, muzyka, mosty, cyfrowa cisza po czerni), oraz korekty. Czy model utrzyma okno ciszy (room tone) w klipie, jest BRAK DANYCH (GD-17): klip dostaje prompt room tone jako **probe**, a montaz koryguje wynik. Podzial ponizej to **regula robocza** (PROPOZYCJA REZYSERSKA, zgodna z propozycja `AN3 L-11`); zatwierdza ja wlasciciel (Q1). Wybor `generate_audio` per klip (`true` albo `false`) to osobne pytanie Q17.

| ID | Element | Gdzie | Jak (klip) | Jak (montaz) | Uwagi i zrodla |
|---|---|---|---|---|---|
| RW-01 | Dialog (mowa postaci) | K | kwestie EN w prompcie, poprzedzone nazwa jezyka (`R002 pole 3`); jedna osoba naraz (ZS-08 z `A01`; limit liczby mowcow modelu: BRAK DANYCH, GD-08) | polski glos lub napisy wg decyzji D02; kontrola startu kwestii (`P002 sek. 6`) | jezyk mowy: Q7; polski w Seedance BRAK DANYCH (GD-10); wykonanie aktorskie (wymowa, akcent, tembr): ECHO-047, poza tym plikiem |
| RW-02 | Ambient lokacji | K+M | opis dzwiekow tla w tekscie promptu (przyklad dostawcy: `generate only environmental sounds and action sounds`, `R002 pole 5`); frazy EN w 6.1 | opcjonalny ciagly podklad (bed) pod calym segmentem, crossfade 250 ms na szwach (`P002 sek. 6 krok 11`) | model da ambient w kazdym klipie z `generate_audio: true`, wiec bed jest dodatkiem, nie zamiennikiem (Q10) |
| RW-03 | Efekty diegetyczne sceny (foley: tramwaj, wibracja, kroki, dzwonek) | K+M | zdarzenie z oknem czasowym w prompcie (format `P002 sek. 5`); trafienie w ms niegwarantowane (GD-09) | dociagniecie do ms z biblioteki, gdy poza tolerancja (`P002 sek. 7 poz. 6`) | efekty krytyczne dla synchronizacji: wibracja telefonu, sygnal rozlaczenia, beep EKG |
| RW-04 | Glos z urzadzenia (telefon, radio, ekran, wideokonferencja) | K (+M tylko gdy linia osobno) | prompt opisuje glos "z glosnika telefonu, cichszy, waski"; kwestia jako mowca poza kadrem | **obrobka selektywna (filtr, poziom per glos) wymaga rozdzielenia sciezek, ktorego badania nie potwierdzaja (GD-06)** — praktycznie osobny plik linii (wariant `P002` P-4 B) | BRAK DANYCH, czy model odda barwe "przez telefon"; kontrola odsluchem |
| RW-05 | Muzyka | M | **zakaz w kazdym prompcie z audio** (`No BGM`, `R002 pole 5`); kontrola pliku (`P002 sek. 6 krok 6`) | osobna sciezka wg mapy (sekcja 8) | dostawca opisuje przypadki, gdy zakaz nie dziala w pelni (GD-05) |
| RW-06 | Cisza | K+M | C1 i C2: prompt bez zdarzen, tylko room tone (**proba**; utrzymanie okna przez model: BRAK DANYCH, GD-17); albo klip z `generate_audio: false` i caly dzwiek z montazu (Q17) | odsluch okna (KQ-05); gdy model je wypelnil: powtorka klipu albo obnizenie poziomu calego audio klipu w oknie (okno C1/C2 nie ma dialogu, wiec nie potrzeba rozdzielac sciezek) i bed room tone z montazu (RW-02, RW-10); **C3** (cyfrowa cisza po cieciu w czern) wylacznie w montazu, bo w czerni nie ma klipu; przy `generate_audio: true` ciszy absolutnej w klipie nie zaklada sie (GD-04) | dlugosci: sekcja 10; pytanie Q4 |
| RW-07 | Mosty dzwiekowe L/J (w tym beep EKG) | M | glowka klipu bez zdarzen krytycznych (dosc room tone), jesli most uzywa audio klipu | dzwiek wchodzi przed obrazem (J) lub trwa po cieciu (L); beep EKG w calosci z montazu | sekcja 14.3, Q5, Q6 |
| RW-08 | Beep monitora EKG (S12) | M | prompt zawiera `no monitor beeping` (zeby nie dublowac), kontrola pliku | metronom zgodny z klatkami; zalecenie archiwum: nagranie z cichym metronomem dla aktorow, beep w post (`ARCH-08 L73`) | tempo: Q12 |
| RW-09 | Syreny alarmowe punktow mapy (S14) | M | opcjonalnie w klipie mapy jako tlo | kazdy sygnal przypisany do ciecia lub punktu mapy | `SC L1163`, `SC L1202`; rytm: BD-05 |
| RW-10 | Room tone lokacji (podklad do pustych kadrow) | K+M | pusty kadr z promptu dzwieku ma ten sam opis ambientu co klip dialogowy tej lokacji | bed pod pustym kadrem ma ten sam charakter co dialog; tabela 6.1 | ciaglosc dzwieku miedzy klipami tej samej sceny jest ryzykiem (GD-11, GD-12) |
| RW-11 | Dzwieki poza kadrem (zabawa dziecka P2, ruch za oknem S10, tlo studia TV) | K+M | opis w prompcie z zakazem zrozumialych slow ("no intelligible words") | dokladka w montazu, gdy model wlaczy slowa | brak gwarancji, ze model nie wygeneruje zrozumialej mowy w tle (GD-17) |
| RW-12 | Jingle TV (W-10) | M | zakaz muzyki w prompcie wlacznie z jingle | dokladany dzwiek diegetyczny | muzyka diegetyczna: Q1 |
| RW-13 | Teksty ekranowe, lektor, napisy | poza A07 | zakaz napisow w prompcie (ZS-07) | `D01_plan_montazu.md`, `D02_plan_polskiego_glosu.md` | tylko odnosnik |

**Konsekwencja do decyzji (Q7 i Q17).** Zadne zatwierdzone badanie nie potwierdza osobnego eksportu dialogu ani sposobu usuniecia go z reszty audio klipu poza osobnym, platnym zadaniem edycji audio `Remove` (GD-06, GD-14). Dlatego sa trzy drogi, a wybor nalezy do wlasciciela: (1) audio klipu zostaje (angielska mowa + napisy polskie), warstwy montazowe sa dodatkiem pod klipem; (2) klip z `generate_audio: false`, caly dzwiek (polski glos, ambient, efekty, muzyka) powstaje poza modelem, wiec warstwy RW-02, RW-03, RW-11 z montazu musza byc kompletne; czy model animuje usta postaci, gdy nie ma audio: BRAK DANYCH; (3) audio klipu wymienione w calosci po wygenerowaniu. Polski glos jest w kazdej drodze poza modelem (GD-10).

---

## 5. Granice Seedance 2.5 co do dzwieku (tylko z zatwierdzonych badan)

Kazde twierdzenie ma odnosnik (plik i sekcja albo pole badania) albo jest oznaczone BRAK DANYCH. Nic nie jest z pamieci. Dotyczy Seedance 2.5 (`dreamina-seedance-2-5-260628`) i jego wariantu 2.5 flash, jesli zaznaczono (ECHO-048). To nie jest ranking ani rekomendacja (ECHO-027). `R002 pole N` oznacza pole N tabeli zbiorczej `R002` razem z jego uzasadnieniem.

| ID | Granica | Odnosnik | Skutek dla biblii dzwieku |
|---|---|---|---|
| GD-01 | Audio natywne: mowa, efekty, muzyka i ambient w jednym zadaniu i jednym pliku; **stereo (dwa kanaly)**; domyslnie wlaczone | `R002 pole 1-2` (`Audio-enabled videos generated by Seedance 2.0 and later versions are dual-channel (stereo)`); `R003 sek. 4` wiersz Audio | miks i eksport w stereo; brak sciezki mono z modelu; wszystkie warstwy z klipu sa w jednym pliku |
| GD-02 | Parametr `generate_audio` (boolean, domyslnie `true`): `true` = zsynchronizowane audio, `false` = **wideo bez dzwieku** (`The video output by the model is a silent video.`). To jedyny parametr audio w tabeli zakresu API | `R002 pole 1-2`; `R003 sek. 4` wiersz Audio | wybor `true` albo `false` per klip jest decyzja produkcyjna (Q17); poza tym przelacznikiem dzwiek sterowany jest tylko tekstem promptu |
| GD-03 | Struktura promptu dzwiekowego: zatwierdzone badania nie podaja szablonu bloku audio. Wiadomo, ze negatywne ograniczenia audio sa wspierane, ze dialog w jezyku innym niz chinski nalezy poprzedzic nazwa jezyka i ze w przykladzie serii 2.0 kwestia w innym jezyku stoi w nawiasach klamrowych (`says in Japanese {こんにちは}`); pelny uklad znacznikow w serii 2.5: BRAK DANYCH | `R002 pole 3` i `pole 5` | frazy w sek. 6.1 i 13 to zwykly tekst opisu dzwieku (PROPOZYCJA), bez znacznikow; uklad znacznikow sprawdza test zerowy (BD-09) |
| GD-04 | Wylaczenie dzwieku: **cale audio** = `generate_audio: false`; **sama muzyka** = tylko prompt (`No BGM; generate only environmental sounds and action sounds.`); osobnego parametru wylaczenia samej muzyki brak | `R002 pole 5`; `R003 sek. 4` wiersz Audio | zakaz muzyki w kazdym prompcie z audio (RW-05); cyfrowa cisza w klipie tylko przez `false` albo w montazu (RW-06) |
| GD-05 | Wylaczenie muzyki promptem jest "TAK, ale niegwarantowane": dostawca (Volcengine) opisuje przypadki, gdy mimo zakazu czesc efektow dzwiekowych jest generowana jako muzyka tla; obejscia: wyliczyc synonimy muzyki w prompcie i powtorzyc zakaz na poczatku i na koncu, albo oddzielic glos w post-produkcji (usuwa to tez efekty) | `R002 pole 5` (`Wniosek: wylaczenie muzyki promptem jest TAK, ale niegwarantowane.`); `R005 sek. 3` wiersz Seedance 2.5 | kontrola pliku po kazdym klipie (`P002 sek. 6 krok 6`); zakaz w prompcie nie zastepuje kontroli |
| GD-06 | **Osobny eksport sciezki audio: NIE.** API zwraca tylko `video_url` (i opcjonalnie `last_frame_url`); audio jest wewnatrz pliku (mp4; dla 2.5 takze mov z PCM). Wyodrebnienie sciezki wymaga wlasnego narzedzia, co nie jest funkcja dostawcy; wyodrebniona sciezka jest zmiksowana (wniosek tego pliku), wiec nie rozdziela dialogu, ambientu, efektow i muzyki | `R002 pole 7`; `R003 sek. 2` (pobranie wyniku) i `sek. 4` wiersz Inne (`output_format`); `R005 sek. 5.2` | brak potwierdzonych stemow; obrobka selektywna (RW-04) i wymiana dialogu (Q7) wymagaja obejscia |
| GD-07 | Wejscie audio: `reference_audio` to referencja **barwy glosu** (2.5: do 10 klipow po 2-30 s, lacznie do 30 s; 2.5 flash: do 5; wav lub mp3, do 15 MB); dozwolone samo audio bez obrazu; **nie laczy sie z klatka startowa** w jednym zadaniu. Dla serii 2.0 dostawca opisuje, ze glos w wyniku moze sie istotnie roznic od referencji | `R002 pole 6` i `pole 8` | glos postaci mozna kotwiczyc referencja tylko w trybie referencji (GD-18); czy referencja moze byc wzorcem efektu, ambientu albo muzyki w 2.5: BRAK DANYCH; polski glos jest poza modelem (Q7; `A04_arkusze_glosow.md`) |
| GD-08 | Wielu mowcow w klipie: **co najmniej 2** (przyklady z dwoma mowcami); limitu liczbowego nie podaje zaden dokument. Dostawca opisuje ryzyko pomylenia postaci, barw glosu i kolejnosci: `characters may be mismatched with their reference images, voice timbres, or order of appearance` | `R002 pole 4` | glos z telefonu jako druga linia w kadrze wymaga testu (`P002` ryzyko R4); zasada "jedna osoba naraz" w RW-01 to regula `A01` (ZS-08), nie ograniczenie modelu |
| GD-09 | Lip-sync: **TAK** (deklaracja dostawcy; przyklad promptu `precise lip sync`). Parametru czasu zdarzenia w tabeli zakresu API **brak**; `seed` daje tylko "similar results" | `R002 pole 4`; `R003 sek. 4` (wszystkie wiersze, wiersz Seed); `DECYZJE L42` | trafienie w ms = plan i kryterium kontroli, nie gwarancja (FD-10); krytyczne efekty dokladane w montazu (RW-03) |
| GD-10 | Jezyk mowy: `R002 pole 3` podaje 11 jezykow oficjalnie (chinski, angielski, hiszpanski, indonezyjski, malajski, tajski, arabski, portugalski, wietnamski, japonski, koreanski); `R003 sek. 4` wiersz Inne podaje dla jezykow promptu `EN + 9 innych` (liczby sie nie wykluczaja, ale badania tego nie rozstrzygaja: RD-17); **polski: BRAK DANYCH** (nie ma go na liscie, dostawca nie pisze "nie"); norweskiego na liscie nie ma. Zalecenie dostawcy: `For non-Chinese dialogue, it is recommended to specify the language before the dialogue.` | `R002 pole 3` (lista jezykow i zalecenie); `R003 sek. 4` wiersz Inne tylko jako drugi cytat rozbieznosci RD-17 | dialog w klipie EN (ZS-06 z `A01`); ambient i efekty nie zaleza od jezyka; polski glos poza modelem (Q7); kwestie norweskie z napisami polskimi (norweskiego nie ma na liscie) maja ten sam problem jezykowy; wg SC: Vera do siebie szeptem w S3 (`SC L281`), Aga (`SC L513`) i Vera `automatycznie, bez zastanowienia` (`SC L516`) w P2, Aga (`SC L711`) i Vera `nie przerywając pakowania` (`SC L714`) w P3, Vera do siebie `bardzo cicho` w P4 (`SC L900`); szept i cichy glos to tylko `SC L281` i `SC L900`, pozostale kwestie sa mowa normalna; ECHO-319: norweski tylko `SC L281` (szept w pierwszej scenie w laboratorium); P3 (`SC L711`, `SC L714`) i P4 (`SC L900`) po polsku, bez napisow; decyzja o jezyku wykonania: `ZERO-PAKIET-001-Q8` |
| GD-11 | Przedluzanie klipu: **TAK** (`omni_reference_task_type: "extend"`, wideo wejsciowe lacznie do 30 s, `ratio` tylko `adaptive`); dostawca: `Video extension - Continues the input video forward or backward and can require seamless visual and audio continuity.`; tokeny liczone od sumy wejscia i wyjscia (drozej); jakosc ciaglosci ambientu w praktyce: BRAK DANYCH | `R003 sek. 4` wiersz Przedluzanie klipu; `R002 pole 8`; `R001` sekcja `Audio, warianty i inne roznice cen` | ciaglosc ambientu miedzy klipami: montaz (RW-02, RW-10) albo przedluzanie (koszt i jakosc: decyzja wlasciciela, Q16) |
| GD-12 | `seed`: **TAK** (domyslnie -1 = losowy); ten sam seed daje "similar results", bez gwarancji identycznosci; wplyw seeda na audio: BRAK DANYCH | `R003 sek. 4` wiersz Seed | powtorka klipu z tym samym seedem moze dac podobny, nie ten sam ambient i te same efekty; kazda proba oceniana odsluchem; dziennik prob (`C01_tracker_produkcji.md`) |
| GD-13 | Dlugosc klipu **4-30 s** (albo `-1` = auto); **24 fps**, czyli jedna klatka = 41,667 ms | `R003 sek. 4` wiersz Dlugosc; `R001` sekcja `Rachunek kosztu krok po kroku` (frame rate 24 fps); ECHO-048 | klip krotszy niz 4 s nie istnieje: K03 z `P002` (3 s) wymaga innego ukladu klipow (RD-16, Q16); wplyw dlugosci klipu na jakosc dzwieku: BRAK DANYCH |
| GD-14 | Edycja audio gotowego wideo (2.5): `Remove vocals, music, sound effects` — osobne, platne zadanie z wejsciem wideo. Innych narzedzi audio poza generowaniem wideo (synteza mowy, osobne efekty) zatwierdzone badania Seedance nie opisuja: BRAK DANYCH | `R002 pole 5` | opcja dla wlasciciela przy usuwaniu muzyki z klipu; plik jej nie rekomenduje (ECHO-027) |
| GD-15 | Wariant 2.5 flash: audio, lip-sync, jezyki i mowcy jak w 2.5 (`R002`, kolumna `jw.`); `reference_audio` do 5 klipow; maks. 720p; przedluzanie flash w `R003`: BRAK DANYCH | `R002 pole 6` i tabela zbiorcza; `R005 sek. 2B`, `sek. 3` i `sek. 4.1` (wiersz 2.5 flash) | wariant nieuzywany w planie; wybor wariantu nalezy do wlasciciela (ECHO-048 wskazuje Seedance 2.5) |
| GD-16 | Poziomy (dB), panorama, korekcja barwy, poglos: **BRAK DANYCH** — tabela zakresu API nie zawiera zadnego parametru dzwieku poza `generate_audio`; lokalizacja glosow w stereo wzgledem strony kadru nieopisana | `R003 sek. 4` (szukano: wszystkie wiersze tabeli) | poziomy z sekcji 11 to cele miksu, w promptach tylko slowa (`distant`, `soft`, `present`); sprawdzic odsluchem |
| GD-17 | Czy model utrzyma "cisze" bez wypelniania dzwiekiem i czy uniknie zrozumialych slow w tle: **BRAK DANYCH** (zadne badanie nie testowalo) | brak (szukano: `R002`, `R003`, `R005 sek. 5.2`) | sprawdzic w tescie zerowym (`P002 sek. 7 poz. 4`); do czasu testu kontrola odsluchem |
| GD-18 | Tryby wykluczaja sie: klatka startowa, klatka startowa i koncowa oraz referencje (obrazy, wideo, audio) `are mutually exclusive scenarios and cannot be mixed`; klatka startowa + `reference_audio` jest niedozwolona; `generate_audio` dziala w kazdym trybie (przyklad z klatka startowa ma `true`); referencji obrazowych 2.5 do 30, prawdziwe twarze tylko przez `asset://` | `R002 pole 8`; `R003 sek. 4` wiersze Obrazy referencyjne i Obraz do wideo | klip z klatka startowa (plansza lokacji, kadr bez postaci) nie moze miec referencji glosu; klip dialogowy z referencjami postaci i glosu jest w trybie referencji bez klatki startowej; wplyw na uklad klipow: Q16 |
| GD-19 | Limit dlugosci pola promptu i liczby fraz dzwiekowych: **BRAK DANYCH** (szukano: wszystkie wiersze `R003 sek. 4`) | BRAK DANYCH (miejsce szukania: kolumna Granica) | frazy audio wydluzaja prompt; sprawdzic w pierwszym tescie (BD-09) |

---

## 6. Mapa dzwiekow tla: lokacje i segmenty

Tlo = ambient lokacji plus stale zdarzenia miejsca. Opisy pochodza z `SC` i `U04` (rzad 1 i 4); frazy EN sa **PROPOZYCJA REZYSERSKA** i trafiaja do czesci promptu opisujacej dzwiek tla (Seedance nie ma osobnego pola, GD-03). Kazdy prompt z audio dodatkowo zawiera osobno zakaz muzyki i napisow (RW-05); frazy ponizej nigdy nie nazywaja muzyki. Gdzie zrodla milcza o jakims dzwieku, wpis jest [PROP] i oznaczony tak w kolumnie "Zrodlo".

### 6.1 Tlo lokacji (ML-nn)

| ID | Lokacja (segmenty) | Charakter tla i zdarzenia miejsca | Zrodlo | Fraza ambientu EN do promptu (PROPOZYCJA) |
|---|---|---|---|---|
| ML-01 | Nowy Swiat, murek przed uczelnia (S1; pusta ulica w S14) | zywe miasto: tramwaj, kroki, glosy, rowery, psy, smiech przy stolikach, ptaki; tlo "zlociste, nasycone" | `SC L68` `Tramwaj na Nowym Świecie.`; `SC L70` `śmiech przy stolikach`; szczegoly: sek. 13 | `natural Warsaw street ambient: distant tram, footsteps on cobblestones, birds, a faint murmur of unintelligible voices` |
| ML-02 | Sala PSE (S2, S5, S6, S11, S14) | staly hum serwerow i klimatyzacji, klawisze, szum rozmow; w S5 radio terenowe z zakloceniami; w S11 hum glosniejszy bez glosow | `U04 L74` `Stały hum serwerów i klimatyzacji.`; `BS5 L16`; `SC L376` | `control-room ambient: steady low hum of servers and air conditioning, soft keyboard clicks, muffled unintelligible chatter` (S11: `same hum, almost no voices`) |
| ML-03 | Laboratorium BSL-4, Oslo (S3) | wentylacja wymuszona, "inna niz klimatyzacja", glebsza i monotonna; ciche mechaniczne sygnaly; szelest karteczki | `U04 L76` `Szum wentylacji wymuszonej`; `BS3 L14` `Ciche mechaniczne sygnały.`; `U04 L60` `szelest karteczki` | `sealed laboratory ambient: deep monotonous forced-air ventilation, very faint mechanical beeps, nothing else` |
| ML-04 | Szpital Bielanski: korytarz, sala, oddzial (S4, S7, S13; S14 bieg Agi) | S4 "hałas, ruch": kroki, kola wozka, glosniki, odlegle rozmowy, monitor w tle; S7 wideokonferencja z lekkim poglosem lacza; S13 swit, kroki i cisza | `SC L296` `Szpital działa pełną parą. Hałas, ruch.`; `U04 L22`; `BS4 L17`; `U04 L29`; `U04 L37` | S4: `busy hospital ward ambient: footsteps, wheeled cart, distant muffled voices, a monitor beeping far away`; S13: `quiet hospital corridor at dawn, faint ventilation, distant footsteps` |
| ML-05 | OIT, noc (S12) | stan nocny, odlegly szum wentylacji; beep monitora = metronom sceny (z montazu, RW-08) | `BS12 L17`; `ARCH-08 L71` `Dźwięk: beep monitora jako metronom sceny` | `intensive-care ward at night, faint distant ventilation hum, no monitor beeping` |
| ML-06 | Uniwersytet Warszawski: korytarz, gabinet, laboratorium (P1, P2, P3) | korytarz: kroki, odlegle rozmowy, skrzypienie drzwi, echo; gabinet: cisza i wentylacja; laboratorium P2: cisza robocza | `BP1 L16`; `BP2 L20`; `BP3 L19` | `university corridor ambient: footsteps, distant muffled voices, a creaking door` / `quiet office, faint ventilation hum` |
| ML-07 | Mieszkanie Very i Marka: kuchnia, pokoj (P2, P3) | kuchnia: codzienne dzwieki; slychac zabawe dziecka z pokoju (P2); wieczorem cisza domu, odglosy pakowania (P3) | `SC L499` `w pokoju, słychać zabawę`; `BP2 L21`; `BP3 L19` | `small kitchen: pot on a stove, cutlery, a child playing in another room, no intelligible words` / `quiet flat at night` |
| ML-08 | Mieszkanie Very, Oslo, wieczor (S8) | cisza mieszkania, odlegly szum miasta; **deszcz w `U04` vs scenariusz: RD-08** | `BS8 L16`; `U04 L80` | `quiet apartment, faint distant city hum, no rain` (wariant z deszczem tylko po rozstrzygnieciu RD-08) |
| ML-09 | Gabinet i laboratorium w Oslo (P4) | deszcz za oknem, klawiatura, cisza laboratorium nocnego | `SC L905` `Stoi przy oknie. Deszcz pada.`; `BP4 L16`; `U04 L32` | `steady rain on a window, quiet room, soft keyboard typing in a silent night laboratory` |
| ML-10 | Salon Marty (S9) | telewizor jako dzwiek diegetyczny (program informacyjny, stlumiony ale slyszalny), ambient domowy | `BS9 L17`; `U04 L33` | `living room: a television news broadcast murmuring in the background, unintelligible, quiet home ambient` |
| ML-11 | Pokoj Karoliny (S10) | najcichsza scena; tylko dzwieki z zewnatrz przez okno: oddalony ruch, ptak; automat telefoniczny | `U04 L34`; `U04 L64` `odległy ruch uliczny, ptak`; `SC L989` | `quiet bedroom in the afternoon, faint distant traffic and a bird outside the window` |
| ML-12 | Studia telewizyjne (W-10, W-7, W-5, W-1) | W-10: jingle diegetyczny, klawiatura, wentylacja; W-7: kilka kanalow naraz; W-5: bez jingle; W-1: ambient studia, oddech sali | `U04 L23`; `BW10 L14`; `U04 L27`; `U04 L31`; `BW1 L18` | `television studio ambient: faint ventilation, distant keyboard, a hushed room` (kanaly i jingle: montaz, RW-12) |
| ML-13 | Zero Day: montaz wielu miejsc (S14) | syreny przy punktach mapy: cichy, odlegly, powtarzajacy sie; puste ulice; puste PSE; szpital; hotel z TV; ESA; Genewa | `SC L1163`; `SC L1164` `Cichy. Odległy. Powtarzający się.`; `BZD L21` | per kadr: `empty city street, distant siren, no traffic`; `empty control room, a faint hum` (ujecia: UJECIA-021) |
| ML-14 | Baltyk, poklad gazowca (S15) | morze, wiatr, metal trzeszczy, luzna lina uderza o maszt "raz, drugi", flaga szarpana wiatrem, mewa; "Poza tym nic" | `SC L1230` `Reżysersko: bez muzyki. Tylko morze, wiatr i metal.`; `SC L1245` `Luźna lina uderza o maszt -- raz, drugi. Poza tym nic.` | `open sea at dawn: wind, water, creaking metal, a loose rope tapping a mast twice, a gull, nothing else` |

### 6.2 Tlo i muzyka segment po segmencie (kolejnosc SC; numeracja `Nr` jak w `A01 sek. 3.1`)

Kolumna "Klasa" = klasa poziomu ambientu z sek. 11 (Z zywe, P przeszlosc/wnetrze ciche, C cisza, M media). "Muzyka" = co mowia zrodla (nie decyzja): SC = scenariusz, R4 = `U04`/beaty. Pelna mapa muzyczna i RD: sek. 8 i 15.

| Nr | Segment | Lokacja | Tlo i zdarzenia dzwiekowe (z zrodel; [PROP] oznaczone) | Klasa | Muzyka wg zrodel | Cisze i klucz | Gdzie |
|---|---|---|---|---|---|---|---|
| 1 | S1 | ML-01 | tramwaj, kroki, glosy, ptaki, rowery, dzwonek, smiech przy stolikach; wibracja telefonu; glos Marty z telefonu | Z | SC `SC L65` `Muzyka: ciepła, ambientowa, miejska.`; R4 pelna, mozliwa diegetyczna (`U04 L18`) | brak ciszy projektowanej; "Świat trwa" (`SC L123`) | K+M (sek. 13; tylko dla P-1 = A, RD-13) |
| 2 | S2 | ML-02 | hum PSE, klawisze, rozmowy; cichy telebim | Z | SC brak; R4 `U04 L19` `Hum elektroniczny, nie muzyka.`; `BS2 L15` `Brak muzyki` | brak | K |
| 3 | P1 | ML-06 | kroki, odlegle rozmowy, skrzypienie drzwi; gabinet: cisza | P | SC brak; R4 temat przeszlosci (`U04 L21`) vs beaty brak (RD-05) | wejscie do gabinetu: cisza wentylacji | K+M |
| 4 | S3 | ML-03 | wentylacja BSL-4, mechaniczne sygnaly, szelest karteczki, kroki w kombinezonie [PROP] | C | SC `SC L263` cisza, szum wentylacji; R4 brak (`U04 L20`) | CS-01..CS-04 | K+M |
| 5 | S4 | ML-04 | halas, ruch: kroki, kola wozka, glosniki, monitor w tle | Z | SC `SC L296` `Hałas, ruch.`; R4 brak (`U04 L22`) | kontrast z S3 (PD-04) | K |
| 6 | W-10 | ML-12 | jingle newsowy (diegetyczny), klawiatura, wentylacja | M | R4 diegetic jingle (`U04 L23`); `UAF L50` zakaz (RD-02) | brak | M (jingle), K (studio) |
| 7 | S5 | ML-02 | hum PSE; radio Marcina (szum, zaklocenia); telefon; cisza po rozmowie | Z | R4 `U04 L24` `Minimalna` | CS-05 | K+M |
| 8 | P2 | ML-06, ML-07 | lab: cisza robocza; kuchnia: dzwieki kuchni, zabawa dziecka w tle | P | R4 temat przeszlosci (`U04 L25`) vs beaty brak (RD-05) | `SC L478` `Chwila ciszy.` | K+M |
| 9 | S6 | ML-02 | ambient sali, sygnaly sprzetu; telefon wewnetrzny dzwoni | Z | R4 brak (`U04 L26`) | CS-06 | K+M |
| 10 | W-7 | ML-12 | kilka kanalow naraz, dzwieki sie nakladaja; kolejki (gwar, kroki) | M | R4 diegetic (`U04 L27`) | brak | M (nakladanie), K (kolejki) |
| 11 | P3 | ML-06, ML-07 | echa korytarza; cisza domu; pakowanie (odglosy) | P | R4 `U04 L28` muzyka wygasa w momencie odkrycia | cisza po cieciu do mieszkania (`U04 L28`) | K+M |
| 12 | S7 | ML-04 | glosy wideokonferencji, lekki poglos lacza, metaliczny ton | Z | R4 brak (`U04 L29`) | `SC L784` `Cisza na połączeniu.` | K+M |
| 13 | S8 | ML-08 | cisza mieszkania, odlegly szum miasta Oslo | C | R4 brak (`U04 L30`) | brak muzyki "najgłośniejszą rzeczą" (`U04 L30`) | K |
| 14 | W-5 | ML-12 | studio bez jingle; sygnal polaczenia i poczta glosowa (telefon Karoliny) | M | R4 brak (`U04 L31`) | CS-14: `SC L850` `Cisza w studiu po tym zdaniu.` | K+M |
| 15 | P4 | ML-09 | deszcz, klawiatura, cisza lab nocnego | P | R4 `U04 L32` wejscie i wygasniecie vs beaty brak (RD-05) | `SC L895` `Siedzi w ciszy przez bardzo długą chwilę.` | K+M |
| 16 | S9 | ML-10 | telewizor (diegetyczny), ambient domowy | C | R4 brak (`U04 L33`) | cisza miedzy Marta i Karolina | K |
| 17 | S10 | ML-11 | oddalony ruch, ptak; automat | C | SC `SC L979` `Cisza. Bez muzyki.` | CS-07..CS-10 | K+M |
| 18 | S11 | ML-02 | hum PSE glosniejszy, puste krzesla; beep EKG wchodzi na koncu (most) | Z | R4 brak (`U04 L35`) | most PD-18 | K+M |
| 19 | S12 | ML-05 | beep EKG, odlegla wentylacja | C | R4 smyczki bardzo ciche (`U04 L36`) vs brak (`BS12 L17`, `ARCH-01 L14`), RD-03 | CS-11..CS-13 | M (beep), K (tlo) |
| 20 | S13 | ML-04 | kroki, cisza | C | R4 brak (`U04 L37`) | start po milknieciu beepu (PD-19) | K+M |
| 21 | W-1 | ML-12 | ambient studia, oddech sali | M | R4 brak (`U04 L38`) | CS-15: cisza w studiu po slowach premiera (`U04 L38`) | K |
| 22 | S14 | ML-13 | syreny, cisza WHO, puste ulice, hum, bieg | C | SC `SC L1160` `Muzyka: narasta od zera. Smyczki, cisza, smyczki.`; R4 RD-06 | sek. 8, 10 (S14) | M (muzyka, syreny), K (tla) |
| 23 | S15 | ML-14 | morze, wiatr, metal, lina, mewy | C | SC `SC L1230` bez muzyki | `SC L1258` `Cisza trzyma się dłużej, niż jest wygodnie.` | K+M |

---

## 7. Lista efektow (foley)

Lista obejmuje efekty, ktore wynikaja z akcji i didaskaliow scenariusza albo z materialow (rzad 4); dzwiek nazwany w zrodle = [SC] lub [R4], dzwiek wywnioskowany z akcji opisanej w SC (akcja jest w SC, dzwieku nie nazwano) = [PROP]. Kolumna "Sync" = czy efekt jest krytyczny dla synchronizacji z obrazem (T) i dlatego ma pierwszenstwo dokladania w montazu (RW-03). Sceny inne niz S1 nie sa rozpisane w ms; ich czasy ustala podzial na ujecia (`ZERO-UJECIA-001..022`). Efekty Sceny 1 maja osobna tabele z ms i klatkami (13.3).

| ID | Segment | Efekt | Zrodlo i status | Gdzie | Sync | Uwagi |
|---|---|---|---|---|---|---|
| FX-01 | S1 | tramwaj, dzwonek roweru, smiech przy stolikach, kroki, wibracja telefonu, smiech obojga, sygnal rozlaczenia i inne | sek. 13.3 (`P002` E007-E118) | K+M | T (czesc) | ms i klatki: 13.3 |
| FX-02 | S2 | zamkniecie drzwi szafy po odlozeniu teczki | `SC L158` `Marta odkłada teczkę do szafy. Zamyka.`; dzwiek [PROP] | K+M | T | zgodny z insertem szafy (`U05`); ta sama szafa w S6 i S14 (ZS-12) |
| FX-03 | S2 | klawisze, stukot, ciche sygnaly konsol | `U04 L19` `Diegetic: rozmowy, klawiatury.` [R4] | K | N | czesc ambientu ML-02 |
| FX-04 | P1 | pukanie do drzwi gabinetu | `SC L202` `Puka.`; dzwiek [PROP] | K+M | T | akcja przed wejsciem Dabrowskiego |
| FX-05 | S3 | szelest samoprzylepnej karteczki i jej przyklejenie na obiektywie | `U04 L60` `Jedyny dźwięk to szum wentylacji i szelest karteczki.` [R4]; `SC L276` | K+M | T | jedyny efekt tej sceny w tej chwili; CS-02 |
| FX-06 | S3 | otwarcie i zamkniecie fiolki, "praca trwa krotko" | `SC L284` `Otwiera fiolkę. Praca trwa krótko. Zamknięta. Skończone.`; dzwiek [PROP] | K+M | T | cichy, sucha mechanika; bez muzyki |
| FX-07 | S3 | ciche mechaniczne sygnaly laboratorium; szelest kombinezonu przy ruchu [PROP] | `BS3 L14` `Ciche mechaniczne sygnały.` [R4] | K | N | ruchy Very "powolne i precyzyjne" (`ARCH-08` sek. 1) |
| FX-08 | S4 | kola wozka, kroki, glosniki szpitalne, monitor w tle | `U04 L22` `szurganie kół wózka, monitor w tle` [R4]; `BS4 L17` | K | N | kontrast z S3 (PD-04) |
| FX-09 | W-10 | jingle newsowy (diegetyczny), stukot klawiatury | `U04 L23`; `BW10 L14` [R4] | M | N | Q1; RD-02 |
| FX-10 | S5 | szum i zaklocenia radia terenowego (Marcin) | `SC L376` `MARCIN (przez radio)`; `BS5 L16` [R4] | K+M | N | glos Marcina to kwestia, nie efekt |
| FX-11 | S5 | dzwonek lub sygnal telefonu na biurku, odebranie | `SC L383` `Telefon na biurku. Wyświetlacz: "Karolina"`; dzwiek [PROP] | K+M | T | odebranie na kwestii `SC L385` |
| FX-12 | S6 | podniesienie i odlozenie sluchawki telefonu wewnetrznego | `SC L545` `Marta idzie do telefonu.`; `SC L561` `Odkłada słuchawkę.`; dzwiek [PROP] | K+M | T | koniec rozmowy otwiera CS-06 |
| FX-13 | W-7 | nakladajace sie dzwieki kanalow TV, paski alarmowe, gwar kolejki | `U04 L27` `dźwięki się nakładają, chaos` [R4] | M | N | bez zrozumialych slow poza SC; nakladanie w montazu (RW-04) |
| FX-14 | P2 | marker na tablicy; lyzka na kuchence; dziecko biegnie do kuchni; smiech Agi | `SC L435`; `SC L505`; `SC L525`; dzwieki [PROP] | K | N | tlo domu: ML-07 |
| FX-15 | P3 | uchylone drzwi gabinetu, cichy smiech doktorantki, plecak rzucony przy drzwiach, lodowka, podgrzewanie, pakowanie do pudelka | `SC L620`, `SC L624`, `SC L637`, `SC L645`, `SC L706`; `BP3 L19` `odgłosy pakowania` [R4]; reszta [PROP] | K+M | N | "muzyka wygasa w momencie odkrycia" (`U04 L28`): CS tego momentu w UJECIA-010 |
| FX-16 | S7 | metaliczny ton wideokonferencji, rozlaczenie polaczenia, dlon na szybie | `BS7 L19` `Delikatny metaliczny ton wideokonferencji.` [R4]; `SC L793`; `SC L798`; reszta [PROP] | K+M | T (rozlaczenie) | "Cisza na polaczeniu" (`SC L784`) |
| FX-17 | S8 | przesuniecie wydrukow, odlozenie telefonu ekranem do dolu | `SC L821`, `SC L830`; dzwieki [PROP] | K+M | T (odlozenie) | po odlozeniu telefonu cisza mieszkania (ML-08) |
| FX-18 | W-5 | sygnal polaczenia x2 i poczta glosowa (sam sygnal, bez tresci nagrania) | `SC L856` `Sygnał. Sygnał. Poczta głosowa.` [SC]; `BW5 L19` | M | T | nie dopisuje tresci poczty glosowej (brak w SC) |
| FX-19 | P4 | deszcz na szybie, klawiatura, zamkniecie laptopa, pisanie na tablicy slowa "Adam" | `SC L905`; `U04 L32` `tylko klawiatura`; `SC L893` `Zamyka laptopa.`; `SC L919` | K+M | T (laptop) | CS-wokol zamkniecia laptopa (sek. 10, "inne cisze") |
| FX-20 | S9 | telewizor (zrodlo, bez zrozumialych slow), widelec o talerz | `BS9 L17`; `SC L970` `Bierze widelec.`; widelec [PROP] | K | N | zawartosc programu poza paskiem: BRAK DANYCH (SC `SC L932`) |
| FX-21 | S10 | wybranie numeru i glos automatu; kroki Karoliny po pokoju; szelest swetra w rekach | `SC L988`; `SC L989` `Automat: "Numer jest chwilowo niedostępny."`; `SC L998`; kroki i szelest [PROP] | K+M | T (glos automatu) | glos automatu = kwestia kanonu, wykonanie wg D02 |
| FX-22 | S10 | ruch uliczny i ptak za oknem | `U04 L64` `odległy ruch uliczny, ptak` [R4] | K | N | to jest "cisza" tej sceny (CS-07..CS-10) |
| FX-23 | S11 | wejscie dwoch kobiet z laptopami, siadanie przy konsoli, sprawdzenie telefonu | `SC L1032`, `SC L1033`, `SC L1044`; dzwieki [PROP] | K | N | hum PSE glosniejszy (`U04 L74`) |
| FX-24 | S11 -> S12 | beep monitora EKG jako most (ostatni dzwiek S11) | `U06 L141` `Rozważyć SOUND BRIDGE`; [R4] | M | T | sek. 14.3, Q5 |
| FX-25 | S12 | beep monitora EKG, stala metrum sceny; urwanie na koncu | `SC L1076` `Cisza. Monitor bije.`; `SC L1103` `Monitor bije. Bije. Bije.`; `U04 L66` | M | T | tempo: Q12; brak ciaglego tonu (CS-13) |
| FX-26 | S12 | uscisk dloni (tkanina, posciel) | `SC L1102` `Aga ściska jego rękę.`; dzwiek [PROP] | K | N | nie zaglusza beepu (`U04 L36`) |
| FX-27 | S13 | kroki Agi po korytarzu, siadanie Joanny na krzesle | `U04 L37` `Tylko kroki.` [R4]; `SC L1113`; `SC L1137`; krzeslo [PROP] | K+M | N | start po milknieciu beepu (PD-19) |
| FX-28 | W-1 | oddech sali przy slowach premiera | `BW1 L18` `Oddech sali przy słowach premiera.` [R4] | K | N | cisza po slowach: CS-15 |
| FX-29 | S14 | syreny alarmowe przy punktach mapy: cichy, odlegly, powtarzajacy sie | `SC L1163`, `SC L1164`, `SC L1202` [SC] | M | T | rytm i liczba sygnalow: BD-05 |
| FX-30 | S14 | szklanka wody podawana mowczyni WHO | `SC L1166`-`L1167` `Kobieta na podium. Czyta coś z kartki. / Nie może skończyć. Ktoś jej podaje szklankę wody.`; dzwiek [PROP] | K+M | T | SC nie opisuje ciszy w tym kadrze; cisza WHO dotyczy drugiego pojawienia (`SC L1198`, CS-16); czy pierwsze pojawienie ma ciszę: BRAK DANYCH |
| FX-31 | S14 | kroki biegnacej Agi po korytarzu | `SC L1175` `Szpital. Aga biegnie korytarzem.` [SC]; kroki [PROP] | K+M | N | pod biegiem narasta muzyka wg `U04 L39` (sek. 8.2) |
| FX-32 | S14 | miganie ekranu ESA "ARES IV -- SIGNAL INTERRUPTED" | `SC L1188`; dzwiek sygnalu ekranu [PROP] | M | T | czy ekran ma dzwiek: BRAK DANYCH w SC |
| FX-33 | S14 | wylaczenie telewizora w hotelu (klik i nagla cisza) | `SC L1221` `Telewizor wyłączony.`; dzwiek [PROP] | M | T | cisza w kadrze "dloni" (`U04 L39`) |
| FX-34 | S14 | puste ulice: odlegle syreny, brak ruchu; pies bez smyczy | `SC L1169` [SC]; odglos psa i odlegle syreny [PROP] | K | N | rym z S1 (KB-22, KP-06) |
| FX-35 | S15 | wiatr, flaga, fala o kadlub, trzeszczacy metal | `SC L1241`; `SC L1245` `Metal trzeszczy.`; `SC L1256` [SC] | K | N | jedyne tlo sceny |
| FX-36 | S15 | luzna lina uderza o maszt dwa razy | `SC L1245` `Luźna lina uderza o maszt -- raz, drugi.` [SC] | K+M | T | dokladnie dwa uderzenia; kontrola po klipie |
| FX-37 | S15 | mewa siada na ramieniu i odlatuje; mewy w ujeciu 4 | `SC L1244`; `SC L1256` [SC] | K+M | T (siadanie) | filtry tresci dla ujecia 2: BRAK DANYCH (GM-16) |
| FX-38 | S15 | jednostajny, odlegly pomruk maszyny gazowca | `SC L1232` `a maszyna płynie dalej` (didaskalium rezyserskie); dzwiek [PROP] | K | N | ma "ciazyc" bez melodii |

---

## 8. Mapa muzyczna

Muzyka dochodzi **wylacznie w montazu** (RW-05, FD-09): zadne audio klipu nie ma zawierac muzyki, a prompt kazdego klipu z audio ja zakazuje (zakaz promptem jest niegwarantowany, GD-05, wiec kazdy klip przechodzi kontrole KQ-01). To jest regula robocza zgodna z `UAF L50` i `AHO L215`; **ostateczna regula audio nalezy do wlasciciela** (ECHO-008; Q1). Mapa nizej pokazuje, gdzie muzyka jest opisana w zrodlach — nie decyduje, ze ma tam byc.

**Rozbieznosc z `U04` (jawnie).** `U04` jest mapa muzyczna odcinka i podaje muzyke m.in. w S1, P1-P4, W-10, W-7, S12, S14 (`U04 L18`-`L39`); nie rozroznia warstwy klipu od warstwy montazu. `UAF L50` `birds). NO music, NO score.` zakazuje muzyki w klipie. Pogodzic to mozna tylko jako dwie warstwy (propozycja `AN3 L-11`, `AN3 R-21`), czego zaden dokument poza `AHO L215` nie zapisuje wprost. Plik trzyma sie dwoch warstw jako reguly roboczej i oznacza kazde miejsce, gdzie zrodla rzedu 4 opisuja muzyke, jako ROZBIEZNOSC RD-01..RD-06.

### 8.1 Segmenty, w ktorych zrodla opisuja muzyke

| Segment | SC (rzad 1) | `U04` (rzad 4) | Beaty i narzedziowe (rzad 4) | Rola | Praca wg A07 (PROPOZYCJA) | Motyw |
|---|---|---|---|---|---|---|
| S1 | `SC L65` `Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.` | `U04 L18` `✓ Pełna — ciepła, ambientowa, miejska`; `Może być diegetic (muzyka z pobliskiej kawiarni). Trwa pod rozmową.` | `UAF L50` zakaz; `F1 L199` `distant cafe music barely audible` (Veo) — RD-01, RD-02 | tlo zwyklego dnia (`SC L66` `To jest świat, który działa.`) | w klipie brak; w montazu tylko wg Q1 (A brak, B muzyka TM-01 pod klipami, C tylko cicha diegetyczna) | TM-01 |
| P1 | brak | `U04 L21` `Delikatna — temat przeszłości`; `Piano lub smyczki.` | `BP1 L16` `Brak muzyki.` — RD-05 | wspomnienie, kameralnie | montaz: TM-02, najlzejsza wersja; wejscie i wyjscie na cieciach scen | TM-02 |
| W-10 | brak | `U04 L23` `Diegetic — muzyka studia TV`; `Jingle newsowy. Normalny.` | `BW10 L14` `cicha muzyczka wejściowa serwisu` vs `UAF L50` — RD-02 | normalnosc newsa | montaz: jingle jako dzwiek diegetyczny (FX-09), nie temat | brak motywu |
| P2 | brak | `U04 L25` `Delikatna — ten sam temat przeszłości`; `Ciągłość z P1 — widz rozpoznaje motyw.` | `BP2 L22` `Brak muzyki.` — RD-05 | codziennosc, ciaglosc | montaz: TM-02, wariant 2 (ten sam motyw) | TM-02 |
| W-7 | brak | `U04 L27` `Diegetic — muzyka studiów TV`; `Kilka kanałów naraz — dźwięki się nakładają, chaos.` | `BW7 L16` `brak muzyki scenariuszowej` | chaos kanalow | montaz: nakladanie dzwiekow kanalow (FX-13), bez tematu | brak motywu |
| P3 | brak | `U04 L28` `Vera odkrywa zdradę: muzyka wygasa w momencie odkrycia. Cisza po cięciu do mieszkania.` | `BP3 L19` `Brak muzyki.` — RD-05 | smutniejszy motyw | montaz: TM-02, wariant 3; wyciszenie w chwili odkrycia (`SC L627`) | TM-02 |
| P4 | brak | `U04 L32` `muzyka wchodzi gdy rozumie co widzi, wygasa gdy zamyka laptopa` | `BP4 L16` `Brak muzyki.` — RD-05 | "prawie nie istnieje" (`U04 L49`) | montaz: TM-02, wariant 4, ledwie slyszalny; wygasniecie na `SC L893` | TM-02 |
| S12 | brak | `U04 L36` `✓ Bardzo cicha — smyczki na tle`; `Muzyka wygasa zanim scena się kończy.` | `BS12 L17` `Brak muzyki.`; `ARCH-01 L14` `bez muzyki która łączy` — RD-03 | beep jako muzyka | do decyzji Q2; do czasu decyzji: sama warstwa beepu (FX-25), bez smyczkow | TM-03 (faktura) lub brak |
| S14 | `SC L1160` `Muzyka: narasta od zera. Smyczki, cisza, smyczki.` | `U04 L39` `Narasta od zera → wygasa`; `U04 L54` motyw glowny na koncu | `BZD L21`; `BZD L136` `Muzyka: ostatni smyczek — urywa się.`; `U03 L113` — RD-04, RD-06 | faktura bez melodii, mechanicznie | montaz: TM-03; koniec wg Q3 | TM-03, TM-04 |

**Segmenty bez muzyki we wszystkich zrodlach:** S3, S4, S6, S7, S8, W-5, S9, S10, S11, S13, W-1, S15. S2 i S5 maja w `U04` wpis "Minimalna" opisany jako hum, nie muzyka (`U04 L19` `Hum elektroniczny, nie muzyka.`; `U04 L24` `PSE hum.`) — dzwiek sali, nie warstwa muzyczna.

### 8.2 Struktura warstwy muzycznej Zero Day (S14) wg zrodel

Os czasu S14 nie istnieje (BD-04: ujecia i czasy ustala `ZERO-UJECIA-021`; metraz S14 jest sporny, `AN3 R-25`), wiec ponizej sa punkty zrodlowe, nie ms.

| Punkt | Co mowia zrodla | Zrodlo | Status |
|---|---|---|---|
| Z-1 start | smyczki zaczynaja sie przy mapie swiata, "od zera" | `U04 L39` `Smyczki zaczynają się przy mapie świata.`; `SC L1160` | [SC]+[R4] |
| Z-2 przebieg | smyczki, cisza, smyczki (dwa wejscia z cisza miedzy nimi); miejsce ciszy nie podane | `SC L1160` `Smyczki, cisza, smyczki.` | [SC]; miejsce: BD-04; RD-06 (U04 mowi o jednym narastaniu) |
| Z-3 narastanie | "Rosną przez 40 sekund" | `U04 L39` | [R4]; do jakiego punktu osi: BD-04 |
| Z-4 wygasanie | wygasaja przy Marcie przy konsoli | `U04 L39` `Wygasają przy Marcie przy konsoli.`; `SC L1200` `Powrót do Marty.` | [R4] |
| Z-5 cisza kadrow | Karolina ze swetrem — cisza; Vera z dlonmi — cisza | `U04 L39`; ktore z dwoch pojawien (`SC L1178`/`SC L1207`; `SC L1183`/`SC L1221`): BD-06 | [R4] |
| Z-6 koniec | trzy zrodla, trzy zakonczenia: motyw glowny 4-5 s przed czernia / urwany smyczek / "Dwa ostatnie w ciszy" | `U04 L54`; `BZD L136`; `U03 L113` | RD-04; Q3 |
| Z-7 czern | cisza po cieciu w czern: minimum 3 s przed napisami | `U06 L169` `Cisza po cięciu: minimum 3 sekundy przed napisami.` | [R4]; w SC dwa czarne ekrany (`SC L1211`, `SC L1224`), po S14 jeszcze S15 (RD-07) |
| Z-8 S15 | bez muzyki: morze, wiatr, metal | `SC L1230` | [SC] |

### 8.3 Zasady wejscia, wyjscia i poziomu muzyki (PROPOZYCJA REZYSERSKA)

| ID | Zasada | Uzasadnienie |
|---|---|---|
| MU-01 | Muzyka nie wchodzi i nie wychodzi na slowie kwestii; wejscia i wyjscia na cieciach scen albo w ciszy C1 | zgodne z "wygasa w momencie odkrycia" (`U04 L28`) i "wygasa gdy zamyka laptopa" (`U04 L32`): zmiany na zdarzeniu obrazu |
| MU-02 | Pod dialogiem muzyka jest wyraznie ponizej ambientu lub rowna mu (zob. 11, PM-04); w pustych kadrach moze wzrosnac | `U04 L18` `Trwa pod rozmową.` (S1) |
| MU-03 | Wygaszanie jest "mechaniczne" (rowna krzywa), nie emocjonalne, w Zero Day | `U04 L52` `Narasta mechanicznie. Wygasa mechanicznie.` |
| MU-04 | Muzyka nie wchodzi w sceny z "Cisza. Bez muzyki." ani w S15 | `SC L979`; `SC L1230` |
| MU-05 | Beep EKG (S12) i muzyka nie rywalizuja: jezeli smyczki, to bez pulsu rytmicznego; beep jest metrum | `U04 L36` `Beep monitora jako część muzyki — nie zagłuszamy, wplatamy.`; `ARCH-08 L73` |

---

## 9. Motywy muzyczne jako opis do licencjonowania

Trzy tematy i motyw glowny pochodza z `U04` (rzad 4, `U04 L43`-`L54`); scenariusz nie opisuje tematow, tylko miejsca muzyki (`SC L65`, `SC L1160`). Ponizsze opisy sa **PROPOZYCJA REZYSERSKA** (brief do licencji bibliotecznej, kompozytora albo innego zrodla — wybor zrodla: Q8). Nie ma tu nazw utworow ani wykonawcow. Prawa, zakres licencji i kanal wydania: BRAK DANYCH w tym pliku (`C04_prawa_i_licencje.md`; `autobot/WYBORY_TRWALE.md`, wybor otwarty 2). Kompozytor, licencja i cue sheet: brak w zrodlach tego tematu.

| Pole briefu | TM-01 TERAZNIEJSZOSC | TM-02 PRZESZLOSC | TM-03 ZERO DAY | TM-04 MOTYW GLOWNY SERIALU |
|---|---|---|---|---|
| Zrodlo opisu | `U04 L46` `Ciepły, ambientowy, lekko elektroniczny.` | `U04 L49` `Kameralny, akustyczny — piano lub skrzypce solo.` | `U04 L52` `to są smyczki bez melodii, tylko faktura.` | `U04 L54` `Zapowiedź, nie rozwinięcie.` |
| Funkcja | `SC L66` `To jest świat, który działa.`; normalnosc przed katastrofa | ciaglosc czterech blokow; widz rozpoznaje ten sam motyw (`U04 L25`) | towarzyszy, nie interpretuje emocji (`U04 L52`) | zapowiedz serialu na koncu E01 |
| Gdzie w E01 | S1; "nigdy wiecej" (`U04 L46`) | P1, P2, P3, P4 (kazdy raz) | S14 (od mapy swiata do Marty przy konsoli, `U04 L39`); S12 tylko wg Q2 | koniec S14, "przez może 4–5 sekund zanim czarny ekran" (`U04 L54`) — RD-04 |
| Charakter | ciepla, bez napiecia i bez niepokoju (`SC L65`); tlo pod rozmowa | kameralna; z blokow na blok "trochę smutniejszy, trochę bardziej zmęczony" (`U04 L49`); w P4 "prawie nie istnieje" | bez melodii, bez rozwiazan; faktura, ktora narasta i gasnie "mechanicznie" (`U04 L52`) | **BRAK DANYCH** (zrodla nie opisuja motywu; szukano: `U04`, `A01`, `ARCH-01`, `BZD`, `AHO`, `docs/przeglad-2026-11-27/`) — BD-08 |
| Instrumentarium (PROP) | miekkie pady i tekstury, lekka elektronika, cieple dzwieki akustyczne; bez wokalu | piano albo skrzypce solo (jedno z dwoch na caly odcinek, zeby motyw byl rozpoznawalny) | sekcja smyczkow, dlugie rowne dzwieki w waskim ambitusie; bez perkusji i syntezatorow | do ustalenia po Q3 i Q8 |
| Ksztalt i tempo (PROP) | wolne do umiarkowanego, puls ledwie wyczuwalny, brak crescendo; harmonicznie jasna | jedna krotka fraza powtarzalna w czterech wariantach; kazdy wariant wolniejszy i rzadszy od poprzedniego | brak pulsu i melodii; narastanie liniowe od ciszy (wg `U04 L39` ok. 40 s), wygaszenie rowne | krotka zapowiedz, 4-5 s, bez rozwiniecia |
| Warianty do zamowienia (PROP) | wersja pod dialog (bez linii prowadzacej), wersja pusta (kadry bez dialogu), petla | wariant 1 (P1, najpelniejszy), 2 (P2), 3 (P3, wygasa w chwili odkrycia), 4 (P4, pojedyncze nuty) | narastanie ok. 40 s; wersja dwuczesciowa "smyczki, cisza, smyczki" (`SC L1160`) z przerwa; wersja stala (bez narastania) | jedna wersja 4-5 s oraz wariant urwany (`BZD L136`) i wariant cichy do porownania — decyzja Q3 |
| Dlugosc materialu (PROP) | co najmniej dlugosc S1 (75 s wg `P002 sek. 4.1`; metraz sporny, RD-13) plus zapas na wariant rozszerzony (`P002` P-1) | kazdy wariant krotszy niz blok (SC podaje bloki od 3,5 do 5 min; muzyka nie gra non stop) | co najmniej narastanie 40 s plus wygaszenie; punkt konca osi: BD-04 | 4-5 s plus ogon do 3 s ciszy (`U06 L169`) |
| Czego unikac (PROP) | napiecia, dysonansow, wyraznego "haka", fraz kojarzacych sie z istniejacymi utworami | orkiestracji, perkusji, sentymentalnego crescendo | melodii, pulsu perkusyjnego, "emocjonalnych" narastan, glosow ludzkich | wszystkiego, co rozwija motyw (zrodlo: "nie rozwinięcie") |
| Wymagania techniczne (PROP) | stemy (tekstura, harmonia, ewentualny puls), stereo, bez limitera na pliku zrodlowym, mozliwosc ciecia na cieciach scen | stemy per wariant, ta sama linia wiodaca, suchy lub krotki poglos (nie koliduje z ambientem) | stemy sekcji, mozliwosc dopasowania dlugosci narastania do osi S14 w ms | stereo, ogon do ciszy; dopasowanie do ciecia w czern |
| Zaleznosci | Q1 (czy w ogole), Q8 (zrodlo) | Q1, Q8; RD-05 | Q2, Q3, Q8; BD-04, BD-06 | Q3, Q8; BD-08 |

---

## 10. Cisze (Sceny 3, 6, 10, 12) z dlugosciami

**Dlugosci.** Scenariusz nie podaje zadnej dlugosci ciszy w ms (BD-01). Jedyne wartosci liczbowe w zrodlach to "cisza przez 3 sekundy" po kwestii w S6 i w S5 (`U04 L62`, `U04 L24`) oraz "minimum 3 sekundy" po czarnym ekranie (`U06 L169`) — wszystkie rzad 4. Pozostale dlugosci tej sekcji sa **PROPOZYCJA REZYSERSKA** wyprowadzona z opisu w scenariuszu ("długo", "przez długi czas", "bardzo długą chwilę"); kolumna "Zrodlo dlugosci" mowi, ktore. Klatki przy 24 fps (ECHO-048; `R001` sekcja `Rachunek kosztu krok po kroku`). Cisze innych segmentow podano tylko tam, gdzie zrodla je opisuja. Znaczenie slowa "cisza" (C1, C2, C3 z sek. 3): Q4. **Znaczenie "K" w oknach C1 i C2:** prompt klipu z samym room tone jako proba; czy model utrzyma okno, jest BRAK DANYCH (GD-17); przy wypelnieniu okna korekta w montazu wg RW-06 (powtorka klipu, obnizenie poziomu okna, bed room tone). C3 jest zawsze wykonaniem montazowym (M). Czas trwania scen S3, S6, S10, S12 wynika z podzialu na ujecia (`UJECIA-003`, `-008`, `-016`, `-018`) i moze zmienic polozenie ciszy, nie jej dlugosc.

| ID | Segment | Moment (zrodlo zdarzenia) | Typ | Dlugosc ms (klatki) | Zrodlo dlugosci | Wykonanie (K / M) i uwagi |
|---|---|---|---|---|---|---|
| CS-01 | S3 | Vera stoi przy boksie i patrzy na fiolke "długo" (`SC L268` `Vera patrzy na nią długo. Nie z wahaniem.`) | C2 | 5000 (120) | [PROP]; SC: "długo" | K: prompt "only ventilation, no other sound"; M: kontrola, ze nic nie wchodzi; bez muzyki (`SC L263`) |
| CS-02 | S3 | Vera zaslania obiektyw kamery (`SC L276` `Zasłania obiektyw.`; `U04 L60` `Jedyny dźwięk to szum wentylacji i szelest karteczki.`) | C2 | 3000 (72) | [PROP]; SC: "Dokładnie. Bez pośpiechu." (`SC L277`) | K+M: wentylacja plus FX-05 (szelest, przyklejenie) dociagniete do klatki gestu; nic poza tym |
| CS-03 | S3 | po szepcie `SC L282` `Już po wszystkim.` | C2 | 2500 (60) | [PROP] | K; wentylacja bez zmiany poziomu; szept jest kwestia (wykonanie jezykowe: `ZERO-PAKIET-001-Q8`, GD-10; polski glos zamiast angielskiego: Q7) |
| CS-04 | S3 | `SC L286` `Wychodzi. Kamera zostaje przy pustym boksie.` — pusty boks z fiolka (KB-07) | C2 | 3000 (72) | [PROP] | K (kadr bez postaci, tryb tekst do wideo); cisza trwa do ciecia na S4 bez wygaszenia (PD-04) |
| CS-05 | S5 | po rozmowie z Karolina: `SC L410` `Rozłączenie. Marta patrzy przez chwilę przed siebie.` | C2 | 3000 (72) | [R4]: `U04 L24` `cisza przez 3 sekundy` | K+M; wchodzi w DISSOLVE do P2 (PD-07) |
| CS-06 | S6 | po kwestii `SC L578` `Tak. Pewnie zakłócenia.` — Marta wraca do monitorow (`SC L580`) | C2 | 3000 (72) | [R4]: `U04 L62` `cisza przez 3 sekundy zanim kamera przejdzie do szafy` | K+M: hum PSE obnizony do room tone na 3000 ms, powrot na wejsciu kadru szafy (`SC L582`); bez muzyki (`U04 L26`) |
| CS-07 | S10 | otwarcie sceny: `SC L979` `Cisza. Bez muzyki.`; Karolina siedzi pod oknem | C2 | 3000 (72) | [PROP] | K: tylko oddalony ruch i ptak (`U04 L64`); zadnego dzwieku wnetrza |
| CS-08 | S10 | po automacie i rozlaczeniu: `SC L991` `Rozłącza. Siedzi.` | C2 | 3000 (72) | [PROP] | K+M; po `SC L989` `Automat: "Numer jest chwilowo niedostępny."` cisza nie moze byc krotsza niz glos automatu |
| CS-09 | S10 | Karolina patrzy na sweter "przez długi czas" (`SC L996`) | C2 | 5000 (120) | [PROP]; SC: "długi czas" | K; ewentualny szelest swetra dopiero na `SC L998` (FX-21) |
| CS-10 | S10 | koniec sceny: `SC L1002` `Sweter w ramionach. Okno. Niebo. Cisza.` | C2 | 4000 (96) | [PROP] | K; cisza do ciecia na S11, gdzie hum PSE jest glosniejszy (`U04 L74`, PD-17) |
| CS-11 | S12 | po `Nie rób podsumowania.` (`SC L1076` `Cisza. Monitor bije.`) | C1 | 2500 (60) | [PROP] | M: sam beep (FX-25), ambient OIT na room tone |
| CS-12 | S12 | przed kwestia Pawla `SC L1090` `PAWEŁ (po dłuższej chwili, nie otwierając oczu)` | C1 | 3000 (72) | [PROP]; SC: "po dłuższej chwili" | M: beep; brak innych dzwiekow |
| CS-13 | S12 -> S13 | beep milknie (`SC L1103` `Monitor bije. Bije. Bije.`; `U04 L66` `Nie przyspiesza przy śmierci — milknie.`) | C2 | 2500 (60) | [PROP]; moment: Q6 | M: urwanie na ostatnim uderzeniu, **bez ciaglego tonu**; korytarz S13 zaczyna sie od room tone (PD-19) |
| CS-14 | W-5 | po `SC L848` `Pracujemy.` stoi `SC L850` `Cisza w studiu po tym zdaniu.` | C2 | 3000 (72) | [R4]: `U04 L68` `Kilka sekund.` (przypisane do innego zdania, RD-09) | K+M; bez jingle (`U04 L31`) |
| CS-15 | W-1 | po slowach premiera (`U04 L38` `Cisza w studiu po jego słowach.`) | C2 | 3000 (72) | [PROP]; zrodlo bez liczby | K+M; potem CUT na S14 i start smyczkow "od zera" (PD-21) |
| CS-16 | S14 | WHO: `SC L1198` `Sala bez pytań. Cisza zamiast pytań.` | C2 | 4000 (96) | [PROP]; zrodlo bez liczby | M: wyciszenie syren w tym kadrze lub zostawienie ich jako jedyny dzwiek — Q3 / UJECIA-021 |
| CS-17 | S14 | czarne ekrany: `SC L1211` `Czarny ekran.`; `SC L1224` `Czarny ekran.` | C3 | wewn. czern L1211: BRAK DANYCH; koncowa >= 3000 (72) | [R4] dla koncowej: `U06 L169`; wewnetrzna: `AN3 R-27`, BD-04 | M; zrodlo liczy cisze po jednym cieciu w czern, SC ma dwa (RD-07) |
| CS-18 | S15 | koniec: `SC L1258` `Cisza trzyma się dłużej, niż jest wygodnie.` | C1 | 5000 (120) | [PROP]; `AN1 L654` `potrzebuje czasu` | K: morze, wiatr, metal bez zdarzen; cisza = same dzwieki morza, bez muzyki (`SC L1230`) |
| CS-19 | S15 -> koniec | po HARD CUT TO BLACK (`SC L1260` `Czarny ekran.`) | C3 | >= 3000 (72) | [R4]: `U06 L169` | M; przed napisami |
| CS-20 | P4 | po `SC L893` `Zamyka laptopa.`: `SC L895` `Siedzi w ciszy przez bardzo długą chwilę.` | C2 | 4000 (96) | [PROP]; SC: "bardzo długą chwilę" | K+M; muzyka wygasa w tym miejscu (`U04 L32`); w laboratorium "tylko klawiatura" (`U04 L32`) |

---

## 11. Zasady poziomow i miksu

Wszystkie poziomy to **cele miksu w montazie** (nie parametry dla modelu, GD-16). Odniesieniem jest dialog = 0 dB (`P002 sek. 4.0`). Wartosci dla Sceny 1 pochodza z `P002 sek. 4.3` (kolumna "poziom dzwieku"); wartosci dla pozostalych klas sa **PROPOZYCJA REZYSERSKA** i **ZALOZENIEM** do zmierzenia w pierwszym miksie probnym.

| ID | Zasada | Wartosc | Zrodlo / status |
|---|---|---|---|
| PM-01 | Dialog jest odniesieniem; wszystko inne jest poziomem wzglednym wobec niego | dialog 0 dB | `P002 sek. 4.0` |
| PM-02 | Ambient: poziom zalezy od okna kwestii i perspektywy | S1: -14 dB w oknach bez dialogu przy poziomie ulicy; -22 dB pod dialogiem; -16 dB w kadrach bez dialogu; -18 dB w insercie z bliska (K03); -24 dB w widoku z oddali (K01 0-3000 ms) | `P002 E004`, `E013`, `E032`, `E039`, `E053`; tabela 13.2 |
| PM-03 | Klasy poziomu ambientu poza S1 (kolumna "Klasa" z 6.2) | **Z** (zywe): jak S1 (-14 bez dialogu, -22 pod dialogiem); **P** (przeszlosc, wnetrza ciche): -22 bez dialogu, -26 pod dialogiem; **C** (cisza): room tone -28 bez dialogu, -32 pod dialogiem; **M** (studio TV): -24 | [PROP]; do zmierzenia |
| PM-04 | Muzyka: pod dialogiem ponizej ambientu lub rowna mu; w kadrach bez dialogu moze wzrosnac; wejscia i wyjscia 1500-3000 ms, na zdarzeniu obrazu (MU-01) | pod dialogiem -24 dB; bez dialogu do -14 dB | [PROP] |
| PM-05 | Efekty zdarzen: szczyty wzgledem dialogu | tramwaj -10 dB szczyt; smiech diegetyczny -6 dB; wibracja telefonu -12 dB; dzwonek -16 dB; kroki -18 do -20 dB; sygnal rozlaczenia -24 dB | `P002 E007`, `E054`, `E061`, `E015`, `E101`, `E109`, `E084` |
| PM-06 | Glos z urzadzenia (telefon, radio, wideokonferencja): cichszy od dialogu, pasmo waskie | -8 dB, filtr pasmowy (telefon w S1) | `P002 E074`, `E080`; obrobka selektywna wymaga osobnej linii (RW-04) |
| PM-07 | Beep EKG (S12): staly metrum; w moscie J-cut (PD-18) rosnie | -20 dB w S12; w moscie od -32 dB do -20 dB | [PROP]; Q5, Q12 |
| PM-08 | Zmiany poziomu ambientu na granicach kwestii | rampa 250 ms (6 klatek); crossfade 250 ms na szwach klipow | `P002 sek. 6 krok 11` (crossfade); rampa [PROP] |
| PM-09 | Spojnosc glosnosci dialogu miedzy sasiednimi klipami: model jej nie gwarantuje; roznica poziomu dialogu miedzy klipami wieksza niz 3 dB = korekta | 3 dB | [PROP] kryterium kontroli, nie gwarancja; tolerancji poziomu dialogu w dB zadne zrodlo nie podaje (BRAK DANYCH; `P002` P-10 dotyczy startu kwestii w klatkach, nie dB) |
| PM-10 | Stereo: wynik modelu jest stereo (GD-01); efekty ruchome panowane zgodnie z kierunkiem ruchu w kadrze (np. tramwaj z prawej do lewej, `P002 E116`); dialog w razie niezgodnosci lokalizacji z kadrem zsumowany do srodka | nie dotyczy (zasada opisowa) | [PROP]; lokalizacja glosow w stereo wzgledem kadru: BRAK DANYCH (GD-16) |
| PM-11 | Loudness docelowy (LUFS) i true peak eksportu: **BRAK DANYCH** — zrodla nie podaja zadnej skali (`AN3 L-09` pkt 6); wartosc zalezy od kanalu wydania (`autobot/WYBORY_TRWALE.md`, wybor otwarty 2) | do ustalenia w `D03_muzyka_grade_eksport.md` | BD-03; Q11 |
| PM-12 | Kolejnosc ustawiania miksu: dialog, ambient, efekty, muzyka; kazdy klip normalizowany dopiero w ramach miksu sceny, nie osobno | nie dotyczy (zasada opisowa) | [PROP] |
| PM-13 | Polski glos zastepujacy angielski: poziom 0 dB, okna z tabeli kwestii `P002 sek. 4.2`; poziomy ambientu pod nim jak pod angielskim | 0 dB | [PROP]; zalezy od Q7 |
| PM-14 | Cisza nie jest zastepowana cyfrowym zerem w srodku sceny (szwy by to ujawnily); cyfrowa cisza tylko po cieciu w czern (C3) | nie dotyczy (zasada opisowa) | [PROP]; CS-17, CS-19 |

**Zmiana wlasciciela ECHO-165 (2026-12-07; zastepuje PM-04 w czesci poziomu muzyki pod dialogiem; caly serial).**
Cytat: „pełna głośność muzyki jest na początku i na końcu sceny […] do momentu pierwszego dialogu, kiedy obniża się
jej głośność o połowę i wznawia się pełna głośność w momencie zakończenia ostatniego dialogu. Od pierwszego dialogu
do ostatniego głośność jest cały czas pięćdziesiąt procent. Popraw.”
Zasada: muzyka 100% od poczatku sceny do pierwszej kwestii; od poczatku pierwszej do konca ostatniej kwestii stale 50%
(polowa amplitudy = −6 dB wzgledem pelnej; odczyt orkiestratora, do sprostowania); po ostatniej kwestii 100% do konca
sceny. Rampa 0,5 s konczy sie dokladnie na starcie pierwszej kwestii; powrot: rampa 0,5 s zaczyna sie dokladnie na
koncu ostatniej. Pelna glosnosc = poziom muzyki bez dialogu z dotychczasowego miksu. Krotki fade-in na poczatku i
fade-out na koncu sceny bez zmian; true peak < −1 dBFS. Dzwieki tla i efekty (kroki, tramwaj, smiech, telefon)
nie sa kwestia. Narzedzie i pomiary: `media/muzyka/E01/podglad/miks_muzyka_pod_scene.py`,
`docs/produkcja/audio/MUZYKA_E01_opis_scen.md` sek. 1 i 6.3.

**Zmiana wlasciciela ECHO-173 (2026-12-07; caly serial) — ECHO-165 100/50/100 zastapione ECHO-173 50/30/50.**
Cytat: „Zmieńmy zasady i przyciszajmy do trzydziestu procent. Muzyka jest zbyt rozpraszająca. A startujemy z
głośnością pięćdziesiąt. Zasada ta będzie dotyczyć wszystkich scen.”
Zasada: od poczatku sceny do startu pierwszej kwestii muzyka 50%; od pierwszej do konca ostatniej kwestii 30%; po
ostatniej kwestii znow 50%. Procenty liczone od dotychczasowej „pelnej” glosnosci muzyki danej sceny (ECHO-165) jako
amplituda: 50% = −6,0 dB, 30% = −10,5 dB (odczyt orkiestratora, do sprostowania). Ksztalt, rampy 0,5 s, fade-in/out
2 s i definicja kwestii — bez zmian (jak ECHO-165 wyzej). Narzedzie (`miks_muzyka_pod_scene.py`) ma domyslnie
poziomy ECHO-173 (`--przed-db −6 --srodek-db −10.5 --po-db −6`); podglady i pomiary: `MUZYKA_E01_opis_scen.md` sek. 6.3.

---

## 12. Kontrola dzwieku po klipie (uzupelnienie procedury `P002 sek. 6`)

Kazdy klip przechodzi kontrole z `P002 sek. 6` (kroki 1-13). Ponizsze pozycje dotycza tylko dzwieku. Kryteria to **PROPOZYCJA**; wynik kontroli nie jest gwarancja modelu (GD-09).

| ID | Sprawdz | Jak | Kryterium |
|---|---|---|---|
| KQ-01 | brak muzyki w klipie (takze cichej, diegetycznej) | odsluch calego klipu i spektrogram (`P002 sek. 6 krok 6`) | jakakolwiek muzyka = klip odrzucony, audio wymienione w montazu albo zadanie `Remove` (GD-14) |
| KQ-02 | brak zrozumialych slow poza zaplanowanymi kwestiami (gwar, telewizor, kolejki, zabawa dziecka) | odsluch; przy watpliwosci transkrypcja | zero zrozumialych slow spoza kanonu |
| KQ-03 | zdarzenia z tabeli (tramwaj, dzwonek, wibracja, sygnaly, beep) w tolerancji | porownanie z plan ms (`P002 sek. 6 krok 4`) | zdarzenia SFX +/- 250 ms (`P002 sek. 6`, P-10); inaczej dokladka w montazu |
| KQ-04 | ciaglosc ambientu na szwie z poprzednim klipem | odsluch 2 s przed i po szwie | brak skoku tonalnego; w razie skoku: bed + crossfade 250 ms (RW-02) |
| KQ-05 | cisza w klipie nie jest wypelniona dzwiekiem (CS-01..CS-13) | odsluch okien ciszy | w oknie tylko room tone lokacji; wypelnienie = powtorka klipu albo korekta okna w montazu (RW-06; GD-17) |
| KQ-06 | brak ciaglego tonu monitora i brak beepu w klipie S12 | odsluch | beep wylacznie z montazu (RW-08) |
| KQ-07 | poziom dialogu miedzy sasiednimi klipami | miernik poziomu w programie montazowym | roznica nie wieksza niz 3 dB (PM-09) |
| KQ-08 | kanal stereo: kierunek ruchomych zrodel zgodny z kadrem | odsluch na sluchawkach | tramwaj, kroki zgodne z kierunkiem ruchu w obrazie |
| KQ-09 | glos z urzadzenia brzmi jak z urzadzenia (telefon, radio, lacze) i jest cichszy od dialogu | odsluch | zgodnie z PM-06; w razie porazki — linia osobno (RW-04) |
| KQ-10 | liczba i rytm zdarzen kluczowych: dwa uderzenia liny (FX-36), dwa bzyczenia telefonu (`P002 E061`), dwa sygnaly poczty (FX-18) | odsluch klatka po klatce | liczba zgodna z planem |
| KQ-11 | tryb audio klipu zgodny z planem (`generate_audio: true` albo `false`, GD-02, Q17) | sprawdzenie, czy plik ma sciezke audio (`ffprobe`, jak `P002 sek. 6 krok 2`) i odsluch | klip z `false` bez dzwieku; klip z `true` ze sciezka stereo (GD-01); inaczej powtorka zadania |

---

## 13. Szczegolowe tlo dzwiekowe Sceny 1

### 13.1 Ramy

- **Co jest zrodlem osi.** Klipy `K01`-`K08`, ich granice w ms i klatkach, ID zdarzen `Enn`, kwestie `L01`-`L12` i poziomy zdarzen pochodza z `P002 sek. 4` (os czasu w ms; 24 fps wg ECHO-048 i `R001`, GD-13). `P002` powstal pod Klinga 4.0 (RD-15), wiec **uklad klipow K01-K08 jest historyczny**: czasy zdarzen w ms zostaja zrodlem osi, ale granice klipow i szwy zaleza od ukladu klipow dla Seedance 2.5 (K03 trwa 3000 ms, a Seedance przyjmuje 4-30 s; RD-16, Q16). Ten plik **nie zmienia** osi, klipow, promptow ani kwestii `P002`; dodaje podzial na warstwy, poziomy, szwy i warunkowe dodatki. Zmiany promptow audio, jesli beda potrzebne, wejda przez plik `docs/produkcja/pakiet/A08_przewodnik_promptow_kling.md` albo korekte `P002`.
- **Warunek metrazu (RD-13, Q14).** Cala sek. 13 (okna S1-W1..W10, poziom A(t), zdarzenia S1-Z, szwy, S1-D4) obowiazuje **tylko dla wariantu `P002` P-1 = A (75 s, 0-75000 ms)**. Scenariusz podaje dla Sceny 1 `SC L62` `SCENA 1  [CZAS: ok. 3,5 min]`, a `P002 L162` mowi, ze `Brakujace ok. 135 s to wylacznie montaz miejski` i kieruje do decyzji P-1. Dla P-1 = B (ok. 210 s, dodatkowe klipy miejskie, `P002 sek. 7 poz. 12`) albo P-1 = C (84 s wg `ARS L110`) osie, okna, szwy i podklad S1-W9 wymagaja przeliczenia; ten plik ich nie przelicza.
- **Co mowi scenariusz o dzwieku Sceny 1.** `SC L68` `Tramwaj na Nowym Świecie.`; `SC L69` `rowery, psy na smyczach`; `SC L70` `śmiech przy stolikach`; `SC L90` `Telefon Karoliny wibruje.`; `SC L110` `Rozłączenie.`; `SC L122` `Kamera zostaje na pustym murku przez chwilę.`; `SC L123` `Świat trwa. Ciepło. Kompletność.` Muzyka: `SC L65` (RD-01, Q1). Scena nie ma projektowanych ciszy: ambient trwa przez cala scene, a pusty murek konczy ja zyjaca ulica.
- **Perspektywa.** Poziom zbiorczy ambientu rosnie z oddali do poziomu ulicy w K01 (-24, -18, -14 dB w oknach po 3000 ms; 13.4), potem zalezy od okna dialogu. Przejscia miedzy tymi trzema stopniami w montazie maja rampe 750 ms (18 klatek) zamiast schodka [PROP].
- **Jezyk dialogu.** Klip niesie dialog EN (PROPOZYCJA EN w `P002`); kanon PL bez zmian. Jezeli polski glos ma zastapic angielski (Q7 B), audio K02-K07 trzeba zastapic w calosci albo wygenerowac te klipy z `generate_audio: false` (Q17): wtedy wszystkie wiersze "K" w 13.2 i 13.3 staja sie "M".

### 13.2 Warstwy dzwieku Sceny 1 (S1-Wn)

Poziom zbiorczy ambientu `A(t)` = wartosc z 13.4 w danym oknie. Warstwy S1-W1..S1-W4 sa **PROPOZYCJA podzialu** zbiorczego ambientu z `P002` na skladniki (`P002` opisuje ambient jako jedna sciezke: "miasto: kroki, glosy, ptaki"); ich offsety wzgledem `A(t)` sa celem miksu, nie parametrem dla modelu.

| ID | Warstwa | Zawartosc | Okno ms (klatki) | Poziom | Gdzie | Zrodlo i status |
|---|---|---|---|---|---|---|
| S1-W1 | Podklad miasta | ciagly szum odleglego ruchu i miasta, bez rozpoznawalnych zdarzen | 0 (0) - 75000 (1800) | A(t) -2 dB | K | `P002 E004`, `E009`, `E013` itd.; podzial [PROP] |
| S1-W2 | Gwar | nieczytelne glosy tla, bez zrozumialych slow; w K03 dodatkowo ciszej | 0 (0) - 75000 (1800); K03: 15000 (360) - 18000 (432) o 3 dB nizej | A(t) -5 dB | K | `P002 E001`, `E024`, `E032`, `E039`; kontrola KQ-02 |
| S1-W3 | Kroki i bruk | kroki przechodniow na bruku, rozne odleglosci | 3000 (72) - 15000 (360) i 18000 (432) - 75000 (1800) | A(t) -7 dB | K | `P002 E009`, `E013`, `E024`, `E039`, `E106`, `E113`; K03 bez krokow (`E032`) |
| S1-W4 | Ptaki | ptaki w tle | 0 (0) - 75000 (1800) | A(t) -8 dB | K | `P002 E004`, `E009`, `E013`, `E024`, `E032`, `E039`, `E106`, `E113` |
| S1-W5 | Zdarzenia ulicy | tramwaj, dzwonek roweru, smiech przy stolikach, kroki przechodniow | okna: 13.3 (S1-Z01 - S1-Z04, S1-Z13, S1-Z14) | wg 13.3 | K+M | `P002 sek. 4.3` |
| S1-W6 | Zdarzenia postaci | smiech, wibracja telefonu, sygnal rozlaczenia, kroki obojga | okna: 13.3 (S1-Z05, S1-Z06, S1-Z09 - S1-Z12) | wg 13.3 | K+M | `P002 sek. 4.3` |
| S1-W7 | Glos z telefonu | Marta, kwestie L08 i L10, poza kadrem | 46000 (1104) - 48875 (1173); 51625 (1239) - 53875 (1293) | -8 dB, filtr pasmowy | K (+M: osobna linia) | `P002 E074`, `E080`; RW-04 |
| S1-W8 | Dialog | kwestie L01-L12 (Karolina, Michal) | okna kwestii: `P002 sek. 4.2` | 0 dB | K | `P002 sek. 4.2`; tu nie powtarzany |
| S1-W9 | Podklad montazowy | ciagly ambient miasta pod calym ciagiem klipow, wyrownujacy szwy | 0 (0) - 75000 (1800) | A(t) -10 dB | M | `P002 sek. 6 krok 11` (ambient ciagly pod K01-K08); poziom [PROP]; Q10 |
| S1-W10 | Muzyka (warunkowa) | wg Q1: B muzyka TM-01 pod klipami (fade-in 2000 ms, fade-out konczy sie w 75000 ms); C tylko cicha muzyka z kawiarni w oknie K01 | B: 0 (0) - 75000 (1800); C: 6000 (144) - 9000 (216) | B: -24 dB pod dialogiem, do -14 dB bez dialogu (PM-04); C: -30 dB | M | `SC L65`, `U04 L18`; [PROP]; wariant A = brak warstwy |

### 13.3 Zdarzenia dzwiekowe Sceny 1 (S1-Zn)

Wszystkie ms i poziomy z `P002 sek. 4.3`; klatki przy 24 fps (ECHO-048). "Sync" T = krytyczne dla synchronizacji z obrazem; przy T tolerancja kontroli +/- 250 ms (`P002 sek. 6`, P-10 — do decyzji wlasciciela); poza tolerancja zdarzenie dociaga sie w montazu z biblioteki (`P002 sek. 7` poz. 6; Q9).

| ID | Zdarzenie P002 | Klip | Start ms (klatka) | Koniec ms (klatka) | Dlugosc ms | Opis | Poziom | Gdzie | Sync | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| S1-Z01 | E007 | K01 | 1000 (24) | 5000 (120) | 4000 | tramwaj: przejazd, toczenie kol, lekki pisk na szynach | -10 dB szczyt | K+M | T | tramwaj widoczny 0-3000 ms (`E002`); dzwiek wchodzi 1000 ms po starcie |
| S1-Z02 | E015 | K01 | 6250 (150) | 6750 (162) | 500 | dzwonek rowerowy, pojedynczy, blisko | -16 dB | K+M | T | `SC L69` rowery; cichy, jedno uderzenie |
| S1-Z03 | E018 | K01 | 7500 (180) | 9000 (216) | 1500 | smiech przy stolikach kawiarni, kilka osob, nieczytelne slowa | -16 dB | K | N | `SC L70`; kontrola KQ-02 (brak zrozumialych slow); ogon na szwie K01/K02 |
| S1-Z04 | E026 | K02 | 10500 (252) | 12500 (300) | 2000 | kroki przechodnia za murkiem (z lewej do prawej) | -18 dB | K | N | pan: z lewej do prawej (PM-10) |
| S1-Z05 | E054 | K04 | 34500 (828) | 36500 (876) | 2000 | smiech Karoliny (glosny) i Michala, diegetyczny | -6 dB | K | T | `SC L87` `Karolina śmieje się głośno. Michał też.`; usta w obrazie (`E052`) |
| S1-Z06 | E061 | K05 | 38000 (912) | 39500 (948) | 1500 | wibracja telefonu na kamieniu, dwa krotkie bzyczenia | -12 dB | K+M | T | `SC L90` `Telefon Karoliny wibruje.`; start na pierwszej klatce klipu (szew twardy) |
| S1-Z07 | E074 | K05 | 46000 (1104) | 48875 (1173) | 2875 | glos Marty z telefonu (L08), poza kadrem | -8 dB, filtr pasmowy | K (+M: osobna linia) | T | kwestia `SC L102`; obrobka selektywna: RW-04; wariant `P002` P-4 |
| S1-Z08 | E080 | K05 | 51625 (1239) | 53875 (1293) | 2250 | glos Marty z telefonu (L10), poza kadrem | -8 dB, filtr pasmowy | K (+M: osobna linia) | T | kwestia `SC L108` |
| S1-Z09 | E084 | K05 | 53875 (1293) | 54125 (1299) | 250 | krotki sygnal zakonczenia polaczenia w sluchawce, cichy | -24 dB | K+M | T | `SC L110` `Rozłączenie.`; 250 ms |
| S1-Z10 | E101 | K06 | 62625 (1503) | 65000 (1560) | 2375 | kroki obojga po chodniku (ruszaja) | -18 dB | K | N | kierunek: do budynku |
| S1-Z11 | E107 | K07 | 65000 (1560) | 67000 (1608) | 2000 | krotki smiech Karoliny, bez slow | -12 dB | K | T | `SC L119`; start na pierwszej klatce klipu (szew twardy) |
| S1-Z12 | E109 | K07 | 67000 (1608) | 70000 (1680) | 3000 | kroki obojga oddalajace sie | -20 dB | K | N | oddalenie: poziom spada do konca klipu |
| S1-Z13 | E116 | K08 | 72000 (1728) | 74500 (1788) | 2500 | tramwaj: przejazd z prawej do lewej, toczenie kol | -10 dB szczyt | K+M | T | tramwaj w obrazie 72000-74000 (`E115`); pan prawa do lewa |
| S1-Z14 | E118 | K08 | 74500 (1788) | 75000 (1800) | 500 | kroki przechodzacej kobiety | -18 dB | K | N | kobieta w obrazie 74000-75000 (`E117`) |

### 13.4 Poziom zbiorczy ambientu w oknach (A(t))

Dane z `P002` (zdarzenia ambientu `E004`-`E113`). Okna dialogowe: ambient jest nizszy o 6 dB (wobec -16 dB) albo o 8 dB (wobec -14 dB) niz w oknach bez dialogu.

| Zdarzenie P002 | Klip | Start ms (klatka) | Koniec ms (klatka) | Poziom zbiorczy ambientu | Perspektywa i okno |
|---|---|---|---|---|---|
| E004 | K01 | 0 (0) | 3000 (72) | -24 dB | z oddali (widok z gory) |
| E009 | K01 | 3000 (72) | 6000 (144) | -18 dB | blizej (poziom fasad) |
| E013 | K01 | 6000 (144) | 9000 (216) | -14 dB | poziom ulicy |
| E024 | K02 | 9000 (216) | 15000 (360) | -14 dB | plan sredni dwojki, bez dialogu |
| E032 | K03 | 15000 (360) | 18000 (432) | -18 dB | zblizenie na sweter (przytlumione) |
| E039 | K04 | 18000 (432) | 34500 (828) | -22 dB | pod dialogiem L01-L04 |
| E053 | K04 | 34500 (828) | 38000 (912) | -16 dB | bez dialogu (smiech, wziecie za reke) |
| E060 | K05 | 38000 (912) | 39500 (948) | -16 dB | bez dialogu (wibracja telefonu) |
| E065 | K05 | 39500 (948) | 53875 (1293) | -22 dB | pod dialogiem L05-L10 (rozmowa z telefonem) |
| E083 | K05 | 53875 (1293) | 57000 (1368) | -16 dB | bez dialogu (rozlaczenie, wstawanie) |
| E090 | K06 | 57000 (1368) | 58500 (1404) | -16 dB | bez dialogu (spojrzenia) |
| E094 | K06 | 58500 (1404) | 62625 (1503) | -22 dB | pod dialogiem L11-L12 |
| E100 | K06 | 62625 (1503) | 65000 (1560) | -16 dB | bez dialogu (ruszaja) |
| E106 | K07 | 65000 (1560) | 70000 (1680) | -16 dB | plan szeroki |
| E113 | K08 | 70000 (1680) | 75000 (1800) | -16 dB | pusty murek |

### 13.5 Szwy klipow (dzwiek)

Tabela szwow dotyczy ukladu K01-K08 z `P002`; po zmianie ukladu klipow dla Seedance (Q16) szwy przelicza sie wedlug tych samych zasad. Kazdy szew ma okno 250 ms (6 klatek) przed granica (`P002 sek. 6 krok 11`: przenikania 250 ms na cieciach). **Miekki szew** = audio nastepnego klipu startuje 250 ms przed cieciem obrazu (J-cut 250 ms), dopuszczalny tylko gdy pierwsze 250 ms klipu nie ma zdarzenia krytycznego. **Twardy start** = nastepny klip startuje na granicy, a poprzedni schodzi w ostatnich 250 ms.

| Granica ms (klatka) | Klipy | Ambient zbiorczy (dB) przed -> po | Zdarzenie na starcie nastepnego klipu | Typ szwu (PROPOZYCJA) | Uwagi |
|---|---|---|---|---|---|
| 9000 (216); okno 250 ms: 8750 (210) - 9000 (216) | K01 -> K02 | -14 -> -14 | E025: brak SFX do 1500 ms | miekki: audio K02 startuje 250 ms wczesniej (J-cut 250 ms) | K01 konczy sie smiechem przy stolikach (`E018`); ogon smiechu schodzi w crossfadzie |
| 15000 (360); okno 250 ms: 14750 (354) - 15000 (360) | K02 -> K03 | -14 -> -18 | E033: brak SFX | miekki, crossfade 250 ms | skok perspektywy: z planu sredniego na makro; ambient robi sie przytlumiony (`E032`) |
| 18000 (432); okno 250 ms: 17750 (426) - 18000 (432) | K03 -> K04 | -18 -> -22 | E036: cisza dialogowa do 500 ms; brak SFX | miekki, crossfade 250 ms | pierwsza kwestia dopiero od 18500 ms (L01) |
| 38000 (912); okno 250 ms: 37750 (906) - 38000 (912) | K04 -> K05 | -16 -> -16 | E061: wibracja telefonu od pierwszej klatki | twardy start K05; 250 ms schodzenia tylko po stronie K04 | ciecie bez `first_frame` (`P002 sek. 3`); K04 konczy sie 1500 ms bez SFX (`E056`) — wibracja nie moze zniknac w szwie |
| 57000 (1368); okno 250 ms: 56750 (1362) - 57000 (1368) | K05 -> K06 | -16 -> -16 | E091: brak SFX do 5625 ms | miekki, crossfade 250 ms | ciaglosc: koniec K05 to rozlaczenie, wstawanie; kadr koncowy = pierwsza klatka K06 |
| 65000 (1560); okno 250 ms: 64750 (1554) - 65000 (1560) | K06 -> K07 | -16 -> -16 | E107: smiech Karoliny od pierwszej klatki | twardy start K07; 250 ms schodzenia po stronie K06 | kroki z `E101` (K06) zlewaja sie z krotkim smiechem (`E107`) — kontrola, czy smiech nie zaczyna sie dwa razy |
| 70000 (1680); okno 250 ms: 69750 (1674) - 70000 (1680) | K07 -> K08 | -16 -> -16 | E114: brak SFX do 2000 ms | miekki, crossfade 250 ms | kroki oddalajace sie (`E109`) gasna; murek pusty — ambient zostaje jedynym dzwiekiem (swiat trwa, `SC L123`) |

### 13.6 Dodatki warunkowe i zgodnosc z `P002`

| ID | Dodatek lub uwaga | Status | Decyzja |
|---|---|---|---|
| S1-D1 | opcjonalny cichy szelest dzianiny przy oddechu Michala w K03, 1000-2000 ms (`P002 E034` `Michal oddycha - sweter delikatnie sie unosi`), -30 dB; `P002 E033` mowi "brak SFX", wiec dodatek wymaga zgody | [PROP] | Q9 |
| S1-D2 | rampa 750 ms przy stopniach -24 -> -18 -> -14 dB w K01 (3000 i 6000 ms) | [PROP] | nie (technika) |
| S1-D3 | ogon smiechu z K01 (`E018`) zbiega w crossfadzie szwu 9000 ms zamiast urwania | [PROP] | nie (technika) |
| S1-D4 | rozbieznosc z `F1`: tramwaj 0-4 s, golebie ok. 2 s, dzwonek ok. 6 s, "distant cafe music barely audible" — `P002` ma tramwaj 1000-5000 ms, dzwonek 6250-6750 ms, brak muzyki; obowiazuje `P002` (zatwierdzony produkt), `F1` dotyczy narzedzia Veo | RD-10 | nie |
| S1-D5 | pusty murek (K08): dzwiek konczy sie zyjaca ulica (tramwaj 72000-74500 ms, kroki 74500-75000 ms), bez ciszy i bez muzyki; cisza projektowana w S1 nie wystepuje | zgodne z `SC L122`-`L123` | nie |
| S1-D6 | K03 (15000-18000 ms, insert swetra) trwa 3000 ms, czyli mniej niz minimum klipu Seedance 2.5 (4000 ms, GD-13); okno ambientu E032 (-18 dB, bez SFX) zostaje w planie niezaleznie od ukladu klipow | RD-16 | Q16 |

---

## 14. Kadry bez postaci i przejscia

Wpisy dla dziedziny dzwieku: **dzwiek kadrow bez postaci i przejsc** — room tone, cisza z dlugosciami, ambient, mosty dzwiekowe (L-cut, J-cut, SOUND BRIDGE EKG), co generowac w klipie, a co dokladac w montazu (ECHO-041; wymog `SCEN` S-D7). ID kadrow (`KB-nn`, `KP-nn`) i przejsc (`PR-nn`) sa z `A01 sek. 7`; ten plik dodaje do nich dzwiek. Elementy spoza scenariusza sa **PROPOZYCJA REZYSERSKA**.

### 14.1 Zasady dzwieku kadrow bez postaci (KZ-nn)

| ID | Zasada | W klipie (K) | W montazu (M) | Zrodlo / status |
|---|---|---|---|---|
| KZ-01 | **Room tone.** Kazdy kadr bez postaci niesie ten sam room tone co klipy dialogowe tej lokacji (fraza z 6.1), zeby ciecia sie nie slyszaly | prompt kadru (czesc dzwiekowa) ma ten sam opis ambientu, bez dialogu i bez muzyki | bed lokacji pod kadrem (RW-10) wyrownuje roznice miedzy klipami | [PROP]; GD-11 (ciaglosc przez montaz albo przedluzanie klipu, Q16) |
| KZ-02 | **Pusty kadr po wyjsciu.** Ostatni dzwiek postaci (kroki, smiech) gasnie wewnatrz kadru; ambient zostaje; zadnej kwestii | kroki gasna w klipie (wzor: `P002 E109`, `E118`) | dokladka tylko gdy poza tolerancja | `SC L122`; wzor `P002 K08` |
| KZ-03 | **Insert rekwizytu.** Ambient przytlumiony (blisko, makro); jeden dzwiek rekwizytu albo cisza | ambient -18 dB wobec dialogu (wzor `P002 E032`) | dzwiek rekwizytu dociagniety (FX-02, FX-05) | wzor `P002 K03`; reszta [PROP] |
| KZ-04 | **Establishing.** Perspektywa dzwieku zgodna z ruchem kamery: z oddali do blizej | opis "distant -> closer -> present" w kolejnych oknach (wzor `P002 K01`) | rampa 750 ms miedzy stopniami (S1-D2) | wzor `P002 sek. 5.1`; [PROP] |
| KZ-05 | **Atmosfera i tlo.** Pelny ambient miejsca; bez zrozumialych slow; bez muzyki | `no intelligible words` w prompcie (RW-11) | kontrola KQ-02 | [PROP] |
| KZ-06 | **Przebitka (cutaway).** Robocza propozycja tego pliku: dzwiek miejsca przebitki, nie dzwiek sceny, z ktorej uciekamy; **sprzeczne z `A01 sek. 7.2` (RD-12), nierozstrzygniete, Q13** | prompt opisuje tylko miejsce przebitki | przenikanie 250 ms przy powrocie | [PROP] |
| KZ-07 | **Cisza w kadrze bez postaci** ma typ i dlugosc z sek. 10 (C1, C2, C3); przy `generate_audio: true` ciszy absolutnej z klipu sie nie zaklada, przy `false` klip jest bez dzwieku (Q17) | C1/C2: prompt `only room tone, no other sound` jako **proba**; wypelnienie dzwiekiem = powtorka albo korekta w montazu (RW-06; GD-17) | C3 tylko w montazu po cieciu w czern | GD-04, GD-17 |
| KZ-08 | **Kadry bez referencji postaci.** Kadr bez postaci powstaje z trybu tekst do wideo (T2V) albo z klatki startowej (I2V, `first_frame` z planszy lokacji); dzwiek zalezy od promptu i od `generate_audio` (GD-02); klatka startowa nie laczy sie z referencja audio (GD-18) | tryb wg `A01 sek. 7.3` (`[T2V]`, `[I2V-FF]`; mapowanie na Seedance: sek. 14.2) | bez dodatkowych dzialan w montazu | GD-02, GD-18; `A01 sek. 7.3` |
| KZ-09 | **Most dzwiekowy (L-cut, J-cut)** jest wylacznie operacja montazowa: model nie ma parametru czasu zdarzenia (GD-09), a przedluzanie klipu (GD-11) nie sluzy w tym planie do mostow | jezeli most uzywa audio klipu, klip musi miec "glowke" (J) lub "ogon" (L) bez zdarzen krytycznych, co najmniej tak dluga jak most; minimalna dlugosc klipu to 4 s (GD-13) | dzwiek mostu z montazu (beep EKG), nie z klipu | [PROP] |

**Definicje.** **J-cut** = dzwiek nastepnej sceny wchodzi przed obrazem tej sceny (audio wyprzedza obraz). **L-cut** = dzwiek poprzedniej sceny trwa po cieciu obrazu. **SOUND BRIDGE EKG** = most dzwiekowy beepu monitora: beep wchodzi przed obrazem sceny S12 (S11 -> S12, PD-18) albo cisza po jego urwaniu lacze S12 z S13 (PD-19); ogolnie SOUND BRIDGE = ten sam dzwiek lub jego brak spaja dwie sceny. Zrodlo pojec w archiwum: `U06 L141` `Rozważyć SOUND BRIDGE — beep monitora EKG wchodzi jako ostatni dźwięk sceny 11`; `ARCH-08 L75` `Monitor milknie jako sound bridge między scenami.`

### 14.2 Kadry bez postaci z dzwiekiem (KD-nn)

"Kadr" odsyla do `KB-nn` / `KP-nn` z `A01 sek. 7.3`-`7.4` (opis do promptu obrazu jest tam). Kolumna "W klipie (EN, PROPOZYCJA)" to fraza do czesci promptu opisujacej dzwiek; zakaz muzyki i napisow dochodzi osobno (RW-05). **Tryby wykonania.** Tagi `A01 sek. 7.3` (`[T2V]`, `[I2V-FF]`) powstaly pod Klinga; mapowanie na Seedance 2.5 to PROPOZYCJA do sprawdzenia w tescie zerowym: `T2V` = tryb tekst do wideo, `I2V` / `first_frame` = klatka startowa, referencje postaci = obrazy referencyjne; tryby sie wykluczaja (GD-18); klatka startowa i koncowa (`first_frame` i `last_frame`) jest dozwolona w 2.5 (`R003 sek. 4`, wiersz `Obraz do wideo — klatka startowa i koncowa`), ale tez wyklucza `reference_audio`. Kadr krotszy niz 4 s wymaga ukladu klipow wg Q16 (GD-13). Czasy ciszy: sek. 10. **Zakres:** tabela obejmuje kazdy `KB-nn` i `KP-nn` z `A01 sek. 7.3`-`7.4` (jeden wiersz KD na kazdy ID albo na pare ID, np. KD-11 = KB-18 + KP-05, KD-15 = KB-22 + KP-06); wiersze KD-22 do KD-31 obejmuja pozostale ID. Czas trwania kadrow: `A01`, tu bez zmian.

| ID | Kadr | Rola dzwiekowa | Miejsce (segment, linia, klip) | Tryb wykonania (Seedance 2.5, PROPOZYCJA) | W klipie (EN, PROPOZYCJA) | W montazu i cisza | Status |
|---|---|---|---|---|---|---|---|
| KD-01 | KB-01 establishing, widok z gory na Nowy Swiat | miejsce i czas: swiat dziala | S1, `SC L68`; `P002 K01` 0-9000 ms | T2V, bez referencji postaci; zejscie kamery z gory na poziom ulicy | jak `P002 sek. 5.1` `[Audio]` (trzy stopnie perspektywy, tramwaj, dzwonek, smiech) | dociagniecie tramwaju i dzwonka (S1-Z01, S1-Z02); brak ciszy | [SC] |
| KD-02 | KB-02 insert swetra | symbol Michala | S1, `SC L73`; `P002 K03` 15000-18000 ms | tryb referencji z obrazem swetra (`P002`), 3 s (RD-16) | jak `P002 K03`: ambient przytlumiony, bez SFX | opcjonalnie S1-D1; brak ciszy | [SC] |
| KD-03 | KB-03 pusty murek po wyjsciu | oddech, nieobecnosc; swiat trwa | S1, `SC L122`; `P002 K08` 70000-75000 ms | I2V z `first_frame` (plansza pustego murka), kamera nieruchoma | jak `P002 K08`: tramwaj 2-4,5 s, kroki 4,5-5 s | dociagniecie tramwaju (S1-Z13); brak ciszy i muzyki | [SC] |
| KD-04 | KB-05 insert teczki i drzwi szafy | symbol Piotra i Ares IV | S2, `SC L158`; S6 po CS-06 | T2V | `control room hum, soft keyboard clicks, no voices` | FX-02 zamkniecie szafy; w S6 insert drzwi szafy wchodzi po 3000 ms ciszy (CS-06) | [SC] |
| KD-05 | KB-06 detal/insert: karteczka na obiektywie kamery | plan Very, gest bez slow | S3, `SC L276` | T2V, kamera nieruchoma | `deep ventilation hum only, a faint paper rustle` | FX-05 dociagniety do klatki gestu; CS-02 3000 ms | [SC] |
| KD-06 | KB-07 pusty boks po wyjsciu Very | czyn dokonany | S3, `SC L286`-`L287` | T2V albo I2V z planszy boksu | `sealed laboratory: only deep ventilation, no other sound` | CS-04 3000 ms; cieciem na S4 (PD-04) bez wygaszenia | [SC] |
| KD-07 | KB-08 atmosfera/tlo: kolejki przed szpitalem i apteka | czas, eskalacja bez dialogu | W-7, `SC L597`-`L598` | T2V; statysci wg A01 | `calm street outside a hospital: low murmur of unintelligible voices, shuffling footsteps` | brak muzyki; kanaly TV nakladane osobno (FX-13) | [SC] |
| KD-08 | KB-09 i KB-14 atmosfera/tlo: Oslo za oknem (S8) i w deszczu (P4) | czas, oddech, ironia "nieswiadomego" miasta | S8 `SC L831`; P4 `SC L898` | T2V albo I2V z planszy okna | S8: `quiet apartment, faint distant city hum` (wariant z deszczem po RD-08); P4: `steady rain on a window glass, quiet room` | CS-20 w P4; w S8 cisza mieszkania | [SC] (deszcz S8: RD-08) |
| KD-09 | KB-16 detal/insert: telewizor z paskiem (S9) | tlo swiata po T-6 | S9, `SC L930` | T2V; pasek w montazu | `living room, a television news programme murmuring, unintelligible` | cisza miedzy Marta i Karolina (`U04 L33`); program TV bez slow | [SC] |
| KD-10 | KB-17 przebitka/atmosfera: sweter na krzesle, okno i niebo | oddech, symbol | S10, `SC L993`, `SC L1002` | I2V z planszy pokoju | `quiet bedroom, faint distant traffic, one bird outside` | CS-09, CS-10; cisza do ciecia (PD-17) | [SC] |
| KD-11 | KB-18 pusty kadr: puste stanowiska PSE (KP-05 detal/insert) | czas, nieobecnosc | S11, `SC L1009` | T2V albo I2V | `control room: the same steady hum, almost no voices` | hum glosniejszy bez glosow (`U04 L74`); na koncu beep (PD-18) | [SC] / KP-05 [PROP] |
| KD-12 | KB-19 detal/insert: monitor EKG, zblizenie | czas, puls | S12 otwarcie (`U03 L96`) | T2V, odjazd kamery | `intensive-care ward at night, faint distant ventilation, no monitor beeping` | beep EKG z montazu od pierwszej klatki (FX-25, -20 dB) | [R4] |
| KD-13 | KP-03 pusty kadr po wyjsciu o funkcji przejsciowej: pusty korytarz OIT | most do "po"; beep milknie | po S12, przed S13 (`SC L1103`->`L1107`) | T2V albo I2V; **PROPOZYCJA kadru** | `empty night corridor, faint ventilation, no monitor sound` | beep urywa sie w montazu; CS-13 2500 ms; Q6 | [PROP] |
| KD-14 | KB-21 detal/insert: mapa swiata | skala katastrofy | S14, `SC L1162` | grafika lub T2V (decyzja A01) | brak dzwieku z klipu albo cichy hum | syreny przypisane do punktow (FX-29); smyczki TM-03 od zera (Z-1) | [SC] |
| KD-15 | KB-22 atmosfera/tlo: puste ulice (rym z S1: KP-06, przebitka) | kontrast z S1: ta sama ulica bez zycia | S14, `SC L1169` | I2V z `first_frame` z planszy lokacji K01 (KP-06; plansza wymaga klatki startowej, `R003 sek. 4` wiersz 'Obraz do wideo — klatka startowa') albo T2V bez planszy; w `A01 sek. 7.3` KP-06 stoi jako `[T2V] z tą samą planszą lokacji` | `empty city street in the morning, a distant siren, no traffic, no footsteps` | syreny (FX-29); brak ruchu i krokow = odwrocenie warstw S1-W3, S1-W5 | [SC] / KP-06 [PROP] |
| KD-16 | KB-23 detal/insert: sweter na fotelu w ciemnym pokoju | symbol Michala; cisza kadru | S14, `SC L1180` | I2V z planszy swetra | `dark quiet room, nothing but a faint room tone` | cisza kadru (Z-5, BD-06) | [SC] |
| KD-17 | KB-24 establishing: gazowiec z gory | miejsce, groza | S15 ujecie 1, `SC L1234` | T2V, bez referencji postaci | `open sea at dawn: wind, water, a deep distant engine rumble, nothing else` | bez muzyki (`SC L1230`) | [SC] |
| KD-18 | KB-25 detal/insert: mostek | maszyna plynie dalej | S15 ujecie 3, `SC L1247` | T2V | `empty ship bridge: wind outside the glass, a very low hum, nothing else` | bez muzyki; lampka miga w pustke (SC) — bez dzwieku, chyba ze zaakceptowany sygnal | [SC] |
| KD-19 | KB-26 przebitka/pusty kadr: gazowiec odplywa | czas, groza | S15 ujecie 4, `SC L1256` | T2V | `gulls, water, creaking metal, nothing else` | CS-18 5000 ms, potem HARD CUT TO BLACK i CS-19 | [SC] |
| KD-20 | KP-02 przejsciowy (atmosfera): ulica o zmierzchu przed salonem Marty | zmiana tonu po T-5: ciszej niz w S1 | miedzy P4 i S9, `SC L927` (PR-15); **PROPOZYCJA kadru** | T2V | `quiet city street at dusk, faint distant traffic, no footsteps in the foreground` | tylko wariant z KP-02 (PD-15, RD-14, Q15): cisza laboratorium urywa sie twardo na kadrze ulicy, telewizor dopiero w S9; w wariancie bazowym kadru nie ma; bez muzyki | [PROP] |
| KD-21 | KP-01 establishing: zewnetrzna strona szpitala rano | miejsce, czas; kontrast z cisza BSL-4 | miedzy S3 i S4, `SC L293` (PR-04); **PROPOZYCJA kadru** | T2V | `ordinary morning outside a large hospital: distant traffic and a few far-away voices, no interior noise` | tylko wariant z KP-01 (PD-04, RD-14, Q15): po CS-04 twardy start ruchu ulicznego, wnetrze S4 z halasem dopiero po kadrze; w wariancie bazowym kadru nie ma i halas wchodzi na pierwszej klatce S4 | [PROP] |
| KD-22 | KB-04 detal/insert: telebim z mapa sieci energetycznej (zielona) | miejsce, czas (stan: zielono) | S2, `SC L131` `Na telebimie mapa sieci energetycznej` | T2V; legenda i opisy mapy w [GRAF] (`A01 GM-15`) | `control room: a steady electronic hum, soft keyboard clicks, no voices` | tlo PSE wg ML-02 (FX-03); brak muzyki i ciszy | [SC] |
| KD-23 | KB-10 detal/insert: wydruki na biurku, dlon wsuwa je pod inne papiery | symbol (kradziez badan) | S8, `SC L817`, `SC L819`, przesuniecie `SC L821` | T2V; tekst przypisu w [GRAF] | `quiet apartment at night, faint distant city hum, a faint paper rustle` | FX-17 dociagniety do ruchu dloni; cisza mieszkania (ML-08); bez muzyki | [SC] |
| KD-24 | KB-11 detal/insert: tablica z rownaniami w dwoch kolorach pisma | symbol (wspolpraca), przeszlosc | P2 otwarcie, `SC L438` | T2V; rownania jako faktura | `quiet university laboratory, faint ventilation, no voices, no music` | TM-02 wariant 2 albo cisza (`U04 L25`; RD-05, Q1); ambient ML-06 | [SC] / muzyka [R4] |
| KD-25 | KB-12 puste krzeslko dzieciece w kuchni, zabawa za kadrem | symbol (rodzina), dom | P2 kuchnia, `SC L498`; `SC L499` `słychać zabawę` | T2V albo I2V z planszy kuchni | `small kitchen, a child playing in another room, muffled and unintelligible, no music` | zabawa urywa sie na ciecie (PD-08); tlo domu ML-07, FX-14 | [SC] (fraza EN [PROP]) |
| KD-26 | KB-13 detal/insert: strona czasopisma na ekranie laptopa | przyczyna, cisza pracy | P4, `SC L876`, `SC L889` | T2V; tytul i przypis w [GRAF] | `silent night laboratory, steady rain on a window, soft keyboard typing` | tylko klawiatura (`U04 L32`, FX-19); TM-02 wariant 4 dopiero gdy Vera rozumie (PD-14) | [SC] / dzwiek [R4] |
| KD-27 | KB-15 odreczne slowo "Adam" na tablicy, kamera zostaje | symbol, domkniecie bloku | P4 koniec, `SC L919`, `SC L921` | T2V; slowo w [GRAF] (czytelnosc tekstu: BRAK DANYCH, `A01 GM-15`) | `silent night laboratory, steady rain on a window, a single marker stroke on a board` | cisza kadru przed twardym ciecem PD-15; dlugosc ciszy: BRAK DANYCH (BD-01), PROPOZYCJA C1 | [SC] / cisza [PROP] |
| KD-28 | KB-20 splecione dlonie na kocu szpitalnym | czulosc, czas (puls) | S12, `SC L1102` `Aga ściska jego rękę.` (4 s wg `U05 L90`) | detal postaci (dlonie), referencja z `A03`; bez twarzy | `intensive-care ward at night, faint distant ventilation, a soft rustle of a hospital blanket, no monitor beeping` | beep EKG z montazu (FX-25, -20 dB) nie zaglusza uscisku (FX-26, `U04 L36`) | [SC] |
| KD-29 | KP-04 pierwsze szare swiatlo w oknie korytarza, puste krzesla | czas (swit) | S13 poczatek, `SC L1107` `ŚWIT` | T2V | `quiet hospital corridor at first dawn light, faint distant ventilation, nothing else` | po milknieciu beepu (CS-13); kroki Agi dopiero dalej (FX-27) | [PROP] kadru |
| KD-30 | KP-07 pusty murek z otwarcia, bez zycia ulicy | symbol (rym z S1) | S14 wtret lub S15 przed ujeciem 1; miejsce wymaga decyzji o rytmie (BD-04) | I2V z `first_frame` (REF_MUREK_PUSTY), kamera nieruchoma (jak `P002 K08`) | `empty low stone wall in morning light, only a faint room tone of an empty street, no tram, no footsteps` | cisza typu C1/C2 (sek. 10): odwrocenie S1-W3, S1-W5; muzyka wg Q3 | [PROP] kadru |
| KD-31 | KP-08 zegar scienny lub monitorowy ze swiatem poranka | czas | S13 po `SC L1119` `O czwartej czternaście.` (nie przed) | T2V; godzina w [GRAF] | `quiet hospital corridor at dawn, faint distant ventilation, nothing else` | cisza kadru, C1; bez tykania (nie ma w SC) | [PROP] kadru |

### 14.3 Przejscia z dzwiekiem (PD-nn = `PR-nn` z `A01 sek. 7.5`)

Numer `PD-nn` jest numerem `PR-nn` tej samej pary (`PD-24` nie ma odpowiednika w `A01`: to przejscie wewnatrz bloku P3). Typ przejscia i napisy: `A01`; tu tylko dzwiek na cieciu. Czasy w ms to **PROPOZYCJA REZYSERSKA**; **brak wartosci w zrodlach** dla dlugosci przenikania DISSOLVE (BD-12). "Twardy" = bez nakladania (0 ms), poprzedni dzwiek urywa sie na ostatniej klatce, nastepny zaczyna sie na pierwszej. Wszystkie ciecia, mosty i cisze sa wykonywane w montazu (M); klipy dostarczaja tylko materialu.

| ID | Para | Typ | Dzwiek na cieciu (PROPOZYCJA) | Uzasadnienie (zrodlo) |
|---|---|---|---|---|
| PD-01 | S1 -> S2 | CUT TO | crossfade 250 ms: ambient ulicy (-16 dB) -> hum sali PSE; bez ogona | `U06 L20` `Ten sam ranek, inne życie.`; `U04 L19` |
| PD-02 | S2 -> P1 | CUT z napisem (alt. DISSOLVE) | hum PSE urywa sie; 500 ms room tone korytarza; TM-02 wariant 1 wchodzi na kadrze korytarza (jezeli Q1 dopuszcza) | `ARCH-01 L28` `Widz ma poczuć skok.`; `U04 L21` |
| PD-03 | P1 -> S3 | SMASH CUT | twardy: muzyka P1 urwana (0 ms), wentylacja BSL-4 od pierwszej klatki, bez ciszy wstawionej | `SC L261`-`L263`; typ SMASH CUT dla pary P1 -> S3: **BRAK DANYCH w `U06`** (`A01 PR-03`); `U06 L25`-`L26` `SMASH CUT` / `Bez przejścia, bez muzyki` opisuje pare S2 -> S3 (kolejnosc nieaktualna, `AN3 R-01`..`R-04`), uzyte tu tylko jako analogia [PROP] |
| PD-04 | S3 -> S4 | CUT TO | **wariant bazowy (bez KP-01):** wentylacja trwa do ostatniej klatki (CS-04), twardy start halasu szpitala (kroki, kola wozka, monitor) na pierwszej klatce S4. **Wariant z kadrem KP-01 (KD-21, PROPOZYCJA, RD-14):** wentylacja urywa sie na ostatniej klatce CS-04, kadr KP-01 startuje twardo ruchem ulicznym (bez halasu wnetrza), halas szpitala wchodzi dopiero na pierwszej klatce S4 po kadrze; kontrast cisza -> ruch zostaje, ale dochodzi stopien posredni. Obowiazujacy wariant: Q15 | `U04 L22`; kontrast cisza -> ruch; `A01 PR-04` |
| PD-05 | S4 -> W-10 | CUT TO | szpital urywa sie; jingle diegetyczny od pierwszej klatki (jezeli Q1) | `U04 L23`; RD-02 |
| PD-06 | W-10 -> S5 | CUT TO | jingle schodzi 250 ms; hum PSE i radio terenowe | `U04 L19` |
| PD-07 | S5 -> P2 | DISSOLVE | CS-05 (3000 ms, 72 klatki) potem crossfade rowny dlugosci przenikania (propozycja 1500 ms, 36 klatek); TM-02 wariant 2 wchodzi pod koniec crossfade | `U04 L24`; `U06 L62` `Marta myśli o bliskiej osobie` |
| PD-08 | P2 -> S6 | CUT TO | zabawa dziecka z kuchni urywa sie; telefon wewnetrzny i hum PSE od pierwszej klatki | `U06 L70`; `SC L499` |
| PD-09 | S6 -> W-7 | CUT TO | po CS-06 (3000 ms) twardy start nakladajacych sie kanalow TV (chaos) | `U06 L77`; `U04 L27` |
| PD-10 | W-7 -> P3 | DISSOLVE | chaos kanalow gasnie w crossfadzie 1500 ms do echa korytarza; TM-02 wariant 3 pod koniec | `U06 L84` (emocjonalne lustro); `U04 L28` |
| PD-11 | P3 -> S7 | CUT TO | muzyka juz wygaszona w chwili odkrycia (`U04 L28`); odglosy pakowania urywaja sie; glosy wideokonferencji od pierwszej klatki | `U04 L28`-`L29`; `U06 L92` |
| PD-12 | S7 -> S8 | CUT TO | metaliczny ton lacza gasnie 250 ms po rozlaczeniu (FX-16); cisza mieszkania Oslo | `U06 L99`; `U04 L30` |
| PD-13 | S8 -> W-5 | CUT TO | cisza mieszkania -> studio bez jingle; twardy; sama zmiana room tone | `U04 L31` |
| PD-14 | W-5 -> P4 | DISSOLVE | po CS-14 crossfade 1500 ms; TM-02 wariant 4 wchodzi dopiero gdy Vera rozumie, co czyta (nie na przenikaniu) | `U06 L112` `słyszymy skutek → widzimy przyczynę`; `U04 L32` |
| PD-15 | P4 -> S9 | CUT TO (najtwardsze) | **wariant bazowy (bez KP-02), zgodny z `U06 L120`:** twardy 0 ms: klawiatura i cisza lab urywaja sie, telewizor od pierwszej klatki S9; bez ogona. **Wariant z kadrem KP-02 (KD-20, PROPOZYCJA, RD-14):** cisza lab urywa sie twardo na kadrze ulicy o zmierzchu; telewizor wchodzi dopiero w S9, wiec ciecie P4 -> S9 nie jest juz bezposrednie i traci cechy "najtwardszego" z `U06 L120`. Obowiazujacy wariant: Q15 | `U06 L120` `Najtwardsze cięcie w odcinku.`; `A01 PR-15`, `A01 L686` |
| PD-16 | S9 -> S10 | CUT TO | telewizor urywa sie; od pierwszej klatki room tone pokoju z odleglym ruchem i ptakiem | `U04 L34` |
| PD-17 | S10 -> S11 | CUT TO | CS-10 (4000 ms) -> hum PSE glosniejszy od pierwszej klatki; kontrast cisza -> hum | `U04 L74`; `U06 L134` |
| PD-18 | S11 -> S12 | CUT TO + SOUND BRIDGE (J-cut) | beep EKG wchodzi w ostatnich 2500 ms (60 klatek) sceny S11: cztery uderzenia co 833 ms (20 klatek) na -2500, -1667, -833 i 0 ms wzgledem ciecia, poziom od -32 do -20 dB; hum PSE schodzi rownolegle (Q5, Q12) | `U06 L141` `Rozważyć SOUND BRIDGE` |
| PD-19 | S12 -> S13 | CUT TO + SOUND BRIDGE (monitor milknie) | ostatnie uderzenie urywa sie bez ciaglego tonu; CS-13 2500 ms room tone korytarza; moment: Q6 | `U06 L147`; `ARCH-08 L75`; `U04 L66` |
| PD-20 | S13 -> W-1 | CUT TO | kroki Agi urywaja sie; ambient studia od pierwszej klatki | `U04 L37`-`L38` |
| PD-21 | W-1 -> S14 | CUT TO | CS-15 (3000 ms) -> twardy start: smyczki TM-03 "od zera" i pierwszy sygnal syreny na pierwszym kadrze mapy | `U06 L161` `Bez efektów. Twarde.`; `U04 L39` |
| PD-22 | S14 -> S15 | HARD CUT TO BLACK -> ciecie na ujecie 1 | czern z C3 (czas: BD-04; `AN3` Q13), muzyka S14 juz wygasla; S15 startuje wiatrem i morzem | `SC L1224`, `SC L1230`; typ i czas czerni: `AN3 R-27` |
| PD-23 | S15 -> koniec | HARD CUT TO BLACK | po CS-18 (5000 ms) twardy czarny ekran, CS-19 >= 3000 ms ciszy przed napisami | `U06 L168`-`L169` |
| PD-24 | P3 (wewnetrzne): korytarz -> mieszkanie | CUT (wewnatrz bloku) | muzyka wygasa w chwili odkrycia; cisza po cieciu do mieszkania (czas: UJECIA-010) | `SC L634`; `U04 L28` |

---

## 15. Rozbieznosci zrodel (RD-nn; bez rozstrzygania)

Kazda pozycja ma dwa cytaty z lokalizacja. Obowiazuje scenariusz (rzad 1), potem decyzje wlasciciela (rzad 2); gdzie scenariusz milczy lub dokumenty rzedu 4 sie roznia, pozycja zostaje otwarta i trafia do pytania ABC.

| ID | Temat | Wersja A | Wersja B | Wplyw na biblie dzwieku | Status |
|---|---|---|---|---|---|
| RD-01 | Muzyka w S1: zakaz w klipie a opis w scenariuszu | `UAF L50` `birds). NO music, NO score.` | `SC L65` `Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.`; `U04 L18` `✓ Pełna — ciepła, ambientowa, miejska` | pogodzone tylko jako dwie warstwy (sek. 4, 8) — regula robocza | otwarta, Q1 |
| RD-02 | Muzyka diegetyczna (kawiarnia, jingle) a zakaz muzyki | `UAF L50` `NO music, NO score.` | `U04 L18` `Może być diegetic (muzyka z pobliskiej kawiarni).`; `U04 L23` `Jingle newsowy. Normalny.`; `BW10 L14` `cicha muzyczka wejściowa serwisu`; `F1 L199` `distant cafe music barely audible` | jingle i kawiarnia tylko z montazu (FX-09, S1-W10 wariant C) | otwarta, Q1 |
| RD-03 | Muzyka w S12 | `ARCH-01 L14` `Montaż paralelny — ale bez muzyki która łączy.`; `BS12 L17` `Brak muzyki.` | `U04 L36` `✓ Bardzo cicha — smyczki na tle`; `ARCH-08 L73` `Beep monitora musi być zsynchronizowany z muzyką` | do decyzji czy S12 ma smyczki; beep w montazu w kazdym wariancie | otwarta, Q2 |
| RD-04 | Koniec muzyki w S14 | `U03 L113` `Muzyka wygasa po pierwszym. Dwa ostatnie w ciszy.` | `U04 L54` `przez może 4–5 sekund zanim czarny ekran`; `BZD L136` `Muzyka: ostatni smyczek — urywa się.` | trzy rozne zakonczenia warstwy muzycznej; TM-04 nieopisany (BD-08) | otwarta, Q3 |
| RD-05 | Muzyka w blokach przeszlosci | `BP1 L16` `Brak muzyki.`; `BP3 L19` `Brak muzyki.` | `U04 L21` `Delikatna — temat przeszłości`; `U04 L25` `Delikatna — ten sam temat przeszłości` | beaty opisuja klip, `U04` caly film — spojne tylko przy dwoch warstwach (TM-02 w montazu) | otwarta, Q1 |
| RD-06 | Zero Day: cisza z sygnalami czy muzyka | `U04 L8` `Zero Day to cisza z sygnałami alarmowymi.` | `SC L1160` `Muzyka: narasta od zera. Smyczki, cisza, smyczki.`; `U04 L39` `Narasta od zera → wygasa` | SC ma dwa wejscia przedzielone cisza, `U04 L39` jedno narastanie; polozenie ciszy: BD-04 | otwarta (SC rzad 1 mowi o smyczkach), Q3 |
| RD-07 | Czern i cisza na koncu | `U06 L168` `Nie fade out. Nie dissolve. Natychmiastowe cięcie w czerń.`; `U06 L169` `Cisza po cięciu: minimum 3 sekundy przed napisami.` | `ARS L1499` `**Typ:** Fade do czerni`; `SC L1211` `Czarny ekran.`; `SC L1226` `SCENA 15 -- STATEK WIDMO  [CZAS: ok. 1,5 min]` | typ i czas czerni (CS-17, CS-19), S15 po S14 | otwarta (decyzja produktowa, `AN3` Q13) |
| RD-08 | Deszcz w Oslo w S8 | `U04 L80` `Za oknem Very: deszcz, odległy tramwaj.` | `SC L831` `Podchodzi do okna. Oslo w nocy -- spokojne, nieświadome.`; `BS8 L16` `Cisza mieszkania. Odległy szum miasta Oslo.`; deszcz w SC dopiero w P4: `SC L905` `Stoi przy oknie. Deszcz pada.` | ML-08, KD-08; opis obrazu `KB-09` w `A01` zawiera `rain` | otwarta; obowiazuje SC (brak deszczu w S8) do czasu decyzji |
| RD-09 | Zdanie, po ktorym jest cisza we wstawce T-5 | `U04 L68` `"Nie odnotowano żadnego przypadku przeżycia." Studio. Cisza po tym zdaniu` | `SC L848` `Pracujemy.`; `SC L850` `Cisza w studiu po tym zdaniu.`; zdanie z `U04` stoi w S14: `SC L1196` | CS-14 przypieta do zdania z SC | obowiazuje SC (`AN3 R-55`) |
| RD-10 | Czasy dzwiekow w S1: Veo a `P002` | `F1 L197` `exits at ~4 s`; `F1 L198` `a faint bicycle bell at ~6 s` | `P002 L208` `tramwaj: przejazd, toczenie kol, lekki pisk na szynach` (1000-5000 ms); `P002 L216` `dzwonek rowerowy` (6250-6750 ms) | obowiazuje `P002` (S1-D4); czasy zdarzen w ms nie zaleza od narzedzia | zamknieta |
| RD-11 | Radio w PSE | `U04 L10` `statyczny sygnał radia w PSE` | `SC L376` `MARCIN (przez radio)` — radio tylko w S5; `U04 L74` `Stały hum serwerów i klimatyzacji. Klawisze.` | radio tylko FX-10 w S5; w S2, S6, S11 tlo PSE bez radia | otwarta (drobna) |
| RD-12 | Dzwiek przebitki (cutaway): miejsce przebitki czy dzwiek sceny | `A01 L642` (sek. 7.2, wiersz przebitka, kolumna Dzwiek) `dźwięk sceny trwa (L/J cut w [MONTAŻ])` | KZ-06 tego pliku (sek. 14.1): `Dzwiek miejsca przebitki, nie dzwiek sceny, z ktorej uciekamy` | KZ-06, KD-10, KD-15, KD-19; w klipie ten sam prompt miejsca (KZ-01), roznica dotyczy tylko montazu (mostu L/J) | otwarta, Q13; pozycja nierozstrzygnieta, KZ-06 pozostaje propozycja robocza |
| RD-13 | Metraz Sceny 1 (podstawa osi sek. 13) | `SC L62` `SCENA 1  [CZAS: ok. 3,5 min]`; `ARS L110` `**CZAS SCENY 1: 84s = 1 min 24s**` | `P002 L162` `Brakujace ok. 135 s to wylacznie montaz miejski, ktorego SCEN nie rozpisuje — **do decyzji P-1**` (plan `P002` = 75 s); wariant 210 s: `P002 sek. 7 poz. 12` | cala sek. 13 (okna, A(t), szwy, S1-D4) jest planem dla P-1 = A; przy P-1 = B lub C wymaga przeliczenia | otwarta, Q14 (decyzja P-1 nalezy do wlasciciela) |
| RD-14 | Wariant przejscia z kadrem przejsciowym a "najtwardsze ciecie" (P4 -> S9; S3 -> S4) | `U06 L120` `Najtwardsze cięcie w odcinku. Dwa światy które nie wiedzą o sobie nawzajem.` (P4 -> S9, `CUT TO`); `A01 PR-04` `CUT TO z kontrastem dźwięku` (S3 -> S4; `U06` tej pary nie ma) | `A01 L685`-`L686` KP-01 (`przed S4`) i KP-02 (`przed S9`) jako kadry [PROP], wstawiane miedzy sceny | PD-04 i PD-15 maja po dwa warianty (z kadrem KP i bez); wariant bazowy (bez KP) jest zgodny z `U06 L120`; wariant z KP zmienia ciecie | otwarta, Q15 |
| RD-15 | Narzedzie docelowe: Kling 4.0 a Seedance 2.5 | `A01 L197` `Narzędzie: Kling 4.0; bez rankingu i bez wyboru za właściciela` (ZS-16); `DECYZJE L43` `Nie dla Seedance, tylko dla Kling mowilem.` (ECHO-037) | `DECYZJE L54` `Pliki scen powstaja pod Seedance 2.5` oraz `dokumenty pakietu pisane pod Klinga do dostosowania` (ECHO-048, 16A) | sek. 5 i sposob wykonania w sek. 4, 13, 14 sa pisane pod Seedance 2.5; z `A01` i `P002` przejeto tylko tresc niezalezna od narzedzia (ID, zdarzenia, czasy w ms) | w tresci tego pliku obowiazuje ECHO-048 (decyzja pozniejsza, rzad 2); rozbieznosc zapisana, nie wymaga pytania |
| RD-16 | Uklad klipow Sceny 1: minimum klipu | `P002 L164` `Kling 4.0: minimum 3 s (R003 sek. 4)` (K03 = 3 s, 15000-18000 ms) | `R003 sek. 4` wiersz Dlugosc: `2.5: 4-30 s` | klip K03 (insert swetra) jest krotszy niz minimum Seedance 2.5; granice klipow i szwy w 13.5 zaleza od ukladu (S1-D6, GD-13) | otwarta, Q16 |
| RD-17 | Liczba jezykow Seedance 2.5 (GD-10) | `R002 pole 3`: `11: chinski, angielski, hiszpanski, indonezyjski, malajski, tajski, arabski, portugalski, wietnamski, japonski, koreanski` (jezyki mowy) | `R003 sek. 4` wiersz Inne: `jezyki promptu (2.5: EN + 9 innych, bez polskiego)` (jezyki promptu; liczby 11 ten wiersz nie podaje) | wartosci 11 i 10 moga byc zgodne (inny zakres pojec; R003 nie wylicza jezykow i moze nie liczyc chinskiego) — wniosek tego pliku, NIEPOTWIERDZONE, badania tego nie rozstrzygaja; `R002 Uzasadnienie pola 3` cytuje tez `more than 10 languages`; w kazdej wersji polski nie wystepuje (BD-18), wiec decyzje dzwiekowe sie nie zmieniaja; GD-10 podaje liczbe z `R002` | otwarta (niejednoznacznosc), bez pytania ABC |

---

## 16. Brak danych (BD-nn)

| ID | Czego brakuje | Gdzie szukano | Jak sprawdzic |
|---|---|---|---|
| BD-01 | dlugosci ciszy w ms (poza "3 sekundy" w S5 i S6 oraz "minimum 3 sekundy" po czerni) | `SC` L1-L1263 (slowo "cisz"), `U04`, `U06`, beaty | decyzja Q4; dlugosci zatwierdzic po podziale na ujecia |
| BD-02 | rzeczywista liczba klatek na sekunde i parametry audio pliku wyniku Seedance 2.5 (deklaracja 24 fps: `R001`, ECHO-048) | `R001` sekcja `Rachunek kosztu krok po kroku`; `R003 sek. 4` | `ffprobe` na pierwszym klipie (`P002 sek. 6` krok 2) |
| BD-03 | docelowy loudness (LUFS) i true peak eksportu | `AN3 L-09` pkt 6; `autobot/WYBORY_TRWALE.md` | `D03_muzyka_grade_eksport.md` po wyborze kanalu; Q11 |
| BD-04 | os czasu S14 w ms, polozenie ciszy w "smyczki, cisza, smyczki", metraz S14 | `SC L1157` (`ok. 4 min`), `AN3 R-25` (3-4 s, 5 s, ~7 s na ujecie), `U04 L39` | `ZERO-UJECIA-021`; Q12 w `AN3` |
| BD-05 | rytm i liczba sygnalow syren przy punktach mapy | `SC L1163`, `SC L1164`, `SC L1202` | po podziale S14 na ujecia |
| BD-06 | ktore z dwoch pojawien Karoliny (`SC L1178`, `SC L1207`) i Very (`SC L1183`, `SC L1221`) dotyczy "cisza" z `U04 L39` | `U04 L39` | decyzja Q3; podzial S14 |
| BD-07 | tempo beepu EKG | `SC L1076`, `BS12 L17` (`Stały, miarowy bit`), `ARCH-08` sek. 4 | PROPOZYCJA: Q12 |
| BD-08 | opis motywu glownego serialu | `U04 L54`, `A01`, `ARCH-01`, `BZD`, `AHO`, `docs/przeglad-2026-11-27/` | Q3, Q8 |
| BD-09 | limit dlugosci pola promptu Seedance 2.5 (frazy audio wydluzaja prompt) i uklad znacznikow dzwieku w prompcie (GD-03, GD-19) | `R002`, `R003 sek. 4` (wszystkie wiersze) | sprawdzic przy pierwszym tescie |
| BD-10 | lokalizacja glosow w stereo wzgledem strony kadru; parametry poziomu, panoramy i korekcji | `R003 sek. 4` (wszystkie wiersze) | odsluch klipow (KQ-08) |
| BD-11 | czy model utrzyma ciche okna bez wypelniania i unika zrozumialych slow w tle (GD-17); czy zmiksowana sciezka klipu nadaje sie do selektywnej obrobki (osobny eksport: NIE, GD-06) | `R002 pole 7`, `R005 sek. 5.2` | test zerowy (sek. 19 poz. 1) |
| BD-12 | dlugosc przenikania DISSOLVE | `AN3 L-08`; `U06` | `D01_plan_montazu.md` |
| BD-13 | czy ekran ESA (`SC L1188`) ma dzwiek; tresc programu TV w S9 (`SC L932`); tresc poczty glosowej (`SC L856`) | `SC` | decyzja wlasciciela przy podziale na ujecia (nie dopisujemy tresci) |
| BD-14 | kompozytor, licencje, cue sheet i kanal wydania | zrodla tego tematu | `C04_prawa_i_licencje.md`, `D03_muzyka_grade_eksport.md` |
| BD-15 | tolerancja roznicy glosnosci dialogu miedzy klipami w dB (PM-09 podaje 3 dB jako PROPOZYCJE) | `P002` sek. 6 i P-10 (tolerancje dotycza klatek i ms) | pomiar na pierwszym miksie probnym; decyzja wlasciciela |
| BD-16 | czy klip z `generate_audio: false` zachowuje plan ruchu i ust postaci zgodny z promptem (GD-02, Q17) | `R002 pole 1-2`, `R005 sek. 5.2` | test zerowy: ten sam prompt z `true` i `false` |
| BD-17 | jakosc i koszt ciaglosci ambientu przy przedluzaniu klipu (GD-11) | `R003 sek. 4`, `R002 pole 8`, `R001` sekcja `Audio, warianty i inne roznice cen` | test zerowy; decyzja Q16 |
| BD-18 | polska mowa w Seedance 2.5 (oficjalnie i w praktyce) (GD-10) | `R002 pole 3`, `R005 sek. 5.2` | test probny poza zakresem tego pliku; Q7 |

---

## 17. Pytania ABC do wlasciciela

Zasada: wpis w `autobot/DECYZJE.md` powstaje tylko po jednoznacznej odpowiedzi wlasciciela. Pytania nie rozstrzygaja niczego i nie wybieraja narzedzia (ECHO-027); warianty sa opisane neutralnie. Numeracja: `ZERO-PAKIET-007-Qn`.

**ZERO-PAKIET-007-Q1 — Regula audio: klip a montaz (RD-01, RD-02, RD-05; to samo pytanie co `ZERO-PAKIET-001-Q2`).**
A) Dwie warstwy: klip = dialog + ambient + efekty, bez muzyki (takze bez diegetycznej); muzyka tylko w montazu wg sek. 8. *Skutek:* muzyka i jingle poza modelem; potrzebne zrodlo i licencja (Q8).
B) Jak A, ale muzyka diegetyczna (kawiarnia S1, jingle W-10) dopuszczona w klipie. *Skutek:* trudniejsza kontrola; czy model stosuje sie do zakazu poza tymi miejscami: dostawca opisuje przypadki niepelnego dzialania zakazu (GD-05).
C) Muzyka z modelu tam, gdzie scenariusz ja opisuje (S1, S14), zakaz gdzie indziej. *Skutek:* muzyka trafia do sciezki klipu; oddzielenie od dialogu i efektow: brak eksportu osobnej sciezki (GD-06); sama muzyke mozna ograniczyc tylko promptem (GD-04).

**ZERO-PAKIET-007-Q2 — Muzyka w S12 (RD-03).**
A) Smyczki bardzo ciche pod beepem (`U04 L36`); beep zostaje metrum. *Skutek:* potrzebna faktura TM-03 bez pulsu (MU-05).
B) Brak muzyki, sam beep (`ARCH-01 L14`, `BS12 L17`). *Skutek:* S12 bez warstwy muzycznej; smyczki zaczynaja sie dopiero w S14.
C) Inny wariant wskazany przez wlasciciela.

**ZERO-PAKIET-007-Q3 — Koniec muzyki w Zero Day (RD-04, RD-06; `AN3` Q12).**
A) Motyw glowny 4-5 s przed czarnym ekranem (`U04 L54`). *Skutek:* trzeba zamowic TM-04 (BD-08); Vera z dlonmi nie jest w ciszy.
B) Ostatni smyczek urywa sie (`BZD L136`). *Skutek:* wystarczy TM-03; brak motywu glownego w E01.
C) Muzyka wygasa po pierwszym z trzech ostatnich kadrow, dwa ostatnie w ciszy (`U03 L113`). *Skutek:* cisza w kadrach Karoliny i Very (Z-5); TM-04 poza E01.

**ZERO-PAKIET-007-Q4 — Co znaczy "cisza" (sek. 3, sek. 10).**
A) Zawsze C1: ambient zostaje bez zmiany, znika tylko mowa i muzyka. *Skutek:* najbezpieczniej dla szwow; cisze mniej wyczuwalne.
B) C2 w miejscach z sek. 10: ambient obnizony do room tone (propozycja tego pliku). *Skutek:* klip dostaje prompt room tone jako probe (utrzymanie okna przez model: BRAK DANYCH, GD-17); przy wypelnieniu okna korekta w montazu (powtorka klipu albo obnizenie poziomu okna i bed room tone, RW-06); cyfrowej ciszy w klipie z `generate_audio: true` nie zaklada sie (GD-04).
C) C3 (cyfrowa cisza) takze wewnatrz scen, np. w S10 i S12. *Skutek:* wyrazna, ale szwy i brak room tone sa slyszalne; przy `generate_audio: true` audio klipu niesie dzwiek (GD-04), wiec cyfrowa cisza powstaje w montazu albo w klipie z `false` (Q17).

**ZERO-PAKIET-007-Q5 — Most dzwiekowy beepu EKG S11 -> S12 (`U06 L141` "Rozważyć").**
A) Tak, J-cut 2500 ms, cztery uderzenia (PD-18). B) Tak, krotszy, 1000 ms. C) Nie: czyste ciecie, beep od pierwszej klatki S12. *Skutek:* A i B wymagaja beepu z montazu (RW-08); C jest najprostsze.

**ZERO-PAKIET-007-Q6 — Moment milkniecia monitora S12 -> S13 (PD-19; ZS-10).**
A) Ostatnie uderzenie urywa sie na cieciu; korytarz zaczyna sie od room tone. B) Cisza wchodzi 1500 ms przed cieciem (beep urywa sie jeszcze w obrazie S12). C) L-cut: ostatnie uderzenie slychac 1000 ms nad obrazem korytarza, potem cisza (sound bridge w doslownym sensie `ARCH-08 L75`). *Skutek:* B najsilniej sugeruje smierc dzwiekiem przed cieciem; C przenosi dzwiek do S13.

**ZERO-PAKIET-007-Q7 — Polski glos a audio klipu (GD-06, GD-10; `P002` P-2).**
A) Audio klipu zostaje (angielska mowa) + napisy polskie; warstwy montazowe sa dodatkiem. B) Polski glos zastepuje angielski; audio klipu wymienione w calosci, warstwy S1-W1..W7 sklada montaz. C) Najpierw test polskiej mowy w Seedance 2.5 (oficjalnie BRAK DANYCH, `R002 pole 3`; niezaleznych testow nie znaleziono, BD-18) i test rozdzielenia sciezek; decyzja po tescie. *Skutek:* B wymaga kompletnego tla z montazu; zadne zrodlo nie potwierdza osobnego eksportu dialogu (GD-06); trzecia droga (klip bez audio) to Q17.

**ZERO-PAKIET-007-Q8 — Zrodlo muzyki dla TM-01..TM-04.**
A) Licencja biblioteczna wg briefu z sek. 9. B) Zamowienie u kompozytora wg briefu. C) Inne zrodlo wskazane przez wlasciciela (osobny krok poza wideo). *Skutek:* prawa, koszt i cue sheet: `C04_prawa_i_licencje.md`, `C03_budzet_i_koszty.md`; plik nie wybiera zrodla ani narzedzia (ECHO-027).

**ZERO-PAKIET-007-Q9 — Dokladanie efektow w Scenie 1 (`P002 sek. 7` poz. 6; S1-D1).**
A) Dokladac z biblioteki tylko zdarzenia poza tolerancja; bez dodatku S1-D1. B) Zawsze dokladac zdarzenia krytyczne (T z 13.3), model jako referencja; przyjac S1-D1. C) Nie dokladac, tylko dzwiek modelu. *Skutek:* B daje trafienie w ms kosztem biblioteki efektow; C ryzykuje rozjazd (GD-09).

**ZERO-PAKIET-007-Q10 — Podklad montazowy S1-W9 pod cala Scena 1.**
A) Tak, ciagly pod K01-K08 na poziomie A(t) -10 dB. B) Tylko na szwach (okna 250 ms). C) Nie. *Skutek:* A wyrownuje szwy, ale grozi podwojnym ambientem; C zostawia szwy slyszalne (GD-11).

**ZERO-PAKIET-007-Q11 — Loudness docelowy (BD-03, PM-11).**
A) Ustalic w `D03_muzyka_grade_eksport.md` po wyborze kanalu wydania. B) Ustalic teraz wartosc podana przez wlasciciela i stosowac w miksach probnych. C) Bez normalizacji do czasu probnego montazu; wartosc po odsluchu.

**ZERO-PAKIET-007-Q12 — Tempo beepu EKG w S12 (BD-07, FX-25).**
A) 72 uderzenia na minute (833 ms = 20 klatek; PD-18 ma cztery uderzenia w moscie). B) 60 na minute (1000 ms = 24 klatki; w moscie 2500 ms trzy uderzenia: -2000, -1000, 0 ms). C) Inne tempo podane przez wlasciciela. *Skutek:* zmienia liczbe uderzen w moscie i rytm kontroli KQ-03.

**ZERO-PAKIET-007-Q13 — Dzwiek przebitki (RD-12, KZ-06).**
A) Dzwiek sceny trwa pod przebitka (L/J cut w montazu; `A01 L642`). *Skutek:* przebitka ma obraz miejsca, a dzwiek poprzedniej sceny; potrzebny ogon klipu bez zdarzen krytycznych (KZ-09). B) Dzwiek miejsca przebitki (propozycja KZ-06). *Skutek:* ambient miejsca z klipu; przenikanie 250 ms przy powrocie. C) Rozstrzygac per przebitka przy podziale na ujecia. *Skutek:* reguly nie ma do czasu `UJECIA`; wplyw na KD-10, KD-15, KD-19.

**ZERO-PAKIET-007-Q14 — Metraz Sceny 1 a plan dzwieku (RD-13; `P002` P-1).**
A) 75 s (plan `P002`, bez dodatkowego montazu miejskiego). *Skutek dla dzwieku:* sek. 13 obowiazuje bez zmian. B) ok. 210 s (zgodnie z `SC L62`, ok. 135 s dodatkowych klipow miejskich, `P002 sek. 7 poz. 12`). *Skutek:* okna S1-W1..W10, A(t), szwy i S1-W9 trzeba przeliczyc, a dodatkowe klipy dostaja tlo wg KZ-01, KZ-04. C) 84 s wg `ARS L110`. *Skutek:* okna i szwy do przeliczenia po zmianie czasu ujec wg `P002` P-1 C (dluzsze ujecia `U2` i `U6` wg `ARS`, bez nowych kwestii). Pytanie dubluje decyzje P-1 z `P002`; ten plik jej nie rozstrzyga.

**ZERO-PAKIET-007-Q15 — Kadry przejsciowe KP-01 i KP-02 a dzwiek ciec S3 -> S4 i P4 -> S9 (RD-14; PD-04, PD-15, KD-20, KD-21).**
A) Bez kadrow KP-01 i KP-02: ciecia bezposrednie wg `U06 L120` i wariantow bazowych PD-04, PD-15. *Skutek:* najtwardsze ciecie P4 -> S9 zostaje; brak dodatkowych klipow. B) Z kadrami KP-01 i KP-02 (propozycje `A01`). *Skutek:* dodatkowe klipy ok. 3 s; wariant PD-04 i PD-15 z kadrem; ciecie P4 -> S9 przestaje byc bezposrednie. C) KP-01 tak, KP-02 nie, albo odwrotnie. *Skutek:* odpowiedni wariant tylko dla jednej pary.

**ZERO-PAKIET-007-Q16 — Uklad klipow Sceny 1 dla Seedance 2.5 (RD-16, GD-13, GD-18, GD-11; `P002` os czasu).**
A) Zlaczyc K02 i K03 w jeden klip 9000-18000 ms. *Skutek:* znika szew 15000 ms (13.5); okno ambientu `E032` (-18 dB, bez SFX) zostaje wewnatrz klipu i wchodzi do promptu jako okno czasowe.
B) Zlaczyc K03 i K04 w jeden klip 15000-38000 ms. *Skutek:* znika szew 18000 ms; klip z insertem i dialogiem L01-L04 w jednym przebiegu; ciaglosc ambientu bez szwu, ale precyzja okien ms tylko jako plan (GD-09).
C) Inny uklad wskazany przez wlasciciela, np. K03 wydluzony do 4000 ms kosztem sasiedniego klipu (zmiana osi `P002`, poza tym plikiem) albo przedluzanie klipu (GD-11; koszt i jakosc: BD-17). *Skutek:* szwy w 13.5 do przeliczenia. Pytanie dubluje decyzje o osi w `P002`; ten plik jej nie rozstrzyga.

**ZERO-PAKIET-007-Q17 — Tryb audio klipu: `generate_audio` (GD-02, GD-04, GD-05; ECHO-008).**
A) `true` dla wszystkich klipow; cisze C1 i C2 jako prompt room tone (proba). *Skutek:* jedna sciezka robocza z modelu (dialog, ambient, efekty); ryzyko muzyki mimo zakazu i zrozumialych slow w tle (GD-05, GD-17); kontrole KQ-01, KQ-02, KQ-05.
B) `true` dla klipow z dialogiem lub zdarzeniami krytycznymi, `false` dla kadrow bez postaci i okien ciszy; dzwiek tych klipow w calosci z montazu (RW-02, RW-10). *Skutek:* cyfrowa cisza i brak ryzyka muzyki w tych klipach; ciaglosc ambientu miedzy klipami z `true` i `false` zalezy od montazu; zachowanie obrazu bez audio: BD-16.
C) `false` dla wszystkich klipow; caly dzwiek (takze polski glos) poza modelem. *Skutek:* pelna kontrola poziomow i muzyki; brak dzwieku modelu jako odniesienia czasu zdarzen; czy model animuje usta bez audio: BD-16; wymaga kompletnych warstw RW-02, RW-03, RW-11 z montazu.

---

## 18. Powiazania z innymi plikami pakietu

Tylko sciezki i zwiazek tresci; ten plik nie opisuje stanu innych plikow. Odnosniki do ID wewnatrz plikow, ktore nie sa zrodlem tego dokumentu (sek. 2), sa celowo pominiete.

| Plik (sciezka) | Zwiazek |
|---|---|
| `docs/produkcja/pakiet/A01_biblia_serialu.md` | zrodlo ID `ZS-01`, `ZS-02`, `ZS-10`, `GM-nn`, `KB-nn`, `KP-nn`, `PR-nn`, `RK-16`, `RK-17`; pytanie `ZERO-PAKIET-001-Q2` = Q1 tego pliku |
| `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` | tu trafiaja odpowiedzi wlasciciela na pytania Q tego pliku (sek. 17) jako wpisy decyzji |
| `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` | typy przejsc i palety: pary PD-nn musza byc spojne z typami przejsc obrazu |
| `docs/produkcja/pakiet/A03_biblia_postaci.md`, `A04_arkusze_glosow.md` (w tym samym katalogu) | glosy postaci i referencje barwy glosu (GD-07); kwestie z urzadzen (RW-04) |
| `docs/produkcja/pakiet/A05_biblia_lokacji.md` | karty lokacji: tabela 6.1 (ML-nn) ma byc z nimi spojna |
| `docs/produkcja/pakiet/A06_biblia_rekwizytow_i_ciaglosci.md` | rekwizyty dzwiekowe (telefon, szafa, karteczka, monitor); teksty ekranowe |
| `docs/produkcja/pakiet/A08_przewodnik_promptow_kling.md` | frazy dzwiekowe do promptow (6.1, 14.2), zakaz muzyki i napisow w kazdym prompcie z audio, limit pola promptu (BD-09), tryb audio klipu (Q17) |
| `docs/produkcja/pakiet/A09_katalog_ujec_uzupelniajacych_i_przejsc.md` | rytm kadrow bez postaci i przejsc; KD-nn i PD-nn jako dzwiek tych kadrow |
| `docs/produkcja/pakiet/B01_karta_sceny1.md`, `B03_arkusz_dialogow_s1.md` | karta i dialogi Sceny 1; tu tylko dzwiek |
| `docs/produkcja/pakiet/B04_arkusz_sygnalow_dzwiekowych_s1.md` | rozwija 13.2-13.5 do pelnego arkusza sygnalow z osia ms |
| `docs/produkcja/pakiet/B05_arkusz_ciaglosci_s1.md`, `B07_kadry_uzupelniajace_i_przejscia_s1.md` | ciaglosc klatek i kadry uzupelniajace Sceny 1: dzwiek kadrow dodatkowych wg KZ-01..KZ-09 |
| `docs/produkcja/pakiet/C01_tracker_produkcji.md`, `C02_kontrola_jakosci.md` | dziennik prob (GD-12) i checklista (sek. 12 jako wejscie dzwiekowe) |
| `docs/produkcja/pakiet/C03_budzet_i_koszty.md`, `C04_prawa_i_licencje.md` | koszt prob i biblioteki efektow; prawa do muzyki, jingla i efektow (Q8) |
| `docs/produkcja/pakiet/D01_plan_montazu.md` | przejscia i szwy (13.5, 14.3), dlugosc DISSOLVE (BD-12), polozenie ciszy |
| `docs/produkcja/pakiet/D02_plan_polskiego_glosu.md` | Q7, PM-13; wymiana audio klipu |
| `docs/produkcja/pakiet/D03_muzyka_grade_eksport.md` | cue sheet z TM-01..TM-04, loudness (PM-11), eksport |
| `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | os czasu w ms, zdarzenia, poziomy i prompty Sceny 1 (sek. 13 opiera sie na nim; uklad klipow: RD-16) |
| `autobot/zlecenia/ZERO-UJECIA-001-*` do `-023-*` (podzial sekwencji na ujecia) | czasy ujec ustalaja polozenie ciszy (sek. 10) i os Zero Day (BD-04) |

---

## 19. Co jeszcze dolozyc (PROPOZYCJE; nie sa czescia kanonu ani zlecenia)

| # | Co dolozyc | Uzasadnienie | Decyzja wlasciciela |
|---|---|---|---|
| 1 | **Test zerowy audio**: jeden klip z kilkoma mowcami, glosem z telefonu, wibracja i oknem ciszy (np. K05 z `P002`), z odsluchem wg sek. 12 | odpowiada na BD-02, BD-09, BD-10, BD-11, BD-16: muzyka mimo zakazu, glos z telefonu, cisza, zmiksowana sciezka klipu, ten sam prompt z `generate_audio` `true` i `false` | **TAK** — zgoda na koszt testu (`P002 sek. 7` poz. 4, 5) |
| 2 | **Biblioteka efektow i ambientow** wg FX-nn i ML-nn (zrodlo, licencja, nazwy plikow) | foley z montazu ma trafiac w ms; bez biblioteki dokladki nie ma z czego zrobic | TAK — zrodlo i licencja (Q8, `C04`) |
| 3 | **Cue sheet muzyczny** (wejscie, wyjscie, poziom, czas w ms per segment) po podziale na ujecia | mapa z sek. 8 nie ma ms; Zero Day i bloki przeszlosci potrzebuja osi | nie (po `UJECIA` i Q1-Q3) |
| 4 | **Room tone wzorcowy per lokacja** (jeden plik na ML-nn do podkladu) | KZ-01, RW-10: kadry bez postaci i szwy musza miec ten sam charakter tla | nie (technika; zrodlo plikow: Q8/`C04`) |
| 5 | **Probny montaz mostu EKG** (PD-18, PD-19) z beepem 72/min i 60/min | porownanie A/B z Q5, Q6, Q12 na gotowym materiale | nie |
| 6 | **Tabela syren Zero Day** (punkt mapy -> czas -> poziom) | `SC L1163`, `SC L1202`: kazdy punkt ma sygnal; BD-05 | nie (po `UJECIA-021`) |
| 7 | **Dzwiek wstawek TV** (fikcyjne odpowiedniki jingli i dzwiekow kanalow) | FX-09, FX-13; realne marki: ZS-18 w `A01` | **TAK** — prawo i marki (`C04`) |
| 8 | **Kontrola odsluchu na dwoch torach** (glosniki i sluchawki) | KQ-08, PM-10: stereo i lokalizacja ruchomych zrodel | nie |
| 9 | **Wersja jezykowa dzwieku** (poziomy i okna dla polskiego glosu) | PM-13; Q7 | po Q7 |
| 10 | **Spis dzwiekow "pustki"** dla S14 i S15 (co zostaje, gdy znika ruch) | FX-34, FX-35, KD-15: odwrocenie warstw S1 | nie |
| 11 | **Test referencji glosu i polskiej mowy**: jedna kwestia z `reference_audio` i bez, po angielsku i po polsku | odpowiada na BD-18; GD-07, GD-10 | **TAK** — zgoda na koszt testu (Q7) |

---

## 20. Kontrola zakresu i niezmiennosci

- **Zmieniony plik:** wylacznie `docs/produkcja/pakiet/A07_biblia_dzwieku.md`. Skrypty pomocnicze (tabele Sceny 1, kontrola cytatow, hashe) leza w scratchpadzie sesji, poza repozytorium.
- **Hashe wejsc** (sek. 2): policzone `sha256sum` 2026-12-03 przed poprawkami rundy 5 i ponownie po ich zakonczeniu; wynik porownania podaje raport terminalny Operatora (plik nie moze zawierac wlasnego SHA-256).
- **Siec, konta, klucze, API, MCP, generowanie obrazow, glosow, dzwiekow i wideo:** brak. Zadne skrypty z archiwum nie byly uruchamiane.
- **Git:** brak polecen zmieniajacych stan.
- **Ranking i wybor narzedzia (ECHO-027):** brak. Sek. 5 podaje granice, nie ocene; GD-14 wymienia edycje audio dostawcy bez rekomendacji; wybor wariantu 2.5 albo 2.5 flash, rozdzielczosci i drogi uruchomienia zostaje u wlasciciela.
- **Kanon:** zadne imie, data, zdarzenie ani kwestia nie zostaly dopisane; kwestie wystepuja tylko jako cytaty SC. Elementy "od rezysera" maja etykiete PROPOZYCJA REZYSERSKA albo [PROP].
- **E03:** poza zakresem.
- **Zmiany w rundzie 5 (zarzuty E-4-1, E-4-2, E-4-3 z werdyktu NAPRAW; reszta bez zmian):**
  - GD-10 (sek. 5) i CS-03 (sek. 10): kwestie norweskie opisane wg `SC` (szept po norwesku tylko `SC L281`; ECHO-319: `SC L900` i gabinet P3 `SC L711-L714` po polsku, bez napisow; bylo: szept `SC L900` i norweski Agi i Very w P3 normalnym glosem); oba wpisy odsylaja do `ZERO-PAKIET-001-Q8` (jezyk wykonania) i do Q7 (polski glos);
  - nowe RD-17 (sek. 15): dwa cytaty o liczbie jezykow z `R002` i `R003`; GD-10 podaje liczbe z `R002`;
  - sek. 1 i 2: definicje skrotow `[GRAF]`, `P-n`, `U2`, `U6`, `PCM`, `MB`; lista plikow pakietu zgodna z sek. 18; hashe `AN3` i `AN3T` zaktualizowane po zmianie tych plikow (ponowne sprawdzenie cytowanych `R-nn`, `L-nn`, `Qn`);
  - naglowek pliku, FX-15, sek. 18: opis zrodel RD-15 i RD-16, dodany `SC L624`, usuniety wiersz pliku, ktory nie istnieje w katalogu; puste komorki (znak myslnika) wypelnione trescia.
- **Zmiany w rundzie 4 (adaptacja do Seedance 2.5 wg ECHO-048, pkt 16A):**
  - sek. 1 i 2: narzedzie docelowe, legenda K/M, skroty, zrodla (badania Seedance `R001`, `R002`, `R003`, zestawienie `R005` zamiast badan Klinga), hashe policzone ponownie, lista decyzji ECHO sprawdzona numer po numerze w `DECYZJE`;
  - sek. 4 i 5: sposob wykonania warstw i granice narzedzia przepisane wylacznie na podstawie badan Seedance (przelacznik `generate_audio`, muzyka tylko promptem, brak osobnego eksportu, referencja glosu, tryby wykluczajace sie, przedluzanie, klip 4-30 s, 24 fps); to, czego badania nie opisuja, jest oznaczone BRAK DANYCH;
  - sek. 6, 10-14: nazwa czesci promptu (Seedance nie ma osobnego pola), 24 fps wg ECHO-048, mapowanie trybow `T2V` i `I2V` (14.2), minimum klipu 4 s, kontrola KQ-11, uklad klipow Sceny 1 oznaczony jako historyczny (13.1, S1-D6);
  - sek. 15-17: RD-10 zmieniony na zestawienie `F1` z `P002`; nowe RD-15 i RD-16; BD-02, BD-09 i BD-11 przeformulowane, nowe BD-16, BD-17, BD-18; Q1, Q4 i Q7 przeformulowane, nowe Q16 i Q17;
  - sek. 18-19: powiazania i pozycja o tescie referencji glosu.
  Kanon, kwestie, czasy zdarzen Sceny 1 i numeracja ID kadrow, przejsc i efektow bez zmian.
