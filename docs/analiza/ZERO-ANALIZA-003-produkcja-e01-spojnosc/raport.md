# ZERO-ANALIZA-003 — spójność i kompletność materiałów produkcyjnych E01 względem scenariusza E01 (wsad dla Kling 4.0)

**GOAL (dosłownie ze zlecenia):** Istnieje zweryfikowany raport spojnosci i kompletnosci materialow produkcyjnych E01 (dokumenty wgrane przez wlasciciela i z archiwum) wzgledem aktualnego scenariusza E01 i decyzji wlasciciela: rozbieznosci z cytatami, luki potrzebne do wsadu dla modelu wideo, podzial na to, co przenosi sie na Kling 4.0, a co jest tylko dla Flow/Veo, oraz PROPOZYCJE rozbudowy — bez zmiany jakiegokolwiek dokumentu zrodlowego.

Data: 2026-11-28. Rola: Operator, runda 3 z 3 (runda 2: poprawki E-1-1, E-1-2, PF-1 z rundy 1; runda 3: PF-2/PF-3 — niezgodność śladu tematu w rejestrze, sekcja 8; zakres reszty bez zmian). Tryb: tylko odczyt. Żaden plik wejściowy (uploads, archiwum, `scenariusze/`, `docs/`) nie został zmieniony; żaden skrypt z archiwum nie był uruchamiany; brak odczytów sieci.

Narzędzie docelowe: **Kling 4.0** (ECHO-037; sprostowanie ECHO-035, które mówiło o Seedance). Raport nie wybiera narzędzia ani wariantu (ECHO-027) — opisuje, co z materiałów przenosi się na Kling 4.0, a co dotyczy tylko Flow/Veo.

**Hierarchia przy sprzeczności (zlecenie):** scenariusz E01 (rząd 1) > decyzje właściciela ECHO > dokumenty produkcyjne (rząd 4). Rozbieżności nie są rozstrzygane — zapisane są obie wersje, a decyzja należy do właściciela (G3).

**Konwencja cytatów.** `SC L123` = linia pliku `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`; `U05 L14` = linia pliku z tabeli 1 (skrót w kolumnie „ID”). Cytat w odwrotnych apostrofach jest dosłownym fragmentem jednej linii (skopiowanym z wyniku `cat -n`/`grep -n`). Badania: `R001 kling L47` = `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/kling.md`, linia 47 (analogicznie R002, R003, R005 = `zestawienie_zbiorcze.md`, R008 = `omni_vs_kling.md`). `AN1` = `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md`.

**Konwencja propozycji.** Każde nowe brzmienie, uzupełnienie, wariant i zakres to **PROPOZYCJA** (ECHO-003, G2, G3). Przy każdej propozycji jest oznaczenie **[KANON]** (wymaga decyzji kanonicznej właściciela), **[PRODUKT]** (decyzja produktowa/kosztowa właściciela) albo **[TECH]** (porządek techniczny, bez zmiany treści).

**Skala wag (wpływ na generowanie klipu):** **KRYTYCZNA** — wsad wygeneruje niezgodną z kanonem postać, kwestię albo zdarzenie w wielu klipach; **WYSOKA** — błąd widoczny w obrazie, dźwięku lub tekście na ekranie albo błędny plan klipów/czasu; **ŚREDNIA** — ciągłość, charakteryzacja, warstwa montażowa; **NISKA** — dokumentacja, sformułowania, pochodzenie pliku.

Pełna tabela rozbieżności: `tabela_rozbieznosci.md` (R-01..R-67). W raporcie (sekcja 2) są te same pozycje z cytatami i krótkim komentarzem.

---

## 1. Inwentarz wejść (z SHA-256 i oceną)

SHA-256 policzone `sha256sum` 2026-11-28 przed rozpoczęciem pracy i ponownie po zakończeniu (sekcja 7). „Data/wersja”: data z treści pliku, jeśli jest; w przeciwnym razie data pliku w archiwum (mtime po rozpakowaniu, orientacyjnie). Wynik: **zgodny** / **z rozbieżnościami** / **nieaktualny** (zawiera stan sprzed rewizji kanonu albo dotyczy narzędzi/wersji, które nie są już bieżące) / **pusty**.

Ścieżki bazowe: `U/` = `/root/.claude/uploads/3337db06-529b-5b00-81d6-a0a7013a451d/`; `A/` = `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/`.

### 1.1 Rząd 1 — scenariusz (punkt odniesienia)

| ID | Plik | Rola | Wersja | SHA-256 | Wynik |
|---|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (1263 linie) | scenariusz E01, rząd 1 | import ZERO-BAZA-001 | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` | punkt odniesienia; hash zgodny z `scenariusze/MANIFEST.sha256` (wiersz `b0264c95…  ZERO_mini_serial_E01_ADAM_rev.md`); identyczny z kopią w archiwum `A/ZERO_mini_serial_E01_ADAM_rev.md` |
| MF | `scenariusze/MANIFEST.sha256` | manifest hashy | — | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` | zgodny (hash SC się zgadza) |

### 1.2 Wejścia A — wgrane przez właściciela 2026-11-28

| ID | Plik (`U/`) | Rola | Data/wersja | SHA-256 | Wynik |
|---|---|---|---|---|---|
| U03 | `4582ead6-03_opisy_wizualne_scen.md` | język kamery: kadr otwierający/kluczowy/ostatni (sceny 1, 2, 3, P1, 4, 5, P2, 6, wstawki ogólnie, 12, 14) | brak daty; identyczny z `A/ZERO_E01_produkcja/03_opisy_wizualne_scen.md` (ten sam hash) | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` | z rozbieżnościami (R-01, R-02, R-25, R-26, R-50) |
| U04 | `8d6c4388-04_dzwiek_i_muzyka.md` | filozofia dźwięku, mapa muzyczna, sound design | jw., identyczny z `A/…/04_dzwiek_i_muzyka.md` | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` | z rozbieżnościami (R-01, R-21, R-22, R-24, R-55) |
| U05 | `d029e8a1-05_inserty_closeup.md` | inserty rekwizytów, lista ciągłości | jw., identyczny z `A/…/05_inserty_closeup.md` | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` | z rozbieżnościami, częściowo nieaktualny (R-13, R-28, R-49, R-50, R-51, R-53, R-54) |
| U06 | `4f2b6ba0-06_przejscia_scen.md` | lista przejść między scenami | jw., identyczny z `A/…/06_przejscia_scen.md` | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` | nieaktualny (stare napisy P2/P3, stara kolejność, brak sc. 15: R-01..R-04, R-27, R-66) |
| U07 | `758ebb13-07_podtekst_dialogowy.md` | podtekst kwestii dla aktorów | jw., identyczny z `A/…/07_podtekst_dialogowy.md` | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` | z rozbieżnościami drobnymi (R-60) |
| UIF | `9db824e4-ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` | instrukcja krok po kroku: Scena 1 we Flow, ciągłość klatek | brak daty; **kopia w archiwum `A/ZERO_produkcja_flow/ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` jest pusta** (0 bajtów, hash pustego pliku `e3b0c442…b855`) — jedyną pełną wersją jest upload | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` | z rozbieżnościami; narzędziowo tylko Flow (R-29, R-34, R-39, R-40, R-41) |
| UAF | `ee92a910-ZERO_instrukcje_dla_agenta_Flow.md` | stałe zasady dla Agenta Flow (postacie, L/P, wygląd, tło, światło, dialog EN, bez muzyki, tempo) | jw., identyczny z `A/ZERO_produkcja_flow/…` | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` | z rozbieżnościami (R-07, R-09, R-21, R-29, R-45) |
| UKS | `85b2d98d-ZERO_konsultacja_scenariuszowa.md` | konsultacja A–D dla E01–E03 | jw., identyczny z `A/ZERO_produkcja_flow/…` | `147a2ac66f5d212b2672840b6266b483e2ac4d85af1a06bf7de44550de89ab22` | nieaktualny dla E01 (R-63) |
| UAB | `949ae02c-ZERO_metoda_AB_montaz.md` | metoda A (Extend) / B (Save frame → Start Image) | jw., identyczny | `adfc08d896d22cdfdabe9bb949dd6db80febb4c5ee871270e39e75ed2bdd46c4` | narzędziowo tylko Flow/Veo/Omni Flash; z rozbieżnościami (R-29, R-31) |
| UVK | `618926d1-ZERO_porownanie_Veo_vs_Kling.md` | porównanie Veo 3.1 vs Kling 2.6/3.0 | „(2026)”; identyczny | `4159997a99842772df9f75af5bc242c183e74cd6fcc04515ae58f92653e71b2b` | nieaktualny (R-29..R-33) |

Uwaga: 9 z 10 plików wgranych jest bajtowo identycznych z kopiami w archiwum; wyjątek to UIF (w archiwum pusty).

### 1.3 Wejścia B — archiwum (kopia rozpakowana, tylko odczyt)

| ID | Plik (`A/`) | Rola | Data/wersja | SHA-256 | Wynik |
|---|---|---|---|---|---|
| A01 | `ZERO_E01_produkcja/01_nota_rezyserska.md` | nota reżyserska produkcyjna (język wizualny, palety, wyzwalacze bloków, kadr końcowy) | mtime 2026-06-09 | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` | nieaktualny w wiekach i kolejności (R-02, R-05, R-22, R-26, R-58) |
| A02 | `ZERO_E01_produkcja/02_charakterystyki_postaci.md` | wygląd i pierwsze wejście postaci | mtime 2026-06-09 | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` | z rozbieżnościami (R-06, R-07, R-10, R-11, R-12, R-48) |
| A08 | `ZERO_E01_produkcja/08_noty_techniczne.md` | scenografia, ewolucja sali PSE, wstawki, OIT, kostiumy epok, mapa świata | mtime 2026-06-09 | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` | nieaktualny (R-05, R-06, R-12, R-25, R-52, R-53) |
| ARS | `ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` (1581 l.) | rozpiska sekundowa całego E01 (22 sekwencje) | „Data opracowania: 2026-06-07”; podstawa: `ZERO_mini_serial_E01_ADAM.md` (nie `_rev`) | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` | z rozbieżnościami, w tym błędy rachunkowe (R-01, R-14..R-20, R-27) |
| ADR | `ZERO_produkcja_flow/ZERO_decyzje_rewizja.md` | log decyzji rewizyjnych (wirus Y, „Adam” jako kryptonim, oś Very/Agi) | mtime 2026-06-09 | `97e2508fd3298463ffd8056977514e5ec454e5590a9ff9552e6bab4663f08b33` | zgodny z SC w punktach E01 (napisy P2/P3, wirus Y); wskazuje pusty plik jako aktywny (R-38); metraż „~52 min” (R-14) |
| ARP | `ZERO_produkcja_flow/ZERO_repercusje_spojnosc.md` | raport, co poprawić po rewizji kanonu | „Data analizy: 2026-06-07” | `c7118df06c8342d183a03b8d7a79532803119026beb21c9202badcd9cfcde13c` | nieaktualny (R-64) |
| AHO | `ZERO_HANDOFF_przekazanie.md` (katalog nadrzędny) | handoff (stan na 8 czerwca 2026) | „Stan na: 8 czerwca 2026” | `0d9740dd31f397275576f4acc1b0f5a0659ae1baa727716745fc6f1d5a3040a8` | z rozbieżnościami (R-07, R-21, R-38, R-40); jedyna wzmianka o sc. 15 w archiwum (L101–L103, R-01) |
| BS1 | `ZERO_produkcja_flow/ZERO_Scena1_beaty_7s_ENG.md` | beaty ~7 s Sceny 1 (BEAT 0–11) | mtime 2026-06-09 | `af81d101ac32e74c1dab3b18f934583fc76d3030967534760728fc95f9502788` | z rozbieżnościami (R-36, R-37, R-41) |
| BS2 | `…/ZERO_E01_Scena2_beaty_7s_ENG.md` | beaty sc. 2 | jw. | `a8250b53ecb882f52b26575af8ec4ed32b5d08a936bbcc410a3f88dbe3439c87` | z rozbieżnościami (R-11, R-62) |
| BS3 | `…/ZERO_E01_Scena3_beaty_7s_ENG.md` | beaty sc. 3 | jw. | `1f2d121f12ba7ebc7b58ee0cc87b889c68b7e018e46348a2e06b586310167955` | z rozbieżnościami (R-45, R-46) |
| BS4 | `…/ZERO_E01_Scena4_beaty_7s_ENG.md` | beaty sc. 4 | jw. | `22b186d544448e7c9bc16ffea451ea1302849e96b98f413ee526f62997e59dc2` | zgodny (kwestie i zdarzenia pokrywają SC L298–L348; dopisany kolor włosów Agi — dopuszczalne uzupełnienie) |
| BS5 | `…/ZERO_E01_Scena5_beaty_7s_ENG.md` | beaty sc. 5 | jw. | `42b4908c41cc8604ee819e7641524daf6d7057116e84a3f81a1993fe41da8615` | z rozbieżnościami drobnymi (R-61; mapa zgodna z SC — por. R-50) |
| BS6 | `…/ZERO_E01_Scena6_beaty_7s_ENG.md` | beaty sc. 6 | jw. | `d3e0cfb99a2de5267e184be00b046339be50a37a980669c12b11f1d6d311dc7b` | zgodny w kwestiach (SC L542–L578); strój Marty — R-11 |
| BS7 | `…/ZERO_E01_Scena7_beaty_7s_ENG.md` | beaty sc. 7 | jw. | `5662cc20cce38f1fd25208dc71cbb18444b34cf8ae454b37e3dd267ab22fe9f4` | zgodny (zakres sprawdzony: postacie, audio, nagłówek T-7) |
| BS8 | `…/ZERO_E01_Scena8_beaty_7s_ENG.md` | beaty sc. 8 | jw. | `af13d7eb64396c4330691cf9fa7ffcaa93b19c843207c4985f65d5123a706c14` | z rozbieżnościami (R-48 ECHO-020; R-12 wygląd Very) |
| BS9 | `…/ZERO_E01_Scena9_beaty_7s_ENG.md` | beaty sc. 9 | jw. | `d0be3797279dec876b5af6893cb5abe417846a1ffcd6df52d1d853b1df8692c0` | z rozbieżnościami (R-07 włosy Karoliny; R-08) |
| BS10 | `…/ZERO_E01_Scena10_beaty_7s_ENG.md` | beaty sc. 10 | jw. | `1959235d6a6e0295daf079f6f149109c6353f5e66564056de5f83ef33d5c0075` | z rozbieżnościami (R-07, R-09, R-13) |
| BS11 | `…/ZERO_E01_Scena11_beaty_7s_ENG.md` | beaty sc. 11 | jw. | `9a54b90df436e1d7e9cbb382ae28c117b1bbbf0da6b5ef1c9822a0e15a986bad` | z rozbieżnościami (R-11 strój Marty; R-59 drugi „Marek”) |
| BS12 | `…/ZERO_E01_Scena12_beaty_7s_ENG.md` | beaty sc. 12 | jw. | `32373b6aecd78e4f541e7249d2ffa920795831c37634223e8c4d7714f053161b` | z rozbieżnościami (R-22 muzyka) |
| BP1 | `…/ZERO_E01_BlokP1_beaty_7s_ENG.md` | beaty P1 | jw. | `32a97427a95e99ce8303b167ff0ce6c880c7cbad5939ad2dd72cc3e45ccd750a` | z rozbieżnościami (R-45 napis EN w obrazie; R-47 język Very) |
| BP2 | `…/ZERO_E01_BlokP2_beaty_7s_ENG.md` | beaty P2 | jw. | `e83d2855963f30d078ea2ca1f4ac5193697b839146a665a59b9539e0940288dd` | z rozbieżnościami (R-06, R-45, R-46) |
| BP3 | `…/ZERO_E01_BlokP3_beaty_7s_ENG.md` | beaty P3 | jw. | `56546b754f9e23c22623501196cc8363f095b0605a3a516ba68592190f1fa8e6` | z rozbieżnościami (R-12, R-46) |
| BP4 | `…/ZERO_E01_BlokP4_beaty_7s_ENG.md` | beaty P4 | jw. | `04073e7326f84c3ce93fa0ba0a348aca926e73933e6ae3f34fe87870cd9123bf` | z rozbieżnościami (R-46 język) |
| BW10 | `…/ZERO_E01_Wstawka_T-10_beaty_7s_ENG.md` | beaty wstawki T-10 | jw. | `4dec337105296386387276b3cc07833a119e1f1571ac81c96ef6828da9257444` | z rozbieżnościami (R-57 muzyczka studia) |
| BW7 | `…/ZERO_E01_Wstawka_T-7_beaty_7s_ENG.md` | beaty wstawki T-7 | jw. | `6f8a343fef7c8ccbce564a62a50bb40c3fce0b090748475dcdeaa5c3c86f5581` | z rozbieżnościami (R-56: dialog z T-10 przeniesiony do T-7) |
| BW5 | `…/ZERO_E01_Wstawka_T-5_beaty_7s_ENG.md` | beaty wstawki T-5 | jw. | `b20285684a55a7c8a327ba4dee43b04b7f643202857357f00795575d18e04046` | zgodny (kwestia epidemiologa i SMS 09:47 jak SC L843–L857) |
| BW1 | `…/ZERO_E01_Wstawka_T-1_beaty_7s_ENG.md` | beaty wstawki T-1 | jw. | `3c79b88acb244670e83b21ca27b93ed956dd997d22ab252e355057c1ff3f3ae9` | zgodny (kwestia premiera urwana jak SC L1148–L1149; Wolska bez zbliżenia) |
| BZD | `…/ZERO_E01_ZeroDay_beaty_7s_ENG.md` | beaty sc. 14 (16 beatów) | jw. | `afe204abfd4a9a5934f9b3989c97c320b22bb607c248573c75dc7e48c828e165` | z rozbieżnościami (R-23..R-27) |
| C00–C09, C11 | `…/ZERO_E01_S1_Clip00.md` … `Clip09.md`, `Clip11.md` | klipy Sceny 1 (prompt akcji pod Agenta Flow) | jw. | pełne hashe w tabeli 1.4 | z rozbieżnościami (R-36, R-41, R-42) |
| C10 | `…/ZERO_E01_S1_Clip10.md` | klip 10 (wg BS1 BEAT 10: Karolina „Coffee after the lecture.”) | plik pusty | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (hash pustego pliku) | **pusty** (R-37) |
| F1 | `…/ZERO_VEO3_E01_Scena1_FULL_ENG.md` (1372 l.) | pełne prompty Veo, CLIP 0–6 | mtime 2026-06-09 | `888eb9ca8845f3969d435720288eb2348c61654e20e1da80128af024e1179f88` | z rozbieżnościami (R-09, R-34, R-35, R-43, R-44) |
| F1E | `…/ZERO_VEO3_E01_Scena1_FULL_ENG_edited.md` (1431 l.) | jw. + utwardzenie (Karolina bez swetra, tło stabilne) | jw. | `da93621c1576eb5dd111e6f5ee776b00be55f18406751b5f41ce14e3af0f2e1c` | jak F1 (`diff` pokazuje wyłącznie dopiski utwardzające, te same braki kwestii) |
| V4 | `A/ZERO_VEO3_E01_Scena1_ENG_v4.md` | wg AHO L230 i ADR L75 „aktywne prompty Sceny 1” | plik pusty | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | **pusty** (R-38) |

Pliki archiwum spoza listy zlecenia (tylko inwentarz, bez analizy merytorycznej): `ZERO_VEO3_INTRO_czolowka_ENG.md` `c1b3f1c426d74963d5093538aa9ce03146d279485520e3aa8f37c821a2c2aebe`, `ZERO_czolowka.md` `c559f138f39308debe4b55757f2caf0799bbcfbe6d025716d2435bf628efbcaa`, `ZERO_VEO3_TEST_Scena1_Epilog_ENG.md` `5a1311b113672de34aaee6ef2bfbbd2b23934eab6982383ec78928938879dfad`, `ZERO_kontekst_sesji.md` `1a1167e888ee2e0fccd12132808b81ea64249054f871dcb18a512d946925117f`, `00_WELCOME.md` `292a64a470c3ba07e744296b234964a8c4bc9bd1f2b07dd6609592ac0b4b86b3`. Pliki `.xlsx` w `_backups/` (budżet, Energomat) dotyczą innych spraw — poza zakresem.

### 1.4 Pełne hashe klipów Sceny 1

| Plik | Rola | SHA-256 | Wynik |
|---|---|---|---|
| `ZERO_E01_S1_Clip00.md` | klip sc. 1 nr 00 | `3f51c958ea1bc4422f412e263c9f667f4bb3597d17f94d7a9518e47f1fe36b2c` | z rozbieżnościami (R-41 tytuł w klipie, R-42 długość) |
| `ZERO_E01_S1_Clip01.md` | klip sc. 1 nr 01 | `a5d89449b47cb0591d78f80d0a69ed78c001004fe28d5fcf2710061714c3abb3` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Kling (R-32) |
| `ZERO_E01_S1_Clip02.md` | klip sc. 1 nr 02 | `59139e17bcc9c05561e3c64bb986ec490b9f468fb957335269a317e3c0682308` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Kling (R-32) |
| `ZERO_E01_S1_Clip03.md` | klip sc. 1 nr 03 | `ec44a6b880b4c4f9f8a519d17dde5fd85d92a8c382307af7641248e1028673bf` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Kling (R-32) |
| `ZERO_E01_S1_Clip04.md` | klip sc. 1 nr 04 | `278eef1a49ea8edf6994683ec912670ae4f86f1ccd23aab4a2c3f9137afa9f71` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Kling (R-32) |
| `ZERO_E01_S1_Clip05.md` | klip sc. 1 nr 05 | `4a4d1cf9b26b9561a8e908c1964440b3f922c07dd9221d7649e6650a353b6418` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Kling (R-32) |
| `ZERO_E01_S1_Clip06.md` | klip sc. 1 nr 06 | `a0b82cbdecd91fcf1c6eaed5f7d66634b1c4ec600ee95125a0ca0bdc81fb7860` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Kling (R-32) |
| `ZERO_E01_S1_Clip07.md` | klip sc. 1 nr 07 | `d4aa1fe8c7191d7948e17731583d635926305901733affae9a4908cc1ceb7f29` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Kling (R-32) |
| `ZERO_E01_S1_Clip08.md` | klip sc. 1 nr 08 | `a406fd5a170bf62205c2644a37f80ad43d2264f76034cac630b7b1f144dbfc37` | z rozbieżnościami (R-36: odpowiedź Marty bez tekstu) |
| `ZERO_E01_S1_Clip09.md` | klip sc. 1 nr 09 | `6412479c3e8d34aa3fc49110a9e193a857a65294dedc33b2e48e3ada8b9e8393` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Kling (R-32) |
| `ZERO_E01_S1_Clip10.md` | klip sc. 1 nr 10 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (pusty) | **pusty** (R-37) |
| `ZERO_E01_S1_Clip11.md` | klip sc. 1 nr 11 | `93c9dc88e5f1803c1ba6c90ea76033e8295802963d3397387c8f45a0beb539f1` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Kling (R-32) |

### 1.5 Wejścia C i D (odczyt pomocniczy, bez zmian)

`docs/analiza/ZERO-ANALIZA-001-…/raport.md` i `tabela_scen.md` (AN1; zatwierdzona analiza E01 — używana do krzyżowego sprawdzenia, nie jako źródło faktu), `autobot/DECYZJE.md` (ECHO-020, -027, -035..-037), `PLAN_WDROZENIA_ZERO.md` (lista D1–D16), badania R001/R002/R003 (`kling.md`), R005 (`zestawienie_zbiorcze.md`), R008 (`omni_vs_kling.md`). Hashe tych plików w sekcji 7 (kontrola niezmienności).

### 1.6 Pokrycie scenariusza E01 przez materiały (sceny 1–15, P1–P4, 4 wstawki)

Kolejność wierszy = kolejność w SC. „✓” = segment opisany w dokumencie; „—” = brak; „✗” = opisany, ale niezgodnie z SC w treści istotnej dla generowania (numer rozbieżności). Kolumny: U03 opisy, U04 dźwięk, U05 inserty, U06 przejście **wychodzące** z segmentu, U07 podtekst, A08 noty, ARS rozpiska, B = plik beatów, C = klipy.

| Segment (SC) | U03 | U04 | U05 | U06 | U07 | A08 | ARS | B | C | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| Sc. 1 (L62) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | BS1 ✗ R-36 | C00–C11 ✗ R-36, R-37; F1 ✗ R-34 | kwestie Marty przez telefon nie są kwestiami w beatach/klipach; Clip10 pusty; F1 bez 6 kwestii |
| Sc. 2 (L126) | ✓ | ✓ | ✓ | ✗ R-02 | ✓ | ✓ | ✓ | BS2 ✓ | — | U06: 2→3 zamiast 2→P1 |
| P1 (L181) | ✓ (opisana po sc. 3) | ✓ | — | ✓ | ✓ | ✓ | ✓ | BP1 ✗ R-45 | — | napis EN w kadrze |
| Sc. 3 (L257) | ✓ (opisana przed P1) | ✓ | ✓ | ✗ R-02 | ✓ | ✓ | ✓ | BS3 ✗ R-45 | — | U06: 3→P1 zamiast 3→4 |
| Sc. 4 (L292) | ✓ | ✓ | — | ✓ | ✓ | — | ✓ | BS4 ✓ | — | insert wysypki tylko w U03 |
| Wstawka T-10 (L351) | ✓ (ogólnie) | ✓ | — | ✓ | — | ✓ | ✓ | BW10 ✓ (R-57) | — | — |
| Sc. 5 (L369) | ✗ R-50 | ✓ | ✗ R-50 | ✗ R-03 | ✓ | ✓ | ✓ | BS5 ✓ | — | mapa „więcej pomarańczowego” vs „Telebimy spokojne” |
| P2 (L427) | ✓ | ✓ | — | ✓ | ✓ | ✗ R-05 | ✓ | BP2 ✗ R-45 | — | U06/A08 stare liczby |
| Sc. 6 (L531) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | BS6 ✓ | — | — |
| Wstawka T-7 (L588) | ✓ (ogólnie) | ✓ | ✗ R-49 | ✗ R-04 | — | ✓ | ✗ R-19 | BW7 ✗ R-56 | — | SMS w U05 z innej wstawki; dialog z T-10 w BW7 |
| P3 (L611) | — | ✓ | — | ✓ | ✓ | ✗ R-05 | ✓ | BP3 ✗ R-46 | — | — |
| Sc. 7 (L765) | — | ✓ | — | ✓ | — | — | ✓ | BS7 ✓ | — | — |
| Sc. 8 (L806) | — | ✓ | — | ✓ | — | — | ✓ | BS8 ✗ R-48 | — | — |
| Wstawka T-5 (L837) | ✓ (ogólnie) | ✗ R-55 | ✗ R-49 | ✓ | — | ✓ | ✓ (R-17) | BW5 ✓ | — | — |
| P4 (L865) | — | ✓ | ✗ R-54 | ✓ | — | ✓ | ✓ | BP4 ✗ R-46 | — | przypis w U05 z sc. 8 |
| Sc. 9 (L926) | — | ✓ | — | ✓ | — | — | ✓ | BS9 ✗ R-07 | — | — |
| Sc. 10 (L975) | — | ✓ | ✗ R-13 | ✓ | — | — | ✓ | BS10 ✗ R-07, R-09 | — | — |
| Sc. 11 (L1005) | — | ✓ | ✓ (R-51) | ✓ | — | ✗ R-52 | ✓ | BS11 ✓ (R-59) | — | — |
| Sc. 12 (L1048) | ✓ | ✓ (R-22) | ✓ | ✓ | ✓ | ✓ | ✓ | BS12 ✓ (R-22) | — | — |
| Sc. 13 (L1106) | — | ✓ | — | ✓ | ✓ | — | ✓ | **— brak pliku beatów** | — | luka L-07 |
| Wstawka T-1 (L1140) | ✓ (ogólnie) | ✓ | — | ✓ | — | ✓ | ✓ | BW1 ✓ | — | — |
| Sc. 14 Zero Day (L1157) | ✗ R-25, R-26 | ✗ R-24 | ✓ (R-51) | ✗ R-27 | — | ✗ R-25 | ✓ (R-16) | BZD ✗ R-23..R-27 | — | — |
| Sc. 15 Statek widmo (L1226) | **—** | **—** | **—** | **—** | **—** | **—** | **—** | **— brak** | **—** | segment nieobecny we wszystkich materiałach produkcyjnych (U03–U07, A, F1, rozpiska, beaty); w archiwum wspomina go tylko handoff AHO L101–L103 (`**NOWA KOŃCÓWKA: SCENA 15 — STATEK WIDMO** (T+8, świt). Gazowiec LNG dryfuje pustym`) — opis jednoakapitowy, bez kadrów, dźwięku i czasu (R-01) |

Wniosek z pokrycia: materiały produkcyjne obejmują 22 z 23 segmentów SC (bez sc. 15); pliki beatów obejmują 21 z 23 (bez sc. 13 i 15); klipy istnieją tylko dla sc. 1 (i jeden z nich jest pusty).

---

## 2. Rozbieżności (każda z co najmniej dwoma cytatami z lokalizacją i wagą)

Wszystkie cytaty poniżej sprawdzone automatycznie: każdy tekst w odwrotnych apostrofach jest podciągiem wskazanej linii wskazanego pliku (skrypt kontrolny w katalogu roboczym Operatora, poza repozytorium; 241 cytatów, 0 niezgodności). Komentarz „Wpływ” wynika z cytatów; „Decyzja” to rekomendowany tryb rozstrzygnięcia, nie rozstrzygnięcie.

Rozkład wag: KRYTYCZNA 3, WYSOKA 22, ŚREDNIA 27, NISKA 15 (razem 67).

### R-01 — Liczba scen: materiały kończą się na sc. 14, scenariusz ma sc. 15 (WYSOKA)

- **Wersja A:** `U06 L165` `**SCENA 14 → CZARNY EKRAN**`; `ARS L1581` `Rozpisano 22 sekwencje (14 scen + 4 bloki przeszłości + 4 wstawki medialne)`
- **Wersja B:** `SC L1226` `SCENA 15 -- STATEK WIDMO  [CZAS: ok. 1,5 min]`; `AHO L101` `- **NOWA KOŃCÓWKA: SCENA 15 — STATEK WIDMO** (T+8, świt). Gazowiec LNG dryfuje pustym` (AHO L102–L103: martwa załoga, autopilot na gazoport w Świnoujściu, metal trzeszczy)
- **Wpływ na generowanie:** Handoff AHO odnotowuje sc. 15 jako „nową końcówkę” — materiały produkcyjne powstały przed jej dodaniem. W materiałach produkcyjnych sc. 15 nie ma opisu kadrów, dźwięku, insertów, przejścia, rozpiski ani beatów — nie da się z materiałów zbudować wsadu dla tej sceny; U06 każe po sc. 14 wejść w napisy.
- **Decyzja:** Potwierdzić, że sc. 15 wchodzi do E01 i do wsadu [KANON]; uzupełnić materiały (L-07, L-08) [TECH].

### R-02 — Kolejność sc. 2 → P1 → sc. 3 (scenariusz) vs sc. 2 → sc. 3 → P1 (U03, U06, A01) (WYSOKA)

- **Wersja A:** `U06 L24` `**SCENA 2 → SCENA 3**`; `U06 L31` `**SCENA 3 → SCENA P1**`; `A01 L37` `- P1 (Vera 24 lata) — wywołany przez scenę 3`
- **Wersja B:** `SC L177` `BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ`; `SC L257` `SCENA 3  [CZAS: ok. 2,5 min]`; `ARS L1523` `| 3 | P1 |`
- **Wpływ na generowanie:** Typy przejść zależą od kolejności (U06: SMASH CUT 2→3, DISSOLVE 3→P1, CUT P1→4). W kolejności SC brakuje opisu przejść 2→P1, P1→3 i 3→4; montaż i ostatnie/pierwsze klatki klipów będą planowane dla innej sekwencji niż w scenariuszu.
- **Decyzja:** Wskazać obowiązującą kolejność [KANON] (rząd 1 to SC; AN1 N-05 proponuje wyzwalacz dla P1); potem przepisać spis przejść (L-08) [TECH].

### R-03 — Napis bloku P2 (WYSOKA)

- **Wersja A:** `U06 L63` `Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."`
- **Wersja B:** `SC L431` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."`; `ARS L486` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."`
- **Wpływ na generowanie:** Tekst na ekranie; przy napisie z U06 wiek Very (35) i Agi (4–5) przestaje się zgadzać (UKS A5).
- **Decyzja:** Obowiązuje SC; U06 do aktualizacji osobnym tematem [TECH]. Bez decyzji kanonicznej (SC i ADR zgodne).

### R-04 — Napis bloku P3 (WYSOKA)

- **Wersja A:** `U06 L85` `Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."`
- **Wersja B:** `SC L615` `Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."`; `BP3 L4` `"WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."`
- **Wpływ na generowanie:** Jak R-03; dodatkowo przejście T-7 → P3 w U06 (L81) niesie błędny napis.
- **Decyzja:** Obowiązuje SC [TECH].

### R-05 — Wiek Very w P2 i P3 (charakteryzacja, referencje postaci) (WYSOKA)

- **Wersja A:** `A08 L86` `| P2 | 28 lat | ~36 lat temu |`; `A08 L87` `| P3 | 46 lat | ~18 lat temu |`; `A01 L38` `- P2 (Vera 28 lat)`; `A01 L39` `- P3 (Vera 46 lat)`
- **Wersja B:** `SC L429` `(VERA MA OKOŁO 35 LAT)`; `SC L613` `(VERA MA OKOŁO 49 LAT)`
- **Wpływ na generowanie:** Arkusz postaci (Elements) dla Very w czterech epokach zbudowany z A08 dałby złą twarz/wiek w P2 i P3.
- **Decyzja:** Obowiązuje SC (zgodne z ADR pkt 5) [TECH]; wygląd w każdej epoce — L-01 [KANON].

### R-06 — Wiek Dąbrowskiego w blokach (ŚREDNIA)

- **Wersja A:** `A08 L93` `- P2 (34 lata)`; `A08 L94` `- P3 (48 lat)`; `A02 L95` `30 → 52 lata (cztery bloki)`
- **Wersja B:** `BP2 L11` `**Marek Dąbrowski (ok. 41 lat)**`; `BP3 L13` `Prof. Marek Dąbrowski (ok. 55 lat)`; `SC L204` `Otwiera MAREK DĄBROWSKI -- 30 lat, nieogolony, w za dużej bluzie,`
- **Wpływ na generowanie:** SC podaje tylko 30 lat w P1 i 70 dziś (L45); z różnicy 40 lat wynika ok. 41 (P2) i ok. 55 (P3) — jak w beatach. A02 przypisuje mu „cztery bloki”, choć w P4 (SC L865–L923) go nie ma.
- **Decyzja:** Przyjąć wiek z beatów jako wyliczony z SC [TECH]; wygląd w epokach — L-01 [KANON].

### R-07 — Włosy Karoliny: jasne vs ciemnobrązowe (KRYTYCZNA)

- **Wersja A:** `A02 L24` `**Wygląd:** Jasne włosy, niski kucyk lub luźno.`; `BS9 L13` `Karolina Kowalska (19 lat) — jasne włosy, bluza.`; `BS10 L12` `Karolina Kowalska (19 lat) — jasne włosy, bluza, spodnie.`
- **Wersja B:** `UAF L26` `Dark brown shoulder-length`; `F1 L71` `KAROLINA (RIGHT): dark brown medium-length hair (shoulder-length, loose, slight`; `AHO L187` `Karolina (ciemne włosy, zielona kurtka).`
- **Wpływ na generowanie:** Główna bohaterka zmienia kolor włosów między sc. 1 (Flow, postać zapisana) a sc. 9, 10 i 14 (beaty). Element postaci w Klingu musi mieć jeden wygląd. SC nie opisuje włosów Karoliny.
- **Decyzja:** Decyzja kanoniczna: kolor i fryzura Karoliny [KANON]; potem ujednolicić beaty i arkusz Elements.

### R-08 — Strój Karoliny: brak planu kostiumów per scena (ŚREDNIA)

- **Wersja A:** `UAF L25` `- KAROLINA: a GREEN jacket over a cream/light top.`
- **Wersja B:** `BS9 L13` `jasne włosy, bluza.`; `A02 L24` `Ubranie studenckie`
- **Wpływ na generowanie:** Różne dni (T-14, T-6, T-5, T0) mogą mieć różne stroje, ale żaden dokument nie mówi, co Karolina nosi w sc. 9, 10 i 14; reguła Flow „zielona kurtka” jest pisana jak stała dla wszystkich klipów.
- **Decyzja:** Plan kostiumów per scena i dzień [KANON, lekki]; L-01.

### R-09 — Nadruk swetra Michała: dinozaur w okularach vs zielony dinozaur bez okularów (WYSOKA)

- **Wersja A:** `SC L73` `On ma sweter -- jasnożółty, z nadrukiem dinozaura w okularach.`; `BS10 L47` `Na nim: sweter. Jasnożółty. Z jednym dinozaurem w okularach.`
- **Wersja B:** `UAF L22` `EXACTLY ONE green cartoon dinosaur`; `F1 L65` `EXACTLY ONE green cartoon dinosaur — the dinosaur is approximately 12–15 cm tall`
- **Wpływ na generowanie:** Kluczowy rekwizyt wraca w sc. 1, 10 i 14; jeśli referencja z Flow (bez okularów) trafi do Elements, sc. 10 i 14 (opis „w okularach”) dadzą inny nadruk. Kolor „green” jest dopiskiem spoza SC.
- **Decyzja:** Decyzja: okulary tak/nie i kolor nadruku [KANON] (PLAN D12 wymienia „okulary dinozaura”).

### R-10 — Nazwisko Michała (ŚREDNIA)

- **Wersja A:** `A02 L34` `### MICHAŁ WIŚNIEWSKI`
- **Wersja B:** `SC L36` `Michał Zawadzki`; `BS10 L13` `Michał Zawadzki (22 lata)`
- **Wpływ na generowanie:** Nazwisko nie pada w dialogu, ale trafia do nazw Elements, napisów końcowych i opisów. „Wiśniewski” to też nazwisko Tomka (SC L44).
- **Decyzja:** Obowiązuje SC (Zawadzki); A02 do poprawy [TECH]. Bez decyzji, chyba że właściciel chce zmiany [KANON].

### R-11 — Wygląd i strój Marty (ŚREDNIA)

- **Wersja A:** `A02 L10` `ciemne spodnie, bluza firmowa PSE, plecak`
- **Wersja B:** `BS2 L10` `Profesjonalny strój: ciemna marynarka, koszula.`; `BS11 L12` `ciemne włosy upięte, mundur/strój PSE.`
- **Wpływ na generowanie:** Bluza firmowa / marynarka / „mundur” — trzy różne kostiumy w tej samej sali PSE; A02 dodaje okulary do czytania na głowie, których beaty nie mają. Element postaci i ciągłość między sc. 2, 5, 6, 11, 14.
- **Decyzja:** Wybrać kostium Marty (jeden lub plan per dzień) [KANON, lekki].

### R-12 — Wygląd Very (dziś i w P3) (ŚREDNIA)

- **Wersja A:** `A02 L50` `**Wygląd:** Wysoka, siwa, krótko ostrzyżona.`; `A08 L87` `Ciemniejsze włosy, może pierwsze siwe.`
- **Wersja B:** `BS8 L12` `jasna, krótsze siwe-blond włosy`; `BP3 L12` `Ciemny żakiet, włosy upięte.`
- **Wpływ na generowanie:** Vera 64 l. „siwa” (A02, BS3) vs „siwe-blond” (BS8); w P3 A08 daje ciemniejsze włosy, BP3 tylko „włosy upięte” i przymiotnik „jasna” (niejednoznaczny: włosy czy cera). Pięć wizerunków jednej postaci bez wspólnego arkusza.
- **Decyzja:** Arkusz wyglądu Very w 5 epokach [KANON]; L-01.

### R-13 — Sweter po śmierci Michała: krzesło vs fotel; pokój vs mieszkanie (ŚREDNIA)

- **Wersja A:** `SC L993` `Na krześle w kącie pokoju -- zostawiony sweter.`; `ARS L1136` `Na krześle w kącie pokoju: jasnożółty sweter.`
- **Wersja B:** `SC L1180` `Sweter Michała leży na fotelu.`; `U05 L25` `2. **Scena 10** — sweter na fotelu w pokoju Karoliny.`; `BS10 L89` `Ten sweter wraca w Scenie 14 (Zero Day) leżąc na fotelu`
- **Wpływ na generowanie:** Ciągłość rekwizytu i lokacji: sc. 10 (krzesło, „POKÓJ KAROLINY”, SC L976) vs sc. 14 (fotel, „Mieszkanie Karoliny”, SC L1178); U05 przenosi fotel do sc. 10. Dla first/last frame i referencji lokacji to dwa różne meble. AN1 E01-37 to samo.
- **Decyzja:** Jedno określenie mebla i pomieszczenia [KANON, lekki].

### R-14 — Metraż: rozpiska 52 min 15 s jest błędem rachunkowym (WYSOKA)

- **Wersja A:** `ARS L1554` `| **ŁĄCZNIE** | **52 min 15s** |`; `ADR L44` `- Metraż realny ~52 min + czołówka (62 s)`
- **Wersja B:** `SC L3` `Format: ok. 60 minut`
- **Wpływ na generowanie:** Suma 22 wartości „PRZYJĘTY CZAS” z samej rozpiski, przeliczona skryptem od zera, = 3540 s = 59 min 00 s (nie 52:15); z sc. 15 (SC: ok. 1,5 min, w rozpisce brak) = 60:30 = suma etykiet SC wg AN1 (60,5 min). Wniosek „odcinek krótszy o 7–8 minut” (ARS L1565) i „~52 min” (ADR) opierają się na błędzie.
- **Decyzja:** Docelowy metraż [PRODUKT] (AN1 D-09); poprawić ARS osobnym tematem [TECH].

### R-15 — Rozpiska: kategoria „teraźniejszość” 28:15 zamiast 35:00 (ŚREDNIA)

- **Wersja A:** `ARS L1550` `| Sceny teraźniejszości (wątki A) | 28 min 15s |`
- **Wersja B:** `ARS L114` `**PRZYJĘTY CZAS SCENY 1: 210s = 3 min 30s**`; `ARS L1324` `**PRZYJĘTY CZAS SCENY 13: 120s = 2 min 00s**`
- **Wpływ na generowanie:** 13 scen teraźniejszości (1–13) w samej rozpisce: 210+90+150+180+120+120+180+90+180+150+210+300+120 = 2100 s = 35:00. Pozostałe kategorie (16:30, 3:30, 4:00) się zgadzają.
- **Decyzja:** Poprawić przy aktualizacji ARS [TECH].

### R-16 — Rozpiska: suma ujęć ≠ zadeklarowany czas sekwencji (P2, P3, P4, sc. 14) (ŚREDNIA)

- **Wersja A:** `ARS L574` `**CZAS P2: 93s ≈ 1 min 33s**`; `ARS L815` `**CZAS P3: 154s ≈ 2 min 34s**`; `ARS L1048` `**CZAS P4: 59s**`
- **Wersja B:** `ARS L1507` `**CZAS SCENY 14 (ZERO DAY): 104s**`
- **Wpływ na generowanie:** Suma pól „Czas ujęcia” przeliczona skryptem: P2 113 s (deklarowane 93), P3 174 s (154), P4 69 s (59), sc. 14 95 s (104). Pozostałe 18 sekwencji zgodne. Przy osi czasu w ms takie różnice przenoszą się na wszystkie kolejne punkty startowe.
- **Decyzja:** Przy budowie osi ms liczyć od ujęć, nie od podsumowań [TECH].

### R-17 — Rozpiska: liczba słów kwestii epidemiologa (ŚREDNIA)

- **Wersja A:** `ARS L945` `*(~35 słów / 2,8 sł/s = ok. 12s + pauzy + wstęp)*`
- **Wersja B:** `SC L844` `Śmiertelność u mężczyzn -- we wszystkich`
- **Wpływ na generowanie:** Kwestia SC L844–L848 ma 20 słów (policzone skryptem), nie 35; przy 2,8 sł/s to ok. 7,1 s, nie 12 s. Ilustruje, że czasy kwestii w rozpisce nie są liczone z tekstu.
- **Decyzja:** Liczyć czasy kwestii z tekstu (L-09) [TECH].

### R-18 — Rozpiska: trzy różne tempa mowy (ŚREDNIA)

- **Wersja A:** `ARS L5` `Tempo dialogu: ~2,5–3 słowa/sekundę (polski, naturalny)`
- **Wersja B:** `ARS L112` `~2,8 sł/s`; `ARS L1565` `~2,7–3 sł/s`
- **Wpływ na generowanie:** Brak jednej wartości tempa (i brak tempa dla angielskiego) uniemożliwia wyliczenie startu i końca kwestii w ms.
- **Decyzja:** Ustalić tempo PL i EN (lub mierzyć z nagrań) [TECH]; L-09.

### R-19 — Rozpiska: pasek TVN24 we wstawce T-7 inny niż w scenariuszu (WYSOKA)

- **Wersja A:** `ARS L658` `Pasek TVN24: **"WIRUS Y: PIERWSZE POTWIERDZONE PRZYPADKI W POLSCE — ŚMIERTELNOŚĆ ROŚNIE"**`
- **Wersja B:** `SC L594` `Pasek TVN24: "WIRUS Y -- ŚMIERTELNOŚĆ BLISKA 100% U HOSPITALIZOWANYCH MĘŻCZYZN"`
- **Wpływ na generowanie:** Tekst na ekranie (pasek) — wsad z rozpiski pokaże inną treść niż kanon. BW7 L27 ma brzmienie zgodne z SC.
- **Decyzja:** Obowiązuje SC [TECH].

### R-20 — Rozpiska oparta na starszej wersji scenariusza (NISKA)

- **Wersja A:** `ARS L4` `Podstawa: scenariusz ZERO_mini_serial_E01_ADAM.md`
- **Wersja B:** `SC L1` `ZERO -- SERIAL`
- **Wpływ na generowanie:** Plik bazowy rozpiski nie jest plikiem `_rev` (rząd 1 to `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`); rozpiska była później częściowo poprawiana (napisy P2/P3), ale nie ma sc. 15 i ma pasek z R-19.
- **Decyzja:** Traktować ARS jako rząd 4 i każdą wartość sprawdzać w SC [TECH].

### R-21 — Muzyka: „bez muzyki w klipach” vs mapa muzyczna i scenariusz (WYSOKA)

- **Wersja A:** `UAF L50` `birds). NO music, NO score.`; `AHO L215` `muzyka jako osobna warstwa (NIE w klipach Flow).`
- **Wersja B:** `U04 L18` `| Scena 1 | ✓ Pełna — ciepła, ambientowa, miejska |`; `SC L65` `Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.`; `SC L1160` `Muzyka: narasta od zera. Smyczki, cisza, smyczki.`
- **Wpływ na generowanie:** Obie reguły dają się pogodzić tylko jako dwie warstwy (klip: ambient bez muzyki; montaż: muzyka wg U04), ale żaden dokument tego nie zapisuje wprost poza AHO. Dla Klinga ważne: model może dodać muzykę domyślnie, trzeba to zakazać w prompcie (R002 kling L26) — relacje rzędu 4 mówią o muzyce mimo zakazu (R008 L97).
- **Decyzja:** Potwierdzić regułę dwóch warstw [PRODUKT] (ECHO-008 pozostawia regułę audio właścicielowi; PLAN D14).

### R-22 — Muzyka w sc. 12–14: nota produkcyjna vs mapa muzyczna vs beaty (ŚREDNIA)

- **Wersja A:** `A01 L14` `Montaż paralelny — ale bez muzyki która łączy.`; `BS12 L17` `Brak muzyki.`
- **Wersja B:** `U04 L36` `| Scena 12 | ✓ Bardzo cicha — smyczki na tle |`; `U04 L39` `| Scena 14 — Zero Day | ✓ Narasta od zera → wygasa |`
- **Wpływ na generowanie:** A01 mówi „bez muzyki” dla sc. 12–14, U04 i SC L1160 dają smyczki w sc. 12 i 14; A08 L73 każe synchronizować beep z muzyką. Dla klipu bez znaczenia (muzyka w montażu), dla planu montażu i osi ms — sprzeczne.
- **Decyzja:** Jedna mapa muzyczna [PRODUKT]; L-11.

### R-23 — Beaty Zero Day: „jedyna scena z muzyką per scenariusz” (NISKA)

- **Wersja A:** `BZD L19` `(JEDYNA scena w odcinku ze ścieżką muzyczną per scenariusz)`
- **Wersja B:** `SC L65` `Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.`
- **Wpływ na generowanie:** Fałszywe stwierdzenie w beatach (sc. 1 też ma muzykę w SC); BZD L143 zapowiada „trzy mówione kwestie”, a wymienia dwie.
- **Decyzja:** Poprawić przy aktualizacji beatów [TECH].

### R-24 — Koniec muzyki w sc. 14: cisza vs motyw główny vs urwany smyczek (ŚREDNIA)

- **Wersja A:** `U03 L113` `Muzyka wygasa po pierwszym. Dwa ostatnie w ciszy.`
- **Wersja B:** `U04 L54` `Pojawi się po raz pierwszy na końcu Sceny 14, przez może 4–5 sekund zanim czarny ekran.`; `BZD L136` `Muzyka: ostatni smyczek — urywa się.`
- **Wpływ na generowanie:** Trzy różne zakończenia warstwy muzycznej tej samej sekwencji.
- **Decyzja:** Wybrać jedno zakończenie [PRODUKT].

### R-25 — Długość ujęć w Zero Day (WYSOKA)

- **Wersja A:** `U03 L106` `Każde ujęcie trwa dokładnie tyle samo — 3–4 sekundy.`; `U03 L113` `Każdy kadr trwa 5 sekund.`
- **Wersja B:** `A08 L105` `**Czas na ekranie:** Ok. 5 sekund. Kamera przesuwa się po mapie — nie stoi w miejscu.`; `BZD L137` `~7 s. No dialogue.`; `ARS L1507` `**CZAS SCENY 14 (ZERO DAY): 104s**`
- **Wpływ na generowanie:** Cztery reguły długości (3–4 s; 5 s dla trzech ostatnich; ok. 5 s mapy; ~7 s każdy z 16 beatów = ok. 112 s; rozpiska 2–16 s, 95/104 s) przy etykiecie SC 4 min (L1157). Klip Klinga ma min. 3 s (R003 kling L54), więc ujęcia 3–4 s trzeba ciąć z dłuższych klipów.
- **Decyzja:** Ustalić rytm montażu i metraż sc. 14 [PRODUKT]; L-09.

### R-26 — Ostatnie kadry odcinka: trzy kadry (Marta, Karolina, Vera) vs scenariusz (WYSOKA)

- **Wersja A:** `A01 L73` `Ostatni kadr to Vera. Jej dłonie. Cisza.`; `U03 L108` `**Ostatnia sekwencja trzech kadrów:**`
- **Wersja B:** `SC L1213` `Aga -- przy stole w laboratorium.`; `SC L1226` `SCENA 15 -- STATEK WIDMO  [CZAS: ok. 1,5 min]`
- **Wpływ na generowanie:** SC po Karolinie daje czarny ekran (L1211), potem Agę z „To niemożliwe.” (L1219), Verę z dłońmi i drugi czarny (L1224), a odcinek kończy sc. 15. A01/U03 pomijają Agę i sc. 15. AN1 E01-04 i N-03.
- **Decyzja:** Potwierdzić strukturę końca [KANON].

### R-27 — Czarny ekran: „nie fade out” vs „fade do czerni”; środkowy czarny ekran (WYSOKA)

- **Wersja A:** `U06 L168` `Nie fade out. Nie dissolve. Natychmiastowe cięcie w czerń.`; `U06 L169` `Cisza po cięciu: minimum 3 sekundy przed napisami.`
- **Wersja B:** `ARS L1499` `**Typ:** Fade do czerni`; `SC L1211` `Czarny ekran.`; `BZD L113` `### BEAT 13 — Aga w laboratorium, sekwencje (no dialogue)`
- **Wpływ na generowanie:** Typ i długość czerni są sprzeczne (cięcie vs fade; min. 3 s vs 2 s/3 s w ARS vs ~7 s w BZD L134–L137); BZD przechodzi z BEAT 12 do BEAT 13 bez środkowego czarnego ekranu z SC L1211; U06 każe po czerni wejść w napisy, a SC ma jeszcze sc. 15.
- **Decyzja:** Ustalić typ i czas czerni (dwa miejsca) [PRODUKT]; L-08.

### R-28 — Cliffhanger z noty scenariusza vs sc. 14 i insert teczki (ŚREDNIA)

- **Wersja A:** `SC L26` `Cliffhanger: Marta z żółtą`; `SC L27` `teczką i zdjęciem Piotra.`
- **Wersja B:** `U05 L14` `INSERT na zamkniętą szafę w tle.`; `SC L1200` `Powrót do Marty. Siedzi sama przy głównej konsoli.`
- **Wpływ na generowanie:** Sprzeczność wewnątrz rzędu 1 (nota vs scena) przeniesiona do U05: teczka w sc. 14 jest zamknięta w szafie, zdjęcia Piotra nie ma. Dla wsadu: czy w sc. 14 jest ujęcie teczki/zdjęcia. AN1 E01-04.
- **Decyzja:** Decyzja o zakończeniu wątku Marty w E01 [KANON].

### R-29 — Długość klipu: Flow 10 s / Veo ~8 s / Omni Flash 10 s vs Kling 4.0 3–30 s (WYSOKA)

- **Wersja A:** `UIF L10` `klip ≤ 10 s (Flow daje teraz 10 s — używamy maksimum)`; `UAF L8` `Uwaga: na Veo 3.1 baza klipu to ~8 s`; `UVK L7` `| Długość 1 klipu | do **8 s** | do **10 s** (3.0 dłużej) |`
- **Wersja B:** `R003 kling L54` `3-30 s (liczby calkowite; bez parametru i bez dlugosci w prompcie domyslnie 10 s)`
- **Wpływ na generowanie:** Cały podział na beaty ~7 s i klipy ≤ 10 s wynika z limitów Flow/Veo; dla Kling 4.0 (3–30 s, liczby całkowite) i 4.0 Flash (3–20 s) podział można przebudować. Beaty krótsze niż 3 s nie istnieją jako osobny klip.
- **Decyzja:** Przekształcić beaty w klipy 3–30 s (sekcja 4) [TECH]; wybór 4.0/4.0 Flash [PRODUKT].

### R-30 — Porównanie Veo vs Kling dotyczy Kling 2.6/3.0 i przedłużania, którego 4.0 nie ma (WYSOKA)

- **Wersja A:** `UVK L5` `| Kryterium | Google Veo 3.1 (Flow) | Kling 2.6 / 3.0 |`; `UVK L8` `| Wydłużanie (Extend) | tak (SceneBuilder) | tak (extend / sekwencje) |`
- **Wersja B:** `R003 kling L51` `dla 4.0 **NIE ma obecnie**`; `R003 kling L51` `Video Extension (Coming Soon)`
- **Wpływ na generowanie:** Plan ciągłości oparty na „extend” nie działa w Kling 4.0 przez API (ani w oficjalnym MCP); dłuższe ujęcie = jeden klip do 30 s albo cięcia z first/last frame.
- **Decyzja:** UVK traktować jako nieaktualny [TECH].

### R-31 — Pierwsza klatka w Omni Flash: „nie” vs „tak” (NISKA)

- **Wersja A:** `UVK L9` `tylko Veo 3.1, nie Omni Flash`
- **Wersja B:** `UAB L39` `pierwsza klatka JEST dostępna`
- **Wpływ na generowanie:** Sprzeczność między dwoma dokumentami Flow; dla Klinga bez znaczenia (Kling 4.0 ma first/last frame, R003 kling L49).
- **Decyzja:** Bez decyzji; nota historyczna [TECH].

### R-32 — „Pliki beatów działają 1:1” w Klingu (ŚREDNIA)

- **Wersja A:** `UVK L35` `działają 1:1 — to ten sam opis akcji.`
- **Wersja B:** `UVK L34` `Kling nie ma „instrukcji dla agenta"`; `R002 kling L26` `"no background music"`
- **Wpływ na generowanie:** Beaty zakładają, że stałe zasady są w panelu „Instrukcje dla agenta” (BS1 L3–L4); w Klingu każdy prompt musi je zawierać (sam UVK L34), a zakaz muzyki i napisów trzeba pisać wprost. Przeniesienie 1:1 da klipy bez zasad postaci.
- **Decyzja:** Przekształcić (sekcja 4) [TECH].

### R-33 — Koszt Klinga w UVK vs badania (ŚREDNIA)

- **Wersja A:** `UVK L15` `~**$0,07–0,14 / s**`
- **Wersja B:** `R001 kling L40` `Kling 4.0, 1080p: 1.5 Units x ($500 / 3 250 = $0.1538462) = $0.2307692/s`
- **Wpływ na generowanie:** UVK opisuje ceny Kling 2.6/3.0; dla 4.0 1080p badanie podaje 0,2308 USD/s (13,85 USD/min z pakietu). Wpływa na plan liczby prób na klip.
- **Decyzja:** Plan prób i budżet [PRODUKT].

### R-34 — Plik pełnych promptów Sceny 1 (F1) pomija 6 kwestii, a instrukcja Flow wskazuje go jako prompty (KRYTYCZNA)

- **Wersja A:** `UIF L7` `- Prompty: **ZERO_VEO3_E01_Scena1_FULL_ENG.md** (CLIP 0–6, pełny detal)`; `F1 L3` `7 klipow: CLIP 0–6`
- **Wersja B:** `SC L85` `A mi przynosi do teraz, bo mama mówi, że jestem grzeczny.`; `SC L96` `Odbierz, odbierz.`; `SC L99` `Mamo -- tak, już wychodziłam, wiem, że --`; `SC L102` `Karolina, czy wzięłaś klucze od piwnicy, bo --`; `SC L105` `Mamo, mam zajęcia za osiem minut.`; `SC L108` `Tak, tak, dobrze, to do wieczora.`
- **Wpływ na generowanie:** F1 (i F1E) zawiera tylko kwestie: „Where do you even get things like this.” (L413), „Mom bought it…/I said it was nice.” (L594–L595), „Saint Nicholas brings gifts…” (L772), „My mom.” (L948), „So then — coffee…/Coffee after the lecture.” (L1132–L1133). Brakuje 6 kwestii SC (grep F1 na „behaved”, „Answer it”, „class”, „keys”: brak). Wsad z F1 wyciąłby całą rozmowę telefoniczną.
- **Decyzja:** Wsad Sceny 1 budować z SC, nie z F1 [TECH]; F1 tylko jako wzór opisu.

### R-35 — Dwie osoby mówią w jednym klipie (F1 CLIP 5) vs zasada „jedna osoba w klipie” (ŚREDNIA)

- **Wersja A:** `F1 L1131` `Spoken English, two lines, STRICTLY ALTERNATING. One mouth moves at a time.`
- **Wersja B:** `UIF L11` `w jednym klipie mówi tylko jedna osoba`
- **Wpływ na generowanie:** Sprzeczność między plikami Flow. Kling 4.0 dopuszcza kilku mówców w klipie, ale „One speaker at a time” (R002 kling L25) — zasada „jedna osoba naraz” przenosi się, zasada „jedna osoba na klip” jest wyborem.
- **Decyzja:** Wybrać regułę dla Klinga [PRODUKT].

### R-36 — Kwestie Marty przez telefon w beatach i klipach są „cichym głosem”, bez tekstu (WYSOKA)

- **Wersja A:** `BS1 L59` `Faint mother's voice on the phone, then`; `BS1 L61` `A faint mother's voice replies, the call ends; Karolina lowers the phone. ~7 s.`; `C08 L4` `A faint mother voice replies, the call ends, she lowers the phone.`
- **Wersja B:** `SC L101` `MARTA (przez telefon, słychać, że jest w pośpiechu)`; `SC L102` `Karolina, czy wzięłaś klucze od piwnicy, bo --`; `SC L108` `Tak, tak, dobrze, to do wieczora.`
- **Wpływ na generowanie:** Dwie kanoniczne kwestie Marty nie mają tekstu EN ani czasu; „Mamo -- tak, już wychodziłam, wiem, że --” (SC L99) i „Mamo, mam zajęcia za osiem minut.” (L105) są, ale odpowiedzi nie. Przy osi ms to dziura w dialogu i w dźwięku (głos z telefonu). PLAN D12 wymienia „dopisać kwestie Marty”.
- **Decyzja:** Dodać obie kwestie (głos z telefonu, offscreen) [TECH]; brzmienie EN jako PROPOZYCJA (sekcja 3, L-05).

### R-37 — Klip 10 Sceny 1 jest pusty (WYSOKA)

- **Wersja A:** `BS1 L71` `Karolina, same calm, holds his gaze and says: "Coffee after the lecture."`
- **Wersja B:** `SC L117` `Kawa po wykładzie.`
- **Wpływ na generowanie:** Plik `ZERO_E01_S1_Clip10.md` ma 0 bajtów (SHA-256 pustego pliku) — kwestia SC L117 nie ma promptu klipu (jest tylko w BS1 BEAT 10).
- **Decyzja:** Odtworzyć z BS1 BEAT 10 [TECH].

### R-38 — „Aktywny plik promptów Sceny 1” jest pusty; dwa dokumenty wskazują różne wersje (WYSOKA)

- **Wersja A:** `ADR L75` `- Aktywny plik promptów klipów: ZERO_VEO3_E01_Scena1_ENG_v4.md`; `AHO L230` `aktywne prompty Sceny 1 (7 klipów EN)`
- **Wersja B:** `AHO L263` `**aktualny, granularny podział na klipy ~7 s**`; `UIF L7` `**ZERO_VEO3_E01_Scena1_FULL_ENG.md** (CLIP 0–6, pełny detal)`
- **Wpływ na generowanie:** `A/ZERO_VEO3_E01_Scena1_ENG_v4.md` ma 0 bajtów; równocześnie AHO nazywa Clip00–11 materiałem głównym, a UIF każe wklejać F1. Trzy „aktualne” wersje, z których jedna pusta, a jedna (F1) niepełna (R-34).
- **Decyzja:** Wskazać jedną wersję bazową Sceny 1 [PRODUKT] (PLAN D12: Clip00–11 + archiwizacja v4 i FULL).

### R-39 — Instrukcja Flow: kopia w archiwum pusta, pełna tylko w uploadzie (NISKA)

- **Wersja A:** `UIF L1` `# ZERO — Instrukcja krok po kroku: Scena 1 we Flow + ciągłość klatek między ujęciami`
- **Wersja B:** `AHO L297` `ciągłość ujęć w Scenie 1.`
- **Wpływ na generowanie:** Archiwum zawiera ten plik jako pusty (0 bajtów); AHO opisuje go jako istniejący. Źródłem jest tylko upload z 2026-11-28.
- **Decyzja:** Brak decyzji; odnotować przy porządkowaniu archiwum [TECH].

### R-40 — Liczba klipów Sceny 1: 7 (CLIP 0–6) vs 12 (Clip00–11) (ŚREDNIA)

- **Wersja A:** `UIF L7` `(CLIP 0–6, pełny detal)`
- **Wersja B:** `AHO L263` `Clip11.md`
- **Wpływ na generowanie:** Dwa niezgodne podziały tej samej sceny (F1: 7 × 10 s; beaty: 12 × ~7 s). Rozpiska ma jeszcze trzeci (8 ujęć, 84 s; ARS L16–L110).
- **Decyzja:** Jeden podział, przebudowany pod 3–30 s [TECH] po R-38.

### R-41 — Tytuł „ZERO” w pierwszym klipie: 6 s / 6–7 s / 7 s / 9 s; scenariusz go nie ma (ŚREDNIA)

- **Wersja A:** `C00 L4` `At ~6 s the white minimal title "ZERO" fades in`; `BS1 L12` `w 6–7 s napis`; `UIF L45` `wchodzi w 7 s`
- **Wersja B:** `F1 L188` `9–10 s: camera holds. The white minimal title card "ZERO" fades in, centered in`; `UAF L45` `never burn`; `SC L68` `Warszawa z zewnątrz. Tramwaj na Nowym Świecie. Ludzie z kawami`
- **Wpływ na generowanie:** Cztery różne czasy wejścia tytułu; SC sc. 1 nie ma tytułu; UAF zakazuje wypalania tekstu w wideo. Tytuł należy do czołówki/montażu (PLAN D12 „tytuł w CapCut”).
- **Decyzja:** Tytuł w montażu, nie w klipie [PRODUKT].

### R-42 — Klip 00: nagłówek ~7 s, treść ~10 s (NISKA)

- **Wersja A:** `C00 L1` `# ZERO -- E01 Scena 1 -- CLIP 00 (~7 s)`
- **Wersja B:** `C00 L4` `~10 s.`
- **Wpływ na generowanie:** Sprzeczność wewnątrz pliku; dla Klinga długość musi być liczbą całkowitą 3–30 s.
- **Decyzja:** Ustalić przy przebudowie [TECH].

### R-43 — F1 CLIP 0: „odległa muzyka kawiarni” vs „NO music score” (NISKA)

- **Wersja A:** `F1 L199` `distant cafe music barely audible`
- **Wersja B:** `F1 L202` `NO music score.`; `UAF L50` `NO music, NO score.`
- **Wpływ na generowanie:** Muzyka diegetyczna w tle łamie regułę „bez muzyki w klipie” (U04 L18 dopuszcza muzykę z kawiarni). Kling może ją wygenerować jako muzykę.
- **Decyzja:** Rozstrzygnąć muzykę diegetyczną w regule audio [PRODUKT] (razem z R-21, R-57).

### R-44 — F1 CLIP 0: „puste miasto” vs żyjące miasto (ŚREDNIA)

- **Wersja A:** `F1 L35` `Title: CLIP 0 — Establishing wide, empty morning city.`
- **Wersja B:** `SC L68` `Warszawa z zewnątrz. Tramwaj na Nowym Świecie. Ludzie z kawami`; `U03 L8` `Ludzie w kadrze — kobiety i mężczyźni razem, tłum żyjący.`
- **Wpływ na generowanie:** Tytuł klipu (pierwsze słowa promptu) sugeruje puste miasto, a sens sceny to mieszany tłum przed Zero Day (A08 L111). Opis sekund w F1 L174 jest zgodny z SC — sprzeczność wewnątrz F1.
- **Decyzja:** Poprawić tytuł promptu [TECH].

### R-45 — Napisy na ekranie: język i miejsce (w obrazie vs w montażu) (WYSOKA)

- **Wersja A:** `BP1 L3` `"WARSAW. 40 YEARS EARLIER."`; `BS3 L56` `Ekran: napis "T MINUS 14 DAYS".`; `BP2 L3` `"WARSAW. APPROX. 11 YEARS AFTER ARRIVAL."`
- **Wersja B:** `SC L186` `Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."`; `SC L289` `Napis: T MINUS 14 DNI`; `UAF L46` `any text into the video).`
- **Wpływ na generowanie:** Beaty mieszają napisy angielskie (P1, P2, sc. 3) i polskie (P3, P4: BP3 L4) i umieszczają je w kadrze; SC ma napisy polskie; UAF zakazuje tekstu w wideo. Kling może sam dodać napisy (R002 kling L26).
- **Decyzja:** Napisy tylko w montażu, po polsku [PRODUKT]; lista napisów L-10.

### R-46 — Kwestie norweskie: po norwesku vs po angielsku z akcentem (WYSOKA)

- **Wersja A:** `SC L513` `AGA (po norwesku -- napisy polskie)`; `SC L711` `AGA (po norwesku -- napisy polskie)`; `SC L522` `DĄBROWSKI (po polsku, bierze ją na ręce)`
- **Wersja B:** `BP2 L26` `- Aga z mamą: po norwesku (napisy polskie). Aga z tatą: po angielsku.`; `BP3 L21` `Sceny z norweskim (Aga/Vera) — mówione po angielsku z norweskim akcentem Very, napisy PL w poście.`; `BS3 L46` `*(po norwesku — angielski voice-over/subtitle:)* "It's done."`
- **Wpływ na generowanie:** Trzy różne reguły w trzech plikach (P2 po norwesku, P3 po angielsku z akcentem, sc. 3 „voice-over/subtitle”). Norweski nie jest na liście 9 języków Kling 4.0 (R002 kling L21), a polski ma status BRAK DANYCH (R002 kling L22). Język każdej kwestii decyduje o tekście w cudzysłowie w prompcie (R008 L140).
- **Decyzja:** Reguła językowa dla Very i Agi [KANON] (PLAN D11, AN1 D-10) + strategia dialogów [PRODUKT] (PLAN D3).

### R-47 — Polski Very z akcentem (łuk językowy) znika w wersji EN (ŚREDNIA)

- **Wersja A:** `SC L52` `Vera mówi po polsku przez cały E01 -- z wyraźnym norweskim akcentem.`; `SC L193` `VERA (do przechodzącej studentki, po polsku z silnym akcentem)`
- **Wersja B:** `BP1 L20` `Vera mówi z wyraźnym norweskim akcentem w angielskim`; `BP1 L88` `"Your Polish is good for your first few weeks here."`
- **Wpływ na generowanie:** SC buduje postać na stopniowym oswajaniu polszczyzny (L53–L54); w EN kwestia o „Polish” pada po angielsku. W polskim głosie z montażu łuk akcentu wraca tylko wtedy, gdy lektor/aktorka gra akcent.
- **Decyzja:** Strategia dialogów i głosu Very [PRODUKT]/[KANON] (PLAN D3, D11).

### R-48 — Wiedza widza o relacji Vera–Aga (ECHO-020) vs dokumenty (KRYTYCZNA)

- **Wersja A:** `A02 L68` `Aga jest córką Very. Widz nie wie. Nie dajemy żadnych wskazówek.`; `BS8 L70` `(widz nie wie jeszcze że to córka)`; `SC L16` `Widz nie wie jeszcze, że Aga jest córką Very.`
- **Wersja B:** `DECYZJE.md L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.`
- **Wpływ na generowanie:** Decyzja kanoniczna ECHO-020 (2026-11-27) jest nowsza od SC (nota L16, L41) i od materiałów; wskazówki aktorskie (A02 L64: „Nie podkreślamy podobieństwa fizycznego”) i kadrowanie sc. 8 (kontakt „Aga”, SC L824) są pisane pod wariant „widz nie wie”. Zapis w SC dopiero osobnym tematem (ECHO-020).
- **Decyzja:** Potwierdzić, że wsad realizuje ECHO-020 i jak (np. podobieństwo Very i Agi w Elements) [KANON].

### R-49 — Wiadomości Michała przypisane do innych segmentów (WYSOKA)

- **Wersja A:** `U05 L56` `Wiadomość Michała: "Jestem w szpitalu, to pewnie nic. Przyjdź dzisiaj?"`; `U05 L57` `2. **Wstawka T-5** — ekran: ostatnia wiadomość "Gorączka trochę spada. Nie martw się."`
- **Wersja B:** `SC L600` `Kadr: telefon Karoliny. Wiadomość od Michała, godzina 18:23:`; `SC L854` `"Jestem w szpitalu, to pewnie nic. Przyjdź dzisiaj?"`; `SC L984` `Ostatnia wiadomość od Michała: "Gorączka trochę spada.`
- **Wpływ na generowanie:** U05 L56 przypisuje T-7 wiadomość z T-5 (SC L853–L854), a L57 przypisuje T-5 wiadomość ze sc. 10 (SC L984); wiadomość T-7 z SC (L601–L602, 18:23) w U05 nie występuje. Tekst na ekranie telefonu = insert generowany lub dodawany w montażu.
- **Decyzja:** Obowiązuje SC [TECH]; AN1 E01-07 (09:47 vs „po wczoraj: nic”) [KANON].

### R-50 — Mapa PSE w sc. 5: „więcej pomarańczowego” vs „telebimy spokojne” (ŚREDNIA)

- **Wersja A:** `U05 L68` `2. **Scena 5** — INSERT na mapę: więcej pomarańczowego. Subtelna zmiana.`; `U03 L64` `Zbliżenie na mapę PSE — więcej pomarańczowego niż rano.`
- **Wersja B:** `SC L373` `Marta przy konsolach. Telebimy spokojne. Rozmawia`; `BS5 L14` `Telebimy w tle — zielone, spokojne.`
- **Wpływ na generowanie:** Stan mapy to „wykres katastrofy” (U05 L72) — błąd w sc. 5 przesuwa krzywą o 5 dni. Beaty są zgodne z SC, U03/U05 nie.
- **Decyzja:** Plan stanów mapy na osi T [KANON, lekki]; L-06.

### R-51 — Mapa PSE w sc. 11 i 14: liczba czerwonych punktów (ŚREDNIA)

- **Wersja A:** `U05 L69` `3. **Scena 11** — INSERT na mapę: dominuje pomarańcz, kilka czerwonych punktów.`; `U05 L70` `Trzy czerwone punkty pulsują.`
- **Wersja B:** `SC L1042` `Mapa za nią -- więcej pomarańczowych punktów niż tydzień temu.`; `SC L1202` `Kilkanaście czerwonych punktów -- każdy z sygnałem alarmowym.`
- **Wpływ na generowanie:** SC sc. 11 nie ma czerwonych punktów, U05 ma; SC sc. 14 ma „kilkanaście”, U05 „trzy”.
- **Decyzja:** Obowiązuje SC; plan stanów mapy [TECH].

### R-52 — Sala PSE w sc. 11: 80% pustych vs „dwa miejsca puste” (ŚREDNIA)

- **Wersja A:** `A08 L36` `- Scena 11: 80% stanowisk pustych.`
- **Wersja B:** `SC L1009` `Sala normalnie wyglądająca -- ale dwa miejsca są puste.`; `SC L1172` `Osiemdziesiąt procent stanowisk pustych.`
- **Wpływ na generowanie:** A08 przenosi obraz z sc. 14 (SC L1172–L1173: kubki, przewrócone krzesło) do sc. 11 — scenografia i statyści w dwóch scenach.
- **Decyzja:** Obowiązuje SC [TECH]; AN1 E01-20 (dwa miejsca przy trzech nieobecnych) [KANON].

### R-53 — Nazwa wirusa „ADAM-1” w dokumentach produkcyjnych (ŚREDNIA)

- **Wersja A:** `U05 L33` `Mała fiolka z bezbarwnym płynem — wirus ADAM-1.`; `A08 L64` `Paweł umiera na ADAM-1.`
- **Wersja B:** `ADR L12` `(nazwa publiczna/medialna). Klinicznie: **HYV-1**`; `SC L593` `WIRUS Y (HYV-1)`
- **Wpływ na generowanie:** Po rewizji kanonu „Adam” to tylko kryptonim projektu Very; U05 i A08 nie zostały zaktualizowane (R-64). Ryzyko przeniesienia nazwy do promptów (etykieta fiolki, monitor).
- **Decyzja:** Obowiązuje SC/ADR [TECH].

### R-54 — Treść przypisu w artykule Dąbrowskiego (insert P4) (WYSOKA)

- **Wersja A:** `U05 L77` `w przypisach: "V. Strand (dane własne, niepublikowane)."`
- **Wersja B:** `SC L889` `"Dane wstępne: V. Strand (materiały niepublikowane)."`; `SC L819` `"V. Strand (dane własne, niepublikowane)."`
- **Wpływ na generowanie:** U05 dla P4 podaje brzmienie przypisu ze sc. 8 (SC L819); w P4 SC ma inne brzmienie i „stronie czternastej” (L888). Insert ma być czytelny (U05 L82) — tekst na ekranie.
- **Decyzja:** Obowiązuje SC (dwa różne przypisy w dwóch scenach) albo ujednolicić [KANON, lekki].

### R-55 — Zdanie „Nie odnotowano żadnego przypadku przeżycia” przypisane wstawce T-5 (ŚREDNIA)

- **Wersja A:** `U04 L68` `**Wstawka T-5 — epidemiolog:** "Nie odnotowano żadnego przypadku przeżycia."`
- **Wersja B:** `SC L1196` `sto procent. Nie odnotowano żadnego przypadku przeżycia.`; `SC L847` `chromosomu Y. Nie mamy leczenia przyczynowego.`
- **Wpływ na generowanie:** To kwestia rzecznika WHO w sc. 14; w T-5 epidemiolog kończy „Pracujemy.” (SC L848). Plan ciszy po kwestii (U04) jest przypięty do złego zdania.
- **Decyzja:** Obowiązuje SC [TECH].

### R-56 — Beaty wstawki T-7 zawierają kwestie prezenterki z T-10 (WYSOKA)

- **Wersja A:** `BW7 L35` `"The World Health Organization convened an emergency session in Geneva today.`; `BW7 L51` `"In other news — the economy. And local elections in Austria."`
- **Wersja B:** `SC L358` `Światowa Organizacja Zdrowia zwołała dziś nadzwyczajne`; `SC L593` `Pasek TVN: "WIRUS Y (HYV-1): ŚMIERTELNOŚĆ U MĘŻCZYZN WYSOKA -- WHO POTWIERDZA"`
- **Wpływ na generowanie:** W SC wstawka T-7 (L588–L603) nie ma żadnej kwestii prezenterki; BW7 powtarza tekst T-10 (SC L358–L366, BW10 L30–L35), w tym „no cause for alarm” obok paska „WHO potwierdza” — dopisany dialog (G2) i logiczny regres eskalacji.
- **Decyzja:** Usunąć z wsadu T-7 [TECH]; bez decyzji (SC jednoznaczny).

### R-57 — Muzyka diegetyczna studia TV (T-10) (NISKA)

- **Wersja A:** `BW10 L14` `cicha muzyczka wejściowa serwisu`
- **Wersja B:** `UAF L50` `NO music, NO score.`; `U04 L23` `| Wstawka T-10 | ✓ Diegetic — muzyka studia TV | Jingle newsowy. Normalny. |`
- **Wpływ na generowanie:** Jingle należy do świata przedstawionego; reguła „NO music” go nie rozróżnia.
- **Decyzja:** Rozstrzygnąć razem z R-21/R-43 [PRODUKT].

### R-58 — Nota produkcyjna: Vera w teraźniejszości tylko w sc. 3; wyzwalacz P3 (ŚREDNIA)

- **Wersja A:** `A01 L50` `i to jest jej jedyna "teraźniejsza" scena przed Zero Day`; `A01 L39` `- P3 (Vera 46 lat) — wywołany przez scenę 8`
- **Wersja B:** `SC L807` `INT. MIESZKANIE VERY, OSLO -- WIECZÓR`; `SC L611` `SCENA P3  [CZAS: ok. 5 min]`
- **Wpływ na generowanie:** SC ma drugą scenę teraźniejszą Very (sc. 8, T-8), a P3 stoi przed sc. 8 (po wstawce T-7). Wpływa na plan charakteryzacji Very (64 l.) i na motywację przejść.
- **Decyzja:** Obowiązuje SC [TECH].

### R-59 — Drugi „Marek” w sc. 11 obok Marka Dąbrowskiego (ŚREDNIA)

- **Wersja A:** `SC L1016` `I Marek też nie będzie. I Kacper powiedział, że...`; `BS11 L42` `And Marek isn't coming in either.`
- **Wersja B:** `SC L45` `Prof. Marek Dąbrowski`
- **Wpływ na generowanie:** Imię pada w dialogu (EN i PL) i w napisach; widz zna już „Marka” z P1–P4 (U07 L87 nazywa Dąbrowskiego „Markiem”). AN1 E01-20.
- **Decyzja:** Zmiana imienia kolegi z PSE to zmiana kwestii [KANON] (G2).

### R-60 — Cytaty i rola Marty w podtekście dialogowym (NISKA)

- **Wersja A:** `U07 L89` `teraz ty wyjaśniasz mnie rzeczy których ja nie widziałem.`; `U07 L69` `Marta przestaje być szefową PSE i staje się żoną.`
- **Wersja B:** `SC L468` `ty wyjaśniasz mi rzeczy, których ja nie widziałem.`; `SC L33` `Analityczka sieci PSE.`
- **Wpływ na generowanie:** U07 cytuje kwestie nie dosłownie (także L13 „Kawa po wykładzie?” bez „No to co,” — SC L114) i nazywa Martę szefową. Kanon kwestii = SC (G2); rola wpływa na kadrowanie (kto wydaje polecenia w sc. 11).
- **Decyzja:** Obowiązuje SC [TECH].

### R-61 — Tłumaczenie „I co? Przypomina?” w beatach sc. 5 (NISKA)

- **Wersja A:** `BS5 L68` `"And? Does it remind you too?"`
- **Wersja B:** `SC L402` `I co? Przypomina?`
- **Wpływ na generowanie:** „too” dopisuje sens (czy obraz przypomina tatę Marcie), którego SC nie ma — w SC Marta pyta Karolinę, czy obraz przypomina tatę. PROPOZYCJA brzmienia EN: "And? Does it?".
- **Decyzja:** PROPOZYCJA (G2), do akceptacji [TECH].

### R-62 — Znacznik czasu sc. 2 (NISKA)

- **Wersja A:** `BS2 L3` `(T-14 pośrednio; brak markera ekranowego)`
- **Wersja B:** `SC L127` `INT. CENTRUM DYSPOZYTORSKIE PSE, WARSZAWA -- TO SAMO RANO`
- **Wpływ na generowanie:** SC nie podaje T dla sc. 1–2; beaty dopisują T-14. Bez wpływu na obraz, z wpływem na plan stanów (mapa, statyści, światło dnia).
- **Decyzja:** Potwierdzić dzień sc. 1–2 [KANON, lekki].

### R-63 — Konsultacja A5 opisuje stan sprzed rewizji (NISKA)

- **Wersja A:** `UKS L62` `Vera 28, Aga`
- **Wersja B:** `SC L431` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."`; `UKS L69` `**Vera 35**`
- **Wpływ na generowanie:** UKS jest historyczny: jego propozycja („spójna oś”, L66–L72) jest już w SC; wartości z tabeli A5 nie mogą trafić do wsadu.
- **Decyzja:** Brak decyzji [TECH].

### R-64 — Raport repercusji nie objął 8 plików produkcyjnych E01 (NISKA)

- **Wersja A:** `ARP L206` `*Raport opracowany na podstawie lektury wszystkich 12 istniejących plików w folderze outputs.*`
- **Wersja B:** `U05 L33` `wirus ADAM-1.`
- **Wpływ na generowanie:** Lista ARP (sekcje 1–14) nie zawiera plików `ZERO_E01_produkcja/01–08`; skutkiem są nieaktualne napisy (U06), wieki (A01, A08) i nazwa wirusa (U05, A08).
- **Decyzja:** Aktualizacja 01–08 osobnym tematem po decyzjach [TECH].

### R-65 — Wewnątrz scenariusza: „pięć lat … i trzynaście lat” (18 lat) vs „OK. 25 LAT PO PRZYJEŹDZIE” (NISKA)

- **Wersja A:** `SC L885` `To są jej wyniki. Jej metodologia. Jej pięć lat pracy`; `SC L886` `przed wyjazdem i trzynaście lat przed tym.`
- **Wersja B:** `SC L615` `Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."`
- **Wpływ na generowanie:** 5 + 13 = 18 lat pracy — dokładnie stara wartość napisu P3 sprzed rewizji (U06 L85). Opis, nie tekst na ekranie; ma znaczenie, jeśli kiedyś trafi do lektora/narracji.
- **Decyzja:** Informacyjnie dla właściciela [KANON, lekki].

### R-66 — Sc. 9: Karolina „przy stole” vs „na fotelu” (NISKA)

- **Wersja A:** `U06 L126` `Salon Marty (telewizor, Karolina przy stole)`
- **Wersja B:** `SC L934` `Marta na kanapie. Karolina na fotelu z telefonem.`
- **Wpływ na generowanie:** Ostatnia klatka sc. 9 / ustawienie postaci; SC mówi też o talerzu przed nią (L969).
- **Decyzja:** Obowiązuje SC [TECH].

### R-67 — Format wstawek medialnych (NISKA)

- **Wersja A:** `U03 L88` `16:9 → kadr telewizyjny z paskiem`
- **Wersja B:** `A08 L48` `16:9 z paskiem dolnym`
- **Wpływ na generowanie:** Niejasne, czy wstawki mają inny kształt kadru (np. ekran TV w kadrze 16:9), czy pełny kadr 16:9 z grafiką; Kling generuje w jednych proporcjach na klip (R003 kling L55).
- **Decyzja:** Ustalić sposób realizacji (klip + grafika w montażu) [PRODUKT].


---

## 3. Luki potrzebne do wsadu dla modelu wideo (z PROPOZYCJAMI uzupełnienia)

Każda luka: co jest w materiałach, czego brakuje do wsadu, dlaczego to potrzebne, **PROPOZYCJA** uzupełnienia (wyłącznie w tym raporcie; żaden plik źródłowy nie jest zmieniany) i oznaczenie, czy wymaga decyzji właściciela: **[KANON]**, **[PRODUKT]** albo **[TECH]** (bez decyzji, porządek techniczny).

Wymóg właściciela (ECHO-036): sceny rozbite **co do milisekundy** — kwestie, dźwięki tła i zdarzenia obrazu. Luka L-09 zbiera, czego materiałom brakuje pod tę precyzję; pozostałe luki też podają, jakie pola czasu są potrzebne.

### L-01 Wygląd postaci i referencje (Elements)
- **Stan:** opis wyglądu jest rozproszony (A02, A08 sek. 5, „SCENE CONSTANTS” w beatach, UAF, F1) i sprzeczny (R-05..R-12). Jedyne zapisane referencje to postacie Michał i Karolina w panelu „Postacie” Flow (UIF L19–L20; AHO L186–L187) — nie istnieją jako pliki obrazów w archiwum.
- **Brakuje:** jednego arkusza na postać i epokę: Karolina (19), Michał (22), Marta (38), Tomek (35), Vera (24 / ok. 35 / ok. 49 / ok. 52 / 64), Dąbrowski (30 / ok. 41 / ok. 55), Aga (4–5 / 19 / 34), Paweł (38), Joanna, Beata, Agnieszka, Ela, dyżurna, Marcin (tylko głos), prezenterka (ta sama w T-10 i T-1 — SC L1144), epidemiolog, premier, Wolska (bez zbliżenia), rzeczniczka WHO (ta sama osoba w dwóch ujęciach — SC L1191–L1192), operatorka ESA, lekarz z Berlina, doktorantka „Kaśka” (SC L676), studentka, pacjent ok. 45 l., dwie córki Agi (zdjęcie profilowe — SC L824–L825), martwi marynarze (sc. 15). Do każdej: twarz, wiek, włosy (kolor, długość, fryzura), budowa, kostium per scena/dzień, czego NIE nosi (zasada z UAB L4–L9), głos.
- **Dlaczego:** Kling 4.0 trzyma postać przez Elements (`image_refer`/`video_refer`, do 7 elementów i do 15 zasobów na zadanie; R003 kling L50) i przez głos elementu (`voice_id`, do 3 głosów; R002 kling L27). Bez arkusza każda generacja wymyśla wygląd (UAB L5–L7).
- **PROPOZYCJA:** tabela „Postać × epoka × scena” z polami: wiek, opis twarzy (EN, do promptu), włosy, kostium, rekwizyty osobiste, zakazy, źródło obrazu referencyjnego (do wygenerowania raz i zatwierdzenia), głos (opis EN + ewentualny profil), oraz uwaga ECHO-020 (czy Aga ma być podobna do Very). **[KANON]** dla Karoliny (R-07), dinozaura (R-09), Marty (R-11), Very (R-12) i podobieństwa Very/Agi (R-48); **[TECH]** dla reszty.

### L-02 Lokacje
- **Stan:** opisy lokacji są w A08 (BSL-4, PSE, OIT, Nowy Świat), U03 i beatach; zablokowana lokacja jest tylko jedna — Nowy Świat/murek (UAF L32–L38; F1 sekcja BACKGROUND LOCK).
- **Brakuje:** rejestru lokacji z referencją obrazu i stałymi elementami dla: Nowy Świat (murek, budynek uczelni), sala PSE (układ stanowisk, telebim, **stałe miejsce szafy z teczką** — A08 L39), BSL-4 Oslo (boks, kamera przemysłowa w rogu, ściana z krzywą „Adam”), szpital Bielański (korytarz, sala z pacjentem, sala z wideokonferencją i oknem na korytarz, OIT, korytarz przy świcie, laboratorium z sc. 14), UW (korytarz wydziału, gabinet Dąbrowskiego — dwie epoki, laboratorium z tablicą), mieszkanie Very i Marka (kuchnia — P2 i P3, gabinet przy pakowaniu), Oslo (gabinet uniwersytecki, laboratorium nocne, mieszkanie Very, anonimowy hotel), salon Marty, pokój Karoliny (R-13), studio TV (dwa stany: czyste T-10, „brudne” T-1 — U03 L90), Genewa WHO, ESA Darmstadt, puste ulice Warszawy, Bałtyk/gazowiec LNG (sc. 15: 4 ujęcia, SC L1234–L1256).
- **Dlaczego:** `refer_image` i `first_frame` przenoszą tło między klipami (R003 kling L49–L50); bez stałych elementów lokacja „dryfuje” (problem opisany w F1E i AHO L162).
- **PROPOZYCJA:** karta lokacji: nazwa, sceny, pora dnia, stałe obiekty i ich położenie L/P, ruchome elementy, światło, dźwięk tła (wiąże się z L-11), obraz referencyjny. **[TECH]**; dla mieszkania Very/Marka w dwóch epokach i dla pokoju/mieszkania Karoliny **[KANON, lekki]**.

### L-03 Paleta i światło na osi czasu
- **Stan:** trzy palety (A01 L22–L26; SC L13, L23–L24, L66, L261–L262), ogólna zasada „ciepło barw opada o kilka stopni” w sc. 7–11 (A01 L12) i „kamera chłodna” w sc. 12–14 (A01 L14); w beatach opisy nastroju per scena.
- **Brakuje:** wartości per segment (pora dnia, kierunek i temperatura światła, nasycenie, ziarno, „stopień” opadania ciepła między T-14 a T0), reguły dla wstawek (kompresja, „gorsza o jeden stopień” — U03 L88), osobnej palety sc. 15 (świt, stalowa woda, mgła — SC L1235). Brak też zgodności ze stanem mapy PSE (R-50, R-51).
- **PROPOZYCJA:** tabela „segment × T × pora × paleta × światło × grade”, z jednym zdaniem EN do każdego promptu; wspólna korekcja barwna w montażu (jak UIF L117). **[TECH]**, z akceptacją właściciela jako look serialu **[PRODUKT]**.

### L-04 Format i proporcje
- **Stan:** 16:9 dla Flow (UIF L26–L28, L118); wstawki jako „zmiana formatu obrazu” (U03 L88) albo „16:9 z paskiem” (A08 L48) — R-67.
- **Brakuje:** rozdzielczości docelowej, liczby klatek na sekundę, zasady dla wstawek i ekranów (telefon, laptop, monitor ESA, mapa).
- **Dlaczego:** Kling 4.0 ma proporcje m.in. 16:9 (domyślne w T2V) i rozdzielczości 720p/1080p/4K (R003 kling L55; R001 kling L47); 4.0 Flash maks. 720p (R003 kling L49). **Liczby klatek na sekundę w zatwierdzonych badaniach brak** (BRAK DANYCH) — bez niej oś „co do milisekundy” nie ma przeliczenia na klatki.
- **PROPOZYCJA:** 16:9 dla wszystkich klipów; rozdzielczość do decyzji **[PRODUKT]** (koszt R001 kling L40–L41); fps mierzyć z pierwszego wygenerowanego pliku i dopiero wtedy liczyć klatki **[TECH]**; wstawki TV jako pełny kadr 16:9 z grafiką/paskiem dodawanym w montażu **[PRODUKT]**.

### L-05 Dialogi: angielski w klipie, polski głos w montażu
- **Stan:** reguła „dialog EN (lip-sync), polskie napisy w poście” (UAF L45–L46; UIF L10–L11); AHO L214–L216: polski lektor nakładany w montażu; tabela PL→EN tylko dla sc. 1 (AHO L271–L278) i to w wersji skróconej (np. „Skąd masz takie rzeczy?” zamiast SC L76 „Skąd ty w ogóle masz takie rzeczy.”). Beaty mają EN dla sc. 2–12, P1–P4, wstawek i sc. 14.
- **Brakuje:** (a) EN dla sc. 13 (brak pliku), dla dwóch kwestii Marty z sc. 1 (R-36) i dla Clip10 (R-37); (b) reguły dla kwestii norweskich (R-46) i polszczyzny Very (R-47); (c) zasady, jak polski głos z montażu ma się zgrać z ruchem ust wygenerowanym dla EN (różna długość kwestii); (d) jednej tabeli kwestii PL kanon ↔ EN.
- **Dlaczego:** w Kling 4.0 dialog pisze się w cudzysłowie w języku, w którym ma paść (R008 L140); oficjalna lista mowy to 9 języków bez polskiego i bez norweskiego (R002 kling L21), polski = BRAK DANYCH (R002 kling L22); jedyne relacje o polskiej mowie w 4.0 to test autorski rzędu 4 (R008 L142, NIEPOTWIERDZONE).
- **PROPOZYCJA:** tabela kwestii (wszystkie 23 segmenty): ID kwestii, segment, mówca, on/offscreen (telefon, radio, TV), tekst PL dosłownie z SC (z numerem linii), tekst EN do promptu jako PROPOZYCJA (G2), liczba słów i sylab PL/EN, czas PL i EN przy ustalonym tempie, język mowy w klipie, uwagi aktorskie z U07. Strategia (EN + polski głos / polski bezpośrednio / bez ruchu ust) **[PRODUKT]** (PLAN D3); język Very i Agi **[KANON]** (PLAN D11).

### L-06 Ciągłość rekwizytów
- **Stan:** U05 opisuje inserty teczki, swetra, fiolki, karteczki, telefonu, mapy PSE, artykułu i dłoni oraz listę „ciągłości” (U05 L96–L105); część wpisów jest sprzeczna z SC (R-13, R-49..R-51, R-53, R-54).
- **Brakuje:** jednego rejestru rekwizytów z wyglądem i stanem **per scena**: teczka (biurko sc. 2 → szafa sc. 2, 6, 14; czy pojawia się w sc. 14 — R-28), sweter (nadruk — R-09; sc. 1 na Michale, sc. 10 krzesło/fotel → w rękach Karoliny, sc. 14 fotel ×2 — R-13), telefon Karoliny (treści i godziny SMS: 18:23 T-7, 09:47 T-5, „wczoraj, wieczór” sc. 10; czarny ekran sc. 14), drugi telefon Marty i SMS do Agi (SC L415–L418), telefon Very i kontakt „Aga” ze zdjęciem (SC L824–L825), karteczka żółta, fiolka (pełna → pusta), ściana z krzywą „Adam” (sc. 3) i tablica „Adam.” (P4), wydruk z przypisem (sc. 8) i strona artykułu z przypisem (P4) — dwa różne teksty (R-54), mapa PSE (4 stany), mapa świata (sc. 14, dwa ujęcia), monitor EKG, termos (sc. 4 tylko w dialogu), tablica z dwoma kolorami pisma (P2), czerwony segregator (P2), krzesełko dziecięce (P2), pudełka i walizka (P3), kubki i przewrócone krzesło (sc. 14), ekran ESA „ARES IV -- SIGNAL INTERRUPTED.” (SC L1188), ekran nawigacji gazowca „SWINOUJSCIE -- GAZOPORT” (SC L1250–L1251).
- **PROPOZYCJA:** rejestr: rekwizyt, wygląd (EN), sceny, stan w każdej scenie, kto trzyma/gdzie leży (L/P), tekst na rekwizycie (dosłownie z SC), czy generowany w klipie czy dodawany w montażu (teksty ekranów — L-10). **[TECH]**; R-09, R-13, R-28 **[KANON]**.

### L-07 Brakujące beaty sc. 13 i sc. 15 (oraz dziury w sc. 1)
- **Stan:** brak pliku beatów sc. 13 i sc. 15; sc. 15 nie występuje w żadnym materiale produkcyjnym (R-01); jedyna wzmianka w archiwum to handoff AHO L101–L103 (jednoakapitowy opis „nowej końcówki”, bez kadrów, dźwięku i czasu — przydatny tylko jako potwierdzenie zakresu, źródłem treści pozostaje SC). W sc. 1: Clip10 pusty (R-37), kwestie Marty bez tekstu (R-36).
- **PROPOZYCJA (tylko z SC, bez nowych zdarzeń i kwestii):**
  - **Sc. 13** (SC L1106–L1137): B0 korytarz o świcie, Aga na krześle przy ścianie, oczy suche (L1110–L1111); B1 Joanna podchodzi i siada obok, cisza (L1113); B2 Joanna „O której?” (L1116); B3 Aga „O czwartej czternaście.” (L1119), Joanna kiwa głową (L1121); B4 Aga po długiej chwili „Ilu mamy nowych od północy?” (L1124); B5 Joanna „Nie liczyłam.” (L1127); B6 Aga „Policz. I przygotuj drugie piętro -- będziemy potrzebować miejsca.” (L1130–L1131); B7 Aga wstaje, prostuje się, odchodzi korytarzem plecami do kamery, nie odwraca się (L1133–L1137). Dźwięk: tylko kroki (U04 L37). Waga emocjonalna z U07 L123–L131.
  - **Sc. 15** (SC L1226–L1260): U1 bardzo szeroko z góry — gazowiec LNG, cztery kopuły, kilwater, nikogo na pokładzie (L1234–L1238); U2 pokład bliżej — flaga, pusty mostek, ciała marynarzy, mewa siada i odlatuje, trzeszczący metal, lina o maszt „raz, drugi” (L1240–L1245); U3 detal mostka — czerwona lampka, ekran nawigacji, napis „SWINOUJSCIE -- GAZOPORT” (L1247–L1251); U4 szeroko — statek wychodzi z kadru ku lądowi i światłom terminalu (L1253–L1256); cisza dłuższa niż wygodna (L1258); czarny ekran (L1260). Bez muzyki (L1230). Wymaga sprawdzenia filtrów treści (ciała) — temat ECHO-023 jeszcze nie wykonany.
  - **Sc. 1:** odtworzyć Clip10 z BS1 BEAT 10 i dodać dwie kwestie Marty jako głos z telefonu.
- Oznaczenie: **[TECH]** (treść wprost z SC); struktura końca odcinka (R-26) **[KANON]**.

### L-08 Spis przejść
- **Stan:** U06 ma 22 przejścia w starej kolejności, bez sc. 15 i z błędnymi napisami (R-01..R-04, R-27).
- **Brakuje:** przejść 2→P1, P1→3, 3→4 (kolejność SC), 14→15, 15→koniec; długości przenikań (DISSOLVE) i mostów dźwiękowych (S11→S12 beep — U06 L141; S12→S13 milknący monitor — A08 L75); typu i długości czerni (R-27); informacji, które przejście wymaga ciągłości klatek (`last_frame` → `first_frame`), a które jest cięciem montażowym (UIF L94–L104 rozróżnia te przypadki).
- **PROPOZYCJA:** spis 23 + 1 przejść w kolejności SC: od → do, typ, czas w ms (start/koniec nakładki), dźwięk przez cięcie (co, od ms do ms, poziom), napis wchodzący, czy klatka końcowa klipu A jest klatką startową klipu B. **[TECH]**; kolejność (R-02) **[KANON]**; typ czerni **[PRODUKT]**.

### L-09 Precyzja „co do milisekundy” — czego brakuje materiałom
1. **Rozdzielczość czasu:** wszystkie materiały podają przedziały w pełnych sekundach (ARS „0–3s”, F1 „5–9 s”, beaty „~7 s”); żadna wartość nie jest w ms ani w klatkach.
2. **Nierozdzielony zapas czasu:** 110 pól „Czas ujęcia” rozpiski sumuje się do 1332 s (22 min 12 s), a „przyjęte” czasy do 3540 s (59 min 00 s) — 2208 s (36 min 48 s) nie jest przypisane do żadnego ujęcia ani zdarzenia (R-14..R-16). Dla porównania 22 deklaracje „**CZAS …**” sekwencji dają 1291 s (21 min 31 s) i nie zgadzają się z sumą ujęć (R-16: P2, P3, P4, sc. 14). Oś ms nie może powstać z sum, tylko z ujęć.
3. **Tempo mowy:** trzy wartości dla polskiego (R-18), brak dla angielskiego, liczby słów liczone błędnie (R-17); brak pauz między kwestiami (np. „Krótka cisza po stronie Marty”, SC L398; „po dłuższej chwili”, SC L1090) wyrażonych w ms.
4. **Kto mówi kiedy:** brak tabeli „mówca / start ms / koniec ms / tekst” dla żadnej sceny; F1 ma tylko przybliżenia w sekundach (np. L1132–L1133).
5. **Dźwięki tła i efekty:** wyłącznie opisowo (U04 sek. „Sound design”, A08); jedyne zdarzenia z czasem to F1 CLIP 0 (tramwaj 0–4 s, gołębie ~2 s, dzwonek ~6 s — F1 L196–L199) i U04 L24/L62 („cisza przez 3 sekundy”). Brak startu/końca/poziomu dla: wibracji telefonu (SC L90), głosu z telefonu (sc. 1, 5), radia Marcina (sc. 5), telefonu wewnętrznego (sc. 6), beepu EKG (sc. 12, rytm i moment milknięcia), syren przy punktach mapy (SC L1163–L1164, L1202), szelestu karteczki i szumu wentylacji (sc. 3), sygnału i poczty głosowej (T-5), automatu „Numer jest chwilowo niedostępny.” (sc. 10), trzeszczenia metalu i uderzeń liny (sc. 15, „raz, drugi”).
6. **Poziomy:** brak jakiejkolwiek skali głośności (dB/LUFS lub poziomów względnych) dla dialogu, ambientu, efektów i muzyki.
7. **Zdarzenia obrazu:** gesty i ruchy (np. „Bierze jej rękę”, SC L87; „Zasłania obiektyw”, SC L276; „Kciuk przy przycisku. Nie naciska.”, SC L828) mają w F1 i ARS tylko sekundę lub przedział; brak klatki kluczowej dla `first_frame`/`last_frame`.
8. **Napisy i teksty na ekranie:** brak czasu wejścia/wyjścia napisów T i P1–P4, pasków TV, SMS-ów, ekranów (L-10).
9. **Muzyka:** jedyna wartość czasowa to „Rosną przez 40 sekund” (U04 L39); brak punktów synchronizacji z cięciami.
10. **Liczba klatek:** fps Kling 4.0 = BRAK DANYCH w badaniach (L-04).
11. **Tolerancja i weryfikacja:** żaden dokument nie mówi, jaką odchyłkę od planu uznajemy za błąd ani jak ją mierzyć. Badania nie potwierdzają, że model trafia w zadany czas (R008 L101: dłuższe klipy to „more opportunities for missed actions, unexpected cuts, character drift, and audio problems”; relacje rzędu 4, NIEPOTWIERDZONE); dokumentacja nie zawiera parametru czasu zdarzenia ani `seed` (R003 kling L56).
- **PROPOZYCJA:** „master timeline” per scena: wiersz = zdarzenie (obraz / kwestia / dźwięk / muzyka / napis), kolumny: ID, start ms, koniec ms, klatka start/koniec (po pomiarze fps), warstwa, mówca/źródło, treść (PL dosłownie z SC; EN jako PROPOZYCJA), poziom, klip Klinga i offset w klipie, źródło (SC Lnn). Zasada: oś ms jest planem wzorcowym; precyzję zapewnia montaż i weryfikacja (transkrypcja ze znacznikami słów, porównanie z planem, tolerancja do ustalenia, powtórka klipu), nie sam model. **[TECH]**; tolerancja i tempo **[PRODUKT]**. (Ten sam kierunek opisuje ECHO-036 pkt 3.)

### L-10 Napisy ekranowe i teksty w kadrze
- **Stan:** napisy T i P1–P4 w SC są po polsku (SC L186, L289, L431, L615, L869); beaty mają je częściowo po angielsku i w kadrze (R-45); UAF zakazuje tekstu w wideo (UAF L45–L46); Kling 4.0 może sam dodać napisy, jeśli się tego nie zakaże (R002 kling L26).
- **Brakuje:** listy wszystkich tekstów na ekranie z decyzją „w klipie / w montażu”: napisy T i P, paski TV (SC L364, L593–L595, L932), SMS-y (SC L417–L418, L600–L602, L853–L854, L984–L985), nagłówek portalu (SC L813), strona tytułowa i przypisy (SC L818–L819, L877–L879, L889), krzywa „Adam” i tablica „Adam.” (SC L273, L919), wyświetlacz „Karolina” (SC L383), ekran ESA (SC L1188), ekran nawigacji gazowca (SC L1250–L1251), napisy polskie do kwestii norweskich i angielskich (SC L281, L1194).
- **PROPOZYCJA:** tabela tekstów: tekst dosłownie z SC, segment, typ (napis / grafika / tekst w scenografii), miejsce realizacji, start/koniec ms. Teksty w scenografii, które model ma wygenerować czytelnie (np. „Adam”), sprawdzać osobno; czytelność tekstu w obrazie Kling 4.0 — BRAK DANYCH w badaniach. **[PRODUKT]** (gdzie realizować), reszta **[TECH]**.

### L-11 Dźwięk w dwóch warstwach (klip vs montaż)
- **Stan:** sprzeczne reguły muzyki (R-21..R-24, R-43, R-57).
- **PROPOZYCJA:** zapisana reguła: warstwa klipu = dialog + ambient + efekty, bez muzyki i bez napisów (zakaz wpisany w każdy prompt: „no background music”, „no subtitles” — mechanizm z R002 kling L26); warstwa montażu = muzyka wg jednej mapy (U04 po ujednoliceniu z SC), lektor/głos PL, napisy. Muzyka diegetyczna (kawiarnia sc. 1, jingle T-10) — osobna decyzja. **[PRODUKT]** (ECHO-008: reguła audio należy do właściciela).

### L-12 Statyści i demografia w kadrze
- **Stan:** zasada „kobiety i mężczyźni razem” tylko dla sc. 1 (U03 L8, A08 L111–L113) i „mix płci” dla sali PSE w sc. 2 (A08 L34).
- **Brakuje:** reguły dla każdej sceny przed T0 (szpital, studio, ulice w T-7 — kolejki), w T0 (puste ulice, sala PSE z trzema kobietami) i T+8 (sc. 15: martwi mężczyźni). Model sam dobierze statystów.
- **PROPOZYCJA:** kolumna „statyści (płeć, liczba, aktywność)” w karcie sceny. **[TECH]**.

### L-13 Wstawki medialne
- **Brakuje:** decyzji o markach (TVN, TVN24, CNN, WHO — A08 L49; PLAN D15), jednego wizerunku prezenterki dla T-10 i T-1 (SC L1144), realizacji ekranów wielu kanałów (T-7) i telefonu Karoliny jako osobnego insertu (A08 L58).
- **PROPOZYCJA:** wstawki generować jako czyste kadry studia/ulicy, a paski, logotypy i ekrany telefonu dodawać w montażu (spójnie z L-10). **[PRODUKT]** (marki), **[TECH]** (realizacja).

### L-14 Głosy postaci
- **Stan:** jedynie opis akcentu Very (BP1 L108) i barwy w kilku beatach.
- **Brakuje:** arkusza głosów (wiek, barwa, tempo, akcent) i decyzji, czy używać profili głosu w Klingu.
- **Dlaczego:** Kling 4.0 przyjmuje do 3 profili głosu na zadanie (próbka 5–30 s; R002 kling L27); 4.0 Flash nie obsługuje klonowania ani głosu elementu (R002 kling L27). Czy profil z polskiej próbki daje polską mowę — BRAK DANYCH (R008 L162).
- **PROPOZYCJA:** arkusz głosów EN (do klipu) i PL (do montażu) dla każdej mówiącej postaci; przy scenach z 3+ mówcami (sc. 11: Marta, Beata; sc. 14: rzeczniczka, Aga) zaplanować podział na klipy. **[PRODUKT]** (głosy syntetyczne vs nagrane), **[TECH]**.

### L-15 Plan klipów pod zakres 3–30 s
- **Stan:** beaty ~7 s i klipy ≤ 10 s (R-29); 12 klipów sc. 1 (R-40).
- **PROPOZYCJA:** dla każdej sceny tabela klipów: ID klipu, zakres zdarzeń z master timeline (L-09), długość całkowita 3–30 s, tryb (T2V / I2V z `first_frame` / I2V z `first_frame`+`last_frame` / Omni z Elements), Elements i głosy w zadaniu, ostatnia klatka → następny klip, liczba prób. Zasada pomocnicza: ten sam kadr i ciągła akcja → jeden dłuższy klip (zamiast Extend z Flow); zmiana planu, kąta, miejsca, insert → nowy klip z klatką startową (to przeniesienie metody A/B z UAB L12–L31). **[TECH]**; wariant 4.0/4.0 Flash i rozdzielczość **[PRODUKT]**.

### L-16 Kontrola jakości po klipie
- **Stan:** checklista Flow (UIF L121–L128; BS1 L83–L84) dla sc. 1.
- **PROPOZYCJA:** checklista dla Klinga dla każdej sceny: zgodność z kartą postaci i rekwizytu, strony L/P, kto mówi i czy usta innych są zamknięte, brak muzyki i napisów, pomiar startu/końca kwestii (transkrypcja ze znacznikami słów) i porównanie z master timeline w tolerancji, ciągłość ostatniej/pierwszej klatki. **[TECH]**.

### L-17 Filtry treści i ograniczenia
- **Brakuje:** sprawdzenia, czy Kling 4.0 przyjmie: wysypkę na szyi pacjenta (sc. 4), ciała na pokładzie (sc. 15), laboratorium BSL-4 z fiolką, realne marki i instytucje (WHO, ESA, TVN). Badania RESEARCH-001..008 tego nie opisują; temat warunków komercyjnych i filtrów (ECHO-023) nie został jeszcze wykonany.
- **PROPOZYCJA:** dołączyć te sceny do testu przed pełnym wsadem. **[PRODUKT]**.

---

## 4. Tablica przenoszalności na Kling 4.0 (ECHO-037)

Podstawa: zatwierdzone badania R001/R002/R003 (`kling.md`), R005, R008. Parametry Kling 4.0 przyjęte w tej tabeli (z odnośnikiem): klip `duration` **3–30 s, liczby całkowite, domyślnie 10 s** (R003 kling L54); 4.0 Flash 3–20 s, 720p (R003 kling L49, L54); proporcje m.in. 16:9 domyślne w T2V (R003 kling L55); **klatki `first_frame` / `middle_frame` / `last_frame`** w I2V 4.0, w 4.0 Flash tylko `first_frame` (R003 kling L49); **Elements** (`image_refer` / `video_refer`, do 7 elementów, do 15 zasobów) i wejście `voice` (do 3 profili) w Omni (R003 kling L50; R002 kling L27); **dialog w cudzysłowie, w języku, w którym ma paść** (R008 L140; R001 kling L47); **9 języków mowy, bez polskiego** (status polskiego BRAK DANYCH; R002 kling L21–L22); „One speaker at a time” w przykładzie wielu mówców (R002 kling L25); muzykę i napisy model może dodać domyślnie — zakaz wpisuje się do promptu, całego audio nie da się wyłączyć (R002 kling L26); **przedłużania 4.0 w API brak („Coming Soon”)** (R003 kling L51); brak parametru `seed` (R003 kling L56); dwie drogi sterowania: oficjalny MCP z konta aplikacji i API Open Platform (R003 kling L58, L104–L114) — wybór drogi należy do właściciela (ECHO-037 pkt 4).

### 4a. Przenosi się na Kling 4.0 bez zmian (treść, nie forma)

| Treść | Dokument | Uwagi |
|---|---|---|
| Zasada stron kadru: Michał LEWA, Karolina PRAWA, bez odbicia lustrzanego | UAF L16–L19; F1 sekcja POSITIONS | regułę trzeba wpisywać w każdy prompt (patrz 4b) |
| Jeden dinozaur, Karolina bez swetra, bez obrączek i biżuterii | UAF L22–L28; UAB L4–L9; F1E | po decyzji R-07 i R-09 |
| Statyczne tło, tylko tramwaj, przechodnie, gołębie się ruszają | UAF L32–L38 | — |
| Światło sc. 1: złote, nisko z LEWEJ, ziarno, bez flar | UAF L40–L42 | — |
| Dialog po angielsku, polskie napisy i głos w montażu, nigdy tekstu w obrazie | UAF L45–L46 | w Klingu dodatkowo „no subtitles” (R002 kling L26) |
| Jedna osoba mówi naraz, pozostali z zamkniętymi ustami | UAF L47–L48; UIF L11 | zgodne z „One speaker at a time” (R002 kling L25) |
| Tempo: kwestia zaczyna się w ~0,5–1 s klipu, bez martwej ciszy na końcu | UAF L52–L58 | punkt wyjścia do osi ms (L-09) |
| Ruch subtelny, bez przesady | UAF L61–L62 | — |
| Język kamery, kadry otwierające/kluczowe/końcowe | U03 (sceny 1, 2, 3, P1, 4, 5, P2, 6, 12, 14) | po korekcie R-02, R-25, R-26, R-50 |
| Lista insertów i ich sens | U05 | po korekcie R-13, R-49..R-54 |
| Podtekst i wskazówki aktorskie | U07 | jako opis emocji w prompcie, kwestie z SC (R-60) |
| Scenografia BSL-4, PSE, OIT, studio, mapa świata | A08 sek. 1–4, 6 | po korekcie R-52, R-53 |
| Opisy akcji, blocking i kwestie EN z beatów sc. 2–12, P1–P4, wstawek, sc. 14 | BS2–BS12, BP1–BP4, BW*, BZD | po korekcie R-45, R-46, R-56, R-61 |
| Opisy twarzy, rąk, wzroku, sekund akcji w sc. 1 | F1/F1E sekcje FACE & GAZE, HANDS, BLOCKING | jako wzór szczegółowości; kwestie z SC (R-34) |
| Montaż końcowy: napisy PL, wspólny grade, mosty dźwiękowe | UIF L112–L118; AHO L214–L216 | narzędzie montażowe poza zakresem |

### 4b. Wymaga przekształcenia

| Element w materiałach | Dokument | Odpowiednik w Kling 4.0 | Podstawa |
|---|---|---|---|
| Beaty ~7 s i klipy ≤ 10 s (Flow), 8 s (Veo) | BS*, BP*, BZD; UIF L10; UAF L8 | klipy 3–30 s (całkowite), kilka beatów w jednym klipie przy tym samym kadrze; ujęcia < 3 s cięte z dłuższego klipu w montażu | R003 kling L54 |
| „Save frame” → „Start Image”, screenshot ostatniej klatki (Win+Shift+S) | UAB L20–L27; UIF L58–L73 | ostatnia klatka klipu A jako `first_frame` klipu B; dla zamknięcia ujęcia także `last_frame` (tylko 4.0, nie Flash) | R003 kling L49 |
| Entity / „Postacie” w panelu Flow | UIF L19–L20, L35–L36; UAB L25 | Elements (`advanced-custom-elements`, `image_refer` / `video_refer`) w zadaniu Omni; do 7 elementów, do 15 zasobów | R003 kling L50 |
| Głos postaci (brak w Flow) | — | wejście `voice` z `voice_id`, do 3 profili; 4.0 Flash bez klonowania | R002 kling L27 |
| „Instrukcje dla agenta” (stałe zasady wklejane raz) | UAF L1–L5; BS1 L3–L4 | brak odpowiednika — blok stałych zasad w każdym prompcie (UVK L34 mówi to samo) | UVK L34; R003 kling L48 (prompt jest jedynym miejscem na zasady) |
| Extend +7 s w SceneBuilder (metoda A) | UAB L14–L18; UIF L79–L86 | jeden klip do 30 s albo cięcia z `first_frame`; przedłużania 4.0 w API brak | R003 kling L51 |
| „4x warianty” w jednym generowaniu | UIF L25 | osobne zadania; bez `seed` — powtarzalności nie ma | R003 kling L56 |
| Zakaz muzyki z panelu agenta | UAF L50 | zdanie „no background music” w każdym prompcie + kontrola pliku (relacje o muzyce mimo zakazu) | R002 kling L26; R008 L97 |
| Napis „ZERO” w CLIP 0 i napisy T/P w kadrze | F1 L188; C00 L4; BP1 L3 | „no subtitles, no on-screen text” w prompcie; tytuł i napisy w montażu | R002 kling L26 |
| Kwestie norweskie i polskie Very | SC L281, L513–L520, L711–L756, L900–L901; BP2 L26; BP3 L21 | norweski i polski poza listą 9 języków; do decyzji: EN z akcentem, mowa bez ruchu ust i głos w montażu, albo test | R002 kling L21–L22 |
| Dwie osoby mówiące w jednym klipie (F1 CLIP 5) vs „jedna osoba na klip” | F1 L1131; UIF L11 | dopuszczalne kilka kwestii kolejno w jednym klipie (jedna osoba naraz), do decyzji | R002 kling L25 |
| Rozpiska sekundowa | ARS | master timeline w ms (L-09); klatki po pomiarze fps (BRAK DANYCH) | R003 kling L54; L-04 |
| Szablon promptu Flow (meta, identity lock, positions, look, background, light, camera, face, hands, legs, blocking, audio, negative) | F1 | szablon promptu Kling z sekcją `[Audio]` (kto mówi co, ambient, muzyka, efekty) | R002 kling L19 |

### 4c. Tylko Flow/Veo (nie przenosi się)

| Element | Dokument | Powód |
|---|---|---|
| Panel „Instrukcje dla agenta” w Flow | UAF L1–L5 | funkcja interfejsu Flow |
| SceneBuilder, „Dodaj do sceny/Filmu”, Extend +7 s, łańcuch do ~148 s | UIF L79–L86, L106–L110; UAB L14–L18, L34–L44 | funkcje Flow/Veo; Kling 4.0 przedłużania nie ma (R003 kling L51) |
| Ograniczenia Omni Flash (brak Extend, 10 s) i spór o pierwszą klatkę w Omni Flash | UAB L34–L41; UVK L9 | dotyczy Google, nie Klinga (R-31) |
| Throttling Flow („system zajęty”), plan Google AI Pro | UIF L22–L23; AHO L185, L218 | dotyczy Google |
| Długości 4/6/8/10 s, „do not exceed 10 s” | UIF L24; F1 każdy CLIP „Duration” | limit Flow/Veo (R-29) |
| Tabela i wnioski porównania Veo vs Kling 2.6/3.0 (cena, extend, 10 s) | UVK L5–L39 | wersje nieaktualne; ECHO-027 (bez rankingu) |
| Wskazówki „jeśli Veo 3 pisze zajęty — Fast/Flash” | UIF L22–L23 | dotyczy Google |
| Ograniczenie Veo dotyczące twarzy realnych osób | AHO L192 | dotyczy Veo; dla Klinga — L-17 |

---

## 5. Decyzje wymagane od właściciela (tylko pytania)

Zasada: decyzje kanoniczne i produktowe są tu wyłącznie pytaniami; raport ich nie rozstrzyga (G3, ECHO-027). Kolejność: najpierw te, które blokują wsad Sceny 1 i arkusze postaci.

| # | Pytanie | Typ | Rozbieżności/luki |
|---|---|---|---|
| Q1 | Jakie włosy (kolor, długość, fryzura) ma Karolina w całym E01: jasne (A02, beaty sc. 9–10) czy ciemnobrązowe do ramion (Flow, F1, handoff)? | KANON | R-07, L-01 |
| Q2 | Czy dinozaur na swetrze Michała ma okulary (SC L73) i jaki ma kolor? | KANON | R-09 |
| Q3 | Która wersja Sceny 1 jest bazą do przebudowy pod Kling 4.0: Clip00–11, beaty BS1, F1 (CLIP 0–6), czy nowy podział z SC? | PRODUKT | R-34, R-38, R-40 |
| Q4 | Czy reguła audio to „dwie warstwy”: w klipie dialog + ambient + efekty bez muzyki i bez napisów, a muzyka (wg mapy U04) w montażu? Czy dopuszczamy muzykę diegetyczną (kawiarnia, jingle TV) w klipie? | PRODUKT | R-21, R-22, R-43, R-57, L-11 |
| Q5 | Jaka strategia dialogów w Klingu: EN w klipie + polski głos w montażu, próba polskiego wprost (status BRAK DANYCH), czy mowa bez ruchu ust i głos w montażu? | PRODUKT | L-05 (PLAN D3) |
| Q6 | W jakim języku w klipie mają paść kwestie norweskie (Vera, Aga) i polskie kwestie Very w P1? | KANON | R-46, R-47 (PLAN D11) |
| Q7 | Czy w jednym klipie Klinga może mówić kilka osób kolejno (jedna naraz), czy zostaje zasada „jedna osoba na klip”? | PRODUKT | R-35 |
| Q8 | Czy wsad ma realizować ECHO-020 (widz wie od E01, że Vera jest matką Agi) — np. przez widoczne podobieństwo Very i Agi — skoro A02 i beaty zakładają, że widz nie wie? | KANON | R-48 |
| Q9 | Która kolejność obowiązuje na początku odcinka: sc. 2 → P1 → sc. 3 (SC) czy sc. 2 → sc. 3 → P1 (U03, U06, A01)? | KANON | R-02 |
| Q10 | Jak kończy się odcinek: wg SC (Aga z „To niemożliwe”, Vera, czerń, sc. 15) czy wg noty produkcyjnej (trzy kadry, Vera ostatnia)? Czy Marta ma w sc. 14 teczkę/zdjęcie Piotra (nota SC L26–L27)? | KANON | R-26, R-28 |
| Q11 | Jaki jest docelowy metraż E01 (rozpiska 52:15 jest błędem rachunkowym; suma SC 60,5 min) i czy sc. 15 się w nim mieści? | PRODUKT | R-14 (AN1 D-09) |
| Q12 | Jaki rytm i czas ma montaż Zero Day (3–4 s / 5 s / ~7 s na ujęcie; 104 s vs 4 min) i jak kończy się muzyka (cisza / motyw główny 4–5 s / urwany smyczek)? | PRODUKT | R-24, R-25 |
| Q13 | Jaki typ i czas mają oba czarne ekrany sc. 14 (cięcie czy fade; ile ms)? | PRODUKT | R-27 |
| Q14 | Gdzie realizujemy napisy T, P1–P4, paski, SMS-y i ekrany: w montażu czy w obrazie? Po polsku? | PRODUKT | R-45, L-10 |
| Q15 | Jaki strój i wygląd ma Marta (bluza PSE / marynarka / „mundur”) i Vera w każdej epoce? | KANON | R-11, R-12 |
| Q16 | Sweter w sc. 10 i 14: krzesło czy fotel; „pokój” czy „mieszkanie” Karoliny? | KANON | R-13 |
| Q17 | Czy kolega z PSE w sc. 11 nadal ma się nazywać „Marek” (zmiana imienia = zmiana kwestii)? | KANON | R-59 |
| Q18 | Jaką tolerancję czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL/EN przyjmujemy do osi? | PRODUKT | L-09, R-18 |
| Q19 | Wariant i rozdzielczość: Kling 4.0 (do 30 s, first+last frame, głosy) czy 4.0 Flash (do 20 s, 720p, tylko first frame, bez głosów); 1080p czy inna — oraz budżet prób? | PRODUKT | R-29, R-33, L-04 (ECHO-027: wybór należy do właściciela) |
| Q20 | Czy przed pełnym wsadem robimy test scen ryzykownych dla filtrów (wysypka, ciała w sc. 15, marki)? | PRODUKT | L-17 |

---

## 6. Rekomendowany zakres rozbudowy wsadu dla Kling 4.0 (PROPOZYCJA)

Zakres jest propozycją do akceptacji; nie wybiera narzędzia ani wariantu (ECHO-027 — Kling 4.0 jest wskazany przez właściciela w ECHO-037, wybór 4.0/4.0 Flash i drogi MCP/API zostaje przy właścicielu). Wsad nie zmienia scenariusza: kwestie PL dosłownie z SC, EN jako PROPOZYCJA (G2).

**Pakiet wspólny (raz na odcinek):**
1. **Karta stałych zasad dla Klinga** — przekształcona z UAF (4a/4b): strony L/P, wygląd, tło, światło, jedna osoba naraz, „no background music, no subtitles, no on-screen text”, dialog EN w cudzysłowie, tempo startu kwestii. Wklejana do każdego promptu. [TECH, po Q1, Q2, Q4]
2. **Arkusz postaci i Elements** (L-01) z obrazami referencyjnymi do zatwierdzenia i arkuszem głosów (L-14). [KANON: Q1, Q2, Q8, Q15]
3. **Rejestr lokacji** (L-02) i **tabela palety/światła na osi T** (L-03). [TECH]
4. **Rejestr rekwizytów i tekstów ekranowych** (L-06, L-10). [TECH, po Q14, Q16]
5. **Tabela kwestii PL ↔ EN** dla 23 segmentów (L-05). [PRODUKT: Q5, Q6]
6. **Reguła dźwięku w dwóch warstwach i jedna mapa muzyczna** (L-11). [PRODUKT: Q4, Q12]
7. **Spis przejść w kolejności SC** z czasami w ms (L-08). [KANON: Q9, Q10; PRODUKT: Q13]

**Pakiet per scena (zaczynając od Sceny 1, temat ZERO-PROD-002):**
8. **Master timeline w ms** (L-09): obraz, kwestie, dźwięk, muzyka, napisy; ze źródłem w SC dla każdego wiersza.
9. **Plan klipów 3–30 s** (L-15) z trybem (T2V / I2V `first_frame` / `first_frame`+`last_frame` / Omni + Elements), ciągłością klatek i liczbą prób.
10. **Prompty EN** zbudowane z karty zasad + akcji z beatów (po korekcie rozbieżności) + sekcji audio.
11. **Checklista QA i procedura weryfikacji** (L-16): transkrypcja ze znacznikami słów, pomiar względem osi ms, tolerancja (Q18), powtórka klipu.

**Uzupełnienia treści (tylko z SC):** beaty sc. 13 i sc. 15 (L-07), Clip10 i kwestie Marty w sc. 1 (R-36, R-37), usunięcie dopisanego dialogu z T-7 (R-56), poprawa tekstów ekranowych zgodnie z SC (R-19, R-49, R-54).

**Czego wsad nie powinien przejmować z materiałów bez decyzji:** wieków i napisów z U06/A01/A08 (R-03..R-05), metrażu 52:15 (R-14), F1 jako źródła kwestii (R-34), funkcji tylko Flow/Veo (4c), wniosków rankingowych z UVK (ECHO-027).

Kolejność pracy (PROPOZYCJA): decyzje Q1–Q8 → pakiet wspólny 1–2 → Scena 1 (8–11) jako próba → pozostałe sceny w kolejności SC.

<!-- DALEJ -->


---

## 7. Kontrola zakresu i niezmienności (S-A14)

- **Pliki zmienione przez Operatora:** wyłącznie `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` i `tabela_rozbieznosci.md` (oba nowe, z allowlisty). Pomocnicze skrypty kontroli cytatów i listy hashy leżą w katalogu roboczym sesji (scratchpad), poza repozytorium.
- **Hashe wejść A, B i `scenariusze/`:** 75 plików policzonych `sha256sum` przed pracą i po pracy — listy identyczne (`diff` bez różnic). Dotyczy 10 plików z uploadu, wszystkich `.md` archiwum (`ZERO_DO_PRZENIESIENIA/`, `ZERO_E01_produkcja/`, `ZERO_produkcja_flow/`) i trzech scenariuszy + `MANIFEST.sha256`.
- **Pliki repozytorium w `docs/` i `autobot/`:** `git diff --stat` po pracy pusty (żaden śledzony plik nie zmieniony). Hashe plików czytanych pomocniczo (stan po pracy): AN1 `raport.md` `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839`, AN1 `tabela_scen.md` `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65`, R001 `kling.md` `acfa1275f3c927908d6946a81309f452072584132df7e948fbf01ba9d3d019f0`, R002 `kling.md` `a6742ebf2a36c0dab9eea06cadfe5cf6cc31a5ff0e0f843cf3eba3e509ca2671`, R003 `kling.md` `7f0058f7e38511cad68e53d2f349c00cac4f726bc8773c7e27d0e170a69ca670`, R005 `zestawienie_zbiorcze.md` `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2`, R008 `omni_vs_kling.md` `d5f4a5b558c94a9e1d3b5860fd7700b913fa5650c1160679509b5dd1940afbc3`, `autobot/DECYZJE.md` `2fcf6e47cc3f0cb1aa7d8b8345cae4a860616e2c0cc7ad32ad8d2e3f969d3866`, `PLAN_WDROZENIA_ZERO.md` `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171`.
- **Inne nieśledzone pliki w repozytorium:** `git status` pokazuje też katalog `docs/produkcja/` — nie został utworzony ani zmieniony przez tego Operatora (inny temat w puli); nie był czytany.
- **Sieć i sekrety:** brak odczytów sieci; brak kluczy i sekretów w zapisach.
- **Skrypty z archiwum:** żaden nie był uruchamiany.
- **Ranking i wybór narzędzia:** raport nie zawiera rankingu ani rekomendacji wyboru narzędzia lub wariantu (ECHO-027); wybór 4.0/4.0 Flash, rozdzielczości i drogi MCP/API jest pytaniem Q19 i ECHO-037 pkt 4. Fragmenty UVK z wnioskami typu „wygrywa” są opisane wyłącznie jako treść źródła (nieaktualnego).
- **Git:** brak poleceń zmieniających stan (commit, push, add).

---

## 8. Niezgodność śladu tożsamości tematu (PF-2, PF-3; poza allowlistą — tylko odnotowanie)

Właściciel: „Nie dla Seedance, tylko dla Kling mowilem.” (`autobot/DECYZJE.md` L43, ECHO-037). Narzędziem docelowym tego tematu jest **Kling 4.0**. Ślad tematu w plikach procesu jest z tym niezgodny w jednym miejscu, którego Operator **nie może poprawić** (plik poza allowlistą; G1/G6):

| Plik i linia | Cytat (dosłownie) | Stan wymagany przez ECHO-037 | Kto poprawia |
|---|---|---|---|
| `autobot/REJESTR_TEMATOW.md` L9, kolumna GOAL | `luki i propozycje rozbudowy; przenoszalnosc na Seedance` | „przenoszalność na Kling 4.0 (ECHO-037)” | Orkiestrator |
| `autobot/REJESTR_TEMATOW.md` L9, kolumna Stan | `pytanie 12 (zakres wsadu dla Seedance) czeka na raport` | pytanie 12 rozstrzygnięte jako wariant B dla Klinga (ECHO-037 pkt 3) | Orkiestrator |

Pliki zgodne z ECHO-037 (sprawdzone): zlecenie `autobot/zlecenia/ZERO-ANALIZA-003-produkcja-e01-spojnosc.md` L3 (`docelowym narzedziem jest Kling, nie Seedance`), scenariusz S-A13 w `autobot/SCENARIUSZE.md` L120 (`przenoszalnosc na Kling 4.0, sprostowanie ECHO-037`), ten raport (sekcja 4 i tytuł). Wpis ECHO-035 (`DECYZJE.md` L41) nadal mówi o Seedance, ale jest wprost sprostowany przez ECHO-037 — to zapis historyczny decyzji, nie błąd śladu; nie wymaga zmiany.

Wskazanie dla Evaluatora (checklista 9): niezgodność rejestru L9 jest **otwarta** i powinna być odnotowana jako niezgodność śladu, niezależnie od tego, że plik leży poza allowlistą tego tematu. Stan rejestru w chwili tej rundy: SHA-256 `autobot/REJESTR_TEMATOW.md` = `3857e831e460b46268243a6943aa2d314970eae8c554ac0db7d746f40cd0e85f` (niezmieniony przez Operatora).
