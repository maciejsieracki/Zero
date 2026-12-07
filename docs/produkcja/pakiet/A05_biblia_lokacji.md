# A05 — Biblia lokacji E01 ADAM (narzedzie docelowe: Seedance 2.5)

| Pole | Wartosc |
|---|---|
| ID tematu | ZERO-PAKIET-005-biblia-lokacji (pozycja A05 pakietu, fundament serialu, fala 1; zlecenie: `autobot/zlecenia/ZERO-PAKIET-005-biblia-lokacji.md`) |
| Data | 2026-11-28 (zlecenie, ECHO-040); rewizje po ECHO-048 (2026-12-03, narzedzie docelowe Seedance 2.5) i ECHO-049 (2026-12-05) |
| Rola, model | Operator, Sonnet 5.5 (ECHO-042); numer rundy prowadzi rejestr tematow, nie ten plik |
| Zakres | Odcinek E01 (E03 poza zakresem, ECHO-005). Karty lokacji: Nowy Swiat z murkiem (szczegolowo), sala PSE, laboratorium BSL-4 w Oslo, szpital Bielanski (korytarz, sale, OIT), Uniwersytet Warszawski (korytarz, gabinet, laboratorium), mieszkanie Very i Marka, salon Marty, pokoj Karoliny, studia telewizyjne, mapa swiata w Zero Day, lokacje poboczne w wersji skroconej. Szczegolowo na poziomie ujec i ms tylko Scena 1 (sekcja 5.1.3); pozostale sceny tylko w zakresie wymaganym przez karty lokacji. |
| Status wytworu | Specyfikacja (opisy, tabele, prompty referencyjne jako PROPOZYCJA). Niczego nie wygenerowano: zadnych obrazow, glosow ani wideo; nie wywolano API ani MCP; zadnych odczytow sieci, kont ani kluczy. |
| Narzedzie docelowe | Seedance 2.5 (`dreamina-seedance-2-5-260628`) wg ECHO-048 (16A): prompt po angielsku, klip 4-30 s, do 30 obrazow referencyjnych, 24 fps (1 klatka = 41,667 ms), glos polski spoza modelu. Kling zostaje tylko jako zrodlo historyczne (plik Sceny 1 `P002` i materialy Flow/Veo). Plik nie wybiera ani nie rekomenduje wariantu, rozdzielczosci ani drogi uruchomienia (ECHO-027); to decyzje wlasciciela. |

> **Zasada pliku.** Plik nie dopisuje faktow kanonu. Kazda informacja kanoniczna ma zrodlo (plik i linia). Wszystko "od rezysera" ma etykiete **PROPOZYCJA REZYSERSKA**. Decyzje wlasciciela (kanon, produkt) sa wylacznie pytaniami ABC (sekcja 11). Gdzie zrodla sie roznia, zapisane sa dwa cytaty bez rozstrzygniecia (sekcja 9).

## 1. Legenda oznaczen i konwencje

| Oznaczenie | Znaczenie |
|---|---|
| **PROPOZYCJA REZYSERSKA** | Element "od rezysera" spoza scenariusza E01: uklad przestrzenny, kolory, kierunki kamery, plansze referencyjne, kadry bez postaci spoza SC, warianty promptow. Nie jest kanonem (G2, G3); wymaga akceptacji wlasciciela. |
| **BRAK DANYCH** | Zrodla i zatwierdzone badania milcza. Przy wpisie podane, gdzie szukano i jak sprawdzic. |
| **ROZBIEZNOSC ZRODEL** (RL-nn) | Dwa zrodla mowia co innego: dwa cytaty z lokalizacja (sekcja 9); bez rozstrzygniecia. Obowiazuje scenariusz E01 (rzad 1) i decyzje wlasciciela (ECHO). |
| **NIEPOTWIERDZONE** | Wpis rzedu 4 (opinia, test, relacja) albo twierdzenie z dokumentu produkcyjnego nieweryfikowane w rzedzie 1. |
| **ZALOZENIE** | Przyjete na potrzeby planu; do zmierzenia w tescie. |
| **[KANON, lekki]** | Znacznik przejety z raportu AN3 (np. AN3 R-08, AN3 L-02, AN3 L-06): pytanie, ktorego odpowiedz jest lekka decyzja kanoniczna wlasciciela (G3); w tym pliku tylko przy pytaniach ABC i przy cytacie AN3 (RL-17); plik niczego tu nie rozstrzyga. |
| **[SC] / [R4] / [PROP]** | Status kadru lub elementu: [SC] = jest w scenariuszu E01 (rzad 1); [R4] = jest tylko w materialach produkcyjnych (rzad 4); [PROP] = propozycja rezyserska spoza zrodel. |

**Prefiksy ID tego pliku:** `KL-nn` karty lokacji (sekcja 5); `SL-xx-nn` elementy set lock; `REF-xx-nn` plansze referencyjne do przygotowania; `KBL-xx-nn` kadry bez postaci (sekcje 7.1-7.3; dla wierszy pobocznych `KBL-On-nn`, sekcja 7.5); `PRL-nn` przejscia zwiazane z lokacjami (7.4); `ZL-nn` zasady wspolne (3.1); `GL-nn` granice narzedzia istotne dla lokacji (3.2); `BD-nn` brak danych (10); `RL-nn` rozbieznosci (9); `ZERO-PAKIET-005-Qn` pytania ABC (11); w tekscie skrot `Qn` oznacza zawsze pytanie tego pliku, a pytania z innych plikow maja prefiks pliku (np. `A01 Q9`). **Skroty kart (xx):** NS = Nowy Swiat, PSE = sala PSE, BSL = laboratorium BSL-4, SZP = szpital, UW = Uniwersytet Warszawski, MVM = mieszkanie Very i Marka, SAL = salon Marty, POK = pokoj Karoliny, TV = studia telewizyjne, MAP = mapa swiata; `O1`-`O9` = wiersze lokacji pobocznych w tabeli 5.11. **Skroty pomocnicze:** PSE = Centrum Dyspozytorskie PSE (nazwa ze scenariusza), BSL-4 = Biosafety Level 4 (nazwa ze scenariusza), UW = Uniwersytet Warszawski, OIT = oddzial intensywnej terapii, WHO, ESA, TVN, TVN24, CNN = nazwy instytucji i stacji ze scenariusza (zasada ZL-08), EN = angielski, PL = polski, REF = plansza referencyjna (obraz lokacji do przygotowania), QA = kontrola jakosci (karta 6.2), POV = ujecie z punktu widzenia postaci, EKG = zapis pracy serca na monitorze, LNG = skroplony gaz ziemny (statek w S15), HEPA = typ filtra powietrza (nazwa z NTECH), LED = dioda swiecaca (tylko w cytacie NTECH), BGM = muzyka tla (z promptu «no BGM»), API = interfejs programistyczny narzedzia, MCP = protokol laczenia narzedzi z modelem (oba tylko w zakazach sekcji 12), T2V, I2V-FF, I2V-FL, REF (kod), GRAF i MONTAZ = kody wykonania kadru (definicje na poczatku sekcji 7), CUT TO, DISSOLVE, match cut = typy przejsc z A01 sekcja 7.5, G1-G7 = granice nienaruszalne z `WYBORY`, `S-Dn` i `S-Un` = scenariusze akceptacji z `autobot/SCENARIUSZE.md`, `Dnn` = decyzje kanoniczne z `PLAN`, Z0-Z4 i W1-W3 = strefy glebi i widoki kamery Nowego Swiatu (5.1.2), K01-K08 = klipy Sceny 1 (5.1.3), kl. = numer klatki przy 24 fps, ms = milisekundy, `T minus n` i `T0` = dzien osi czasu wg scenariusza. **ID cudze (definicje w plikach zrodlowych):** `LK-nn` (miejsca, A01 sekcja 5.4), `KB-nn` i `KP-nn` (kadry bez postaci, A01 sekcje 7.3 i 7.4), `PR-nn` (przejscia, A01 sekcja 7.5), `ZS-nn` (zasady stale, A01 sekcja 2.1), `RK-nn` (rozbieznosci, A01 sekcja 6), `TE-nn` (teksty ekranowe, A01 sekcja 5.6), `Kn` (klipy Sceny 1, `P002` sekcja 4.1), `Zn`, `Tn`, `P-n` (zasady stale, odstepstwa i pytania w `P002`, sekcje 2, 4.1 i 8.2), `En` (zdarzenia osi czasu `P002`, sekcja 4.3), `Un` (ujecia rozpiski sekundowej `ROZP`), `R-nn`, `L-nn` i `Qnn` (rozbieznosci, luki i pytania w raporcie AN3; w tekscie zawsze z prefiksem `AN3`), `E01-nn` (punkty raportu AN1), `ECHO-nnn` (decyzje w `autobot/DECYZJE.md`). **Segmenty odcinka:** `S1`-`S15` sceny, `P1`-`P4` bloki przeszlosci, `W-10`, `W-7`, `W-5`, `W-1` wstawki medialne (liczba po `W-` = dzien T minus); zapis `T-14`, `T0`, `T+8` = dzien osi.

**Konwencja cytatow.** «fragment» (SKROT Lnn) = doslowny fragment linii nn pliku o skrocie z tabeli zrodel (numer linii pliku, nie sceny); (SKROT Lnn-mm) = fragment w zakresie linii. Cytaty kanonu zachowuja diakrytyki; tekst roboczy jest bez diakrytykow (styl repozytorium); prompty do wklejenia sa po angielsku. Sciezki: `A/` = `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/` (kopia archiwum, tylko odczyt); `U/` = `/root/.claude/uploads/3337db06-529b-5b00-81d6-a0a7013a451d/` (pliki wgrane przez wlasciciela, tylko odczyt; prefiks hash w nazwie zachowany); sciezki bez prefiksu = repozytorium.

## 2. Zrodla (pliki wejsciowe z SHA-256) i hierarchia

Hierarchia przy sprzecznosci (zlecenie): scenariusz E01 (rzad 1) > decyzje wlasciciela ECHO (rzad 2) > raport ANALIZA-003 i dokumenty produkcyjne (rzad 4). Sprzecznosci zapisuje sie jawnie, nie rozstrzyga. SHA-256 policzone `sha256sum` przed rewizja pliku i ponownie 2026-12-05 tuz przed oddaniem (sekcja 12); pliki ANALIZA-003 (AN3, AN3T) po zamknieciu tematu sa stabilne. Zatwierdzone badania Seedance (RS1, RS2, RS3, R005) sa jedyna podstawa twierdzen o mozliwosciach narzedzia docelowego; wpisy rzedu 4 wewnatrz badan to NIEPOTWIERDZONE; czego badania nie opisuja, oznaczono BRAK DANYCH (ECHO-048). Dokumenty narzedziowe Flow/Veo (F1, UAF, UIF, INTRO) i plik Sceny 1 dla Klinga (P002) opisuja inne narzedzia niz Seedance 2.5 i sa uzyte wylacznie jako opis miejsca i czasow ujec (rzad 4 lub zrodlo historyczne), nie jako twierdzenie o mozliwosciach Seedance 2.5.

| Skrot | Plik (tylko odczyt) | SHA-256 | Rzad | Czytano / uzycie |
|---|---|---|---|---|
| SC | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` | 1 | w calosci; hash zgodny z `scenariusze/MANIFEST.sha256`; rozstrzyga tresc |
| MF | `scenariusze/MANIFEST.sha256` | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` | kontrola | w calosci; kontrola hasha SC |
| ECHO | `autobot/DECYZJE.md` | `4ee4deb2681ae1fc4a3a1fbd76f666661f7b351a1a323e7a9436b62cb0f9fc49` | 2 | w calosci (ECHO-001..049; ECHO-049: dodatkowa runda tego tematu, bez wplywu na tresc kart); stosowane w tym pliku: 020, 027, 030, 031, 036, 039, 040, 041, 042, 045, 048; ECHO-037 (Kling) zastapione co do narzedzia przez ECHO-048 (sekcja 12) |
| WYBORY | `autobot/WYBORY_TRWALE.md` | `ee45294c95ca493afaa6ef61a6ba2c4edf0dc53699fbf46d0adff0aa05e97f7b` | granice | w calosci; G1-G7 |
| SCEN | `autobot/SCENARIUSZE.md` | `c965a94b183877aaa187f56b9fdc38072c2b9d0f6c160dcab08437583a32e978` | kryteria | sekcje S-D1..S-D7 (kryteria tego pliku, z adnotacja ECHO-048) |
| ZLEC | `autobot/zlecenia/ZERO-PAKIET-005-biblia-lokacji.md` | `7c420654c3000cbcc77d13ff0d61b148ea667f9f1e735ff24c8f0a3f60d2ab43` | zlecenie | w calosci (z adnotacjami ECHO-048 i ECHO-049); obowiazujace zlecenie tematu |
| PUNKT | `autobot/00_PUNKT_STARTOWY.md` | `ea8ed2f3ee29590bcb6331c5f08b0bc922609da2f3f6ee34ba2d4b0ca6ea9454` | proces | w calosci; hierarchia zrodel |
| PLAN | `PLAN_WDROZENIA_ZERO.md` | `8aec58877dbcf25ddda090cfd3bd021a7f0884b7001ca1fee4191f3567062171` | 4 | L1-40 i tabela decyzji L113-132; nie jest zrodlem faktow tego pliku |
| AN1 | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` | 4 | punkty E01-23 (sekcje 5.3), E01-35 (RL-12) i E01-36 (5.2, 5.10, BD-07) przez wyszukiwanie po identyfikatorach; reszta nie czytana |
| AN1T | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md` | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` | 4 | w calosci |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` | `785f9e30f8a7491086aa04816791d0264c22f66819d3e52f153cd497fe01f43e` | 4 | sekcje L-02, L-03, L-06, L-12, L-17, wersje A i B punktu R-08 oraz pytania AN3 Q12 i AN3 Q24; reszta nie czytana |
| AN3T | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/tabela_rozbieznosci.md` | `2126bfb0cc8a01916201121b6548ffdc69e3710ec964a233aa4cd0b5c846e8c3` | 4 | naglowek i wyszukiwanie po identyfikatorach (R-08, R-50, R-51, R-62, R-66, R-67) |
| PRZEG | `docs/przeglad-2026-11-27/scena1_flow.md` | `03d2270c14af86c1fe6009b78f91560a7c606b5e5dc941e986cedfcb13590097` | 4 | L55-100 (rozbieznosci swiatla i murka w Scenie 1) |
| P002 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` | produkt, zrodlo historyczne (narzedzie Kling; ECHO-048) | sek. 1-4.2 (L63-194), wiersze osi czasu z sek. 4.3 cytowane w 5.1.3 (E002, E007, E008, E011, E015, E030, E052, E054, E102, E115-E118; L195-L327), prompty K01 i K08 w calosci (m.in. L882), K02-K07 selektywnie (Shot, Location, Camera, Timeline; m.in. L429 i L433 w K02), sek. 7-8 (L956-1018); uzyte tylko do czasow i opisu ujec Sceny 1, nie do twierdzen o mozliwosciach narzedzia |
| A01 | `docs/produkcja/pakiet/A01_biblia_serialu.md` | `c336c7ed79a7731e9f8872db5982fc0625e73a2649f1069453ffd427ea29d684` | pakiet | sek. 0.1-0.5, 2.1-2.2, 5.4, 6, 7 (fragmenty L1-125, L175-229, L450-478, L530-745) |
| RS1 | `docs/research/ZERO-RESEARCH-001-porownanie-generatorow-wideo/seedance.md` | `8b96637c192a59720af293fada9c31fb811b73c4c79f88710f3ea10bb21a75a0` | badanie (rz.1) | tabela modeli (L18), rachunek kosztu z 24 fps (L27), wejscie wideo i jezyki (L55-L58) |
| RS2 | `docs/research/ZERO-RESEARCH-002-audio-i-jezyk-polski/seedance.md` | `7eb598b6da6a9eed173ca113ef64f93eec5048ded4d38d01fb3a020ab1ccf7dd` | badanie (rz.1) | tabela pol audio i jezyka (L16-L33), uzasadnienia pol 1-8 (L39-L54) |
| RS3 | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/seedance.md` | `534edcb5f8c6e10c9ada819300b4ebcf5e6d7623db80255bd5a97ef5d8726239` | badanie (rz.1) | sek. 1 (L29), sek. 2 (L41), sek. 3 (L48), sek. 4 zakres API (L59-L69) |
| R005 | `docs/research/ZERO-RESEARCH-005-zestawienie-zbiorcze/zestawienie_zbiorcze.md` | `a83887cee35b637973197bad62f1025420419fd378e06c2a1acb2969ae902df2` | badanie | sek. 1.1 (wskazanie Seedance 2.5 jako najnowszej generacji, L26) |
| NOTA | `A/ZERO_E01_produkcja/01_nota_rezyserska.md` | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` | 4 | w calosci |
| OPIS | `A/ZERO_E01_produkcja/03_opisy_wizualne_scen.md` | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` | 4 | w calosci |
| DZW | `A/ZERO_E01_produkcja/04_dzwiek_i_muzyka.md` | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` | 4 | w calosci |
| INS | `A/ZERO_E01_produkcja/05_inserty_closeup.md` | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` | 4 | w calosci |
| PRZ | `A/ZERO_E01_produkcja/06_przejscia_scen.md` | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` | 4 | L1-130 (pary scen cytowane w 7.4); reszta przez A01 sek. 7.5 |
| NTECH | `A/ZERO_E01_produkcja/08_noty_techniczne.md` | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` | 4 | w calosci |
| ROZP | `A/ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` | 4 | L1-172 (Scena 1 i poczatek Sceny 2), L257-330 i spis naglowkow ujec; reszta nie czytana |
| F1 | `A/ZERO_produkcja_flow/ZERO_VEO3_E01_Scena1_FULL_ENG.md` | `888eb9ca8845f3969d435720288eb2348c61654e20e1da80128af024e1179f88` | 4 (narzedzie Veo, nie Kling) | L1-60, L76-130, L170-200 i wyszukiwanie; blok BACKGROUND LOCK i LIGHTING Sceny 1 |
| INTRO | `A/ZERO_produkcja_flow/ZERO_VEO3_INTRO_czolowka_ENG.md` | `c1b3f1c426d74963d5093538aa9ce03146d279485520e3aa8f37c821a2c2aebe` | 4 (czolowka, poza zakresem E01) | L395-L440 (kadr, murek, swiatlo i kamera czolowki przy tym samym murku) |
| CZOL | `A/ZERO_produkcja_flow/ZERO_czolowka.md` | `c559f138f39308debe4b55757f2caf0799bbcfbe6d025716d2435bf628efbcaa` | 4 (czolowka, poza zakresem E01) | wyszukiwanie (murek, Nowy Swiat) |
| UAF | `A/ZERO_produkcja_flow/ZERO_instrukcje_dla_agenta_Flow.md` | `ccd9f2ee35ebe96881502882c1ebaa330201d334dcd4b78f5f36fcaa35427022` | 4 | L1-60 |
| UIF | `U/9db824e4-ZERO_INSTRUKCJA_Flow_scena1_ciaglosc.md` | `2ccc9273c40ea24c0869bf53b89a72a977592b4ca4a4107efab402ec64acc3f6` | 4 | L1-60 |
| BP1 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP1_beaty_7s_ENG.md` | `32a97427a95e99ce8303b167ff0ce6c880c7cbad5939ad2dd72cc3e45ccd750a` | 4 | naglowek, SCENE CONSTANTS, beaty 0-4 |
| BP2 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP2_beaty_7s_ENG.md` | `e83d2855963f30d078ea2ca1f4ac5193697b839146a665a59b9539e0940288dd` | 4 | naglowek, SCENE CONSTANTS |
| BP3 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP3_beaty_7s_ENG.md` | `56546b754f9e23c22623501196cc8363f095b0605a3a516ba68592190f1fa8e6` | 4 | wyszukiwanie (lokacje i swiatlo) |
| BP4 | `A/ZERO_produkcja_flow/ZERO_E01_BlokP4_beaty_7s_ENG.md` | `04073e7326f84c3ce93fa0ba0a348aca926e73933e6ae3f34fe87870cd9123bf` | 4 | wyszukiwanie (lokacje i swiatlo) |
| BS2 | `A/ZERO_produkcja_flow/ZERO_E01_Scena2_beaty_7s_ENG.md` | `a8250b53ecb882f52b26575af8ec4ed32b5d08a936bbcc410a3f88dbe3439c87` | 4 | naglowek i wyszukiwanie |
| BS3 | `A/ZERO_produkcja_flow/ZERO_E01_Scena3_beaty_7s_ENG.md` | `1f2d121f12ba7ebc7b58ee0cc87b889c68b7e018e46348a2e06b586310167955` | 4 | L1-50 |
| BS4 | `A/ZERO_produkcja_flow/ZERO_E01_Scena4_beaty_7s_ENG.md` | `22b186d544448e7c9bc16ffea451ea1302849e96b98f413ee526f62997e59dc2` | 4 | naglowek i wyszukiwanie |
| BS5 | `A/ZERO_produkcja_flow/ZERO_E01_Scena5_beaty_7s_ENG.md` | `42b4908c41cc8604ee819e7641524daf6d7057116e84a3f81a1993fe41da8615` | 4 | naglowek i wyszukiwanie |
| BS7 | `A/ZERO_produkcja_flow/ZERO_E01_Scena7_beaty_7s_ENG.md` | `5662cc20cce38f1fd25208dc71cbb18444b34cf8ae454b37e3dd267ab22fe9f4` | 4 | naglowek i wyszukiwanie |
| BS8 | `A/ZERO_produkcja_flow/ZERO_E01_Scena8_beaty_7s_ENG.md` | `af13d7eb64396c4330691cf9fa7ffcaa93b19c843207c4985f65d5123a706c14` | 4 | naglowek i wyszukiwanie |
| BS9 | `A/ZERO_produkcja_flow/ZERO_E01_Scena9_beaty_7s_ENG.md` | `d0be3797279dec876b5af6893cb5abe417846a1ffcd6df52d1d853b1df8692c0` | 4 | L1-70 |
| BS10 | `A/ZERO_produkcja_flow/ZERO_E01_Scena10_beaty_7s_ENG.md` | `1959235d6a6e0295daf079f6f149109c6353f5e66564056de5f83ef33d5c0075` | 4 | L1-89 |
| BS11 | `A/ZERO_produkcja_flow/ZERO_E01_Scena11_beaty_7s_ENG.md` | `9a54b90df436e1d7e9cbb382ae28c117b1bbbf0da6b5ef1c9822a0e15a986bad` | 4 | naglowek i wyszukiwanie |
| BS12 | `A/ZERO_produkcja_flow/ZERO_E01_Scena12_beaty_7s_ENG.md` | `32373b6aecd78e4f541e7249d2ffa920795831c37634223e8c4d7714f053161b` | 4 | naglowek i wyszukiwanie |
| BZD | `A/ZERO_produkcja_flow/ZERO_E01_ZeroDay_beaty_7s_ENG.md` | `afe204abfd4a9a5934f9b3989c97c320b22bb607c248573c75dc7e48c828e165` | 4 | naglowek i beaty 1-7 |

**Pliki pakietu `docs/produkcja/pakiet/`.** Zrodlem numeracji miejsc `LK-nn` i kadrow `KB-nn`, `KP-nn` jest `docs/produkcja/pakiet/A01_biblia_serialu.md` (skrot A01 w tabeli). Pozostale pliki pakietu nie sa zrodlem faktow tego pliku; ich sciezki i powiazania podaje sekcja 13. Pliki wejsciowe z listy zlecenia, z ktorych ten plik nie czerpie faktow: `docs/przeglad-2026-11-27/` poza `scena1_flow.md`, pozostale beaty i klipy Sceny 1, metoda A/B, porownanie Veo vs Kling, konsultacja scenariuszowa, rozpiska sekundowa poza wskazanymi liniami.

## 3. Zasady wspolne i granice narzedzia

### 3.1 Zasady wspolne kart lokacji

| ID | Zasada | Uzasadnienie / zrodlo |
|---|---|---|
| ZL-01 | Karta lokacji jest specyfikacja, nie obrazem: opis, uklad, swiatlo, kolor, scenografia, dzwiek, ograniczenia kamery, set lock i lista plansz do przygotowania. Zadne obrazy nie powstaly. | zlecenie (ZADANIE); ZLEC L15 |
| ZL-02 | **Plansza referencyjna (REF) jest nadrzedna wobec opisu slownego dopiero po akceptacji wlasciciela.** Do akceptacji obowiazuje karta. Uklad na planszy musi byc zgodny z set lock. | PROPOZYCJA REZYSERSKA; powod: `seed` daje tylko «similar results» (RS3 L68; GL-06), wiec sam powtorzony tekst nie jest zadna gwarancja stalosci; czy sam opis slowny albo plansza (`first_frame`, `reference_image`) utrzymuje tlo i uklad miedzy klipami: BRAK DANYCH (BD-02) |
| ZL-03 | Kazdy prompt lokacji zaczyna sie blokiem `LOCATION LOCK` z karty (EN, do wklejenia) i konczy blokiem `Avoid` z karty (m.in. «no BGM», «no subtitles», GL-07). Wzorzec: bloki `Location` i `Avoid` w promptach `P002` (sek. 5; plik Sceny 1 dla Klinga, zrodlo historyczne). | PROPOZYCJA REZYSERSKA (nazwa bloku); format z P002 |
| ZL-04 | Tlo jest statyczne i identyczne w calym klipie i miedzy klipami; ruchome sa tylko elementy z listy "ruchome dozwolone" karty. | «The background is STATIC and IDENTICAL within each clip and across clips.» (UAF L36); zasada Z4 w P002 |
| ZL-05 | Bez muzyki i bez napisow w klipie (negacje w prompcie, GL-07); teksty ekranowe w montazu. Ostateczna regula audio nalezy do wlasciciela. | A01 ZS-01, ZS-07; ECHO-008; «w kazdym prompcie jawnie "no background music"» (P002 L102) |
| ZL-06 | Kadry bez postaci nie maja referencji postaci; plansza lokacji wchodzi jako `first_frame` (tryb klatek) albo jako `reference_image` (tryb referencji); obu naraz w jednym zadaniu nie ma (GL-01, GL-02). | GL-01, GL-02 (RS3 L60-L62) |
| ZL-07 | Kanon lokacji wynika z naglowkow i opisow scenariusza E01. Wszystko, czego SC nie mowi (kolory, meble, uklad, godziny, pora roku), jest PROPOZYCJA REZYSERSKA albo BRAK DANYCH. | WYBORY G2, G3; zlecenie (REGULA) |
| ZL-08 | Realne marki i instytucje (PSE, WHO, ESA, TVN, TVN24, CNN, Szpital Bielanski, Uniwersytet Warszawski, przewoznik tramwajowy): na planszach bez czytelnych logotypow i napisow; decyzja o nazwach i fikcyjnych odpowiednikach nalezy do wlasciciela (A01 ZS-18, Q9 w A01; PLAN D15). | «Logo stacji: TVN, TVN24, CNN — lub fikcyjne odpowiedniki jeśli wymaga clearance» (NTECH L49) |

### 3.2 Granice narzedzia istotne dla lokacji (tylko z zatwierdzonych badan)

Nie jest to ranking ani rekomendacja narzedzia (ECHO-027). Granice dotycza Seedance 2.5 (ECHO-048; wskazanie generacji: R005 L26). Odnosniki: `RS3` L59-L69 = sek. 4 "Zakres API wzgledem aplikacji"; `RS2` L39-L54 = uzasadnienia pol audio, jezyka i trybow; `RS1` L18, L27, L56 = tabela modeli, rachunek z 24 fps, wejscie wideo. Precyzja do milisekundy to plan i kryterium kontroli, a nie gwarancja modelu (ECHO-036; A01 ZS-15).

| ID | Granica | Odnosnik | Skutek dla lokacji |
|---|---|---|---|
| GL-01 | Obraz do wideo: klatka startowa `first_frame` (wszystkie modele serii), klatka koncowa `last_frame` w Seedance 2.5 | «`role: "first_frame"`» (RS3 L60); «`role: "last_frame"`» (RS3 L61) | plansza lokacji moze byc klatka startowa klipu bez postaci; `last_frame` do domykania ruchu i match cutow |
| GL-02 | Obrazy referencyjne `reference_image`: w Seedance 2.5 1-30 obrazow; tryb klatek (first/last frame) i tryb referencji nie lacza sie w jednym zadaniu. Czy `reference_image` utrzymuje stale tlo miedzy klipami: **BRAK DANYCH** (BD-02) | «Seedance 2.5: 1-30 obrazow» (RS3 L62); «mutually exclusive scenarios and cannot be mixed» (RS2 L54) | w klipie z postaciami plansza lokacji jest albo jednym z `reference_image` (obok referencji postaci), albo klatka startowa; nigdy oba naraz. Czy klatka startowa albo `reference_image` utrzymuje tozsamosc i uklad lokacji, nie wiadomo (BD-02): to ZALOZENIE do testu zerowego (6.1 pkt 3); wybor trybu: Q14 |
| GL-03 | Dlugosc klipu 4-30 s lub `-1` (auto) w Seedance 2.5 | «2.5: 4-30 s lub `-1` (auto)» (RS3 L66) | kadr bez postaci ma co najmniej 4 s; krotszy insert powstaje przez docinanie w montazu (np. K03 w 5.1.3) |
| GL-04 | Przedluzanie klipu: TAK w Seedance 2.5 (wejscie wideo lacznie do 30 s, `ratio` tylko `adaptive`); drozsze, bo tokeny licza sie od sumy wejscia i wyjscia | «omni_reference_task_type: "extend"» (RS3 L63); «tokeny licza sie od sumy czasu wejscia i wyjscia» (RS1 L56) | dluzszy kadr lokacji = jeden klip do 30 s albo lancuch klipow, w ktorym klatka startowa = ostatnia klatka poprzedniego (`return_last_frame`, RS3 L41); przedluzanie wideo to osobna opcja kosztowa, nie wybrana tutaj |
| GL-05 | Proporcje `ratio` m.in. 16:9; w trybach obraz-do-wideo, przedluzania i edycji w Seedance 2.5 tylko `adaptive`. Znaczenie `adaptive` w badaniach nie jest opisane: **BRAK DANYCH** (BD-12) | «w 2.5 dla I2V/extend/edit tylko `adaptive`» (RS3 L67) | wszystkie plansze w 16:9; ZALOZENIE do sprawdzenia w tescie: proporcje klipu wynikaja z obrazu wejsciowego |
| GL-06 | Parametr `seed` istnieje (domyslnie -1 = losowy); ten sam seed daje podobny, nie identyczny wynik | «similar results» (RS3 L68) | seed i numer proby zapisywane w dzienniku; sam seed ani powtorzony tekst nie gwarantuje stalosci lokacji; czy ja daje plansza: BRAK DANYCH (BD-02), ZALOZENIE do testu zerowego (6.1 pkt 3) |
| GL-07 | Audio: `generate_audio` domyslnie wlaczone (glos, efekty i muzyka tla generowane z opisu i obrazu); calosc wylaczana tylko `generate_audio: false`; zakaz muzyki i napisow promptem dziala, ale bez gwarancji | «automatically generate matching human voice, sound effects and background music» (RS2 L39); «Negative constraints are supported for subtitles and audio control» (RS2 L48); «niegwarantowane» (RS2 L48) | dzwiek tla lokacji opisujemy w prompcie; negacje (m.in. "no BGM", "no subtitles") na poczatku i na koncu promptu (obejscie opisane w RS2 L48); "no intelligible speech" w kadrach bez postaci to PROPOZYCJA, bo model moze dodac glos z wlasnej inicjatywy |
| GL-08 | Parametr `camera_fixed` istnieje; jego skutecznosc oraz skutecznosc ruchow kamery zadanych promptem (stabilnosc, ciecia wewnatrz klipu): **BRAK DANYCH** (szukano: RS1, RS2, RS3, R005) | «camera_fixed» (RS3 L69) | ruchy kamery w kartach to propozycje do promptu; domyslnie kamera nieruchoma lub bardzo powolny ruch; kontrola ciec po wygenerowaniu (karta 6.2) |
| GL-09 | Obrazy i wideo referencyjne z prawdziwymi twarzami nie sa przyjmowane bezposrednio | «nie przyjmuja bezposrednio obrazow/wideo referencyjnych z prawdziwymi twarzami» (RS3 L29) | plansze lokacji bez rozpoznawalnych twarzy (zdjecia z planu tylko bez ludzi); tlum i statysci w tle powstaja z opisu, nie z referencji twarzy |
| GL-10 | Wyjscie: 24 fps; rozdzielczosci 480p, 720p, 1080p, 4k w Seedance 2.5; tryb `draft` = podglad 480p | «Frame rate = 24 fps» (RS1 L27); «480p, 720p, 1080p, 4k» (RS3 L65); «draft (podglad 480p» (RS3 L69) | plansze w rozdzielczosci co najmniej docelowej (ZALOZENIE; wartosc docelowa wybiera wlasciciel); proby tla w trybie draft przed finalnym (PROPOZYCJA) |
| GL-11 | Polski jako jezyk mowy: **BRAK DANYCH** (nie ma go na liscie 11 jezykow, dostawca nie pisze "nie"); prompt po angielsku | «nie ma go na liscie 11 jezykow» (RS2 L24) | polski glos spoza modelu (ECHO-048); w kadrach lokacji nie ma mowy postaci; glosy w tle tylko jako nierozroznialny szmer (PROPOZYCJA) |

**BRAK DANYCH wspolny dla wszystkich kart** (szukano: RS1, RS2, RS3, R005 i AN3 L-17): limit dlugosci pola promptu; czytelnosc tekstu generowanego w obrazie (szyldy, napisy na ekranach); filtry tresci dla lokacji (BSL-4 z fiolka, szpital z pacjentem z wysypka, realne instytucje); skutecznosc ruchu kamery i `camera_fixed` (GL-08); utrzymywanie tla i ukladu przez `reference_image` i `first_frame` miedzy klipami (BD-02); znaczenie `adaptive` (GL-05) — razem BD-02 i BD-12 w sekcji 10.

## 4. Mapa pokrycia i os lokacji w odcinku

### 4.1 Pokrycie miejsc z A01 (sekcja 5.4) kartami tego pliku

Kazde z miejsc `LK-01`..`LK-24` z A01 ma karte pelna (5.1-5.10) albo skrocona (5.11). Karta pelna = wszystkie pola zlecenia; skrocona = te same pola w jednym wierszu tabeli 5.11.

| LK (A01) | Miejsce | Segmenty | Karta | Poziom |
|---|---|---|---|---|
| LK-01 | Nowy Swiat, murek przed budynkiem uczelni | S1 | KL-01 | pelna (szczegolowo) |
| LK-02 | Centrum Dyspozytorskie PSE | S2, S5, S6, S11, S14 | KL-02 | pelna |
| LK-03 | Wydzial Biologii UW: korytarz i gabinet Dabrowskiego | P1 | KL-05 | pelna |
| LK-04 | Laboratorium UW i mieszkanie (kuchnia) | P2 | KL-05 (laboratorium), KL-06 (kuchnia) | pelna |
| LK-05 | Korytarz wydzialu, gabinet, mieszkanie (kuchnia) | P3 | KL-05, KL-06 | pelna |
| LK-06 | Laboratorium BSL-4, Oslo | S3 | KL-03 | pelna |
| LK-07 | Mieszkanie Very, Oslo | S8 | KL-11 (wiersz O1) | skrocona |
| LK-08 | Gabinet uniwersytecki, mieszkanie i laboratorium nocne w Oslo | P4 | KL-11 (wiersz O2) | skrocona |
| LK-09 | Szpital Bielanski, oddzial chorob zakaznych | S4, S7 | KL-04 (04a korytarz, 04b sala pacjenta, 04c sala wideokonferencji) | pelna |
| LK-10 | Szpital Bielanski, OIT | S12 | KL-04 (04d) | pelna |
| LK-11 | Szpital Bielanski, korytarz | S13 | KL-04 (04a) | pelna |
| LK-12 | Salon Marty | S9 | KL-07 | pelna |
| LK-13 | Pokoj Karoliny | S10 | KL-08 | pelna |
| LK-14 | Studio informacyjne TV | W-10, W-7, W-5, W-1 | KL-09 | pelna |
| LK-15 | Kolejki przed szpitalem i apteka | W-7 | KL-11 (wiersz O3) | skrocona |
| LK-16 | Mapa swiata (ekran) | S14 | KL-10 | pelna |
| LK-17 | WHO: podium i Genewa | S14 | KL-11 (wiersz O4) | skrocona |
| LK-18 | Ulice Warszawy (puste) | S14 | KL-01 (stan Zero Day), KL-11 (wiersz O5) | pelna (stan) i skrocona |
| LK-19 | Szpital, korytarz (Aga biegnie) | S14 | KL-04 (04a) | pelna |
| LK-20 | Mieszkanie Karoliny | S14 | KL-08 (stan Zero Day) | pelna |
| LK-21 | Hotel w Oslo | S14 | KL-11 (wiersz O6) | skrocona |
| LK-22 | Centrum dowodzenia ESA, Darmstadt | S14 | KL-11 (wiersz O7) | skrocona |
| LK-23 | Laboratorium (Aga przy stole) | S14 | KL-11 (wiersz O8) | skrocona |
| LK-24 | Baltyk, poklad gazowca LNG | S15 | KL-11 (wiersz O9) | skrocona |

### 4.2 Os lokacji w kolejnosci scenariusza (T i pora wg SC)

Pora dnia i T podane tylko tam, gdzie SC je zapisuje; "brak" = SC milczy (BRAK DANYCH, nie uzupelniamy). Regula nadrzedna: lokacja ma stale elementy niezalezne od pory i stany zalezne od segmentu (karty, wiersz "Stany").

| Segment | Naglowek / T i pora (cytat SC) | Karta |
|---|---|---|
| S1 | «EXT./INT. WARSZAWA -- RANEK, ZWYKŁY DZIEŃ» (SC L63); T: brak | KL-01 |
| S2 | «INT. CENTRUM DYSPOZYTORSKIE PSE, WARSZAWA -- TO SAMO RANO» (SC L127); T: brak | KL-02 |
| P1 | «INT. KORYTARZ WYDZIAŁU BIOLOGII UW / GABINET DĄBROWSKIEGO -- PRZESZŁOŚĆ» (SC L182); pora: brak | KL-05 |
| S3 | «INT. LABORATORIUM BIOSAFETY LEVEL 4, OSLO -- TERAŹNIEJSZOŚĆ» (SC L258); «T MINUS 14 DNI» (SC L259); pora: brak | KL-03 |
| S4 | «INT. SZPITAL BIELAŃSKI, ODDZIAŁ CHORÓB ZAKAŹNYCH -- RANEK» (SC L293); «T MINUS 9 DNI» (SC L294) | KL-04 (04a, 04b) |
| W-10 | «WSTAWKA MEDIALNA -- T MINUS 10 DNI  [CZAS: ok. 0,75 min]» (SC L351) | KL-09 |
| S5 | «INT. CENTRUM PSE -- POPOŁUDNIE» (SC L370); «T MINUS 9 DNI» (SC L371) | KL-02 |
| P2 | «INT. LABORATORIUM UW / MIESZKANIE -- PRZESZŁOŚĆ» (SC L428); laboratorium: «Laboratorium, późny wieczór.» (SC L434) | KL-05, KL-06 |
| S6 | «INT. CENTRUM PSE -- POPOŁUDNIE» (SC L532); «T MINUS 9 DNI» (SC L533) | KL-02 |
| W-7 | «WSTAWKA MEDIALNA -- T MINUS 7 DNI  [CZAS: ok. 1 min]» (SC L588) | KL-09, KL-11 (O3) |
| P3 | «INT. KORYTARZ WYDZIAŁU / GABINET / MIESZKANIE -- PRZESZŁOŚĆ» (SC L612); mieszkanie «Wieczór.» (SC L634) | KL-05, KL-06 |
| S7 | «INT. SZPITAL BIELAŃSKI, ODDZIAŁ CHORÓB ZAKAŹNYCH -- WIECZÓR» (SC L766); «T MINUS 7 DNI» (SC L767) | KL-04 (04c) |
| S8 | «INT. MIESZKANIE VERY, OSLO -- WIECZÓR» (SC L807); «T MINUS 8 DNI» (SC L808) | KL-11 (O1) |
| W-5 | «WSTAWKA MEDIALNA -- T MINUS 5 DNI  [CZAS: ok. 1 min]» (SC L837) | KL-09 |
| P4 | «INT. GABINET W OSLO / MIESZKANIE W OSLO -- PRZESZŁOŚĆ» (SC L866); «Laboratorium. Noc.» (SC L907) | KL-11 (O2) |
| S9 | «INT. SALON MARTY -- WIECZÓR» (SC L927); «T MINUS 6 DNI» (SC L928) | KL-07 |
| S10 | «INT. POKÓJ KAROLINY -- POPOŁUDNIE» (SC L976); «T MINUS 5 DNI» (SC L977) | KL-08 |
| S11 | «INT. CENTRUM PSE -- RANEK» (SC L1006); «T MINUS 4 DNI» (SC L1007) | KL-02 |
| S12 | «INT. SZPITAL BIELAŃSKI, OIT -- NOC» (SC L1049); «T MINUS 2 DNI» (SC L1050) | KL-04 (04d) |
| S13 | «INT. SZPITAL BIELAŃSKI, KORYTARZ -- ŚWIT» (SC L1107); «T MINUS 1 DZIEŃ» (SC L1108) | KL-04 (04a) |
| W-1 | «WSTAWKA MEDIALNA -- T MINUS 1 DZIEŃ  [CZAS: ok. 0,75 min]» (SC L1140) | KL-09 |
| S14 | «SCENA 14 -- ZERO DAY  [CZAS: ok. 4 min]» (SC L1157); «MONTAŻ -- T ZERO» (SC L1158) | KL-10, KL-01, KL-02, KL-04, KL-08, KL-11 |
| S15 | «EXT. BAŁTYK / POKŁAD GAZOWCA LNG -- ŚWIT» (SC L1227); «T PLUS 8» (SC L1228) | KL-11 (O9) |

## 5. Karty lokacji

Kazda karta ma: **opis**, **uklad przestrzenny**, **swiatlo i pore**, **kolor**, **scenografie i rekwizyty**, **dzwiek tla**, **ograniczenia kamery**, **set lock** (co nie moze sie zmieniac), **stany** (co wolno zmieniac miedzy segmentami) i **liste plansz referencyjnych do przygotowania** z opisami do wygenerowania (PROPOZYCJA REZYSERSKA; zadnej planszy nie wygenerowano). Opisy do promptow (EN) sa PROPOZYCJA REZYSERSKA (G2: nie sa kanonem). Kolory w hex sa ZALOZENIEM orientacyjnym do kalibracji w tescie, nie wartoscia ze zrodel; czesc z nich roznie sie od probek A02 (RL-18, 9.1; Q15).

### 5.1 KL-01 Nowy Swiat z murkiem (S1; stan Zero Day w S14) — karta szczegolowa

#### 5.1.1 Karta

| Pole | Wartosc |
|---|---|
| Segmenty i status | S1 w calosci [SC]; S14 «Ulice Warszawy. Puste. Jeden pies bez smyczy.» (SC L1169) — SC nie wskazuje, ze to Nowy Swiat (RL-10; kadr rymu = KP-06 w A01, PROPOZYCJA). Naglowek: «EXT./INT. WARSZAWA -- RANEK, ZWYKŁY DZIEŃ» (SC L63). Klipy Sceny 1: K01-K08 (`P002`). |
| Opis [SC] | «Warszawa z zewnątrz. Tramwaj na Nowym Świecie. Ludzie z kawami» (SC L68); «na wynos, rowery, psy na smyczach, mężczyźni i kobiety razem,» (SC L69); «śmiech przy stolikach. Zwykły ranek.» (SC L70); murek: «KAROLINA i MICHAŁ siedzą na murku przed budynkiem uczelni.» (SC L72). Ida «w stronę budynku» (SC L119); koniec sceny: «Kamera zostaje na pustym murku przez chwilę.» (SC L122), «Świat trwa. Ciepło. Kompletność.» (SC L123). |
| Opis szczegolowy [R4, NIEPOTWIERDZONE; narzedzie Veo, uzyty tylko jako opis miejsca] | Fragment ulicy z jasnymi kremowo-bezowymi kamienicami 3-4 pietra z neoklasycznymi pilastrami i witrynami parteru (ksiegarnia, kawiarnia, apteka); jedna linia tramwajowa posrodku ulicy z siecia trakcyjna i drewnianymi slupami; szeroki chodnik z kostki; niski szary kamienny murek na pierwszym planie: «with pale cream-and-beige historic tenement facades 3–4 stories tall, neoclassical» (F1 L81), «pilasters, and ground-floor shopfronts with large display windows (bookshop,» (F1 L82), «overhead wires and wooden-pole supports. Wide cobblestone sidewalk. A low (knee-» (F1 L84). Konkretna ulica i numeracja budynkow: **BRAK DANYCH** (szukano: SC, F1, P002, A01). Realna topografia Nowego Swiatu (tor tramwajowy, kierunek ulicy) nie byla weryfikowana (zakaz sieci); obowiazuje SC («Tramwaj na Nowym Świecie», SC L68). |
| Uklad przestrzenny [PROPOZYCJA REZYSERSKA] | Zrodla nie definiuja ukladu wzajemnego: murka, budynku uczelni, torowiska i kamery. F1 L85-L86 i INTRO L397 (torowisko: INTRO L412) daja widok "murek na pierwszym planie, ulica z torowiskiem w tle"; `P002` K02 mowi, ze para patrzy na ulice («both look calmly at the street», P002 L429), a K07 wymaga wejscia do uczelni «widziane od murku» (P002 L122) i marszu od kamery ku wejsciu. Tych wymogow nie spelnia jeden widok frontalny (RL-13); propozycja kompromisu (widok ukosny) jest w 5.1.2. Rozbieznosc i ryzyko swiatla: RL-02, RL-03; pytanie ZERO-PAKIET-005-Q1. |
| Swiatlo i pora | Pora: ranek [SC L63]. Barwy: «Barwy: złociste, nasycone. To jest świat, który działa.» (SC L66). Kierunek swiatla [R4 + P002]: nisko z LEWEJ, dlugie miekkie cienie na prawo: «from the LEFT, slightly in front of the» (F1 L108), «reflections — cool-warm ambient. Long soft shadows fall toward the RIGHT of» (F1 L112); regula Z5 w `P002` (L99). Wysokosc slonca ok. 20 stopni, temperatura ok. 4800-5200 K: «Color temperature approximately 4800–5200 K — slightly golden,» (F1 L95), «subjects, at approximately 20 degrees above the horizon. Effect on subjects:» (F1 L109) — wartosci rz.4 do kalibracji. Pora roku: SC milczy; «Natural golden spring-morning light, low and from the LEFT; long soft shadows;» (UAF L41); «(wiosna lub wczesne lato» (NTECH L113) — BD-01, pytanie Q2. Kierunek swiatla w czolowce jest inny: RL-02. |
| Kolor [PROPOZYCJA REZYSERSKA; hex = ZALOZENIE] | Fasady kremowe `#E8DCC0` i bezowe `#D9C9A8`; murek szary kamienny `#8F8F8A` (zimny punkt zakotwiczenia: «warm cream facades, warm yellow sweater popping, cool» (F1 L98)); tramwaj zolty `#F0C02E`; niebo jasnobekitne `#CFE0EA`; cienie cieple taupe `#7A6A58` (podniesione czernie, bez dociskania). Akcent kostiumowy w kadrze: jasnozolty sweter Michala «On ma sweter -- jasnożółty, z nadrukiem dinozaura w okularach.» (SC L73). Strój Karoliny jest poza karta lokacji: scenariusz go nie opisuje, a rz.4 podaje tylko «a GREEN jacket over a cream/light top.» (UAF L25), co AN3 R-08 i pytanie AN3 Q24 traktuja jako otwarta decyzje kanoniczna (plan kostiumow); karta nie ustala koloru stroju Karoliny (patrz `A03_biblia_postaci.md`). Zasada: look naturalistyczny, bez ciezkiej korekty (rz.4: «No heavy LUT — the look is naturalistic,» F1 L99). Skala look-u calego odcinka: `A02_przewodnik_wizualny.md`. |
| Scenografia i rekwizyty [SC + R4] | Tramwaj zolty (jeden w kadrze naraz) [SC L68; kolor: P002 Z4]; siec trakcyjna i slupy [R4]; stoliki kawiarniane i smiech przy nich [SC L70]; kawy na wynos, rowery, psy na smyczach [SC L69]; golebie na bruku [R4: «pigeons on the cobblestones.» F1 L90]; szyldy i witryny **bez czytelnego tekstu** [ZL-08, ZS-07; czytelnosc tekstu w obrazie BD wspolny]. Wejscie do budynku uczelni z drzwiami i schodkami: kanon tylko «budynkiem uczelni» (SC L72) i «w stronę budynku» (SC L119); wyglad **BRAK DANYCH** (PROPOZYCJA w REF-NS-03). Torba lub plecak Karoliny: SC milczy (P002 sek. 7 poz. 10), poza karta. |
| Dzwiek tla | Ambient miasta bez muzyki w klipie: «Audio: natural Warsaw street ambient only (trams, footsteps, distant voices,» (UAF L49); tramwaj, kroki po bruku, glosy, ptaki, dzwonek roweru, smiech przy stolikach (`P002` E007, E015, E011). Muzyka SC L65 («Muzyka: ciepła, ambientowa, miejska.») wchodzi najwyzej w montazu; ROZBIEZNOSC: «distant cafe music barely audible» (F1 L199) vs «NO music, NO score.» (UAF L50) — RL-04, A01 ZS-01. Szczegoly dzwieku: `A07_biblia_dzwieku.md`. |
| Ograniczenia kamery | K01: kamera z gory z powolnym zejsciem do poziomu ulicy («Ujęcie z góry — tramwaj na Nowym Świecie.» OPIS L8) — w Seedance 2.5 w trybie tekstowym [T2V] z ruchem w prompcie (skutecznosc: BRAK DANYCH, GL-08); K02-K06 kamera z reki, delikatna, wysokosc oczu (`P002`); K07 plan szeroki, lekki odjazd z reki; K08 statyw, nieruchoma (plansza `first_frame` K08: `P002` L123). F1 L123: wysokosc obiektywu ok. 160 cm («approximately 160 cm lens height») [R4]. Zakaz: odbicia lustrzanego kadru, ciec wewnatrz klipu, zmiany tla (`P002` Avoid). Ciaglosc miedzy klipami przez `first_frame` = ostatnia klatka poprzedniego (GL-04, GL-06); `first_frame` i referencje nie wchodza do jednego zadania (GL-02). 16:9 (GL-05). |
| Stany na osi | S1: miasto zywe, mieszane (kobiety i mezczyzni razem): «Statyści: mix płci» (NTECH L113), «W scenie 1 widać mężczyzn i kobiety razem» (NTECH L111). S14 (propozycja KP-06): ta sama architektura, ulica pusta, bez ruchu; beat Zero Day «Żaden tram.» (BZD L45, rz.4) jest zgodny z KP-06 (A01): ulica bez tramwaju. |

#### 5.1.2 Plan ukladu i widoki kamery [PROPOZYCJA REZYSERSKA]

Plan jest kompromisem miedzy `F1`/`INTRO` (murek na pierwszym planie, ulica z torowiskiem w tle), `P002` K02 (para patrzy na ulice) i `P002` K07 (wejscie do uczelni widziane od murku, para idzie od kamery ku wejsciu). **Zadne zrodlo nie definiuje ukladu**; po stronie ulicy kamera stoi **ukosnie** do linii muru, dzieki czemu w jednym kadrze sa front uczelni (po jednej stronie) i ulica z torowiskiem (po drugiej). Do akceptacji (Q1); po akceptacji obowiazuje plansza REF-NS-01.

```
   PLAN Z GORY (schemat, bez skali i stron swiata)

        +-----------------------------------+
        |  BUDYNEK UCZELNI        [wejscie] |     <- za murkiem; tlo W2
        +-----------------------------------+
        ======== MUREK (niski, szary) ========   <- para siedzi na nim, twarza ku ulicy i ku sobie
        chodnik z kostki (przechodnie)              <- przechodnie przechodza za murkiem i przed nim
        - - - - - - - - - - - - - - - - - - - -
        jezdnia z JEDNYM torowiskiem, siec         <- tramwaj
        - - - - - - - - - - - - - - - - - - - -
        kamienice po drugiej stronie ulicy         <- tlo W1 (za torowiskiem)

   KAMERA W1: na chodniku, ukosnie (ok. 45 stopni) do linii muru, wzdluz ulicy
   KAMERA W2: ta sama strona ulicy, obrocona ku budynkowi (K07)
```

| Widok | Opis | Klipy `P002` | Uwagi |
|---|---|---|---|
| W1 "ukosny wzdluz ulicy" | kamera na chodniku, wysokosc oczu, ukosnie do linii muru; w kadrze: murek z para (para na murku twarza ku ulicy i ku sobie, widoczna w 3/4), z jednej strony front uczelni, z drugiej ulica z torowiskiem i kamienicami po drugiej stronie | K02, K04, K05, K06, K08; koniec K01 | zgodny z P002 L429 (para patrzy na ulice) i z F1 L85-L86 (murek na pierwszym planie, ulica w tle) tylko czesciowo (RL-13); swiatlo z LEWEJ i lekko z przodu |
| W2 "ku wejsciu" | kamera na tej samej stronie ulicy, obrocona ku budynkowi; para odchodzi od kamery ku wejsciu | K07 | obrot osi wzgledem W1; swiatlo z lewej w obu widokach jest mozliwe tylko przy niewielkim obrocie (ZALOZENIE geometryczne: do ok. 45 stopni); przy wiekszym obrocie swiatlo wypada z innej strony (RL-03) |
| W3 "z gory" | kadr z powietrza, zejscie do poziomu ulicy; ten sam fragment ulicy | K01 | nie wymaga ukladu muru (mur moze byc poza kadrem do 6000 ms); `P002` E002-E012 |

**Strefy glebokosci widoku W1 [PROPOZYCJA REZYSERSKA]:** Z0 kamera i przechodnie najblizej (rozmyci, ruchomi); Z1 murek i para (srodek kadru; murek biegnie skosnie przez dolna czesc kadru); Z2 przechodnie za murkiem i chodnik; Z3 jezdnia z torowiskiem i tramwajem; Z4 fasady kamienic, front uczelni i niebo. Zadna strefa nie zmienia zawartosci stalej miedzy klipami.

#### 5.1.3 Nowy Swiat w ujeciach Sceny 1 (ms i klatki z `P002`; 24 fps wg RS1 L27)

Czasy i klatki przeniesione z `P002` (sek. 4.1 i 4.3); nie sa liczone od nowa. Podzial na klipy K01-K08 pochodzi z `P002` (plan pod Kling 4.0, zrodlo historyczne po ECHO-048): czasy i ujecia sa niezalezne od narzedzia, a granice klipow i tryby generowania nalezy potwierdzic w pliku sceny dla Seedance 2.5. Klipy odpowiadaja ujeciom rozpiski sekundowej U1-U8 (kolumna "ujecie rozpiski" w `P002` sek. 4.1; `ROZP` L10-L117). Kolumna "Widok / plansza" podaje tryb jako PROPOZYCJE REZYSERSKA: T = tekst bez referencji, R = tryb referencji (plansza lokacji jako `reference_image` obok referencji postaci), F = tryb klatek (`first_frame`); R i F nie lacza sie w jednym zadaniu (GL-02, Q14). Kolumna "zdarzenia lokacji" zawiera tylko to, co dotyczy miejsca (nie kwestie i nie mimike).

| Klip | Czas w scenie (ms) i klatki | Widok / plansza | Zdarzenia lokacji (czas w scenie) | Zrodlo |
|---|---|---|---|---|
| K01 | 0-9000, kl. 0-216 | W3, tryb T (bez referencji); wariant w trybie F: `first_frame` REF-NS-04 | wysoki widok z tramwajem 0-3000 (kl. 0-72); poziom fasad 3000-6000 (kl. 72-144); poziom ulicy 6000-9000 (kl. 144-216); przejazd tramwaju 1000-5000 (kl. 24-120); dzwonek roweru 6250-6750 (kl. 150-162) | «Nowy Swiat z gory, zejscie kamery do ulicy» (P002 L146); E002, E007, E008, E011, E015 |
| K02 | 9000-15000, kl. 216-360 | W1, tryb R: `reference_image` REF-NS-01 | kroki przechodnia za murkiem, z lewej do prawej: 10500-12500 (kl. 252-300) | «Dwojka na murku, plan sredni» (P002 L147); «footsteps of a passer-by behind the wall, left to right.» (P002 L433) |
| K03 | 15000-18000, kl. 360-432 | insert; tlo tylko jako rozmyte zlote bokeh (E030), bez planszy tla Nowego Swiatu; jedyna `reference_image` klipu to REF_SWETER_DINOZAUR (P002 L121; plansza spoza tej pozycji) | brak zdarzen lokacji; czas 3000 ms jest krotszy niz minimum klipu 4 s (GL-03): klip 4 s docinany w montazu albo laczony z sasiednim, decyzja w pliku sceny | «Insert: sweter z dinozaurem» (P002 L148) |
| K04 | 18000-38000, kl. 432-912 | W1, tryb F: `first_frame` = ostatnia klatka K02; ZALOZENIE do testu zerowego (BD-02): klatka startowa ma utrzymac tozsamosc postaci i lokacji, brak danych, ze utrzymuje; w `P002` ten klip uzywal Elements i `first_frame` naraz (P002 sek. 3), czego Seedance 2.5 nie laczy (GL-02) | ambient pod dialogiem; smiech przy murku 34500-36500 (kl. 828-876) | «Dialog: skad ten sweter» (P002 L149); E052, E054 |
| K05 | 38000-57000, kl. 912-1368 | W1, tryb R: `reference_image` REF-NS-01, bez `first_frame` | ambient; bez zdarzen lokacji | «Telefon od mamy» (P002 L150) |
| K06 | 57000-65000, kl. 1368-1560 | W1, tryb F: `first_frame` = ostatnia klatka K05 | ambient; para odchodzi od murku od 63375 ms (kl. 1521; E102) | «Rytual: kawa po wykladzie» (P002 L151) |
| K07 | 65000-70000, kl. 1560-1680 | W2, tryb R: `reference_image` REF-NS-03 | para ide ku wejsciu uczelni i znika w nim | «Plan szeroki: ida do budynku, Michal rozklada rece» (P002 L152) |
| K08 | 70000-75000, kl. 1680-1800 | W1, tryb F: `first_frame` REF-NS-02 | pusty murek; obraz: tramwaj za murkiem 72000-74000 (kl. 1728-1776) [E115]; kobieta przechodzi 74000-75000 (kl. 1776-1800), murek pusty [E117]; dzwiek: przejazd tramwaju do 74500 (kl. 1788) [E116], kroki kobiety od 74500 (kl. 1788) [E118] | «Pusty murek» (P002 L153); E115, E116, E117, E118 (sek. 4.3 pliku sceny) |

Czas Sceny 1 (75 s w `P002`) a deklaracja SC «CZAS: ok. 3,5 min» (SC L62): odstepstwo opisane w `P002` T1 (metraz calego E01: A01 RK-15); ta karta nie dodaje klipow miejskich ponad `P002` (wstawki miejskie to propozycje oznaczone PROP w sekcji 7.1; ich wejscie do osi wymaga decyzji P-1 z `P002` oraz pliku B07, sekcja 13).

#### 5.1.4 Set lock Nowego Swiatu (co NIE moze sie zmieniac)

Kazdy wiersz jest warunkiem kontroli po klipie (karta QA 6.2 tego pliku; pliki docelowe: A08, B05 i C02 w sekcji 13). "Zrodlo" mowi, skad wymog; "Status" czy jest to kanon, czy wymog produkcyjny.

| ID | Element stale | Wartosc | Zrodlo | Status |
|---|---|---|---|---|
| SL-NS-01 | Miejsce | jeden staly fragment Nowego Swiatu; zadnych innych ulic ani panoram | «A fixed stretch of Nowy Swiat street, Warsaw: pale historic tenement facades,» (UAF L33) | rz.4; P002 Z4 |
| SL-NS-02 | Fasady | kamienice kremowo-bezowe, 3-4 pietra, pilastry, witryny parteru; liczba, kolejnosc i wysokosc kamienic stale | F1 L81-L82 | rz.4 |
| SL-NS-03 | Torowisko | jedna linia, siec trakcyjna, slupy; jeden zolty tramwaj naraz | «overhead wires and wooden-pole supports. Wide cobblestone sidewalk. A low (knee-» (F1 L84); P002 Z4 | rz.4 + SC L68 |
| SL-NS-04 | Murek | niski szary kamienny; kamienne bloki, plaska nierowna gorna powierzchnia z drobnymi odpryskami; wysokosc jak na REF-NS-02 (zrodla roznia sie: RL-01); murek pusty ma byc pusty: bez torby, kubka, przedmiotu | «The wall is EMPTY. No person is sitting on it. No bag, no cup, no object of any kind on top.» (INTRO L406) | rz.4 + SC L72, L122 |
| SL-NS-05 | Budynek uczelni i wejscie | front uczelni za murkiem; wejscie w pelni widoczne w W2, na skraju kadru w W1; wyglad ustala REF-NS-03; zadnych tablic z czytelnym tekstem | SC L72, L119 | kanon (tylko istnienie); wyglad PROPOZYCJA |
| SL-NS-06 | Swiatlo | ranek, nisko z lewej w W1, cienie na prawo, ok. 4800-5200 K; jedna pora i jeden kierunek w calej Scenie 1; bez flary i sztucznego wypelnienia | F1 L95, L108, L112; UAF L41; SC L66 | rz.4 + SC (pora, barwa) |
| SL-NS-07 | Ruch tramwaju | jeden kierunek na scene (do wyboru: Q3); zadnych dwoch tramwajow naraz | RL-05 | rozbieznosc rz.4 |
| SL-NS-08 | Tlum | mieszany: kobiety i mezczyzni razem, rozny wiek, normalne ubrania, bez przesady | SC L69; NTECH L113 | kanon (mieszany swiat); detal rz.4 |
| SL-NS-09 | Ruchome dozwolone | tramwaj, przechodnie, rowery, pies na smyczy, golebie; nic innego | P002 Z4 (L98); F1 L88-L90 | rz.4 |
| SL-NS-10 | Teksty | zadnych napisow i logotypow w kadrze (szyldy nieczytelne); napis "ZERO" tylko w montazu | «never burn» (UAF L45); P002 Z8 (L102) | rz.4 |
| SL-NS-11 | Niebo i pogoda | pogodne, bez dramatycznych chmur, bez opadow | PROPOZYCJA REZYSERSKA (SC: «Zwykły ranek.» SC L70) | PROPOZYCJA |
| SL-NS-12 | Dzwiek | ambient miasta; bez muzyki w klipie | UAF L49-L50; A01 ZS-01 | rz.4; regula audio otwarta (ECHO-008) |

#### 5.1.5 Blok promptu `LOCATION LOCK` — Nowy Swiat (EN, do wklejenia; PROPOZYCJA REZYSERSKA)

Wersja zgodna z blokiem `Location` w `P002`, rozszerzona o elementy z set lock i o negacje dzwieku (GL-07). Linia `Reference` dotyczy tylko trybu referencji R; sposob odwolania do obrazu ("Image 1") wzorowany na przykladach z badan (np. «Image 1 depicts the protagonist John», RS2 L50), formalna skladnia: BRAK DANYCH. Zmiany wzgledem `P002` oznaczone w 5.1.6.

```text
Location: one fixed stretch of Nowy Swiat street in Warsaw on an ordinary warm morning: pale cream-and-beige historic tenement facades 3-4 storeys tall with neoclassical pilasters and ground-floor shopfronts (no readable signs), one tram line with overhead wires on poles, a wide cobblestone pavement, and a low grey dressed-stone wall (knee height, flat chipped top) in front of a university building. The background stays static and identical; only moving elements: one yellow tram, pedestrians (women and men together), cyclists, a dog on a leash, pigeons.
Light and look: natural golden morning light, low, from the LEFT, slightly in front of the subjects; long soft shadows falling to the right; warm saturated colours; fine film grain; 16:9.
Reference (mode R only): Image 1 is the fixed location plate; keep its wall, street, tram line, facades and light unchanged.
Avoid: changing background, extra tram, text, logos, readable signs, mirrored frame, cuts inside the clip. No BGM, no subtitles, no intelligible speech.
```

#### 5.1.6 Zmiany bloku wzgledem `P002` (do decyzji; nie zmieniaja kanonu)

Blok w 5.1.5 dodaje do `P002` opis fasad (pilastry, witryny), siec trakcyjna, kostke, wysokosc i fakture murka oraz "no readable signs". Czy je dopisac do promptow Sceny 1, nalezy do wlasciciela po tescie zerowym (Q4); do tego czasu obowiazuje blok `Location` z `P002` bez zmian.

#### 5.1.7 Plansze referencyjne Nowego Swiatu do przygotowania (PROPOZYCJA REZYSERSKA; nic nie wygenerowano)

Wszystkie plansze: 16:9, bez ludzi, bez tekstu i logotypow, zrodlo obrazu (zdjecie z planu, obraz generowany, inne) do decyzji wlasciciela (P002 sek. 7 poz. 3; Q10). Nazwy `P002` zachowane tam, gdzie plansza juz tam istnieje.

| ID | Nazwa w P002 | Zawartosc | Uzycie | Opis do wygenerowania (EN, PROPOZYCJA) |
|---|---|---|---|---|
| REF-NS-01 | REF_TLO_NOWY_SWIAT | widok W1, mur pusty w srodku, ulica z torowiskiem w tle | `reference_image` K02, K05 (tryb R); kontrola tla K04-K06 (P002 L120); `first_frame` KBL-NS-03 | `Wide establishing photograph, 16:9, of one fixed stretch of Nowy Swiat street in Warsaw on an ordinary morning (season not specified), seen at about 45 degrees along the street from the pavement, low golden sun from the left at about 20 degrees, long soft shadows to the right. Foreground: wide cobblestone pavement and a low knee-height grey dressed-stone wall running diagonally across the lower part of the frame, empty, flat chipped top. Behind the wall on one side of the frame: the plain front of a university building. On the other side: a street with a single tram line, overhead wires on poles, and across the street pale cream-and-beige 3-4 storey tenement facades with neoclassical pilasters and shopfronts without readable signs; pale blue sky. No people, no vehicles, no text, no logos. 35 mm look, fine film grain.` |
| REF-NS-02 | REF_MUREK_PUSTY | ten sam kadr co REF-NS-01 w planie szerokim, statyw | `first_frame` K08, KBL-NS-10, KBL-NS-13 | `The same view as the master plate, locked-off tripod, wide shot: the empty low grey stone wall in the lower third, the street behind with tram line and facades. No people, no vehicles. Same light from the left, same shadows, 16:9, no text.` |
| REF-NS-03 | REF_TLO_WEJSCIE_UCZELNI | widok W2: front budynku uczelni z wejsciem, murek z boku | `reference_image` K07 (tryb R); `first_frame` KBL-NS-09 | `Wide photograph, 16:9, of the front of a historic university building in Warsaw seen from beside a low grey stone wall: a plain entrance with a few steps and a double door, pale facade, no signage or readable text, golden morning light. No people, no text, no logos.` |
| REF-NS-04 | nie dotyczy (plansza nowa, brak w P002) | kadr z powietrza, Nowy Swiat, tramwaj, bez postaci | opcjonalnie `first_frame` K01 i KBL-NS-01 | `High aerial view, 16:9, of Nowy Swiat in Warsaw on an early morning, a yellow tram on a single tram line, tenement rooftops, small anonymous pedestrians on the pavement, warm golden light from the left. No readable text, no logos.` |
| REF-NS-05 | REF_TRAMWAJ | zolty tramwaj z boku (ogolny) | opcjonalnie K01, K08 | `Side view of a generic yellow city tram on a single tram line, plain livery without logos or numbers, tenement facade behind, warm morning light from the left, 16:9, no text.` |
| REF-NS-06 | nie dotyczy (plansza nowa, brak w P002) | detal: torowisko, siec trakcyjna, slup | `first_frame` KBL-NS-04 | `Low-angle detail, 16:9: tram rails set in cobblestones and overhead wires on a wooden pole against pale tenement facades, soft low sun from the left. No people, no text.` |
| REF-NS-07 | nie dotyczy (plansza nowa, brak w P002) | detal: witryny i szyldy bez czytelnego tekstu | `first_frame` KBL-NS-05 | `Medium detail, 16:9: ground-floor shopfronts with large display windows (a bookshop, a cafe, a pharmacy) with blank or illegible signs, awnings, pilasters, warm morning light. No readable text, no logos, no people.` |
| REF-NS-08 | nie dotyczy (plansza nowa, brak w P002) | detal: golebie na bruku | `first_frame` KBL-NS-06 | `Close view of pigeons on grey cobblestones in soft warm side light from the left, shallow depth of field, a hint of a stone wall in the background. No people, no text.` |
| REF-NS-09 | nie dotyczy (plansza nowa, brak w P002) | faktura murka (makro) | `first_frame` KBL-NS-02 | `Macro of the flat top of a weathered pale-grey stone wall, small chips and faint stains from rain, warm low light from the left, 16:9. No objects, no hands, no text.` |
| REF-NS-10 | nie dotyczy (plansza nowa, brak w P002) | pusta ulica ten sam kadr co REF-NS-01 (stan Zero Day) | `first_frame` KBL-NS-12 | `The same view as the master plate but the street empty: no pedestrians, no tram, long calm morning shadows, a dog without a leash far away, 16:9, no text.` |

### 5.2 KL-02 Sala Centrum Dyspozytorskiego PSE (S2, S5, S6, S11, S14)

| Pole | Wartosc |
|---|---|
| Segmenty i status | S2 «TO SAMO RANO» (SC L127); S5 i S6 «POPOŁUDNIE» (SC L370, SC L532); S11 «RANEK» (SC L1006); S14 montaz (SC L1171-L1173). Szczegoly ujec poza Scena 1 nie sa tu rozpisywane. |
| Opis [SC] | «Sala pełna ludzi, ekranów, rozmów.» (SC L129); «Ogromna sala operacyjna. Na telebimie mapa sieci energetycznej» (SC L131); «Polski w czasie rzeczywistym. Zielona, spokojna.» (SC L132). Konsole i telebimy: «Marta przy konsolach. Telebimy spokojne.» (SC L373). Telefon wewnetrzny: «Marta -- masz pilny na wewnętrznym. Numer trzy.» (SC L543). Konsola Tomka i glowna konsola: «Marta siada przy konsoli Tomka.» (SC L1032), «Siedzi sama przy głównej konsoli.» (SC L1200). |
| Opis [R4] | «Sala: minimum 10–15 stanowisk pracy widocznych w kadre» (NTECH L28); centralna mapa Polski z punktami zielonymi, pomaranczowymi i czerwonymi (NTECH L29); «Klimatyzacja widoczna w suficie» (NTECH L31); wejscie przez szklane drzwi (BS2 L27); metalowa szafa (BS2 L58). Co wlasciwie oznaczaja kolory punktow na mapie (siec czy epidemia): AN1 E01-36, BD-07. |
| Uklad przestrzenny [PROPOZYCJA REZYSERSKA] | SC i rz.4 nie podaja ukladu. Plan: wejscie ze szklanymi drzwiami w jednej krotszej scianie; naprzeciwko, na calej szerokosci, telebim z mapa; rzedy konsol zwrocone ku telebimowi; biurko Marty i konsola Tomka po jednej stronie sali, glowna konsola przed telebimem; metalowa szafa w tle po stronie biurka Marty. Strony lewa/prawa i kolejnosc konsol ustala REF-PSE-01 (Q5). |
| Swiatlo i pora | Wnetrze: «Oświetlenie: chłodne, robocze — nie dramatyczne.» (NTECH L30); fluorescencja cieplejsza niz w Oslo i zlociste akcenty z okien w dzien: «Sztuczne fluorescencyjne światło, cieplejsze niż lab Oslo.» (BS2 L13) [R4]. Pora: S2 ranek, S5 i S6 popoludnie, S11 ranek, S14 bez pory (SC). Kierunek swiatla z okien i polozenie okien: BRAK DANYCH (PROPOZYCJA: okna z jednej strony, swiatlo boczne). |
| Kolor [PROPOZYCJA REZYSERSKA; hex = ZALOZENIE] | Chlodne szarosci i biel biurowa `#D5DADD`, ciemny grafit konsol `#2B2F33`, telebim: mapa zielona `#3FAE5A`, pomaranczowa `#F08A24`, czerwona `#D73A31` na ciemnym tle; zlociste akcenty z okien w S2 i S5-S6 (cieplejszy tor A, A01 ZS-04); w S11 mniej ciepla: «Ciepło barw opada o kilka stopni.» (NOTA L12, dotyczy scen 7-11); dla S14 NOTA mowi o kamerze: «kamera chłodna, stabilna, statyczna» (NOTA L14). |
| Scenografia i rekwizyty | Telebim z mapa; stanowiska z konsolami; biurko Marty z raportami i kubkiem [SC L154]; zolta teczka lezaca plasko zakryta papierami [SC L155]; metalowa szafa [BS2 L58]; telefon na biurku [SC L383] i telefon wewnetrzny [SC L543]; loginy na karteczkach przy klawiaturach [SC L1038]; kubki i przewrocone krzesla w S14 [SC L1173]. Teksty na ekranach i mapie: [GRAF] w montazu (A01 ZS-07, BD-12). Rekwizyty szczegolowo: `A06_biblia_rekwizytow_i_ciaglosci.md`. |
| Dzwiek tla | «Centrum PSE: Stały hum serwerów i klimatyzacji. Klawisze. Szum wielu rozmów naraz.» (DZW L74); w S11 hum glosniejszy, bo brak glosow (ta sama linia); radio terenowe z zaklociami (BS5 L16). Bez muzyki (DZW L19 dla S2: hum, nie muzyka). Szczegoly: `A07_biblia_dzwieku.md`. |
| Ograniczenia kamery | «Stabilna, profesjonalna» w S2 (OPIS L22), otwarcie szerokim ujeciem calej sali (OPIS L20) [R4]; w S5 kamera trzyma twarz Marty bez ciecia [OPIS L66]. Duzo postaci w tle: liczba i zachowanie statystow nie jest sterowalna parametrem (BRAK DANYCH; GL-09). Lustrzane odbicie zakazane: szafa i telebim musza zostac po tej samej stronie (SL-PSE-02). |
| Stany na osi | Tabela 5.2.1. |

#### 5.2.1 Stany sali i mapy na osi (nie rozstrzygam; RL-06, RL-07)

| Segment | Obsada sali | Telebim (mapa) | Zrodlo |
|---|---|---|---|
| S2 | pelna: «Scena 2: pełna obsada, wszystkie stanowiska zajęte (mix płci)» (NTECH L34) | zielona, spokojna (SC L132) | SC + R4 |
| S5 | «normalna obsada, kilka wolnych miejsc» (NTECH L35) | «Telebimy spokojne.» (SC L373) vs insert «więcej pomarańczowego» (INS L68) — RL-07 | SC; INS rz.4 |
| S6 | jak S5 | «Telebimy spokojne.» (SC L537) | SC |
| S11 | SC: «ale dwa miejsca są puste.» (SC L1009); rz.4: «80% stanowisk pustych» (NTECH L36) — RL-06 | «Mapa za nią -- więcej pomarańczowych punktów niż tydzień temu.» (SC L1042); insert z czerwonymi punktami (INS L69) — RL-07 | SC wazniejszy |
| S14 | «Marta i dwie kobiety przy konsolach.» (SC L1171); «Osiemdziesiąt procent stanowisk pustych.» (SC L1172); kubki i przewrocone krzeslo (SC L1173) | «prawie cała pomarańczowa» (SC L1201); «Kilkanaście czerwonych punktów» (SC L1202); INS L70: «Trzy czerwone punkty pulsują.» — RL-07 | SC |

#### 5.2.2 Set lock sali PSE

| ID | Element stale | Wartosc | Zrodlo | Status |
|---|---|---|---|---|
| SL-PSE-01 | Telebim | jeden centralny, zawsze ta sama sciana i rozmiar; zmienia sie tylko stan mapy (5.2.1) | SC L131; NTECH L29 | kanon + rz.4 |
| SL-PSE-02 | Szafa na teczke | ta sama metalowa szafa w tym samym miejscu w kazdej scenie sali; widoczna w tle | «Żółta teczka Marty musi być schowana do tej samej szafy w każdej scenie. Szafa powinna być widoczna w tle.» (NTECH L39); BS2 L83 | rz.4 + SC L158, L582-L583 |
| SL-PSE-03 | Biurko Marty i konsola Tomka | stale miejsce w sali; Marta w S11 i S14 zajmuje inne konsole zgodnie z SC | SC L154, L1032, L1200 | kanon |
| SL-PSE-04 | Wejscie | szklane drzwi; kierunek wejscia Marty stale po tej samej stronie kadru | BS2 L27 | rz.4 |
| SL-PSE-05 | Oswietlenie i sufit | chlodne robocze, klimatyzacja widoczna w suficie; bez dramatyzowania | NTECH L30, L31 | rz.4 |
| SL-PSE-06 | Uklad stanowisk | liczba i rozmieszczenie konsol stale; zmienia sie tylko obsada i rekwizyty (kubki, krzesla) | PROPOZYCJA REZYSERSKA | PROPOZYCJA |
| SL-PSE-07 | Teksty na ekranach | brak czytelnego tekstu generowanego; opisy mapy i loginy w montazu | A01 ZS-07, BD-12 | rz.4 |

#### 5.2.3 Plansze referencyjne PSE do przygotowania (PROPOZYCJA REZYSERSKA)

| ID | Zawartosc | Opis do wygenerowania (EN, PROPOZYCJA) |
|---|---|---|
| REF-PSE-01 | sala szeroko, stan S2 (pelna, ale bez wyraznych twarzy) lub pusta wersja bazowa | `Wide view of a large power-grid control room: a huge central video wall with a green map of Poland, rows of consoles facing it, cool working light, ceiling air-conditioning grilles, a closed grey metal cabinet against the back wall, a glass entrance door, no readable text, no logos, 16:9.` |
| REF-PSE-02 | telebim w czterech stanach mapy: zielona; lekko pomaranczowa; dominujacy pomarancz z kilkoma czerwonymi; prawie cala pomaranczowa z kilkunastoma czerwonymi | `Close view of a control-room video wall showing a map of a country as an abstract network, mostly green / mostly orange with a few red points (four separate images), no readable labels, 16:9.` |
| REF-PSE-03 | szafa zamknieta w tle, plytka ostrosc | `Static shot of a closed grey metal cabinet in the background of a control room, soft focus, nobody in frame, 16:9.` |
| REF-PSE-04 | biurko Marty: raporty, kubek, zolta teczka pod papierami (bez rak) | `Insert of a desk with papers, a mug and a hard yellow folder lying flat half covered by papers; no hands, no faces, no readable text.` |
| REF-PSE-05 | puste stanowisko z kubkiem i przewrocone krzeslo (S11 i S14) | `Close view of an empty workstation: a coffee mug, a keyboard, a dark screen, one overturned office chair nearby; no people.` |
| REF-PSE-06 | sala w stanie S14: kilka zajetych konsol, reszta pusta, telebim prawie caly pomaranczowy | `The same control room almost deserted: three occupied consoles at most, abandoned mugs, one overturned chair, the video wall nearly all orange with many red points; no readable text.` |

### 5.3 KL-03 Laboratorium BSL-4, Oslo (S3)

| Pole | Wartosc |
|---|---|
| Segmenty i status | S3 «INT. LABORATORIUM BIOSAFETY LEVEL 4, OSLO -- TERAŹNIEJSZOŚĆ» (SC L258); «T MINUS 14 DNI» (SC L259) i napis koncowy (SC L289). Lokacja w P4 (laboratorium nocne) to inne miejsce: KL-11 wiersz O2. |
| Opis [SC] | «Pierwsze zimne ujęcie w całym odcinku.» (SC L261); «Barwa spada natychmiast: fluorescencja, czerń, biel.» (SC L262); «Cisza zamiast miejskiego hałasu. Szum wentylacji.» (SC L263); Vera «stoi przy boksie laminarnym» (SC L265) w kombinezonie P3, na blacie «fiolka z bezbarwnym płynem» (SC L266); na scianie «jedyny odręcznie napisany element pośród wydruków» (SC L272) — «krzywa wzrostu. Napis pod nią: "Adam".» (SC L273); «kamery przemysłowej w rogu» (SC L275). Kombinezon "P3" jest merytorycznie niepotwierdzony wzgledem BSL-4 (A01 LK-06; AN1 E01-23); nie zmieniamy. |
| Opis [R4] | Boksy laminarne szklane z podcisnieniem, filtry HEPA (NTECH L11); oswietlenie fluorescencyjne, «nie LED, nie ciepłe. Chłodna, równa biel» (NTECH L13); kamery przemyslowe w rogach z czerwonymi diodami (NTECH L14); sciany z kafli lub paneli zmywalnych, jasne (NTECH L15); beat otwierajacy: stal nierdzewna i biel (BS3 L30). |
| Uklad przestrzenny [PROPOZYCJA REZYSERSKA] | Jedna duza sterylna sala, Vera maleje posrodku (OPIS L32: «Vera mała pośrodku wielkiego sterylnego pomieszczenia»). Boks laminarny w centrum; sciana z wydrukami i odreczna krzywa po jednej stronie; kamera przemyslowa w gornym rogu po stronie przeciwnej, **widoczna w planie ogolnym przed gestem Very** (NTECH L17); wyjscie z sali (sluza) poza kadrem. Strony ustala REF-BSL-01 (Q5). |
| Swiatlo i pora | Chlodna rowna biel fluorescencyjna, czern w glebi (SC L262); pora dnia **BRAK DANYCH** (SC i beat nie podaja; sala moze nie miec okien: PROPOZYCJA REZYSERSKA — brak swiatla dziennego, bez zmiennosci pory). |
| Kolor [PROPOZYCJA REZYSERSKA; hex = ZALOZENIE] | Biel `#EEF3F4`, stal `#B9C2C6`, chlodna szarosc `#8D979C`, gleboka czern w tle; jedyne cieple punkty: zolta karteczka i czerwona dioda kamery. Rz.4: Oslo Very «Zimna, fluorescencyjna, niemal beżowo-szara.» (NOTA L26). |
| Scenografia i rekwizyty | Boks laminarny; fiolka na blacie (pelna, potem pusta: SC L266, SC L287); wydruki naukowe na scianie; odreczna krzywa wzrostu z napisem «Adam» (SC L273); kamera przemyslowa; zolta karteczka (SC L276). Rekwizyty: `A06_biblia_rekwizytow_i_ciaglosci.md`. Czytelnosc napisu «Adam» generowanego w obrazie: BRAK DANYCH (BD-12) — napis w montazu, plansza sciany z nieczytelna kreska. |
| Dzwiek tla | «Szum wentylacji wymuszonej — inny niż klimatyzacja. Głębszy, bardziej monotonny. Dźwięk hermetyczności.» (DZW L76); bez muzyki (DZW L20); szelest karteczki (DZW L60). |
| Ograniczenia kamery | «Stativ, stabilna, chłodna.» (OPIS L34) [R4]; zakoncz scene nieruchomym kadrem pustego boksu «kilka sekund dłużej niż potrzeba» (OPIS L38). Kombinezon ogranicza mimike: «aktorka musi grać całym ciałem» (NTECH L19) — dla modelu: ruch calym cialem, twarz niewidoczna lub za wizjerem (BS3 L10). Filtry tresci dla BSL-4 z fiolka: BRAK DANYCH (BD-12). |
| Stany na osi | przed gestem: kamera bez karteczki, fiolka pelna; po gescie: zolta karteczka na obiektywie; po pracy: pusta fiolka, pusty boks (SC L287). |

| ID | Element stale (set lock BSL-4) | Wartosc | Zrodlo | Status |
|---|---|---|---|---|
| SL-BSL-01 | Boks laminarny | jeden, na srodku; szklany, z filtrami; ten sam wyglad przed i po | NTECH L11; SC L265 | kanon + rz.4 |
| SL-BSL-02 | Sciana z krzywa | wydruki naukowe + jedyny odreczny element: krzywa i «Adam»; polozenie na scianie stale | SC L272-L273 | kanon |
| SL-BSL-03 | Kamera przemyslowa | w rogu, widoczna w planie ogolnym; stan: bez karteczki, potem z karteczka | NTECH L14, L17; SC L275-L276 | kanon + rz.4 |
| SL-BSL-04 | Fiolka | na blacie boksu; stan: pelna, potem pusta | SC L266, SC L287 | kanon |
| SL-BSL-05 | Swiatlo | fluorescencja, chlodna rowna biel, bez LED i cieplych zrodel | NTECH L13 | rz.4 |
| SL-BSL-06 | Okna | brak swiatla dziennego | PROPOZYCJA REZYSERSKA | PROPOZYCJA |

| ID | Zawartosc planszy | Opis do wygenerowania (EN, PROPOZYCJA) |
|---|---|---|
| REF-BSL-01 | sala szeroko z kamera w rogu | `Wide static view of a sterile high-containment laboratory: white tiled walls, cold fluorescent light, a glass laminar-flow cabinet in the middle, printouts on one wall, a ceiling-corner security camera with a red light clearly visible, deep black beyond, no people, no text, 16:9.` |
| REF-BSL-02 | boks z fiolka (blat) | `Close view of a laminar-flow cabinet bench with a single small vial of clear colourless liquid, cold light, no hands, no text.` |
| REF-BSL-03 | sciana z krzywa (napis w montazu) | `A laboratory wall covered with scientific printouts, among them one hand-drawn growth curve on paper with an illegible handwritten caption; cold light; no readable text.` |
| REF-BSL-04a / 04b | para klatek: kamera bez karteczki / z mala zolta karteczka na obiektywie | `A ceiling-corner security camera, red recording light on, nothing covering the lens` / `The same camera, the lens covered by a small yellow sticky note, the red light hidden; same angle, same light.` |
| REF-BSL-05 | pusty boks po wyjsciu, fiolka pusta | `The same cabinet, nobody in frame, an empty glass vial lying on the bench, cold fluorescent light, static.` |

### 5.4 KL-04 Szpital Bielanski: korytarz, sale, OIT (S4, S7, S12, S13, S14)

Podkarty 04a-04d tej samej lokacji; wspolne: szpital «dziala», nie jest opuszczony przed S13; nazwa realnego szpitala bez czytelnych logotypow (ZL-08); filtry tresci dla pacjenta z wysypka: BRAK DANYCH (BD-12).

| Pole | 04a Korytarz oddzialu (S4, S13, S14) | 04b Sala pacjenta (S4) | 04c Sala wideokonferencji z oknem na korytarz (S7) | 04d OIT (S12) |
|---|---|---|---|---|
| Opis [SC] | «Szpital działa pełną parą. Hałas, ruch.» (SC L296); Aga «idzie korytarzem z wynikami» (SC L298); S13: «Aga siedzi na krześle przy ścianie.» (SC L1110), «przygotuj drugie piętro» (SC L1130 z L1131); S14: «Aga biegnie korytarzem.» (SC L1175) | «Przy łóżku -- mężczyzna, około 45 lat.» (SC L318); «Gorączka.» i symetryczna wysypka na szyi (SC L319) | «Wideokonferencja. Twarze lekarzy z Europy na ekranie.» (SC L769); «Idzie do okna. Na korytarzu za szybą -- Paweł.» (SC L795); «Aga kładzie dłoń na szybie.» (SC L798) | «Paweł na łóżku. Monitor.» (SC L1052); «Aga przy nim. Siedzi. Trzyma go za rękę.» (SC L1054); «Monitor bije.» (SC L1076) |
| Opis [R4] | «Korytarz szpitalny w ruchu» (OPIS L54); wozki, personel (BS4 L29) | sala z lozkiem, Joanna z boku (BS4 L52) | pokoj ciemnawy, ekrany glownym zrodlem swiatla (BS7 L17); stol konferencyjny, laptop (BS7 L28) | «Łóżko z uniesioną głową, barierki» (NTECH L67); monitor EKG, saturacja, cisnienie (NTECH L68); wenflon i kroplowka (NTECH L69) |
| Uklad [PROPOZYCJA] | dlugi korytarz, drzwi sal z jednej strony, okna z drugiej; krzesla przy scianie (S13); klatka schodowa na drugie pietro poza kadrem | lozko przy scianie, miejsce do obejscia z dwoch stron; brak okna lub okno matowe | stol, ekran(y) po jednej stronie, **szyba na korytarz po drugiej**; z szyby widac fragment korytarza z miejscem na Pawla i rezydentke | lozko wezglowiem do sciany, monitor po jednej stronie, krzeslo Agi po drugiej, drzwi w glebi |
| Swiatlo i pora | S4 ranek, S13 swit, S14 bez pory; fluorescencja, chlodne (BS4 L15); swit przez okna korytarza (PROPOZYCJA) | fluorescencja | wieczor (SC L766); chlodna fluorescencja i ekrany (BS7 L17) | noc; «Oświetlenie: nocne, przygaszone» (NTECH L70); zielonkawoszara paleta (BS12 L15) |
| Kolor [PROPOZYCJA; hex = ZALOZENIE] | biel `#E9EEF0`, szary `#A9B3B8`, niebieskie akcenty `#6C8FA6` | jak 04a | ciemny granat tla `#1F2A33`, jasne prostokaty ekranow `#DDE7EE` | zielonkawoszary `#5E6F69`, przygaszone swiatlo `#3C4A47`, jasny punkt monitora |
| Scenografia i rekwizyty | wozki, personel, wyniki w reku Agi (SC L298); krzesla przy scianie (SC L1110); tablice i oznaczenia bez czytelnego tekstu | lozko pacjenta, wysypka na szyi (SC L319), rekawiczki: «Palcem w rękawiczce przesuwa wzdłuż» (SC L336) | stol konferencyjny, laptop, ekrany z twarzami lekarzy (SC L769), szyba na korytarz (SC L795) | lozko z barierkami, monitor EKG, saturacja i cisnienie, wenflon i kroplowka (NTECH L67-L69), krzeslo przy lozku |
| Dzwiek tla | kroki, glosniki, rozmowy, sygnaly monitorow, bez muzyki (BS4 L17; DZW L78) | jak 04a, ciszej | metaliczny ton lacza, szum wentylacji (BS7 L19) | staly, miarowy beep jako metronom sceny (NTECH L71; DZW L66); odlegly szum wentylacji (BS12 L17) |
| Ograniczenia kamery | S4: dynamiczna, podaza za Aga (OPIS L56) | zblizenie na wysypke medyczne, chlodne (OPIS L56); filtry BD | POV Agi przez szybe na korytarz; dlon na szybie to ikoniczny obraz odcinka (BS7 L107) | «Nieruchoma, ciepła mimo kontekstu.» (OPIS L98), «Kamera przy łóżku, nie ponad nim.» (OPIS L98); smierci Pawla nie pokazujemy (NTECH L75; A01 ZS-10) |
| Stany | S13 po scenie OIT: swit, Aga na krzesle, Joanna siada obok (SC L1113) | nie dotyczy (sala 04b wystepuje tylko w S4, wiec nie ma stanow na osi miedzy segmentami; 4.2) | Pawel zywy za szyba (SC L795) | monitor milknie jako most dzwiekowy (NTECH L75) |

| ID | Element stale (set lock szpitala) | Wartosc | Zrodlo | Status |
|---|---|---|---|---|
| SL-SZP-01 | Korytarz oddzialu | ten sam korytarz w S4, S13, S14: drzwi sal po tej samej stronie, krzesla przy scianie, ten sam kierunek marszu Agi (S4 i S14: w ta sama strone kadru) | SC L298, L1110, L1175 | kanon + PROPOZYCJA ukladu |
| SL-SZP-02 | Szyba sali wideokonferencji | okno w jednej scianie z widokiem na korytarz, ta sama sciana w kazdym ujeciu S7 | SC L795 | kanon |
| SL-SZP-03 | Lozko OIT | uniesione wezglowie, barierki; monitor stale po tej samej stronie lozka | NTECH L67-L68 | rz.4 |
| SL-SZP-04 | Swiatlo OIT | noc, nocny tryb, przygaszone, nie jasna biel | NTECH L70 | rz.4 |
| SL-SZP-05 | Monitor | linia EKG (jak sinus), saturacja, cisnienie; tekst i liczby w montazu (BD-12) | NTECH L68 | rz.4 |
| SL-SZP-06 | Oznaczenia | bez czytelnych logotypow i nazw oddzialow | ZL-08 | PROPOZYCJA |

| ID | Zawartosc planszy | Opis do wygenerowania (EN, PROPOZYCJA) |
|---|---|---|
| REF-SZP-01 | korytarz oddzialu dzienny, szeroki | `Wide view of a busy hospital ward corridor in daylight, white and grey surfaces, cold fluorescent light, doors on one side, chairs along the wall, trolleys, no readable signs, 16:9.` |
| REF-SZP-02 | ten sam korytarz o swicie, pusty | `The same corridor at first grey dawn light through the windows, empty chairs along the wall, nobody in frame, quiet.` |
| REF-SZP-03 | sala pacjenta (lozko, ciemny szary ekran) | `A hospital room with one bed with raised head and side rails, cold fluorescent light, an empty chair, no patient visible, no readable text.` |
| REF-SZP-04a / 04b | sala wideokonferencji od srodka; POV przez szybe na korytarz | `A dim meeting room, a table with a laptop, several screens glowing, a large glass window onto a bright corridor` / `View through that window into the corridor, a blurred figure in green scrubs far away, no faces.` |
| REF-SZP-05 | OIT noc: lozko, monitor, krzeslo | `A night intensive-care room: a bed with raised head and rails, a bedside monitor with a green heart trace, a chair beside it, dimmed greenish-grey light, nobody in the bed, no readable numbers.` |

### 5.5 KL-05 Uniwersytet Warszawski: korytarz wydzialu, gabinet Dabrowskiego, laboratorium (P1, P2, P3)

Dwie epoki tego samego miejsca: P1 («WARSZAWA. 40 LAT WCZEŚNIEJ.» [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] SC L186) i P3 («WARSZAWA. OK. 25 LAT PO PRZYJEŹDZIE.» SC L615); laboratorium z tablica w P2 (SC L428). Wiek postaci i wyglad epok: `A03_biblia_postaci.md`.

| Pole | Wartosc |
|---|---|
| Opis [SC] | P1: «Korytarz wydziału. Vera -- 24 lata, jasna, nieśmiała pewność siebie» (SC L188); «Drugie piętro, w lewo, ostatnie drzwi.» (SC L197); gabinet: «Gabinet: książki wszędzie, wydruki, tablice z równaniami.» (SC L220), «Na biurku kawa, segregatory i coś, co wygląda jak trzy niedokończone» (SC L221). P2: «Laboratorium, późny wieczór. Vera i Marek przy tej samej tablicy.» (SC L434), «Dwa kolory pisma -- jej i jego.» (SC L438). P3: «Korytarz wydziału. Vera idzie z teczką. Mija gabinet Marka.» (SC L619), «Drzwi uchylone.» (SC L620); gabinet Very przy pakowaniu: «Vera w gabinecie, pakuje rzeczy do pudełka.» (SC L706), «Zdjęcia ze ściany. Książki z półki.» (SC L707). |
| Opis [R4] | Korytarz: «zimne światło sufitowe, rozległe okna, tablice ogłoszeń» (BP1 L14); papierowe kartki na tablicy ogloszen (OPIS L44); gabinet cieplejszy, zawalony ksiazkami, chaotyczny ale zywy (BP1 L14). P3: «Korytarz UW: fluorescencja + dzienne.» (BP3 L17) i gabinet przy pakowaniu zimny i pusty (BP3 L17). Laboratorium P2: sztuczne swiatlo biurowe i tablica z rownaniami (BP2 L15). |
| Uklad [PROPOZYCJA] | Dlugi korytarz wydzialu: tablica ogloszen, okna po jednej stronie, drzwi gabinetow po drugiej; gabinet Dabrowskiego = ostatnie drzwi na drugim pietrze, na lewo od klatki (SC L197); gabinet: biurko, tablica z rownaniami, regaly; ten sam pokoj w P1 i P3 (zmienia sie wyposazenie epoki; A01 LK-03: «dwie epoki wyglądu gabinetu»). Laboratorium P2 jako osobne pomieszczenie z jedna duza tablica. Strony ustala REF-UW-01. |
| Swiatlo i pora | P1: dzien, chlodne sufitowe i okna; gabinet cieplejszy (BP1 L14). P2: pozny wieczor, lampy biurowe (SC L434). P3: korytarz dzien, gabinet przy pakowaniu zimny (BP3 L17). Pora P1 i P3 w SC: BRAK DANYCH. |
| Kolor [PROPOZYCJA; hex = ZALOZENIE] | Paleta przeszlosci: «Pośrednia — cieplejsza niż Oslo, chłodniejsza niż dziś. Lekko wyblakła, filmowa.» (NOTA L25); sciany `#C9BFA9`, drewno `#8A6B4A`, kartki i ksiazki `#D8CDB6`; tablica ciemnozielona `#2F4A3A` z dwoma kolorami kredy (jej i jego; konkretne kolory kredy to ZALOZENIE: biala `#F2F2EC` i zolta `#E8C547`). Roznica epok P1 -> P3: P3 chlodniej i porzadniej (propozycja). |
| Scenografia | Ksiazki, wydruki, segregatory, kawa (SC L221); tablica z dwoma kolorami pisma w P2 — rekwizyt kluczowy (SC L438); zdjecia na scianie gabinetu Very i pudelka (SC L706-L707); teksty i rownania nieczytelne (BD-12). |
| Dzwiek tla | Korytarz: kroki, odlegle rozmowy, skrzypienie drzwi; gabinet: cisza i szum wentylacji (BP1 L16); P3: echa korytarza (BP3 L19); lab P2: «Lab: cisza robocza, szum wentylacji.» (BP2 L20). Muzyka przeszlosci tylko w montazu (DZW L21, L25; `A07_biblia_dzwieku.md`). |
| Kamera | P1 z reki, spokojniejsza niz w scenach Karoliny, cieplejsza paleta z ziarnem (OPIS L46); P2: otwarcie wstawka tablicy z dwoma kolorami przed postaciami (OPIS L72). Napisy epok w montazu (ZS-07). |
| Set lock | SL-UW-01 korytarz: ta sama linia drzwi, tablica ogloszen i okna w P1 i P3 (zmiana tylko wyposazenia epoki); SL-UW-02 gabinet Dabrowskiego: ostatnie drzwi, ta sama pozycja biurka i okna w P1 i P3 (SC L197, L622); SL-UW-03 tablica P2: jedna tablica, dwa kolory pisma (SC L438), niezmienna w obrebie P2; SL-UW-04 gabinet Very w P3: puste miejsca po zdjeciach i ksiazkach, pudelka (SC L706-L707); SL-UW-05 szpara w drzwiach gabinetu Marka w P3: drzwi uchylone, widok na biurko (SC L620, L622). |
| Plansze referencyjne [PROPOZYCJA] | REF-UW-01 korytarz epoka P1: `Wide view of a university faculty corridor in an earlier decade, faded warm film colours, a paper notice board, tall windows on one side, doors on the other, the last door at the corridor end; no people, no readable text.` REF-UW-02 ten sam korytarz epoka P3: `The same corridor twenty-five years later, cooler fluorescent ceiling light, a tidier notice board; one office door slightly ajar.` REF-UW-03 gabinet P1: `A cluttered academic office, books and printouts everywhere, a blackboard with illegible equations, coffee and binders on a desk, warm lamp light; no people.` REF-UW-04 gabinet P3 (pakowanie): `The same office, shelves half empty, bare walls with paler rectangles where pictures hung, cardboard boxes on the desk, cold light; no people.` REF-UW-05 laboratorium P2: `An academic laboratory late in the evening, one large blackboard with a diagram drawn in two different colours of chalk (illegible), office lamps, no people.` |

### 5.6 KL-06 Mieszkanie Very i Marka: kuchnia (P2, P3)

| Pole | Wartosc |
|---|---|
| Opis [SC] | P2: «Cięcie. Mieszkanie. Inny dzień.» (SC L495); «Mała kuchnia. Vera przy kuchence, Marek czyta przy stole.» (SC L497); «Przy ścianie -- krzesełko dziecięce. Puste -- dziecko gdzieś» (SC L498); «w pokoju, słychać zabawę.» (SC L499). P3: «odrzuca plecak przy drzwiach, otwiera lodówkę.» (SC L637); «Zupa w garnku. Podgrzej.» (SC L643); noc: «Vera i Marek w kuchni. Aga śpi.» (SC L672), «Marek stoi przy zlewie.» (SC L678), «Patrzy przez okno.» (SC L700), «Za oknem Warszawa w nocy.» (SC L701). |
| Opis [R4] | «Mieszkanie: ciepłe światło kuchni, codzienność. Krzesełko dziecięce przy ścianie.» (BP2 L16 — brzmienie z beatu); wieczorne lampowe swiatlo (BP3 L17); dzwieki kuchni i zabawa dziecka w tle (BP2 L21). |
| Uklad [PROPOZYCJA] | **Jedna kuchnia w obu epokach** (wariant do decyzji wlasciciela, Q13; RL-17): maly pokoj z kuchenka, stolem, lodowka, zlewem pod oknem na miasto, drzwiami do pokoju dzieciecego; krzeselko dzieciece przy scianie w P2. Ten sam uklad w P3, ok. 14 lat pozniej (Vera «OKOŁO 35 LAT» w SC L429 i «OKOŁO 49 LAT» w SC L613). Pokoj dzieciecy i reszta mieszkania poza kadrem (SC milczy). **Zrodlo kolowe, nie kanon:** A01 KB-12 (A01 L661) odsyla do tego pliku («jedna kuchnia w P2 i P3 — A05_biblia_lokacji.md»); SC nie stwierdza identycznosci kuchni (P2: «Mała kuchnia.» SC L497; P3: SC L637-L701 bez takiego stwierdzenia); AN3 (sekcja L-02, punkt PROPOZYCJA) klasyfikuje mieszkanie Very/Marka w dwoch epokach jako [KANON, lekki], czyli decyzje wlasciciela. |
| Swiatlo i pora | P2: «Inny dzień» (SC L495), cieple swiatlo kuchni; P3: wieczor przy stole, potem noc z lampa; za oknem noc (SC L701). Kierunek swiatla: BRAK DANYCH (PROPOZYCJA: lampa nad stolem i miekkie swiatlo okna). |
| Kolor [PROPOZYCJA; hex = ZALOZENIE] | Paleta przeszlosci (jak KL-05): cieple zolto-beze `#CDB98F`, drewno stolu `#8A6B4A`, sciany `#D8CDB6`; P3: chlodniej, wiecej cienia, za oknem granat nocy `#1B2433`. |
| Scenografia i rekwizyty | kuchenka z garnkiem («Zupa w garnku.» SC L643), stol i krzesla, lodowka (SC L637), zlew (SC L678), okno (SC L700), krzeselko dzieciece w P2 (SC L498), herbata na stole w P3 (SC L667); wydruki i segregatory w P2 poza kuchnia |
| Dzwiek tla | Kuchnia i zabawa z pokoju (BP2 L21); P3: cisza domu wieczorem i odglosy pakowania (BP3 L19). |
| Kamera | jak KL-05 (z reki, spokojna); P3 cisza miedzy Vera i Marekiem — kadry statyczne (PROPOZYCJA). Zakaz: zmiany ukladu kuchni miedzy P2 i P3. |
| Set lock | SL-MVM-01 [PROPOZYCJA, warunkowy do Q13] uklad kuchni (kuchenka, stol, lodowka, zlew pod oknem, drzwi do pokoju) identyczny w P2 i P3; SL-MVM-02 krzeselko dzieciece przy scianie wystepuje w SC tylko w P2 (SC L498); w P3 go nie ma w kadrze (PROPOZYCJA; Aga ma 19 lat, SC L636); SL-MVM-03 okno z widokiem na nocne miasto, w PROPOZYCJI ukladu nad zlewem (SC L700-L701); SL-MVM-04 swiatlo lampowe wieczorem, bez swiatla dziennego w scenach nocnych; SL-MVM-05 drzwi wejsciowe (plecak Agi, SC L637) po tej samej stronie kadru. |
| Plansze referencyjne [PROPOZYCJA] | REF-MVM-01 kuchnia epoka P2: `A small warm family kitchen in an earlier decade: a stove, a table with chairs, a refrigerator, a sink under a window, a child's high chair against the wall, soft lamp light, no people, no readable text.` REF-MVM-02 ta sama kuchnia epoka P3: `The same kitchen about fourteen years later at night: no high chair, one lamp over the table, the window dark, a pot on the stove; no people.` REF-MVM-03 detal krzesla (KBL-MVM-01): `Close view of an empty child's high chair against a kitchen wall, warm light, no child.` |

### 5.7 KL-07 Salon Marty (S9)

| Pole | Wartosc |
|---|---|
| Opis [SC] | «Telewizor. Program informacyjny.» (SC L930); «Marta na kanapie. Karolina na fotelu z telefonem.» (SC L934); «Karolina patrzy na talerz, który stoi przed nią» (SC L969), «od pół godziny i jest nietknięty.» (SC L970); «Telewizor gada. Marta słucha.» (SC L972). |
| Opis [R4] | Domowe wieczorne swiatlo: ciepla lampka, telewizor jako drugie zrodlo (BS9 L15); telewizor w rogu salonu (BS9 L26). |
| Uklad [PROPOZYCJA] | Kanapa i fotel zwrocone ku telewizorowi w rogu; lampka obok; stolik lub blat z talerzem Karoliny (miejsce talerza: **BRAK DANYCH**, RL-09). Kadr szeroki obejmuje telewizor, Marte i Karoline: «Karolina i Marta widoczne w tej samej klatce.» (BS9 L28). |
| Swiatlo i pora | Wieczor (SC L927), ciepla lampka i niebieskawe swiatlo telewizora (BS9 L15); okno zaslonieta lub ciemne (PROPOZYCJA). |
| Kolor [PROPOZYCJA; hex = ZALOZENIE] | cieple domowe `#C98F4B` lampy, szarogranat salonu `#3A3F4A`, zimny blask ekranu `#BFD3E6`; ciepla paleta toru A, ale «To nie jest już zwykły wieczór.» (SC L935) — nizsze nasycenie. |
| Scenografia i rekwizyty | telewizor z paskiem (SC L930), kanapa i fotel (SC L934), lampka, talerz z widelcem: «Bierze widelec.» (SC L970), telefon Karoliny w reku (SC L934); pasek TV: [GRAF] |
| Dzwiek tla | Telewizor stlumiony, ale slyszalny; ambient domowy; bez muzyki (BS9 L17; DZW L33). |
| Kamera | Szeroka cisza przez salon, zblizenia na twarze (BS9 L40, L53); kamera zaczyna sie odsuwac w fazie eskalacji (NOTA L12). Pasek TV: [GRAF] (A01 TE-20; BD-12). |
| Set lock | SL-SAL-01 telewizor w rogu, zawsze w tym samym rogu kadru; SL-SAL-02 Marta na kanapie, Karolina na fotelu (SC L934; rozbieznosc z PRZ L126 «Karolina przy stole»: RL-09); SL-SAL-03 talerz nietkniety stoi przed Karolina caly czas (SC L969-L970); SL-SAL-04 ciepla lampka jako glowne zrodlo, telewizor jako drugie; SL-SAL-05 brak czytelnych logotypow TV. |
| Plansze referencyjne [PROPOZYCJA] | REF-SAL-01 salon szeroko: `A modest living room in the evening: a sofa and an armchair facing a television in the corner, a warm table lamp, a coffee table with an untouched plate, curtains drawn, blue television light; nobody in frame, no readable text.` REF-SAL-02 telewizor z paskiem bez tekstu: `A television in the corner of a living room showing a news studio with an empty lower-third bar; no readable text.` |

### 5.8 KL-08 Pokoj Karoliny (S10; stan Zero Day w S14)

| Pole | Wartosc |
|---|---|
| Opis [SC] | S10: «Karolina siedzi na podłodze pod oknem.» (SC L981); sweter «Na krześle w kącie pokoju -- zostawiony sweter.» (SC L993); «Sweter w ramionach. Okno. Niebo. Cisza.» (SC L1002). S14: «Mieszkanie Karoliny. Karolina siedzi na podłodze pod oknem.» (SC L1178); «Sweter Michała leży na fotelu.» (SC L1180). Rozbieznosc w SC: krzeslo/fotel i pokoj/mieszkanie (RL-08). |
| Opis [R4] | «Dzienne, popołudniowe. Naturalne światło przez okno.» (BS10 L15); krzeslo w kacie pokoju (BS10 L46); w beacie Zero Day: «Na fotelu: sweter Michała.» (BZD L64). |
| Uklad [PROPOZYCJA] | Maly pokoj studentki: okno z wolna podloga pod nim (miejsce Karoliny); w kacie jeden mebel do siedzenia (krzeslo albo fotel: Q6); lozko i biurko poza glownym kadrem (SC milczy; BRAK DANYCH). |
| Swiatlo i pora | S10: popoludnie, naturalne swiatlo z okna (SC L976; BS10 L15); S14: pora BRAK DANYCH (PROPOZYCJA REZYSERSKA: ciemniejszy pokoj, sweter jako jedyny jasny punkt). Kierunek swiatla: z okna za Karolina lub z boku (PROPOZYCJA). |
| Kolor [PROPOZYCJA; hex = ZALOZENIE] | Miekkie dzienne swiatlo `#E8E1D0`, sciany `#D9D2C3`, jedyny mocny cieply punkt: sweter zolty `#F2D03B`; S14 ciemniej i zimniej, sweter jedynym zoltym w ciemnym kadrze (A01 KB-23). |
| Scenografia i rekwizyty | okno z parapetem, podloga pod oknem, mebel w kacie (SC L993, SC L1180), telefon na kolanie: «Telefon na kolanie, ekran ku górze.» (SC L982), sweter jasnozolty z dinozaurem w okularach (SC L994) — rekwizyt kluczowy (`A06_biblia_rekwizytow_i_ciaglosci.md`) |
| Dzwiek tla | Cisza pokoju; z okna odlegly ruch uliczny i ptak: «Jedyne dźwięki to te które przychodzą z zewnątrz przez okno» (DZW L64); bez muzyki (DZW L34). |
| Kamera | S10 bez dialogu; kamera na poziomie podlogi, pod oknem (PROPOZYCJA); insert swetra 3 s (INS L25); S14 ujecie statyczne (OPIS L110). |
| Set lock | SL-POK-01 okno nad podloga Karoliny, ta sama sciana w S10 i S14; SL-POK-02 mebel w kacie (krzeslo albo fotel — jeden na caly E01 po decyzji Q6); SL-POK-03 sweter zostawiony w kacie w S10 (potem w rekach Karoliny), w S14 lezy na tym samym meblu; SL-POK-04 podloga pod oknem wolna; SL-POK-05 brak plakatow i napisow czytelnych. |
| Plansze referencyjne [PROPOZYCJA] | REF-POK-01 pokoj popoludnie: `A small student's bedroom in the afternoon: a window with soft daylight, an empty floor space under the window, a single chair in the corner with nothing on it, a bed and desk partly visible, no people, no readable text.` REF-POK-02 pokoj S14: `The same room dim and cold, a bright yellow knitted sweater with one printed cartoon dinosaur lying on the armchair, nobody in frame.` |

### 5.9 KL-09 Studia telewizyjne (W-10, W-7, W-5, W-1)

| Pole | Wartosc |
|---|---|
| Opis [SC] | W-10: «Studio informacyjne. Prezenterka przy biurku.» (SC L355), «Pasek na dole: "WHO -- POSIEDZENIE KRYZYSOWE."» (SC L364). W-7: «Kilka ekranów naraz.» (SC L590), paski TVN, TVN24, CNN (SC L593-L595). W-5: «Studio. Epidemiolog -- zmęczona, bez owijania w bawełnę:» (SC L841), «Cisza w studiu po tym zdaniu.» (SC L850). W-1: «Kilka kanałów wyłączyło się bez wyjaśnienia. Zostały trzy.» (SC L1142), «Prezenterka -- ta sama bluzka drugi dzień z rzędu.» (SC L1144), «Premier na żywo -- blady, tygodniowy brak snu:» (SC L1145). |
| Opis [R4] | Zmiana formatu: «16:9 → kadr telewizyjny z paskiem, lekka kompresja» (OPIS L88); eskalacja: studio spokojne, kilka kanalow, studio brudne (OPIS L90); T-10 «Studio czyste.» (NTECH L53); T-1 «Studio brudne w tle.» (NTECH L56); pasek dolny: bialy tekst na ciemnym tle (NTECH L50). |
| Uklad [PROPOZYCJA] | Stany jednego rodzaju miejsca, nie jedno studio: T-10 czyste studio informacyjne z biurkiem prezenterki; T-7 wiele krotkich kadrow roznych kanalow (rozne studia i ekrany); T-5 neutralne studio rozmowy z epidemiologiem, bez jingle; T-1 to samo studio co T-10 w gorszym stanie (ta sama prezenterka i ta sama bluzka, SC L1144) oraz kadr z premierem na zywo (miejsce: BRAK DANYCH). Wolska za plecami premiera, bez zblizenia na twarz (SC L1151, SC L1153). |
| Swiatlo i pora | Studyjne rowne, rozmyte tlo; T-1 gorsze (zmeczone, nierowne) — PROPOZYCJA; pora w SC: brak. |
| Kolor [PROPOZYCJA; hex = ZALOZENIE] | T-10: granat i biel `#1F3A5F` / `#F4F4F4`, lekka kompresja i artefakty (NTECH L48); T-1: bardziej szare, mniej nasycone, zmeczone. Marki stacji: ZL-08; format: AN3 R-67 i A01 Q9. |
| Scenografia i rekwizyty | biurko prezenterki, tlo studia, pasek dolny (SC L364), ekrany wielu kanalow w W-7 (SC L590), biurko i krzesla rozmowy w W-5, podium lub pulpit premiera w W-1 (miejsce: BRAK DANYCH); kubki i papiery w T-1 (PROPOZYCJA); loga stacji: ZL-08 |
| Dzwiek tla | T-10 jingle diegetyczny (DZW L23); T-7 nakladajace sie kanaly (DZW L27); T-5 bez jingle, cisza po zdaniu (DZW L31, L68); T-1 cisza w studiu po slowach premiera (DZW L38). |
| Kamera | Kadr zgodny z formatem TV; paski, loga i ekrany telefonu Karoliny jako osobne inserty w montazu (NTECH L58). |
| Set lock | SL-TV-01 jedna prezenterka T-10 i T-1 (ta sama osoba i bluzka w T-1, SC L1144); SL-TV-02 biurko i tlo studia T-10 stale, w T-1 tylko zniszczone lub zabrudzone; SL-TV-03 pasek dolny: miejsce i wysokosc stale (tekst w montazu); SL-TV-04 brak czytelnych logotypow; SL-TV-05 Wolska tylko jako sylwetka za premierem. |
| Plansze referencyjne [PROPOZYCJA] | REF-TV-01 studio czyste: `A clean television news studio, a desk, a blue backdrop, bright even light, an empty lower-third bar, no readable text or logos, nobody in frame.` REF-TV-02 to samo studio brudne: `The same studio tired and untidy: cups on the desk, uneven light, a dull backdrop; nobody in frame.` REF-TV-03 studio rozmowy: `A plain studio for a scientific interview, two chairs, a neutral backdrop, no logos.` REF-TV-04 mozaika ekranow: `A wall of several television screens showing different studios with alarm bars; no readable text.` |

### 5.10 KL-10 Mapa swiata w Zero Day (S14) i mapa na telewizorze w hotelu

| Pole | Wartosc |
|---|---|
| Opis [SC] | «Mapa świata. Pomarańczowa -- od brzegów ku środkowi.» (SC L1162); «Pierwsze czerwone punkty. Przy każdym z nich -- sygnał syreny alarmowej.» (SC L1163); «Cichy. Odległy. Powtarzający się.» (SC L1164); w hotelu Very: «Telewizor. Mapa świata.» (SC L1183). |
| Opis [R4] | «Mapa świata z punktami zapalenia wirusa. Nie animacja CGI — raczej prosta mapa z nałożonymi punktami» (NTECH L101); «Pomarańczowy → czerwony, od brzegów ku centrum Europy i Azji.» (NTECH L103); ok. 5 s, kamera przesuwa sie po mapie (NTECH L105); beat: czerwone punkty «rozkwitają jak owrzodzenia» (BZD L31). |
| Uklad [PROPOZYCJA] | Mapa to ekran graficzny, nie miejsce; ten sam wzor w kazdym uzyciu: jedna projekcja i jeden styl, jasne kontury na ciemnym tle, punkty jako okragle swiatla. Uzycia: otwarcie S14 (kamera przesuwa sie po mapie) i telewizor w hotelu Very. Mapa PSE (KL-02) to inna mapa: nie mieszac (AN1 E01-36). |
| Swiatlo i kolor [PROPOZYCJA; hex = ZALOZENIE] | Tlo ciemne `#10161C`, kontury `#4A5A66`, pomarancz `#F08A24`, czerwien `#D73A31`; swiecace punkty, bez poswiat i flary. Wykonanie: [GRAF] albo [T2V] — decyzja produktowa (A01 KB-21); punkty i opisy w [GRAF] (BD-12). |
| Scenografia i rekwizyty | ekran lub tablica z mapa swiata; swiecace punkty zlokalizowane od brzegow; telewizor w pokoju hotelowym jako nosnik tej samej mapy (SC L1183); bez rekwizytow fizycznych |
| Dzwiek | Syreny alarmowe przy czerwonych punktach: cichy, odlegly, powtarzajacy sie (SC L1164); muzyka S14 w montazu (`A07_biblia_dzwieku.md`). |
| Kamera | Wolny przesuw po mapie (NTECH L105); skutecznosc ruchu z promptu: BRAK DANYCH (GL-08). |
| Set lock | SL-MAP-01 jedna projekcja i jeden styl mapy w calym S14 i w hotelu; SL-MAP-02 kolejnosc: pomarancz od brzegow ku srodkowi, potem czerwone punkty (SC L1162-L1163), nie odwrotnie; SL-MAP-03 brak czytelnych nazw krajow i liczb w generowanym obrazie (montaz); SL-MAP-04 punkty alarmowe zawsze z odleglym sygnalem. |
| Plansze referencyjne [PROPOZYCJA] | REF-MAP-01 mapa bazowa: `A world map as a dark graphic screen, pale outlines, no labels, a few orange glowing zones at the coastlines, 16:9.` REF-MAP-02 stan koncowy: `The same world map with orange spreading from the edges toward the centre and several red points, no labels, no text.` |

### 5.11 KL-11 Lokacje poboczne (karty skrocone)

Kazdy wiersz = jedna lokacja z A01 (`LK-nn`); pola zlecenia w jednym wierszu. Opisy do promptow (EN) i plansze: PROPOZYCJA REZYSERSKA. Rozwiniecie tych lokacji do pelnych kart: pytanie Q9.

| ID | Lokacja | Opis [SC] | Swiatlo, kolor, dzwiek | Set lock | Plansza (EN, PROPOZYCJA) |
|---|---|---|---|---|---|
| O1 (LK-07) | Mieszkanie Very, Oslo (S8) | «Mieszkanie ascetyczne. Tu się pracuje, nie żyje.» (SC L810); laptop, wydruki i okno na Oslo w nocy (SC L812, SC L817, SC L831) | Zimna paleta, lampka przy biurku jako glowne zrodlo (BS8 L14); cisza, odlegly szum miasta (BS8 L16; deszcz za oknem: RL-19) | biurko z laptopem i wydrukami po tej samej stronie; okno z Oslo w nocy; zadnych ozdob | REF-O1: `A sparse apartment at night: a desk with a laptop and stacks of printouts, a single desk lamp, a window onto a calm city at night, cold palette, no people, no readable text.` |
| O2 (LK-08) | Gabinet w Oslo, mieszkanie, laboratorium nocne (P4) | «Gabinet na uniwersytecie w Oslo. Vera przy laptopie.» (SC L873); «Oslo w deszczu.» (SC L898); «Vera przy stanowisku. Nie projekt, który finansuje uczelnia.» (SC L909); tablica «Adam» (SC L919) | Oslo dzien chlodne, stalowo-szare, deszcz za oknem; lab nocny: lampy robocze i ciemnosc (BP4 L14) | okno z deszczem w gabinecie; tablica obok stanowiska (inna niz sciana w KL-03) | REF-O2a: `A small university office in the rain, a laptop on a tidy desk, a window with steady rain, no people.` REF-O2b: `A dark night laboratory workstation with a work lamp and a whiteboard beside it, no people, no readable text.` |
| O3 (LK-15) | Kolejki przed szpitalem i apteka (W-7) | «Kolejka przed szpitalem w Warszawie -- długa, spokojna.» (SC L597); «Kolejka przed apteką -- wykupione maseczki.» (SC L598) | Dzien, chlodno-neutralne; gwar, kroki; statysci: kobiety i mezczyzni (AN3 L-12) | dwie osobne kolejki, szpital i apteka; bez czytelnych szyldow | REF-O3: `A long calm queue of ordinary people outside a hospital entrance, and another outside a pharmacy, seen from a distance, no faces in focus, no readable signs.` |
| O4 (LK-17) | WHO: podium i Genewa (S14) | «WHO. Kobieta na podium. Czyta coś z kartki.» (SC L1166); «Genewa. Konferencja prasowa WHO.» (SC L1191) | Jasne wnetrze konferencyjne, cisza zamiast pytan (SC L1198); realna instytucja (ZL-08) | to samo podium i ta sama kobieta w obu ujeciach (SC L1191) | REF-O4: `A bare conference hall with a podium and a glass of water, no logos, no readable text, nobody in frame.` |
| O5 (LK-18) | Ulice Warszawy puste (S14) | «Ulice Warszawy. Puste. Jeden pies bez smyczy.» (SC L1169) | Rym z S1: stan Zero Day z KL-01; cisza, odlegle syreny | jesli ta sama ulica co S1: wymaga decyzji (RL-10, Q8) | wg REF-NS-10 |
| O6 (LK-21) | Anonimowy hotel w Oslo (S14) | «Vera w anonimowym hotelu w Oslo. Telewizor. Mapa świata.» (SC L1183); «Telewizor wyłączony.» (SC L1221) | Chlodny, bezosobowy pokoj; blask telewizora (KL-10); cisza | telewizor w tym samym miejscu przed i po wylaczeniu; pokoj bez osobistych rzeczy | REF-O6: `An anonymous hotel room at night, a television showing a world map, a made bed, no personal belongings, cold light; nobody in frame.` |
| O7 (LK-22) | Centrum ESA, Darmstadt (S14) | «Centrum dowodzenia ESA, Darmstadt. Kobieta przy konsoli.» (SC L1187); «Miga ekran: "ARES IV -- SIGNAL INTERRUPTED."» (SC L1188) | Chlodne wnetrze kontroli lotow, ekran jako zrodlo swiatla; realna instytucja (ZL-08); statku i kosmosu nie pokazujemy (A01 ZS-11) | konsola z ekranem w tym samym miejscu; tekst w montazu (BD-12) | REF-O7: `A spaceflight control room, a woman's silhouette at a console, a single screen glowing with an illegible status, no logos, no readable text.` |
| O8 (LK-23) | Laboratorium, Aga przy stole (S14) | «Aga -- przy stole w laboratorium.» (SC L1213); «Na ekranie dwie sekwencje genetyczne, ułożone obok siebie.» (SC L1214) | Lokalizacja nieokreslona w SC (BRAK DANYCH, A01 LK-23); chlodne swiatlo, ekran jako zrodlo | jeden stol i ekran; sekwencje nieczytelne | REF-O8: `A small laboratory bench with a screen showing two aligned abstract genetic sequences, cold light, nobody in frame.` |
| O9 (LK-24) | Baltyk, poklad gazowca LNG (S15) | «Otwarte morze o świcie. Płaska, stalowa woda, mgła nad powierzchnią.» (SC L1235); «Żadnej sylwetki na pokładzie.» (SC L1238) | Swit, stal, mgla; morze, wiatr, metal; bez muzyki (SC L1230) | statek idzie kursem; ujecie 2 z cialami poza ta karta (filtry tresci: BRAK DANYCH, BD-12; osobny wpis w A01 sek. 7.3) | REF-O9: `Very wide aerial shot of a dark-hulled LNG carrier at dawn on a flat steel-grey sea with mist, four white tank domes, a wake behind it; nobody visible on deck.` |

## 6. Uzycie kart i plansz oraz kontrola lokacji po klipie

### 6.1 Kolejnosc pracy z lokacjami (PROPOZYCJA REZYSERSKA; bez wyboru narzedzia ani drogi uruchomienia, ECHO-027)

1. Akceptacja przez wlasciciela: uklad Nowego Swiatu i widoki kamery (Q1), pora roku i kierunek tramwaju (Q2, Q3), zrodlo plansz (Q10), uklad wnetrz (Q5), odcienie planszy wzgledem A02 (Q15).
2. Przygotowanie plansz REF z kart (opisy EN w sekcji 5; ten plik nie zawiera obrazow). Zrodlo obrazow: Q10.
3. Test zerowy lokacji: jeden klip pustego kadru Nowego Swiatu z `first_frame` = REF-NS-02 oraz jeden w trybie referencji z `reference_image` = REF-NS-01; oba w trybie draft 480p (GL-10) przed finalnym — sprawdza BD-02 (czy tlo i uklad sie utrzymuja), znaczenie `adaptive` (BD-12) i skutecznosc `camera_fixed` (GL-08).
4. Generowanie klipow wg kart; kazdy prompt zaczyna sie blokiem `LOCATION LOCK` karty (ZL-03).
5. Kontrola 6.2 po kazdym klipie; wynik i numer proby do dziennika (`C01_tracker_produkcji.md`). `seed` daje tylko «similar results» (GL-06): bez dziennika nie da sie wrocic do dobrej proby.

### 6.2 Karta QA lokacji po klipie (PROPOZYCJA REZYSERSKA, wspolna z `C02_kontrola_jakosci.md`; sciezka w sek. 13)

| # | Punkt kontroli | Kryterium przejscia | Odnosnik |
|---|---|---|---|
| 1 | Tlo zgodne z planszy | fasady, liczba i kolejnosc kamienic, witryny, torowisko, wejscie, drzwi, okna, meble w miejscach z REF | SL-xx-nn karty |
| 2 | Elementy stale nietkniete | zadna pozycja z tabeli set lock nie zmienila miejsca, liczby ani wygladu | karty |
| 3 | Swiatlo | kierunek, pora i temperatura jak w karcie; brak flary i sztucznego wypelnienia (Nowy Swiat) | SL-NS-06 |
| 4 | Ruchome dozwolone | w kadrze sa tylko elementy z listy "ruchome dozwolone" (Nowy Swiat); jeden tramwaj naraz, staly kierunek | SL-NS-07, SL-NS-09 |
| 5 | Mieszany tlum (S1) | kobiety i mezczyzni razem, bez przesady kostiumowej | SL-NS-08 |
| 6 | Teksty | brak czytelnego tekstu i logotypow (szyldy, ekrany, paski, szpital, studio) | SL-NS-10; ZL-08 |
| 7 | Dzwiek | brak muzyki, napisow i zrozumialej mowy w klipie; ambient zgodny z karta | ZL-05; GL-07 |
| 8 | Ciecia | zadnych ciec wewnatrz klipu; jedno ciagle ujecie | GL-08 |
| 9 | Ciaglosc klatek | pierwsza klatka klipu = `first_frame` (gdzie uzyto); ostatnia klatka klipu zgodna z planem nastepnego | GL-01; GL-04 |
| 10 | Stan lokacji na osi | stan (obsada sali, mapa, krzeslo, sweter, fiolka, karteczka) zgodny z segmentem | tabele stanow w kartach |

## 7. Kadry bez postaci i przejscia

Sekcja wymagana przez ECHO-041 i scenariusz S-D7; dziedzina tego pliku = lokacje. Katalog calego E01: `A09_katalog_ujec_uzupelniajacych_i_przejsc.md`; warstwa Sceny 1 z osia ms: `B07_kadry_uzupelniajace_i_przejscia_s1.md`; zasada wizualna i rytm: A01 sekcja 7. Definicja robocza (jak w A01 7.1): kadr bez postaci = zadna postac z obsady nie jest podmiotem ujecia; anonimowe tlo ludzkie dozwolone w ujeciach ustanawiajacych.

**Kody wykonania w Seedance 2.5** (PROPOZYCJA; kazdy z odnosnikiem; skutecznosc ruchu kamery z promptu: BRAK DANYCH, GL-08). T2V = tekst do wideo (bez obrazu wejsciowego); I2V-FF = obraz do wideo z `first_frame` z planszy REF (GL-01); I2V-FL = z `first_frame` i `last_frame` (GL-01); REF = obraz do wideo w trybie referencji, plansza jako `reference_image` (GL-02; nie laczy sie z I2V-FF ani I2V-FL w jednym zadaniu). [T2V], [I2V-FF], [I2V-FL], [REF] to te kody w nawiasach w tabelach; [GRAF] = element graficzny lub napis dodany w montazu (BD-12); [MONTAZ] = ciecie, przenikanie, most dzwiekowy, czern (A01 sek. 7). **Status:** [SC] w scenariuszu; [R4] tylko w materialach rz.4; [PROP] **PROPOZYCJA REZYSERSKA** (nie kanon; wchodzi po akceptacji Q11). Kadr samodzielny ma co najmniej 4 s (GL-03); krotsza wstawka to docinanie w montazu. Dla Sceny 1 kolumna "Miejsce" podaje czas wstawki jako propozycje miedzy istniejacymi klipami `P002`: wstawka **przesuwa pozniejsze klipy o swoj czas i nie zmienia kanonicznych kwestii ani ich czasu wzgledem klipu**; dokladne ms i wplyw na sume sceny rozstrzyga `B07` (S-U9).

### 7.1 Nowy Swiat (KL-01) — szczegolowo

| ID | Typ | Opis do promptu (EN, PROPOZYCJA) | Rola | Miejsce (odnosnik) | Wykonanie | Status | Dzwiek |
|---|---|---|---|---|---|---|---|
| KBL-NS-01 | establishing | `High aerial establishing shot of Nowy Swiat, Warsaw, warm morning, one yellow tram, a mixed crowd of women and men, slowly descending to street level; no main characters.` | miejsce, czas | S1, otwarcie, K01: 0-9000 ms (kl. 0-216); A01 KB-01 | [T2V] (bez planszy); wariant z plansza: [I2V-FF] z REF-NS-04 | SC + R4 + P002 | ambient, tramwaj, bez muzyki |
| KBL-NS-02 | detal / makro | `Macro of the flat chipped top of a low pale-grey stone wall in warm low light from the left; no objects, no hands.` | detal, cisza | S1, propozycja wstawki przed K02 (przed 9000 ms) | [I2V-FF] z REF-NS-09 | PROP | ambient z oddali |
| KBL-NS-03 | atmosfera / ruch | `Wide empty street frame: a yellow tram passes slowly along a single tram line, tenement facades behind; no foreground people.` | czas, zycie miasta | S1, propozycja wstawki miedzy K01 a K02; «Tramwaj na Nowym Świecie.» (SC L68) | [I2V-FF] z REF-NS-01; kierunek wg Q3 | PROP (motyw SC) | przejazd tramwaju, szyny |
| KBL-NS-04 | detal / przejsciowy | `Low-angle tilt up along a wooden pole with overhead tram wires against pale facades and a clear sky.` | miejsce, oddech | S1, element K01 w 3000-6000 ms («druty tramwajowe», ROZP L20); jako osobny kadr: propozycja | [I2V-FF] z REF-NS-06 | R4 (element); PROP (osobny kadr) | ambient, brzek sieci w oddali |
| KBL-NS-05 | detal | `Medium detail of ground-floor shopfronts, a bookshop, a cafe and a pharmacy, with blank illegible signs, awnings drawn, warm light.` | miejsce | S1, element K01 w 3000-6000 ms («szyldy sklepów», ROZP L20) | [I2V-FF] z REF-NS-07; napisy w montazu | R4 (element); PROP | gwar, kroki |
| KBL-NS-06 | detal / atmosfera | `Pigeons on grey cobblestones, one flutters up, soft warm side light, shallow depth of field.` | zycie, oddech | S1, propozycja wstawki; motyw rz.4 (F1 L90) | [I2V-FF] z REF-NS-08 | R4 + PROP | gruchanie, trzepot skrzydel |
| KBL-NS-07 | detal | `A cafe table with two cups and a paper takeaway coffee cup, warm morning light, sounds of laughter from other tables, nobody in frame.` | czas, codziennosc | S1; motyw: «Ludzie z kawami» (SC L68), «śmiech przy stolikach» (SC L70) | [T2V] | PROP (motyw SC) | smiech przy stolikach bez slow |
| KBL-NS-08 | atmosfera / ruch | `A bicycle rides past on the cobbled street, a bell rings once; the rider is an anonymous silhouette.` | czas | S1; «rowery» (SC L69); dzwonek roweru w K01: 6250-6750 ms (P002 E015) | [T2V] | SC (motyw) + P002 | dzwonek roweru |
| KBL-NS-09 | przejsciowy / pusty po wyjsciu | `Static shot of the plain entrance of a university building, a double door slowly closing, steps in warm light; nobody in frame.` | przejscie z ludzi do pustki | S1, propozycja wstawki miedzy K07 a K08 (po 70000 ms); «Idą razem w stronę budynku» (SC L119) | [I2V-FF] z REF-NS-03 | PROP | zamykajace sie drzwi, kroki cichna |
| KBL-NS-10 | pusty kadr po wyjsciu | `Static wide shot of the empty low grey stone wall, the street keeps living behind it, a tram passes.` | oddech, symbol | S1, koniec, K08: 70000-75000 ms (kl. 1680-1800); «Kamera zostaje na pustym murku przez chwilę.» (SC L122); A01 KB-03 | [I2V-FF] REF-NS-02 | SC + P002 | ambient; dzwiek tramwaju 72000-74500 ms (E116), kroki od 74500 ms (E118); obraz tramwaju 72000-74000 ms (E115) |
| KBL-NS-11 | atmosfera / swiatlo | `Warm low sun grazing a pale tenement facade, long soft shadows creeping across cobblestones; no people.` | czas, swiatlo | S1, propozycja; swiatlo: SC L66 | [T2V] | PROP | cichy ambient |
| KBL-NS-12 | przebitka (rym) | `The same Nowy Swiat street as in the opening, now empty, morning light, no tram.` | symbol, kontrast z S1 | S14, «Ulice Warszawy.» (SC L1169); A01 KP-06; RL-10 | [I2V-FF] z REF-NS-10 | PROP | cisza, odlegle syreny |
| KBL-NS-13 | pusty kadr po wyjsciu | `The low stone wall from the opening, now with no one and no street life.` | symbol | S14 lub przed S15; A01 KP-07 | [I2V-FF] REF-NS-02 (plansza juz bez ludzi i pojazdow) | PROP | cisza |

### 7.2 Sala PSE (KL-02)

| ID | Typ | Opis do promptu (EN, PROPOZYCJA) | Rola | Miejsce (odnosnik) | Wykonanie | Status | Dzwiek |
|---|---|---|---|---|---|---|---|
| KBL-PSE-01 | establishing | `Wide shot of a large control room, a huge video wall with a green map of Poland, rows of consoles, anonymous staff, cool light.` | miejsce | S2, otwarcie; «Ogromna sala operacyjna.» (SC L131); A01 KB-04 | [I2V-FF] z REF-PSE-01 | SC + R4 | hum sali, klawisze |
| KBL-PSE-02 | detal / insert | `Insert of the video wall: an abstract network map, mostly green, calm.` | stan: spokojnie | S2; «Zielona, spokojna.» (SC L132); INS L67 | [T2V]; opisy [GRAF] | SC + R4 | hum |
| KBL-PSE-03 | detal | `Insert: a hard yellow folder lying flat on a desk half covered by papers; then a closed metal cabinet door.` | symbol | S2; «Marta odkłada teczkę do szafy.» (SC L158); A01 KB-05 | [I2V-FF] REF-PSE-04, REF-PSE-03 | SC + R4 | hum |
| KBL-PSE-04 | przebitka | `Static shot of a closed grey metal cabinet in the background of a control room, soft focus.` | pamiec, Piotr | S6; «patrzy na szafę» (SC L582); INS L13 | [I2V-FF] REF-PSE-03 | SC + R4 | cisza 3 s po «Pewnie zakłócenia.» (DZW L62) |
| KBL-PSE-05 | detal / insert | `Insert of the video wall: more orange points than before, a few scattered red.` | czas, eskalacja | S5 i S11; SC L373 (spokojne) vs INS L68-L69 — RL-07; SC L1042 | [T2V]; opisy [GRAF] | R4 (S5), SC (S11) | hum glosniejszy w S11 |
| KBL-PSE-06 | pusty kadr po wyjsciu | `Close view of an empty workstation: a coffee mug, a keyboard, a dark screen.` | nieobecnosc | S11; «Gdzie jest Tomek?»; A01 KP-05, KB-18 | [I2V-FF] z REF-PSE-05 | PROP + SC | hum bez glosow |
| KBL-PSE-07 | pusty kadr / atmosfera | `The control room almost deserted: abandoned mugs, an overturned chair, the video wall nearly all orange with many red points.` | koniec swiata pracy | S14; «Zostawione kubki.» «Krzesło przewrócone.» (SC L1173) | [I2V-FF] z REF-PSE-06 | SC | cisza, syreny |

### 7.3 Pozostale lokacje glowne

| ID | Typ | Opis do promptu (EN, PROPOZYCJA) | Rola | Miejsce (odnosnik) | Wykonanie | Status | Dzwiek |
|---|---|---|---|---|---|---|---|
| KBL-BSL-01 | establishing | `Wide static view of a sterile laboratory, a glass laminar-flow cabinet, a ceiling-corner camera with a red light clearly visible, cold fluorescent light.` | miejsce; kamera widoczna przed gestem | S3, otwarcie; NTECH L17; BS3 L29 | [I2V-FF] REF-BSL-01 | R4 (zgodne z SC L275) | szum wentylacji |
| KBL-BSL-02 | detal / insert | `Close view of a laminar-flow cabinet bench with a single vial of clear liquid, cold light, no hands.` | symbol | S3; «fiolka z bezbarwnym płynem» (SC L266); INS L36 | [I2V-FF] REF-BSL-02 | SC + R4 | wentylacja |
| KBL-BSL-03 | detal / sciana | `A laboratory wall with printouts and one hand-drawn growth curve with an illegible caption; static.` | symbol «Adam» | S3; SC L272-L273; BS3 L38; napis [GRAF] | [I2V-FF] REF-BSL-03 | SC | cisza |
| KBL-BSL-04 | detal | `A ceiling-corner camera whose lens is covered by a small yellow sticky note; no person in frame.` | plan Very | S3; «żółtą karteczkę samoprzylepną» (SC L276); A01 KB-06 | [I2V-FL] REF-BSL-04a -> 04b | SC + R4 | szelest karteczki (DZW L60) |
| KBL-BSL-05 | pusty kadr po wyjsciu | `Static view of the empty laminar-flow cabinet, an empty vial on the bench, cold light, nobody in frame.` | oddech, czyn dokonany | S3, koniec; «Kamera zostaje przy pustym boksie.» (SC L286), «Fiolka jest pusta.» (SC L287); A01 KB-07 | [I2V-FF] REF-BSL-05 | SC | tylko wentylacja |
| KBL-SZP-01 | establishing | `Exterior of a large Warsaw hospital on an ordinary morning, ordinary traffic, no main characters.` | miejsce | przed S4; A01 KP-01 | [T2V] | PROP | ruch uliczny |
| KBL-SZP-02 | atmosfera / ruch | `A busy hospital corridor, staff and trolleys blurred, no faces in focus, cold light.` | czas, zycie | S4; «Szpital działa pełną parą. Hałas, ruch.» (SC L296); BS4 L29 | [I2V-FF] REF-SZP-01 | SC + R4 | kroki, glosniki |
| KBL-SZP-03 | detal / insert | `Close-up of a bedside heart monitor with a steady trace, then the camera slowly pulls back.` | czas, puls | S12, otwarcie; OPIS L96; A01 KB-19 | [T2V]; liczby [GRAF] | R4 + PROP | beep jako metronom |
| KBL-SZP-04 | pusty kadr po wyjsciu | `Empty intensive-care corridor at night, a monitor beep fading to silence; no bed, no patient visible.` | most do "po" | po S12, przed S13; A01 KP-03; ZS-10 | [T2V]/[I2V-FF] | PROP | beep milknie (DZW L66) |
| KBL-SZP-05 | atmosfera / swit | `First grey dawn light in a hospital corridor window, empty chairs along the wall.` | czas | poczatek S13; «ŚWIT» (SC L1107); A01 KP-04 | [I2V-FF] REF-SZP-02 | PROP | kroki, cisza |
| KBL-SZP-06 | pusty kadr po wyjsciu | `The corridor chairs by the wall, now empty; far away a figure walks out of focus.` | oddech | koniec S13; «I idzie dalej.» (SC L1134) | [I2V-FF] REF-SZP-02 | PROP | kroki cichna |
| KBL-UW-01 | detal / tablica | `Close view of a blackboard with equations written in two different colours of handwriting; no people.` | symbol | P2, otwarcie; «Dwa kolory pisma -- jej i jego.» (SC L438); A01 KB-11 | [T2V]; rownania nieczytelne; przy match cucie PRL-05: [I2V-FF] z REF-UW-05 | SC + R4 | cisza |
| KBL-UW-02 | establishing | `Wide view of a university faculty corridor in an earlier decade, a paper notice board, tall windows; nobody in frame.` | miejsce, epoka | P1, otwarcie; OPIS L44; BP1 L27 | [I2V-FF] REF-UW-01 | R4 | kroki w oddali |
| KBL-UW-03 | przejsciowy | `A closed office door with a plain number plate, a corridor behind; the sound of a knock.` | oczekiwanie | P1; «Zatrzymuje się przed drzwiami. Puka.» (SC L202) | [T2V] | PROP | pukanie |
| KBL-UW-04 | detal | `A slightly ajar office door, a thin strip of light across a corridor floor.` | tajemnica | P3; «Drzwi uchylone.» (SC L620) | [T2V] | PROP (motyw SC) | echo korytarza |
| KBL-UW-05 | pusty kadr po wyjsciu | `The same office, shelves half empty, paler rectangles on the walls where pictures hung, boxes on the desk.` | strata | P3; SC L706-L707; REF-UW-04 | [I2V-FF] | PROP | cisza, pakowanie |
| KBL-UW-06 | pusty kadr po wyjsciu | `The blackboard with two colours of chalk writing, the lab empty, one lamp on.` | oddech, symbol | P2, koniec laboratorium; «Potem patrzy na tablicę. Na dwa kolory pisma.» (SC L492) | [I2V-FF] REF-UW-05 | SC | cisza robocza |
| KBL-MVM-01 | detal / insert | `Small kitchen, a child's high chair against the wall, empty, sounds of play from another room.` | symbol (rodzina) | P2; «Puste -- dziecko gdzieś» (SC L498); A01 KB-12 | [I2V-FF] REF-MVM-03 | SC | zabawa z pokoju |
| KBL-MVM-02 | establishing | `A small warm kitchen, a pot on the stove, steam, lamp light, nobody in frame.` | miejsce | P2, otwarcie kuchni (SC L495-L497) | [I2V-FF] REF-MVM-01 | PROP | kuchnia |
| KBL-MVM-03 | atmosfera / okno | `A dark kitchen window onto a city at night, a sink below, still.` | czas, samotnosc | P3 noc; «Za oknem Warszawa w nocy.» (SC L701) | [I2V-FF] REF-MVM-02 | SC | cisza, odlegly miasto |
| KBL-MVM-04 | detal | `A cup of untouched tea on a kitchen table, a thin wisp of steam, nobody in frame.` | napiecie | P3; «Nie pije jej.» (SC L667) | [T2V] | PROP (motyw SC) | cisza |
| KBL-MVM-05 | pusty kadr po wyjsciu | `The same kitchen after everyone has left, one lamp on, two chairs pushed back.` | oddech | P3, po «Wstaje. Wychodzi z kuchni.» (SC L698) | [I2V-FF] REF-MVM-02 | PROP | cisza |
| KBL-SAL-01 | detal | `A television screen showing a news programme with an empty lower-third bar; nobody in frame.` | czas | S9, otwarcie; «Telewizor. Program informacyjny.» (SC L930); A01 KB-16 | [T2V]; pasek [GRAF] | SC | stlumiony prezenter |
| KBL-SAL-02 | detal | `A plate of untouched food on a table, a fork beside it, evening lamp light.` | stan, napiecie | S9; «nietknięty» (SC L970) | [T2V] | SC (motyw) | telewizor w tle |
| KBL-SAL-03 | atmosfera | `A warm table lamp and a flickering blue television glow on a living-room wall; nobody in frame.` | wieczor | S9 | [I2V-FF] REF-SAL-01 | PROP | ambient domowy |
| KBL-SAL-04 | atmosfera / przejsciowy | `Warsaw street at dusk, lit windows, few people, calm.` | czas | przed S9; A01 KP-02 | [T2V] | PROP | odlegly ruch |
| KBL-SAL-05 | pusty kadr po wyjsciu | `An empty sofa and armchair facing a muted television, light flickering on the ceiling.` | oddech | koniec S9 (po «Telewizor gada. Marta słucha.», SC L972) | [I2V-FF] REF-SAL-01 | PROP | telewizor |
| KBL-POK-01 | detal / przebitka | `A sweater on a chair in a corner; then the window and the sky, quiet ordinary street sounds.` | symbol, oddech | S10; SC L993, L1002; A01 KB-17 | [I2V-FF] REF-POK-01 | SC + R4 | dzwieki z okna |
| KBL-POK-02 | detal | `A smartphone lying face up on a floor, the screen dark; nobody in frame.` | strata | S10 koniec; BS10 L81; S14 (SC L1179) | [T2V] | R4 | cisza |
| KBL-POK-03 | atmosfera / okno | `A window with a calm afternoon sky and a distant building, a bird crossing; nobody in frame.` | czas | S10; «Okno. Niebo. Cisza.» (SC L1002) | [I2V-FF] REF-POK-01 | SC | odlegly ruch, ptak |
| KBL-POK-04 | pusty kadr po wyjsciu | `The empty floor space under the window, a patch of afternoon light, no one.` | nieobecnosc | po S10 (przed S11) | [I2V-FF] REF-POK-01 | PROP | cisza |
| KBL-POK-05 | detal | `A yellow sweater with a dinosaur print lying on an armchair, a dark room, the only warm colour in the frame.` | symbol | S14; «Sweter Michała leży na fotelu.» (SC L1180); A01 KB-23 | [I2V-FF] REF-POK-02 | SC + R4 | cisza |
| KBL-TV-01 | detal | `An empty television news studio before the broadcast, a desk and a blue backdrop, bright even light.` | miejsce, norma | W-10; «Studio informacyjne.» (SC L355) | [I2V-FF] REF-TV-01 | PROP (motyw SC) | jingle diegetyczny |
| KBL-TV-02 | detal / ekran | `A wall of several television screens with different studios and alarm bars; no readable text.` | czas, eskalacja | W-7; «Kilka ekranów naraz.» (SC L590); NTECH L58 | [T2V]; paski [GRAF] | SC | nakladajace sie glosy |
| KBL-TV-03 | detal | `A studio desk with cups and papers, uneven light, a tired backdrop; nobody in frame.` | zmeczenie | W-1; «Prezenterka -- ta sama bluzka drugi dzień z rzędu.» (SC L1144) | [I2V-FF] REF-TV-02 | PROP | cisza w studiu |
| KBL-TV-04 | atmosfera | `Several dark television screens, one still lit, a faint hum.` | koniec kanalow | W-1; «Zostały trzy.» (SC L1142) | [T2V] | SC (motyw) | szum |
| KBL-TV-05 | detal | `A quiet interview studio with two empty chairs, a neutral backdrop, no jingle.` | powaga | W-5; «Cisza w studiu po tym zdaniu.» (SC L850) | [I2V-FF] REF-TV-03 | PROP | cisza |
| KBL-MAP-01 | detal / ekran | `A world map as a dark graphic screen, orange zones spreading from the coastlines toward the centre, no labels.` | skala | S14, otwarcie; «Mapa świata. Pomarańczowa -- od brzegów ku środkowi.» (SC L1162); A01 KB-21 | [GRAF] lub [T2V] (decyzja produktowa, A01 KB-21) | SC + R4 | brak lub cichy sygnal |
| KBL-MAP-02 | detal / ekran | `The same map, first red points appear one by one, each with a faint distant alarm.` | czas | S14; «Pierwsze czerwone punkty.» (SC L1163) | [GRAF]/[T2V] | SC | syreny odlegle |
| KBL-MAP-03 | detal / ekran | `A control-room video wall almost entirely orange with a dozen red points.` | stan koncowy | S14; «prawie cała pomarańczowa» (SC L1201), «Kilkanaście czerwonych punktów» (SC L1202) | [GRAF] lub [I2V-FF] REF-PSE-02 | SC | hum, syreny |
| KBL-MAP-04 | detal | `A hotel television showing the world map, a dark room, the screen light on a bedspread; nobody in frame.` | zimna pustka | S14; «Telewizor. Mapa świata.» (SC L1183) | [I2V-FF] REF-O6 | SC | cichy telewizor |
| KBL-MAP-05 | przejsciowy | `The red points on the world map dissolve into the lights of an empty street.` | skala -> miejsce | S14; z mapy do «Ulice Warszawy.» (SC L1169) | [MONTAZ] lub [I2V-FL] | PROP | cichnace syreny |

### 7.4 Przejscia zwiazane z lokacjami

Typy i numeracja par (PR-nn) z A01 sekcja 7.5; tu tylko wykonanie z planszy i klatek lokacji. Typy [PROPOZYCJA] pozostaja decyzjami A01 (`A01 Q11`, `A01 Q12`); ten plik nie rozstrzyga. Wykonanie wszystkich przejsc to [MONTAZ] (ciecie, przenikanie, czern); [I2V-FL] tylko dla match cutu miedzy dwoma sasiednimi klipami (PRL-05).

| ID | Para (lokacje) | Typ (A01) | Uzasadnienie z kart | Wykonanie (klatki lokacji) | Dzwiek |
|---|---|---|---|---|---|
| PRL-01 | S1 -> S2 (Nowy Swiat -> PSE) | CUT TO (PR-01) | «Ten sam ranek, inne życie.» (PRZ L20) | ostatnia klatka K08 (REF-NS-02) -> KBL-PSE-01 | ambient ulicy -> hum sali |
| PRL-02 | S2 -> P1 (PSE -> korytarz UW) | CUT z napisem (PR-02) | skok epoki; napis w montazu (TE-01) | KBL-PSE-03 -> KBL-UW-02 | hum -> kroki korytarza |
| PRL-03 | P1 -> S3 (gabinet UW -> BSL-4) | SMASH CUT (PR-03) | «Barwa spada natychmiast: fluorescencja, czerń, biel.» (SC L262) | drzwi gabinetu -> KBL-BSL-01 | muzyka P1 urwana -> wentylacja |
| PRL-04 | S3 -> S4 (BSL-4 -> szpital) | CUT TO (PR-04) | kontrast ciszy i ruchu: «Szpital działa pełną parą.» (SC L296) | KBL-BSL-05 -> KBL-SZP-01 lub KBL-SZP-02 | cisza -> ruch szpitala |
| PRL-05 | S5 -> P2 (PSE -> laboratorium UW) | DISSOLVE (PR-07) | wejscie w przeszlosc; opcja match cut | PROPOZYCJA match cut: klip KBL-PSE-02 w [I2V-FL] z `last_frame` dobranym do pierwszego kadru KBL-UW-01 (siatka mapy ~ tablica z rownaniami), a KBL-UW-01 wtedy w [I2V-FF] z REF-UW-05; w przeciwnym razie czysty DISSOLVE | cisza po rozmowie -> temat przeszlosci |
| PRL-06 | P2 -> S6 (kuchnia -> PSE) | CUT TO (PR-08) | «Powrót do teraźniejszości.» (PRZ L70) | KBL-MVM-01 -> KBL-PSE-01 | zabawa dziecka -> hum |
| PRL-07 | S7 -> S8 (szyba szpitala -> okno Oslo) | CUT TO (PR-12) | rym: dlon na szybie «kładzie dłoń na szybie» (SC L798) i okno Very «Podchodzi do okna.» (SC L831) | `first_frame` okna Oslo (REF-O1) zblizony do kadru szyby; PROP | cisza |
| PRL-08 | P4 -> S9 (laboratorium Oslo -> salon) | CUT TO (PR-15) | «Najtwardsze cięcie w odcinku.» (PRZ L120) | REF-O2b (laboratorium nocne w Oslo, KL-11) -> KBL-SAL-01 | cisza -> telewizor |
| PRL-09 | S10 -> S11 (pokoj -> PSE) | CUT TO (PR-17) | dwie konsekwencje tej samej katastrofy | KBL-POK-03 -> KBL-PSE-06 | cisza -> hum |
| PRL-10 | S11 -> S12 -> S13 (PSE -> OIT -> korytarz) | CUT + most dzwiekowy (PR-18, PR-19) | monitor milknie, smierci nie pokazujemy (ZS-10) | KBL-SZP-03 -> KBL-SZP-04 -> KBL-SZP-05 | beep -> cisza -> kroki |
| PRL-11 | S14 (stany lokacji) | wg A01 | rytm i czas montazu S14 to pytanie AN3 Q12 (produktowe), poza ta pozycja | KBL-MAP-01 .. KBL-NS-12 .. KBL-POK-05 | syreny, cisza |
| PRL-12 | S14 -> S15 (hotel -> Baltyk) | HARD CUT TO BLACK + ujecie 1 (PR-22) | decyzja produktowa A01 | ostatni kadr S14 -> czern -> KL-11 wiersz O9 | muzyka wygasla -> morze |
| PRL-13 | S1 ... S14 (murek jako rym; nie ciecie bezposrednie) | rym wizualny (PROP), nie match cut: S1 i S14 dzieli S2-S13, a S14 otwiera mapa swiata (SC L1162; KBL-MAP-01) | rym: pusty murek z konca S1 (K08) i pusty murek Zero Day (KBL-NS-13) | KBL-NS-13 startuje z tej samej planszy REF-NS-02 co K08; zgodnosc kadru z koncem S1 to ZALOZENIE do testu zerowego (BD-02), nie gwarancja; miejsce KBL-NS-13 w S14 (lub przed S15) wg wpisu w 7.1, nie na otwarciu S14; ciecie i [I2V-FL] nie dotycza (klipy dzieli cala os); wykonanie [MONTAZ] | cisza |

### 7.5 Lokacje poboczne (KL-11, wiersze O1-O9)

Lokacje poboczne maja mniej kadrow niz lokacje glowne (wymog minimum dotyczy lokacji glownych). Numeracja `KBL-On-nn` wg wiersza `On` z 5.11; kadr z A01 podany jako `KB-nn`. Wiersze bez wlasnego wpisu: O5 = KBL-NS-12 (7.1), O6 = KBL-MAP-04 (7.3); O7 i O8 nie maja kadru bez postaci w SC ani w A01 (decyzja o dolozeniu: Q9).

| ID | Typ | Opis do promptu (EN, PROPOZYCJA) | Rola | Miejsce (odnosnik) | Wykonanie | Status | Dzwiek |
|---|---|---|---|---|---|---|---|
| KBL-O1-01 | atmosfera / tlo | `Night view of Oslo through a window, calm, dry night, distant city hum; nobody in frame.` Wariant z deszczem (`rain`, `distant tram sound`) tylko po decyzji RL-19 / Q16. | czas, ironia | S8, koniec; «Podchodzi do okna. Oslo w nocy -- spokojne, nieświadome.» (SC L831); A01 KB-09 | [I2V-FF] REF-O1 albo [T2V] | PROP (motyw okna: SC L831; deszcz: RL-19) | cisza, odlegly szum miasta (BS8 L16); wariant z deszczem i tramwajem (DZW L80) tylko po RL-19 |
| KBL-O2-01 | detal / insert | `Close-up of a scientific journal page on a laptop screen, title and a small footnote, nobody in frame.` | symbol (przyczyna) | P4; «Strona czasopisma naukowego. Artykuł.» (SC L876); A01 KB-13 | [GRAF] dla tytulu i przypisu; tlo [T2V] | SC + R4 | cisza |
| KBL-O2-02 | atmosfera / tlo | `Oslo in the rain seen through a window, empty frame, steady rain on glass.` | czas, oddech | P4; «Oslo w deszczu. Jej miasto. Jej okno.» (SC L898); A01 KB-14 | [I2V-FF] REF-O2a | SC | deszcz |
| KBL-O2-03 | detal / insert | `Close-up of a hand-written single word on a whiteboard, camera stays on it.` | symbol («Adam») | P4, koniec; «Kamera zostaje na tym słowie.» (SC L921); A01 KB-15 | [GRAF] dla slowa (BD-12); tlo [I2V-FF] REF-O2b | SC | cisza |
| KBL-O3-01 | atmosfera / tlo | `Long calm queue outside a Warsaw hospital entrance and outside a pharmacy, people seen from a distance, no faces in focus.` | czas (eskalacja bez dialogu) | W-7; «Kolejka przed szpitalem w Warszawie -- długa, spokojna.» (SC L597), «Kolejka przed apteką -- wykupione maseczki.» (SC L598); A01 KB-08 | [I2V-FF] REF-O3 albo [T2V] | SC | gwar, kroki |
| KBL-O4-01 | pusty kadr po wyjsciu | `A bare conference hall with a podium and a glass of water, nobody in frame.` | cisza po slowach | S14, po wystapieniu; «Sala bez pytań. Cisza zamiast pytań.» (SC L1198) | [I2V-FF] REF-O4 | PROP (motyw SC) | cisza |
| KBL-O9-01 | establishing | `Very wide aerial shot of a dark-hulled LNG carrier at dawn on a flat steel-grey sea, mist, four white tank domes, a wake behind; nobody visible on deck.` | miejsce, groza | S15, ujecie 1; «UJĘCIE 1 -- bardzo szeroko, z góry.» (SC L1234); «Żadnej sylwetki na pokładzie.» (SC L1238); A01 KB-24 | [I2V-FF] REF-O9 albo [T2V]; filtry tresci: BRAK DANYCH (BD-12) | SC | morze, wiatr, metal; «bez muzyki. Tylko morze, wiatr i metal.» (SC L1230) |
| KBL-O9-02 | detal / insert | `Close-up of a ship's bridge console: a red lamp blinking, a navigation screen with course set, nobody present.` | symbol (maszyna plynie dalej) | S15, ujecie 3; «UJĘCIE 3 -- detal mostka.» (SC L1247); A01 KB-25 | [T2V]; nazwa portu [GRAF] | SC | metal trzeszczy, lampka |
| KBL-O9-03 | przebitka | `Wide shot: the carrier leaves the frame, its bow aimed at a thin line of land with distant terminal lights; gulls, water.` | czas, groza | S15, ujecie 4; «UJĘCIE 4 -- powrót na szeroko.» (SC L1253); «Mewy. Woda. Trzeszczący metal.» (SC L1256); A01 KB-26 | [T2V]; potem «Czarny ekran.» (SC L1260) w [MONTAZ] | SC | mewy, woda, metal; «Cisza trzyma się dłużej, niż jest wygodnie.» (SC L1258) |

## 8. Stale i zmienne elementy lokacji na osi odcinka (zbiorczo)

Zestawienie skrotowe do szybkiej kontroli (szczegoly w kartach). "Stale" = set lock; "zmienne" = dozwolone zmiany miedzy segmentami (bez nowych faktow kanonu).

| Karta | Stale w calym E01 | Zmienne wg segmentu |
|---|---|---|
| KL-01 Nowy Swiat | fasady, torowisko, murek, budynek uczelni, swiatlo ranne z lewej (W1) | ruchome elementy (tlum, tramwaj, rowery, golebie); w S14 ulica pusta |
| KL-02 PSE | telebim, szafa, biurko Marty, uklad konsol, oswietlenie | obsada sali, kubki i krzesla, stan mapy (S2, S5, S11, S14) |
| KL-03 BSL-4 | boks, sciana z krzywa, kamera w rogu, swiatlo fluorescencyjne | fiolka (pelna -> pusta), karteczka na kamerze |
| KL-04 Szpital | korytarz oddzialu, szyba sali wideokonferencji, lozko OIT i monitor | pora (ranek, wieczor, noc, swit), ruch na korytarzu (S4 -> S13) |
| KL-05 UW | korytarz, gabinet Dabrowskiego (pokoj), tablica P2 | wyposazenie i swiatlo wg epoki (P1 -> P3); gabinet Very pusty w P3 |
| KL-06 Mieszkanie | uklad kuchni, okno nad zlewem (propozycja, warunkowa do Q13) | krzeselko tylko w P2; dzien -> noc |
| KL-07 Salon Marty | telewizor w rogu, kanapa i fotel, lampka | tylko stan telewizora i talerz |
| KL-08 Pokoj Karoliny | okno, podloga pod oknem, mebel w kacie | sweter (na meblu / w rekach), pora (S10 popoludnie; S14: BD) |
| KL-09 Studia TV | prezenterka T-10 i T-1, pasek (pozycja) | stan studia: czyste -> brudne; kanaly |
| KL-10 Mapa swiata | projekcja i styl mapy | rozlew pomaranczu i liczba czerwonych punktow |

## 9. Rozbieznosci zrodel (bez rozstrzygania)

Hierarchia: scenariusz E01 (rzad 1) > decyzje wlasciciela (ECHO) > rzad 4. Wiersze oznaczone "SC vs SC" to sprzecznosci wewnatrz rzedu 1; rozstrzyga wylacznie wlasciciel (G3). Wersje A i B podane z cytatem i lokalizacja; "obowiazuje" tylko tam, gdzie SC jednoznacznie rozstrzyga.

| ID | Temat | Wersja A | Wersja B | Status / obowiazuje | Wplyw na karte |
|---|---|---|---|---|---|
| RL-01 | Wysokosc murka | «A low (knee-» (F1 L84) | «A low stone wall, approximately 80–90 cm high.» (INTRO L403) | rz.4 vs rz.4; SC: tylko «murku» (SC L72); do ustalenia na REF-NS-02 (Q1) | KL-01 SL-NS-04; PRZEG L73 odnotowuje te sama rozbieznosc |
| RL-02 | Kierunek swiatla przy tym samym murku | «from the LEFT, slightly in front of the» (F1 L108) | «from the RIGHT side of frame (or upper-right).» (INTRO L429) | czolowka poza zakresem E01; w Scenie 1 obowiazuje lewa (P002 Z5); nie rozstrzygam dla czolowki | KL-01 swiatlo |
| RL-03 | Swiatlo z lewej w kazdym klipie a widok ku wejsciu | «Swiatlo: zlociste, nasycone, poranne, nisko z LEWEJ» (P002 L99) | «wejscie do budynku uczelni widziane od murku» (P002 L122) | wewnatrz `P002`; przy obrocie osi kamery o ok. 180 stopni swiatlo z lewej w obu widokach jest fizycznie niemozliwe | KL-01 5.1.2; Q1 |
| RL-04 | Muzyka w klipie Sceny 1 | «distant cafe music barely audible» (F1 L199) | «NO music, NO score.» (UAF L50); SC: «Muzyka: ciepła, ambientowa, miejska.» (SC L65) | regula audio nalezy do wlasciciela (ECHO-008; A01 RK-16) | KL-01 dzwiek |
| RL-05 | Kierunek jazdy tramwaju | «yellow tram enters the background from the left and begins moving right.» (F1 L175) | «the yellow tram passes right to left, wheels rolling» (P002 L882) | rz.4 vs `P002`; SC milczy; Q3 | KL-01 SL-NS-07 |
| RL-06 | Sala PSE w S11: ile pustych miejsc | «Scena 11: 80% stanowisk pustych.» (NTECH L36) | «Sala normalnie wyglądająca -- ale dwa miejsca są puste.» (SC L1009) | obowiazuje SC (A01 RK-36); w S14 80% (SC L1172); Q7 | KL-02 5.2.1 |
| RL-07 | Stan mapy PSE w S5 | «INSERT na mapę: więcej pomarańczowego. Subtelna zmiana.» (INS L68) | «Marta przy konsolach. Telebimy spokojne.» (SC L373) | obowiazuje SC (AN3 R-50, R-51) | KL-02 5.2.1 |
| RL-08 | Sweter po Michale: krzeslo vs fotel; pokoj vs mieszkanie | «Na krześle w kącie pokoju -- zostawiony sweter.» (SC L993) | «Sweter Michała leży na fotelu.» (SC L1180); pokoj «INT. POKÓJ KAROLINY -- POPOŁUDNIE» (SC L976) vs «Mieszkanie Karoliny.» (SC L1178) | SC vs SC; wlasciciel (A01 RK-14; Q6) | KL-08 SL-POK-02 |
| RL-09 | Salon S9: gdzie siedzi Karolina | «Salon Marty (telewizor, Karolina przy stole)» (PRZ L126) | «Marta na kanapie. Karolina na fotelu z telefonem.» (SC L934) | obowiazuje SC (AN3 R-66); miejsce talerza BRAK DANYCH | KL-07 |
| RL-10 | Puste ulice w S14: czy to Nowy Swiat | «Ulica Warszawy — może Nowy Świat, może inna» (CZOL L106) | A01 KP-06: «(określa miejsce jako Nowy Świat)» (A01 L690) | SC nie wskazuje ulicy (SC L1169); Q8 | KL-01 stan Zero Day; KL-11 O5 |
| RL-11 | Szafa w S14 | «INSERT na zamkniętą szafę w tle.» (INS L14) | «Powrót do Marty. Siedzi sama przy głównej konsoli.» (SC L1200) | obowiazuje SC; teczka/szafa w S14: A01 RK-03 | KL-02 SL-PSE-02 |
| RL-12 | Przestrzen PSE: wyjscie i powrot | «Przy wyjściu z sali Marta mija Tomka.» (SC L161) | «Nieważne, za dużo na głowie. Idę do sali.» (SC L171) | SC vs SC; AN1 E01-35 | KL-02 uklad (wyjscie z sali) |
| RL-13 | Uklad: murek na pierwszym planie, ulica w tle, a wejscie do uczelni | «height) grey dressed-stone wall running along the foreground — THIS is the murek» (F1 L85) | «wejscie do budynku uczelni widziane od murku» (P002 L122) | zadne zrodlo nie definiuje ukladu; kompromis ukosny: 5.1.2; Q1 | KL-01 5.1.2 |
| RL-14 | Tor B: «Warszawa» a P4 w Oslo | «TOR B -- PRZESZŁOŚĆ: Warszawa, lata wcześniej.» (SC L18) | «INT. GABINET W OSLO / MIESZKANIE W OSLO -- PRZESZŁOŚĆ» (SC L866) | SC vs SC; A01 RK-32 | KL-11 O2 |
| RL-15 | Fiolka po pracy | «Fiolka znikła (przeniesiona lub użyta).» (INS L37) | «Fiolka jest pusta.» (SC L287) | obowiazuje SC | KL-03 SL-BSL-04 |
| RL-16 | Liczba poziomow prezenterow | «Styl prezenterów — trzy poziomy:» (NTECH L52) | «T-1:» (NTECH L56) — lista ma cztery pozycje | wewnatrz NTECH; rz.4 | KL-09 |
| RL-17 | Jedna kuchnia Very i Marka w P2 i P3: zrodlo kolowe | «jedna kuchnia w P2 i P3 — A05_biblia_lokacji.md» (A01 L661, KB-12) | «dla mieszkania Very/Marka w dwóch epokach i dla pokoju/mieszkania Karoliny **[KANON, lekki]**» (AN3 sekcja L-02, punkt PROPOZYCJA) | SC milczy o identycznosci (SC L497; SC L637-L701); A01 odsyla do tego pliku, ten plik nie jest zrodlem kanonu; decyzja wlasciciela (G3), Q13 | KL-06 SL-MVM-01 |
| RL-18 | Wartosci hex tych samych obiektow w A05 i w A02 | `A02_przewodnik_wizualny.md` L249: «szary kamien murku `#A9A59C`, cien cieply `#6B4A2E`» i «jasnozolty sweter `#F6D55C`» | ten plik, sekcja 5.1.1 (pole Kolor): murek `#8F8F8A`, cienie `#7A6A58`; sekcja 5.8 (pole Kolor): sweter `#F2D03B` | oba zestawy to PROPOZYCJA REZYSERSKA i ZALOZENIE (nie kanon, nie wartosci ze zrodel); wlasciciel (Q15); zestawienie: 9.1; AN3 L-03 (paleta i swiatlo na osi czasu) | KL-01, KL-02, KL-03, KL-04, KL-08, KL-10 (pola Kolor) |
| RL-19 | Deszcz za oknem Very w S8 | «Za oknem Very: deszcz, odległy tramwaj.» (DZW L80) | «Podchodzi do okna. Oslo w nocy -- spokojne, nieświadome.» (SC L831); w SC L810-L832 nie ma deszczu, deszcz dopiero w P4: «Oslo w deszczu.» (SC L898), «Deszcz pada.» (SC L905); BS8 L16: «Cisza mieszkania. Odległy szum miasta Oslo.»; karta O1 (5.11) tez bez deszczu | rz.4 vs rz.1; obowiazuje SC (brak deszczu w S8) do decyzji wlasciciela; ta sama sprzecznosc zglasza A07 (RD-08); opis obrazu A01 KB-09 zawiera `rain`; Q16 | KL-11 O1; KBL-O1-01 (7.5) |

### 9.1 RL-18: te same obiekty, rozne wartosci hex w A05 i A02

Zestawienie obejmuje obiekty nazwane w obu plikach (paleta serialu: A02 sekcje 3.1-3.6 i 7.6; palety lokacji: sekcja 5 tego pliku). Pozostale wartosci hex A05 (m.in. UW, mieszkanie, salon, studio, kolory scen przeszlosci) nie maja w A02 odpowiednika dla tego samego obiektu i nie sa tu zestawiane. Zgodne: ciemny OIT `#3C4A47` (A02 L264; sekcja 5.4, podkarta 04d) oraz biel studia `#F4F4F4` (A02 L278; sekcja 5.9). Bez rozstrzygania: kalibracja kolorow nalezy do A02 jako skali look-u calego odcinka, a to, ktory zestaw obowiazuje, do wlasciciela (Q15).

| Obiekt | A02 (plik, linia, wartosc) | A05 (sekcja, wartosc) |
|---|---|---|
| murek Nowego Swiatu | L249: `#A9A59C` | 5.1.1: `#8F8F8A` |
| cien na Nowym Swiecie | L249: `#6B4A2E` | 5.1.1: `#7A6A58` |
| sweter z dinozaurem | L249 i L737: `#F6D55C` | 5.8: `#F2D03B` |
| biel korytarza szpitala | L264: `#EEF2F3` | 5.4 (04a): `#E9EEF0` |
| szary szpitala | L264: `#9AA5AA` | 5.4 (04a): `#A9B3B8` |
| blekit i niebieskie akcenty szpitala | L264: `#7FA6B8` | 5.4 (04a): `#6C8FA6` |
| OIT, zielonkawoszary | L264: `#6E7F78` | 5.4 (04d): `#5E6F69` |
| biel fluorescencji BSL-4 | L291: `#F2F6F8` | 5.3: `#EEF3F4` |
| stal BSL-4 | L291: `#B7C0C6` | 5.3: `#B9C2C6` |
| zielony punkt mapy | L736: `#3FA76A` | 5.2: `#3FAE5A` |
| pomaranczowy punkt mapy | L736: `#E8892B`; ten sam plik L317: `#E8832B` | 5.2 i 5.10: `#F08A24` |
| czerwony punkt mapy | L736: `#C8262C`; ten sam plik L317: `#C21F26` | 5.2 i 5.10: `#D73A31` |

Skutek: plansze REF generowane z opisow A05 i z palety A02 daly by rozne odcienie tych samych obiektow; A02 sam podaje dwie wartosci pomaranczu i czerwieni mapy (L317 i L736).

## 10. BRAK DANYCH (z miejscem sprawdzenia)

| ID | Czego brakuje | Gdzie szukano | Jak sprawdzic |
|---|---|---|---|
| BD-01 | Pora roku Sceny 1 | SC L62-L123; F1, UAF, NTECH (tylko rz.4: «wiosna lub wczesne lato») | pytanie Q2 |
| BD-02 | Czy `reference_image` i `first_frame` utrzymuja stale tlo i uklad miedzy klipami | RS3 L60-L62 (istnienie parametrow i ograniczenia trybow, nie skutecznosc) | test zerowy 6.1 pkt 3 |
| BD-03 | Konkretna ulica, numery budynkow i uklad Nowego Swiatu | SC, F1, INTRO, P002, A01 | Q1; zdjecia od wlasciciela |
| BD-04 | Uklad sali PSE (miejsce szafy, okien, drzwi) | SC L127-L173, NTECH L23-L39, BS2 | Q5 |
| BD-05 | Pora i okna w BSL-4; pozycja kamery przemyslowej w sali | SC L258-L289, NTECH L11-L19 | Q5 |
| BD-06 | Uklad korytarza oddzialu i OIT (strona drzwi, miejsce monitora) | SC, BS4, BS12, NTECH L62-L75 | Q5 |
| BD-07 | Znaczenie kolorow mapy PSE (siec czy epidemia) | SC L132, L1042, L1202; INS L63-L72 | AN1 E01-36; decyzja wlasciciela (poza ta pozycja) |
| BD-08 | Miejsce, z ktorego premier oglasza stan wyjatkowy (T-1) | SC L1140-L1155 | Q5 |
| BD-09 | Wyglad wejscia do budynku uczelni | SC L72, L119; P002 sek. 3 | Q1; REF-NS-03 |
| BD-10 | Meble i wyposazenie pokoju Karoliny poza oknem i mebel w kacie | SC L976-L1004; BS10 | Q6 |
| BD-11 | Miejsce talerza w salonie (stolik, blat) | SC L969-L970; BS9 | Q5 |
| BD-12 | Znaczenie `adaptive` dla proporcji klipu; limit dlugosci pola promptu; czytelnosc tekstu generowanego w obrazie; filtry tresci (BSL-4 z fiolka, pacjent z wysypka, realne instytucje) | RS1, RS2, RS3, R005 i AN3 L-17 (GL-05; wspolny BRAK DANYCH w sek. 3.2) | test zerowy (6.1 pkt 3); A08 (sciezka w sek. 13) |

## 11. Pytania ABC do wlasciciela (bez rozstrzygania; odpowiedz = wpis ECHO)

Pytania dotycza decyzji produktowych i rezyserskich oraz lekkich decyzji kanonicznych [KANON, lekki]. Plik niczego tu nie rekomenduje i nie wybiera.

- **ZERO-PAKIET-005-Q1 (uklad i widoki Nowego Swiatu).** A) przyjac uklad ukosny z 5.1.2 (W1 wzdluz ulicy, W2 ku wejsciu przy niewielkim obrocie, swiatlo z lewej w obu); B) uklad frontalny z `F1`/`INTRO`: kamera od strony budynku, ulica w tle, para siedzi twarza do kamery; wymaga zmian w K02, K04, K07 i K08 w osobnym temacie poprawek `P002`; C) wlasciciel wskazuje realne miejsce lub zdjecia, a uklad wynika z nich. Dotyczy RL-03, RL-13, BD-03, BD-09.
- **ZERO-PAKIET-005-Q2 (pora roku Sceny 1).** A) wiosna (UAF L41); B) wczesne lato («wiosna lub wczesne lato», NTECH L113 rz.4); C) bez okreslania pory roku, tylko "ranek" jak w SC L63.
- **ZERO-PAKIET-005-Q3 (tramwaj w Scenie 1).** A) kierunek z lewej do prawej (F1 L175); B) z prawej do lewej (P002 L882); C) kierunek wybrany po tescie zerowym, jeden na cala scene.
- **ZERO-PAKIET-005-Q4 (blok Location w promptach Sceny 1 pod Seedance 2.5).** A) wpisac elementy bloku z 5.1.5 do promptow K01-K08 w ich wersji pod Seedance 2.5, po tescie zerowym; B) prompty K01-K08 zostaja jak w `P002` (zrodlo historyczne), a blok z 5.1.5 dotyczy tylko nowych klipow i kadrow bez postaci; C) dopisac do promptow K01-K08 tylko "no readable signs". Decyzja dotyczy zakresu zmian w pliku `P002` lub jego nastepcy, nie tego pliku.
- **ZERO-PAKIET-005-Q5 (uklad wnetrz: PSE, BSL-4, szpital, salon oraz miejsce, z ktorego premier mowi w T-1).** A) przyjac propozycje ukladu z kart; B) wlasciciel dostarcza plany lub zdjecia (w tym miejsce przemowy premiera); C) plansze wygenerowane z opisow kart sa zatwierdzane jako uklad obowiazujacy (ZL-02); dla miejsca przemowy premiera karta KL-09 nie ma propozycji ukladu, wiec wariant A go nie obejmuje.
- **ZERO-PAKIET-005-Q6 (sweter: krzeslo czy fotel; pokoj czy mieszkanie).** A) krzeslo i "pokoj Karoliny" w S10 i S14 (SC L976, SC L993); B) fotel i "pokoj Karoliny" (SC L1180); C) zostawic rozbieznosc jak w SC i rozstrzygnac na planszy REF-POK. [KANON, lekki]; RL-08.
- **ZERO-PAKIET-005-Q7 (sala PSE w S11).** A) dwa puste miejsca w S11 (SC L1009), 80% dopiero w S14; B) 80% w S11 i S14 (NTECH L36); C) plan stanow per scena ustalony po tescie. RL-06.
- **ZERO-PAKIET-005-Q8 (puste ulice w S14).** A) ta sama ulica co w S1 (rym, A01 KP-06); B) inna ulica Warszawy; C) pierwsze ujecie ta sama ulica, reszta rozne. RL-10.
- **ZERO-PAKIET-005-Q9 (zakres kart pobocznych).** A) rozwinac wszystkie lokacje poboczne z 5.11 do pelnych kart; B) rozwinac tylko te, ktore maja wpisy w sekcji 7.5; C) zostawic skrocone do czasu rozpisania scen.
- **ZERO-PAKIET-005-Q10 (zrodlo plansz referencyjnych).** A) obrazy wygenerowane na podstawie opisow EN z kart (narzedzie do obrazow wskazuje wlasciciel; ten plik go nie wybiera, ECHO-027); B) zdjecia lub rendery dostarczone przez wlasciciela; C) klatki z pierwszych testow wideo zatwierdzone jako plansze. W kazdym wariancie plansze bez rozpoznawalnych twarzy (GL-09).
- **ZERO-PAKIET-005-Q11 (kadry bez postaci spoza SC z sekcji 7).** A) tylko [SC] i [R4]; B) wszystkie [PROP] po akceptacji sekcji 7; C) wybrane wpisy wskazane przez wlasciciela. To jest to samo pytanie co A01 Q11, zawezone do lokacji.
- **ZERO-PAKIET-005-Q12 (marki i instytucje na planszach).** A) fikcyjne odpowiedniki bez logotypow (jak w kartach); B) realne oznaczenia po rozstrzygnieciu tematu praw (ECHO-023; `C04_prawa_i_licencje.md`); C) decyzja osobno dla kazdej instytucji (PSE, WHO, ESA, TVN, szpital). A01 Q9.
- **ZERO-PAKIET-005-Q13 (mieszkanie Very i Marka w dwoch epokach).** A) jedno mieszkanie i ta sama kuchnia w P2 i P3 (SL-MVM-01 zostaje jako set lock); B) kuchnie w P2 i P3 sa rozne (inne mieszkanie lub przebudowa), SL-MVM-01 odpada, powstaja osobne plansze ukladu; C) zachowane tylko elementy stale z SC (okno z widokiem na miasto, lodowka, krzeselko tylko w P2), a uklad pozostalych elementow dobiera sie wg planszy epoki. [KANON, lekki]; RL-17; dotyczy KL-06.
- **ZERO-PAKIET-005-Q14 (plansza lokacji w klipach z postaciami: tryb referencji czy tryb klatek).** A) tryb referencji: plansza lokacji jest jednym z `reference_image` obok referencji postaci (do 30 obrazow, GL-02); B) tryb klatek: plansza lokacji jest `first_frame`, a tozsamosc postaci ma wynikac z klatki startowej (ZALOZENIE do testu zerowego, BD-02; GL-01); C) wybor po tescie zerowym (6.1 pkt 3), osobno dla kazdej lokacji. Oba tryby sie wykluczaja w jednym zadaniu (GL-02); skutecznosc obu: BRAK DANYCH (BD-02). Dotyczy 5.1.3 (kolumna trybu) i ZL-06.
- **ZERO-PAKIET-005-Q15 (wartosci hex lokacji a paleta A02, RL-18).** A) w pakiecie obowiazuja wartosci hex z A02 (karty lokacji dostosowane po decyzji); B) obowiazuja wartosci hex z kart lokacji tego pliku (A02 dostosowane po decyzji); C) obie palety sa tylko probkami, a obowiazujace odcienie ustala sie na planszach REF po tescie zerowym (6.1 pkt 3).
- **ZERO-PAKIET-005-Q16 (deszcz za oknem Very w S8).** A) bez deszczu w S8, deszcz dopiero w P4 (SC L831, SC L898; opis KBL-O1-01 w wersji suchej); B) deszcz i odlegly tramwaj w S8 (DZW L80; wymaga zmiany SC albo decyzji wlasciciela, G3); C) decyzja po obejrzeniu planszy REF-O1 w obu wariantach. [KANON, lekki]; RL-19.

## 12. Zakres i bezpieczenstwo tego pliku

- **Zmieniony plik:** wylacznie `docs/produkcja/pakiet/A05_biblia_lokacji.md`. Skrypty pomocnicze (hashe, kontrola cytatow i tabel) leza w scratchpadzie sesji, poza repozytorium.
- **Hashe wejsc:** policzone `sha256sum` 2026-12-05 tuz przed oddaniem pliku (rewizje po ECHO-048 i ECHO-049) i porownane z tabela w sekcji 2 skryptem pomocniczym; zadne wejscie (w tym `scenariusze/` i `autobot/DECYZJE.md`) nie bylo edytowane. Pliki pakietu spoza tabeli (A02, A03, A04, A06, A07, E01 rejestr) nie sa zrodlem faktow tego pliku; podano tylko ich sciezki (sek. 13).
- **Siec, konta, klucze, API, MCP, generowanie obrazow, glosow i wideo:** brak. Skrypty z archiwum: zaden nie byl uruchamiany.
- **Git:** brak polecen zmieniajacych stan (commit, push, add, checkout).
- **Ranking i wybor narzedzia (ECHO-027):** brak; pytania z sekcji 11 nie rekomenduja wariantow.
- **Kanon:** zadne imie, data, zdarzenie ani kwestia nie zostaly dopisane; elementy "od rezysera" (uklady, kolory, hex, plansze, kadry spoza SC, rytm) maja etykiete PROPOZYCJA REZYSERSKA; opisy EN w sekcjach 5 i 7 to PROPOZYCJA (G2).
- **Decyzje ECHO a ten plik:** ECHO-020 (wiedza widza o relacji Vera-Aga) nie dotyczy lokacji i nie wplywa na karty; ECHO-027 (brak rankingu i wyboru narzedzia), ECHO-030 i ECHO-031 (tylko najnowsze wersje systemow: Seedance 2.5), ECHO-036 (precyzja ms jako plan i kryterium kontroli, sekcje 3.2 i 5.1.3), ECHO-039 i ECHO-040 (ten plik jest punktem pakietu produkcyjnego, szczegolowo tylko Scena 1), ECHO-041 (sekcja 7), ECHO-042 (Sonnet 5.5), ECHO-045 (tresc E01 jako podstawa produkcji; decyzji kanonicznych D-nn nie rozstrzyga) zastosowane jak w sekcjach 3, 5 i 7. ECHO-037 (narzedziem jest Kling) zostalo zastapione w tresci pliku przez ECHO-048 (Seedance 2.5 zamiast Kling 4.0); Kling zostaje tylko jako zrodlo historyczne (P002).
- **E03:** poza zakresem (ECHO-005) i nieopisywany w tym pliku. Scena 15 nalezy do E01 («EXT. BAŁTYK / POKŁAD GAZOWCA LNG -- ŚWIT», SC L1227): wystepuje tylko jako wiersz O9 karty skroconej (lokacja z A01 LK-24) i wpisy KBL-O9-nn w 7.5; ujec nie rozpisano.
- **Hash tego pliku:** podaje raport terminalny Operatora (plik nie moze zawierac wlasnego SHA-256).

## 13. Powiazania z innymi plikami pakietu

| Plik | Powiazanie | Co dostaje z tego pliku |
|---|---|---|
| `A01_biblia_serialu.md` | numeracja `LK-01`..`LK-24` pokryta w 4.1; `KB-nn` i `KP-nn` odpowiadaja wpisom `KBL-xx-nn` w sekcji 7; rozbieznosci RK-14, RK-36 (RL-08, RL-06); decyzje A01 Q11 i Q12 (7.4) | karty lokacji ze stalymi elementami (A01 sek. 8.2: «karty lokacji ze stałymi elementami») |
| `A02_przewodnik_wizualny.md` | kolor, swiatlo i pora per lokacja; skala look-u calego odcinka; kierunek swiatla przy murku (5.1.2) do uzgodnienia z A02; wartosci hex roznia sie od probek A02 (RL-18, 9.1; Q15) | bloki "swiatlo i kolor" kart i plansze REF; mapowanie ID po ustaleniu ID w A02 |
| `A03_biblia_postaci.md` | epoki Very i Dabrowskiego (KL-05, KL-06), sweter w KL-08, kostiumy w tlumie KL-01 | stan lokacji w epokach; propozycja jednej kuchni w P2 i P3 (warunkowa do Q13, nie wymog) |
| `A04_arkusze_glosow.md` | glosy postaci; karty lokacji nie zawieraja mowy postaci (GL-11) | brak wsadu z tego pliku (wpis dla kompletu listy pakietu) |
| `A06_biblia_rekwizytow_i_ciaglosci.md` | fiolka, karteczka, teczka i szafa, mapa PSE, sweter i mebel, tablica z dwoma kolorami pisma | stany lokacji i miejsca rekwizytow (SL-xx-nn) |
| `A07_biblia_dzwieku.md` | dzwiek tla per lokacja | wiersze "Dzwiek tla" kart |
| `A08_przewodnik_promptow_kling.md` (sciezka wg zlecenia; tresc pod Seedance 2.5 wg ECHO-048) | szablon promptu | blok `LOCATION LOCK` (5.1.5) i karta QA lokacji (6.2) |
| `A09_katalog_ujec_uzupelniajacych_i_przejsc.md` | katalog kadrow bez postaci i przejsc dla E01 | sekcja 7 jako wsad dziedzinowy (>= 5 kadrow na lokacje glowna) |
| `B01_karta_sceny1.md` | Scena 1: miejsce i wejscie do sceny | 5.1.2 (widoki kamery) i 5.1.3 (Nowy Swiat w ujeciach) |
| `B05_arkusz_ciaglosci_s1.md` | ciaglosc klatek i rekwizytow Sceny 1 | set lock Nowego Swiatu (5.1.4), karta QA (6.2) |
| `B06_paczka_referencji_s1.md` | lista referencji i plansz Sceny 1 | plansze REF-NS-01..10 (5.1.7) |
| `B07_kadry_uzupelniajace_i_przejscia_s1.md` | kadry uzupelniajace i przejscia Sceny 1 z osia ms | KBL-NS-01..13 (7.1); ms i wplyw na sume sceny rozstrzyga B07 |
| `C01_tracker_produkcji.md` | tracker klipow i prob | wynik karty QA i numer proby (6.1 pkt 5) |
| `C02_kontrola_jakosci.md` | kontrola po klipie | karta QA 6.2 |
| `C04_prawa_i_licencje.md` | marki i instytucje | ZL-08, Q12 |
| `D01_plan_montazu.md` | plan montazu z przejsciami | wykonanie i dzwiek przejsc (7.4) jako wsad |
| `E01_rejestr_decyzji_kanonicznych.md` | decyzje do rejestru | RL-03, RL-06, RL-08, RL-10, RL-17, RL-18, RL-19 oraz pytania z sekcji 11 (ID rejestru po ich nadaniu) |
| `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | zrodlo historyczne planu K01-K08, ms i klatek (narzedzie Kling, ECHO-048) | tabela 5.1.3; zmiany promptow Sceny 1 tylko po Q4 |

## 14. Co jeszcze dolozyc (PROPOZYCJE; nie kanon i nie czesc zlecenia)

1. **Diagram ukladu Nowego Swiatu** z naniesionym kierunkiem slonca, kamerami W1 i W2 i strefami Z0-Z4 (po Q1).
2. **Plan stanow mapy PSE na osi T** (S2, S5, S11, S14), w tym znaczenie kolorow (BD-07, AN3 L-06).
3. **Plan statystow per lokacja** (plec, liczba, aktywnosc), zwlaszcza Nowy Swiat, kolejki, szpital (AN3 L-12).
4. **Dzien i godzina dla S1 i S2** oraz decyzja o oznaczaniu dni T (AN3 R-62) — wplywa na swiatlo.
5. **Zdjecia z planu realnego** (np. Nowy Swiat) do kalibracji kolorow i ukladu (Q10).
6. **Test filtrow tresci** dla lokacji z pacjentem z wysypka, BSL-4 z fiolka, realnych instytucji (BD-12, AN3 L-17).
7. **Test zerowy trybow** (6.1 pkt 3): plansza jako `first_frame` kontra `reference_image` na jednym kadrze Nowego Swiatu w trybie draft (BD-02, Q14).
8. **Biblioteka blokow `LOCATION LOCK`** dla kazdej karty w jednym miejscu (do A08).
9. **Rozwiniecie kart pobocznych** (Q9), przede wszystkim tych z wpisami w sekcji 7.5.
10. **Wersja "bez realnych marek"** wszystkich planszy (po Q12).
