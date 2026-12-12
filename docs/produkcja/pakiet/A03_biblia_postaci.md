# ZERO — E01 ADAM — A03 Biblia postaci z arkuszami referencji

> **ECHO-391 (R2): dyżurna/dyspozytorka wypada ze sceny 8 (kwestia E01-S06-001 nieużywana, plik nagrania zostaje); telefon dzwoni na biurku Marty. Wiersze o Dyżurnej poniżej (obsada, głos DR-03/RO-12, GO-04, referencje CH-13/KBP-18, relacje „dyżurna informuje o połączeniu”) = historia, nie generować.**

**ID tematu:** ZERO-PAKIET-003-biblia-postaci (pozycja A03 pakietu produkcyjnego; ECHO-040, wymog ECHO-041)
**Data:** 2026-11-28 (utworzenie); ostatnia aktualizacja 2026-12-07 (ECHO-148: fakt kanonu ECHO-147 o ojcu Very; zachowanie postaci w Scenie z Karolina i Michalem wg filmu, ECHO-146)
**Rola:** Operator (Sonnet 5.5, ECHO-042). Narzedzie docelowe Seedance 2.5 obowiazuje w calej tresci wytworu (ECHO-048, 16A). Jawne rozbieznosci zrodel: RZ-01..RZ-21 (sekcja 3); pytania ABC do wlasciciela: Q-01..Q-18 (sekcja 11).
**Narzedzie docelowe:** Seedance 2.5 (ECHO-048: wlasciciel wskazal Seedance 2.5; plik nie porownuje narzedzi i niczego nie rekomenduje — ECHO-027). Prompty po angielsku; klip 4-30 s; do 30 obrazow referencyjnych na zadanie; 24 klatki na sekunde, czyli 41,667 ms na klatke; polski glos ma powstawac poza modelem (zalozenie zlecenia po ECHO-048; zakres mowy i dzwieku nie jest decyzja wlasciciela: `DEC L54` `NIE jest decyzja`; Q-08). Mozliwosci narzedzia: wylacznie sekcja 7 (z odnosnikami do badan) albo BRAK DANYCH.
**Zakres:** odcinek E01 ADAM. E03 poza zakresem (ECHO-005). Szczegolowo tylko Scena 1 (sekcja 6); pozostale sceny tylko na poziomie wymaganym przez biblie postaci (wyglad, ubior i zachowanie postaci w scenie, bez rozpisywania scen).
**Status pliku:** plan i specyfikacja do akceptacji wlasciciela. Niczego nie wygenerowano (zadnych obrazow, glosow ani wideo), nie wywolano API ani MCP, nie zalozono kont ani kluczy, nie uzyto sieci. Nie dopisano zadnego faktu kanonu: wszystko, co pochodzi "od rezysera", jest oznaczone PROPOZYCJA REZYSERSKA, a decyzje kanoniczne i produktowe sa wylacznie pytaniami ABC (sekcja 11; G2, G3).

**Aktualizacja 2026-12-07 (ECHO-148) — fakty z decyzji wlasciciela, maja pierwszenstwo przed planem w tym pliku:**
- **Vera (CH-05), kanon ECHO-147:** ojciec Very pochodzi z Polski; Vera uczyla sie polskiego przed wyjazdem. To tlumaczy jej dobry polski juz w pierwszych tygodniach (sc. 5, dawny P1: „Uczyłam się przed wyjazdem. Poza tym mój tata pochodzi z Polski.”). Kwestia „Słowniki, kursy. Wiedziałam, że tu jadę.” nie obowiazuje.
- **Karolina i Michal (CH-01, CH-02), scena z murkiem (nowa sc. 2, dawna sc. 1), ECHO-146 — v21, w odcinku od ECHO-149:** od K02 do wibracji telefonu siedza przytuleni (Michal obejmuje Karoline lewym ramieniem, ona wtulona, dlon na jego piersi); w insercie K03 opuszki palcow LEWEJ dloni Karoliny delikatnie gladza sweter obok dinozaura (nie szczypie, nie chwyta); po wibracji telefonu Karolina wysuwa sie z objecia. Naszywka dinozaura w okularach: z przodu i na plecach, tej samej wielkosci (ECHO-089/090). Scenopis: scenariusz E01, blok „SCENOPIS WG FILMU”.

**Zastrzezenie nadrzedne (czytac najpierw).**
1. Scenariusz E01 prawie nie opisuje wygladu postaci (nie podaje kolorow wlosow, budowy, rysow twarzy ani wiekszosci ubiorow). Dlatego wiekszosc pol wygladu pochodzi z materialow produkcyjnych rzedu 4 (charakterystyki, beaty, instrukcje Flow) albo jest oznaczona BRAK DANYCH / PROPOZYCJA REZYSERSKA. Tam, gdzie materialy rzedu 4 sa ze soba sprzeczne, plik zapisuje obie wersje z cytatami (sekcja 3) i nie rozstrzyga.
2. Opisy obrazow referencyjnych (sekcja 8) i dopiski do promptow (sekcja 10) sa propozycja; nie sa faktami kanonu i wymagaja akceptacji wlasciciela po odpowiedziach na pytania z sekcji 11.
3. Mozliwosci Seedance 2.5 podano wylacznie z zatwierdzonych badan z odnosnikiem (plik i numer linii) albo jako BRAK DANYCH. Precyzja do milisekundy (tam, gdzie plik odwoluje sie do osi czasu Sceny 1) jest planem i kryterium kontroli, a nie gwarancja modelu: parametr `seed` daje tylko "similar results" bez gwarancji identycznosci (R003 L68), a badania nie opisuja trafiania modelu w zadany czas zdarzenia (BRAK DANYCH).

## 0. Zrodla i hierarchia

**Hierarchia przy sprzecznosci (zlecenie):** scenariusz E01 (rzad 1) > decyzje wlasciciela ECHO (rzad 2) > raport ANALIZA-003 i dokumenty produkcyjne (rzad 4). Sprzecznosci zapisano jawnie z dwoma cytatami; nie sa rozstrzygane (G3).

**Konwencja cytatow.** `SC L73` = linia pliku `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (rzad 1). Skroty z tabeli ponizej + `L` + numer linii pliku. `A/` = `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/` (kopia archiwum, tylko odczyt), `U/` = `/root/.claude/uploads/3337db06-529b-5b00-81d6-a0a7013a451d/` (pliki wgrane przez wlasciciela, tylko odczyt). Numery linii badan: `R002 L27` = linia 27 pliku `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/seedance.md` itd. (numery linii policzone `grep -n`, stan z 2026-12-05). Cytat w nawiasie `` `SKROT Lnn` `tekst` `` jest dokladnym fragmentem wskazanej linii (lub zakresu linii) pliku wejsciowego.

### 0.1 Pliki wejsciowe z SHA-256 (policzone `sha256sum`, stan z 2026-12-05; wyjatek: wiersz DEC, patrz nizej)

Wejscia to wylacznie pliki spoza `docs/produkcja/pakiet/`; inne pliki pakietu nie sa wejsciem tego pliku (powiazania: sekcja 12).

| Skrot | Plik | Rzad / status | SHA-256 |
|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | 1 (rozstrzyga) | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` |
| MF | `scenariusze/MANIFEST.sha256` | 1 (manifest) | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` |
| DEC | `autobot/DECYZJE.md` | 2 (decyzje wlasciciela; rejestr zywy, dopisywany na biezaco przez orkiestratora) | BRAK HASHA (plik zmienia sie poza tym tematem; cytaty po numerach ECHO i liniach `DEC Lnn`, sprawdzone w stanie z 2026-12-05) |
| PLAN | `PLAN_WDROZENIA_ZERO.md` | 4 | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` |
| AN1 | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | 4 (analiza zatwierdzona) | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` |
| AN1T | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md` | 4 | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | 4 (raport ANALIZA-003) | `785f9e30f8a7491086aa04816791d0264c22f66819d3e52f153cd497fe01f43e` |
| AN3T | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | 4 (tabela rozbieznosci ANALIZA-003) | `2126bfb0cc8a01916201121b6548ffdc69e3710ec964a233aa4cd0b5c846e8c3` |
| R001 | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/seedance.md` | badanie zatwierdzone (plik o Seedance 2.5) | `8b96637c192a59720af293fada9c31fb811b73c4c79f88710f3ea10bb21a75a0` |
| R002 | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/seedance.md` | badanie zatwierdzone (plik o Seedance 2.5) | `7eb598b6da6a9eed173ca113ef64f93eec5048ded4d38d01fb3a020ab1ccf7dd` |
| R003 | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/seedance.md` | badanie zatwierdzone (plik o Seedance 2.5) | `534edcb5f8c6e10c9ada819300b4ebcf5e6d7623db80255bd5a97ef5d8726239` |
| R005 | `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | badanie zatwierdzone | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` |
| P002 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | 4 (plik produkcyjny zamkniety; zrodlo osi czasu Sceny 1 i numeracji klipow K01-K08; powstal dla Klinga 4.0, wiec jego opisy narzedzia nie sa podstawa tego pliku) | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` |
| A01 | `A/ZERO_E01_produkcja/01_nota_rezyserska.md` | 4 | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` |
| A02 | `A/ZERO_E01_produkcja/02_charakterystyki_postaci.md` | 4 | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` |
| A03o | `A/ZERO_E01_produkcja/03_opisy_wizualne_scen.md` | 4 | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` |
| A04 | `A/ZERO_E01_produkcja/04_dzwiek_i_muzyka.md` | 4 | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` |
| A05 | `A/ZERO_E01_produkcja/05_inserty_closeup.md` | 4 | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` |
| A06 | `A/ZERO_E01_produkcja/06_przejscia_scen.md` | 4 | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` |
| A07 | `A/ZERO_E01_produkcja/07_podtekst_dialogowy.md` | 4 | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` |
| A08 | `A/ZERO_E01_produkcja/08_noty_techniczne.md` | 4 | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` |
| ARS | `A/ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` | 4 | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` |
| BS1 | `A/ZERO_produkcja_flow/ZERO_Scena1_beaty_7s_ENG.md` | 4 | `af81d101ac32e74c1dab3b18f934583fc76d3030967534760728fc95f9502788` |
| BS2 | `A/ZERO_produkcja_flow/ZERO_E01_Scena2_beaty_7s_ENG.md` | 4 | `a8250b53ecb882f52b26575af8ec4ed32b5d08a936bbcc410a3f88dbe3439c87` |
| BS3 | `A/ZERO_produkcja_flow/ZERO_E01_Scena3_beaty_7s_ENG.md` | 4 | `1f2d121f12ba7ebc7b58ee0cc87b889c68b7e018e46348a2e06b586310167955` |
| BS4 | `A/ZERO_produkcja_flow/ZERO_E01_Scena4_beaty_7s_ENG.md` | 4 | `22b186d544448e7c9bc16ffea451ea1302849e96b98f413ee526f62997e59dc2` |
| BS5 | `A/ZERO_produkcja_flow/ZERO_E01_Scena5_beaty_7s_ENG.md` | 4 | `42b4908c41cc8604ee819e7641524daf6d7057116e84a3f81a1993fe41da8615` |
| BS6 | `A/ZERO_produkcja_flow/ZERO_E01_Scena6_beaty_7s_ENG.md` | 4 | `d3e0cfb99a2de5267e184be00b046339be50a37a980669c12b11f1d6d311dc7b` |
| BS7 | `A/ZERO_produkcja_flow/ZERO_E01_Scena7_beaty_7s_ENG.md` | 4 | `5662cc20cce38f1fd25208dc71cbb18444b34cf8ae454b37e3dd267ab22fe9f4` |
| BS8 | `A/ZERO_produkcja_flow/ZERO_E01_Scena8_beaty_7s_ENG.md` | 4 | `af13d7eb64396c4330691cf9fa7ffcaa93b19c843207c4985f65d5123a706c14` |
| BS9 | `A/ZERO_produkcja_flow/ZERO_E01_Scena9_beaty_7s_ENG.md` | 4 | `d0be3797279dec876b5af6893cb5abe417846a1ffcd6df52d1d853b1df8692c0` |
| BS10 | `A/ZERO_produkcja_flow/ZERO_E01_Scena10_beaty_7s_ENG.md` | 4 | `1959235d6a6e0295daf079f6f149109c6353f5e66564056de5f83ef33d5c0075` |
| BS11 | `A/ZERO_produkcja_flow/ZERO_E01_Scena11_beaty_7s_ENG.md` | 4 | `9a54b90df436e1d7e9cbb382ae28c117b1bbbf0da6b5ef1c9822a0e15a986bad` |
| BS12 | `A/ZERO_produkcja_flow/ZERO_E01_Scena12_beaty_7s_ENG.md` | 4 | `32373b6aecd78e4f541e7249d2ffa920795831c37634223e8c4d7714f053161b` |
| BP1 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP1_beaty_7s_ENG.md` | 4 | `32a97427a95e99ce8303b167ff0ce6c880c7cbad5939ad2dd72cc3e45ccd750a` |
| BP2 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP2_beaty_7s_ENG.md` | 4 | `e83d2855963f30d078ea2ca1f4ac5193697b839146a665a59b9539e0940288dd` |
| BP3 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP3_beaty_7s_ENG.md` | 4 | `56546b754f9e23c22623501196cc8363f095b0605a3a516ba68592190f1fa8e6` |
| BP4 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP4_beaty_7s_ENG.md` | 4 | `04073e7326f84c3ce93fa0ba0a348aca926e73933e6ae3f34fe87870cd9123bf` |
| BW10 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-10_beaty_7s_ENG.md` | 4 | `4dec337105296386387276b3cc07833a119e1f1571ac81c96ef6828da9257444` |
| BW7 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-7_beaty_7s_ENG.md` | 4 | `6f8a343fef7c8ccbce564a62a50bb40c3fce0b090748475dcdeaa5c3c86f5581` |
| BW5 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-5_beaty_7s_ENG.md` | 4 | `b20285684a55a7c8a327ba4dee43b04b7f643202857357f00795575d18e04046` |
| BW1 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-1_beaty_7s_ENG.md` | 4 | `3c79b88acb244670e83b21ca27b93ed956dd997d22ab252e355057c1ff3f3ae9` |
| BZD | `A/ZERO_produkcja_flow/ZERO_E01_ZeroDay_beaty_7s_ENG.md` | 4 | `afe204abfd4a9a5934f9b3989c97c320b22bb607c248573c75dc7e48c828e165` |
| F1 | `A/ZERO_produkcja_flow/ZERO_VEO3_E01_Scena1_FULL_ENG.md` | 4 | `888eb9ca8845f3969d435720288eb2348c61654e20e1da80128af024e1179f88` |
| F1E | `A/ZERO_produkcja_flow/ZERO_VEO3_E01_Scena1_FULL_ENG_edited.md` | 4 | `da93621c1576eb5dd111e6f5ee776b00be55f18406751b5f41ce14e3af0f2e1c` |
| ADR | `A/ZERO_produkcja_flow/ZERO_decyzje_rewizja.md` | 4 | `97e2508fd3298463ffd8056977514e5ec454e5590a9ff9552e6bab4663f08b33` |
| AHO | `A/ZERO_HANDOFF_przekazanie.md` | 2 (handoff 2026-06-08; zawiera bledy) | `0d9740dd31f397275576f4acc1b0f5a0659ae1baa727716745fc6f1d5a3040a8` |
| UAF | `U/ee92a910-ZERO_instrukcje_dla_agenta_Flow.md` | 4 (wgrane przez wlasciciela 2026-11-28) | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` |
| UAB | `U/949ae02c-ZERO_metoda_AB_montaz.md` | 4 (wgrane przez wlasciciela 2026-11-28) | `adfc08d896d22cdfdabe9bb949dd6db80febb4c5ee871270e39e75ed2bdd46c4` |
| UIF | `U/9db824e4-ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` | 4 (wgrane przez wlasciciela 2026-11-28) | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` |
| UKS | `U/85b2d98d-ZERO_konsultacja_scenariuszowa.md` | 4 (wgrane przez wlasciciela 2026-11-28) | `147a2ac66f5d212b2672840b6266b483e2ac4d85af1a06bf7de44550de89ab22` |
| UVK | `U/618926d1-ZERO_porownanie_Veo_vs_Kling.md` | 4 (wgrane przez wlasciciela 2026-11-28) | `4159997a99842772df9f75af5bc242c183e74cd6fcc04515ae58f92653e71b2b` |
| PRZ:E01_beaty_i_rozpiska | `docs/przeglad-2026-11-27/E01_beaty_i_rozpiska.md` | 4 (notatka przegladu) | `d8a329e9060b5385d62f42b1741e571bc37b8321ef17db7fe58761e3278bc815` |
| PRZ:E01_scenariusz | `docs/przeglad-2026-11-27/E01_scenariusz.md` | 4 (notatka przegladu) | `0ed01a40e60fff035d4e31798fb1502ca78789277e06392a2051f0e0e640500f` |
| PRZ:E02_scenariusz | `docs/przeglad-2026-11-27/E02_scenariusz.md` | 4 (notatka przegladu) | `b65b3f393d1a5eb9f4b4f2dca6d7ab6d713348f88a0c482eac2f4ee7047eebb1` |
| PRZ:E03_scenariusz_i_PDF | `docs/przeglad-2026-11-27/E03_scenariusz_i_PDF.md` | 4 (notatka przegladu) | `6d578084798c210b132745acb44bc09423d155ec882d936186be82a671d938c3` |
| PRZ:decyzje_i_konsultacje | `docs/przeglad-2026-11-27/decyzje_i_konsultacje.md` | 4 (notatka przegladu) | `b797d3e1d1a71a3e7a04b226bed904ebb9bd34166b325cc7352c0b0789bb056f` |
| PRZ:produkcja_i_budzet | `docs/przeglad-2026-11-27/produkcja_i_budzet.md` | 4 (notatka przegladu) | `81dafa251915d5a05109c5b10c65cce893596f962b5264fce1e68c048dcebbc5` |
| PRZ:scena1_flow | `docs/przeglad-2026-11-27/scena1_flow.md` | 4 (notatka przegladu) | `03d2270c14af86c1fe6009b78f91560a7c606b5e5dc941e986cedfcb13590097` |

**Uwaga o skrotach plikow.** W cytatach tego pliku `A01`..`A08` oznaczaja pliki ARCHIWUM (`01_nota_rezyserska` .. `08_noty_techniczne`; `A02` = `02_charakterystyki_postaci.md`, `A03o` = `03_opisy_wizualne_scen.md`). Ten plik (`A03_biblia_postaci.md`) to w tekscie "ten plik". Kopia `A/ZERO_produkcja_flow/ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` jest pusta (0 bajtow; AN3 R-39) — uzyto pliku `UIF` z uploadu. Raport `AN3` jest wejsciem rzedu 4: kazde twierdzenie przejete z niego jest dodatkowo sprawdzone w pliku zrodlowym (cytat z linia).

### 0.2 Legenda oznaczen

| Oznaczenie | Znaczenie |
|---|---|
| **KANON-SC** | wartosc wprost w scenariuszu E01 (rzad 1), z numerem linii. Obowiazuje. |
| **DECYZJA-ECHO** | wartosc z decyzji wlasciciela (`autobot/DECYZJE.md`), z numerem ECHO. Obowiazuje. |
| **MATERIAL-R4** | wartosc z dokumentu produkcyjnego, beatu, instrukcji Flow lub raportu (rzad 4), z plikiem i linia. Nie jest kanonem; stosowana robocza, o ile nie ma sprzecznosci z SC i ECHO. |
| **WG INSTRUKCJI (warunkowo)** | wyglad ustalony w instrukcji dla agenta Flow (`UAF`, `AHO`, `F1`): przyjety w tym pliku jako robocza wartosc wyjsciowa do czasu odpowiedzi wlasciciela na odpowiednie pytanie ABC (G3). |
| **PROPOZYCJA REZYSERSKA** (w skrocie PROPOZYCJA) | element "od rezysera" spoza scenariusza i decyzji; nie jest kanonem, nie zmienia dialogow ani faktow (G2, G3). |
| **BRAK DANYCH** | zrodla milcza (scenariusz, decyzje, materialy, badania); obok podano, gdzie szukano albo jak sprawdzic. |
| **ROZBIEZNOSC ZRODEL (RZ-nn)** | dwa zrodla mowia co innego; sekcja 3 podaje oba cytaty. Nie rozstrzygniete. |
| **Q-nn** | pytanie ABC do wlasciciela (sekcja 11). Odpowiedz wlasciciela = wpis ECHO. |
| **Rekwizyt/obecnosc posrednia** | postac obecna w kadrze tylko przez rekwizyt, cien, odbicie, ekran, glos lub tekst (sekcja 10, wymog ECHO-041/S-D7). |

Symbole slow w tabelach: "ma" = elementy, ktore postac MA na sobie i przy sobie w danej scenie; "NIE ma" = elementy, ktorych model nie ma dodawac (zasada naczelna `UAB L3-L9`: "co ma i czego NIE ma").

### 0.3 Granice tego pliku (z zlecenia)

Zakaz dopisywania faktow kanonu (imion, dat, zdarzen, dialogow); kanon dialogow bez zmian; zakaz rankingu i wyboru narzedzia (ECHO-027); zakaz sieci, kont, kluczy, wywolan API oraz generowania obrazow, glosow i wideo; zakaz edycji plikow wejsciowych; jedyny zmieniany plik: `docs/produkcja/pakiet/A03_biblia_postaci.md`. Wartosci Seedance 2.5 tylko z badan R001, R002, R003, R005 (plik i linia) albo BRAK DANYCH.

### 0.4 Skroty i terminy uzywane w pliku (definicje)

| Skrot / termin | Znaczenie |
|---|---|
| ABC | forma pytania do wlasciciela: opcje A, B, C (ECHO) |
| ECHO-nn | zapis decyzji wlasciciela o numerze nn w `autobot/DECYZJE.md` (skrot DEC) |
| G1..G7 | granice nienaruszalne z `autobot/WYBORY_TRWALE.md` (G2: dialogow nie zmieniamy samowolnie; G3: kanon rozstrzyga wlasciciel; G6: materialy zrodlowe nie sa modyfikowane) |
| S-D1..S-D7, S-A14 | scenariusze kontrolne Evaluatora z `autobot/SCENARIUSZE.md` |
| E01, E03 | odcinki serialu: E01 ADAM (zakres), E03 (poza zakresem) |
| Sc. n, T-n, T0, T+n, P1..P4, Zero Day | sceny, znaczniki osi czasu i bloki retrospekcji wg scenariusza: P1..P4 to bloki przeszlosci (BLOK 1..4), T-n i T+n to dni przed i po Zero Day (T0) |
| PSE, BSL-4, OIT, ESA, WHO, UW, TV | skroty z scenariusza i beatow: PSE (centrum dyspozytorskie; rozwiniecie w SC: BRAK DANYCH), BSL-4 (laboratorium o czwartym poziomie bezpieczenstwa biologicznego), OIT (oddzial intensywnej terapii), ESA (Europejska Agencja Kosmiczna), WHO (Swiatowa Organizacja Zdrowia), UW (uczelnia wirusologa Dabrowskiego; rozwiniecie w SC: BRAK DANYCH), TV (telewizja) |
| EKG, ECG | elektrokardiogram (monitor w sc. 12); ECG to angielska forma tego samego skrotu w opisach EN |
| EN, PL | jezyk angielski, jezyk polski |
| EXT., INT., MB, IV | EXT. i INT. to oznaczenia plenerowe i wnetrzowe w naglowkach scen scenariusza (cytowane); MB to megabajt (cytat z badan); IV w "Ares IV" to czesc nazwy wlasnej z scenariusza (cytowana) |
| ms, kl., fps | milisekunda; numer klatki; klatki na sekunde (Seedance 2.5: 24 fps, czyli 41,667 ms na klatke; `R001 L27`) |
| T2V, I2V | tryby generowania: tekst do wideo; obraz do wideo (klatka startowa `first_frame`, opcjonalnie `last_frame`) |
| L / P (strony kadru) | lewa / prawa strona kadru (zasada Sceny 1: Michal LEWA, Karolina PRAWA) |
| K01..K08, U1..U8, L01..L12, Ennn, T1..T11, Z1..Z3, P-n | numeracja z `P002` (zrodlo numeracji): klipy Sceny 1; ujecia rozpiski sekundowej; kwestie; zdarzenia osi czasu (np. E027); odstepstwa metrazowe (T1..T11); stale postaci (Z1..Z3); pytania otwarte planu (P-3, P-4, P-6) |
| MCP, API | Model Context Protocol (sterowanie narzedziem z poziomu agenta); interfejs programistyczny dostawcy (R003) |
| QA | kontrola jakosci po klipie (sekcja 13.1) |
| ZR-nn | zestaw obrazow referencyjnych jednego wariantu wygladu (sekcja 8); nazwa `ZERO_E01_<NAZWA>_v1` |
| RF-nn-mm, RF-Zn | obraz referencyjny mm zestawu ZR-nn; zasady przygotowania referencji (8.0) |
| CH-nn | pozycja rejestru postaci (sekcja 1) |
| W-n, RZ-nn, Q-nn, QA-n, K-n, KBP-nn, PR-nn, Z-n, WK-x, ZP-n | identyfikatory pozycji tego pliku: zasady wspolne (2.3), rozbieznosci (3), pytania (11), karta QA (13.1), twierdzenia o Seedance (7), kadry bez twarzy (10.2), przejscia (10.3), zasady kadrow bez postaci (10.4), kody wykonania (10.1), zasady planu referencji (9.1) |
| R-nn, L-nn, Qn (bez kreski), N-nn, D-nn, E01-nn | identyfikatory z cudzych dokumentow: w raporcie `AN3` R-nn (rozbieznosc), L-nn (luka), Qn (pytanie); w `AN1` N-nn, D-nn i E01-nn (uwagi analizy); w `PLAN` D3, D4, D11, D15 (decyzje otwarte planu wdrozenia) |
| Skroty plikow wejsciowych | kolumna "Skrot" tabeli 0.1 (m.in. SC, DEC, PLAN, AN1, AN3, R001..R005, P002, A01..A08, A03o, ARS, BS1..BS12, BP1..BP4, BW10, BW7, BW5, BW1, BZD, F1, F1E, ADR, AHO, UAF, UAB, UIF, UKS, UVK, PRZ); BS = beaty 7 s sceny, BP = beaty bloku P, BW = beaty wstawki, BZD = beaty sceny Zero Day; PRZ = notatki przegladu z `docs/przeglad-2026-11-27/` |
| CUT, DISSOLVE, HARD CUT, J-cut, L-cut | rodzaje przejsc w montazu: ciecie, przenikanie, ciecie natychmiastowe do czerni, wejscie dzwieku przed obrazem (J-cut), wyjscie dzwieku po obrazie (L-cut) |
| ID, URL, SMS, SHA-256, BGM, OK | identyfikator; adres internetowy (np. ostatniej klatki z `return_last_frame`); wiadomosc tekstowa; funkcja skrotu pliku (suma kontrolna); muzyka tla (z promptu "no BGM"); wynik pozytywny kontroli `sha256sum -c` |
| ADAM-1, HYV-1 | oznaczenia wirusa w materialach i SC; rozwiniecia: BRAK DANYCH (plik ich nie rozwija; AN3 R-53) |
| VOICE_* | etykieta roboczego profilu glosu postaci (probka audio lub opis) |
| `first_frame`, `last_frame`, `reference_image`, `reference_audio`, `reference_video`, `generate_audio`, `return_last_frame`, `seed`, `asset://` | nazwy pol i adresow API Seedance 2.5 z badan R003 i R002 (znaczenie: sekcja 7) |

## 1. Rejestr postaci E01 (spis)

Zrodlo listy: scenariusz E01 (obsada `SC L33-L47`, nazwane i bezimienne role w scenach). Role spoza obsady `SC L33-L47` wystepuja tylko w scenach (AN1 E01-19: "Obsada niepelna"). Kolumna "mowi" oznacza kwestie w SC (nie w beatach). Postacie wspomniane tylko z imienia (bez wizerunku) sa w jednym wierszu CH-30.

### 1.1 Postacie glowne i powracajace (karty w sekcji 4)

| ID | Postac | Rola wg SC | Mowi w E01 | Warianty wygladu (epoki) | Sceny / bloki (SC) | Zrodlo w SC |
|---|---|---|---|---|---|---|
| CH-01 | Karolina Kowalska | corka Marty i Piotra, studentka informatyki, 19 lat | tak | 1 | 1, 5 (glos), wstawki T-7/T-5 (telefon), 9, 10, 14 | `SC L35` |
| CH-02 | Michal Zawadzki | chlopak Karoliny, 22 lata | tak | 1 | 1; potem tylko sweter i wiadomosci (T-7, T-5, 9, 10, 14) | `SC L36` |
| CH-03 | Dr Marta Kowalska | analityczka sieci PSE, 38 lat, zona Piotra | tak | 1 | 1 (glos z telefonu), 2, 5, 6, 9, 11, 14 | `SC L33-L34` |
| CH-04 | Tomek Wisniewski | podwladny Marty w PSE, 35 lat | tak | 1 | 2, 6 (nieobecny w 11: puste stanowisko) | `SC L44` |
| CH-05 | Prof. Vera Strand | norweska wirusolozka, 64 lata | tak | 5 (P1 24 l., P2 ok. 35 l., P3 ok. 49 l., P4 ok. 52 l., dzis 64 l.) | 3, 8, 14 (hotel), P1-P4 | `SC L37-L38` |
| CH-06 | Prof. Marek Dabrowski | polski wirusolog UW, 70 lat dzis, byly maz Very, ojciec Agi | tak (tylko w P1-P3) | 3 (P1 30 l., P2 ok. 41 l., P3 ok. 55 l.) | P1, P2, P3 | `SC L45-L47` |
| CH-07 | Dr Aga Bryk z d. Strand | doktor chorob zakaznych, 34 lata, zona Pawla, corka Very | tak | 3 (mala ok. 4-5 l., 19 l., 34 l.) | 4, 7, 12, 13, 14; P2, P3 | `SC L39-L41` |
| CH-08 | Dr Pawel Bryk | chirurg, 38 lat, maz Agi, umiera w odcinku | tak | 1 | 4, 7 (przez szybe), 12 | `SC L42-L43` |

Kazdy wariant wygladu postaci glownych ma wlasny zestaw referencji w sekcji 8 (ZR-01..ZR-16): Karolina, Michal, Marta, Tomek i Pawel po jednym wariancie, Vera piec, Dabrowski trzy, Aga trzy.

### 1.2 Role drobne i epizodyczne (arkusz w sekcji 5): CH-09..CH-30

| ID | Rola | Mowi (SC) | Sceny | Zrodlo w SC |
|---|---|---|---|---|
| CH-09 | Joanna, pielegniarka | tak | 4, 13 | `SC L321`, `SC L1113` |
| CH-10 | Beata | tak | 11 | `SC L1014` |
| CH-11 | Agnieszka | nie (adresatka polecenia) | 11 | `SC L1037` |
| CH-12 | Ela | nie (adresatka polecenia) | 11 | `SC L1037` |
| CH-13 | Dyzurna | tak | 6 | `SC L540-L543` |
| CH-14 | Marcin (tylko glos przez radio) | tak (offscreen) | 5 | `SC L376-L378` |
| CH-15 | Lekarz z Berlina (i inni lekarze na ekranach) | tak | 7 | `SC L769-L771` |
| CH-16 | Prezenterka (ta sama w T-10 i T-1) | tak | wstawki T-10, T-1 | `SC L357`, `SC L1144` |
| CH-17 | Epidemiolog (kobieta) | tak | wstawka T-5 | `SC L841-L843` |
| CH-18 | Premier | tak | wstawka T-1 | `SC L1145-L1149` |
| CH-19 | Wicepremier Wolska | nie | wstawka T-1 | `SC L1151-L1153` |
| CH-20 | Rzeczniczka WHO (w SC etykieta "RZECZNIK WHO") | tak | 14 | `SC L1166-L1167`, `SC L1191-L1197` |
| CH-21 | Kobieta przy konsoli ESA | nie | 14 | `SC L1187-L1189` |
| CH-22 | Studentka | tak | P1 | `SC L196-L200` |
| CH-23 | Doktorantka (ok. 27 l.) | nie | P3 | `SC L622-L625` |
| CH-24 | Pacjent (ok. 45 l.) | nie | 4 | `SC L318-L319` |
| CH-25 | Rezydentka (z Pawlem za szyba) | nie | 7 | `SC L796` |
| CH-26 | Grupa studentow przy Pawle | nie | 4 | `SC L300` |
| CH-27 | Mezczyzni na pokladzie gazowca (zwloki) | nie | 15 | `SC L1242-L1245` |
| CH-28 | Dwie dziewczynki Agi (tylko zdjecie profilowe w telefonie Very) | nie | 8 | `SC L824-L825`, `SC L40` |
| CH-29 | Piotr Kowalski (astronauta Ares IV; w E01 bez wizerunku) | nie | wzmianki; zdjecie w teczce tylko w nocie | `SC L34`, `SC L27` |
| CH-30 | Postacie wspomniane tylko z imienia, bez wizerunku: Kacper, Bozena, "Marek" z PSE, kolezanka "Marta" (ze studiow Agi), "Kaska", mama i tata Michala | nie | 2, 3, 11, 12, 9, P3 | `SC L1016`, `SC L1082`, `SC L164`, `SC L676`, `SC L79`, `SC L938` |

Pozycje, ktorych SC nie nazywa, ale ktore pojawiaja sie w kadrze jako tlo (statysci, tlum na Nowym Swiecie, kolejki, personel), sa objete zasada statystow w sekcji 10.4 (AN3 luka L-12).

## 2. Kanon wygladu Karoliny i Michala oraz zasady wspolne

### 2.1 Kanon wygladu Karoliny wg instrukcji (z rozbieznoscia jako pytanie Q-01)

Zlecenie: kanon wygladu Karoliny wg instrukcji (ciemne wlosy do ramion, zielona kurtka, bez obraczek) z rozbieznoscia z charakterystyk (jasne wlosy) opisana jawnie jako pytanie ABC. Status: **WG INSTRUKCJI (warunkowo)** — wartosc robocza do czasu odpowiedzi wlasciciela; scenariusz E01 nie opisuje wygladu Karoliny (`SC L35`: tylko "19 lat. Córka Marty i Piotra. Studentka informatyki.") i grep po `SC` nie znajduje slow "wlosy", "kurtka", "obraczka" w opisie Karoliny (grep po scenie 1, `SC L62-L123`: 0 trafien dla "kurtk", "włos", "obrącz").

| Cecha | Wartosc wg instrukcji (robocza) | Zrodlo (rzad 4) | Rozbieznosc / uwaga |
|---|---|---|---|
| Wlosy | ciemnobrazowe, do ramion, luzno, lekka naturalna fala | `UAF L26` `Dark brown shoulder-length`; `F1 L71` `dark brown medium-length hair`; `AHO L187` `Karolina (ciemne włosy, zielona kurtka).` | **RZ-01**: `A02 L24` `Jasne włosy, niski kucyk lub luźno.`; `BS9 L13`, `BS10 L12` "jasne wlosy". **Q-01** |
| Kurtka (Scena 1) | zielona kurtka (od oliwkowej do sredniej zieleni, lekko strukturalna) | `UAF L25` `a GREEN jacket over a cream/light top.`; `F1 L72-L73` | zasada Flow dotyczy Sceny 1; plan kostiumow dla scen 9, 10, 14: BRAK DANYCH (RZ-16) |
| Gora pod kurtka (Scena 1) | kremowa/jasna lekka koszulka | `UAF L25`; `F1 L73` | brak rozbieznosci: `UAF L25` i `F1 L73` oba podaja kremowa/jasna lekka koszulke |
| Dol (Scena 1) | jasne spodnie lub dzinsy | `F1 L75` `Light-colored trousers or jeans.` | nie ma w `UAF`; PROPOZYCJA: utrzymac, bo `F1` jest wersja szczegolowa |
| Dlonie | gole dlonie: bez obraczek (zadnych: ani slubnej, ani zareczynowej), bez bransoletek, bez bizuterii | `UAF L27-L28`; `UAB L8-L9` | zasada dotyczy Karoliny; nie jest regula dla innych postaci (obraczki doroslych: Q-11) |
| Czego NIE ma | zoltego swetra, dinozaura, jakiegokolwiek nadruku Michala | `UAF L25-L26`; `UAB L6-L9` | w scenie 10 `SC L998-L999` `Nie zakłada. Tylko trzyma.` — sweter Michala w rekach, nie na niej |
| Cera / twarz | cera "warm olive-fair", twarz cieplo-wyrazista | `F1 L72`, `F1 L75` | rysy szczegolowe: BRAK DANYCH (SC, A02 milcza); decyzja przy referencjach (Q-09) |

**Q-01 (wlosy Karoliny; pytanie ABC, G3).** Patrz sekcja 11. Do czasu odpowiedzi plik uzywa wartosci "ciemnobrazowe, do ramion" (WG INSTRUKCJI) w opisach referencji i promptow, a obraz "jasne wlosy" nie jest generowany.

### 2.2 Michal: wyglad Sceny 1 (stan robocza)

| Cecha | Wartosc | Zrodlo | Uwaga |
|---|---|---|---|
| Sweter | jasnozolty z nadrukiem dinozaura w okularach | **KANON-SC** `SC L73` `On ma sweter -- jasnożółty, z nadrukiem dinozaura w okularach.` | kolor dinozaura i dokladny nadruk w SC nieokreslone |
| Nadruk — szczegoly robocze | jeden dinozaur na srodku piersi i jeden taki sam, tego samego rozmiaru, na plecach (SC L73; ECHO-089); w `F1` "approximately 12-15 cm tall", zwrocony w prawo, z duza glowa | `F1 L64-L68` | **RZ-02**: `UAF L22` i `F1 L65` `EXACTLY ONE green cartoon dinosaur` (bez okularow, zielony); SC i `BS10 L47` maja okulary. **Q-02** |
| Wlosy | brazowe, srednia dlugosc (nieco za uszami), lekka naturalna fala | `UAF L24` `Brown medium-length hair, gentle face.`; `F1 L69-L70` | SC milczy |
| Twarz | lagodna, otwarta, bez brody lub z bardzo lekkim zarostem | `UAF L24`; `F1 L70`; `A02 L38` `Twarz otwarta, nieironiczna` | rysy szczegolowe: BRAK DANYCH |
| Sweter — faktura | gruby warkocz, nieco za duzy, listwy na dole i rekawach | `F1 L63-L65` | rzad 4 |
| Czego NIE ma | drugiego dinozaura na piersi, nadruku na rekawach, innego nadruku, wzoru powtarzalnego | `UAF L22-L24`; `UAB L6-L9` | zgodne z `SC L73` (jeden nadruk); jedyna rozbieznosc: okulary dinozaura (RZ-02, Q-02) |

### 2.3 Zasady wspolne wygladu i generowania postaci (obowiazuja w calej biblii)

| # | Zasada | Zrodlo | Status |
|---|---|---|---|
| W-1 | W KAZDYM prompcie opisac kazda postac w kadrze: twarz, wlosy, wiek, budowe oraz pelny ubior ze wskazaniem, czego postac NIE ma ("co ma i czego NIE ma"); model dopisuje wlasne elementy, gdy ich nie opisano (przebiera Karoline, dodaje obraczke, zmienia kurtke) | `UAB L3-L9`; `P002` sek. 2 (Z3) | MATERIAL-R4, wlasciciel wprowadzil zasade naczelna w metodzie A/B |
| W-2 | Scena 1, ujecia dwoch postaci: Michal ZAWSZE po LEWEJ, Karolina ZAWSZE po PRAWEJ, bez lustrzanego odbicia kadru. Zasada dotyczy Sceny 1; dla pozostalych scen BRAK DANYCH (zadne zrodlo nie zapisuje stron L/P poza Scena 1) | `UAF L16-L19`; `P002` sek. 2 (Z1) | MATERIAL-R4; dla innych scen strony ustala karta sceny (PAKIET-012+) |
| W-3 | Kazdy wariant wiekowy postaci to osobny zestaw referencji ZR (Vera piec wariantow, Dabrowski trzy, Aga trzy). Nie generowac "starzenia" jednym zestawem | sekcja 9; AN3 luka L-01 | PROPOZYCJA REZYSERSKA |
| W-4 | Jedna osoba mowi naraz; sluchajacy ma zamkniete usta; nikt inny nie wypowiada slow | `UAF L47-L48`; `R002 L26` (wiersz "Mowcy w klipie": co najmniej 2 mowcow w klipie; limit liczbowy: BRAK DANYCH) | MATERIAL-R4 (zasada jednego mowcy naraz pochodzi z `UAF`; badanie R002 nie podaje takiej zasady ani limitu mowcow) |
| W-5 | Zadnych dodatkowych postaci poza opisana w kadrze (zasady dla kadrow bez postaci i tla: sekcja 10.4) | sekcja 10.4 | PROPOZYCJA REZYSERSKA |
| W-6 | Wyglad kazdej postaci zapisany w tej biblii jest jedynym zrodlem opisu postaci w promptach pakietu; zmiany wygladu tylko przez nowa wersje tego pliku po decyzji wlasciciela | zlecenie | PROPOZYCJA REZYSERSKA |
| W-7 | Obrazy referencyjne postaci powstaja z opisow (sekcja 8), nie z wizerunkow realnych osob. Seedance 2.5 nie przyjmuje bezposrednio obrazow referencyjnych z prawdziwymi twarzami: obejscia to wyniki wygenerowane na tym samym koncie albo zasoby `asset://` (R003 L29). Czy filtruje tresci z nieletnimi (mala Aga), wysypke i zwloki — BRAK DANYCH w zatwierdzonych badaniach (temat ECHO-023 niewykonany: `DEC L29`) | `R003 L29`; `DEC L29` | BRAK DANYCH, Q-09, Q-10 |

## 3. Rozbieznosci zrodel dotyczace postaci (jawne; dwa cytaty; bez rozstrzygania)

Skala wag (wplyw na generowanie referencji i klipow): **KRYTYCZNA** — arkusz postaci lub zestaw referencji wygenerowalby postac niezgodna z kanonem w wielu klipach; **WYSOKA** — blad widoczny w obrazie lub w tekscie ekranowym; **SREDNIA** — ciaglosc, kostium, charakteryzacja; **NISKA** — dokumentacja. Kolumna "Stan" mowi, co obowiazuje w tym pliku: gdy jedna ze stron jest scenariuszem (rzad 1) albo decyzja ECHO, ona obowiazuje (zlecenie); w pozostalych przypadkach decyzja nalezy do wlasciciela (pytanie Q).

### RZ-01 — Wlosy Karoliny: jasne vs ciemnobrazowe do ramion (KRYTYCZNA)
- **Wersja A (charakterystyki, beaty):** `A02 L24` `Jasne włosy, niski kucyk lub luźno.`; `BS9 L13` `jasne włosy, bluza`; `BS10 L12` `jasne włosy, bluza, spodnie`
- **Wersja B (instrukcja Flow, handoff, prompty):** `UAF L26` `Dark brown shoulder-length`; `AHO L187` `Karolina (ciemne włosy, zielona kurtka).`; `F1 L71` `dark brown medium-length hair`
- **Rzad 1:** `SC L35` nie opisuje wlosow Karoliny (BRAK DANYCH w SC).
- **Wplyw:** jedna z dwoch glownych bohaterek zmienia kolor wlosow miedzy Scena 1 (Flow) a scenami 9, 10, 14 (beaty). Zestaw referencji postaci (ZR-01) musi miec jeden wyglad (AN3 R-07).
- **Stan:** wartosc robocza WG INSTRUKCJI (ciemnobrazowe do ramion); decyzja: **Q-01**.

### RZ-02 — Nadruk swetra Michala: dinozaur w okularach vs zielony dinozaur bez okularow (WYSOKA)
- **Wersja A:** `SC L73` `jasnożółty, z nadrukiem dinozaura w okularach`; `BS10 L47` `Z jednym dinozaurem w okularach.`; `A02 L38` `nadrukiem dinozaura w okularach`
- **Wersja B:** `UAF L22` `EXACTLY ONE green cartoon dinosaur`; `F1 L65` `EXACTLY ONE green cartoon dinosaur`
- **Wplyw:** rekwizyt wraca w scenach 1, 10, 14 (inserty). Referencja z Flow (bez okularow) w Elemencie dalaby inny nadruk niz opis scen 10 i 14 (AN3 R-09). Kolor dinozaura jest dopiskiem spoza SC.
- **Stan:** okulary: obowiazuje SC (`SC L73`); kolor dinozaura: BRAK DANYCH w SC, robocza wartosc "green" z instrukcji Flow tylko w opisie referencji (oznaczona); decyzja: **Q-02**.

### RZ-03 — Nazwisko Michala (SREDNIA)
- **Wersja A:** `SC L36` `Michał Zawadzki`; `BS10 L13` `Michał Zawadzki (22 lata)`
- **Wersja B:** `A02 L34` `### MICHAŁ WIŚNIEWSKI`; `SC L44` `Tomek Wiśniewski` (to samo nazwisko nosi Tomek)
- **Wplyw:** nazwisko trafia do nazw zestawow ZR, napisow koncowych i opisow; w dialogu nie pada.
- **Stan:** obowiazuje SC (Zawadzki); potwierdzenie: **Q-03**.

### RZ-04 — Wyglad i kostium Marty w PSE (SREDNIA)
- **Wersja A:** `A02 L10` `ciemne spodnie, bluza firmowa PSE, plecak`; `A02 L10` `Okulary do czytania na głowie`
- **Wersja B:** `BS2 L10` `Profesjonalny strój: ciemna marynarka, koszula.`; `BS11 L12` `mundur/strój PSE`; `BS9 L12` `domowe ubranie (sweter, spodnie)` (scena 9 w domu, bez sprzecznosci)
- **Wplyw:** trzy kostiumy w tej samej sali PSE (bluza firmowa, marynarka, "mundur"); okularow nie maja beaty. Wlosy: `A02 L10` `ciemne włosy spięte niedbale`, `BS2 L10` `Ciemne włosy do ramion, spięte z tyłu` (zgodne).
- **Stan:** BRAK DANYCH w SC; wartosc robocza: wlosy ciemne do ramion spiete; kostium do wyboru; decyzja: **Q-04**.

### RZ-05 — Rola Marty w PSE: szefowa czy analityczka (NISKA)
- **Wersja A:** `A07 L69` `Marta przestaje być szefową PSE i staje się żoną.`
- **Wersja B:** `SC L33` `Analityczka sieci PSE.`; `SC L44` `Podwładny Marty w PSE.`
- **Wplyw:** wplywa na kadrowanie i gestykulacje w scenie 11 (kto wydaje polecenia); SC: Tomek jest jej podwladnym.
- **Stan:** obowiazuje SC; nota informacyjna, bez pytania.

### RZ-06 — Wiek Very w P2 i P3 (WYSOKA)
- **Wersja A:** `A08 L86` `| P2 | 28 lat | ~36 lat temu |`; `A08 L87` `| P3 | 46 lat | ~18 lat temu |`; `A01 L38` `P2 (Vera 28 lat)`
- **Wersja B:** `SC L429` `(VERA MA OKOŁO 35 LAT)`; `SC L613` `(VERA MA OKOŁO 49 LAT)`
- **Wplyw:** arkusz Very (zestawy ZR-05..ZR-09) zbudowany z noty technicznej dalby zla twarz i wiek w P2 i P3 (AN3 R-05).
- **Stan:** obowiazuje SC (35 i 49); `A01`/`A08` nieaktualne.

### RZ-07 — Wiek Very w P4 wzgledem P3 (NISKA)
- **Wersja A:** `SC L613` `(VERA MA OKOŁO 49 LAT)`; `SC L869` `Napis: "OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY."`
- **Wersja B:** `SC L867` `(VERA MA OKOŁO 52 LATA)`; `A08 L88` `| P4 | 52 lata | ~12 lat temu |`
- **Wplyw:** 49 lat + 2 lata po wyjezdzie = ok. 51, a SC mowi "okolo 52" (wartosci przyblizone). Roznica 1 roku nie zmienia wygladu.
- **Stan:** obowiazuje SC (ok. 52); nota informacyjna.

### RZ-08 — Wiek Dabrowskiego w blokach (SREDNIA)
- **Wersja A (SC):** `SC L204` `MAREK DĄBROWSKI -- 30 lat`; `SC L45` `70 lat.`; `SC L431` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."`; `SC L615` `Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."`
- **Wersja B (materialy):** `BP2 L11` `Marek Dąbrowski (ok. 41 lat)`; `BP3 L13` `Prof. Marek Dąbrowski (ok. 55 lat)`; `A08 L93` `- P2 (34 lata)`; `A08 L94` `- P3 (48 lat)`; `A02 L95` `30 → 52 lata (cztery bloki)`
- **Wyliczenie z SC (arytmetyka, nie nowy fakt):** P1 30 lat + 11 lat = ok. 41 (P2), 30 + 25 = ok. 55 (P3); wiek 70 dzis = 30 + 40 lat (napis P1 `SC L186` `"WARSZAWA. 40 LAT WCZEŚNIEJ."` [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”]). Beaty `BP2`/`BP3` sa zgodne z wyliczeniem; `A08` i `A02` nie.
- **Wplyw:** w P4 SC Dabrowskiego nie ma na ekranie (tylko nazwisko autora: `SC L879` `Autor: prof. Marek Dąbrowski, Uniwersytet Warszawski.`), wiec "cztery bloki" z `A02` nie ma pokrycia.
- **Stan:** wiek wyliczony z SC (30 / ok. 41 / ok. 55) jako wartosc robocza; brak pytania.

### RZ-09 — Ubior Dabrowskiego w P3: sweter akademicki vs garnitur (SREDNIA)
- **Wersja A:** `BP3 L13` `siwy, w swetrze akademickim`
- **Wersja B:** `A08 L94` `profesor — garnitur, zmęczony, zamknięty.`
- **Wplyw:** dwa rozne kostiumy w tej samej epoce; takze wlosy: `BP3 L13` "siwy" (w SC wlosy Dabrowskiego nie sa opisane).
- **Stan:** BRAK DANYCH w SC; decyzja: **Q-07**.

### RZ-10 — Wyglad Very w epokach (WYSOKA)
- **Wersja A (opisy ogolne):** `A02 L50` `Wysoka, siwa, krótko ostrzyżona.`; `A08 L85` `Jasne włosy, długie lub do ramion.`; `A08 L87` `Ciemniejsze włosy, może pierwsze siwe.`; `A08 L88` `Krótkie włosy, pierwsze siwe.`
- **Wersja B (beaty):** `BS8 L12` `jasna, krótsze siwe-blond włosy`; `BP1 L10` `Jasne włosy (luźno lub w kucyku)`; `BP3 L12` `Ciemny żakiet, włosy upięte.`; `BP4 L12` `jasna, krótkie włosy, szara bluzka akademicka`
- **Rzad 1:** `SC L188` `Vera -- 24 lata, jasna, nieśmiała pewność siebie` (slowo "jasna" niejednoznaczne: wlosy, cera czy sposob bycia); `SC L265` `VERA STRAND -- 64 lata -- stoi przy boksie laminarnym` (bez opisu wlosow).
- **Wplyw:** piec wizerunkow jednej postaci bez wspolnego arkusza; "dzis" siwa (A02) vs "siwe-blond" (BS8); P3: wlosy ciemniejsze (A08) vs upiete bez koloru (BP3) (AN3 R-12).
- **Stan:** BRAK DANYCH w SC; decyzja: **Q-05**.

### RZ-11 — Wiedza widza o relacji Vera-Aga (ECHO-020) a wskazowki wygladu Agi (KRYTYCZNA)
- **Wersja A (SC, materialy):** `SC L16` `Widz nie wie jeszcze, że Aga jest córką Very.`; `A02 L64` `Nie podkreślamy podobieństwa fizycznego.`
- **Wersja B (decyzja wlasciciela):** `DEC L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` (ECHO-020, 2026-11-27)
- **Wplyw:** wskazowki aktorskie i kadrowanie sa pisane pod wariant "widz nie wie"; ECHO-020 jest nowsza decyzja kanoniczna, ale zapis w scenariuszu dopiero osobnym tematem poprawek. Dotyczy tego, czy referencje Agi i Very maja miec wspolne cechy twarzy (AN3 R-48).
- **Stan:** obowiazuje ECHO-020 (rzad 2 nad materialami); sposob realizacji w obrazie: **Q-06**.

### RZ-12 — Jezyk Very i Agi: norweski vs angielski z akcentem vs polski (WYSOKA) [ZAMKNIETE ECHO-319: po polsku, bez napisow; norweski tylko szept w pierwszej scenie w laboratorium, ECHO-109; dotyczy tez sc. 10 i 13 — wersja A nizej to stan przed decyzja]
- **Wersja A (SC):** `SC L52` `Vera mówi po polsku przez cały E01 -- z wyraźnym norweskim akcentem.`; `SC L513` `AGA (po norwesku -- napisy polskie)`; `SC L639` `AGA (po polsku, naturalnie)`
- **Wersja B (beaty):** `BP2 L26` `Aga z mamą: po norwesku (napisy polskie). Aga z tatą: po angielsku.`; `BP3 L21` `mówione po angielsku z norweskim akcentem Very`
- **Wplyw:** jezyk kwestii decyduje o tekscie kwestii w prompcie (dla dialogu niechinskiego dostawca zaleca wskazac jezyk przed kwestia: `R002 L41`) i o glosie; norweskiego nie ma na liscie 11 jezykow mowy Seedance 2.5 (`R002 L23`), polski: BRAK DANYCH (`R002 L24`).
- **Stan:** BRAK DANYCH rozstrzygniecia; decyzja: **Q-08** (szczegoly glosow: PAKIET-004).

### RZ-13 — Drugi "Marek" w scenie 11 obok Marka Dabrowskiego (SREDNIA)
- **Wersja A:** `SC L1016` `I Marek też nie będzie. I Kacper powiedział, że...`
- **Wersja B:** `SC L45` `Prof. Marek Dąbrowski`
- **Wplyw:** to samo imie dla dwoch postaci (jedna tylko wspomniana); zmiana imienia kolegi z PSE to zmiana kwestii (G2).
- **Stan:** kanon dialogu bez zmian; pytanie jest w ANALIZA-003 (Q17), tu tylko odnotowane (AN3 R-59).

### RZ-14 — Wiek wicepremier Wolskiej (NISKA)
- **Wersja A:** `BW1 L14` `Wicepremier Wolska (kobieta, ok. 48 lat)`
- **Wersja B:** `PLAN L120` `Wolska** — Katarzyna ~58, wicepremier`
- **Rzad 1:** `SC L1151` `Za plecami premiera -- kobieta. Wicepremier Wolska.` (bez wieku); `SC L1153` `Kamera ani razu nie trafia na jej twarz z bliska.`
- **Wplyw:** w E01 twarz nie jest pokazywana z bliska, wiec wiek wplywa tylko na sylwetke i sposob stania.
- **Stan:** BRAK DANYCH w SC; decyzja kanoniczna D4 (PLAN) otwarta; Q-12.

### RZ-15 — Plecak i zolta teczka Karoliny w Scenie 1 (SREDNIA)
- **Wersja A:** `A02 L24` `Żółta teczka w plecaku (widzimy ją dopiero w E02/03 — ale noszona od zawsze).`
- **Wersja B:** `SC L72` `KAROLINA i MICHAŁ siedzą na murku przed budynkiem uczelni.` (w `SC L62-L123` brak slow "plecak", "torba", "teczka": 0 trafien); `UAF L25` `a GREEN jacket over a cream/light top.` (bez plecaka)
- **Wplyw:** plecak jest decyzja kostiumowa, nie faktem SC (`P002` sek. 7 poz. 10).
- **Stan:** BRAK DANYCH w SC; decyzja: **Q-13**.

### RZ-16 — Kostium Karoliny poza Scena 1 (SREDNIA)
- **Wersja A:** `UAF L25` `a GREEN jacket over a cream/light top.` (reguła Flow dla scen z Nowego Swiatu, pisana jak stala)
- **Wersja B:** `BS9 L13` `jasne włosy, bluza`; `BS10 L12` `jasne włosy, bluza, spodnie`; `BZD L13` `bluza, siedzi na podłodze pod oknem`
- **Wplyw:** zaden dokument nie mowi, co Karolina nosi w scenach 9, 10, 14 (rozne dni: T-6, T-5, T0).
- **Stan:** BRAK DANYCH w SC; decyzja: **Q-13**.

### RZ-17 — Piotr: zdjecie z noty scenariusza vs "pierwszy raz w E03" (SREDNIA)
- **Wersja A:** `SC L26` `Cliffhanger: Marta z żółtą`; `SC L27` `teczką i zdjęciem Piotra.`; `A05 L9` `w środku zdjęcie Piotra`
- **Wersja B:** `A08 L125` `Widzimy Piotra po raz pierwszy dopiero w E03.`
- **Wplyw:** zdjecie Piotra w teczce moze byc insertem z twarza albo bez; scena 14 (`SC L1200`) nie pokazuje teczki (AN3 R-28).
- **Stan:** BRAK DANYCH rozstrzygniecia; decyzja: **Q-14**.

### RZ-18 — Ubior prezenterki: marynarka navy / garsonka vs "ta sama bluzka" (NISKA)
- **Wersja A:** `BW10 L10` `marynarka w kolorze navy`; `A08 L53` `Prezenterka spokojna, profesjonalna, garsonka.`
- **Wersja B:** `SC L1144` `Prezenterka -- ta sama bluzka drugi dzień z rzędu.`
- **Wplyw:** w T-1 prezenterka ma byc w tym samym stroju co w T-10 (SC); beaty podaja marynarke, SC bluzke.
- **Stan:** SC mowi o bluzce i o tej samej osobie w obu wstawkach; szczegol kostiumu (BRAK DANYCH: kolor i to, czy bluzka jest pod marynarka; szukano: `SC L357-L365`, `SC L1144`, `BW10 L10`, `BW1 L11`); bez pytania kanonicznego — do ustalenia w karcie wstawek. **Konsekwencja w pliku:** opis bazowy i opisy obrazow ZR-17 (sekcja 8.17) NIE zamrazaja marynarki navy (rzad 4); uzywaja "plain blouse in a dark neutral colour" jako PROPOZYCJA REZYSERSKA z odnosnikiem do RZ-18, a marynarka z `BW10 L10` pozostaje opcja do decyzji w karcie wstawek.

### RZ-19 — Rzecznik czy rzeczniczka WHO (NISKA)
- **Wersja A:** `SC L1194` `RZECZNIK WHO (po angielsku -- napisy polskie)`
- **Wersja B:** `SC L1191` `Genewa. Konferencja prasowa WHO. Ta sama kobieta, co wcześniej`
- **Wplyw:** etykieta rodzaju meskiego, a osoba to kobieta (ta sama co na podium, `SC L1166`); AN1 E01-33. Dla wygladu: kobieta (SC).
- **Stan:** obowiazuje opis w didaskaliach (kobieta); etykieta bez zmian (G2).

### RZ-20 — Znacznik T Scen 1 i 2: brak w scenariuszu; "T-14" jest wyliczeniem (SREDNIA)
- **Wersja A (rzad 1, SC):** `SC L63` `EXT./INT. WARSZAWA -- RANEK, ZWYKŁY DZIEŃ` (Sc. 1) i `SC L127` `INT. CENTRUM DYSPOZYTORSKIE PSE, WARSZAWA -- TO SAMO RANO` (Sc. 2): oba naglowki bez znacznika T; pierwszy napis T w odcinku to `SC L289` `Napis: T MINUS 14 DNI` (Sc. 3); ogolnie `SC L12` `TOR A -- TERAŹNIEJSZOŚĆ: Warszawa i Oslo, T-14 do T=0.`
- **Wersja B (rzad 4):** `BS2 L3` `To samo rano co Scena 1 (T-14 pośrednio; brak markera ekranowego)`; `AN1T L9` `brak T; ranek` (Sc. 1) i `AN1 L362` (N-10) `sc. 1 i 2 nie mają oznaczenia T; nie wiadomo, czy są przed T-14 (sc. 3), czy tego samego dnia`.
- **Wplyw:** w tym pliku "T-14" przy Scenach 1 i 2 jest WYLICZENIEM ROBOCZYM (posrednia podstawa: `SC L12` i `BS2 L3`), a nie znacznikiem scenariusza; nie jest faktem kanonu i nie wplywa na opisy wygladu ani ubioru (kostiumy sa przypisane do scen, nie do dat). Gdy SC okaze sie liczyc inny dzien (np. T-15, wariant z `AN1 L362`), zmieni sie tylko etykieta daty w kartach postaci.
- **Stan:** BRAK DANYCH w SC; decyzja kanoniczna (os czasu, G3) nalezy do wlasciciela: **Q-16**.

### RZ-21 — Dlugosc ujecia K03: 3 s w planie Sceny 1 vs minimum klipu 4 s w Seedance 2.5 (SREDNIA)
- **Wersja A (rzad 4, plan Sceny 1):** `P002 L164` `K03 = 3 s`; `P002 L148` `Insert: sweter z dinozaurem`.
- **Wersja B (badania Seedance 2.5):** `R003 L66` `2.5: 4-30 s`.
- **Wplyw:** klip K03 (zblizenie swetra, KBP-07) nie moze trwac 3 s jako osobny klip Seedance 2.5; sciezki: klip co najmniej 4 s przyciety w montazu albo polaczenie z sasiednim klipem; kazda z nich zmienia plan klipow w `P002`, nie kanon SC.
- **Stan:** nie rozstrzygniete; decyzja produktowa: **Q-17**.

## 4. Karty postaci glownych (CH-01..CH-08)

Kazda karta ma: pola ogolne (imie, rola, wiek, twarz, wlosy, budowa, glos, gesty, relacje, ciaglosc) i tabele ubioru "co ma i czego NIE ma" osobno dla kazdej epoki i sceny. Kolumna "Oznaczenie": KANON-SC / MATERIAL-R4 / WG INSTRUKCJI / PROPOZYCJA REZYSERSKA / BRAK DANYCH (legenda: sekcja 0.2). Cytaty gestow pochodza z didaskaliow scenariusza (rzad 1). Szczegoly glosow, tempa mowy i jezyka w klipie nalezą do pliku PAKIET-004 (arkusze glosow); tu podano tylko to, co jest potrzebne do powiazania glosu z zestawem referencji (sekcja 9).

---

### 4.1 CH-01 Karolina Kowalska

| Pole | Wartosc | Zrodlo / oznaczenie |
|---|---|---|
| Imie i nazwisko | Karolina Kowalska | `SC L35` KANON-SC |
| Rola | `SC L35` `Córka Marty i Piotra. Studentka informatyki.` Dziewczyna Michala (`SC L36` `Chłopak Karoliny.`) | KANON-SC |
| Wiek | 19 lat; bez rozbieznosci miedzy zrodlami (`SC L35`, `BS5 L12`, `BS9 L13`, `BZD L13`) | KANON-SC |
| Sceny | 1 (murek; T-14 wyliczone, bez znacznika w SC: RZ-20), 5 (tylko glos z telefonu), wstawki T-7 i T-5 (ekran telefonu), 9 (salon Marty, T-6), 10 (pokoj, T-5), 14 (Zero Day, T0) | `SC L72`, `SC L388`, `SC L600-L603`, `SC L852-L857`, `SC L934`, `SC L981`, `SC L1178` |
| Twarz | rysy szczegolowe: BRAK DANYCH w SC (szukano: `SC L35`, `SC L62-L123`). Material: cieple, wyraziste spojrzenie, cera "warm olive-fair" (`F1 L72`, `F1 L75`); smiech "cala twarza" (`A02 L24`); w scenie 10 twarz skupiona, oczy suche (`BS10 L12`) | WG INSTRUKCJI / MATERIAL-R4; rysy: Q-09 |
| Wlosy | ciemnobrazowe, do ramion, luzno, lekka naturalna fala (instrukcja); jasne (charakterystyki) — **RZ-01, Q-01** | WG INSTRUKCJI (warunkowo) |
| Budowa i wzrost | BRAK DANYCH (SC, A02, beaty milcza). PROPOZYCJA REZYSERSKA: budowa typowa dla 19-latki, ta sama we wszystkich referencjach (parametry przy generowaniu referencji, Q-09) | BRAK DANYCH / PROPOZYCJA REZYSERSKA |
| Glos i mowa | po polsku (`SC L75-L117`); w klipie jezyk i strategia dialogow wg decyzji wlasciciela (`P002` P-2; PAKIET-004); glos Karoliny w scenie 5 jest glosem z telefonu, poza kadrem (`SC L388` `KAROLINA (cicho, jakby z knajpy)`) | KANON-SC; decyzja w PAKIET-004 |
| Gesty i ruch | `SC L87` `Karolina śmieje się głośno.`; `SC L92` `KAROLINA (patrzy na ekran)`; `SC L98` `KAROLINA (odbiera)`; `SC L110` `Karolina chowa telefon.`; `SC L119` `Karolina odwraca się raz jeszcze`; sc. 9: `SC L934` `Karolina na fotelu z telefonem.`, `SC L970` `Bierze widelec.`; sc. 10: `SC L981` `Karolina siedzi na podłodze pod oknem.`, `SC L982` `Telefon na kolanie, ekran ku górze.`, `SC L988` `Naciska jego numer.`, `SC L998` `Bierze sweter w dwie ręce.`, `SC L999` `Nie zakłada. Tylko trzyma.`; sc. 14: `SC L1178` `Karolina siedzi na podłodze pod oknem.`, `SC L1179` `Telefon w ręce. Czarny ekran.`. Ruch: lekki, zywy w scenie 1 (smiech); w scenach 9, 10, 14 nieruchoma, siedzaca | KANON-SC (didaskalia) |
| Relacje | corka Marty (telefon, salon), dziewczyna Michala (trzymanie za reke: `SC L87`), wielokrotnie tylko przez telefon | KANON-SC |
| Uwagi ciaglosci | gole dlonie bez obraczek i bizuterii (Scena 1); w filmie (v21, ECHO-146; w odcinku od ECHO-149) wtulona w Michala od K02 do wibracji telefonu, dlon na jego piersi; w insercie K03 gladzi sweter opuszkami LEWEJ dloni (nie szczypie); po wibracji wysuwa sie z objecia i siega po telefon; sweter Michala nigdy na niej (`SC L999`); telefon: lezy na murku/w dloni (Scena 1), na kolanie ekranem do gory (sc. 10), w dloni z czarnym ekranem (sc. 14); pozycja: Scena 1 po PRAWEJ stronie kadru (W-2); plecak: BRAK DANYCH (RZ-15, Q-13); strone kamery w scenach 9, 10, 14 zapisze karta sceny | patrz sekcje 2.1, 6 |

**Ubior "co ma i czego NIE ma" (Karolina):**

| Epoka / scena | Ma | NIE ma | Zrodlo | Oznaczenie |
|---|---|---|---|---|
| Sc. 1, rano, murek (T-14 wyliczone, RZ-20) (wszystkie klipy K02-K07) | zielona kurtka (oliwkowa do sredniej zieleni, lekko strukturalna) na kremowej/jasnej lekkiej koszulce; jasne spodnie lub dzinsy; wlosy ciemnobrazowe do ramion (Q-01); telefon (wibruje: `SC L90`) | zoltego swetra, dinozaura lub nadruku, obraczek (zadnych), bransoletek, bizuterii; torby/plecaka (BRAK DANYCH, Q-13); napisow na ubraniu | `UAF L25-L28`; `F1 L72-L75`; `SC L90` | WG INSTRUKCJI (warunkowo) |
| Sc. 5 (rozmowa Marta-Karolina, wstawka glosu) | w kadrze nie wystepuje (glos z telefonu) | twarzy, sylwetki i dloni w kadrze (Karolina slyszana tylko z telefonu Marty, poza kadrem) | `SC L388` | KANON-SC; obecnosc posrednia, sekcja 10 |
| Wstawki T-7 i T-5 (ekran telefonu, dlonie) | telefon w dloni; gole dlonie | obraczek, bizuterii | `SC L600-L603`; `SC L852-L857`; `UAF L27` | KANON-SC (zdarzenia) / WG INSTRUKCJI (dlonie) |
| Sc. 9, T-6, wieczor, salon Marty | bluza (kolor BRAK DANYCH); wlosy wg Q-01 (beat: "jasne") | zielonej kurtki (PROPOZYCJA REZYSERSKA: w domu bez kurtki); swetra Michala; obraczek | `BS9 L13`; `SC L934` | MATERIAL-R4 + PROPOZYCJA REZYSERSKA; Q-13 |
| Sc. 10, T-5, popoludnie, pokoj | bluza i spodnie (kolory BRAK DANYCH); w rekach sweter Michala; telefon | swetra Michala NA SOBIE (`SC L999`); obraczek; bizuterii | `BS10 L12`; `SC L998-L999` | MATERIAL-R4 / KANON-SC; Q-13 |
| Sc. 14, T0, mieszkanie, podloga pod oknem | bluza (BRAK DANYCH kolor); telefon z czarnym ekranem w dloni | swetra Michala NA SOBIE (sweter lezy na fotelu: `SC L1180`); obraczek | `BZD L13`; `SC L1178-L1180` | MATERIAL-R4 / KANON-SC; Q-13 |

---

### 4.2 CH-02 Michal Zawadzki

| Pole | Wartosc | Zrodlo / oznaczenie |
|---|---|---|
| Imie i nazwisko | Michal Zawadzki (nazwisko: RZ-03, Q-03) | `SC L36` KANON-SC |
| Rola | `SC L36` `Chłopak Karoliny. Zwykły, ciepły, żywy.` | KANON-SC |
| Wiek | 22 lata; zgodne w zrodlach | `SC L36` |
| Sceny | na ekranie tylko Scena 1 (T-14 wyliczone, RZ-20); potem obecnosc posrednia: sweter (sc. 10, 14), wiadomosci (T-7, T-5, sc. 10), numer niedostepny i poczta glosowa | `SC L72`; `SC L600-L602`; `SC L853-L857`; `SC L984-L988`; `SC L1180` |
| Twarz | lagodna, otwarta, nieironiczna; w `F1`: bez brody lub z bardzo lekkim zarostem; rysy szczegolowe BRAK DANYCH | `A02 L38`; `UAF L24`; `F1 L70`; MATERIAL-R4 |
| Wlosy | brazowe, srednia dlugosc (nieco za uszami), lekka naturalna fala | `UAF L24`; `F1 L69-L70`; MATERIAL-R4 (SC milczy) |
| Budowa i wzrost | BRAK DANYCH (SC, A02). PROPOZYCJA REZYSERSKA: ta sama sylwetka co w kadrach Sceny 1; wzrost wzgledem Karoliny: BRAK DANYCH (decyzja przy referencjach, Q-09) | BRAK DANYCH (zrodla milcza o budowie i wzroscie; szukano: `SC L36`, `A02 L34-L38`) |
| Glos i mowa | po polsku (`SC L79`, `SC L85`, `SC L96`, `SC L114`); glos ma byc powiazany z zestawem ZR-01 (sekcja 9) | KANON-SC |
| Gesty i ruch | `SC L78` `MICHAŁ (wzruszenie ramionami, bez wstydu)`; `SC L87` `Michał też. Bierze jej rękę.`; `SC L110` `Michał wstaje,`; `SC L111` `podaje jej rękę.`; `SC L120` `On rozkłada ręce.`. Ruch: otwarty, bez ironii, bez "grania"; `A02 L38` `Twarz otwarta, nieironiczna` | KANON-SC / MATERIAL-R4 |
| Relacje | chlopak Karoliny; mama kupila sweter (`SC L79` `Mama kupiła na świętego Mikołaja.`); tata w szpitalu (`SC L938` `Michał mówi, że jego tata jest w szpitalu od wczoraj.`) — mama i tata tylko wspomniani (CH-30) | KANON-SC |
| Uwagi ciaglosci | zawsze po LEWEJ stronie kadru w Scenie 1 (W-2); jeden sweter, naszywka dinozaura w okularach z przodu i taka sama na plecach (ECHO-089/090; RZ-02); w filmie (v21, ECHO-146; w odcinku od ECHO-149) od K02 do wibracji telefonu obejmuje Karoline lewym ramieniem, po smiechu bierze ja za reke; po Scenie 1 nie wraca na ekran: sweter na krzesle (sc. 10, `SC L993`) i na fotelu (sc. 14, `SC L1180`) — **mebel i pomieszczenie: BRAK DANYCH rozstrzygniecia (AN3 R-13)** | patrz sekcje 2.2, 10 |

**Ubior "co ma i czego NIE ma" (Michal):**

| Epoka / scena | Ma | NIE ma | Zrodlo | Oznaczenie |
|---|---|---|---|---|
| Sc. 1, rano, murek (T-14 wyliczone, RZ-20) (K02-K07) | jasnozolty sweter z nadrukiem dinozaura w okularach (jeden, na srodku piersi); wlosy brazowe srednie; spodnie/obuwie: BRAK DANYCH | drugiego dinozaura, innego nadruku, wzoru powtarzalnego, plaszcza/kurtki (BRAK DANYCH, PROPOZYCJA REZYSERSKA: bez wierzchniego okrycia, bo sweter jest kostiumem: `A02 L38`) | `SC L73`; `UAF L22-L24`; `F1 L63-L70` | KANON-SC (sweter) / MATERIAL-R4 (reszta) |
| Sc. 10 i 14 (nieobecny) | sweter lezy (krzeslo sc. 10 / fotel sc. 14); wiadomosci na ekranie telefonu Karoliny | Michala w kadrze | `SC L993-L996`; `SC L1180-L1181` | KANON-SC; obecnosc posrednia, sekcja 10 |

---

### 4.3 CH-03 Dr Marta Kowalska

| Pole | Wartosc | Zrodlo / oznaczenie |
|---|---|---|
| Imie i nazwisko | Dr Marta Kowalska | `SC L33` KANON-SC |
| Rola | `SC L33` `Analityczka sieci PSE.`; `SC L34` `Żona Piotra Kowalskiego -- astronauty Ares IV.`; matka Karoliny (`SC L35`) | KANON-SC; RZ-05 |
| Wiek | 38 lat; zgodne w zrodlach (`SC L33`, `A02 L7`, `BS2 L10`) | KANON-SC |
| Sceny | 1 (tylko glos z telefonu), 2, 5, 6, 9, 11, 14 | `SC L101`, `SC L134`, `SC L373`, `SC L547`, `SC L934`, `SC L1011`, `SC L1200` |
| Twarz | skupiona, szybka — "ktos kto przetwarza informacje caly czas"; rysy szczegolowe BRAK DANYCH | `A02 L10` MATERIAL-R4 |
| Wlosy | ciemne, do ramion, spiete z tylu niedbale ("priorytet, nie zadbanie") | `A02 L10`; `BS2 L10`; MATERIAL-R4 (zgodne) |
| Budowa i wzrost | sredni wzrost (`A02 L10`); budowa BRAK DANYCH | MATERIAL-R4 / BRAK DANYCH |
| Glos i mowa | po polsku; w scenie 1 glos z telefonu, poza kadrem, "slychac, ze jest w pospiechu" (`SC L101`); w scenie 5 "innym glosem -- troche cieplejszym i bardziej skupionym naraz" (`SC L400-L401`) | KANON-SC; probke glosu przypisuje PAKIET-004 |
| Gesty i ruch | `SC L134` `MARTA wchodzi z kawą i plecakiem, już przy wejściu czyta raport`; `SC L140` `MARTA (siadając, nie odrywając wzroku od tabletu)`; `SC L152` `Marta kiwa głową.`; `SC L158` `Marta odkłada teczkę do szafy.`; `SC L385` `MARTA (odbiera, miękko)`; `SC L410` `Marta patrzy przez chwilę przed siebie.`; `SC L415` `Marta odblokowuje`; `SC L550` `Jej twarz się nie zmienia`; `SC L582` `Tylko raz -- przez jedną sekundę -- patrzy na szafę`; `SC L1032` `Marta siada przy konsoli Tomka.`; `SC L1044` `Marta sprawdza telefon przez sekundę -- instynkt.`; `SC L1205` `Marta podnosi głowę. Patrzy na mapę.`. Ruch: szybki, funkcjonalny, bez demonstrowania kompetencji (`A02 L12`); w scenie 14 siedzi sama, nieruchoma | KANON-SC (didaskalia) |
| Relacje | zona Piotra (nieobecny), matka Karoliny, przelozona Tomka (`SC L44`), pisze do Agi (`SC L416-L418`: `"Aga, jutro możesz pogadać?`; kim jest dla niej Aga: BRAK DANYCH w SC; `SC L164` `ta koleżanka Agi Bryk ze studiów`) | KANON-SC |
| Uwagi ciaglosci | zolta teczka: lezy na biurku zakryta papierami (sc. 2), potem schowana do tej samej szafy (`A08 L39`), szafa widoczna w tle w scenach 2, 6, 14; tablet, kawa, plecak w sc. 2 (`SC L134`); sluchawki na uszach w sc. 5 (`SC L373`); drugi telefon (prywatny) w sc. 5 (`SC L415-L416`); okulary na glowie (`A02 L10`, nie w beatach); pozostale kostiumy: RZ-04, Q-04 | `A08 L39`; `SC L154-L158` |

**Ubior "co ma i czego NIE ma" (Marta):**

| Epoka / scena | Ma | NIE ma | Zrodlo | Oznaczenie |
|---|---|---|---|---|
| Sc. 1 (T-14 wyliczone, RZ-20) | w kadrze nie wystepuje (glos z telefonu) | twarzy, sylwetki i dloni w kadrze (Marta slyszana tylko przez telefon: `SC L101`) | `SC L101` | KANON-SC; obecnosc posrednia |
| Sc. 2 (PSE rano; T-14 wyliczone, RZ-20) | wariant A: ciemne spodnie, bluza firmowa PSE, plecak, okulary do czytania na glowie; wariant B: ciemna marynarka, koszula; w obu: kawa, tablet, plecak na ramieniu, wlosy spiete | w kadrze Sceny 2 obu wariantow naraz; mundur | `A02 L10`; `BS2 L10`; `SC L134` | MATERIAL-R4, RZ-04, Q-04 |
| Sc. 5 i 6 (T-9, PSE popoludnie) | marynarka (beaty); sluchawki na uszach (sc. 5); w sc. 6 telefon wewnetrzny | okularow (beaty nie maja) | `BS5 L10`; `BS6 L10`; `SC L373` | MATERIAL-R4, Q-04 |
| Sc. 9 (T-6, salon, wieczor) | domowe ubranie: sweter, spodnie; wlosy ciemne | stroju PSE | `BS9 L12`; `SC L934` | MATERIAL-R4 |
| Sc. 11 (T-4, PSE rano) | "mundur/stroj PSE", wlosy ciemne upiete | zalozenia, ze ktos "da rade" w pytaniu (to charakter, nie kostium) | `BS11 L12` | MATERIAL-R4, Q-04 |
| Sc. 14 (T0, PSE) | stroj PSE, wlosy ciemne; siedzi sama przy glownej konsoli | towarzystwa wiecej niz dwie kobiety przy konsolach: `SC L1171` `Marta i dwie kobiety przy konsolach.` | `BZD L12`; `SC L1171` | MATERIAL-R4 / KANON-SC |

---

### 4.4 CH-04 Tomek Wisniewski

| Pole | Wartosc | Zrodlo / oznaczenie |
|---|---|---|
| Imie i nazwisko | Tomek Wisniewski | `SC L44` KANON-SC |
| Rola | `SC L44` `Podwładny Marty w PSE.` | KANON-SC |
| Wiek | 35 lat | `SC L44` |
| Sceny | 2, 6; w scenie 11 nieobecny (puste stanowisko; zona z goraczka: `SC L1015`) | `SC L135`, `SC L565`, `SC L1011-L1015` |
| Twarz | "nieco zmeczony dyzurem"; rysy szczegolowe BRAK DANYCH | `A02 L88` MATERIAL-R4 |
| Wlosy | kasztanowe | `BS2 L11` MATERIAL-R4 |
| Budowa i wzrost | przecietna budowa (wzrost BRAK DANYCH) | `BS2 L11` MATERIAL-R4 |
| Glos i mowa | po polsku; kwestie: `SC L138`, `SC L144`, `SC L150`, `SC L168`, `SC L566`, `SC L575` | KANON-SC |
| Gesty i ruch | `SC L135` `TOMEK kiwa głową w jej stronę.`; `SC L167` `TOMEK (nie rozumiejąc pytania)`; `SC L563` `Tomek podchodzi.`; stoi przy swoim stanowisku i przy mapie sieci (`SC L134-L135`, `SC L538`) | KANON-SC |
| Relacje | podwladny Marty, "pracuje z Marta od lat i rozumie jej skroty" (`A02 L88`) | KANON-SC / MATERIAL-R4 |
| Uwagi ciaglosci | to samo nazwisko co Michal wg `A02` (RZ-03); jego stanowisko w scenie 11 jest "puste" i Marta siada przy jego konsoli (`SC L1032`); kolor koszuli BRAK DANYCH (zrodla milcza; szukano: `BS2 L11`, `BS6 L11`, `A02 L88`) | `A02 L34`; `SC L1009-L1015`, `SC L1032` |

**Ubior "co ma i czego NIE ma" (Tomek):**

| Epoka / scena | Ma | NIE ma | Zrodlo | Oznaczenie |
|---|---|---|---|---|
| Sc. 2 (PSE; T-14 wyliczone, RZ-20) | koszula z podwinietymi rekawami; kawa | marynarki, stroju firmowego Marty | `BS2 L11`; `A02 L88` | MATERIAL-R4 |
| Sc. 6 (T-9, PSE popoludnie) | koszula z podwinietymi rekawami; przy mapie sieci | marynarki (w `BS6 L10` marynarke ma Marta, nie Tomek; PROPOZYCJA REZYSERSKA: bez marynarki jak w sc. 2) | `BS6 L11` | MATERIAL-R4 |
| Sc. 11 (T-4) | w kadrze nie wystepuje (puste stanowisko) | Tomka w kadrze | `SC L1011-L1015` | KANON-SC; obecnosc posrednia |

---

### 4.5 CH-05 Prof. Vera Strand (5 wariantow wygladu)

| Pole | Wartosc | Zrodlo / oznaczenie |
|---|---|---|
| Imie i nazwisko | Prof. Vera Strand | `SC L37` KANON-SC |
| Rola | `SC L37` `Norweska wirusolog.`; `SC L38` `Twórczyni wirusa Y. Tylko ona wie.`; byla zona Marka (`SC L45`), matka Agi (`SC L40`) | KANON-SC |
| Wiek w epokach | P1: 24 (`SC L183`); P2: ok. 35 (`SC L429`); P3: ok. 49 (`SC L613`); P4: ok. 52 (`SC L867`); dzis: 64 (`SC L37`, `SC L265`). Rozbieznosci wieku w notach: RZ-06 (28 i 46 w `A08`), RZ-07 (P4) | KANON-SC; obowiazuje SC |
| Sceny | dzis: 3 (BSL-4 Oslo, T-14), 8 (mieszkanie Oslo, T-8), 14 (hotel Oslo, T0); przeszlosc: P1, P2, P3, P4 | `SC L265`, `SC L807`, `SC L1183` |
| Twarz | dzis: "twarz bez kompromisow, bez makijazu, bez bizuterii"; P1: nieśmiała pewnosc siebie; rysy szczegolowe BRAK DANYCH. Wymog ciaglosci: 24-letnia i 64-letnia Vera "musza byc rozpoznawalnie ta sama osoba" | `A02 L50`; `SC L188`; `A02 L56` MATERIAL-R4 |
| Wlosy | P1: jasne, luzno lub w kucyku, dlugie do ramion (beat, nota); P2: wlosy spiete luzniej / krotsze; P3: ciemniejsze z pierwsza siwizna albo "upiete" (sprzecznosc); P4: krotkie, pierwsze siwe; dzis: siwe, krotko ostrzyzone (A02) lub siwe-blond krotsze (BS8) — **RZ-10, Q-05** | MATERIAL-R4 (SC milczy poza "jasna" w P1: `SC L188`) |
| Budowa i wzrost | dzis: wysoka (`A02 L50`); P1: szczupla (`BP1 L10`); reszta BRAK DANYCH | MATERIAL-R4 |
| Glos i mowa | wg noty jezykowej: po polsku z wyraznym norweskim akcentem przez caly E01 (dobry polski: ojciec z Polski i nauka przed wyjazdem, ECHO-147); w P1 mniej plynny, w P2 "prawie bez akcentu"; norweski tylko szept w pierwszej scenie w laboratorium (`SC L281`, ECHO-109); w P4 „Moje.” po polsku (`SC L900`; ECHO-319, bylo: po norwesku); jezyk w klipie: po polsku (ECHO-319; dawniej RZ-12, Q-08) | `SC L52-L56`; `SC L432`; `SC L281`; `SC L900` KANON-SC |
| Gesty i ruch | sc. 3: `SC L268` `Vera patrzy na nią długo.`; `SC L277` `Dokładnie. Bez pośpiechu.`; `SC L279` `Wraca do boksu.`; P1: `SC L202` `Idzie. Zatrzymuje się przed drzwiami. Puka.`; `SC L253` `Wyjmuje notatnik.`; P2: `SC L440` `VERA (wskazując na równanie)`; `SC L505` `VERA (miesza coś na kuchence)`; P3: `SC L619` `Vera idzie z teczką.`; `SC L629` `Równym krokiem.`; `SC L667` `Nie pije jej.`; `SC L707` `metodycznie.`; sc. 8: `SC L821` `Chowa pod innymi papierami.`; `SC L828` `Kciuk przy przycisku. Nie naciska.`; P4: `SC L893` `Zamyka laptopa.`; sc. 14: `SC L1184` `Absolutna, zimna pustka.`; `SC L1222` `Patrzy na własne dłonie.`. Ruch: precyzyjny, ekonomiczny, bez gestykulacji (`A02 L50`; `BS3 L10` `Ruchy spokojne, precyzyjne`) | KANON-SC / MATERIAL-R4 |
| Relacje | byla zona Marka; matka Agi (ECHO-020: widz wie od E01; Aga jeszcze nie — w E01 nie ma wspolnej sceny Very i doroslej Agi: `SC L56`); w P2 i P3 wspolne sceny z mala i 19-letnia Aga | KANON-SC; DECYZJA-ECHO-020 |
| Pochodzenie i rodzina | **ojciec Very pochodzi z Polski** (kanon od 2026-12-07); przed wyjazdem do Polski uczyla sie polskiego — stad dobry polski w P1 mimo akcentu. Kwestia w sc. 5 (dawny P1): „Uczyłam się przed wyjazdem. Poza tym mój tata pochodzi z Polski.” Matka Very: BRAK DANYCH | DECYZJA-ECHO-147; KANON-SC (scenariusz E01 sc. 5 po ECHO-147) |
| Uwagi ciaglosci | rozpoznawalnosc miedzy wiekami (osobne zestawy ZR, W-3); bez bizuterii dzis (`A02 L50`); rekwizyty wiazace epoki: zolta karteczka (sc. 3), wydruk z przypisem (sc. 8), artykul (P4), tablica "Adam" (sc. 3 i P4), telefon z kontaktem "Aga" (sc. 8); wiek P2 i P3 wg SC, nie wg `A08` | patrz sekcje 8, 9 |

**Ubior "co ma i czego NIE ma" (Vera):**

| Epoka / scena | Ma | NIE ma | Zrodlo | Oznaczenie |
|---|---|---|---|---|
| P1 (24 l., korytarz UW i gabinet; "40 lat wczesniej") | skromny strój studencki, duzy plecak, mapa kampusu w reku, wlosy jasne luzno lub kucyk; notatnik. W filmie (sc. 5, ECHO-138..140): dlugie proste jasne blond wlosy rozpuszczone, oliwkowo-szary sweter, ciemne spodnie, plaskie ciemne buty, duzy ciemny plecak na obu ramionach; zlozona mapa w LEWEJ rece; stoi az do UJ3-19 | bizuterii (BRAK DANYCH w SC; PROPOZYCJA REZYSERSKA: bez bizuterii jak dzis), napisu w obrazie (tekst ekranowy `SC L186`: realizacja poza ta biblia, AN3 Q14) | `SC L190`; `BP1 L10`; `A08 L85` | KANON-SC (plecak, mapa) / MATERIAL-R4 |
| P2 (ok. 35 l., lab UW i mieszkanie; "ok. 11 lat po przyjezdzie") | ciemne ubranie robocze, wlosy spiete luzniej, "podobna do P1 ale pewniejsza"; w kuchni lyzka w reku | plecaka studenckiego z P1 | `BP2 L10`; `A08 L86`; `SC L432`, `SC L525` | MATERIAL-R4; wiek wg SC |
| P3 (ok. 49 l., korytarz, kuchnia, gabinet; "ok. 25 lat po przyjezdzie") | ciemny zakiet, wlosy upiete (lub ciemniejsze z pierwsza siwizna); teczka w rece na korytarzu; w gabinecie pakuje pudelka (dwa pudelka i walizka: `SC L760`) | koloru wlosow zdecydowanego w SC | `BP3 L12`; `A08 L87`; `SC L619` | MATERIAL-R4, RZ-10, Q-05 |
| P4 (ok. 52 l., Oslo; "dwa lata po wyjezdzie") | szara bluzka akademicka, krotkie wlosy, pierwsze siwe; laptop | luksusu ("bardziej ascetyczna niz w Polsce") | `BP4 L12`; `A08 L88` | MATERIAL-R4 |
| Dzis, sc. 3 (T-14, BSL-4 Oslo) | kombinezon P3 (pelna ochrona), siwe krotkie wlosy (pod kapturem/wizjerem); zolta karteczka w kieszeni | makijazu, bizuterii | `SC L266`; `SC L276`; `A02 L50` | KANON-SC (kombinezon, karteczka) |
| Dzis, sc. 8 (T-8, mieszkanie Oslo, wieczor) | luzny szary sweter domowy, siwe-blond krotsze wlosy (beat); laptop, wydruki, telefon | kombinezonu | `BS8 L12`; `SC L812-L830` | MATERIAL-R4, Q-05 |
| Dzis, sc. 14 (T0, anonimowy hotel Oslo) | ubranie: BRAK DANYCH (SC L1183-L1184 opisuje tylko twarz i dlonie); w kadrze telewizor, potem wylaczony; dlonie w zblizeniu | kombinezonu BSL-4 (sc. 3); makijazu i bizuterii (`A02 L50` dotyczy Very dzis; PROPOZYCJA REZYSERSKA: bez bizuterii) | `SC L1183-L1184`; `SC L1221-L1222` | BRAK DANYCH; Q-05 |

---

### 4.6 CH-06 Prof. Marek Dabrowski (3 warianty wygladu)

| Pole | Wartosc | Zrodlo / oznaczenie |
|---|---|---|
| Imie i nazwisko | Prof. Marek Dabrowski (w P1 "Doktorem. Jeszcze nie profesorem." `SC L218`) | `SC L45` KANON-SC |
| Rola | `SC L45` `Polski wirusolog, UW.`; `SC L45` `Były mąż Very,`; `SC L46` `ojciec Agi.`; `SC L47` `umiera poza kadrem w Zero Day.` | KANON-SC; smierc poza kadrem (bez wizerunku, E01-12) |
| Wiek w epokach | P1: 30 (`SC L204`); P2: ok. 41 i P3: ok. 55 — wyliczone z SC (`SC L204`, `SC L431`, `SC L615`; RZ-08); dzis: 70 (`SC L45`), nie pokazywany | KANON-SC / wyliczenie |
| Sceny | P1 (gabinet), P2 (laboratorium, kuchnia mieszkania), P3 (gabinet przez szpare w drzwiach, kuchnia noca); P4 i teraznosc: nie ma na ekranie (tylko nazwisko na wydruku i artykule) | `SC L204`, `SC L434`, `SC L622`, `SC L672`; `SC L818`, `SC L879` |
| Twarz | P1: otwarta/roztargniona, patrzy uwaznie; chwila zaskoczenia ("zapomnial, ze ktos mial przyjsc"); P3: "wciaz przystojny, zmeczony"; rysy szczegolowe BRAK DANYCH | `A02 L98`; `SC L205-L206`; `BP3 L13` MATERIAL-R4 |
| Wlosy | P1: BRAK DANYCH (nieogolony: `SC L204`); P3: siwy (`BP3 L13`); P2: BRAK DANYCH. PROPOZYCJA REZYSERSKA: kolor wlosow ustalic razem z Vera w jednej tabeli epok (Q-05, Q-07) | MATERIAL-R4 / BRAK DANYCH |
| Budowa i wzrost | BRAK DANYCH (SC, A02, beaty). PROPOZYCJA REZYSERSKA: wzrost wzgledem Very (wysoka) i Agi — decyzja przy referencjach (Q-09) | BRAK DANYCH (zrodla milcza o budowie i wzroscie; szukano: `SC L45-L47`, `A02 L98`, beaty P1-P3) |
| Glos i mowa | po polsku (`SC L218`, `SC L522` `DĄBROWSKI (po polsku, bierze ją na ręce)`); do Agi "Pappa" (`SC L514`); beaty: kwestie angielskie (`BP2 L26`); polski glos w montazu wg decyzji | KANON-SC |
| Gesty i ruch | P1: `SC L204` `Otwiera MAREK DĄBROWSKI`; `SC L224` `DĄBROWSKI (zagarniając ze stołu miejsce)`; `SC L247` `Dąbrowski kiwa głową.`; P2: `SC L435` `On pisze, ona poprawia, on kiwa głową.`; `SC L483` `Marek wstaje. Zbiera papiery.`; `SC L502` `DĄBROWSKI (nie odrywając wzroku od papieru)`; `SC L522` `bierze ją na ręce`; P3: `SC L625` `Jego ręka na jej ramieniu.`; `SC L678` `Marek stoi przy zlewie. Nie odwraca się od razu.`; `SC L686` `Marek odwraca się. Patrzy na nią.`; `SC L700` `Patrzy przez okno.` Ruch: roztargniony, nieformalny (P1), ugruntowany (P2), zmeczony, zamkniety (P3) | KANON-SC / MATERIAL-R4 |
| Relacje | Vera (doktorantka -> wspolpracowniczka -> zona -> zdrada -> byla zona), Aga (ojciec; "Pappa"), doktorantka (P3, ok. 27 l.); "Kaska" (`SC L676`) — kim jest, BRAK DANYCH | KANON-SC |
| Uwagi ciaglosci | w P4 nie ma na ekranie (RZ-08); smierc w Zero Day poza kadrem — bez referencji do generowania; "mąż" w SC L45 jest "byly maz" | `SC L45-L47` |

**Ubior "co ma i czego NIE ma" (Dabrowski):**

| Epoka / scena | Ma | NIE ma | Zrodlo | Oznaczenie |
|---|---|---|---|---|
| P1 (30 l., gabinet UW) | za duza bluza, kawa w reku, nieogolony | garnituru, krawata, okularow (BRAK DANYCH, PROPOZYCJA REZYSERSKA: bez okularow, bo zadne zrodlo ich nie wymienia) | `SC L204`; `A02 L98` | KANON-SC |
| P2 (ok. 41 l., lab i kuchnia) | koszula robocza z podwinietymi rekawami; w kuchni czyta papier, potem bierze Age na rece | bluzy z P1 (beat: "mniej roztrzepany") | `BP2 L11`; `A08 L93`; `SC L502-L522` | MATERIAL-R4 |
| P3 (ok. 55 l., gabinet, kuchnia nocna) | wariant A: sweter akademicki, siwe wlosy; wariant B: garnitur — RZ-09 (Q-07) | obu wariantow naraz | `BP3 L13`; `A08 L94` | MATERIAL-R4, RZ-09, Q-07 |

---

### 4.7 CH-07 Dr Aga Bryk z d. Strand (3 warianty wygladu)

| Pole | Wartosc | Zrodlo / oznaczenie |
|---|---|---|
| Imie i nazwisko | Dr Aga Bryk z d. Strand (nazwisko panienskie = nazwisko Very, `SC L37`) | `SC L39` KANON-SC |
| Rola | `SC L39` `Doktor chorób zakaźnych, Szpital Bielański.`; `SC L40` `Żona Pawła. Matka dwóch córek. Córka Very.` | KANON-SC; ECHO-020 (widz wie od E01) |
| Wiek w epokach | mala: "moze 4-5 lat" (`SC L511`); 19 lat (`SC L636`); dzis 34 (`SC L39`); bez rozbieznosci wieku w zrodlach | KANON-SC |
| Sceny | dzis: 4, 7, 12, 13, 14 + zdjecie profilowe w telefonie Very (sc. 8); przeszlosc: P2 (mala), P3 (19 l.) | `SC L298`, `SC L775`, `SC L1054`, `SC L1110`, `SC L1175`, `SC L824`, `SC L511`, `SC L636` |
| Twarz | dzis: skupiona, kliniczna ("rozpoznawanie anomalii", nie strach); w sc. 13 oczy suche, "za zmeczona na placz"; podobna do Very (A02), ale zasada "nie podkreslamy podobienstwa" koliduje z ECHO-020 (RZ-11, Q-06); rysy szczegolowe BRAK DANYCH | `SC L337-L338`; `SC L1110-L1111`; `A02 L64` |
| Wlosy | dzis: krotkie (`SC L299` `Krótkie włosy, twarz skupiona, krok pewny.`), ciemne (beaty: `BS4 L10`, `BS7 L12`, `BS12 L12`); 19 l.: krotkie ciemne (`BP3 L15`); mala: BRAK DANYCH | KANON-SC (krotkie) / MATERIAL-R4 (ciemne) |
| Budowa i wzrost | BRAK DANYCH (SC, A02); "krok pewny" (`SC L299`); 19 l.: "energiczna" (`BP3 L15`); mala: BRAK DANYCH (dziecko 4-5 lat) | KANON-SC / MATERIAL-R4 |
| Glos i mowa | po polsku w pracy i w P3 (`SC L639`); z Vera po polsku, bez napisow, takze w gabinecie w P3 (`SC L711`; ECHO-319, bylo: po norwesku z napisami; nota `SC L56` o braku wspolnej sceny usunieta z SC); do taty po polsku; jezyk w klipie: po polsku (ECHO-319; dawniej RZ-12, Q-08) | KANON-SC |
| Gesty i ruch | dzis: `SC L298` `AGA BRYK idzie korytarzem z wynikami, czyta w ruchu.`; `SC L306` `AGA (też nie zatrzymując się)`; `SC L336` `Palcem w rękawiczce przesuwa wzdłuż`; `SC L793` `Siedzi bez ruchu.`; `SC L798` `Aga kładzie dłoń na szybie.`; `SC L1054` `Trzyma go za rękę.`; `SC L1102` `Aga ściska jego rękę. Mocniej niż trzeba.`; `SC L1133` `Aga wstaje. Prostuje się.`; `SC L1175` `Szpital. Aga biegnie korytarzem.`; `SC L1215` `Ręce się nie trzęsą.`; mala: `SC L511` `wybiega do kuchni.`, `SC L525` `Aga się śmieje.`; 19 l.: `SC L637` `odrzuca plecak przy drzwiach`; `SC L645` `Aga podgrzewa. Siada przy stole.`; `SC L709` `AGA stoi w drzwiach. Patrzy.`; `SC L731` `Siada na krześle przy biurku.` | KANON-SC |
| Relacje | corka Very i Marka; zona Pawla; matka dwoch corek (nigdy na ekranie, tylko zdjecie; imiona BRAK DANYCH); `SC L1079` `Dziewczynki są u twojej mamy sąsiadki?` (czyja mama: AN1 E01-14); Marta pisze do niej (`SC L416`); pielegniarka Joanna | KANON-SC |
| Uwagi ciaglosci | rodzina: wzajemne podobienstwo Very i Agi — Q-06; kitel i identyfikator, stetoskop (A02); rekawiczki w sc. 4; obraczka: BRAK DANYCH (Q-11); jej zdjecie profilowe w telefonie Very: Aga z dwiema malymi dziewczynkami, "w parku, slonce" (`SC L824-L825`) | patrz sekcje 8, 10 |

**Ubior "co ma i czego NIE ma" (Aga):**

| Epoka / scena | Ma | NIE ma | Zrodlo | Oznaczenie |
|---|---|---|---|---|
| P2 (mala, 4-5 l., mieszkanie, kuchnia) | ubranie dziecka (BRAK DANYCH; PROPOZYCJA REZYSERSKA: zwykle domowe ubranie dziecka, bez napisow i logo); krzeselko dzieciece w kuchni (`SC L498`) | doroslych cech, bizuterii | `SC L498`; `SC L511` | BRAK DANYCH / PROPOZYCJA REZYSERSKA; Q-10 |
| P3 (19 l., kuchnia wieczor, pakowanie) | plecak (odrzucony przy drzwiach), krotkie ciemne wlosy, ubranie mlodej kobiety (BRAK DANYCH kolor) | kitla lekarskiego | `SC L637`; `BP3 L15` | KANON-SC (plecak) / MATERIAL-R4 |
| Dzis, sc. 4 (T-9, oddzial, rano) | fartuch lekarski, identyfikator, stetoskop, wyniki w rece, rekawiczki przy pacjencie, krotkie ciemne wlosy | zielonego fartucha chirurga (nosi go Pawel) | `A02 L64`; `BS4 L10`; `SC L298`, `SC L336` | MATERIAL-R4 + KANON-SC |
| Dzis, sc. 7 (T-7, wideokonferencja, wieczor) | bialy kitel, krotkie ciemne wlosy | zielonego fartucha chirurga (nosi go Pawel, `BS7 L15`) | `BS7 L12` | MATERIAL-R4 |
| Dzis, sc. 12 (T-2, OIT, noc) | bialy kitel, siedzi przy lozku, trzyma Pawla za reke; obraczka BRAK DANYCH | zielonego fartucha chirurga i stroju pacjenta (pacjentem jest Pawel); obraczki dopisanej bez decyzji Q-11 | `BS12 L12`; `SC L1054` | MATERIAL-R4; Q-11 |
| Dzis, sc. 13 (T-1, korytarz, swit) | siedzi na krzesle przy scianie; ubior: BRAK DANYCH (PROPOZYCJA REZYSERSKA: ten sam kitel co w sc. 12) | stroju innego niz w sc. 12 bez uzasadnienia w SC; obraczki dopisanej bez decyzji Q-11 | `SC L1110` | BRAK DANYCH / PROPOZYCJA REZYSERSKA |
| Dzis, sc. 14 (T0, szpital i laboratorium) | kitel (biegnie korytarzem); potem przy stole w laboratorium przy ekranie z dwiema sekwencjami; wlosy ciemne krotkie | zielonego fartucha chirurga; obraczki dopisanej bez decyzji Q-11 | `BZD L14`; `SC L1175`, `SC L1213-L1216` | MATERIAL-R4 / KANON-SC |

---

### 4.8 CH-08 Dr Pawel Bryk

| Pole | Wartosc | Zrodlo / oznaczenie |
|---|---|---|
| Imie i nazwisko | Dr Pawel Bryk | `SC L42` KANON-SC |
| Rola | `SC L42` `Chirurg, Szpital Bielański.`; `SC L43` `Umrze w tym odcinku.`; mąz Agi | KANON-SC |
| Wiek | 38 lat; zgodne w zrodlach | `SC L42` |
| Sceny | 4 (korytarz z grupa studentow), 7 (przez szybe na korytarzu, zywy), 12 (OIT, noc); smierc poza kadrem miedzy sc. 12 a 13 (`SC L1119` `O czwartej czternaście.`) | `SC L300`, `SC L795-L796`, `SC L1052` |
| Twarz | cieply, spokojny, "ktos kto tlumaczy i lubi tlumaczyc"; w sc. 12 gorączka widoczna na twarzy; zarys brody (beat); rysy szczegolowe BRAK DANYCH | `A02 L76`; `BS4 L11`; `BS12 L13` MATERIAL-R4 |
| Wlosy | ciemne | `BS4 L11`; `BS7 L15` MATERIAL-R4 |
| Budowa i wzrost | wysoki | `A02 L76`; `BS4 L11` MATERIAL-R4 |
| Glos i mowa | po polsku (`SC L304`, `SC L310`, `SC L1058`); w sc. 12 "glos, ktory goraczka juz troche zmienila" | KANON-SC |
| Gesty i ruch | `SC L300` `PAWEŁ, chirurg, z grupą studentów.`; `SC L303` `PAWEŁ (nie zatrzymując się)`; `SC L796` `Żywy. Rozmawia z rezydentką, gestykuluje, tłumaczy.`; `SC L1052` `Paweł na łóżku. Monitor. Gorączka wysoka.`; `SC L1057` `PAWEŁ (głosem, który gorączka już trochę zmieniła)`; `SC L1087` `Zamyka oczy.`. Ruch: w biegu, rozmowny (sc. 4, 7); nieruchomy, oddycha ciezko (sc. 12) | KANON-SC |
| Relacje | maz Agi; kolega z oddzialu szpitala (sc. 4 i 7); w sc. 12 pyta o dziewczynki (`SC L1079`); ojcostwo corek Agi nie jest zapisane wprost w SC: BRAK DANYCH | KANON-SC |
| Uwagi ciaglosci | zielony fartuch chirurga (sc. 4, 7); w sc. 12 lozko OIT, wenflon, kroplowka, kabel monitora (`A08 L68-L69`); "ostatni kadr Pawla to splecione dlonie z Aga" (`A08 L75`), smierci nie pokazujemy; obraczka BRAK DANYCH (Q-11) | patrz sekcja 10 |

**Ubior "co ma i czego NIE ma" (Pawel):**

| Epoka / scena | Ma | NIE ma | Zrodlo | Oznaczenie |
|---|---|---|---|---|
| Sc. 4 (T-9, korytarz oddzialu) | zielony fartuch chirurga, grupa studentow wokol, ciemne wlosy, zarys brody | bialego kitla Agi | `A02 L76`; `BS4 L11` | MATERIAL-R4 |
| Sc. 7 (T-7, widziany przez szybe) | zielone ubranie szpitalne, ciemne wlosy; gestykuluje do rezydentki; za szyba korytarza | bialego kitla | `BS7 L15`; `SC L795-L796` | MATERIAL-R4 / KANON-SC |
| Sc. 12 (T-2, OIT, noc) | lezy na lozku z uniesiona glowa, wenflon, kroplowka, kabel monitora; ubior pacjenta: BRAK DANYCH (PROPOZYCJA REZYSERSKA: koszula szpitalna); goraczka widoczna na twarzy | zielonego fartucha chirurga (lezy jako pacjent) | `BS12 L13`; `A08 L66-L70` | MATERIAL-R4 / BRAK DANYCH |


## 5. Arkusz drobnych rol i epizodow (CH-09..CH-30)

Wartosc albo BRAK DANYCH w kazdej komorce (S-D1). "Twarz/wlosy/budowa" dla rol epizodycznych: zrodla zwykle milcza — wtedy BRAK DANYCH i wskazanie, jak postac ma byc generowana (zasada W-1: opisac w prompcie, co ma i czego NIE ma). Wszystkie "PROPOZYCJA REZYSERSKA" w tej sekcji sa propozycja dopasowana do zrodel, nie faktem.

| ID | Rola, imie | Wiek | Twarz | Wlosy | Budowa | Ubior: ma / NIE ma | Gesty i ruch | Relacje | Uwagi ciaglosci |
|---|---|---|---|---|---|---|---|---|---|
| CH-09 | Joanna, pielegniarka (sc. 4, 13) | 40+ (`BS4 L12` `40+ lat.`) | "spokojna, profesjonalna" (`BS4 L12`); rysy BRAK DANYCH | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L321, L1113-L1121; BS4 L12) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L321, L1113-L1121; BS4 L12) | ma: fartuch pielegniarski (`BS4 L12`); NIE ma: kitla lekarskiego (PROPOZYCJA REZYSERSKA) | `SC L321` `PIELĘGNIARKA JOANNA czeka.`; `SC L1113` `Joanna podchodzi. Siada obok.`; `SC L1121` `Joanna kiwa głową.` | asystuje Adze; w sc. 13 siedzi obok niej | ta sama osoba w sc. 4 i 13; sc. 13 jest o swicie po nocnej zmianie (ubior moze byc ten sam, BRAK DANYCH) |
| CH-10 | Beata, kolezanka z PSE (sc. 11) | ok. 40 (`BS11 L13` `Beata (ok. 40 lat)`) | "widocznie napieta" (`BS11 L13`); rysy BRAK DANYCH | krotkie jasne (`BS11 L13`) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L1014-L1027; BS11 L13) | ma: strój roboczy (`BS11 L13`); NIE ma: stroju Marty "PSE/mundur" (BRAK DANYCH, PROPOZYCJA REZYSERSKA) | `SC L1018` `Beata urywa. Patrzą na siebie.`; kwestie `SC L1014`, `SC L1027` | wspolpracowniczka Marty, "dawala rade na szkoleniu" (`SC L1027`) | tylko sc. 11; w sc. 14 SC mowi o dwoch kobietach przy konsolach (`SC L1171`): czy to Beata/Agnieszka/Ela — BRAK DANYCH |
| CH-11 | Agnieszka, pracownica PSE (sc. 11) | ok. 30-35 (`BS11 L14`) | BRAK DANYCH (SC i beaty nie opisuja rysow twarzy; szukano: SC L1032-L1038; BS11 L14) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L1032-L1038; BS11 L14) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L1032-L1038; BS11 L14) | ma: laptop; ubior BRAK DANYCH (PROPOZYCJA REZYSERSKA: strój roboczy jak Beata); NIE ma: imiennych kwestii | `SC L1032` `Dwie inne kobiety`; `SC L1033` `wchodzą do sali z laptopami.` | dostaje od Marty R-dziewietnascie (`SC L1037`) | bez kwestii; logowanie na karteczkach (`SC L1038`) |
| CH-12 | Ela, pracownica PSE (sc. 11) | ok. 30-35 (`BS11 L14`) | BRAK DANYCH (SC i beaty nie opisuja rysow twarzy; szukano: SC L1032-L1038; BS11 L14) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L1032-L1038; BS11 L14) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L1032-L1038; BS11 L14) | jak CH-11 | jak CH-11 | dostaje R-dwadziescia dwa (`SC L1037`) | jw.; wygladem odrozniona od Agnieszki (PROPOZYCJA REZYSERSKA: roznica wlosow lub ubioru, zeby model nie mylil osob) |
| CH-13 | Dyzurna (sc. 6) | ok. 30 (`BS6 L12` `kobieta ok. 30 lat.`) | BRAK DANYCH (SC i beaty nie opisuja rysow twarzy; szukano: SC L540-L543; BS6 L12) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L540-L543; BS6 L12) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L540-L543; BS6 L12) | ubior BRAK DANYCH (PROPOZYCJA REZYSERSKA: strój roboczy PSE jak Beata); NIE ma: dialogu poza jedna kwestia | `SC L540` `Nagle: zadzwoniła dyżurna z drugiego końca sali.`; kwestia `SC L543` | informuje Marte o pilnym telefonie | "z drugiego konca sali" — w kadrze daleko, mala postac lub tylko glos |
| CH-14 | Marcin, technik terenowy (tylko glos przez radio, sc. 5) | BRAK DANYCH (zrodla nie podaja wieku; szukano: SC L141-L144, L373-L378; BS5 L11) | nie widac twarzy (`BS5 L11` `nie widać twarzy`) | nie dotyczy | nie dotyczy | nie dotyczy (nie wystepuje w kadrze) | brak (glos z radia) | Marta pyta "Mamy Marcina na miejscu?" (`SC L141`), Tomek: "Od siodmej" (`SC L144`) | tylko glos; zakaz generowania twarzy (sekcja 10) |
| CH-15 | Lekarz z Berlina i inni lekarze (sc. 7, ekran) | ok. 45 (`BS7 L13`) | zmeczona twarz, okulary (`BS7 L13`) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L769-L771; BS7 L13-L14) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L769-L771; BS7 L13-L14) | ma: ciemna koszula, okulary (`BS7 L13`); inni lekarze na ekranach, bez dialogu (`BS7 L14`); NIE ma: kitla (BRAK DANYCH) | patrzy w kamere, mowi z ekranu (`SC L771`) | rozmawia z Aga przez wideokonferencje | postac widoczna tylko na ekranie (sekcja 10); jezyk: w SC kwestia zapisana bez oznaczenia jezyka (inaczej niz `SC L1194`), beat: angielski — BRAK DANYCH rozstrzygniecia |
| CH-16 | Prezenterka (T-10 i T-1) | ok. 35-40 (`BW10 L10`) | w T-1 "twarz wyczerpana" (`BW1 L12`); rysy BRAK DANYCH | "profesjonalna fryzura" (`BW10 L10`) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L357-L365, L1144; BW10 L10; BW1 L11) | T-10: marynarka navy (`BW10 L10`) / garsonka (`A08 L53`); T-1: "ta sama bluzka drugi dzien z rzedu" (`SC L1144`) — **RZ-18**; NIE ma: innej osoby w T-1 | siedzi przy biurku, czyta, "przechodzi do nastepnego tematu" (`SC L365`) | czyta komunikat o posiedzeniu WHO (`SC L357-L362`) | ta sama osoba w dwoch wstawkach (SC) = jeden Element (ZR-17); stan zmeczenia rosnie T-10 -> T-1 |
| CH-17 | Epidemiolog (kobieta; T-5) | ok. 50 (`BW5 L12`) | "zmeczona, bez makijazu" (`BW5 L12`) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L841-L843; BW5 L12) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L841-L843; BW5 L12) | ma: ciemna marynarka (`BW5 L12`); NIE ma: makijazu (`BW5 L12`) | mowi "bez owijania w bawelne" (`SC L841`) | komunikat medialny | studio bez muzyki (poza biblia postaci) |
| CH-18 | Premier (T-1) | ok. 55 (`BW1 L13`) | "blady, tygodniowy brak snu" (`SC L1145`) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L1145-L1149; BW1 L13) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L1145-L1149; BW1 L13) | ma: garnitur (`BW1 L13`); NIE ma: kartki z tekstem innym niz komunikat (BRAK DANYCH) | czyta z kartki (`BW1 L13`); przerywa w pol zdania (`SC L1149`) | Wolska stoi za nim | kwestia urwana "Wzywam wszystkich obywateli do..." (kanon) |
| CH-19 | Wicepremier Wolska (T-1; nie mowi) | ok. 48 (beat) vs ~58 (plan) — **RZ-14** | **kamera ani razu nie trafia na jej twarz z bliska** (`SC L1153` `Kamera ani razu nie trafia na jej twarz z bliska.`) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L1151-L1153; BW1 L14) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L1151-L1153; BW1 L14) | ma: ciemna marynarka (`BW1 L14`); NIE ma: twarzy w zblizeniu (kanon) | stoi, obserwuje (`SC L1152`) | za plecami premiera | w E01 brak referencji twarzy (nie generowac zblizenia); imie "Katarzyna" i wiek: decyzja D4 otwarta (PLAN) |
| CH-20 | Rzeczniczka WHO (sc. 14; w SC etykieta "RZECZNIK") | ok. 50 (`BZD L16`) | BRAK DANYCH (SC: "nie moze skonczyc" czytac, `SC L1167`) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L1166-L1167, L1191-L1197; BZD L16) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L1166-L1167, L1191-L1197; BZD L16) | ubior BRAK DANYCH (PROPOZYCJA REZYSERSKA: formalny, ciemny); NIE ma: zmiany osoby miedzy podium a konferencja (ta sama kobieta, `SC L1191`) | `SC L1166` `Kobieta na podium. Czyta coś z kartki.`; `SC L1192` `Podnosi głowę.`; podaja jej szklanke wody (`SC L1167`) | WHO | ta sama osoba w dwoch ujeciach (SC) = jeden Element; RZ-19 (etykieta) |
| CH-21 | Kobieta przy konsoli ESA (sc. 14) | ok. 40 (`BZD L17`) | BRAK DANYCH (SC i beaty nie opisuja rysow twarzy; szukano: SC L1187-L1189; BZD L17) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L1187-L1189; BZD L17) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L1187-L1189; BZD L17) | ubior BRAK DANYCH; NIE ma: kwestii | `SC L1189` `Kobieta wpatruje się w ekran.` | ESA Darmstadt | patrzy na napis "ARES IV -- SIGNAL INTERRUPTED." (`SC L1188`) |
| CH-22 | Studentka (P1) | BRAK DANYCH ("przelotna postac", `BP1 L12`) | BRAK DANYCH (SC i beaty nie opisuja rysow twarzy; szukano: SC L196-L200; BP1 L12) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L196-L200; BP1 L12) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L196-L200; BP1 L12) | ubior BRAK DANYCH (PROPOZYCJA REZYSERSKA: ubranie studentki z epoki P1, bez napisow) | `SC L196` `STUDENTKA (wskazuje)` | wskazuje Verze droge | jedna kwestia (`SC L197`); epoka P1 |
| CH-23 | Doktorantka (P3); "Kaska" z `SC L676` nie jest z nia zrownana | ok. 27 (`SC L622-L623`, `BP3 L14`) | BRAK DANYCH (SC i beaty nie opisuja rysow twarzy; szukano: SC L622-L625; BP3 L14) | jasne (`BP3 L14`) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L622-L625; BP3 L14) | ma: bluzka (`BP3 L14`); NIE ma: kitla (BRAK DANYCH) | `SC L623` `Przechylona nad jego biurkiem. Zbyt blisko.`; `SC L624` `Ona się śmieje.` | z Marekiem; Vera widzi ja przez szpare drzwi | widoczna tylko przez szpare drzwi (sekcja 10); czy to "Kaska": BRAK DANYCH |
| CH-24 | Pacjent (sc. 4) | ok. 45 (`SC L318`) | goraczka (`SC L319`) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L318-L319; BS4 L13) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L318-L319; BS4 L13) | ubior pacjenta BRAK DANYCH (PROPOZYCJA REZYSERSKA: koszula szpitalna); ma: symetryczna wysypka wzdluz szyi (`SC L319`) | lezy na lozku | pacjent Agi | tresc budzaca wrazliwosc (wysypka): test filtrow Q-10/ECHO-023 |
| CH-25 | Rezydentka (sc. 7, za szyba) | BRAK DANYCH (zrodla nie podaja wieku; szukano: SC L796; BS7 L15) | BRAK DANYCH (SC i beaty nie opisuja rysow twarzy; szukano: SC L796; BS7 L15) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L796; BS7 L15) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L796; BS7 L15) | ubior BRAK DANYCH (PROPOZYCJA REZYSERSKA: ubranie szpitalne zgodne z oddzialem) | rozmawia z Pawlem (`SC L796`) | wspolpracownica Pawla | postac w tle, widoczna przez szybe |
| CH-26 | Grupa studentow przy Pawle (sc. 4) | BRAK DANYCH (zrodla nie podaja wieku; szukano: SC L300; BS4 L11) | BRAK DANYCH (SC i beaty nie opisuja rysow twarzy; szukano: SC L300; BS4 L11) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L300; BS4 L11) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L300; BS4 L11) | ubior BRAK DANYCH (PROPOZYCJA REZYSERSKA: fartuchy studentow medycyny) | ida za Pawlem (`SC L300`) | uczniowie Pawla | liczba BRAK DANYCH; statysci |
| CH-27 | Mezczyzni na pokladzie gazowca (sc. 15) | BRAK DANYCH (zrodla nie podaja wieku; szukano: SC L1240-L1245; beaty Sceny 15 nie istnieja, AN3 L-07) | nie pokazywane z bliska (`SC L1242`: "leża postacie. Mężczyźni. Nieruchomi.") | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L1240-L1245; beaty Sceny 15 nie istnieja, AN3 L-07) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L1240-L1245; beaty Sceny 15 nie istnieja, AN3 L-07) | ma: robocze kombinezony, potoczone kaski (`SC L1243`); NIE ma: ruchu | nieruchomi; jeden osuniety przy relingu "jakby przysnal" (`SC L1243-L1244`) | zaloga statku | liczba BRAK DANYCH; tresc o smierci: test filtrow (Q-10, ECHO-023); nie generowac twarzy |
| CH-28 | Dwie dziewczynki Agi (tylko zdjecie profilowe w telefonie Very, sc. 8) | "male" (`SC L825`) | BRAK DANYCH (SC i beaty nie opisuja rysow twarzy; szukano: SC L40, L824-L825) | BRAK DANYCH (SC i beaty nie opisuja wlosow; szukano: SC L40, L824-L825) | BRAK DANYCH (SC i beaty nie opisuja budowy ani wzrostu; szukano: SC L40, L824-L825) | ubior BRAK DANYCH | "w parku, slonce" (`SC L825`), na zdjeciu z Aga | corki Agi (`SC L40`) | wizerunek dzieci: Q-10; imiona BRAK DANYCH |
| CH-29 | Piotr Kowalski, astronauta Ares IV (bez wizerunku) | BRAK DANYCH (AN1 E01-40: wieku nie podaje E01) | **nie pokazywany w E01** (`A08 L125` `Widzimy Piotra po raz pierwszy dopiero w E03.`) | nie dotyczy | nie dotyczy | nie dotyczy | nie dotyczy | maz Marty, ojciec Karoliny (`SC L34-L35`) | tylko wzmianki; zdjecie z nota (`SC L27`): RZ-17, Q-14; E03 poza zakresem |
| CH-30 | Wspomniani tylko z imienia: Kacper (`SC L1016`), Bozena (`SC L1082`), "Marek" z PSE (`SC L1016`), kolezanka "Marta" (`SC L164`), "Kaska" (`SC L676`), mama i tata Michala (`SC L79`, `SC L938`) | BRAK DANYCH (zrodla nie podaja wieku; szukano: SC L79, L164, L676, L938, L1016, L1082) | nie pokazywani | nie dotyczy | nie dotyczy | nie dotyczy | nie dotyczy | relacje wg kwestii | zakaz generowania wizerunkow (nie sa w kadrze); "Marek" z PSE: RZ-13 |

## 6. Scena 1: obsada kadr po kadrze (poziom ujec; zgodnosc z `P002` i rozpiska sekundowa)

Zakres: tylko Scena 1 (SC L62-L123; plan klipow K01-K08 z `P002` sek. 4.1). Czasy w ms i numery klatek przy 24 fps, czyli 41,667 ms na klatke (`R001 L27`; ECHO-048); `P002 L81` `ZALOZENIE: 24 fps` podawal te sama wartosc jako zalozenie dla Klinga 4.0. Plik nie zmienia osi czasu, nie dopisuje kwestii ani zdarzen; mowi tylko, KTO jest w kadrze, w czym i jakim zestawem referencji ZR (sekcja 8) jest opisany. Ujecia wg rozpiski sekundowej (U1-U8) sa mapowane 1:1 na K01-K08 (`P002` sek. 4.1); odstepstwa metrazowe (`P002` T1-T11) pozostaja w `P002`. Nazwy obrazow `REF_SWETER_DINOZAUR`, `REF_MUREK_PUSTY`, `REF_TLO_NOWY_SWIAT` to nazwy z `P002`.

### 6.1 Obsada klipow

Kolumna "Referencje Seedance 2.5" podaje, co niesie tozsamosc postaci w kazdym klipie. Tryb klatek (`first_frame`, opcjonalnie `last_frame`) i tryb referencji (`reference_image`, `reference_video`, `reference_audio`) wykluczaja sie w jednym zadaniu (`R003 L62`), a klatki startowej nie mozna laczyc z `reference_audio` (`R002 L30`). Tam, gdzie `P002` zaklada `first_frame` razem z postaciami (K04, K06), tabela podaje oba warianty; wybor: Q-18.

| Klip (ujecie rozpiski) | Czas w scenie, ms (klatki przy 24 fps) | Kto w kadrze | Referencje Seedance 2.5 | Strony kadru | Kwestie (ID z `P002` 4.2) | Uwagi dla postaci |
|---|---|---|---|---|---|---|
| K01 (U1) | 0-9000 (0-216) | brak postaci glownych; tlum mieszany: kobiety i mezczyzni razem, kawy, rowery, pies na smyczy (`SC L68-L70`) | bez referencji postaci; tekst do wideo (`R003 L59`) | nie dotyczy | brak mowy | zasady statystow: sekcja 10.4 (kobiety i mezczyzni razem; zadnych twarzy w zblizeniu; nikt nie wypowiada slow) |
| K02 (U2) | 9000-15000 (216-360) | Michal i Karolina siedza na murku; nikt nie mowi | tryb referencji: ZR-02 ZERO_E01_MICHAL_v1 i ZR-01 ZERO_E01_KAROLINA_v1 (po 4 obrazy standardowe) plus obraz tla; bez `reference_audio` (nikt nie mowi) | Michal LEWA, Karolina PRAWA | brak mowy | `SC L72` "siedzą na murku"; Karolina zerka na sweter (E027: 12000-15000 ms, kl. 288-360) |
| K03 (U3) | 15000-18000 (360-432) | zblizenie swetra Michala (nadruk); Karolina poza kadrem | tryb referencji: RF-02-06 (zblizenie nadruku) i RF-02-04 (sylwetka w swetrze) z ZR-02 | nie dotyczy (zblizenie) | brak mowy | nadruk: dinozaur w okularach wg `SC L73` (Q-02); cykl oddechu Michala unosi sweter. **Dlugosc 3000 ms jest krotsza niz minimum klipu Seedance 2.5 = 4 s (`R003 L66`): RZ-21, Q-17** |
| K04 (U4) | 18000-38000 (432-912) | Michal i Karolina, plan polpelny/dwojka | wariant A (tryb referencji): ZR-02, ZR-01 + `reference_audio` dla glosow L01-L04 (Q-08). Wariant B (tryb klatek, jak w `P002`): `first_frame` = ostatnia klatka K02, bez obrazow referencyjnych i bez `reference_audio`; polski glos spoza modelu | LEWA/PRAWA | L01 Karolina 18500-21375 (444-513), L02 Michal 21750-26125 (522-627), L03 Karolina 26500-30125 (636-723), L04 Michal 30500-34500 (732-828) | smiech obojga 34500-36500 (kl. 828-876); Michal bierze Karoline za reke 36500-38000 (kl. 876-912; `SC L87`) |
| K05 (U5) | 38000-57000 (912-1368) | Michal i Karolina; telefon na murku; glos Marty wylacznie z telefonu | tryb referencji: ZR-02, ZR-01 + `reference_audio` VOICE_MARTA jako barwa glosu z telefonu (bez obrazu Marty; `R002 L50`: audio mozna laczyc z obrazami) albo glos z montazu; brak `first_frame` (ciecie montazowe wg `P002`) | LEWA/PRAWA | L05 Karolina 39500-40250 (948-966), L06 Michal 40625-42125 (975-1011), L07 Karolina 42750-46000 (1026-1104), **L08 Marta (telefon) 46000-48875 (1104-1173)**, L09 Karolina 48875-51375 (1173-1233), **L10 Marta (telefon) 51625-53875 (1239-1293)** | telefon wibruje 38000-39500 (kl. 912-948; `SC L90`); rozlaczenie 53875-54125; Marta NIGDY nie jest widoczna (`SC L101` "przez telefon") |
| K06 (U6) | 57000-65000 (1368-1560) | oboje stoja twarza w twarz ok. 50 cm, potem odchodza | wariant A (tryb referencji): ZR-02, ZR-01 + `reference_audio`. Wariant B (tryb klatek, jak w `P002`): `first_frame` = ostatnia klatka K05, bez referencji | LEWA/PRAWA | L11 Michal 58500-60750 (1404-1458), L12 Karolina 61125-62625 (1467-1503) | wariant twarza w twarz (T11 w `P002`) |
| K07 (U7) | 65000-70000 (1560-1680) | oboje tylem, plan szeroki, wchodza do budynku | tryb referencji: ZR-02, ZR-01 + obraz wejscia uczelni; bez `reference_audio` (brak mowy) | LEWA/PRAWA | brak mowy | Karolina odwraca sie raz jeszcze i patrzy na sweter ze smiechem (E104: 65000-67000, kl. 1560-1608; `SC L119-L120`); Michal rozklada rece (E108: 67000-70000, kl. 1608-1680) |
| K08 (U8) | 70000-75000 (1680-1800) | pusty murek; zadnej z postaci glownych | bez referencji postaci; obraz do wideo z `first_frame` = REF_MUREK_PUSTY (`R003 L60`) | nie dotyczy | brak mowy | `SC L122` "Kamera zostaje na pustym murku przez chwile." Tlo zyje (tramwaj, przechodzaca kobieta), murek pusty; wpis tez w sekcji 10 |

Kwestie w tabeli sa polskim kanonem SC w `P002`; angielskie brzmienia do promptow sa tam oznaczone PROPOZYCJA i nie sa powtarzane w tym pliku.

### 6.2 Stale postaci w klipach z ludzmi (K02-K07)

| Postac | Stale (wpisywane w kazdy prompt Sceny 1; "co ma i czego NIE ma") | Zrodlo |
|---|---|---|
| Michal | 22 lata; brazowe wlosy sredniej dlugosci; lagodna, otwarta twarz; jasnozolty sweter z JEDNYM nadrukiem dinozaura w okularach na srodku piersi; zawsze po LEWEJ; NIE ma: drugiego dinozaura, innego nadruku | `SC L73`; `UAF L22-L24`; `P002` sek. 2 (Z1, Z2) |
| Karolina | 19 lat; ciemnobrazowe wlosy do ramion (Q-01); zielona kurtka na kremowej bluzce; zawsze po PRAWEJ; NIE ma: zoltego swetra, dinozaura, obraczek, bransoletek, bizuterii (gole dlonie) | `UAF L25-L28`; `P002` sek. 2 (Z1, Z3) |
| Marta (tylko glos) | glos kobiety w pospiechu z telefonu, poza kadrem; NIE ma: twarzy w kadrze, postaci w kadrze, napisu na ekranie telefonu | `SC L101`; `P002` K05 |
| Rekwizyt: telefon Karoliny | wibruje, lezy na murku obok niej, potem w dloni przy uchu, chowany po rozlaczeniu (godziny: `P002` sek. 7 poz. 10) | `SC L90`, `SC L110` |

### 6.3 Pytania i ryzyka dla Sceny 1 dotyczace postaci

- **Tryby Seedance 2.5 a ciaglosc klipow:** tryb klatek i tryb referencji wykluczaja sie w jednym zadaniu (`R003 L62`; `R002 L54`), a klatki startowej nie mozna laczyc z `reference_audio` (`R002 L30`). `P002` zaklada `first_frame` w K04 i K06 (ciaglosc z K02 i K05) oraz glos Marty w K05: w jednym klipie nie ma wiec naraz klatki startowej i glosu z referencji audio. Wybor trybu per klip: Q-18 (wspolne z AN3 Q21). Czy tozsamosc postaci utrzyma sie w trybie klatek bez obrazow referencyjnych: BRAK DANYCH (badania tego nie opisuja); test zerowy: sekcja 13, poz. 1.
- **Minimalna dlugosc klipu:** K03 trwa 3000 ms w `P002`, a klip Seedance 2.5 ma 4-30 s (`R003 L66`): RZ-21, Q-17. Kazdy inny klip Sceny 1 miesci sie w zakresie 4-30 s wg czasow z tabeli 6.1 (kontrola po odpowiedzi na Q-17).
- **Wlosy Karoliny (Q-01), okulary dinozaura (Q-02), plecak (Q-13)** wchodza do opisow wszystkich klipow K02-K07; po odpowiedzi wlasciciela opisy w `P002` i w tym pliku trzeba zsynchronizowac (sekcja 12).
- **Glos Marty (K05):** `reference_audio` (do 10 klipow po 2-30 s, lacznie do 30 s; `R002 L28`) w trybie referencji albo polski glos z montazu — `P002` P-4; tu nie rozstrzygamy. Czy probka polska da polska mowe: BRAK DANYCH (`R002 L24`).

## 7. Mozliwosci i ograniczenia Seedance 2.5 istotne dla postaci (tylko z zatwierdzonych badan)

Kazde twierdzenie ma odnosnik (plik i linia) albo jest oznaczone BRAK DANYCH. Plik nie porownuje narzedzi i nie rekomenduje zadnego wariantu (ECHO-027); wymienia wariant 2.5 flash tylko tam, gdzie badania mowia o roznicy w obrazach referencyjnych, audio lub klatce koncowej. Pojecia z poprzedniego narzedzia docelowego (Elements, profile glosu przypisane do Elementu, obrazy `refer_image`) nie sa uzywane. Badania Seedance 2.5 opisuja inny mechanizm: zasoby `asset://<ID>` (gotowe "digital characters" i zasoby autoryzowanych osob; `R003 L29`, `R003 L197`), ale ich zakres, sposob tworzenia i uzycia w tym projekcie: BRAK DANYCH (Q-09). Plik opiera tozsamosc postaci na obrazach referencyjnych (`reference_image`) albo klatce startowej (`first_frame`).

| # | Twierdzenie o Seedance 2.5 | Dowod (cytat, plik, linia) | Konsekwencja dla biblii postaci |
|---|---|---|---|
| K-1 | Tryby generowania: tekst do wideo; obraz do wideo z klatka startowa; z klatka startowa i koncowa; referencje postaci i obiektow | `R003 L60` `image_url` z `role: "first_frame"`; `R003 L61` `role: "last_frame"`; `R003 L62` `role: "reference_image"` | zestaw ZR-nn (sekcja 8) sluzy trybowi referencji; klatka startowa to osobny obraz (np. REF_MUREK_PUSTY) |
| K-2 | Tryby klatek i referencji wykluczaja sie w jednym zadaniu | `R003 L62` `nie lacza sie`; `R002 L54` `mutually exclusive scenarios and cannot be mixed` | w kazdym klipie trzeba wybrac, co niesie tozsamosc postaci: klatka startowa albo obrazy referencyjne (Q-18; sekcja 6.3) |
| K-3 | Liczba obrazow referencyjnych na zadanie: 2.5 od 1 do 30, 2.5 flash od 1 do 10 | `R003 L62` `Seedance 2.5: 1-30 obrazow, 2.5 flash: 1-10` | plan referencji (sekcja 9) trzyma sie limitu 30 obrazow na zadanie (10 dla flash) |
| K-4 | Referencja wideo (2.5: do 10) i przedluzanie klipu (wejscie lacznie do 30 s) | `R003 L62` `2.5: do 10`; `R003 L63` `2.5 <= 30 s` | wideo-referencja ruchu postaci: opcja do testu (sekcja 13, poz. 10); szczegoly BRAK DANYCH |
| K-5 | Wymogi plikow obrazow referencyjnych (format, rozmiar, minimalna rozdzielczosc, proporcje) | BRAK DANYCH: szukano w `R003` (wiersze sekcji 4 o obrazach), `R002` (sek. 6), `R001` | plik proponuje portrety 3:4 i sylwetki 2:3 jako PROPOZYCJE (RF-Z2); parametry sprawdzic w dokumentacji dostawcy przed pierwsza seria |
| K-6 | Prawdziwe twarze w obrazach referencyjnych: tylko zasoby `asset://` albo wyniki wygenerowane na tym samym koncie | `R003 L29` `nie przyjmuja bezposrednio obrazow/wideo referencyjnych z prawdziwymi twarzami` | referencje powstaja z opisow, nie z wizerunkow realnych osob (W-7); zrodlo twarzy: Q-09 |
| K-7 | Referencja audio: barwa glosu; 2.5 do 10 klipow po 2-30 s, lacznie do 30 s; flash do 5 klipow; mozna laczyc z obrazami | `R002 L28` `do 10 klipow`; `R002 L50` `Supports audio-only input and combining audio with images or videos` | glos postaci = probka audio w trybie referencji (VOICE_*, sekcja 9); formaty i rozmiar: `R002 L50` `formaty wav, mp3, do 15 MB` |
| K-8 | Klatki startowej nie mozna laczyc z `reference_audio` | `R002 L30` `klatki startowej nie mozna laczyc z` | klip w trybie klatek nie dostaje barwy glosu z referencji; glos z montazu (Q-08, Q-18) |
| K-9 | Jezyki mowy: 11 (bez polskiego i bez norweskiego); polski | `R002 L23` `11: chinski, angielski, hiszpanski`; `R002 L24` `BRAK DANYCH` | polski: BRAK DANYCH; norweskiego nie ma na liscie; dotyczy Very i Agi (Q-08) |
| K-10 | Dla dialogu niechinskiego zaleca sie wskazac jezyk przed kwestia | `R002 L41` `it is recommended to specify the language before the dialogue` | kwestie EN w promptach z oznaczeniem jezyka (PROPOZYCJA); jezyk wg Q-08 |
| K-11 | Czy probka glosu w polskim daje polska mowe | `R002 L44` `nie znaleziono` (niezalezny test z polskim dialogiem) | **BRAK DANYCH**; test przed uznaniem referencji audio za sposob na polski glos |
| K-12 | Lip-sync opisany dla serii 2.5; co najmniej dwoch mowcow w klipie, limit nieznany | `R002 L25` `TAK [Z3]`; `R002 L26` `co najmniej 2`; `R002 L46` `Limitu liczby mowcow nie podaje zaden dokument` | zasada W-4 (jedna osoba naraz) jest regula promptu, nie ograniczeniem modelu; liczba mowcow na klip do testu |
| K-13 | Przy wielu postaciach postac moze zostac zle dopasowana do obrazu, barwy glosu lub kolejnosci wystepowania; rozwiazanie: kolejnosc referencji | `R002 L46` `characters may be mismatched with their reference images, voice timbres, or order of appearance` | w kazdym prompcie wiazac postac z numerem obrazu i audio (sekcja 9.1, ZP-4); sprawdzac w karcie QA (13.1) |
| K-14 | Zakaz muzyki i napisow promptem ("no BGM", "no subtitles"); zakaz muzyki bywa niepelny | `R002 L48` `"no subtitles" and "no BGM."`; `R002 L27` `zakaz BGM nie dziala w pelni` | w promptach postaci i kadrow bez postaci: "no background music, no subtitles"; kontrola pliku po generacji |
| K-15 | Audio w wyniku: `generate_audio` (domyslnie `true`); `false` wylacza cale audio; brak osobnej sciezki audio w wyniku | `R003 L64` `Brak osobnego parametru wylaczenia samej muzyki`; `R002 L29` `NIE — API zwraca tylko` | dialog i muzyke rozdziela dopiero montaz; w kadrach z glosem poza kadrem nie wylaczac calego audio |
| K-16 | Parametr `seed` istnieje; ten sam seed daje tylko podobne wyniki | `R003 L68` `similar results` | powtorka klipu nie odtworzy wygladu postaci; dziennik prob i zatwierdzone referencje (ZP-9) |
| K-17 | Dlugosc klipu 2.5: 4-30 s | `R003 L66` `2.5: 4-30 s` | ujecia krotsze niz 4 s: ciecie z dluzszego klipu w montazu (RZ-21, Q-17) |
| K-18 | Rozdzielczosc 480p, 720p, 1080p, 4k (domyslnie 720p); proporcje m.in. 16:9; w trybie klatek tylko `adaptive` | `R003 L65` `domyslnie 720p`; `R003 L67` `dla I2V/extend/edit tylko` | proporcje klipu z klatki startowej: referencje i klatki przygotowac w 16:9 (RF-Z2) |
| K-19 | 24 klatki na sekunde | `R001 L27` `Frame rate = 24 fps` | 41,667 ms na klatke; klatki w tym pliku tylko w sekcji 6 |
| K-20 | Klatka koncowa `last_frame` dla 2.5; flash: BRAK DANYCH (zrodla dwuznaczne: `R003 L61` `Seedance 2.5 (obie)` moze znaczyc obie klatki albo obie odmiany 2.5, a `R005 L152` mowi `flash niewymieniony`); `return_last_frame` zwraca ostatnia klatke klipu | `R003 L61` `Seedance 2.5 (obie)`; `R005 L152` `flash niewymieniony`; `R003 L41` `return_last_frame: true` | lancuchowanie klipow przez ostatnia klatke (ciaglosc postaci w trybie klatek) |
| K-21 | Limit dlugosci promptu | BRAK DANYCH: szukano w `R001`, `R002`, `R003` | opisy bazowe EN w sekcji 8 moga wymagac skrocenia; sprawdzic u dostawcy |
| K-22 | Filtry tresci dla dziecka, wysypki, zwlok i wizerunkow przypominajacych realne osoby | BRAK DANYCH: temat ECHO-023 niewykonany (`DEC L29`); badania opisuja tylko ograniczenie realnych twarzy (K-6) | Q-10; test przed seria |
| K-23 | Droga dostepu: API oficjalne (BytePlus ModelArk, Volcengine Ark); oficjalnego serwera MCP brak | `R003 L20` `Video Generation API`; `R003 L92` `NIE ISTNIEJE` | wybor drogi nalezy do wlasciciela (`DEC L33` `wybor nalezy do wlasciciela`); plik opisuje pola niezaleznie od drogi |
| K-24 | Dokladnosc czasu zdarzen (ms) | BRAK DANYCH: badania nie opisuja parametru czasu zdarzenia; `R003 L68` `similar results` | os czasu to plan i kryterium kontroli, nie gwarancja modelu |
| K-25 | Limit zadan rownoleglych na koncie indywidualnym | `R003 L48` `Individual 3` | harmonogram generowania referencji i klipow zalezy od limitu |
| K-26 | Niezalezny test spojnosci postaci i twarzy miedzy klipami w Seedance 2.5 | BRAK DANYCH: szukano w `R001`, `R002`, `R003`, `R005` | nie obiecujemy spojnosci: referencje i kolejnosc obrazow to plan, nie gwarancja (sekcja 13, poz. 1 i 9) |

## 8. Obrazy referencyjne do przygotowania (lista i gotowe opisy do wygenerowania)

**Status: PROPOZYCJA REZYSERSKA.** Zaden obraz nie zostal wygenerowany (zakaz zlecenia). Plik daje liste obrazow i gotowe opisy EN, ktore wlasciciel (albo narzedzie obrazowe wybrane przez wlasciciela) wykorzysta do przygotowania referencji. Wybor narzedzia do obrazow i zrodlo twarzy (generowane z opisu / klatki z Flow / aktorzy) to decyzja wlasciciela (Q-09); plik jej nie rozstrzyga (ECHO-027). Opisy powstaly z danych wygladu z sekcji 4 i 5; teksty w nawiasach kwadratowych `[...]` to PROPOZYCJA REZYSERSKA albo wartosc zalezna od pytania Q i po odpowiedzi wlasciciela nalezy je zastapic wartoscia ostateczna.

### 8.0 Zasady i szablon

| # | Zasada | Zrodlo / oznaczenie |
|---|---|---|
| RF-Z1 | Obrazy standardowe kazdego wariantu wygladu: **-01 twarz z przodu, -02 twarz 3/4 w lewo, -03 twarz 3/4 w prawo, -04 pelna sylwetka z przodu w stroju scenicznym** = zestaw, ktory w trybie referencji wchodzi do kazdego zadania z ta postacia (jako `reference_image`; kolejnosc i wiazanie z postacia: ZP-4). Dalsze obrazy zestawu (tyl, warianty ubioru, wyrazy twarzy, pozy, dlonie) maja w tabelach status "dodatkowy": dokladane do zadania tylko wtedy, gdy klip ich wymaga, w granicach 30 obrazow na zadanie (2.5 flash: 10; `R003 L62`). Cztery obrazy na wariant to PROPOZYCJA; badania nie podaja optymalnej liczby obrazow na postac (BRAK DANYCH) | `R003 L62`; PROPOZYCJA REZYSERSKA |
| RF-Z2 | Wymogi techniczne plikow obrazow referencyjnych (format, rozmiar, minimalna rozdzielczosc, proporcje): BRAK DANYCH (K-5). Proponowany format: portret pionowy 3:4 dla twarzy, 2:3 dla pelnej sylwetki; klatki startowe w 16:9 (w trybie klatek proporcje klipu wynikaja z klatki: `adaptive`, `R003 L67`) | K-5; PROPOZYCJA REZYSERSKA (format) |
| RF-Z3 | Tlo referencji: jednolite, jasnoszare; swiatlo rowne, dzienne; bez napisow, logo, innych osob — zeby referencja nie przenosila do klipow tla ani dodatkowych postaci (W-5, sekcja 10.4) | PROPOZYCJA REZYSERSKA |
| RF-Z4 | Jeden rdzen twarzy dla wariantow tej samej osoby (Vera piec wariantow, Dabrowski trzy, Aga trzy): referencje epok wyprowadzac z tego samego opisu twarzy, zmieniajac tylko wiek, wlosy i ubior; czy referencja zachowa tozsamosc miedzy wiekami, zalezy od narzedzia obrazowego i Seedance 2.5 (BRAK DANYCH, K-26) | PROPOZYCJA REZYSERSKA |
| RF-Z5 | Ubior w opisie = "co ma i czego NIE ma" z sekcji 4; kazdy opis zawiera czego postac nie ma (bizuteria, drugi dinozaur itd.) — zasada naczelna W-1 | `UAB L3-L9` |
| RF-Z6 | Kolejnosc generowania po odpowiedziach: najpierw Q-01, Q-02, Q-05, Q-06, Q-09 (wyglad), potem ZR-01, ZR-02, ZR-09, ZR-05..ZR-08, ZR-14, ZR-15, reszta; ZR-13 (dziecko) dopiero po Q-10 | sekcja 11 |
| RF-Z7 | Nie powstaja referencje twarzy dla: Piotra (CH-29), Marcina (CH-14, tylko glos), Wolskiej w zblizeniu (CH-19, `SC L1153`), zwlok na pokladzie (CH-27), postaci z CH-30; zdjecie profilowe z telefonu Very (CH-28) tylko po Q-10 | sekcja 5 |
| RF-Z8 | Akceptacja referencji: karta kontrolna (twarz zgodna z opisem; wiek; wlosy; ubior ma/NIE ma; brak bizuterii tam, gdzie zakaz; brak dopisanych elementow; strona kadru L/P tylko Scena 1) — jeden podpis wlasciciela na wariant; po zatwierdzeniu hash pliku wpisany do trackera (PAKIET-017) | PROPOZYCJA REZYSERSKA |
| RF-Z9 | Obrazy referencyjne nie moga byc wizerunkami realnych osob podawanymi bezposrednio: Seedance 2.5 przyjmuje takie twarze tylko jako zasoby `asset://` albo wyniki wygenerowane na tym samym koncie (K-6); zrodlo twarzy decyduje wlasciciel (Q-09) | `R003 L29` |

**Szablon opisu EN (kazdy opis w tabelach ponizej powstal z tego wzoru):** `Photorealistic reference photo. {who}. {opis bazowy wariantu}. Shot: {kadr}. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` Dla obrazow ze zmiana ubioru, zblizen i pozy opis bazowy jest skrocony do rdzenia twarzy albo pominiety, a ubior/rekwizyt podano w opisie kadru.

### 8.1 ZR-01 ZERO_E01_KAROLINA_v1 (Karolina Kowalska, 19 l.)

Sceny: sc. 1, 5 (glos), T-7/T-5 (telefon), 9, 10, 14. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. A green jacket (olive to mid-green, slightly structured) over a cream lightweight top; light-colored trousers or jeans; bare hands with no rings, no bracelets, no jewelry; no yellow sweater and no dinosaur print anywhere on her clothes.`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-01-01 | Twarz przod | ZR: baza twarzy | UAF L25-L28; F1 L71-L75 | standard | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. A green jacket (olive to mid-green, slightly structured) over a cream lightweight top; light-colored trousers or jeans; bare hands with no rings, no bracelets, no jewelry; no yellow sweater and no dinosaur print anywhere on her clothes. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-01-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. A green jacket (olive to mid-green, slightly structured) over a cream lightweight top; light-colored trousers or jeans; bare hands with no rings, no bracelets, no jewelry; no yellow sweater and no dinosaur print anywhere on her clothes. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-01-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. A green jacket (olive to mid-green, slightly structured) over a cream lightweight top; light-colored trousers or jeans; bare hands with no rings, no bracelets, no jewelry; no yellow sweater and no dinosaur print anywhere on her clothes. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-01-04 | Pelna sylwetka przod (strój Sceny 1) | ZR; ubior K02-K07 | jw.; SC L72 | standard | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. A green jacket (olive to mid-green, slightly structured) over a cream lightweight top; light-colored trousers or jeans; bare hands with no rings, no bracelets, no jewelry; no yellow sweater and no dinosaur print anywhere on her clothes. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-01-05 | Pelna sylwetka tyl (strój Sceny 1) | plan K07 (tylem do kamery) | SC L119-L120 | dodatkowy | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. A green jacket (olive to mid-green, slightly structured) over a cream lightweight top; light-colored trousers or jeans; bare hands with no rings, no bracelets, no jewelry; no yellow sweater and no dinosaur print anywhere on her clothes. Shot: full-length standing portrait seen from behind, the whole outfit visible. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-01-06 | Pelna sylwetka przod, ubior domowy (sc. 9, 10, 14) [PROPOZYCJA: plain hoodie, colour per Q-13, no green jacket] | ubior scen 9, 10, 14 (Q-13) | BS9 L13; BS10 L12; BZD L13 | dodatkowy | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. Shot: Full-length standing portrait, front view, arms relaxed, wearing a plain hoodie [colour per Q-13] and trousers instead of the green jacket; bare hands with no rings. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-01-07 | Wyraz: glosny smiech | Scena 1 smiech | SC L87 | dodatkowy | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. A green jacket (olive to mid-green, slightly structured) over a cream lightweight top; light-colored trousers or jeans; bare hands with no rings, no bracelets, no jewelry; no yellow sweater and no dinosaur print anywhere on her clothes. Shot: Head-and-shoulders portrait, laughing out loud, eyes bright, mouth open in a natural laugh. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-01-08 | Wyraz: ironiczny usmiech, zerkniecie w bok | zerkniecie na sweter (K02, K07) | SC L119-L120 | dodatkowy | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. A green jacket (olive to mid-green, slightly structured) over a cream lightweight top; light-colored trousers or jeans; bare hands with no rings, no bracelets, no jewelry; no yellow sweater and no dinosaur print anywhere on her clothes. Shot: Head-and-shoulders portrait, glancing sideways and down with a quiet ironic smile. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-01-09 | Wyraz: skupienie przy telefonie | rozmowa z mama (K05) | SC L98-L99 | dodatkowy | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. A green jacket (olive to mid-green, slightly structured) over a cream lightweight top; light-colored trousers or jeans; bare hands with no rings, no bracelets, no jewelry; no yellow sweater and no dinosaur print anywhere on her clothes. Shot: Head-and-shoulders portrait, phone held to her ear, hurried and attentive expression, lips slightly parted. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-01-10 | Wyraz: cichy, zacisnieta twarz, oczy suche | sc. 10, 14 | BS10 L12; SC L981-L1002 | dodatkowy | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. A green jacket (olive to mid-green, slightly structured) over a cream lightweight top; light-colored trousers or jeans; bare hands with no rings, no bracelets, no jewelry; no yellow sweater and no dinosaur print anywhere on her clothes. Shot: Head-and-shoulders portrait, still tight-faced, dry eyes, gaze fixed in the distance, not crying yet. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-01-11 | Poza: siedzi na podlodze pod oknem z sweterkiem w ramionach | sc. 10 (poza) | SC L981, L998-L1002 | dodatkowy | `Photorealistic reference photo. Young woman, 19. Dark brown shoulder-length hair worn loose with a slight natural wave (colour per Q-01), warm olive-fair complexion, warm expressive face. Shot: Full-length seated portrait on a wooden floor under a window, holding a bright yellow knitted sweater in both arms without wearing it, looking down at it. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.2 ZR-02 ZERO_E01_MICHAL_v1 (Michal Zawadzki, 22 l.)

Sceny: sc. 1; potem tylko sweter i wiadomosci. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Young man, 22. Brown medium-length hair slightly past the ears with a natural wave, gentle open face, no beard or very light stubble. A bright canary-yellow thick cable-knit sweater, slightly oversized, with ribbed hem and cuffs, and exactly ONE printed cartoon dinosaur wearing glasses centered on the chest (green, per the Flow instruction; Q-02), no second dinosaur, no other print or pattern; [dark casual trousers].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-02-01 | Twarz przod | ZR: baza twarzy | UAF L24; F1 L69-L70 | standard | `Photorealistic reference photo. Young man, 22. Brown medium-length hair slightly past the ears with a natural wave, gentle open face, no beard or very light stubble. A bright canary-yellow thick cable-knit sweater, slightly oversized, with ribbed hem and cuffs, and exactly ONE printed cartoon dinosaur wearing glasses centered on the chest (green, per the Flow instruction; Q-02), no second dinosaur, no other print or pattern; [dark casual trousers]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-02-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Young man, 22. Brown medium-length hair slightly past the ears with a natural wave, gentle open face, no beard or very light stubble. A bright canary-yellow thick cable-knit sweater, slightly oversized, with ribbed hem and cuffs, and exactly ONE printed cartoon dinosaur wearing glasses centered on the chest (green, per the Flow instruction; Q-02), no second dinosaur, no other print or pattern; [dark casual trousers]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-02-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Young man, 22. Brown medium-length hair slightly past the ears with a natural wave, gentle open face, no beard or very light stubble. A bright canary-yellow thick cable-knit sweater, slightly oversized, with ribbed hem and cuffs, and exactly ONE printed cartoon dinosaur wearing glasses centered on the chest (green, per the Flow instruction; Q-02), no second dinosaur, no other print or pattern; [dark casual trousers]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-02-04 | Pelna sylwetka przod (sweter z dinozaurem) | ZR; ubior K02-K07 | SC L73; F1 L63-L70 | standard | `Photorealistic reference photo. Young man, 22. Brown medium-length hair slightly past the ears with a natural wave, gentle open face, no beard or very light stubble. A bright canary-yellow thick cable-knit sweater, slightly oversized, with ribbed hem and cuffs, and exactly ONE printed cartoon dinosaur wearing glasses centered on the chest (green, per the Flow instruction; Q-02), no second dinosaur, no other print or pattern; [dark casual trousers]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-02-05 | Pelna sylwetka tyl | plan K07 (tylem do kamery) | SC L119-L120 | dodatkowy | `Photorealistic reference photo. Young man, 22. Brown medium-length hair slightly past the ears with a natural wave, gentle open face, no beard or very light stubble. A bright canary-yellow thick cable-knit sweater, slightly oversized, with ribbed hem and cuffs, and exactly ONE printed cartoon dinosaur wearing glasses centered on the chest (green, per the Flow instruction; Q-02), no second dinosaur, no other print or pattern; [dark casual trousers]. Shot: full-length standing portrait seen from behind, the whole outfit visible. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-02-06 | Zblizenie nadruku: jeden dinozaur w okularach na zoltej dzianinie | REF_SWETER_DINOZAUR; K03; sc. 10 i 14 (insert swetra) | SC L73; BS10 L66 | dodatkowy | `Photorealistic reference photo. Macro close-up of the chest of a bright canary-yellow thick cable-knit sweater with exactly ONE printed cartoon dinosaur wearing glasses (green, Q-02), centered; no second dinosaur, no other print; no face in frame. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-02-07 | Wyraz: wzruszenie ramionami bez wstydu | K04 (L02) | SC L78 | dodatkowy | `Photorealistic reference photo. Young man, 22. Brown medium-length hair slightly past the ears with a natural wave, gentle open face, no beard or very light stubble. A bright canary-yellow thick cable-knit sweater, slightly oversized, with ribbed hem and cuffs, and exactly ONE printed cartoon dinosaur wearing glasses centered on the chest (green, per the Flow instruction; Q-02), no second dinosaur, no other print or pattern; [dark casual trousers]. Shot: Head-and-shoulders portrait, shrugging unashamedly with a calm, sincere half-smile. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-02-08 | Wyraz: szeroki, otwarty smiech | K04 smiech | SC L87 | dodatkowy | `Photorealistic reference photo. Young man, 22. Brown medium-length hair slightly past the ears with a natural wave, gentle open face, no beard or very light stubble. A bright canary-yellow thick cable-knit sweater, slightly oversized, with ribbed hem and cuffs, and exactly ONE printed cartoon dinosaur wearing glasses centered on the chest (green, per the Flow instruction; Q-02), no second dinosaur, no other print or pattern; [dark casual trousers]. Shot: Head-and-shoulders portrait, laughing openly, relaxed and warm. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-02-09 | Wyraz: spokojne, szczere spojrzenie | K06 | SC L113-L115 | dodatkowy | `Photorealistic reference photo. Young man, 22. Brown medium-length hair slightly past the ears with a natural wave, gentle open face, no beard or very light stubble. A bright canary-yellow thick cable-knit sweater, slightly oversized, with ribbed hem and cuffs, and exactly ONE printed cartoon dinosaur wearing glasses centered on the chest (green, per the Flow instruction; Q-02), no second dinosaur, no other print or pattern; [dark casual trousers]. Shot: Head-and-shoulders portrait, eyes lowered a moment then slowly lifting to meet the viewer, calm and sincere. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-02-10 | Wyraz: rece rozlozone z usmiechem | K07 | SC L120 | dodatkowy | `Photorealistic reference photo. Young man, 22. Brown medium-length hair slightly past the ears with a natural wave, gentle open face, no beard or very light stubble. A bright canary-yellow thick cable-knit sweater, slightly oversized, with ribbed hem and cuffs, and exactly ONE printed cartoon dinosaur wearing glasses centered on the chest (green, per the Flow instruction; Q-02), no second dinosaur, no other print or pattern; [dark casual trousers]. Shot: Waist-up portrait, both arms spread in a "so what" gesture, smiling. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.3 ZR-03 ZERO_E01_MARTA_v1 (Dr Marta Kowalska, 38 l.)

Sceny: sc. 1 (glos), 2, 5, 6, 9, 11, 14. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. A dark work outfit [per Q-04]; no jewelry [PROPOZYCJA].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-03-01 | Twarz przod | ZR: baza twarzy | A02 L10; BS2 L10 | standard | `Photorealistic reference photo. Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. A dark work outfit [per Q-04]; no jewelry [PROPOZYCJA]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-03-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. A dark work outfit [per Q-04]; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-03-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. A dark work outfit [per Q-04]; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-03-04 | Pelna sylwetka, wariant A (Q-04): ciemne spodnie, bluza firmowa PSE bez czytelnego napisu, plecak na ramieniu | ZR: ubior sc. 2 (wariant A) | A02 L10; SC L134 | standard | `Photorealistic reference photo. Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. Shot: Full-length standing portrait, front view, wearing dark trousers and a plain dark company sweatshirt with no readable text or logo, a backpack on one shoulder, a tablet in one hand and a takeaway coffee in the other. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-03-05 | Pelna sylwetka, wariant B (Q-04): ciemna marynarka i koszula | ubior sc. 2, 5, 6 (wariant B) | BS2 L10; BS5 L10; BS6 L10 | dodatkowy | `Photorealistic reference photo. Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. Shot: Full-length standing portrait, front view, wearing a dark blazer over a shirt and dark trousers, a backpack on one shoulder, a tablet in one hand. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-03-06 | Pelna sylwetka, ubior domowy (sc. 9) | sc. 9 (salon) | BS9 L12 | dodatkowy | `Photorealistic reference photo. Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. Shot: Full-length standing portrait, front view, wearing a plain home sweater and trousers, hair pinned back. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-03-07 | Wyraz: zawodowe skupienie | sc. 2, 5 | A02 L10, L12 | dodatkowy | `Photorealistic reference photo. Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. A dark work outfit [per Q-04]; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, professional focus, eyes quick and processing information, no visible emotion. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-03-08 | Wyraz: cieplejsze, skupione naraz (rozmowa z Karolina) | sc. 5 | SC L400-L401 | dodatkowy | `Photorealistic reference photo. Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. A dark work outfit [per Q-04]; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, the professional shell loosening, a warmer and more focused expression at once, eyes slightly distant. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-03-09 | Wyraz: twarz nieruszona, cos zatrzymuje sie na sekunde | sc. 6 | SC L550-L553 | dodatkowy | `Photorealistic reference photo. Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. A dark work outfit [per Q-04]; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, face outwardly unchanged, something pausing for one second behind the eyes. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-03-10 | Wyraz: zmeczone opanowanie, sama przy konsoli | sc. 14 | SC L1200-L1205 | dodatkowy | `Photorealistic reference photo. Woman, 38, medium height. Dark shoulder-length hair pinned back loosely at the nape, a focused, quick, intelligent face; reading glasses pushed up on her head [optional, Q-04]. A dark work outfit [per Q-04]; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, tired composed face, looking up toward something above and behind the camera. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.4 ZR-04 ZERO_E01_TOMEK_v1 (Tomek Wisniewski, 35 l.)

Sceny: sc. 2, 6. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Man, 35, average build. Chestnut hair, a slightly tired everyday face. A shirt with the sleeves rolled up; no jacket; no jewelry.`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-04-01 | Twarz przod | ZR: baza twarzy | BS2 L11; A02 L88 | standard | `Photorealistic reference photo. Man, 35, average build. Chestnut hair, a slightly tired everyday face. A shirt with the sleeves rolled up; no jacket; no jewelry. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-04-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Man, 35, average build. Chestnut hair, a slightly tired everyday face. A shirt with the sleeves rolled up; no jacket; no jewelry. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-04-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Man, 35, average build. Chestnut hair, a slightly tired everyday face. A shirt with the sleeves rolled up; no jacket; no jewelry. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-04-04 | Pelna sylwetka przod | ZR: ubior sc. 2, 6 | BS2 L11; BS6 L11 | standard | `Photorealistic reference photo. Man, 35, average build. Chestnut hair, a slightly tired everyday face. A shirt with the sleeves rolled up; no jacket; no jewelry. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-04-05 | Wyraz: zmeczony spokoj | sc. 2 | A02 L88 | dodatkowy | `Photorealistic reference photo. Man, 35, average build. Chestnut hair, a slightly tired everyday face. A shirt with the sleeves rolled up; no jacket; no jewelry. Shot: Head-and-shoulders portrait, calm slightly tired expression, as after a long shift. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-04-06 | Wyraz: nie rozumie pytania | sc. 2 ("Co?") | SC L167-L168 | dodatkowy | `Photorealistic reference photo. Man, 35, average build. Chestnut hair, a slightly tired everyday face. A shirt with the sleeves rolled up; no jacket; no jewelry. Shot: Head-and-shoulders portrait, a blank puzzled look, brows slightly raised. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.5 ZR-05 ZERO_E01_VERA_P1_v1 (Vera Strand, 24 l. (P1))

Sceny: P1. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Young woman, 24, slim. Light hair worn loose or in a ponytail [colour per Q-05], shy self-assured manner of a clever newcomer. Modest European student clothes; a large backpack; a campus map in one hand; no jewelry [PROPOZYCJA].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-05-01 | Twarz przod | ZR: baza twarzy | SC L188-L190; BP1 L10 | standard | `Photorealistic reference photo. Young woman, 24, slim. Light hair worn loose or in a ponytail [colour per Q-05], shy self-assured manner of a clever newcomer. Modest European student clothes; a large backpack; a campus map in one hand; no jewelry [PROPOZYCJA]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-05-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Young woman, 24, slim. Light hair worn loose or in a ponytail [colour per Q-05], shy self-assured manner of a clever newcomer. Modest European student clothes; a large backpack; a campus map in one hand; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-05-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Young woman, 24, slim. Light hair worn loose or in a ponytail [colour per Q-05], shy self-assured manner of a clever newcomer. Modest European student clothes; a large backpack; a campus map in one hand; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-05-04 | Pelna sylwetka przod (plecak, mapa kampusu) | ZR: ubior P1 | SC L190; A08 L85 | standard | `Photorealistic reference photo. Young woman, 24, slim. Light hair worn loose or in a ponytail [colour per Q-05], shy self-assured manner of a clever newcomer. Modest European student clothes; a large backpack; a campus map in one hand; no jewelry [PROPOZYCJA]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-05-05 | Wyraz: nieśmiala pewnosc siebie, pyta o droge | P1 korytarz | SC L188-L193 | dodatkowy | `Photorealistic reference photo. Young woman, 24, slim. Light hair worn loose or in a ponytail [colour per Q-05], shy self-assured manner of a clever newcomer. Modest European student clothes; a large backpack; a campus map in one hand; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, shy but self-assured, polite and slightly lost, asking for directions. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-05-06 | Wyraz: spokojna uwaga ("Rozumiem.") | P1 gabinet | SC L236-L237 | dodatkowy | `Photorealistic reference photo. Young woman, 24, slim. Light hair worn loose or in a ponytail [colour per Q-05], shy self-assured manner of a clever newcomer. Modest European student clothes; a large backpack; a campus map in one hand; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, calm attentive face, listening seriously. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.6 ZR-06 ZERO_E01_VERA_P2_v1 (Vera Strand, ok. 35 l. (P2))

Sceny: P2. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, about 35. The same face as the 24-year-old Vera, more self-assured and relaxed; hair pinned back more loosely [length per Q-05]. Dark practical work clothes; no jewelry [PROPOZYCJA].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-06-01 | Twarz przod | ZR: baza twarzy | SC L432; BP2 L10 | standard | `Photorealistic reference photo. Woman, about 35. The same face as the 24-year-old Vera, more self-assured and relaxed; hair pinned back more loosely [length per Q-05]. Dark practical work clothes; no jewelry [PROPOZYCJA]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-06-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Woman, about 35. The same face as the 24-year-old Vera, more self-assured and relaxed; hair pinned back more loosely [length per Q-05]. Dark practical work clothes; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-06-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Woman, about 35. The same face as the 24-year-old Vera, more self-assured and relaxed; hair pinned back more loosely [length per Q-05]. Dark practical work clothes; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-06-04 | Pelna sylwetka przod (ciemny ubior roboczy) | ZR: ubior P2 | BP2 L10 | standard | `Photorealistic reference photo. Woman, about 35. The same face as the 24-year-old Vera, more self-assured and relaxed; hair pinned back more loosely [length per Q-05]. Dark practical work clothes; no jewelry [PROPOZYCJA]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-06-05 | Wyraz: skupienie przy tablicy, mysli razem z partnerem | P2 laboratorium | SC L434-L440 | dodatkowy | `Photorealistic reference photo. Woman, about 35. The same face as the 24-year-old Vera, more self-assured and relaxed; hair pinned back more loosely [length per Q-05]. Dark practical work clothes; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, concentrating, pointing at something just out of frame, quick intelligent eyes. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-06-06 | Wyraz: cicha chwila, spojrzenie | P2 laboratorium | SC L470-L473 | dodatkowy | `Photorealistic reference photo. Woman, about 35. The same face as the 24-year-old Vera, more self-assured and relaxed; hair pinned back more loosely [length per Q-05]. Dark practical work clothes; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, quiet, holding someone's gaze for a moment, saying nothing. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-06-07 | Wyraz: domowa codziennosc przy kuchence, lyzka w reku | P2 kuchnia | SC L505, L525-L526 | dodatkowy | `Photorealistic reference photo. Woman, about 35. The same face as the 24-year-old Vera, more self-assured and relaxed; hair pinned back more loosely [length per Q-05]. Dark practical work clothes; no jewelry [PROPOZYCJA]. Shot: Waist-up portrait at a kitchen stove, a wooden spoon in her hand, calm and ordinary, glancing at someone with a small smile. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.7 ZR-07 ZERO_E01_VERA_P3_v1 (Vera Strand, ok. 49 l. (P3))

Sceny: P3. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, about 49. The same face, at the peak of her career, composed and self-assured; hair pinned up [colour per Q-05]. A dark jacket; no jewelry [PROPOZYCJA].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-07-01 | Twarz przod | ZR: baza twarzy | SC L616; BP3 L12 | standard | `Photorealistic reference photo. Woman, about 49. The same face, at the peak of her career, composed and self-assured; hair pinned up [colour per Q-05]. A dark jacket; no jewelry [PROPOZYCJA]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-07-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Woman, about 49. The same face, at the peak of her career, composed and self-assured; hair pinned up [colour per Q-05]. A dark jacket; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-07-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Woman, about 49. The same face, at the peak of her career, composed and self-assured; hair pinned up [colour per Q-05]. A dark jacket; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-07-04 | Pelna sylwetka przod (zakiet, teczka w reku) | ZR: ubior P3 | BP3 L12; SC L619 | standard | `Photorealistic reference photo. Woman, about 49. The same face, at the peak of her career, composed and self-assured; hair pinned up [colour per Q-05]. A dark jacket; no jewelry [PROPOZYCJA]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-07-05 | Wyraz: twarz kamienna | P3 korytarz | SC L627-L631 | dodatkowy | `Photorealistic reference photo. Woman, about 49. The same face, at the peak of her career, composed and self-assured; hair pinned up [colour per Q-05]. A dark jacket; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, stone-faced, as of someone who has known for a long time and can no longer pretend not to. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-07-06 | Wyraz: spokojnie, bez dramatyzmu | P3 kuchnia nocna | SC L675-L676 | dodatkowy | `Photorealistic reference photo. Woman, about 49. The same face, at the peak of her career, composed and self-assured; hair pinned up [colour per Q-05]. A dark jacket; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, calm and quiet, no drama, steady gaze. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-07-07 | Wyraz: metodyczne pakowanie | P3 gabinet | SC L706-L708 | dodatkowy | `Photorealistic reference photo. Woman, about 49. The same face, at the peak of her career, composed and self-assured; hair pinned up [colour per Q-05]. A dark jacket; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, calm methodical concentration while packing, eyes lowered. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.8 ZR-08 ZERO_E01_VERA_P4_v1 (Vera Strand, ok. 52 l. (P4))

Sceny: P4. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, about 52. The same face, a more ascetic and closed manner; short hair with the first grey strands [per Q-05]. A plain grey academic blouse; no jewelry [PROPOZYCJA].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-08-01 | Twarz przod | ZR: baza twarzy | SC L870-L871; BP4 L12 | standard | `Photorealistic reference photo. Woman, about 52. The same face, a more ascetic and closed manner; short hair with the first grey strands [per Q-05]. A plain grey academic blouse; no jewelry [PROPOZYCJA]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-08-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Woman, about 52. The same face, a more ascetic and closed manner; short hair with the first grey strands [per Q-05]. A plain grey academic blouse; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-08-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Woman, about 52. The same face, a more ascetic and closed manner; short hair with the first grey strands [per Q-05]. A plain grey academic blouse; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-08-04 | Pelna sylwetka przod (szara bluzka akademicka) | ZR: ubior P4 | BP4 L12 | standard | `Photorealistic reference photo. Woman, about 52. The same face, a more ascetic and closed manner; short hair with the first grey strands [per Q-05]. A plain grey academic blouse; no jewelry [PROPOZYCJA]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-08-05 | Wyraz: nic, absolutnie nic (czyta artykul) | P4 gabinet Oslo | SC L882-L884 | dodatkowy | `Photorealistic reference photo. Woman, about 52. The same face, a more ascetic and closed manner; short hair with the first grey strands [per Q-05]. A plain grey academic blouse; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, completely blank face, eyes moving as if reading, nothing visible. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-08-06 | Wyraz: cichy szept, przy oknie | P4 okno | SC L900-L903 | dodatkowy | `Photorealistic reference photo. Woman, about 52. The same face, a more ascetic and closed manner; short hair with the first grey strands [per Q-05]. A plain grey academic blouse; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, saying one quiet word to herself, lips barely moving, eyes on a rainy window. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.9 ZR-09 ZERO_E01_VERA_DZIS_v1 (Vera Strand, 64 l. (dzis))

Sceny: sc. 3 (BSL-4), 8 (mieszkanie Oslo), 14 (hotel Oslo). **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, 64, tall. Grey short-cropped hair [grey or grey-blond per Q-05], no make-up, no jewelry, an uncompromising face; economical precise movements. A plain dark outfit [per scene sheet].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-09-01 | Twarz przod | ZR: baza twarzy | A02 L50 | standard | `Photorealistic reference photo. Woman, 64, tall. Grey short-cropped hair [grey or grey-blond per Q-05], no make-up, no jewelry, an uncompromising face; economical precise movements. A plain dark outfit [per scene sheet]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-09-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Woman, 64, tall. Grey short-cropped hair [grey or grey-blond per Q-05], no make-up, no jewelry, an uncompromising face; economical precise movements. A plain dark outfit [per scene sheet]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-09-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Woman, 64, tall. Grey short-cropped hair [grey or grey-blond per Q-05], no make-up, no jewelry, an uncompromising face; economical precise movements. A plain dark outfit [per scene sheet]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-09-04 | Pelna sylwetka przod: kombinezon P3 (pelna ochrona, wizjer podniesiony) | ZR: ubior sc. 3 | SC L266; A02 L50 | standard | `Photorealistic reference photo. Woman, 64, tall. Grey short-cropped hair [grey or grey-blond per Q-05], no make-up, no jewelry, an uncompromising face; economical precise movements. Shot: Full-length standing portrait, front view, wearing a full-protection P3 laboratory coverall with the visor raised so that the face is visible, gloved hands. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-09-05 | Pelna sylwetka przod: luzny szary sweter domowy (sc. 8) | sc. 8 | BS8 L12 | dodatkowy | `Photorealistic reference photo. Woman, 64, tall. Grey short-cropped hair [grey or grey-blond per Q-05], no make-up, no jewelry, an uncompromising face; economical precise movements. Shot: Full-length standing portrait, front view, wearing a loose grey home sweater and dark trousers. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-09-06 | Pelna sylwetka przod: ubior hotelowy (sc. 14) [BRAK DANYCH; PROPOZYCJA: dark neutral top] | sc. 14 (BRAK DANYCH w SC) | SC L1183-L1184 | dodatkowy | `Photorealistic reference photo. Woman, 64, tall. Grey short-cropped hair [grey or grey-blond per Q-05], no make-up, no jewelry, an uncompromising face; economical precise movements. Shot: Full-length standing portrait, front view, wearing a plain dark neutral top and trousers, no jewelry. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-09-07 | Wyraz: spokoj po bardzo wielu latach (sc. 3) | sc. 3 | SC L268-L271 | dodatkowy | `Photorealistic reference photo. Woman, 64, tall. Grey short-cropped hair [grey or grey-blond per Q-05], no make-up, no jewelry, an uncompromising face; economical precise movements. A plain dark outfit [per scene sheet]. Shot: Head-and-shoulders portrait, long calm look, the peace of someone who has reached where she wanted to go, not hesitating. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-09-08 | Wyraz: skupienie, kalkulacja (sc. 8) | sc. 8 | SC L813-L816 | dodatkowy | `Photorealistic reference photo. Woman, 64, tall. Grey short-cropped hair [grey or grey-blond per Q-05], no make-up, no jewelry, an uncompromising face; economical precise movements. A plain dark outfit [per scene sheet]. Shot: Head-and-shoulders portrait, concentration, quietly calculating while reading a screen. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-09-09 | Wyraz: absolutna, zimna pustka (sc. 14) | sc. 14 | SC L1184-L1185 | dodatkowy | `Photorealistic reference photo. Woman, 64, tall. Grey short-cropped hair [grey or grey-blond per Q-05], no make-up, no jewelry, an uncompromising face; economical precise movements. A plain dark outfit [per scene sheet]. Shot: Head-and-shoulders portrait, no triumph, an absolute cold emptiness, as if only now understanding the full weight of what she has done. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-09-10 | Dlonie (kadr bez twarzy): dwie dlonie, ktorym sie przyglada | sc. 14 koniec; kadr z dlonmi | SC L1222; A03o L111 | dodatkowy | `Photorealistic reference photo. Close-up of two bare hands held open and still, no face in frame, cold light, no rings, no jewelry. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.10 ZR-10 ZERO_E01_DABROWSKI_P1_v1 (Marek Dabrowski, 30 l. (P1))

Sceny: P1. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Man, 30. Unshaven, an intelligent slightly absent-minded look; attentive when he looks at someone. An oversized sweatshirt, a coffee cup in one hand; no tie, no jacket.`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-10-01 | Twarz przod | ZR: baza twarzy | SC L204; A02 L98 | standard | `Photorealistic reference photo. Man, 30. Unshaven, an intelligent slightly absent-minded look; attentive when he looks at someone. An oversized sweatshirt, a coffee cup in one hand; no tie, no jacket. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-10-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Man, 30. Unshaven, an intelligent slightly absent-minded look; attentive when he looks at someone. An oversized sweatshirt, a coffee cup in one hand; no tie, no jacket. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-10-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Man, 30. Unshaven, an intelligent slightly absent-minded look; attentive when he looks at someone. An oversized sweatshirt, a coffee cup in one hand; no tie, no jacket. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-10-04 | Pelna sylwetka przod (za duza bluza, kawa) | ZR: ubior P1 | SC L204 | standard | `Photorealistic reference photo. Man, 30. Unshaven, an intelligent slightly absent-minded look; attentive when he looks at someone. An oversized sweatshirt, a coffee cup in one hand; no tie, no jacket. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-10-05 | Wyraz: sekunda zaskoczenia, potem profesjonalna maska | P1 drzwi gabinetu | SC L205-L206; A03o L48 | dodatkowy | `Photorealistic reference photo. Man, 30. Unshaven, an intelligent slightly absent-minded look; attentive when he looks at someone. An oversized sweatshirt, a coffee cup in one hand; no tie, no jacket. Shot: Head-and-shoulders portrait, one second of surprise as if he had forgotten someone was coming, then a composed professional mask. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-10-06 | Wyraz: uwazne zainteresowanie | P1 gabinet | SC L247-L248 | dodatkowy | `Photorealistic reference photo. Man, 30. Unshaven, an intelligent slightly absent-minded look; attentive when he looks at someone. An oversized sweatshirt, a coffee cup in one hand; no tie, no jacket. Shot: Head-and-shoulders portrait, attentive interest, not judging, slight nod. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.11 ZR-11 ZERO_E01_DABROWSKI_P2_v1 (Marek Dabrowski, ok. 41 l. (P2))

Sceny: P2. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Man, about 41. The same face as the 30-year-old Marek, less scattered and more grounded. A work shirt with the sleeves rolled up; no tie, no jacket.`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-11-01 | Twarz przod | ZR: baza twarzy | BP2 L11; A08 L93 | standard | `Photorealistic reference photo. Man, about 41. The same face as the 30-year-old Marek, less scattered and more grounded. A work shirt with the sleeves rolled up; no tie, no jacket. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-11-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Man, about 41. The same face as the 30-year-old Marek, less scattered and more grounded. A work shirt with the sleeves rolled up; no tie, no jacket. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-11-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Man, about 41. The same face as the 30-year-old Marek, less scattered and more grounded. A work shirt with the sleeves rolled up; no tie, no jacket. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-11-04 | Pelna sylwetka przod (koszula robocza) | ZR: ubior P2 | BP2 L11 | standard | `Photorealistic reference photo. Man, about 41. The same face as the 30-year-old Marek, less scattered and more grounded. A work shirt with the sleeves rolled up; no tie, no jacket. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-11-05 | Wyraz: milczacy namysl przy tablicy | P2 laboratorium | SC L446-L448 | dodatkowy | `Photorealistic reference photo. Man, about 41. The same face as the 30-year-old Marek, less scattered and more grounded. A work shirt with the sleeves rolled up; no tie, no jacket. Shot: Head-and-shoulders portrait, looking at a blackboard in silence, thoughtful. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-11-06 | Wyraz: cieplo przy dziecku (bierze ja na rece) | P2 kuchnia | SC L522 | dodatkowy | `Photorealistic reference photo. Man, about 41. The same face as the 30-year-old Marek, less scattered and more grounded. A work shirt with the sleeves rolled up; no tie, no jacket. Shot: Head-and-shoulders portrait, warm smile as he lifts a small child into his arms. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.12 ZR-12 ZERO_E01_DABROWSKI_P3_v1 (Marek Dabrowski, ok. 55 l. (P3))

Sceny: P3. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Man, about 55. The same face, grey hair, still handsome but tired and closed. [Academic sweater or suit per Q-07]; no jewelry [PROPOZYCJA].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-12-01 | Twarz przod | ZR: baza twarzy | BP3 L13 | standard | `Photorealistic reference photo. Man, about 55. The same face, grey hair, still handsome but tired and closed. [Academic sweater or suit per Q-07]; no jewelry [PROPOZYCJA]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-12-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Man, about 55. The same face, grey hair, still handsome but tired and closed. [Academic sweater or suit per Q-07]; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-12-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Man, about 55. The same face, grey hair, still handsome but tired and closed. [Academic sweater or suit per Q-07]; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-12-04 | Pelna sylwetka przod, wariant A (Q-07): sweter akademicki | ZR: ubior P3 (A) | BP3 L13 | standard | `Photorealistic reference photo. Man, about 55. The same face, grey hair, still handsome but tired and closed. Shot: Full-length standing portrait, front view, wearing an academic knitted sweater over a shirt and trousers. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-12-05 | Pelna sylwetka przod, wariant B (Q-07): garnitur | ubior P3 (B) | A08 L94 | dodatkowy | `Photorealistic reference photo. Man, about 55. The same face, grey hair, still handsome but tired and closed. Shot: Full-length standing portrait, front view, wearing a dark suit, tired and closed in manner. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-12-06 | Wyraz: zmeczona zazylosc (pochyla sie nad biurkiem) | P3 gabinet przez szpare drzwi | SC L622-L625 | dodatkowy | `Photorealistic reference photo. Man, about 55. The same face, grey hair, still handsome but tired and closed. [Academic sweater or suit per Q-07]; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, speaking quietly with a tired easy familiarity, hand resting on a shoulder just out of frame. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-12-07 | Wyraz: dluga chwila, nie wie | P3 kuchnia nocna | SC L688-L690 | dodatkowy | `Photorealistic reference photo. Man, about 55. The same face, grey hair, still handsome but tired and closed. [Academic sweater or suit per Q-07]; no jewelry [PROPOZYCJA]. Shot: Head-and-shoulders portrait, a long pause, lost and honest, not looking away. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-12-08 | Pelna sylwetka tyl: stoi przy zlewie, patrzy w okno | P3 kuchnia nocna (tylem do kamery) | SC L678-L701 | dodatkowy | `Photorealistic reference photo. Man, about 55. The same face, grey hair, still handsome but tired and closed. [Academic sweater or suit per Q-07]; no jewelry [PROPOZYCJA]. Shot: full-length standing portrait seen from behind, the whole outfit visible. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.13 ZR-13 ZERO_E01_AGA_MALA_v1 (Aga, mala, ok. 4-5 l. (P2))

Sceny: P2 (mieszkanie, kuchnia). **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Girl, about 4 to 5 years old. Hair [BRAK DANYCH, colour to be set at approval; Q-09], a cheerful lively child. Ordinary everyday children's clothes with no logos or text; no jewelry.`

**UWAGA (Q-10):** obraz dziecka; zachowanie filtrow tresci Seedance 2.5 wobec wizerunkow dzieci jest nieznane (BRAK DANYCH, ECHO-023 niewykonany). Nie generowac tego zestawu przed odpowiedzia wlasciciela na Q-10.

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-13-01 | Twarz przod | ZR: baza twarzy | SC L511 | standard | `Photorealistic reference photo. Girl, about 4 to 5 years old. Hair [BRAK DANYCH, colour to be set at approval; Q-09], a cheerful lively child. Ordinary everyday children's clothes with no logos or text; no jewelry. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-13-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Girl, about 4 to 5 years old. Hair [BRAK DANYCH, colour to be set at approval; Q-09], a cheerful lively child. Ordinary everyday children's clothes with no logos or text; no jewelry. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-13-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Girl, about 4 to 5 years old. Hair [BRAK DANYCH, colour to be set at approval; Q-09], a cheerful lively child. Ordinary everyday children's clothes with no logos or text; no jewelry. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-13-04 | Pelna sylwetka przod | ZR: ubior P2 | SC L511 | standard | `Photorealistic reference photo. Girl, about 4 to 5 years old. Hair [BRAK DANYCH, colour to be set at approval; Q-09], a cheerful lively child. Ordinary everyday children's clothes with no logos or text; no jewelry. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-13-05 | Wyraz: smiech, biegnie do kuchni | P2 kuchnia | SC L511, L525 | dodatkowy | `Photorealistic reference photo. Girl, about 4 to 5 years old. Hair [BRAK DANYCH, colour to be set at approval; Q-09], a cheerful lively child. Ordinary everyday children's clothes with no logos or text; no jewelry. Shot: Head-and-shoulders portrait, laughing happily, as she runs to her father. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.14 ZR-14 ZERO_E01_AGA_19_v1 (Aga, 19 l. (P3))

Sceny: P3 (kuchnia, pakowanie). **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Young woman, 19. Short dark hair, an energetic young face. Casual student clothes; a backpack; no jewelry [PROPOZYCJA]; [facial resemblance to Vera per Q-06].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-14-01 | Twarz przod | ZR: baza twarzy | BP3 L15; SC L637 | standard | `Photorealistic reference photo. Young woman, 19. Short dark hair, an energetic young face. Casual student clothes; a backpack; no jewelry [PROPOZYCJA]; [facial resemblance to Vera per Q-06]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-14-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Young woman, 19. Short dark hair, an energetic young face. Casual student clothes; a backpack; no jewelry [PROPOZYCJA]; [facial resemblance to Vera per Q-06]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-14-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Young woman, 19. Short dark hair, an energetic young face. Casual student clothes; a backpack; no jewelry [PROPOZYCJA]; [facial resemblance to Vera per Q-06]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-14-04 | Pelna sylwetka przod (plecak) | ZR: ubior P3 | SC L637; BP3 L15 | standard | `Photorealistic reference photo. Young woman, 19. Short dark hair, an energetic young face. Casual student clothes; a backpack; no jewelry [PROPOZYCJA]; [facial resemblance to Vera per Q-06]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-14-05 | Wyraz: niepewna, nie drazy | P3 kuchnia | SC L647-L653 | dodatkowy | `Photorealistic reference photo. Young woman, 19. Short dark hair, an energetic young face. Casual student clothes; a backpack; no jewelry [PROPOZYCJA]; [facial resemblance to Vera per Q-06]. Shot: Head-and-shoulders portrait, concerned and not fully convinced, deciding not to press. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-14-06 | Wyraz: oburzona w obronie matki | P3 gabinet | SC L734-L735 | dodatkowy | `Photorealistic reference photo. Young woman, 19. Short dark hair, an energetic young face. Casual student clothes; a backpack; no jewelry [PROPOZYCJA]; [facial resemblance to Vera per Q-06]. Shot: Head-and-shoulders portrait, quietly indignant, protective, jaw set. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-14-07 | Wyraz: cichy, pyta "Wrocisz?" | P3 gabinet | SC L750 | dodatkowy | `Photorealistic reference photo. Young woman, 19. Short dark hair, an energetic young face. Casual student clothes; a backpack; no jewelry [PROPOZYCJA]; [facial resemblance to Vera per Q-06]. Shot: Head-and-shoulders portrait, quiet, asking something very small and very heavy, eyes steady. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.15 ZR-15 ZERO_E01_AGA_DZIS_v1 (Dr Aga Bryk, 34 l. (dzis))

Sceny: sc. 4, 7, 12, 13, 14. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, 34. Short dark hair, a focused face, a confident stride. A white doctor's coat, an ID badge, a stethoscope; no jewelry [PROPOZYCJA; ring: Q-11]; [facial resemblance to Vera per Q-06].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-15-01 | Twarz przod | ZR: baza twarzy | SC L299; BS4 L10 | standard | `Photorealistic reference photo. Woman, 34. Short dark hair, a focused face, a confident stride. A white doctor's coat, an ID badge, a stethoscope; no jewelry [PROPOZYCJA; ring: Q-11]; [facial resemblance to Vera per Q-06]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-15-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Woman, 34. Short dark hair, a focused face, a confident stride. A white doctor's coat, an ID badge, a stethoscope; no jewelry [PROPOZYCJA; ring: Q-11]; [facial resemblance to Vera per Q-06]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-15-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Woman, 34. Short dark hair, a focused face, a confident stride. A white doctor's coat, an ID badge, a stethoscope; no jewelry [PROPOZYCJA; ring: Q-11]; [facial resemblance to Vera per Q-06]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-15-04 | Pelna sylwetka przod (kitel, identyfikator, stetoskop) | ZR: ubior sc. 4, 7, 12, 14 | A02 L64; BS4 L10 | standard | `Photorealistic reference photo. Woman, 34. Short dark hair, a focused face, a confident stride. A white doctor's coat, an ID badge, a stethoscope; no jewelry [PROPOZYCJA; ring: Q-11]; [facial resemblance to Vera per Q-06]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-15-05 | Pelna sylwetka tyl (idzie korytarzem, nie odwraca sie) | sc. 13 koniec | SC L1133-L1137 | dodatkowy | `Photorealistic reference photo. Woman, 34. Short dark hair, a focused face, a confident stride. A white doctor's coat, an ID badge, a stethoscope; no jewelry [PROPOZYCJA; ring: Q-11]; [facial resemblance to Vera per Q-06]. Shot: full-length standing portrait seen from behind, the whole outfit visible. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-15-06 | Wyraz: skupienie kliniczne, rozpoznawanie anomalii | sc. 4 | SC L337-L338 | dodatkowy | `Photorealistic reference photo. Woman, 34. Short dark hair, a focused face, a confident stride. Shot: Head-and-shoulders portrait, clinical focus, not fear, a professional recognizing an anomaly, wearing disposable gloves. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-15-07 | Wyraz: zmeczenie opanowane, oczy suche | sc. 13 | SC L1110-L1111 | dodatkowy | `Photorealistic reference photo. Woman, 34. Short dark hair, a focused face, a confident stride. A white doctor's coat, an ID badge, a stethoscope; no jewelry [PROPOZYCJA; ring: Q-11]; [facial resemblance to Vera per Q-06]. Shot: Head-and-shoulders portrait, dry eyes, too tired to cry, composed. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-15-08 | Wyraz: chwila peknieca (chce sie zatrzymac) | sc. 13 | A07 L131 | dodatkowy | `Photorealistic reference photo. Woman, 34. Short dark hair, a focused face, a confident stride. A white doctor's coat, an ID badge, a stethoscope; no jewelry [PROPOZYCJA; ring: Q-11]; [facial resemblance to Vera per Q-06]. Shot: Head-and-shoulders portrait, for one second she wants to stop, visible only in the eyes and the breath, then it is gone. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-15-09 | Wyraz: zdumienie nad wynikiem w laboratorium | sc. 14 | SC L1213-L1219 | dodatkowy | `Photorealistic reference photo. Woman, 34. Short dark hair, a focused face, a confident stride. A white doctor's coat, an ID badge, a stethoscope; no jewelry [PROPOZYCJA; ring: Q-11]; [facial resemblance to Vera per Q-06]. Shot: Head-and-shoulders portrait, hands steady, staring at a result on a screen, stunned and silent. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.16 ZR-16 ZERO_E01_PAWEL_v1 (Dr Pawel Bryk, 38 l.)

Sceny: sc. 4, 7, 12. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Man, 38, tall. Dark hair, a trace of a beard, a warm calm manner of someone who likes to explain. Green surgeon's scrubs (scenes 4, 7); no jewelry [PROPOZYCJA; ring: Q-11].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-16-01 | Twarz przod | ZR: baza twarzy | BS4 L11; A02 L76 | standard | `Photorealistic reference photo. Man, 38, tall. Dark hair, a trace of a beard, a warm calm manner of someone who likes to explain. Green surgeon's scrubs (scenes 4, 7); no jewelry [PROPOZYCJA; ring: Q-11]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-16-02 | Twarz 3/4 lewy | ZR | jw. | standard | `Photorealistic reference photo. Man, 38, tall. Dark hair, a trace of a beard, a warm calm manner of someone who likes to explain. Green surgeon's scrubs (scenes 4, 7); no jewelry [PROPOZYCJA; ring: Q-11]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-16-03 | Twarz 3/4 prawy | ZR | jw. | standard | `Photorealistic reference photo. Man, 38, tall. Dark hair, a trace of a beard, a warm calm manner of someone who likes to explain. Green surgeon's scrubs (scenes 4, 7); no jewelry [PROPOZYCJA; ring: Q-11]. Shot: three-quarter portrait, face turned toward the right of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-16-04 | Pelna sylwetka przod (zielony fartuch chirurga) | ZR: ubior sc. 4, 7 | BS4 L11; BS7 L15 | standard | `Photorealistic reference photo. Man, 38, tall. Dark hair, a trace of a beard, a warm calm manner of someone who likes to explain. Green surgeon's scrubs (scenes 4, 7); no jewelry [PROPOZYCJA; ring: Q-11]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-16-05 | Pelna sylwetka lezaca, OIT (sc. 12) [PROPOZYCJA: hospital gown, IV line, monitor lead] | sc. 12 | BS12 L13; A08 L66-L70 | dodatkowy | `Photorealistic reference photo. Man, 38, tall. Dark hair, a trace of a beard, a warm calm manner of someone who likes to explain. Shot: Full-length portrait of a man lying in a hospital bed with the head raised, wearing a plain hospital gown, an IV line in one hand and a monitor lead, fever flush on the face. Plain pale neutral background, soft dim night-time light, sharp focus, no text, no logo, no other people.` |
| RF-16-06 | Wyraz: cieply, tlumaczy | sc. 4, 7 | A02 L76 | dodatkowy | `Photorealistic reference photo. Man, 38, tall. Dark hair, a trace of a beard, a warm calm manner of someone who likes to explain. Green surgeon's scrubs (scenes 4, 7); no jewelry [PROPOZYCJA; ring: Q-11]. Shot: Head-and-shoulders portrait, warm and explaining, mid-sentence, friendly. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-16-07 | Wyraz: goraczka, spokojny glos | sc. 12 | SC L1052, L1057 | dodatkowy | `Photorealistic reference photo. Man, 38, tall. Dark hair, a trace of a beard, a warm calm manner of someone who likes to explain. Green surgeon's scrubs (scenes 4, 7); no jewelry [PROPOZYCJA; ring: Q-11]. Shot: Head-and-shoulders portrait, flushed with fever, calm tired eyes, lips slightly dry. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-16-08 | Wyraz: zamkniete oczy | sc. 12 | SC L1087 | dodatkowy | `Photorealistic reference photo. Man, 38, tall. Dark hair, a trace of a beard, a warm calm manner of someone who likes to explain. Green surgeon's scrubs (scenes 4, 7); no jewelry [PROPOZYCJA; ring: Q-11]. Shot: Head-and-shoulders portrait, eyes closed, resting, fever flush. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.17 ZR-17 ZERO_E01_PREZENTERKA_v1 (Prezenterka (T-10 i T-1))

Sceny: wstawki T-10, T-1. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, about 35 to 40. Professional hairstyle, a calm controlled news-anchor manner. A plain blouse in a dark neutral colour [PROPOZYCJA; costume detail UNKNOWN, RZ-18: SC L1144 says the same blouse, the navy blazer from BW10 L10 is not adopted]; in the last bulletin the same outfit on a second day, exhausted face; no readable logos.`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-17-01 | Twarz T-10 (spokojna, profesjonalna) | T-10 | BW10 L10; SC L357 | standard | `Photorealistic reference photo. Woman, about 35 to 40. Professional hairstyle, a calm controlled news-anchor manner. A plain blouse in a dark neutral colour [PROPOZYCJA; costume detail UNKNOWN, RZ-18: SC L1144 says the same blouse, the navy blazer from BW10 L10 is not adopted]; in the last bulletin the same outfit on a second day, exhausted face; no readable logos. Shot: Frontal head-and-shoulders portrait, calm professional news-anchor expression, plain blouse. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-17-02 | Twarz T-1 (ten sam strój drugi dzien, wyczerpana) | T-1 | BW1 L12; SC L1144 | standard | `Photorealistic reference photo. Woman, about 35 to 40. Professional hairstyle, a calm controlled news-anchor manner. A plain blouse in a dark neutral colour [PROPOZYCJA; costume detail UNKNOWN, RZ-18: SC L1144 says the same blouse, the navy blazer from BW10 L10 is not adopted]; in the last bulletin the same outfit on a second day, exhausted face; no readable logos. Shot: Frontal head-and-shoulders portrait, the same outfit as the day before, exhausted, professionalism held by willpower. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-17-03 | Twarz przod | ZR: baza twarzy | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 35 to 40. Professional hairstyle, a calm controlled news-anchor manner. A plain blouse in a dark neutral colour [PROPOZYCJA; costume detail UNKNOWN, RZ-18: SC L1144 says the same blouse, the navy blazer from BW10 L10 is not adopted]; in the last bulletin the same outfit on a second day, exhausted face; no readable logos. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-17-04 | Twarz 3/4 | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 35 to 40. Professional hairstyle, a calm controlled news-anchor manner. A plain blouse in a dark neutral colour [PROPOZYCJA; costume detail UNKNOWN, RZ-18: SC L1144 says the same blouse, the navy blazer from BW10 L10 is not adopted]; in the last bulletin the same outfit on a second day, exhausted face; no readable logos. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-17-05 | Pelna sylwetka przod | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 35 to 40. Professional hairstyle, a calm controlled news-anchor manner. A plain blouse in a dark neutral colour [PROPOZYCJA; costume detail UNKNOWN, RZ-18: SC L1144 says the same blouse, the navy blazer from BW10 L10 is not adopted]; in the last bulletin the same outfit on a second day, exhausted face; no readable logos. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.18 ZR-18 ZERO_E01_JOANNA_v1 (Joanna, pielegniarka)

Sceny: sc. 4, 13. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, 40 or older. A calm professional manner. A nurse's uniform; no jewelry [PROPOZYCJA].`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-18-01 | Twarz przod | ZR: baza twarzy | (opis bazowy) | standard | `Photorealistic reference photo. Woman, 40 or older. A calm professional manner. A nurse's uniform; no jewelry [PROPOZYCJA]. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-18-02 | Twarz 3/4 | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Woman, 40 or older. A calm professional manner. A nurse's uniform; no jewelry [PROPOZYCJA]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-18-03 | Pelna sylwetka przod | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Woman, 40 or older. A calm professional manner. A nurse's uniform; no jewelry [PROPOZYCJA]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.19 ZR-19 ZERO_E01_BEATA_v1 (Beata, kolezanka z PSE)

Sceny: sc. 11. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, about 40. Short light hair, a visibly tense expression. Work clothes.`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-19-01 | Twarz przod | ZR: baza twarzy | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 40. Short light hair, a visibly tense expression. Work clothes. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-19-02 | Twarz 3/4 | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 40. Short light hair, a visibly tense expression. Work clothes. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-19-03 | Pelna sylwetka przod | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 40. Short light hair, a visibly tense expression. Work clothes. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.20 ZR-20 ZERO_E01_PREMIER_v1 (Premier)

Sceny: wstawka T-1. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Man, about 55. Pale, a week without sleep. A suit, reading from a sheet of paper.`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-20-01 | Twarz przod | ZR: baza twarzy | (opis bazowy) | standard | `Photorealistic reference photo. Man, about 55. Pale, a week without sleep. A suit, reading from a sheet of paper. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-20-02 | Twarz 3/4 | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Man, about 55. Pale, a week without sleep. A suit, reading from a sheet of paper. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-20-03 | Pelna sylwetka przod | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Man, about 55. Pale, a week without sleep. A suit, reading from a sheet of paper. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.21 ZR-21 ZERO_E01_EPIDEMIOLOG_v1 (Epidemiolog (kobieta))

Sceny: wstawka T-5. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, about 50. Tired, no make-up, speaks without sugar-coating. A dark blazer.`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-21-01 | Twarz przod | ZR: baza twarzy | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 50. Tired, no make-up, speaks without sugar-coating. A dark blazer. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-21-02 | Twarz 3/4 | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 50. Tired, no make-up, speaks without sugar-coating. A dark blazer. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-21-03 | Pelna sylwetka przod | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 50. Tired, no make-up, speaks without sugar-coating. A dark blazer. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.22 ZR-22 ZERO_E01_RZECZNICZKA_WHO_v1 (Rzeczniczka WHO)

Sceny: sc. 14. **Opis bazowy EN** (PROPOZYCJA REZYSERSKA; teksty w nawiasach kwadratowych do zatwierdzenia, Q-09 i wskazane Q): `Woman, about 50. Composed face. Formal dark clothing [PROPOZYCJA], reading from a sheet of paper.`

| ID obrazu | Rodzaj / kadr | Uzycie | Zrodlo sceny | Zestaw | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|---|
| RF-22-01 | Twarz przod | ZR: baza twarzy | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 50. Composed face. Formal dark clothing [PROPOZYCJA], reading from a sheet of paper. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-22-02 | Twarz 3/4 | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 50. Composed face. Formal dark clothing [PROPOZYCJA], reading from a sheet of paper. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-22-03 | Pelna sylwetka przod | ZR | (opis bazowy) | standard | `Photorealistic reference photo. Woman, about 50. Composed face. Formal dark clothing [PROPOZYCJA], reading from a sheet of paper. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |

### 8.23 Liczba obrazow referencyjnych w zestawach ZR

Kolumny "standardowe" i "dodatkowe" to liczby wierszy RF-nn-mm w tabelach 8.1-8.22 (zestawienie wygenerowane skryptem z tych tabel). Do zadania w trybie referencji wchodza obrazy standardowe wariantow wystepujacych w klipie, plus dodatkowe wg potrzeby; suma obrazow w zadaniu nie moze przekroczyc 30 (flash: 10; `R003 L62`).

| Zestaw | Nazwa zestawu | Obrazy standardowe | Obrazy dodatkowe |
|---|---|---|---|
| ZR-01 | ZERO_E01_KAROLINA_v1 | 4 | 7 |
| ZR-02 | ZERO_E01_MICHAL_v1 | 4 | 6 |
| ZR-03 | ZERO_E01_MARTA_v1 | 4 | 6 |
| ZR-04 | ZERO_E01_TOMEK_v1 | 4 | 2 |
| ZR-05 | ZERO_E01_VERA_P1_v1 | 4 | 2 |
| ZR-06 | ZERO_E01_VERA_P2_v1 | 4 | 3 |
| ZR-07 | ZERO_E01_VERA_P3_v1 | 4 | 3 |
| ZR-08 | ZERO_E01_VERA_P4_v1 | 4 | 2 |
| ZR-09 | ZERO_E01_VERA_DZIS_v1 | 4 | 6 |
| ZR-10 | ZERO_E01_DABROWSKI_P1_v1 | 4 | 2 |
| ZR-11 | ZERO_E01_DABROWSKI_P2_v1 | 4 | 2 |
| ZR-12 | ZERO_E01_DABROWSKI_P3_v1 | 4 | 4 |
| ZR-13 | ZERO_E01_AGA_MALA_v1 | 4 | 1 |
| ZR-14 | ZERO_E01_AGA_19_v1 | 4 | 3 |
| ZR-15 | ZERO_E01_AGA_DZIS_v1 | 4 | 5 |
| ZR-16 | ZERO_E01_PAWEL_v1 | 4 | 4 |
| ZR-17 | ZERO_E01_PREZENTERKA_v1 | 5 | 0 |
| ZR-18 | ZERO_E01_JOANNA_v1 | 3 | 0 |
| ZR-19 | ZERO_E01_BEATA_v1 | 3 | 0 |
| ZR-20 | ZERO_E01_PREMIER_v1 | 3 | 0 |
| ZR-21 | ZERO_E01_EPIDEMIOLOG_v1 | 3 | 0 |
| ZR-22 | ZERO_E01_RZECZNICZKA_WHO_v1 | 3 | 0 |

### 8.24 Referencje drobnych rol bez zestawu ZR (opcjonalne; dodatkowe)

Role z opisem w prompcie, bez zestawu ZR (sekcja 9.2); obrazy dodatkowe, ktore mozna dolozyc do zadania w trybie referencji. Minimalny zestaw: portret i/lub sylwetka. Brak referencji twarzy dla: Marcina, Piotra, grupy studentow, mezczyzn na pokladzie, CH-28, CH-30 (RF-Z7).

| ID obrazu | Rola | Rodzaj / kadr | Zrodlo | Opis do wygenerowania (EN, PROPOZYCJA REZYSERSKA) |
|---|---|---|---|---|
| RF-CH-11-01 | Agnieszka, pracownica PSE (sc. 11) (CH-11) | Twarz przod | BS11 L14 | `Photorealistic reference photo. Woman, about 30 to 35. [Hair colour and length to be set at approval, different from Ela]; ordinary work clothes; a laptop under one arm. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-11-02 | Agnieszka, pracownica PSE (sc. 11) (CH-11) | Pelna sylwetka przod z laptopem | BS11 L14; SC L1033 | `Photorealistic reference photo. Woman, about 30 to 35. [Hair colour and length to be set at approval, different from Ela]; ordinary work clothes; a laptop under one arm. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-12-01 | Ela, pracownica PSE (sc. 11) (CH-12) | Twarz przod | BS11 L14 | `Photorealistic reference photo. Woman, about 30 to 35. [Hair colour and length to be set at approval, different from Agnieszka]; ordinary work clothes; a laptop under one arm. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-12-02 | Ela, pracownica PSE (sc. 11) (CH-12) | Pelna sylwetka przod z laptopem | BS11 L14; SC L1033 | `Photorealistic reference photo. Woman, about 30 to 35. [Hair colour and length to be set at approval, different from Agnieszka]; ordinary work clothes; a laptop under one arm. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-13-01 | Dyzurna (sc. 6) (CH-13) | Pelna sylwetka przod (maly plan, daleko) | BS6 L12; SC L540 | `Photorealistic reference photo. Woman, about 30. [Hair to be set at approval]; ordinary work clothes; a handset in one hand. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-15-01 | Lekarz z Berlina (ekran wideokonferencji, sc. 7) (CH-15) | Portret na ekranie wideokonferencji (glowa i ramiona) | BS7 L13 | `Photorealistic reference photo. Man, about 45. A tired face, glasses, a dark shirt. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-21-01 | Kobieta przy konsoli ESA (sc. 14) (CH-21) | Profil/tyl przy konsoli (glowa i ramiona) | BZD L17; SC L1189 | `Photorealistic reference photo. Woman, about 40. [Hair to be set at approval]; ordinary control-room clothes. Shot: full-length standing portrait seen from behind, the whole outfit visible. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-22-01 | Studentka (P1) (CH-22) | Pelna sylwetka przod | SC L196-L200; BP1 L12 | `Photorealistic reference photo. Young woman. Student clothes of the P1 period [no logos or text]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-23-01 | Doktorantka (P3) (CH-23) | Twarz 3/4 (widoczna przez szpare drzwi) | SC L622-L625; BP3 L14 | `Photorealistic reference photo. Woman, about 27. Light hair, a blouse; [face to be set at approval]. Shot: three-quarter portrait, face turned toward the left of the frame, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-23-02 | Doktorantka (P3) (CH-23) | Pelna sylwetka przod | BP3 L14 | `Photorealistic reference photo. Woman, about 27. Light hair, a blouse; [face to be set at approval]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-24-01 | Pacjent (sc. 4) (CH-24) | Twarz przod (goraczka) | SC L318-L319; BS4 L13 | `Photorealistic reference photo. Man, about 45. Feverish, flushed face; a hospital gown. Shot: frontal head-and-shoulders portrait, eyes to camera, neutral expression. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-25-01 | Rezydentka (sc. 7, za szyba) (CH-25) | Pelna sylwetka przod | SC L796 | `Photorealistic reference photo. Young woman, [age to be set]. Hospital clothes suitable for the ward; [hair to be set at approval]. Shot: full-length standing portrait, front view, arms relaxed, the whole outfit visible from head to toe. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |
| RF-CH-19-01 | Wicepremier Wolska (T-1; bez zblizenia twarzy) (CH-19) | Pelna sylwetka tyl (bez twarzy) | SC L1151-L1153; BW1 L14 | `Photorealistic reference photo. Woman, about 48 [or about 58, Q-12]. A dark blazer; seen only from behind or as a soft silhouette (the camera never shows her face up close). Shot: full-length standing portrait seen from behind, the whole outfit visible. Plain light-grey studio background, soft even daylight, sharp focus, no text, no logo, no other people.` |


## 9. Plan referencji w Seedance 2.5 (zestawy obrazow, liczba obrazow, glos)

Zrodlo mozliwosci: sekcja 7 (K-2..K-8, K-11, K-13, K-25). Plan jest PROPOZYCJA REZYSERSKA. Badania opisuja zasoby `asset://<ID>` (gotowe "digital characters" i zasoby autoryzowanych osob; `R003 L29`, `R003 L197`), natomiast nie opisuja zapisanych w narzedziu profili postaci tworzonych z opisu tekstowego lub z obrazow projektu, a zakres uzycia `asset://` w tym projekcie: BRAK DANYCH (Q-09). Plan przyjmuje wariant bez `asset://`: tozsamosc postaci w zadaniu niosa obrazy `reference_image` podane w tym zadaniu, a barwe glosu probka `reference_audio` (K-3, K-7). Plan porzadkuje, ktore zestawy obrazow (ZR) i ktore probki glosu (VOICE_*) wchodza do ktorych zadan. Droga dostepu do narzedzia (API oficjalne, oficjalnego MCP brak) jest wyborem wlasciciela (K-23); plan opisuje pola niezaleznie od drogi.

### 9.1 Zasady planu

| # | Zasada | Zrodlo / oznaczenie |
|---|---|---|
| ZP-1 | Jeden zestaw ZR = jeden wariant wygladu (nie jedna osoba): Vera piec zestawow, Dabrowski trzy, Aga trzy, pozostale po jednym (postacie glowne ZR-01..ZR-16, role drobne z obrazami ZR-17..ZR-22) | W-3; PROPOZYCJA REZYSERSKA |
| ZP-2 | Nazwa zestawu: `ZERO_E01_<NAZWA>_v1` (np. `ZERO_E01_KAROLINA_v1`) to robocza etykieta folderu i plikow, nie pole API; numer wersji rosnie po kazdej zmianie referencji (Q) | PROPOZYCJA REZYSERSKA |
| ZP-3 | Do zadania w trybie referencji wchodza obrazy standardowe (RF-nn-01..04) wariantow obecnych w klipie plus dodatkowe wg potrzeby; suma obrazow w zadaniu <= 30 (flash <= 10). Wymogi plikow: BRAK DANYCH (K-5) | `R003 L62` `Seedance 2.5: 1-30 obrazow, 2.5 flash: 1-10` |
| ZP-4 | Wiazanie postaci z obrazem i glosem w prompcie przez numer referencji (wzorzec z badan: obraz 1 = bohater, barwa glosu z audio 1); dostawca opisuje kolejnosc referencji jako sposob przeciwdzialania pomyleniu postaci, glosow i kolejnosci wystepowania | `R002 L50` `Image 1 depicts the protagonist John and uses the voice timbre from Audio 1.`; `R002 L46` `characters may be mismatched with their reference images, voice timbres, or order of appearance` |
| ZP-5 | Tryb zadania (K-2): zadanie z obrazami ZR to tryb referencji (bez `first_frame`); zadanie z `first_frame` to tryb klatek: tozsamosc postaci niesie obraz klatki, bez ZR i bez `reference_audio`. Wybor per klip: Q-18 | `R003 L62` `nie lacza sie`; `R002 L30` `klatki startowej nie mozna laczyc z` |
| ZP-6 | Glos: `reference_audio` do 10 klipow po 2-30 s, lacznie do 30 s na zadanie (flash: 5 klipow); wymagany tez obraz lub wideo albo samo audio (2.5). Zrodlo glosu, jezyk probki i zgody: decyzja wlasciciela (PAKIET-004, Q-08); czy probka polska daje polska mowe: BRAK DANYCH (K-11) | `R002 L28` `do 10 klipow`; `R002 L50` `Supports audio-only input and combining audio with images or videos` |
| ZP-7 | Postac slyszana bez obrazu (Marta z telefonu w Scenie 1, Marcin): probka glosu bez obrazu postaci w zadaniu (sekcja 6.1); czy to dziala dla postaci niewidocznej: BRAK DANYCH, do testu (sekcja 13, poz. 1) | `R002 L50`; PROPOZYCJA REZYSERSKA |
| ZP-8 | Zestawy postaci starzejacych sie nie sa mieszane: np. P3 uzywa ZR-07, ZR-12 i ZR-14, nigdy wariantow "dzis" | W-3 |
| ZP-9 | Wersjonowanie: kazda zmiana referencji lub opisu = nowa wersja zestawu (`_v2`); stare wersje zostaja do konca serii, bo powtorka klipu nie odtworzy wygladu (`seed` daje tylko podobne wyniki) | `R003 L68` `similar results`; PROPOZYCJA REZYSERSKA |
| ZP-10 | Kolejnosc obrazow w zadaniu (PROPOZYCJA): najpierw obrazy postaci mowiacej, potem pozostalych postaci, na koncu tlo i rekwizyty; numer w prompcie = pozycja na liscie | `R002 L46` (kolejnosc referencji); PROPOZYCJA REZYSERSKA |
| ZP-11 | Wideo-referencja ruchu (`reference_video`, 2.5 do 10) nie wchodzi do planu E01 przed testem (K-4) | `R003 L62` `2.5: do 10` |

### 9.2 Rejestr zestawow ZR

Kolumna "Glos" = probka glosu do przygotowania (VOICE_*) albo "brak" (nie mowi albo glos z innego zrodla). Liczby obrazow zestawow: sekcja 8.23. Opis kazdego wariantu = opis bazowy EN z sekcji 8.k (nie jest powtarzany tutaj).

| ID | Nazwa zestawu | Wariant | Glos | Sceny uzycia | Uwagi |
|---|---|---|---|---|---|
| ZR-01 | `ZERO_E01_KAROLINA_v1` | Karolina 19 l. | VOICE_KAROLINA | 1, 9, 10, 14 | wlosy Q-01; kostium scen 9, 10, 14: Q-13 |
| ZR-02 | `ZERO_E01_MICHAL_v1` | Michal 22 l. | VOICE_MICHAL | 1 (+ sweter w 10, 14 jako rekwizyt) | nadruk Q-02 |
| ZR-03 | `ZERO_E01_MARTA_v1` | Marta 38 l. | VOICE_MARTA (probka rowniez dla glosu z telefonu w Scenie 1) | 2, 5, 6, 9, 11, 14 (+ glos w 1) | kostium Q-04 |
| ZR-04 | `ZERO_E01_TOMEK_v1` | Tomek 35 l. | VOICE_TOMEK | 2, 6 | brak uwag |
| ZR-05 | `ZERO_E01_VERA_P1_v1` | Vera 24 l. | VOICE_VERA_P1 | P1 | jezyk Q-08; wlosy Q-05 |
| ZR-06 | `ZERO_E01_VERA_P2_v1` | Vera ok. 35 l. | VOICE_VERA_P2 | P2 | Q-05, Q-08 |
| ZR-07 | `ZERO_E01_VERA_P3_v1` | Vera ok. 49 l. | VOICE_VERA_P3 | P3 | Q-05, Q-08 |
| ZR-08 | `ZERO_E01_VERA_P4_v1` | Vera ok. 52 l. | VOICE_VERA_P4 | P4 | Q-05, Q-08 |
| ZR-09 | `ZERO_E01_VERA_DZIS_v1` | Vera 64 l. | VOICE_VERA_DZIS | 3, 8, 14 | norweski szept `SC L281`; Q-05, Q-08 |
| ZR-10 | `ZERO_E01_DABROWSKI_P1_v1` | Dabrowski 30 l. | VOICE_DABROWSKI_P1 | P1 | brak uwag |
| ZR-11 | `ZERO_E01_DABROWSKI_P2_v1` | Dabrowski ok. 41 l. | VOICE_DABROWSKI_P2 | P2 | brak uwag |
| ZR-12 | `ZERO_E01_DABROWSKI_P3_v1` | Dabrowski ok. 55 l. | VOICE_DABROWSKI_P3 | P3 | ubior Q-07 |
| ZR-13 | `ZERO_E01_AGA_MALA_v1` | Aga 4-5 l. | VOICE_AGA_MALA (po polsku, bez napisów, ECHO-318; było: norweski wg `SC L513`; dziecko: Q-10) | P2 | **blokada Q-10** |
| ZR-14 | `ZERO_E01_AGA_19_v1` | Aga 19 l. | VOICE_AGA_19 | P3 | Q-06, Q-08 |
| ZR-15 | `ZERO_E01_AGA_DZIS_v1` | Aga 34 l. | VOICE_AGA_DZIS | 4, 7, 12, 13, 14 | Q-06, Q-11 |
| ZR-16 | `ZERO_E01_PAWEL_v1` | Pawel 38 l. | VOICE_PAWEL | 4, 7, 12 | brak uwag |
| ZR-17 | `ZERO_E01_PREZENTERKA_v1` | Prezenterka | VOICE_PREZENTERKA | wstawki T-10, T-1 | ta sama osoba (`SC L1144`) |
| ZR-18 | `ZERO_E01_JOANNA_v1` | Joanna | VOICE_JOANNA | 4, 13 | brak uwag |
| ZR-19 | `ZERO_E01_BEATA_v1` | Beata | VOICE_BEATA | 11 | brak uwag |
| ZR-20 | `ZERO_E01_PREMIER_v1` | Premier | VOICE_PREMIER | wstawka T-1 | kwestia urwana `SC L1149` |
| ZR-21 | `ZERO_E01_EPIDEMIOLOG_v1` | Epidemiolog | VOICE_EPIDEMIOLOG | wstawka T-5 | brak uwag |
| ZR-22 | `ZERO_E01_RZECZNICZKA_WHO_v1` | Rzeczniczka WHO | VOICE_RZECZNICZKA_WHO (jezyk: angielski wg `SC L1194`) | 14 | ta sama osoba w dwoch ujeciach |

Role bez zestawu ZR (opis w prompcie, bez referencji): Agnieszka, Ela, Dyzurna, Lekarz z Berlina (ekran), Operatorka ESA, Studentka, Doktorantka, Pacjent, Rezydentka, grupa studentow, Wolska (twarz nie w zblizeniu), mezczyzni na pokladzie (sc. 15), tlum. Marcin: tylko glos (bez obrazu; probka VOICE_MARCIN po decyzji PAKIET-004). Piotr: brak. Dla czesci tych rol sekcja 8.24 podaje opcjonalne obrazy dodatkowe. Probki glosu (VOICE_*) i ich zrodla: do przygotowania w PAKIET-004.

### 9.3 Mapa zestawow ZR do scen (limit 30 obrazow na zadanie)

Poziom przypisania (nie rozpisujemy scen): ktore zestawy wchodza do zadan danej sceny i czy suma obrazow standardowych miesci sie w limicie 30 (flash 10). Kolumna "Mowcy" podaje liczbe glosow (probek `reference_audio`) w zadaniu; limit probek to 10 klipow (flash 5; `R002 L28`).

| Scena / blok | Zestawy ZR w zadaniach | Suma obrazow standardowych | Mowcy w jednym zadaniu | Uwaga |
|---|---|---|---|---|
| Scena 1 (K02-K07) | ZR-01, ZR-02 | 8 + obraz tla (limit 30) | K05: Karolina, Michal, Marta (telefon) = 3 | K05: trzy glosy w jednym zadaniu mieszcza sie w limicie 10 klipow audio (`R002 L28`), ale tylko w trybie referencji (Q-18; sekcja 6) |
| Scena 2 | ZR-03, ZR-04 | 8 | 2 | brak uwag |
| P1 | ZR-05, ZR-10 | 8 | 2 (+ Studentka w opisie; kwestia 1) | studentka bez zestawu ZR |
| Scena 3 | ZR-09 | 4 | 1 (szept) | brak uwag |
| Scena 4 | ZR-15, ZR-16, ZR-18 | 11 | 2-3 | pacjent, studenci w opisie |
| Wstawka T-10 | ZR-17 | 5 | 1 | brak uwag |
| Scena 5 | ZR-03 (+ glosy Karolina i Marcin offscreen) | 4 | 3 (Marta, Karolina, Marcin) | brak uwag |
| P2 | ZR-06, ZR-11, ZR-13 | 12 | 3 | blokada ZR-13: Q-10 |
| Scena 6 | ZR-03, ZR-04 | 8 | 3 (Marta, Tomek, Dyzurna) | dyzurna bez zestawu ZR |
| Wstawka T-7 | brak zestawow ZR (ekrany, tlum, telefon Karoliny) | 0 | 0 | sekcja 10 |
| P3 | ZR-07, ZR-12, ZR-14 | 12 | 3 | brak uwag |
| Scena 7 | ZR-15, ZR-16 (przez szybe) | 8 | 2 (Aga, Lekarz z Berlina) | lekarz z Berlina na ekranie, bez zestawu ZR |
| Scena 8 | ZR-09 | 4 | 0 | kontakt "Aga": sekcja 10 |
| Wstawka T-5 | ZR-21 | 3 | 1 | brak uwag |
| P4 | ZR-08 | 4 | 1 | brak uwag |
| Scena 9 | ZR-03, ZR-01 | 8 | 2 | brak uwag |
| Scena 10 | ZR-01 | 4 | 1 | sweter jako rekwizyt |
| Scena 11 | ZR-03, ZR-19 | 7 | 2 (Marta, Beata) | Agnieszka i Ela w opisie |
| Scena 12 | ZR-15, ZR-16 | 8 | 2 | brak uwag |
| Scena 13 | ZR-15, ZR-18 | 7 | 2 | brak uwag |
| Wstawka T-1 | ZR-17, ZR-20 | 8 | 2 | Wolska w opisie, bez zblizenia |
| Scena 14 (montaz) | ZR-03, ZR-01, ZR-15, ZR-09, ZR-22 (w osobnych zadaniach) | do 8 na zadanie (dwa zestawy po 4 obrazy) | 1 | jedno ujecie = jedno zadanie |
| Scena 15 | brak | 0 | 0 | tylko kadry bez twarzy (CH-27) |

## 10. Kadry bez postaci i przejscia (wymog ECHO-041; S-D7)

Zakres sekcji: **dziedzina biblii postaci**. Dla kazdej postaci wypisano kadry, w ktorych postac jest TYLKO slyszana albo widoczna POSREDNIO (rekwizyt, cien, odbicie, ekran, plecy, dlonie, przez szybe lub szpare, tekst), jako rodzaj kadru bez twarzy, oraz przejscia zalezne od postaci. Kadry bez postaci zwiazane z lokacjami, rekwizytami jako takimi i dzwiekiem opisuja odpowiednio PAKIET-005, -006, -007, -023, -024; tu sa tylko te, w ktorych obecnosc postaci jest przekazana posrednio. Elementy spoza scenariusza sa oznaczone PROPOZYCJA REZYSERSKA i nie zmieniaja kanonu (G2, G3). Rodzaje kadrow wg ECHO-041 pkt 1: (a) establishing / otwierajacy, (b) detal i insert, (c) przejsciowy, (d) pusty kadr po wyjsciu postaci, (e) atmosfera/tlo, (f) przebitka (cutaway); doprecyzowanie "ekran/glos/plecy/dlonie/szyba" w kolumnie "Obecnosc posrednia".

### 10.1 Kody wykonania w Seedance 2.5 (uzywane w tabeli 10.2)

| Kod | Wykonanie | Dowod w badaniach |
|---|---|---|
| WK-A | tekst do wideo, bez obrazow referencyjnych postaci, bez `first_frame`; opis kadru + blok "Avoid:" (10.4); kamera podana w wierszu | `R003 L59` `Tekst do wideo` |
| WK-B | tryb klatek: `first_frame` = plansza kadru bez ludzi (obraz lokacji/rekwizytu) i opcjonalnie `last_frame` (2.5; flash: BRAK DANYCH); bez zestawow ZR | `R003 L60` `first_frame`; `R003 L61` `last_frame` |
| WK-C | tryb referencji: `reference_image` rekwizytu/lokacji i BEZ zestawow ZR postaci (postac nie jest wiazana); bez `first_frame` | `R003 L62` `role: "reference_image"` |
| WK-D | tekst/ekran: plansza lub grafika dodana w montazu (nie generowana w klipie); w klipie prompt "no on-screen text, no subtitles"; czytelnosc tekstu generowanego w obrazie: BRAK DANYCH | `R002 L48` `"no subtitles" and "no BGM."`; `AN3 luka L-10` |
| WK-E | glos bez obrazu postaci: probka `reference_audio` w trybie referencji (bez `first_frame`) lub glos z montazu (ciecie L/J); w klipie kadr bez postaci | `R002 L28` `do 10 klipow`; `R002 L30` `klatki startowej nie mozna laczyc z` |
| WK-T | postac tylem/z daleka/przez szybe: tryb referencji z odpowiednim zestawem ZR (postac jest wiazana) albo wariant bez ZR z rozmyta sylwetka (WK-A lub WK-B) | `R003 L62` |

Tryb klatek (WK-B) i tryb referencji (WK-C, WK-T z zestawem ZR, WK-E) sa rozlaczne w jednym zadaniu (`R003 L62` `nie lacza sie`; `R002 L54` `mutually exclusive scenarios and cannot be mixed`); zapis "WK-C lub WK-B" oznacza dwa alternatywne warianty, nigdy jedno polaczone zadanie. Wspolne: dlugosc klipu 4-30 s (`R003 L66` `2.5: 4-30 s`), wiec wpis opisujacy insert krotszy niz 4 s to klip co najmniej 4 s przyciety w montazu (RZ-21, Q-17); ostatnia klatka klipu A jako `first_frame` klipu B tam, gdzie wiersz tak mowi (`return_last_frame`: `R003 L41`); `seed` bez gwarancji identycznosci (`R003 L68` `similar results`); dzwiek z klipu mozna zastapic montazowym.

### 10.2 Wpisy: kadry bez twarzy wedlug postaci (KBP-01..KBP-50)

| ID | Postac | Rodzaj kadru / obecnosc posrednia | Opis do promptu (EN, PROPOZYCJA REZYSERSKA) | Rola narracyjna | Miejsce uzycia (scena, ujecie, zrodlo) | Wykonanie w Seedance 2.5 | Dzwiek | Oznaczenie |
|---|---|---|---|---|---|---|---|---|
| KBP-01 | Karolina, Michal | (d) pusty kadr po wyjsciu; obecnosc przez nieobecnosc | `Static wide shot of the empty low grey stone wall in front of a university building on Nowy Swiat, golden morning light from the left; the street goes on living in the background; nobody sits on or near the wall.` | oddech, czas: "Swiat trwa. Ciepło." (`SC L123`) | Scena 1, K08 (U8), 70000-75000 ms (kl. 1680-1800), `SC L122-L123`; `A03o L14`; `P002` sek. 4.1 | WK-B: `first_frame` = plansza pustego murka; kamera nieruchoma na statywie; bez zestawow ZR | ambient miasta; tramwaj za murkiem 72000-74000 ms (`P002` sek. 4.4) | KANON-SC; ujecie wg `P002` |
| KBP-02 | Karolina | (b) insert ekranu; ekran telefonu | `Close-up of a smartphone screen held in two hands, a message thread, thumbs hovering; no readable text on the screen; no face in frame.` | czas: wiadomosc Michala jak odliczanie | Wstawka T-7, `SC L600-L603`; `A05 L56` | WK-D (ekran z grafika w montazu) + opcjonalnie WK-C dla dloni; kamera: makro, statyczna; bez zestawow ZR | cichy sygnal wiadomosci | KANON-SC (zdarzenie); przypisanie SMS do wstawek: AN3 R-49 |
| KBP-03 | Karolina | (b) insert ekranu + glos; ekran z wybieranym numerem | `Close-up of a smartphone screen dialing a contact and ringing, a hand at the screen edge; no readable text; no face.` | cisza po stronie Michala | Wstawka T-5, `SC L852-L857`; sc. 10, `SC L988-L989` | WK-D (ekran w montazu); statyczne makro; bez zestawow ZR | sygnal, sygnal, poczta glosowa; automat `SC L989` `Numer jest chwilowo niedostępny.` | KANON-SC |
| KBP-04 | Karolina | (e) atmosfera; okno i niebo, Karolina poza kadrem | `Static shot of a bedroom window and a pale sky, the edge of a wooden floor in the lower frame, nobody in frame; silence.` | oddech po scenie; cisza | Scena 10 koniec, `SC L1002` `Sweter w ramionach. Okno. Niebo. Cisza.` | WK-B: `first_frame` = okno pokoju; kamera statyczna; bez zestawow ZR | cisza, "Bez muzyki" (`SC L979`) | KANON-SC + ujecie PROPOZYCJA |
| KBP-05 | Karolina | (b) detal: reka z telefonem, czarny ekran | `Close-up of one hand holding a phone with a black screen; only the hand and the phone in frame; no face.` | symbol utraty kontaktu | Scena 14 (montaz), `SC L1179`; `BZD L107` | WK-C: `reference_image` telefonu; kamera statyczna; bez zestawow ZR | cisza | KANON-SC `SC L1179`; kadr dloni PROPOZYCJA |
| KBP-06 | Karolina (glos), Marta | (b) detal: stacjonarny telefon z imieniem na wyswietlaczu; glos Karoliny z telefonu | `Close-up of a desk telephone whose display reads a name, a headset beside it; a faint young female voice with cafe noise from the receiver; nobody in frame.` | glos Karoliny przebija sie przez prace | Scena 5, `SC L383` `Wyświetlacz: "Karolina"`, kwestie `SC L388-L408` | WK-D (wyswietlacz w montazu) + WK-E: glos z probki `reference_audio` (VOICE_KAROLINA) | glos z telefonu, szum knajpy (`BS5 L12`) | KANON-SC |
| KBP-07 | Michal | (b) detal/insert; nadruk bez twarzy | `Extreme close-up of the chest of a bright light-yellow knitted sweater with exactly one printed cartoon dinosaur wearing glasses; gentle breathing; no face in frame.` | kotwica pamieci: "sweter to Michal" (`A05 L28`) | Scena 1, K03 (U3), 15000-18000 ms (kl. 360-432), `SC L73`; `A05 L24` | wg `P002` K03 (tryb referencji): ZR-02 + RF-02-06 (zblizenie nadruku); wariant bez ZR: WK-C `reference_image` swetra (RF-02-06); kamera: makro, statyczna; klip min. 4 s (`R003 L66`; RZ-21, Q-17) | ambient miasta | KANON-SC; ujecie wg `P002`; nadruk Q-02 |
| KBP-08 | Michal | (b) detal/insert; sweter na krzesle w kacie pokoju | `Medium close shot of a bright yellow knitted sweater with one printed dinosaur wearing glasses draped over a chair in the corner of a bedroom, soft afternoon light from a window; nobody in frame.` | strata: "kiedy widzimy sweter zamiast Michala" (`A05 L28`) | Scena 10 (T-5), `SC L993-L996`; `A05 L25` | Dwa rozlaczne warianty (tryb klatek i tryb referencji nie lacza sie: `R003 L62`): **wariant 1 = WK-C:** tryb referencji z `reference_image` swetra (RF-02-06), bez zestawow ZR postaci i BEZ `first_frame`/`last_frame`; powolny najazd kamery opisany w prompcie ("slow push-in toward the sweater"); **wariant 2 = WK-B:** `first_frame` = szeroki kadr pokoju ze swetrem na krzesle i `last_frame` = zblizenie swetra (2.5: `R003 L61`; flash: BRAK DANYCH), bez obrazow referencyjnych; wyglad swetra niesie klatka; wybor wariantu po tescie zerowym (sekcja 13, poz. 1) | cisza | KANON-SC `SC L993`; mebel: AN3 Q16 |
| KBP-09 | Michal, Karolina | (b) detal: dlonie z swetrem, bez twarzy | `Close-up of two hands holding a bright yellow knitted sweater against the body, not putting it on; no face in frame.` | zal, "Nie zaklada. Tylko trzyma." | Scena 10, `SC L998-L999` | WK-C: `reference_image` swetra; kamera statyczna; bez zestawow ZR | cisza | KANON-SC; kadr dloni PROPOZYCJA |
| KBP-10 | Michal | (e) atmosfera/detal: sweter jako jedyny cieply kolor w ciemnym kadrze | `Dim room, on an armchair lies a bright yellow knitted sweater with a dinosaur print, the only warm colour in a cold dark frame; nobody in frame.` | symbol, "Żółty w ciemnym kadrze" (`A05 L26`) | Scena 14 (montaz), `SC L1180-L1181` | WK-C: `reference_image` swetra + lokacji; statyczna; bez zestawow ZR | cisza | KANON-SC; mebel: AN3 Q16 |
| KBP-11 | Michal | (b) detal: ekran telefonu gasnie | `Close-up of a phone resting on an armchair arm, the screen dims and goes dark; no face, no hands.` | "Michał pisał. Teraz nie pisze." | Scena 9, `SC L954-L955` | WK-D (ekran w montazu); statyczne makro; bez zestawow ZR | telewizor gada w tle (`SC L972`) | KANON-SC |
| KBP-12 | Marta (dzwoniaca; w tym kadrze bez glosu), Karolina | (b) detal/insert: telefon wibruje na murku; obecnosc posrednia przez rekwizyt. **Wariant PROPOZYCJA REZYSERSKA:** w `P002` ten moment (E057-E061) jest poczatkiem klipu K05 z postaciami (E058: Karolina spoglada na ekran), a NIE kadrem bez postaci | `Close shot of a smartphone lying on a low stone wall, the screen glowing without readable text, a faint double buzz; nobody in frame, no hands, no face.` | zapowiedz: ktos dzwoni ("Telefon Karoliny wibruje.", `SC L90`); Marta jest slyszana dopiero po odebraniu (L08, L10 w K05, z Karolina z telefonem przy uchu, czyli w kadrze z postacia), dlatego jedynym kadrem bez postaci zwiazanym z Marta w Scenie 1 jest ten telefon | Scena 1, poczatek K05: 38000-39500 ms sceny (kl. 912-948; E057-E061, `P002` sek. 4.2); `SC L90`. Wstawienie osobnego insertu zamiast spojrzenia Karoliny (E058) wymaga korekty osi czasu w `P002` (obraz tylko; kanoniczne kwestie i ich czasy bez zmian), np. w PAKIET-024 | **WK-C:** tryb referencji z `reference_image` telefonu i tla (REF_TLO_NOWY_SWIAT z `P002`), BEZ zestawow ZR postaci i bez `reference_audio`; osobny klip min. 4 s (`R003 L66`), w montazu przyciety do 1500 ms. Klip K05 z `P002` (ZR-01, ZR-02 i probka VOICE_MARTA, sekcja 6.1) zostaje bez zmian i NIE jest tym wpisem; Marta nigdy nie jest w kadrze | wibracja telefonu na kamieniu, 2 krotkie bzyczenia (-12 dB wg `P002` E061); ambient miasta (-16 dB wg `P002` E060); bez glosu | KANON-SC (zdarzenie `SC L90`); kadr bez postaci: PROPOZYCJA REZYSERSKA; K05 wg `P002` |
| KBP-13 | Marta | (b) detal/insert; teczka zakryta papierami | `Insert: a hard-cover yellow folder lying flat on a desk, half covered by papers, a mug beside it; no hands, no face.` | tajemnica; praca kontra dom | Scena 2, `SC L154-L156`; `A05 L12`; `A03o L24` | WK-C: `reference_image` teczki; statyczne makro; klip min. 4 s (`R003 L66`), przyciecie do 1-2 s w montazu | szum sali | KANON-SC; czas insertu: A05 L12 |
| KBP-14 | Marta | (b) detal: szafa zamknieta; spojrzenie postaci jako przebitka | `Static shot of a closed grey metal cabinet in the background of a control room, soft focus, nobody in frame.` | pamiec o Piotrze: "Kamera pamieta" (`A05 L14`) | Sc. 6 `SC L582-L583`; sc. 14 tlo; `A05 L13-L14`; `A08 L39` | WK-C lub WK-B (`first_frame` szafa); kamera statyczna | szum konsol, cisza | KANON-SC; ta sama szafa w kazdej scenie (`A08 L39`) |
| KBP-15 | Marta | (b) insert: dlonie na prywatnym telefonie | `Close-up of a woman's hands unlocking a second private phone and typing a short message; no face; no readable text.` | niedopowiedzenie: do Agi | Scena 5 koniec, `SC L415-L419`; `BS5 L85` | WK-C; WK-D dla tekstu; statyczne makro | klik klawiszy | KANON-SC |
| KBP-16 | Marta | (a) tyl, plan polpelny; sylwetka plecami | `Back view of a woman seated alone at a large control console, a huge wall display in front of her, no one else in frame.` | samotnosc, skala | Scena 14 (montaz), `SC L1200-L1205`; `A03o L109` | WK-T: tryb referencji z ZR-03 (tylem); wariant bez zestawow ZR: WK-B | chlodna cisza | KANON-SC |
| KBP-17 | Marcin (tylko glos) | (b) detal: sluchawki i radio; glos z radia | `Close shot of a headset resting on a console desk and a radio unit with a red indicator light; a male voice from the headset; no person in frame.` | rzeczywistosc poza sala | Scena 5, `SC L373-L378`; `BS5 L11` | WK-C `reference_image` konsoli + WK-E (VOICE_MARCIN lub montaz) | glos z radia, lekkie znieksztalcenie | KANON-SC |
| KBP-18 | Dyzurna | (e) tlo szerokie; glos z drugiego konca sali | `Wide shot of a large control room, one small figure far away at the back holding up a handset; the foreground empty; a voice carries across the room.` | wejscie wiadomosci | Scena 6, `SC L540-L543` | WK-A lub WK-B; statyczny wide | glos daleki, poglos sali | KANON-SC |
| KBP-19 | Tomek | (d) pusty kadr; puste stanowisko | `Static medium shot of an empty operator's desk in a control room: the chair pushed back, a half-full coffee cup, a dark monitor; nobody in frame.` | nieobecnosc: "widz ma to poczuc" (`A02 L90`) | Scena 11, `SC L1009-L1012`, `SC L1032` | WK-B: `first_frame` = stanowisko; kamera: powolny najazd 3-5 s; bez zestawow ZR | szum sali | KANON-SC; ujecie PROPOZYCJA |
| KBP-20 | Vera | (d) pusty kadr po wyjsciu; pusty boks | `Static wide shot of an empty laminar flow cabinet in a BSL-4 laboratory, an empty glass vial on the bench, cold fluorescent light; nobody in frame.` | zamkniecie czynu: "Fiolka jest pusta." | Scena 3 koniec, `SC L286-L287`; `A03o L38`; `A05 L37` | WK-B: `first_frame` = plansza pustego boksu; kamera nieruchoma, 3 s+; bez zestawow ZR | szum wentylacji BSL-4 | KANON-SC |
| KBP-21 | Vera | (b) insert: karteczka na kamerze, dlon poza kadrem | `Static shot of a laboratory corner, a ceiling-mounted security camera whose lens is covered by a small yellow sticky note; no person in frame.` | planowanie: kamera slepa | Scena 3, `SC L275-L278`; `A05 L47`; `A03o L36` | WK-B: `first_frame` = kamera bez karteczki, `last_frame` = z karteczka (2.5; flash: BRAK DANYCH), zamiast animowac reke; bez zestawow ZR | cichy szelest, wentylacja | KANON-SC; wariant PROPOZYCJA |
| KBP-22 | Vera | (b) rekwizyt/tekst; krzywa "Adam" na scianie | `Static close shot of a hand-drawn growth curve on a laboratory wall among printed charts, a handwritten caption beneath it; nobody in frame.` | tajny projekt | Scena 3, `SC L272-L274` | WK-D (napis w montazu) + WK-B; statyczny | wentylacja | KANON-SC |
| KBP-23 | Vera, Dabrowski | (b) tekst/ekran; wydruk ze strona tytulowa i przypisem | `Close-up of a printed first page of a scientific paper on a desk, a pair of hands sliding it under other papers; no face.` | prawda ukryta pod papierami | Scena 8, `SC L818-L821` | WK-D; WK-C dla dloni; statyczne makro | szelest papieru | KANON-SC; tresc przypisu: AN3 R-54 |
| KBP-24 | Vera, Aga, dwie dziewczynki | (b) ekran telefonu; kontakt i zdjecie profilowe | `Over-the-hand close-up of a smartphone screen showing a contact with a tiny profile photo, a thumb hovering over the call button; the faces in the photo are not legible; no face in frame.` | niewypowiedziane | Scena 8, `SC L822-L830` | WK-D (ekran w montazu); zdjecie profilowe tylko po Q-10 | cisza; telefon ekranem do dolu: stuk | KANON-SC; Q-10 |
| KBP-25 | Vera | (e) atmosfera; okno, noc i deszcz | `Static shot of a window at night with the city of Oslo beyond, rain on the glass, nobody in frame.` | czas, miejsce, oddech | Scena 8 koniec `SC L831`; P4 `SC L898-L905` | WK-A; kamera nieruchoma | deszcz, cisza | KANON-SC; ujecie PROPOZYCJA |
| KBP-26 | Vera, Dabrowski | (b) tekst/ekran; artykul, tytul i przypis | `Close-up of the screen of an open laptop showing a scientific article, the cursor moving down to small print at the bottom of a page; no face.` | przyczyna wszystkiego | P4, `SC L876-L893`; `A05 L80` | WK-D; statyczne makro | klik, cisza | KANON-SC; tresc przypisu: AN3 R-54 |
| KBP-27 | Vera | (b) rekwizyt/tekst; tablica "Adam." | `Static close shot of a blackboard with a single freshly written handwritten word; nobody in frame.` | kulminacja P4 | P4 koniec, `SC L918-L921` | WK-D (slowo w montazu; czytelnosc tekstu generowanego: BRAK DANYCH) + WK-B | cisza | KANON-SC |
| KBP-28 | Vera | (b) dlonie bez twarzy | `Close-up of two bare hands, open and still, cold light, no rings, no jewelry; nothing else in frame.` | cena czynu: "Dłonie — nie twarz" (`A03o L111`) | Scena 14 koniec, `SC L1222`; `A01 L73` | WK-C: `reference_image` dloni (RF-09-10); statyczna kamera, 5 s (`A03o L113`); bez zestawow ZR | cisza | KANON-SC; czas: AN3 R-25 |
| KBP-29 | Vera | (e) atmosfera; wylaczony telewizor | `Static shot of a switched-off television in a hotel room, a dark glass screen reflecting a dim window; nobody in frame.` | pustka po czynie | Scena 14, `SC L1221` | WK-B; statyczna | cisza | KANON-SC; odbicie PROPOZYCJA |
| KBP-30 | Dabrowski, Vera | (b) przez szpare; drzwi uchylone | `Static shot along a university corridor toward a slightly open door; through the gap a man at a desk and a young woman leaning over it, soft focus, small in the frame.` | zdrada widziana oczami Very | P3, `SC L619-L626` | WK-T: tryb referencji z ZR-12 i opisem doktorantki; wariant bez zestawow ZR: WK-B | cisza korytarza | KANON-SC |
| KBP-31 | Dabrowski, Vera | (b) detal/insert; tablica w dwoch kolorach pisma | `Static close shot of a blackboard of equations written in two different colours of chalk; nobody in frame.` | wspolna praca zanim zobaczymy ludzi | P2 poczatek, `SC L438`, `SC L492`; `A03o L72` | WK-B: `first_frame` tablica, kamera powolny najazd; bez zestawow ZR | szum wentylacji, kreda | KANON-SC |
| KBP-32 | Dabrowski | (b) rekwizyt; czerwony segregator | `Close shot of a desk with a red binder and stacks of printouts, a coffee mug; nobody in frame.` | codziennosc ("Na twoim biurku, pod czerwonym segregatorem") | P2 kuchnia/gabinet, `SC L505-L509` | WK-C `reference_image`; statyczne | cisza | kwestia KANON-SC; kadr PROPOZYCJA |
| KBP-33 | Dabrowski | (a) plecy; przy zlewie, patrzy w okno | `Medium shot from behind of a man standing at a kitchen sink at night looking through the window at the city; his face is not visible.` | wina, cisza | P3, `SC L678-L701` | WK-T: tryb referencji z ZR-12 tylem; wariant bez zestawow ZR: WK-B | cisza, dalekie miasto | KANON-SC |
| KBP-34 | Dabrowski | brak kadru | umiera poza kadrem w Zero Day | nie generowac zadnego kadru ani referencji | `SC L47` | nie dotyczy | nie dotyczy | KANON-SC (nie pokazywany); E01-12 |
| KBP-35 | Aga (mala) | (b) rekwizyt + dzwiek; puste krzeselko, slychac zabawe | `Close shot of an empty child's high chair against a kitchen wall in warm light; from another room the muffled sound of a child playing; nobody visible.` | codziennosc zanim zobaczymy dziecko | P2 kuchnia, `SC L497-L500` | WK-C `reference_image` krzeselka; dzwiek dziecka: nie z modelu (filtr: Q-10) lub montaz | dziecieca zabawa z pokoju | KANON-SC |
| KBP-36 | Aga (mala), Pappa | (c) przejsciowy: drzwi i glos wchodzi pierwszy | `Medium kitchen shot, a doorway at the edge of the frame; a small child's voice calls from the next room before the child runs in.` | wejscie postaci glosem | P2, `SC L511-L514` | WK-T: tryb referencji z ZR-13 po Q-10 | glos dziecka po polsku, bez napisów (`SC L513`; ECHO-318, było: po norwesku) | KANON-SC; Q-10 |
| KBP-37 | Aga (dzis), pacjent | (b) detal: dlon w rekawiczce na wysypce | `Close-up of a man's neck with a symmetrical rash, a gloved fingertip tracing the line of the lesions; no face.` | rozpoznanie anomalii | Scena 4, `SC L336-L337`; `A03o L58` | WK-C `reference_image`; filtr tresci: Q-10; statyczne makro | cisza szpitala | KANON-SC |
| KBP-38 | Aga, Pawel | (b) przez szybe; dlon Agi na szybie, Pawel rozmyty | `Close shot of a hand pressed flat against a glass partition; beyond it, out of focus, a man in green scrubs gesturing to a younger colleague in a hospital corridor.` | zycie widziane przez szybe | Scena 7, `SC L795-L798` | WK-T: tryb referencji z ZR-16 w tle (wiazanie postaci) albo WK-B | wyciszony korytarz | KANON-SC |
| KBP-39 | Aga | (a) plecy; idzie korytarzem, nie odwraca sie | `Static long shot along a hospital corridor in dawn light, a woman in a white coat walking away from the camera, not turning.` | praca jako przetrwanie | Scena 13 koniec, `SC L1136-L1137` | WK-T: tryb referencji z ZR-15 tylem (RF-15-05); wariant WK-B | kroki | KANON-SC |
| KBP-40 | Aga | (b) ekran + dlonie; dwie sekwencje, rece sie nie trzesa | `Close-up over the shoulder of a laboratory monitor showing two aligned sequences side by side, steady hands on the desk; her face is not visible.` | odkrycie | Scena 14 (montaz), `SC L1213-L1216` | WK-D (ekran w montazu) + WK-C dla dloni | cisza laboratorium | KANON-SC |
| KBP-41 | Aga | (d) pusty kadr po wyjsciu; puste krzeslo przy scianie | `Static shot of an empty chair against a hospital corridor wall at dawn, a cold floor, nobody in frame.` | czas po | po Scenie 13, `SC L1110`, `SC L1137` | WK-B; kamera statyczna | cisza | PROPOZYCJA REZYSERSKA (wynika z `SC L1110`) |
| KBP-42 | Pawel | (b) detal: monitor EKG, glos serca | `Close-up of an ECG monitor showing a steady sine trace, pulse and saturation numbers, a soft rhythmic beep; no person in frame.` | czas i zycie: beep jako metronom sceny | Scena 12 poczatek, `SC L1076`, `SC L1103`; `A03o L96`; `A08 L68-L71` | WK-C `reference_image` monitora; statyczne makro; potem cofniecie jako osobny klip | beep monitora (`A08 L71`) | KANON-SC; ujecie wg A03o L96 |
| KBP-43 | Pawel, Aga | (b) dlonie; splecione, bez twarzy | `Close-up of two clasped hands, one with a hospital ID band, one gripping tighter; no faces.` | jedyny dotyk w odcinku (`A05 L92`) | Scena 12, `SC L1102`; `A05 L90` | WK-C; kamera statyczna 3-4 s; bez zestawow ZR | beep monitora | KANON-SC `SC L1102`; 4 s wg A05 |
| KBP-44 | Pawel | (c) przejsciowy; monitor milknie | `Close-up of the same ECG monitor in dim light at the moment the rhythm and the beeping stop.` | smierc poza kadrem (`A08 L75`) | Scena 12 -> 13, `A06 L145-L148` | WK-C; cieciem do korytarza; bez zestawow ZR | milknacy beep jako most (`A08 L75`) | MATERIAL-R4; ujecie PROPOZYCJA |
| KBP-45 | Lekarz z Berlina, lekarze | (b) ekran; wideokonferencja | `Wide shot of a wall monitor showing a grid of tired doctors' faces on a video call; the foreground shows the back of a chair; nobody in the room.` | zasieg kryzysu | Scena 7, `SC L769-L771`; `BS7 L13-L14` | WK-B (plansza ekranu w montazu) | glos z glosnika | KANON-SC; ujecie PROPOZYCJA |
| KBP-46 | Prezenterka, premier | (a) establishing; pusty stol studia | `Wide static shot of an empty news studio desk with a monitor and a teleprompter glow; nobody at the desk; slightly lower image quality.` | miejsce: zanim zobaczymy prezenterke | Wstawka T-10 (pierwsze ujecie), `SC L353-L356`; `A08 L47-L49` | WK-A; statyczny | dzwiek studia (diegetyczna muzyczka: AN3 R-57) | PROPOZYCJA REZYSERSKA |
| KBP-47 | Wolska | (b) sylwetka rozmyta za premierem | `Medium shot of a pale man at a lectern reading from a sheet; behind him, soft and out of focus, the silhouette of a dark-jacketed woman, no face detail.` | obserwuje, wie (`SC L1152`) | Wstawka T-1, `SC L1151-L1153`; `BW1 L14` | WK-T: tryb referencji z ZR-20, Wolska opisana w prompcie (bez zestawu ZR) | oddech sali | KANON-SC `SC L1153` (twarz nie z bliska) |
| KBP-48 | Operatorka ESA | (b) ekran; napis alarmowy | `Close-up of a control-room monitor with a blinking status line, the blurred back of a woman's head in the lower foreground.` | Ares IV jako nieobecnosc | Scena 14 (montaz), `SC L1187-L1189` | WK-D (napis w montazu) + WK-B | sygnal alarmu | KANON-SC `SC L1188` |
| KBP-49 | Piotr | (b) detal; zdjecie w teczce bez twarzy | `Close-up of a yellow folder opened a few centimetres, a photograph inside facing down or out of focus; no face visible.` | nieobecny maz | wg noty `SC L26-L27`; sc. 14 (RZ-17) | WK-C `reference_image` teczki; statyczne | cisza | PROPOZYCJA REZYSERSKA; Q-14 |
| KBP-50 | Mezczyzni na pokladzie (zwloki) | (b) kadr z daleka, bez twarzy | `Medium shot of a deck under a superstructure at dawn; work coveralls and hard hats lying on steel plates, figures seen only from a distance, motionless, no faces; a seagull lands and flies off.` | groza ciazaca; "nikt nie zyje, a maszyna plynie dalej" | Scena 15, ujecie 2, `SC L1240-L1245`; `SC L1230-L1232` | WK-A; filtr tresci: Q-10; kamera powolna | metal, wiatr, mewa; bez muzyki (`SC L1230`) | KANON-SC; ujecie PROPOZYCJA |

KBP-34 to jawny brak kadru (postac nie jest pokazywana). Postacie bez wpisu z powodu braku obecnosci posredniej w SC: Joanna, Beata, Agnieszka, Ela, Studentka, Doktorantka (patrz KBP-30), Rezydentka (KBP-38), Pacjent (KBP-37), Prezenterka/Premier/Epidemiolog na ekranie (KBP-46), Rzeczniczka WHO (na podium, w kadrze) — obecnosc w kadrze z twarza, nie posrednia.

### 10.3 Przejscia zalezne od postaci (typ, para, uzasadnienie, wykonanie, dzwiek)

Zrodla przejsc: `A06` (rzad 4; stare napisy i kolejnosc, AN3 R-01..R-04) i didaskalia SC (rzad 1: "Cięcie."). Kolejnosc scen wg SC; gdzie `A06` jest sprzeczne, podano oba zrodla (AN3 Q9). Wykonanie w Seedance 2.5: ciecie montazowe (bez klipu przejscia) albo ciaglosc klatek (ostatnia klatka klipu A jako `first_frame` klipu B; `return_last_frame` zwraca URL ostatniej klatki: `R003 L41`); dissolve i mosty dzwiekowe wykonuje montaz.

| ID | Typ | Para (wg SC) | Uzasadnienie (postac) | Wykonanie | Dzwiek | Zrodlo / oznaczenie |
|---|---|---|---|---|---|---|
| PR-01 | CUT | Scena 1 -> Scena 2 | Karolina i Michal znikaja z kadru, Marta wchodzi: ten sam ranek, inne zycie | cięcie montazowe: ostatnia klatka K08 (pusty murek) -> pierwszy klip Sceny 2; bez `last_frame` | tramwaj/ambient wygasa pod pierwszym ujeciem PSE (most L-cut) | `A06 L16-L20`; PROPOZYCJA (dzwiek) |
| PR-02 | CUT (cięcie w obrebie bloku, ten sam wiek postaci) | P2: laboratorium -> mieszkanie ("Cięcie. Mieszkanie. Inny dzień.") | Vera i Marek w tym samym wieku (ok. 35/41); przeskok czasu bez zmiany zestawu ZR | ciecie; te same zestawy ZR-06 i ZR-11; kuchnia jako nowy klip | cisza lab -> dzwieki kuchni, zabawa dziecka z pokoju | `SC L495-L500` KANON-SC |
| PR-03 | CUT | P3: korytarz -> mieszkanie wieczor -> kuchnia noca -> kilka tygodni pozniej gabinet | te same zestawy ZR P3 (ZR-07, ZR-12, ZR-14); zmiana pory i miejsca, nie wieku | ciecie; ciaglosc ubioru Very w obrebie jednego dnia (korytarz/wieczor) ma byc ta sama | cisza gesta; zegar/ambient domu (PROPOZYCJA) | `SC L634`, `SC L670`, `SC L704` KANON-SC |
| PR-04 | DISSOLVE | Scena 5 -> P2 (SC: Scena 5 -> BLOK 2 -> Scena 6) | Marta patrzy przed siebie, wspomina bliskiego -> Vera i Marek przy tablicy (A06: Marta/Piotr -> Vera/Marek) | dissolve w montazu; ostatnia klatka: twarz Marty (ZR-03), pierwsza: tablica z dwoma kolorami pisma (KBP-31) | most: oddech Marty -> kreda i wentylacja lab | `A06 L59-L63`; MATERIAL-R4; napis P2: `SC L431` |
| PR-05 | DISSOLVE | Wstawka T-7 -> P3 | ekran telefonu Karoliny (wiadomosc od bliskiej osoby) -> Vera przez szpare widzi Marka; "emocjonalne lustro" | dissolve; ostatnia klatka: ekran telefonu (KBP-02), pierwsza: korytarz z uchylonymi drzwiami (KBP-30) | sygnal wiadomosci -> cisza korytarza | `A06 L81-L85`; napis w A06 nieaktualny (AN3 R-04) |
| PR-06 | CUT (match cut na gescie) | Scena 7 -> Scena 8 | dlon Agi na szybie (`SC L798`) -> dlon Very przesuwajaca wydruk (`SC L821`): dwie kobiety, ta sama chwila skupienia | cięcie z dlonia w podobnym polozeniu w kadrze; kadry KBP-38 i KBP-23; bez zestawow ZR | cisza szpitala -> cisza mieszkania w Oslo | `A06 L96-L99`; match cut PROPOZYCJA REZYSERSKA |
| PR-07 | CUT z mostem dzwiekowym (J-cut) | Scena 11 -> Scena 12 | widz slyszy szpital (beep EKG) zanim zobaczy Pawla | beep z klipu OIT wchodzi w ostatnie sekundy Sceny 11 (montaz); klip z monitorem KBP-42 | beep monitora zaczyna sie 1-2 s przed ciecieem (PROPOZYCJA) | `A06 L138-L141`; `A08 L73` |
| PR-08 | CUT z mostem dzwiekowym | Scena 12 -> Scena 13 | monitor milknie; smierc Pawla poza kadrem; Aga na krzesle przy scianie | KBP-44 (monitor milknie) -> klip Sceny 13 z Aga (ZR-15); smierci nie pokazujemy | milkniecie beepu jako most | `A06 L145-L148`; `A08 L75` |
| PR-09 | CUT | Scena 13 -> Wstawka T-1 | Aga idzie korytarzem plecami -> studio TV z premierem | koniec KBP-39 (plecy Agi) -> klip studia | kroki urywaja sie na ciecie; ambient studia | `A06 L152-L154`; `SC L1136-L1137` |
| PR-10 | CUT (najtwardsze) | P4 -> Scena 9 | tablica "Adam." (Vera) -> salon Marty, telewizor: dwa swiaty, ktore o sobie nie wiedza | cięcie bez nakladki; KBP-27 -> klip salonu | cisza -> glos telewizora | `A06 L117-L120`; `SC L918-L921` |
| PR-11 | CUT | Scena 10 -> Scena 11 | Karolina ze swetrem -> puste krzesla PSE: dwie konsekwencje tej samej katastrofy | wariant: match na pustym meblu (krzeslo ze swetrem KBP-08 -> puste stanowisko KBP-19) | cisza pokoju -> szum sali | `A06 L131-L134`; match cut PROPOZYCJA |
| PR-12 | DISSOLVE (Vera 64 <-> 24) | Scena 3 <-> P1 (kolejnosc P1/Scena 3 wg SC: P1 przed Scena 3; A06: Scena 3 -> P1) | ta sama kobieta czterdziesci lat wczesniej; rozpoznawalnosc twarzy (`A02 L56`) | dissolve w montazu; twarz ZR-09 -> twarz ZR-05 (te same proporcje kadru, ta sama linia oczu); kolejnosc: AN3 Q9 | wentylacja BSL-4 -> ambient korytarza UW | `A06 L31-L35`; `SC L177-L181`, `SC L257`; RZ w AN3 R-02 |
| PR-13 | HARD CUT TO BLACK | Scena 14 koniec -> czarny ekran | dlonie Very -> czern | cięcie natychmiastowe, nie fade (A06); typ i dlugosc czerni: AN3 Q13 | cisza po ciecieu min. 3 s (A06) | `A06 L165-L169`; `SC L1224`; RZ: AN3 R-27 |
| PR-14 | CUT przez czern | czarny ekran (po Zero Day) -> Scena 15 (T+8) | po Verze: Bałtyk, statek bez zywych; od ludzi do pustego morza | czern z PR-13 -> KBP-50/ujecie 1 (bardzo szeroko z gory), bez zestawow ZR | cisza; potem wiatr i metal (`SC L1230`) | `SC L1224`, `SC L1226-L1230`; A06 nie ma tego przejscia (AN3 R-01) |
| PR-15 | CUT (przeskok do telewizji) | Scena 4 -> Wstawka T-10 | Aga wychodzi z sali -> kadr telewizyjny | cięcie; ostatnia klatka: Aga w drzwiach (ZR-15, tyl lub profil) | halas szpitala -> dzwiek studia | `A06 L46-L49` |

### 10.4 Zasady: jak nie dopuscic do przypadkowych postaci w kadrach bez postaci

| # | Zasada | Uzasadnienie / zrodlo | Oznaczenie |
|---|---|---|---|
| Z-1 | W kazdym kadrze bez postaci opis zaczyna sie od zdania "Nobody is in the frame" (lub "No people, no faces, no figures, no silhouettes") i konczy blokiem `Avoid:` z lista: people, faces, extra characters, silhouettes, shadows of people, reflections of people, hands (jesli nie sa wymienione), animals (jesli nie sa wymienione), text | badania opisuja negatywne ograniczenia promptem tylko dla napisow i audio (`R002 L48` `Negative constraints are supported for subtitles and audio control`); czy model respektuje zakaz postaci i cieni: BRAK DANYCH (kontrola: Z-10, QA-1) | PROPOZYCJA REZYSERSKA |
| Z-2 | Obecnosc posrednia opisywac wprost: PRZEDMIOT + MIEJSCE + stan ("the sweater lies alone on the chair; nobody wears it or holds it"), nigdy "ktos jest poza kadrem" | model dopisuje, czego nie opisano (`UAB L5-L6`) | PROPOZYCJA REZYSERSKA |
| Z-3 | Kadry z glosem poza kadrem (telefon, radio, korytarz): zrodlo dzwieku wymienione w opisie ("a faint tinny female voice from the phone speaker"), zakaz twarzy i ust; glos z probki `reference_audio` (tryb referencji) albo z montazu; po generacji sprawdzic, czy w pliku nie ma niechcianych glosow | `R002 L28`; `R002 L46` `characters may be mismatched` | PROPOZYCJA REZYSERSKA |
| Z-4 | Ekrany i teksty: "no readable text on the screen"; tekst dodany w montazu; w kadrze ekranu nie ma twarzy poza twarza z kanonu (np. ekran wideokonferencji) | `R002 L48`; AN3 luka L-10 | PROPOZYCJA REZYSERSKA |
| Z-5 | Kadry z dlonmi: "only hands in frame, no face, nothing above the wrists"; dlonie bez bizuterii tam, gdzie zasada (Karolina, Vera dzis); w dlonie nie dopisujemy obraczki (Q-11) | W-1; `SC L1222` | PROPOZYCJA REZYSERSKA |
| Z-6 | Kadry przez szybe/szpare/odbicie: ostry pierwszy plan (dlon, rama drzwi), postac rozmyta i mala; liczba widocznych osob w opisie jest liczba z SC (np. "a man at a desk and a young woman leaning over it") | `SC L622-L625`; `SC L795-L796` | PROPOZYCJA REZYSERSKA |
| Z-7 | Statysci: przed Zero Day mieszane miasto, kobiety i mezczyzni razem (`SC L69` `mężczyźni i kobiety razem`); w scenie 11 "dwa miejsca sa puste" (`SC L1009`), w scenie 14 "osiemdziesiat procent stanowisk pustych" (`SC L1172`): w opisie podac liczbe i plec statystow, nigdy "a crowd" bez liczby | `AN3 luka L-12` | KANON-SC + PROPOZYCJA |
| Z-8 | Po Zero Day (sc. 14 ulice Warszawy, sc. 15 poklad): puste ulice ("jeden pies bez smyczy", `SC L1169`); nie dodawac tlumu, ludzi w oknach ani przechodniow | `SC L1169` | KANON-SC |
| Z-9 | Kadr calkowicie pusty zaczynac od `first_frame` = plansza bez ludzi (obraz lokacji lub rekwizytu; tryb klatek: `R003 L60`); czy model nie doda postaci w trakcie klipu: BRAK DANYCH w badaniach (wzor wykonania: K08 w `P002`), wiec obowiazuje kontrola QA-1 / Z-10 | `R003 L60`; `P002` K08 | PROPOZYCJA REZYSERSKA |
| Z-10 | Kontrola po klipie: licznik osob w kadrze = liczba z opisu (0 albo zapisana), brak nowych glosow, brak muzyki i napisow; przy bledzie powtorka klipu z mocniejszym `Avoid:` i prostszym kadrem (mniej ruchomych elementow); `seed` daje tylko podobne wyniki, wiec powtorka nie odtworzy wyniku | `R003 L68` `similar results` | PROPOZYCJA REZYSERSKA |
| Z-11 | Kadr, w ktorym postac jest wspomniana, a nie pokazana (Piotr, Kacper, Bozena, Marcin twarza, mama i tata Michala, "Kaska"): nie generowac wizerunku; wzmianka zyje w dialogu | CH-14, CH-29, CH-30; `A08 L125` | KANON-SC / PROPOZYCJA |


## 11. Pytania ABC do wlasciciela (bez rozstrzygania; odpowiedz = wpis ECHO)

Zasady: pytania dotycza decyzji kanonicznych i produktowych (G2, G3); plik niczego nie rozstrzyga i nie rekomenduje wyboru (ECHO-027). Format: kazde pytanie ma opcje A, B, C, skutek dla pakietu i odnosnik do rozbieznosci. Kolejnosc: najpierw pytania blokujace generowanie referencji. Pytania Q-01..Q-18 sa wlasne tego pliku; pytania z ANALIZA-003 (numeracja bez kreski, m.in. Q1, Q2, Q6, Q8, Q15, Q16, Q17, Q21, Q22), ktorych dotycza te same decyzje, sa wskazane przy kazdym pytaniu ("wspolne z AN3 Qn") i jedna odpowiedz zamyka oba.

**Q-01 (wlosy Karoliny; wspolne z AN3 Q1; RZ-01).** Jakie wlosy ma Karolina w calym E01?
- A) ciemnobrazowe, do ramion, luzno (instrukcja Flow `UAF L26`, handoff `AHO L187`, prompty `F1 L71`);
- B) jasne, niski kucyk lub luzno (charakterystyki `A02 L24`, beaty `BS9 L13`, `BS10 L12`);
- C) inny opis podany przez wlasciciela.
Skutek: opisy ZR-01, wszystkich promptow Sceny 1 (K02-K07 w `P002`), referencje RF-01-xx.

**Q-02 (dinozaur na swetrze; wspolne z AN3 Q2; RZ-02).** Jak wyglada nadruk na swetrze Michala?
- A) dinozaur w okularach (`SC L73`), kolor dinozaura bez okreslenia w opisie (do uzgodnienia z montazem);
- B) dinozaur w okularach, zielony (okulary z `SC L73`, kolor z `UAF L22`);
- C) inny nadruk (wymaga zmiany scenariusza osobnym tematem poprawek, G1, G2).
Skutek: ZR-02, RF-02-04, RF-02-06 (zblizenie nadruku), K03 i inserty sc. 10, 14.

**Q-03 (nazwisko Michala; RZ-03).** Jakie nazwisko nosi Michal?
- A) Zawadzki (`SC L36`);
- B) Wisniewski (`A02 L34`; tak samo jak Tomek `SC L44`);
- C) inne.
Skutek: nazwy zestawow ZR, napisy koncowe, opisy w pakiecie.

**Q-04 (kostium Marty w PSE; wspolne z AN3 Q15; RZ-04).** Jaki kostium ma Marta w scenach PSE?
- A) ciemne spodnie, bluza firmowa PSE, plecak, okulary do czytania na glowie (`A02 L10`);
- B) ciemna marynarka i koszula (beaty `BS2 L10`, `BS5 L10`, `BS6 L10`), plus plan per dzien dla scen 11 i 14;
- C) jeden kostium wskazany przez wlasciciela albo plan per dzien (T-14 wyliczone wg RZ-20, T-9, T-4, T0).
Skutek: ZR-03 (obrazy RF-03-04 i -05), opisy scen 2, 5, 6, 11, 14.

**Q-05 (wyglad Very w epokach; wspolne z AN3 Q15; RZ-10).** Jakie wlosy i ubior ma Vera w P1, P2, P3, P4 i dzis?
- A) wg noty technicznej: P1 jasne dlugie lub do ramion, P2 podobne krotsze, P3 ciemniejsze z pierwsza siwizna, P4 krotkie z pierwsza siwizna, dzis siwa krotko ostrzyzona (`A08 L85-L89`, `A02 L50`);
- B) wg beatow: P1 jasne luzno lub w kucyku, P3 wlosy upiete bez koloru, P4 krotkie jasne, dzis siwe-blond krotsze (`BP1 L10`, `BP3 L12`, `BP4 L12`, `BS8 L12`);
- C) tabela wyglad per epoka podana przez wlasciciela.
Skutek: ZR-05..ZR-09 (rdzen twarzy i wlosy), wiek Very wg SC (35 i 49) obowiazuje niezaleznie (RZ-06).

**Q-06 (podobienstwo Very i Agi; ECHO-020; wspolne z AN3 Q8; RZ-11).** Jak realizujemy w obrazie wiedze widza, ze Vera jest matka Agi?
- A) widoczne podobienstwo: wspolne cechy twarzy w referencjach Very i Agi (ZR-05..09, ZR-13..15) oraz Dabrowskiego tam, gdzie dotyczy;
- B) bez celowego podobienstwa (jak w `A02 L64`); wiedza widza przekazywana wylacznie dialogiem i rekwizytem;
- C) inny sposob wskazany przez wlasciciela albo decyzja po tescie referencji.
Skutek: opisy ZR-05..ZR-15, kontakt "Aga" i zdjecie profilowe (KBP-24).

**Q-07 (Dabrowski w P3; RZ-09).** Jak ubrany i uczesany jest Dabrowski w P3?
- A) sweter akademicki, siwe wlosy (`BP3 L13`);
- B) garnitur, profesor, zmeczony, zamkniety (`A08 L94`);
- C) inny wariant wskazany przez wlasciciela.
Skutek: ZR-12 (RF-12-04 i -05), wiek wyliczony z SC (ok. 55) bez zmian.

**Q-08 (jezyk Very i Agi w klipie; wspolne z AN3 Q6; RZ-12).** W jakim jezyku padaja kwestie Very i Agi w klipach (norweskie `SC L281`, `SC L513`, `SC L711`, `SC L900`; polskie Very w P1 `SC L193`)?
- [ECHO-319: dla sc. 10 i 13 rozstrzygniete — po polsku; norweski tylko sc. 1] A) kwestie w jezyku z SC (norweski lub polski) w prompcie z oznaczeniem jezyka przed kwestia (K-10); status w Seedance 2.5: norweskiego nie ma na liscie 11 jezykow, polski BRAK DANYCH (K-9), z testem przed seria;
- B) angielski z norweskim akcentem w klipie + polskie napisy i glos w montazu (wg beatow `BP3 L21`);
- C) inna strategia (np. mowa bez ruchu ust + polski glos spoza modelu w montazu).
Skutek: opisy bazowe EN w sekcji 8, probki VOICE_VERA_* i VOICE_AGA_*, tekst promptow w P1-P4 i scenach 3, 8.

**Q-09 (zrodlo twarzy i rysy referencji; wspolne z AN3 Q22).** Skad pochodza twarze referencji i kto ustala rysy szczegolowe, budowe i wzrost (BRAK DANYCH w SC i materialach)?
- A) generowane z opisow z sekcji 8 narzedziem obrazowym wybranym przez wlasciciela, rysy zatwierdza wlasciciel na wariant; wyniki wygenerowane na koncie narzedzia sa przyjmowane jako referencje (`R003 L29`), czy przyjmie obrazy wygenerowane gdzie indziej: BRAK DANYCH;
- B) klatki z projektu Flow (CLIP 0 i zapisane postacie Karoliny i Michala; nie ma ich w repozytorium) jako baza dla ZR-01 i ZR-02, reszta wg A;
- C) aktorzy lub zdjecia realnych osob (wymaga zgod i prawa do wizerunku; Seedance 2.5 przyjmuje prawdziwe twarze tylko jako zasoby `asset://` albo wyniki z tego samego konta: K-6; temat PAKIET-010 i ECHO-023).
Skutek: caly zestaw sekcji 8; W-7.

**Q-10 (wizerunki dzieci, wysypka, zwloki; filtry tresci; ECHO-023).** Czy przed przygotowaniem zestawow ZR i klipow wykonujemy test filtrow tresci dla: mala Aga (ZR-13, KBP-35, KBP-36), zdjecia dwoch dziewczynek (KBP-24), wysypka na szyi (KBP-37), mezczyzni na pokladzie (KBP-50)?
- A) tak: test na wybranych kadrach (najkrotszy mozliwy klip, 4 s: `R003 L66`, na kadr) i dopiero potem zestawy ZR i serie;
- B) nie testujemy: mala Aga i zdjecie dzieci bez twarzy (opis w prompcie, bez zestawu ZR), wysypka i zwloki bez zblizen;
- C) odkladamy do wykonania tematu ECHO-023 (warunki komercyjne i filtry) i wtedy decydujemy.
Skutek: ZR-13, RF-13-xx, KBP-24, KBP-35..37, KBP-50. Stan wiedzy: BRAK DANYCH (K-22).

**Q-11 (obraczki doroslych).** Czy dorosli malzonkowie (Marta, Aga, Pawel; byli malzonkowie Vera i Dabrowski) maja obraczki? Zasada "bez obraczek" dotyczy w zrodlach tylko Karoliny (`UAF L27-L28`).
- A) tak: obraczki u malzonkow (Marta, Aga, Pawel) i, w P1-P3, u Very i Dabrowskiego;
- B) nie: bez obraczek u nikogo (jak Karolina);
- C) decyzja per postac i epoka.
Skutek: opisy ZR-03, ZR-15, ZR-16, ZR-05..ZR-12 oraz kadry z dlonmi (KBP-09, KBP-28, KBP-43).

**Q-12 (wiek Wolskiej; D4).** Ile lat ma wicepremier Wolska?
- A) ok. 48 (`BW1 L14`);
- B) ok. 58 (`PLAN L120`, decyzja D4 otwarta);
- C) bez wieku: w E01 tylko sylwetka bez twarzy (`SC L1153`), wiek ustala D4.
Skutek: opis w prompcie wstawki T-1 (KBP-47); brak referencji twarzy.

**Q-13 (kostium Karoliny poza Scena 1 i plecak; RZ-15, RZ-16).** Co nosi Karolina w scenach 9, 10, 14 i czy ma plecak w Scenie 1?
- A) sceny 9, 10, 14: bluza (kolor do ustalenia), bez kurtki; Scena 1: bez plecaka (`SC` milczy);
- B) zielona kurtka we wszystkich scenach z reguly Flow; plecak z zolta teczka tylko jesli wlasciciel wskaze (`A02 L24`);
- C) plan kostiumow per scena i dzien podany przez wlasciciela.
Skutek: ZR-01 (RF-01-06), opisy scen 9, 10, 14, ewentualna zmiana `P002` (poz. 10 w sek. 7).

**Q-14 (zdjecie Piotra w E01; RZ-17).** Czy twarz Piotra jest w E01 pokazana?
- A) nie: zdjecie w teczce bez widocznej twarzy (`A08 L125`: Piotr pierwszy raz w E03);
- B) tak: insert zdjecia z twarza (nota `SC L26-L27`);
- C) decyzja po rozstrzygnieciu zakonczenia E01 (AN3 Q10).
Skutek: KBP-49; brak referencji twarzy Piotra do czasu odpowiedzi (RF-Z7).

**Q-15 (glosy w epokach).** Czy Vera, Aga i Dabrowski maja jedna probke glosu na wszystkie epoki, czy osobna na epoke (plan z sekcji 9.2 zaklada osobna probke na wariant)?
- A) jedna probka glosu na postac (wiek oddaje montaz i gra);
- B) osobna probka na epoke wiekowa (plan z sekcji 9.2);
- C) wlasciciel ustala przy arkuszach glosow (PAKIET-004).
Skutek: liczba probek glosu VOICE_* (limit probek `reference_audio` na zadanie: 10 klipow, `R002 L28`).

**Q-16 (znacznik T Scen 1 i 2; AN1 N-10; RZ-20).** Jaki dzien osi czasu maja Sceny 1 i 2 (SC ma tylko "RANEK, ZWYKŁY DZIEŃ" i "TO SAMO RANO", bez T)?
- A) T-14 (ten sam dzien co Scena 3, jak zaklada robocze wyliczenie z `SC L12` i `BS2 L3`);
- B) T-15 (dzien przed Scena 3; wariant z `AN1 L362`: "T MINUS 15 DNI");
- C) inny wariant (np. naglowek T dopisany w scenariuszu osobnym tematem poprawek, G1, G2) wskazany przez wlasciciela.
Skutek: etykiety dat w kartach postaci i w tabeli scen (tylko opis; kostiumy i wyglad bez zmian); zmiana scenariusza tylko osobnym tematem poprawek.

**Q-17 (dlugosc K03 w Scenie 1; RZ-21).** Jak potraktowac ujecie K03 (zblizenie swetra, 3000 ms w `P002`), skoro klip Seedance 2.5 trwa co najmniej 4 s (`R003 L66`)?
- A) klip co najmniej 4 s, przyciety w montazu do 3000 ms (os czasu ujec w `P002` bez zmian);
- B) polaczenie K03 z sasiednim klipem (zmiana planu klipow w `P002` osobnym tematem; ujecia rozpiski bez zmian);
- C) inne rozwiazanie wskazane przez wlasciciela.
Skutek: wpis KBP-07, wiersz K03 w sekcji 6.1, plan klipow w `P002`.

**Q-18 (tryb klatek czy referencji w klipach z postaciami; wspolne z AN3 Q21).** Co niesie tozsamosc postaci w klipie, skoro tryb klatek i tryb referencji wykluczaja sie w jednym zadaniu (K-2), a klatki startowej nie mozna laczyc z `reference_audio` (K-8)?
- A) tryb referencji w kazdym klipie z postaciami (obrazy ZR, barwa glosu z `reference_audio`); ciaglosc klipow przez zgodnosc referencji, bez `first_frame`;
- B) tryb klatek (`first_frame`, opcjonalnie `last_frame`) tam, gdzie `P002` wymaga ciaglosci klatek (K04, K06): tozsamosc z obrazu klatki, bez zestawow ZR i bez `reference_audio`, polski glos z montazu;
- C) wybor per klip wg testu zerowego (sekcja 13, poz. 1) albo inny podzial wskazany przez wlasciciela.
Skutek: sekcje 6.1, 6.3, 9.1 (ZP-5) i 9.3; K-2, K-8.

## 12. Powiazania z innymi tematami pakietu (po numerze tematu)

Powiazania sa deklaracja zaleznosci po numerze tematu (ECHO-040); plik nie opisuje stanu ani tresci plikow innych tematow. Identyfikatory tego pliku (CH, RZ, W, RF, ZR, ZP, K, KBP, PR, Z, WK, Q, QA) bez kwalifikatora oznaczaja ID tego pliku; przy odwolaniu z innego miejsca zalecana forma to `A03:<ID>` (np. `A03:Q-01`, `A03:KBP-07`) — PROPOZYCJA REZYSERSKA.

| Temat pakietu | Zaleznosc od tego pliku | Co ten plik dostarcza / czego oczekuje |
|---|---|---|
| PAKIET-001 biblia serialu | wspolne zasady stale, kanon wygladu | dostarcza: rejestr postaci i zasady W-1..W-7; oczekuje: spojnej listy stalych zasad (strony L/P, brak muzyki w klipie) |
| PAKIET-002 przewodnik wizualny | paleta, swiatlo, grade | oczekuje: koloru i swiatla scen (sekcja 8 uzywa jasnoszarego tla referencji niezaleznie od palety serialu) |
| PAKIET-004 arkusze glosow | etykiety `VOICE_*` z sekcji 9 | dostarcza: liste etykiet probek glosu i limit probek `reference_audio` na zadanie; oczekuje: jezyka, barwy, zrodla glosu (Q-08, Q-15) |
| PAKIET-005 biblia lokacji | lokacje z kadrow bez postaci | dostarcza: KBP-01, KBP-19, KBP-20, KBP-25, KBP-29, KBP-41; oczekuje: plansz lokacji jako `first_frame` lub `reference_image` |
| PAKIET-006 biblia rekwizytow i ciaglosci | rekwizyty: sweter, teczka, telefon, karteczka, fiolka, wydruk, monitor EKG | dostarcza: wpisy rekwizytow w 10.2; oczekuje: obrazow rekwizytow jako `reference_image` |
| PAKIET-007 biblia dzwieku | dzwieki kadrow bez postaci | dostarcza: kolumne "Dzwiek" w 10.2 i 10.3; oczekuje: poziomow i startow w ms |
| PAKIET-008 przewodnik promptow dla narzedzia docelowego | blok postaci w promptach | dostarcza: opisy bazowe EN (sekcja 8), zasady W-1 i ZP-4 (wiazanie postaci z obrazem i glosem); oczekuje: szablonu sekcji audio i bloku `Avoid:` |
| PAKIET-009 budzet i koszty | koszt referencji i testu zerowego | dostarcza: liczby obrazow (sekcje 8.23 i 8.24) i zestawow ZR (9.2); oczekuje: kosztu prob (`seed` daje tylko podobne wyniki: K-16) |
| PAKIET-010 prawa i licencje | wizerunki, glosy, realne marki | dostarcza: Q-09, Q-10; oczekuje: zasad dla wizerunkow podobnych do realnych osob |
| PAKIET-011 rejestr decyzji kanonicznych | pytania Q-01..Q-18 | dostarcza: pytania ABC; oczekuje: odpowiedzi (wpisy ECHO) |
| PAKIET-012..016 (pliki Sceny 1) | obsada kadr Sceny 1 | dostarcza: sekcje 6 i 9.3, wpisy KBP-01, KBP-07, KBP-12; oczekuje: zgodnosci z `P002` |
| PAKIET-017 tracker, PAKIET-018 kontrola jakosci | stany referencji i karta QA | dostarcza: ID obrazow RF-nn-mm i zestawow ZR-nn, karte QA (sekcja 13.1) |
| PAKIET-019 plan montazu, PAKIET-020 plan polskiego glosu | przejscia, glos | dostarcza: 10.3 (przejscia zalezne od postaci), Q-08 |
| PAKIET-023 katalog ujec uzupelniajacych, PAKIET-024 kadry uzupelniajace Sceny 1 | kadry bez postaci | dostarcza: 10.2 (KBP-nn) jako wejscie dla katalogu; KBP-01 = istniejace ujecie K08 |
| `P002` (ZERO-PROD-002) | prompty i os czasu Sceny 1 | wymaga synchronizacji po Q-01, Q-02, Q-13, Q-17, Q-18 (opisy postaci w K02-K07, tryb klipow, dlugosc K03) |
| ANALIZA-003 (rzad 4) | rozbieznosci, luki L-01, L-12 | wspolne pytania (numeracja ANALIZA-003 bez kreski): Q1, Q2, Q6, Q8, Q15, Q16, Q17, Q21, Q22; roznice numeracji: sekcja 3 |

## 13. Co jeszcze dolozyc (PROPOZYCJE; kazda pozycja z uzasadnieniem i informacja, czy wymaga decyzji wlasciciela)

| # | Co dolozyc | Uzasadnienie | Decyzja wlasciciela |
|---|---|---|---|
| 1 | **Test zerowy referencji** na 2-3 klipach: (a) ile obrazow referencyjnych na postac daje stabilna twarz i jakie wymogi plikow (K-5); (b) tozsamosc postaci w trybie klatek bez obrazow referencyjnych i w trybie referencji (K-2, K-26); (c) czy probka glosu w polskim daje polska mowe i czy glos bez obrazu postaci dziala (K-11, ZP-7); (d) filtry tresci: dziecko, wysypka, zwloki (K-22); (e) klip 4 s dla K03 (RZ-21) | K-2, K-5, K-11, K-22, K-26: BRAK DANYCH decyduja o planie | **TAK** — koszt (PAKIET-009) i zgoda (Q-10, Q-18) |
| 2 | **Arkusz glosow** (PAKIET-004): jezyk, barwa, zrodlo, zgody dla etykiet VOICE_* (sekcja 9.2) | K-7..K-11; limit probek `reference_audio` | **TAK** — Q-08, Q-15 |
| 3 | **Plan kostiumow per scena i dzien** (Marta, Karolina, Vera hotel, Aga sc. 13) | RZ-04, RZ-16; BRAK DANYCH w SC dla wielu scen | **TAK** — Q-04, Q-13 |
| 4 | **Karta rodziny Strand-Dabrowski**: wspolne cechy twarzy Very, Agi (3 epoki) i Dabrowskiego (3 epoki) | ECHO-020; RZ-11; RF-Z4 | **TAK** — Q-06 |
| 5 | **Tabela wieku na osi czasu**: P1 24/30, P2 ok. 35/41 (Aga 4-5), P3 ok. 49/55 (Aga 19), P4 ok. 52, dzis 64/70 (Aga 34); wyliczenia z napisow SC (`SC L186`, `SC L431`, `SC L615`, `SC L869`) | RZ-06..RZ-08: unikniecie bledu wieku w promptach | nie (technika), po decyzji AN3 Q9 o kolejnosci |
| 6 | **Karta QA postaci po klipie** (13.1) i licznik osob w kadrze | K-13, K-26; Z-10 | nie |
| 7 | **Plan statystow per scena**: liczba, plec, aktywnosc (kolumna w karcie sceny) | AN3 luka L-12; Z-7 | nie (technika) |
| 8 | **Biblioteka rekwizytow osobistych postaci**: okulary Marty, plecak, kubek, tablet, stetoskop, identyfikator, kitle (wyglad, stan, strona L/P) | W-1; wspolne z PAKIET-006 | nie |
| 9 | **Test tozsamosci miedzy epokami** (jeden rdzen twarzy: czy referencje Very P1-P4 i dzis sa rozpoznawalnie ta sama osoba) po wygenerowaniu referencji | `A02 L56`; RF-Z4; K-26 | **TAK** — akceptacja wlasciciela |
| 10 | **Wideo-referencja ruchu** (`reference_video`, 2.5 do 10) dla chodu i gestow postaci (np. Marta, Vera) | K-4; ZP-11; szczegoly BRAK DANYCH | **TAK** — decyzja wlasciciela (zgody na materialy) |
| 11 | **Sprawdzenie nazw pol i wymogow plikow u dostawcy** przed pierwszym zadaniem (nazwy `reference_image`, `reference_audio`, `first_frame` z badan to nazwy API; oficjalnego MCP brak: K-23) | `R003 L92`; K-5 | nie |
| 12 | **Synchronizacja z `P002`** po odpowiedziach na Q-01, Q-02, Q-13, Q-17, Q-18: opisy postaci w K02-K07, tryb klipow, dlugosc K03 | S-D3: spojnosc z plikami Sceny 1 | nie (technika) |
| 13 | **Zmiana nazwisk i wieku w materialach produkcyjnych 01-08** (Zawadzki, wiek Very i Dabrowskiego, ADAM-1 -> HYV-1) | RZ-03, RZ-06, RZ-08; AN3 R-53 | tak, osobnym tematem poprawek (G1, G6) |

### 13.1 Karta QA postaci po klipie (PROPOZYCJA REZYSERSKA)

| # | Punkt kontroli | Kryterium | Zrodlo |
|---|---|---|---|
| QA-1 | Liczba i identyfikacja osob w kadrze | zgodna z opisem klipu; 0 osob w kadrach bez postaci | Z-10 |
| QA-2 | Twarz i wiek | zgodne z referencja wariantu (nie "starsza/mlodsza"); brak dryfu twarzy w trakcie klipu | W-3; K-26 |
| QA-3 | Wlosy | kolor i dlugosc wg Q-01/Q-05/Q-07 | sekcje 4, 5 |
| QA-4 | Ubior "ma / NIE ma" | wg tabel ubioru; brak dopisanych elementow (drugi dinozaur, zielona kurtka na Karolinie poza regula, bizuteria) | W-1; `UAB L5-L9` |
| QA-5 | Rece | gole dlonie tam, gdzie zasada; liczba palcow; brak obraczek bez decyzji Q-11 | `UAF L27-L28`; Q-11 |
| QA-6 | Strony L/P (tylko Scena 1) | Michal LEWA, Karolina PRAWA, bez lustra | W-2 |
| QA-7 | Mowca | mowi jedna osoba naraz, sluchajacy z zamknietymi ustami; glos zgodny z probka | W-4; `R002 L26` |
| QA-8 | Dzwiek | brak muzyki i napisow; brak niechcianych glosow | `R002 L27`; `R002 L48` |
| QA-9 | Obecnosc posrednia | rekwizyt/ekran/glos jak w opisie wpisu KBP; brak dopisanej postaci | sekcja 10.4 |
| QA-10 | Ciaglosc z klipem sasiednim | ostatnia/pierwsza klatka, pozycje, ubior | W-1; sekcja 6 |
| QA-11 | Wiazanie postaci z referencja | kazda postac ma twarz i glos zgodne ze swoim zestawem ZR i probka (nie pomylona z inna) | ZP-4; K-13 |

## 14. Kontrola zakresu i niezmiennosci (S-D5)

- **Zmieniony plik:** wylacznie `docs/produkcja/pakiet/A03_biblia_postaci.md`. Skrypty pomocnicze (weryfikacja cytatow, tabel, odwolan i hashy) leza w scratchpadzie sesji, poza repozytorium; pliki wejsciowe tylko czytane, zaden skrypt z archiwum nie byl uruchamiany.
- **Hashe wejsc:** sumy SHA-256 wejsc z tabeli 0.1 (z wyjatkiem wiersza DEC, ktory jest rejestrem zywym i hasha nie ma) policzone `sha256sum` w stanie z 2026-12-05 sa identyczne z tabela; hashe raportu i tabeli rozbieznosci ANALIZA-003 (AN3, AN3T) przeliczono po zamknieciu tego tematu analizy; `sha256sum -c MANIFEST.sha256` w katalogu `scenariusze/` daje OK dla trzech scenariuszy (scenariusz E01 ma hash z tabeli 0.1). Cytaty z DEC sprawdzono po numerach ECHO i liniach w tym samym stanie.
- **Kontrola cytatow:** kazdy cytat w postaci `SKROT Lnn` + `cytat` jest podciagiem wskazanej linii lub zakresu linii pliku wejsciowego (skrypt `python3 -I`); cytaty z raportu ANALIZA-003 sprawdzono w plikach zrodlowych.
- **Kontrola tabel i odwolan:** kazdy wiersz tabeli ma tyle kolumn co naglowek; brak pustych komorek; kazdy identyfikator uzyty w tekscie (CH, RZ, W, RF, ZR, ZP, K, KBP, PR, Z, WK, Q, QA) jest zdefiniowany w tym pliku; kazdy skrot ma definicje (0.4).
- **Brak:** odczytow sieci, kont, kluczy, wywolan API i MCP, generowania obrazow, glosow i wideo, sekretow; E03 poza zakresem (ECHO-005); rankingu i wyboru narzedzia (ECHO-027: narzedzie docelowe Seedance 2.5 wskazal wlasciciel w ECHO-048; wariant, rozdzielczosc i droga dostepu pozostaja przy wlascicielu).
- **Git:** zadne polecenie zmieniajace stan (add, commit, push, checkout, reset) nie zostalo wykonane. DEPLOY/PUSH: NIE WYKONANO.
- **Hash tego pliku** nie jest tu wpisany (plik nie moze zawierac wlasnego hasha); podany w raporcie terminalnym Operatora.
