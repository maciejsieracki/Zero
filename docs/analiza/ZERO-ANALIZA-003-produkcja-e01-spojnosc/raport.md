# ZERO-ANALIZA-003 — spójność i kompletność materiałów produkcyjnych E01 względem scenariusza E01 (wsad dla Seedance 2.5)

**GOAL (dosłownie ze zlecenia, z adnotacją ECHO-048):** Istnieje zweryfikowany raport spojnosci i kompletnosci materialow produkcyjnych E01 (dokumenty wgrane przez wlasciciela i z archiwum) wzgledem aktualnego scenariusza E01 i decyzji wlasciciela: rozbieznosci z cytatami, luki potrzebne do wsadu dla modelu wideo, podzial na to, co przenosi sie na Seedance 2.5, a co jest tylko dla Flow/Veo lub Klinga, oraz PROPOZYCJE rozbudowy — bez zmiany jakiegokolwiek dokumentu zrodlowego.

Data: 2026-12-05. Rola: Operator. Zakres poprawek tej wersji (tylko wskazane miejsca): (1) ponowny odczyt trzech plików kopii roboczej archiwum, które w poprzedniej wersji raportu miały 0 B, a po naprawie kopii mają treść: `ZERO_VEO3_E01_Scena1_ENG_v4.md` (V4, 21882 B, SHA-256 `6704b01f…`), `ZERO_E01_S1_Clip10.md` (C10, 282 B, `adb0bac3…`) i `ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` (kopia UIF w archiwum, 8295 B, `2ccc9273…`); przeliczono od nowa R-36, R-37, R-38 i R-39 (R-37 i R-39 nie potwierdziły się na pełnych plikach i są wycofane; numeracja pozostaje bez zmian), wiersze inwentarza tych plików, luki L-05, L-07, L-09 i L-15, pytanie Q3 oraz odnośniki w tabeli 1.6 i w sekcjach 4 i 6; (2) R-34: poprawiona reprodukcja wyszukiwania słowa „class”; (3) hash pliku `autobot/DECYZJE.md` nie jest wpisywany (plik jest dopisywany w trakcie pracy), a jego wpisy są cytowane po identyfikatorach ECHO-nnn. Treść pozostałych rozbieżności, tablica przenoszalności (Seedance 2.5, ECHO-048, 16A) i zakres rozbudowy bez zmian merytorycznych. Tryb: tylko odczyt. Żaden plik wejściowy (uploads, archiwum, `scenariusze/`, `docs/`) nie został zmieniony; żaden skrypt z archiwum nie był uruchamiany; brak odczytów sieci.

Narzędzie docelowe: **Seedance 2.5** (ECHO-048, 16A; `autobot/DECYZJE.md`): prompt po angielsku, klip 4–30 s, do 30 obrazów referencyjnych, 24 fps (1000 ms / 24 = 41,667 ms na klatkę); polski głos powstaje poza modelem (wytyczna zlecenia; wybór usługi głosowej nie jest rozstrzygnięty — wpis ECHO-048: „zakres mowy/dzwieku … NIE jest decyzja”). Kling zostaje w raporcie wyłącznie jako historyczne źródło w wejściach (porównanie UVK dotyczy Kling 2.6/3.0). Twierdzenia o Seedance pochodzą wyłącznie z zatwierdzonych badań (R001, R002, R003 — pliki `seedance.md` — oraz R005) albo z ECHO-048; czego tam nie ma, oznaczono BRAK DANYCH lub PROPOZYCJA. Raport nie wybiera wariantu (2.5 albo 2.5 flash), rozdzielczości ani drogi dostępu (ECHO-027) — to pytania w sekcji 5.

**Hierarchia przy sprzeczności (zlecenie):** scenariusz E01 (rząd 1) > decyzje właściciela ECHO > dokumenty produkcyjne (rząd 4). Rozbieżności nie są rozstrzygane — zapisane są obie wersje, a decyzja należy do właściciela (G3).

**Konwencja cytatów.** `SC L123` = linia pliku `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md`; `U05 L14` = linia pliku z tabeli 1 (skrót w kolumnie „ID”). Cytat w odwrotnych apostrofach jest dosłownym fragmentem jednej linii (skopiowanym z wyniku `cat -n`/`grep -n`). Badania: `R001 seedance L18` = `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/seedance.md`, linia 18; analogicznie `R002 seedance` = `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/seedance.md`, `R003 seedance` = `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/seedance.md`, `R005` = `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md`. `AN1` = `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md`. `DECYZJE.md` ECHO-nnn = wpis o tym identyfikatorze w `autobot/DECYZJE.md` (cytowany po identyfikatorze, nie po numerze linii, bo plik jest dopisywany).

**Konwencja propozycji.** Każde nowe brzmienie, uzupełnienie, wariant i zakres to **PROPOZYCJA** (ECHO-003, G2, G3). Przy każdej propozycji jest oznaczenie **[KANON]** (wymaga decyzji kanonicznej właściciela), **[PRODUKT]** (decyzja produktowa/kosztowa właściciela) albo **[TECH]** (porządek techniczny, bez zmiany treści).

**Skala wag (wpływ na generowanie klipu):** **KRYTYCZNA** — wsad wygeneruje niezgodną z kanonem postać, kwestię albo zdarzenie w wielu klipach; **WYSOKA** — błąd widoczny w obrazie, dźwięku lub tekście na ekranie albo błędny plan klipów/czasu; **ŚREDNIA** — ciągłość, charakteryzacja, warstwa montażowa; **NISKA** — dokumentacja, sformułowania, pochodzenie pliku.

Pełna tabela rozbieżności: `tabela_rozbieznosci.md` (identyfikatory R-nn). W raporcie (sekcja 2) są te same pozycje z cytatami i krótkim komentarzem.

### Słownik skrótów i oznaczeń

| Skrót | Znaczenie |
|---|---|
| SC, MF | scenariusz E01 `_rev` (rząd 1); manifest hashy `scenariusze/MANIFEST.sha256` |
| U03, U04, U05, U06, U07 | pliki wgrane przez właściciela: opisy wizualne scen, dźwięk i muzyka, inserty, przejścia scen, podtekst dialogowy |
| UIF, UAF, UKS, UAB, UVK | pliki wgrane: instrukcja Flow dla sc. 1 (ciągłość klatek), stałe instrukcje dla Agenta Flow, konsultacja scenariuszowa, metoda A/B montażu, porównanie Veo vs Kling |
| A01, A02, A08 | archiwum: nota reżyserska, charakterystyki postaci, noty techniczne |
| ARS, ADR, ARP, AHO | archiwum: rozpiska sekundowa, log decyzji rewizyjnych, raport repercusji spójności, handoff |
| BS1–BS12, BP1–BP4, BW10, BW7, BW5, BW1, BZD | pliki beatów: sceny 1–12, bloki przeszłości P1–P4, wstawki T-10, T-7, T-5, T-1, scena 14 (Zero Day) |
| C00–C11 | klipy Sceny 1 (`ZERO_E01_S1_Clip00.md` … `Clip11.md`) |
| F1, F1E, V4 | prompty Veo Sceny 1: pełny oryginał (F1), wersja z utwardzeniem (F1E), plik „v4” (V4; wskazany jako aktywny przez ADR i AHO) |
| AN1 | raport ANALIZA-001; jego identyfikatory D-nn, N-nn, E01-nn odsyłają do pozycji w tym raporcie |
| R-nn, L-nn, Qn | rozbieżność, luka i pytanie do właściciela w tym raporcie |
| R001, R002, R003, R005 | zatwierdzone badania, patrz konwencja cytatów |
| ECHO-nnn | decyzja właściciela zapisana w `autobot/DECYZJE.md` |
| G1–G3 | granice nienaruszalne z `autobot/WYBORY_TRWALE.md` (G1: pliki `scenariusze/` bez zmian; G2: dialogi bez samowolnych zmian; G3: kanon rozstrzyga właściciel) |
| PLAN Dn | decyzja Dn z listy D1–D16 w `PLAN_WDROZENIA_ZERO.md` |
| P1–P4 | bloki przeszłości w scenariuszu E01 |
| T0, T-n, T+n | dzień Zero Day oraz n dni przed nim i po nim (oznaczenia ze scenariusza) |
| PSE | Polskie Sieci Elektroenergetyczne (centrum dyspozytorskie w scenariuszu) |
| OIT, BSL-4, ESA, WHO, UW | oddział intensywnej terapii; laboratorium najwyższego poziomu bezpieczeństwa biologicznego; Europejska Agencja Kosmiczna; Światowa Organizacja Zdrowia; Uniwersytet Warszawski |
| TVN, TVN24, CNN | realne stacje telewizyjne wymienione w scenariuszu i materiałach (PLAN D15) |
| LNG | skroplony gaz ziemny (gazowiec w sc. 15) |
| EKG, SMS | elektrokardiogram; krótka wiadomość tekstowa |
| HYV-1, ADAM-1 | nazwa kliniczna wirusa Y wg scenariusza; stara nazwa wirusa w materiałach (R-53) |
| Flow, Veo, Omni Flash | Google Flow (aplikacja do wideo); Google Veo 3.1; Gemini Omni 1.2 Flash |
| SceneBuilder, Extend, Save frame, Start Image, Entity | funkcje interfejsu Flow opisane w UIF i UAB |
| Seedance 2.5, 2.5 flash | model wideo ByteDance i jego wariant tańszy (maks. 720p) wg R001, R003 |
| T2V, I2V | tekst-do-wideo, obraz-do-wideo (klatka startowa) |
| `first_frame`, `last_frame`, `reference_image`, `reference_video`, `reference_audio`, `generate_audio`, `ratio`, `seed`, `return_last_frame`, `asset://` | parametry API Seedance wg R003 seedance (role obrazów i wideo, audio, proporcje, ziarno losowania, zwrot ostatniej klatki, zasoby wirtualnych postaci) |
| API, MCP | interfejs programistyczny; protokół serwerów narzędzi (Model Context Protocol) |
| BGM | muzyka tła (background music) |
| EN, PL | angielski, polski |
| L/P | lewa i prawa strona kadru |
| ms, fps, dB, LUFS | milisekunda; klatki na sekundę; jednostki głośności |
| grade, CapCut | korekcja barwna; program montażowy wymieniony w PLAN D12 |
| BEAT, CLIP | jednostki podziału scen w plikach beatów i promptów (beaty ok. 7 s) |
| DISSOLVE, SMASH CUT, CUT | nazwy typów przejść montażowych użyte w U06 |
| BS*, BP*, BW*, C* | wszystkie pliki danej rodziny (beaty scen, beaty bloków, beaty wstawek, klipy) |
| AN1T, DEC, PLAN, RK1–RK3, R008 | identyfikatory wierszy w tabeli 1.5 |
| A5 | punkt A5 w konsultacji scenariuszowej UKS (wiek Very i Agi) |
| E01, E02, E03 | odcinki serialu: ADAM, EWA, ARES |
| ANALIZA-001, RESEARCH-001..008, ZERO-BAZA-001 | identyfikatory tematów procesu: analiza E01, badania dostawców wideo, import scenariuszy |
| B0–B7, U1–U4 | numeracja proponowanych beatów sc. 13 i ujęć sc. 15 w L-07 |
| S11, S12, S13 | skróty scen 11–13 użyte w L-08 (jak w U06) |
| BACKGROUND LOCK, SCENE CONSTANTS, FACE & GAZE, HANDS, BLOCKING, POSITIONS | nazwy sekcji szablonu promptu w F1 |
| ARES IV | nazwa misji kosmicznej w scenariuszu |
| BRAK DANYCH | brak informacji w zatwierdzonych badaniach (nie oznacza „nie”) |
| ID, QA, TV, URL, USD, SHA-256 | identyfikator; kontrola jakości; telewizja; adres internetowy; dolar amerykański; suma kontrolna pliku |
| AI Pro | nazwa planu subskrypcji Google (UIF, AHO) |

---

## 1. Inwentarz wejść (z SHA-256 i oceną)

SHA-256 policzone `sha256sum` 2026-12-05 przed pracą i po pracy (sekcja 7); wartości w tabelach 1.1–1.4 i 1.5 (poza DEC) zgadzają się z bieżącymi plikami. Kopia robocza archiwum użyta w poprzedniej wersji raportu miała trzy pliki o rozmiarze 0 B (V4, C10 i kopia UIF); została naprawiona, a trzy pliki odczytano ponownie (V4 21882 B, C10 282 B, UIF 8295 B). „Data/wersja”: data z treści pliku, jeśli jest; w przeciwnym razie data pliku w archiwum (mtime po rozpakowaniu, orientacyjnie). Wynik: **zgodny** / **z rozbieżnościami** / **nieaktualny** (zawiera stan sprzed rewizji kanonu albo dotyczy narzędzi/wersji, które nie są już bieżące). Numery R-nn w kolumnie Wynik (tabele 1.2–1.4) wskazują rozbieżności z sekcji 2, w których dany dokument występuje: w cytacie z numerem linii, w tytule albo w komentarzu (R-37 i R-39 są wycofane — sekcja 2 — więc nie występują w tej kolumnie). SC jest punktem odniesienia i występuje w większości pozycji, więc nie ma listy. Brak sc. 15 w dokumentach opisuje R-01 oraz tabela 1.6.

Ścieżki bazowe: `U/` = `/root/.claude/uploads/3337db06-529b-5b00-81d6-a0a7013a451d/`; `A/` = `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/`.

### 1.1 Rząd 1 — scenariusz (punkt odniesienia)

| ID | Plik | Rola | Wersja | SHA-256 | Wynik |
|---|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (1263 linie) | scenariusz E01, rząd 1 | import ZERO-BAZA-001 | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` | punkt odniesienia; hash zgodny z `scenariusze/MANIFEST.sha256` (wiersz `b0264c95…  ZERO_mini_serial_E01_ADAM_rev.md`); identyczny z kopią w archiwum `A/ZERO_mini_serial_E01_ADAM_rev.md` |
| MF | `scenariusze/MANIFEST.sha256` | manifest hashy | — | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` | zgodny (hash SC się zgadza) |

### 1.2 Wejścia A — wgrane przez właściciela 2026-11-28

| ID | Plik (`U/`) | Rola | Data/wersja | SHA-256 | Wynik |
|---|---|---|---|---|---|
| U03 | `4582ead6-03_opisy_wizualne_scen.md` | język kamery: kadr otwierający/kluczowy/ostatni (sceny 1, 2, 3, P1, 4, 5, P2, 6, wstawki ogólnie, 12, 14) | brak daty; identyczny z `A/ZERO_E01_produkcja/03_opisy_wizualne_scen.md` (ten sam hash) | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` | z rozbieżnościami (R-02, R-24, R-25, R-26, R-44, R-50, R-67) |
| U04 | `8d6c4388-04_dzwiek_i_muzyka.md` | filozofia dźwięku, mapa muzyczna, sound design | jw., identyczny z `A/…/04_dzwiek_i_muzyka.md` | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` | z rozbieżnościami (R-21, R-22, R-24, R-43, R-55, R-57) |
| U05 | `d029e8a1-05_inserty_closeup.md` | inserty rekwizytów, lista ciągłości | jw., identyczny z `A/…/05_inserty_closeup.md` | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` | z rozbieżnościami, częściowo nieaktualny (R-13, R-28, R-49, R-50, R-51, R-53, R-54, R-64) |
| U06 | `4f2b6ba0-06_przejscia_scen.md` | lista przejść między scenami | jw., identyczny z `A/…/06_przejscia_scen.md` | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` | nieaktualny (stare napisy P2/P3, stara kolejność, brak sc. 15: R-01, R-02, R-03, R-04, R-27, R-64, R-65, R-66) |
| U07 | `758ebb13-07_podtekst_dialogowy.md` | podtekst kwestii dla aktorów | jw., identyczny z `A/…/07_podtekst_dialogowy.md` | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` | z rozbieżnościami drobnymi (R-59, R-60) |
| UIF | `9db824e4-ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` | instrukcja krok po kroku: Scena 1 we Flow, ciągłość klatek | brak daty; kopia w archiwum `A/ZERO_produkcja_flow/ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` (128 l., 8295 B) ma ten sam SHA-256 co upload | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` | z rozbieżnościami; narzędziowo tylko Flow (R-29, R-30, R-34, R-35, R-38, R-40, R-41) |
| UAF | `ee92a910-ZERO_instrukcje_dla_agenta_Flow.md` | stałe zasady dla Agenta Flow (postacie, L/P, wygląd, tło, światło, dialog EN, bez muzyki, tempo) | jw., identyczny z `A/ZERO_produkcja_flow/…` | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` | z rozbieżnościami (R-07, R-08, R-09, R-21, R-29, R-41, R-43, R-45, R-57) |
| UKS | `85b2d98d-ZERO_konsultacja_scenariuszowa.md` | konsultacja A–D dla E01–E03 | jw., identyczny z `A/ZERO_produkcja_flow/…` | `147a2ac66f5d212b2672840b6266b483e2ac4d85af1a06bf7de44550de89ab22` | nieaktualny dla E01 (R-03, R-63) |
| UAB | `949ae02c-ZERO_metoda_AB_montaz.md` | metoda A (Extend) / B (Save frame → Start Image) | jw., identyczny | `adfc08d896d22cdfdabe9bb949dd6db80febb4c5ee871270e39e75ed2bdd46c4` | narzędziowo tylko Flow/Veo/Omni Flash; z rozbieżnościami (R-29, R-31) |
| UVK | `618926d1-ZERO_porownanie_Veo_vs_Kling.md` | porównanie Veo 3.1 vs Kling 2.6/3.0 | „(2026)”; identyczny | `4159997a99842772df9f75af5bc242c183e74cd6fcc04515ae58f92653e71b2b` | nieaktualny (R-29, R-30, R-31, R-32, R-33) |

Uwaga: każdy z dziesięciu plików wgranych jest bajtowo identyczny z kopią w archiwum (porównanie SHA-256), także UIF po naprawie kopii roboczej archiwum.

### 1.3 Wejścia B — archiwum (kopia rozpakowana, tylko odczyt)

| ID | Plik (`A/`) | Rola | Data/wersja | SHA-256 | Wynik |
|---|---|---|---|---|---|
| A01 | `ZERO_E01_produkcja/01_nota_rezyserska.md` | nota reżyserska produkcyjna (język wizualny, palety, wyzwalacze bloków, kadr końcowy) | mtime 2026-06-09 | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` | nieaktualny w wiekach i kolejności (R-02, R-05, R-22, R-26, R-58, R-64) |
| A02 | `ZERO_E01_produkcja/02_charakterystyki_postaci.md` | wygląd i pierwsze wejście postaci | mtime 2026-06-09 | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` | z rozbieżnościami (R-06, R-07, R-08, R-10, R-11, R-12, R-48) |
| A08 | `ZERO_E01_produkcja/08_noty_techniczne.md` | scenografia, ewolucja sali PSE, wstawki, OIT, kostiumy epok, mapa świata | mtime 2026-06-09 | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` | nieaktualny (R-05, R-06, R-12, R-22, R-25, R-44, R-52, R-53, R-64, R-67) |
| ARS | `ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` (1581 l.) | rozpiska sekundowa całego E01 (22 sekwencje) | „Data opracowania: 2026-06-07”; podstawa: `ZERO_mini_serial_E01_ADAM.md` (nie `_rev`) | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` | z rozbieżnościami, w tym błędy rachunkowe (R-01, R-02, R-03, R-13, R-14, R-15, R-16, R-17, R-18, R-19, R-20, R-25, R-27, R-40) |
| ADR | `ZERO_produkcja_flow/ZERO_decyzje_rewizja.md` | log decyzji rewizyjnych (wirus Y, „Adam” jako kryptonim, oś Very/Agi) | mtime 2026-06-09 | `97e2508fd3298463ffd8056977514e5ec454e5590a9ff9552e6bab4663f08b33` | zgodny z SC w punktach E01 (napisy P2/P3: R-03, R-05; wirus Y: R-53); wskazuje V4 jako aktywny plik promptów (L75; R-38); metraż „~52 min” (R-14) |
| ARP | `ZERO_produkcja_flow/ZERO_repercusje_spojnosc.md` | raport, co poprawić po rewizji kanonu | „Data analizy: 2026-06-07” | `c7118df06c8342d183a03b8d7a79532803119026beb21c9202badcd9cfcde13c` | nieaktualny (R-64) |
| AHO | `ZERO_HANDOFF_przekazanie.md` (katalog nadrzędny) | handoff (stan na 8 czerwca 2026) | „Stan na: 8 czerwca 2026” | `0d9740dd31f397275576f4acc1b0f5a0659ae1baa727716745fc6f1d5a3040a8` | z rozbieżnościami (R-01, R-07, R-21, R-38, R-40); jedyna wzmianka o sc. 15 w archiwum (L101–L103, R-01) |
| BS1 | `ZERO_produkcja_flow/ZERO_Scena1_beaty_7s_ENG.md` | beaty ~7 s Sceny 1 (BEAT 0–11) | mtime 2026-06-09 | `af81d101ac32e74c1dab3b18f934583fc76d3030967534760728fc95f9502788` | z rozbieżnościami (R-32, R-36, R-41) |
| BS2 | `…/ZERO_E01_Scena2_beaty_7s_ENG.md` | beaty sc. 2 | jw. | `a8250b53ecb882f52b26575af8ec4ed32b5d08a936bbcc410a3f88dbe3439c87` | z rozbieżnościami (R-11, R-62) |
| BS3 | `…/ZERO_E01_Scena3_beaty_7s_ENG.md` | beaty sc. 3 | jw. | `1f2d121f12ba7ebc7b58ee0cc87b889c68b7e018e46348a2e06b586310167955` | z rozbieżnościami (R-12, R-45, R-46) |
| BS4 | `…/ZERO_E01_Scena4_beaty_7s_ENG.md` | beaty sc. 4 | jw. | `22b186d544448e7c9bc16ffea451ea1302849e96b98f413ee526f62997e59dc2` | zgodny (kwestie i zdarzenia pokrywają SC L298–L348; dopisany kolor włosów Agi — dopuszczalne uzupełnienie) |
| BS5 | `…/ZERO_E01_Scena5_beaty_7s_ENG.md` | beaty sc. 5 | jw. | `42b4908c41cc8604ee819e7641524daf6d7057116e84a3f81a1993fe41da8615` | z rozbieżnościami drobnymi (R-61); w R-50 beaty są zgodne z SC, a rozbieżne są U03 i U05 |
| BS6 | `…/ZERO_E01_Scena6_beaty_7s_ENG.md` | beaty sc. 6 | jw. | `d3e0cfb99a2de5267e184be00b046339be50a37a980669c12b11f1d6d311dc7b` | zgodny w kwestiach (SC L542–L578); strój Marty — R-11 |
| BS7 | `…/ZERO_E01_Scena7_beaty_7s_ENG.md` | beaty sc. 7 | jw. | `5662cc20cce38f1fd25208dc71cbb18444b34cf8ae454b37e3dd267ab22fe9f4` | zgodny (zakres sprawdzony: postacie, audio, nagłówek T-7) |
| BS8 | `…/ZERO_E01_Scena8_beaty_7s_ENG.md` | beaty sc. 8 | jw. | `af13d7eb64396c4330691cf9fa7ffcaa93b19c843207c4985f65d5123a706c14` | z rozbieżnościami (R-12 wygląd Very; R-48 ECHO-020) |
| BS9 | `…/ZERO_E01_Scena9_beaty_7s_ENG.md` | beaty sc. 9 | jw. | `d0be3797279dec876b5af6893cb5abe417846a1ffcd6df52d1d853b1df8692c0` | z rozbieżnościami (R-07 włosy Karoliny; R-08) |
| BS10 | `…/ZERO_E01_Scena10_beaty_7s_ENG.md` | beaty sc. 10 | jw. | `1959235d6a6e0295daf079f6f149109c6353f5e66564056de5f83ef33d5c0075` | z rozbieżnościami (R-07, R-09, R-10, R-13) |
| BS11 | `…/ZERO_E01_Scena11_beaty_7s_ENG.md` | beaty sc. 11 | jw. | `9a54b90df436e1d7e9cbb382ae28c117b1bbbf0da6b5ef1c9822a0e15a986bad` | z rozbieżnościami (R-11 strój Marty; R-59 drugi „Marek”) |
| BS12 | `…/ZERO_E01_Scena12_beaty_7s_ENG.md` | beaty sc. 12 | jw. | `32373b6aecd78e4f541e7249d2ffa920795831c37634223e8c4d7714f053161b` | z rozbieżnościami (R-22 muzyka) |
| BP1 | `…/ZERO_E01_BlokP1_beaty_7s_ENG.md` | beaty P1 | jw. | `32a97427a95e99ce8303b167ff0ce6c880c7cbad5939ad2dd72cc3e45ccd750a` | z rozbieżnościami (R-45 napis EN w obrazie; R-47 język Very) |
| BP2 | `…/ZERO_E01_BlokP2_beaty_7s_ENG.md` | beaty P2 | jw. | `e83d2855963f30d078ea2ca1f4ac5193697b839146a665a59b9539e0940288dd` | z rozbieżnościami (R-06, R-45, R-46) |
| BP3 | `…/ZERO_E01_BlokP3_beaty_7s_ENG.md` | beaty P3 | jw. | `56546b754f9e23c22623501196cc8363f095b0605a3a516ba68592190f1fa8e6` | z rozbieżnościami (R-04, R-06, R-12, R-45, R-46) |
| BP4 | `…/ZERO_E01_BlokP4_beaty_7s_ENG.md` | beaty P4 | jw. | `04073e7326f84c3ce93fa0ba0a348aca926e73933e6ae3f34fe87870cd9123bf` | z rozbieżnościami (R-46 język) |
| BW10 | `…/ZERO_E01_Wstawka_T-10_beaty_7s_ENG.md` | beaty wstawki T-10 | jw. | `4dec337105296386387276b3cc07833a119e1f1571ac81c96ef6828da9257444` | z rozbieżnościami (R-56 tekst prezenterki powtórzony w BW7; R-57 muzyczka studia) |
| BW7 | `…/ZERO_E01_Wstawka_T-7_beaty_7s_ENG.md` | beaty wstawki T-7 | jw. | `6f8a343fef7c8ccbce564a62a50bb40c3fce0b090748475dcdeaa5c3c86f5581` | z rozbieżnościami (R-19 pasek TVN24 zgodny z SC; R-56: dialog z T-10 przeniesiony do T-7) |
| BW5 | `…/ZERO_E01_Wstawka_T-5_beaty_7s_ENG.md` | beaty wstawki T-5 | jw. | `b20285684a55a7c8a327ba4dee43b04b7f643202857357f00795575d18e04046` | zgodny (kwestia epidemiologa i SMS 09:47 jak SC L843–L857) |
| BW1 | `…/ZERO_E01_Wstawka_T-1_beaty_7s_ENG.md` | beaty wstawki T-1 | jw. | `3c79b88acb244670e83b21ca27b93ed956dd997d22ab252e355057c1ff3f3ae9` | zgodny (kwestia premiera urwana jak SC L1148–L1149; Wolska bez zbliżenia) |
| BZD | `…/ZERO_E01_ZeroDay_beaty_7s_ENG.md` | beaty sc. 14 (16 beatów) | jw. | `afe204abfd4a9a5934f9b3989c97c320b22bb607c248573c75dc7e48c828e165` | z rozbieżnościami (R-23, R-24, R-25, R-27) |
| C00–C09, C11 | `…/ZERO_E01_S1_Clip00.md` … `Clip09.md`, `Clip11.md` | klipy Sceny 1 (prompt akcji pod Agenta Flow) | jw. | pełne hashe w tabeli 1.4 | z rozbieżnościami (R-36, R-41, R-42; podział na pliki w tabeli 1.4) |
| C10 | `…/ZERO_E01_S1_Clip10.md` (4 l., 282 B) | klip 10 (wg BS1 BEAT 10: Karolina „Coffee after the lecture.”) | mtime kopii po naprawie 2026-12-03 (nie jest datą powstania) | `adb0bac30db7651dbdf609e7832b635e1ca71b689ad08d7fd4389ab441d9f249` | zgodny z SC L117 i BS1 BEAT 10 (R-37 wycofana); wymaga przekształcenia pod Seedance (sekcja 4b) |
| F1 | `…/ZERO_VEO3_E01_Scena1_FULL_ENG.md` (1372 l.) | pełne prompty Veo, CLIP 0–6 | mtime 2026-06-09 | `888eb9ca8845f3969d435720288eb2348c61654e20e1da80128af024e1179f88` | z rozbieżnościami (R-07, R-09, R-34, R-35, R-38, R-40, R-41, R-43, R-44) |
| F1E | `…/ZERO_VEO3_E01_Scena1_FULL_ENG_edited.md` (1431 l.) | jw. + utwardzenie (Karolina bez swetra, tło stabilne) | jw. | `da93621c1576eb5dd111e6f5ee776b00be55f18406751b5f41ce14e3af0f2e1c` | jak F1 (R-34; `diff` pokazuje wyłącznie dopiski utwardzające, te same braki kwestii) |
| V4 | `A/ZERO_VEO3_E01_Scena1_ENG_v4.md` (440 l., 21882 B) | prompty Sceny 1 EN, CLIP 0–6 (V4 L2: „Scene 1 COMPLETE”); „aktywne prompty Sceny 1” wg AHO L230 i ADR L75, „wersja 7-klipowa EN (skrót, też aktualna)” wg AHO L265 | brak daty w treści; mtime kopii po naprawie 2026-12-03 (nie jest datą powstania) | `6704b01f95e0d4d4d3557008182ad2da6100ae53f65aaeb43c7a48a3018d34b1` | z rozbieżnościami (R-38, R-40, R-41); kwestie sc. 1 kompletne wobec SC, w tym 6 brakujących w F1 (V4 L206, L263, L270, L307, L310, L312) |

Pliki archiwum spoza listy zlecenia (tylko inwentarz, bez analizy merytorycznej): `ZERO_VEO3_INTRO_czolowka_ENG.md` `c1b3f1c426d74963d5093538aa9ce03146d279485520e3aa8f37c821a2c2aebe`, `ZERO_czolowka.md` `c559f138f39308debe4b55757f2caf0799bbcfbe6d025716d2435bf628efbcaa`, `ZERO_VEO3_TEST_Scena1_Epilog_ENG.md` `5a1311b113672de34aaee6ef2bfbbd2b23934eab6982383ec78928938879dfad`, `ZERO_kontekst_sesji.md` `1a1167e888ee2e0fccd12132808b81ea64249054f871dcb18a512d946925117f`, `00_WELCOME.md` `292a64a470c3ba07e744296b234964a8c4bc9bd1f2b07dd6609592ac0b4b86b3`. Pliki `.xlsx` w `_backups/` (budżet, Energomat) dotyczą innych spraw — poza zakresem.

### 1.4 Pełne hashe klipów Sceny 1

| Plik | Rola | SHA-256 | Wynik |
|---|---|---|---|
| `ZERO_E01_S1_Clip00.md` | klip sc. 1 nr 00 | `3f51c958ea1bc4422f412e263c9f667f4bb3597d17f94d7a9518e47f1fe36b2c` | z rozbieżnościami (R-41 tytuł w klipie, R-42 długość) |
| `ZERO_E01_S1_Clip01.md` | klip sc. 1 nr 01 | `a5d89449b47cb0591d78f80d0a69ed78c001004fe28d5fcf2710061714c3abb3` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Seedance (sekcja 4b) |
| `ZERO_E01_S1_Clip02.md` | klip sc. 1 nr 02 | `59139e17bcc9c05561e3c64bb986ec490b9f468fb957335269a317e3c0682308` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Seedance (sekcja 4b) |
| `ZERO_E01_S1_Clip03.md` | klip sc. 1 nr 03 | `ec44a6b880b4c4f9f8a519d17dde5fd85d92a8c382307af7641248e1028673bf` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Seedance (sekcja 4b) |
| `ZERO_E01_S1_Clip04.md` | klip sc. 1 nr 04 | `278eef1a49ea8edf6994683ec912670ae4f86f1ccd23aab4a2c3f9137afa9f71` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Seedance (sekcja 4b) |
| `ZERO_E01_S1_Clip05.md` | klip sc. 1 nr 05 | `4a4d1cf9b26b9561a8e908c1964440b3f922c07dd9221d7649e6650a353b6418` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Seedance (sekcja 4b) |
| `ZERO_E01_S1_Clip06.md` | klip sc. 1 nr 06 | `a0b82cbdecd91fcf1c6eaed5f7d66634b1c4ec600ee95125a0ca0bdc81fb7860` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Seedance (sekcja 4b) |
| `ZERO_E01_S1_Clip07.md` | klip sc. 1 nr 07 | `d4aa1fe8c7191d7948e17731583d635926305901733affae9a4908cc1ceb7f29` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Seedance (sekcja 4b) |
| `ZERO_E01_S1_Clip08.md` | klip sc. 1 nr 08 | `a406fd5a170bf62205c2644a37f80ad43d2264f76034cac630b7b1f144dbfc37` | z rozbieżnościami (R-36: odpowiedź Marty bez tekstu) |
| `ZERO_E01_S1_Clip09.md` | klip sc. 1 nr 09 | `6412479c3e8d34aa3fc49110a9e193a857a65294dedc33b2e48e3ada8b9e8393` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Seedance (sekcja 4b) |
| `ZERO_E01_S1_Clip10.md` | klip sc. 1 nr 10 | `adb0bac30db7651dbdf609e7832b635e1ca71b689ad08d7fd4389ab441d9f249` | zgodny z SC L117 i BS1 BEAT 10 (R-37 wycofana); wymaga przekształcenia pod Seedance (sekcja 4b) |
| `ZERO_E01_S1_Clip11.md` | klip sc. 1 nr 11 | `93c9dc88e5f1803c1ba6c90ea76033e8295802963d3397387c8f45a0beb539f1` | zgodny z SC w kwestii i akcji; wymaga przekształcenia pod Seedance (sekcja 4b) |

### 1.5 Wejścia C i D (odczyt pomocniczy, bez zmian)

Hierarchia: scenariusz (tabela 1.1) rozstrzyga treść; poniższe pliki służą do krzyżowego sprawdzenia, a nie jako źródło faktu o scenariuszu. SHA-256 z chwili odczytu 2026-12-05. Hash pliku `DECYZJE.md` nie jest wpisany: plik jest dziennikiem dopisywanym w trakcie pracy, więc cytaty odwołują się do identyfikatorów ECHO-nnn (np. ECHO-048, ECHO-049), a nie do numerów linii ani sumy kontrolnej.

| ID | Plik | Rola | SHA-256 |
|---|---|---|---|
| AN1 | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | zatwierdzona analiza E01 | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` |
| AN1T | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md` | tabela scen z ANALIZA-001 | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` |
| DEC | `autobot/DECYZJE.md` | decyzje właściciela cytowane w raporcie (ECHO-nnn) | nie wpisano (plik dopisywany równolegle; cytaty po identyfikatorach ECHO-nnn) |
| PLAN | `PLAN_WDROZENIA_ZERO.md` | plan wdrożenia, lista D1–D16 | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` |
| R001 | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/seedance.md` | badanie: Seedance, parametry i koszt | `8b96637c192a59720af293fada9c31fb811b73c4c79f88710f3ea10bb21a75a0` |
| R002 | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/seedance.md` | badanie: Seedance, dźwięk i język polski | `7eb598b6da6a9eed173ca113ef64f93eec5048ded4d38d01fb3a020ab1ccf7dd` |
| R003 | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/seedance.md` | badanie: Seedance, API i MCP | `534edcb5f8c6e10c9ada819300b4ebcf5e6d7623db80255bd5a97ef5d8726239` |
| R005 | `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | zestawienie zbiorcze modeli | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` |
| R008 | `docs/research/ZERO-RESEARCH-008-omni-vs-kling-jakosc/omni_vs_kling.md` | badanie Omni vs Kling; jego wpisy o Seedance to relacje rzędu 4, więc nie jest podstawą żadnego twierdzenia o Seedance | `d5f4a5b558c94a9e1d3b5860fd7700b913fa5650c1160679509b5dd1940afbc3` |
| RK1, RK2, RK3 | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/kling.md`, `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/kling.md`, `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/kling.md` | badania o Klingu; źródło historyczne, bez wpływu na twierdzenia tego raportu | `acfa1275f3c927908d6946a81309f452072584132df7e948fbf01ba9d3d019f0`, `a6742ebf2a36c0dab9eea06cadfe5cf6cc31a5ff0e0f843cf3eba3e509ca2671`, `7f0058f7e38511cad68e53d2f349c00cac4f726bc8773c7e27d0e170a69ca670` |

### 1.6 Pokrycie scenariusza E01 przez materiały (sceny 1–15, P1–P4, 4 wstawki)

Segmentów SC jest 23: 15 scen, 4 bloki przeszłości (P1–P4) i 4 wstawki medialne (T-10, T-7, T-5, T-1); tabela ma po jednym wierszu na segment. Kolejność wierszy = kolejność w SC. „✓” = segment opisany w dokumencie; „—” = brak; „✗” = opisany, ale niezgodnie z SC w treści istotnej dla generowania (numer rozbieżności). Kolumny: U03 opisy, U04 dźwięk, U05 inserty, U06 przejście **wychodzące** z segmentu, U07 podtekst, A08 noty, ARS rozpiska, B = plik beatów, C = klipy.

| Segment (SC) | U03 | U04 | U05 | U06 | U07 | A08 | ARS | B | C | Uwagi |
|---|---|---|---|---|---|---|---|---|---|---|
| Sc. 1 (L62) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | BS1 ✗ R-36 | C00–C11 ✗ R-36; F1 ✗ R-34; V4 ✓ kwestie (R-38) | kwestie Marty przez telefon bez tekstu w BS1, C08 i F1 (R-36), w V4 są; Clip10 zgodny z BS1 i SC; F1 bez 6 kwestii |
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
| Sc. 14 Zero Day (L1157) | ✗ R-25, R-26 | ✗ R-24 | ✓ (R-51) | ✗ R-27 | — | ✗ R-25 | ✓ (R-16) | BZD ✗ R-23, R-24, R-25, R-27 | — | — |
| Sc. 15 Statek widmo (L1226) | **—** | **—** | **—** | **—** | **—** | **—** | **—** | **— brak** | **—** | segment nieobecny we wszystkich materiałach produkcyjnych (U03–U07, A, F1, rozpiska, beaty); w archiwum wspomina go tylko handoff AHO L101–L103 (`**NOWA KOŃCÓWKA: SCENA 15 — STATEK WIDMO** (T+8, świt). Gazowiec LNG dryfuje pustym`) — opis jednoakapitowy, bez kadrów, dźwięku i czasu (R-01) |

Wniosek z pokrycia: materiały produkcyjne obejmują wszystkie segmenty SC z wyjątkiem sc. 15; pliki beatów obejmują wszystkie segmenty z wyjątkiem sc. 13 i 15; klipy Clip00–11 oraz prompty F1 i V4 istnieją tylko dla sc. 1 (wszystkie 12 plików klipów ma treść).

---

## 2. Rozbieżności (każda z co najmniej dwoma cytatami z lokalizacją i wagą)

Wszystkie cytaty poniżej sprawdzone automatycznie: każdy tekst w odwrotnych apostrofach po oznaczeniu `ID Lnn` jest podciągiem wskazanej linii wskazanego pliku (skrypt kontrolny w katalogu roboczym Operatora, poza repozytorium; bez niezgodności). Komentarz „Wpływ” wynika z cytatów; „Decyzja” to rekomendowany tryb rozstrzygnięcia, nie rozstrzygnięcie.

### R-01 — Liczba scen: materiały kończą się na sc. 14, scenariusz ma sc. 15 (WYSOKA)

- **Wersja A:** `U06 L165` `**SCENA 14 → CZARNY EKRAN**`; `ARS L1581` `Rozpisano 22 sekwencje (14 scen + 4 bloki przeszłości + 4 wstawki medialne)`
- **Wersja B:** `SC L1226` `SCENA 15 -- STATEK WIDMO  [CZAS: ok. 1,5 min]`; `AHO L101` `- **NOWA KOŃCÓWKA: SCENA 15 — STATEK WIDMO** (T+8, świt). Gazowiec LNG dryfuje pustym` (AHO L102–L103: martwa załoga, autopilot na gazoport w Świnoujściu, metal trzeszczy)
- **Wpływ na generowanie:** Handoff AHO L101–L103 odnotowuje sc. 15 jako „nową końcówkę” (materiały produkcyjne powstały przed nią). W materiałach produkcyjnych sc. 15 nie ma opisu kadrów, dźwięku, insertów, przejścia, rozpiski ani beatów — nie da się z materiałów zbudować wsadu dla tej sceny; U06 każe po sc. 14 wejść w napisy.
- **Decyzja:** Potwierdzić, że sc. 15 wchodzi do E01 i do wsadu [KANON]; uzupełnić materiały (L-07, L-08) [TECH].

### R-02 — Kolejność sc. 2 → P1 → sc. 3 (scenariusz) vs sc. 2 → sc. 3 → P1 (U03, U06, A01) (WYSOKA)

- **Wersja A:** `U06 L24` `**SCENA 2 → SCENA 3**`; `U06 L31` `**SCENA 3 → SCENA P1**`; `A01 L37` `- P1 (Vera 24 lata) — wywołany przez scenę 3`; `U03 L30` `SCENA 3 — Laboratorium BSL-4, Oslo`; `U03 L42` `SCENA P1 — Korytarz UW`
- **Wersja B:** `SC L177` `BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ`; `SC L257` `SCENA 3  [CZAS: ok. 2,5 min]`; `ARS L1523` `| 3 | P1 |`
- **Wpływ na generowanie:** Typy przejść zależą od kolejności (U06: SMASH CUT 2→3, DISSOLVE 3→P1, CUT P1→4). W kolejności SC brakuje opisu przejść 2→P1, P1→3 i 3→4; montaż i ostatnie/pierwsze klatki klipów będą planowane dla innej sekwencji niż w scenariuszu.
- **Decyzja:** Wskazać obowiązującą kolejność [KANON] (rząd 1 to SC; AN1 N-05 proponuje wyzwalacz dla P1); potem przepisać spis przejść (L-08) [TECH].

### R-03 — Napis bloku P2 (WYSOKA)

- **Wersja A:** `U06 L63` `Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."`
- **Wersja B:** `SC L431` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."`; `ARS L486` `Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."`; `ADR L27` `napis "OK. 11 LAT PO PRZYJEŹDZIE"`
- **Wpływ na generowanie:** Tekst na ekranie; przy napisie z U06 wiek Very (35) i Agi (4–5) przestaje się zgadzać (UKS A5, UKS L62).
- **Decyzja:** Obowiązuje SC; U06 do aktualizacji osobnym tematem [TECH]. Bez decyzji kanonicznej (SC i ADR zgodne).

### R-04 — Napis bloku P3 (WYSOKA)

- **Wersja A:** `U06 L85` `Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."`
- **Wersja B:** `SC L615` `Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."`; `BP3 L4` `"WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."`
- **Wpływ na generowanie:** Jak R-03; dodatkowo przejście T-7 → P3 w U06 (L81) niesie błędny napis.
- **Decyzja:** Obowiązuje SC [TECH].

### R-05 — Wiek Very w P2 i P3 (charakteryzacja, referencje postaci) (WYSOKA)

- **Wersja A:** `A08 L86` `| P2 | 28 lat | ~36 lat temu |`; `A08 L87` `| P3 | 46 lat | ~18 lat temu |`; `A01 L38` `- P2 (Vera 28 lat)`; `A01 L39` `- P3 (Vera 46 lat)`
- **Wersja B:** `SC L429` `(VERA MA OKOŁO 35 LAT)`; `SC L613` `(VERA MA OKOŁO 49 LAT)`
- **Wpływ na generowanie:** Arkusz postaci (obrazy referencyjne) dla Very w czterech epokach zbudowany z A08 dałby złą twarz/wiek w P2 i P3.
- **Decyzja:** Obowiązuje SC (zgodne z ADR L25–L28) [TECH]; wygląd w każdej epoce — L-01 [KANON].

### R-06 — Wiek Dąbrowskiego w blokach (ŚREDNIA)

- **Wersja A:** `A08 L93` `- P2 (34 lata)`; `A08 L94` `- P3 (48 lat)`; `A02 L95` `30 → 52 lata (cztery bloki)`
- **Wersja B:** `BP2 L11` `**Marek Dąbrowski (ok. 41 lat)**`; `BP3 L13` `Prof. Marek Dąbrowski (ok. 55 lat)`; `SC L204` `Otwiera MAREK DĄBROWSKI -- 30 lat, nieogolony, w za dużej bluzie,`
- **Wpływ na generowanie:** SC podaje tylko 30 lat w P1 i 70 dziś (L45); z różnicy 40 lat wynika ok. 41 (P2) i ok. 55 (P3) — jak w beatach. A02 przypisuje mu „cztery bloki”, choć w P4 (SC L865–L923) go nie ma.
- **Decyzja:** Przyjąć wiek z beatów jako wyliczony z SC [TECH]; wygląd w epokach — L-01 [KANON].

### R-07 — Włosy Karoliny: jasne vs ciemnobrązowe (KRYTYCZNA)

- **Wersja A:** `A02 L24` `**Wygląd:** Jasne włosy, niski kucyk lub luźno.`; `BS9 L13` `Karolina Kowalska (19 lat) — jasne włosy, bluza.`; `BS10 L12` `Karolina Kowalska (19 lat) — jasne włosy, bluza, spodnie.`
- **Wersja B:** `UAF L26` `Dark brown shoulder-length`; `F1 L71` `KAROLINA (RIGHT): dark brown medium-length hair (shoulder-length, loose, slight`; `AHO L187` `Karolina (ciemne włosy, zielona kurtka).`
- **Wpływ na generowanie:** Główna bohaterka zmienia kolor włosów między sc. 1 (Flow, postać zapisana) a sc. 9, 10 i 14 (beaty). Zestaw obrazów referencyjnych postaci w Seedance musi mieć jeden wygląd. SC nie opisuje włosów Karoliny.
- **Decyzja:** Decyzja kanoniczna: kolor i fryzura Karoliny [KANON]; potem ujednolicić beaty i arkusz obrazów referencyjnych.

### R-08 — Strój Karoliny: brak planu kostiumów per scena (ŚREDNIA)

- **Wersja A:** `UAF L25` `- KAROLINA: a GREEN jacket over a cream/light top.`
- **Wersja B:** `BS9 L13` `jasne włosy, bluza.`; `A02 L24` `Ubranie studenckie`
- **Wpływ na generowanie:** Różne dni (T-14, T-6, T-5, T0) mogą mieć różne stroje, ale żaden dokument nie mówi, co Karolina nosi w sc. 9, 10 i 14; reguła Flow „zielona kurtka” jest pisana jak stała dla wszystkich klipów.
- **Decyzja:** Plan kostiumów per scena i dzień [KANON, lekki]; L-01.

### R-09 — Nadruk swetra Michała: dinozaur w okularach vs zielony dinozaur bez okularów (WYSOKA)

- **Wersja A:** `SC L73` `On ma sweter -- jasnożółty, z nadrukiem dinozaura w okularach.`; `BS10 L47` `Na nim: sweter. Jasnożółty. Z jednym dinozaurem w okularach.`
- **Wersja B:** `UAF L22` `EXACTLY ONE green cartoon dinosaur`; `F1 L65` `EXACTLY ONE green cartoon dinosaur — the dinosaur is approximately 12–15 cm tall`
- **Wpływ na generowanie:** Kluczowy rekwizyt wraca w sc. 1, 10 i 14; jeśli referencja z Flow (bez okularów) trafi do obrazów referencyjnych, sc. 10 i 14 (opis „w okularach”) dadzą inny nadruk. Kolor „green” jest dopiskiem spoza SC.
- **Decyzja:** Decyzja: okulary tak/nie i kolor nadruku [KANON] (PLAN D12 wymienia „okulary dinozaura”).

### R-10 — Nazwisko Michała (ŚREDNIA)

- **Wersja A:** `A02 L34` `### MICHAŁ WIŚNIEWSKI`
- **Wersja B:** `SC L36` `Michał Zawadzki`; `BS10 L13` `Michał Zawadzki (22 lata)`
- **Wpływ na generowanie:** Nazwisko nie pada w dialogu, ale trafia do nazw zestawów referencji, napisów końcowych i opisów. „Wiśniewski” to też nazwisko Tomka (SC L44).
- **Decyzja:** Obowiązuje SC (Zawadzki); A02 do poprawy [TECH]. Bez decyzji, chyba że właściciel chce zmiany [KANON].

### R-11 — Wygląd i strój Marty (ŚREDNIA)

- **Wersja A:** `A02 L10` `ciemne spodnie, bluza firmowa PSE, plecak`
- **Wersja B:** `BS2 L10` `Profesjonalny strój: ciemna marynarka, koszula.`; `BS11 L12` `ciemne włosy upięte, mundur/strój PSE.`; `BS6 L10` `Ciemne włosy spięte. Marynarka.`
- **Wpływ na generowanie:** Bluza firmowa / marynarka / „mundur” — trzy różne kostiumy w tej samej sali PSE; A02 dodaje okulary do czytania na głowie, których beaty nie mają. Element postaci i ciągłość między sc. 2, 5, 6, 11, 14.
- **Decyzja:** Wybrać kostium Marty (jeden lub plan per dzień) [KANON, lekki].

### R-12 — Wygląd Very (dziś i w P3) (ŚREDNIA)

- **Wersja A:** `A02 L50` `**Wygląd:** Wysoka, siwa, krótko ostrzyżona.`; `A08 L87` `Ciemniejsze włosy, może pierwsze siwe.`
- **Wersja B:** `BS8 L12` `jasna, krótsze siwe-blond włosy`; `BP3 L12` `Ciemny żakiet, włosy upięte.`
- **Wpływ na generowanie:** Vera 64 l. „siwa” (A02 L50; BS3 L10 `wysoka, siwa, krótkie włosy`) vs „siwe-blond” (BS8); w P3 A08 daje ciemniejsze włosy, BP3 tylko „włosy upięte” i przymiotnik „jasna” (niejednoznaczny: włosy czy cera). Pięć wizerunków jednej postaci bez wspólnego arkusza.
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
- **Wpływ na generowanie:** Obie reguły dają się pogodzić tylko jako dwie warstwy (klip: ambient bez muzyki; montaż: muzyka wg U04), ale żaden dokument tego nie zapisuje wprost poza AHO. Dla Seedance 2.5 ważne: `generate_audio` jest domyślnie `true` i obejmuje głos, efekty oraz muzykę (R003 seedance L64); osobnego parametru wyłączenia samej muzyki brak, zakaz idzie promptem („no BGM”), a dostawca opisuje przypadki, gdy zakaz działa niepełnie (R002 seedance L27).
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
- **Wpływ na generowanie:** Cztery reguły długości (3–4 s; 5 s dla trzech ostatnich; ok. 5 s mapy; ~7 s każdy z 16 beatów = ok. 112 s; rozpiska 2–16 s, 95/104 s) przy etykiecie SC 4 min (L1157). Klip Seedance 2.5 trwa 4–30 s (R003 seedance L66), więc ujęcia 3–4 s (U03 L106) trzeba ciąć z dłuższych klipów w montażu.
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

### R-29 — Długość klipu: Flow 10 s / Veo ~8 s / Omni Flash 10 s vs Seedance 2.5 4–30 s (WYSOKA)

- **Wersja A:** `UIF L10` `klip ≤ 10 s (Flow daje teraz 10 s — używamy maksimum)`; `UAF L8` `Uwaga: na Veo 3.1 baza klipu to ~8 s`; `UVK L7` `| Długość 1 klipu | do **8 s** | do **10 s** (3.0 dłużej) |`; `UAB L36` `do **10 s** na klip`
- **Wersja B:** `R001 seedance L18` `30 s (4-30 s)`; `R003 seedance L66` `2.5: 4-30 s lub`
- **Wpływ na generowanie:** Cały podział na beaty ~7 s i klipy ≤ 10 s wynika z limitów Flow/Veo; dla Seedance 2.5 (4–30 s) podział można przebudować, ale klip nie bywa krótszy niż 4 s — beat krótszy niż 4 s nie istnieje jako osobny klip. Wariant 2.5 flash ma ten sam zakres 4–30 s i maks. 720p (R001 seedance L23).
- **Decyzja:** Przekształcić beaty w klipy 4–30 s (sekcja 4) [TECH]; wybór 2.5 / 2.5 flash [PRODUKT].

### R-30 — Porównanie Veo vs Kling dotyczy Kling 2.6/3.0; przedłużanie w Seedance 2.5 działa inaczej niż Extend z Flow (WYSOKA)

- **Wersja A:** `UVK L5` `| Kryterium | Google Veo 3.1 (Flow) | Kling 2.6 / 3.0 |`; `UVK L8` `| Wydłużanie (Extend) | tak (SceneBuilder) | tak (extend / sekwencje) |`
- **Wersja B:** `R003 seedance L63` `Laczna dlugosc wideo wejsciowych: 2.5 <= 30 s`; `R001 seedance L56` `tokeny licza sie od sumy czasu wejscia i wyjscia`
- **Wpływ na generowanie:** UVK porównuje Veo 3.1 z Kling 2.6/3.0, nie z Seedance 2.5 — jego wiersze nie opisują narzędzia docelowego. Seedance 2.5 ma przedłużanie (R003 seedance L63; R002 seedance L31), ale jako zadanie z wideo wejściowym (łącznie ≤ 30 s), rozliczane od sumy czasu wejścia i wyjścia, a nie jako przycisk Extend +7 s z SceneBuilder (UIF L79–L86). Plan ciągłości oparty na „extend” z Flow trzeba przebudować: jeden dłuższy klip do 30 s, przedłużanie wideo albo cięcia z klatką startową.
- **Decyzja:** UVK traktować jako nieaktualny [TECH]; sposób ciągłości między klipami — Q21 [PRODUKT].

### R-31 — Pierwsza klatka w Omni Flash: „nie” vs „tak” (NISKA)

- **Wersja A:** `UVK L9` `tylko Veo 3.1, nie Omni Flash`
- **Wersja B:** `UAB L39` `pierwsza klatka JEST dostępna`
- **Wpływ na generowanie:** Sprzeczność między dwoma dokumentami Flow; dla Seedance 2.5 bez znaczenia (klatka startowa i końcowa są w API: R003 seedance L61).
- **Decyzja:** Bez decyzji; nota historyczna [TECH].

### R-32 — „Pliki beatów działają 1:1” (UVK, o Klingu) vs brak panelu stałych zasad w API Seedance 2.5 (ŚREDNIA)

- **Wersja A:** `UVK L35` `działają 1:1 — to ten sam opis akcji.`
- **Wersja B:** `UVK L34` `Kling nie ma „instrukcji dla agenta"`; `R002 seedance L27` `prompt ("no BGM")`
- **Wpływ na generowanie:** Beaty zakładają, że stałe zasady są w panelu „Instrukcje dla agenta” (BS1 L3–L4); UVK L34 mówi, że drugie narzędzie takiego panelu nie ma, a w zbadanych źródłach Seedance 2.5 odpowiednika panelu brak — BRAK DANYCH. Zakaz muzyki idzie promptem (R002 seedance L27). Przeniesienie 1:1 da klipy bez zasad postaci i bez zakazów; stałe zasady trzeba wpisać w każdy prompt (PROPOZYCJA).
- **Decyzja:** Przekształcić (sekcja 4) [TECH].

### R-33 — Koszt w UVK (Kling 2.6/3.0) vs koszt Seedance 2.5 w badaniach (ŚREDNIA)

- **Wersja A:** `UVK L15` `~**$0,07–0,14 / s**`
- **Wersja B:** `R001 seedance L18` `0,56862 USD @1080p`; `R001 seedance L23` `0,1512 USD/s @720p`
- **Wpływ na generowanie:** UVK opisuje ceny Kling 2.6/3.0 i nie dotyczy narzędzia docelowego. Wg badania Seedance 2.5 kosztuje 0,56862 USD za sekundę przy 1080p (R001 seedance L18; R005 L64), a wariant 2.5 flash 0,1512 USD za sekundę przy 720p, bez 1080p (R001 seedance L23). Wpływa na plan liczby prób na klip.
- **Decyzja:** Plan prób i budżet [PRODUKT].

### R-34 — Plik pełnych promptów Sceny 1 (F1) pomija 6 kwestii, a instrukcja Flow wskazuje go jako prompty (KRYTYCZNA)

- **Wersja A:** `UIF L7` `- Prompty: **ZERO_VEO3_E01_Scena1_FULL_ENG.md** (CLIP 0–6, pełny detal)`; `F1 L3` `7 klipow: CLIP 0–6`
- **Wersja B:** `SC L85` `A mi przynosi do teraz, bo mama mówi, że jestem grzeczny.`; `SC L96` `Odbierz, odbierz.`; `SC L99` `Mamo -- tak, już wychodziłam, wiem, że --`; `SC L102` `Karolina, czy wzięłaś klucze od piwnicy, bo --`; `SC L105` `Mamo, mam zajęcia za osiem minut.`; `SC L108` `Tak, tak, dobrze, to do wieczora.`
- **Wpływ na generowanie:** F1 (i F1E, np. `F1E L407` `"Where do you even get things like this."`) zawiera tylko kwestie: „Where do you even get things like this.” (L413), „Mom bought it…/I said it was nice.” (L594–L595), „Saint Nicholas brings gifts…” (L772), „My mom.” (L948), „So then — coffee…/Coffee after the lecture.” (L1132–L1133). Brakuje 6 kwestii SC. Reprodukcja: `grep -n -i -w` osobno dla wyrażeń „behaved”, „Answer it”, „class”, „keys”, „eight minutes”, „see you tonight”, „already leaving” na F1 i na F1E nie daje żadnego trafienia (`-w` = całe słowo); to samo bez `-w` trafia tylko w „neoclassical” (F1 L81, L284; F1E L81, L287 — opis fasad, nie kwestia). Wsad z F1 wyciąłby całą rozmowę telefoniczną. Wszystkie 6 kwestii ma natomiast V4 (V4 L206, L263, L270, L307, L310, L312), więc braki dotyczą F1 i F1E, nie V4 (R-38).
- **Decyzja:** Źródłem kwestii jest SC, nie F1 [TECH]; F1 tylko jako wzór opisu; baza opisu Sceny 1 (V4, Clip00–11, F1) — Q3 [PRODUKT].

### R-35 — Dwie osoby mówią w jednym klipie (F1 CLIP 5) vs zasada „jedna osoba w klipie” (ŚREDNIA)

- **Wersja A:** `F1 L1131` `Spoken English, two lines, STRICTLY ALTERNATING. One mouth moves at a time.`
- **Wersja B:** `UIF L11` `w jednym klipie mówi tylko jedna osoba`
- **Wpływ na generowanie:** Sprzeczność między plikami Flow. Seedance 2.5 dopuszcza co najmniej dwóch mówców w klipie (limit nie podany; R002 seedance L26), a dostawca opisuje ryzyko pomylenia głosów i postaci przy wielu osobach (R002 seedance L46) — zasada „jedna osoba naraz” przenosi się jako reguła promptu, zasada „jedna osoba na klip” jest wyborem produkcyjnym.
- **Decyzja:** Wybrać regułę dla Seedance 2.5 [PRODUKT] (Q7).

### R-36 — Kwestie Marty przez telefon: pełny tekst EN tylko w V4; BS1, C08, F1 i F1E go nie mają (ŚREDNIA)

- **Wersja A:** `BS1 L59` `Faint mother's voice on the phone, then`; `BS1 L61` `A faint mother's voice replies, the call ends; Karolina lowers the phone. ~7 s.`; `C08 L4` `A faint mother voice replies, the call ends, she lowers the phone.`
- **Wersja B:** `V4 L307` `"Karolina, did you take the basement keys because —"`; `V4 L312` `5-7s: MOTHER'S VOICE faint: "Yes yes, okay — see you tonight." Click. Call ends.`; `SC L102` `Karolina, czy wzięłaś klucze od piwnicy, bo --`; `SC L108` `Tak, tak, dobrze, to do wieczora.`
- **Wpływ na generowanie:** Obie kwestie Marty z telefonu (SC L101–L102, L108) mają w V4 brzmienie EN i okna czasu w pełnych sekundach (V4 L305 „0-3s”, L306–L307, L312 „5-7s”), razem z odpowiedzią Karoliny `V4 L310` `THE WOMAN says: "Mom, I have class in eight minutes."`. W BS1 (BEAT 8), C08 (Clip08) i w F1/F1E (R-34) tekstu kwestii Marty nie ma — jest tylko „faint mother's voice”. Poza tym `C07 L4` `Mom, yes, I was already leaving, I know that.` kończy kwestię bez urwania z SC L99 (`Mamo -- tak, już wychodziłam, wiem, że --`), które zachowują BS1 L54 i V4 L270. Wsad zbudowany z Clip00–11 miałby dziurę w dialogu i w dźwięku (głos z telefonu), a zbudowany z V4 — nie. To rozbieżność między plikami Sceny 1, a nie brak tekstu w całym archiwum; waga ŚREDNIA (rośnie do WYSOKIEJ, jeśli bazą zostaną Clip00–11 — Q3). Wcześniejsze stwierdzenie, że kwestii Marty nie ma w żadnym pliku, wynikało z pustej kopii V4 i jest wycofane.
- **Decyzja:** W bazie bez tekstu (Clip00–11, BS1, F1) dodać obie kwestie Marty (głos z telefonu, offscreen) [TECH]; brzmienie EN jako PROPOZYCJA do akceptacji (G2) — gotowe sformułowania są w V4 L307 i L312; wybór bazy: Q3 (sekcja 3, L-05).

### R-37 — WYCOFANA: Klip 10 Sceny 1 nie jest pusty (kopia robocza archiwum była uszkodzona)

- **Wersja A:** `C10 L4` `Both standing. Karolina, same calm, says at once: "Coffee after the lecture."`; `BS1 L71` `Karolina, same calm, holds his gaze and says: "Coffee after the lecture."`
- **Wersja B:** `SC L117` `Kawa po wykładzie.`; `V4 L366` `"Coffee after the lecture."`
- **Wpływ na generowanie:** Brak. Plik `ZERO_E01_S1_Clip10.md` (C10) ma 282 B (SHA-256 `adb0bac3…d249`) i treść zgodną z BS1 BEAT 10 oraz z SC L117; poprzednie stwierdzenie „plik ma 0 bajtów” wynikało z uszkodzonej kopii roboczej archiwum. Pozycja zostaje w numeracji (inne dokumenty mogą się na nią powoływać), bez wagi.
- **Decyzja:** Brak (porównanie zgodne).

### R-38 — Trzy wersje „aktywnych promptów Sceny 1”: V4 (7 klipów, max 9 s), Clip00–11 (12 × ~7 s) i F1 (7 klipów, max 10 s, bez 6 kwestii) (WYSOKA)

- **Wersja A:** `ADR L75` `- Aktywny plik promptów klipów: ZERO_VEO3_E01_Scena1_ENG_v4.md`; `AHO L230` `aktywne prompty Sceny 1 (7 klipów EN)`; `V4 L4` `Each clip: max 9 seconds`
- **Wersja B:** `AHO L263` `**aktualny, granularny podział na klipy ~7 s**`; `UIF L7` `- Prompty: **ZERO_VEO3_E01_Scena1_FULL_ENG.md** (CLIP 0–6, pełny detal)`
- **Wpływ na generowanie:** V4 (`A/ZERO_VEO3_E01_Scena1_ENG_v4.md`, 440 l., 21882 B) istnieje i ma 7 klipów CLIP 0–6 (V4 L32, L96, L175, L233, L285, L330, L390), limit „max 9 seconds” (V4 L4), napis „ZERO” w klipie 0 w sekundzie 7 (V4 L77; zob. R-41) oraz wszystkie kwestie sc. 1 z SC, także 6 brakujących w F1 (V4 L206, L263, L270, L307, L310, L312). Clip00–11 to 12 klipów ~7 s z kwestiami Karoliny i Michała, bez tekstu kwestii Marty (R-36). F1 ma CLIP 0–6 do 10 s i nie ma 6 kwestii (R-34). Plik wskazany jako aktywny (V4: ADR L75, AHO L230) nie jest ani tym, który UIF każe wklejać (F1), ani tym, który AHO L263 nazywa głównym materiałem roboczym (Clip00–11); AHO L265 nazywa V4 „skrótem” (krótszy opis niż w F1), ale w zakresie kwestii V4 jest kompletny, a F1 nie. Trzy wersje różnią się liczbą klipów (7 / 12 / 7), maks. długością klipu (9 / ~7 / 10 s) i kompletem kwestii (komplet / bez Marty / bez 6 kwestii). Żadna nie ma osi w ms.
- **Decyzja:** Wskazać jedną wersję bazową Sceny 1 [PRODUKT] (Q3); PLAN D12 wymienia Clip00–11 + archiwizację v4 i FULL.

### R-39 — WYCOFANA: kopia instrukcji Flow w archiwum nie jest pusta

- **Wersja A:** `UIF L1` `# ZERO — Instrukcja krok po kroku: Scena 1 we Flow + ciągłość klatek między ujęciami`
- **Wersja B:** `AHO L297` `ciągłość ujęć w Scenie 1.`
- **Wpływ na generowanie:** Brak. Kopia `A/ZERO_produkcja_flow/ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` (128 l., 8295 B) ma ten sam SHA-256 co upload (`2ccc9273…c3f6`); poprzednie stwierdzenie „kopia w archiwum pusta (0 B)” wynikało z uszkodzonej kopii roboczej archiwum. Pozycja zostaje w numeracji, bez wagi.
- **Decyzja:** Brak (pliki identyczne).

### R-40 — Liczba klipów Sceny 1: 7 (CLIP 0–6) vs 12 (Clip00–11) (ŚREDNIA)

- **Wersja A:** `UIF L7` `(CLIP 0–6, pełny detal)`
- **Wersja B:** `AHO L263` `Clip11.md`
- **Wpływ na generowanie:** Dwa niezgodne podziały tej samej sceny (F1 L3: 7 klipów; beaty: 12 × ~7 s); V4 ma ten sam podział 7-klipowy co F1 (V4 L32, L96, L175, L233, L285, L330, L390), więc 7 klipów występuje w dwóch plikach promptów (F1, V4), a 12 w beatach i w Clip00–11. Rozpiska ma jeszcze trzeci (8 ujęć, 84 s; ARS L16–L110).
- **Decyzja:** Jeden podział, przebudowany pod 4–30 s [TECH] po R-38.

### R-41 — Tytuł „ZERO” w pierwszym klipie: 6 s / 6–7 s / 7 s / 9 s; scenariusz go nie ma (ŚREDNIA)

- **Wersja A:** `C00 L4` `At ~6 s the white minimal title "ZERO" fades in`; `BS1 L12` `w 6–7 s napis`; `UIF L45` `wchodzi w 7 s`
- **Wersja B:** `F1 L188` `9–10 s: camera holds. The white minimal title card "ZERO" fades in, centered in`; `UAF L45` `never burn`; `SC L68` `Warszawa z zewnątrz. Tramwaj na Nowym Świecie. Ludzie z kawami`
- **Wpływ na generowanie:** Cztery różne czasy wejścia tytułu; SC sc. 1 nie ma tytułu; UAF zakazuje wypalania tekstu w wideo. Tytuł należy do czołówki/montażu (PLAN D12 „tytuł w CapCut”).
- **Decyzja:** Tytuł w montażu, nie w klipie [PRODUKT].

### R-42 — Klip 00: nagłówek ~7 s, treść ~10 s (NISKA)

- **Wersja A:** `C00 L1` `# ZERO -- E01 Scena 1 -- CLIP 00 (~7 s)`
- **Wersja B:** `C00 L4` `~10 s.`
- **Wpływ na generowanie:** Sprzeczność wewnątrz pliku; dla Seedance 2.5 długość klipu mieści się w 4–30 s (R003 seedance L66), więc zarówno ~7 s, jak i ~10 s jest dopuszczalne — trzeba wybrać jedną.
- **Decyzja:** Ustalić przy przebudowie [TECH].

### R-43 — F1 CLIP 0: „odległa muzyka kawiarni” vs „NO music score” (NISKA)

- **Wersja A:** `F1 L199` `distant cafe music barely audible`
- **Wersja B:** `F1 L202` `NO music score.`; `UAF L50` `NO music, NO score.`
- **Wpływ na generowanie:** Muzyka diegetyczna w tle łamie regułę „bez muzyki w klipie” (U04 L18 dopuszcza muzykę z kawiarni). Seedance 2.5 domyślnie generuje też muzykę (R003 seedance L64), więc opisana muzyka tła może wrócić jako podkład.
- **Decyzja:** Rozstrzygnąć muzykę diegetyczną w regule audio [PRODUKT] (razem z R-21, R-57).

### R-44 — F1 CLIP 0: „puste miasto” vs żyjące miasto (ŚREDNIA)

- **Wersja A:** `F1 L35` `Title: CLIP 0 — Establishing wide, empty morning city.`
- **Wersja B:** `SC L68` `Warszawa z zewnątrz. Tramwaj na Nowym Świecie. Ludzie z kawami`; `U03 L8` `Ludzie w kadrze — kobiety i mężczyźni razem, tłum żyjący.`
- **Wpływ na generowanie:** Tytuł klipu (pierwsze słowa promptu) sugeruje puste miasto, a sens sceny to mieszany tłum przed Zero Day (A08 L111). Opis sekund w F1 L174 jest zgodny z SC — sprzeczność wewnątrz F1.
- **Decyzja:** Poprawić tytuł promptu [TECH].

### R-45 — Napisy na ekranie: język i miejsce (w obrazie vs w montażu) (WYSOKA)

- **Wersja A:** `BP1 L3` `"WARSAW. 40 YEARS EARLIER."`; `BS3 L56` `Ekran: napis "T MINUS 14 DAYS".`; `BP2 L3` `"WARSAW. APPROX. 11 YEARS AFTER ARRIVAL."`
- **Wersja B:** `SC L186` `Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."`; `SC L289` `Napis: T MINUS 14 DNI`; `UAF L46` `any text into the video).`
- **Wpływ na generowanie:** Beaty mieszają napisy angielskie (P1, P2, sc. 3) i polskie (P3, P4: BP3 L4) i umieszczają je w kadrze; SC ma napisy polskie; UAF zakazuje tekstu w wideo. Seedance 2.5 pozwala zakazać napisów promptem („no subtitles”; R002 seedance L48); skuteczność wobec tekstu w scenografii — BRAK DANYCH.
- **Decyzja:** Napisy tylko w montażu, po polsku [PRODUKT]; lista napisów L-10.

### R-46 — Kwestie norweskie: po norwesku vs po angielsku z akcentem (WYSOKA)

- **Wersja A:** `SC L513` `AGA (po norwesku -- napisy polskie)`; `SC L711` `AGA (po norwesku -- napisy polskie)`; `SC L522` `DĄBROWSKI (po polsku, bierze ją na ręce)`
- **Wersja B:** `BP2 L26` `- Aga z mamą: po norwesku (napisy polskie). Aga z tatą: po angielsku.`; `BP3 L21` `Sceny z norweskim (Aga/Vera) — mówione po angielsku z norweskim akcentem Very, napisy PL w poście.`; `BS3 L46` `*(po norwesku — angielski voice-over/subtitle:)* "It's done."`; `BP4 L18` `Dialog po angielsku z norweskim akcentem Very (lip-sync); polskie napisy w poście.`
- **Wpływ na generowanie:** Trzy różne reguły (P2 po norwesku; P3 i P4 po angielsku z akcentem Very; sc. 3 „voice-over/subtitle”). Norweskiego nie ma na liście 11 języków mowy Seedance 2.5 (R002 seedance L23), a polski ma status BRAK DANYCH (R002 seedance L24). Dostawca zaleca wskazać język przed kwestią niechińską (R002 seedance L41), więc język każdej kwestii musi być zapisany w prompcie.
- **Decyzja:** Reguła językowa dla Very i Agi [KANON] (PLAN D11, AN1 D-10) + strategia dialogów [PRODUKT] (PLAN D3).

### R-47 — Polski Very z akcentem (łuk językowy) znika w wersji EN (ŚREDNIA)

- **Wersja A:** `SC L52` `Vera mówi po polsku przez cały E01 -- z wyraźnym norweskim akcentem.`; `SC L193` `VERA (do przechodzącej studentki, po polsku z silnym akcentem)`
- **Wersja B:** `BP1 L20` `Vera mówi z wyraźnym norweskim akcentem w angielskim`; `BP1 L88` `"Your Polish is good for your first few weeks here."`
- **Wpływ na generowanie:** SC buduje postać na stopniowym oswajaniu polszczyzny (L53–L54); w EN kwestia o „Polish” pada po angielsku. W polskim głosie z montażu łuk akcentu wraca tylko wtedy, gdy lektor/aktorka gra akcent.
- **Decyzja:** Strategia dialogów i głosu Very [PRODUKT]/[KANON] (PLAN D3, D11).

### R-48 — Wiedza widza o relacji Vera–Aga (ECHO-020) vs dokumenty (KRYTYCZNA)

- **Wersja A:** `A02 L68` `Aga jest córką Very. Widz nie wie. Nie dajemy żadnych wskazówek.`; `BS8 L70` `(widz nie wie jeszcze że to córka)`; `SC L16` `Widz nie wie jeszcze, że Aga jest córką Very.`
- **Wersja B:** `DECYZJE.md ECHO-020` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.`
- **Wpływ na generowanie:** Decyzja kanoniczna ECHO-020 (2026-11-27) jest nowsza od SC (nota L16, L41) i od materiałów; wskazówki aktorskie (A02 L64: „Nie podkreślamy podobieństwa fizycznego”) i kadrowanie sc. 8 (kontakt „Aga”, SC L824) są pisane pod wariant „widz nie wie”. Zapis w SC dopiero osobnym tematem (ECHO-020).
- **Decyzja:** Potwierdzić, że wsad realizuje ECHO-020 i jak (np. podobieństwo Very i Agi w obrazach referencyjnych) [KANON].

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
- **Wpływ na generowanie:** Lista ARP (sekcje 1–14) nie zawiera plików `ZERO_E01_produkcja/01–08`; skutkiem są nieaktualne napisy (U06 L63, L85), wieki (A01 L38; A08 L86) i nazwa wirusa (U05 L33; A08 L64).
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
- **Wpływ na generowanie:** Niejasne, czy wstawki mają inny kształt kadru (np. ekran TV w kadrze 16:9), czy pełny kadr 16:9 z grafiką; Seedance 2.5 przyjmuje jedno `ratio` na zadanie (R003 seedance L67), więc kształt kadru jest wspólny dla całego klipu.
- **Decyzja:** Ustalić sposób realizacji (klip + grafika w montażu) [PRODUKT].


---

## 3. Luki potrzebne do wsadu dla modelu wideo (z PROPOZYCJAMI uzupełnienia)

Każda luka: co jest w materiałach, czego brakuje do wsadu, dlaczego to potrzebne, **PROPOZYCJA** uzupełnienia (wyłącznie w tym raporcie; żaden plik źródłowy nie jest zmieniany) i oznaczenie, czy wymaga decyzji właściciela: **[KANON]**, **[PRODUKT]** albo **[TECH]** (bez decyzji, porządek techniczny).

Wymóg właściciela (ECHO-036): sceny rozbite **co do milisekundy** — kwestie, dźwięki tła i zdarzenia obrazu. Luka L-09 zbiera, czego materiałom brakuje pod tę precyzję; pozostałe luki też podają, jakie pola czasu są potrzebne.

### L-01 Wygląd postaci i referencje (obrazy referencyjne)
- **Stan:** opis wyglądu i danych postaci jest rozproszony (A02, A08 sek. 5, „SCENE CONSTANTS” w beatach, UAF, F1) i sprzeczny (R-05..R-12). Jedyne zapisane referencje to postacie Michał i Karolina w panelu „Postacie” Flow (UIF L19–L20; AHO L186–L187) — nie istnieją jako pliki obrazów w archiwum.
- **Brakuje:** jednego arkusza na postać i epokę: Karolina (19), Michał (22), Marta (38), Tomek (35), Vera (24 / ok. 35 / ok. 49 / ok. 52 / 64), Dąbrowski (30 / ok. 41 / ok. 55), Aga (4–5 / 19 / 34), Paweł (38), Joanna, Beata, Agnieszka, Ela, dyżurna, Marcin (tylko głos), prezenterka (ta sama w T-10 i T-1 — SC L1144), epidemiolog, premier, Wolska (bez zbliżenia), rzeczniczka WHO (ta sama osoba w dwóch ujęciach — SC L1191–L1192), operatorka ESA, lekarz z Berlina, doktorantka „Kaśka” (SC L676), studentka, pacjent ok. 45 l., dwie córki Agi (zdjęcie profilowe — SC L824–L825), martwi marynarze (sc. 15). Do każdej: twarz, wiek, włosy (kolor, długość, fryzura), budowa, kostium per scena/dzień, czego NIE nosi (zasada z UAB L4–L9), głos.
- **Dlaczego:** Seedance 2.5 trzyma postać przez obrazy referencyjne: `reference_image` 1–30 (2.5 flash 1–10), plus `reference_video` do 10 i `reference_audio` (R003 seedance L62), więc arkusz postaci = zestaw obrazów referencyjnych na zadanie. Tryb referencji nie łączy się z klatką startową ani końcową w jednym zadaniu (R003 seedance L62). Obrazy z prawdziwymi twarzami nie są przyjmowane bezpośrednio — tylko wyniki wygenerowane na tym samym koncie lub zasoby `asset://` (R003 seedance L29). Bez arkusza każda generacja wymyśla wygląd (UAB L5–L7).
- **PROPOZYCJA:** tabela „Postać × epoka × scena” z polami: wiek, opis twarzy (EN, do promptu), włosy, kostium, rekwizyty osobiste, zakazy, źródło obrazu referencyjnego (do wygenerowania raz i zatwierdzenia; patrz zastrzeżenie o twarzach i Q22), numer i kolejność w liście referencji (do 30; dostawca wskazuje kolejność referencji jako sposób przypisania postaci i głosu — R002 seedance L46), głos (opis EN + ewentualna referencja audio), oraz uwaga ECHO-020 (czy Aga ma być podobna do Very). **[KANON]** dla Karoliny (R-07), dinozaura (R-09), Marty (R-11), Very (R-12) i podobieństwa Very/Agi (R-48); **[TECH]** dla reszty.

### L-02 Lokacje
- **Stan:** opisy lokacji są w A08 (BSL-4, PSE, OIT, Nowy Świat), U03 i beatach; zablokowana lokacja jest tylko jedna — Nowy Świat/murek (UAF L32–L38; F1 sekcja BACKGROUND LOCK).
- **Brakuje:** rejestru lokacji z referencją obrazu i stałymi elementami dla: Nowy Świat (murek, budynek uczelni), sala PSE (układ stanowisk, telebim, **stałe miejsce szafy z teczką** — A08 L39), BSL-4 Oslo (boks, kamera przemysłowa w rogu, ściana z krzywą „Adam”), szpital Bielański (korytarz, sala z pacjentem, sala z wideokonferencją i oknem na korytarz, OIT, korytarz przy świcie, laboratorium z sc. 14), UW (korytarz wydziału, gabinet Dąbrowskiego — dwie epoki, laboratorium z tablicą), mieszkanie Very i Marka (kuchnia — P2 i P3, gabinet przy pakowaniu), Oslo (gabinet uniwersytecki, laboratorium nocne, mieszkanie Very, anonimowy hotel), salon Marty, pokój Karoliny (R-13), studio TV (dwa stany: czyste T-10, „brudne” T-1 — U03 L90), Genewa WHO, ESA Darmstadt, puste ulice Warszawy, Bałtyk/gazowiec LNG (sc. 15: 4 ujęcia, SC L1234–L1256).
- **Dlaczego:** obraz lokacji można podać jako `reference_image` (R003 seedance L62) albo jako klatkę startową `first_frame` (R003 seedance L60), ale nie obu naraz w jednym zadaniu (R003 seedance L62); bez stałych elementów lokacja „dryfuje” (problem opisany w F1E i AHO L162).
- **PROPOZYCJA:** karta lokacji: nazwa, sceny, pora dnia, stałe obiekty i ich położenie L/P, ruchome elementy, światło, dźwięk tła (wiąże się z L-11), obraz referencyjny. **[TECH]**; dla mieszkania Very/Marka w dwóch epokach i dla pokoju/mieszkania Karoliny **[KANON, lekki]**.

### L-03 Paleta i światło na osi czasu
- **Stan:** trzy palety (A01 L22–L26; SC L13, L23–L24, L66, L261–L262), ogólna zasada „ciepło barw opada o kilka stopni” w sc. 7–11 (A01 L12) i „kamera chłodna” w sc. 12–14 (A01 L14); w beatach opisy nastroju per scena.
- **Brakuje:** wartości per segment (pora dnia, kierunek i temperatura światła, nasycenie, ziarno, „stopień” opadania ciepła między T-14 a T0), reguły dla wstawek (kompresja, „gorsza o jeden stopień” — U03 L88), osobnej palety sc. 15 (świt, stalowa woda, mgła — SC L1235). Brak też zgodności ze stanem mapy PSE (R-50, R-51).
- **PROPOZYCJA:** tabela „segment × T × pora × paleta × światło × grade”, z jednym zdaniem EN do każdego promptu; wspólna korekcja barwna w montażu (jak UIF L117). **[TECH]**, z akceptacją właściciela jako look serialu **[PRODUKT]**.

### L-04 Format i proporcje
- **Stan:** 16:9 dla Flow (UIF L26–L28, L118); wstawki jako „zmiana formatu obrazu” (U03 L88) albo „16:9 z paskiem” (A08 L48) — R-67.
- **Brakuje:** rozdzielczości docelowej, zapisu czasu w klatkach (24 fps, patrz niżej), zasady dla wstawek i ekranów (telefon, laptop, monitor ESA, mapa).
- **Dlaczego:** Seedance 2.5 ma proporcje m.in. 16:9, 21:9, 9:16 i `adaptive` — w trybach obraz-do-wideo, przedłużania i edycji tylko `adaptive` (R003 seedance L67), czyli proporcje klipu wynikają z klatki wejściowej; rozdzielczości 480p, 720p, 1080p, 4k (domyślnie 720p), a 2.5 flash do 720p (R003 seedance L65). Liczba klatek: 24 fps (R001 seedance L27; ECHO-048), czyli 1000 ms / 24 = 41,667 ms na klatkę — czas zdarzenia w osi „co do milisekundy” jest w praktyce wielokrotnością tego kroku.
- **PROPOZYCJA:** 16:9 dla wszystkich klipów i klatek wejściowych; rozdzielczość do decyzji **[PRODUKT]** (koszt 0,56862 USD/s przy 1080p: R001 seedance L18); oś ms z dodatkową kolumną numeru klatki (24 fps) **[TECH]**; wstawki TV jako pełny kadr 16:9 z grafiką/paskiem dodawanym w montażu **[PRODUKT]**.

### L-05 Dialogi: angielski w klipie, polski głos w montażu
- **Stan:** reguła „dialog EN (lip-sync), polskie napisy w poście” (UAF L45–L46; UIF L10–L11); AHO L214–L216: polski lektor nakładany w montażu; tabela PL→EN tylko dla sc. 1 (AHO L271–L278) i to w wersji skróconej (np. „Skąd masz takie rzeczy?” zamiast SC L76 „Skąd ty w ogóle masz takie rzeczy.”). Beaty mają EN dla sc. 2–12, P1–P4, wstawek i sc. 14.
- **Brakuje:** (a) EN dla sc. 13 (brak pliku) oraz dla dwóch kwestii Marty z sc. 1 w Clip00–11, BS1 i F1 (R-36; w V4 brzmienie EN jest — V4 L307, L312); (b) reguły dla kwestii norweskich (R-46) i polszczyzny Very (R-47); (c) zasady, jak polski głos z montażu ma się zgrać z ruchem ust wygenerowanym dla EN (różna długość kwestii); (d) jednej tabeli kwestii PL kanon ↔ EN.
- **Dlaczego:** w Seedance 2.5 dialog pisze się w prompcie, a dla dialogu niechińskiego dostawca zaleca wskazać język przed kwestią (R002 seedance L41); oficjalna lista mowy to 11 języków bez polskiego i bez norweskiego (R002 seedance L23), polski = BRAK DANYCH (R002 seedance L24); niezależnego testu polskiej mowy w Seedance nie znaleziono (R002 seedance L44). Lip-sync jest opisany dla serii 2.5 (R002 seedance L25), a polski głos ma powstać poza modelem (ECHO-048) — ruch ust wygenerowany dla EN nie będzie odpowiadał polskiej mowie bez dopasowania w montażu.
- **PROPOZYCJA:** tabela kwestii (wszystkie 23 segmenty): ID kwestii, segment, mówca, on/offscreen (telefon, radio, TV), tekst PL dosłownie z SC (z numerem linii), tekst EN do promptu jako PROPOZYCJA (G2), liczba słów i sylab PL/EN, czas PL i EN przy ustalonym tempie, język mowy w klipie, uwagi aktorskie z U07. Strategia (EN w klipie + polski głos spoza modelu / polski bezpośrednio / bez ruchu ust) **[PRODUKT]** (PLAN D3, Q5); język Very i Agi **[KANON]** (PLAN D11).

### L-06 Ciągłość rekwizytów
- **Stan:** U05 opisuje inserty teczki, swetra, fiolki, karteczki, telefonu, mapy PSE, artykułu i dłoni oraz listę „ciągłości” (U05 L96–L105); część wpisów jest sprzeczna z SC (R-13, R-49..R-51, R-53, R-54).
- **Brakuje:** jednego rejestru rekwizytów z wyglądem i stanem **per scena**: teczka (biurko sc. 2 → szafa sc. 2, 6, 14; czy pojawia się w sc. 14 — R-28), sweter (nadruk — R-09; sc. 1 na Michale, sc. 10 krzesło/fotel → w rękach Karoliny, sc. 14 fotel ×2 — R-13), telefon Karoliny (treści i godziny SMS: 18:23 T-7, 09:47 T-5, „wczoraj, wieczór” sc. 10; czarny ekran sc. 14), drugi telefon Marty i SMS do Agi (SC L415–L418), telefon Very i kontakt „Aga” ze zdjęciem (SC L824–L825), karteczka żółta, fiolka (pełna → pusta), ściana z krzywą „Adam” (sc. 3) i tablica „Adam.” (P4), wydruk z przypisem (sc. 8) i strona artykułu z przypisem (P4) — dwa różne teksty (R-54), mapa PSE (4 stany), mapa świata (sc. 14, dwa ujęcia), monitor EKG, termos (sc. 4 tylko w dialogu), tablica z dwoma kolorami pisma (P2), czerwony segregator (P2), krzesełko dziecięce (P2), pudełka i walizka (P3), kubki i przewrócone krzesło (sc. 14), ekran ESA „ARES IV -- SIGNAL INTERRUPTED.” (SC L1188), ekran nawigacji gazowca „SWINOUJSCIE -- GAZOPORT” (SC L1250–L1251).
- **PROPOZYCJA:** rejestr: rekwizyt, wygląd (EN), sceny, stan w każdej scenie, kto trzyma/gdzie leży (L/P), tekst na rekwizycie (dosłownie z SC), czy generowany w klipie czy dodawany w montażu (teksty ekranów — L-10). **[TECH]**; R-09, R-13, R-28 **[KANON]**.

### L-07 Brakujące beaty sc. 13 i sc. 15 (oraz kwestie Marty w sc. 1)
- **Stan:** brak pliku beatów sc. 13 i sc. 15; sc. 15 nie występuje w żadnym materiale produkcyjnym (R-01); jedyna wzmianka w archiwum to handoff AHO L101–L103 (jednoakapitowy opis „nowej końcówki”, bez kadrów, dźwięku i czasu — przydatny tylko jako potwierdzenie zakresu, źródłem treści pozostaje SC). W sc. 1: kwestie Marty bez tekstu w Clip00–11, BS1 i F1 (R-36; tekst EN jest w V4); Clip10 istnieje i jest zgodny z BS1 BEAT 10 (R-37 wycofana).
- **PROPOZYCJA (tylko z SC, bez nowych zdarzeń i kwestii):**
  - **Sc. 13** (SC L1106–L1137): B0 korytarz o świcie, Aga na krześle przy ścianie, oczy suche (L1110–L1111); B1 Joanna podchodzi i siada obok, cisza (L1113); B2 Joanna „O której?” (L1116); B3 Aga „O czwartej czternaście.” (L1119), Joanna kiwa głową (L1121); B4 Aga po długiej chwili „Ilu mamy nowych od północy?” (L1124); B5 Joanna „Nie liczyłam.” (L1127); B6 Aga „Policz. I przygotuj drugie piętro -- będziemy potrzebować miejsca.” (L1130–L1131); B7 Aga wstaje, prostuje się, odchodzi korytarzem plecami do kamery, nie odwraca się (L1133–L1137). Dźwięk: tylko kroki (U04 L37). Waga emocjonalna z U07 L123–L131.
  - **Sc. 15** (SC L1226–L1260): U1 bardzo szeroko z góry — gazowiec LNG, cztery kopuły, kilwater, nikogo na pokładzie (L1234–L1238); U2 pokład bliżej — flaga, pusty mostek, ciała marynarzy, mewa siada i odlatuje, trzeszczący metal, lina o maszt „raz, drugi” (L1240–L1245); U3 detal mostka — czerwona lampka, ekran nawigacji, napis „SWINOUJSCIE -- GAZOPORT” (L1247–L1251); U4 szeroko — statek wychodzi z kadru ku lądowi i światłom terminalu (L1253–L1256); cisza dłuższa niż wygodna (L1258); czarny ekran (L1260). Bez muzyki (L1230). Wymaga sprawdzenia filtrów treści (ciała) — L-17.
  - **Sc. 1:** w bazie wybranej w Q3, jeśli nie ma w niej tekstu, dodać dwie kwestie Marty jako głos z telefonu (brzmienie EN: V4 L307, L312 — PROPOZYCJA do akceptacji); Clip10 istnieje (C10) i nie wymaga uzupełnienia.
- Oznaczenie: **[TECH]** (treść wprost z SC); struktura końca odcinka (R-26) **[KANON]**.

### L-08 Spis przejść
- **Stan:** U06 ma 22 przejścia w starej kolejności, bez sc. 15 i z błędnymi napisami (R-01..R-04, R-27).
- **Brakuje:** przejść 2→P1, P1→3, 3→4 (kolejność SC), 14→15, 15→koniec; długości przenikań (DISSOLVE) i mostów dźwiękowych (S11→S12 beep — U06 L141; S12→S13 milknący monitor — A08 L75); typu i długości czerni (R-27); informacji, które przejście wymaga ciągłości klatek (`last_frame` → `first_frame`), a które jest cięciem montażowym (UIF L94–L104 rozróżnia te przypadki).
- **PROPOZYCJA:** spis przejść w kolejności SC, po jednym wierszu na segment (przejście wychodzące; segmentów jest 23: 15 scen, 4 bloki przeszłości i 4 wstawki; ostatni wiersz to wyjście z sc. 15 do napisów końcowych) oraz osobny wiersz dla czerni środkowej sc. 14 (SC L1211, R-27). Pola wiersza: od → do, typ, czas w ms (start/koniec nakładki), dźwięk przez cięcie (co, od ms do ms, poziom), napis wchodzący, czy klatka końcowa klipu A jest klatką startową klipu B. **[TECH]**; kolejność (R-02) **[KANON]**; typ czerni **[PRODUKT]**.

### L-09 Precyzja „co do milisekundy” — czego brakuje materiałom
1. **Rozdzielczość czasu:** wszystkie materiały podają przedziały w pełnych sekundach (ARS „0–3s”, F1 „5–9 s”, V4 „0-3s” w V4 L305, beaty „~7 s”); żadna wartość nie jest w ms ani w klatkach.
2. **Nierozdzielony zapas czasu:** 110 pól „Czas ujęcia” rozpiski sumuje się do 1332 s (22 min 12 s), a „przyjęte” czasy do 3540 s (59 min 00 s) — 2208 s (36 min 48 s) nie jest przypisane do żadnego ujęcia ani zdarzenia (R-14..R-16). Dla porównania 22 deklaracje „**CZAS …**” sekwencji dają 1291 s (21 min 31 s) i nie zgadzają się z sumą ujęć (R-16: P2, P3, P4, sc. 14). Oś ms nie może powstać z sum, tylko z ujęć.
3. **Tempo mowy:** trzy wartości dla polskiego (R-18), brak dla angielskiego, liczby słów liczone błędnie (R-17); brak pauz między kwestiami (np. „Krótka cisza po stronie Marty”, SC L398; „po dłuższej chwili”, SC L1090) wyrażonych w ms.
4. **Kto mówi kiedy:** brak tabeli „mówca / start ms / koniec ms / tekst” dla żadnej sceny; F1 i V4 mają tylko przybliżenia w sekundach (np. F1 L1132–L1133; V4 L305–L312).
5. **Dźwięki tła i efekty:** wyłącznie opisowo (U04 sek. „Sound design”, A08); jedyne zdarzenia z czasem to F1 CLIP 0 (tramwaj 0–4 s, gołębie ~2 s, dzwonek ~6 s — F1 L196–L199) i U04 L24/L62 („cisza przez 3 sekundy”). Brak startu/końca/poziomu dla: wibracji telefonu (SC L90), głosu z telefonu (sc. 1, 5), radia Marcina (sc. 5), telefonu wewnętrznego (sc. 6), beepu EKG (sc. 12, rytm i moment milknięcia), syren przy punktach mapy (SC L1163–L1164, L1202), szelestu karteczki i szumu wentylacji (sc. 3), sygnału i poczty głosowej (T-5), automatu „Numer jest chwilowo niedostępny.” (sc. 10), trzeszczenia metalu i uderzeń liny (sc. 15, „raz, drugi”).
6. **Poziomy:** brak jakiejkolwiek skali głośności (dB/LUFS lub poziomów względnych) dla dialogu, ambientu, efektów i muzyki.
7. **Zdarzenia obrazu:** gesty i ruchy (np. „Bierze jej rękę”, SC L87; „Zasłania obiektyw”, SC L276; „Kciuk przy przycisku. Nie naciska.”, SC L828) mają w F1 i ARS tylko sekundę lub przedział; brak klatki kluczowej dla `first_frame`/`last_frame`.
8. **Napisy i teksty na ekranie:** brak czasu wejścia/wyjścia napisów T i P1–P4, pasków TV, SMS-ów, ekranów (L-10).
9. **Muzyka:** jedyna wartość czasowa to „Rosną przez 40 sekund” (U04 L39); brak punktów synchronizacji z cięciami.
10. **Liczba klatek:** żaden materiał nie podaje klatek; Seedance 2.5 generuje 24 fps (R001 seedance L27; ECHO-048), czyli 41,667 ms na klatkę (L-04).
11. **Tolerancja i weryfikacja:** żaden dokument nie mówi, jaką odchyłkę od planu uznajemy za błąd ani jak ją mierzyć. Zatwierdzone badania nie opisują, czy Seedance 2.5 trafia w zadany czas zdarzenia (BRAK DANYCH), ani parametru czasu zdarzenia; `seed` daje tylko „similar results” bez gwarancji identyczności (R003 seedance L68).
- **PROPOZYCJA:** „master timeline” per scena: wiersz = zdarzenie (obraz / kwestia / dźwięk / muzyka / napis), kolumny: ID, start ms, koniec ms, klatka start/koniec (24 fps), warstwa, mówca/źródło, treść (PL dosłownie z SC; EN jako PROPOZYCJA), poziom, klip Seedance i offset w klipie, źródło (SC Lnn). Zasada: oś ms jest planem wzorcowym; precyzję zapewnia montaż i weryfikacja (transkrypcja ze znacznikami słów, porównanie z planem, tolerancja do ustalenia, powtórka klipu), nie sam model. **[TECH]**; tolerancja i tempo **[PRODUKT]**. (Ten sam kierunek opisuje ECHO-036 pkt 3.)

### L-10 Napisy ekranowe i teksty w kadrze
- **Stan:** napisy T i P1–P4 w SC są po polsku (SC L186, L289, L431, L615, L869); beaty mają je częściowo po angielsku i w kadrze (R-45); UAF zakazuje tekstu w wideo (UAF L45–L46); Seedance 2.5 pozwala zakazać napisów promptem („no subtitles”; R002 seedance L48).
- **Brakuje:** listy wszystkich tekstów na ekranie z decyzją „w klipie / w montażu”: napisy T i P, paski TV (SC L364, L593–L595, L932), SMS-y (SC L417–L418, L600–L602, L853–L854, L984–L985), nagłówek portalu (SC L813), strona tytułowa i przypisy (SC L818–L819, L877–L879, L889), krzywa „Adam” i tablica „Adam.” (SC L273, L919), wyświetlacz „Karolina” (SC L383), ekran ESA (SC L1188), ekran nawigacji gazowca (SC L1250–L1251), napisy polskie do kwestii norweskich i angielskich (SC L281, L1194).
- **PROPOZYCJA:** tabela tekstów: tekst dosłownie z SC, segment, typ (napis / grafika / tekst w scenografii), miejsce realizacji, start/koniec ms. Teksty w scenografii, które model ma wygenerować czytelnie (np. „Adam”), sprawdzać osobno; czytelność tekstu w obrazie Seedance 2.5 — BRAK DANYCH w badaniach. **[PRODUKT]** (gdzie realizować), reszta **[TECH]**.

### L-11 Dźwięk w dwóch warstwach (klip vs montaż)
- **Stan:** sprzeczne reguły muzyki (R-21..R-24, R-43, R-57).
- **PROPOZYCJA:** zapisana reguła: warstwa klipu = dialog + ambient + efekty, bez muzyki i bez napisów (zakaz wpisany w każdy prompt: „no BGM”, „no subtitles” — mechanizm z R002 seedance L48; `generate_audio: false` wyłączyłoby całe audio, także dialog, a zakaz BGM bywa niepełny — R002 seedance L27); warstwa montażu = muzyka wg jednej mapy (U04 po ujednoliceniu z SC), lektor/głos PL, napisy. Muzyka diegetyczna (kawiarnia sc. 1, jingle T-10) — osobna decyzja. **[PRODUKT]** (ECHO-008: reguła audio należy do właściciela).

### L-12 Statyści i demografia w kadrze
- **Stan:** zasada „kobiety i mężczyźni razem” tylko dla sc. 1 (U03 L8, A08 L111–L113) i „mix płci” dla sali PSE w sc. 2 (A08 L34).
- **Brakuje:** reguły dla każdej sceny przed T0 (szpital, studio, ulice w T-7 — kolejki), w T0 (puste ulice, sala PSE z trzema kobietami) i T+8 (sc. 15: martwi mężczyźni). Model sam dobierze statystów.
- **PROPOZYCJA:** kolumna „statyści (płeć, liczba, aktywność)” w karcie sceny. **[TECH]**.

### L-13 Wstawki medialne
- **Brakuje:** decyzji o markach (TVN, TVN24, CNN, WHO — A08 L49; PLAN D15), jednego wizerunku prezenterki dla T-10 i T-1 (SC L1144), realizacji ekranów wielu kanałów (T-7) i telefonu Karoliny jako osobnego insertu (A08 L58).
- **PROPOZYCJA:** wstawki generować jako czyste kadry studia/ulicy, a paski, logotypy i ekrany telefonu dodawać w montażu (spójnie z L-10). **[PRODUKT]** (marki), **[TECH]** (realizacja).

### L-14 Głosy postaci
- **Stan:** jedynie opis akcentu Very (BP1 L108) i barwy w kilku beatach.
- **Brakuje:** arkusza głosów (wiek, barwa, tempo, akcent, wymowa) i decyzji, czy używać referencji audio w Seedance.
- **Dlaczego:** Seedance 2.5 przyjmuje `reference_audio` jako referencję barwy głosu — do 10 klipów po 2–30 s, łącznie do 30 s; 2.5 flash do 5 klipów (R002 seedance L28); klatki startowej nie można łączyć z `reference_audio` (R002 seedance L30). Czy referencja z polskiej próbki daje polską mowę — BRAK DANYCH (R002 seedance L24). Dostawca opisuje, że przy referencji audio głos w wyniku może znacznie odbiegać od referencji (dokumentacja serii 2.0; R002 seedance L50). Wymóg ECHO-047 (wymowa, akcent, tembr, mimika; wpis ECHO-047 w `DECYZJE.md`) rozszerza arkusz o te pola.
- **PROPOZYCJA:** arkusz głosów EN (do klipu) i PL (do montażu) dla każdej mówiącej postaci, z polami: wiek, barwa, tempo, akcent, wymowa, mimika towarzysząca; przy scenach z wieloma mówcami (sc. 11: Marta, Beata; sc. 14: rzeczniczka, Aga) zaplanować kolejność referencji i ewentualny podział na klipy (R002 seedance L46). **[PRODUKT]** (głosy syntetyczne vs nagrane), **[TECH]**.

### L-15 Plan klipów pod zakres 4–30 s
- **Stan:** beaty ~7 s i klipy ≤ 10 s (R-29); sc. 1 ma 7 klipów w F1 i w V4 oraz 12 w Clip00–11 (R-40).
- **PROPOZYCJA:** dla każdej sceny tabela klipów: ID klipu, zakres zdarzeń z master timeline (L-09), długość całkowita 4–30 s, tryb (T2V / I2V z `first_frame` / I2V z `first_frame`+`last_frame` / referencje: `reference_image`, `reference_video`, `reference_audio` / przedłużanie), liczba obrazów referencyjnych (do 30), ostatnia klatka → następny klip, liczba prób. Zasady pomocnicze: (1) tryby obraz-do-wideo i referencji wykluczają się w jednym zadaniu (R003 seedance L62; R002 seedance L54), więc dla każdego klipu trzeba wybrać, czy tożsamość postaci niesie klatka startowa, czy obrazy referencyjne (Q21); (2) ten sam kadr i ciągła akcja → jeden dłuższy klip (zamiast Extend z Flow); (3) zmiana planu, kąta, miejsca, insert → nowy klip z klatką startową, a `return_last_frame: true` zwraca URL ostatniej klatki do łańcuchowania klipów (R003 seedance L41) — to przeniesienie metody A/B z UAB L12–L31; (4) limit 3 zadań równoległych na koncie indywidualnym (R003 seedance L48) wpływa na harmonogram. **[TECH]**; wariant 2.5 / 2.5 flash i rozdzielczość **[PRODUKT]**.

### L-16 Kontrola jakości po klipie
- **Stan:** checklista Flow (UIF L121–L128; BS1 L83–L84) dla sc. 1.
- **PROPOZYCJA:** checklista dla Seedance 2.5 dla każdej sceny: zgodność z kartą postaci i rekwizytu, strony L/P, kto mówi i czy usta innych są zamknięte, brak muzyki i napisów, pomiar startu/końca kwestii (transkrypcja ze znacznikami słów) i porównanie z master timeline w tolerancji, ciągłość ostatniej/pierwszej klatki. **[TECH]**.

### L-17 Filtry treści i ograniczenia
- **Brakuje:** sprawdzenia, czy Seedance 2.5 przyjmie: wysypkę na szyi pacjenta (sc. 4), ciała na pokładzie (sc. 15), laboratorium BSL-4 z fiolką, realne marki i instytucje (WHO, ESA, TVN). Badania RESEARCH-001..008 tego nie opisują; opisują natomiast ograniczenie referencji z prawdziwymi twarzami — przyjmowane są tylko wyniki wygenerowane na tym samym koncie lub zasoby `asset://` (R003 seedance L29).
- **PROPOZYCJA:** dołączyć te sceny do testu przed pełnym wsadem; obrazy referencyjne postaci przygotować zgodnie z tym ograniczeniem (L-01, Q22). **[PRODUKT]**.

---

## 4. Tablica przenoszalności na Seedance 2.5 (ECHO-048)

Podstawa: zatwierdzone badania R001, R002 i R003 (pliki `seedance.md`) oraz R005. Parametry Seedance 2.5 przyjęte w tej tablicy (z odnośnikiem): klip **4–30 s** (R003 seedance L66; R001 seedance L18); 2.5 flash 4–30 s, maks. 720p (R001 seedance L23); **24 fps** (R001 seedance L27); proporcje m.in. 16:9, w trybach obraz-do-wideo, przedłużania i edycji tylko `adaptive` (R003 seedance L67); rozdzielczości 480p–4k, domyślnie 720p (R003 seedance L65); **klatka startowa i końcowa** `first_frame` / `last_frame` (R003 seedance L60–L61), dla 2.5 flash klatka końcowa BRAK DANYCH (R005 L152); **obrazy referencyjne** `reference_image` 1–30 (flash 1–10), `reference_video` do 10 i `reference_audio` (R003 seedance L62); tryby klatek i referencji **nie łączą się** w jednym zadaniu (R003 seedance L62; R002 seedance L54); przedłużanie `omni_reference_task_type: "extend"`, wejście łącznie ≤ 30 s (R003 seedance L63); audio `generate_audio` domyślnie `true`: mowa, efekty, muzyka (R003 seedance L64); lip-sync i co najmniej dwóch mówców (R002 seedance L25–L26); zakaz muzyki i napisów promptem („no BGM”, „no subtitles”; R002 seedance L48), zakaz bywa niepełny (R002 seedance L27); **11 języków mowy bez polskiego i bez norweskiego**, polski BRAK DANYCH (R002 seedance L23–L24); `seed` bez gwarancji identyczności (R003 seedance L68); brak osobnej ścieżki audio w wyniku (R002 seedance L29); obrazy referencyjne z prawdziwymi twarzami tylko przez `asset://` albo jako wyniki z tego samego konta (R003 seedance L29); droga dostępu: API oficjalne (BytePlus ModelArk, Volcengine Ark), oficjalnego serwera MCP brak (R003 seedance L20–L21, L92) — wybór drogi należy do właściciela (ECHO-027).

### 4a. Przenosi się na Seedance 2.5 bez zmian (treść, nie forma)

| Treść | Dokument | Uwagi |
|---|---|---|
| Zasada stron kadru: Michał LEWA, Karolina PRAWA, bez odbicia lustrzanego | UAF L16–L19; F1 sekcja POSITIONS | regułę trzeba wpisywać w każdy prompt (patrz 4b) |
| Jeden dinozaur, Karolina bez swetra, bez obrączek i biżuterii | UAF L22–L28; UAB L4–L9; F1E | po decyzji R-07 i R-09 |
| Statyczne tło, tylko tramwaj, przechodnie, gołębie się ruszają | UAF L32–L38 | — |
| Światło sc. 1: złote, nisko z LEWEJ, ziarno, bez flar | UAF L40–L42 | — |
| Dialog po angielsku, polskie napisy i głos w montażu, nigdy tekstu w obrazie | UAF L45–L46 | w Seedance dodatkowo „no subtitles” w prompcie (R002 seedance L48); język kwestii wskazany przed kwestią (R002 seedance L41) |
| Jedna osoba mówi naraz, pozostali z zamkniętymi ustami | UAF L47–L48; UIF L11 | reguła promptu; model dopuszcza co najmniej dwóch mówców (R002 seedance L26) |
| Tempo: kwestia zaczyna się w ~0,5–1 s klipu, bez martwej ciszy na końcu | UAF L52–L58 | punkt wyjścia do osi ms (L-09) |
| Ruch subtelny, bez przesady | UAF L61–L62 | — |
| Język kamery, kadry otwierające/kluczowe/końcowe | U03 (sceny 1, 2, 3, P1, 4, 5, P2, 6, 12, 14) | po korekcie R-02, R-25, R-26, R-50 |
| Lista insertów i ich sens | U05 | po korekcie R-13, R-49, R-50, R-51, R-53, R-54 |
| Podtekst i wskazówki aktorskie | U07 | jako opis emocji w prompcie, kwestie z SC (R-60) |
| Scenografia BSL-4, PSE, OIT, studio, mapa świata | A08 sek. 1–4, 6 | po korekcie R-52, R-53 |
| Opisy akcji, blocking i kwestie EN z beatów sc. 2–12, P1–P4, wstawek, sc. 14 | BS2–BS12, BP1–BP4, BW*, BZD | po korekcie R-45, R-46, R-56, R-61 |
| Opisy twarzy, rąk, wzroku, sekund akcji w sc. 1 | F1/F1E sekcje FACE & GAZE, HANDS, BLOCKING | jako wzór szczegółowości; kwestie z SC (R-34) |
| Montaż końcowy: napisy PL, wspólny grade, mosty dźwiękowe | UIF L112–L118; AHO L214–L216 | narzędzie montażowe poza zakresem |

### 4b. Wymaga przekształcenia

| Element w materiałach | Dokument | Odpowiednik w Seedance 2.5 | Podstawa |
|---|---|---|---|
| Beaty ~7 s i klipy ≤ 10 s (Flow), 8 s (Veo) | BS*, BP*, BZD; UIF L10; UAF L8 | klipy 4–30 s, kilka beatów w jednym klipie przy tym samym kadrze; ujęcia krótsze niż 4 s cięte z dłuższego klipu w montażu | R003 seedance L66 |
| „Save frame” → „Start Image”, screenshot ostatniej klatki (Win+Shift+S) | UAB L20–L27; UIF L58–L73 | ostatnia klatka klipu A jako `first_frame` klipu B (opcja `return_last_frame` zwraca URL ostatniej klatki); dla zamknięcia ujęcia także `last_frame` (2.5; flash BRAK DANYCH); proporcje klipu z klatki (`adaptive`) | R003 seedance L41, L60–L61, L67; R005 L152 |
| Entity / „Postacie” w panelu Flow | UIF L19–L20, L35–L36; UAB L25 | obrazy referencyjne `reference_image` (do 30; flash do 10) w zadaniu w trybie referencji | R003 seedance L62 |
| Entity i klatka startowa w jednym generowaniu | UIF L63–L64; UAB L23–L25 | **nie w jednym zadaniu**: albo `first_frame` (+`last_frame`), albo referencje; w trybie klatek tożsamość postaci niesie obraz klatki (Q21) | R003 seedance L62; R002 seedance L54 |
| Głos postaci (brak w Flow) | — | `reference_audio` jako referencja barwy głosu (do 10 klipów, 2–30 s; flash do 5); polski głos spoza modelu (ECHO-048) | R002 seedance L28 |
| „Instrukcje dla agenta” (stałe zasady wklejane raz) | UAF L1–L5; BS1 L3–L4 | brak odpowiednika w zbadanych źródłach (BRAK DANYCH) — blok stałych zasad w każdym prompcie (R-32) | UVK L34; R003 seedance L59 |
| Extend +7 s w SceneBuilder (metoda A) | UAB L14–L18; UIF L79–L86 | jeden klip do 30 s albo przedłużanie wideo jako osobny tryb (wejście łącznie ≤ 30 s, droższe) albo cięcia z `first_frame` | R003 seedance L63, L66; R001 seedance L56 |
| „4x warianty” w jednym generowaniu | UIF L25 | osobne zadania (limit 3 równoległych na koncie indywidualnym); `seed` daje tylko „similar results” | R003 seedance L48, L68 |
| Zakaz muzyki z panelu agenta | UAF L50 | „no BGM” w każdym prompcie + kontrola pliku; `generate_audio: false` wyłączyłoby całe audio; zakaz bywa niepełny | R002 seedance L27, L48 |
| Napis „ZERO” w CLIP 0 i napisy T/P w kadrze | F1 L188; V4 L77; C00 L4; BP1 L3 | „no subtitles” w prompcie; tytuł i napisy w montażu | R002 seedance L48 |
| Kwestie norweskie i polskie Very | SC L281, L513–L520, L711–L756, L900–L901; BP2 L26; BP3 L21 | norweski i polski poza listą 11 języków; do decyzji: EN z akcentem, mowa bez ruchu ust i głos w montażu, albo test | R002 seedance L23–L24 |
| Dwie osoby mówiące w jednym klipie (F1 CLIP 5) vs „jedna osoba na klip” | F1 L1131; UIF L11 | dopuszczalne kilka kwestii kolejno w jednym klipie (co najmniej dwóch mówców), do decyzji (Q7) | R002 seedance L26, L46 |
| Rozpiska sekundowa | ARS | master timeline w ms z kolumną klatki (24 fps; 41,667 ms na klatkę) | R001 seedance L27; L-09 |
| Szablon promptu Flow (meta, identity lock, positions, look, background, light, camera, face, hands, legs, blocking, audio, negative) | F1 | szablon promptu EN z sekcją audio (kto mówi co, ambient, efekty, „no BGM”) | R002 seedance L48 |

### 4c. Tylko Flow/Veo lub Kling (nie przenosi się na Seedance 2.5)

| Element | Dokument | Powód |
|---|---|---|
| Panel „Instrukcje dla agenta” w Flow | UAF L1–L5 | funkcja interfejsu Flow |
| SceneBuilder, „Dodaj do sceny/Filmu”, Extend +7 s, łańcuch do ~148 s | UIF L79–L86, L106–L110; UAB L14–L18, L34–L44 | funkcje Flow/Veo |
| Ograniczenia Omni Flash (brak Extend, 10 s) i spór o pierwszą klatkę w Omni Flash | UAB L34–L41; UVK L9 | dotyczy Google (R-31) |
| Throttling Flow („system zajęty”), plan Google AI Pro | UIF L22–L23; AHO L185, L218 | dotyczy Google |
| Długości 4/6/8/10 s, „do not exceed 10 s” | UIF L24; F1 każdy CLIP „Duration”; V4 L4 („max 9 seconds”) | limit Flow/Veo (R-29) |
| Tabela i wnioski porównania Veo vs Kling 2.6/3.0 (cena, extend, 10 s) | UVK L5–L39 | dotyczy Kling 2.6/3.0, nie Seedance; ECHO-027 (bez rankingu) |
| Wskazówki „jeśli Veo 3 pisze zajęty — Fast/Flash” | UIF L22–L23 | dotyczy Google |
| Ograniczenie Veo dotyczące twarzy realnych osób | AHO L192 | dotyczy Veo; dla Seedance — L-17 |

---

## 5. Decyzje wymagane od właściciela (tylko pytania)

Zasada: decyzje kanoniczne i produktowe są tu wyłącznie pytaniami; raport ich nie rozstrzyga (G3, ECHO-027). Kolejność: Q1–Q22 zaczynają od pytań blokujących wsad Sceny 1 i arkusze postaci; Q23–Q31 dotyczą pozycji o mniejszym wpływie na Scenę 1. Każda rozbieżność z decyzją [KANON] lub [PRODUKT] w sekcji 2 występuje w kolumnie „Rozbieżności/luki” co najmniej jednego pytania.

| # | Pytanie | Typ | Rozbieżności/luki |
|---|---|---|---|
| Q1 | Jakie włosy (kolor, długość, fryzura) ma Karolina w całym E01: jasne (A02, beaty sc. 9–10) czy ciemnobrązowe do ramion (Flow, F1, handoff)? | KANON | R-07, L-01 |
| Q2 | Czy dinozaur na swetrze Michała ma okulary (SC L73) i jaki ma kolor? | KANON | R-09 |
| Q3 | Która wersja Sceny 1 jest bazą do przebudowy pod Seedance 2.5: V4 (7 klipów, max 9 s, komplet kwestii z SC), Clip00–11 (12 × ~7 s, bez tekstu kwestii Marty), beaty BS1, F1/F1E (CLIP 0–6, bez 6 kwestii), czy nowy podział budowany bezpośrednio z SC? Co z kwestiami Marty, jeśli baza nie ma ich tekstu (brzmienie EN istnieje w V4 L307, L312)? | PRODUKT | R-34, R-36, R-38, R-40 |
| Q4 | Czy reguła audio to „dwie warstwy”: w klipie dialog + ambient + efekty bez muzyki i bez napisów, a muzyka (wg mapy U04) w montażu? Czy dopuszczamy muzykę diegetyczną (kawiarnia, jingle TV) w klipie? | PRODUKT | R-21, R-22, R-43, R-57, L-11 |
| Q5 | Przy polskim głosie powstającym poza modelem (ECHO-048): czy ruch ust w klipie ma odpowiadać angielskiej kwestii z promptu (lip-sync) i być dopasowany w montażu, czy klipy mają unikać ruchu ust w mowie (głos PL jako off), czy próbujemy polskiego wprost (status BRAK DANYCH)? | PRODUKT | L-05 (PLAN D3) |
| Q6 | W jakim języku w klipie mają paść kwestie norweskie (Vera, Aga) i polskie kwestie Very w P1? | KANON | R-46, R-47 (PLAN D11) |
| Q7 | Czy w jednym klipie Seedance może mówić kilka osób kolejno (jedna naraz), czy zostaje zasada „jedna osoba na klip”? | PRODUKT | R-35 |
| Q8 | Czy wsad ma realizować ECHO-020 (widz wie od E01, że Vera jest matką Agi) — np. przez widoczne podobieństwo Very i Agi — skoro A02 i beaty zakładają, że widz nie wie? | KANON | R-48 |
| Q9 | Która kolejność obowiązuje na początku odcinka: sc. 2 → P1 → sc. 3 (SC) czy sc. 2 → sc. 3 → P1 (U03, U06, A01)? | KANON | R-02 |
| Q10 | Czy sc. 15 (statek widmo) wchodzi do E01 i do wsadu? Jak kończy się odcinek: wg SC (Aga z „To niemożliwe”, Vera, czerń, sc. 15) czy wg noty produkcyjnej (trzy kadry, Vera ostatnia)? Czy Marta ma w sc. 14 teczkę/zdjęcie Piotra (nota SC L26–L27)? | KANON | R-01, R-26, R-28 |
| Q11 | Jaki jest docelowy metraż E01 (rozpiska 52:15 jest błędem rachunkowym; suma SC 60,5 min) i czy sc. 15 się w nim mieści? | PRODUKT | R-14 (AN1 D-09) |
| Q12 | Jaki rytm i czas ma montaż Zero Day (3–4 s / 5 s / ~7 s na ujęcie; 104 s vs 4 min) i jak kończy się muzyka (cisza / motyw główny 4–5 s / urwany smyczek)? | PRODUKT | R-24, R-25 |
| Q13 | Jaki typ i czas mają oba czarne ekrany sc. 14 (cięcie czy fade; ile ms)? | PRODUKT | R-27 |
| Q14 | Gdzie realizujemy napisy T, P1–P4, paski, SMS-y, ekrany i tytuł „ZERO”: w montażu czy w obrazie? Po polsku? | PRODUKT | R-41, R-45, L-10 |
| Q15 | Jaki strój i wygląd ma Marta (bluza PSE / marynarka / „mundur”) oraz Vera i Dąbrowski w każdej epoce (wiek, włosy, kostium)? | KANON | R-05, R-06, R-11, R-12 |
| Q16 | Sweter w sc. 10 i 14: krzesło czy fotel; „pokój” czy „mieszkanie” Karoliny? | KANON | R-13 |
| Q17 | Czy kolega z PSE w sc. 11 nadal ma się nazywać „Marek” (zmiana imienia = zmiana kwestii)? | KANON | R-59 |
| Q18 | Jaką tolerancję czasu (ms) uznajemy przy weryfikacji klipu i jakie tempo mowy PL/EN przyjmujemy do osi? | PRODUKT | L-09, R-18 |
| Q19 | Wariant i rozdzielczość: Seedance 2.5 (do 1080p lub 4k, klatka końcowa, do 30 obrazów referencyjnych) czy 2.5 flash (maks. 720p, do 10 obrazów, klatka końcowa BRAK DANYCH); jaki budżet prób (limit 3 zadań równoległych na koncie indywidualnym); jaka droga dostępu — API oficjalne czy serwer MCP spoza dostawcy (rząd 4)? | PRODUKT | R-29, R-33, L-04 (ECHO-027: wybór należy do właściciela) |
| Q20 | Czy przed pełnym wsadem robimy test scen ryzykownych dla filtrów (wysypka, ciała w sc. 15, marki)? | PRODUKT | L-17 |
| Q21 | Czy ciągłość postaci między klipami niesie klatka startowa (tryb obraz-do-wideo, bez obrazów referencyjnych w tym zadaniu), czy obrazy referencyjne (tryb referencji, bez klatki startowej)? Czy w trybie klatek tożsamość postaci ma wynikać wyłącznie z obrazu klatki? | PRODUKT | L-01, L-15, R-30 |
| Q22 | Skąd mogą pochodzić obrazy referencyjne postaci: wygenerowane na koncie narzędzia, wygenerowane gdzie indziej, zasoby `asset://`? | PRODUKT | L-01, L-17 |
| Q23 | Jak realizujemy wstawki medialne (T-10, T-7, T-5, T-1): pełny kadr 16:9 z grafiką i paskiem dodawanymi w montażu, czy klip z ekranem telewizora w kadrze (kształt kadru jest wspólny dla całego klipu)? | PRODUKT | R-67, L-04, L-13 |
| Q24 | Czy Karolina ma jeden stały strój w E01 (UAF L25: zielona kurtka na kremowym topie), czy plan kostiumów per scena i dzień (T-14, T-6, T-5, T0)? | KANON | R-08, L-01 |
| Q25 | Jaki plan stanów mapy PSE na osi T obowiązuje w sc. 5 (U03/U05: „więcej pomarańczowego”; SC L373: „Telebimy spokojne”)? | KANON | R-50, L-06 |
| Q26 | Który dzień (T) mają sc. 1–2: SC go nie podaje, a beaty (BS2 L3) dopisują T-14? | KANON | R-62 |
| Q27 | Czy wsad ma pokazać bez zmian SMS z godziną 09:47 w T-5 (SC L853–L854) i „Po wczoraj: nic.” w sc. 10 (SC L986), które AN1 E01-07 wskazuje jako niespójne w tym samym dniu? | KANON | R-49 |
| Q28 | Ile pustych stanowisk ma pokazać sc. 11: SC L1009 mówi „dwa miejsca są puste”, a dialog wymienia trzy osoby nieobecne (AN1 E01-20)? | KANON | R-52 |
| Q29 | Czy przypis w artykule Dąbrowskiego w P4 (SC L889) ma zostać inny niż przypis ze sc. 8 (SC L819), czy mają być ujednolicone? | KANON | R-54, L-10 |
| Q30 | Czy wzmianka „pięć lat pracy przed wyjazdem i trzynaście lat przed tym” (SC L885–L886; razem 18 lat) zostaje bez zmian wobec napisu P3 „OK. 25 LAT PO PRZYJEŹDZIE” (SC L615)? | KANON | R-65 |
| Q31 | Czy nazwisko Michała w materiałach ma być zgodne z SC (Zawadzki, SC L36), czy zmiana jest zamierzona (A02 L34: Wiśniewski)? | KANON | R-10 |

---

## 6. Rekomendowany zakres rozbudowy wsadu dla Seedance 2.5 (PROPOZYCJA)

Zakres jest propozycją do akceptacji; narzędzie docelowe wskazał właściciel (ECHO-048), a raport nie wybiera wariantu (2.5 / 2.5 flash), rozdzielczości ani drogi dostępu (ECHO-027). Wsad nie zmienia scenariusza: kwestie PL dosłownie z SC, EN jako PROPOZYCJA (G2).

**Pakiet wspólny (raz na odcinek):**
1. **Karta stałych zasad dla Seedance 2.5 (prompt EN)** — przekształcona z UAF (4a/4b): strony L/P, wygląd, tło, światło, jedna osoba naraz, „no BGM”, „no subtitles”, bez tekstu w kadrze (sformułowanie do testu), dialog EN z oznaczeniem języka przed kwestią, tempo startu kwestii. Wklejana do każdego promptu. [TECH, po Q1, Q2, Q4]
2. **Arkusz postaci i zestaw obrazów referencyjnych (do 30 na zadanie)** (L-01) z arkuszem głosów (L-14) i wymaganiami ECHO-047. [KANON: Q1, Q2, Q8, Q15, Q24, Q31; PRODUKT: Q21, Q22]
3. **Rejestr lokacji** (L-02) i **tabela palety/światła na osi T** (L-03). [TECH, po Q25, Q26]
4. **Rejestr rekwizytów i tekstów ekranowych** (L-06, L-10). [TECH, po Q14, Q16, Q23, Q27, Q29, Q30]
5. **Tabela kwestii PL ↔ EN** dla wszystkich segmentów SC (L-05). [PRODUKT: Q5, Q6]
6. **Reguła dźwięku w dwóch warstwach i jedna mapa muzyczna** (L-11). [PRODUKT: Q4, Q12]
7. **Spis przejść w kolejności SC** z czasami w ms (L-08). [KANON: Q9, Q10; PRODUKT: Q13]

**Pakiet per scena (zaczynając od Sceny 1):**
8. **Master timeline w ms z numerem klatki (24 fps)** (L-09): obraz, kwestie, dźwięk, muzyka, napisy; ze źródłem w SC dla każdego wiersza.
9. **Plan klipów 4–30 s** (L-15) z trybem (T2V / I2V `first_frame` / `first_frame`+`last_frame` / referencje / przedłużanie), ciągłością klatek i liczbą prób.
10. **Prompty EN** zbudowane z karty zasad + akcji z beatów (po korekcie rozbieżności) + sekcji audio.
11. **Checklista QA i procedura weryfikacji** (L-16): transkrypcja ze znacznikami słów, pomiar względem osi ms, tolerancja (Q18), powtórka klipu.

**Uzupełnienia treści (tylko z SC):** beaty sc. 13 i sc. 15 (L-07), kwestie Marty w sc. 1, jeśli wybrana baza ich nie ma (R-36; brzmienie EN w V4), usunięcie dopisanego dialogu z T-7 (R-56), poprawa tekstów ekranowych zgodnie z SC (R-19, R-49, R-54).

**Czego wsad nie powinien przejmować z materiałów bez decyzji:** wieków i napisów z U06/A01/A08 (R-03..R-05), metrażu 52:15 (R-14), F1 jako źródła kwestii (R-34), funkcji tylko Flow/Veo (4c), wniosków rankingowych z UVK (ECHO-027).

Kolejność pracy (PROPOZYCJA): decyzje Q1–Q8 oraz Q21–Q22 → pakiet wspólny 1–2 → Scena 1 (8–11) jako próba → pozostałe sceny w kolejności SC.

---

## 7. Kontrola zakresu i niezmienności (S-A14)

- **Pliki zmienione przez Operatora:** wyłącznie `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` i `tabela_rozbieznosci.md` (oba z allowlisty). Pomocnicze skrypty kontroli cytatów i listy hashy leżą w katalogu roboczym sesji (scratchpad), poza repozytorium.
- **Hashe wejść:** sumy SHA-256 wszystkich wejść z sekcji 1 (wgrane przez właściciela, archiwum, `scenariusze/`) policzone `sha256sum` 2026-12-05 przed pracą i po pracy; listy identyczne (`diff` bez różnic) i zgodne z wartościami w tabelach sekcji 1. Hashe plików z tabeli 1.5 (poza `DECYZJE.md`, którego hash nie jest wpisany) odczytane przed pracą i po pracy są takie same. Trzy pliki kopii roboczej archiwum, które w poprzedniej wersji raportu miały 0 B, odczytano ponownie: V4 `6704b01f…` (21882 B), C10 `adb0bac3…` (282 B), kopia UIF `2ccc9273…` (8295 B; identyczna z uploadem).
- **Sieć i sekrety:** brak odczytów sieci; brak kluczy i sekretów w zapisach.
- **Skrypty z archiwum:** żaden nie był uruchamiany.
- **Ranking i wybór narzędzia:** raport nie zawiera rankingu ani rekomendacji wyboru narzędzia, wariantu (2.5 / 2.5 flash), rozdzielczości ani drogi dostępu (ECHO-027); to pytania Q19, Q21 i Q22. Fragmenty UVK z wnioskami typu „Kling wygrywa” (UVK L39) są opisane wyłącznie jako treść źródła (nieaktualnego wobec narzędzia docelowego).
- **Git:** brak poleceń zmieniających stan (commit, push, add).
