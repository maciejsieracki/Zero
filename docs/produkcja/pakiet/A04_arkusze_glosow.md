# ZERO — A04 Arkusze głosów (pakiet produkcyjny E01, narzędzie docelowe Seedance 2.5)

> **ZERO-DOC-12/R1** · Głos przypisz do postaci i języka w każdej kwestii. Porównaj oryginał z EN, oddechy, akcent i granice widocznej mowy. Szept norweski pozostaje. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


> **ECHO-391 (R2): dyżurna/dyspozytorka wypada ze sceny 8 (kwestia E01-S06-001 nieużywana, plik nagrania zostaje); telefon dzwoni na biurku Marty. Wiersze o Dyżurnej poniżej (obsada, głos DR-03/RO-12, GO-04, referencje CH-13/KBP-18, relacje „dyżurna informuje o połączeniu”) = historia, nie generować.**

**ID tematu:** ZERO-PAKIET-004-arkusze-glosow (pozycja A04 pakietu; fala 1; ECHO-040, ECHO-041, ECHO-042)
**Data:** 2026-11-28 (pierwsza wersja); aktualizacja 2026-12-05
**Rola:** Operator (Sonnet 5.5). Zmiany względem wcześniejszych wersji: narzędzie docelowe Seedance 2.5 zamiast Klinga 4.0 w całej treści wytworu (ECHO-048; sekcje 1.2, 4, 5, 6, 7, 8, 9, 10, 12); pola wymowy, rytmu i mimiki (ECHO-047); wiek i język ról drobnych z plików beatów (1.3, 3, 4.9, 5, 6.3; rozbieżność języka Lekarza z Berlina RG-11 i pytanie Q11); rozbieżności z `A01` i `A07` zapisane w 11.1; definicje skrótów i opis kontroli (0.1, 0.4, 0.5); spójność reguły pul głosów drobnych (6.3), zakresu wieku Prezenterki (5.3) i opisu liczników (0.5).
**Zakres:** odcinek E01 „ADAM” — arkusze głosów wszystkich ról mówiących (role główne i drobne), z epokami Very, Agi i Dąbrowskiego; Scena 1 szczegółowo (kwestie `L01`–`L12` z osią czasu w `P002`), pozostałe sceny tylko na poziomie wymaganym przez arkusz (wskazanie linii kwestii, bez rozpisywania ujęć). E02 i E03 poza zakresem (ECHO-005).
**Narzędzie docelowe:** Seedance 2.5 (ECHO-048, pkt 16A): `DECYZJE L54` `Pliki scen powstaja pod Seedance 2.5 (prompt po angielsku, klip 4-30 s, do 30 obrazow referencyjnych, 24 fps)`. Polski głos powstaje poza modelem (wytyczna węzła do ECHO-048; nie jest plikiem wejściowym), ale `DECYZJE L54` zastrzega: `zakres mowy/dzwieku (pytanie wlasciciela o ElevenLabs i lip-sync, 2026-12-03) NIE jest decyzja`; plik opisuje więc drogi i nie wybiera (RG-16, Q1). Plik **nie wybiera narzędzia, wariantu modelu ani usługi głosowej** (ECHO-027); skąd pochodzą próbki głosów, rozstrzyga właściciel (Q2). Kling 4.0 jest tylko źródłem historycznym (plik Sceny 1 `P002`, zapis ECHO-037); plik nie zawiera twierdzeń o możliwościach Klinga (RG-14).
**Status:** wytwór Operatora do kontroli. Niczego nie nagrano ani nie wygenerowano (głosy, obrazy, wideo), nie użyto sieci, kont, kluczy, API ani MCP.

> **Zasada pliku.** Ten plik nie dopisuje faktów kanonu. Kanon dialogów (polski) jest przepisany dosłownie ze scenariusza; brzmienia angielskie do promptów są **PROPOZYCJĄ** (G2). Wszystko „od reżysera” (barwa, tempo, opisy do projektowania głosu, kadry bez postaci) ma etykietę **PROPOZYCJA REZYSERSKA**. Decyzje kanoniczne i produktowe są wyłącznie pytaniami ABC (sekcja 10). Gdzie źródła się różnią, zapisane są **obie wersje z cytatami**, bez rozstrzygnięcia (G3).

---

## 0. Legenda, hierarchia źródeł, źródła z SHA-256

### 0.1 Legenda oznaczeń

| Oznaczenie | Znaczenie |
|---|---|
| **PROPOZYCJA REZYSERSKA** | element „od reżysera” spoza scenariusza E01 (barwa, tempo, opis głosu, wersja EN kwestii, kadr, przejście); nie jest kanonem (G2, G3, ECHO-041) |
| **BRAK DANYCH** | źródła milczą; obok podane, gdzie szukano: wprost (pliki i linie) albo kodem zbioru `SZ-nn` zdefiniowanym w 1.3 |
| **ROZBIEŻNOŚĆ ŹRÓDEŁ** | dwa źródła mówią co innego; dwa cytaty; brak rozstrzygnięcia (sekcje 2 i 11.1) |
| **NIEPOTWIERDZONE** | relacja rzędu 4 (test, opinia) lub twierdzenie niesprawdzone w źródle rzędu 1 |
| **KANON-SC** | fakt wprost z tekstu scenariusza E01 (rząd 1), z numerem linii |
| **MAT-R4** | dokument produkcyjny lub raport (rząd 4): poszlaka, nie rozstrzyga |
| **ZAŁOŻENIE** | wartość robocza do zmierzenia (np. tempo 2,8 słowa/s z `P002`) |
| **WYLICZENIE** | liczba wyliczona z tekstu SC, nie podana w nim wprost |
| **Prefiksy ID tego pliku** | `GG-nn` granice głosu w Seedance 2.5 (1.2); `SZ-nn` zbiory miejsc szukania dla BRAK DANYCH w arkuszach ról (1.3); `RG-nn` rozbieżności językowe i głosowe (2); `RO-nn` rejestr ról mówiących (3); `GL-nn` arkusze ról głównych (4); `DR-nn` role drobne (5); `GO-nn` głos poza kadrem (7.2); `PD-nn` przejścia głosowe (7.3); `PK-nn` rozbieżności z plikami pakietu (11.1); `CD-nn` co dołożyć (12); `ZERO-PAKIET-004-Qn` pytania ABC (10). **ID cudze** (odnoszą się do plików wejściowych): `RK-nn`, `O-nn`, `GM-nn`, `PR-nn`, `ZS-nn` (`A01`: rejestr rozbieżności, osoby, granice modelu, przejścia, zasady stałe); `K01`–`K08` i kwestie `L01`–`L12` (`P002`); `R-nn`, `L-nn`, `Q-nn` (`AN3`); `ECHO-nnn` (`DECYZJE`); `GD-nn`, `RD-nn` (`A07`). Zapis `SC Lnn` to numer linii pliku scenariusza, a `L01`–`L12` bez przedrostka to kwestie Sceny 1 z `P002` |

**Skróty i terminy używane w pliku (definicje).**

| Skrót lub termin | Znaczenie |
|---|---|
| PL, EN | język polski, język angielski (wersja EN kwestii i opisów do promptów to PROPOZYCJA) |
| ID, API, MCP, SHA-256 | identyfikator; interfejs programistyczny (API) i protokół narzędzi (MCP), których plik nie używa; skrót kryptograficzny pliku (suma kontrolna) |
| E01, E02, E03 | odcinki serialu (zakres: E01, ECHO-005) |
| ABC, Q1–Q11 | pytania do właściciela z wariantami A, B, C (sekcja 10); pełny ID: `ZERO-PAKIET-004-Qn` |
| ECHO-nnn | decyzja lub polecenie właściciela zapisane w `autobot/DECYZJE.md` |
| G2, G3 | granice nienaruszalne z `autobot/WYBORY_TRWALE.md`: G2 — treści dialogów nie zmieniamy samowolnie, G3 — kanon rozstrzyga wyłącznie właściciel |
| A04, A03 | A04 = ten plik; A03 = `docs/produkcja/pakiet/A03_biblia_postaci.md` (odnośnik do nazw referencji obrazowych postaci; nie jest źródłem tego pliku) |
| SC, MF, DECYZJE, SCEN, ZLEC, PLAN, AN3, A01, A07, R001–R003, P002, ARCH-02, ARCH-08, U03–U07, UAF, BP1–BP4, BS4, BS5, BS6, BS7, BS11, BT1, BT5, BT10, BZD, ARS, AHO | skróty plików wejściowych; pełne ścieżki w 0.4 (BS = beaty sceny, BT = beaty wstawki medialnej, BZD = beaty montażu Zero Day) |
| S1–S15, P1–P4, W-10, W-7, W-5, W-1 | sceny, bloki przeszłości i wstawki medialne odcinka (sekcja 3); W-7 = wstawka T MINUS 7 DNI (`SC L588`), bez kwestii mówionych |
| PSE, OIT | nazwy miejsc z SC (rozwinięć scenariusz nie podaje); WHO = Światowa Organizacja Zdrowia (`SC L358`) |
| TV | telewizja, telewizor |
| CUT, DISSOLVE, HARD CUT TO BLACK | rodzaje przejścia w montażu: cięcie, zanikanie, twarde cięcie do czerni (użyte w 7.3) |
| D3, D11 | numery decyzji w tabeli decyzji pliku `PLAN` |
| S-D1..S-D7 | scenariusze kontrolne w `SCEN` (nie mylić z drogami S-1..S-4) |
| K01–K08, U5, T6 | oznaczenia z `P002`: klipy Sceny 1, ujęcie z tabeli klipów, odstępstwo z tabeli odstępstw |
| HYV-1 | oznaczenie kliniczne wirusa w kwestii z SC (`SC L1195–L1196`); rozwinięcia scenariusz nie podaje |
| np., wg, jw., ok., kw., sek., rz., pkt, dr | na przykład; według; jak wyżej; około; kwestia (w znaczeniu kwestii z `P002`); sekcja; rząd źródła (hierarchia 0.2); punkt; doktor |
| Seedance 2.5, 2.5 flash | model i jego wariant z zatwierdzonych badań `R001`–`R003`; plan zakłada Seedance 2.5 (ECHO-048) |
| `reference_audio`, `reference_image`, `first_frame`, `last_frame`, `generate_audio`, `seed`, `video_url`, `asset://` | nazwy pól i adresów API Seedance z `R002` i `R003`; znaczenie: 1.2 |
| referencja audio | próbka głosu przekazana modelowi jako `reference_audio`; roboczo nazwana `VOICE_<ROLA>[_OKRES]` (sekcja 4) |
| profil głosu | roboczo jedna referencja audio przypisana roli lub okresowi roli; liczby profili w sekcji 6 to liczby takich referencji |
| tryb referencji, tryb klatek | zadanie z obrazami, wideo i audio referencyjnymi albo z klatką startową (i końcową); wykluczają się w jednym zadaniu (GG-05) |
| off | głos poza kadrem: źródło dźwięku jest niewidoczne (sekcja 7) |
| `Dialogue:`, `Avoid` | nazwy pól promptu we wzorze z `P002` (źródło historyczne); układ promptu pod Seedance 2.5 należy do przewodnika promptów (sekcja 11) |
| dubbing PL | polski głos nagrany albo zsyntezowany poza modelem i nakładany w montażu |
| J-cut, L-cut | most dźwiękowy: dźwięk wchodzi przed obrazem (J) albo trwa po cięciu (L); wykonuje się w montażu |
| S-1..S-4 | cztery drogi głosu opisane w 8.1 (bez wyboru) |
| P-2, P-4 | pytania otwarte w pliku Sceny 1 `P002`: P-2 = polski jako język mowy, P-4 = wariant głosu Marty bez profilu; użyte w GL-03 (4.3) i w sekcji 11 |
| BGM | muzyka tła (w promptach: zakaz `no BGM`) |
| ms, s, klatka | milisekunda, sekunda; 1 klatka = 41,667 ms przy 24 klatkach na sekundę (`R001 L27`) |
| dB, MB, wav, mp3 | decybele; megabajty; formaty plików audio |

### 0.2 Hierarchia przy sprzeczności (zlecenie)

1. scenariusz E01 `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (rząd 1, rozstrzyga treść scenariusza);
2. decyzje właściciela `autobot/DECYZJE.md` (ECHO);
3. raport ANALIZA-003 i dokumenty produkcyjne (rząd 4).

Gdy decyzja właściciela jest nowsza od tekstu scenariusza i go nie zmienia (ECHO-020: `DECYZJE L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.`), plik zapisuje obie wersje i **nie wybiera** (RG-10). `DECYZJE L51` (ECHO-045): scenariusze E01 i E02 są podstawą produkcji, ale akceptacja treści nie rozstrzyga decyzji kanonicznych — pytania ABC pozostają otwarte.

### 0.3 Konwencja cytatów

`SKRÓT Lnn` + fragment w odwrotnych apostrofach = dosłowny fragment jednej linii pliku (numer linii pliku, nie sceny). `SKRÓT Lnn–mm` = fragment obejmujący kolejne linie (łączone spacją). Cytaty kwestii z SC zachowują zapis scenariusza (w tym `--`). Bazy ścieżek: `A/` = `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/`; `U/` = `/root/.claude/uploads/3337db06-529b-5b00-81d6-a0a7013a451d/` (prefiks hash w nazwie pliku pominięty w skrótach, pełna nazwa w 0.4).

### 0.4 Źródła (pliki wejściowe, tylko odczyt) z SHA-256

SHA-256 policzone `sha256sum` 2026-12-05 tuż przed oddaniem pliku (0.5); wiersze `DECYZJE`, `ZLEC` i `AN3` zaktualizowane do bieżących wartości. Kolumna „Użycie” wskazuje, do czego plik służy w tym dokumencie; cytaty mają numer linii pliku źródłowego (0.3).

| Skrót | Plik | SHA-256 | Rząd | Użycie |
|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` | 1 | cytaty kwestii, didaskaliów i noty (obsada `SC L31–L48`); hash zgodny z `MF` |
| MF | `scenariusze/MANIFEST.sha256` | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` | — | kontrola hasha SC |
| DECYZJE | `autobot/DECYZJE.md` | `4ee4deb2681ae1fc4a3a1fbd76f666661f7b351a1a323e7a9436b62cb0f9fc49` | 2 | cytowane wiersze: `DECYZJE L14` (ECHO-008), `L21` (ECHO-015), `L26` (ECHO-020), `L29` (ECHO-023), `L42` (ECHO-036), `L43` (ECHO-037), `L44` (ECHO-038), `L47` (ECHO-041), `L50` (ECHO-044), `L51` (ECHO-045), `L53` (ECHO-047), `L54` (ECHO-048); wymieniane z numeru: ECHO-005, 027, 040, 042 |
| SCEN | `autobot/SCENARIUSZE.md` | `c965a94b183877aaa187f56b9fdc38072c2b9d0f6c160dcab08437583a32e978` | — | scenariusze S-D1..S-D7 |
| ZLEC | `autobot/zlecenia/ZERO-PAKIET-004-arkusze-glosow.md` | `ed939769081c37ce47603f0e0ec6f836fbfd9986b82e11ef00b08ca23e94716b` | — | zlecenie tego tematu |
| PLAN | `PLAN_WDROZENIA_ZERO.md` | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` | 4 | tabela decyzji D3 i D11 |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | `785f9e30f8a7491086aa04816791d0264c22f66819d3e52f153cd497fe01f43e` | 4 | rozbieżność R-46; zdanie o łuku akcentu (R-47); luka L-05; pytanie Q5 |
| A01 | `docs/produkcja/pakiet/A01_biblia_serialu.md` | `c336c7ed79a7731e9f8872db5982fc0625e73a2649f1069453ffd427ea29d684` | pakiet | tylko identyfikatory i zasady wskazane w sekcji 11 (bez kopiowania treści) |
| A07 | `docs/produkcja/pakiet/A07_biblia_dzwieku.md` | `689b08f0643f79e7bb8becd726364ce72468f22d49a6037af05e17eaa60e60fd` | pakiet | spójność granic Seedance 2.5 co do dźwięku (GD-nn), rozbieżności RD-15..RD-17, pytania Q7, Q16, Q17 |
| R001 | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/seedance.md` | `8b96637c192a59720af293fada9c31fb811b73c4c79f88710f3ea10bb21a75a0` | badanie zatw. | 24 klatki na sekundę (`R001 L27`) |
| R002 | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/seedance.md` | `7eb598b6da6a9eed173ca113ef64f93eec5048ded4d38d01fb3a020ab1ccf7dd` | badanie zatw. | audio, języki, lip-sync, mówcy, `reference_audio`, eksport audio, tryby (wpisy rzędu 4 = NIEPOTWIERDZONE) |
| R003 | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/seedance.md` | `534edcb5f8c6e10c9ada819300b4ebcf5e6d7623db80255bd5a97ef5d8726239` | badanie zatw. | sekcja 4 (zakres API: długość klipu, tryby, `seed`) oraz sekcja 1 (ograniczenie prawdziwych twarzy) |
| P002 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` | produkt, źródło historyczne (Kling) | sek. 2, 3, 4.1, 4.2, prompty K01, K04, K05, K08; układ klipów K01–K08 nie jest układem pod Seedance 2.5 (RG-14) |
| ARCH-02 | `A/ZERO_E01_produkcja/02_charakterystyki_postaci.md` | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` | 4 | charakterystyki postaci |
| ARCH-08 | `A/ZERO_E01_produkcja/08_noty_techniczne.md` | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` | 4 | tabele wieku (L80–L96) |
| U03 | `U/4582ead6-03_opisy_wizualne_scen.md` | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` | 4 | opisy wizualne scen |
| U04 | `U/8d6c4388-04_dzwiek_i_muzyka.md` | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` | 4 | dźwięk i muzyka (identyczny z kopią w archiwum) |
| U05 | `U/d029e8a1-05_inserty_closeup.md` | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` | 4 | inserty |
| U06 | `U/4f2b6ba0-06_przejscia_scen.md` | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` | 4 | przejścia scen |
| U07 | `U/758ebb13-07_podtekst_dialogowy.md` | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` | 4 | wskazówki dla aktorów |
| UAF | `U/ee92a910-ZERO_instrukcje_dla_agenta_Flow.md` | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` | 4 | reguły dialogu i audio (instrukcje dla Flow, źródło historyczne) |
| BP1 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP1_beaty_7s_ENG.md` | `32a97427a95e99ce8303b167ff0ce6c880c7cbad5939ad2dd72cc3e45ccd750a` | 4 | reguły językowe i głos Very |
| BP2 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP2_beaty_7s_ENG.md` | `e83d2855963f30d078ea2ca1f4ac5193697b839146a665a59b9539e0940288dd` | 4 | obsada i reguły językowe |
| BP3 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP3_beaty_7s_ENG.md` | `56546b754f9e23c22623501196cc8363f095b0605a3a516ba68592190f1fa8e6` | 4 | obsada i reguły językowe |
| BP4 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP4_beaty_7s_ENG.md` | `04073e7326f84c3ce93fa0ba0a348aca926e73933e6ae3f34fe87870cd9123bf` | 4 | obsada i reguły językowe |
| BS4 | `A/ZERO_produkcja_flow/ZERO_E01_Scena4_beaty_7s_ENG.md` | `22b186d544448e7c9bc16ffea451ea1302849e96b98f413ee526f62997e59dc2` | 4 | wiek Joanny (L12) |
| BS5 | `A/ZERO_produkcja_flow/ZERO_E01_Scena5_beaty_7s_ENG.md` | `42b4908c41cc8604ee819e7641524daf6d7057116e84a3f81a1993fe41da8615` | 4 | obsada Marcina i Karoliny (L11–L12): bez wieku Marcina |
| BS6 | `A/ZERO_produkcja_flow/ZERO_E01_Scena6_beaty_7s_ENG.md` | `d3e0cfb99a2de5267e184be00b046339be50a37a980669c12b11f1d6d311dc7b` | 4 | wiek Dyżurnej (L12) |
| BS7 | `A/ZERO_produkcja_flow/ZERO_E01_Scena7_beaty_7s_ENG.md` | `5662cc20cce38f1fd25208dc71cbb18444b34cf8ae454b37e3dd267ab22fe9f4` | 4 | wiek i język Lekarza z Berlina (L13, L108) |
| BS11 | `A/ZERO_produkcja_flow/ZERO_E01_Scena11_beaty_7s_ENG.md` | `9a54b90df436e1d7e9cbb382ae28c117b1bbbf0da6b5ef1c9822a0e15a986bad` | 4 | wiek Beaty (L13) |
| BT10 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-10_beaty_7s_ENG.md` | `4dec337105296386387276b3cc07833a119e1f1571ac81c96ef6828da9257444` | 4 | wiek Prezenterki (L10) |
| BT5 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-5_beaty_7s_ENG.md` | `b20285684a55a7c8a327ba4dee43b04b7f643202857357f00795575d18e04046` | 4 | wiek Epidemiolog (L12) |
| BT1 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-1_beaty_7s_ENG.md` | `3c79b88acb244670e83b21ca27b93ed956dd997d22ab252e355057c1ff3f3ae9` | 4 | wiek Premiera (L13) |
| BZD | `A/ZERO_produkcja_flow/ZERO_E01_ZeroDay_beaty_7s_ENG.md` | `afe204abfd4a9a5934f9b3989c97c320b22bb607c248573c75dc7e48c828e165` | 4 | płeć i wiek Rzecznika WHO (L16) |
| ARS | `A/ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` | 4 | tempo dialogu |
| AHO | `A/ZERO_HANDOFF_przekazanie.md` | `0d9740dd31f397275576f4acc1b0f5a0659ae1baa727716745fc6f1d5a3040a8` | 4 | sekcja postprodukcji (L214–L216) |

Pozostałe pliki pakietu `docs/produkcja/pakiet/` (poza `A01` i `A07`) nie są źródłami tego pliku; nazwy referencji obrazowych postaci poza Sceną 1 należą do `A03_biblia_postaci.md` i nie są tu używane.

### 0.5 Kontrola zakresu i niezmienności

Zmieniony jest wyłącznie `docs/produkcja/pakiet/A04_arkusze_glosow.md` (zlecenie). Skrypty pomocnicze (wyciąg kwestii z SC, weryfikacja cytatów, edycje etapowe) leżą w scratchpadzie sesji, poza repozytorium. Kontrole wykonane po ostatniej edycji (skryptami ze scratchpadu i wyszukiwaniem tekstu):

1. SHA-256 wszystkich plików z tabeli 0.4 przeliczone `sha256sum` i porównane z wartościami w tabeli (zgodne); `sha256sum -c scenariusze/MANIFEST.sha256` zgłasza zgodność plików scenariuszy.
2. Cytaty w odwrotnych apostrofach w formie „skrót, numer linii, fragment” sprawdzone względem plików źródłowych (fragment występuje w podanej linii lub zakresie linii).
3. Każdy identyfikator o prefiksie zdefiniowanym w 0.1 (GG, SZ, RG, RO, GL, DR, GO, PD, PK, CD) ma wpis definiujący w tym pliku; numery pytań Q1–Q11 mają treść w sekcji 10; numery ECHO występujące w treści istnieją w `DECYZJE`; identyfikatory `A01` użyte w tekście znajdują się w wykazie w sekcji 11 i w `A01`.
4. Wyrazy pisane wielkimi literami (skróty) wyszukane w treści i porównane z legendą 0.1; zdefiniowano wszystkie, które nie są zwykłymi słowami ani identyfikatorami o zdefiniowanym prefiksie.

Nie wygenerowano żadnego głosu, obrazu ani wideo; nie użyto sieci, kont, kluczy ani API. Plik zawiera liczby wyliczone z tabel (liczby mówców w segmentach i klipów z `P002` w opisach ról oraz w sekcjach 3, 6 i 9; liczby profili w sekcji 6, w 6.4 i w pytaniach Q4 i Q9 w sekcji 10). Przeliczono je z rejestru ról (sekcja 3), z tabel sekcji 6 i z `P002` po ostatniej edycji; zmiana rejestru ról wymaga ponownego przeliczenia wszystkich tych miejsc.

---

## 1. Zasady arkuszy i granice Seedance 2.5 dla głosu

### 1.1 Układ arkusza (pola ze zlecenia)

Każdy arkusz roli (sekcje 4 i 5) ma pola: rola i występy; zakres wieku głosu; barwa; tempo; akcent i język; emocjonalność; zmiana głosu w czasie; wymowa, rytm i mimika towarzysząca (ECHO-047; PROPOZYCJA REZYSERSKA); opis do zaprojektowania głosu (EN, PROPOZYCJA REZYSERSKA); próbne linie z SC do przesłuchania (polski kanon dosłownie, wersja EN jako PROPOZYCJA); wskazanie dla Seedance 2.5 (głos w klipie: referencja audio, kwestia EN w cudzysłowie z nazwą języka); wskazanie dla polskiego dubbingu w montażu (rezyseria głosu: emocja, tempo, pauzy); rozbieżności i BRAK DANYCH. Przy każdej wartości oznaczenie: KANON-SC (z linią), MAT-R4 (z linią), PROPOZYCJA REZYSERSKA, ZAŁOŻENIE, BRAK DANYCH. ECHO-047 (`DECYZJE L53` `System musi znac dokladnie wszystko co ma nagrac, lacznie ze sposobem wymowy, akcentem, tymbrem glosu i cala mimika`) wymaga warstwy wykonania w plikach scen; arkusze dostarczają jej stronę głosową (barwa, tempo, akcent, wymowa i rytm, stan emocjonalny), a mimikę podają tylko jako towarzyszącą głosowi.

**Tempo mowy.** Wartość bazowa planu produkcyjnego Sceny 1 to 2,8 słowa/s (ZAŁOŻENIE; `P002 L138` `Tempo mowy: 2,8 slowa/s`), a rozpiska sekundowa podaje dla polskiego dialogu przedział 2,5–3 słowa/s (`ARS L5` `Tempo dialogu: ~2,5–3 słowa/sekundę (polski, naturalny)`). Tempo w arkuszach to odchylenie od bazy (PROPOZYCJA REZYSERSKA, do zmierzenia w teście z sekcji 9).

### 1.2 Granice Seedance 2.5 istotne dla głosu — tylko z zatwierdzonych badań

Każde twierdzenie ma odnośnik (plik i numer linii badania) albo jest BRAK DANYCH. Nic nie jest z pamięci. Granice dotyczą Seedance 2.5 (`dreamina-seedance-2-5-260628`); wariant 2.5 flash jest wskazany tylko tam, gdzie badanie go odróżnia (`R002 L20`–`L32`: kolumna 2.5 flash). Wybór wariantu należy do właściciela (ECHO-048 wskazuje Seedance 2.5). Blok **nie jest rankingiem ani rekomendacją** (ECHO-027). Zastrzeżenie: badania nie testowały żadnej funkcji na polskiej mowie ani na rolach tego serialu; „TAK” oznacza deklarację dostawcy.

| ID | Granica | Odnośnik | Skutek dla arkuszy |
|---|---|---|---|
| GG-01 | Języki mowy: **11** (chiński, angielski, hiszpański, indonezyjski, malajski, tajski, arabski, portugalski, wietnamski, japoński, koreański); **polskiego i norweskiego na liście nie ma**; status polskiego: BRAK DANYCH (dostawca nie pisze „nie”); 2.5 flash: jak seria 2.5 | `R002 L23` `11: chinski, angielski, hiszpanski, indonezyjski, malajski, tajski, arabski, portugalski, wietnamski, japonski, koreanski`; `R002 L24` `BRAK DANYCH (nie ma go na liscie 11 jezykow; dostawca nie pisze "nie")` | kwestie polskie i norweskie nie idą do modelu wprost w planie roboczym; wskazanie dla Seedance = kwestia EN (PROPOZYCJA), polski głos poza modelem (Q1) |
| GG-02 | Dialog pisze się w prompcie; dla dialogu niechińskiego dostawca zaleca wskazać język przed kwestią; w serii 2.0 język dialogu ma być jednolity, a kwestię w mniej popularnym języku oznacza się np. `says in Japanese {こんにちは}`; układ znaczników dla serii 2.5: BRAK DANYCH | `R002 L41` `For non-Chinese dialogue, it is recommended to specify the language before the dialogue.`; `R002 L41` `The language of dialogue must be consistent, and mixing Chinese and English should be avoided` (seria 2.0) | pole „wskazanie dla Seedance” podaje kwestię EN w cudzysłowie z nazwą języka przed kwestią (PROPOZYCJA); kwestie w różnych językach (PL, EN, norweski) rozdzielać na osobne klipy (PROPOZYCJA); znaczniki sprawdza test zerowy (sekcja 9) |
| GG-03 | Opis wieku, tonu, tempa i emocji mówcy w prompcie jako udokumentowana funkcja: BRAK DANYCH (szukano: `R002` sek. 1–8, `R003` sek. 4). Udokumentowane jest powiązanie głosu z postacią przez referencję audio | `R002 L50` `Image 1 depicts the protagonist John and uses the voice timbre from Audio 1.` | opisy do zaprojektowania głosu (EN) w arkuszach to deskryptor do przetestowania, nie funkcja potwierdzona; wersja jednolinijkowa: CD-07 |
| GG-04 | `reference_audio` = referencja barwy głosu: 2.5 do 10 klipów po 2–30 s, łącznie do 30 s (2.5 flash: do 5 klipów); wav lub mp3, do 15 MB; samo audio bez obrazu dozwolone w serii 2.5 | `R002 L28` `do 10 klipow, 2-30 s, lacznie do 30 s`; `R002 L28` `TAK (do 5 klipow)`; `R002 L50` `formaty wav, mp3, do 15 MB` | próbka głosu 2–30 s; limit łączny 30 s na zadanie (WYLICZENIE: przy trzech mówcach średnio do 10 s na próbkę); sekcja 6 |
| GG-05 | Klatka startowa, klatka startowa i końcowa oraz referencje (obrazy, wideo, audio) wykluczają się w jednym zadaniu; klatki startowej nie można łączyć z `reference_audio`; `generate_audio` działa też w trybie klatek | `R002 L54` `are mutually exclusive scenarios and cannot be mixed`; `R002 L30` `klatki startowej nie mozna laczyc z` | klip z głosem z referencji audio jest w trybie referencji, bez `first_frame`; klip łączony klatką startową dostaje głos z opisu w prompcie; wybór trybu per klip należy do plików scen (`A07` Q16) |
| GG-06 | Odchylenie głosu wyniku od referencji i spójność między klipami: dokumentacja serii 2.0 opisuje, że głos w wyniku może znacznie różnić się od referencji (obejście promptem); skala dla 2.5: BRAK DANYCH; `seed` daje „similar results”, wpływ na głos: BRAK DANYCH | `R002 L50` `the audio voice in the final generated video differs significantly from the reference voice`; `R003 L68` `ten sam seed daje "similar results"` | głos Michała w kilku klipach Sceny 1 to główne ryzyko spójności; test sekcji 9 (kroki 4 i 13); referencja nie jest gwarancją tembru (ECHO-047: model nie gwarantuje identycznego tembru) |
| GG-07 | Wielu mówców w klipie: co najmniej 2 (przykłady), limit liczbowy BRAK DANYCH (nie mylić z limitem 10 referencji audio); dostawca ostrzega przed pomyleniem postaci, barw głosu i kolejności oraz wymaga, by głosy męskie i żeńskie pozostały przypisane do właściwych postaci | `R002 L26` `co najmniej 2 (przyklady z dwoma mowcami; limitu nie podano)`; `R002 L46` `characters may be mismatched with their reference images, voice timbres, or order of appearance`; `R002 L46` `Male and female voices must remain mapped to the correct characters; do not swap speakers.` | kwestie rozdzielone w czasie, kolejność referencji zgodna z kolejnością mówców (S5, S6, S11, S14: trzech lub dwóch mówców); zasada „jedna osoba naraz” to reguła `A01` (ZS-08), nie ograniczenie modelu |
| GG-08 | Lip-sync: seria 2.5 — TAK (deklaracja dostawcy; kryterium akceptacji „precyzyjne dopasowanie ruchu ust do dialogu”); seria 2.0 — BRAK DANYCH w rzędzie 1; dokładność ruchu ust dla języków poza chińskim i angielskim: BRAK DANYCH | `R002 L46` `lip movements precisely match the dialogue`; `R002 L25` `BRAK DANYCH w zrodle rzedu 1` | ruch ust powstaje dla mowy w klipie (EN); polski głos z montażu nie będzie z nim zgodny bez dopasowania (`AN3` L-05) |
| GG-09 | Polski w praktyce: niezależnego testu polskiego dialogu w Seedance nie znaleziono; polski nie jest wykluczony oficjalnie (BRAK DANYCH); czy referencja audio z polskiej próbki daje polską mowę: BRAK DANYCH (szukano: `R002` sek. 3 i 6, `R003` sek. 4); akcent polskiej mowy: BRAK DANYCH | `R002 L44` `niezaleznego testu z polskim`; `R002 L42` `zaden nie stwierdza tez, ze polski jest nieobslugiwany` | strategia głosu wymaga testu (Q1); arkusze podają obie ścieżki (EN w klipie, PL poza modelem) |
| GG-10 | Referencja audio jako nośnik treści: dla serii 2.0 dostawca pisze o dziedziczeniu z referencji audio barwy, melodii muzyki i treści dialogu; czy dotyczy to serii 2.5 i polskiego: BRAK DANYCH | `R002 L50` `timbre, music melody, and dialogue content from reference audio` | kandydat do testu: referencja z nagraniem polskiej kwestii (sekcja 9, krok 7; CD-09); bez przesądzania |
| GG-11 | Muzyka: wyłączenie promptem („no BGM”) — TAK, ale niegwarantowane; całe audio: `generate_audio: false` = wideo bez dźwięku | `R002 L48` `Wniosek: wylaczenie muzyki promptem jest TAK, ale niegwarantowane.`; `R002 L39` `The video output by the model is a silent video.` | w opisach głosów dialog bez muzyki (zakaz w prompcie), kontrola pliku po generacji |
| GG-12 | Osobny eksport ścieżki audio: NIE; edycja audio gotowego wideo (seria 2.5): `Remove vocals, music, sound effects` jako osobne, płatne zadanie z wejściem wideo; jakość i zachowanie ambientu po usunięciu głosu: BRAK DANYCH | `R002 L52` `osobnego pola audio brak`; `R002 L48` `Remove vocals, music, sound effects` | dubbing PL musi zastąpić lub przykryć dźwięk klipu (sekcja 8) albo klip powstaje z `generate_audio: false` (`A07` Q17); czy model animuje usta bez audio: BRAK DANYCH |
| GG-13 | Referencje obrazowe i wideo z prawdziwymi twarzami nie są przyjmowane bezpośrednio (obejście: zasoby `asset://`); ograniczenia dla głosu realnej osoby w `reference_audio` i filtry treści dla głosów (w tym głosu dziecka): BRAK DANYCH (szukano: `R002`, `R003`); temat warunków komercyjnych i filtrów zapowiada ECHO-023 (`DECYZJE L29`) | `R003 L29` `nie przyjmuja bezposrednio obrazow/wideo referencyjnych z prawdziwymi twarzami` | pytania Q2 i Q7 (źródło próbek, głos dziecka) czekają na wynik tego tematu |
| GG-14 | Długość klipu 2.5: 4–30 s; 24 klatki na sekundę; w tabeli zakresu API brak parametru czasu zdarzenia, więc precyzja do milisekundy jest planem i kryterium kontroli, nie gwarancją | `R003 L66` `2.5: 4-30 s lub`; `R001 L27` `Frame rate = 24 fps`; `DECYZJE L42` `zadne dzis dostepne narzedzie wideo nie gwarantuje trafienia w milisekunde` | okna kwestii z `P002` to plan; czy model respektuje tempo mowy z promptu: BRAK DANYCH |
| GG-15 | Limit długości pola promptu, liczby fraz dialogu i długości kwestii w prompcie: BRAK DANYCH (szukano: `R003` sek. 4, wszystkie wiersze; `DECYZJE L44` opisuje ten sam brak dla poprzedniego narzędzia) | BRAK DANYCH (miejsce szukania: kolumna Granica) | deskryptory głosu i bloki dialogu sprawdzić w pierwszym teście; opisy z 4 i 5 są krótkie, ale limit nie jest znany |
| GG-16 | Narzędzia głosowe poza generowaniem wideo (synteza mowy, osobny lip-sync, klonowanie głosu): zatwierdzone badania Seedance ich nie opisują | BRAK DANYCH (szukano: `R002` sek. 1–8, `R003` sek. 4–8) | głos PL poza modelem pochodzi z nagrania lub z usługi wskazanej przez właściciela (Q2); plik usługi nie wybiera (ECHO-027) |

### 1.3 Miejsce szukania dla BRAK DANYCH w arkuszach ról (sekcje 4 i 5)

Kod `SZ-nn` przy komórce BRAK DANYCH oznacza przeszukanie wszystkich plików z poniższego zbioru; wynik szukania jest zapisany w drugiej kolumnie. Źródła i skróty: 0.4.

| Kod | Czego dotyczy brak | Przeszukane pliki i sposób | Wynik |
|---|---|---|---|
| SZ-AK | akcent roli (polskiego lub obcego) | `SC`, `ARCH-02`, `U03`, `U04`, `U07`, `BP1`–`BP4`; wyszukiwanie wyrazów „akcent” i „accent” | trafienia dotyczą Very (`SC L37`, `SC L52`, `SC L190`, `SC L193`, `SC L432`; `ARCH-02 L54`; `BP1`–`BP4`) oraz Agi w P3 w scenach norweskich (`BP3 L166`, `BP3 L245`, MAT-R4; Q3 wariant B); dla pozostałych ról akcent nie występuje w żadnym z plików |
| SZ-WI | wiek roli drobnej | `SC` (obsada `SC L31–L48`, didaskalia i etykiety przy kwestiach roli), `ARCH-02`, `ARCH-08` (tabele wieku L80–L96), `U03`–`U07`, `BP1`–`BP4` oraz pliki beatów sceń i wstawek `BS4`, `BS5`, `BS6`, `BS7`, `BS11`, `BT1`, `BT5`, `BT10`, `BZD` (beaty scen i wstawek; 0.4); wyszukiwanie nazwy roli z liczbą lat lub słowem „wiek” | SC (rząd 1) nie podaje wieku żadnej roli drobnej (obsada `SC L31–L48` obejmuje role główne). Wiek podają tylko pliki beatów (MAT-R4): Joanna `BS4 L12` `40+ lat. Fartuch pielęgniarski.`, Dyżurna `BS6 L12` `kobieta ok. 30 lat.`, Lekarz z Berlina `BS7 L13` `ok. 45 lat`, Beata `BS11 L13` `Beata (ok. 40 lat)`, Prezenterka `BT10 L10` `kobieta ok. 35–40 lat.`, Epidemiolog `BT5 L12` `kobieta, ok. 50 lat`, Premier `BT1 L13` `mężczyzna, ok. 55 lat`, Rzecznik WHO `BZD L16` `kobieta, ok. 50 lat`. Wieku nie podają żadne z przeszukanych plików dla: Studentka (`BP1 L12` `Studentka (epizod)`), Marcin (`BS5 L11` `technik terenowy`), Automat (komunikat nagrany). Wiek z beatów nie jest faktem SC; arkusze używają go jako MAT-R4 z cytatem |

---

## 2. Język i głos w E01 — rozbieżności źródeł (bez rozstrzygania)

Każda pozycja ma dwa cytaty. Status „kanon SC” oznacza, że obie wersje są w rzędzie 1. Odnośnik do `A01` wskazuje identyczną pozycję tam, gdzie istnieje.

| ID | Temat | Wersja A (cytat) | Wersja B (cytat) | Status / skutek dla głosów |
|---|---|---|---|---|
| RG-01 | Język Very: nota a sceny | `SC L52` `Vera mówi po polsku przez cały E01 -- z wyraźnym norweskim akcentem.` | `SC L281` `VERA (do siebie, szeptem, po norwesku -- napisy polskie)` | sprzeczność wewnątrz rzędu 1 (`A01` RK-19); Q3 |
| RG-02 | Wspólne sceny Vera–Aga | `SC L56` `Z Agą rozmawiały po norwesku -- ale w E01 nie ma ich wspólnej sceny.` | `SC L516` `VERA (po norwesku, automatycznie, bez zastanowienia)` | sprzeczność wewnątrz rzędu 1 (`A01` RK-19): P2 i P3 są wspólnymi scenami Very i Agi; ECHO-319: nota `SC L56` przepisana (Vera i Aga po polsku, bez napisów), w P3 ujednolicone |
| RG-03 | Język Agi i Very w bloku P3 | `SC L639` `AGA (po polsku, naturalnie)` oraz `SC L642` `VERA (po polsku, spokojnie)` | `SC L711` `AGA (po norwesku -- napisy polskie)` oraz `SC L714` `VERA (po norwesku, nie przerywając pakowania)` | ZAMKNIĘTE ECHO-319: SC zmieniony — w gabinecie (L711-L714) po polsku, bez napisów; było: kanon SC z obiema wersjami, Q3 |
| RG-04 | Akcent Very w P2 | `SC L52` `z wyraźnym norweskim akcentem` | `SC L432` `Polski prawie bez akcentu.` | sprzeczność wewnątrz rzędu 1; w P3 SC milczy, MAT-R4: `BP3 L12` `Mówi po polsku bez akcentu.`; Q6 |
| RG-05 | Język Agi w P2 | `SC L513` `AGA (po norwesku -- napisy polskie)` | `BP2 L26` `Aga z mamą: po norwesku (napisy polskie). Aga z tatą: po angielsku.` | SC: tata mówi po polsku (`SC L522` `DĄBROWSKI (po polsku, bierze ją na ręce)`); MAT-R4 mówi o angielskim (`AN3` R-46); ZAMKNIĘTE ECHO-318/319: Aga po polsku, także do mamy, bez napisów (sc. 7); było: norweski/angielski |
| RG-06 | Język Very w P4 | `SC L900` `VERA (do siebie, bardzo cicho, po norwesku -- napisy)` | `BP4 L12` `Mówi po angielsku z norweskim akcentem.` | ZAMKNIĘTE ECHO-319: „Moje.” po polsku, bez napisu (SC zmieniony); było: obowiązuje SC (norweski), Q3 |
| RG-07 | Język dialogu w klipie | `UAF L45` `- All dialogue in ENGLISH (Polish subtitles are added later in post — never burn` | `DECYZJE L14` `jezyk polski jest bardzo wazny` (ECHO-008) | strategia otwarta (decyzja D3 w tabeli `PLAN`, linia 119; `AN3` Q5); Q1 |
| RG-08 | Wiek głosu Very i Dąbrowskiego w P2 i P3 | `ARCH-08 L86` `28 lat` (Vera P2) oraz `ARCH-08 L93` `P2 (34 lata)` (Dąbrowski) | `SC L429` `(VERA MA OKOŁO 35 LAT)` oraz `BP2 L11` `Marek Dąbrowski (ok. 41 lat)` | obowiązuje SC; wiek Dąbrowskiego w P2 i P3 w SC: BRAK DANYCH, WYLICZENIE w 4.6 (`A01` RK-07, RK-08) |
| RG-09 | Płeć Rzecznika WHO | `SC L1194` `RZECZNIK WHO (po angielsku -- napisy polskie)` | `SC L1191` `Genewa. Konferencja prasowa WHO. Ta sama kobieta, co wcześniej` | drobna sprzeczność w SC (`A01` RK-34); decyduje o barwie głosu; MAT-R4 `BZD L16` `Rzecznik WHO (kobieta, ok. 50 lat)` zgadza się z opisem `SC L1191`, etykieta `SC L1194` pozostaje bez rozstrzygnięcia; Q8 |
| RG-10 | Podobieństwo głosów Vera–Aga a wiedza widza | `SC L41` `Widz tego jeszcze nie wie.` oraz `ARCH-02 L64` `Nie podkreślamy podobieństwa fizycznego.` | `DECYZJE L26` `Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.` | ECHO-020 nie zmienia zapisu SC (`A01` RK-01); Q5 |
| RG-11 | Język kwestii Lekarza z Berlina | `SC L771` `LEKARZ Z BERLINA` oraz `SC L772` `Śmiertelność wynosi już kilkadziesiąt procent wśród` (etykieta i kwestia bez adnotacji o języku; w SC mowę obcą oznacza adnotacja, np. `SC L1194` `RZECZNIK WHO (po angielsku -- napisy polskie)`) | MAT-R4: `BS7 L13` `Mówi po angielsku.` oraz `BS7 L108` `Lekarz z Berlina mówi po angielsku` | SC milczy o języku (brak adnotacji = polski tylko jako wniosek, 3); MAT-R4 wprost: angielski. Nie rozstrzygamy (G3): DR-04 podaje obie ścieżki; angielski jest na liście języków Seedance 2.5, polskiego na niej nie ma (GG-01); Q11 |
| RG-12 | Do kogo należy zdanie o braku przypadków przeżycia | `U04 L68` `**Wstawka T-5 — epidemiolog:** "Nie odnotowano żadnego przypadku przeżycia."` | `SC L1196` `sto procent. Nie odnotowano żadnego przypadku przeżycia.` (Rzecznik WHO, S14) | błąd MAT-R4: w SC zdanie mówi Rzecznik WHO, a Epidemiolog (`SC L844–L848`) go nie wypowiada; obowiązuje SC |
| RG-13 | Akcent Very w P1 (rząd 1, dwa miejsca tej samej sceny) | `SC L190–L191` `lekki akcent, kiedy pyta o drogę po polsku.` | `SC L193` `VERA (do przechodzącej studentki, po polsku z silnym akcentem)` | sprzeczność wewnątrz rzędu 1 (didaskalia opisu a etykieta kwestii); bez rozstrzygnięcia: GL-05 podaje obie wersje; w MAT-R4 `BP1 L108` `delikatna barwa głosu, poprawna gramatyka ale lekka sztywność` (opis angielskiego akcentu Very, nie polskiego); dotyczy akcentu P1 w arkuszu; Q6 |
| RG-14 | Narzędzie docelowe | `DECYZJE L43` `Nie dla Seedance, tylko dla Kling mowilem.` (ECHO-037) | `DECYZJE L54` `plik Sceny 1 dla Klinga (ZERO-PROD-002) zostaje w archiwum` (ECHO-048, 16A) | obowiązuje nowsza decyzja ECHO-048; `P002` jest źródłem historycznym: układ klipów K01–K08, okna czasowe i wzory promptów powstały pod Klinga i nie są układem pod Seedance 2.5 (sekcja 4.10); układ klipów dla Seedance ustalą pliki scen (`A07` Q16) |
| RG-15 | Liczba języków mowy Seedance 2.5 | `R002 L23` `11: chinski, angielski, hiszpanski, indonezyjski, malajski, tajski, arabski, portugalski, wietnamski, japonski, koreanski` | `R003 L69` `jezyki promptu (2.5: EN + 9 innych, bez polskiego)` oraz `R002 L43` `10 余种语言` (wpis rynku chińskiego) | badania liczą różnie (11, EN i 9 innych, „ponad 10”); we wszystkich polskiego nie ma; ten plik opiera się na liście 11 z `R002 L23` (GG-01) |
| RG-16 | Źródło polskiego głosu | wytyczna węzła do ECHO-048 (zlecenie węzła; nie jest plikiem wejściowym): polski głos powstaje poza modelem | `DECYZJE L54` `zakres mowy/dzwieku (pytanie wlasciciela o ElevenLabs i lip-sync, 2026-12-03) NIE jest decyzja` | plik opisuje cztery drogi (sekcja 8) i pyta właściciela (Q1, Q2); nie przesądza, czy polski głos powstaje z nagrania, z syntezy ani czy model dostaje polską referencję |

---

## 3. Rejestr ról mówiących w E01

Źródło: wyciąg etykiet kwestii z SC (skrypt w scratchpadzie), sprawdzony ręcznie. „Język wg SC” = adnotacja przy etykiecie kwestii; brak adnotacji oznacza polski (SC jest po polsku), co jest wnioskiem, nie zapisem. Zakresy linii obejmują wszystkie kwestie roli w danym segmencie. Segmenty: `S1`–`S15` sceny, `P1`–`P4` bloki przeszłości, `W-10`, `W-5`, `W-1` wstawki medialne (jak w `A01` 3.1).

| ID | Rola | Segmenty i linie kwestii (SC) | Język wg SC | Źródło głosu | Arkusz |
|---|---|---|---|---|---|
| RO-01 | Karolina Kowalska | S1 `SC L76–L117`; S5 `SC L389–L405`; S9 `SC L938–L964` | polski | w kadrze (S1, S9); **poza kadrem, z telefonu** (S5: `SC L388` `KAROLINA (cicho, jakby z knajpy)`) | GL-01 |
| RO-02 | Michał Zawadzki | S1 `SC L79–L114` | polski | w kadrze | GL-02 |
| RO-03 | Dr Marta Kowalska | S1 `SC L102–L108`; S2 `SC L141–L171`; S5 `SC L381–L408`; S6 `SC L548–L578`; S9 `SC L946–L967`; S11 `SC L1012–L1038` | polski | w kadrze; **w S1 poza kadrem, z telefonu** (`SC L101`) | GL-03 |
| RO-04 | Tomek Wiśniewski | S2 `SC L138–L168`; S6 `SC L566–L575` | polski | w kadrze | GL-04 |
| RO-05 | Prof. Vera Strand (pięć okresów) | P1 `SC L194–L245`; S3 `SC L282`; P2 `SC L441–L517`; P3 `SC L643–L754`; P4 `SC L901` | polski (P1, P2, P3, P4; ECHO-319: bez napisów); norweski tylko szept w pierwszej scenie w laboratorium (S3, ECHO-109); część P2 wg ECHO-318 — RG-01..RG-04, RG-06 | w kadrze | GL-05 |
| RO-06 | Prof. Marek Dąbrowski (trzy okresy) | P1 `SC L209–L251`; P2 `SC L447–L523`; P3 `SC L681–L690` | polski (`SC L522` `DĄBROWSKI (po polsku, bierze ją na ręce)`) | w kadrze | GL-06 |
| RO-07 | Dr Aga Bryk (trzy okresy) | P2 `SC L514–L520`; P3 `SC L640–L750`; S4 `SC L306–L348`; S7 `SC L776–L787`; S12 `SC L1062–L1100`; S13 `SC L1119–L1131`; S14 `SC L1219` | P2: wg ECHO-318 (sc. 7); P3: polski także w gabinecie, bez napisów (ECHO-319); dziś: polski — RG-03, RG-05 | w kadrze | GL-07 |
| RO-08 | Dr Paweł Bryk | S4 `SC L304–L310`; S12 `SC L1058–L1097` | polski | w kadrze | GL-08 |
| RO-09 | Joanna (pielęgniarka) | S4 `SC L327–L345`; S13 `SC L1116–L1127` | polski | w kadrze | GL-09 |
| RO-10 | Studentka (P1) | P1 `SC L197` | polski | w kadrze | DR-01 |
| RO-11 | Marcin (radio) | S5 `SC L377–L378` | polski | **poza kadrem, przez radio** (`SC L376` `MARCIN (przez radio)`) | DR-02 |
| RO-12 | Dyżurna (PSE) | S6 `SC L543` | polski | z oddali, z drugiego końca sali (`SC L540`) | DR-03 |
| RO-13 | Lekarz z Berlina | S7 `SC L772–L791` | brak adnotacji w SC (wniosek: polski); MAT-R4 `BS7 L13` `Mówi po angielsku.` — RG-11, Q11 | z ekranu wideokonferencji | DR-04 |
| RO-14 | Beata (PSE) | S11 `SC L1015–L1027` | polski | w kadrze | DR-05 |
| RO-15 | Prezenterka | W-10 `SC L358–L362` | polski | z ekranu telewizyjnego | DR-06 |
| RO-16 | Epidemiolog (kobieta) | W-5 `SC L844–L848` | polski | z ekranu telewizyjnego | DR-07 |
| RO-17 | Premier | W-1 `SC L1148–L1149` | polski | z ekranu telewizyjnego | DR-08 |
| RO-18 | Rzecznik WHO | S14 `SC L1195–L1196` | angielski z napisami PL (`SC L1194`) | w kadrze (konferencja) | DR-09 |
| RO-19 | Automat (komunikat) | S10 `SC L989` | polski (zapis w SC) | z telefonu | DR-10 |

Role bez kwestii, ale z głosem lub z jego brakiem w kadrze (zapis wprost w SC), opisane w 7.2: zabawa dziecka w P2 (`SC L499`), poczta głosowa (`SC L856`, treść BRAK DANYCH), „Telewizor gada” (`SC L972`), rozmówca telefonu wewnętrznego (S6), Paweł za szybą (S7), kobieta na podium WHO w montażu S14 (`SC L1166` `WHO. Kobieta na podium. Czyta coś z kartki.`, `SC L1167` `Nie może skończyć.`; treść czytanego tekstu: BRAK DANYCH, szukano: `SC L1158–L1167`; wg `SC L1191` `Ta sama kobieta, co wcześniej` jest to ta sama osoba co Rzecznik WHO, DR-09, więc głos wspólny, o ile Q8 nie rozstrzygnie inaczej), tło głosów w scenach ustanawiających.

**Najwięcej mówców w jednym segmencie SC: trzech** (WYLICZENIE z etykiet kwestii; np. S1: Karolina, Michał, Marta; S5: Marcin, Marta, Karolina; S6: Dyżurna, Marta, Tomek). Limit liczby mówców w jednym klipie Seedance 2.5 nie jest podany (GG-07); udokumentowany jest limit referencji audio: do 10 klipów po 2–30 s, łącznie do 30 s (GG-04), więc przy trzech mówcach w jednym zadaniu na jedną próbkę przypada średnio do 10 s (WYLICZENIE: 30 s podzielone na 3). Podział segmentów na klipy ustalają pliki scen.

---

## 4. Arkusze głosów — role główne

Zasady wspólne: nazwy `VOICE_<ROLA>[_OKRES]` to nazwy robocze profili głosu, czyli referencji audio (`reference_audio`, GG-04) przypisanych roli lub okresowi; udokumentowane jest powiązanie głosu z postacią w prompcie przez referencję audio (GG-03, `R002 L50`). Nazwy referencji obrazowych postaci należą do `A03_biblia_postaci.md`. Wersje EN próbnych linii to PROPOZYCJA (G2); gdzie istnieje angielskie brzmienie z `P002` (kwestie Sceny 1; źródło historyczne, RG-14), użyto go bez zmian. Wszystkie wartości barwy, tempa i opisów do projektowania głosu to PROPOZYCJA REZYSERSKA, o ile nie wskazano źródła. Wybór głosu z biblioteki, synteza mowy i osobny lip-sync: zatwierdzone badania Seedance ich nie opisują (GG-16); polski głos powstaje poza modelem (RG-16), a skąd pochodzi próbka głosu, rozstrzyga właściciel (Q2). **Pole „wymowa, rytm i mimika towarzysząca” (ECHO-047; PROPOZYCJA REZYSERSKA):** wymowa = sposób wypowiedzenia kwestii (artykulacja, akcenty zdaniowe, połykanie lub domykanie końcówek); rytm = frazowanie i pauzy; mimika = ruch ust i twarzy towarzyszący głosowi, o ile mówca jest w kadrze. Uzasadnienie to cytaty z didaskaliów SC; opis mimiki kadru w całości należy do plików scen.

### 4.1 GL-01 Karolina Kowalska

| Pole | Wartość |
|---|---|
| Rola i występy | 19 lat (`SC L35` `19 lat. Córka Marty i Piotra. Studentka informatyki.`); mówi w S1, S5 (głos z telefonu, poza kadrem), S9; w S10 i S14 bez kwestii (KANON-SC) |
| Zakres wieku głosu | 18–22 lata brzmienia (PROPOZYCJA) |
| Barwa | jasna, ciepła, średnio-wysoka; lekko przydymiona przy śmiechu (PROPOZYCJA). Deskryptor z `P002`: `KAROLINA (right, young woman, warm voice)` (`P002 L576`) |
| Tempo | 2,8–3,2 słowa/s w pośpiechu (`SC L99` `Mamo -- tak, już wychodziłam, wiem, że --`); 2,2–2,6 w S5 i S9 (PROPOZYCJA) |
| Akcent i język | polski standardowy; akcent w SC i materiałach: BRAK DANYCH (szukano: `SC L35`, `ARCH-02` Karolina); PROPOZYCJA: neutralna polszczyzna młodej warszawianki |
| Emocjonalność | S1: radość bez cienia (`SC L87` `Karolina śmieje się głośno.`; MAT-R4 `ARCH-02 L30` `Scena 1 to ostatnia scena w tym odcinku kiedy Karolina się śmieje.`); S5: `SC L388` `KAROLINA (cicho, jakby z knajpy)`; S9: `SC L957` `KAROLINA (cicho)` |
| Zmiana głosu w czasie | od głośnej, szybkiej radości (S1), przez przyciszony głos „z knajpy” (S5), do cichych, urwanych zdań (S9: `SC L949` `Czy to jest...`); w S10 i S14 kwestii nie ma (SC: cisza). Kierunek: z otwartego głosu w ściszony (PROPOZYCJA REZYSERSKA) |
| Wymowa, rytm i mimika towarzysząca (PROPOZYCJA REZYSERSKA; ECHO-047) | wymowa: polszczyzna potoczna, końcówki skracane w pośpiechu (`SC L99` `Mamo -- tak, już wychodziłam, wiem, że --`); w S5 i S9 bliska, przyciszona (`SC L388` `KAROLINA (cicho, jakby z knajpy)`, `SC L957` `KAROLINA (cicho)`). Rytm: S1 szybkie repliki w parze z Michałem, śmiech jako zdarzenie głosowe (`SC L87` `Karolina śmieje się głośno. Michał też. Bierze jej rękę.`); S9 pauzy w środku zdania (`SC L949` `Czy to jest...`). Mimika: S1 uśmiech słyszalny w głosie; S5 twarzy w kadrze nie ma (GO-03); S9 napięte usta i oddech przed zdaniem |
| Opis do zaprojektowania głosu (EN, PROPOZYCJA) | `Young woman, 19. Warm, bright, mid-high voice with a quick, easy delivery and an unforced laugh; everyday Warsaw Polish speech rhythm; when worried she drops to a soft, close, slightly breathy murmur with short broken sentences.` |
| Próbne linie (PL kanon; EN PROPOZYCJA) | (1) `SC L76` `Skąd ty w ogóle masz takie rzeczy.` — „Where do you even get things like this.” (`P002` kw. L01); (2) `SC L99` `Mamo -- tak, już wychodziłam, wiem, że --` — „Mom, yes, I was already leaving, I know that...” (`P002` kw. L07); (3) `SC L389` `Mamo, byliśmy z Michałem na tej wystawie o której mówiłam.` — „Mom, we went with Michal to that exhibition I told you about.”; (4) `SC L958` `On jest zdrowy. Ma gorączkę, ale powiedzieli, że to nie...` — „He is healthy. He has a fever, but they said it is not...” |
| Wskazanie dla Seedance 2.5 | referencja audio `VOICE_KAROLINA` (2–30 s, GG-04) powiązana z referencją obrazową Karoliny (`A03`); w prompcie deskryptor „right, young woman, warm voice” (z `P002`, źródło historyczne) i kwestia EN w cudzysłowie z nazwą języka przed kwestią (GG-02); tryb referencji wyklucza klatkę startową (GG-05). Scena 1: kwestie L01, L03, L05, L07, L09, L12 z planu `P002` 4.2 (układ klipów pod Seedance ustalą pliki scen, RG-14). S5: głos z telefonu, bez Karoliny w kadrze (GO-03) |
| Wskazanie dla dubbingu PL | aktorka głosowa 18–24, polszczyzna standardowa; kwestie Sceny 1 zgrać z oknami `P002` 4.2 (np. kw. L01 w `P002 L180`: okno EN `2875 (8)` ms, kwestia PL `2500 (7)` ms przy 2,8 słowa/s) |
| Rozbieżności i BRAK DANYCH | akcent: BRAK DANYCH (szukano: SZ-AK); ta sama osoba w trzech rejestrach (S1, S5, S9) — do sprawdzenia w teście z sekcji 9 |

### 4.2 GL-02 Michał Zawadzki

| Pole | Wartość |
|---|---|
| Rola i występy | 22 lata (`SC L36` `22 lata. Chłopak Karoliny. Zwykły, ciepły, żywy.`); mówi tylko w S1 (cztery kwestie); później tylko wiadomości tekstowe i sweter, bez głosu (KANON-SC) |
| Zakres wieku głosu | 20–25 lat brzmienia (PROPOZYCJA) |
| Barwa | spokojna, ciepła, średnio-niska; deskryptor z `P002`: `MICHAL (left, young man, calm warm voice)` (`P002 L576`) |
| Tempo | 2,5–2,8 słowa/s, niespieszny (`SC L78` `MICHAŁ (wzruszenie ramionami, bez wstydu)`) (PROPOZYCJA) |
| Akcent i język | polski standardowy; akcent: BRAK DANYCH (szukano: SZ-AK) |
| Emocjonalność | szczerość bez ironii: MAT-R4 `U07 L11` `Michał mówi to bez ironii i bez wstydu.`; `ARCH-02 L42` `Michał nie wie że umrze.` (wskazówka: grać bez cienia) |
| Zmiana głosu w czasie | brak okresów; głos musi być **stały w całej Scenie 1** (kwestie w trzech klipach K04, K05, K06) — to główne ryzyko spójności (GG-06), stąd referencja audio |
| Wymowa, rytm i mimika towarzysząca (PROPOZYCJA REZYSERSKA; ECHO-047) | wymowa: wyraźna, niespieszna, pełne końcówki, bez ironii (MAT-R4 `U07 L11` `Michał mówi to bez ironii i bez wstydu.`; `SC L78` `MICHAŁ (wzruszenie ramionami, bez wstydu)`). Rytm: odpowiedzi krótsze od replik Karoliny; przy `SC L96` `No weź, odbierz.` przyspiesza. Mimika: stały, ciepły uśmiech; na końcu sceny gest rozłożonych rąk (`SC L119–L120` `Karolina odwraca się raz jeszcze i patrzy na jego sweter ze śmiechem. On rozkłada ręce.`) |
| Opis do zaprojektowania głosu (EN, PROPOZYCJA) | `Young man, 22. Warm, calm, slightly low-mid voice; relaxed and unhurried; entirely sincere — no irony, no performing; a faint smile in the voice.` |
| Próbne linie (PL kanon; EN PROPOZYCJA) | (1) `SC L79` `Mama kupiła na świętego Mikołaja. Powiedziałem, że ładny.` — „Mom bought it for Saint Nicholas Day. I said it was nice.” (`P002` kw. L02); (2) `SC L85` `A mi przynosi do teraz, bo mama mówi, że jestem grzeczny.` — „He still brings them to me, because mom says I'm well-behaved.” (`P002` kw. L04); (3) `SC L96` `No weź, odbierz.` — „Come on, answer it.” (`P002` kw. L06); (4) `SC L114` `No to co, kawa po wykładzie?` — „So then, coffee after the lecture?” (`P002` kw. L11) |
| Wskazanie dla Seedance 2.5 | referencja audio `VOICE_MICHAL` powiązana z referencją obrazową Michała (`A03`); jego kwestie L02, L04, L06, L11 z planu `P002` 4.2 padają w trzech klipach (K04, K05, K06; układ z `P002`, RG-14), więc spójność głosu klip do klipu to główne ryzyko (GG-06); w klipie K05 mówią trzy głosy: kolejność referencji zgodna z kolejnością mówców (GG-07); dialog EN w cudzysłowie z nazwą języka (GG-02) |
| Wskazanie dla dubbingu PL | aktor głosowy 20–26; kw. L04: okno EN 4000 ms i kwestia PL 4000 ms przy 2,8 słowa/s (`P002 L183` `4000 (11)`), więc przy wolniejszym tempie PL przekracza okno (`P002 L948` `cztery kwestie przekraczaja okno`) |
| Rozbieżności i BRAK DANYCH | nazwisko: `SC L36` Zawadzki, a `ARCH-02` nagłówek „MICHAŁ WIŚNIEWSKI” (`A01` RK-11); akcent: BRAK DANYCH (szukano: SZ-AK) |

### 4.3 GL-03 Dr Marta Kowalska

| Pole | Wartość |
|---|---|
| Rola i występy | 38 lat (`SC L33` `38 lat. Analityczka sieci PSE. Skupiona, pragmatyczna.`); mówi w S1 (poza kadrem, z telefonu), S2, S5, S6, S9, S11 (KANON-SC) |
| Zakres wieku głosu | 35–42 lata brzmienia (PROPOZYCJA) |
| Barwa | niskośrednia, opanowana, szybka dykcja, lekko szorstka od długich zmian (PROPOZYCJA); przez telefon: cienka, „blaszana” — `P002 L651` `a faint tinny voice through the phone speaker` |
| Tempo | 3,0–3,3 słowa/s w pracy; 2,3–2,6 w rejestrze prywatnym (S5) (PROPOZYCJA) |
| Akcent i język | polski standardowy; akcent: BRAK DANYCH (szukano: SZ-AK) |
| Emocjonalność | dwa rejestry: zawodowy i prywatny. `SC L400–L401` `MARTA (innym głosem -- trochę cieplejszym i bardziej skupionym naraz)`; MAT-R4 `ARCH-02 L16` `Kiedy rozmawia przez telefon z Karoliną, zmienia się coś w głosie.`; S1: `SC L101` `MARTA (przez telefon, słychać, że jest w pośpiechu)`; S6: `SC L577` `MARTA (bardzo spokojnie)` |
| Zmiana głosu w czasie | S1 pośpiech przez telefon → S2 rutyna → S5 miękko i „innym głosem” (`SC L385` `MARTA (odbiera, miękko)`) → S6 neutralna powierzchnia, napięcie pod spodem → S9 krótkie zdania (`SC L946` `Słyszę.`, `SC L967` `Jedz.`) → S11 komenda i oszczędność (`SC L1023–L1024`). Kierunek: coraz oszczędniejszy, bardziej rozkazujący głos (PROPOZYCJA REZYSERSKA, wniosek z kwestii) |
| Wymowa, rytm i mimika towarzysząca (PROPOZYCJA REZYSERSKA; ECHO-047) | wymowa: wyraźna, rzeczowa, kwestie ucinane (`SC L102` `Karolina, czy wzięłaś klucze od piwnicy, bo --`); w rejestrze prywatnym wolniej i miękko (`SC L385` `MARTA (odbiera, miękko)`, `SC L400–L401` `MARTA (innym głosem -- trochę cieplejszym i bardziej skupionym naraz)`); w S6 bardzo równo (`SC L577` `MARTA (bardzo spokojnie)`). Rytm: w pracy krótkie frazy i komendy (`SC L946` `Słyszę.`). Mimika: S1 ust nie widać (głos z telefonu, GO-01); S5 miękka twarz przy telefonie; S6 twarz bez wyrazu, napięcie pod spodem |
| Opis do zaprojektowania głosu (EN, PROPOZYCJA) | `Woman, 38. Low-mid, controlled, brisk professional voice with clipped phrasing, slightly rough from long shifts; neutral and efficient at work; with her daughter the same voice warms, slows and softens. Over a phone speaker: thin, tinny, hurried.` |
| Próbne linie (PL kanon; EN PROPOZYCJA) | (1) `SC L102` `Karolina, czy wzięłaś klucze od piwnicy, bo --` — „Karolina, did you take the basement keys, because...” (`P002` kw. L08); (2) `SC L402` `I co? Przypomina?` — „And? Does it remind you?”; (3) `SC L578` `Tak. Pewnie zakłócenia.` — „Yes. Probably interference.”; (4) `SC L1023–L1024` `Dobrze. Przejmujemy ich stanowiska. Ty dajesz radę przy R-szesnaście?` — „Good. We are taking over their stations. Can you handle R-sixteen?” |
| Wskazanie dla Seedance 2.5 | w S2, S5, S6, S9, S11: referencja audio `VOICE_MARTA` powiązana z referencją obrazową Marty (`A03`). W S1 Marty nie ma w kadrze: głos wchodzi jako referencja audio bez obrazu (samo audio bez obrazu dozwolone w serii 2.5, GG-04) albo jest dokładany w montażu; wariant bez referencji (głos losowy, podmiana w montażu) to pytanie P-4 z `P002`, nie rozstrzygane tutaj (GO-01) |
| Wskazanie dla dubbingu PL | aktorka głosowa 35–42, niski środek skali; w S1 ust Marty nie widać, więc dubbing PL w oknach kw. L08 (`P002 L187` `2875 (8)`) i kw. L10 (`P002 L189` `2250 (6)`) nie wymaga dopasowania do ruchu ust |
| Rozbieżności i BRAK DANYCH | w MAT-R4 Marta „faint mother voice” bez słów (`P002` odstępstwo T6) — obowiązuje SC; akcent: BRAK DANYCH (szukano: SZ-AK) |

### 4.4 GL-04 Tomek Wiśniewski

| Pole | Wartość |
|---|---|
| Rola i występy | 35 lat (`SC L44` `35 lat. Podwładny Marty w PSE.`); mówi w S2 i S6; w S11 jego stanowisko jest puste (`SC L1012` `Gdzie jest Tomek?`) (KANON-SC) |
| Zakres wieku głosu | 32–40 lat brzmienia (PROPOZYCJA) |
| Barwa | swobodna, średnio-niska, zmęczona dyżurem (MAT-R4 `ARCH-02 L88` `Zwykły, nieco zmęczony dyżurem, z kawą.`) |
| Tempo | 2,6–2,9 słowa/s (PROPOZYCJA) |
| Akcent i język | polski standardowy; akcent: BRAK DANYCH (szukano: SZ-AK) |
| Emocjonalność | S2: rutyna, ulga (MAT-R4 `U07 L22` `Tomek mówi to z ulgą`); `SC L167` `TOMEK (nie rozumiejąc pytania)`; S6: uspokajanie (`SC L575` `Pewnie zakłócenia. Zdarzało się.`) |
| Zmiana głosu w czasie | S2 lekko i swobodnie → S6 uspokajająco, odrobinę zbyt swobodnie; potem nieobecny (PROPOZYCJA REZYSERSKA) |
| Wymowa, rytm i mimika towarzysząca (PROPOZYCJA REZYSERSKA; ECHO-047) | wymowa: swobodna, końcówki połykane, krótkie zdania (`SC L138` `Dobry. Rogowiec znowu dał znać o sobie.`); `SC L167` `TOMEK (nie rozumiejąc pytania)`: zawahanie na początku zdania. Rytm: S2 luźny, S6 uspokajający i odrobinę za lekki (`SC L575` `Pewnie zakłócenia. Zdarzało się.`). Mimika: półuśmiech, kawa w ręku (MAT-R4 `ARCH-02 L88` `Zwykły, nieco zmęczony dyżurem, z kawą.`) |
| Opis do zaprojektowania głosu (EN, PROPOZYCJA) | `Man, 35. Easygoing mid-low voice, tired but friendly; short plain sentences with a half-smile; a reassuring tone that is slightly too casual.` |
| Próbne linie (PL kanon; EN PROPOZYCJA) | (1) `SC L138` `Dobry. Rogowiec znowu dał znać o sobie.` — „Morning. Rogowiec has made itself known again.”; (2) `SC L150` `Nic pilnego. Normalna środa.` — „Nothing urgent. A normal Wednesday.”; (3) `SC L575` `Pewnie zakłócenia. Zdarzało się.` — „Probably interference. It has happened before.” |
| Wskazanie dla Seedance 2.5 | referencja audio `VOICE_TOMEK` powiązana z referencją obrazową Tomka (`A03`); S2: dwóch mówców, S6: trzech (Dyżurna, Marta, Tomek); limit liczby mówców w klipie BRAK DANYCH (GG-07), kolejność referencji zgodna z kolejnością mówców |
| Wskazanie dla dubbingu PL | aktor głosowy 32–40; krótkie kwestie, zapas czasu w oknie EN (do pomiaru po generacji) |
| Rozbieżności i BRAK DANYCH | akcent: BRAK DANYCH (szukano: SZ-AK); nazwisko „Wiśniewski” w `ARCH-02` przypisano także Michałowi (`A01` RK-11) |

### 4.5 GL-05 Prof. Vera Strand — pięć okresów

Jeden głos w pięciu wiekach i trzech językach; kolumny to okresy, wiersze to pola arkusza. Rdzeń do zachowania: MAT-R4 `ARCH-02 L56` `muszą być rozpoznawalnie tą samą osobą` (wskazówka dotyczy twarzy 24- i 64-letniej Very; dla głosu przyjęto ją jako PROPOZYCJĘ).

| Pole | P1 (24 l.) | P2 (ok. 35 l.) | P3 (ok. 49 l.) | P4 (ok. 52 l.) | dziś (64 l.) |
|---|---|---|---|---|---|
| Wiek roli i linie kwestii | `SC L183` `(VERA MA 24 LATA)`; `SC L194–L245` | `SC L429` `(VERA MA OKOŁO 35 LAT)`; `SC L441–L517` | `SC L613` `(VERA MA OKOŁO 49 LAT)`; `SC L643–L754` | `SC L867` `(VERA MA OKOŁO 52 LATA)`; `SC L901` (jedno słowo) | `SC L37` `64 lata. Norweska wirusolog. Mówi po polsku z akcentem.`; `SC L282` (jedno zdanie) |
| Zakres wieku głosu (PROPOZYCJA) | 22–27 | 33–38 | 46–52 | 50–55 | 60–68 |
| Barwa (PROPOZYCJA) | jasna, lekka, średnio-wysoka | niższa, rozluźniona, pewna | równa, głęboka, kontrolowana | cienka, przygaszona, prawie bez dźwięczności | niska, sucha; szept, w którym barwa jest ledwie słyszalna |
| Tempo, słowa/s (PROPOZYCJA) | 2,0–2,4, ostrożnie (`SC L211` `VERA (po polsku, sztywno)`) | 2,8–3,2, szybka wymiana (`SC L455` `Kończą zdania wzajemnie.`) | 2,4–2,7, spokojnie (`SC L642` `VERA (po polsku, spokojnie)`) | jedno słowo, bardzo wolno | 1,5–2,0, szept |
| Akcent i język (SC) | ROZBIEŻNOŚĆ RG-13, bez rozstrzygnięcia: `SC L190–L191` `lekki akcent, kiedy pyta o drogę po polsku.` oraz `SC L193` `po polsku z silnym akcentem`; nota `SC L52` `z wyraźnym norweskim akcentem` | polski „prawie bez akcentu” (`SC L432` `Polski prawie bez akcentu.`); do córki po norwesku (`SC L516`) | polski (`SC L642`), akcent w SC: BRAK DANYCH (szukano: SZ-AK; MAT-R4 `BP3 L12` `Mówi po polsku bez akcentu.`); w gabinecie po polsku, bez napisów (`SC L714`; ECHO-319, było: po norwesku) | po polsku, bez napisu (`SC L900`; ECHO-319, było: `VERA (do siebie, bardzo cicho, po norwesku -- napisy)`) | norweski szept, napisy PL (`SC L281` `VERA (do siebie, szeptem, po norwesku -- napisy polskie)`) |
| Emocjonalność (SC) | `SC L188` `nieśmiała pewność siebie` | `SC L432` `Vera swobodniejsza, pewniejsza.` | `SC L675` `VERA (bez dramatyzmu, po polsku)` | `SC L900` `bardzo cicho` | `SC L269` `Z czymś w rodzaju spokoju osoby, która po bardzo wielu latach` |
| Wymowa, rytm i mimika towarzysząca (PROPOZYCJA REZYSERSKA; ECHO-047) | wymowa: poprawna, sztywna, głoski wyraźnie oddzielone, obcy akcent wg RG-13 (`SC L211` `VERA (po polsku, sztywno)`); mimika: nieśmiała, uśmiech szybko znika (`SC L188` `nieśmiała pewność siebie`) | wymowa: płynna, prawie bez akcentu (`SC L432` `Polski prawie bez akcentu.`); rytm: kończy zdania razem z Dąbrowskim (`SC L455` `Kończą zdania wzajemnie. Nie zauważają, że to robią.`); mimika: swobodna | wymowa: równa, akcent minimalny; rytm: wolne frazy bez podnoszenia głosu (`SC L675` `VERA (bez dramatyzmu, po polsku)`); mimika: nieruchoma, pełna kontroli | wymowa: jedno słowo po polsku (ECHO-319, było: po norwesku), ledwie dźwięczne (`SC L900` `bardzo cicho`); mimika: usta ledwie się poruszają | wymowa: norweski szept, bez dźwięczności (`SC L281`); rytm: bardzo wolny; mimika: spokój (`SC L269` `Z czymś w rodzaju spokoju osoby, która po bardzo wielu latach`) |
| Opis do zaprojektowania głosu (EN, PROPOZYCJA) | `Young woman, 24, Norwegian. Light, clear mid-high voice; careful, slightly stiff Polish with a Norwegian accent (strength per RG-13: light or strong, to be decided), correct grammar, deliberate pauses; shy confidence.` | `Woman, about 35. Settled, lower, relaxed voice; fluent Polish with almost no accent; quick overlapping exchanges with a colleague; quiet certainty.` | `Woman, about 49. Level, controlled, low-mid voice; calm to the point of flatness; minimal accent; no raised volume, no tremor.` | `Woman, about 52. Thin, muted voice; a single whispered word in Norwegian, barely voiced.` | `Woman, 64. Low, dry, steady whisper in Norwegian; unhurried; the calm of someone who has arrived where she wanted to be.` |
| Próbne linie (PL kanon; EN PROPOZYCJA) | (1) `SC L194` `Przepraszam... gabinet profesora Dąbrowskiego? Numer...` — „Excuse me... Professor Dabrowski's office? Number...”; (2) scena 5 (dawny P1), po ECHO-147: `Uczyłam się przed wyjazdem. Poza tym mój tata pochodzi z Polski.` — „I studied before I left. Besides, my dad is from Poland.” (dawna kwestia „…rok przed przyjazdem. Słowniki, kursy. Wiedziałam, że tu jadę.” nie obowiązuje) | (1) `SC L473` `Pracowałam nad tym od wielu lat.` — „I have been working on this for many years.”; (2) `SC L489` `Będę na ósmą. Dobranoc.` (tekst wg ECHO-209) — „I'll be there at eight. Good night.” | (1) `SC L676` `Wiem o Kaśce.` — „I know about Kaska.”; (2) `SC L696` `To ja wiem.` — „Then I know.”; (3) `SC L744–L745` `Muszę wyjechać. To było moje. Ten projekt, ta praca. Muszę to zrobić sama, bez -- bez tego wszystkiego.` — „I have to leave. This was mine. This project, this work. I have to do it alone, without -- without all of this.” | `SC L901` `Moje.` — po polsku, bez napisu (ECHO-319, było: brzmienie norweskie); nagranie E01-P4-001: do odsłuchu właściciela | `SC L282` `Już po wszystkim.` — brzmienie norweskie: BRAK DANYCH (szukano: `SC L281–L283`; jak obok) |
| Wskazanie dla Seedance 2.5 | referencja audio `VOICE_VERA_P1` (2–30 s, GG-04) z referencją obrazową Very w tym wieku (`A03`); dialog EN w cudzysłowie z nazwą języka (GG-02) i deskryptorem akcentu (MAT-R4 `BP1 L108` `Norweski akcent Very w angielskim: delikatna barwa głosu, poprawna gramatyka ale lekka sztywność`) | `VOICE_VERA_P2`; kwestie PL jako EN (PROPOZYCJA); kwestia do córki po norwesku: Q3 (GG-01) | `VOICE_VERA_P3`; jw.; po polsku (ECHO-319) | `VOICE_VERA_P4`; jedno słowo: głos poza kadrem (GO-12); po polsku (ECHO-319) | `VOICE_VERA_DZIS`; szept: kandydat na głos montażowy (GG-01) |
| Wskazanie dla dubbingu PL | aktorka głosowa 22–28 grająca akcent (siła akcentu: RG-13, Q6); łuk akcentu wraca w polskim dubbingu „tylko wtedy, gdy lektor/aktorka gra akcent” (`AN3 L541` `W polskim głosie z montażu łuk akcentu wraca tylko wtedy, gdy lektor/aktorka gra akcent.`) | ta sama aktorka lub aktorka o rdzeniu barwy zbliżonym (Q4), akcent minimalny | jw., akcent minimalny lub brak (Q6) | kwestie norweskie: zostają norweskie z napisami PL (kanon SC) albo dubbing (Q3) | jw. |
| Rozbieżności i BRAK DANYCH | RG-01, RG-02, RG-04, RG-08, RG-13 | RG-03, RG-04, RG-08 | RG-03, RG-04, RG-08 | RG-06 | RG-01 |

**Łuk głosu Very (PROPOZYCJA REZYSERSKA).** Od ostrożnego, lekko obcego polskiego (P1), przez swobodę (P2) i kontrolę (P3), po ściszenie (P4) i szept (dziś): z każdą epoką głos traci energię, a zyskuje dyscyplinę. Rdzeń barwy i rytmu zostaje, żeby widz rozpoznał ten sam głos; zmieniają się wiek, tempo, akcent i dźwięczność. Czy głos Very ma przypominać głos Agi, zależy od odpowiedzi na Q5.

### 4.6 GL-06 Prof. Marek Dąbrowski — trzy okresy

| Pole | P1 (30 l.) | P2 (WYLICZENIE: ok. 41 l.) | P3 (WYLICZENIE: ok. 55 l.) |
|---|---|---|---|
| Wiek roli i linie kwestii | `SC L204` `30 lat, nieogolony, w za dużej bluzie,`; `SC L209–L251` | SC: BRAK DANYCH (szukano: obsada `SC L31–L48`, podaje tylko 70 lat); WYLICZENIE 30 + 11 z napisu `SC L431` `OK. 11 LAT PO PRZYJEŹDZIE`; `SC L447–L523`; MAT-R4 `BP2 L11` `Marek Dąbrowski (ok. 41 lat)` | SC: BRAK DANYCH (szukano: jw.); WYLICZENIE 30 + 25 z napisu `SC L615` `OK. 25 LAT PO PRZYJEŹDZIE`; `SC L681–L690`; MAT-R4 `BP3 L13` `Prof. Marek Dąbrowski (ok. 55 lat)` |
| Zakres wieku głosu (PROPOZYCJA) | 28–33 | 38–44 | 52–58 |
| Barwa (PROPOZYCJA) | ciepły, lekko szorstki baryton, roztargniony | stabilny, koleżeński | zmęczony, zamknięty, płaski |
| Tempo, słowa/s (PROPOZYCJA) | 2,5–2,8, z pauzami na namysł | 2,8–3,2, dopowiada za Verę | 2,0–2,4, długie pauzy (`SC L689` `(długa chwila)`) |
| Akcent i język (SC) | polski (`SC L218`); akcent: BRAK DANYCH (szukano: SZ-AK) | polski, do Agi także (`SC L522` `DĄBROWSKI (po polsku, bierze ją na ręce)`) | polski; akcent: BRAK DANYCH (szukano: SZ-AK) |
| Emocjonalność | uważna ciekawość (`SC L247` `Coś w jego twarzy -- nie ocena.`) | ciepło bez pomniejszania (MAT-R4 `U07 L90` `Dąbrowski oddaje jej intelektualną wyższość.`) | bezradna szczerość (MAT-R4 `U07 L102` `To jest szczera odpowiedź i najgorsza możliwa.`) |
| Wymowa, rytm i mimika towarzysząca (PROPOZYCJA REZYSERSKA; ECHO-047) | wymowa: wyraźna, niedbała, zdania zawieszane w pół (`SC L204` `30 lat, nieogolony, w za dużej bluzie,`); rytm: pauzy na namysł; mimika: uważne spojrzenie bez oceny (`SC L247` `Coś w jego twarzy -- nie ocena.`) | wymowa: pewna, szybka; rytm: dopowiada za Verę (`SC L455` `Kończą zdania wzajemnie. Nie zauważają, że to robią.`); mimika: swobodna, ciepła | wymowa: ściszona, bez intonacji; rytm: długie pauzy (`SC L689` `(długa chwila)`); mimika: zamknięta twarz |
| Opis do zaprojektowania głosu (EN, PROPOZYCJA) | `Man, 30. Warm, slightly rough baritone; absent-minded and a little rumpled; pauses mid-thought, then speaks with careful attention.` | `Man, about 41. Grounded, collegial baritone; at ease; finishes the other person's sentences.` | `Man, about 55. Tired, closed baritone; flat and careful; long pauses; the voice of someone who has stopped explaining himself.` |
| Próbne linie (PL kanon; EN PROPOZYCJA) | (1) `SC L209` `Vera Strand?` — „Vera Strand?”; (2) `SC L218` `Doktorem. Jeszcze nie profesorem. Wejdź.` — „Doctor. Not a professor yet. Come in.” | (1) `SC L447` `Masz rację. Diabeł tkwi w wariancie rs1799945.` — „You are right. The devil is in the variant rs1799945.”; (2) `SC L523` `Jutro park. Obiecuję.` — „Tomorrow, the park. I promise.” | `SC L690` `Nie wiem.` — „I don't know.” |
| Wskazanie dla Seedance 2.5 | referencja audio `VOICE_DABROWSKI_P1` z referencją obrazową Dąbrowskiego w tym wieku (`A03`) | `VOICE_DABROWSKI_P2` | `VOICE_DABROWSKI_P3` |
| Wskazanie dla dubbingu PL | aktor głosowy 30–40 | ten sam aktor lub zbliżony rdzeń barwy | aktor 50–60 albo ten sam aktor z postarzeniem (Q4) |
| Rozbieżności i BRAK DANYCH | RG-08 | RG-08 | RG-08; w P4 nie występuje w kadrze, umiera poza kadrem (`SC L47` `i umiera poza kadrem w Zero Day.`) |

### 4.7 GL-07 Dr Aga Bryk z d. Strand — trzy okresy i zmęczenie w E01

| Pole | P2 (mała, 4–5 l.) | P3 (19 l.) | dziś (34 l.) |
|---|---|---|---|
| Wiek roli i linie kwestii | `SC L511` `Z pokoju: AGA (mała, może 4-5 lat) wybiega do kuchni.`; `SC L514`, `SC L520` | `SC L636` `Aga (19 lat) właśnie wróciła --`; `SC L640–L750` | `SC L39` `34 lata. Doktor chorób zakaźnych, Szpital Bielański.`; kwestie w tabeli 4.7a |
| Zakres wieku głosu (PROPOZYCJA) | 4–6, głos dziecięcy | 17–22 | 30–38 |
| Barwa (PROPOZYCJA) | jasna, wysoka, dziecięca, piskliwa z radości | świeża, młoda, naturalna, lekko zmęczona | czysta, średnia, rzeczowa; z czasem niska, sucha |
| Tempo, słowa/s (PROPOZYCJA) | szybkie, wybuchowe okrzyki | 2,6–3,0 | 2,9–3,3 w S4; 1,8–2,5 w S12–S14 |
| Akcent i język (SC) | po polsku, także do mamy, bez napisów (`SC L513` `AGA (po polsku)`; ECHO-318, było: `AGA (po norwesku -- napisy polskie)`); do taty po polsku (`SC L519` `AGA (do Marka, który wraca z wydrukiem)`; tata odpowiada po polsku, `SC L522`) | po polsku (`SC L639` `AGA (po polsku, naturalnie)`) i w gabinecie też po polsku, bez napisów (`SC L711`; ECHO-319, było: `AGA (po norwesku -- napisy polskie)`); MAT-R4 `BP3 L245` `Aga podobnie.` (lekki norweski akcent w scenie pakowania; Q3 wariant B) | polski |
| Emocjonalność | radość, przeciągnięte `Pappaaaaa.` (`SC L520`) | `SC L653` `AGA (nie jest przekonana, ale nie drąży)`; `SC L749` `AGA (cicho)` | od profesjonalnego skupienia do wyczerpania (tabela 4.7a) |
| Wymowa, rytm i mimika towarzysząca (PROPOZYCJA REZYSERSKA; ECHO-047) | wymowa: dziecięca, przeciągane samogłoski (`SC L520` `Pappaaaaa. Jutro park?`); rytm: wybuchowe okrzyki; mimika: szeroko otwarte oczy, radość | wymowa: naturalna, bez dopowiadania (`SC L639` `AGA (po polsku, naturalnie)`); rytm: urywane, bez przekonania (`SC L653` `AGA (nie jest przekonana, ale nie drąży)`); mimika: zmęczona, uważna | wymowa: dokładna, kliniczna, z czasem zanikająca; rytm: wg tabeli 4.7a; mimika: od skupienia do wyczerpania (`SC L1111` `Za zmęczona na płacz.`) |
| Opis do zaprojektowania głosu (EN, PROPOZYCJA) | `Girl, 4–5. Bright, high, clear child's voice, bursting with excitement; short breathless phrases; Polish, also to her mother (ECHO-318).` | `Young woman, 19. Fresh, natural, slightly tired mid-high voice; direct; switches quietly to Norwegian with her mother in the packing scene.` | `Woman, 34. Clear, brisk, exact mid-range voice with clinical focus; over the days it lowers, dries and slows into a flat, exhausted near-whisper.` |
| Próbne linie (PL kanon; EN PROPOZYCJA) | (1) `SC L514` `Mamma! Pappa powiedział, że możemy jutro do parku!` — po polsku, bez napisów (ECHO-318); (2) `SC L520` `Pappaaaaa. Jutro park?` — „Daaaaddy. Park tomorrow?” | (1) `SC L640` `Mamo, jest coś do jedzenia? Byłam na wykładzie do ósmej.` — „Mom, is there anything to eat? I was at lectures until eight.”; (2) `SC L750` `Wrócisz?` — brzmienie norweskie BRAK DANYCH (szukano: `SC L750`), napis PL z SC | patrz tabela 4.7a |
| Wskazanie dla Seedance 2.5 | referencja audio `VOICE_AGA_MALA`; głos dziecka: Q7; filtry dla głosu dziecka: BRAK DANYCH (GG-13) | `VOICE_AGA_19`; po polsku (ECHO-319) | `VOICE_AGA_DZIS`: jedna referencja; zmianę stanu (zmęczenie) opisują deskryptory w prompcie (skuteczność: BRAK DANYCH, GG-03), a głos wyniku może odbiegać od referencji (GG-06); referencje obrazowe Agi w każdym wieku: `A03` |
| Wskazanie dla dubbingu PL | głos dziecka lub stylizacja: Q7 | aktorka 18–24 | aktorka 30–38; najlepiej ta sama aktorka co w P3 (Q4) |
| Rozbieżności i BRAK DANYCH | RG-02, RG-03, RG-05 (w `BP2 L12` do taty po polsku, a `BP2 L26` `Aga z tatą: po angielsku.` — sprzeczność wewnątrz MAT-R4); filtry dla głosu dziecka: GG-13 | RG-03 | RG-10 |

#### 4.7a Aga dziś — stan głosu w kolejnych scenach (zmęczenie)

Kolejność ekranowa SC; oś T wg napisów (kolejność dni nie jest w SC ściśle chronologiczna: `A01` RK-21). Stan głosu to PROPOZYCJA REZYSERSKA wyprowadzona z didaskaliów (cytaty).

| Scena i napis T | Didaskalia (SC) | Próbna linia (PL kanon; EN PROPOZYCJA) | Stan głosu |
|---|---|---|---|
| S4, `SC L294` `T MINUS 9 DNI` | `SC L306` `AGA (też nie zatrzymując się)`; `SC L347` `AGA (już wychodzi)` | `SC L348` `Nie wiem jeszcze. Dlatego pytam.` — „I don't know yet. That's why I'm asking.” | rześki, rzeczowy, szybki (2,9–3,3 słowa/s) |
| S7, `SC L767` `T MINUS 7 DNI` | `SC L786` `AGA (bardzo cicho)` | `SC L787` `Ktoś to zaprojektował.` — „Someone designed it.” | ściszony, napięty, wolniejszy (2,0–2,4) |
| S12, `SC L1050` `T MINUS 2 DNI` | `SC L1102` `Aga ściska jego rękę. Mocniej niż trzeba.` | `SC L1100` `Jestem tu. Nigdzie nie idę.` — „I'm here. I'm not going anywhere.” | niski, miękki, trzymany pod kontrolą; blisko szeptu (2,0–2,5) |
| S13, `SC L1108` `T MINUS 1 DZIEŃ` | `SC L1111` `Za zmęczona na płacz.`; `SC L1123` `AGA (po długiej chwili)` | `SC L1119` `O czwartej czternaście.` — „At fourteen past four.”; `SC L1130–L1131` `Policz. I przygotuj drugie piętro -- będziemy potrzebować miejsca.` — „Count. And prepare the second floor -- we will need the space.” | płaski, suchy, wyczerpany, bez wibracji; ostatnia kwestia wraca do trybu polecenia (MAT-R4 `U07 L131` `Aga CHCE się zatrzymać.` — widać to w oddechu, nie w głosie) |
| S14, `SC L1158` `MONTAŻ -- T ZERO` | `SC L1218` `AGA (szeptem, do siebie)`; `SC L1215` `Porównuje je. Ręce się nie trzęsą.` | `SC L1219` `To niemożliwe.` — „That's impossible.” | szept, bez drżenia |

### 4.8 GL-08 Dr Paweł Bryk

| Pole | Wartość |
|---|---|
| Rola i występy | 38 lat (`SC L42` `38 lat. Chirurg, Szpital Bielański. Mąż Agi.`); mówi w S4 (dwie kwestie) i S12; w S7 widać go za szybą (`SC L796` `Żywy. Rozmawia z rezydentką, gestykuluje, tłumaczy.`), bez słyszalnej mowy (GO-07) |
| Zakres wieku głosu | 34–42 lata (PROPOZYCJA) |
| Barwa | ciepły, spokojny baryton, mówi tak, jak ktoś „kto tłumaczy i lubi tłumaczyć” (MAT-R4 `ARCH-02 L76` `Wysoki, spokojny, ciepły — ktoś kto tłumaczy i lubi tłumaczyć.`) |
| Tempo | S4: 2,8–3,2 w biegu (`SC L303` `PAWEŁ (nie zatrzymując się)`); S12: 1,5–2,2, z przerwami (PROPOZYCJA) |
| Akcent i język | polski standardowy; akcent: BRAK DANYCH (szukano: SZ-AK) |
| Emocjonalność | S4: czułość wbudowana w logistykę (MAT-R4 `ARCH-02 L78` `mówi to w biegu, bez dramatyzmu`); S12: `SC L1057` `PAWEŁ (głosem, który gorączka już trochę zmieniła)` i `SC L1090` `PAWEŁ (po dłuższej chwili, nie otwierając oczu)` |
| Zmiana głosu w czasie | S4 zdrowy i sprawny → S12 chrypka, ściszenie, długie pauzy, zanik; śmierci nie pokazujemy, monitor milknie (`A01` ZS-10) (PROPOZYCJA REZYSERSKA) |
| Wymowa, rytm i mimika towarzysząca (PROPOZYCJA REZYSERSKA; ECHO-047) | wymowa: wyraźna, ciepła, tłumaczy zdania w całości; S4 w biegu (`SC L303` `PAWEŁ (nie zatrzymując się)`); S12 chrypka (`SC L1057` `PAWEŁ (głosem, który gorączka już trochę zmieniła)`). Rytm: S12 długie przerwy (`SC L1090` `PAWEŁ (po dłuższej chwili, nie otwierając oczu)`). Mimika: S4 półuśmiech; S12 oczy zamknięte, usta ledwie się poruszają |
| Opis do zaprojektowania głosu (EN, PROPOZYCJA) | `Man, 38. Warm, calm, unhurried baritone of someone who likes to explain; dry humour. In the ICU the same voice roughened by fever, quieter, with long pauses and a thin edge of effort.` |
| Próbne linie (PL kanon; EN PROPOZYCJA) | (1) `SC L304` `Obiad odpada. Mam operację o czternastej i raport po.` — „Lunch is off. I have surgery at two and a report after.”; (2) `SC L310` `Kochana jesteś.` — „You're wonderful.”; (3) `SC L1058–L1059` `Przepraszam, że zawsze mówiłem, że nie umiesz się rozluźnić w weekendy.` — „I'm sorry I always said you couldn't relax on weekends.”; (4) `SC L1097` `Zostań.` — „Stay.” |
| Wskazanie dla Seedance 2.5 | referencja audio `VOICE_PAWEL` powiązana z referencją obrazową Pawła (`A03`); dwa stany głosu (zdrowy, gorączka) opisane deskryptorami w prompcie (GG-03), jedna referencja (odchylenie głosu wyniku: GG-06); S12 także jako głos poza kadrem nad insertem dłoni (GO-13) |
| Wskazanie dla dubbingu PL | aktor głosowy 34–42; w GO-13 ust nie widać, więc dubbing bez dopasowania do ruchu ust |
| Rozbieżności i BRAK DANYCH | akcent: BRAK DANYCH (szukano: SZ-AK); dzień zgonu: `A01` RK-26 (nie dotyczy głosu) |

### 4.9 GL-09 Joanna (pielęgniarka)

| Pole | Wartość |
|---|---|
| Rola i występy | `SC L321` `PIELĘGNIARKA JOANNA czeka.`; wiek w SC: BRAK DANYCH (szukano: `SC L321–L345`, `SC L1113–L1130`; SZ-WI); MAT-R4 `BS4 L12` `40+ lat. Fartuch pielęgniarski.`; mówi w S4 i S13 (KANON-SC) |
| Zakres wieku głosu | 40–55 lat brzmienia (PROPOZYCJA; wiek roli: tylko MAT-R4 `BS4 L12` `40+ lat`; SZ-WI) |
| Barwa | praktyczna, równa, średnia, bez ozdób (PROPOZYCJA) |
| Tempo | S4: 2,7–3,0; S13: 2,0–2,4 (PROPOZYCJA) |
| Akcent i język | polski standardowy; akcent: BRAK DANYCH (szukano: SZ-AK) |
| Emocjonalność | S4: rzeczowa czujność, pytanie pod którym jest niepokój (`SC L345` `Już zleciłam. Pani doktor -- myśli pani, że to poważne?`); S13: `SC L1115` `JOANNA (cicho)` |
| Zmiana głosu w czasie | S4 głos pracy na pełnych obrotach → S13 po nocy ściszony, bez pytań (`SC L1127` `Nie liczyłam.`) (PROPOZYCJA REZYSERSKA) |
| Wymowa, rytm i mimika towarzysząca (PROPOZYCJA REZYSERSKA; ECHO-047) | wymowa: zawodowo wyraźna, bez ozdób; S13 przyciszona (`SC L1115` `JOANNA (cicho)`). Rytm: krótkie pytania (`SC L1116` `O której?`). Mimika: S4 czujne spojrzenie; S13 twarz zmęczona po nocy |
| Opis do zaprojektowania głosu (EN, PROPOZYCJA) | `Woman, an experienced ward nurse. Steady, practical mid-range voice, brisk and exact; on the night shift's last hour, quiet and tired.` |
| Próbne linie (PL kanon; EN PROPOZYCJA) | (1) `SC L345` `Już zleciłam. Pani doktor -- myśli pani, że to poważne?` — „I've already ordered it. Doctor -- do you think it's serious?”; (2) `SC L1116` `O której?` — „What time?”; (3) `SC L1127` `Nie liczyłam.` — „I didn't count.” |
| Wskazanie dla Seedance 2.5 | referencja audio `VOICE_JOANNA` powiązana z referencją obrazową Joanny (`A03`); S4: trzech mówców w segmencie (Paweł, Aga, Joanna), limit liczby mówców w klipie BRAK DANYCH (GG-07) |
| Wskazanie dla dubbingu PL | aktorka głosowa 40–55; S13: głos wchodzi przed obrazem (PD-01) |
| Rozbieżności i BRAK DANYCH | wiek w SC: BRAK DANYCH (szukano: SZ-WI; wartość tylko z MAT-R4 `BS4 L12`); akcent: BRAK DANYCH (szukano: SZ-AK) |

### 4.10 Scena 1: przydział głosów do klipów (z `P002`)

Tabela przenosi z `P002` 4.2 przydział kwestii do mówców, klipów i okien czasowych jako materiał wyjściowy (plik Sceny 1 powstał pod Klinga; oznaczenia klipów K01–K08 i okna z `P002` nie są układem pod Seedance 2.5, RG-14; klip Seedance trwa 4–30 s, GG-14); czasy są planem, nie gwarancją modelu (`DECYZJE L42` `zadne dzis dostepne narzedzie wideo nie gwarantuje trafienia w milisekunde`). Wartości EN i PL (milisekundy i liczba słów) służą dopasowaniu dubbingu (8.2); tempo bazowe 2,8 słowa/s to ZAŁOŻENIE.

| Kwestia (`P002`) | Linia SC | Mówca | Głos (referencja audio i źródło) | Klip (`P002`) | Start–koniec w scenie, ms | EN: ms (słowa) | PL: ms (słowa) |
|---|---|---|---|---|---|---|---|
| L01 | `SC L76` | Karolina | `VOICE_KAROLINA`, w kadrze | K04 | 18500–21375 | 2875 (8) | 2500 (7) |
| L02 | `SC L79` | Michał | `VOICE_MICHAL`, w kadrze | K04 | 21750–26125 | 4375 (12) | 2875 (8) |
| L03 | `SC L82` | Karolina | `VOICE_KAROLINA`, w kadrze | K04 | 26500–30125 | 3625 (10) | 2500 (7) |
| L04 | `SC L85` | Michał | `VOICE_MICHAL`, w kadrze | K04 | 30500–34500 | 4000 (11) | 4000 (11) |
| L05 | `SC L93` | Karolina | `VOICE_KAROLINA`, w kadrze | K05 | 39500–40250 | 750 (2) | 750 (2) |
| L06 | `SC L96` | Michał | `VOICE_MICHAL`, w kadrze | K05 | 40625–42125 | 1500 (4) | 750 (2) |
| L07 | `SC L99` | Karolina | `VOICE_KAROLINA`, w kadrze | K05 | 42750–46000 | 3250 (9) | 2250 (6) |
| L08 | `SC L102` | Marta (telefon) | `VOICE_MARTA`, poza kadrem (GO-01) | K05 | 46000–48875 | 2875 (8) | 2500 (7) |
| L09 | `SC L105` | Karolina | `VOICE_KAROLINA`, w kadrze | K05 | 48875–51375 | 2500 (7) | 2250 (6) |
| L10 | `SC L108` | Marta (telefon) | `VOICE_MARTA`, poza kadrem (GO-01) | K05 | 51625–53875 | 2250 (6) | 2250 (6) |
| L11 | `SC L114` | Michał | `VOICE_MICHAL`, w kadrze | K06 | 58500–60750 | 2250 (6) | 2250 (6) |
| L12 | `SC L117` | Karolina | `VOICE_KAROLINA`, w kadrze | K06 | 61125–62625 | 1500 (4) | 1125 (3) |

W klipie K05 (oznaczenie z `P002`) mówią trzy głosy (Karolina, Michał, Marta z telefonu); limit liczby mówców w klipie Seedance 2.5: BRAK DANYCH (GG-07); trzy referencje audio mieszczą się w limicie 30 s łącznie przy średnio 10 s na próbkę (GG-04; WYLICZENIE). Kwestie L08 i L10 są głosem poza kadrem (GO-01).

---

## 5. Arkusze głosów — role drobne

Role drobne mają skróconą kartę (trzy tabele 5.1–5.3 z tym samym ID wiersza (pole „wymowa, rytm i mimika towarzysząca” w 5.3)). Pola, których SC nie podaje (wiek, akcent, barwa), są BRAK DANYCH albo PROPOZYCJĄ REZYSERSKĄ; zakres wieku głosu dla ról drobnych to „dorosły” (PROPOZYCJA), o ile nie podano inaczej. Tempo ról drobnych: baza 2,8 słowa/s (ZAŁOŻENIE z 1.1).

### 5.1 Charakterystyka i próbne linie

| ID | Rola, płeć i wiek (SC; wiek z beatów jako MAT-R4 z cytatem) | Barwa i styl (PROPOZYCJA) | Opis do zaprojektowania głosu (EN, PROPOZYCJA) | Próbna linia (PL kanon; EN PROPOZYCJA) |
|---|---|---|---|---|
| DR-01 | Studentka (P1): kobieta (`SC L196` `STUDENTKA (wskazuje)`); wiek BRAK DANYCH (szukano: SZ-WI) | jasna, pomocna, rzeczowa | `Young woman, a university student. Light, helpful, matter-of-fact voice; brisk and friendly.` | `SC L197` `Drugie piętro, w lewo, ostatnie drzwi.` — „Second floor, left, the last door.” |
| DR-02 | Marcin (S5): mężczyzna (imię: `SC L141` `Mamy Marcina na miejscu?`); wiek BRAK DANYCH (szukano: SZ-WI) | rzeczowy technik w terenie; przez radio wąskie pasmo i szum (MAT-R4 `U04 L10` `statyczny sygnał radia w PSE`) | `Man, a field technician. Practical, steady mid-low voice, slightly raised over outdoor noise; heard through a crackling two-way radio.` | `SC L377–L378` `Izolacja wygląda na R-17 jak myśleliśmy. Mogę naprawić ale potrzebuję zgody na odłączenie czasowe.` — „The insulation looks like R-17, as we thought. I can repair it, but I need permission for a temporary disconnect.” |
| DR-03 | Dyżurna (S6): kobieta; wiek w SC: BRAK DANYCH (SZ-WI); MAT-R4 `BS6 L12` `kobieta ok. 30 lat.` | podniesiony głos niesiony przez salę, rzeczowy, bez paniki | `Woman, a duty operator. Clear, carrying voice raised across a large room; businesslike, not alarmed.` | `SC L543` `Marta -- masz pilny na wewnętrznym. Numer trzy.` — „Marta -- you have an urgent call on the internal line. Number three.” |
| DR-04 | Lekarz z Berlina (S7): mężczyzna (forma etykiety `SC L771`); wiek w SC: BRAK DANYCH (SZ-WI); MAT-R4 `BS7 L13` `ok. 45 lat`; język: RG-11 | poważny, miarowy baryton; „lekki reverb łącza” (MAT-R4 `U04 L29` `tylko głosy, może lekki reverb łącza`) | `Man, a doctor on a video link. Serious, matter-of-fact mid-low voice, measured; the slight echo of a conference connection.` | `SC L782` `Nikt nie ewoluuje z taką precyzją.` — „Nobody evolves with such precision.”; `SC L791` `WHO i Interpol prowadzą śledztwo.` — „The WHO and Interpol are investigating.” |
| DR-05 | Beata (S11): kobieta (imię); wiek w SC: BRAK DANYCH (SZ-WI); MAT-R4 `BS11 L13` `Beata (ok. 40 lat)` | zwyczajna, lekko niepewna; urywa (`SC L1018` `Beata urywa.`) | `Woman, a control-room colleague. Ordinary, slightly unsure voice; speaks quickly, then trails off.` | `SC L1027` `Dawałam radę na szkoleniu trzy lata temu.` — „I managed at the training three years ago.”; `SC L1016` `I Marek też nie będzie. I Kacper powiedział, że...` — „And Marek won't be in either. And Kacper said that...” |
| DR-06 | Prezenterka (W-10; w W-1 w kadrze, ale bez kwestii: `SC L1144`): kobieta; wiek w SC: BRAK DANYCH (SZ-WI); MAT-R4 `BT10 L10` `kobieta ok. 35–40 lat.` | telewizyjna, wyraźna, równa; ton: `SC L353` `Ton: profesjonalny. Zarządzany niepokój.` | `Woman, a television newsreader. Clear, even, professional broadcast voice; controlled, with managed concern under the surface.` | `SC L358–L359` `Światowa Organizacja Zdrowia zwołała dziś nadzwyczajne posiedzenie w Genewie.` — „The World Health Organization convened an extraordinary session in Geneva today.” |
| DR-07 | Epidemiolog (W-5): kobieta (`SC L841` `Epidemiolog -- zmęczona, bez owijania w bawełnę:`); wiek w SC: BRAK DANYCH (SZ-WI); MAT-R4 `BT5 L12` `kobieta, ok. 50 lat` | zmęczona, bezpośrednia, bez owijania | `Woman, an epidemiologist. Tired, direct voice, no cushioning; speaks plainly and lets the silence after her words stand.` | `SC L847–L848` `Nie mamy leczenia przyczynowego. Pracujemy.` — „We have no causal treatment. We are working.” |
| DR-08 | Premier (W-1): mężczyzna (`SC L1152` `Obserwuje go.` mówi o Wolskiej i Premierze); wiek w SC: BRAK DANYCH (SZ-WI); MAT-R4 `BT1 L13` `mężczyzna, ok. 55 lat` | wyczerpany, powolny, formalny (`SC L1145` `Premier na żywo -- blady, tygodniowy brak snu:`) | `Man, a prime minister live on air. Hoarse, exhausted, formal voice of someone who has not slept for a week; steady but fraying.` | `SC L1148–L1149` `Ogłaszam stan wyjątkowy na terenie całego kraju. Wzywam wszystkich obywateli do...` — „I declare a state of emergency across the entire country. I call on all citizens to...” (kwestia urwana) |
| DR-09 | Rzecznik WHO (S14): płeć niespójna w SC (RG-09); wiek w SC: BRAK DANYCH (SZ-WI); MAT-R4 `BZD L16` `kobieta, ok. 50 lat` | oficjalna, opanowana, po angielsku; ta sama osoba, która wcześniej „nie może skończyć” czytać (`SC L1167` `Nie może skończyć. Ktoś jej podaje szklankę wody.`) | `Woman (per the scene description), a WHO spokesperson. Official, composed voice, speaking English; steady after an earlier failed attempt to finish reading.` | `SC L1195–L1196` `Wirus Y. Klinicznie HYV-1. Śmiertelność u mężczyzn: sto procent. Nie odnotowano żadnego przypadku przeżycia.` — wersja mówiona po angielsku: „Virus Y. Clinically HYV-1. Mortality among men: one hundred percent. No case of survival has been recorded.” (kanon SC = napis PL) |
| DR-10 | Automat (S10): płeć BRAK DANYCH (szukano: `SC L985–L989`: tylko etykieta „Automat:”) | nagrany komunikat, płaski, uprzejmy | `Recorded automated telephone announcement; flat, polite, neutral voice.` | `SC L989` `Numer jest chwilowo niedostępny.` — „The number is temporarily unavailable.” |

### 5.2 Wskazanie dla Seedance 2.5 i dla dubbingu

| ID | Źródło głosu w kadrze | Wskazanie dla Seedance 2.5 | Wskazanie dla dubbingu PL | BRAK DANYCH i rozbieżności |
|---|---|---|---|---|
| DR-01 | w kadrze, jedna kwestia | deskryptor w prompcie i kwestia EN z nazwą języka (GG-02); osobna referencja audio zależy od Q9; w P1 trzech mówców (Vera, Studentka, Dąbrowski; GG-07) | aktorka z puli (Q9) | wiek |
| DR-02 | poza kadrem, radio (GO-02) | głos jako opis „radio” w prompcie albo dokładany w montażu; osobna referencja audio zależy od Q9 | aktor z puli; filtr radiowy w montażu | wiek |
| DR-03 | z oddali (GO-04) | deskryptor „distant, raised voice”; referencja audio wg Q9 | aktorka z puli; pogłos sali w montażu | wiek w SC (MAT-R4: 5.3) |
| DR-04 | z ekranu konferencji (GO-06) | deskryptor „video link”; dwie ścieżki do czasu odpowiedzi na Q11: kwestia po polsku (wniosek z braku adnotacji w SC; polski poza listą języków, GG-01) albo kwestia EN w cudzysłowie z nazwą języka (MAT-R4 `BS7 L13`, GG-02; angielski jest na liście, GG-01) | aktor z puli; efekt łącza w montażu; przy angielskim napisy PL z kanonu zamiast dubbingu (jak DR-09) | język (RG-11, Q11), wiek w SC (MAT-R4: 5.3) |
| DR-05 | w kadrze | S11: dwóch mówców (Marta, Beata); referencja audio wg Q9 | aktorka z puli lub osobna (Q9) | wiek w SC (MAT-R4: 5.3) |
| DR-06 | w kadrze (studio), format telewizyjny: obraz „o jeden stopień” gorszy (MAT-R4 `U03 L88` `Jakość obrazu gorsza o jeden stopień niż główna narracja.`) | deskryptor „broadcast voice”; napisy i paski w montażu | aktorka z puli | wiek w SC (MAT-R4: 5.3) |
| DR-07 | w kadrze (studio) | jw.; cisza po kwestii (PROPOZYCJA: `SC L850` `Cisza w studiu po tym zdaniu.`) | aktorka z puli | wiek w SC (MAT-R4: 5.3) |
| DR-08 | w kadrze (studio); kwestia urwana (PD-02) | deskryptor „live address”; urwanie głosu w montażu | aktor z puli | wiek w SC (MAT-R4: 5.3) |
| DR-09 | w kadrze (konferencja); **mowa angielska** wg adnotacji SC `SC L1194` (Lekarz z Berlina: język bez adnotacji w SC, RG-11) | kwestia EN w cudzysłowie z nazwą języka (GG-02); napisy PL z kanonu w montażu (nie dubbing); ruch ust dla angielskiego: deklaracja lip-sync (GG-08); płeć: Q8 | bez dubbingu (SC: „po angielsku -- napisy polskie”); ewentualnie aktorka z puli do wersji PL | płeć (RG-09), wiek w SC (MAT-R4: 5.3) |
| DR-10 | z telefonu (GO-09) | język kanonu PL poza listą języków (GG-01) → głos systemowy PL w montażu (źródło: Q2) | głos systemowy lub aktorka z puli | płeć |

### 5.3 Pola głosu ról drobnych: wiek, tempo, akcent, emocjonalność, zmiana głosu

Wartości liczbowe i zakresy wieku to PROPOZYCJA REZYSERSKA; wiek roli w SC jest BRAK DANYCH dla wszystkich ról tej sekcji (SZ-WI). Dla DR-03..DR-09 wiek podają pliki beatów (MAT-R4, cytaty w kolumnie „Zakres wieku głosu”) i zakres głosu to wartość z beatów ± 3 lata (PROPOZYCJA REZYSERSKA; gdy beaty podają przedział, jak „ok. 35–40” w DR-06, dolna granica zakresu to dolna wartość minus 3, a górna to górna wartość plus 3); dla DR-01, DR-02, DR-10 żaden plik nie podaje wieku (SZ-WI), więc zakres jest wnioskiem z nazwy roli i kontekstu sceny. Akcent: SC nie podaje adnotacji języka ani akcentu (SZ-AK); „polski standardowy” to ZAŁOŻENIE wynikające z tego, że SC jest po polsku. Zmiana głosu w czasie: wszystkie role tej sekcji występują w jednym segmencie SC (RO-10..RO-19), więc „brak okresów” jest faktem z rejestru ról; zmiany wewnątrz segmentu wynikają z didaskaliów (cytaty).

| ID | Zakres wieku głosu | Tempo, słowa/s | Akcent i język | Emocjonalność (SC) | Zmiana głosu w czasie | Wymowa, rytm i mimika towarzysząca (PROPOZYCJA REZYSERSKA; ECHO-047) |
|---|---|---|---|---|---|---|
| DR-01 | 18–25 (z roli „studentka”, `SC L196`) | 2,8–3,0 | polski standardowy (ZAŁOŻENIE); akcent BRAK DANYCH (szukano: SZ-AK) | `SC L196` `STUDENTKA (wskazuje)`: pomocna, rzeczowa | brak (jedna kwestia) | wymowa: wyraźna, życzliwa, krótka; gest wskazujący (`SC L196` `STUDENTKA (wskazuje)`); mimika: uprzejmy uśmiech |
| DR-02 | 30–50 | 2,6–3,0, podniesiony głos nad hałasem terenu | polski standardowy (ZAŁOŻENIE); akcent BRAK DANYCH (szukano: SZ-AK) | `SC L376` `MARCIN (przez radio)`: rzeczowa prośba o zgodę (`SC L377–L378`) | brak (jedna wypowiedź); stałe zniekształcenie radiowe | wymowa: głośniej niż w pokoju, spółgłoski wyraźne nad szumem radia (`SC L376` `MARCIN (przez radio)`); rytm: prośba w dwóch zdaniach; mimika: brak (poza kadrem) |
| DR-03 | 27–33 (MAT-R4 `BS6 L12` `kobieta ok. 30 lat.`) | 2,8–3,2, głośno przez salę | polski standardowy (ZAŁOŻENIE); akcent BRAK DANYCH (szukano: SZ-AK) | `SC L540` `zadzwoniła dyżurna z drugiego końca sali`: pilność bez paniki | brak (jedna kwestia) | wymowa: podniesiona, samogłoski wydłużone, niesione przez salę (`SC L540` `zadzwoniła dyżurna z drugiego końca sali`); rytm: jedno zdanie bez pauz; mimika: brak (z oddali) |
| DR-04 | 42–48 (MAT-R4 `BS7 L13` `ok. 45 lat`) | 2,4–2,8, miarowo | język kwestii: SC bez adnotacji, MAT-R4 `BS7 L13` `Mówi po angielsku.` (RG-11, Q11); akcent BRAK DANYCH (szukano: SZ-AK) | `SC L771–L773` informacja o śmiertelności; po `SC L784` `Cisza na połączeniu.` wniosek `SC L791` | dwie kwestie rozdzielone ciszą: od danych liczbowych do wniosku o śledztwie, bardziej urzędowo (PROPOZYCJA REZYSERSKA) | wymowa: urzędowa, dokładna przy liczbach; rytm: dwie kwestie rozdzielone ciszą (`SC L784` `Cisza na połączeniu.`); mimika: powaga twarzy na ekranie konferencji |
| DR-05 | 37–43 (MAT-R4 `BS11 L13` `Beata (ok. 40 lat)`) | 2,8–3,2, potem urwanie | polski standardowy (ZAŁOŻENIE); akcent BRAK DANYCH (szukano: SZ-AK) | `SC L1018` `Beata urywa.`; `SC L1027` `Dawałam radę na szkoleniu trzy lata temu.` | od szybkiego raportowania do urwania zdania (`SC L1016`), potem krótka, niepewna odpowiedź (PROPOZYCJA REZYSERSKA) | wymowa: szybka, zdania urywane (`SC L1018` `Beata urywa.`); rytm: przyspiesza, potem urwanie; mimika: niepewność, spojrzenie w bok |
| DR-06 | 32–43 (MAT-R4 `BT10 L10` `kobieta ok. 35–40 lat.`) | 2,6–2,9 | polski standardowy (ZAŁOŻENIE); akcent BRAK DANYCH (szukano: SZ-AK) | `SC L353` `Ton: profesjonalny. Zarządzany niepokój.` | brak (jedna wypowiedź w W-10; w W-1 bez kwestii, `SC L1144`) | wymowa: wzorowa dykcja prezenterska; rytm: równy, zdania pełne (`SC L353` `Ton: profesjonalny. Zarządzany niepokój.`); mimika: opanowana twarz, napięcie w oczach |
| DR-07 | 47–53 (MAT-R4 `BT5 L12` `kobieta, ok. 50 lat`) | 2,4–2,8, bez przyspieszeń | polski standardowy (ZAŁOŻENIE); akcent BRAK DANYCH (szukano: SZ-AK) | `SC L841` `zmęczona, bez owijania w bawełnę`; `SC L850` `Cisza w studiu po tym zdaniu.` | brak zmiany; cisza po ostatnim zdaniu zamiast zmiany tonu (PROPOZYCJA REZYSERSKA) | wymowa: bezpośrednia, bez łagodzenia; rytm: wolno, cisza po ostatnim zdaniu (`SC L850` `Cisza w studiu po tym zdaniu.`); mimika: zmęczone oczy, bez uśmiechu |
| DR-08 | 52–58 (MAT-R4 `BT1 L13` `mężczyzna, ok. 55 lat`) | 1,8–2,4, ochrypły, powolny | polski standardowy (ZAŁOŻENIE); akcent BRAK DANYCH (szukano: SZ-AK) | `SC L1145` `blady, tygodniowy brak snu` | od formalnego tonu do urwania kwestii na `SC L1149` `do...` (PD-02) | wymowa: chrapliwa, formalna; rytm: spowolniony, urwanie na `SC L1149` `Wzywam wszystkich obywateli do...`; mimika: blada twarz (`SC L1145` `blady, tygodniowy brak snu`) |
| DR-09 | 47–53 (MAT-R4 `BZD L16` `kobieta, ok. 50 lat`) | 2,2–2,6, po angielsku | angielski (`SC L1194`); akcent BRAK DANYCH (szukano: SZ-AK) | `SC L1192` `teraz skończyła czytać. Podnosi głowę.` | od zacięcia przy czytaniu z kartki (`SC L1166–L1167` `Nie może skończyć.`) do opanowanego komunikatu (PROPOZYCJA REZYSERSKA); płeć: Q8 | wymowa: angielski, dykcja urzędowa; rytm: równy, bez pauz; mimika: spojrzenie podniesione znad kartki (`SC L1192` `teraz skończyła czytać. Podnosi głowę.`) |
| DR-10 | nie dotyczy (komunikat nagrany); wiek BRAK DANYCH (szukano: SZ-WI) | 2,0–2,4, równo | polski wg zapisu SC (`SC L989`); akcent BRAK DANYCH (szukano: SZ-AK) | brak (neutralny, uprzejmy komunikat; PROPOZYCJA REZYSERSKA) | brak (jedna fraza) | wymowa: syntetycznie równa, bez akcentów zdaniowych; rytm: jedna fraza; mimika: brak |

---

## 6. Liczba głosów potrzebnych łącznie

**Jednostka.** Profil głosu = jedna referencja audio 2–30 s przypisana roli lub okresowi (GG-04, GG-06); na zadanie przypada do 10 referencji, łącznie do 30 s. Liczby poniżej są wyliczone z rejestru ról (sekcja 3) i zależą od decyzji ABC Q4 (okresy) i Q9 (role drobne).

### 6.1 Role główne (RO-01..RO-09): profile

| Wariant (Q4) | Opis | Liczba profili |
|---|---|---|
| A | osobny profil na każdy okres: Karolina, Michał, Marta, Tomek, Paweł, Joanna po jednym; Vera pięć; Dąbrowski trzy; Aga trzy | 17 |
| B | jeden profil na osobę; wiek, akcent i stan głosu opisują deskryptory w prompcie i dubbing | 9 |
| C | jeden profil na osobę, ale osobny profil dla Agi dziecięcej (barwa dziecięca; PROPOZYCJA REZYSERSKA) | 10 |

### 6.2 Role drobne (RO-10..RO-19): profile

| Wariant (Q9) | Opis | Liczba profili |
|---|---|---|
| A | osobny głos dla każdej drobnej roli | 10 |
| B | role dzielą głosy z puli, jeśli nie występują w tej samej scenie ani w tej samej lokacji (pule w 6.3) | 6 |
| C | osobny profil tylko dla ról z imieniem w SC (Marcin, Beata); pozostałe mają głos z opisu w prompcie, bez profilu | 2 |

### 6.3 Pule głosów drobnych (wariant B; PROPOZYCJA REZYSERSKA)

Reguła: żadna pula nie zawiera dwóch ról z jednej sceny ani z jednej lokacji (PSE: Marcin, Dyżurna, Beata; studio: Prezenterka, Epidemiolog, Premier), a role w puli mają zbliżone zakresy wieku głosu z 5.3 (różnica środków zakresów z 5.3 do 15 lat; ZAŁOŻENIE, PROPOZYCJA REZYSERSKA). Najszerszy przypadek to M-a: środek zakresu Marcina (30–50) to 40, środek zakresu Premiera (52–58) to 55, różnica 15 lat. Zakres Marcina jest szeroki, bo żaden plik nie podaje jego wieku (wniosek z nazwy roli, 5.3). Przeniesienie Premiera do puli M-b (Lekarz z Berlina, środek 45; różnica 10 lat) jest wariantem puli do przesłuchania w kroku 1 z sekcji 9 i nie jest tu rozstrzygnięte (Q9). Dla ról bez wieku w żadnym pliku (Studentka, Marcin) zakres jest wnioskiem z nazwy roli (5.3), więc przydział do puli F-a i M-a potwierdza przesłuchanie (krok 1 w sekcji 9). Pule zakładają wariant A pytania Q8 (Rzecznik WHO jako kobieta). Lekarz z Berlina ma osobną pulę niezależnie od odpowiedzi na Q11.

| Pula | Role (segment) |
|---|---|
| F-a | Studentka (P1), Dyżurna (S6) |
| F-b | Prezenterka (W-10), Beata (S11) |
| F-c | Epidemiolog (W-5), Rzecznik WHO (S14) |
| M-a | Marcin (S5), Premier (W-1) |
| M-b | Lekarz z Berlina (S7) |
| X | Automat (S10) |

### 6.4 Razem: liczba profili głosu

| Role główne \ role drobne | A: 10 | B: 6 | C: 2 |
|---|---|---|---|
| A: 17 | **27** | 23 | 19 |
| B: 9 | 19 | 15 | 11 |
| C: 10 | 20 | 16 | 12 |

Do czasu odpowiedzi na Q4 i Q9 plik planuje **wariant pełny: 27 profili** (A/A), bo żaden mniejszy nie jest zatwierdzony (ZAŁOŻENIE). Tożsamości głosowe (osoby mówiące, bez podziału na okresy): 9 głównych plus 10, 6 albo 2 drobne wg wariantu Q9. Głosy poza kadrem (sekcja 7) nie dodają profili: korzystają z tych samych głosów albo z głosów dubbingu. Tło głosów bez zrozumiałych słów (tłum, sala) nie wymaga profilu.

**Limit na zadanie.** W żadnym segmencie SC nie mówi więcej niż trzech różnych mówców (sekcja 3). Limit liczby mówców w klipie: BRAK DANYCH (GG-07); udokumentowany limit referencji audio: do 10 klipów po 2–30 s, łącznie do 30 s (GG-04). Scena 1 w klipie K05 z `P002` używa trzech głosów (Karolina, Michał, Marta); układ klipów pod Seedance 2.5 ustalą pliki scen (RG-14).

---

## 7. Kadry bez postaci i przejścia

*(sekcja wymagana przez ECHO-041 i scenariusz S-D7; dziedzina tego pliku = **głos poza kadrem: off, telefon, radio, tło**. Zasada nadrzędna: `DECYZJE L47` `kadry bez postaci, ktore moga nadac filmowi prawdziwy, realny wyglad`. Katalog kadrów i przejść dla całego E01 prowadzi `A09_katalog_ujec_uzupelniajacych_i_przejsc.md`, warstwę Sceny 1 z osią w ms `B07_kadry_uzupelniajace_i_przejscia_s1.md`; tutaj tylko wpisy, w których wchodzi głos.)*

### 7.1 Kiedy głos jest słyszalny na kadrze bez postaci i jak go opisać

| Zasada | Opis | Źródło / status |
|---|---|---|
| Kiedy to się zdarza | (a) głos z urządzenia: telefon, radio, głośnik, telewizor, automat; (b) głos z tej samej przestrzeni, ale zza kadru: wołanie z końca sali, zabawa dziecka w sąsiednim pokoju; (c) tło głosów bez zrozumiałych słów: tłum, sala; (d) głos nad kadrem bez twarzy: insert dłoni, szyba, ekran telefonu; (e) brak głosu jako zdarzenie: puste stanowiska, scena bez mowy | wpisy GO-01..GO-18 w 7.2; (a)–(c) wprost z SC, (d) i część kadrów: PROPOZYCJA REZYSERSKA |
| Jak opisać w prompcie | w polu `Dialogue:` mówca oznaczony jako poza kadrem wraz ze źródłem dźwięku, bez opisu wyglądu mówcy, z nazwą języka przed kwestią (GG-02); wzór z `P002`: `the MOTHER, off-screen, a faint tinny voice through the phone speaker says: ...` (`P002 L651` `a faint tinny voice through the phone speaker`) i w opisie obrazu `never visible` (`P002 L649` `never visible`) | wzór z zatwierdzonego pliku Sceny 1; **czy Seedance 2.5 zrealizuje opis „poza kadrem” zgodnie z promptem: BRAK DANYCH** (wzór z pliku Sceny 1 pod Klinga, nietestowany pod Seedance; test zerowy, sekcja 9); długość i liczba fraz dialogu w prompcie: BRAK DANYCH (GG-15) |
| Klip bez mówców | wiersz `Dialogue: none - nobody speaks in this clip, mouths closed.` (`P002 L378`); tło głosów jako `distant voices`, śmiech i szmer z zastrzeżeniem `no intelligible words` (`P002 L380`); w `Avoid` zakaz `extra speaking voices` (`P002 L382`) | wzór z `P002`; czy model nie dopowie słów w tle: BRAK DANYCH |
| Referencje i klatki | kadr bez postaci nie potrzebuje referencji obrazowych postaci (`A01` GM-05); referencja audio tylko wtedy, gdy klip ma sam wygenerować ten głos (GG-04); klip z klatką startową nie przyjmuje referencji audio (GG-05), więc jego głos opisuje prompt albo dokłada go montaż | GG-04, GG-05; PROPOZYCJA REZYSERSKA |
| Ścieżka dialogu w montażu | osobny eksport ścieżki audio: NIE (GG-12: `R002 L52` `osobnego pola audio brak`); usunięcie głosu z gotowego wideo to osobne zadanie edycji, jakość BRAK DANYCH (GG-12). Plan ostrożnościowy bez przesądzania: głos PL ma zastąpić lub przykryć dźwięk klipu albo klip powstaje bez audio (`generate_audio: false`, GG-11); stąd preferencja dla kadrów, w których ust nie widać (insert, plecy, szyba, ekran, poza kadrem) | GG-11, GG-12; PROPOZYCJA REZYSERSKA |
| Filtry urządzeń | telefon: wąskie pasmo; radio: szum i trzaski; łącze wideokonferencji: lekki pogłos (MAT-R4 `U04 L29` `tylko głosy, może lekki reverb łącza`); telewizor: kompresja; poziomy w ms i dB: `B04_arkusz_sygnalow_dzwiekowych_s1.md` i `A07_biblia_dzwieku.md` | PROPOZYCJA REZYSERSKA; poziomy to plan miksu, nie parametr modelu |
| Wejście i wyjście głosu | głos może wejść przed obrazem (J-cut) albo zostać po cięciu (L-cut) wyłącznie w montażu; opis w 7.3 | `A01` 7.5 (most dźwiękowy = [MONTAŻ]) |

### 7.2 Wpisy: głos poza kadrem, tło głosów, brak głosu (GO-01..GO-18)

Miejsce użycia: dla Sceny 1 ujęcie z `P002`; dla pozostałych sekwencji ujęcie wyznaczy osobny podział na ujęcia (`DECYZJE L50`, ECHO-044). Kadr oznaczony PROPOZYCJA REZYSERSKA nie jest w SC i nie zmienia kanonu (G2, G3); opisy do promptów są PROPOZYCJĄ.

| ID | Gdzie (scena, linie SC) | Głos i jego źródło; kadr bez postaci (status) | Opis do promptu (EN, PROPOZYCJA) | Rola narracyjna | Wykonanie w Seedance 2.5 i w montażu |
|---|---|---|---|---|---|
| GO-01 | S1, ujęcie U5 / klip K05 (`P002`), kw. L08 i L10: `SC L102`, `SC L108` | głos Marty z telefonu Karoliny; Marty nigdy w kadrze (`SC L101` `MARTA (przez telefon, słychać, że jest w pośpiechu)`); kadr z Karoliną, głos bez postaci źródłowej (SC + `P002`) | `the MOTHER, off-screen, a faint tinny voice through the phone speaker says: "Karolina, did you take the basement keys, because..."` (`P002` K05) | relacja: matka obecna tylko głosem, zanim zobaczymy ją w Scenie 2 | referencja audio `VOICE_MARTA` w zadaniu z K05 (z Karoliną i Michałem trzy głosy; kolejność referencji zgodna z kolejnością mówców, GG-07), bez referencji obrazowej Marty; PL w oknach kw. L08 i L10 z `P002` 4.2; ust Marty nie widać, więc dopasowanie ruchu ust nie dotyczy |
| GO-02 | S5: `SC L376`, `SC L377–L378`; ujęcie wg podziału S5 | Marcin przez radio, „w terenie” (`SC L374` `przez słuchawki z Marcinem w terenie.`); Marta w kadrze; **kadr bez postaci: PROPOZYCJA REZYSERSKA** — przebitka terenowa, podstacja, bez ludzi | `Wide static shot of a power-line substation yard in grey afternoon light, no people visible; steady equipment hum; a man's voice over a crackling two-way radio, off-screen, says: "The insulation looks like R-17, as we thought. I can repair it, but I need permission for a temporary disconnect."` | miejsce poza centrum i oddech przed rozmową z Karoliną | tekst do wideo albo klatka startowa z planszą terenu (tryb klatek, wtedy bez referencji audio, GG-05), kamera statyczna, bez referencji obrazowych postaci; głos jako opis „radio” w prompcie albo w montażu z filtrem radiowym |
| GO-03 | S5: `SC L388`, `SC L389–L405`; `SC L398` `Krótka cisza po stronie Marty.` | Karolina z telefonu, Marta słucha; **kadr bez postaci: PROPOZYCJA REZYSERSKA** — insert telefonu na biurku (`SC L383` `Telefon na biurku. Wyświetlacz: "Karolina"`), tekst ekranu w montażu | `Close-up of a work phone on a control-room desk, screen glowing, no hands and no faces in frame, soft room hum; a young woman's voice from the speaker, off-screen, quiet, with faint cafe noise behind her, says: "Yes. And there is one painting, the big one with the waterfall, and Michal said it reminds him of dad."` | relacja i pamięć: słyszymy Karolinę, nie widzimy; cisza po kwestii o tacie | referencja audio `VOICE_KAROLINA` w zadaniu bez klatki startowej (GG-05) albo głos w montażu z filtrem telefonu; kamera statyczna; ciszę po kwestii o tacie trzyma ten sam kadr (PROPOZYCJA) |
| GO-04 | S6: `SC L540`, `SC L543` | Dyżurna woła z drugiego końca sali; **kadr bez postaci: PROPOZYCJA REZYSERSKA** — szeroki kadr sali z pustą alejką, ludzie jako odległe sylwetki | `Wide static shot of a large control room with rows of monitors and an empty aisle, people only as tiny distant figures; a woman's raised voice carries across the room, off-screen: "Marta -- you have an urgent call on the internal line. Number three."` | czas: przerwa w rutynie | tekst do wideo bez referencji obrazowych; powolny dolly w stronę stanowiska z telefonem (PROPOZYCJA ruchu kamery); pogłos sali w prompcie lub w montażu; w `Avoid` dodatkowe głosy |
| GO-05 | S6: `SC L550` `Słucha.` | głos rozmówcy telefonu wewnętrznego: SC go nie podaje (szukano: `SC L545–L559`): BRAK DANYCH; **kadr bez postaci: PROPOZYCJA REZYSERSKA** — konsola telefonu, szum łącza; decyzja Q10 | `Close-up of a wall-mounted internal telephone console with the handset lifted, no face in frame; faint line hiss; no intelligible speech.` | napięcie: to, czego nie słychać | statyczny kadr, klatka startowa = ten sam kadr (GG-05); zakaz mowy w `Avoid`; w montażu tylko szum łącza |
| GO-06 | S7: `SC L769`, `SC L771–L791`, `SC L784` `Cisza na połączeniu.` | Lekarz z Berlina z głośnika wideokonferencji; **kadr bez Agi: PROPOZYCJA REZYSERSKA** — ekran z siatką anonimowych twarzy (twarze na ekranie nie są postaciami obsady) | `Static shot of a hospital meeting-room screen showing a video-call grid of small anonymous faces, nobody sitting in front of it; a man's voice through the speaker, slightly echoing, off-screen: "Mortality is already tens of percent among hospitalised patients. Symptomatic treatment alone gives no results."` | informacja i skala: Europa w jednym oknie | bez referencji obrazowych; czy filtry przyjmą wiele realistycznych twarzy: BRAK DANYCH (GG-13); powolny najazd na ekran (PROPOZYCJA); efekt łącza i dłuższa pauza głosu na `Cisza na połączeniu.` w montażu |
| GO-07 | S7: `SC L795–L798` | Paweł za szybą rozmawia z rezydentką (`SC L796`), jego głosu nie słychać: SC milczy (BRAK DANYCH); kadr bez twarzy: dłoń Agi na szybie (`SC L798` `Aga kładzie dłoń na szybie.`) | `Close-up of a hand resting flat on a hospital window pane, no face in frame; behind the glass a blurred corridor and muffled voices with no intelligible words.` | granica między nimi (szyba); oddech przed S8 | dłoń opisana w prompcie (spójność z referencją obrazową Agi: BRAK DANYCH, test); stłumiony pomruk korytarza; bez dubbingu Pawła |
| GO-08 | S9: `SC L932`, `SC L972` `Telewizor gada. Marta słucha.` | głos prezentera z telewizora; treść w SC: BRAK DANYCH (szukano: `SC L926–L974`); **kadr bez postaci: PROPOZYCJA REZYSERSKA** — detal telewizora w półmroku; decyzja Q10 | `Close-up of a living-room television in evening dusk showing a blurred news studio, no people in frame; a newsreader's voice from the set, indistinct, no intelligible words.` | czas i tło świata, które gada, gdy bohaterki milczą | pasek i teksty w montażu (ZS-07 w `A01`); czy model nie dopowie słów: BRAK DANYCH; szmer wzmocniony przy `SC L972`, ściszony pod kwestiami |
| GO-09 | S10: `SC L988–L989`, `SC L991` `Rozłącza. Siedzi.` | automat telefoniczny (`SC L989`); **kadr bez postaci: PROPOZYCJA REZYSERSKA** — telefon na kolanie ekranem do góry (`SC L982` `Telefon na kolanie, ekran ku górze.`) | `Close-up of a phone lying face-up on a knee in daylight, no face in frame, a dial tone; then a recorded automated voice from the phone, calm and flat, off-screen: "The number is temporarily unavailable."` | pustka: milczenie Michała jako głos systemu | język kanonu PL poza planem bazowym (GG-01): głos systemowy PL w montażu (źródło: Q2); cisza po komunikacie do `SC L991` |
| GO-10 | W-5: `SC L855–L857` | poczta głosowa (`SC L856` `Sygnał. Sygnał. Poczta głosowa.`), treść głosu: BRAK DANYCH; kadr: insert ekranu (MAT-R4 `U05 L56` `INSERT na "sygnał... sygnał... poczta."`) | `Close-up of a phone screen showing an outgoing call, no hands and no faces in frame; two long ringing tones, then a short beep and silence; no speech.` | czas: czekanie; symbol: nieodebrane | tekst ekranu w montażu; sygnały: `A07_biblia_dzwieku.md`; mowa poczty: Q10; cisza do `SC L857` |
| GO-11 | P2: `SC L498–L499` | zabawa dziecka z innego pokoju, bez słów, nad pustym krzesełkiem (`SC L498` `Przy ścianie -- krzesełko dziecięce. Puste -- dziecko gdzieś`); dźwięk z SC, kadr: PROPOZYCJA REZYSERSKA | `Static close shot of an empty child's high chair against a kitchen wall in warm evening lamplight, no people in frame; from another room a small child's playing sounds and happy babble, no intelligible words.` | dom i codzienność | bez referencji obrazowych; głos dziecka bez słów — filtry dla głosów dzieci: BRAK DANYCH (GG-13), Q7; ostatnia klatka = krzesełko, cięcie na wbiegającą Agę (`SC L511`) |
| GO-12 | P4: `SC L898–L901` | Vera mówi do siebie jedno słowo po polsku, bez napisu (`SC L901` `Moje.`; ECHO-319, było: po norwesku); w SC Vera jest w kadrze; **kadr bez postaci: PROPOZYCJA REZYSERSKA** — szyba okna w deszczu (`SC L898` `Oslo w deszczu. Jej miasto. Jej okno.`) | `Static close shot of a rain-streaked window pane looking out on Oslo at night in rain, no people in frame; a single whispered word in Polish, a woman's voice, barely voiced, off-screen.` | symbol: własność | polski poza listą języków Seedance 2.5 (GG-01; ECHO-319, było: norweski): słowo w montażu (źródło: Q2; plik E01-P4-001, odsłuch przez właściciela) bez napisu; `first_frame` = szyba; kamera statyczna |
| GO-13 | S12: `SC L1096–L1102`; MAT-R4 `U05 L90` | `Zostań.` i `Jestem tu. Nigdzie nie idę.` słyszalne nad insertem dłoni: `U05 L90` `INSERT na splecione dłonie — 4 sekundy. Kamera nie patrzy na twarze. Tylko dłonie.`; kwestie z SC, insert z MAT-R4 | `Extreme close-up of two clasped hands on a hospital bed sheet, one hand tightening, no faces in frame, an ECG monitor beeping steadily behind; a man's weak voice, off-screen: "Stay." A woman's voice, off-screen: "I'm here. I'm not going anywhere."` | symbol: jedyna czułość odcinka; oddech | dwa głosy (`VOICE_PAWEL`, `VOICE_AGA_DZIS`), twarzy brak; ust nie widać, więc dubbing PL bez lip-sync; spójność dłoni z postaciami: BRAK DANYCH, test; monitor jako most (`A01` PR-19) |
| GO-14 | S14: `SC L1198` | po kwestii Rzecznika WHO: `Sala bez pytań. Cisza zamiast pytań.`; **kadr bez postaci: PROPOZYCJA REZYSERSKA** — rząd mikrofonów na stole konferencyjnym | `Static close shot of a row of microphones on a press-conference table, no people in frame; only faint room tone; nobody speaks and nobody asks.` | oddech i czas: cisza zamiast pytań | bez referencji obrazowych; zakaz mowy w prompcie; ostatnia klatka → cięcie do Marty (`SC L1200`); długość ciszy po pomiarze |
| GO-15 | S11: `SC L1009`; MAT-R4 `U04 L74` | brak głosu: dwa puste stanowiska; hum głośniejszy, `bo nie ma ludzkiego głosu który by go tłumił` (`U04 L74`) | `Static medium shot of two empty workstations in a control room, chairs pushed back, monitors glowing, no people; electronic hum of servers and air conditioning, no voices.` | miejsce i nieobecność, zanim padnie pierwsza kwestia Marty | bez referencji obrazowych; hum wzmocniony wg `A07_biblia_dzwieku.md`; kwestie zaczynają się po tym ujęciu |
| GO-16 | S15: `SC L1230`, `SC L1258` | brak głosu w całej scenie: `Tylko morze, wiatr i metal.`; `Cisza trzyma się dłużej, niż jest wygodnie.` | w `Avoid`: `no speech of any kind, no radio voices, no ship announcements, no human voices; only sea, wind, creaking metal and gulls` | symbol: maszyna płynie dalej, nikt nie mówi | filtry treści (ciała na pokładzie): BRAK DANYCH (`A01` GM-16); w montażu żadnego głosu; kontrola pliku, czy model nie dodał mowy |
| GO-17 | S1, klipy K01 i K08 (`P002`) | tło głosów tłumu bez zrozumiałych słów: `P002 L379` `far-away voices`; `P002 L380` `no intelligible words`; K08 (pusty murek): `P002 L881` `distant voices`; kadry bez postaci głównych | wzorzec z `P002`: `Warsaw street ambience: footsteps, distant voices, birds` | miejsce i czas | bez referencji obrazowych postaci; `Avoid`: `extra speaking voices`; czy model dopowie słowa: BRAK DANYCH; murmur nie podlega dubbingowi |
| GO-18 | S2: `SC L129`, `SC L131` | szum rozmów w sali PSE (`SC L129` `Sala pełna ludzi, ekranów, rozmów.`); kadr szeroki (MAT-R4 `U03 L20` `SZEROKIE UJĘCIE całej sali operacyjnej PSE. Pełna, żywa, głośna.`) | `Wide establishing shot of a large control room full of people at consoles, a big map screen on the wall; a continuous murmur of many overlapping conversations with no intelligible words, keyboards and electronic hum.` | miejsce; kontrast z GO-15 | tłum anonimowy bez referencji obrazowych; zakaz zrozumiałych słów; murmur ściszony pod kwestie w montażu |

### 7.3 Przejścia głosowe (PD-01..PD-06)

Pary i identyfikatory `PR-nn` wg `A01` 7.5; tutaj tylko to, co dotyczy głosu. Wykonanie wszędzie [MONTAŻ]: dwa osobne klipy, głos przesuwany w montażu, bo model nie gwarantuje momentu zdarzenia (`A01` ZS-15).

| ID | Typ | Para (A01) | Uzasadnienie (źródło) | Wykonanie | Dźwięk i głos |
|---|---|---|---|---|---|
| PD-01 | most dźwiękowy: głos przed obrazem (J-cut), PROPOZYCJA REZYSERSKA | S12 → S13 (`PR-19`) | `U06 L148` `Cięcie w chwilę po śmierci Pawła — nie pokazujemy śmierci. Przechodzimy do po.` | kwestia Joanny `SC L1116` `O której?` wchodzi przed pierwszą klatką S13 | ostatni sygnał monitora, cisza (MAT-R4 `U04 L66` `Nie przyspiesza przy śmierci — milknie.`), potem głos Joanny, potem obraz |
| PD-02 | urwanie głosu | W-1 → S14 (`PR-21`) | `SC L1149` `Wzywam wszystkich obywateli do...`; `U06 L161` `Ostatnie cięcie do Zero Day. Bez efektów. Twarde.` | głos Premiera urywa się w miejscu „do...”, twarde cięcie dźwięku i obrazu | cisza po słowach Premiera (MAT-R4 `U04 L38` `Premier mówi. Cisza w studiu po jego słowach.`), potem początek Zero Day |
| PD-03 | cisza po kwestii, potem wejście nowego miejsca | S5 → P2 (`PR-07`) | `U06 L62` `Marta myśli o bliskiej osobie → cięcie do Very która też kiedyś miała bliską osobę.` | DISSOLVE z napisem w montażu | ostatnia kwestia `SC L408` `Tak. Idź oglądać wystawę. Dobranoc kochanie.`, potem cisza (MAT-R4 `U04 L24` `cisza przez 3 sekundy`) |
| PD-04 | z ciszy w nakładające się głosy | S6 → W-7 (`PR-09`) | `U06 L77` `Eskalacja medialna odpowiada informacji którą właśnie dostała Marta.` | CUT; kilka kanałów naraz, głosy bez zrozumiałych słów, paski i teksty w montażu | po `SC L578` cisza (MAT-R4 `U04 L62` `Po tej kwestii — cisza przez 3 sekundy zanim kamera przejdzie do szafy.`), potem chaos (`U04 L27` `dźwięki się nakładają, chaos`) |
| PD-05 | głos przed obrazem (J-cut), PROPOZYCJA REZYSERSKA | P3 → S7 (`PR-11`) | `U06 L92` `Powrót do teraźniejszości. Twarde cięcie.` | po `SC L754` `Zadzwonię, kiedy dojadę.` cisza, potem głos Lekarza z Berlina (`SC L772`) przed pierwszym kadrem S7 | głosy wideokonferencji (MAT-R4 `U04 L29` `tylko głosy, może lekki reverb łącza`) |
| PD-06 | z głosu w brak głosu | S14 → S15 (`PR-22`) | `SC L1224` `Czarny ekran.`; `SC L1230` `Tylko morze, wiatr i metal.` | HARD CUT TO BLACK, potem S15 bez mowy; typ i czas czerni: decyzja produktowa (`A01` PR-22) | ostatni głos S14: szept Agi `SC L1219` `To niemożliwe.`; Vera w ciszy (`SC L1221` `Vera -- w hotelu. Telewizor wyłączony.`), czerń, morze i wiatr |

---

## 8. Strategie głosu w klipie i polski dubbing w montażu (opis, bez wyboru)

Plik **nie wybiera** strategii (decyzja Q1). Poniżej to, co wiadomo z badań i materiałów, oraz to, czego brak.

### 8.1 Cztery drogi

| Droga | Opis | Co wiadomo (źródło) | Czego brak |
|---|---|---|---|
| S-1: EN w klipie + polski dubbing w montażu | dialog EN generuje model (GG-01, GG-02), polski głos dokłada się w montażu | proces z materiałów Flow/Veo: MAT-R4 `AHO L214` `nagrać polski lektor osobno → nałożyć głos`; okna czasowe Sceny 1: `P002` 4.2; ruch ust EN nie zgadza się z PL (`P002 L948` `ruch ust angielski nie bedzie zgodny z polskim`) | czy z klipu da się usunąć dialog EN, zostawiając ambient: edycja audio jako osobne zadanie (GG-12), jakość BRAK DANYCH |
| S-2: polskie kwestie wprost w modelu | kwestie PL w cudzysłowie, ewentualnie z referencją audio z polską próbką | polski nie jest na liście 11 języków (GG-01); polski nie jest wykluczony oficjalnie (GG-09); referencja audio jako nośnik treści dialogu dla serii 2.0, dla 2.5: BRAK DANYCH (GG-10) | status polskiego, akcent, wpływ polskiej próbki (GG-09) |
| S-3: bez ruchu ust | ujęcia bez widocznych ust (plecy, profil, insert, poza kadrem) i głos w montażu | wpisy GO w 7.2; MAT-R4 `AHO L216` `Lip-sync z Veo bywa zawodny — często lepiej generować wizualnie i nakładać głos w post.` (dotyczy Veo, nie Seedance); deklaracja lip-sync Seedance 2.5 dotyczy mowy w klipie (GG-08) | zmierzony odsetek ujęć, w których ust nie widać, i koszt takiego kadrowania |
| S-4: polski głos z dopasowaniem ruchu ust poza modelem | polskie nagranie lub synteza nałożone na wideo z dopasowaniem ruchu ust narzędziem spoza Seedance | zatwierdzone badania Seedance nie opisują narzędzia syntezy mowy ani osobnego lip-sync (GG-16); `DECYZJE L54` zastrzega, że zakres mowy i dźwięku nie jest decyzją (RG-16) | narzędzie, jakość dla polskiego, koszt: BRAK DANYCH; osobny temat badawczy (CD-09) |

### 8.2 Zasady zgrywania dubbingu (PROPOZYCJA REZYSERSKA)

1. **Tekst PL bez zmian** (G2): dubbing czyta kanon dosłownie. Gdy kwestia PL nie mieści się w oknie, zmienia się tempo lub okno, nie tekst.
2. **Okno** = zmierzony czas kwestii EN w zaakceptowanym klipie (procedura `P002` sek. 6, kroki 3–4); dla Sceny 1 plan z tabeli `P002` 4.2.
3. **Tempo PL** w przedziale 2,5–3,0 słowa/s (`ARS L5`); przy 2,5 słowa/s cztery kwestie Sceny 1 przekraczają okno (`P002 L948` `cztery kwestie przekraczaja okno`).
4. **Kwestie bez widocznych ust** (GO-01, GO-09, GO-13) są pierwszymi kandydatami do dubbingu PL, bo nie wymagają dopasowania do ruchu ust.
5. **Kwestie norweskie**: ECHO-319 — norweski tylko szept w sc. 1 (bez napisów); sc. 10 i 13 po polsku, bez napisów (było: norweskie z napisami PL albo dubbingowane, Q3).
6. **Akcent Very** w dubbingu PL gra aktorka (P1: siła wg RG-13 i Q6, P2 prawie bez akcentu, P3 wg Q6); bez tego łuk akcentu znika (`AN3 L541`).
7. **Kwestie obcojęzyczne w świecie** (Rzecznik WHO po angielsku) idą z napisami PL z kanonu, bez dubbingu.
8. **Dźwięk EN w klipie** musi zostać zastąpiony lub przykryty; kontrola pliku po generacji (GG-12).
9. **Rezyseria głosu** (dla reżysera dubbingu): każda kwestia dostaje z arkusza roli stan emocjonalny, tempo względem bazy 2,8 słowa/s, miejsce pauz i wskazówki z pola „wymowa, rytm i mimika towarzysząca” (sekcje 4 i 5).

---

## 9. Plan przesłuchania i testu głosów (nie wykonany)

Nic z poniższego nie zostało wykonane w tym temacie (zakaz nagrywania, sieci i wywołań usług). Plan jest wejściem do testu zerowego i do pliku wersji i testów.

| Krok | Co sprawdzić | Dotyczy | Wynik do zapisania |
|---|---|---|---|
| 1 | przesłuchanie kandydatów głosu na próbnych liniach z sekcji 4 i 5 (PL kanon); ocena wieku, barwy, tempa i akcentu względem arkusza | GL-01..GL-09, DR-01..DR-10 | ocena na role, wybór kandydata (decyzja właściciela) |
| 2 | rozpoznawalność tej samej osoby między okresami | GL-05, GL-06, GL-07 | tak/nie na parę okresów |
| 3 | czystość próbki: 2–30 s (GG-04), jeden głos, bez szumu i muzyki | GG-04, GG-06 | plik próbki zatwierdzony |
| 4 | czy referencja audio trzyma ten sam głos w trzech klipach Michała (K04, K05, K06 wg `P002`) | GG-06, GL-02 | zgodność głosu klip do klipu |
| 5 | czy trzy głosy w jednym zadaniu (K05: Karolina, Michał, Marta) działają i nie zamieniają się rolami | GG-07, GL-01, GL-02, GL-03 | tak/nie, uwagi |
| 6 | te same kwestie po angielsku i po polsku w cudzysłowie, z nazwą języka przed kwestią; transkrypcja ze znacznikami słów (jak w `P002` sek. 6 krok 3) | GG-02, GG-09, Q1, Q11 (DR-04) | poprawność słów, akcent |
| 7 | czy referencja audio z polskiej próbki daje polską mowę | GG-09, GG-10 | tak/nie |
| 8 | prompt wzorcowy „głos poza kadrem” z 7.1: czy mówca nie pojawia się w kadrze i brzmi jak z urządzenia | GO-01..GO-05 | tak/nie, uwagi |
| 9 | tło głosów: czy model dopowiada słowa lub muzykę | GG-11, GO-17, GO-18 | tak/nie |
| 10 | czy dialog EN da się oddzielić od ambientu albo zastąpić | GG-12 | sposób, jakość |
| 11 | norweski akcent w EN (Vera P1) i norweska mowa wprost | GG-01, GL-05, Q3 | ocena |
| 12 | czy pole „wymowa, rytm i mimika towarzysząca” (4, 5) zmienia wynik: tempo, akcent, pauzy i stan głosu zgodne z opisem | GG-03, GG-14, GL-01..GL-09 | tak/nie, uwagi |
| 13 | czy ta sama referencja audio i ten sam `seed` dają ten sam głos w kolejnych generacjach | GG-06 | zgodność generacji |

**Istniejące nagrania.** W repozytorium nie ma żadnych plików dźwiękowych ani wideo (wyszukiwanie po rozszerzeniach `.wav`, `.mp3`, `.m4a`, `.aac`, `.flac`, `.ogg`, `.mp4`, `.mov`: brak wyników, 2026-11-28). Właściciel wykonał poza repozytorium własne audio tekstu E01 (`DECYZJE L21` `wlasciciel wykonal audio samodzielnie przez ElevenLabs`); czy ma ono służyć jako odniesienie barwy dla któregoś głosu: BRAK DANYCH (decyzja Q2).

---

## 10. Pytania ABC do właściciela

Zasada: wpis w `autobot/DECYZJE.md` powstaje tylko po jednoznacznej odpowiedzi. Warianty są opisane neutralnie, bez rekomendacji i bez rankingu narzędzi (ECHO-027). Pytanie Q1 dotyczy tematu D3 w `PLAN` i pokrywa się z pytaniem Q7 w `A07` (PK-04), a pytanie Q3 tematów D11 w `PLAN` i Q8 w `A01` (reguła językowa Very i Agi); jedna odpowiedź właściciela wystarczy dla pytań o ten sam temat.

**ZERO-PAKIET-004-Q1 — Strategia głosu w klipie (RG-07; 8.1).**
A) EN w klipie + polski dubbing w montażu (droga S-1). *Skutek:* wymaga obsady dubbingu i rozwiązania ścieżki dialogu (GG-12); ust PL nie ma.
B) Polskie kwestie wprost w modelu po teście (droga S-2). *Skutek:* status polskiego BRAK DANYCH (GG-09); decyduje wynik kroków 6–7 z sekcji 9.
C) Kadrowanie bez widocznych ust tam, gdzie to możliwe, głos w montażu (droga S-3); gdzie usta są w kadrze, wariant A. *Skutek:* zmienia kadrowanie wielu scen; więcej wpisów typu GO.
*Uwaga:* droga S-4 (polski głos z dopasowaniem ruchu ust poza modelem) zależy od narzędzia, którego zatwierdzone badania Seedance nie opisują (GG-16), i od zakresu mowy i dźwięku, który właściciel zastrzegł jako nieustalony (`DECYZJE L54` `NIE jest decyzja`; RG-16); poza wariantami A–C do czasu odpowiedzi.

**ZERO-PAKIET-004-Q2 — Pochodzenie próbek głosów (GG-04, GG-13, GG-16; 9).**
A) Nagrania aktorów lub lektorów. *Skutek:* zgody i licencje w `C04_prawa_i_licencje.md`; czas i koszt nagrań.
B) Głos syntetyczny z usługi wskazanej przez właściciela. *Skutek:* licencja głosu i warunki usługi poza tym plikiem (plik nie wybiera usługi, ECHO-027).
C) Mieszane: role główne nagrane, drobne syntetyczne (lub odwrotnie, wg wskazania właściciela). *Skutek:* dwie ścieżki zgód i licencji; ryzyko niespójności barwy między grupami.

**ZERO-PAKIET-004-Q3 — Język kwestii norweskich Very i Agi (RG-01..RG-03, RG-05, RG-06).** [ECHO-319: rozstrzygnięte — po polsku, bez napisów; norweski tylko szept w sc. 1; opcje poniżej to stan przed decyzją]
A) Kanon SC: norweski z napisami PL; głos norweski nagrany lub syntetyczny w montażu (norweski jest poza listą języków Seedance 2.5, GG-01). *Skutek:* trzeba mieć norweskie brzmienia kwestii (SC podaje tylko napis PL; CD-08).
B) Wariant MAT-R4: kwestie norweskie jako EN z norweskim akcentem w klipie + napisy PL (`BP3 L21`). *Skutek:* zmienia sposób odbioru kanonu; angielski jest na liście języków Seedance 2.5 (GG-01); wymaga decyzji, że to nie jest zmiana kanonu.
C) Kwestie norweskie jako mowa bez widocznych ust (droga S-3) + napisy PL. *Skutek:* ujęcia z odwróconą twarzą lub poza kadrem; norweski głos w montażu jak w A.
*Uwaga:* język Lekarza z Berlina to osobne pytanie Q11 (RG-11); odpowiedź na Q3 go nie rozstrzyga.

**ZERO-PAKIET-004-Q4 — Profile głosu na okresy Very, Agi i Dąbrowskiego (6.1).**
A) Osobny profil na każdy okres (17 profili ról głównych). *Skutek:* najwyższa rozpoznawalność wieku, więcej próbek, ryzyko rozjazdu tożsamości.
B) Jeden profil na osobę (9). *Skutek:* mniej próbek; wiek, akcent i stan głosu wyłącznie z deskryptorów i dubbingu.
C) Jak B, ale osobny profil dla Agi dziecięcej (10). *Skutek:* czy profil z próbki dorosłej może oddać barwę dziecka: BRAK DANYCH (szukano: `R002`, `R003`); dlatego osobny profil jest tu PROPOZYCJĄ REZYSERSKĄ; reszta jak B.

**ZERO-PAKIET-004-Q5 — Czy głosy Very i Agi mają brzmieć podobnie (RG-10; ECHO-020).**
A) Tak: głos Agi dobrany do rdzenia barwy Very (realizacja ECHO-020 w głosie). *Skutek:* spójne z decyzją właściciela, sprzeczne z zapisem `SC L41`, dopóki scenariusz nie zostanie poprawiony.
B) Nie: głosy niezależne (jak w SC). *Skutek:* spójne z tekstem SC, sprzeczne z ECHO-020; do przepisania po poprawce scenariusza.
C) Oba warianty do testu przesłuchania (krok 1 z sekcji 9). *Skutek:* więcej próbek do porównania.

**ZERO-PAKIET-004-Q6 — Akcent Very w polskich scenach P1, P2 i P3 (RG-04, RG-13).**
A) P2 prawie bez akcentu (`SC L432`), P3 „Mówi po polsku bez akcentu.” (MAT-R4 `BP3 L12`, dosłownie). *Skutek:* zgodne z P2 w SC; P3 bez zapisu w SC.
B) Stały wyraźny akcent we wszystkich scenach po polsku (`SC L52`). *Skutek:* sprzeczne z `SC L432` w P2; zgodne z notą językową.
C) Skala wskazana przez właściciela (np. wartości dla każdego okresu). *Skutek:* jedna tabela akcentu dla aktorki dubbingu.
*Uwaga:* akcent P1 jest rozbieżny już w SC (RG-13: `SC L190–L191` lekki, `SC L193` silny); warianty A–C go nie rozstrzygają, odpowiedź właściciela powinna objąć też P1.

**ZERO-PAKIET-004-Q7 — Głos Agi dziecięcej i odgłosy zabawy dziecka (P2; GO-11; GG-13).**
A) Dziecko-aktor. *Skutek:* zgody opiekunów i prawa (`C04_prawa_i_licencje.md`); filtry dla głosów dzieci: BRAK DANYCH.
B) Głos syntetyczny dziecięcy. *Skutek:* licencja głosu i filtry usługi poza tym plikiem.
C) Dorosła aktorka stylizująca głos dziecka. *Skutek:* brak dziecka na planie nagrań; efekt do oceny w przesłuchaniu.

**ZERO-PAKIET-004-Q8 — Płeć Rzecznika WHO (RG-09; `A01` RK-34).**
A) Kobieta (opis `SC L1191`). *Skutek:* etykieta `SC L1194` do poprawki w osobnym temacie; głos kobiecy.
B) Mężczyzna (etykieta `SC L1194`). *Skutek:* opis `SC L1191` do poprawki; głos męski.
C) Bez rozstrzygnięcia teraz; wybór głosu zależy od obsady, zapis SC poprawiany później. *Skutek:* pule w 6.3 zakładają wariant A.

**ZERO-PAKIET-004-Q9 — Które drobne role mają osobne głosy (6.2).**
A) Każda drobna rola ma osobny głos (10 profili). *Skutek:* najwięcej próbek i obsady; pełna rozróżnialność.
B) Role dzielą głosy z puli (6 profili; pule w 6.3). *Skutek:* mniej próbek; ryzyko, że widz skojarzy dwie role z jednym głosem (reguła puli ogranicza to do ról z różnych scen i lokacji).
C) Osobne profile tylko dla ról z imieniem w SC: Marcin, Beata (2 profile); reszta z opisu w prompcie i z dubbingu. *Skutek:* najmniej próbek; głosy bez profilu mogą różnić się między klipami (GG-06).

**ZERO-PAKIET-004-Q10 — Głosy bez tekstu w SC: poczta głosowa, rozmówca w S6, telewizor w S9, kobieta na podium WHO w S14 (GO-05, GO-08, GO-10, lista „role bez kwestii” w sekcji 3; `SC L856`, `SC L972`, `SC L1166–L1167`).**
A) Tylko sygnały, szum i cisza, bez mowy; kobieta na podium bez słyszalnych słów (obraz i zapis „nie może skończyć”). *Skutek:* nic nie dopisujemy do kanonu; zgodne z zapisem SC.
B) Niezrozumiały pomruk głosów, bez słów; kobieta na podium: urywany głos czytający bez zrozumiałych słów. *Skutek:* nic nie dopisujemy; trzeba kontrolować, czy model nie dopowie słów (BRAK DANYCH).
C) Właściciel dopisuje tekst (np. formułkę poczty głosowej lub zdanie czytane z kartki na podium). *Skutek:* nowy tekst kanonu (G2, G3); osobny temat poprawek scenariusza.

**ZERO-PAKIET-004-Q11 — Język kwestii Lekarza z Berlina w S7 (RG-11; DR-04; `SC L771–L772`; `BS7 L13`).**
A) Po polsku, jak w zapisie SC bez adnotacji o języku. *Skutek:* zgodne z tekstem SC; polski jest poza listą języków Seedance 2.5 (GG-01), więc głos powstaje poza modelem (Q1); sprzeczne z MAT-R4 `BS7 L13` `Mówi po angielsku.`
B) Po angielsku z napisami PL, jak w MAT-R4 (`BS7 L13`, `BS7 L108`). *Skutek:* kwestia EN w klipie z nazwą języka (GG-02), napisy PL w montażu, bez dubbingu (jak DR-09); w SC trzeba by dopisać adnotację „po angielsku -- napisy polskie” osobnym tematem poprawek (G2, G3).
C) Bez rozstrzygnięcia teraz; do przesłuchania i testu (sekcja 9, kroki 6–7) oba warianty. *Skutek:* DR-04 zostaje z dwiema ścieżkami; pule w 6.3 bez zmian.

---

## 11. Powiązania z innymi plikami pakietu

Tylko ścieżki i zakres odniesień; ten plik nie opisuje stanu innych plików.

| Plik | Co A04 dostarcza | Czego oczekuje | Do sprawdzenia po zatwierdzeniu |
|---|---|---|---|
| `docs/produkcja/pakiet/A01_biblia_serialu.md` | RG-01..RG-16, GG-01..GG-16 | zasady stałe i rejestr rozbieżności (ZS-05, ZS-06, ZS-08, RK-01, RK-18, RK-19, RK-34); `A01` ma wersję granic modelu i narzędzia sprzeczną z A04 (GM-06, GM-07, ZS-16: PK-01..PK-03) | spójność reguły językowej (A01 Q8 i Q3 tutaj); dostosowanie granic modelu i narzędzia w `A01` do Seedance 2.5 (11.1) |
| `docs/produkcja/pakiet/A03_biblia_postaci.md` | role, okresy i wiek głosu; nazwy `VOICE_*` | nazwy referencji obrazowych postaci i wiek epok | zgodność końcówek nazw referencji obrazowych i `VOICE_*` |
| `docs/produkcja/pakiet/A07_biblia_dzwieku.md` | filtry urządzeń, tło głosów, hum PSE (7.1, 7.2) | reguła audio, mapa muzyczna; pytanie `A07` Q7 pokrywa się z Q1 (PK-04) | jedna reguła „bez muzyki w klipie”; jedna odpowiedź na Q1 i `A07` Q7 |
| `docs/produkcja/pakiet/A08_przewodnik_promptow_kling.md` | wzór promptu „głos poza kadrem” (7.1), deskryptory głosu (GG-03) | szablon promptu, blok zasad stałych | zgodność wzoru z szablonem |
| `docs/produkcja/pakiet/A09_katalog_ujec_uzupelniajacych_i_przejsc.md`, `docs/produkcja/pakiet/B07_kadry_uzupelniajace_i_przejscia_s1.md` | GO-01..GO-18, PD-01..PD-06 | typologia kadrów bez postaci i przejść | numeracja i pary przejść |
| `docs/produkcja/pakiet/B01_karta_sceny1.md`, `docs/produkcja/pakiet/B03_arkusz_dialogow_s1.md`, `docs/produkcja/pakiet/B04_arkusz_sygnalow_dzwiekowych_s1.md` | próbne linie, głosy Sceny 1, okna dubbingu | kwestie PL i EN Sceny 1, poziomy dźwięku | zgodność brzmień EN i okien |
| `docs/produkcja/pakiet/C04_prawa_i_licencje.md` | Q2, Q7 (źródło i licencje głosów, głos dziecka) | zasady zgód i licencji | odpowiedzi na Q2, Q7 |
| `docs/produkcja/pakiet/D01_plan_montazu.md`, `docs/produkcja/pakiet/D02_plan_polskiego_glosu.md` | PD-01..PD-06, sekcja 8, liczba głosów (sekcja 6) | plan montażu i obsada dubbingu | zgodność z odpowiedziami Q1, Q4, Q9 |
| `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md`, `docs/produkcja/pakiet/E02_wersje_i_plan_testow.md` | pytania Q1..Q11 i rozbieżności RG-nn; plan testu (sekcja 9) | ID rejestru i miejsce testów | mapowanie pytań na ID rejestru |
| `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | arkusze głosów Karoliny, Michała i Marty zgodne z kwestiami L01–L12 (4.10) | kwestie PL i EN, okna czasowe (źródło historyczne, RG-14) | pytania P-2 i P-4 z `P002` rozstrzyga odpowiedź na Q1 |

### 11.1 Rozbieżności z plikami pakietu (bez rozstrzygania)

Plik `A01` (SHA-256 w 0.4) jest pisany pod Klinga 4.0, a ten plik pod Seedance 2.5 (ECHO-048). Obowiązuje decyzja właściciela (ECHO-048, rząd 2), ale `A01` nie został w tym temacie zmieniony; dostosowanie należy do tematu `A01` (w tym temacie obowiązuje zakaz edycji innych plików pakietu). Poniższe pozycje zgłasza się do uzgodnienia przy integracji pakietu.

| ID | Temat | `A01` lub `A07` (cytat) | `A04` i badania (cytat) | Skutek dla A04 |
|---|---|---|---|---|
| PK-01 | Narzędzie docelowe | `A01 L1` `narzędzie docelowe Kling 4.0`; `A01 L197` `Narzędzie: Kling 4.0; bez rankingu i bez wyboru za właściciela` (ZS-16) | `DECYZJE L54` `Pliki scen powstaja pod Seedance 2.5`; `DECYZJE L43` `Nie dla Seedance, tylko dla Kling mowilem.` (RG-14) | A04 stosuje nowszą ECHO-048; granice modelu w A04 pochodzą z GG-nn; zapisy `A01` GM-nn są cytowane tylko jako odniesienie (GM-05 w 7.1, GM-16 w GO-16) albo jako rozbieżność (GM-06, GM-07) |
| PK-02 | Liczba profili głosu na zadanie | `A01 L212` `głosy: do 3 profili głosu na zadanie (próbka 5–30 s)` (GM-06) | `R002 L28` `do 10 klipow, 2-30 s, lacznie do 30 s` (GG-04) | sekcja 6 liczy profile jako referencje audio Seedance 2.5 (do 10 na zadanie) |
| PK-03 | Języki mowy modelu | `A01 L213` `języki mowy: 9 (zh, en, ja, ko, es, pt, de, fr, hi)` (GM-07) | `R002 L23` `11: chinski, angielski, hiszpanski, indonezyjski, malajski, tajski, arabski, portugalski, wietnamski, japonski, koreanski` (GG-01) | A04 opiera się na liście 11 języków; w obu zapisach polskiego i norweskiego brak, więc wnioski dla kwestii PL i NO są takie same |
| PK-04 | Pytanie o strategię polskiego głosu | `A07 L697` `Polski glos a audio klipu` (pytanie `A07` Q7, `P002` P-2) | A04 Q1 (strategia głosu w klipie, RG-07) | jedno rozstrzygnięcie dla obu pytań; A04 Q1 nie dubluje decyzji, tylko wskazuje wspólny temat |

**Identyfikatory `A01` użyte w tym pliku** (do sprawdzenia przy integracji): ZS-05, ZS-06, ZS-07, ZS-08, ZS-10, ZS-15, ZS-16, GM-05, GM-06, GM-07, GM-16, RK-01, RK-07, RK-08, RK-11, RK-18, RK-19, RK-21, RK-26, RK-34, PR-07, PR-09, PR-11, PR-19, PR-21, PR-22. Wiek Dąbrowskiego w P2 i P3 jest tu WYLICZENIEM z napisów SC (4.6).

---

## 12. Co jeszcze dołożyć (PROPOZYCJE; nie są częścią kanonu ani zlecenia)

| # | Co dołożyć | Uzasadnienie | Decyzja właściciela |
|---|---|---|---|
| CD-01 | Tabela stanu głosu w kolejnych scenach dla Marty, Karoliny i Pawła (jak 4.7a dla Agi) | zmęczenie i ściszenie głosu to łuk całego odcinka; dziś opisane tylko dla Agi | nie |
| CD-02 | Próbki referencyjne głosów (nagrania 2–30 s) dla ról głównych | referencja audio wiąże barwę głosu z postacią (GG-03, GG-04); w repozytorium nie ma żadnych nagrań (9) | **TAK** — Q2 |
| CD-03 | Arkusz dialogów PL ↔ EN dla pozostałych sekwencji E01 z oknami czasowymi i tempem (luka `AN3` L-05) | Scena 1 ma tabelę w `P002`; reszta kwestii nie ma wersji EN ani okien | **TAK** — po Q1 |
| CD-04 | Plan obsady dubbingu: lista aktorów lub głosów wg wariantów Q4 i Q9 | liczba głosów zależy od odpowiedzi (6.4) | **TAK** — po Q4, Q9 |
| CD-05 | Macierz mówców na zadanie dla całego E01 (kto mówi w którym klipie, ile referencji audio, łącznie do 30 s) | limit z GG-04; limit liczby mówców w klipie: BRAK DANYCH (GG-07); podział na klipy powstaje dopiero po podziale na ujęcia | nie |
| CD-06 | Specyfikacja filtrów głosu urządzeń (telefon, radio, łącze, telewizor) z poziomami | spójne brzmienie GO-01..GO-10 w całym odcinku; wchodzi do `B04_arkusz_sygnalow_dzwiekowych_s1.md` i `A07` | nie |
| CD-07 | Wersje skrócone opisów głosu do jednej linii na okres, do opisu postaci w prompcie | skuteczność deskryptorów głosu: BRAK DANYCH (GG-03); skrót ułatwia test z sekcji 9 (krok 12) | nie |
| CD-08 [ECHO-319: nieaktualne poza S3] | Norweskie brzmienia kwestii Very i Agi (S3, P2, P3, P4) od osoby mówiącej po norwesku | SC podaje tylko napis PL; nowy tekst w obcym języku wymaga zgody (G2, G3) | **TAK** — Q3 |
| CD-09 | Temat badawczy: narzędzia do polskiego głosu z dopasowaniem ruchu ust poza modelem (droga S-4), bez wyboru narzędzia | zatwierdzone badania Seedance ich nie opisują (GG-16); zakres mowy i dźwięku nie jest decyzją (`DECYZJE L54`, RG-16) | **TAK** — zgoda na temat badawczy |
| CD-10 | Karta oceny przesłuchania (kolumny: rola, kandydat, ocena wieku, barwy, tempa, akcentu, rozpoznawalności) | ujednolica krok 1 z sekcji 9 | nie |
| CD-11 | Rozszerzenie pola „wymowa, rytm i mimika towarzysząca” do warstwy wykonania per kwestia (akcenty zdaniowe, pauzy w ms) w plikach scen | ECHO-047 wymaga znania sposobu wymowy każdej kwestii; arkusze dają stronę głosową roli, nie każdej kwestii | nie |
