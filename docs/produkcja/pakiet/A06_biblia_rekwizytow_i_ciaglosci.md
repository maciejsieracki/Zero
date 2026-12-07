# ZERO — E01 ADAM — A06 Biblia rekwizytow i ciaglosci

> **Aktualizacja 2026-12-07 (ECHO-148):** tabele Sceny 1 (K02–K08) i P1 to plan sprzed produkcji. W filmie: scena z murkiem (v21, ECHO-146; w odcinku od ECHO-149) — przytulenie w K02 i K04 do wibracji telefonu, w K03 Karolina głaszcze sweter obok dinozaura (nie chwyta), telefon leży na murku z prawej strony Karoliny, wibruje w 41,15 s, Karolina wysuwa się z objęcia i sięga po telefon; naszywka dinozaura z przodu i na plecach (ECHO-089/090). Scena 5 (dawny P1) — mapa kampusu: w UJ3-02 pokazana studentce, od UJ3-04 złożona w LEWEJ ręce, w UJ3-16 opuszczona przy udzie, w UJ3-19 na plecaku; kubek Dąbrowskiego w LEWEJ ręce (UJ3-06/07–09); krzesło gościa = drewniany fotelik z dwoma podłokietnikami; zielony fotel Dąbrowskiego na kółkach; drzwi gabinetów jednakowe, zawiasy po lewej, klamka-dźwignia po prawej (ECHO-138…143). Napis czasu i miejsca sceny 5 — w filmie po angielsku: „WARSAW. 40 YEARS AGO” (lewy dolny róg, 0,5–4,5 s, dodany w montażu; ECHO-151, uchyla ECHO-150 pkt 1).

| Pole | Wartosc |
|---|---|
| ID tematu | ZERO-PAKIET-006-biblia-rekwizytow (pozycja A06 pakietu produkcyjnego; fala 1; ECHO-040, wymog ECHO-041; zlecenie: `autobot/zlecenia/ZERO-PAKIET-006-biblia-rekwizytow.md`) |
| Data | 2026-11-28 |
| Rola, runda, model | Operator, runda 3 z 3 (poprawki po werdykcie NAPRAW rundy 2: zakres wskazany przez Final Control), Sonnet 5.5 (ECHO-042) |
| Zakres | Odcinek E01 „ADAM”: rekwizyty, ekrany z tekstami, mapa PSE, grafiki wstawek TV, napisy czasu i ciaglosc rekwizytow na wszystkich segmentach scenariusza, na poziomie wymaganym przez te pozycje (sceny nie sa rozpisywane ujecie po ujeciu). **Szczegolowo tylko Scena 1** (sekcja 4). E03 poza zakresem (ECHO-005). |
| Narzedzie docelowe | Kling 4.0 (ECHO-037). Plik **nie wybiera i nie ocenia narzedzia, wariantu ani drogi uruchomienia** (ECHO-027) — to decyzje wlasciciela. |
| Status wytworu | Specyfikacja i plan do akceptacji wlasciciela. Niczego nie wygenerowano (zadnych obrazow, glosow ani wideo), nie uzyto sieci, kont, kluczy, API ani MCP. Nie dopisano zadnego faktu kanonu: elementy „od rezysera” maja etykiete PROPOZYCJA REZYSERSKA, a decyzje kanoniczne i produktowe sa wylacznie pytaniami ABC (sekcja 7; G2, G3). |

**Zastrzezenia nadrzedne (czytac najpierw).**
1. Scenariusz E01 opisuje rekwizyty oszczednie (zolta teczka, sweter, fiolka, karteczka, telefony, mapa, artykul, paski TV). Wiekszosc detali (rozmiar, stan, czas insertu, zawartosc ekranu) pochodzi z materialow produkcyjnych rzedu 4 albo jest BRAK DANYCH / PROPOZYCJA REZYSERSKA. Gdzie zrodla sie roznia, plik zapisuje obie wersje z cytatami (sekcja 6) i **nie rozstrzyga** (G3).
2. Zegarki i kalendarze **nie wystepuja** jako rekwizyty ani w scenariuszu, ani w zadnym z odczytanych materialow produkcyjnych (karta RW-09); to nie jest luka w pliku, tylko stan zrodel.
3. Moznosci Klinga 4.0 podano wylacznie z zatwierdzonych badan z odnosnikiem (plik i linia) albo jako BRAK DANYCH (sekcja 1.2). Precyzja czasu insertow (sekundy, ms, klatki) jest **planem i kryterium kontroli, a nie gwarancja generatora** (ECHO-036 pkt 3; P2 zastrzezenie nadrzedne; GK-05).
4. Odwolania do innych plikow pakietu sa wylacznie po sciezce i identyfikatorze (sekcja 8); ten plik nie opisuje ich stanu ani nie powiela ich tresci.

## 0. Legenda, hierarchia i zrodla

### 0.1 Legenda oznaczen

| Oznaczenie | Znaczenie |
|---|---|
| **PROPOZYCJA REZYSERSKA** | element „od rezysera” (kadr, czas, sformulowanie, wersja EN, stan lub zasada spoza scenariusza); nie jest kanonem (G2, G3, ECHO-041); wymaga akceptacji wlasciciela |
| **BRAK DANYCH** | zrodla (scenariusz, zatwierdzone badania, materialy produkcyjne) milcza; obok podane, gdzie szukano albo jak sprawdzic |
| **ROZBIEZNOSC ZRODEL** (`RR-nn`) | dwa zrodla mowia co innego; w sekcji 6 zapisane z dwoma cytatami; brak rozstrzygniecia |
| **NIEPOTWIERDZONE** | relacja rzedu 4 (test, opinia) albo wniosek; nie jest faktem |
| **ZALOZENIE** | przyjete na potrzeby planu, do zmierzenia w tescie (np. 24 fps) |
| **[KANON] / [PRODUKT] / [TECH]** | typ decyzji wg ANALIZA-003: kanoniczna / produktowa lub kosztowa wlasciciela / porzadkowa bez zmiany tresci |
| **[SC] / [R4] / [PROP]** | status zrodla pozycji: [SC] jest w scenariuszu E01 (rzad 1); [R4] tylko w materialach produkcyjnych (rzad 4); [PROP] propozycja rezyserska spoza zrodel |
| **Prefiksy ID tego pliku** | `RW-nn` rekwizyty (sek. 1.3 i 2); `GK-nn` granice Klinga (1.2); `RR-nn` rozbieznosci (6); `IW-nn` inserty rekwizytow (5.1); `PW-nn` przejscia z udzialem rekwizytow (5.3); `Q6-nn` pytania ABC (7); `S1..S15`, `P1..P4`, `W-10`, `W-7`, `W-5`, `W-1` segmenty scenariusza (jak w A01); `K01..K08` klipy Sceny 1 (P2) |

### 0.2 Hierarchia przy sprzecznosci (zlecenie)

scenariusz E01 (rzad 1) > decyzje wlasciciela ECHO (rzad 2) > raport ANALIZA-003 i dokumenty produkcyjne (rzad 4). Sprzecznosci zapisano jawnie, nie rozstrzygnieto ich (G3).

### 0.3 Konwencja cytatow

`SC L154` = linia 154 pliku SC. Skrot z tabeli 0.4 + `L` + numer = linia tego pliku (np. `U05 L12`). `P2 E058` = zdarzenie o tym id w osi czasu pliku P2 (sek. 4.3); `P2 sek. 7 poz. 10` = pozycja sekcji. `AN3 R-50` = rozbieznosc R-50 w ANALIZA-003 (`AN3T`). Cytat w «...» to doslowny fragment jednej linii; cytaty kanonu maja diakrytyki, tekst roboczy jest bez diakrytykow (styl repozytorium). Prompty do wklejenia sa po angielsku. Identyfikatory `TE-nn`, `KB-nn`, `KP-nn`, `RK-nn`, `ZS-nn`, `GM-nn` pochodza z `PK-A01`; `RD-Knn`, `RD-Pnn` z `PK-RD`.

### 0.4 Zrodla (pliki wejsciowe, tylko odczyt) z SHA-256

SHA-256 policzone `sha256sum` 2026-11-28 przed rozpoczeciem pisania; wiersze od BS4 do ZB-UPL dopisano w rundzie 2, a wiersze R001 i R005 w rundzie 3 (policzone tego samego dnia); wszystkie ponownie po zakonczeniu pracy (sekcja 10). Sciezki bazowe: `A/` = `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/` (kopia archiwum), `U/` = `/root/.claude/uploads/3337db06-529b-5b00-81d6-a0a7013a451d/` (pliki wgrane przez wlasciciela), sciezki bez prefiksu = repozytorium. Hash `PK-RD` to wersja, wzgledem ktorej sprawdzono istnienie i temat kazdego uzytego identyfikatora `RD-...`.

| Skrot | Plik | Rzad | Rola w tym pliku | SHA-256 |
|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | 1 (rozstrzyga) | scenariusz E01, tresc kanoniczna (numery linii LNNN w cytatach) | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` |
| MF | `scenariusze/MANIFEST.sha256` | 1 (manifest) | manifest hashy scenariuszy | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` |
| DEC | `autobot/DECYZJE.md` | 2 (decyzje wlasciciela) | ECHO-003, -005, -020, -023, -027, -030, -031, -036, -037, -038, -040, -041, -042 | `598d7a438b537ac1dc316fe2ee341a83a6125afc2c0a9c4da03598b700d43aab` |
| PL | `PLAN_WDROZENIA_ZERO.md` | 4 | plan wdrozenia (D12, D15) | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` |
| PRZ | `docs/przeglad-2026-11-27/produkcja_i_budzet.md` | 4 | przeglad 2026-11-27: sprzecznosci o teczce i zdjeciu Piotra | `81dafa251915d5a05109c5b10c65cce893596f962b5264fce1e68c048dcebbc5` |
| AN3R | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | 4 | raport ANALIZA-003 (rozbieznosci R-nn, luki L-nn) | `f5a9a43c127a00d64f3a1889ce390a4808cbc87c864141cef6cf61a7b153dbe1` |
| AN3T | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | 4 | tabela rozbieznosci ANALIZA-003 | `34cf3a787b4a69ce4d9f0422cac8648596f25b955d0723bb18a37a2cbe47bd66` |
| P2 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | 4 / wytwor zamkniety | plik Sceny 1 dla Klinga (os ms, klipy K01-K08, identyfikatory Exxx) | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` |
| R001 | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/kling.md` | badanie zatwierdzone | RESEARCH-001 kling.md: przeszukany pod katem fps (GK-09: 0 trafien) | `acfa1275f3c927908d6946a81309f452072584132df7e948fbf01ba9d3d019f0` |
| R002 | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/kling.md` | badanie zatwierdzone | RESEARCH-002 kling.md: audio, muzyka, mowcy | `a6742ebf2a36c0dab9eea06cadfe5cf6cc31a5ff0e0f843cf3eba3e509ca2671` |
| R003 | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/kling.md` | badanie zatwierdzone | RESEARCH-003 kling.md: API, parametry, Elements, klatki | `7f0058f7e38511cad68e53d2f349c00cac4f726bc8773c7e27d0e170a69ca670` |
| R005 | `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | badanie zatwierdzone | RESEARCH-005 zestawienie zbiorcze: przeszukane pod katem fps (GK-09: 0 trafien) | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` |
| R008 | `docs/research/ZERO-RESEARCH-008-omni-vs-kling-jakosc/omni_vs_kling.md` | badanie zatwierdzone (wpisy rz.4 = NIEPOTWIERDZONE) | RESEARCH-008 omni_vs_kling.md: relacje o jakosci | `d5f4a5b558c94a9e1d3b5860fd7700b913fa5650c1160679509b5dd1940afbc3` |
| PK-A01 | `docs/produkcja/pakiet/A01_biblia_serialu.md` | pakiet, plik fundamentu | A01 biblia serialu: ZS, GM, KB, KP, RK, TE | `c336c7ed79a7731e9f8872db5982fc0625e73a2649f1069453ffd427ea29d684` |
| PK-RD | `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` | pakiet (stan z odczytu) | rejestr decyzji: identyfikatory RD-Knn / RD-Pnn / Q-nn | `66b372e95d27d490aadbade59a8d8d896913b2e72a885aa70fb530b76188b138` |
| N02 | `A/ZERO_E01_produkcja/02_charakterystyki_postaci.md` | 4 | 02_charakterystyki_postaci.md (archiwum, ZERO_E01_produkcja) | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` |
| N08 | `A/ZERO_E01_produkcja/08_noty_techniczne.md` | 4 | 08_noty_techniczne.md (archiwum, ZERO_E01_produkcja) | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` |
| ARS | `A/ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` | 4 | rozpiska sekundowa E01 (archiwum, ZERO_produkcja_flow) | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` |
| BS1 | `A/ZERO_produkcja_flow/ZERO_Scena1_beaty_7s_ENG.md` | 4 | beaty Sceny 1 (archiwum) | `af81d101ac32e74c1dab3b18f934583fc76d3030967534760728fc95f9502788` |
| BS2 | `A/ZERO_produkcja_flow/ZERO_E01_Scena2_beaty_7s_ENG.md` | 4 | beaty sc. 2 | `a8250b53ecb882f52b26575af8ec4ed32b5d08a936bbcc410a3f88dbe3439c87` |
| BS3 | `A/ZERO_produkcja_flow/ZERO_E01_Scena3_beaty_7s_ENG.md` | 4 | beaty sc. 3 | `1f2d121f12ba7ebc7b58ee0cc87b889c68b7e018e46348a2e06b586310167955` |
| BS5 | `A/ZERO_produkcja_flow/ZERO_E01_Scena5_beaty_7s_ENG.md` | 4 | beaty sc. 5 | `42b4908c41cc8604ee819e7641524daf6d7057116e84a3f81a1993fe41da8615` |
| BS6 | `A/ZERO_produkcja_flow/ZERO_E01_Scena6_beaty_7s_ENG.md` | 4 | beaty sc. 6 | `d3e0cfb99a2de5267e184be00b046339be50a37a980669c12b11f1d6d311dc7b` |
| BS8 | `A/ZERO_produkcja_flow/ZERO_E01_Scena8_beaty_7s_ENG.md` | 4 | beaty sc. 8 | `af13d7eb64396c4330691cf9fa7ffcaa93b19c843207c4985f65d5123a706c14` |
| BS10 | `A/ZERO_produkcja_flow/ZERO_E01_Scena10_beaty_7s_ENG.md` | 4 | beaty sc. 10 | `1959235d6a6e0295daf079f6f149109c6353f5e66564056de5f83ef33d5c0075` |
| BS11 | `A/ZERO_produkcja_flow/ZERO_E01_Scena11_beaty_7s_ENG.md` | 4 | beaty sc. 11 | `9a54b90df436e1d7e9cbb382ae28c117b1bbbf0da6b5ef1c9822a0e15a986bad` |
| BS12 | `A/ZERO_produkcja_flow/ZERO_E01_Scena12_beaty_7s_ENG.md` | 4 | beaty sc. 12 | `32373b6aecd78e4f541e7249d2ffa920795831c37634223e8c4d7714f053161b` |
| BP4 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP4_beaty_7s_ENG.md` | 4 | beaty bloku P4 | `04073e7326f84c3ce93fa0ba0a348aca926e73933e6ae3f34fe87870cd9123bf` |
| BW10 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-10_beaty_7s_ENG.md` | 4 | beaty wstawki T-10 | `4dec337105296386387276b3cc07833a119e1f1571ac81c96ef6828da9257444` |
| BW1 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-1_beaty_7s_ENG.md` | 4 | beaty wstawki T-1 | `3c79b88acb244670e83b21ca27b93ed956dd997d22ab252e355057c1ff3f3ae9` |
| BZD | `A/ZERO_produkcja_flow/ZERO_E01_ZeroDay_beaty_7s_ENG.md` | 4 | beaty Zero Day (sc. 14) | `afe204abfd4a9a5934f9b3989c97c320b22bb607c248573c75dc7e48c828e165` |
| U03 | `U/4582ead6-03_opisy_wizualne_scen.md` | 4 | 03_opisy_wizualne_scen.md (upload) | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` |
| U04 | `U/8d6c4388-04_dzwiek_i_muzyka.md` | 4 | 04_dzwiek_i_muzyka.md (upload) | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` |
| U05 | `U/d029e8a1-05_inserty_closeup.md` | 4 | 05_inserty_closeup.md (upload; glowne zrodlo rekwizytow) | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` |
| U06 | `U/4f2b6ba0-06_przejscia_scen.md` | 4 | 06_przejscia_scen.md (upload) | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` |
| UAF | `U/ee92a910-ZERO_instrukcje_dla_agenta_Flow.md` | 4 | stale zasady dla agenta Flow (upload; reguly wygladu postaci i bez muzyki/tekstu) | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` |
| BS7 | `A/ZERO_produkcja_flow/ZERO_E01_Scena7_beaty_7s_ENG.md` | 4 | beaty sc. 7 | `5662cc20cce38f1fd25208dc71cbb18444b34cf8ae454b37e3dd267ab22fe9f4` |
| BP1 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP1_beaty_7s_ENG.md` | 4 | beaty bloku P1 | `32a97427a95e99ce8303b167ff0ce6c880c7cbad5939ad2dd72cc3e45ccd750a` |
| F1 | `A/ZERO_produkcja_flow/ZERO_VEO3_E01_Scena1_FULL_ENG.md` | 4 | pelne prompty Veo Sceny 1 (archiwum); cytowany tylko przez AN3T R-09 | `888eb9ca8845f3969d435720288eb2348c61654e20e1da80128af024e1179f88` |
| BS4 | `A/ZERO_produkcja_flow/ZERO_E01_Scena4_beaty_7s_ENG.md` | 4 | beaty sc. 4 (wyniki, termos, rekawiczka: RW-12.05) | `22b186d544448e7c9bc16ffea451ea1302849e96b98f413ee526f62997e59dc2` |
| BS9 | `A/ZERO_produkcja_flow/ZERO_E01_Scena9_beaty_7s_ENG.md` | 4 | beaty sc. 9 (telewizor i pasek: IW-22, RR-23c, RR-26) | `d0be3797279dec876b5af6893cb5abe417846a1ffcd6df52d1d853b1df8692c0` |
| BP2 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP2_beaty_7s_ENG.md` | 4 | beaty bloku P2 (tablica, krzeslko, wydruk: RW-12.08; napis bloku: RR-18c) | `e83d2855963f30d078ea2ca1f4ac5193697b839146a665a59b9539e0940288dd` |
| BP3 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP3_beaty_7s_ENG.md` | 4 | beaty bloku P3 (teczka Very, pudelka, garnek: RW-12.09) | `56546b754f9e23c22623501196cc8363f095b0605a3a516ba68592190f1fa8e6` |
| BW7 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-7_beaty_7s_ENG.md` | 4 | beaty wstawki T-7 (paski i telefon w W-7: RR-23a, RR-23b, RR-24) | `6f8a343fef7c8ccbce564a62a50bb40c3fce0b090748475dcdeaa5c3c86f5581` |
| BW5 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-5_beaty_7s_ENG.md` | 4 | beaty wstawki T-5 (telefon Karoliny w W-5: RR-23b, RR-25) | `b20285684a55a7c8a327ba4dee43b04b7f643202857357f00795575d18e04046` |
| ZB-FLOW | wszystkie pliki `.md` z `A/ZERO_produkcja_flow/` (przeszukane w karcie RW-09; poza wierszami powyzej bez cytatow) | 4 | hash zbiorczy listy hashow plikow (polecenie: `cd A/ZERO_produkcja_flow && sha256sum *.md \| sha256sum`) | `b744cc8137f1e0fbdc82fe46fe8ffeb335d5cf938a9b9319a0122851eb10c997` |
| ZB-PROD | wszystkie pliki `.md` z `A/ZERO_E01_produkcja/` (8 dokumentow; poza N02, N08 i U03-U06 bez cytatow) | 4 | hash zbiorczy (polecenie: `cd A/ZERO_E01_produkcja && sha256sum *.md \| sha256sum`) | `8a4346648d6b005dc8b5568cc7ff7fec7d9750c9a2356b7921ce8b742700f050` |
| ZB-UPL | wszystkie pliki `.md` z `U/` (przeszukane w karcie RW-09; poza U03-U06 i UAF bez cytatow) | 4 | hash zbiorczy (polecenie: `cd U && sha256sum *.md \| sha256sum`) | `e604c5e7647e8f485990a84339c96e402b35cfe1d63ad8782de49b9d6a02bb19` |

## 1. Zasady, granice narzedzia i spis rekwizytow

### 1.1 Reguly stale dla rekwizytow (PROPOZYCJA REZYSERSKA, o ile nie wskazano zrodla)

| ID | Regula | Podstawa |
|---|---|---|
| RS-1 | **Jeden rekwizyt = jeden wyglad.** Kazdy rekwizyt z 1.3 ma jedna referencje (zdjecie lub plansze) uzywana w kazdym klipie, w ktorym wystepuje; wyglad zmienia sie tylko wg stanow zapisanych w kartach (sek. 2). | PROPOZYCJA; brak seeda (GK-05) i brak przedluzania (GK-04) czynia referencje jedynym nosnikiem ciaglosci |
| RS-2 | **Blok „co ma i czego nie ma” w kazdym prompcie z rekwizytem** (np. „EXACTLY ONE printed cartoon dinosaur ... no second dinosaur”). | wzor: `P2` sek. 2 Z2, Z3 oraz prompt K03 (sek. 5.3); `UAF L22`, `UAF L25`-`L28` |
| RS-3 | **Zaden nowy rekwizyt w kadrze** poza wymienionymi w SC i w sek. 2; pozostale wpisuje sie do bloku „Avoid:” promptu (w tabelach parametrow 4.0 brak osobnego parametru negatywnego: GK-10). | G3, ZS-17 (`PK-A01`) |
| RS-4 | **Teksty ekranowe (SMS, paski, napisy, ekrany) powstaja w montazu** ([GRAF]); w prompcie jawny zakaz napisow i tekstu w kadrze. Zawartosc kazdego tekstu: sek. 2.5, 2.7, 2.8, 2.10. | ZS-07 (`PK-A01`); GK-06, GK-07; [PRODUKT] `RD-P08` otwarte |
| RS-5 | **Brak zegarow, zegarkow, kalendarzy, dat i godzin w kadrze**, o ile karta nie mowi inaczej (godziny pojawiaja sie tylko jako tekst ekranowy z SC). | RW-09; PROPOZYCJA |
| RS-6 | **Stan na koncu klipu = stan na poczatku nastepnego** (przez `first_frame` albo wierny opis w prompcie); zmiane stanu rekwizytu planuje sie na granicy klipow tylko tam, gdzie karta ja przewiduje. | GK-02; `P2` sek. 6 krok 8 |
| RS-7 | **Zolte rekwizyty (RW-01, RW-02, RW-04) maja osobne referencje.** Wspolny kolor to motyw MO-03 (`PK-A01`); odcien zoltego nie jest ustalony (SC: «żółta teczka», «jasnożółty» sweter, «żółtą karteczkę») — BRAK DANYCH. | `SC L154`, `SC L73`, `SC L276`; `U05 L16` |
| RS-8 | **Insert krotszy niz 3 s** (zrodla podaja 1-2 s) powstaje przez docieciecie dluzszego klipu w montazu; samodzielny klip ma min. 3 s. | GK-01; `U05 L12`, `U05 L24`, `U03 L24` |

### 1.2 Granice Klinga 4.0 istotne dla rekwizytow (tylko z zatwierdzonych badan)

Granice dotycza najnowszej generacji (Kling 4.0 i jej wariantu 4.0 Flash; ECHO-030, ECHO-031). Blok nie jest rankingiem ani rekomendacja (ECHO-027). Odnosniki: `R002` = `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/kling.md`; `R003` = `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/kling.md` (numer linii tabeli); `R008` = `docs/research/ZERO-RESEARCH-008-omni-vs-kling-jakosc/omni_vs_kling.md`.

| ID | Granica | Odnosnik | Skutek dla rekwizytow |
|---|---|---|---|
| GK-01 | dlugosc klipu 3-30 s, liczby calkowite; domyslnie 10 s (4.0); 3-20 s (4.0 Flash) | `R003 L54`: «3-30 s (liczby calkowite; bez parametru i bez dlugosci w prompcie domyslnie 10 s)» | insert 1-2 s nie istnieje jako klip; docinanie w montazu |
| GK-02 | klatki kluczowe w obrazie do wideo 4.0: `first_frame`, `middle_frame`, `last_frame`; 4.0 Flash tylko pierwsza | `R003 L49`: «`first_frame`, `middle_frame`, `last_frame`» oraz «Only first-frame-to-video generation is supported» | stan rekwizytu przenosi sie miedzy klipami przez klatke; `first_frame` w trybie z Elements (Omni 4.0): BRAK DANYCH (`P2` sek. 1) |
| GK-03 | referencje obiektow (Elements) tylko w trybie Omni; obraz do wideo 4.0 ich nie przyjmuje; limit 15 zasobow, do 7 elementow | `R003 L50`: «Obrazy referencyjne postaci/obiektow (spojnosc)», «use the Omni reference-to-video API», «do 7 elementow» | rekwizyt o stalym wygladzie w wielu scenach (sweter, teczka) moze byc Elementem; ile zdjec przyjmuje jeden Element: BRAK DANYCH (`P2` sek. 3) |
| GK-04 | przedluzanie klipu w 4.0: brak | `R003 L51`: «Video Extension (Coming Soon)» | ciaglosc rekwizytu wylacznie przez klatki lub jeden dluzszy klip |
| GK-05 | `seed`: brak w tabelach parametrow | `R003 L56` | powtorka klipu nie odtworzy wyniku; kazda proba to nowy los |
| GK-06 | model moze dodac napisy i muzyke domyslnie; zakaz wpisuje sie do promptu; relacje o niechcianej muzyce — NIEPOTWIERDZONE | `R002 L26`: «the model may add subtitles and background music by default»; `R008 L97` | w kazdym prompcie z rekwizytem: „no subtitles, no captions, no on-screen text, no background music” |
| GK-07 | czytelnosc tekstu wygenerowanego w obrazie: **BRAK DANYCH** | szukano w `R002`, `R003`, `R008` (frazy: tekst w obrazie, czytelnosc, text rendering, legibility, typography) — 0 trafien | wszystkie teksty ekranowe w montazu; nie liczyc na czytelnosc tekstu z modelu |
| GK-08 | limit dlugosci pola promptu: **BRAK DANYCH** | `DEC` ECHO-038 pkt 3 | blok „co ma i czego nie ma” moze byc dlugi — sprawdzic w aplikacji przy pierwszym tescie |
| GK-09 | liczba klatek na sekunde: **BRAK DANYCH**; w planach ZALOZENIE 24 fps | `P2` sek. 1 (wiersz fps); zadne z badan Klinga z tabeli 0.4 (`R001`, `R002`, `R003`, `R005`, `R008`) jej nie podaje (szukano: fps, frame rate, klatek na s — 0 trafien dla Klinga) | klatki w tabeli 4 liczone przy 24 fps; ms nadrzedne |
| GK-10 | osobnego parametru negatywnego prompta w tabelach 4.0 brak | `R003 L48` (tresc zadania: `prompt` + `settings` + `options`) | lista „Avoid:” wewnatrz promptu |
| GK-11 | dryf twarzy i postaci przy dlugich klipach i obrotach — relacje rzedu 4, NIEPOTWIERDZONE; dla rekwizytow **BRAK DANYCH** | `R008 L49`, `R008 L100` | utrzymanie szczegolu rekwizytu (liczba elementow nadruku, kolor) do sprawdzenia kontrola QA po kazdym klipie |
| GK-12 | skutecznosc sterowania ruchem kamery z promptu w 4.0: **BRAK DANYCH** | zatwierdzone badania tego nie opisuja (`PK-A01` sek. 7.2) | ruch kamery w tabelach insertow = zamiar do sprawdzenia w tescie zerowym |
| GK-13 | zachowanie filtrow tresci wobec laboratorium z fiolka, scen szpitalnych i realnych marek: **BRAK DANYCH** | `DEC` ECHO-023 (temat niewykonany); `PK-RD` `RD-P11` | test przed pelnym wsadem; fiolka i paski TV jako obszary ryzyka |
| GK-14 | dzwiek: stereo generowany z opisu w prompcie; calego audio nie da sie wylaczyc w 4.0 | `R003 L52`: «Audio output is two-channel stereo»; `R002 L26` | dzwieki rekwizytow (wibracja, szelest, beep) opisuje sie w prompcie; moment dzwieku nie jest gwarantowany (GK-05, ECHO-036 pkt 3) |

### 1.3 Spis rekwizytow E01 (jedna pozycja = jedna karta w sekcji 2)

| ID | Rekwizyt | Segmenty (kolejnosc SC) | Status zrodla | Karta |
|---|---|---|---|---|
| RW-01 | Zolta teczka Marty (i szafa, do ktorej trafia) | S2, S6; S14 do decyzji | [SC] + [R4] | 2.1 |
| RW-02 | Sweter Michala z dinozaurem | S1, S10, S14 | [SC] | 2.2 |
| RW-03 | Fiolka z bezbarwnym plynem | S3 | [SC] | 2.3 |
| RW-04 | Karteczka na kamerze przemyslowej | S3 | [SC] | 2.4 |
| RW-05 | Telefony i ekrany z tekstami wiadomosci (w tym monitor EKG w S12 i ekran nawigacji w S15) | S1, S5, S6, W-7, S7, S8, W-5, P4, S9, S10, S11, S12, S14, S15 | [SC] + [R4] | 2.5 |
| RW-06 | Mapa PSE w czterech stanach (oraz mapa swiata w S14) | S2, S5, S6, S11, S14 | [SC] + [R4] | 2.6 |
| RW-07 | Artykul z przypisem Dabrowskiego (wydruk S8, strona na ekranie P4) | S8, P4 | [SC] | 2.7 |
| RW-08 | Grafiki wstawek TV (studio, paski, ekrany telewizyjne) | W-10, W-7, W-5, W-1, S9, S14 | [SC] + [R4] | 2.8 |
| RW-09 | Zegarki i kalendarze | brak jako rekwizyt; godziny tylko jako dane na ekranach i w dialogu | BRAK DANYCH | 2.9 |
| RW-10 | Napisy czasu (T MINUS, napisy blokow P1-P4) | S3, P1, P2, P3, P4 | [SC] | 2.10 |
| RW-11 | Dlonie i bizuteria (stan zerowy, obraczki) | S1, S5, S10, S12 | BRAK DANYCH + [R4] | 2.11 |
| RW-12 | Rekwizyty drugoplanowe (tabela skrocona) | wiele | [SC] | 2.12 |

## 2. Karty rekwizytow

Konwencja kart: tabela „Pole / Wartosc” (opis, gdzie sie pojawia, ciaglosc, zagrozenia, referencja do przygotowania, rozbieznosci), potem tabela „Stan w kazdej scenie”. Odnosniki do insertow: sekcja 5.1 (`IW-nn`). Stany oznaczone [SC] sa kanonem; [R4] — materialy produkcyjne; [PROP] — propozycja rezyserska.

### 2.1 RW-01 Zolta teczka Marty (i szafa)

| Pole | Wartosc |
|---|---|
| Opis | kanon: «żółta teczka» «w twardej okładce. Leży płasko, zakryta papierami.» (`SC L154`-`L155`); trafia do szafy: «Marta odkłada teczkę do szafy. Zamyka.» (`SC L158`). [R4]: «Twarda okładka, żółta, format A4» (`U05 L102`); szafa metalowa (`BS2 L58`, `BS6 L18`). Zawartosc: nota SC mowi o «żółtą teczką i zdjęciem Piotra» (`SC L26`-`L27`), `U05 L9`: «w środku zdjęcie Piotra i dokumenty misji Ares IV». **Zadna scena SC nie pokazuje wnetrza teczki** — jej zawartosc i wyglad zdjecia to BRAK DANYCH (szukano: `SC L1`-`L1263`; decyzja `RD-K08`). |
| Kiedy sie pojawia | S2 (`SC L154`-`L158`), S6 — tylko szafa i spojrzenie Marty (`SC L582`-`L583`); S14 — SC teczki nie wspomina (`SC L1200`-`L1205`), a nota SC i `U05 L14` mowia co innego (RR-01). E02/E03: poza zakresem (ECHO-005); `U05 L16` je wymienia, nie uzyte. |
| Ciaglosc | ta sama teczka (twarda okladka, zolta, A4, bez napisow i etykiet — PROPOZYCJA); ta sama szafa w S2 i S6 («Szafa powinna być widoczna w tle», `N08 L39`; «Szafa (Beat 7) powinna być w kadrze konsekwentnie — powróci w Scenie 6», `BS2 L83`); szafa zamknieta po schowaniu i w S6; miedzy S2 a S6 SC nie pokazuje wyjecia teczki z szafy. Stan teczki w zakonczeniu (S14): **nierozstrzygniety** — nota SC (rzad 1, `SC L26`-`L27`: «Cliffhanger: Marta z żółtą» «teczką i zdjęciem Piotra.») przewiduje teczke u Marty, a sceny S14 jej nie pokazuja (RR-01, `RD-K19`); plik nie przesadza wariantu i nie traktuje zadnego z nich jako bledu (G3). Odcien zoltego: BRAK DANYCH (RS-7). |
| Zagrozenia | (1) model otwiera teczke albo odslania zdjecie/dokumenty = nowy fakt (G3, `RD-K08`); (2) zmiana formatu lub koloru (folder papierowy, segregator, inny odcien); (3) teczka zostaje na biurku po scenie schowania albo pojawia sie na biurku w S6 (SC: «Marta odkłada teczkę do szafy.», `SC L158`; w S6 tylko szafa, `SC L582`-`L583`); powrot teczki w S14 to wariant z noty SC objety RR-01 i `RD-K19` — nie jest zagrozeniem do czasu decyzji wlasciciela (`Q6-01`); (4) szafa zmienia wyglad lub miejsce w kadrze miedzy S2, S6 i S14; (5) napis, etykieta lub logo na okladce (tekst w kadrze: GK-06, GK-07); (6) druga zolta teczka — teczka Karoliny w plecaku (`N02 L24`) wchodzi do S1 (RR-02); (7) insert 1-2 s vs min. 3 s klipu (GK-01); (8) papiery zakrywajace teczke zostaja odsloniete w calosci («ledwo widoczna», `U03 L24`) |
| Referencja do przygotowania | PROPOZYCJA: `REF_TECZKA` — 3 zdjecia: (a) plasko z gory, polowicznie zakryta papierami, obok kubek (stan S2 przed schowaniem); (b) 3/4 z bliska: twarda okladka, krawedz, rog; (c) zamknieta szafa metalowa w kontekscie sali (plansza lokacji, `A05`). Element obiektu (GK-03) tylko jesli teczka wystapi w klipie z ruchem; wystarczy `first_frame` (GK-02). Zrodlo zdjec: wlasciciel (`RD-P15`). |
| Rozbieznosci | RR-01, RR-02, RR-03 |
| Inserty | IW-02 (teczka na biurku), IW-03 (szafa po informacji o Aresie IV), IW-04 (szafa w S14, [R4]/[PROP]) |

| Segment | Linie SC | Stan teczki | Status |
|---|---|---|---|
| S2 do `SC L158` | L154-L156 | na biurku Marty, plasko, zakryta papierami, miedzy raportami i kubkiem; widoczna «przez chwilę» | [SC] |
| S2 po `SC L158` | L158 | w szafie, szafa zamknieta; Marta bierze raport od Tomka | [SC] |
| S3, S4, W-10, S5 | — | poza kadrem; zalozenie ciaglosci: w szafie | BRAK DANYCH (SC milczy) |
| S6 | L582-L583 | w szafie, szafa zamknieta; Marta patrzy raz, «przez jedną sekundę» | [SC] |
| S7-S10, W-7, W-5, P1-P4 | — | poza kadrem (sceny poza PSE) | — |
| S11 | L1005-L1046 | sala PSE; SC nie wspomina teczki ani szafy; `N08 L39` wymaga szafy w tle w scenach PSE | BRAK DANYCH + [R4] |
| S14 | L1170-L1175, L1200-L1205 | SC milczy; wariant noty: Marta z teczka i zdjeciem (RR-01) albo zamknieta szafa w tle (`U05 L14`); stan do decyzji `RD-K19` | BRAK DANYCH |

### 2.2 RW-02 Sweter Michala z dinozaurem

| Pole | Wartosc |
|---|---|
| Opis | kanon: «On ma sweter -- jasnożółty, z nadrukiem dinozaura w okularach.» (`SC L73`); dzianina: «bright yellow knitted sweater» (`UAF L22`). **Jeden dinozaur:** SC uzywa liczby pojedynczej (`SC L73`); „jeden” wprost: «JEDNYM dinozaurem w okularach na piersi» (`BS10 L13`), «EXACTLY ONE green cartoon dinosaur centered on the chest — ONE dinosaur only, no second, no third, no repeated pattern» (`UAF L22`-`L23`). Pozycja nadruku: na piersi (`BS10 L13`; «centered on the chest», `UAF L23`) [R4]. Kolor dinozaura i okulary: SC — okulary tak, kolor BRAK DANYCH; `UAF L22` — «green cartoon dinosaur» bez okularow (RR-04a, RR-04b). Wysokosc nadruku: `AN3T` R-09 cytuje `F1 L65`: «the dinosaur is approximately 12–15 cm tall» [R4]. |
| Kiedy sie pojawia | S1 noszony przez Michala (`SC L73`-`L123`, insert IW-01); S10 po Michale (`SC L993`-`L1002`); S14 dwa razy (`SC L1180`-`L1181`, `SC L1208`-`L1209`). E03: `U05 L103` wymienia, poza zakresem. |
| Ciaglosc | ten sam nadruk i odcien we wszystkich trzech scenach; jeden dinozaur w okularach z przodu; **plecy: jeden taki sam dinozaur w okularach, tego samego rozmiaru co z przodu, w KAZDYM klipie, w ktorym widac plecy** (kanon SC L73, ECHO-089, ECHO-099); rekawy bez nadruku; sweter nigdy na Karolinie («nie zakłada. Tylko trzyma», `SC L999`); w S10 i S14 sweter nie jest noszony — wymaga wlasnej referencji (nie „ubior postaci”); S14: dwa identyczne kadry swetra na fotelu (`ARS L1461`-`L1462`: «identyczny kadr jak ujęcie 6») — jedna klatka referencyjna dla obu klipow. Droga swetra od S1 do pokoju Karoliny w S10 nie jest pokazana: BRAK DANYCH (nie dopisujemy). |
| Zagrozenia | (1) drugi dinozaur lub powtarzajacy sie wzor (rekawy; na plecach ma byc dokladnie jeden, taki jak z przodu); (2) dinozaur bez okularow lub w innym kolorze (RR-04a, RR-04b); (3) nadruk na ubraniu Karoliny albo zolty sweter na Karolinie; (4) odbicie lustrzane kadru (`UAF L19`: «Never mirror») odwraca nadruk; (5) w ciemnym kadrze S14 zolty zmienia odcien («Żółty kolor w ciemnym kadrze», `U05 L26`); (6) sweter znika z kadru S14 albo zmienia miejsce (krzeslo/fotel, RR-05); (7) w S10 model zaklada sweter na Karoline; (8) gesty z nadrukiem dodane w osi P2 (`P2 E037`: wskazanie palcem; `P2 E049`: stukniecie) — **nie ma ich w SC** [PROP] i zwiekszaja ryzyko znieksztalcenia nadruku; (9) insert 2 s vs 3 s (RR-06) |
| Referencja do przygotowania | PROPOZYCJA: `REF_SWETER_DINOZAUR` wg `P2` sek. 3 (makro nadruku: jeden dinozaur w okularach na zoltej dzianinie) **po decyzji o okularach i kolorze** (`RD-K17`); dodatkowo (a) sweter noszony z przodu (do Elementu Michala), (b) sweter lezacy na krzesle w kacie pokoju (S10), (c) sweter na fotelu (S14), (d) tyl swetra (gladki). Skala nadruku wzgledem swetra: BRAK DANYCH w SC. Zrodlo zdjec: wlasciciel (`RD-P15`). |
| Rozbieznosci | RR-04a, RR-04b, RR-05, RR-06 |
| Inserty | IW-01 (S1, makro), IW-16 (S10), IW-17 (S14, dwa razy) |

| Segment | Linie SC | Stan swetra | Status |
|---|---|---|---|
| S1 | L73-L123 | na Michale; Karolina patrzy na sweter z usmiechem (L119-L120); Michal rozklada rece (L120) | [SC] |
| S2-S9, W-7, W-5, P1-P4 | — | poza kadrem | — |
| S10 start | L993-L994 | na krzesle w kacie pokoju; «Jasnożółty. Z dinozaurem w okularach.» | [SC] |
| S10 srodek | L998-L999 | w dwoch rekach Karoliny, nie zalozony | [SC] |
| S10 koniec | L1001-L1002 | w ramionach Karoliny pod oknem | [SC] |
| S11-S13, W-1 | — | poza kadrem; stan miedzy S10 a S14 (T-5 do T0) nie jest opisany | BRAK DANYCH |
| S14, pierwszy raz | L1178-L1181 | na fotelu; «Żółty. Z dinozaurem.» (bez „w okularach”); Karolina na podlodze pod oknem | [SC] |
| S14, drugi raz | L1207-L1209 | jak wyzej, po bloku Marty i Agi | [SC] |

### 2.3 RW-03 Fiolka z bezbarwnym plynem

| Pole | Wartosc |
|---|---|
| Opis | kanon: «fiolka z bezbarwnym płynem» na blacie przed Vera przy boksie laminarnym (`SC L265`-`L266`); Vera «otwiera fiolkę. Praca trwa krótko. Zamknięta. Skończone.» (`SC L284`); «Fiolka jest pusta.» (`SC L287`). [R4]: «Mała fiolka» (`U05 L33`); «bezbarwna, prosta — nie dramatyzować rekwizytu» (`BS3 L64`). Co dokladnie Vera robi z zawartoscia i gdzie ona trafia: BRAK DANYCH w SC (decyzja `RD-K04`). |
| Kiedy sie pojawia | tylko S3 (Oslo, BSL-4, T MINUS 14 DNI), trzy stany: pelna, w pracy, pusta (tabela nizej). |
| Ciaglosc | ten sam przedmiot (mala fiolka, szklo, bezbarwny plyn) od pierwszego do ostatniego kadru; w stanie pustym to samo szklo bez cieczy, stoi na blacie w tym samym miejscu (`BS3 L53`: «Fiolka stoi — pusta»); w kadrze jest jedna fiolka; dlonie w rekawicach, kombinezon P3 (`BS3 L50`, `SC L266`). |
| Zagrozenia | (1) model barwi plyn, dodaje swiecenie, dym albo symbol zagrozenia biologicznego (`BS3 L64`); (2) etykieta lub nazwa na fiolce, np. „ADAM-1” (RR-08; tekst w kadrze, GK-07); (3) w ostatnim kadrze plyn nadal widoczny — model nie „oprozni” szkla (kontrola QA); (4) fiolka znika z boksu (RR-07); (5) dodatkowe fiolki, statyw z probowkami, rozlany plyn (nowe fakty o czynie Very); (6) fiolka wygladajaca inaczej w trzech ujeciach tej samej sceny; (7) filtry tresci wobec sceny z fiolka — BRAK DANYCH (GK-13, `RD-P11`) |
| Referencja do przygotowania | PROPOZYCJA: `REF_FIOLKA_PELNA` i `REF_FIOLKA_PUSTA` — dwa zdjecia tego samego szkla w tym samym kadrze 3/4 i swietle (zimna fluorescencja, `N08 L13`), bez etykiety; `REF_BOKS_PUSTY` (plansza boksu bez Very, `first_frame` dla IW-07; plansza lokacji w `A05`). |
| Rozbieznosci | RR-07, RR-08 |
| Inserty | IW-05 (fiolka na blacie), IW-07 (pusty boks i pusta fiolka) |

| Moment S3 | Linie SC | Stan fiolki | Status |
|---|---|---|---|
| wejscie w scene | L265-L266 | na blacie boksu, pelna (bezbarwny plyn); Vera patrzy «długo. Nie z wahaniem.» (L268) | [SC] |
| «Już po wszystkim.» | L281-L282 | bez zmian; Vera mowi do siebie szeptem | [SC] |
| praca | L284 | otwierana i zamykana; ruchy dloni precyzyjne (`BS3 L50`); co sie dzieje z plynem — nie pokazujemy | [SC] + BRAK DANYCH |
| po wyjsciu Very | L286-L287 | pusta, na blacie pustego boksu; kamera zostaje «kilka sekund dłużej niż potrzeba» (`U03 L38`) | [SC] + [R4] |

### 2.4 RW-04 Karteczka na kamerze przemyslowej (i kamera)

| Pole | Wartosc |
|---|---|
| Opis | kanon: «Vera odwraca się do kamery przemysłowej w rogu. Wyjmuje z kieszeni żółtą karteczkę samoprzylepną. Zasłania obiektyw. Dokładnie. Bez pośpiechu.» (`SC L275`-`L277`). [R4]: kamery przemyslowe «widoczne, z czerwonymi diodami "nagrywanie"» (`N08 L14`) i «musi być wyraźnie widoczna wcześniej» (`N08 L17`); po gescie kamera jest «ślepa» (`U05 L47`). Rozmiar karteczki, typ kamery i stan diody po zaslonieciu: BRAK DANYCH w SC. |
| Kiedy sie pojawia | tylko S3: kamera w planie ogolnym przed gestem (wymog `N08 L17`), gest (`SC L275`-`L277`), kamera z karteczka az do konca sceny. |
| Ciaglosc | ta sama kamera w tym samym rogu przez cala scene; karteczka zolta, plaska, przyklejona na calym obiektywie (po gescie nigdy nie odpada ani sie nie przesuwa); przed gestem karteczki nie widac (kieszen); jesli w pozniejszych ujeciach S3 kamera jest w kadrze — zawsze z karteczka. Dioda po zaslonieciu: PROPOZYCJA — nadal widoczna obok karteczki (kamera ślepa, nie wylaczona); do akceptacji. |
| Zagrozenia | (1) karteczka na obudowie obok obiektywu zamiast na obiektywie; (2) inny kolor lub rozmiar (biala, wielka); (3) wiele kamer albo kamera innego typu (kopulka, ruchoma) w kolejnych ujeciach; (4) napis lub rysunek na karteczce (tekst w kadrze, GK-06/07); (5) Vera zaslania obiektyw reka zamiast karteczka; (6) zblizenie na twarz Very przy geście (`U03 L36`: «jeden kadr, bez zbliżenia na twarz»); (7) kamera w ostatnich kadrach S3 znow „widzi” (karteczka znika); (8) pomylenie z karteczkami z loginami z S11 (`SC L1038`, kolor niepodany) — rozne sceny i miejsca, ale ten sam motyw zoltego |
| Referencja do przygotowania | PROPOZYCJA: `REF_KAMERA_BSL4` (2 zdjecia): kamera przemyslowa w rogu bez karteczki (z dioda) oraz ta sama z zolta karteczka na obiektywie; plansza rogu laboratorium z kamera (`A05`); do insertu IW-06. Dzwiek: szelest karteczki (`U04 L60`). |
| Rozbieznosci | brak (zrodla zgodne); kolejnosc P1/S3 nie dotyczy rekwizytu (RR-19 dla napisu) |
| Inserty | IW-06 (kamera z karteczka; wariant szeroki `U03 L36` i wariant zblizenie `U05 L47`) |

| Moment S3 | Linie SC | Stan karteczki i kamery | Status |
|---|---|---|---|
| przed gestem | L257-L274 | kamera w rogu, widoczna (plan ogolny wg `N08 L17`), bez karteczki; karteczka w kieszeni Very | [SC] + [R4] |
| gest | L275-L277 | Vera wyjmuje karteczke z kieszeni i zaslania obiektyw, «Dokładnie. Bez pośpiechu.» | [SC] |
| po geście | L278-L289 | karteczka na obiektywie do konca sceny; kamera «ślepa» | [SC] + [R4] |

### 2.5 RW-05 Telefony i ekrany z tekstami wiadomosci

| Pole | Wartosc |
|---|---|
| Opis | W E01 jest kilka odrebnych urzadzen (tabela 2.5.1). Kluczowy dla fabuly jest **telefon Karoliny** i wiadomosci Michala (kolejne „stopnie milczenia”, `U05 L59`: «Kiedy wiadomości milkną — wiemy.»). SC nie podaje wygladu zadnego telefonu (marka, kolor, etui, rozmiar): BRAK DANYCH (szukano `SC L1`-`L1263`). |
| Kiedy sie pojawia | S1, S5, S6, W-7, S7, S8, W-5, P4, S9, S10, S11, S12 (monitor EKG, RW-05h), S14, S15 (ekran nawigacji, RW-05g) — tabela 2.5.2 (stan w kazdej scenie) i tabela 3. |
| Ciaglosc | **jeden telefon Karoliny** we wszystkich scenach (S1, W-7, W-5, S9, S10, S14): ta sama obudowa, to samo etui, ta sama reka dominujaca; bez widocznego logo producenta (PROPOZYCJA, `Q6-04`; marki: `DEC` ECHO-023, `RD-K15`); stan ekranu zgodny z tabela 2.5.2 (swieci / z wiadomoscia / zgaszony); **drugi, prywatny telefon Marty wyglada inaczej niz pierwszy** («powinien różnić się wizualnie od służbowego», `BS5 L94`); telefon Very w S8 ekranem do dolu po geście (`SC L830`); tekst ekranowy zawsze z listy 2.5.3 (dosłowne brzmienia), godziny tylko takie jak w SC (RS-5). |
| Zagrozenia | (1) nieczytelny lub „zmyslony” tekst na ekranie, inny jezyk, zmyslone nazwy kontaktow (GK-07; tekst w montazu, RS-4); (2) logo producenta telefonu i aplikacji (marki, `RD-K15`); (3) pasek statusu z zegarem o innej godzinie niz wiadomosc (RS-5; w insertach pasek bez zegara — PROPOZYCJA); (4) telefon Karoliny zmienia wyglad miedzy scenami; (5) telefon Marty w S5: «Telefon na biurku» (`SC L383`) — rodzaj (stacjonarny czy komorkowy) BRAK DANYCH w SC, rz.4 mowi komorkowy (RR-17); model moze wybrac inny niz w S11; (6) S14: «Czarny ekran» (`SC L1179`) — model rozswietla ekran lub dodaje powiadomienia; (7) telefon Very konczy ekranem do gory (`SC L830` mowi: ekranem do dolu); (8) zdjecie kontaktu „Aga” z dwiema dziewczynkami (`SC L824`-`L825`): wygenerowane twarze musza byc spojne z arkuszem Agi (`A03`), nie dopisujemy imion dziewczynek ani relacji; (9) S1: gdzie lezy telefon przed wibracja (SC milczy: «Telefon Karoliny wibruje.», `SC L90`; `P2 E058`: «na murku obok niej») i gdzie jest chowany (`SC L110`: «Karolina chowa telefon.») — kieszen/torba/plecak (`RD-P24`); (10) dlonie trzymajace telefon: brak obraczek i bizuterii (RW-11) |
| Referencja do przygotowania | PROPOZYCJA: `REF_TELEFON_KAROLINY` (przod, tyl, w dloni; ekran zgaszony), `REF_TELEFON_MARTY_BIURKO`, `REF_TELEFON_MARTY_PRYWATNY` (wyraznie inny), `REF_TELEFON_VERY` (ekranem do gory i do dolu), `REF_SLUCHAWKA_WEWNETRZNA` (S6; «telefonu stacjonarnego na ścianie», `BS6 L38` [R4]), `REF_LAPTOP_VERY`, plansze czystych ekranow bez tekstu (czat, lista polaczen, galeria polaczen) pod nakladke tekstu w montazu (RS-4). Zrodlo: wlasciciel (`RD-P15`). |
| Rozbieznosci | RR-09, RR-10, RR-11, RR-17, RR-20, RR-21, RR-23b, RR-25, RR-28 |
| Inserty | IW-08 (S1 telefon na murku, [PROP] z `P2`), IW-09 (W-7), IW-10 (W-5), IW-11 (S10), IW-12 (S8 telefon Very), IW-23 (ekran ESA, S14), IW-24 (nawigacja, S15), IW-28 (monitor EKG, S12, kadr otwierajacy) |

#### 2.5.1 Urzadzenia (spis)

| ID | Urzadzenie | Segmenty | Zrodlo kanonu | Uwagi |
|---|---|---|---|---|
| RW-05a | telefon Karoliny | S1, W-7, W-5, S9, S10, S14 | `SC L90`, `L600`-`L603`, `L852`-`L857`, `L934`, `L954`-`L955`, `L982`-`L991`, `L1179` | wibruje, ekran z wiadomosciami Michala, polaczenia, czarny ekran |
| RW-05b | telefon na biurku Marty | S5 | `SC L383`: «Telefon na biurku. Wyświetlacz: "Karolina"» | rodzaj: RR-17 (SC milczy; `BS5 L16`, `BS5 L41`: komorkowy) |
| RW-05c | drugi, prywatny telefon Marty | S5 (SMS); S11 (`SC L1044`: «Marta sprawdza telefon przez sekundę»; ktory telefon — BRAK DANYCH) | `SC L415`-`L419` | po SMS «Chowa telefon.» |
| RW-05d | telefon wewnetrzny „numer trzy” | S6 | `SC L543`, `L545`, `L547`, `L561` | «telefonu stacjonarnego na ścianie» tylko `BS6 L38` [R4] |
| RW-05e | telefon Very | S8 | `SC L822`-`L830` | kontakt „Aga”, zdjecie profilowe, kciuk nad przyciskiem, ekranem do dolu |
| RW-05f | laptopy i ekrany pracy | S7 (laptop Agi, wideokonferencja), S8 (laptop Very, portal), P4 (laptop Very, artykul) | `SC L769`, `L793`; `L812`-`L813`; `L876`-`L893` | tresc artykulu: RW-07 |
| RW-05g | ekrany sc. 14 i 15 | S14 (ESA, laboratorium Agi, telewizor Very), S15 (nawigacja statku) | `SC L1188`; `L1214`; `L1183`; `L1248`-`L1251` | sekwencje genetyczne na ekranie Agi bez tekstu w SC |
| RW-05h | monitor EKG | S12 | `SC L1052` («Monitor.»), `L1076`, `L1087`, `L1103` | EKG, saturacja, cisnienie (`N08 L68` [R4]); beep jako metronom, milknie po scenie (`U06 L148`) |

#### 2.5.2 Stan w kazdej scenie

| Segment | Urzadzenie | Stan | Linie SC | Status |
|---|---|---|---|---|
| S1 | RW-05a | wibruje; Karolina patrzy na ekran; odbiera; po rozmowie «Rozłączenie. Karolina chowa telefon.» | L90-L110 | [SC]; tekst na ekranie: RR-09 |
| S5 | RW-05b | na biurku, wyswietlacz «Karolina»; Marta odbiera «miękko» | L383-L385 | [SC] |
| S5 | RW-05c | Marta «odblokowuje drugi telefon, prywatny», pisze SMS (TE-05), chowa | L415-L419 | [SC]; widocznosc tekstu: RR-10 |
| S6 | RW-05d | pilny na wewnetrznym nr 3; Marta odbiera, slucha, odklada sluchawke | L543-L561 | [SC] |
| W-7 | RW-05a | «Kadr: telefon Karoliny.» wiadomosc 18:23 (TE-10); Karolina pisze odpowiedz, tresci nie widac | L600-L603 | [SC] |
| S7 | RW-05f | wideokonferencja: twarze lekarzy na ekranach; Aga «rozłącza połączenie» | L769, L793 | [SC]; laptop: `BS7` [R4] |
| S8 | RW-05f | laptop z portalem (TE-12) | L812-L813 | [SC] |
| S8 | RW-05e | Vera bierze telefon, kontakt „Aga”, zdjecie profilowe, kciuk nad przyciskiem, nie naciska, odklada ekranem do dolu | L822-L830 | [SC] |
| W-5 | RW-05a | «Kadr: telefon Karoliny.» wiadomosc 09:47 (TE-15); Karolina wybiera numer; sygnal, sygnal, poczta glosowa; odklada telefon | L852-L857 | [SC] |
| P4 | RW-05f | laptop Very: strona czasopisma (RW-07); Vera zamyka laptopa | L876-L893 | [SC] |
| S9 | RW-05a | w rece Karoliny na fotelu; «Michał pisał. Teraz nie pisze.» | L934, L954-L955 | [SC] |
| S10 | RW-05a | na kolanie, ekran ku gorze; ostatnia wiadomosc (TE-21), «Godzina: wczoraj, wieczór. Po wczoraj: nic.»; galeria polaczen; automat (TE-22); «Rozłącza. Siedzi.» | L982-L991 | [SC]; RR-11 |
| S11 | RW-05c lub inny | Marta «sprawdza telefon przez sekundę ... Chowa go z powrotem» | L1044-L1045 | [SC]; ktory telefon — BRAK DANYCH |
| S12 | RW-05h | EKG (sinusoida), beep jako metronom; kadr otwierajacy sceny wg `U03 L96` (insert IW-28; rozbieznosc RR-28); milknie po scenie | L1052, L1103 | [SC] + [R4]; kadr IW-28 = PROPOZYCJA REZYSERSKA |
| S14 | RW-05a | w rece Karoliny: «Telefon w ręce. Czarny ekran.» (L1179); po drugim kadrze swetra osobna linia «Czarny ekran.» (L1211) | L1179, L1211 | [SC]; interpretacja L1211: RR-20 |
| S14 | RW-05g | ekran ESA «ARES IV -- SIGNAL INTERRUPTED.» (TE-23); ekran Agi: dwie sekwencje genetyczne; telewizor Very (mapa swiata), potem wylaczony | L1183, L1188, L1214, L1221 | [SC] |
| S15 | RW-05g | ekran nawigacji: kurs, predkosc, port docelowy (TE-24); czerwona lampka | L1248-L1251 | [SC] |

#### 2.5.3 Teksty ekranowe urzadzen (dosłownie z SC; realizacja w montazu, RS-4)

| TE (A01) | Tekst | Segment | Urzadzenie | Linie SC | Uwagi |
|---|---|---|---|---|---|
| TE-04 | «Karolina» | S5 | wyswietlacz telefonu na biurku | L383 | jedyny napis na ekranie telefonu w S5 |
| TE-05 | «Aga, jutro możesz pogadać? Przepraszam, że znowu o złej porze. M.» | S5 | SMS na prywatnym telefonie Marty | L417-L418 | czy widz czyta tresc: RR-10 |
| TE-10 | «Cześć :) słyszałaś o tym? Tata mówi żeby się nie panikować. Mam trochę gardło ale pewnie z klimy. Jutro normalnie tak?» godzina 18:23 | W-7 | ekran telefonu Karoliny (od Michala) | L600-L602 | odpowiedz Karoliny: widz nie widzi tresci (L603) |
| TE-12 | «TAJEMNICZA CHOROBA MĘŻCZYZN -- TRZECI PRZYPADEK W BERLINIE.» | S8 | portal na laptopie Very | L813 | zrodla zgodne; tekst w montazu |
| TE-14 | kontakt «Aga» + zdjecie profilowe | S8 | telefon Very | L824-L825 | RR-21 |
| TE-15 | «Jestem w szpitalu, to pewnie nic. Przyjdź dzisiaj?» godzina 09:47 | W-5 | ekran telefonu Karoliny | L853-L854 | RR-11 |
| TE-21 | «Gorączka trochę spada. Nie martw się.» «Godzina: wczoraj, wieczór.» | S10 | ekran telefonu Karoliny | L984-L985 | RR-11 |
| TE-22 | «Numer jest chwilowo niedostępny.» | S10 | glos automatu (dzwiek, nie tekst na ekranie) | L989 | brak tekstu na ekranie; dzwiek wg `A07` |
| TE-23 | «ARES IV -- SIGNAL INTERRUPTED.» | S14 | ekran ESA | L1188 | realna instytucja w kadrze (`RD-K15`) |
| TE-24 | «SWINOUJSCIE -- GAZOPORT» | S15 | ekran nawigacji | L1250-L1251 | nazwa realnego portu (RD-K15) |

### 2.6 RW-06 Mapa PSE w czterech stanach (i mapa swiata w S14)

| Pole | Wartosc |
|---|---|
| Opis | kanon: telebim z mapa sieci energetycznej Polski «w czasie rzeczywistym. Zielona, spokojna.» (`SC L131`-`L132`). [R4]: zielona = sprawna, pomaranczowa = awaria lub ryzyko, czerwona = wylaczona (`U05 L64`); punkty to GPZ (`N08 L29`); mapa to «wizualny wykres katastrofy» (`U05 L72`). Mapa swiata w S14: «Pomarańczowa -- od brzegów ku środkowi. Pierwsze czerwone punkty.» (`SC L1162`-`L1163`); «prosta mapa z nałożonymi punktami (mogą być realizowane jako practical lub w postprodukcji)», ok. 5 s (`N08 L101`, `L105`). Napisy, legenda i nazwy na mapie: SC nie wymaga — BRAK DANYCH, wiec bez tekstu (RS-4). |
| Kiedy sie pojawia | telebim w tle S2, S5, S6, S11, S14; inserty mapy wg `U05 L67`-`L70` w S2, S5, S11, S14 (IW-18..IW-21); mapa swiata na poczatku montazu S14 (IW-21) i na telewizorze Very (`SC L1183`). |
| Ciaglosc | **jedna mapa bazowa** (ten sam ksztalt kraju, te same punkty GPZ) i cztery stany zmieniajace tylko kolor punktow; w obrebie jednej sceny jeden stan; kolejnosc stanow nie cofa sie (zielony → wiecej pomaranczowego → pomaranczowy z czerwonymi); pierwsza i ostatnia klatka klipow PSE w jednej scenie maja ten sam stan; syreny alarmowe przy czerwonych punktach tylko w S14 (`SC L1163`, `L1202`). |
| Zagrozenia | (1) model koloruje mape wg nastroju sceny (czerwien w S5/S6, gdzie SC mowi «Telebimy spokojne»); (2) zmiana ksztaltu kraju, dodanie nazw miast, legendy, tekstu (realne nazwy, GK-07); (3) zbyt wiele czerwonych punktow w S11 (SC: tylko pomaranczowe, `SC L1042`); (4) liczba czerwonych w S14 inna niz w zrodle (RR-12c); (5) mapa swiata z Europa juz czerwona, gdy SC mowi: «Pierwsze czerwone punkty.» (`SC L1163`; RR-12d); (6) pulsowanie i animacja punktow w klipie bez kontroli (GK-12); (7) mapa PSE i mapa swiata wygladaja jak ta sama plansza (rozne rzeczy) |
| Referencja do przygotowania | PROPOZYCJA: `REF_MAPA_PSE_STAN1..STAN4` (4 plansze graficzne bez tekstu: ta sama baza, zmieniony kolor punktow) i `REF_MAPA_SWIATA` (1-2 plansze); przygotowane poza Klingiem i uzywane jako `first_frame` / `refer_image` albo jako nakladka w montazu ([GRAF], `PK-A01` KB-04, KB-21: wybor [GRAF] albo T2V = decyzja produktowa, `Q6-10`). Liczba i rozklad punktow w kazdym stanie: do decyzji `RD-K28`; opisowo, bez liczb (PROPOZYCJA): stan 1 — brak pomaranczowych; stan 2 — pojedyncze; stan 3 — wyrazna czesc; stan 4 — wiekszosc plus czerwone. |
| Rozbieznosci | RR-12a, RR-12b, RR-12c, RR-12d |
| Inserty | IW-18 (S2), IW-19 (S5), IW-20 (S11), IW-21 (S14, mapa PSE i mapa swiata) |

| Stan | Segment i dzien osi T | Wg SC (rzad 1) | Wg materialow produkcyjnych (rz.4) | Status |
|---|---|---|---|---|
| 1 | S2 (dzien: `RD-K30`) | «Zielona, spokojna.» (L132) | zielona, spokojna (`U05 L67`; `U03 L20`) | zgodne [SC] |
| 2 | S5 i S6 (T MINUS 9 DNI, ten sam dzien) | «Telebimy spokojne.» (L373; L537) | «więcej pomarańczowego. Subtelna zmiana.» (`U05 L68`); `BS5 L14`: «Telebimy w tle — zielone, spokojne» | ROZBIEZNOSC RR-12a |
| 3 | S11 (T MINUS 4 DNI) | «więcej pomarańczowych punktów niż tydzień temu» (L1042) | «dominuje pomarańcz, kilka czerwonych punktów» (`U05 L69`) | ROZBIEZNOSC RR-12b |
| 4 | S14 (T ZERO) | «prawie cała pomarańczowa. Kilkanaście czerwonych punktów» (L1201-L1203) | «Trzy czerwone punkty pulsują.» (`U05 L70`) | ROZBIEZNOSC RR-12c |
| swiat | S14, poczatek montazu | «Pomarańczowa -- od brzegów ku środkowi. Pierwsze czerwone punkty.» (L1162-L1163) | «Europa już czerwona. Ameryki pomarańczowe i rosnące.» (`N08 L103`) | ROZBIEZNOSC RR-12d |

### 2.7 RW-07 Artykul z przypisem Dabrowskiego (wydruk w S8, strona na ekranie w P4)

| Pole | Wartosc |
|---|---|
| Opis | dwa wystapienia tego samego motywu (SC nie mowi, ze to jeden dokument — BRAK DANYCH, `RD-K29`). **S8:** na biurku obok laptopa stos wydrukow; «Na wierzchu strona tytułowa publikacji. Nazwisko autora: prof. Marek Dąbrowski. W przypisach, drobnym drukiem: "V. Strand (dane własne, niepublikowane)."» (`SC L817`-`L819`); Vera «przesuwa wydruk. Chowa pod innymi papierami.» (`SC L821`). **P4:** na ekranie laptopa strona czasopisma naukowego; tytul «Selektywna kaskada odpornościowa przy sekwencji chromosomu Y -- nowy mechanizm i implikacje kliniczne.», autor «prof. Marek Dąbrowski, Uniwersytet Warszawski» (`SC L876`-`L879`); Vera czyta metodologie, wyniki, dyskusje (`SC L884`); przypis «na stronie czternastej» «Dane wstępne: V. Strand (materiały niepublikowane).» (`SC L888`-`L889`), czyta go trzy razy (`SC L891`), zamyka laptopa (`SC L893`). Waga: «jedna linijka drobnym drukiem to przyczyna wszystkiego co się dzieje. Widz musi to zobaczyć wyraźnie.» (`U05 L82`). |
| Kiedy sie pojawia | S8 (T MINUS 8 DNI) i P4 (OSLO. DWA LATA PO WYJEZDZIE Z WARSZAWY). Kolejnosc w SC: S8 przed P4. |
| Ciaglosc | S8: ten sam stos wydrukow w kadrach ogolnym i insercie; po geście Very strona tytulowa schowana pod innymi papierami (nie wraca na wierzch). P4: ta sama strona na ekranie od tytulu do przypisu; przypis na dole strony, drobnym drukiem; w momencie zamkniecia laptop jest zamkniety do konca bloku. Zgodnosc tekstu miedzy S8 a P4: **dwa rozne brzmienia przypisu w SC** (RR-13) — plik zapisuje oba i nie ujednolica. |
| Zagrozenia | (1) tekst na stronie nieczytelny lub zmyslony (GK-07) — przypis i tytul wylacznie z montazu; (2) model dodaje wlasne logo czasopisma, wykresy, abstrakt, numery stron, inny jezyk (SC: polski; materialy R4 maja wersje EN, `BP4 L34`, `BP4 L49`, `BS8 L34`); (3) tytul lub przypis inny niz w SC (brzmienie z S8 w P4 — tak robi `U05 L77`, RR-13); (4) realne czasopismo, wydawca lub uczelnia w kadrze (`DEC` ECHO-023, `RD-K15`); (5) wykresy z danych wygladajace jak „jej dane” (nowy fakt); (6) laptop z innej epoki niz blok (rok teraznosci otwarty, `RD-K12`); (7) wydruk S8 pokazuje inne nazwisko lub brak przypisu |
| Referencja do przygotowania | PROPOZYCJA: `REF_ARTYKUL_STRONA_TYTULOWA` i `REF_ARTYKUL_STRONA_14` (dwie plansze graficzne przygotowane poza Klingiem: uklad strony naukowej bez tekstu wlasciwego; tekst wstawiany w montazu dosłownie z SC po decyzji `RD-K29`); `REF_STOS_WYDRUKOW` (zdjecie stosu papierow na biurku, bez czytelnego tekstu); `REF_LAPTOP_VERY`. Fikcyjna nazwa czasopisma, jesli bedzie potrzebna: decyzja wlasciciela (nie dopisujemy). |
| Rozbieznosci | RR-13 |
| Inserty | IW-12a (wydruk S8), IW-13 (tytul P4), IW-14 (przypis P4) |

| Segment | Linie SC | Stan | Status |
|---|---|---|---|
| S8 | L817-L819 | stos wydrukow; na wierzchu strona tytulowa, nazwisko autora, przypis «V. Strand (dane własne, niepublikowane).» | [SC] |
| S8 | L821 | Vera przesuwa wydruk i chowa pod innymi papierami | [SC] |
| P4, otwarcie | L876-L879 | ekran: strona czasopisma, tytul i autor | [SC] |
| P4, czytanie | L881-L885 | Vera czyta tytul, potem metodologie, wyniki, dyskusje | [SC] |
| P4, przypis | L888-L891 | strona czternasta, przypis «Dane wstępne: V. Strand (materiały niepublikowane).»; Vera czyta go trzy razy | [SC] |
| P4, koniec | L893 | laptop zamkniety | [SC] |

### 2.8 RW-08 Grafiki wstawek TV

| Pole | Wartosc |
|---|---|
| Opis | cztery wstawki medialne (W-10, W-7, W-5, W-1), telewizor w S9 i ujecia konferencji WHO w S14. Format wg materialow rz.4: «Kadr telewizyjny: lekka kompresja, artefakty HD-broadcast, 16:9 z paskiem dolnym»; logo stacji «TVN, TVN24, CNN — lub fikcyjne odpowiedniki jeśli wymaga clearance»; «Pasek dolny (lower third): biały tekst na ciemnym tle, ciągły scroll» (`N08 L48`-`L50`); jakosc obrazu «gorsza o jeden stopień niż główna narracja» (`U03 L88`). Styl: T-10 — prezenterka spokojna, studio czyste; T-7 — kilka kanalow naraz (split screen lub szybki montaz), paski alarmowe; T-5 — epidemiolog, studio bez muzyki; T-1 — ta sama prezenterka, «ta sama bluzka drugi dzień», premier blady, studio brudne w tle (`N08 L53`-`L56`). Co jest tekstem na ekranie: tabela nizej. |
| Kiedy sie pojawia | W-10 (`SC L351`-`L366`), W-7 (`L588`-`L603`), W-5 (`L837`-`L858`), W-1 (`L1140`-`L1154`), S9 (`L930`-`L932`), S14 (`L1166`-`L1167`, `L1191`-`L1198`). |
| Ciaglosc | ta sama prezenterka i ten sam wyglad studia w W-10, W-7 i W-1 (`BW1 L12`: «ta sama co w poprzednich wstawkach»), z narastajacym zaniedbaniem; wyglad prezenterki: RR-16; jedno logo kanalu (fikcyjne albo realne — `RD-K15`); paski w tym samym kroju i kolorze w calym E01 (kroj: `A02`); w W-1 «Kilka kanałów wyłączyło się bez wyjaśnienia. Zostały trzy.» (`SC L1142`) — wskazowka produkcyjna [R4]: «ten fakt sugerować przez brak znaków innych stacji» (`BW1 L52`); wykonanie w Klingu (PROPOZYCJA REZYSERSKA): w kadrach studia i ekranow ani jednego logo ani paska innej stacji niz trzy pozostale, bez dopisywania liczby w kadrze; Wolska w W-1 bez zblizenia twarzy («Kamera ani razu nie trafia na jej twarz z bliska», `SC L1153`). |
| Zagrozenia | (1) model generuje logo realnych stacji lub WHO (prawa, `DEC` ECHO-023); (2) pasek z tekstem zmyslonym lub scrollujacym bez sensu (GK-07), inny jezyk niz SC (RR-14, RR-23a, RR-23c); (3) pasek wygenerowany w klipie i nalozony w montazu = podwojny tekst (RS-4); (4) prezenterka zmienia wyglad miedzy wstawkami (RR-16); (5) studio w W-1 nie wyglada na zaniedbane lub W-10 juz wyglada na zaniedbane; (6) W-7 jako split screen — wiele paneli w jednym klipie miesza teksty i logo; (7) Wolska w zblizeniu twarzy; (8) jingle i muzyka studia (`U04 L23`, `BW10 L14`) w klipie wbrew RS-4/GK-06 — czy muzyka diegetyczna (jingle TV) moze byc w klipie: decyzja `RD-P03` |
| Referencja do przygotowania | PROPOZYCJA: `REF_STUDIO_TV` (jedno studio w trzech stanach: czyste, bez muzyki, zaniedbane), `REF_PREZENTERKA` (arkusz postaci w `A03`), `REF_PASEK_TV` (szablon paska: bialy tekst na ciemnym tle, bez logo), fikcyjne `REF_LOGO_KANALU` po decyzji `RD-K15`; paski i nagłowki jako [GRAF] w montazu (`RD-P08`). |
| Rozbieznosci | RR-14, RR-15, RR-16, RR-23a, RR-23c, RR-24, RR-26 |
| Inserty | IW-22 (paski i ekrany TV, [PROP] jako kadr bez postaci) |

| Segment | Elementy graficzne | Tekst na ekranie (dosłownie z SC) | Linie SC | Status |
|---|---|---|---|---|
| W-10 | studio, prezenterka przy biurku, pasek dolny | «WHO -- POSIEDZENIE KRYZYSOWE.» (TE-03); kolejne tematy: gospodarka, wybory lokalne w Austrii | L355, L364-L366 | [SC]; jezyk paska: RR-14 |
| W-7 | «Kilka ekranów naraz», paski stacji, kolejki przed szpitalem i apteka, ekran telefonu | pasek TVN: «WIRUS Y (HYV-1): ŚMIERTELNOŚĆ U MĘŻCZYZN WYSOKA -- WHO POTWIERDZA»; pasek TVN24: «WIRUS Y -- ŚMIERTELNOŚĆ BLISKA 100% U HOSPITALIZOWANYCH MĘŻCZYZN»; pasek CNN (EN): «MALE DEATHS SURGE ACROSS EUROPE» (TE-07, TE-08, TE-09); `BW7` [R4] ma dodatkowo pasek «WHO — EMERGENCY SESSION.» (`BW7 L45`), ktorego SC w W-7 nie ma | L590-L598 | [SC]; RR-15, RR-23a, RR-24 |
| W-5 | studio, epidemiolog (zmeczona), cisza | brak paska w SC — BRAK DANYCH (szukano `SC L837`-`L858`; `BW5` tez nie ma paska studia) | L841-L851 | [SC] |
| W-1 | studio, prezenterka, premier z sala rzadowa, Wolska z tylu | brak paska w SC — BRAK DANYCH (szukano `SC L1140`-`L1154`; `BW1` tez nie ma paska; ten fakt wg `BW1 L52` sugeruje sie brakiem znakow innych stacji) | L1142-L1154 | [SC] |
| S9 | telewizor w salonie Marty | «WIRUS Y (HYV-1): WHO POTWIERDZA -- ŚMIERTELNOŚĆ 100% U MĘŻCZYZN.» (TE-20) | L930-L932 | [SC]; RR-23c (`BS9`: EN), RR-26 (czas) |
| S14 | podium WHO: kartka i szklanka wody; konferencja prasowa | wypowiedz rzecznika (dzwiek); tekst na ekranie: BRAK DANYCH | L1166-L1167, L1191-L1198 | [SC] |

### 2.9 RW-09 Zegarki i kalendarze

| Pole | Wartosc |
|---|---|
| Opis | **BRAK DANYCH: w E01 nie ma zegarka, zegara ani kalendarza jako rekwizytu.** Szukano: `SC L1`-`L1263`; osiem dokumentow `ZERO_E01_produkcja/` (w tym `N02`, `N08`, `U03`-`U06`; hash zbiorczy ZB-PROD); wszystkie pliki `.md` z `ZERO_produkcja_flow/` (rozpiska, beaty, prompty, instrukcje; hash zbiorczy ZB-FLOW); wszystkie pliki `.md` wgrane przez wlasciciela (hash zbiorczy ZB-UPL); frazy: zegar (zegarek), kalendarz, clock, calendar — 0 trafien (archiwa `.rar` i `.zip` nie byly czytane). Czas w E01 istnieje wylacznie jako dane w dialogu, w tekstach ekranowych i w napisach (tabela nizej). |
| Kiedy sie pojawia | nigdzie jako przedmiot; dane o czasie wg tabeli nizej. |
| Ciaglosc | obowiazuje RS-5: w kadrze nie ma zegarow, zegarkow, kalendarzy, dat ani godzin spoza tekstow z SC. Godzina 18:23 (W-7) i 09:47 (W-5) istnieje tylko w tresci wiadomosci. |
| Zagrozenia | (1) model dodaje zegar scienny, zegarek na rece lub zegar w rogu monitora (konsole PSE «w czasie rzeczywistym» kuszą o zegar); (2) pasek statusu telefonu z godzina inna niz w wiadomosci; (3) kalendarz lub data na biurku, scianie albo ekranie = nowy fakt (rok terazniejszosci jest otwarty, `RD-K12`); (4) tarcza pokazujaca godzine niezgodna z dialogiem («za osiem minut», `SC L105`; «O czwartej czternaście.», `SC L1119`); (5) kadr z zegarem po `SC L1119` ujawnia odpowiedz przed kwestia — A01 `KP-08` ma ostrzezenie |
| Referencja do przygotowania | nie dotyczy (brak rekwizytu). Do karty QA po klipie: punkt „brak zegarow, zegarkow, kalendarzy i dat w kadrze” (RS-5). Ewentualny zegar scienny w S13: PROPOZYCJA REZYSERSKA `KP-08` (`PK-A01` sek. 7.4), wymaga akceptacji (`RD-P21`). |
| Rozbieznosci | brak (nie ma rekwizytu); porzadek osi T i SMS-ow: RR-11 |

| Dana o czasie | Forma w E01 | Linie SC | Uwagi |
|---|---|---|---|
| «Normalna środa.» | dialog i didaskalia, S2 | L150, L152, L159, L173 | dzien tygodnia tylko w tekscie; nie przeliczamy osi T na dni tygodnia (nowy fakt) |
| «Od siódmej.» | dialog, S2 | L144 | tylko dialog; brak rekwizytu |
| «za osiem minut» | dialog, S1 | L105 | tylko dialog; brak rekwizytu |
| «o czternastej» | dialog, S4 | L304 | tylko dialog; brak rekwizytu |
| «Jutro o ósmej» | dialog, P2 | L486 | tylko dialog; brak rekwizytu |
| «od czterdziestu ośmiu godzin» | dialog, S6 | L569 | tylko dialog; brak rekwizytu |
| «O czwartej czternaście.» | dialog, S13 | L1119 | brak rekwizytu zegara |
| «godzina 18:23», «godzina 09:47», «wczoraj, wieczór» | tekst w wiadomosciach na ekranie telefonu | L600, L853, L985 | RW-05, RR-11 |
| T MINUS, napisy blokow | napisy w kadrze (S3, P1-P4) i naglowki scen | patrz RW-10 | napisy sa tekstem w kadrze, nie rekwizytem; szczegoly w karcie RW-10 |

### 2.10 RW-10 Napisy czasu

| Pole | Wartosc |
|---|---|
| Opis | napisy, ktore SC wprost nazywa napisem w kadrze: S3 «Napis: T MINUS 14 DNI» (`SC L289`) oraz napisy blokow przeszlosci P1-P4. Pozostale oznaczenia T w SC (np. «T MINUS 9 DNI», `SC L294`) stoja w naglowkach scen; czy maja byc widoczne w kadrze, SC nie mowi — BRAK DANYCH (`RD-P08`, `AN3R` L-10). Tytul «ZERO» (czolowka lub napis w Scenie 1) nie jest w SC (`P2 E014`-`E019`, `RD-P25`). |
| Kiedy sie pojawia | S3 koniec (po pustym boksie), poczatki P1, P2, P3, P4. |
| Ciaglosc | wszystkie napisy w jednym kroju, kolorze i polozeniu (`A02`); jezyk polski wg SC (RR-18a-c); P1 «dyskretny w rogu» (`SC L186`) — pozostale polozenie/rozmiar/czas: BRAK DANYCH; napisy nakladane w montazu (RS-4), nie w klipie. |
| Zagrozenia | (1) model dopisuje napisy w klipie (GK-06) — w jezyku angielskim jak w beatach (`BP1 L3`, `BS3 L56`); (2) napis P1 pojawia sie w srodku kadru zamiast «w rogu»; (3) „T MINUS ...” pojawia sie w kadrach, w ktorych SC go nie przewiduje; (4) bledne liczby lat (stare brzmienia z `U06`: RR-18a, RR-18b); (5) kolejnosc segmentow P1/S3 (RR-19) przesuwa miejsce napisu P1 |
| Referencja do przygotowania | PROPOZYCJA: `REF_NAPIS_TYPOGRAFIA` (szablon w jednym kroju: napis w rogu dla P1-P4; centralny napis dla T MINUS) przygotowany w montazu; tekst dosłownie z tabeli nizej. |
| Rozbieznosci | RR-18a, RR-18b, RR-18c, RR-19 |

| TE (A01) | Tekst (dosłownie z SC) | Segment | Miejsce w kadrze wg SC | Linia SC | Czas wg zrodel |
|---|---|---|---|---|---|
| TE-02 | «T MINUS 14 DNI» | S3, koniec | napis na ekranie | L289 | 2 s (4-6 s ujecia, `ARS L317`) [R4]; w SC BRAK DANYCH |
| TE-01 | «WARSZAWA. 40 LAT WCZEŚNIEJ.» [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] | P1, poczatek | «dyskretny w rogu» | L186 | BRAK DANYCH |
| TE-06 | «WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE.» | P2, poczatek | napis | L431 | BRAK DANYCH |
| TE-11 | «WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE.» | P3, poczatek | napis | L615 | BRAK DANYCH |
| TE-16 | «OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY.» | P4, poczatek | napis | L869 | BRAK DANYCH |
| — | «ZERO» (tytul) | S1, K01 (propozycja P2) | srodek kadru, w montazu | — | 6000-8000 ms (`P2 E014`-`E019`) [PROP] |

### 2.11 RW-11 Dlonie i bizuteria (stan zerowy, obraczki)

| Pole | Wartosc |
|---|---|
| Opis | SC nie opisuje zadnej bizuterii ani obraczek. Materialy rz.4: Karolina ma byc z «BARE HANDS — no rings (no wedding or engagement ring), no bracelets, no jewelry» (`UAF L25`-`L28`); Vera «bez makijażu, bez biżuterii» (`N02 L50`). Postacie malzenskie wg SC: Marta — «Żona Piotra Kowalskiego» (`SC L33`-`L34`); Aga — «Żona Pawła» (`SC L39`-`L40`); Paweł — «Mąż Agi» (`SC L42`-`L43`). Czy maja obraczki: BRAK DANYCH. |
| Kiedy sie pojawia | S1 (Michal «bierze jej rękę», `SC L87`; reka z telefonem), S5 (telefony w rekach Marty), S10 (dlonie Karoliny ze swetrem), S12 (Aga trzyma Pawla za reke, `SC L1054`; «ściska jego rękę. Mocniej niż trzeba.», `SC L1102`; insert dloni, `U05 L90`) — tabela stanow nizej i tabela 3. |
| Ciaglosc | stan zerowy w calym E01 dla Karoliny i Michala (bez obraczek, pierscionkow, bransoletek — jak w `UAF`), dopoki wlasciciel nie zdecyduje inaczej; dla Marty, Agi i Pawla — decyzja `Q6-05`; ten sam wybor w kadrach ogolnych i insertach dloni (S12). |
| Zagrozenia | (1) model dodaje obraczke Karolinie lub Michalowi (para mloda, trzymanie za reke — K04, K06); (2) obraczki pojawiaja sie i znikaja miedzy kadrem ogolnym a insertem dloni w S12; (3) zegarek lub bransoletka na nadgarstku (RS-5); (4) manicure, lakier, tatuaz (nowe fakty wygladu) |
| Referencja do przygotowania | PROPOZYCJA: zdjecia dloni w arkuszach postaci (`A03`): dlon lewa i prawa, wierzch i spod, bez bizuterii (Karolina, Michal) oraz — po decyzji `Q6-05` — z obraczka (Marta, Aga, Paweł); `REF_DLONIE_S12` (splecione dlonie, stan z obraczkami lub bez). |
| Rozbieznosci | brak (zrodla milcza) |

| Segment | Linie SC | Stan dloni i bizuterii | Status |
|---|---|---|---|
| S1 | L87, L119-L120 | Michal «Bierze jej rękę.» (L87); dlonie Karoliny i Michala bez obraczek, bransoletek i pierscionkow (stan zerowy wg `UAF L25`-`L28`); w osi `P2` zlaczenie dloni w K04 i K06 (sek. 4) | [SC] gest + [R4] stan zerowy |
| S5 | L383-L385, L415-L419 | dlonie Marty z telefonami (biurkowy, prywatny); czy ma obraczke: BRAK DANYCH (`Q6-05`) | [SC] + BRAK DANYCH |
| S10 | L998-L999 | dlonie Karoliny trzymaja sweter: «Nie zakłada. Tylko trzyma.»; bez obraczek i bizuterii (stan zerowy) | [SC] + [R4] |
| S12 | L1054, L1102 | Aga trzyma Pawla za reke, potem «ściska jego rękę. Mocniej niż trzeba.» (insert IW-15, 4 s); obraczki Agi i Pawla: BRAK DANYCH (`Q6-05`); ten sam stan w kadrze ogolnym i w insercie | [SC] + BRAK DANYCH |
| S2-S4, W-10, P1-P4, S6-S9, W-7, W-5, S11, S13, W-1, S14, S15 | — | rekwizyt nie jest zaplanowany; w kazdym kadrze z dlonia obowiazuje ta sama regula (brak zegarka i bransoletki, RS-5) | — |

### 2.12 RW-12 Rekwizyty drugoplanowe (tabela skrocona)

Pozycje bez wlasnej karty (na poziomie wymaganym przez ta pozycje; sceny nie sa rozpisywane). Status: wszystkie z SC, o ile nie zaznaczono inaczej. Regula RS-3: nie dokladamy nic ponad ta liste.

| ID | Rekwizyt | Segment | Linie SC | Uwagi ciaglosci i zagrozenia |
|---|---|---|---|---|
| 12.01 | tablet, kawa, plecak, raport od Tomka, kubek na biurku Marty | S2 | L134-L135, L154, L158 | stan biurka w insercie teczki (IW-02) musi pasowac do klipu z dialogiem; kubek obok teczki; ryzyko dodatkowych przedmiotow na biurku |
| 12.02 | kawy na wynos, rowery, psy na smyczach, tramwaj | S1 (tlo) | L68-L69 | tlo ulicy w K01; Michal i Karolina **nie maja kaw w rekach** w K02-K07 (kawa dopiero «po wykładzie», `SC L114`); ryzyko kubkow w dloniach glownych postaci |
| 12.03 | krzywa wzrostu z napisem «Adam» (odreczna, posrod wydrukow) | S3 | L272-L273 | TE-25; `BS3 L63`: napis «musi być czytelny» vs GK-07 → plansza lub [GRAF]; ten sam napis co na tablicy w P4? SC mowi osobno (L919) — nie utozsamiamy |
| 12.04 | kombinezon P3 z wizjerem, rekawice | S3 | L266 | kostium; arkusz w `A03`; wizjer ogranicza mimike (`N08 L19`) |
| 12.05 | wyniki w rece Agi, termos z zupa, rekawiczka | S4 | L298, L307, L336 | termos tylko w dialogu (nie w kadrze wg SC; `BS4 L38`: «There's soup in the thermos.»); wyniki i rekawiczka zgodne z `BS4 L29`, `BS4 L75`; ryzyko dodania termosu do kadru |
| 12.06 | sluchawki i radio (glos Marcina) | S5 | L373-L376 | Marcin tylko glos (`BS5 L91`); ryzyko twarzy w kadrze |
| 12.07 | plecak i mapa kampusu Very, notatnik; kawa Dabrowskiego | P1 | L190, L205, L253 | tylko blok przeszlosci; epoka: `RD-K12` |
| 12.08 | tablica z rownaniami w dwoch kolorach pisma; krzeslko dzieciece; wydruk „serii trzeciej” pod czerwonym segregatorem; lyzka | P2 | L438, L498, L503-L509, L525 | dwa kolory pisma = motyw (jej i jego; `BP2 L15`, `BP2 L153`); krzeslo dzieciece (`BP2 L16`); wydruk «under the red binder» (`BP2 L114`); lyzka (`BP2 L128`); jedna kuchnia w P2 i P3 (`A05`); tekst rownan jako faktura, bez czytelnego tekstu (GK-07); inserty: IW-29 (tablica), IW-30 (krzeselko); kadr otwierajacy P2: RR-27 |
| 12.09 | teczka Very, dwa pudelka i walizka, zupa w garnku, herbata | P3 | L619, L642, L667, L759-L760 | «teczka» Very (P3; `BP3 L30`: «Vera idzie z teczką») to inny rekwizyt niz zolta teczka Marty — rozne kolory/okladki (PROPOZYCJA), zeby nie mylic motywu; napis bloku P3 w `BP3 L4` jest po polsku, zgodny z SC |
| 12.10 | laptop Agi i ekrany wideokonferencji | S7 | L769, L793 | patrz RW-05f |
| 12.11 | talerz Karoliny i widelec | S9 | L969-L970 | talerz «nietknięty» od pol godziny; stan jedzenia w kolejnych klipach bez zmian |
| 12.12 | kubki, przewrocone krzeslo, karteczki z loginami przy klawiaturach, stanowiska Tomka i jeszcze jednego | S11, S14 | L1009, L1038; S14 L1171-L1173 | karteczki z loginami — kolor SC nie podaje; **nie zolte** (PROPOZYCJA), by nie mylic z karteczka Very (RW-04); S11 «dwa miejsca są puste» vs S14 «Osiemdziesiąt procent»: RR-22; kolor karteczek: `Q6-11` |
| 12.13 | monitor EKG, lozko z uniesionym wezglowiem, barierki, wenflon, kroplowka | S12 | L1052-L1103 | `N08 L67`-`L69` [R4]; Pawel «podłączony ale nie obwieszony sprzętem»; beep = metronom; insert monitora EKG: IW-28 (RW-05h); kadr otwierajacy S12: RR-28 |
| 12.14 | krzeslo przy scianie na korytarzu | S13 | L1110 | krzeslo ma wystapic w kadrze (tu Aga siedzi); stan: puste krzeslo po wyjsciu Agi — PROPOZYCJA |
| 12.15 | kartka rzecznika WHO i szklanka wody; mikrofony i kamery | S14 | L1166-L1167, L1191-L1198 | kartka bez czytelnego tekstu; szklanka podawana przez kogos spoza kadru |
| 12.16 | tablica z napisem «Adam» i marker | P4 | L918-L921 | TE-19; slowo pisane na oczach widza, potem kadr zostaje na slowie; czytelnosc: GK-07 → plansza |
| 12.17 | gazowiec: czerwona lampka na pulpicie, ekran nawigacji, kaski, luzna lina, flaga | S15 | L1235-L1256 | ekran: TE-24; kaski «potoczone obok głów» (`SC L1243`); filtry tresci wobec ciał: BRAK DANYCH (GK-13); S15 poza materialami produkcyjnymi (AN3 R-01) |

## 3. Tabela ciaglosci rekwizytow per scena (cały E01, kolejnosc SC)

Jeden wiersz na kazdy segment scenariusza. Wszystkie stany pochodza z kart sekcji 2 (tam linie i cytaty). „Granica” = co sie zmienia wzgledem poprzedniego segmentu. Segmenty bez rekwizytow z listy RW-01..RW-11 maja wpis „brak” i tylko rekwizyty drugoplanowe (RW-12). Kolejnosc P1 i S3 wg SC (`SC L177`-`L181` przed `SC L257`); materialy rz.4 maja odwrotna (RR-19).

| Segment | Linie SC | Rekwizyty w kadrze i stan | Granica (zmiana wzgledem poprzedniego) | Kontrola ciaglosci |
|---|---|---|---|---|
| S1 | L62-L123 | RW-02 sweter noszony przez Michala (jeden dinozaur); RW-05a telefon Karoliny: wibruje, odbierany, chowany; RW-11 dlonie bez bizuterii; RW-12.02 tlo (kawy, rowery, psy) | start odcinka; koniec: oboje stoja przy torach i czekaja na tramwaj (ECHO-099); sweter na Michale | tabela Sceny 1 (sek. 4); jeden dinozaur; brak kaw w rekach glownych postaci |
| S2 | L126-L173 | RW-01 teczka: biurko → szafa zamknieta; RW-06 stan 1 (zielona); RW-12.01 tablet, kawa, kubek, raport | pojawia sie teczka i szafa | ta sama szafa w S6 i S14; stan biurka w insercie = stan w klipie dialogowym |
| P1 | L181-L254 | RW-10 napis P1 «dyskretny w rogu»; RW-12.07 plecak, mapa kampusu, notatnik, kawa; brak RW-01..RW-09 | cieplejsza paleta przeszlosci | kolejnosc P1/S3: RR-19; epoka: `RD-K12` |
| S3 | L257-L289 | RW-03 fiolka: pelna → w pracy → pusta; RW-04 kamera: bez karteczki → z karteczka; RW-12.03 krzywa «Adam»; RW-10 «T MINUS 14 DNI» | zimna paleta; fiolka i karteczka zmieniaja stan | kamera widoczna przed gestem (`N08 L17`); fiolka w ostatnim kadrze naprawde pusta; RR-07 |
| S4 | L292-L348 | brak RW-01..RW-11; RW-12.05 wyniki, rekawiczka (termos tylko w dialogu) | powrot do terazniejszosci | bez zegarow (RS-5) |
| W-10 | L351-L366 | RW-08 studio czyste, pasek «WHO -- POSIEDZENIE KRYZYSOWE.» | zmiana formatu na kadr TV | jezyk paska: RR-14; prezenterka: RR-16 |
| S5 | L369-L419 | RW-06 stan 2 wg SC (spokojne; RR-12a); RW-05b telefon na biurku «Karolina»; RW-05c prywatny telefon z SMS; RW-11 dlonie Marty z telefonami (obraczka: `Q6-05`); RW-12.06 sluchawki | pojawia sie telefon Marty | prywatny inny niz biurkowy (`BS5 L94`); tresc SMS: RR-10 |
| P2 | L427-L528 | RW-12.08 tablica w dwoch kolorach pisma (insert IW-29), krzeslko dzieciece (insert IW-30), wydruk, lyzka; RW-10 napis P2 | przejscie do przeszlosci | napis wg SC (RR-18a); kadr otwierajacy: RR-27; ta sama tablica i to samo krzeslko w kadrach ogolnych |
| S6 | L531-L585 | RW-01 szafa zamknieta (teczka w srodku, niewidoczna); RW-05d telefon wewnetrzny nr 3; RW-06 stan 2 | telefon wewnetrzny; spojrzenie na szafe | ta sama szafa co S2; teczka w szafie (SC nie pokazuje wyjecia) |
| W-7 | L588-L603 | RW-08 paski TVN, TVN24, CNN; RW-05a ekran telefonu Karoliny z SMS 18:23 | telefon Karoliny wraca (po S1) | ten sam telefon co w S1; tresc odpowiedzi niewidoczna |
| P3 | L611-L762 | RW-12.09 teczka Very, pudelka, walizka, garnek, herbata; RW-10 napis P3 | przeszlosc | teczka Very ≠ zolta teczka Marty (inna okladka, PROPOZYCJA) |
| S7 | L765-L804 | RW-05f laptop Agi i ekrany wideokonferencji | szpital, wieczor | ekran bez tekstu w SC |
| S8 | L806-L834 | RW-05f laptop z portalem (TE-12); RW-07 stos wydrukow, przypis, ukryty pod papierami; RW-05e telefon Very: kontakt «Aga», ekranem do dolu | Oslo | przypis brzmienie S8 (RR-13); koniec: telefon ekranem do dolu |
| W-5 | L837-L858 | RW-08 studio z epidemiologiem, bez paska w SC; RW-05a ekran telefonu 09:47, polaczenie, poczta glosowa | telefon Karoliny | RR-11 |
| P4 | L865-L923 | RW-07 strona czasopisma na ekranie laptopa: tytul, autor, przypis str. 14; RW-05f laptop zamkniety na koncu; RW-12.16 tablica «Adam»; RW-10 napis P4 | przeszlosc w Oslo | przypis brzmienie P4 (RR-13); laptop zamkniety do konca bloku |
| S9 | L926-L972 | RW-08 telewizor z paskiem (TE-20); RW-05a telefon w rece Karoliny; RW-12.11 talerz | salon Marty | ten sam telefon; talerz nietkniety |
| S10 | L975-L1003 | RW-02 sweter: krzeslo → w rekach → w ramionach; RW-05a ekran z ostatnia wiadomoscia, galeria polaczen, automat; RW-11 dlonie Karoliny ze swetrem, bez obraczek i bizuterii | sweter bez Michala | krzeslo/fotel: RR-05; pokoj/mieszkanie: RR-05; wiadomosc: RR-11 |
| S11 | L1005-L1045 | RW-06 stan 3; RW-12.12 puste stanowiska, kubki, karteczki z loginami; sprawdzenie telefonu | sala PSE po przerwie | stan 3 wg SC (RR-12b); szafa w tle BRAK DANYCH |
| S12 | L1048-L1103 | RW-05h monitor EKG (insert otwierajacy IW-28); RW-11 splecione dlonie (insert IW-15); RW-12.13 | OIT, noc | obraczki: `Q6-05`; ten sam monitor w IW-28, w tle IW-15 i w PW-10, PW-11; kadr otwierajacy: RR-28; beep milknie na granicy z S13 |
| S13 | L1106-L1137 | RW-12.14 krzeslo przy scianie; brak RW-01..RW-11 | korytarz, swit | PROPOZYCJA: zegar po `SC L1119` (KP-08) wymaga decyzji |
| W-1 | L1140-L1154 | RW-08 studio zaniedbane (ta sama prezenterka), kartka premiera, kanaly wylaczone | kadr TV | RR-16; Wolska bez zblizenia twarzy |
| S14 | L1157-L1224 | RW-06 mapa swiata i mapa PSE stan 4; RW-02 sweter na fotelu (dwa kadry); RW-05a telefon, czarny ekran; RW-05g ESA, ekran Agi, telewizor Very; RW-08 podium WHO; RW-01 teczka: BRAK DANYCH (RR-01); RW-12.12 kubki i krzeslo; RW-12.15 | montaz wielu miejsc | dwa identyczne kadry swetra (jedna klatka referencyjna); stan 4 (RR-12c); mapa swiata (RR-12d) |
| S15 | L1226-L1260 | RW-05g ekran nawigacji «SWINOUJSCIE -- GAZOPORT»; RW-12.17 czerwona lampka, kaski, lina | Baltyk, T PLUS 8 | S15 poza materialami produkcyjnymi (AN3 R-01); filtry tresci: BRAK DANYCH |

## 4. Tabela ciaglosci Sceny 1 (szczegolowa, ms i klatki wg `P2`)

Podstawa: klipy K01-K08 i identyfikatory zdarzen `Exxx` z osi czasu `P2` (sek. 4.1 i 4.3, zamkniety wytwor). Klatki przy ZALOZENIU 24 fps (GK-09), numeracja od 0; „ostatnia klatka” = ostatnia klatka klipu (klatka koniec minus 1). Oś `P2` jest planem, nie gwarancja generatora (zastrzezenie nadrzedne). Zdarzenia oznaczone [PROP] pochodza z `P2`, a nie z SC. Rekwizyty glowne Sceny 1: sweter (RW-02), telefon Karoliny (RW-05a), dlonie (RW-11); tlo: murek, tramwaj, kawy, rowery, psy (RW-12.02).

### 4.1 Rekwizyty per klip

| Klip | Czas sceny (ms) | Klatki (pierwsza → ostatnia) | Rekwizyty i stan w pierwszej klatce | Zdarzenia rekwizytow w klipie | Rekwizyty i stan w ostatniej klatce |
|---|---|---|---|---|---|
| K01 | 0-9000 | 0 → 215 | widok z gory: zolty tramwaj na Nowym Swiecie, ludzie mali na chodniku (`P2 E002`); brak Michala i Karoliny | kawy na wynos, rowery, pies na smyczy, mieszany tlum (E008); mezczyzna pije kawe, kobieta czyta telefon (E011); dzwonek roweru 6250-6750 ms (E015); napis «ZERO» 6000-8000 ms w montazu (E014-E019) [PROP] | poziom ulicy, para przechodzi, mezczyzna z kawa, kobieta z telefonem w tle (E011) — to inny telefon niz RW-05a |
| K02 | 9000-15000 | 216 → 359 | Michal (LEWA) i Karolina (PRAWA) na niskim kamiennym murku; Michal w swetrze z jednym dinozaurem w okularach (E022); telefon Karoliny: BRAK DANYCH (`Q6-06`) | Karolina zerka na sweter z cichym usmiechem 12000-15000 ms (E027) | ta sama pozycja; sweter widoczny; ostatnia klatka = `first_frame` K04 (`P2` sek. 3) |
| K03 | 15000-18000 | 360 → 431 | skrajne zblizenie: zolta dzianina, jeden dinozaur w okularach, bokeh (E030) | Michal oddycha 16000-17000 ms, sweter unosi sie (E034); sweter nieruchomy 17000-18000 ms (E035) | ten sam kadr, nadruk w kadrze; insert 3 s (RR-06, `RD-P18`) |
| K04 | 18000-38000 | 432 → 911 | = ostatnia klatka K02 (stan rekwizytow bez zmian po insercie); Karolina patrzy na sweter | ~~Karolina wskazuje dinozaura palcem (E037)~~ [USUNIETE ECHO-089: nikt nie wskazuje dinozaura; siedza spokojnie i patrza na siebie]; Michal wzrusza ramionami (E043); ~~Michal stuka raz w dinozaura (E049)~~ [USUNIETE ECHO-089]; smiech obojga 34500-36500 ms (E052, E054); Michal lewa reka bierze jej prawa dlon 36500-38000 ms (E055) | dlonie zlaczone (Michal LEWA bierze dlon Karoliny PRAWEJ), oboje usmiechnieci; sweter na Michale; brak kaw i telefonu w rekach |
| K05 | 38000-57000 | 912 → 1367 | telefon Karoliny wibruje na murku obok niej, ekran swieci bez czytelnego tekstu (E058-E059); cieciem od K04 (bez `first_frame`) — dlonie z K04 musza byc w tej klatce rozdzielone (PROPOZYCJA, `Q6-06`) | wibracja 2 bzyczenia 38000-39500 ms (E061); Karolina podnosi telefon do ucha 42125-42750 ms (E071); telefon przy uchu 42750-53875 ms (L07-L10); rozlaczenie i opuszczenie 53875-54875 ms (E082, sygnal E084); Karolina chowa telefon, Michal wstaje i podaje reke 54875-56000 ms (E086); Karolina bierze jego reke i wstaje 56000-57000 ms (E086a) | oboje stoja twarza w twarz ok. 50 cm, dlonie juz puszczone (E086a); telefon schowany (gdzie: BRAK DANYCH, `Q6-06`); = `first_frame` K06 |
| K06 | 57000-65000 | 1368 → 1559 | = ostatnia klatka K05: twarza w twarz, dlonie puszczone, brak telefonu w rekach, sweter na Michale | brak rekwizytow poza swetrem; skinienia 62625-63375 ms (E099); kroki 62625-65000 ms (E101) | oboje ida w strone budynku (E102); rece wolne, bez kaw, bez telefonu |
| K07+K08 | 65000-75000 (jedno ujecie 10 s, ECHO-099) | 1560 → 1799 | oboje tylem do kamery, ida po bruku od strony ulicy przed murkiem; **na plecach swetra jeden dinozaur w okularach, taki jak z przodu** | Karolina odwraca sie raz przez lewe ramie i patrzy na sweter ze smiechem ok. 67000-67500 ms (E104); Michal rozklada rece (E108); ok. 70500 ms zatrzymuja sie przy torach, bo jedzie tramwaj; tramwaj przejezdza prosto po torach za nimi 71500-75000 ms (zastepuje E115-E117); sa widoczni do ostatniej klatki | oboje stoja przy torach, trzymajac sie za rece, i czekaja; gdy tyl tramwaju ich minie (ok. 74000 ms), od razu przechodza przez tory na druga strone ulicy, widoczni do konca (ECHO-101) |

### 4.2 Kontrole rekwizytow dla Sceny 1 (karta QA po klipie; PROPOZYCJA)

Rozszerza karte z `P2` sek. 7 poz. 8 o rekwizyty. Kazdy punkt TAK/NIE; jedno NIE = powtorka klipu (brak `seed`, GK-05).

| # | Kontrola | Klipy | Jak sprawdzic |
|---|---|---|---|
| Q1 | jeden dinozaur w okularach na piersi i jeden taki sam na plecach swetra Michala (ECHO-089); brak nadruku na rekawach | K02-K07 | klatka po klatce w miejscach E022, E037, E049, E104, E108 |
| Q2 | Karolina bez swetra, bez nadruku, bez obraczek i bizuterii | K02-K07 | zrzuty rak i ubioru w E055, E071, E086 |
| Q3 | telefon: jeden telefon Karoliny, ten sam we wszystkich klatkach; ekran bez czytelnego tekstu | K05 | zrzut z E058, E071, E082; porownanie z `REF_TELEFON_KAROLINY` |
| Q4 | telefon znika z kadru po E086 i nie wraca; murek w K08 pusty | K05-K08 | ostatnia klatka K05 i pierwsza klatka K08 |
| Q5 | brak kaw w rekach Michala i Karoliny | K02-K07 | zrzuty rak |
| Q6 | brak napisow, logo i tekstu w kadrze (w tym na swetrze i telefonie) | K01-K08 | przeglad klatek; napis «ZERO» tylko z montazu |
| Q7 | brak zegarow, zegarkow, dat w kadrze | K01-K08 | przeglad klatek (RS-5) |
| Q8 | stan rekwizytow na granicach: K02→K04, K04→K05 (cięcie), K05→K06 | granice klipow | porownanie ostatniej i pierwszej klatki |

## 5. Kadry bez postaci i przejscia

Sekcja wymagana przez ECHO-041 i scenariusz S-D7; dziedzina tego pliku = **inserty rekwizytow jako kadry bez postaci** oraz przejscia z udzialem rekwizytow. Katalog kadrow dla calego E01 i pary przejsc: `A09_katalog_ujec_uzupelniajacych_i_przejsc.md`; warstwa Sceny 1 z osia w ms: `B07_kadry_uzupelniajace_i_przejscia_s1.md`; inwentarz ogolny kadrow w `PK-A01` sek. 7 (odpowiedniki `KB-nn` podane w kolumnie „Status”).

**Zasady wykonania w Klingu dla insertow (PROPOZYCJA REZYSERSKA; odnosniki w GK):** (a) samodzielny insert = klip min. 3 s (GK-01); zrodla czesto podaja 1-2 s — docinanie w montazu (RS-8); (b) bez Elements postaci; rekwizyt o stalym wygladzie ma plansze referencyjna jako `first_frame` w obrazie do wideo (GK-02) albo jest Elementem obiektu w trybie Omni (GK-03); `last_frame` tylko 4.0 (GK-02); (c) ruch kamery podany w tabeli to zamiar do sprawdzenia w tescie zerowym (GK-12); (d) kazdy prompt konczy sie blokiem **„Avoid: people, hands, faces, any readable or newly generated text, captions, subtitles, logos, clocks, watches, calendars, jewelry, background music.”** (RS-3, RS-5; GK-06, GK-10). Z bloku usuwa sie wylacznie pozycje, ktora wiersz tabeli jawnie wlacza do kadru: „hands” (IW-09, IW-10, IW-12, IW-12a, IW-15), czesc ciala Michala lub Karoliny wymieniona w wierszu (klatka piersiowa w IW-01, kolano w IW-11) oraz „clocks” (tylko IW-25: wyjatek od RS-5, wymaga `Q6-08`). Inserty powierzchni z tekstem lub cyframi (IW-13, IW-14, IW-22, IW-26, IW-27, IW-28, IW-29) maja prompt opisujacy sama powierzchnie bez liter i cyfr (puste szare paski lub puste pola w miejscu druku, rownania jako sama faktura); tekst powstaje w montazu (RS-4, GK-07) albo pochodzi z dostarczonej klatki `first_frame` (IW-26, IW-27) i nie jest dopisywany ani zmieniany przez model; w tych wierszach „text” z bloku Avoid oznacza tekst nowy lub zmieniony. (e) teksty na ekranach i nazwy czesci scenografii — w montazu (RS-4, GK-07); (f) dzwiek insertu opisuje sie w prompcie, moment dzwieku nie jest gwarantowany (GK-14).

### 5.1 Inserty rekwizytow jako kadry bez postaci

Czas „wg zrodel” podaje wszystkie wartosci, ktore zrodla maja (sprzecznosci: sek. 6). Kolumna „Miejsce” wskazuje scene i linie SC (ujecie rozpiski `ARS` lub zdarzenie `P2` tam, gdzie istnieje). Status: [SC] kadr z scenariusza; [R4] z materialow produkcyjnych; [PROP] PROPOZYCJA REZYSERSKA.

| ID | Rekwizyt | Rodzaj ujecia i ruch kamery | Opis do promptu (EN, PROPOZYCJA) | Rola | Czas wg zrodel | Miejsce | Wymagania ciaglosci | Wykonanie w Klingu | Dzwiek i status |
|---|---|---|---|---|---|---|---|---|---|
| IW-01 | RW-02 sweter | makro, skrajne zblizenie, kamera statyczna (`P2 E031`) | "Extreme close-up of a bright light-yellow knitted sweater with exactly one printed cartoon dinosaur wearing glasses, soft golden bokeh, shallow depth of field, static camera" | symbol (Michal) | 2 s (`U05 L24`); 3 s (`ARS L38`-`L45`; `P2` K03, 15000-18000 ms, kl. 360-432) | S1 miedzy K02 i K04, po «Karolina zerka na sweter» (E027) | nadruk i odcien jak K02, K04; klatka piersiowa Michala unosi sie 16000-17000 ms (E034) — insert z cialem, nie w pelni „bez postaci” | `P2` K03: tryb Omni z Elementem Michala; wariant bez Elements postaci: obraz do wideo, `first_frame` = `REF_SWETER_DINOZAUR`, 3 s (GK-01, GK-02) | ambient ulicy -18 dB (E032); [SC]+[R4]; `KB-02` |
| IW-02 | RW-01 teczka | zblizenie z gory, kamera statyczna (`ARS L148`: «Zbliżenie (insert), kamera statyczna») | "Close-up from above of a hard-cover yellow folder lying flat on a desk, half covered by papers, a coffee cup beside it, static camera" | symbol (zycie prywatne Marty) | 1-2 s (`U03 L24`); 2 s (`U05 L12`); 2-3 s (`BS2 L55`); 3 s + 2 s schowanie (`ARS L150`-`L151`) | S2 po dialogu Marta-Tomek (`SC L150`-`L152`), przed «Marta odkłada teczkę do szafy» (`SC L158`) | stan biurka jak w klipie dialogowym; teczka nadal polowicznie zakryta; ta sama szafa wejdzie w kolejnym kadrze | obraz do wideo, `first_frame` = `REF_TECZKA` (a); 3 s, docieciecie do 2 s (RS-8) | hum PSE (`U04 L19`); [SC]+[R4]; `KB-05` |
| IW-03 | RW-01 szafa | zblizenie na drzwi zamknietej szafy, kamera statyczna; «raz» (`U05 L13`), potem wraca do twarzy Marty (`U03 L82`) | "Static shot of a closed grey metal office cabinet door in the corner of a control room, nobody in frame" | symbol, napiecie (teczka jako sekret) | BRAK DANYCH (`U05 L13` bez czasu); ujecie z twarza 4 s (`ARS L631`-`L634`); cisza 3 s przed szafa (`U04 L62`) | S6 po «patrzy na szafę» (`SC L582`-`L583`), przed «Potem wraca do pracy» (`SC L585`) | ta sama szafa co S2 (kolor, miejsce w sali); zamknieta | `first_frame` = `REF_SZAFA` (plansza lokacji `A05`); 3 s | cisza + niski hum (`U04 L62`); [SC] spojrzenie + [R4] insert |
| IW-04 | RW-01 szafa | zblizenie lub szafa w tle za Marta, kamera statyczna | jak IW-03, "... in the background of a nearly empty control room" | czas, symbol | BRAK DANYCH | S14 w bloku Marty (`SC L1200`-`L1205`); w SC nie ma | szafa zamknieta jak w S6; zalezy od `RD-K19` | `first_frame` = `REF_SZAFA`; 3 s | cisza; **[PROP]** (`U05 L14` [R4]); +ok. 3 s w S14 (`RD-P06`) |
| IW-05 | RW-03 fiolka | makro / zblizenie na blat boksu, kamera statyczna lub bardzo powolny najazd (`ARS L274`-`L275`; `BS3 L33`) | "Close-up of a small vial of clear colourless liquid standing on the work surface of a laminar-flow cabinet, cold fluorescent light, static camera" | symbol, czas | 3 s (`U05 L36`); 5 s (`ARS L275`); ~7 s (`BS3 L33`) | S3 po «Przed nią na blacie: fiolka» (`SC L266`) i «Vera patrzy na nią długo» (`SC L268`) | fiolka pelna, ten sam kadr szkla co `REF_FIOLKA_PELNA`; bez etykiety | `first_frame` = `REF_FIOLKA_PELNA`; 3-5 s | wentylacja BSL-4, bez muzyki (`U05 L36`, `U04 L20`); [SC]+[R4] |
| IW-06 | RW-04 kamera z karteczka | zblizenie na obiektyw lub wariant szeroki z dystansu, statyczne (`U05 L47`; `U03 L36`) | "Close-up of a ceiling-corner security camera whose lens is covered by a small yellow sticky note, a small red light beside it, static camera" | symbol (plan Very, kamera slepa) | BRAK DANYCH (`U05 L47`); gest 4 s (`ARS L294`-`L298`: 3-7 s) | S3 po «Dokładnie. Bez pośpiechu.» (`SC L277`) | ta sama kamera i karteczka co w planie ogolnym; Vera poza kadrem (bez reki: PROPOZYCJA) | `first_frame` = `REF_KAMERA_BSL4` (z karteczka); 3 s | szelest karteczki, wentylacja (`U04 L60`); [SC]+[R4]; `KB-06` |
| IW-07 | RW-03 fiolka pusta | kadr pusty po wyjsciu postaci; srednio-szeroki na boks, kamera statyczna (`U03 L38`) | "Static medium shot of an empty laminar-flow cabinet in a BSL-4 laboratory, a small empty vial standing on the work surface, nobody in frame, cold fluorescent light" | oddech, czas, symbol (nieodwracalnosc) | «kilka sekund dłużej niż potrzeba» (`U03 L38`); 4 s + napis 2 s (`ARS L313`-`L318`); ~7 s (`BS3 L53`) | S3 koniec: «Kamera zostaje przy pustym boksie. Fiolka jest pusta.» (`SC L286`-`L287`), przed napisem (`SC L289`) | fiolka stoi pusta (RR-07); ta sama plansza boksu | `first_frame` = `REF_BOKS_PUSTY`; 4 s | wentylacja; [SC]; `KB-07` |
| IW-08 | RW-05a telefon | zblizenie na telefon na murku, kamera statyczna; w `P2` 1500 ms w K05 (E057-E061) razem z Karolina | "Close-up of a smartphone lying face up on a low grey stone wall, the screen glowing and vibrating, blurred street behind, no readable text on the screen" | czas, impuls (koniec normalnosci) | 1500 ms w `P2` (38000-39500 ms, kl. 912-948); ekran 0-2 s (`ARS L67`) | S1 poczatek K05: «Telefon Karoliny wibruje.» (`SC L90`) | ten sam telefon co RW-05a; ekran bez czytelnego tekstu (RR-09) | w `P2` wewnatrz klipu K05; samodzielny: `first_frame` = `REF_TELEFON_KAROLINY` na murku, 3 s | 2 bzyczenia -12 dB (E061); [SC] + **[PROP]** jako osobny kadr (`P2` sek. 7 poz. 15) |
| IW-09 | RW-05a ekran W-7 | zblizenie ekranu z baniekami wiadomosci; dlon piszaca (tylko dlon) | "Close-up of a smartphone screen with a chat conversation, message bubbles without readable text, a thumb typing a reply" | czas (eskalacja bez dialogu) | 8 s (`ARS L675`-`L678`) | W-7 po paskach TV (`SC L600`-`L603`) | ten sam telefon; tekst TE-10 wstawiany w montazu; tresci odpowiedzi nie widac (`SC L603`) | tlo i dlon: T2V lub obraz do wideo; tekst [GRAF]; 3-8 s | sygnal wiadomosci; [SC]+[R4] |
| IW-10 | RW-05a ekran W-5 | zblizenie ekranu, potem lista polaczen i wybieranie | "Close-up of a smartphone screen, a call being dialled, a thumb pressing the call button, no readable text" | czas, cisza milczacego Michala | 18 s: 0-6 s wiadomosc, 6-9 s wybiera, 9-14 s sygnal, 14-18 s odklada (`ARS L953`-`L958`) | W-5 (`SC L852`-`L857`) | ten sam telefon; godzina 09:47 tylko jako tekst (RR-11) | dlugi kadr dzielony na 2-3 klipy po 3-8 s lub montaz | sygnal, sygnal, poczta glosowa (dzwiek); [SC]+[R4] |
| IW-11 | RW-05a ekran S10 | zblizenie ekranu na kolanie i galeria polaczen; kamera statyczna | "Close-up of a smartphone lying screen-up on a knee, a call log screen, no readable text, soft daylight from a window" | czas, pustka czatu («Po wczoraj: nic.») | ~7 s (`BS10 L32`-`L34`); 5 s ostatnia wiadomosc + 3 s galeria + 5 s automat (`ARS L1116`-`L1128`) | S10 (`SC L982`-`L991`) | ten sam telefon i dlon; ekran ku gorze; tekst TE-21 w montazu (RR-11) | `first_frame` = plansza ekranu; 3-5 s | automat «Numer jest chwilowo niedostępny.» (TE-22); [SC]+[R4] |
| IW-12 | RW-05e telefon Very | zblizenie na telefon w dloni, kciuk nad ekranem | "Close-up of a smartphone in a hand, the screen showing a contact entry with a small round blank profile-picture area, a thumb hovering over the screen" | symbol (relacja), napiecie | 9 s: 0-3 s kontakt, 3-7 s zdjecie i kciuk, 7-9 s odklada ekranem do dolu (`ARS L906`-`L911`); ~7 s (`BS8 L40`-`L42`) | S8 po wydruku (`SC L822`-`L830`) | ekranem do dolu na koncu (`SC L830`); zdjecie profilowe zgodne z arkuszem Agi; ECHO-020 (RR-21) | tlo T2V; kontakt i zdjecie [GRAF]; 3-9 s | cisza mieszkania (`U04 L30`); [SC]+[R4] |
| IW-12a | RW-07 wydruk | zblizenie na stos wydrukow; dlon przesuwa strone i chowa (tylko dlon) | "Close-up of a stack of printed pages on a desk next to a laptop, a title page on top with blank grey bars in place of the title and fine print, a hand slides the page under other papers" | symbol (kradziez badan) | 8 s: 0-4 s wydruk, 4-8 s przesuwa (`ARS L896`-`L900`); ~7 s (`BS8 L33`-`L35`) | S8 (`SC L817`-`L821`) | ten sam stos; strona tytulowa znika pod papierami; przypis TE-13 w montazu (RR-13) | `first_frame` = `REF_STOS_WYDRUKOW`; 3-8 s | cisza (`U04 L30`); [SC]+[R4]; `KB-10` |
| IW-13 | RW-07 tytul | zblizenie ekranu laptopa, kamera statyczna | "Close-up of a laptop screen showing a scientific journal article page layout, a wide blank bar in place of the title and a narrower blank bar for the author line, columns of grey bars, no letters, nobody in frame" | symbol (przyczyna) | 4 s (`ARS L982`: 4-8 s ujecia); ~7 s (`BP4 L32`-`L35`) | P4 po «Otwiera.» (`SC L874`-`L879`) | ta sama strona co w IW-14; tytul TE-17 w montazu | `first_frame` = `REF_ARTYKUL_STRONA_TYTULOWA`; 3-4 s | cisza lub klawiatura (`U04 L32`); [SC]+[R4]; `KB-13` |
| IW-14 | RW-07 przypis | ekstremalne zblizenie, powolny najazd na dol strony (GK-12) | "Extreme close-up of the bottom of a journal page layout, a short block of tiny grey bars standing in for fine print, no letters, the camera slowly pushes in, nobody in frame" | symbol (przyczyna wszystkiego) | 5 s (`ARS L998`-`L1001`); «Kamera zatrzymuje się na tym przypisie» (`U05 L80`) | P4 (`SC L888`-`L891`) | ten sam uklad strony co IW-13; przypis wg decyzji `RD-K29`; TE-18 w montazu | `first_frame` = `REF_ARTYKUL_STRONA_14`; 5 s | cisza (`U04 L32`); [SC]+[R4]; `KB-13` |
| IW-15 | RW-11 dlonie | zblizenie na splecione dlonie na kocu, bez twarzy (`U05 L90`) | "Insert of two clasped hands on a hospital blanket, no faces in frame, dim night light, the glow of a heart monitor in the background" | symbol (jedyna czulosc w odcinku, `U05 L92`) | 4 s (`U05 L90`); «raz, na kilka sekund» (`U03 L100`) | S12 po «Zostań.» i «Aga ściska jego rękę. Mocniej niż trzeba.» (`SC L1097`-`L1102`) | obraczki wg `Q6-05`; ta sama koc/rekaw; dlonie z arkusza postaci | referencja dloni z `A03`; Element dloni — BRAK DANYCH (GK-03); 4 s | beep EKG jako metronom (`U04 L66`); [SC]+[R4]; `KB-20` |
| IW-16 | RW-02 sweter S10 | kadr ogolny z detalem, kamera statyczna (`ARS L1136`); close-up nadruku (`BS10 L65`-`L68`) | "Static wide shot of a bright yellow knitted sweater with one cartoon dinosaur wearing glasses lying on a chair in the corner of a quiet room, afternoon window light" | symbol, oddech | 3 s (`U05 L25`); 4 s (`ARS L1136`); ~7 s (`BS10 L48`, `L68`) | S10 po «zostawiony sweter» (`SC L993`-`L994`), przed «patrzy na niego przez długi czas» (`SC L996`) | krzeslo/fotel i pokoj/mieszkanie: RR-05; ten sam nadruk co RW-02 | `first_frame` = `REF_SWETER_KRZESLO`; 3-4 s | dzwieki zza okna (`U04 L64`); [SC]+[R4]; `KB-17` |
| IW-17 | RW-02 sweter S14 | kadr statyczny, dwa razy identyczny (`ARS L1461`-`L1462`) | "Static shot of a bright yellow knitted sweater with a cartoon dinosaur lying on an armchair in a dim room" | symbol (Michal wiadomo) | 6 s i 4 s (`ARS L1416`, `L1464`); `U05 L26` | S14: `SC L1180`-`L1181` i `SC L1208`-`L1209` | ten sam kadr w obu miejscach; sweter lezy (nie zlozony); w SC kadr zawiera Karoline pod oknem — wariant samego swetra [PROP] | ten sam `first_frame` = `REF_SWETER_FOTEL` w obu klipach; 3-6 s | cisza (`U04 L39`); [SC]+[R4]; `KB-23` |
| IW-18 | RW-06 mapa, stan 1 | szeroki kadr telebimu, kamera statyczna lub wolna panorama (`ARS L127`) | "Wide shot of a huge control-room video wall showing a map of a national power grid, every point green, calm, no readable text" | miejsce, czas | BRAK DANYCH w `U05 L67`; sala + telebim 0-4 s (`ARS L127`) | S2 otwarcie (`SC L131`-`L132`) i ostatni kadr sceny (`U03 L26`) | stan 1 w obu kadrach; ta sama mapa bazowa | mapa [GRAF] (plansza `REF_MAPA_PSE_STAN1`) + tlo T2V; 3-4 s | hum, klawisze (`U04 L19`); [SC]+[R4]; `KB-04` |
| IW-19 | RW-06 mapa, stan 2 | zblizenie na mape, krotko | "Close-up of a power-grid wall map with a few orange points among green ones, no readable text" | czas | «tylko przez sekundę» (`U03 L64`) | S5 poczatek (`U03 L64`) — w SC nie ma (RR-12a) | stan 2 wg `RD-K28` | `REF_MAPA_PSE_STAN2`; 3 s (docieciecie) | hum PSE; [R4] — decyzja `RD-K28` |
| IW-20 | RW-06 mapa, stan 3 | zblizenie na mape za Marta lub sam telebim | "Wide shot of a control-room wall map with more orange points than before, no readable text" | czas (eskalacja) | 5 s (`ARS L1200`-`L1203`) | S11 (`SC L1042`) | stan 3 wg SC (RR-12b); bez czerwonych, dopoki `RD-K28` nie powie inaczej | `REF_MAPA_PSE_STAN3`; 3-5 s | glosniejszy hum bez glosow (`U04 L74`); [SC]+[R4] |
| IW-21 | RW-06 mapa swiata i PSE stan 4 | mapa swiata: kamera przesuwa sie po mapie, ok. 5 s (`N08 L105`); mapa PSE stan 4 | "World map with orange regions spreading from the edges toward the centre and a few red points appearing, the camera drifts slowly across it" | czas (rozmiar katastrofy) | ok. 5 s (`N08 L105`; `ARS L1368`-`L1371`: 0-5 s); ~7 s (`BZD L29`) | S14 otwarcie (`SC L1162`-`L1163`); stan 4 PSE (`SC L1201`-`L1203`) | czerwone punkty wg decyzji (RR-12c, RR-12d); mapa swiata ≠ mapa PSE | [GRAF] albo T2V — decyzja produktowa (`KB-21`); ruch kamery GK-12; 5 s | syreny przy czerwonych punktach (`SC L1163`); muzyka S14 w montazu (`U04 L39`); [SC]+[R4]; `KB-21` |
| IW-22 | RW-08 telewizor i paski | kadr telewizora w pustym salonie, statyczny | "A television set in a dim living room showing a news programme, a blank dark band along the bottom edge of the screen without any lettering, nobody in frame" | czas, swiat przez ekran | 5 s (`ARS L1062`-`L1067`: «UJĘCIE 1», pasek TV, 0-5 s, «Czas ujęcia: 5s»); ~7 s (`BS9 L25`-`L28`); sprzecznosc: RR-26 | S9 otwarcie (`SC L930`-`L932`) | pasek TE-20 w montazu; ten sam telewizor w S9 i w kadrach z Marta | T2V; pasek [GRAF]; 3 s | telewizor diegetyczny (`U04 L33`); [SC]+[PROP] jako osobny kadr; `KB-16` |
| IW-23 | RW-05g ekran ESA | zblizenie migajacego ekranu, bez kobiety | "Close-up of a flashing control-room screen with a status message, no readable text, a dark room, nobody in frame" | miejsce, groza | BRAK DANYCH (`BZD L76` ~7 s z postacia) | S14 (`SC L1187`-`L1189`) | tekst TE-23 w montazu | T2V; 3 s | cisza; **[PROP]** (kadr samego ekranu) |
| IW-24 | RW-05g nawigacja statku | detal mostka, kamera statyczna | "Close-up of a ship's bridge console, a red lamp blinking, a navigation screen with a course line, nobody present" | symbol (maszyna plynie dalej) | BRAK DANYCH (`SC L1247` «UJĘCIE 3 -- detal mostka», bez czasu) | S15 (`SC L1247`-`L1251`) | czerwona lampka miga w pustke; tekst TE-24 w montazu | T2V; 3 s; filtry tresci BRAK DANYCH (GK-13) | metal, lampka; [SC]; `KB-25` |
| IW-25 | RW-09 zegar | zblizenie na zwykly zegar scienny korytarza o switcie, statyczne | "Close-up of a plain wall clock in a hospital corridor at dawn, nobody in frame" | czas | ok. 2 s (`KP-08`, `PK-A01` sek. 7.4) | S13 po «O czwartej czternaście.» (`SC L1119`), nie przed | tarcza zgodna z `SC L1119`; wyjatek od RS-5 | T2V; godzina [GRAF]; 3 s; blok Avoid bez pozycji „clocks” (wyjatek, pkt d) | cisza; **[PROP]**; wymaga `RD-P21` i `Q6-08` |
| IW-26 | RW-12.16 tablica «Adam» | zblizenie na tablice z jednym slowem; kamera zostaje (`SC L921`) | "Static close-up of a whiteboard carrying the single word from the first frame, keep every mark exactly as in the first frame, add no new letters, the camera stays on it, nobody in frame" | symbol | ~7 s (`BP4 L97`-`L100`) | P4 koniec (`SC L918`-`L921`) | slowo TE-19; ta sama tablica co przy pisaniu | plansza z napisem + `first_frame`; czytelnosc BRAK DANYCH (GK-07); 3-7 s | cisza, klawiatura (`U04 L32`); [SC]+[R4]; `KB-15` |
| IW-27 | RW-12.03 krzywa «Adam» | zblizenie na sciane, kamera statyczna | "Static close-up of a wall with a hand-drawn growth curve among printed lab charts, keep every mark and the single handwritten word exactly as in the first frame, add no new letters" | symbol („Adam”) | 3 s (`ARS L282`-`L285`); ~7 s (`BS3 L38`-`L39`) | S3 (`SC L272`-`L273`) | napis «musi być czytelny» (`BS3 L63`) vs GK-07 → plansza lub [GRAF] | `first_frame` = plansza sciany z napisem (przygotowana poza Klingiem, [GRAF]); 3 s | wentylacja; [SC]+[R4] |
| IW-28 | RW-05h monitor EKG (kadr otwierajacy S12) | zblizenie na sinusoide, kamera statyczna; wariant: powolny odjazd (`U03 L96`: «Dopiero po chwili kamera cofa się»; w insercie bez postaci odjazd konczy sie przed odslonieciem lozka; skutecznosc ruchu: GK-12) | "Close-up of a bedside heart monitor in a dim hospital room at night, a steady sine-wave trace, blank numeric fields without digits, no readable text, static camera, nobody in frame" | czas, puls | BRAK DANYCH dla samego zblizenia (`U03 L96` bez czasu; `U05` nie ma insertu EKG — szukano: EKG, monitor); 4 s: plan szeroki OIT z monitorem, nie sam monitor (`ARS L1227`); ~7 s: plan sredni z monitorem (`BS12 L26`-`L28`); PROPOZYCJA: 3 s (GK-01) | S12 otwarcie, przed «Paweł na łóżku. Monitor.» (`SC L1052`); po przejsciu PW-11; kolejnosc wzgledem planu szerokiego: RR-28 | ten sam monitor i ta sama regularna sinusoida co w tle IW-15 i w PW-10, PW-11; w kadrze tylko EKG, saturacja i cisnienie jako pola bez cyfr, wszystko w normie (`N08 L68`); zatrzymania linii nie pokazujemy (`U06 L148`; `N08 L75`); zero postaci | `first_frame` = plansza `REF_MONITOR_EKG` (nowa, sek. 9 poz. 1); linia EKG [GRAF], jesli wygenerowana nieczytelnie (`KB-19`); 3 s | beep jako metronom (`U04 L66`); **[PROP]** (SC: tylko «Monitor.»; `U03 L96` [R4]; `KB-19`); RR-28 |
| IW-29 | RW-12.08 tablica z rownaniami w dwoch kolorach pisma | zblizenie na tablice, kamera statyczna (`U03 L72`: «INSERT na tablicę»); najazd lub przesuw tylko jako zamiar do testu (GK-12) | "Close-up of a blackboard covered with equations in two different colours of handwriting, the marks as texture only with no readable symbols, soft late-evening office light, static camera, nobody in frame" | symbol (wspolpraca Very i Marka) | BRAK DANYCH dla samego insertu (`U03 L72` bez czasu); 4 s: ujecie tablicy z Vera i Markiem, nie sama tablica (`ARS L494`); ~7 s: plan szeroki z postaciami (`BP2 L34`); PROPOZYCJA: 3 s (GK-01) | P2 otwarcie po napisie (`SC L431`), przed pierwszym kadrem z Vera i Markiem (`U03 L72`); tablica w SC: «Na tablicy: wspólny schemat. Dwa kolory pisma -- jej i jego.» (`SC L438`); kolejnosc: RR-27 | ta sama tablica w insercie, w kadrze ogolnym i w ujeciu «patrzy na tablicę» (`BP2 L97`-`L98`; `ARS L534`); dwa kolory pisma (jej i jego, `SC L438`) — jakie kolory: BRAK DANYCH; jeden wspolny schemat, rownania jako faktura bez czytelnego tekstu (GK-07; `A01` GM-15); bez postaci i bez reki piszacej | `first_frame` = plansza `REF_TABLICA_P2` (nowa, sek. 9 poz. 1) albo T2V; 3 s; tekst rownan nie jest kanonem | delikatny temat przeszlosci lub cisza (`U04 L25`); [SC] tresc kadru + [R4] insert przed postaciami; kadr jako osobny insert = **[PROP]**; `KB-11`; RR-27 |
| IW-30 | RW-12.08 krzeselko dzieciece | plan sredni lub szeroki kuchni z krzeselkiem przy scianie, kamera statyczna (`ARS L541`-`L543`; `BP2 L105`); wariant: zblizenie na samo krzeselko (`KB-12`) | "Static shot of a small kitchen, a child's chair standing by the wall, empty, warm evening light, no person in frame, the faint sound of a child playing in another room" | symbol (rodzina), codziennosc | 4 s: kuchnia z Vera i Markiem, krzeselko w kadrze (`ARS L543`); ~7 s (`BP2 L105`); samodzielny detal krzeselka: BRAK DANYCH (zrodla go nie podaja); PROPOZYCJA: 3 s (GK-01) | P2, czesc 2, po cieciu z laboratorium: «Przy ścianie -- krzesełko dziecięce. Puste» (`SC L497`-`L499`) | to samo krzeselko, puste, przy tej samej scianie i w tej samej kuchni co w P3 (`A05`); rodzaj krzeselka (do karmienia czy male krzeslo): BRAK DANYCH (`BP2 L16`: «Krzesełko dziecięce przy ścianie»); dziecka nie ma w kadrze, tylko dzwiek zabawy | `first_frame` = plansza kuchni (`A05`) z krzeselkiem; 3 s (wariant detalu: `first_frame` = `REF_KRZESELKO_P2`, nowa, sek. 9 poz. 1) | odglosy zabawy za kadrem (`SC L498`-`L499`; `KB-12`); [SC] kadr kuchni + [R4] czas; wariant zblizenia na samo krzeselko = **[PROP]**; `KB-12` |

### 5.2 Inserty spoza scenariusza (PROPOZYCJA REZYSERSKA — wymagaja akceptacji, `RD-P21`..`RD-P23`)

Nie zmieniaja zadnej kwestii SC ani jej czasu i nie wprowadzaja nowych faktow (nazw, dat, zdarzen). Kolumna „Czas” = dodatkowy czas na ekranie ponad opis SC.

| ID | Co dodaje | Czas | Uzasadnienie | Ryzyko |
|---|---|---|---|---|
| IW-04 | szafa zamknieta w S14 | ok. 3 s | spelnia zasiew z S2 i S6 bez otwierania teczki (`RD-K19` wariant C) | zmienia rytm Zero Day (`RD-P06`) |
| IW-08 | samodzielny kadr telefonu wibrujacego na murku | 3 s | punkt zwrotny Sceny 1 | nowy klip w osi `P2` (K05 ma to w srodku) |
| IW-19 | mapa stan 2 w S5 | 3 s | spojnosc z „czterema stanami” `U05` | sprzeczne z SC (RR-12a) |
| IW-22 | telewizor w S9 jako osobny kadr | 3 s | wejscie w scene przez ekran | duplikuje pasek (RS-4) |
| IW-23 | ekran ESA bez postaci | 3 s | zimny detal Ares IV | dubluje ujecie z kobieta (SC L1187-L1189) |
| IW-25 | zegar po «O czwartej czternaście.» | ok. 2 s | oddech po kwestii | ujawnia odpowiedz, lamie RS-5 |
| IW-28 | zblizenie na monitor EKG jako kadr otwierajacy S12 | 3 s (PROPOZYCJA; zrodla nie podaja czasu zblizenia) | `U03 L96` i `KB-19`; SC ma tylko «Monitor.» (`SC L1052`) | kolejnosc wzgledem planu szerokiego (RR-28); odjazd kamery bez postaci (GK-12) |
| IW-29 | zblizenie na tablice z rownaniami przed pierwszym kadrem z postaciami w P2 | 3 s (PROPOZYCJA; zrodla nie podaja czasu insertu) | `U03 L72` i `KB-11`; SC opisuje tablice w scenie z postaciami (`SC L434`-`L438`) | kolejnosc wzgledem ujecia z Vera i Markiem (RR-27) |
| IW-30 | wariant zblizenia na samo krzeselko dzieciece (kadr kuchni z krzeselkiem jest w SC) | 3 s (PROPOZYCJA) | `KB-12`; samodzielnego detalu zrodla nie podaja | nowy kadr bez postaci ponad SC; sam kadr kuchni zgodny z SC |

### 5.3 Przejscia z udzialem rekwizytow

Pary i typy wg `U06` (rz.4), ktore SC nie opisuje (SC ma tylko «Cięcie.»); pary z P1 i S3 pominieto celowo — ich kolejnosc jest sporna (RR-19). Wykonanie: [MONTAŻ] = cieciem, przenikaniem lub mostem dzwiekowym w edytorze; model nie wykonuje przejsc (brak przedluzania, GK-04); ciaglosc klatek tylko przez `first_frame` / `last_frame` (GK-02).

| ID | Typ | Para (SC) | Rekwizyt w kadrze wyjsciowym → wejsciowym | Uzasadnienie | Wykonanie | Dzwiek | Status |
|---|---|---|---|---|---|---|---|
| PW-01 | CUT | S1 → S2 | pusty murek (K08) → szeroki kadr sali PSE z zielona mapa (stan 1) | «Ten sam ranek, inne życie.» (`U06 L20`) | [MONTAŻ]; ostatnia klatka K08 nie jest `first_frame` kolejnej sceny | tramwaj i ambient miasta wygasaja pod hum PSE (L-cut) — PROPOZYCJA | [R4] `U06 L16`-`L20`; `U03 L26` |
| PW-02 | DISSOLVE | S5 → P2 | telefon Marty schowany, Marta patrzy przed siebie → tablica z rownaniami w dwoch kolorach pisma (`KB-11`) | «Marta myśli o bliskiej osobie → cięcie do Very» (`U06 L62`) | [MONTAŻ]; napis P2 wg SC (RR-18a) | oddech Marty → kreda i wentylacja laboratorium — PROPOZYCJA | [R4] `U06 L59`-`L63`; `U03 L72` |
| PW-03 | CUT | S6 → W-7 | sluchawka telefonu wewnetrznego odlozona (RW-05d) → kilka ekranow TV naraz (RW-08) | «Eskalacja medialna odpowiada informacji» (`U06 L77`) | [MONTAŻ]; match na geście odkladania (PROPOZYCJA) | trzask sluchawki → gwar kanalow — PROPOZYCJA | [R4] `U06 L74`-`L77` |
| PW-04 | DISSOLVE | W-7 → P3 | ekran telefonu Karoliny z wiadomoscia (IW-09) → korytarz UW z uchylonymi drzwiami | «Emocjonalne lustro» (`U06 L84`) | [MONTAŻ]; ostatnia klatka = ekran; napis P3 wg SC, nie wg `U06 L85` (RR-18b) | sygnal wiadomosci → cisza korytarza — PROPOZYCJA | [R4] `U06 L81`-`L85` |
| PW-05 | CUT (match cut dloni) | S7 → S8 | dlon Agi na szybie (`SC L798`) → dlon Very przesuwajaca wydruk (`SC L821`, IW-12a) | «Równoległy moment skupienia» (`U06 L99`) | [MONTAŻ]; podobne polozenie dloni w obu kadrach | cisza szpitala → cisza mieszkania | [R4] `U06 L96`-`L99`; match cut = **PROPOZYCJA REZYSERSKA** |
| PW-06 | CUT | S8 → W-5 | telefon Very ekranem do dolu (IW-12) → studio z epidemiologiem | `U06 L105` podaje pare bez uzasadnienia; PROPOZYCJA: cisza Very → glos nauki | [MONTAŻ]; ostatnia klatka: telefon ekranem do dolu | cisza → studio TV bez jingla (`U04 L31`) | [R4] `U06 L103`-`L105` |
| PW-07 | DISSOLVE | W-5 → P4 | studio (epidemiolog) → ekran laptopa z artykulem Dabrowskiego (IW-13) | «słyszymy skutek → widzimy przyczynę» (`U06 L112`) | [MONTAŻ]; napis P4 wg SC | cisza po kwestii epidemiologa → klawiatura | [R4] `U06 L109`-`L113` |
| PW-08 | CUT (najtwardsze) | P4 → S9 | tablica ze slowem «Adam» (IW-26) → telewizor w salonie z paskiem (IW-22) | «Dwa światy które nie wiedzą o sobie nawzajem.» (`U06 L120`) | [MONTAŻ]; bez nakladki | cisza → glos telewizora | [R4] `U06 L117`-`L120` |
| PW-09 | CUT | S10 → S11 | sweter w ramionach Karoliny (IW-16) → puste stanowiska PSE, kubki | «Dwie różne konsekwencje tej samej katastrofy.» (`U06 L134`) | [MONTAŻ]; wariant match na pustym meblu: krzeslo ze swetrem → puste stanowisko (PROPOZYCJA) | cisza pokoju → szum sali (`U04 L74`) | [R4] `U06 L131`-`L134` |
| PW-10 | CUT z mostem dzwiekowym | S12 → S13 | monitor EKG milknie (RW-05h) → korytarz, Aga na krzesle | smierci Pawla nie pokazujemy (`U06 L148`; `N08 L75`) | [MONTAŻ]; milkniecie beepu jako most | beep milknie (`U04 L66`) | [R4] `U06 L145`-`L148` |
| PW-11 | CUT z mostem dzwiekowym | S11 → S12 | puste stanowiska → monitor EKG (kadr otwierajacy S12, `U03 L96`) | «Widz słyszy szpital zanim go widzi» (`U06 L141`) | [MONTAŻ]; beep wchodzi w ostatnie sekundy S11 | beep EKG 1-2 s przed cieciem — PROPOZYCJA | [R4] `U06 L138`-`L141` |


## 6. Rozbieznosci zrodel (bez rozstrzygania; dwa cytaty przy kazdej)

Hierarchia: scenariusz (rzad 1) > decyzje ECHO (rzad 2) > rzad 4. Znaczenie statusow w kolumnie „Status”: „obowiazuje SC” — scenariusz mowi wprost, a sprzeczny jest tylko material rzedu 4 (zrodlo rz.4 do poprawy osobnym tematem, nie tu); „NIEROZSTRZYGNIETA” — sprzecznosc wewnatrz rzedu 1, sprzecznosc rzedu 1 z rzedem 2 (zapis w SC odroczony przez ECHO-020 do osobnego tematu poprawek) albo SC milczy, a zrodla rzedu 4 sie roznia: decyzja wlasciciela (G3). Pozycje, w ktorych jedna czesc jest rozstrzygnieta przez SC, a druga nie, maja osobne wiersze (suffiks a/b). Odpowiedniki w ANALIZA-003: `AN3 R-nn`.

| ID | Przedmiot (karta) | Zrodlo A (cytat, linia) | Zrodlo B (cytat, linia) | Status |
|---|---|---|---|---|
| RR-01 | teczka i zdjecie Piotra w zakonczeniu (RW-01) | `SC L26`-`L27`: «Cliffhanger: Marta z żółtą» «teczką i zdjęciem Piotra.» | `SC L1200`: «Powrót do Marty. Siedzi sama przy głównej konsoli.» (w S14 brak teczki); `U05 L14`: «INSERT na zamkniętą szafę w tle.» | NIEROZSTRZYGNIETA (wewnatrz rzedu 1; `AN3 R-28`; `RD-K19`) |
| RR-02 | teczka Karoliny (RW-01) | `N02 L24`: «Żółta teczka w plecaku (widzimy ją dopiero w E02/03 — ale noszona od zawsze).» | `U05 L16`: «W E03 Karolina nosi ją przez cały czas.» | NIEROZSTRZYGNIETA (SC milczy; rz.4 vs rz.4; `PRZ L68`; `Q6-02`) |
| RR-03 | czas insertu teczki (RW-01) | `U03 L24`: «INSERT, 1–2 sekundy.»; `U05 L12`: «teczka leży na biurku zakryta papierami. 2 sekundy.» | `BS2 L55`: «Kamera zostaje na niej przez 2–3 sekundy.»; `ARS L150`-`L151`: teczka 0-3 s, schowanie 3-5 s | rz.4 vs rz.4; klip min. 3 s (GK-01); czas insertu w montazu |
| RR-04a | okulary dinozaura na swetrze (RW-02) | `SC L73`: «z nadrukiem dinozaura w okularach.»; `SC L1181`: «Żółty. Z dinozaurem.» (bez okularow) | `UAF L22`: «EXACTLY ONE green cartoon dinosaur» (bez okularow) | obowiazuje SC (L73 mowi wprost: w okularach; `AN3 R-09`; realizacja: `RD-K17`) |
| RR-04b | kolor dinozaura na swetrze (RW-02) | `SC L73`: «z nadrukiem dinozaura w okularach.» (kolor nie podany) | `UAF L22`: «green cartoon dinosaur» | NIEROZSTRZYGNIETA (SC milczy o kolorze; `AN3 R-09`; `RD-K17`) |
| RR-05 | miejsce swetra po Michale (RW-02) | `SC L993`: «Na krześle w kącie pokoju -- zostawiony sweter.» (S10, «POKÓJ KAROLINY», `SC L976`) | `SC L1180`: «Sweter Michała leży na fotelu.» (S14, «Mieszkanie Karoliny», `SC L1178`); `U05 L25`: «sweter na fotelu w pokoju Karoliny» | NIEROZSTRZYGNIETA (wewnatrz rzedu 1; `AN3 R-13`; `RD-K21`) |
| RR-06 | czas insertu swetra w S1 (RW-02) | `U05 L24`: «INSERT na nadruk gdy Karolina patrzy z uśmiechem. 2 sekundy.» | `ARS L43`: «Czas ujęcia: 3s»; `P2` sek. 4.1: «K03 = 3 s» | NIEROZSTRZYGNIETA [PRODUKT] (`RD-P18`) |
| RR-07 | los fiolki po pracy (RW-03) | `U05 L37`: «Fiolka znikła (przeniesiona lub użyta).» | `SC L287`: «Fiolka jest pusta.»; `BS3 L53`: «Fiolka stoi — pusta.» | obowiazuje SC (fiolka jest, pusta) |
| RR-08 | nazwa na fiolce (RW-03) | `U05 L33`: «wirus ADAM-1.» | `SC L593`: «WIRUS Y (HYV-1)» (pasek TVN) | obowiazuje SC; nie wpisywac „ADAM-1” w tekst na przedmiotach (`AN3 R-53`) |
| RR-09 | ekran telefonu Karoliny w S1 (RW-05) | `ARS L67`: «Telefon Karoliny wibruje na murku — ekran: "Mama".» | `P2 E058`: «ekran swieci (bez czytelnego tekstu)»; `SC L93`: «Moja mama.» (kwestia, nie tekst ekranu) | NIEROZSTRZYGNIETA (SC milczy o tekscie ekranu; `Q6-07`) |
| RR-10 | czy widz czyta SMS Marty w S5 (RW-05) | `SC L416`-`L418`: «Pisze krótką wiadomość:» «"Aga, jutro możesz pogadać? Przepraszam, że znowu» «o złej porze. M."» | `BS5 L21`: «Marta pisze SMS na końcu — widz widzi gesty, nie treść.» | NIEROZSTRZYGNIETA (SC nie mowi, czy tresc jest w kadrze; `Q6-09`) |
| RR-11 | wiadomosci Michala: T-5 a S10 (RW-05) | `SC L853`-`L854`: «Wiadomość od Michała, godzina 09:47:» «"Jestem w szpitalu, to pewnie nic. Przyjdź dzisiaj?"» (W-5, `SC L837`: T MINUS 5 DNI) | `SC L984`-`L986`: «Ostatnia wiadomość od Michała: "Gorączka trochę spada.» «Nie martw się." Godzina: wczoraj, wieczór.» «Po wczoraj: nic.» (S10, `SC L977`: T MINUS 5 DNI); `U05 L56`-`L57` przypisuje wiadomosci do innych segmentow | NIEROZSTRZYGNIETA (wewnatrz rzedu 1; `AN3 R-49`; `RD-K23`); `U05` bez mocy wobec SC |
| RR-12a | mapa PSE, stan 2 (RW-06) | `SC L373`: «Marta przy konsolach. Telebimy spokojne. Rozmawia»; `BS5 L14`: «Telebimy w tle — zielone, spokojne.» | `U05 L68`: «więcej pomarańczowego. Subtelna zmiana.»; `U03 L64`: «więcej pomarańczowego niż rano» | obowiazuje SC (L373: «Telebimy spokojne.»; `BS5 L14` zgodne); plan czterech stanow w `U05` do poprawy osobnym tematem; rozklad stanow na osi T: `AN3 R-50`, `RD-K28` |
| RR-12b | mapa PSE, stan 3 (RW-06) | `SC L1042`: «Mapa za nią -- więcej pomarańczowych punktów niż tydzień temu.» | `U05 L69`: «dominuje pomarańcz, kilka czerwonych punktów.» | obowiazuje SC co do pomaranczowych punktow (L1042 mowi wprost); czy w S11 sa czerwone punkty: SC milczy — NIEROZSTRZYGNIETA (`AN3 R-51`; `RD-K28`) |
| RR-12c | mapa PSE, stan 4 (RW-06) | `SC L1202`: «Kilkanaście czerwonych punktów -- każdy z sygnałem alarmowym.» | `U05 L70`: «Trzy czerwone punkty pulsują.» | obowiazuje SC (L1202: «Kilkanaście»; `U05` do poprawy osobnym tematem; `AN3 R-51`; `RD-K28`) |
| RR-12d | mapa swiata, S14 (RW-06) | `SC L1162`-`L1163`: «Mapa świata. Pomarańczowa -- od brzegów ku środkowi.» «Pierwsze czerwone punkty.» | `N08 L103`: «Europa już czerwona. Ameryki pomarańczowe i rosnące.» | obowiazuje SC (L1163: «Pierwsze czerwone punkty.»; `N08` do poprawy osobnym tematem; stan mapy swiata na osi T: `RD-K28`) |
| RR-13 | brzmienie przypisu (RW-07) | `SC L819`: «"V. Strand (dane własne, niepublikowane)."» (S8) | `SC L889`: «"Dane wstępne: V. Strand (materiały niepublikowane)."» (P4); `U05 L77` podaje brzmienie z S8 dla P4 | NIEROZSTRZYGNIETA (wewnatrz rzedu 1; `AN3 R-54`; `RD-K29`) |
| RR-14 | jezyk paska W-10 (RW-08) | `SC L364`: «Pasek na dole: "WHO -- POSIEDZENIE KRYZYSOWE."» | `BW10 L12`: «Pasek na dole ekranu: "WHO — EMERGENCY SESSION."» | obowiazuje SC (polski); `AN3 R-45` |
| RR-15 | pasek TVN24 w W-7 (RW-08) | `SC L594`: «Pasek TVN24: "WIRUS Y -- ŚMIERTELNOŚĆ BLISKA 100% U HOSPITALIZOWANYCH MĘŻCZYZN"» | `ARS L658`: «Pasek TVN24: "WIRUS Y: PIERWSZE POTWIERDZONE PRZYPADKI W POLSCE — ŚMIERTELNOŚĆ ROŚNIE"» | obowiazuje SC (`AN3 R-19`) |
| RR-16 | ubior prezenterki (RW-08) | `SC L1144`: «Prezenterka -- ta sama bluzka drugi dzień z rzędu.» | `BW10 L10`: «marynarka w kolorze navy»; `N08 L53`: «garsonka» | kostium do arkusza postaci (`A03`); nie blokuje rekwizytow |
| RR-17 | rodzaj telefonu na biurku Marty w S5 (RW-05) | `SC L383`: «Telefon na biurku. Wyświetlacz: "Karolina"» | `BS5 L41`: «Telefon wibruje. Na wyświetlaczu: "Karolina".»; `BS5 L16`: «Telefon komórkowy.» | rodzaj BRAK DANYCH w SC; rz.4 — komorkowy |
| RR-18a | napis P2 (RW-10) | `SC L431`: «Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."» | `U06 L63`: «Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."» | obowiazuje SC (`AN3 R-03`) |
| RR-18b | napis P3 (RW-10) | `SC L615`: «Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."» | `U06 L85`: «Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."» | obowiazuje SC (`AN3 R-04`) |
| RR-18c | jezyk napisow (RW-10) | `SC L186`: «Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."» [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] | `BP1 L3`: «Napis na ekranie: "WARSAW. 40 YEARS EARLIER."»; `BP2 L34`: «Napis: "WARSAW. APPROX. 11 YEARS AFTER ARRIVAL."»; `BS3 L56`: «Ekran: napis "T MINUS 14 DAYS".» (`BP3 L4` ma napis po polsku, zgodny z SC) | obowiazuje SC (polski; `AN3 R-45`) |
| RR-19 | kolejnosc P1 i S3 (RW-10, napis P1) | `SC L181`: «SCENA P1 [CZAS: ok. 4 min]» przed `SC L257`: «SCENA 3 [CZAS: ok. 2,5 min]» | `U06 L31`: «SCENA 3 → SCENA P1» | NIEROZSTRZYGNIETA (`AN3 R-02`; `RD-K18`) |
| RR-20 | «Czarny ekran» w S14 (RW-05) | `SC L1179`: «Telefon w ręce. Czarny ekran.» | `SC L1211`: «Czarny ekran.» (osobna linia po kadrze swetra) — czy ekran telefonu, czy cieciem do czerni | NIEROZSTRZYGNIETA (`AN3 R-27`; `RD-P07`) |
| RR-21 | wiedza widza o relacji Vera-Aga a kontakt „Aga” w telefonie Very (RW-05) | `SC L16`: «Widz nie wie jeszcze, że Aga jest córką Very.»; `SC L41`: «Widz tego jeszcze nie wie.» (rzad 1); tez `BS8 L70`: «Kontak "Aga" na telefonie — pierwszy raz widzimy tę relację (widz nie wie jeszcze że to córka).» (rz.4) | `DEC` ECHO-020 (rzad 2): «Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.» | NIEROZSTRZYGNIETA (rzad 1 vs rzad 2; zapis w SC odroczony przez ECHO-020 do osobnego tematu poprawek; w tym pliku IW-12 i RW-05e sa zapisane bez rozstrzygania — realizacja kadru: `RD-K02`; `AN3 R-48`) |
| RR-22 | stan sali PSE w S11 (RW-12.12) | `N08 L36`: «Scena 11: 80% stanowisk pustych. Zostawione kubki z kawą.» | `SC L1009`: «Sala normalnie wyglądająca -- ale dwa miejsca są puste.» | obowiazuje SC (`AN3 R-52`) |
| RR-23a | jezyk i brzmienie paskow w W-7 (RW-08) | `SC L593`: «Pasek TVN: "WIRUS Y (HYV-1): ŚMIERTELNOŚĆ U MĘŻCZYZN WYSOKA -- WHO POTWIERDZA"» | `BW7 L26`: «"VIRUS Y (HYV-1): HIGH MALE MORTALITY — WHO CONFIRMS"»; `BW7 L72`: «Paski TV muszą być po angielsku (HYV-1 / Virus Y).» | obowiazuje SC (polski pasek TVN i TVN24; EN tylko pasek CNN, `SC L595`; `BW7` do poprawy osobnym tematem) |
| RR-23b | jezyk wiadomosci Michala w W-7 i W-5 (RW-05) | `SC L601`-`L602`: «"Cześć :) słyszałaś o tym? Tata mówi żeby się nie panikować.» «Mam trochę gardło ale pewnie z klimy. Jutro normalnie tak?"»; `SC L854`: «"Jestem w szpitalu, to pewnie nic. Przyjdź dzisiaj?"» | `BW7 L65`-`L66`: «"Hey :) have you heard about this? Dad says not to panic.» «My throat's a little sore but probably just the AC. Tomorrow as planned?"»; `BW5 L50`: «"I'm in the hospital, it's probably nothing. Can you come today?"» | obowiazuje SC (tekst ekranowy po polsku, kanon; angielskie brzmienia to material rz.4 pod dialog EN) |
| RR-23c | jezyk paska w S9 (RW-08) | `SC L932`: «Na pasku: "WIRUS Y (HYV-1): WHO POTWIERDZA -- ŚMIERTELNOŚĆ 100% U MĘŻCZYZN."» | `BS9 L27`: «"VIRUS Y (HYV-1): WHO CONFIRMS — MORTALITY 100% IN MEN."» | obowiazuje SC (polski; `BS9` do poprawy osobnym tematem); `ARS L1065` ma pasek po polsku, zgodny z SC |
| RR-24 | pasek «WHO — EMERGENCY SESSION.» w W-7 (RW-08) | `BW7 L45`: «Pasek: "WHO — EMERGENCY SESSION."» (W-7, beat 3) | `SC L588`-`L603` (W-7): paski TVN, TVN24, CNN; paska WHO brak; pasek o posiedzeniu kryzysowym jest w `SC L364` (W-10: «WHO -- POSIEDZENIE KRYZYSOWE.») | NIEROZSTRZYGNIETA (SC milczy o pasku WHO w W-7; `BW7` rz.4 powtarza motyw z W-10; pytanie `Q6-13`) |
| RR-25 | ekran «Calling...» w W-5 (RW-05) | `BW5 L51`: «Karolina wybiera jego numer. Ekran: "Calling..."» | `SC L855`: «Karolina wybiera jego numer.» (bez tekstu ekranu) | NIEROZSTRZYGNIETA (SC milczy o tekscie ekranu; jesli napis ma byc w kadrze, powstaje w montazu po polsku — pytanie `Q6-12`) |
| RR-26 | czas insertu telewizora w S9 (RW-08, IW-22) | `ARS L1062`-`L1067`: «UJĘCIE 1 — Salon, pasek TV, Marta i Karolina» «0–5s» «Czas ujęcia: 5s» | `BS9 L25`-`L28`: «Medium shot: telewizor w rogu salonu. Na pasku:» «... ~7 s. No dialogue.» | NIEROZSTRZYGNIETA (rz.4 vs rz.4; SC milczy o czasie; klip min. 3 s, GK-01; czas w montazu) |
| RR-27 | kadr otwierajacy P2: sama tablica czy tablica z postaciami (RW-12.08, IW-29) | `U03 L72`: «INSERT na tablicę zanim zobaczymy Verę i Marka.» | `ARS L494`: «Vera i Marek przy tablicy — on pisze, ona poprawia. ... Na tablicy dwa kolory pisma.» (0-4 s); `BP2 L34`: «Wide shot laboratorium UW, późny wieczór. Vera i Marek przy tablicy» | NIEROZSTRZYGNIETA (SC milczy o kolejnosci kadrow, `SC L434`-`L438`; rz.4 vs rz.4; decyzja `Q6-14`) |
| RR-28 | kadr otwierajacy S12: sam monitor EKG czy plan z postaciami (RW-05h, IW-28) | `U03 L96`: «Monitor EKG — ZBLIŻENIE na sinusoidę. Dźwięk beepów. Dopiero po chwili kamera cofa się — widzimy Pawła, potem Agę.» | `ARS L1227`: «OIT. Paweł na łóżku z monitorem. Aga siedzi przy nim. Trzyma go za rękę.» (UJĘCIE 1, plan szeroki, 0-4 s); `BS12 L26`: «Medium shot: Paweł leży, monitor bije.» | NIEROZSTRZYGNIETA (SC ma tylko «Monitor.», `SC L1052`; rz.4 vs rz.4; decyzja `Q6-14`) |

## 7. Pytania ABC do wlasciciela

Zasady: pytania nie rozstrzygaja kanonu ani produktu; odpowiedz wlasciciela staje sie wpisem ECHO (G2, G3). Warianty A/B/C to PROPOZYCJE. Pytania o narzedzie, wariant i droge uruchomienia nie sa tu zadawane (ECHO-027, `RD-P27`, `RD-P12`).

### 7.1 Pytania tej pozycji (A06)

| ID | Typ | Pytanie | A | B | C | Wplyw |
|---|---|---|---|---|---|---|
| Q6-01 | [KANON, lekki] | Czy widz w E01 kiedykolwiek widzi wnetrze zoltej teczki lub zdjecie Piotra (RR-01)? | nie; teczka zawsze zamknieta, zawartosc tylko w nocie | tak, jedno zdjecie w jednym insercie (miejsce wskaze wlasciciel) | rozstrzyga odpowiedz na `RD-K19` i `RD-K08` | RW-01, IW-02..IW-04, `A03` (czy Piotr ma arkusz) |
| Q6-02 | [KANON, lekki] | Czy w E01 istnieje druga zolta teczka — Karoliny w plecaku (RR-02)? | nie w E01 (Karolina nosi ja dopiero w E03, `U05 L16`) | tak, w plecaku Karoliny w S1, niewidoczna (`N02 L24`) | tak, widoczna w S1 jako zasiew | RW-01, K02-K07, `RD-P24` |
| Q6-03 | [PRODUKT] | Czy odcien zoltego (teczka, sweter, karteczka) ma byc jeden wspolny, czy trzy osobne (RS-7)? | jeden wspolny odcien dla trzech rekwizytow | trzy osobne: jasnozolty sweter (`SC L73`), zolta teczka i zolta karteczka | wlasciciel wskazuje probke koloru | referencje RW-01, RW-02, RW-04; `A02` |
| Q6-04 | [PRODUKT] | Jaki wyglad ma telefon Karoliny (jeden telefon w S1, W-7, W-5, S9, S10, S14)? | ciemny telefon w jednolitym etui, bez widocznego logo producenta | wyglad wg zdjecia wskazanego przez wlasciciela | generyczny; wybor przy tescie zerowym | RW-05a, `REF_TELEFON_KAROLINY`, marki (`RD-K15`) |
| Q6-05 | [KANON, lekki] | Czy postacie malzenskie (Marta, Aga, Pawel) nosza obraczki, a Karolina i Michal nie (RW-11)? | brak obraczek u wszystkich postaci w E01 | obraczki u Marty, Agi i Pawla; brak u Karoliny i Michala | inny podzial wskazany przez wlasciciela | IW-15 (dlonie S12), K04, K06, arkusze `A03` |
| Q6-06 | [PRODUKT] | Gdzie lezy telefon Karoliny przed wibracja i gdzie jest chowany w S1 oraz co z jej dlonmi na granicy K04/K05? | lezy na murku obok niej od K02, chowany do kieszeni kurtki; dlonie rozdzielone w pierwszej klatce K05 | w kieszeni, wyjmowany w K05 | w torbie lub plecaku (zalezy od `RD-P24`) | klatki K02-K05 (sek. 4), `P2` |
| Q6-07 | [PRODUKT] | Czy w S1 jest insert ekranu telefonu z napisem «Mama» (`P2` sek. 7 poz. 15; RR-09)? | nie; ekran bez tekstu | tak, jako insert z napisem wstawionym w montazu | tak, ale tylko jako nakladka w K05 bez osobnego kadru | IW-08, K05, `D01` |
| Q6-08 | [PRODUKT] | Czy dopuszczamy zegar w S13 po «O czwartej czternaście.» (IW-25, RS-5)? | nie; zadnych zegarow w E01 | tak, jeden zegar po kwestii (tarcza zgodna z SC) | tak, takze w innych scenach, gdzie wlasciciel wskaze | RW-09, S13, `RD-P21` |
| Q6-09 | [KANON, lekki] | Czy widz czyta tresc SMS-a Marty do Agi w S5 (RR-10)? | tak, tresc widoczna w montazu (TE-05) | nie, tylko gest pisania (`BS5 L21`) | widoczny tylko poczatek wiadomosci | RW-05c, S5 |
| Q6-10 | [PRODUKT] | Jak realizujemy mape PSE i mape swiata: grafika w montazu, tlo z Klinga czy mieszanie? | plansze graficzne (4 stany + swiat) jako nakladka w montazu | tlo z Klinga, kolory punktow korygowane w montazu | tlo z Klinga bez korekty (ryzyko dryfu koloru) | RW-06, IW-18..IW-21, `KB-04`, `KB-21` |
| Q6-11 | [PRODUKT] | Czy karteczki z loginami w S11 maja byc w kolorze innym niz zolty (RW-12.12)? | inny kolor niz zolty (nie myli z RW-04) | zolte | bez karteczek w kadrze | S11, S14, motyw MO-03 |
| Q6-12 | [PRODUKT] | Czy w W-5 na ekranie telefonu Karoliny jest napis o laczeniu (RR-25)? | nie; ekran bez tekstu poza wiadomoscia Michala (`SC L853`-`L854`) | tak, krotki napis po polsku wstawiony w montazu | tak, jak w `BW5 L51` (EN) | RW-05a, IW-10 |
| Q6-13 | [PRODUKT] | Czy w W-7 dokladamy pasek o posiedzeniu WHO obok trzech pasków z SC (RR-24)? | nie; tylko paski TVN, TVN24 i CNN z `SC L593`-`L595` | tak, pasek po polsku jak w W-10 (`SC L364`) | tak, w brzmieniu z `BW7 L45` | RW-08, W-7 |
| Q6-14 | [PRODUKT] | Czy sceny P2 i S12 otwieramy samym insertem rekwizytu (tablica, monitor EKG) przed pierwszym kadrem z postaciami (RR-27, RR-28)? | tak, oba inserty (IW-29, IW-28), po ok. 3 s kazdy, zgodnie z `U03 L72` i `U03 L96` | nie; obie sceny otwiera kadr z postaciami (`ARS L494`, `ARS L1227`), a tablica i monitor sa w tle | tak dla jednej sceny (wlasciciel wskaze, ktorej) | IW-28, IW-29, `A09`, `D01`, `RD-P21` |

### 7.2 Pytania zebrane w rejestrze decyzji, od ktorych zalezy A06 (bez powielania wariantow)

Pelne karty z wariantami: `E01_rejestr_decyzji_kanonicznych.md`, identyfikatory `RD-...`.

| ID rejestru | Temat | Co blokuje w A06 |
|---|---|---|
| RD-K02 | jak E01 realizuje ECHO-020 (widz wie o relacji Vera-Aga, Aga nie) | kadr kontaktu „Aga” i zdjecia profilowego w telefonie Very (RW-05e, IW-12; RR-21) |
| RD-K04 | co Vera robi z zawartoscia fiolki w S3 | tresc ujecia „praca” (RW-03); nic nie pokazujemy do decyzji |
| RD-K08 | czy Piotr ma imie lub twarz w E01 (zdjecie) | zawartosc teczki (RW-01), `Q6-01` |
| RD-K12 | czy podajemy rok terazniejszosci | epoka laptopow i telefonow w P4 i S8; daty w kadrze (RW-09) |
| RD-K15 | realne marki i instytucje (TVN, TVN24, CNN, WHO, ESA, UW, port) | logo, paski, tytul artykulu (RW-08, RW-07) |
| RD-K17 | dinozaur: okulary i kolor | referencje swetra (RW-02) |
| RD-K19 | zakonczenie odcinka: teczka i zdjecie Piotra w S14 | RW-01 w S14, IW-04 |
| RD-K21 | sweter: krzeslo czy fotel; pokoj czy mieszkanie | RW-02 w S10 i S14, IW-16, IW-17 |
| RD-K23 | porzadek osi T i SMS-y Michala | RW-05a (TE-15, TE-21) |
| RD-K28 | plan stanow mapy PSE na osi T | RW-06, IW-18..IW-21 |
| RD-K29 | brzmienie przypisu w artykule | RW-07, IW-14, TE-13, TE-18 |
| RD-P08 | teksty ekranowe w montazu czy w obrazie | RS-4, RW-05, RW-07, RW-08, RW-10 |
| RD-P11 | test filtrow tresci (laboratorium z fiolka i inne) | RW-03, IW-05, IW-07, GK-13 |
| RD-P18 | dlugosc insertu swetra | IW-01 |
| RD-P24 | plecak lub torba Karoliny w S1 | RW-01 (RR-02), `Q6-06` |
| RD-P03 | regula audio: czy muzyka diegetyczna (kawiarnia, jingle TV) moze byc w klipie | jingle studia TV (RW-08) |
| RD-P25 | tytul «ZERO» w Scenie 1 | RW-10 |
| RD-P21 .. RD-P23 | czy, ile i kto zatwierdza kadry uzupelniajace spoza SC | sek. 5.2 |

## 8. Powiazania z innymi plikami pakietu

Tylko sciezki i zaleznosci (bez opisu stanu tych plikow). Wszystkie w `docs/produkcja/pakiet/`, chyba ze podano inaczej.

| Plik | Zwiazek z A06 |
|---|---|
| `A01_biblia_serialu.md` | zrodlo identyfikatorow `TE-nn`, `KB-nn`, `KP-nn`, `RK-nn`, `ZS-nn`, `GM-nn`; ZS-07 i ZS-12 odsylaja do tego pliku; RK-03, RK-10, RK-14, RK-20, RK-37 sa tu rozwiniete (RR-01, RR-04a, RR-04b, RR-05, RR-11, RR-12a-d) |
| `E01_rejestr_decyzji_kanonicznych.md` | identyfikatory `RD-...` w sek. 7.2; po odpowiedziach wlasciciela stany z sekcji 2 i 3 sa do zaktualizowania |
| `A02_przewodnik_wizualny.md` | typografia i polozenie napisow (RW-10), kolory ostrzegawcze mapy (RW-06), odcien zoltego (`Q6-03`); katalog kadrow bez postaci w A02 do uzgodnienia z IW-nn |
| `A03_biblia_postaci.md` | dlonie i obraczki (RW-11), kostium prezenterki (RR-16), arkusz Piotra (`Q6-01`), referencje dloni do IW-15 |
| `A05_biblia_lokacji.md` | szafa PSE, boks BSL-4 z kamera przemyslowa, studio TV, plansze lokacji jako `first_frame` insertow |
| `A07_biblia_dzwieku.md` | dzwieki rekwizytow: wibracja telefonu, szelest karteczki, beep EKG, syreny przy mapie (kolumna „Dzwiek” w 5.1) |
| `A08_przewodnik_promptow_kling.md` | blok „co ma i czego nie ma” (RS-2), lista „Avoid:” (sek. 5), reguly tekstu na ekranie (RS-4) |
| `A09_katalog_ujec_uzupelniajacych_i_przejsc.md` | inwentarz insertow rekwizytow IW-nn i przejsc PW-nn jako wejscie katalogu |
| `B01_karta_sceny1.md`, `B05_arkusz_ciaglosci_s1.md` | tabela Sceny 1 (sek. 4) jest wejsciem arkusza ciaglosci; stany rekwizytow w pierwszej i ostatniej klatce kazdego klipu |
| `B06_paczka_referencji_s1.md` | lista `REF_*` z sek. 2 i 9 (referencje do przygotowania) |
| `B07_kadry_uzupelniajace_i_przejscia_s1.md` | IW-01, IW-08 i przejscie PW-01 w osi ms Sceny 1 |
| `C02_kontrola_jakosci.md` | karta QA rekwizytow (sek. 4.2) jako rozszerzenie punktow kontroli |
| `C04_prawa_i_licencje.md` | marki i instytucje na ekranach (RW-05, RW-07, RW-08) |
| `D01_plan_montazu.md` | teksty ekranowe i napisy czasu (TE-nn) do nalozenia w montazu, czasy insertow, docinanie do 2 s |
| `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | os czasu K01-K08 i zdarzenia `Exxx` uzyte w sek. 4 |

## 9. Co jeszcze dolozyc (PROPOZYCJE; nie sa czescia kanonu ani zlecenia)

1. **Plansze i zdjecia referencyjne rekwizytow** do przygotowania poza Klingiem (wlasciciel, `RD-P15`): `REF_TECZKA`, `REF_SZAFA`, `REF_SWETER_DINOZAUR` (plus noszony, na krzesle, na fotelu, tyl), `REF_FIOLKA_PELNA`, `REF_FIOLKA_PUSTA`, `REF_BOKS_PUSTY`, `REF_KAMERA_BSL4`, `REF_TELEFON_KAROLINY`, `REF_TELEFON_MARTY_BIURKO`, `REF_TELEFON_MARTY_PRYWATNY`, `REF_TELEFON_VERY`, `REF_SLUCHAWKA_WEWNETRZNA`, `REF_LAPTOP_VERY`, `REF_PLANSZE_EKRANOW`, `REF_MAPA_PSE_STAN1..STAN4`, `REF_MAPA_SWIATA`, `REF_ARTYKUL_STRONA_TYTULOWA`, `REF_ARTYKUL_STRONA_14`, `REF_STOS_WYDRUKOW`, `REF_STUDIO_TV`, `REF_PREZENTERKA`, `REF_PASEK_TV`, `REF_LOGO_KANALU`, `REF_NAPIS_TYPOGRAFIA`, `REF_DLONIE_S12`, `REF_MUREK_PUSTY` (z `P2`), `REF_MONITOR_EKG` (IW-28), `REF_TABLICA_P2` (IW-29), `REF_KRZESELKO_P2` (IW-30; kuchnia z `A05`).
2. **Probka (swatch) zoltego** dla teczki, swetra i karteczki oraz decyzja `Q6-03`.
3. **Test zerowy rekwizytow** (jeden insert swetra IW-01, jeden insert fiolki IW-05 i jeden kadr z tekstem na ekranie): odpowiada na BRAK DANYCH z GK-07 (czytelnosc tekstu), GK-06 (muzyka i napisy), GK-09 (fps) i sprawdza, czy model utrzymuje „jeden dinozaur”.
4. **Rejestr tekstow ekranowych z czasem na ekranie i polozeniem** (dla `D01`): kazdy `TE-nn` z sekcji 2.5.3, 2.7, 2.8 i 2.10 z czasem wejscia i wyjscia; czas i polozenie sa dzis BRAK DANYCH w SC.
5. **Rozszerzenie karty QA (sek. 4.2) na caly E01** po zatwierdzeniu podzialu na ujecia (`ZERO-UJECIA-001..023`).
6. **Arkusz stanow mapy PSE** z opisem slownym punktow w kazdym stanie po odpowiedzi `RD-K28`.
7. **Lista poprawek materialow rz.4** (osobny temat po decyzjach, G1/G6): `U05 L33` (ADAM-1), `L37` (los fiolki), `L56`-`L57` (SMS-y), `L68`-`L70` (stany mapy), `L77` (przypis), `U06 L63`, `L85` (napisy blokow), `N08 L36` (sala S11), `N08 L103` (mapa swiata).
8. **Rekwizyty E02** — poza zakresem zlecenia (zakres: odcinek E01; E03 poza zakresem, ECHO-005); po osobnym zleceniu mozna rozszerzyc spis o rekwizyty wspolne z E01 (teczka, sweter).


## 10. Kontrola zakresu i niezmiennosci

- **Zakres zapisu.** Jedynym plikiem utworzonym lub zmienionym przez ten temat jest `docs/produkcja/pakiet/A06_biblia_rekwizytow_i_ciaglosci.md` (allowlista zlecenia). Pliki wejsciowe z tabeli 0.4 byly tylko czytane; ich SHA-256 (wiersze pojedyncze i hashe zbiorcze ZB-FLOW, ZB-PROD, ZB-UPL) policzono ponownie po zakonczeniu poprawek rundy 3 (razem z R001 i R005) i sa **identyczne** z wartosciami z 0.4 (sprawdzenie wykonane skryptem pomocniczym w scratchpadzie sesji, poza repozytorium).
- **Zakazy zlecenia.** Brak odczytow sieci, kont, kluczy, wywolan API i MCP; brak wygenerowanych obrazow, glosow i wideo; brak sekretow; brak polecen git zmieniajacych stan; E03 poza zakresem; plik nie wybiera narzedzia ani wariantu (ECHO-027).
- **Kanon.** Zadna kwestia dialogowa nie zostala zmieniona ani dopisana; nowe brzmienia ekranowe nie wystepuja (teksty w 2.5.3, 2.7, 2.8, 2.10 sa dosłownymi cytatami SC). Elementy „od rezysera” maja etykiete PROPOZYCJA REZYSERSKA, a sprzecznosci zrodel sa w sekcji 6 z dwoma cytatami i bez rozstrzygniecia (G2, G3).
- **Kontrole wewnetrzne przed oddaniem** (skrypty pomocnicze w scratchpadzie sesji): kazdy identyfikator `RW-`, `GK-`, `RR-`, `IW-`, `PW-`, `Q6-`, `RS-` uzyty w tekscie ma wiersz definicji; cytaty «...» z numerem linii porownano z plikami zrodlowymi; numery linii nie przekraczaja dlugosci plikow; w tabelach nie ma pustych komorek. Liczniki wierszy i pozycji nie sa wpisane w tekst — wynikaja z tabel 1.3, 3, 4.1, 5.1 i 6.
- **Czego ten plik nie robi.** Nie tworzy referencji obrazowych (tylko ich opisy), nie ustala odcienia zoltego, wygladu telefonu ani obraczek (pytania `Q6-03`, `Q6-04`, `Q6-05`), nie rozpisuje innych scen niz Scena 1 poza poziomem wymaganym przez rekwizyty.
