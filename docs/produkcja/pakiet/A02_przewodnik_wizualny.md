# A02 — Przewodnik wizualny E01 ADAM (narzedzie docelowe: Kling 4.0)

| Pole | Wartosc |
|---|---|
| ID tematu | ZERO-PAKIET-002-przewodnik-wizualny (pozycja pakietu A02, fundament serialu, fala 1; zlecenie: `autobot/zlecenia/ZERO-PAKIET-002-przewodnik-wizualny.md`) |
| Data | 2026-11-28 |
| Rola, runda, model | Operator, runda 3 z 3 (poprawki po werdykcie NAPRAW: E-2-1..E-2-5; rundy 2: E-1-1..E-1-3; opisane w sekcji 15), Sonnet 5.5 (ECHO-042) |
| Zakres | Odcinek E01 (E03 poza zakresem, ECHO-005). Wszystkie 23 segmenty scenariusza (15 scen, 4 bloki przeszlosci, 4 wstawki medialne) na poziomie wymaganym przez przewodnik wizualny; szczegolowo tylko Scena 1 (sekcja 8, ECHO-040). Inne sceny nie sa rozpisywane ujecie po ujeciu. |
| Status wytworu | Specyfikacja i plan rezyserski (opisy, tabele, wartosci jako PROPOZYCJA). Niczego nie wygenerowano: zadnych obrazow, glosow ani wideo; nie wywolano API ani MCP; zadnych odczytow sieci, kont ani kluczy. |
| Narzedzie docelowe | Kling 4.0 wskazany przez wlasciciela (`autobot/DECYZJE.md` ECHO-037). Plik nie wybiera ani nie rekomenduje narzedzia, wariantu, rozdzielczosci ani drogi uruchomienia (ECHO-027); to decyzje wlasciciela. |

## Legenda oznaczen

| Oznaczenie | Znaczenie |
|---|---|
| **PROPOZYCJA REZYSERSKA** | Element "od rezysera": wartosci kolorow, temperatury barwnej, obiektywow, rytm, dodatkowe kadry i przejscia, nazwy wlasne tego pliku (np. skala IC). Nie jest kanonem (G2, G3); wymaga akceptacji wlasciciela. |
| **BRAK DANYCH** | Zatwierdzone badania albo zrodla milcza. Przy wpisie podany jest sposob sprawdzenia. |
| **ROZBIEZNOSC ZRODEL** | Dwa zrodla mowia co innego. Zapisane z dwoma cytatami i lokalizacja (sekcja 11); nie rozstrzygam. Obowiazuje scenariusz E01 (rzad 1) i decyzje wlasciciela (ECHO). |
| **NIEPOTWIERDZONE** | Wpis rzedu 4 (test, opinia, recenzja) albo wniosek. Nie jest faktem. |
| **ZALOZENIE** | Przyjete na potrzeby planu; do zmierzenia w tescie kalibracyjnym. |
| **[SC] / [R4] / [PROP]** | Status zrodla kadru lub przejscia: [SC] = jest w scenariuszu E01 (rzad 1); [R4] = jest tylko w materialach produkcyjnych (rzad 4); [PROP] = propozycja rezyserska spoza zrodel. |
| **IC** | "Indeks ciepla" 0-9: skala temperatury barwnej look-u zdefiniowana w sekcji 4 (PROPOZYCJA REZYSERSKA). |

Konwencja cytatow: «cytat» (SKROT Lnn) = doslowny fragment linii nn pliku o danym skrocie (tabela zrodel nizej); (SKROT Lnn-mm) = fragment w zakresie linii. Cytaty sa ujete w «...»; gdy zrodlo zawiera kod w odwrotnych apostrofach, zachowano go w cytacie. Cytaty kanonu zachowuja diakrytyki; tekst roboczy jest bez diakrytykow (styl repozytorium); prompty do wklejenia sa po angielsku.

## Zrodla (pliki wejsciowe z SHA-256)

Hierarchia przy sprzecznosci (zlecenie): scenariusz E01 (rzad 1) > decyzje wlasciciela ECHO (rzad 2) > raport ANALIZA-003 i dokumenty produkcyjne (rzad 4). Sprzecznosci zapisuje sie jawnie, nie rozstrzyga. Zatwierdzone badania (R001, R002, R003, R005, R008) sa podstawa twierdzen o mozliwosciach Klinga; wpisy rzedu 4 wewnatrz badan pozostaja NIEPOTWIERDZONE.

Sciezki bazowe: `A/` = `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/` (kopia archiwum, tylko odczyt); `U/` = `/root/.claude/uploads/3337db06-529b-5b00-81d6-a0a7013a451d/` (pliki wgrane przez wlasciciela, tylko odczyt); sciezki bez prefiksu = repozytorium. SHA-256 policzone `sha256sum` 2026-11-28 przed rozpoczeciem pracy; po pracy listy zostaly policzone ponownie i sa identyczne, z jednym wyjatkiem opisanym w sekcji 15 (`autobot/DECYZJE.md`, do ktorego orkiestrator dopisal ECHO-044 i ECHO-045; hash w tabeli to stan koncowy). Pliki beatow (BP*, BS*, BW*, BZD) czytane selektywnie: sekcje "Swiatlo / nastroj" i "SCENE CONSTANTS" (nie sluza jako zrodlo kwestii). Raport ANALIZA-003 (AN3) jest po kontroli Evaluatora, ale bez formalnego zamkniecia i niezacommitowany: uzyty jako wejscie rzedu 4. Plik `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` (PR2) jest zamkniety i zacommitowany.

| Skrot | Plik (tylko odczyt) | Rola | Rzad | SHA-256 |
|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | scenariusz E01 (1263 linie) | 1 (rozstrzyga) | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` |
| MF | `scenariusze/MANIFEST.sha256` | manifest hashy scenariuszy | 1 (kontrola) | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | raport spojnosci materialow produkcyjnych E01 (po kontroli Evaluatora, bez formalnego zamkniecia, niezacommitowany) | 4 (wejscie rzedu 4 wg zlecenia) | `f5a9a43c127a00d64f3a1889ce390a4808cbc87c864141cef6cf61a7b153dbe1` |
| AN3T | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | tabela rozbieznosci R-01..R-67 | 4 | `34cf3a787b4a69ce4d9f0422cac8648596f25b955d0723bb18a37a2cbe47bd66` |
| ECHO | `autobot/DECYZJE.md` | decyzje wlasciciela ECHO-001..045 (hash stanu koncowego, po commicie 1e583f0; w trakcie pracy orkiestrator dopisal ECHO-044 i ECHO-045, hash z poczatku pracy: `af8c45e6e59cf2df8da92c7e07eb758e8f6e1bf240c819987c17327f4f069bc3`) | 2 (decyzje wlasciciela) | `598d7a438b537ac1dc316fe2ee341a83a6125afc2c0a9c4da03598b700d43aab` |
| PLAN | `PLAN_WDROZENIA_ZERO.md` | przeglad projektu i plan wdrozenia | 4 | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` |
| PRZEG | `docs/przeglad-2026-11-27/scena1_flow.md` | notatka przegladu: Scena 1 we Flow (rozbieznosc swiatla czolowka / sc. 1) | 4 | `03d2270c14af86c1fe6009b78f91560a7c606b5e5dc941e986cedfcb13590097` |
| PR2 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | plik produkcyjny Sceny 1 dla Kling 4.0 (zamkniety, zacommitowany) - format wzorcowy | dokument produkcyjny (zatwierdzony) | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` |
| R001 | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/kling.md` | badanie: Kling - cennik, dlugosc, rozdzielczosc | zatwierdzone badanie | `acfa1275f3c927908d6946a81309f452072584132df7e948fbf01ba9d3d019f0` |
| R002 | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/kling.md` | badanie: Kling - audio i jezyk polski | zatwierdzone badanie | `a6742ebf2a36c0dab9eea06cadfe5cf6cc31a5ff0e0f843cf3eba3e509ca2671` |
| R003 | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/kling.md` | badanie: Kling - API, SDK, MCP, zakres parametrow | zatwierdzone badanie | `7f0058f7e38511cad68e53d2f349c00cac4f726bc8773c7e27d0e170a69ca670` |
| R005 | `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | zestawienie zbiorcze (tylko najnowsze wersje) | zatwierdzone badanie | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` |
| R008 | `docs/research/ZERO-RESEARCH-008-omni-vs-kling-jakosc/omni_vs_kling.md` | badanie jakosci: obraz, dzwiek, glosy (wpisy rzedu 4 = NIEPOTWIERDZONE) | zatwierdzone badanie | `d5f4a5b558c94a9e1d3b5860fd7700b913fa5650c1160679509b5dd1940afbc3` |
| NOTA | `A/ZERO_E01_produkcja/01_nota_rezyserska.md` | nota rezyserska produkcyjna (jezyk wizualny, palety, kadr koncowy) | 4 | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` |
| CHAR | `A/ZERO_E01_produkcja/02_charakterystyki_postaci.md` | charakterystyki postaci (wyglad) | 4 | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` |
| OPIS | `A/ZERO_E01_produkcja/03_opisy_wizualne_scen.md` | opisy wizualne scen: kadr otwierajacy, jezyk kamery | 4 | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` |
| DZW | `A/ZERO_E01_produkcja/04_dzwiek_i_muzyka.md` | dzwiek i muzyka (mapa muzyczna) | 4 | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` |
| INS | `A/ZERO_E01_produkcja/05_inserty_closeup.md` | inserty i close-upy rekwizytow | 4 | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` |
| PRZ | `A/ZERO_E01_produkcja/06_przejscia_scen.md` | lista przejsc miedzy scenami (stara kolejnosc) | 4 | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` |
| NTECH | `A/ZERO_E01_produkcja/08_noty_techniczne.md` | noty techniczne: scenografia, wstawki, kostiumy epok | 4 | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` |
| ROZP | `A/ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` | rozpiska sekundowa E01 (22 sekwencje, stan z 2026-06-07) | 4 | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` |
| F1 | `A/ZERO_produkcja_flow/ZERO_VEO3_E01_Scena1_FULL_ENG.md` | pelne prompty Veo dla Sceny 1 (CLIP 0-6; precedens ogniskowych, temperatury i wysokosci kamery) | 4 | `888eb9ca8845f3969d435720288eb2348c61654e20e1da80128af024e1179f88` |
| UAF | `A/ZERO_produkcja_flow/ZERO_instrukcje_dla_agenta_Flow.md` | stale zasady dla Agenta Flow (kopia archiwum; identyczna z uploadem) | 4 | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` |
| BP1 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP1_beaty_7s_ENG.md` | beaty bloku P1 | 4 | `32a97427a95e99ce8303b167ff0ce6c880c7cbad5939ad2dd72cc3e45ccd750a` |
| BP2 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP2_beaty_7s_ENG.md` | beaty bloku P2 | 4 | `e83d2855963f30d078ea2ca1f4ac5193697b839146a665a59b9539e0940288dd` |
| BP3 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP3_beaty_7s_ENG.md` | beaty bloku P3 | 4 | `56546b754f9e23c22623501196cc8363f095b0605a3a516ba68592190f1fa8e6` |
| BP4 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP4_beaty_7s_ENG.md` | beaty bloku P4 | 4 | `04073e7326f84c3ce93fa0ba0a348aca926e73933e6ae3f34fe87870cd9123bf` |
| BS2 | `A/ZERO_produkcja_flow/ZERO_E01_Scena2_beaty_7s_ENG.md` | beaty sc. 2 | 4 | `a8250b53ecb882f52b26575af8ec4ed32b5d08a936bbcc410a3f88dbe3439c87` |
| BS3 | `A/ZERO_produkcja_flow/ZERO_E01_Scena3_beaty_7s_ENG.md` | beaty sc. 3 | 4 | `1f2d121f12ba7ebc7b58ee0cc87b889c68b7e018e46348a2e06b586310167955` |
| BS4 | `A/ZERO_produkcja_flow/ZERO_E01_Scena4_beaty_7s_ENG.md` | beaty sc. 4 | 4 | `22b186d544448e7c9bc16ffea451ea1302849e96b98f413ee526f62997e59dc2` |
| BS5 | `A/ZERO_produkcja_flow/ZERO_E01_Scena5_beaty_7s_ENG.md` | beaty sc. 5 | 4 | `42b4908c41cc8604ee819e7641524daf6d7057116e84a3f81a1993fe41da8615` |
| BS7 | `A/ZERO_produkcja_flow/ZERO_E01_Scena7_beaty_7s_ENG.md` | beaty sc. 7 | 4 | `5662cc20cce38f1fd25208dc71cbb18444b34cf8ae454b37e3dd267ab22fe9f4` |
| BS8 | `A/ZERO_produkcja_flow/ZERO_E01_Scena8_beaty_7s_ENG.md` | beaty sc. 8 | 4 | `af13d7eb64396c4330691cf9fa7ffcaa93b19c843207c4985f65d5123a706c14` |
| BS9 | `A/ZERO_produkcja_flow/ZERO_E01_Scena9_beaty_7s_ENG.md` | beaty sc. 9 | 4 | `d0be3797279dec876b5af6893cb5abe417846a1ffcd6df52d1d853b1df8692c0` |
| BS10 | `A/ZERO_produkcja_flow/ZERO_E01_Scena10_beaty_7s_ENG.md` | beaty sc. 10 | 4 | `1959235d6a6e0295daf079f6f149109c6353f5e66564056de5f83ef33d5c0075` |
| BS11 | `A/ZERO_produkcja_flow/ZERO_E01_Scena11_beaty_7s_ENG.md` | beaty sc. 11 | 4 | `9a54b90df436e1d7e9cbb382ae28c117b1bbbf0da6b5ef1c9822a0e15a986bad` |
| BS12 | `A/ZERO_produkcja_flow/ZERO_E01_Scena12_beaty_7s_ENG.md` | beaty sc. 12 | 4 | `32373b6aecd78e4f541e7249d2ffa920795831c37634223e8c4d7714f053161b` |
| BW10 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-10_beaty_7s_ENG.md` | beaty wstawki T-10 | 4 | `4dec337105296386387276b3cc07833a119e1f1571ac81c96ef6828da9257444` |
| BW7 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-7_beaty_7s_ENG.md` | beaty wstawki T-7 | 4 | `6f8a343fef7c8ccbce564a62a50bb40c3fce0b090748475dcdeaa5c3c86f5581` |
| BW5 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-5_beaty_7s_ENG.md` | beaty wstawki T-5 | 4 | `b20285684a55a7c8a327ba4dee43b04b7f643202857357f00795575d18e04046` |
| BW1 | `A/ZERO_produkcja_flow/ZERO_E01_Wstawka_T-1_beaty_7s_ENG.md` | beaty wstawki T-1 | 4 | `3c79b88acb244670e83b21ca27b93ed956dd997d22ab252e355057c1ff3f3ae9` |
| BZD | `A/ZERO_produkcja_flow/ZERO_E01_ZeroDay_beaty_7s_ENG.md` | beaty sc. 14 (Zero Day) | 4 | `afe204abfd4a9a5934f9b3989c97c320b22bb607c248573c75dc7e48c828e165` |
| UIF | `U/9db824e4-ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` | instrukcja Flow dla Sceny 1 (ciaglosc klatek, montaz) - tylko upload; kopia w archiwum pusta | 4 | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` |
| UAFu | `U/ee92a910-ZERO_instrukcje_dla_agenta_Flow.md` | kopia uploadu UAF | 4 | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` |

Pliki pakietu zatwierdzone wczesniej: na poczatku pracy katalog `docs/produkcja/pakiet/` nie istnial (sprawdzono `ls`), wiec nie bylo plikow fundamentu zatwierdzonych przed tym plikiem. Pod koniec pracy pojawily sie w nim pliki rownolegle tworzonych pozycji (`A01_biblia_serialu.md`, `A03_biblia_postaci.md`, `E01_rejestr_decyzji_kanonicznych.md`); sa niezacommitowane i niezatwierdzone, wiec nie sa zrodlem tego pliku. Sprawdzono tylko zgodnosc kierunku (sekcja 13): typy przejsc w tabeli PR-01...PR-23 w `A01` odpowiadaja T01...T23 w sekcji 6.6; identyfikatory `KB-xx` w `A01` maja inna numeracje, dlatego kadry bez postaci w tym pliku maja prefiks `KBP-`.

## 0. Zasady nadrzedne i sposob uzycia

1. **Kanon bez zmian.** Przewodnik nie dopisuje imion, dat, zdarzen ani kwestii (G2, G3). Wszystko, co "od rezysera", ma oznaczenie PROPOZYCJA REZYSERSKA. Decyzje kanoniczne i produktowe sa tylko pytaniami ABC (sekcja 12).
2. **Liczby to cele kontroli, nie parametry modelu.** Kelviny, kody hex, ogniskowe w mm, procenty i milisekundy sa PROPOZYCJA: sluza do referencji, gradingu i kontroli w montazu. Czy Kling 4.0 reaguje na takie liczby wpisane w prompt — BRAK DANYCH (badania tego nie testowaly); sprawdzenie: test kalibracyjny (sekcja 14, poz. 1). Do promptow trafiaja opisy slowne (sekcja 3, bloki "look").
3. **Precyzja co do milisekundy** (ECHO-036) jest planem i kryterium kontroli, a nie gwarancja generatora; model nie ma parametru czasu zdarzenia (patrz sekcja 1, `PR2` zastrzezenie nadrzedne).
4. **Kolejnosc segmentow = kolejnosc scenariusza**, nie starych dokumentow produkcyjnych (rozbieznosc RZ-01).
5. **ECHO-020** (widz wie od E01, ze Vera jest matka Agi; zapis w scenariuszach dopiero osobnym tematem) dotyka obrazu: stare materialy kaza nie podkreslac podobienstwa Agi i Very (RZ-19). Przewodnik nie rozstrzyga; pytanie V-13.
6. **Co daje ten plik innym:** skale ciepla i look-i (A05, A08, D03), jezyk kamery (A08, B01), katalog kadrow bez postaci i przejsc (A09, B07, D01), zasady spojnosci obrazu (B05, C02). Powiazania: sekcja 13.
7. **Decyzje ECHO uwzglednione w tym pliku** (`autobot/DECYZJE.md`; stan po ECHO-045):

| ECHO | Skrot tresci | Skutek w tym pliku |
|---|---|---|
| ECHO-020 (L26) | widz wie od E01, ze Vera jest matka Agi | rymy wizualne Aga-Vera tylko po decyzji V-13; rozbieznosc RZ-19 |
| ECHO-027 (L33) | wlasciciel zbiera charakterystyke i sam wybiera: «zebrac mi cala charakterystyke wszystkich elementow» (ECHO L33) | brak rankingu i rekomendacji narzedzia, wariantu, drogi; wybory jako pytania V-08, V-16, V-17 |
| ECHO-030, ECHO-031 (L36, L37) | w grze zostaja najnowsze wersje: «tylko najnowsza wersja kazdego systemu» (ECHO L36) | plik opisuje wylacznie Kling 4.0; 4.0 Flash tylko jako wariant tej samej generacji (informacja w sekcji 1) |
| ECHO-036 (L42) | os czasu co do milisekundy: «Najwazniejsze, zeby sceny byly rozbite co do milisekund» (ECHO L42) | ms i klatki tylko dla Sceny 1 wg PR2; ms jest planem, nie gwarancja modelu (sekcja 0, pkt 3) |
| ECHO-037 (L43) | narzedzie docelowe: Kling | cala sekcja 1 i wszystkie wykonania w Klingu 4.0 |
| ECHO-039 (L45) | podejscie rezysera: «co musimy dostarczyc modelowi, zeby wiedzial, jak ma stworzyc sceny» (ECHO L45) | struktura: look-i, kamera, kadry bez postaci, przejscia, spojnosc |
| ECHO-040 (L46) | pozycje pakietu, szczegolowo tylko Scena 1: «szczegolowo pierwszej sceny» (ECHO L46) | sekcja 8 tylko dla Sceny 1; pozostale sceny na poziomie wymaganym przez przewodnik |
| ECHO-041 (L47) | kadry bez postaci i przejscia | sekcja 6 |
| ECHO-042 (L48) | model Sonnet 5.5: «Dzialaj na Sonet piec i pol.» (ECHO L48) | naglowek (rola, runda, model) |
| ECHO-044 (L50) | docelowo wszystkie sceny pociete na ujecia: «docelowo musimy to wszystko dorobic, zeby byly sceny pociete na ujecia» (ECHO L50) | tematy ZERO-UJECIA-001..023 beda dzielic sekwencje na ujecia; mapa przejsc i katalog kadrow z tego pliku maja byc z nimi uzgodnione (sekcja 13) |
| ECHO-045 (L51) | tresc E01 i E02 zaakceptowana jako podstawa produkcji: «Tresc pierwszego i drugiego serialu jest zaakceptowana.» (ECHO L51); decyzje kanoniczne D-xx nadal otwarte | scenariusz `_rev` jest podstawa; pytania kanoniczne tego pliku (V-01, V-13, V-15, V-18) i rozbieznosci RZ pozostaja do odpowiedzi wlasciciela |

## 1. Format i parametry techniczne (tylko z zatwierdzonych badan)

Wszystkie twierdzenia o Klingu maja odnosnik do zatwierdzonego badania (plik i miejsce) albo sa oznaczone BRAK DANYCH. Skroty badan: R001 = `docs/research/ZERO-RESEARCH-001-.../kling.md`, R002 = `ZERO-RESEARCH-002-.../kling.md`, R003 = `ZERO-RESEARCH-003-.../kling.md` (pelne sciezki w tabeli zrodel).

| Parametr | Wartosc przyjeta w przewodniku | Co mowi zrodlo | Odnosnik (plik, miejsce) | Status |
|---|---|---|---|---|
| Model docelowy | Kling 4.0 (`kling-4.0`); wariant 4.0 Flash tylko opisowo (ponizej) | Wlasciciel: «Nie dla Seedance, tylko dla Kling mowilem.» (ECHO L43). Sciezki endpointow `/text-to-video/kling-4.0`, `/image-to-video/kling-4.0`, `/omni-video/kling-4.0` | ECHO-037 (ECHO L43); R003 sek. 4 (L48-L50) | decyzja wlasciciela; wybor wariantu i drogi: pytanie V-08 |
| Proporcje | **16:9**, wpisywane jawnie w kazdym zadaniu | «4.0 T2V: `21:9`, `16:9` (domyslnie), `9:16`, `1:1`, `4:3`, `3:4`; 4.0 Omni dodatkowo `adaptive` (domyslnie)» (R003 L55); proporcje 4:3 i 3:4 dodane 2026-11-14 (R003 L23) | R003 sek. 1 (L23), sek. 4 wiersz "Proporcje" (L55) | zatwierdzone badanie |
| Rozdzielczosc | 1080p jako ZALOZENIE robocze (jak w PR2); docelowa = decyzja V-08 | «4.0: `720p`, `1080p` (domyslnie), `4k`; `dynamic_range` `sdr`/`hdr` (hdr tylko 1080p/4k)» (R003 L53); 4K od 2026-11-19 (R003 L23) | R003 sek. 4 wiersz "Rozdzielczosc" (L53) | zatwierdzone badanie |
| Natywne 4K i 10-bit | Zapas obrazu dla gradingu; nie gwarancja | «Kling 4.0 supports native 4K and 10-bit output» (R008 L46) | R008 sek. 2, tab. A.2 (L46) | deklaracja dostawcy (rzad 1), nie pomiar |
| Wplyw rozdzielczosci na koszt (informacja do V-08) | 1.0 / 1.5 / 3.5 Units na sekunde (720p / 1080p / 4K); HDR +0.3 (1080p), +0.5 (4K) | «Ceny bez wideo wejsciowego: 1.0 / 1.5 / 3.5 Units/s (720p/1080p/4K)» (R001 L47); «HDR: +0.3 Units/s (1080p), +0.5 (4K)» (R001 L47) | R001 sek. "Szczegoly i roznice wariantow" (L47) | cena pakietu NIEPOTWIERDZONE: «cena pakietu NIEPOTWIERDZONE» (R005 L62); bez rekomendacji |
| Dlugosc klipu | 3-30 s, liczby calkowite; w planie Sceny 1 klipy 3-20 s | «4.0: `settings.duration` 3-30 s (liczby calkowite; bez parametru i bez dlugosci w prompcie domyslnie 10 s)» (R003 L54); dluzsze klipy «more opportunities for missed actions, unexpected cuts, character drift, and audio problems» (R008 L100) | R003 sek. 4 wiersz "Dlugosc"; R008 sek. 3, tab. B.2 (L100); PR2 sek. 4.1 | dlugosc: zatwierdzone badanie; ryzyko dlugich klipow: NIEPOTWIERDZONE (rzad 4) |
| Klatki na sekunde (fps) | **BRAK DANYCH**; ZALOZENIE 24 fps (1 klatka = 41,667 ms) do czasu pomiaru | «zadne z badan R001, R002, R003, R005, R008 nie podaje liczby klatek na sekunde dla Kling 4.0» (PR2 L81) | PR2 sek. 1 (L81), sek. 6 krok 2 (L939) | BRAK DANYCH; sprawdzenie: `ffprobe` na pierwszym klipie |
| Audio | Stereo, generowane z opisu w prompcie; calego audio nie da sie wylaczyc; muzyke i napisy wylacza sie zdaniem w prompcie | «Audio output is two-channel stereo» (R003 L52); «no background music» (R002 L26) | R003 sek. 4 wiersz "Audio" (L52); R002 tab. 1 pole 5 (L26) | zatwierdzone badanie |
| Klatki kluczowe | Image-to-video 4.0 (I2V): `first_frame`, `middle_frame`, `last_frame` (do 10 obrazow); 4.0 Flash tylko `first_frame`. **W Omni 4.0 `first_frame` to BRAK DANYCH** (PR2 L77, BD-13) | «`contents[].type` = `prompt`, `first_frame`, `middle_frame`, `last_frame`» (R003 L49) | R003 sek. 4 wiersz "Obraz do wideo" (L49) | zatwierdzone badanie |
| Elements i obrazy referencyjne | Omni 4.0: do 7 elementow i 15 zasobow na zadanie; image-to-video 4.0 nie przyjmuje Elements (PR2 L76: «use the Omni reference-to-video API»). **Polaczenie `first_frame` z Elements w jednym zadaniu = BRAK DANYCH** (BD-13) | «Limit: do 15 zasobow na zadanie (do 10 obrazow, do 5 wideo lacznie <= 30 s, do 7 elementow)» (R003 L50) | R003 sek. 4 wiersz "Obrazy referencyjne" (L50) | zatwierdzone badanie |
| Przedluzanie klipu | Brak. Ciaglosc: (a) dla kadrow bez postaci `first_frame` w I2V 4.0 bez Elements (sekcja 6.1 pkt 1-2); (b) dla klipow z postaciami wybor trybu zalezy od BD-13 i pytania V-19 (Omni z Elements, I2V z `first_frame` bez Elements albo Omni z `refer_image`); (c) albo jeden dluzszy klip | «Video Extension (Coming Soon)» (R003 L51); I2V 4.0 nie przyjmuje Elements (R003 L50); `first_frame` w Omni 4.0: BRAK DANYCH (PR2 L77) | R003 sek. 4 wiersze "Obraz do wideo", "Obrazy referencyjne" i "Przedluzanie" (L49-L51); PR2 L77, L125, L1001 (pytanie P-3) | zatwierdzone badanie (brak Extend); tryb dla postaci: BRAK DANYCH |
| Polaczenie `first_frame` z Elements postaci w jednym zadaniu (ciaglosc klatek przy postaciach) | **BRAK DANYCH**; w tym pliku nie zakladam, ze dziala; zapas wg PR2: I2V 4.0 bez Elements (spojnosc postaci tylko z klatki) | badania wymieniaja `first_frame` przy I2V 4.0 i Elements przy Omni 4.0 (R003 L49-L50); «badania wymieniaja typy `element`, `refer_image`, `voice` "m.in."» (PR2 L77); «w Omni 4.0 `first_frame` BRAK DANYCH; zapas: I2V (bez Elements)» (PR2 L125) | R003 sek. 4 (L49-L50); PR2 L77, L125 | BRAK DANYCH; sprawdzenie: `who_am_i` (MCP) lub strona endpointu Omni 4.0, potem test zerowy (BD-13, V-19) |
| Seed | Brak: powtorka klipu daje inny wynik; spojnosc look-u = tekst + referencje + grade w montazu | «nie zawieraja» parametru `seed` (R003 L56) | R003 sek. 4 wiersz "Seed" (L56) | dowod z braku, pewnosc srednia |
| Negatywny prompt | BRAK DANYCH jako parametr; w prompcie blok "Avoid: ..." | T2V: «`prompt` (wymagane) + `settings` (`resolution`» (R003 L48) i `options` | R003 sek. 4 wiersz "Tekst do wideo" (L48); PR2 sek. 1 (L80) | BRAK DANYCH (jako parametr) |
| Limit dlugosci pola promptu | BRAK DANYCH | «limit dlugosci pola promptu Klinga nie jest znany z zatwierdzonych badan (BRAK DANYCH)» (ECHO L44) | ECHO-038 pkt 3 (ECHO L44) | BRAK DANYCH; sprawdzic w aplikacji / dokumentacji endpointu |
| Wplyw slow o kolorze, ziarnie i obiektywie na wynik | BRAK DANYCH | badania nie opisuja takich testow | R008 (brak wpisu); sek. 3 niniejszego pliku | BRAK DANYCH; test kalibracyjny (sekcja 14, poz. 1) |
| Funkcje przejsc (dissolve, wipe) w Klingu | BRAK DANYCH; przejscia wykonuje sie w montazu, a od Klinga wymaga sie klatek granicznych | zatwierdzone badania nie opisuja zadnej funkcji przejsc; parametry T2V: «`prompt` (wymagane) + `settings` (`resolution`» (R003 L48) | R003 sek. 4 (L48) | BRAK DANYCH |
| Czytelnosc tekstu w obrazie (napisy, ekrany) | BRAK DANYCH; teksty dodawane w montazu | «czytelność tekstu w obrazie Kling 4.0 — BRAK DANYCH w badaniach» (AN3 L694) | AN3 sek. 3, L-10 (L694) | BRAK DANYCH |
| Niechciane ciecia, muzyka i dryf twarzy | Zgloszone w zrodlach rzedu 4; w kazdym prompcie "one continuous take, no cuts" i "no background music" | «unwanted camera cuts» (R008 L49); «kilka recenzji zglasza muzyke w tle mimo prosby o jej brak» (R008 L97) | R008 sek. 2 tab. A.2 (L49), sek. 3 tab. B.2 (L97) | NIEPOTWIERDZONE (rzad 4) |
| Ruch kamery (deklaracja) | Zlozony ruch kamery deklarowany jako ulepszony; dla gotowych klipow wazna kontrola, nie zalozenie | «improves stability for large-scale motion, continuous action, and complex camera movements.» (R008 L47) | R008 sek. 2 tab. A.2 (L47) | deklaracja dostawcy, nie pomiar |
| Wariant Kling 4.0 Flash (informacja) | 720p, 3-20 s, tylko `first_frame`; bez klonowania glosu | «Only first-frame-to-video generation is supported» (R003 L49); «4.0 Flash: tylko `720p`» (R003 L53) | R003 sek. 4 (L49, L53, L54); R002 tab. 1 pole 6 (L27) | zatwierdzone badanie; nie wybieram wariantu |

## 2. Mapa segmentow E01 (23 segmenty w kolejnosci scenariusza)

Zrodlo listy i kolejnosci: scenariusz E01. Naglowki segmentow: sc. 1 (SC L62), sc. 2 (SC L126), P1 (SC L181), sc. 3 (SC L257), sc. 4 (SC L292), T-10 (SC L351), sc. 5 (SC L369), P2 (SC L427), sc. 6 (SC L531), T-7 (SC L588), P3 (SC L611), sc. 7 (SC L765), sc. 8 (SC L806), T-5 (SC L837), P4 (SC L865), sc. 9 (SC L926), sc. 10 (SC L975), sc. 11 (SC L1005), sc. 12 (SC L1048), sc. 13 (SC L1106), T-1 (SC L1140), sc. 14 (SC L1157), sc. 15 (SC L1226). Razem **23 segmenty**: 15 scen, 4 bloki przeszlosci (P1-P4), 4 wstawki medialne (T-10, T-7, T-5, T-1). Stare materialy (rozpiska, lista przejsc) licza 22 sekwencje, bo nie zawieraja sc. 15 (RZ-01 i AN3 L156).

### 2.1 Siedem watkow wizualnych

Podzial wynika z noty scenariusza: «Ciepłe barwy. Żyjące miasto. Ludzie, którzy jeszcze nie wiedzą.» (SC L13) dla toru A (Warszawa i Oslo), «Barwa: pośrednia -- cieplejsza niż Oslo Very, chłodniejsza» (SC L23) dla toru B (przeszlosc); trzy watki toru A wymienia ta sama nota: «Trzy wątki równoległe: Marta i Karolina (PSE, dom),» (SC L14) i «Aga Bryk (szpital, pierwsze przypadki), media (eskalacja).» (SC L15). Podzial na 7 watkow wizualnych jest PROPOZYCJA REZYSERSKA (porzadek pracy, nie kanon).

| ID | Watek wizualny | Segmenty | Liczba |
|---|---|---|---|
| W1 | Warszawa: dom, uczelnia, PSE (Marta, Karolina, Michal) | sc. 1, 2, 5, 6, 9, 10, 11 | 7 |
| W2 | Szpital Bielanski (Aga, Pawel) | sc. 4, 7, 12, 13 | 4 |
| W3 | Media: wstawki TV | T-10, T-7, T-5, T-1 | 4 |
| W4 | Oslo (Vera, teraznosc) | sc. 3, 8 | 2 |
| W5 | Przeszlosc (tor B) | P1, P2, P3, P4 | 4 |
| W6 | Zero Day (montaz) | sc. 14 | 1 |
| W7 | Statek widmo (T+8) | sc. 15 | 1 |
| - | **Razem** | wszystkie segmenty E01 | **23** |

### 2.2 Tabela segmentow

IC = indeks ciepla (wejscie do segmentu / wyjscie z segmentu), PROPOZYCJA REZYSERSKA, definicja w sekcji 4. Tryb kamery: **R** = reczna, **S** = stabilna (plynna, prowadzona), **T** = statyczna (statyw); definicje w sekcji 5. Kolumna "Zrodla" wskazuje, skad pochodzi opis kamery i swiatla (rzad 4, o ile nie zaznaczono SC); tryby i IC sa PROPOZYCJA REZYSERSKA zakotwiczona w tych zrodlach.

| Nr | Segment | Watek | Czas fabularny i pora (SC) | IC wej. / wyj. | Tryb kamery | Plany dominujace | Zrodla |
|---|---|---|---|---|---|---|---|
| 1 | Sc. 1 Warszawa, ranek | W1 | «EXT./INT. WARSZAWA -- RANEK, ZWYKŁY DZIEŃ» (SC L63); brak znacznika T | 9 / 9 | R; insert i pusty murek: T | szeroki z gory, sredni dwojka, zblizenie insertu, szeroki pusty | OPIS L8-L14; ROZP L16-L109; PR2 sek. 4.1 |
| 2 | Sc. 2 PSE, to samo rano | W1 | «INT. CENTRUM DYSPOZYTORSKIE PSE, WARSZAWA -- TO SAMO RANO» (SC L127); brak T | 7 / 7 | S; dialog: R | szeroki sala, polzblizony Marta, insert teczki | OPIS L20-L26 |
| 3 | P1 Korytarz UW / gabinet | W5 | napis «WARSZAWA. 40 LAT WCZEŚNIEJ.» (SC L186); Vera 24 lata | 4 / 5 | R spokojniejsza | szeroki korytarz, sredni, zblizenie naprzemienne | OPIS L44-L48; BP1 L14 |
| 4 | Sc. 3 Oslo, laboratorium BSL-4 | W4 | T MINUS 14 DNI | 1 / 1 | T | szeroki, sredni, zblizenia (fiolka, karteczka), pusty boks | OPIS L32-L38 |
| 5 | Sc. 4 Szpital, oddzial | W2 | T MINUS 9 DNI, ranek | 3 / 3 | R dynamiczna | szeroki sledzacy, dwojka mijajaca sie, zblizenie wysypki | OPIS L54-L58 |
| 6 | T-10 studio TV | W3 | T MINUS 10 DNI | 3 / 3 | T | kadr telewizyjny: szeroki studio, sredni prezenterka, pasek | ROZP L407-L419; BW10 L12 |
| 7 | Sc. 5 PSE, popoludnie | W1 | T MINUS 9 DNI | 7 / 7 | T (twarz Marty bez ciecia) | szeroki, zblizenie telefonu, zblizenie twarzy | OPIS L64-L66 |
| 8 | P2 Laboratorium UW / mieszkanie | W5 | napis «WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE.» (SC L431); Vera ok. 35 lat | 4 / 5 | R i T | insert tablicy, sredni, szeroki troje w kuchni | OPIS L72-L74; ROZP L491-L561 |
| 9 | Sc. 6 PSE, popoludnie | W1 | T MINUS 9 DNI | 7 / 7 | T | szeroki, zblizenie twarzy Marty, insert szafy | OPIS L80-L82 |
| 10 | T-7 kilka ekranow | W3 | T MINUS 7 DNI | 3 / 3 | montaz ekranow | trzy kadry ekranow, szerokie kolejki, insert telefonu | ROZP L654-L676 |
| 11 | P3 Zdrada | W5 | napis «WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE.» (SC L615); Vera ok. 49 lat | 4 / 3 | S i T | szeroki sledzacy, sredni, zblizenia naprzemienne | ROZP L699-L815; BP3 L17 |
| 12 | Sc. 7 Szpital, wideokonferencja | W2 | T MINUS 7 DNI, wieczor | 2 / 2 | T | szeroki ekran, zblizenie Agi, kadr za szyba | ROZP L829-L871; BS7 L17 |
| 13 | Sc. 8 Oslo, mieszkanie Very | W4 | T MINUS 8 DNI, wieczor | 2 / 2 | R najazd i T | zblizony, insert wydruku, szeroki okno | ROZP L887-L925; BS8 L14 |
| 14 | T-5 epidemiolog | W3 | T MINUS 5 DNI | 2 / 2 | T | kadr telewizyjny zblizony, insert telefonu | ROZP L940-L962; BW5 L17 |
| 15 | P4 Oslo, kradziez badan | W5 | napis «OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY.» (SC L869); Vera ok. 52 lata | 3 / 3 | T i powolny najazd | zblizony, ekstremalne zblizenie ekranu, szeroki okno, lab nocny | ROZP L978-L1046; BP4 L14 |
| 16 | Sc. 9 Salon Marty | W1 | T MINUS 6 DNI, wieczor | 7 / 7 | T | szeroki salon, zblizony naprzemienny | ROZP L1062-L1096; BS9 L15 |
| 17 | Sc. 10 Pokoj Karoliny | W1 | T MINUS 5 DNI, popoludnie | 6 / 6 | T | pelny pod oknem, zblizenie telefonu, detal swetra | ROZP L1113-L1151; BS10 L15 |
| 18 | Sc. 11 PSE, rano | W1 | T MINUS 4 DNI | 6 / 6 | S powolna panorama | szeroki puste stanowiska, sredni, mapa | ROZP L1167-L1208; BS11 L16 |
| 19 | Sc. 12 OIT, noc | W2 | T MINUS 2 DNI | 2 / 2 | T | zblizenie monitora, sredni przy lozku, insert dloni | OPIS L96-L100; BS12 L15 |
| 20 | Sc. 13 Korytarz, swit | W2 | T MINUS 1 DZIEN, «ŚWIT» (SC L1107) | 2 / 2 | T | sredni, zblizony naprzemienny, plecy odchodzacej | ROZP L1287-L1318; SC L1136 |
| 21 | T-1 studio, premier | W3 | T MINUS 1 DZIEN | 2 / 2 | T | kadr telewizyjny, konferencja | ROZP L1334-L1352; BW1 L16 |
| 22 | Sc. 14 Zero Day (dwie czesci rozdzielone czernia srodkowa SC L1211: czesc 1 SC L1157-L1210, czesc 2 SC L1213-L1223; wpis IW-06) | W6 | MONTAZ -- T ZERO | 2 / 0 (kadr: IC lokacji minus 2) | T | montaz: szerokie miejsc, srednie, zblizenia | NOTA L14; OPIS L106-L115; SC L1211 |
| 23 | Sc. 15 Statek widmo | W7 | T PLUS 8, «ŚWIT» (SC L1227) | 1 / 1 | T, bardzo powolne | bardzo szeroki z gory, poklad, detal mostka | SC L1230-L1256 |

Uwagi do tabeli:
- Kolumna "Czas fabularny" cytuje tylko to, co jest w scenariuszu; dla sc. 1 i sc. 2 scenariusz nie podaje znacznika T (BRAK DANYCH; sprawdzenie: decyzja wlasciciela o osi czasu, pytanie V-18).
- Dla P2 stare beaty maja puste pole swiatla (BP2 L14: «**Światło / nastrój:**» bez tresci), wiec IC dla P2 wynika z reguly toru B (RZ-18), nie z beatow.
- Podzial dwoch kolumn IC (wej./wyj.) dotyczy segmentow zmieniajacych lokacje w srodku (np. P1: korytarz 4, gabinet 5); wartosci sa PROPOZYCJA REZYSERSKA.

## 3. Paleta, swiatlo, kolor i faktura dla kazdego watku

Zasady wspolne (PROPOZYCJA REZYSERSKA, o ile nie zaznaczono zrodla):
- Kazdy watek ma **blok "look" po angielsku**, wklejany bez zmian do kazdego promptu danego watku (sekcja 10, zasada S-1). Blok zawiera slowa, nie liczby (sekcja 0, pkt 2).
- Kody hex to **probki referencyjne** do planszy kolorow i gradingu (sekcja 9, poz. M-11), nie parametry modelu.
- Nasycenie i kontrast opisane wzgledem materialu neutralnego; ziarno: **brak / lekkie / wyrazne**.
- Temperatura barwna w kelwinach to **cel wygladu** (IC, sekcja 4), nie ustawienie kamery.

### 3.1 W1 — Warszawa teraznosc (zlocista)

| Pole | Wartosc | Zrodlo / status |
|---|---|---|
| Opis w zrodlach | «Barwy: złociste, nasycone. To jest świat, który działa.» (SC L66); «Ciepła, złocista, nasycona. Żółcie, pomarańcze, beże.» (NOTA L24) | rzad 1 (SC), rzad 4 (NOTA) |
| Paleta (probki hex) | zloto `#F2B84B`, pomarancz `#E58A3C`, bez `#E8D5B0`, piasek `#C9A66B`, jasnozolty sweter `#F6D55C`, szary kamien murku `#A9A59C`, cien cieply `#6B4A2E` | PROPOZYCJA REZYSERSKA; zloty i zolty zgodne z NOTA L24 i INS L16 |
| Swiatlo | plener: «Natural spring-morning golden light. The sun is low on the horizon, positioned» (F1 L106), z lewej, miekkie dlugie cienie; wnetrza dzienne: swiatlo okienne z zlotymi akcentami, sztuczne fluorescencyjne «cieplejsze niż lab Oslo.» (BS2 L13) | rzad 4 (F1 dla Veo, ten sam kadr sc. 1); pora roku w SC: BRAK DANYCH |
| Temperatura (IC / K) | sc. 1: IC 9 (ok. 5000 K); PSE dzien i salon: IC 7 (ok. 5600 K); sc. 10-11: IC 6 (ok. 5900 K) | sc. 1 zakotwiczone w «Color temperature approximately 4800–5200 K — slightly golden,» (F1 L95); reszta PROPOZYCJA |
| Nasycenie i kontrast | sc. 1: wysokie (ok. +10 do +20% wzgledem neutralnego), kontrast sredni, miekkie cienie; sc. 2-6: srednio-wysokie; sc. 9-11: srednie, ciszej | PROPOZYCJA REZYSERSKA |
| Faktura | lekkie ziarno filmowe, delikatna winieta, bez flar | «Subtle desaturation of shadows (lifted blacks, not crushed).» (F1 L96); «No lens flare, no artificial light.» (UAF L42) — rzad 4 |
| Spadek ciepla w eskalacji | sc. 7-11: ciepla opada «o kilka stopni» | «Ciepło barw opada o kilka stopni.» (NOTA L12); rzad 4, nie potwierdzone w SC; pytanie V-05 |
| Czego unikac | pomaranczowego "filtra", twardych flar, sztucznego oswietlenia plenerowego | UAF L42 («No lens flare, no artificial light.») |
| Blok "look" (EN) sc. 1 | `natural golden morning light, low, from the LEFT; warm saturated colours; soft long shadows; cinematic film look with slight grain; 16:9` | zgodny z PR2 L374 |
| Blok "look" (EN) wnetrza | `large control-room interior, neutral-warm fluorescent light with golden daylight accents from the windows; saturated but natural colours; clean modern look; slight film grain; 16:9` (PSE) ; `evening living room lit by a warm table lamp and the cool glow of a television; muted warm colours; slight film grain; 16:9` (salon sc. 9) | PROPOZYCJA REZYSERSKA |

### 3.2 W2 — Szpital (chlodny, kliniczny)

| Pole | Wartosc | Zrodlo / status |
|---|---|---|
| Opis w zrodlach | «Barwy chłodne (biały, szary, niebieski), ale szpital żywy, nie opuszczony.» (BS4 L15); sc. 7: «Chłodne fluorescencyjne.» (BS7 L17); OIT: «Zielonkawoszara paleta.» (BS12 L15) | rzad 4 |
| Paleta (probki hex) | biel `#EEF2F3`, szary `#9AA5AA`, blekit `#7FA6B8`, zielen fartucha chirurga `#5E8C7B`, cien `#2B3A42`; OIT noc: zielonkawoszary `#6E7F78`, ciemny `#3C4A47`, poswiata monitora `#7FD6A8` | PROPOZYCJA REZYSERSKA; zielony fartuch: CHAR L76 |
| Swiatlo | sc. 4: fluorescencja dzienna, rowna, bez cieni dramatycznych; sc. 7: ciemnawy pokoj, ekrany jako zrodlo swiatla; sc. 12: nocny tryb, przygaszone, zrodlo = monitor; sc. 13: swit, zimne swiatlo korytarza | sc. 12 i 13: SC naglowki «NOC» (SC L1049) i «ŚWIT» (SC L1107); reszta rzad 4 |
| Temperatura (IC / K) | sc. 4: IC 3 (ok. 6800 K); sc. 7, 12, 13: IC 2 (ok. 7100 K) | PROPOZYCJA REZYSERSKA |
| Nasycenie i kontrast | niskie nasycenie (ok. -20% wzgledem neutralnego), kontrast sredni; OIT: kontrast miekki, ciemne tlo | PROPOZYCJA REZYSERSKA |
| Faktura | czysta, ostra, bez ziarna w calym W2 (F = 0 takze w sc. 12 OIT, zgodnie z sekcja 4.3 i S-10); ciemne partie OIT oddaje sie miekkim kontrastem i ciemnym tlem, nie ziarnem | PROPOZYCJA REZYSERSKA |
| Czego unikac | cieplego zlota (zarezerwowane dla W1); "horrorowej" zieleni; pokazywania smierci na ekranie | «NIE pokazujemy śmierci on-screen.» (NTECH L75) |
| Blok "look" (EN) | `hospital interior, cool white-grey-blue fluorescent light; clinical, clean, sharp; muted colours; no film grain; 16:9` ; OIT: `intensive care ward at night, dimmed cool light, greenish-grey palette, soft glow of a heart monitor; intimate; 16:9` | PROPOZYCJA REZYSERSKA |

### 3.3 W3 — Media: wstawki TV (gorsza jakosc, zmiana formatu)

| Pole | Wartosc | Zrodlo / status |
|---|---|---|
| Opis w zrodlach | «Kadr telewizyjny. Ton: profesjonalny. Zarządzany niepokój.» (SC L353); «Jakość obrazu gorsza o jeden stopień niż główna narracja.» (OPIS L88); «Kadr telewizyjny: lekka kompresja, artefakty HD-broadcast, 16:9 z paskiem dolnym» (NTECH L48) | SC rzad 1; OPIS i NTECH rzad 4 |
| Eskalacja wstawek | T-10: studio czyste; T-7: wiele kanalow, paski alarmowe; T-5: epidemiolog, studio bez muzyki; T-1: «Studio brudne w tle.» (NTECH L56) i «Kilka kanałów wyłączyło się bez wyjaśnienia. Zostały trzy.» (SC L1142) | NTECH L53-L56; SC |
| Paleta (probki hex) | granat marynarki `#1F2F4D`, biel studia `#F4F4F4`, pasek ciemny `#14181F`, akcent alarmowy `#C8262C` (T-7, T-1), szary studia `#8E98A3` | PROPOZYCJA REZYSERSKA; granat marynarki prezenterki: «marynarka w kolorze navy» (BW10 L10) |
| Swiatlo | «Chłodne, profesjonalne oświetlenie studyjne.» (BW10 L12); T-5: «Studio TV: chłodne, brutalne światło.» (BW5 L17); T-1: «Studio TV: fluorescencyjne, twarde.» (BW1 L16) | rzad 4 |
| Temperatura (IC / K) | T-10 i T-7: IC 3 (ok. 6800 K); T-5 i T-1: IC 2 (ok. 7100 K); ekran telefonu Karoliny w T-5 (naturalne swiatlo dzienne, cieplawe): IC 6 | PROPOZYCJA REZYSERSKA; telefon: BW5 L17 |
| Nasycenie i kontrast | srednie, kontrast podniesiony (efekt studia); T-1 podbity niedoswietlony tlem | PROPOZYCJA REZYSERSKA |
| Faktura | kompresja i miekkosc "o jeden stopien gorsza" (przepis w sekcji 7), brak ziarna filmowego (cyfrowa transmisja) | PROPOZYCJA REZYSERSKA |
| Czego unikac | realnych logo i marek bez clearance; tekstu generowanego w kadrze (paski i napisy dodaje sie w montazu) | «Logo stacji: TVN, TVN24, CNN — lub fikcyjne odpowiedniki jeśli wymaga clearance» (NTECH L49); AN3 L694 |
| Blok "look" (EN) | `television news studio frame, slightly soft and compressed broadcast image, cool studio lighting, empty strip along the bottom edge for graphics added later; no on-screen text; 16:9` | PROPOZYCJA REZYSERSKA |

### 3.4 W4 — Oslo teraznosc (zimne)

| Pole | Wartosc | Zrodlo / status |
|---|---|---|
| Opis w zrodlach | «Pierwsze zimne ujęcie w całym odcinku.» (SC L261); «Barwa spada natychmiast: fluorescencja, czerń, biel.» (SC L262); «Zimna, fluorescencyjna, niemal beżowo-szara. Zero sentymentu w kadrze.» (NOTA L26); sc. 8: «Mieszkanie ascetyczne. Tu się pracuje, nie żyje.» (SC L810) | SC rzad 1; NOTA rzad 4 |
| Paleta (probki hex) | biel fluorescencji `#F2F6F8`, stal `#B7C0C6`, czern `#0B0D0F`, szaro-bezowy `#CFC8BC`; sc. 8: plama cieplego swiatla lampki `#E6B56A` na zimnym tle `#4A5560` | PROPOZYCJA REZYSERSKA |
| Swiatlo | lab: «Oświetlenie fluorescencyjne — nie LED, nie ciepłe. Chłodna, równa biel» (NTECH L13); mieszkanie: lampka przy biurku jako glowne zrodlo, za oknem ciemnosc | NTECH L13; BS8 L14 |
| Temperatura (IC / K) | lab: IC 1 (ok. 7400 K); mieszkanie: IC 2 (ok. 7100 K) z lokalna plama cieplej lampki | PROPOZYCJA REZYSERSKA |
| Nasycenie i kontrast | niskie nasycenie (ok. -30%), kontrast wysoki w labie (biel kontra czern), miekki w mieszkaniu | PROPOZYCJA REZYSERSKA |
| Faktura | czysta, ostra, bez ziarna; ruch wolny i precyzyjny | NTECH L19 (ruchy Very «powolne i precyzyjne») |
| Czego unikac | cieplego zlota i zoltych akcentow poza karteczka, ktora jest kluczowym rekwizytem | karteczka: SC L275-L276 |
| Blok "look" (EN) | `BSL-4 laboratory, cold even fluorescent light, white, stainless steel and black, sterile, high clarity, no film grain; 16:9` ; mieszkanie: `ascetic apartment at night, cold palette, a single warm desk lamp as the only warm source, dark window; 16:9` | PROPOZYCJA REZYSERSKA |

### 3.5 W5 — Przeszlosc (cieplejsza, z ziarnem)

| Pole | Wartosc | Zrodlo / status |
|---|---|---|
| Opis w zrodlach | «Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa.» (SC L185); «Pośrednia — cieplejsza niż Oslo, chłodniejsza niż dziś. Lekko wyblakła, filmowa.» (NOTA L25); «Cieplejsza paleta, lekko ziarnista — filmowa faktura przeszłości.» (OPIS L46) | SC rzad 1; NOTA i OPIS rzad 4 |
| Paleta (probki hex) | wyblakly zloty `#D9B56A`, bez `#D8C3A0`, oliwka `#9C9A6B`, matowy braz `#7A6048`, podniesiona czern `#4B4036` | PROPOZYCJA REZYSERSKA |
| Swiatlo | P1: «Korytarz wydziału: zimne światło sufitowe, rozległe okna, tablice ogłoszeń.» (BP1 L14), gabinet cieplejszy; P3: mieszkanie wieczorne lampowe, gabinet przy pakowaniu zimny i pusty (BP3 L17); P4: Oslo dzien chlodne, lab nocny lampy robocze (BP4 L14); P2: BRAK DANYCH w beatach (BP2 L14 puste), w SC: «Laboratorium, późny wieczór.» (SC L434) i mieszkanie | rzad 4; P2 BRAK DANYCH |
| Temperatura (IC / K) | P1 i P2: korytarz/lab IC 4 (ok. 6500 K), gabinet/mieszkanie IC 5 (ok. 6200 K); P3: korytarz IC 4, mieszkanie wieczor IC 5, kuchnia noc IC 4, gabinet pakowanie IC 3; P4: gabinet IC 3 (ok. 6800 K), lab nocny IC 3 (lampy robocze: lokalna plama ciepla na ciemnym tle) | PROPOZYCJA REZYSERSKA; wszystkie segmenty W5 maja IC 3-5, czyli ponizej W1 (IC 6-9) i powyzej Oslo teraznosc (IC 1-2), zgodnie z «Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa.» (SC L185) |
| Nasycenie i kontrast | nasycenie obnizone (ok. -15 do -20%), podniesione czernie (efekt "wyblaklej" filmowosci), kontrast sredni-niski | PROPOZYCJA REZYSERSKA; «Lekko wyblakła, filmowa.» (NOTA L25) |
| Faktura | **wyrazne ziarno filmowe, stale w calym W5 (F = 2 w P1, P2, P3 i P4; patrz sekcja 4.3 i tabela 4.4)**; miekkosc lekko wieksza niz w W1. Zroznicowanie sily ziarna miedzy epokami nie jest tu proponowane; gdyby wlasciciel je chcial, wymaga to zmiany F w sekcji 4.3 i przeliczenia tabeli 4.4 (T14, T15) | PROPOZYCJA REZYSERSKA; ziarno z OPIS L46 |
| Czego unikac | efektow "retro" (rysy, sepia, winiety); plynnego, cyfrowego wygladu; napisow w kadrze innych niz wskazane w SC | RZ-09 |
| Blok "look" (EN) | `warm-neutral faded film look, slightly lifted blacks, muted saturation, visible fine film grain, soft contrast; 16:9` | PROPOZYCJA REZYSERSKA |

### 3.6 W6 — Zero Day (montaz, chlodna stabilna kamera)

| Pole | Wartosc | Zrodlo / status |
|---|---|---|
| Opis w zrodlach | «kamera chłodna, stabilna, statyczna. Jakby przestała oddychać.» (NOTA L14); mapa: «Mapa świata. Pomarańczowa -- od brzegów ku środkowi.» (SC L1162); beaty: «Wszystko jest "już".» (BZD L19) | SC rzad 1; NOTA i BZD rzad 4 |
| Paleta (probki hex) | grafit `#3A4147`, pomarancz mapy `#E8832B`, czerwien punktow `#C21F26`, popiel `#8A9096`; mapa: «Pomarańczowy → czerwony, od brzegów ku centrum Europy i Azji.» (NTECH L103) | PROPOZYCJA REZYSERSKA; kierunek koloru: NTECH L103 |
| Swiatlo | kazdy kadr zachowuje swiatlo swojej lokacji, ale w jednym, wspolnym "chlodnym grade Zero Day" | PROPOZYCJA REZYSERSKA |
| Temperatura (IC / K) | regula: IC lokacji minus 2 (nie ponizej IC 0): np. ulice Warszawy 8 -> 6, PSE 7 -> 5, szpital 2 -> 0, hotel Oslo 1 -> 0; mapa swiata IC 2 | PROPOZYCJA REZYSERSKA |
| Nasycenie i kontrast | niskie, wyrownane; jedyny nasycony kolor = pomarancz i czerwien mapy i punktow | PROPOZYCJA REZYSERSKA |
| Faktura | czysta, stabilna, bez ziarna; bez "oddychania" kamery | NOTA L14 |
| Czego unikac | muzyki w warstwie klipu; ciecia na "efekty"; ujec trzymanych niejednakowo bez decyzji o rytmie (RZ-10) | RZ-10 |
| Blok "look" (EN) | `cold, flat, stable image, desaturated palette, static camera, no film grain; the only saturated colours are orange and red on the map; 16:9` | PROPOZYCJA REZYSERSKA |

### 3.7 W7 — Statek widmo (T+8, swit, stal i mgla)

| Pole | Wartosc | Zrodlo / status |
|---|---|---|
| Opis w zrodlach | «Reżysersko: bez muzyki. Tylko morze, wiatr i metal. Pokazujemy mało» (SC L1230); «Otwarte morze o świcie. Płaska, stalowa woda, mgła nad powierzchnią.» (SC L1235); «Tam, daleko, majaczą światła terminalu.» (SC L1255) | SC rzad 1 |
| Paleta (probki hex) | stal wody `#6F7C85`, mgla `#B8C2C8`, czern kadluba `#1D2328`, biel kopul zbiornikow `#E6EAEC`, swiatla terminalu `#F0B050` (tylko punkty na horyzoncie) | PROPOZYCJA REZYSERSKA; swiatla terminalu: SC L1255 |
| Swiatlo | swit, rozproszone, plaskie; brak cieplego slonca; jedyne cieplo = odlegle swiatla terminalu | PROPOZYCJA REZYSERSKA; paleta sc. 15 nie istnieje w materialach produkcyjnych (AN3 L644: «osobnej palety sc. 15») |
| Temperatura (IC / K) | IC 1 (ok. 7400 K) | PROPOZYCJA REZYSERSKA |
| Nasycenie i kontrast | bardzo niskie nasycenie (ok. -35%), kontrast miekki, mgla obniza kontrast w oddali | PROPOZYCJA REZYSERSKA |
| Faktura | czysta; ciezka, powolna; brak ziarna | PROPOZYCJA REZYSERSKA |
| Czego unikac | muzyki; dynamicznej kamery; pokazywania "akcji" | «to nie scena akcji, to obraz, który ma ciążyć» (SC L1231) |
| Blok "look" (EN) | `open sea at dawn, flat steel-grey water, low mist over the surface, almost no warm colour except faint distant port lights on the horizon, still and heavy mood, no music; 16:9` | PROPOZYCJA REZYSERSKA |


## 4. Skala ciepla IC i kontrasty przy cieciach

### 4.1 Skala IC (indeks ciepla) — PROPOZYCJA REZYSERSKA

Skala sluzy do jednego: zeby kazdy segment i kazde ciecie mialy liczbe, ktora mozna porownac, skontrolowac w gradingu i opisac slowami w prompcie. **Kotwica:** dla sceny 1 stare materialy podaja wygladowa temperature okolo 4800-5200 K: «Color temperature approximately 4800–5200 K — slightly golden,» (F1 L95; rzad 4, napisane dla Veo, ten sam kadr). Przyjmuje srodek zakresu jako IC 9 (ok. 5000 K); kazdy kolejny stopien w dol = o ok. 300 K chlodniej (PROPOZYCJA REZYSERSKA). "K" oznacza wyglad grade'u, nie ustawienie kamery ani parametr Klinga (sekcja 0, pkt 2).

| IC | Ok. K (wyglad) | Charakter | Uzyte w segmentach |
|---|---|---|---|
| 9 | 5000 | zloty plener poranny, najcieplejszy look serialu | sc. 1 |
| 8 | 5300 | plener dzienny w miescie, zloto stonowane | baza dla ulic Warszawy w sc. 14 (po odjeciu 2: IC 6) |
| 7 | 5600 | wnetrza dzienne teraznosci: neutralno-cieple | sc. 2, 5, 6, 9 |
| 6 | 5900 | cieplo "opada o kilka stopni" (NOTA L12) | sc. 10, 11 |
| 5 | 6200 | przeszlosc: cieple wnetrza (gabinet, mieszkanie) | P1 gabinet, P2 mieszkanie, P3 mieszkanie wieczorem |
| 4 | 6500 | przeszlosc: korytarze, laboratorium | P1 korytarz, P2 laboratorium, P3 korytarz i kuchnia nocna |
| 3 | 6800 | przeszlosc zimniejsza; szpital dzienny; studio TV czyste | P3 gabinet przy pakowaniu, P4; sc. 4; T-10, T-7 |
| 2 | 7100 | szpital wieczorny i nocny; studio TV brutalne; mieszkanie Very w Oslo | sc. 7, 8, 12, 13; T-5, T-1; poczatek sc. 14 (mapa swiata) |
| 1 | 7400 | laboratorium BSL-4; statek widmo | sc. 3, 15 |
| 0 | 7700 | granica skali; kadry koncowe Zero Day | koniec sc. 14 |

### 4.2 Ograniczenia ze scenariusza a skala

| Wymog | Cytat | Spelnienie w skali IC |
|---|---|---|
| Oslo teraznosc: zimne | «Barwa spada natychmiast: fluorescencja, czerń, biel.» (SC L262) | Oslo (sc. 3, 8): IC 1-2 |
| Przeszlosc: posrednia miedzy Oslo a dzisiejsza Warszawa | «Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa.» (SC L185) | W5: IC 3-5; Oslo max 2; W1 min 6 |
| Warszawa sc. 1: zlociste, nasycone | «Barwy: złociste, nasycone. To jest świat, który działa.» (SC L66) | sc. 1: IC 9 |
| Sc. 3 jako pierwsze zimne ujecie | «Pierwsze zimne ujęcie w całym odcinku.» (SC L261) | pierwszy segment z IC ≤ 2 w kolejnosci SC to sc. 3 (sc. 4 ma IC 3) |
| Tor A: «Ciepłe barwy.» | «Ciepłe barwy. Żyjące miasto. Ludzie, którzy jeszcze nie wiedzą.» (SC L13) | NIE w calosci: szpital (W2), media (W3) i Zero Day (W6) maja w skali IC 0-3 wg beatow i noty (RZ-20); pytanie V-06 |

### 4.3 Reguly zmiany temperatury i faktury przy cieciach — PROPOZYCJA REZYSERSKA

Wskaznik faktury **F**: 0 = czysta (bez ziarna), 1 = lekkie ziarno filmowe, 2 = wyrazne ziarno filmowe. Przypisanie: W1 = 1; W5 = 2; W2, W4, W6, W7 = 0; wstawki W3 = 0 z oddzielnym przepisem kompresji (sekcja 7).

| Regula | Tresc | Podstawa |
|---|---|---|
| R-T1 | Przejscie miedzy teraznoscia a przeszloscia musi byc **odczuwalne**: abs(ΔIC) ≥ 2 **albo** zmiana faktury abs(ΔF) ≥ 1 | «Każde przejście między teraźniejszością a przeszłością musi być odczuwalne — nie jako efekt specjalny, ale jako zmiana "temperatury" obrazu.» (PRZ L8) |
| R-T2 | **SMASH CUT** (ciecie z uderzeniem koloru i dzwieku) tylko przy abs(ΔIC) ≥ 4 i z uzasadnieniem fabularnym; w tej propozycji tylko przy pierwszym wejsciu w zimne Oslo (T03). Pozostale przeskoki abs(ΔIC) ≥ 4 pozostaja zwyklym CUT (pytanie V-02) | «Zmiana temperatury barwnej powinna być uderzająca.» (PRZ L27); «Pierwsze zimne ujęcie w całym odcinku.» (SC L261) |
| R-T3 | **DISSOLVE** tylko przy wejsciu w przeszlosc i tylko gdy laczy je motyw (osoba, spojrzenie, uczucie); dlugosc 1000-1500 ms (PROPOZYCJA); IC i F interpoluja liniowo przez czas przenikania | «Powolne przenikanie.» (PRZ L33); uzasadnienia: PRZ L34, L61-L62, L83-L84, L111-L112 |
| R-T4 | **Czern w E01 wystepuje w trzech miejscach ciecia** (SC: «Czarny ekran.» w L1211, L1224 i L1260; czwarty wpis SC L1179 «Telefon w ręce. Czarny ekran.» to ekran telefonu Karoliny, rekwizyt, nie ciecie): (a) **srodek sc. 14**, po ujeciu Karoliny ze swetrem i przed Aga w laboratorium (SC L1211, wpis IW-06); (b) **koniec sc. 14**, po Verze (SC L1224, T22); (c) **koniec odcinka**, po sc. 15 (SC L1260, T23). Typ proponowany: HARD CUT TO BLACK we wszystkich trzech (PROPOZYCJA). Czern (b) i (c) trwa co najmniej 3000 ms zanim wejdzie nastepny element (PROPOZYCJA zgodna z PRZ, ktory opisuje jedna czern po Verze); **czas czerni (a) nie ma w scenariuszu**: SC podaje tylko «Czarny ekran.» (L1211); rozpiska ma «Cięcie do czerni» i 2 s (ROZP L1471, L1475), a PRZ i BZD nie maja tego wpisu (RZ-27; BRAK DANYCH w rzedzie 1; sprawdzenie: decyzja V-03). Sc. 14 sklada sie wiec z dwoch czesci: czesc 1 SC L1157-L1210, czesc 2 SC L1213-L1223 (Aga w laboratorium, Vera w hotelu) | «Natychmiastowe cięcie w czerń.» (PRZ L168); «Cisza po cięciu: minimum 3 sekundy przed napisami.» (PRZ L169); «Czarny ekran.» (SC L1211, L1224, L1260) |
| R-T5 | Wewnatrz segmentu IC jest stale, poza zaplanowanymi zmianami lokacji (P1: korytarz 4 -> gabinet 5; P2: lab 4 -> mieszkanie 5; P3: korytarz 4 -> mieszkanie 5 -> kuchnia 4 -> gabinet 3) | PROPOZYCJA REZYSERSKA; SC: «Cięcie. Mieszkanie. Wieczór.» (SC L634) |
| R-T6 | W parze **match cut** roznica IC miedzy kadrami nie przekracza 1, jesli matchem ma byc ksztalt lub ruch; jesli przeskok jest wiekszy, kolor nie moze "zagluszyc" matchu (zachowac ten sam ksztalt, glowna osie i skale kadru) | PROPOZYCJA REZYSERSKA |
| R-T7 | **Kotwica koloru:** zolty (sweter, teczka, karteczka) pozostaje wyraznie nasycony takze w zimnych kadrach | «Żółty kolor łączy Karolinę (żółta teczka), Michała (żółty sweter) i Martę (teczka Piotra).» (INS L16); karteczka Very: SC L275 |
| R-T8 | W sc. 14 kazdy kadr bierze IC swojej lokacji i odejmuje 2 (nie nizej niz 0); mapa swiata ma IC 2 | PROPOZYCJA REZYSERSKA; «kamera chłodna, stabilna, statyczna.» (NOTA L14) |

### 4.4 Przeskoki temperatury na 22 przejsciach miedzy segmentami

Tabela liczona skryptem pomocniczym ze schematu "IC wyjscia segmentu A -> IC wejscia segmentu B" z sekcji 2.2. ΔIC = IC(B) − IC(A); przesuniecie K = ΔIC × 300 K z odwroconym znakiem opisu: wartosc ujemna = cieplej, dodatnia = chlodniej. Kolumna "R-T1" sprawdza regule odczuwalnosci dla przejsc miedzy teraznoscia a przeszloscia.

| ID | Przejscie (kolejnosc SC) | IC wyj. A -> wej. B | ΔIC | Przesuniecie K | F A -> B | R-T1 (teraznosc <-> przeszlosc) |
|---|---|---|---|---|---|---|
| T01 | sc. 1 -> sc. 2 | 9 -> 7 | -2 | +600 K (chlodniej) | 1 -> 1 | nie dotyczy |
| T02 | sc. 2 -> P1 | 7 -> 4 | -3 | +900 K (chlodniej) | 1 -> 2 | spelnione (abs(ΔIC)>=2 i abs(ΔF)>=1) |
| T03 | P1 -> sc. 3 | 5 -> 1 | -4 | +1200 K (chlodniej) | 2 -> 0 | spelnione (abs(ΔIC)>=2 i abs(ΔF)>=1) |
| T04 | sc. 3 -> sc. 4 | 1 -> 3 | +2 | -600 K (cieplej) | 0 -> 0 | nie dotyczy |
| T05 | sc. 4 -> T-10 | 3 -> 3 | 0 | 0 K | 0 -> 0 | nie dotyczy |
| T06 | T-10 -> sc. 5 | 3 -> 7 | +4 | -1200 K (cieplej) | 0 -> 1 | nie dotyczy |
| T07 | sc. 5 -> P2 | 7 -> 4 | -3 | +900 K (chlodniej) | 1 -> 2 | spelnione (abs(ΔIC)>=2 i abs(ΔF)>=1) |
| T08 | P2 -> sc. 6 | 5 -> 7 | +2 | -600 K (cieplej) | 2 -> 1 | spelnione (abs(ΔIC)>=2 i abs(ΔF)>=1) |
| T09 | sc. 6 -> T-7 | 7 -> 3 | -4 | +1200 K (chlodniej) | 1 -> 0 | nie dotyczy |
| T10 | T-7 -> P3 | 3 -> 4 | +1 | -300 K (cieplej) | 0 -> 2 | spelnione (abs(ΔF)>=1) |
| T11 | P3 -> sc. 7 | 3 -> 2 | -1 | +300 K (chlodniej) | 2 -> 0 | spelnione (abs(ΔF)>=1) |
| T12 | sc. 7 -> sc. 8 | 2 -> 2 | 0 | 0 K | 0 -> 0 | nie dotyczy |
| T13 | sc. 8 -> T-5 | 2 -> 2 | 0 | 0 K | 0 -> 0 | nie dotyczy |
| T14 | T-5 -> P4 | 2 -> 3 | +1 | -300 K (cieplej) | 0 -> 2 | spelnione (abs(ΔF)>=1) |
| T15 | P4 -> sc. 9 | 3 -> 7 | +4 | -1200 K (cieplej) | 2 -> 1 | spelnione (abs(ΔIC)>=2 i abs(ΔF)>=1) |
| T16 | sc. 9 -> sc. 10 | 7 -> 6 | -1 | +300 K (chlodniej) | 1 -> 1 | nie dotyczy |
| T17 | sc. 10 -> sc. 11 | 6 -> 6 | 0 | 0 K | 1 -> 1 | nie dotyczy |
| T18 | sc. 11 -> sc. 12 | 6 -> 2 | -4 | +1200 K (chlodniej) | 1 -> 0 | nie dotyczy |
| T19 | sc. 12 -> sc. 13 | 2 -> 2 | 0 | 0 K | 0 -> 0 | nie dotyczy |
| T20 | sc. 13 -> T-1 | 2 -> 2 | 0 | 0 K | 0 -> 0 | nie dotyczy |
| T21 | T-1 -> sc. 14 | 2 -> 2 | 0 | 0 K | 0 -> 0 | nie dotyczy |
| T22 | sc. 14 -> sc. 15 | 0 -> 1 | +1 | -300 K (cieplej) | 0 -> 0 | nie dotyczy |

Wnioski (liczone z tabeli): piec przejsc ma abs(ΔIC) = 4 (T03, T06, T09, T15, T18); wejscie w Oslo (T03) jest jedynym z nich, ktore ma w zrodlach uzasadnienie typu SMASH CUT (PRZ L25-L27, SC L261). Przejscia o abs(ΔIC) ≤ 1 w obrebie teraznosci (T05, T12, T13, T16, T17, T19, T20, T21, T22) opieraja sie na zmianie formatu, miejsca, dzwieku lub match cut, nie na kolorze. Trzy przejscia miedzy teraznoscia a przeszloscia maja abs(ΔIC) = 1 (T10, T11, T14) i spelniaja R-T1 dzieki zmianie faktury (F 0 <-> 2).

## 5. Jezyk kamery

### 5.1 Trzy tryby kamery (PROPOZYCJA REZYSERSKA; znaczenie z noty rezyserskiej)

| Tryb | Definicja robocza | Znaczenie narracyjne wg zrodel | Slowa do promptu (EN) |
|---|---|---|---|
| **R — reczna** | kamera "oddycha", lekko porusza sie z reki, blisko ludzi | «kamera blisko ludzi. Ręczna, lekko oddychająca.» (NOTA L10) | `gentle handheld` (jak w PR2 L428) |
| **S — stabilna** | ruch plynny i prowadzony (powolna panorama, najazd, sledzenie), bez drzenia | «Stabilna, profesjonalna — jakby ta sala miała własny rytm i kamera go szanuje.» (OPIS L22) | `smooth slow pan`, `smooth slow tracking shot` |
| **T — statyczna** | statyw, kadr nieruchomy | «kamera chłodna, stabilna, statyczna. Jakby przestała oddychać.» (NOTA L14) | `camera completely still on a tripod` (jak w PR2 L877) |

Czy Kling 4.0 wiernie realizuje te slowa: BRAK DANYCH w badaniach (jedyna deklaracja to «improves stability for large-scale motion, continuous action, and complex camera movements.» (R008 L47)); sprawdzenie: test kalibracyjny (sekcja 14, poz. 1). Zasada pracy: **jedno ciagle ujecie na klip, bez ciec wewnatrz klipu** (PR2 sek. 2, zasada Z10), bo zrodla rzedu 4 zglaszaja niechciane ciecia: «unwanted camera cuts» (R008 L49).

### 5.2 Ewolucja kamery przez odcinek (rzad 4; nie potwierdzona w SC)

Nota produkcyjna opisuje trzy fazy: «SCENY 1–6 (przed eskalacją):» kamera reczna i blisko (NOTA L10); «SCENY 7–11 (eskalacja):» «kamera zaczyna się odsuwać.» (NOTA L12); «SCENY 12–14 (Zero Day):» kamera chlodna, stabilna, statyczna (NOTA L14). To jest zasada przewodnia rezyserii (PROPOZYCJA do akceptacji, pytanie V-09), ale szczegolowe opisy scen jej nie trzymaja wprost: sc. 2 jest «Stabilna, profesjonalna» (OPIS L22), sc. 3 «Stativ, stabilna, chłodna.» (OPIS L34), a w sc. 14 rozpiska ma kadr sledzacy z reki (ROZP L1405). Rozbieznosci: RZ-07, RZ-08.

### 5.3 Jezyk kamery dla kazdego watku

| Watek | Tryb kamery | Plany i ruch | Wysokosc kamery | Obiektyw (ekw. 35 mm; PROPOZYCJA) | Zrodlo i uzasadnienie |
|---|---|---|---|---|---|
| W1 Warszawa dom, uczelnia, PSE | zgodnie z tabela 2.2: R tylko w sc. 1 (OPIS L10; insert i pusty murek: T) i w dialogu sc. 2 (reszta sc. 2: S); PSE: sc. 5 T, sc. 6 T, sc. 11 S (panorama); sc. 9 i sc. 10: T, bo rozpiska mowi «kamera statyczna» (ROZP L1063, L1114), a OPIS L10 opisuje wylacznie sc. 1 | bliskie plany twarzy i dloni; dialog w dwojce; insert statyczny; w sc. 5 kamera «trzyma jej twarz bez cięcia» (OPIS L66); w sc. 11 powolna panorama po pustej sali; sc. 9 i 10: statyczny szeroki, potem zblizony naprzemienny | poziom oczu; dla siedzacych 155-165 cm | wide 28-35; dialog 50; insert 85-100 (makro) | OPIS L10, L22, L66; ROZP L1063, L1114, L1168; F1 L318 («approximately 155–165 cm lens height») |
| W2 Szpital | S4: R dynamiczna, «Dynamiczna, podąża za Agą.» (OPIS L56); sc. 7, 12, 13: T | sc. 12: «Kamera przy łóżku, nie ponad nim. Na poziomie ich twarzy.» (OPIS L98); bliskie plany naprzemienne; kadr za szyba (sc. 7) | poziom oczu; sc. 12 na wysokosci twarzy lezacych i siedzacych | 35 (korytarz), 50 (dialog), 85 (insert monitora, dloni) | OPIS L56, L98; ROZP L1261 |
| W3 Media | T; kadr telewizyjny, studio statyczne | szeroki studio + sredni prezenterki; paski dodane w montazu; T-7: montaz kilku kadrow | poziom oczu prezenterki | 50-85 (efekt "telewizyjny", splaszczenie) | ROZP L408, L1335; PROPOZYCJA |
| W4 Oslo | T (lab); S8: R delikatny najazd i T | lab: szeroki «Kamera nieruchoma, statyczna.» (OPIS L32), potem zblizenia; mieszkanie: zblizony z najazdem, insert wydruku | poziom oczu; lab: lekko wyzej dla szerokiego planu | 28 (szeroki lab), 50, 100 (fiolka) | OPIS L32-L38; ROZP L888 |
| W5 Przeszlosc | zgodnie z tabela 2.2: P1 R «spokojniejsza» (OPIS L46); P2 R i T; P3 S i T; P4 T i powolny najazd | korytarz: sledzenie Very (S); dialogi naprzemiennie; P4: powolny najazd w labie nocnym | poziom oczu | 35-50, miekkosc wieksza niz w W1 | OPIS L46; ROZP L700, L1029 |
| W6 Zero Day | T, mechaniczny rytm: «Rytm mechaniczny, nie emocjonalny.» (OPIS L106) | montaz kadrow z roznych miejsc; kazdy kadr statyczny; mapa swiata z przesuwem (NTECH L105 «Kamera przesuwa się po mapie — nie stoi w miejscu.») | poziom oczu | 35-50 jednolicie | OPIS L106-L115; NTECH L105 |
| W7 Statek widmo | T, bardzo powolne | bardzo szeroki z gory; poklad; detal mostka; powrot na szeroko; «Pokazujemy mało» (SC L1230) i powoli | wysoko (UJECIE 1), potem poziom pokladu | 24 (szeroki z gory), 35 (poklad), 100-135 (detal mostka) | SC L1230-L1256 |

### 5.4 Slownik planow (nazwa polska, skrot, uzycie, slowa EN do promptu)

| Plan | Skrot | Uzycie w E01 | Slowa EN do promptu |
|---|---|---|---|
| Bardzo szeroki (z gory) | EWS | sc. 1 (tramwaj na Nowym Swiecie), sc. 15 ujecie 1 i 4 | `aerial extreme wide shot`, `very wide shot from above` |
| Szeroki | WS | sale PSE, lab, korytarze, pusty murek, ulice Warszawy | `wide shot`, `static wide shot` |
| Pelny | FS | sc. 1 ujecie 7 (odejscie), sc. 3 (Vera w boksie) | `full shot` |
| Sredni / dwojka | MS, 2S | rozmowy przy murku, sc. 2 dialog | `medium shot`, `medium two-shot` |
| Polzblizony | MCU | Marta przy konsoli: «plan półzbliżony, widać ręce na klawiaturze i twarz równocześnie» (OPIS L22) | `medium close-up` |
| Zblizenie | CU | twarze w kluczowych chwilach; twarz Marty w sc. 5 | `close-up` |
| Ekstremalne zblizenie / insert | ECU | sweter z dinozaurem, fiolka, przypis, dlonie | `extreme close-up insert`, `macro, shallow depth of field` (jak PR2 L503) |
| Zza ramienia | OTS | rozmowy w gabinecie (P1, P2) — PROPOZYCJA | `over-the-shoulder shot` |
| Subiektywny | POV | sc. 7: widok Pawla za szyba, sc. 6: spojrzenie na szafe | `point-of-view shot` |

### 5.5 Ruchy kamery (slownik)

| Ruch | Uzycie | Slowa EN | Zrodlo |
|---|---|---|---|
| Statyka | wszystkie insert, pusty murek, sc. 3, sc. 14 | `camera completely still` | PR2 L877; NOTA L14 |
| Zejscie z gory (descent) | sc. 1, ujecie 1 | `slow, smooth descent from high above down toward street level` | PR2 L375; ROZP L17 |
| Powolny najazd (push-in) | sc. 8, P4 lab nocny | `very slow push-in` | ROZP L888, L1029 |
| Powolne cofanie | sc. 1 ujecie 7 (idzie do budynku) | `handheld camera slowly pulling back` | PR2 L803 |
| Powolna panorama | sc. 11 sala PSE | `slow smooth pan across the room` | ROZP L1168 |
| Sledzenie | sc. 4 (Aga), P3 korytarz | `smooth tracking shot following her` | OPIS L56; ROZP L700 |
| Oddech reczny | sc. 1 (klipy z postaciami) oraz ujecia R wg tabeli 2.2 (dialog sc. 2, P1, P2, sc. 8; sc. 4 ma wlasny ruch «dynamiczny» i te slowa dla niej sa tylko punktem wyjscia); sc. 9 i sc. 10 NIE (tam T) | `gentle handheld, subtle natural breathing` | OPIS L10 (dotyczy sc. 1); F1 L320 («very light, organic handheld breathing») |

Wszystkie slowa EN sa PROPOZYCJA REZYSERSKA do wklejenia w prompt; zgodnosc modelu z kazdym z nich: BRAK DANYCH.

### 5.6 Kierunek ekranu i kontynuacja ruchu (reguly)

- **Strony postaci:** w sc. 1 Michal zawsze po lewej, Karolina po prawej, bez odbicia lustrzanego (PR2 sek. 2, zasada Z1); dla pozostalych scen strony ustala biblia postaci/ciaglosc (A03, B05), a ten przewodnik wymaga tylko, zeby kierunek byl staly w obrebie sceny.
- **Linia wzroku:** przy naprzemiennych zblizeniach oba kadry zachowuja ten sam kierunek patrzenia (np. rozmowa Agi z Joanna w sc. 13).
- **Kierunek ruchu przez ciecie:** postac wychodzaca z kadru w prawo wchodzi w nastepny kadr z lewej, jesli to ta sama akcja (PROPOZYCJA REZYSERSKA).
- **Oddech kamery miedzy ujeciami tej samej sceny:** trzy tryby (R, S, T) nie mieszaja sie wewnatrz jednej sceny, poza wyjatkami zaznaczonymi w tabeli 2.2 (kolumna "Tryb kamery" z dwoma trybami): sc. 1 (K01 schodzi z gory i przechodzi w reczna; K03 i K08 statyczne; insert i pusty murek T), sc. 2 (S; dialog R), sc. 8 (reczny najazd + statyka), P2 (R i T), P3 (S i T), P4 (T i powolny najazd). W pozostalych segmentach jeden tryb na segment.


## 6. Kadry bez postaci i przejscia

Wymog ECHO-041: pakiet ma zachowac «ujecia otwierajace i ustanawiajace miejsce (establishing)» oraz przejscia, ktore nadaja filmowi realny wyglad (ECHO L47). W tym pliku: 6.1 definicja i zasady wykonania w Klingu, 6.2 slownik ujec bez postaci (szesc typow), 6.3 katalog konkretnych kadrow dla E01, 6.4 rytm uzycia w kazdym watku, 6.5 biblioteka przejsc wizualnych z zasadami (zmiana temperatury barwnej, match cut), 6.6 mapa przejsc (24 wpisy miedzy segmentami + 6 wpisow wewnatrz segmentow IW-01...IW-06: 5 ciec w blokach P2-P4 i czern srodkowa sc. 14), 6.7 match cuty i rymy wizualne. Elementy spoza scenariusza maja oznaczenie [PROP] = PROPOZYCJA REZYSERSKA; [SC] = jest w scenariuszu; [R4] = jest tylko w materialach produkcyjnych. Slownik planow i ruchow kamery z sekcji 5.4-5.5 jest tu rozszerzony o kadry bez postaci (6.2) i o rytm ich uzycia w kazdym watku (6.4).

### 6.1 Definicja i zasady wykonania w Klingu

**Kadr bez postaci** = kadr, w ktorym nie ma zadnej postaci nazwanej ani wazniej dla fabuly; dopuszczeni sa statysci w tle, ktorych twarze nie sa w ostrosci ("tlum bez twarzy", ECHO-041). Kadr z czescia ciala postaci (dlonie, sweter) to **detal** i jest oznaczony w tabeli.

Zasady wykonania wspolne dla wszystkich kadrow bez postaci (z zatwierdzonych badan, bez wnioskow z pamieci):
1. **Bez Elements postaci.** Kadr bez postaci generuje sie bez Elements (nie ma czego utrzymywac); do obiektow (sweter, teczka) mozna uzyc obrazu referencyjnego, bo Elements i `refer_image` obejmuja takze obiekty: «Obrazy referencyjne postaci/obiektow (spojnosc)» (R003 L50).
2. **Dwa tryby:** `text_to_video` (kadr od zera) albo `image_to_video` z `first_frame` = plansza pustej lokacji (kadr po wyjsciu postaci, ciaglosc tla); `last_frame` do zamkniecia kompozycji jest tylko w 4.0, nie w Flash (R003 L49). Wzor uzycia: pusty murek z `first_frame` (PR2 sek. 3, wiersz REF_MUREK_PUSTY, L123).
3. **Minimum 3 s klipu** (R003 L54): kadry krotsze (insert 1-2 s) generuje sie jako 3 s i tnie w montazu.
4. **Ruch kamery:** slowami w prompcie (sekcja 5.5); statyka dla inserow i pustych kadrow. Zgodnosc modelu: BRAK DANYCH.
5. **Tlumy bez twarzy:** czy Kling 4.0 utrzyma nieostre, anonimowe twarze statystow — BRAK DANYCH (badania nie testowaly); do sprawdzenia w tescie kalibracyjnym (sekcja 14, poz. 1).
6. **Teksty w kadrze** (napisy, ekrany, paski, przypisy): nie generowac; dodawac w montazu (czytelnosc tekstu w obrazie Klinga: BRAK DANYCH, sekcja 1).
7. **Dzwiek:** ambient lokacji z promptu; w kazdym prompcie «no background music» (R002 L26); calego audio wylaczyc sie nie da (R002 L26).

### 6.2 Slownik ujec bez postaci (6 typow)

| Typ | Definicja | Funkcja narracyjna | Kiedy uzywac | Kiedy nie | Wykonanie w Klingu | Dzwiek |
|---|---|---|---|---|---|---|
| **1. Establishing** (ustanawiajacy miejsce) | szeroki kadr pokazujacy miejsce i skale, zanim wejda postacie | miejsce, skala, czas | na poczatku sekwencji w nowym miejscu (sc. 1, 2, 3; studio T-10; sc. 11; sc. 15) | powtarzany w tej samej scenie; gdy miejsce jest juz znane | `text_to_video`, 5-12 s, ruch: zejscie z gory, powolna panorama albo statyka | ambient miejsca; bez muzyki |
| **2. Detal / insert** | zblizenie rekwizytu lub ekranu | kotwica pamieci: widz zapamietuje przedmiot (teczka, sweter, fiolka) | gdy rekwizyt niesie fabule (INS L4: «Każdy z poniższych jest obowiązkowy») | gdy detal nic nie znaczy; gdy zbliza twarz w miejsce detalu | `image_to_video` z `first_frame` = zdjecie rekwizytu lub Omni z referencja obiektu; makro, plytka glebia; 3 s (minimum) | cisza lub dzwiek rekwizytu (wibracja, beep) |
| **3. Przejsciowy** | ulica, drzwi, okno, korytarz, ekran miedzy scenami | oddech miedzy miejscami i czasami; laczy sekwencje | na ciecie miedzy scenami w roznych lokacjach, gdy sam CUT jest zbyt gwaltowny lub brak motywu | gdy lepszy jest match cut albo twardy CUT; nigdy dwa pod rzad | `text_to_video` lub `image_to_video`; `last_frame` komponowany pod pierwszy kadr nastepnej sceny; 3-5 s | dzwiek nastepnej sceny wchodzi wczesniej (J-cut) |
| **4. Pusty kadr po wyjsciu** | ta sama lokacja, w ktorej przed chwila byly postacie | czas, pustka, «Świat trwa» | po wyjsciu postaci z waznej sceny: «Kamera zostaje na pustym murku przez chwilę.» (SC L122) | po kazdym wyjsciu (rozwadnia efekt) | `image_to_video`, `first_frame` = plansza tej samej lokacji bez ludzi, statyw, 3-5 s | ambient trwa; dzwieki postaci ucichly |
| **5. Atmosfera / tlo** | miasto, pogoda, tramwaj, tlum bez twarzy, ekran telewizora | zywosc swiata (W1) albo pustka swiata (W6, W7) | przy otwarciu odcinka lub sekwencji; w montazu Zero Day | w scenach dialogowych torow przeszlosci | `text_to_video`, 4-10 s, kamera statyczna lub powolna | ambient miasta, gwar bez zrozumialych slow |
| **6. Przebitka (cutaway)** | krotki kadr obiektu, na ktory patrzy postac, wstawiony w scene | spojrzenie postaci -> obiekt; maskuje ciecie | gdy postac patrzy na obiekt: «Kamera podąża za jej wzrokiem» (OPIS L82) | bez motywacji spojrzenia | `image_to_video`, `first_frame` = plansza obiektu; 3 s; zgodnosc linii wzroku z kadrem sceny | dzwiek sceny trwa (L-cut) |

### 6.3 Katalog kadrow bez postaci dla E01

Kolumny: ID | typ (numer ze slownika 6.2) | segment i miejsce uzycia (zrodlo) | opis kadru do promptu (EN, bez tekstu i bez muzyki) | rola narracyjna | status | wykonanie w Klingu | dzwiek. Katalog nie rozpisuje ujec scen poza Scena 1; dla Sceny 1 szczegoly czasowe sa w sekcji 8 i w PR2 (sek. 4.1), a dodatkowe propozycje dla Sceny 1 zbierze B07.

| ID | Typ | Segment i miejsce uzycia (zrodlo) | Opis do promptu (EN) | Rola narracyjna | Status | Wykonanie w Klingu | Dzwiek |
|---|---|---|---|---|---|---|---|
| KBP-01 | 1 establishing | sc. 1, ujecie 1 (SC L68; OPIS L8; ROZP L16-L21; PR2 K01, sek. 5.1) | `aerial wide shot of Nowy Swiat in Warsaw on a warm morning, a yellow tram on the street, small figures on the pavement, slowly descending to street level` | miejsce, zywy swiat, czas | [SC] | `text_to_video`, 9 s wg PR2; zejscie z gory przechodzace w reczna | gwar miasta, tramwaj, dzwonek roweru (PR2 sek. 4.3, E004-E018) |
| KBP-02 | 4 pusty po wyjsciu | sc. 1, ujecie 8 (SC L122; OPIS L14; ROZP L101-L109; PR2 K08) | `static wide shot of an empty low grey stone wall in front of a university building, a tram passes behind it, a woman walks by, nobody looks at the wall` | czas, «Świat trwa» | [SC] | `image_to_video`, `first_frame` = plansza pustego murku; statyw; 5 s | ambient, tramwaj w 2. sekundzie (ROZP L104) |
| KBP-03 | 2 detal | sc. 1, ujecie 3 (SC L73; INS L24; ROZP L38-L45; PR2 K03) | `extreme close-up of a bright yellow knitted sweater with one printed dinosaur wearing glasses, macro, shallow depth of field` | kotwica: sweter = Michal | [SC] | Omni z referencja swetra (`refer_image`) albo `image_to_video`; 3 s (INS L24 mowi 2 s: RZ-22) | cichy ambient, bez rozmowy |
| KBP-04 | 1 establishing | sc. 2, ujecie 1 (SC L131-L132; OPIS L20; ROZP L124-L132) | `wide shot of a huge power-grid control room, rows of workstations, a giant wall display with a map of Poland in calm green` | skala infrastruktury; normalnosc | [SC]; wariant bez Marty w pierwszych sekundach: [PROP] | `text_to_video`; powolna panorama (ROZP L125); statysci bez twarzy w ostrosci | hum sali, klawisze, rozmowy (DZW L19) |
| KBP-05 | 2 detal (ekran) | sc. 2 (SC L131-L132; INS L67) | `close-up of a large wall display showing a map of a power grid, every point green` | pierwszy z czterech stanow mapy: punkt odniesienia | [SC] + [R4] | stan mapy jako grafika w montazu (RZ-12, RZ-13); w klipie plansza bez tekstu | hum |
| KBP-06 | 2 detal | sc. 2 (SC L154-L156; INS L12; OPIS L24) | `macro shot of a hard-cover yellow folder lying flat on a desk, half covered with papers, a coffee cup beside it` | kotwica: teczka | [SC] | `image_to_video`, `first_frame` = zdjecie teczki; statyka; 3 s (INS L12, OPIS L24: 1-2 s, ciete w montazu) | cisza biurowa |
| KBP-07 | 6 przebitka | sc. 6 (SC L582-L583; OPIS L82; INS L13) | `static shot of a closed office cabinet door in the corner of a control room` | spojrzenie postaci -> obiekt; teczka jako sekret | [SC] spojrzenie na szafe + [R4] insert | `image_to_video`, `first_frame` = plansza szafy (ta sama szafa w tle w kazdej scenie PSE: NTECH L39); 3 s | cisza 3 s po kwestii «Tak. Pewnie zakłócenia.» (DZW L62) |
| KBP-08 | 1 establishing | sc. 3 (SC L265-L266; OPIS L32; ROZP L263-L270; BS3 beat 0) | `static wide shot of a sterile BSL-4 laboratory, cold even fluorescent light, white tiles and stainless steel, laminar-flow cabinets, a security camera clearly visible in a corner` | miejsce, skala, chlod | [R4]; SC podaje boks i kombinezon | `text_to_video`, statyw; kamera przemyslowa widoczna wczesnie (NTECH L17); 5-7 s | szum wentylacji (SC L263) |
| KBP-09 | 2 detal | sc. 3 (SC L275; NTECH L14, L17) | `close-up of a ceiling-corner industrial security camera with a small red recording light` | zapowiedz gestu zaslaniania | [R4] (wide z kamera) / [PROP] (close-up) | `text_to_video` lub `image_to_video`; statyka; 3 s | szum wentylacji |
| KBP-10 | 2 detal | sc. 3 (SC L266; INS L36; OPIS L34) | `close-up of a small vial of clear colourless liquid on the work surface of a laminar-flow cabinet` | kotwica: fiolka | [SC] | `image_to_video`, makro; 3 s (INS L36) | wentylacja; «Bez muzyki» (INS L36) |
| KBP-11 | 2 detal | sc. 3 (SC L272-L273; ROZP L282-L289) | `static close-up of a wall with a hand-drawn growth curve among printed lab charts` | odslona: krzywa i «Adam» | [SC] | napis «Adam»: czytelnosc BRAK DANYCH (AN3 L694), napis dodawany w montazu lub z przygotowanego `first_frame`; 3-4 s | wentylacja |
| KBP-12 | 2 detal | sc. 3 (SC L275-L276; INS L47) | `close-up of the corner security camera with a small yellow sticky note covering its lens` | gest zaplanowany; kamera «ślepa» | [R4] | `image_to_video`, `first_frame` = zdjecie kamery z karteczka; zolta karteczka = kotwica koloru (R-T7); 3 s | szelest karteczki (DZW L60) |
| KBP-13 | 4 pusty po wyjsciu | sc. 3 (SC L286-L287; OPIS L38; ROZP L313-L320; INS L37) | `static wide shot of an empty laminar-flow cabinet, the vial on the work surface is empty` | «Coś zostało zrobione.»; czas | [SC] | `image_to_video`, `first_frame` = plansza pustego boksu; statyka; 4-5 s (OPIS L38: «kilka sekund dłużej niż potrzeba») | wentylacja; cisza |
| KBP-14 | 5 atmosfera | T-7 (SC L597-L598; ROZP L665-L672) | `wide shot of a long calm queue outside a hospital entrance, ordinary people, faces not in focus` oraz `wide shot of a long queue outside a pharmacy` | zarzadzany niepokoj; tlum bez twarzy | [SC] | `text_to_video`, 2 kadry po ok. 4 s (ROZP L666); statyka; zachowanie nieostrych twarzy: BRAK DANYCH | gwar, kroki; bez zrozumialych slow |
| KBP-15 | 2 detal (ekran) | T-7, T-5, sc. 10 (SC L600-L603, L852-L857, L984-L989; INS L56-L57) | `close-up of a smartphone lying on a surface, screen glowing, message bubble shapes without readable text` | kolejne stopnie milczenia Michala | [SC] telefon i wiadomosci + [R4] insert | teksty i godziny (18:23, 09:47) jako grafika w montazu; w klipie sam telefon; 3 s | wibracja, sygnal, poczta glosowa |
| KBP-16 | 2 detal (ekran) | sc. 8 (SC L812-L819, L823-L826; ROZP L896-L915) | `close-up of a laptop screen showing a news portal page, a stack of printouts beside it` oraz `close-up of a smartphone with a contact photo on screen` | Vera wie | [SC] | teksty (naglowek portalu, nazwisko autora, kontakt «Aga») jako grafika w montazu; w klipie nieczytelna typografia; 3 s | cisza (DZW L30) |
| KBP-17 | 3 przejsciowy | sc. 8 (SC L831; ROZP L917-L923) | `static wide shot out of a window onto a calm city at night, quiet street lights` | Oslo «spokojne, nieświadome» | [SC] widok z okna; wariant bez Very: [PROP] | `text_to_video`; statyka; 5 s | cisza; deszcz wg DZW L80, ale SC L831 deszczu nie wspomina |
| KBP-18 | 2 detal (ekran) | P4 (SC L876-L889; INS L77-L80; ROZP L988-L1006) | `close-up of a laptop screen showing a scientific journal article page, a tiny footnote at the bottom of the page` | przyczyna wszystkiego: przypis | [SC] | tytul (SC L877-L878) i przypis (SC L889) jako grafika w montazu (RZ-17: tresc przypisu); w klipie rozmyty tekst; 3-4 s | brak (cisza lab) |
| KBP-19 | 3 przejsciowy / 5 atmosfera | P4 (SC L898-L899; ROZP L1017-L1026) | `static wide shot of a rain-streaked window looking out at the city of Oslo in the rain` | zaloba, czas: «Jej okno.» | [SC] | `text_to_video`; statyka; 5 s | deszcz |
| KBP-20 | 2 detal | P4 (SC L918-L921; ROZP L1039-L1046) | `static close-up of a whiteboard with a single handwritten word` | «Kamera zostaje na tym słowie.» | [SC] | slowo «Adam»: czytelnosc BRAK DANYCH; `first_frame` z przygotowana plansza slowa albo montaz; 3-4 s | cisza lab, klawiatura |
| KBP-21 | 2 detal | P2 (SC L438; OPIS L72) | `close-up of a blackboard covered with equations in two different handwriting colours` | wspolna praca; «Dwa kolory pisma» | [SC] | `image_to_video`, `first_frame` = plansza tablicy; 3 s; swiatlo P2: BRAK DANYCH w BP2 L14 | cisza lab wieczorem |
| KBP-22 | 2 detal | P2 (SC L498) | `static shot of an empty child's high chair against a small kitchen wall` | czas, rodzina; dziecko poza kadrem | [SC] | `image_to_video`, `first_frame` = plansza kuchni; 3 s | zabawa dziecka slychac z pokoju (SC L499) |
| KBP-23 | 2 detal | P3 (SC L759-L760) | `close-up of two cardboard boxes and one suitcase on an office desk, half packed` | «życie» spakowane | [PROP] (z SC L759-L760) | `image_to_video`; 3 s | cisza zimnego gabinetu |
| KBP-24 | 6 przebitka | sc. 9 (SC L969-L970) | `close-up of a full untouched plate of food on a table, a fork beside it` | czas stoi, Karolina nie je | [PROP] (z SC L969-L970) | `image_to_video`; 3 s | telewizor w tle (SC L972) |
| KBP-25 | 5 atmosfera (ekran) | sc. 9 (SC L930-L932; ROZP L1062-L1069) | `wide shot of a television set in a living room showing a news programme, the bottom strip empty` | swiat przez telewizor | [SC] | pasek tekstu w montazu (SC L932); statyka | glos telewizora (diegetic: DZW L33) |
| KBP-26 | 2 detal | sc. 10 (SC L993-L994; INS L25; ROZP L1133-L1141) | `static wide shot with a bright yellow dinosaur sweater left on a chair in the corner of a room` | Michal wiadomo | [SC]; krzeslo czy fotel: RZ-15 | `image_to_video`, `first_frame` = plansza pokoju ze swetrem; statyka; 3 s (INS L25) | okno, odlegly swiat (DZW L64) |
| KBP-27 | 5 atmosfera / 6 przebitka | sc. 10 (SC L1002) | `still shot of a window with an ordinary sky, soft distant sounds of the city` | normalny swiat nie wie | [SC] «Okno. Niebo.» | `text_to_video`; statyka; 4 s | odlegly ruch, ptak (DZW L64) |
| KBP-28 | 1 establishing / 5 atmosfera | sc. 11 (SC L1009; NTECH L36; ROZP L1167-L1175) | `wide shot of a power-grid control room, most workstations occupied, two empty chairs, abandoned coffee cups, slow pan` | «Puste krzesła mówią same za siebie.» | [SC] dwa miejsca (RZ-14) | `text_to_video`; powolna panorama; 5-7 s | hum glosniejszy bez ludzkich glosow (DZW L74) |
| KBP-29 | 2 detal (ekran) | sc. 11 (SC L1042; INS L69-L70) | `close-up of the wall map of the power grid with more orange points than before` | wykres katastrofy | [SC] | stan mapy w montazu (RZ-13); 3 s | hum |
| KBP-30 | 2 detal | sc. 12 (OPIS L96; ROZP L1224-L1231) | `extreme close-up of a heart monitor showing a steady rhythm` | metronom sceny | [R4] | `text_to_video`; statyka; 3-5 s; zatrzymania (flatline) nie pokazujemy (NTECH L75) | beep jako metronom (DZW L66) |
| KBP-31 | 2 detal (rece) | sc. 12 (SC L1102; INS L90; OPIS L100) | `static close-up of two clasped hands on a hospital bed sheet, no faces in frame` | jedyna fizyczna czulosc | [SC] + [R4] | czesc ciala postaci: ciaglosc skory i rekawa albo przez `first_frame` z klatki sceny (I2V 4.0, bez Elements), albo przez Elements (Omni 4.0); oba naraz w jednym zadaniu: BRAK DANYCH (BD-13, V-19); 4 s (INS L90) | beep monitora |
| KBP-32 | 4 pusty po wyjsciu | sc. 13 (SC L1133-L1137) | `static wide shot of an empty hospital corridor at dawn after the doctor has left the frame` | «Nie odwraca się.»; czas | [PROP] (z SC L1136) | `image_to_video`, `first_frame` = plansza korytarza; statyka; 3 s | kroki cichna |
| KBP-33 | 5 atmosfera | sc. 14 (SC L1169; ROZP L1386-L1393; BZD beat 3) | `static wide shot of an empty city street, one dog running across the road, no people, no tram` | miasto bez ruchu | [SC] | `text_to_video`; statyka; 4-7 s (dlugosc ujec Zero Day: RZ-10) | cisza, daleki alarm |
| KBP-34 | 5 atmosfera / 2 detal (grafika) | sc. 14 (SC L1162-L1164; NTECH L99-L105; ROZP L1368-L1375) | `wide shot of a world map with orange colour spreading from the edges toward the centre, first red points appearing` | skala katastrofy | [SC] | mapa jako grafika w montazu: «Nie animacja CGI — raczej prosta mapa z nałożonymi punktami (mogą być realizowane jako practical lub w postprodukcji).» (NTECH L101); w Klingu: BRAK DANYCH | syreny odlegle przy punktach (SC L1163-L1164) |
| KBP-35 | 2 detal (ekran) | sc. 14 (SC L1187-L1188) | `close-up of a space-agency control console, a blinking screen without readable text` | Ares IV jako nieobecnosc | [SC] ekran; kadr bez operatorki: [PROP] | napis «ARES IV -- SIGNAL INTERRUPTED.» w montazu; 3 s | cichy sygnal |
| KBP-36 | 5 atmosfera | sc. 14 (SC L1171-L1173; NTECH L36; ROZP L1395-L1402) | `wide shot of a mostly empty control room, abandoned coffee cups, one overturned chair, two small figures at far consoles with faces out of focus` | opuszczenie | [SC] w czesci (puste stanowiska, kubki, krzeslo: SC L1172-L1173); w SC i ROZP w kadrze jest tez Marta: «Centrum PSE. Marta i dwie kobiety przy konsolach.» (SC L1171) i «Marta i dwie kobiety» (ROZP UJECIE 4), czyli postac nazwana, wiec wersja z Marta NIE jest kadrem bez postaci; wersja tego wpisu (bez Marty, dwie kobiety jako statystki w oddali): [PROP], jak wariant bez Marty w KBP-04; kadr z Marta (Elements) nalezy do ujecia z postaciami (A08/B01) | `text_to_video`; statyka; 4-7 s; bez Elements postaci | hum |
| KBP-37 | 2 detal / 4 pusty | sc. 14 (SC L1179-L1182, L1208-L1210; ROZP L1462) | `still shot of a bright yellow dinosaur sweater lying on an armchair in a dim room` | strata widoczna | [SC]; fotel: RZ-15 | `image_to_video`, `first_frame` = plansza pokoju z sc. 10 (ROZP L1462: «Plan statyczny, identyczny kadr jak ujęcie 6»); IC pokoju minus 2; 4-5 s | cisza |
| KBP-38 | 1 establishing | sc. 15, ujecie 1 (SC L1234-L1238) | `very wide aerial shot of a huge LNG tanker with four white dome tanks sailing steadily over flat steel-grey water at dawn, mist over the surface, a lazy wake, an empty deck` | groza = nieobecnosc | [SC] | `text_to_video`; bardzo powolny ruch lub statyka; 10-20 s (SC L1226: sc. 15 «ok. 1,5 min») | morze, wiatr, metal; bez muzyki (SC L1230) |
| KBP-39 | 2 detal | sc. 15, ujecie 3 (SC L1247-L1251) | `close-up of a ship bridge console: a red lamp blinking, a navigation display with a course line, nobody present` | «Nikt tego nie czyta.» | [SC] | nazwa portu na ekranie: tekst w montazu; 5-8 s | trzeszczacy metal |
| KBP-40 | 4 pusty po wyjsciu / 1 establishing | sc. 15, ujecie 4 (SC L1253-L1256) | `very wide shot: the tanker leaves the frame heading for a thin line of land, distant terminal lights on the horizon` | cisza trzyma; koniec odcinka | [SC] | `text_to_video` lub `image_to_video`; 10-20 s | mewy, woda, metal |

Uwagi do katalogu:
- Ujecie 2 sc. 15 (poklad, nieruchome postacie, SC L1240-L1245) jest kadrem z postaciami i nie wchodzi do katalogu; wymaga sprawdzenia filtrow tresci (AN3 L723-L725; pytanie V-12).
- Ujecia bez wpisu: sc. 4 (jedyny kadr bez postaci w zrodlach to zblizenie wysypki pacjenta, czyli ciala; filtry tresci: pytanie V-12), sc. 7 (kadr za szyba zawiera Pawla i Age), T-10 i T-1 (kadry studia zawieraja prezenterke).
- Liczba wpisow: 40 (KBP-01...KBP-40); wedlug glownego statusu wiersza: [SC] 33, [R4] 4, [PROP] 3; wiersze, w ktorych [PROP] wystepuje w kolumnie Status (takze obok [SC]): 7.
- Podzial po watkach (liczony po segmencie): W1 = KBP-01...KBP-07, KBP-24...KBP-29 (13); W4 = KBP-08...KBP-13, KBP-16, KBP-17 (8); W3 = KBP-14, KBP-15 (2); W5 = KBP-18...KBP-23 (6); W2 = KBP-30...KBP-32 (3); W6 = KBP-33...KBP-37 (5); W7 = KBP-38...KBP-40 (3). Razem 40.

### 6.4 Rytm uzycia kadrow bez postaci w kazdym watku (PROPOZYCJA REZYSERSKA)

Miara odniesienia: w Scenie 1 wg PR2 (sek. 4.1) kadry bez postaci to K01 (9 s) i K08 (5 s), czyli 14 s z 75 s = 18,7% czasu i 1,6 kadru na minute; razem z insertem swetra K03 (3 s) 17 s = 22,7% i 2,4 kadru na minute. Wzor liczbowy: kadrow na minute = 60 x udzial czasu / dlugosc kadru. Wartosci ponizej sa PROPOZYCJA do akceptacji (pytanie V-11), a nie wynikaja z jednego zrodla.

| Watek | Rola kadrow bez postaci | Typy dominujace (ze slownika 6.2) | Udzial czasu | Dlugosc kadru | Kadrow na minute (wzor) | Zrodlo i uzasadnienie |
|---|---|---|---|---|---|---|
| W1 Warszawa dom, uczelnia, PSE | otwarcie sekwencji i oddech po scenie | 1 establishing, 2 detal, 4 pusty po wyjsciu | 15-20% | 3-5 s | 1,8-4,0 | sc. 1 mierzone w PR2 (patrz wyzej); najwyzej 1 establishing i 1 pusty kadr na scene; OPIS L8, L14 |
| W2 Szpital | metronom i pamiec: monitor, dlonie; pusty korytarz po wyjsciu Agi | 2 detal, 4 pusty po wyjsciu | 5-10% | 2-4 s | 0,8-3,0 | szpital jest zywy: «Szpital działa pełną parą. Hałas, ruch.» (SC L296), wiec malo pustych kadrow |
| W3 Media: wstawki TV | studio, ekran, kolejki | 1 establishing, 5 atmosfera, 2 detal (ekran) | 10-15% | 2-4 s | 1,5-4,5 | wstawki sa krotkie (0,75-1 min wg SC); kolejki: «dwa ujęcia po 4s» (ROZP L666) |
| W4 Oslo | dluga statyka, pustka laboratorium | 1 establishing, 2 detal, 4 pusty po wyjsciu | 20-30% | 4-8 s | 1,5-4,5 | «Kamera zostaje przy pustym boksie.» (SC L286); «kilka sekund dłużej niż potrzeba» (OPIS L38) |
| W5 Przeszlosc | tylko znaczace inserty: tablica, przypis, okno | 2 detal, 3 przejsciowy | 5-10% | 2-4 s | 0,8-3,0 | «Pełne sceny z historii Very i Dąbrowskiego -- nie przebitki,» (SC L19): kadrow bez postaci ma byc malo |
| W6 Zero Day | puste miejsca jako rytm montazu: ulice, mapy, PSE | 5 atmosfera, 2 detal (grafika) | 20-30% | 3-7 s | 1,7-6,0 | «Ulice Warszawy. Puste. Jeden pies bez smyczy.» (SC L1169); dlugosc kadru sporna (RZ-10: 3-4 s, 5 s, ok. 7 s) |
| W7 Statek widmo | obraz, ktory ma ciazyc | 1 establishing, 2 detal, 4 pusty po wyjsciu | 70-80% | 10-25 s | 1,7-4,8 | 3 z 4 ujec sc. 15 bez zywej postaci (SC L1234-L1256); ujecie 2 pokazuje ciala |

Wzor: kadrow na minute (min) = 60 x najmniejszy udzial / najdluzsza dlugosc kadru; (max) = 60 x najwiekszy udzial / najkrotsza dlugosc kadru. Pomiar sc. 1 wg PR2: 1,6 kadru na minute (K01 i K08) oraz 2,4 z insertem K03. Zakres W1 (1,8-4,0) obejmuje wariant z insertem; sama para K01 i K08 jest nieco ponizej dolnej granicy, bo sc. 1 ma w 75 s tylko jeden establishing i jeden pusty kadr.

Zasady rytmu (PROPOZYCJA REZYSERSKA):
- Rytm ma wynikac z miejsca w fabule: kadry bez postaci pojawiaja sie na granicach sekwencji i po waznych zdarzeniach, nie w srodku dialogu.
- Po kazdym kadrze bez postaci wraca sie do postaci w ciagu 3-5 s, chyba ze to Oslo, Zero Day albo sc. 15 (tam dluzsze wstrzymania sa sednem).
- Dwa kadry bez postaci nie wystepuja bezposrednio po sobie, poza W6 i W7.
- W torze przeszlosci (W5) kadry bez postaci nie przerywaja rozmowy.




### 6.5 Biblioteka przejsc wizualnych z zasadami

Typy zgodne z ECHO-041 pkt 2 (CUT, SMASH CUT, DISSOLVE, HARD CUT TO BLACK, match cut, mosty dzwiekowe L/J). **Zatwierdzone badania nie opisuja zadnej funkcji przejsc w Klingu 4.0 (BRAK DANYCH, sekcja 1): przejscia wykonuje montaz (D01); od Klinga wymaga sie tylko klatek granicznych i zakladek.**

| Typ | Definicja | Zasada uzycia | Kiedy nie | Wykonanie | Dzwiek | Zrodlo w E01 |
|---|---|---|---|---|---|---|
| **CUT** | twarde ciecie bez efektu | domyslne przejscie; stosowane tez przy powrocie z przeszlosci | gdy miedzy kadrami jest motyw do match cut lub potrzebny skok koloru | montaz; w obrebie sceny tryb ciaglosci klatek: `last_frame` klipu A -> `first_frame` klipu B (R003 L49; to funkcja I2V 4.0 bez Elements; przy postaciach BD-13) | dzwiek B wchodzi w klatce ciecia lub z mostem | «Cięcie twarde — bez ceremonii.» (PRZ L42) |
| **SMASH CUT** | ciecie z natychmiastowym skokiem koloru i dzwieku | tylko przy abs(ΔIC) ≥ 4 i z uzasadnieniem fabularnym (R-T2); tu: pierwsze wejscie w Oslo | przy kazdym duzym skoku koloru; dwa pod rzad | montaz, zero ms nakladki; pierwsza klatka B z planszy referencyjnej w docelowym IC (`first_frame`, R003 L49), zeby look byl natychmiast pelny | dzwiek A ucina sie w klatce ciecia, dzwiek B wchodzi w tej samej klatce | «Zmiana temperatury barwnej powinna być uderzająca.» (PRZ L27) |
| **DISSOLVE** | przenikanie dwoch kadrow | przy wejsciu w przeszlosc, gdy laczy je motyw; 1000-1500 ms (PROPOZYCJA); IC i F interpoluja liniowo | gdy brak motywu laczacego; przy powrocie do teraznosci (PRZ uzywa tam CUT) | montaz; **zakladki +1 s** na obu klipach (calkowite sekundy: R003 L54) | crossfade ambientow na czas przenikania | «Powolne przenikanie.» (PRZ L33) |
| **HARD CUT TO BLACK** | natychmiastowe ciecie w czern | trzy miejsca wg SC: srodek sc. 14 (SC L1211, IW-06), koniec sc. 14 (SC L1224, T22) i koniec odcinka (SC L1260, T23); czern >= 3000 ms na koncu sc. 14 i odcinka, czas czerni srodkowej do decyzji (R-T4; typ i czas: V-03, RZ-11, RZ-27) | zamiast stopniowego zaciemnienia (fade) bez decyzji wlasciciela | czern generowana w montazu, nie w Klingu | cisza lub krotki ogon ambientu | «Natychmiastowe cięcie w czerń.» (PRZ L168) |
| **MATCH CUT** | ciecie na podobienstwie ksztaltu, ruchu, swiatla, spojrzenia lub motywu | gdy kadry A i B maja ten sam uklad glowny; abs(ΔIC) ≤ 1 miedzy kadrami (R-T6) | gdy kolor lub temat przeszkadzaja w rozpoznaniu matchu; przy kazdym ciecie | planowanie pary: `last_frame` klipu A (4.0) i `first_frame` klipu B komponowany z ta sama osia, skala i pozycja (R003 L49; funkcja I2V 4.0 bez Elements; przy postaciach BD-13); montaz: ciecie bez efektu | wspolny element dzwiekowy przez ciecie (np. beep, szum) | MC-01...MC-06 (sekcja 6.7) |
| **J-cut** (most dzwiekowy) | dzwiek nastepnej sceny wchodzi przed obrazem | gdy sam dzwiek zapowiada miejsce: «Widz słyszy szpital zanim go widzi.» (PRZ L141) | gdy dzwiek zdradzilby zaskoczenie | montaz: sciezka audio B przesunieta wczesniej o ok. 500-1000 ms (PROPOZYCJA) | beep EKG (sc. 11 -> sc. 12) | PRZ L141 |
| **L-cut** (most dzwiekowy) | dzwiek poprzedniej sceny trwa po ciecie | gdy dzwiek niesie emocje poza obrazem: monitor milknie | gdy dzwiek mylilby widza co do miejsca | montaz: sciezka audio A przedluzona o ok. 500-1000 ms (PROPOZYCJA) | beep EKG milknie w sc. 13 | «Monitor milknie jako sound bridge między scenami.» (NTECH L75) |
| **Ciaglosc klatek** | ostatnia klatka klipu A = pierwsza klatka klipu B | tylko wewnatrz sceny, gdy kadr jest ten sam (zamiast Extend, ktorego 4.0 nie ma) | miedzy scenami: tam przejscie jest montazowe | `last_frame` -> `first_frame` w I2V 4.0 (R003 L49), czyli bez Elements (R003 L50); w klipach z postaciami laczenie `first_frame` z Elements: BRAK DANYCH (BD-13, V-19); brak przedluzania: «Video Extension (Coming Soon)» (R003 L51) | bez zmian | PR2 sek. 6 krok 8; PR2 L77, L125 |

**Napis wchodzacy** (np. «T MINUS 14 DNI», «WARSZAWA. 40 LAT WCZEŚNIEJ.») nie jest przejsciem, tylko elementem typograficznym dodawanym w montazu (SC L186, L289, L431, L615, L869); ma wlasna kolumne w mapie 6.6.

Zasady biblioteki (PROPOZYCJA REZYSERSKA):
- **R-P1.** Przejscie dobiera sie po parze (kolor, dzwiek, tresc), nie dla samego efektu: «nie jako efekt specjalny, ale jako zmiana "temperatury" obrazu» (PRZ L8).
- **R-P2.** Kazde przejscie ma wpis: typ, para, uzasadnienie, wykonanie, dzwiek, napis (mapa 6.6).
- **R-P3.** Reguly koloru R-T1...R-T8 (sekcja 4.3) obowiazuja przy kazdym przejsciu.
- **R-P4.** Zakladki: dla kazdego klipu w DISSOLVE lub MATCH CUT planuje sie +1 s na poczatku lub koncu (calkowite sekundy); wplywa to na plan klipow (B05, D01) i na koszt prob; liczbe prob i koszt rozstrzyga wlasciciel (ECHO-027).
- **R-P5.** Co najwyzej jeden DISSOLVE w kazdych trzech kolejnych przejsciach (rytm); w mapie 6.6 DISSOLVE wystepuje 3 razy (T07, T10, T14), zawsze przy wejsciu w przeszlosc.

### 6.6 Mapa przejsc E01 (24 wpisy w kolejnosci scenariusza)

Kolejnosc: SC (rzad 1). Kolumna "Typ: PRZ -> propozycja": po lewej typ z listy `06_przejscia_scen.md` (rzad 4, ulozona w starej kolejnosci), po prawej typ proponowany; gdzie PRZ nie ma pary (T02, T03, T04, T22, T23), wpis jest PROPOZYCJA REZYSERSKA. 23 segmenty = 22 przejscia miedzy sasiednimi segmentami (T01-T22) plus wejscie (T00) i wyjscie (T23). ΔIC liczone ze schematu IC z sekcji 2.2 (zgodne z tabela 4.4).

| ID | Para (kolejnosc SC) | Typ: PRZ -> propozycja | Uzasadnienie i zrodlo | ΔIC (przesuniecie K) | Wykonanie (Kling / montaz) | Dzwiek przez ciecie | Napis |
|---|---|---|---|---|---|---|---|
| T00 | wejscie -> sc. 1 | brak w PRZ -> wejscie twarde w pierwsza klatke K01 | SC otwiera odcinek sc. 1; czolowka nie jest w SC; «Czas 0 ms = pierwsza klatka K01 (poczatek Sceny 1, bez czolowki).» (PR2 L135) | n/d | K01 `text_to_video` (KBP-01); wejscie z czolowki lub czerni = decyzja poza zakresem tego pliku | ambient miasta od pierwszej klatki (PR2 sek. 4.3, E004) | napis «ZERO» w montazu: PR2 pytanie P-7 (nie z SC) |
| T01 | sc. 1 -> sc. 2 | CUT TO -> CUT | «Pusty murek → sala PSE.» (PRZ L18); «Ten sam ranek, inne życie.» (PRZ L20) | -2 (+600 K (chlodniej)) | K08 (statyczny pusty murek, KBP-02) -> pierwszy kadr sc. 2 (szeroki sala, KBP-04); ciecie w montazu | ambient miasta schodzi pod ciecie, hum sali PSE wchodzi (DZW L19) | brak |
| T02 | sc. 2 -> P1 | brak pary w PRZ (stare: sc. 2 -> sc. 3) -> CUT (twardy) | brak wizualnego motywu laczacego w SC; «Przejścia między blokami przeszłości a teraźniejszością nie są płynne — są cięciami.» (NOTA L28); DISSOLVE nie jest tu uzasadniony (RZ-05) | -3 (+900 K (chlodniej)) | montaz; pierwszy kadr P1 = korytarz UW, IC 4, ziarno F2 | hum sali PSE -> ambient korytarza akademickiego; ciecie w klatce | «WARSZAWA. 40 LAT WCZEŚNIEJ.» dyskretny w rogu (SC L186), dodawany w montazu |
| T03 | P1 -> sc. 3 | brak pary w PRZ (stare: sc. 2 -> sc. 3 SMASH CUT) -> SMASH CUT | «Ciepłe PSE → zimne Oslo. Bez przejścia, bez muzyki — natychmiastowe cięcie w inny świat.» (PRZ L26) przeniesione na pare P1 -> sc. 3; «Pierwsze zimne ujęcie w całym odcinku.» (SC L261); «SMASH CUT z ciepłego Nowego Światu» (OPIS L32; RZ-06) | -4 (+1200 K (chlodniej)) | pierwsza klatka sc. 3 z planszy referencyjnej laboratorium w IC 1 (`first_frame` lub `text_to_video`), zero ms nakladki; wiekszy skok koloru w E01 bez przenikania | ambient P1 ucina sie w klatce ciecia; w tej samej klatce wchodzi szum wentylacji BSL-4 (SC L263) | brak; «T MINUS 14 DNI» wchodzi na koncu sc. 3 (SC L289) |
| T04 | sc. 3 -> sc. 4 | brak pary w PRZ (stare: P1 -> sc. 4) -> CUT | Oslo -> Warszawa; powrot do teraznosci; stare dokumenty opisuja powrot jako «Cięcie twarde — bez ceremonii.» (PRZ L42) dla pary P1 -> sc. 4 | +2 (-600 K (cieplej)) | ostatni kadr sc. 3 = pusty boks (KBP-13, statyczny) -> pierwszy kadr sc. 4 (korytarz, kamera reczna); montaz | wentylacja cichnie, szpital wchodzi: «Hałas, ruch.» (SC L296) | naglowek sc. 4 «T MINUS 9 DNI» (SC L294): czy jako napis w obrazie — BRAK DANYCH w SC |
| T05 | sc. 4 -> T-10 | CUT TO -> CUT + zmiana formatu | «Aga wychodzi z sali → kadr telewizyjny.» (PRZ L48); «Zmiana formatu obrazu sygnalizuje wstawkę.» (PRZ L49) | 0 (0 K) | montaz; wstawka wg przepisu sekcji 7; kolor bez zmiany, zmienia sie format i kompresja | ambient szpitala ucina sie; dzwiek studia diegetic: «Jingle newsowy. Normalny.» (DZW L23); muzyka diegetic w klipie to osobna decyzja (RZ-21) | pasek «WHO -- POSIEDZENIE KRYZYSOWE.» (SC L364) w montazu |
| T06 | T-10 -> sc. 5 | CUT TO -> CUT | «Studio TV → PSE.» (PRZ L55); powrot do ciepla (ΔIC +4) | +4 (-1200 K (cieplej)) | montaz; powrot do pelnego 16:9 bez degradacji; sc. 5 zaczyna sie od szerokiego PSE | dzwiek studia ucina sie; hum PSE wraca | brak |
| T07 | sc. 5 -> P2 | DISSOLVE -> DISSOLVE 1000-1500 ms | «Marta po rozmowie z Karoliną (wspomina Piotra, patrzy przed siebie) → Laboratorium UW, Vera i Marek przy tablicy.» (PRZ L61); «Uzasadnienie narracyjne: Marta myśli o bliskiej osobie → cięcie do Very która też kiedyś miała bliską osobę.» (PRZ L62) | -3 (+900 K (chlodniej)) | montaz; zakladki +1 s na klipach; kadr A = twarz Marty trzymana bez ciecia (OPIS L66); kadr B = insert tablicy KBP-21 (OPIS L72) | crossfade ciszy PSE i ciszy laboratorium 1000-1500 ms | «WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE.» (SC L431); PRZ L63 ma inny napis (RZ-02) |
| T08 | P2 -> sc. 6 | CUT TO -> CUT | «Powrót do teraźniejszości. Twarde cięcie.» (PRZ L70) | +2 (-600 K (cieplej)) | montaz; ostatni kadr P2 (kuchnia, troje) -> sc. 6 (szeroki sala PSE) | dzwiek kuchni i zabawy dziecka ucina sie; wchodzi telefon wewnetrzny PSE | brak |
| T09 | sc. 6 -> T-7 | CUT TO -> CUT + zmiana formatu | «Marta odkłada słuchawkę → kilka kanałów TV naraz.» (PRZ L76); «Eskalacja medialna odpowiada informacji którą właśnie dostała Marta.» (PRZ L77) | -4 (+1200 K (chlodniej)) | montaz; zmiana formatu (przepis sekcji 7); skok koloru 7 -> 3 | cisza po kwestii (3 s, DZW L62) -> naklade sie dzwieki kilku kanalow | paski TVN, TVN24 i CNN (SC L593-L595) w montazu |
| T10 | T-7 -> P3 | DISSOLVE -> DISSOLVE 1000-1500 ms | «Ekran telefonu Karoliny (wiadomość od Michała) → korytarz UW (Vera widzi Marka z doktorantką).» (PRZ L83) | +1 (-300 K (cieplej)) | montaz; kadr A = telefon Karoliny (KBP-15), kadr B = korytarz UW w P3; zakladki +1 s; odczuwalnosc dzieki zmianie faktury (F 0 -> 2) | dzwiek ekranu telefonu -> ambient korytarza uczelni | «WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE.» (SC L615); PRZ L85 ma inny napis (RZ-02) |
| T11 | P3 -> sc. 7 | CUT TO -> CUT | «Vera wychodzi z gabinetu (pakuje rzeczy, wyjeżdża) → wideokonferencja lekarzy europejskich.» (PRZ L91) | -1 (+300 K (chlodniej)) | montaz; ostatni kadr P3 (Aga na krzesle, ewentualnie KBP-23) -> szeroki ekran wideokonferencji | cisza zimnego gabinetu -> szum lacza wideokonferencji (DZW L29) | brak |
| T12 | sc. 7 -> sc. 8 | CUT TO -> CUT + match cut MC-02 | «Równoległy moment skupienia: obie kobiety patrzą na coś niepokojącego.» (PRZ L99); «Aga kładzie dłoń na szybie.» (SC L798) -> «Vera przy laptopie. Portal newsowy. Nagłówek:» (SC L812) | 0 (0 K) | ostatni kadr sc. 7 i pierwszy sc. 8 komponowane pod ta sama pozycje twarzy i skale (R-T6, MC-02); tylko po decyzji V-13; kadry z postaciami (twarz Very, dlon Agi): uzycie `first_frame` / `last_frame` razem z Elements postaci w jednym zadaniu = BRAK DANYCH (BD-13, V-19), wiec zgodnosc pozycji pewniej osiaga sie w montazu niz w modelu | cisza -> cisza; bez muzyki (DZW L30) | brak |
| T13 | sc. 8 -> T-5 | CUT TO -> CUT + zmiana formatu | «Vera odkłada telefon → studio epidemiolog.» (PRZ L105) | 0 (0 K) | montaz; zmiana formatu; ostatni kadr sc. 8 = widok z okna (KBP-17) -> studio | cisza -> studio bez jingla (DZW L31) | brak |
| T14 | T-5 -> P4 | DISSOLVE -> DISSOLVE 1000-1500 ms | «Epidemiolog: "śmiertelność sto procent" → Vera otwiera artykuł Dąbrowskiego.» (PRZ L111); «Uzasadnienie: słyszymy skutek → widzimy przyczynę.» (PRZ L112); uwaga: ostatni kadr T-5 w SC to «Karolina odkłada telefon. Patrzy w ścianę.» (SC L857), nie epidemiolog | +1 (-300 K (cieplej)) | montaz; kadr A wg decyzji (epidemiolog albo Karolina), kadr B = laptop z artykulem (KBP-18); odczuwalnosc dzieki zmianie faktury | cisza studia -> cisza gabinetu w Oslo | «OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY.» (SC L869; zgodny z PRZ L113) |
| T15 | P4 -> sc. 9 | CUT TO -> CUT (najtwardszy) | «Najtwardsze cięcie w odcinku. Dwa światy które nie wiedzą o sobie nawzajem.» (PRZ L120) | +4 (-1200 K (cieplej)) | ostatni kadr P4 = slowo «Adam» (KBP-20) -> pierwszy kadr sc. 9 (salon, telewizor, KBP-25); jest to skok o abs(ΔIC) = 4: kandydat na SMASH CUT (pytanie V-02) | cisza lab i klawiatura -> glos telewizora; uderzenie dzwiekowe bez mostu | brak |
| T16 | sc. 9 -> sc. 10 | CUT TO -> CUT | «Czas mógł minąć. Lub to ta sama noc.» (PRZ L127) | -1 (+300 K (chlodniej)) | montaz; salon -> pokoj Karoliny; spokojny, statyczny kadr | telewizor ucina sie, cisza pokoju (SC L979) | brak |
| T17 | sc. 10 -> sc. 11 | CUT TO -> CUT | «Dwie różne konsekwencje tej samej katastrofy.» (PRZ L134) | 0 (0 K) | ostatni kadr sc. 10 = sweter w ramionach (SC L1002) -> sc. 11: sala PSE z pustymi miejscami (KBP-28) | cisza -> hum PSE glosniejszy bez ludzkich glosow (DZW L74) | naglowek «T MINUS 4 DNI» (SC L1007): w obrazie BRAK DANYCH |
| T18 | sc. 11 -> sc. 12 | CUT TO -> CUT + J-cut (most dzwiekowy) | «Rozważyć SOUND BRIDGE — beep monitora EKG wchodzi jako ostatni dźwięk sceny 11 (zanim kamera opuści PSE).» (PRZ L141) | -4 (+1200 K (chlodniej)) | montaz: beep EKG wchodzi pod ostatnie ok. 1000 ms sc. 11 (PROPOZYCJA); pierwszy kadr sc. 12 = zblizenie monitora (KBP-30, OPIS L96) | J-cut: «Widz słyszy szpital zanim go widzi.» (PRZ L141) | naglowek «T MINUS 2 DNI» (SC L1050): w obrazie BRAK DANYCH |
| T19 | sc. 12 -> sc. 13 | CUT TO -> CUT + L-cut + match cut MC-06 | «Cięcie w chwilę po śmierci Pawła — nie pokazujemy śmierci. Przechodzimy do po.» (PRZ L148); «NIE pokazujemy śmierci on-screen.» (NTECH L75) | 0 (0 K) | ostatni kadr sc. 12 = splecione dlonie (KBP-31) -> pierwszy kadr sc. 13: Aga na krzesle (SC L1110) lub dlonie Agi puste (MC-06) | L-cut: beep trwa przez ciecie i milknie ok. 500-1000 ms w sc. 13 (PROPOZYCJA); «Monitor milknie jako sound bridge między scenami.» (NTECH L75) | naglowek «T MINUS 1 DZIEŃ» (SC L1108): w obrazie BRAK DANYCH |
| T20 | sc. 13 -> T-1 | CUT TO -> CUT + zmiana formatu | «Aga idzie korytarzem → studio TV, premier.» (PRZ L154) | 0 (0 K) | ostatni kadr sc. 13 = pusty korytarz po wyjsciu Agi (KBP-32) -> kadr telewizyjny (przepis sekcji 7) | kroki cichna; wchodzi studio bez muzyki (DZW L38) | brak |
| T21 | T-1 -> sc. 14 | CUT TO -> CUT (bez efektow) | «Ostatnie cięcie do Zero Day. Bez efektów. Twarde.» (PRZ L161) | 0 (0 K) | ostatni kadr T-1 (premier, urwana kwestia SC L1149) -> mapa swiata (KBP-34, IC 2); montaz | glos premiera urwany; wchodzi cisza z sygnalami syren (SC L1163-L1164); muzyka sc. 14 tylko w warstwie montazu (SC L1160) | naglowek «MONTAŻ -- T ZERO» nie jest napisem w SC |
| T22 | sc. 14 -> sc. 15 | brak (stare dokumenty koncza sie na sc. 14) -> HARD CUT TO BLACK, potem CUT w sc. 15 | SC ma «Czarny ekran.» na koncu sc. 14 (SC L1224) i sc. 15 po nim; wczesniej sc. 14 ma jeszcze czern srodkowa (SC L1211, wpis IW-06, RZ-27), wiec T22 jest druga z dwoch czerni w sc. 14; typ i czas czerni sa sporne (RZ-11); «Natychmiastowe cięcie w czerń.» (PRZ L168) | +1 (-300 K (cieplej)) | czern generowana w montazu (nie w Klingu), min. 3000 ms (R-T4, V-03); pierwsza klatka sc. 15 = KBP-38 (IC 1) | cisza przez czern; sc. 15 «bez muzyki» (SC L1230) | «T PLUS 8» (SC L1228): w obrazie BRAK DANYCH |
| T23 | sc. 15 -> koniec | brak w PRZ (stare: koniec po sc. 14) -> HARD CUT TO BLACK | «Cisza trzyma się dłużej, niż jest wygodnie.» (SC L1258); «Czarny ekran.» (SC L1260); «KONIEC ODCINKA 1» (SC L1263) | n/d | czern w montazu; czas i typ: V-03 | ostatni dzwiek = morze i metal; potem cisza | brak |

**Ciecia i czernie wewnatrz segmentow** (5 cięć zapisanych w scenariuszu jako «Cięcie.» w blokach P2-P4 oraz 1 czern wewnatrz sc. 14; razem 6 wpisow IW-01...IW-06; czern srodkowa sc. 14 jest szczegolnie wazna, bo dzieli sc. 14 na dwie czesci, SC L1157-L1210 i SC L1213-L1223):

| ID | Miejsce (SC) | Typ | IC (przesuniecie K) | Wykonanie | Dzwiek |
|---|---|---|---|---|---|
| IW-01 | P2: «Cięcie. Mieszkanie. Inny dzień.» (SC L495) | CUT | 4 -> 5 (+1; -300 K, cieplej) | montaz; laboratorium wieczorem -> kuchnia | zabawa dziecka slychac z pokoju (SC L499) wchodzi przed obrazem (J-cut opcjonalny) |
| IW-02 | P3: «Cięcie. Mieszkanie. Wieczór.» (SC L634) | CUT | 4 -> 5 (+1; -300 K, cieplej) | montaz; korytarz UW -> mieszkanie | kroki korytarza -> ciche mieszkanie |
| IW-03 | P3: «Cięcie. Później tej samej nocy.» (SC L670) | CUT | 5 -> 4 (-1; +300 K, chlodniej) | montaz; wieczor -> kuchnia noca | cisza «gęstsza niż powinna być» (SC L673) |
| IW-04 | P3: «Cięcie. Kilka tygodni później.» (SC L704) | CUT | 4 -> 3 (-1; +300 K, chlodniej) | montaz; kuchnia -> gabinet przy pakowaniu (zimny, pusty: BP3 L17) | cisza pakowania |
| IW-05 | P4: «Cięcie. Laboratorium. Noc.» (SC L907) | CUT | 3 -> 3 (0) | montaz; gabinet dzien -> laboratorium nocne | deszcz ucina sie, wchodzi cisza lab i klawiatura (DZW L32) |
| IW-06 | sc. 14, czern srodkowa: «Sweter Michała leży na fotelu.» (SC L1208) -> «Czarny ekran.» (SC L1211) -> «Aga -- przy stole w laboratorium.» (SC L1213); po niej Aga («To niemożliwe.», SC L1219) i Vera (SC L1221-L1223), potem czern koncowa (SC L1224, T22) | HARD CUT TO BLACK (PROPOZYCJA; typ w SC nie podany: «Czarny ekran.»); ROZP: «Cięcie do czerni» (ROZP L1471) | czern bez IC: ostatni kadr przed czernia = Karolina ze swetrem (IC lokacji minus 2 wg R-T8), pierwszy kadr po czerni = Aga w laboratorium (IC lokacji minus 2 wg R-T8) | montaz; czern generowana w montazu, nie w Klingu; czas czerni: SC milczy, ROZP 2 s (ROZP L1475), PRZ i BZD bez wpisu: RZ-27, V-03; po czerni wchodzi czesc 2 sc. 14, wiec czern nie jest koncem odcinka | cisza przez czern; muzyka sc. 14 («Smyczki, cisza, smyczki.», SC L1160) tylko w warstwie montazu (decyzja audio, D03); w klipach bez muzyki |

### 6.7 Match cuty i rymy wizualne

Rymy sa PROPOZYCJA REZYSERSKA; kazdy wskazuje zrodlo w scenariuszu. Rymy miedzy Aga a Vera dotykaja ECHO-020 (widz wie od E01, ze Vera jest matka Agi) i wymagaja decyzji V-13.

| ID | Para i motyw | Zrodlo (SC i dokumenty) | Wykonanie w Klingu / montazu | Status |
|---|---|---|---|---|
| MC-01 | sc. 10 <-> sc. 14: ten sam kadr Karoliny pod oknem ze swetrem (powtorzenie kadru jako refren) | «Karolina siedzi na podłodze pod oknem.» (SC L981); «Mieszkanie Karoliny. Karolina siedzi na podłodze pod oknem.» (SC L1178); ROZP L1462 | ten sam obiektyw, wysokosc i ustawienie; `first_frame` z planszy tego samego pokoju (I2V 4.0, bez Elements) albo Element Karoliny (Omni 4.0); oba naraz w jednym zadaniu: BRAK DANYCH (BD-13, V-19); IC 6 w sc. 10 i 4 w sc. 14 (R-T8) | [SC] powtorzenie + [R4] ROZP |
| MC-02 | sc. 7 -> sc. 8 (T12): dlon Agi na szybie -> twarz Very przy ekranie laptopa; plaszczyzna szkla jako wspolny element | «Aga kładzie dłoń na szybie.» (SC L798); «Vera przy laptopie. Portal newsowy. Nagłówek:» (SC L812); «Równoległy moment skupienia: obie kobiety patrzą na coś niepokojącego.» (PRZ L99) | wspolna pozycja twarzy i skala kadru; `last_frame` / `first_frame` komponowane pod match; klatki z postaciami (dlon Agi, twarz Very): laczenie z Elements postaci w jednym zadaniu = BRAK DANYCH (BD-13, V-19); abs(ΔIC) = 0 | [PROP]; V-13 |
| MC-03 | tablice z odrecznym pismem: P2 «Dwa kolory pisma» -> P4 «Adam.» -> sc. 3 «Adam» na scianie (rym motywu, nie sasiednie ciecia) | «Na tablicy: wspólny schemat. Dwa kolory pisma -- jej i jego.» (SC L438); «Jedno słowo: "Adam."» (SC L919); «Napis pod nią: "Adam".» (SC L273) | ta sama kompozycja frontalna i statyczna; skala podobna; napisy w montazu lub z przygotowanego `first_frame` (czytelnosc: BRAK DANYCH) | [PROP] |
| MC-04 | motyw okna: Marek przy oknie (P3), Aga przy oknie (sc. 7), Vera przy oknie (sc. 8, P4), Karolina pod oknem (sc. 10) | «Za oknem Warszawa w nocy.» (SC L701); «Wstaje. Idzie do okna.» (SC L795); «Podchodzi do okna. Oslo w nocy -- spokojne, nieświadome.» (SC L831); «Oslo w deszczu. Jej miasto. Jej okno.» (SC L898) | stala kompozycja okna jako symbol: postac w profilu lub plecami, swiatlo z okna; kadry KBP-17, KBP-19, KBP-27 jako nosniki rymu | [PROP]; V-13 dla par Aga-Vera |
| MC-05 | zolty jako kotwica koloru: sweter, teczka, karteczka | «Żółty kolor łączy Karolinę (żółta teczka), Michała (żółty sweter) i Martę (teczka Piotra).» (INS L16); «z kieszeni żółtą karteczkę samoprzylepną.» (SC L276) | zolty pozostaje nasycony w zimnych kadrach (R-T7); w montazu wspolny hex `#F6D55C` jako probka (sekcja 3.1) | [R4] + [PROP] |
| MC-06 | sc. 12 -> sc. 13 (T19): splecione dlonie -> dlonie Agi puste (nieobecnosc w tym samym kadrze) | «Aga ściska jego rękę. Mocniej niż trzeba.» (SC L1102); «Aga siedzi na krześle przy ścianie. Oczy suche.» (SC L1110); «Pustka mówi sama za siebie.» (INS L37) | ta sama skala i pozycja dloni; bez pokazywania smierci (NTECH L75); L-cut beepu | [PROP] |


## 7. Wstawki medialne i ekrany: zmiana formatu i gorsza jakosc

### 7.1 Co mowia zrodla

- Wstawki to «zmiana formatu obrazu — 16:9 → kadr telewizyjny z paskiem, lekka kompresja. Jakość obrazu gorsza o jeden stopień niż główna narracja.» (OPIS L88).
- Format techniczny: «Kadr telewizyjny: lekka kompresja, artefakty HD-broadcast, 16:9 z paskiem dolnym» (NTECH L48); «Pasek dolny (lower third): biały tekst na ciemnym tle, ciągły scroll» (NTECH L50).
- ROZBIEZNOSC ZRODEL RZ-16 (R-67): niejasne, czy wstawka ma inny ksztalt kadru, czy pelny kadr 16:9 z grafika (OPIS L88 kontra NTECH L48). Kling generuje jedne proporcje na klip (R003 L55); wybor: pytanie V-07.
- Wstawki T-7 i T-5 zawieraja ekran telefonu Karoliny: «to nie jest wstawka medialna, to insert. Realizować jako dwa oddzielne elementy zmontowane.» (NTECH L58).

### 7.2 Warianty realizacji formatu (do wyboru przez wlasciciela, V-07)

| Wariant | Opis | Wykonanie w Klingu | Wykonanie w montazu | Uwagi |
|---|---|---|---|---|
| A | pelny kadr 16:9 z czystym obrazem studia i pustym pasem na dole; pasek, logotypy i ekrany dodawane w montazu | `text_to_video`, proporcje 16:9 (R003 L55); prompt: pusty pas u dolu, bez tekstu | degradacja wg przepisu 7.3 + pasek wg 7.4 | najprostszy; spojny z reszta odcinka (jeden format klipow) |
| B | kadr 4:3 osadzony w 16:9 z ciemnymi polami bocznymi (pillarbox) i paskiem | proporcje 4:3 sa dostepne w T2V 4.0 («4:3 i 3:4» od 2026-11-14, R003 L23, L55); prompt jak w A | osadzenie w 16:9, pola boczne, degradacja, pasek | wyrazniejsza "zmiana formatu"; dodatkowy rodzaj kadru w gradingu i eksporcie (D03) |
| C | pelny 16:9, ale z degradacja obrazu o "jeden stopien" i pasek w montazu, bez zmiany proporcji | jak w A | degradacja mocniejsza niz w A | zmiana formatu tylko przez fakture i pasek |

### 7.3 Przepis na gorsza jakosc o jeden stopien (PROPOZYCJA REZYSERSKA; wartosci do kalibracji w tescie)

| Element | Wartosc proponowana | Uwaga |
|---|---|---|
| Miekkosc | przeskalowanie obrazu do ok. 75% i z powrotem do pelnej rozdzielczosci | "jeden stopien" nie ma w zrodlach definicji liczbowej (BRAK DANYCH); to wartosc startowa |
| Kompresja | lekkie artefakty blokowe i pasmowanie w cieniach, jak przy transmisji o niskim bitrate | zgodne z «artefakty HD-broadcast» (NTECH L48) |
| Kolor | lekkie rozsuniecie kanalow barwnych (1-2 px), kontrast podbity; IC wg sekcji 3.3 | T-10, T-7: IC 3; T-5, T-1: IC 2 |
| Ziarno filmowe | brak (obraz cyfrowy) | odroznia wstawke od W5 i W1 |
| Eskalacja | T-10 czysty; T-7 split-screen lub szybki montaz i paski alarmowe; T-5 bez jingla; T-1 «Studio brudne w tle» | NTECH L53-L56; «Kilka kanałów naraz (split screen lub szybki montaż).» (NTECH L54) |

### 7.4 Pasek dolny i graficzne elementy wstawek (PROPOZYCJA REZYSERSKA)

- Pasek: wysokosc ok. 12-14% kadru; tlo ciemne `#14181F` z krytem ok. 85%; tekst bialy, kroj bezszeryfowy; margines bezpieczny ok. 5% od krawedzi; scroll ciagly (NTECH L50).
- Pasek alarmowy w T-7 i T-1: akcent `#C8262C`; tresci pasek zgodne z SC (patrz tabela 7.5).
- Logotypy stacji: fikcyjne odpowiedniki, jesli wymagaja clearance: «Logo stacji: TVN, TVN24, CNN — lub fikcyjne odpowiedniki jeśli wymaga clearance» (NTECH L49); decyzja o markach i prawa: C04; plan wdrozenia zapisuje to jako rekomendacje do zatwierdzenia: «Realne marki → fikcyjne» (PLAN L131) (temat warunkow komercyjnych i filtrow «temat warunków komercyjnych i filtrów (ECHO-023) nie został jeszcze wykonany» (AN3 L724)).
- Wszystkie elementy graficzne sa dodawane w montazu, nie generowane w klipie (AN3 L694: czytelnosc tekstu w obrazie Klinga BRAK DANYCH).

### 7.5 Ekrany i teksty w kadrze (lista z scenariusza; realizacja w montazu)

Teksty doslownie z SC. Czasy wejscia i wyjscia: BRAK DANYCH w zrodlach, do wypelnienia w B04 i D01. Wszystkie pozycje maja domyslna realizacje "montaz" (PROPOZYCJA); wybor miejsca realizacji: pytanie V-14.

| Nr | Element | Segment | Tekst z SC | Realizacja (propozycja) |
|---|---|---|---|---|
| 1 | napis czasu i miejsca P1 | P1 | «Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."» (SC L186) | montaz, w rogu |
| 2 | napis T MINUS | sc. 3 | «Napis: T MINUS 14 DNI» (SC L289) | montaz |
| 3 | pasek T-10 | T-10 | «Pasek na dole: "WHO -- POSIEDZENIE KRYZYSOWE."» (SC L364) | montaz (pasek dolny 7.4) |
| 4 | wyswietlacz telefonu | sc. 5 | «Telefon na biurku. Wyświetlacz: "Karolina"» (SC L383) | grafika w montazu (screen replacement) |
| 5 | SMS Marty | sc. 5 | «"Aga, jutro możesz pogadać? Przepraszam, że znowu» (SC L417) i «o złej porze. M."» (SC L418) | grafika w montazu |
| 6 | napis P2 | P2 | «Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."» (SC L431) | montaz |
| 7 | paski T-7 | T-7 | «Pasek CNN po angielsku: "MALE DEATHS SURGE ACROSS EUROPE"» (SC L595) oraz paski TVN i TVN24 (SC L593-L594) | montaz; marki: C04 |
| 8 | SMS Michala 18:23 | T-7 | «Kadr: telefon Karoliny. Wiadomość od Michała, godzina 18:23:» (SC L600) | grafika w montazu |
| 9 | napis P3 | P3 | «Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."» (SC L615) | montaz |
| 10 | naglowek portalu | sc. 8 | «"TAJEMNICZA CHOROBA MĘŻCZYZN -- TRZECI PRZYPADEK W BERLINIE."» (SC L813) | grafika w montazu |
| 11 | strona tytulowa i przypis | sc. 8 | «W przypisach, drobnym drukiem: "V. Strand (dane własne, niepublikowane)."» (SC L819) | grafika w montazu |
| 12 | kontakt w telefonie | sc. 8 | «Kontakt: "Aga". Zdjęcie profilowe -- Aga z dwiema małymi» (SC L824) | grafika w montazu |
| 13 | SMS Michala 09:47 | T-5 | «Wiadomość od Michała, godzina 09:47:» (SC L853) | grafika w montazu |
| 14 | napis P4 | P4 | «Napis: "OSLO. DWA LATA PO WYJEŹDZIE Z WARSZAWY."» (SC L869) | montaz |
| 15 | tytul i przypis artykulu | P4 | «Dane wstępne: V. Strand (materiały niepublikowane).» (SC L889); tytul: SC L877-L878 | grafika w montazu |
| 16 | pasek w salonie | sc. 9 | «Na pasku: "WIRUS Y (HYV-1): WHO POTWIERDZA -- ŚMIERTELNOŚĆ 100% U MĘŻCZYZN."» (SC L932) | montaz na ekranie telewizora |
| 17 | ostatnia wiadomosc | sc. 10 | «Ostatnia wiadomość od Michała: "Gorączka trochę spada.» (SC L984) | grafika w montazu |
| 18 | ekran ESA | sc. 14 | «Miga ekran: "ARES IV -- SIGNAL INTERRUPTED."» (SC L1188) | grafika w montazu |
| 19 | ekran nawigacji gazowca | sc. 15 | «SWINOUJSCIE --» (SC L1250) i «GAZOPORT.» (SC L1251) | grafika w montazu |
| 20 | mapa PSE (4 stany) | sc. 2, 5, 11, 14 | stan wg INS L67-L70 sporny wzgledem SC (RZ-12, RZ-13) | grafika w montazu po decyzji o planie stanow mapy |
| 21 | mapa swiata | sc. 14 | «Mapa świata. Pomarańczowa -- od brzegów ku środkowi.» (SC L1162) | grafika (NTECH L101) |

Razem 21 pozycji (19 tekstow i ekranow oraz 2 mapy).

## 8. Scena 1 — szczegol wizualny (pozycja sceny 1; zgodny z PR2)

Zakres: tylko Scena 1 (SC L62-L123, osiem klipow K01-K08 wg PR2). Czasy w ms i klatki sa przepisane z PR2 (sek. 4.1) przy ZALOZENIU 24 fps (fps Kling 4.0: BRAK DANYCH, sekcja 1); 1 klatka = 41,667 ms. Stale zasady sceny (strony L/P, wyglad, lokacja, swiatlo, dialog, dzwiek) sa w PR2 sek. 2 i nie sa tu powtarzane; ten przewodnik dodaje warstwe wizualna: IC, tryb kamery, obiektyw, kadr bez postaci i przejscia.

### 8.1 Klipy Sceny 1: kamera, swiatlo, ciaglosc

| Klip | Start-koniec w scenie (ms) | Klatki (24 fps, ZALOZENIE) | Plan i ruch kamery wg PR2 (prompt) | Tryb | Obiektyw (ekw. 35 mm; PROPOZYCJA) | IC / swiatlo | Ciaglosc klatek | Kadr bez postaci |
|---|---|---|---|---|---|---|---|---|
| K01 | 0-9000 | 0-216 | aerial establishing, zejscie z gory, na koncu reczna na poziomie chodnika (PR2 L375) | T potem R | 24 na gorze, 35 na dole | IC 9, zloto z lewej | `text_to_video` (bez `first_frame`) | tak (KBP-01) |
| K02 | 9000-15000 | 216-360 | sredni dwojka, poziom oczu, gentle handheld (PR2 L428) | R | 35-50 | IC 9, zloto z lewej | pierwszy klip z postaciami; ostatnia klatka -> `first_frame` K04 (klatka z postaciami: BD-13, V-19) | nie |
| K03 | 15000-18000 | 360-432 | insert swetra, statyka, makro, plytka glebia (PR2 L503) | T | 100 (makro) | IC 9, zloto z lewej | brak (insert miedzy K02 i K04) | detal (KBP-03) |
| K04 | 18000-38000 | 432-912 | medium-wide dwojka, poziom oczu, gentle handheld, tlo i swiatlo bez zmian (PR2 L573) | R | 50 (dwojka), 35 (medium-wide) | IC 9, zloto z lewej | `first_frame` = ostatnia klatka K02 (PR2 L125); K04 ma postacie, wiec tryb: BD-13, V-19 | nie |
| K05 | 38000-57000 | 912-1368 | 0-1,5 s: zblizenie telefonu na murku; potem dwojka, poziom oczu, gentle handheld (PR2 L648) | R | 85 (telefon), 50 (dwojka) | IC 9, zloto z lewej | K05 jest nowym ujeciem, bez `first_frame` (PR2 L125); ostatnia klatka -> `first_frame` K06 (klatka z postaciami: BD-13, V-19) | nie (zblizenie telefonu 1,5 s: detal) |
| K06 | 57000-65000 | 1368-1560 | zblizona dwojka stojaca, poziom oczu, gentle handheld (PR2 L728) | R | 50 | IC 9, zloto z lewej | `first_frame` = ostatnia klatka K05 (PR2 L125); K06 ma postacie, wiec tryb: BD-13, V-19 | nie |
| K07 | 65000-70000 | 1560-1680 | pelny szeroki, reczna kamera powoli sie cofa (PR2 L803) | R | 35 | IC 9, zloto z lewej | brak | nie |
| K08 | 70000-75000 | 1680-1800 | szeroki, kamera zupelnie nieruchoma na statywie (PR2 L877) | T | 35 | IC 9, zloto z lewej | `first_frame` = plansza pustego murku (PR2 L123) | tak (KBP-02) |
| **Suma** | **0-75000** | **0-1800** | 9 + 6 + 3 + 20 + 19 + 8 + 5 + 5 = 75 s | - | - | IC 9 w calej scenie | - | K01 + K08 = 14 s z 75 s = 18,7%; z K03 17 s = 22,7% |

Zgodnosc z PR2: czasy (start, koniec, klatki) i dlugosci klipow (9, 6, 3, 20, 19, 8, 5, 5 s; suma 75 s) przepisane z PR2 sek. 4.1 (L146-L154). Odstepstwa PR2 od dokumentow o metrazu (T1-T11) pozostaja bez zmian; ten przewodnik niczego w nich nie rozstrzyga.

**Zastrzezenie o ciaglosci klatek przy postaciach (BD-13).** Kolumna "Ciaglosc klatek" przepisuje plan z PR2 (L125). PR2 sam zapisuje, ze «w Omni 4.0 `first_frame` BRAK DANYCH; zapas: I2V (bez Elements)» (PR2 L125), a zatwierdzone badanie przypisuje `first_frame` do image-to-video 4.0, Elements zas do Omni 4.0 i zaznacza, ze I2V 4.0 Elements nie przyjmuje (R003 L49-L50). Dlatego: (1) K08 (plansza pustego murka, bez postaci) idzie w I2V 4.0 bez Elements i to jest wykonalne wg badan; (2) K04 i K06 (z postaciami) maja plan `first_frame`, ale **nie wiadomo, czy da sie go zlaczyc z Elements postaci w jednym zadaniu**; do rozstrzygniecia testem zerowym i pytaniem V-19; (3) ten przewodnik nie zaklada, ze polaczenie dziala.

### 8.2 Przejscia wewnatrz sceny 1

| Przejscie | Typ | Uzasadnienie i zrodlo | Wykonanie |
|---|---|---|---|
| K01 -> K02 | CUT | z kadru ustanawiajacego do dwojki na murku; zmiana miejsca i skali | montaz; K02 bez `first_frame` |
| K02 -> K03 | CUT, przebitka (typ 6 ze slownika) | zdarzenie E027 (12000-15000 ms): «Karolina zerka na sweter Michala z cichym usmiechem» (PR2 L229); spojrzenie postaci -> obiekt | montaz; kadr K03 komponowany z linii wzroku Karoliny |
| K03 -> K04 | CUT z ciaglosci | po insercie wraca sie do dwojki; `first_frame` K04 = ostatnia klatka K02 (PR2 L125), wiec insert nie przerywa ciaglosci sceny | montaz; ciecie w dialog (pierwsza kwestia w 18500 ms: PR2 sek. 4.2); `first_frame` K04 z postaciami: BD-13, V-19 |
| K04 -> K05 | CUT (ciecie montazowe) | PR2: K05 jest nowym ujeciem bez `first_frame` (PR2 L639); ciecie na zblizenie telefonu | montaz; zgodnosc ukladu siedzenia i swiatla miedzy kl. 911 i 912 (tabela ciaglosci: PR2 sek. 7 poz. 7) |
| K05 -> K06 | ciaglosc klatek (`last_frame` -> `first_frame`) | oboje stoja twarza w twarz (PR2 T11) | `first_frame` K06 = ostatnia klatka K05 (klip z postaciami: laczenie z Elements BRAK DANYCH, BD-13, V-19) |
| K06 -> K07 | CUT, zmiana planu na szeroki | «Idą razem w stronę budynku.» (SC L119) | montaz |
| K07 -> K08 | CUT, pusty kadr po wyjsciu | «Kamera zostaje na pustym murku przez chwilę.» (SC L122) | montaz; K08 z planszy pustego murku |

Zgodnosc z istniejacymi ujeciami: lotnicze K01 (KBP-01), pusty murek K08 (KBP-02) i insert swetra K03 (KBP-03) sa tymi samymi kadrami co w PR2; dodatkowe kadry uzupelniajace i przejscia Sceny 1 (co najmniej 6 propozycji z miejscem w osi czasu w ms i klatkach, bez zmiany kanonicznych kwestii i ich czasu) zbiera osobna pozycja B07 (PAKIET-024).

### 8.3 Co przewodnik dodaje do Sceny 1 (PROPOZYCJA REZYSERSKA)

- **IC 9** w calej scenie, swiatlo z lewej stale (PR2 sek. 2, zasada Z5); wspolny blok "look" z sekcji 3.1 w kazdym prompcie.
- **Obiektywy** wg tabeli 8.1: 35 mm dla szerokich, 50 mm dla dialogu (zgodne z precedensem z F1: «Lens feel: 50 mm equivalent; shallow depth of field — the stone wall behind them» (F1 L241)), 100 mm makro dla insertu.
- **Wysokosc kamery:** poziom oczu siedzacych, ok. 155-165 cm (F1 L318).
- **Reka a statyka:** reczna wylacznie w klipach z postaciami; K03 i K08 na statywie, K01 schodzi z gory i przechodzi w reczna na poziomie chodnika (PR2 L375).
- **Przejscie do sc. 2 (T01):** CUT, ΔIC -2 (+600 K, chlodniej); ambient miasta schodzi pod ciecie.

## 9. Materialy nastroju do przygotowania (bez generowania)

Lista materialow do **zebrania** przez wlasciciela lub zespol (zdjecia, klatki referencyjne, plansze). **Niczego nie generuje sie w tym temacie**; w repozytorium nie ma zadnych obrazow, nagran ani wideo (wyszukiwanie plikow .png, .jpg, .jpeg, .webp, .mp4, .wav, .mp3, .mov w repozytorium: 0 wynikow, 2026-11-28; zgodne z PR2 sek. 3). Stan wszystkich pozycji: **BRAK** (do przygotowania).

Wymagania techniczne obrazow referencyjnych wg badan: pliki .jpg, .jpeg, .png, najwyzej 30 MB, co najmniej 300 px, proporcje 2:5-5:2 (R003 L49). Ile zdjec przyjmuje jeden Element: BRAK DANYCH (PR2 sek. 3, L112). Prawa do zdjec i klatek: temat PAKIET-010 (C04); do czasu jego zamkniecia uzywac wylacznie wlasnych zdjec lub materialow o jasnej licencji. Nazwa pliku (PROPOZYCJA): `M-xx_opis_nr.jpg`.

| ID | Material | Zawartosc i liczba | Do czego sluzy (kadr, watek) | Kto zbiera | Stan |
|---|---|---|---|---|---|
| M-01 | Warszawa, Nowy Swiat rano | 10 zdjec: tramwaj, kamienice, szyldy, druty tramwajowe, chodnik, zloto z lewej | KBP-01; plansza REF_TLO_NOWY_SWIAT (PR2 L120); W1 | wlasciciel / zewnetrzne | BRAK |
| M-02 | Murek przed budynkiem uczelni | 6 zdjec: pusty murek w szerokim kadrze, wejscie do budynku | KBP-02; REF_MUREK_PUSTY (PR2 L123), REF_TLO_WEJSCIE_UCZELNI (PR2 L122) | wlasciciel | BRAK |
| M-03 | Centrum dyspozytorskie PSE | 8 zdjec: sala, telebim z mapa, stanowiska, szafa w tle | KBP-04, KBP-07, KBP-28, KBP-36; W1 | wlasciciel | BRAK |
| M-04 | Laboratorium BSL-4 | 8 zdjec: boks laminarny, kombinezony P3, kamera przemyslowa w rogu, sterylne sciany | KBP-08...KBP-13; W4 | wlasciciel | BRAK |
| M-05 | Oslo: mieszkanie, okno, deszcz | 8 zdjec: ascetyczne wnetrze, widok z okna w nocy i w deszczu | KBP-17, KBP-19; W4, W5 (P4) | wlasciciel | BRAK |
| M-06 | Szpital i OIT | 8 zdjec: korytarz, sala, OIT w nocy, monitor EKG | KBP-30, KBP-32; W2 | wlasciciel | BRAK |
| M-07 | Studio telewizyjne i ekran TV | 8 klatek referencyjnych: kompresja, pasek dolny, split-screen, bez prawdziwych logo | W3; przepis 7.3 | wlasciciel | BRAK |
| M-08 | Faktura przeszlosci | 8 klatek referencyjnych z filmow lub wlasnych skanow ziarna: wyblakle kolory, podniesione czernie | W5; look sekcji 3.5 | rezyser / kolorysta | BRAK |
| M-09 | Puste miasto i mapy | 8 zdjec: puste ulice, opuszczone biura; 4 wzorce map swiata i map sieci (grafika) | KBP-33...KBP-36; W6 | wlasciciel | BRAK |
| M-10 | Gazowiec LNG, morze o swicie | 8 zdjec: kadlub, kopuly, mostek, mgla, kilwater | KBP-38...KBP-40; W7 | wlasciciel | BRAK |
| M-11 | Plansza kolorow IC | 1 plansza: pasek 10 probek IC 0-9 z kodami hex i kelwinami z sekcji 3 i 4; do porownan wzrokowych i w gradingu | wszystkie watki; kontrola kolorow (sekcja 10, S-9) | rezyser / kolorysta (nie generowana) | BRAK |
| M-12 | Rekwizyty kluczowe | 4 zestawy po 3 zdjecia: sweter z dinozaurem w okularach, zolta teczka, zolta karteczka, fiolka | KBP-03, KBP-06, KBP-10, KBP-12; referencje obiektow (R003 L50) | wlasciciel (decyzje wygladu: A03, A06) | BRAK |
| M-13 | Przyklady trzech trybow kamery | 9 klatek: 3 reczne, 3 stabilne, 3 statyczne (kadry referencyjne) | sekcja 5.1; test kalibracyjny | rezyser | BRAK |
| M-14 | Ekrany w kadrze | 8 klatek: ekran telefonu, laptopa, monitora, telewizora bez czytelnych tekstow | tabela 7.5 | wlasciciel | BRAK |
| M-15 | Mieszany tlum (sc. 1) | 6 zdjec: kobiety i mezczyzni razem na ulicy, normalne ubrania | KBP-01; W1; zrodlo wymogu: «Statyści: mix płci, różny wiek, normalne ubrania.» (NTECH L113) | wlasciciel | BRAK |

## 10. Zasady spojnosci obrazu miedzy ujeciami

| Nr | Zasada | Zrodlo / podstawa | Kontrola |
|---|---|---|---|
| S-1 | Blok stalych zasad i blok "look" watku powtarzany **w kazdym prompcie**: «bo model gubi kontekst miedzy zadaniami» (PR2 L358) | PR2 sek. 5; sekcja 3 | porownanie tekstu promptu z blokiem |
| S-2 | Strony kadru stale: w sc. 1 Michal po lewej, Karolina po prawej, bez odbicia lustrzanego (takze tylem); w pozostalych scenach strony ustala A03/B05 | PR2 sek. 2, Z1 (L95) | karta QA, pkt 1 |
| S-3 | Tlo statyczne i identyczne; ruchome elementy tylko wskazane (tramwaj, przechodnie, rowery, pies, ptaki w sc. 1) | PR2 sek. 2, Z4 (L98); UAF L36 | karta QA, pkt 2 |
| S-4 | Kierunek swiatla stale w scenie (sc. 1: z lewej); IC stale w segmencie (R-T5) | PR2 sek. 2, Z5; sekcja 4.3 | porownanie z plansza M-11 |
| S-5 | Ciaglosc klatek: ostatnia klatka klipu = `first_frame` nastepnego tam, gdzie scena jest ciagla; brak Extend: «Video Extension (Coming Soon)» (R003 L51). `first_frame` jest funkcja I2V 4.0 (bez Elements, R003 L49-L50); przy klipach z postaciami laczenie `first_frame` z Elements to BRAK DANYCH (BD-13, V-19) i nie jest zakladane | PR2 sek. 6 krok 8; R003 L49-L50; PR2 L77, L125 | zgodnosc klatki granicznej |
| S-6 | Jedno ciagle ujecie na klip, bez ciec wewnatrz klipu | PR2 sek. 2, Z10; R008 L49 | ogladanie klatka po klatce |
| S-7 | Postacie przez Elements i opis "co ma i czego nie ma"; Elements to jedyny mechanizm spojnosci postaci w Omni 4.0; I2V 4.0 Elements nie przyjmuje (R003 L50), wiec postac w I2V z `first_frame` ma spojnosc tylko z klatki (zapas wg PR2 L125; wybor trybu: BD-13, V-19) | PR2 L962: «Elements to jedyny mechanizm spojnosci postaci w Omni 4.0 (R003 sek. 4)»; R003 L50; decyzje wygladu: A03 | porownanie z arkuszem postaci |
| S-8 | Rekwizyty i kostium identyczne w calej scenie (jeden dinozaur w okularach; Karolina bez obraczek i bizuterii) | PR2 sek. 2, Z2-Z3; decyzje RZ-03, RZ-04 | karta QA, pkt 3-4 |
| S-9 | Kolor: ten sam IC i ten sam blok "look" w segmencie; wspolny grade watku w montazu; zolty pozostaje nasycony | «(Opcjonalnie) jednolity grade na całość» (UIF L117); R-T7 | porownanie z plansza M-11 |
| S-10 | Faktura: ziarno F stale w watku (W1 = 1, W5 = 2, reszta 0); kompresja tylko we wstawkach | sekcja 4.3; sekcja 7.3 | ogladanie fragmentow 100% |
| S-11 | Obiektyw i wysokosc kamery stale dla tej samej wielkosci kadru w scenie; zmiana tylko z motywem | sekcja 5.3 | porownanie ze specyfikacja sceny (B01) |
| S-12 | Linia wzroku i kierunek ruchu zgodne przez ciecie | sekcja 5.6 | ogladanie par kadrow |
| S-13 | W klipie brak tekstu, napisow, logo i muzyki; teksty dodaje montaz | «no background music» (R002 L26); UAF L45; AN3 L694 | spektrogram i ogladanie |
| S-14 | Brak seed: kolejne proby numerowane (`-t1`, `-t2`), dziennik prob, wynik przyjmuje sie dopiero po karcie QA | «Parametru `seed` nie ma (R003 sek. 4)» (PR2 L362) | dziennik prob (C01) |
| S-15 | Twarze bez dryfu i bez cieciach kamery: zrodla rzedu 4 zglaszaja dryf i niechciane ciecia; dlatego kazdy klip przechodzi kontrole | «unwanted camera cuts» (R008 L49) | karta QA, pkt 11-12 |

### Karta QA wizualnej po klipie (12 punktow; PROPOZYCJA REZYSERSKA, wspolna z C02)

1. Strony L/P zgodne ze scena (takze tylem). 2. Tlo zgodne z plansza lokacji, bez nowych budynkow i bez przesuniec. 3. Rekwizyt kluczowy zgodny (np. jeden dinozaur w okularach). 4. Kostium zgodny z arkuszem (czego nie ma: obraczek, bizuterii). 5. Swiatlo: kierunek i IC jak w segmencie (porownanie z plansza M-11). 6. Faktura jak w watku (ziarno F, kompresja tylko wstawki). 7. Tryb kamery jak w tabeli 5.3; ruch bez szarpniec. 8. Brak tekstu, logo i napisow w kadrze. 9. Brak muzyki (odsluch). 10. Ostatnia klatka nadaje sie na `first_frame` nastepnego klipu (jesli scena jest ciagla; dla klipow z postaciami, w polaczeniu z Elements: BD-13, V-19). 11. Twarze bez dryfu w calym klipie. 12. Brak ciec wewnatrz klipu. Jeden punkt "NIE" = proba odrzucona albo poprawka w montazu; po maks. 3 probach bez wyniku zapis w dzienniku i pytanie do wlasciciela (PR2 sek. 6 krok 10).


## 11. Rozbieznosci zrodel istotne dla obrazu (bez rozstrzygania)

Kazda pozycja ma dwa cytaty z lokalizacja (plik i linia). Obowiazuje scenariusz E01 (rzad 1) i decyzje wlasciciela (ECHO); rozbieznosci miedzy dokumentami produkcyjnymi pozostaja do decyzji wlasciciela (G3). Kolumna "AN3" wskazuje odpowiadajaca pozycje raportu ANALIZA-003 (R-xx), jesli istnieje; pozycje oznaczone "nowa" nie sa w AN3. Waga wg skali AN3: KRYTYCZNA / WYSOKA / SREDNIA / NISKA (wplyw na obraz).

### 11.1 Tabela rozbieznosci

| ID | AN3 | Temat | Zrodlo A | Zrodlo B | Waga | Skutek w tym przewodniku |
|---|---|---|---|---|---|---|
| RZ-01 | R-01, R-02 | Kolejnosc segmentow i ich liczba | scenariusz: «BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ» (SC L177) po sc. 2; «SCENA 15 -- STATEK WIDMO» (SC L1226) | lista przejsc: «SCENA 2 → SCENA 3» (PRZ L24); rozpiska: «Rozpisano 22 sekwencje (14 scen + 4 bloki przeszłości + 4 wstawki medialne)» (ROZP L1581) | WYSOKA | mapa przejsc w kolejnosci SC, 23 segmenty (T02-T04 bez odpowiednika w PRZ); pytanie V-01 |
| RZ-02 | R-03, R-04 | Napisy P2 i P3 | «Napis: "WARSZAWA. OK. 11 LAT PO PRZYJEŹDZIE."» (SC L431); «Napis: "WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE."» (SC L615) | «Napis: "WARSZAWA. CZTERY LATA PÓŹNIEJ."» (PRZ L63); «Napis: "WARSZAWA. OSIEMNAŚCIE LAT PO PRZYJEŹDZIE."» (PRZ L85) | WYSOKA | w mapie 6.6 napisy wg SC |
| RZ-03 | R-07 | Wlosy Karoliny | «Jasne włosy, niski kucyk lub luźno.» (CHAR L24) | «Dark brown shoulder-length» (UAF L26) | KRYTYCZNA | przewodnik nie wybiera; wplyw na referencje (M-12) i look W1; decyzja kanoniczna w E01/A03 |
| RZ-04 | R-09 | Nadruk swetra | «On ma sweter -- jasnożółty, z nadrukiem dinozaura w okularach.» (SC L73) | «EXACTLY ONE green cartoon dinosaur» (UAF L22) | WYSOKA | KBP-03 i zolty jako kotwica koloru wg SC; kolor dinozaura nieokreslony w SC |
| RZ-05 | nowa | Przejscia z przeszlosci | «Przejścia między blokami przeszłości a teraźniejszością nie są płynne — są cięciami.» (NOTA L28) | «Uzasadnienie: patrzymy na tę samą kobietę czterdzieści lat wcześniej. Dissolve sugeruje ciągłość w czasie.» (PRZ L34) | SREDNIA | mapa uzywa DISSOLVE tylko przy wejsciu w przeszlosc z motywem (T07, T10, T14); pytanie V-04 |
| RZ-06 | nowa | Skad SMASH CUT do Oslo | «SMASH CUT z ciepłego Nowego Światu» (OPIS L32) | «Ciepłe PSE → zimne Oslo.» (PRZ L26) | NISKA | T03 jako SMASH CUT z P1 (wg kolejnosci SC) |
| RZ-07 | nowa | Tryb kamery w scenach 1-6 | «kamera blisko ludzi. Ręczna, lekko oddychająca.» (NOTA L10) | «Stativ, stabilna, chłodna.» (OPIS L34) oraz «Stabilna, profesjonalna» (OPIS L22) | SREDNIA | tryby per segment w tabeli 2.2; pytanie V-09 |
| RZ-08 | nowa | Kamera w Zero Day | «kamera chłodna, stabilna, statyczna.» (NOTA L14) | «Plan śledzący, kamera z ręki» (ROZP L1405) | SREDNIA | sc. 14 jako T; pytanie V-10 |
| RZ-09 | R-45 | Napisy w obrazie czy w montazu | «WARSAW. 40 YEARS EARLIER.» (BP1 L3) | «WARSZAWA. 40 LAT WCZEŚNIEJ.» (SC L186) | WYSOKA | napisy i ekrany w montazu, po polsku wg SC (tabela 7.5); pytanie V-14 |
| RZ-10 | R-25 | Dlugosc ujec w Zero Day | «Każde ujęcie trwa dokładnie tyle samo — 3–4 sekundy.» (OPIS L106) | «Muzyka: pierwszy smyczek. ~7 s. No dialogue.» (BZD L32); «Każdy kadr trwa 5 sekund.» (OPIS L113) | WYSOKA | rytm W6 liczony na zakresie 3-7 s (6.4); decyzja o rytmie nalezy do wlasciciela |
| RZ-11 | R-27 | Typ i czas czerni | «Nie fade out. Nie dissolve. Natychmiastowe cięcie w czerń.» (PRZ L168) | «Fade do czerni» (ROZP L1499) | WYSOKA | R-T4 i T22, T23, IW-06; pytanie V-03 |
| RZ-12 | R-50 | Mapa PSE w sc. 5 | «INSERT na mapę: więcej pomarańczowego. Subtelna zmiana.» (INS L68) | «Marta przy konsolach. Telebimy spokojne. Rozmawia» (SC L373) | SREDNIA | KBP-05 i tabela 7.5 poz. 20: stan mapy do decyzji; w sc. 5 wg SC bez zmiany |
| RZ-13 | R-51 | Czerwone punkty na mapie | «Trzy czerwone punkty pulsują.» (INS L70) | «Kilkanaście czerwonych punktów -- każdy z sygnałem alarmowym.» (SC L1202) | SREDNIA | KBP-29, KBP-34: wg SC |
| RZ-14 | R-52 | Sala PSE w sc. 11 | «Scena 11: 80% stanowisk pustych.» (NTECH L36) | «Sala normalnie wyglądająca -- ale dwa miejsca są puste.» (SC L1009) | SREDNIA | KBP-28 wg SC (dwa miejsca); obraz 80% tylko w sc. 14 (SC L1172) |
| RZ-15 | R-13 | Sweter: krzeslo czy fotel | «Na krześle w kącie pokoju -- zostawiony sweter.» (SC L993) | «Sweter Michała leży na fotelu.» (SC L1180) | SREDNIA | KBP-26, KBP-37, MC-01: pytanie kanoniczne w E01 |
| RZ-16 | R-67 | Format wstawek TV | «16:9 → kadr telewizyjny z paskiem» (OPIS L88) | «16:9 z paskiem dolnym» (NTECH L48) | NISKA | sekcja 7.2; pytanie V-07 |
| RZ-17 | R-54 | Tresc przypisu w artykule (P4) | «V. Strand (dane własne, niepublikowane).» (INS L77) | «Dane wstępne: V. Strand (materiały niepublikowane).» (SC L889) | WYSOKA | KBP-18: tekst wg SC L889 jako grafika w montazu |
| RZ-18 | nowa | Barwa toru B w P4 | «Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa.» (SC L185) | «Oslo, dzień — chłodne, nordyckie, stalowo-szare.» (BP4 L14) | SREDNIA | P4 = IC 3 (cieplej niz Oslo teraznosc, chlodniej niz reszta toru B); pole swiatla P2 w BP2 L14 jest puste (BRAK DANYCH) |
| RZ-19 | R-48 | Wiedza widza o relacji Vera-Aga i widocznosc podobienstwa | «Widz nie wie jeszcze, że Aga jest córką Very.» (SC L16); «Podobna do Very — ale widz tego jeszcze nie powinien wiedzieć.» (CHAR L64) | «Widz wie od E01, ze Vera jest matka Agi; Aga jeszcze nie.» (ECHO L26; zapis w scenariuszach dopiero osobnym tematem) | KRYTYCZNA | rymy wizualne Aga-Vera tylko po decyzji V-13 |
| RZ-20 | nowa | Tor A: ciepla czy chlodna paleta | «Ciepłe barwy. Żyjące miasto. Ludzie, którzy jeszcze nie wiedzą.» (SC L13) | «Barwy chłodne (biały, szary, niebieski), ale szpital żywy, nie opuszczony.» (BS4 L15); «kamera chłodna, stabilna, statyczna.» (NOTA L14) | SREDNA | W2, W3, W6 w skali IC 0-3 wg beatow i noty; pytanie V-06 |
| RZ-21 | R-21 | Muzyka w klipach a scenariusz | «NO music, NO score.» (UAF L50) | «Muzyka: ciepła, ambientowa, miejska. Żadnego niepokoju.» (SC L65) | WYSOKA | w klipie bez muzyki (R002 L26); muzyka w montazu: decyzja audio (ECHO-008) |
| RZ-22 | nowa | Dlugosc insertu swetra | «INSERT na nadruk gdy Karolina patrzy z uśmiechem. 2 sekundy.» (INS L24) | «Czas ujęcia: 3s» (ROZP L43); klip Klinga co najmniej 3 s: «3-30 s» (R003 L54) | NISKA | KBP-03: 3 s, ciecie w montazu mozliwe |
| RZ-23 | R-28 | Zakonczenie watkow wg noty a sc. 12-14 | «teczką i zdjęciem Piotra. Aga przy zwłokach Pawła.» (SC L27) | «NIE pokazujemy śmierci on-screen.» (NTECH L75); «Powrót do Marty. Siedzi sama przy głównej konsoli.» (SC L1200) | SREDNIA | KBP-31, MC-06 bez pokazywania smierci; teczka w sc. 14 nie jest w katalogu |
| RZ-24 | nowa | Deszcz w Oslo (sc. 8) | «Za oknem Very: deszcz, odległy tramwaj.» (DZW L80) | «Podchodzi do okna. Oslo w nocy -- spokojne, nieświadome.» (SC L831) | NISKA | KBP-17 bez deszczu (wg SC); deszcz tylko w P4 (SC L898) |
| RZ-25 | nowa | Gest zaslaniania kamery: kadr | «Kamera obserwuje to z dystansu — jeden kadr, bez zbliżenia na twarz.» (OPIS L36) | «Plan zbliżony, kamera z ręki» (ROZP L292) | NISKA | KBP-12 jako insert kamery z karteczka; kadr gestu do decyzji w B01 |
| RZ-26 | nowa | Kierunek swiatla przy murku: czolowka a sc. 1 | «Czołówka CLIP_03A: słońce z PRAWEJ, murek 80–90 cm.» (PRZEG L73) | «Scena 1: słońce z LEWEJ» (PRZEG L73) | NISKA | swiatlo sc. 1 z lewej (PR2 sek. 2, Z5); czolowka poza zakresem E01; zgloszone do A05 |
| RZ-27 | R-26, R-27 | Srodkowa czern w sc. 14 (czy sc. 14 ma jedna czern czy dwie) | «Karolina. Siedzi na podłodze pod oknem.» (SC L1207) po czym «Czarny ekran.» (SC L1211), potem «Aga -- przy stole w laboratorium.» (SC L1213) i «Czarny ekran.» (SC L1224) | «Vera patrzy na własne dłonie → natychmiastowy czarny ekran.» (PRZ L167); w beatach bezposrednio po sobie «### BEAT 12 — Karolina, sweter (no dialogue)» (BZD L106) i «### BEAT 13 — Aga w laboratorium, sekwencje (no dialogue)» (BZD L113), bez beatu czerni miedzy nimi, a «### BEAT 16 — czarny ekran (no dialogue)» (BZD L134) jest jedyny; AN3 opisuje to jako «BZD przechodzi z BEAT 12 do BEAT 13 bez środkowego czarnego ekranu z SC L1211» (AN3 L338) | WYSOKA | scenariusz (rzad 1) ma dwie czernie w sc. 14, rozpiska tez (ROZP L1471 i L1499), PRZ i BZD jedna; mapa 6.6 ma wpis IW-06 i T22; typ i czas czerni srodkowej: V-03 |

Liczba pozycji: 27.

### 11.2 BRAK DANYCH istotny dla obrazu (z miejscem sprawdzenia)

| Nr | Czego brakuje | Gdzie szukano | Jak sprawdzic |
|---|---|---|---|
| BD-1 | pora roku i pora dnia w sc. 1 i sc. 2 na osi T | SC L62-L63, L126-L127 podaje tylko «RANEK, ZWYKŁY DZIEŃ» i «TO SAMO RANO»; rekomendacja «wiosna lub wczesne lato» pochodzi z dokumentu produkcyjnego (NTECH L113) | decyzja wlasciciela (V-18) |
| BD-2 | swiatlo i paleta P2 | BP2 L14 (pole puste) | decyzja po akceptacji skali IC (V-16) |
| BD-3 | paleta i swiatlo sc. 15 | zadne z materialow produkcyjnych nie opisuje sc. 15 (AN3 L156, L644) | V-15 |
| BD-4 | fps Kling 4.0 | R001, R002, R003, R005, R008 | pomiar `ffprobe` na pierwszym klipie |
| BD-5 | wplyw slow o kolorze, ziarnie, obiektywie i ruchu kamery na wynik Klinga | badania nie testowaly | test kalibracyjny (sekcja 14, poz. 1) |
| BD-6 | czytelnosc tekstu w obrazie Klinga | AN3 L694 | test lub montaz (domyslnie montaz) |
| BD-7 | zachowanie nieostrych twarzy statystow | badania nie testowaly | test kalibracyjny |
| BD-8 | funkcje przejsc w Klingu | R003 L48 (parametry T2V bez przejsc) | dokumentacja endpointu; domyslnie przejscia w montazu |
| BD-9 | limit dlugosci pola promptu | ECHO L44 | sprawdzenie w aplikacji lub dokumentacji endpointu |
| BD-10 | definicja liczbowa "gorszej o jeden stopien" jakosci wstawek | OPIS L88 | kalibracja na probce (7.3) |
| BD-11 | czasy wejscia i wyjscia napisow, paskow, SMS-ow | zadne zrodlo | B04, D01 |
| BD-12 | liczba zdjec jednego Elementu | PR2 L112 | `element_create` w tescie |
| BD-13 | czy `first_frame` (ciaglosc klatek) mozna zlaczyc z Elements postaci w jednym zadaniu Klinga 4.0 (Omni 4.0); dotyczy K04, K06, MC-01, KBP-31 i kazdej ciaglosci klatek z postaciami | badania przypisuja `first_frame` do I2V 4.0 i Elements do Omni 4.0, a I2V 4.0 Elements nie przyjmuje (R003 L49-L50); «w Omni 4.0 `first_frame` BRAK DANYCH; zapas: I2V (bez Elements)» (PR2 L125); PR2 L77 | `who_am_i` (MCP) lub strona endpointu Omni 4.0, potem test zerowy (PR2 L965); do czasu odpowiedzi plan ciaglosci z postaciami jest warunkowy (V-19) |

## 12. Pytania ABC do wlasciciela (bez rozstrzygania)

Zasada: decyzja wlasciciela = wpis ECHO (odpowiedz w formie `<ID>-Q<n> = <litera>`). Przewodnik nie rozstrzyga kanonu (G3) ani wyboru narzedzia (ECHO-027). Typ: KANON lub PRODUKT.

**V-01 (KANON): kolejnosc na poczatku odcinka.** A) wg scenariusza: sc. 2 -> P1 -> sc. 3; B) wg dokumentow produkcyjnych: sc. 2 -> sc. 3 -> P1; C) inna kolejnosc podana przez wlasciciela. Wplyw: przejscia T02, T03, T04 (RZ-01).

**V-02 (PRODUKT): SMASH CUT.** A) tylko wejscie w Oslo (T03); B) takze skoki o abs(ΔIC) = 4 (T06, T09, T15, T18); C) bez SMASH CUT, wszystkie jako zwykly CUT. Wplyw: sekcje 4.3 i 6.6.

**V-03 (PRODUKT): typ i czas czerni (srodek sc. 14, koniec sc. 14 i koniec odcinka; trzy miejsca wg SC L1211, L1224, L1260).** A) HARD CUT TO BLACK we wszystkich trzech miejscach, 3000 ms na koncu sc. 14 i odcinka, a czern srodkowa (SC L1211) krotsza, o czasie podanym przez wlasciciela (rozpiska ma 2 s: ROZP L1475); B) HARD CUT TO BLACK w srodku i na koncu sc. 14, a na koncu odcinka zaciemnienie (fade) o czasie podanym przez wlasciciela; C) inne rozwiazanie (np. rezygnacja z czerni srodkowej lub zmiana kolejnosci Aga/Vera/Karolina; to dotyka struktury sc. 14, czyli kanonu: decyzja wlasciciela, G3). Wplyw: IW-06, T22, T23 (RZ-11, RZ-27).

**V-04 (PRODUKT): przejscia z teraznosci w przeszlosc.** A) DISSOLVE tylko gdy laczy je motyw (T07, T10, T14), reszta CUT; B) wylacznie CUT (NOTA L28); C) DISSOLVE przy kazdym wejsciu w przeszlosc, takze T02. Wplyw: 6.6 (RZ-05).

**V-05 (PRODUKT): spadek ciepla w scenach 7-11.** A) wlaczyc gradient wg noty (sc. 9 IC 7, sc. 10-11 IC 6); B) stala paleta bez spadku (sc. 9-11 IC 7); C) inny przebieg. Wplyw: sekcje 3.1, 4.1 (NOTA L12).

**V-06 (PRODUKT): barwa szpitala, mediow i Zero Day wzgledem toru A.** A) chlodne wg beatow i noty (IC 0-3, jak w tabeli 2.2); B) cieple wg SC L13 (szpital IC >= 6, chlodne tylko Oslo); C) pozycja posrednia podana przez wlasciciela. Wplyw: W2, W3, W6 (RZ-20).

**V-07 (PRODUKT): format wstawek TV.** A) pelny 16:9 z paskiem w montazu; B) 4:3 osadzone w 16:9 (pillarbox) z paskiem; C) pelny 16:9 z mocniejsza degradacja i paskiem. Wplyw: sekcja 7.2 (RZ-16).

**V-08 (PRODUKT): wariant, rozdzielczosc i zakres dynamiki.** A) Kling 4.0, 1080p SDR; B) Kling 4.0, 1080p HDR; C) inne (np. 4K albo 4.0 Flash 720p do prob). Informacja kosztowa: R001 L47 (1.0 / 1.5 / 3.5 Units na sekunde dla 720p / 1080p / 4K, HDR +0.3 przy 1080p). Wybor nalezy do wlasciciela (ECHO-027).

**V-09 (PRODUKT): ewolucja kamery przez odcinek.** A) przyjac fazy z noty (reczna -> odsuwanie -> statyka) jako zasade przewodnia; B) tylko tryb per watek (tabela 5.3); C) inna zasada. Wplyw: tabela 2.2 (RZ-07).

**V-10 (PRODUKT): kamera w Zero Day.** A) wszystkie kadry statyczne (NOTA L14); B) dopuscic kadr sledzacy Agi z reki (ROZP L1405); C) zalezy od decyzji o rytmie montazu. Wplyw: W6 (RZ-08).

**V-11 (PRODUKT): zakres katalogu kadrow bez postaci.** A) pelny katalog (SC, R4 i PROP); B) tylko kadry [SC] i [R4]; C) tylko kadry [SC]. Wplyw: 6.3, 6.4 i B07.

**V-12 (PRODUKT): test filtrow tresci.** A) przed wsadem sprawdzic sceny ryzykowne (wysypka sc. 4, ciala sc. 15, laboratorium BSL-4); B) sprawdzac dopiero po odrzuceniu klipu; C) pominac kadry z cialami i wysypka. Wplyw: KB bez wpisu dla sc. 4 i ujecia 2 sc. 15; «temat warunków komercyjnych i filtrów (ECHO-023) nie został jeszcze wykonany» (AN3 L724).

**V-13 (KANON): rymy wizualne Aga-Vera po ECHO-020.** A) dopuscic (MC-02, motyw okna z parami Aga-Vera); B) wstrzymac do E02; C) dopuscic tylko motyw okna bez matchu kadrow. Wplyw: 6.7 (RZ-19).

**V-14 (PRODUKT): realizacja napisow, paskow i ekranow.** A) wszystko w montazu, po polsku wg SC (21 pozycji, tabela 7.5); B) w obrazie przez Klinga z kontrola; C) mieszane: napisy i paski w montazu, ekrany telefonu w klipie. Wplyw: 7.5 (RZ-09).

**V-15 (KANON, lekki): paleta sc. 15.** A) stal i mgla z cieplymi swiatlami terminalu (IC 1); B) w pelni zimna (IC 0); C) inna. Wplyw: sekcja 3.7 (BD-3).

**V-16 (PRODUKT): skala IC.** A) przyjac skale IC (10 stopni co 300 K, kotwica 5000 K dla sc. 1) jako baze look-u; B) przyjac strukture, wartosci poda wlasciciel lub kolorysta; C) tylko opisy slowne, bez skali liczbowej. Wplyw: sekcje 2-4, 6.6.

**V-17 (PRODUKT): test kalibracyjny koloru, obiektywu i kamery przed seria.** A) tak, po jednym klipie na watek; B) tak, tylko dla Sceny 1; C) nie. Koszt prob: R001 L47 (wedlug wyboru V-08).

**V-18 (KANON): pora roku i pora dnia w scenach 1 i 2.** A) wiosna lub wczesne lato, poranek (rekomendacja dokumentu produkcyjnego NTECH L113); B) inna pora roku; C) bez wskazania w obrazie. Wplyw: swiatlo W1 (BD-1).

**V-19 (PRODUKT): tryb Klinga dla ciaglosci klatek w klipach z postaciami (K04, K06, MC-01, KBP-31).** A) Omni 4.0 z Elements i `first_frame`, jesli test zerowy potwierdzi, ze Omni 4.0 przyjmuje `first_frame` (BD-13); B) I2V 4.0 z `first_frame` bez Elements (spojnosc postaci tylko z klatki, bez Elements; glos bez profilu); C) Omni 4.0 z Elements i `refer_image` ostatniej klatki zamiast `first_frame`. Wplyw: sekcje 1, 8.1, 8.2, 10 (S-5, S-7); zgodne z pytaniem P-3 z PR2 (PR2 L1001). Przewodnik nie wybiera (ECHO-027).

## 13. Powiazania z innymi plikami pakietu

Na poczatku pracy w `docs/produkcja/pakiet/` nie bylo zadnych wczesniej zatwierdzonych plikow, wiec ponizsze powiazania oparto na zakresach zlecen kolejnych pozycji (`autobot/zlecenia/ZERO-PAKIET-0xx-*.md`) oraz na krotkim przegladzie wersji roboczych `A01`, `A03` i `E01`, ktore pojawily sie pod koniec pracy (niezatwierdzone; tylko zgodnosc kierunku). Po zatwierdzeniu tych plikow nalezy sprawdzic spojnosc w calosci (sprzecznosci zglosic jako RZ). Wynik przegladu: (1) `A01` ma tabele przejsc PR-01...PR-23 w kolejnosci scenariusza z tymi samymi typami co T01...T23 w sekcji 6.6 (CUT, SMASH CUT dla P1 -> sc. 3, DISSOLVE dla sc. 5 -> P2, T-7 -> P3 i T-5 -> P4, HARD CUT TO BLACK na koncu); (2) `A01` uzywa identyfikatorow `KB-xx` i `KP-xx` w innej numeracji niz katalog w tym pliku (np. `KB-03` w `A01` to pusty murek, w tym pliku pusty murek to `KBP-02`), co trzeba zmapowac przy integracji lub w A09; (3) `E01` ma juz pytania RD-K18 (kolejnosc sc. 2, P1, sc. 3; odpowiada V-01), RD-P08 (napisy, paski, ekrany w montazu czy w obrazie; odpowiada V-14), RD-K15 (realne marki: fikcyjne czy realne; dotyczy sekcji 7.4) i RD-K12 (rok teraznosci i epoki; wplyw na typografie napisow); (4) `A03` ma wlasna numeracje rozbieznosci RZ-xx (np. wlosy Karoliny jako RZ-01 w `A03`); numeracje RZ w obu plikach sa niezalezne, a pytania kanoniczne o wlosy Karoliny (nasze RZ-03) i dinozaura (RZ-04) rozstrzyga wlasciciel w rejestrze `E01`.

| Plik pakietu | ID | Zaleznosc | Co A02 dostarcza | Czego A02 oczekuje |
|---|---|---|---|---|
| `A01_biblia_serialu.md` | A01 | A02 jest szczegolem wizualnym biblii; filar "kadry bez postaci i przejscia" wspolny | skala IC, tryby kamery, typologia kadrow bez postaci | zasady nadrzedne serialu, ton, glowne motywy |
| `A03_biblia_postaci.md` | A03 | wyglad i kostiumy zalezne od IC i zasad faktury | IC per segment, zasady "zolty jako kotwica" | wyglad postaci i decyzje kanoniczne (wlosy Karoliny, wyglad Very w epokach) |
| `A04_arkusze_glosow.md` | A04 | brak bezposredniej zaleznosci (obraz nie zalezy od glosu) | uwagi o mowcach tylko w kontekscie lip-sync (nie dotyczy tego pliku) | n/d |
| `A05_biblia_lokacji.md` | A05 | lokacje maja swiatlo i referencje zgodne z palieta | bloki "look" i IC per lokacja; lista planszy tla (M-01...M-10) | stale elementy lokacji i obrazy referencyjne |
| `A06_biblia_rekwizytow_i_ciaglosci.md` | A06 | rekwizyty w katalogu KB i w insertach | katalog insertow (KBP-03, 06, 10, 12, 15, 26) i regula koloru zoltego | rejestr rekwizytow i stanow per scena |
| `A07_biblia_dzwieku.md` | A07 | dzwiek przez ciecie i mosty L/J | typy mostow i punkty ich uzycia (T18, T19) | reguly dzwieku w klipie i w montazu |
| `A08_przewodnik_promptow_kling.md` | A08 | bloki "look" i slowa kamery trafiaja do promptow | bloki "look" EN (sekcja 3), slownik ruchow (5.5), zasady spojnosci (sekcja 10) | szablon promptu i limity pola |
| `A09_katalog_ujec_uzupelniajacych_i_przejsc.md` | A09 | rozszerza katalog kadrow i mape przejsc na pelne E01 | typologia 6.2, katalog KBP-01...KBP-40, mapa 6.6 (23 segmenty) | pelny katalog dla 22 sekwencji (liczone wg rozpiski; scenariusz ma 23 segmenty: RZ-01) |
| `B01_karta_sceny1.md` | B01 | karta Sceny 1 korzysta z IC i trybow kamery | sekcja 8 (K01-K08, IC, tryb, obiektyw) | lista ujec z osia czasu (PR2) |
| `B04_arkusz_sygnalow_dzwiekowych_s1.md` | B04 | sygnaly dzwiekowe w przejsciach i na ekranach | punkty ciec i mostow w sc. 1 | czasy wejscia i wyjscia dzwiekow |
| `B05_arkusz_ciaglosci_s1.md` | B05 | ciaglosc klatek i obrazu w sc. 1 | zasady S-1...S-15, tabela 8.2 | tabela ciaglosci klatek |
| `B06_paczka_referencji_s1.md` | B06 | materialy nastroju i referencje | lista M-01...M-15 | pliki obrazow (do zebrania przez wlasciciela) |
| `B07_kadry_uzupelniajace_i_przejscia_s1.md` | B07 | minimum 6 propozycji dla Sceny 1 z czasem w ms | KBP-01...KBP-03 jako istniejace kadry sc. 1 i T00-T01 | miejsca w osi czasu w ms i klatkach |
| `C01_tracker_produkcji.md` | C01 | dziennik prob dla zakladek, testow i kalibracji | wymog dziennika prob (S-14) | struktura trackera |
| `C02_kontrola_jakosci.md` | C02 | karta QA wizualna | karta QA 12 punktow (sekcja 10) | pelna procedura kontroli jakosci |
| `C03_budzet_i_koszty.md` | C03 | koszt rozdzielczosci, HDR i zakladek | informacja kosztowa V-08, R-P4 | model kosztow |
| `C04_prawa_i_licencje.md` | C04 | zdjecia referencyjne, marki TV, logotypy | lista marek i zrodel materialow nastroju | zasady praw i licencji |
| `D01_plan_montazu.md` | D01 | wykonanie przejsc, napisow, paskow i ekranow | mapa przejsc 6.6, tabela 7.5, przepis 7.3-7.4 | plan montazu |
| `D03_muzyka_grade_eksport.md` | D03 | grade wg skali IC i faktury | skala IC, kotwica 5000 K, faktura F, plansza M-11 | LUT, format eksportu, fps po pomiarze |
| `E01_rejestr_decyzji_kanonicznych.md` | E01 | pytania kanoniczne trafiaja do rejestru | V-01, V-13, V-15, V-18 oraz RZ-03, RZ-04, RZ-15, RZ-19 | stan decyzji |
| `E02_wersje_i_plan_testow.md` | E02 | test kalibracyjny koloru i kamery | V-17, sekcja 14 poz. 1 | plan testow (pilot, scena 1, odcinek) |
| `autobot/zlecenia/ZERO-UJECIA-001..023` (podzial sekwencji na ujecia, ECHO-044) | UJECIA | ujecia sekwencji E01 poza Scena 1 beda tworzone w osobnych tematach; ten plik daje ramy wizualne | IC i look watku, tryb kamery per segment (tabela 2.2), typologia i katalog kadrow bez postaci (6.2-6.3), mapa przejsc (6.6), zasady spojnosci (sekcja 10) | lista ujec per sekwencja z czasami w sekundach; po ich zamknieciu uzgodnic: miejsce kadrow KB w ujeciach i typy przejsc na granicach sekwencji |

Dokument zbiorczy `ZERO-PLAN-002-pakiet-produkcyjny` korzysta z tego pliku jako pozycji A02 (fundament, priorytet P1).

## 14. Co jeszcze dolozyc (PROPOZYCJE, nie kanon)

Kolumna "Decyzja wlasciciela" mowi, czy pozycja wymaga rozstrzygniecia, zanim wejdzie do produkcji.

| # | Co dolozyc | Uzasadnienie | Decyzja wlasciciela |
|---|---|---|---|
| 1 | **Test kalibracyjny koloru, obiektywu i kamery**: te same trzy sceny (np. sc. 1, sc. 3, P1) wygenerowane z blokami "look" dla roznych IC i ze slowami trybow kamery; pomiar, czy slowa realizuja IC i tryb | BD-5: badania nie testowaly wplywu slow o kolorze i obiektywie; bez testu skala IC jest planem, nie wynikiem | **TAK** (koszt prob: V-08, V-17) |
| 2 | **Plansza kolorow IC (M-11)** i przyklady trzech trybow kamery (M-13) | porownanie wzrokowe w QA i w gradingu; nie istnieje w repozytorium | nie (praca rezysera i kolorysty) |
| 3 | **Presety gradingu (LUT) per watek** wg skali IC i faktury F | jednolity wyglad watku niezaleznie od roznic miedzy klipami; D03 | nie (technika) |
| 4 | **Pakiet graficzny wstawek TV**: pasek dolny, tickery, paski alarmowe, fikcyjne logotypy | tabela 7.5 i przepis 7.4; nie generowac w klipach | TAK (marki i clearance: C04, V-14) |
| 5 | **Szablon napisow czasu i miejsca**: kroj, rozmiar, pozycja «dyskretny w rogu» (SC L186), typografia T MINUS | napisy dodawane w montazu (V-14) | TAK (po decyzji V-14) |
| 6 | **Biblioteka pustych plansz lokacji** (plates) dla kadrow bez postaci i dla `first_frame` | kazdy kadr "pusty po wyjsciu" potrzebuje planszy tej samej lokacji (PR2 sek. 3) | nie (technika; zrodlo plansz: wlasciciel) |
| 7 | **Arkusz kamery per scena** (tryb, plan, obiektyw, wysokosc, ruch) jako czesc karty sceny | rozszerza sekcje 5.3 na kazda scene; B01 dla sc. 1, kolejne sceny w osobnych tematach | nie |
| 8 | **Plan stanow mapy PSE i mapy swiata** (4 + 1 stan) z kolorami i liczba punktow | RZ-12, RZ-13; mapy jako grafika w montazu | TAK (kanon lekki) |
| 9 | **Test klatek granicznych** dla kadrow bez postaci: `last_frame` -> `first_frame` miedzy lokacjami | R003 L49; wykonalnosc match cutow i przejsc | nie |
| 10 | **Plan zakladek (handles) dla DISSOLVE i MATCH CUT** i jego wplyw na dlugosci klipow i koszt | R-P4; calkowite sekundy (R003 L54) | TAK (koszt prob) |
| 11 | **Fps i konwersja klatek**: pomiar `ffprobe` na pierwszym klipie i przeliczenie tabel | BD-4; PR2 sek. 1 | nie (technika) |
| 12 | **Mapa przejsc jako tabela do importu** (CSV) dla D01 z kolumnami typ, para, ΔIC, dzwiek | sekcja 6.6 jako zrodlo dla montazu | nie |
| 13 | **Test filtrow tresci** na scenach ryzykownych | V-12; AN3 L724 | TAK |
| 14 | **Test zgodnosci `first_frame` z Elements** (jeden klip z postaciami, np. K04, w trybach z V-19) | BD-13: badania nie rozstrzygaja, czy Omni 4.0 przyjmuje `first_frame`; PR2 L965 (test zerowy) | TAK (koszt prob: V-08, V-17) |

## 15. Zakres i bezpieczenstwo

- **Zmieniony plik:** wylacznie `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` (nowy; allowlista zlecenia). Pliki pomocnicze (skrypty generujace tabele, weryfikator cytatow, listy hashy) leza w scratchpadzie sesji, poza repozytorium.
- **Niezmiennosc wejsc:** SHA-256 wszystkich plikow z tabeli zrodel policzone przed praca i po pracy; listy sa identyczne (`diff` bez roznic) z jednym wyjatkiem: `autobot/DECYZJE.md` zmienil sie w trakcie pracy, bo orkiestrator dopisal ECHO-044 i ECHO-045 (commity `afdf4d3` i `1e583f0`; zmiana nie pochodzi od tego tematu; cytowane linie L26, L33, L36, L37, L42-L51 nie zmienily numerow, a cytaty zostaly sprawdzone na stanie koncowym). Pozostale hashe sa identyczne. Obejmuje to `scenariusze/` (scenariusz E01 i `MANIFEST.sha256`), `docs/`, `autobot/`, `PLAN_WDROZENIA_ZERO.md`, kopie archiwum i uploady.
- **Cytaty:** kazdy cytat w «...» z lokalizacja (SKROT Lnn) zostal sprawdzony skryptem pomocniczym jako podciag wskazanej linii (lub zakresu) wskazanego pliku; wynik: 0 niezgodnosci.
- **Brak:** odczytow sieci, kont, kluczy, wywolan API i MCP, generowania obrazow, glosow i wideo, sekretow w zapisie. E03 poza zakresem. Brak rankingu i rekomendacji wyboru narzedzia, wariantu, rozdzielczosci lub drogi uruchomienia (ECHO-027).
- **Git:** zadnych polecen zmieniajacych stan (commit, push, add).
- **Kanon:** niczego nie dopisano do scenariusza ani dialogow (G1, G2, G3); elementy od rezysera oznaczone PROPOZYCJA REZYSERSKA; decyzje kanoniczne i produktowe tylko jako pytania ABC (sekcja 12).
- **Poprawki rundy 2 (po werdykcie NAPRAW Final Control; poprawiono tylko wskazane miejsca):** **E-1-1** czern srodkowa sc. 14 (SC L1211): nowy wpis IW-06 w sekcji 6.6, przeredagowana regula R-T4 (sekcja 4.3: trzy miejsca czerni, sc. 14 w dwoch czesciach), nowa rozbieznosc RZ-27, uzupelnione RZ-11, wiersz T22, wiersz HARD CUT TO BLACK w slowniku przejsc (sekcja 6.5), wiersz 22 tabeli 2.2 i pytanie V-03 (trzy miejsca czerni). **E-1-2** `first_frame` a Elements: nowy BRAK DANYCH BD-13 i pytanie V-19, nowy wiersz w tabeli sekcji 1 oraz zastrzezenia przy wierszach "Klatki kluczowe", "Elements", "Przedluzanie", przy CUT, MATCH CUT, MC-01, KBP-31, K04 i K06 (tabele 8.1, 8.2), S-5, S-7 i nowa pozycja 14 w sekcji 14. **E-1-3** ziarno W5: sekcja 3.5 mowi teraz, ze ziarno jest stale (F = 2) w calym W5, zgodnie z sekcja 4.3, tabela 4.4 i S-10; tabela 4.4 nie wymagala przeliczenia.
- **Poprawki rundy 3 (po werdykcie NAPRAW Final Control; poprawiono tylko wskazane miejsca):** **E-2-1** tryb kamery: w sekcji 5.3 wiersz W1 sc. 9 i sc. 10 = T (zgodnie z tabela 2.2 i rozpiska: «kamera statyczna», ROZP L1063, L1114), R tylko w sc. 1 (OPIS L10 opisuje wylacznie sc. 1) i w dialogu sc. 2; wiersz W5 uzgodniony z tabela 2.2 (P2 R i T, P3 S i T, P4 T i powolny najazd); wiersz "Oddech reczny" w sekcji 5.5 bez sc. 9 i 10; wyjatki od niemieszania trybow w sekcji 5.6 pokrywaja wszystkie segmenty z dwoma trybami w tabeli 2.2. **E-2-2** wstep sekcji 6: mapa 6.6 = 24 wpisy miedzy segmentami + 6 wpisow wewnatrz segmentow (IW-01...IW-06, w tym czern srodkowa sc. 14). **E-2-3** faktura W2 (sekcja 3.2): F = 0 w calym W2 takze w sc. 12 OIT, zgodnie z sekcja 4.3 i S-10; bez wyjatku ziarna. **E-2-4** KBP-36 (sekcja 6.3): w SC L1171 i ROZP UJECIE 4 w kadrze jest Marta, wiec wpis zmieniono na wariant bez Marty (dwie postacie statystow w oddali, bez Elements) oznaczony [PROP], z jawnym zastrzezeniem, ze wersja z Marta jest kadrem z postacia; poprawiony numer linii SC (L1171-L1173). **E-2-5** zastrzezenie BD-13 (`first_frame` / `last_frame` z Elements postaci = BRAK DANYCH) dodano w T12, MC-02, wierszach K02 i K05 (tabela 8.1) oraz w pkt 10 karty QA; wiersze z `first_frame` dotyczace tylko pustych plansz i rekwizytow (T03, SMASH CUT, K01, K08, KBP, MC-03, MC-04) pozostaly bez zmian, bo BD-13 dotyczy klatek z postaciami.
- **Liczby kontrolne do sprawdzenia od zera:** 23 segmenty (15 scen + 4 bloki + 4 wstawki); 7 watkow; 22 przejscia miedzy segmentami + T00 + T23 = 24 wpisy mapy 6.6; 6 wpisow ciec i czerni wewnatrz segmentow (IW-01...IW-06: 5 ciec «Cięcie.» w blokach P2-P4 plus czern srodkowa sc. 14); 40 kadrow KBP; 6 typow kadrow bez postaci; 8 typow w bibliotece przejsc; 6 match cutow/rymow; 21 pozycji tekstow i ekranow; 27 rozbieznosci RZ; 13 pozycji BRAK DANYCH; 19 pytan ABC; 15 materialow nastroju; 15 zasad spojnosci; 8 klipow K01-K08.

