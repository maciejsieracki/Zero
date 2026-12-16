# Brief grafiki E01 — sceny 9 (z wstawką T−7) i 10: klatki START/KONIEC pod zdjęcia przez API (runda 3 fali 0, stan po rundzie 3)

> **ZERO-DOC-12/R1** · S09. Usuń przekładanie dokumentów, wydłuż czytanie o 36 klatek. Spokojny wydech. S10. Zachowaj pierwotne 22, jedną lampę wiszącą i widoczną tylko prawą dłoń przy zlewie w zbliżeniu. Wejście Agi od tyłu ramki, biurko nieruchome. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Pakiet przygotowawczy dla generacji obrazów przez API (ECHO-237, ECHO-254, ECHO-257). Ten plik niczego nie generuje i nic nie kosztuje; szacunek kosztu jest w sek. 7. Wyzwalacz: ECHO-271 (właściciel, 2026-12-10: po scenach 7–8 przygotować scenariusz sc. 9–10 pod zdjęcia). Wzór formatu: `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md` i `media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md`; lista klatek ze stanem: `docs/produkcja/grafika/INWENTARZ_sc9_sc10.md`.

- **Sceny (numery w filmie):** scena 9 = dawna scena 8 (Vera w Oslo, ujęcia `UJ13-01…12`, karta `docs/produkcja/wideo/KARTY_UJEC_scena8.md`); wstawka T−7 (bez numeru, po scenie 9; `UJ10-01…07`, karta `docs/produkcja/wideo/KARTY_UJEC_wstawka_T7.md`); scena 10 = dawny blok P3 (`UJ11-01…44`, karta `docs/produkcja/wideo/KARTY_UJEC_P3.md`, nadrzędna A0.6) — wg `docs/produkcja/NUMERACJA_SCEN_E01.md`.
- **Liczby:** 64 ujęcia (12 + 7 + 45) = 64 klatki START; 3 klatki KONIEC (UJ13-10, UJ11-08b, UJ11-35); razem **67 klatek** i **13 obrazów bazowych** (B1, B2, FA, BT1–BT3, K1–K3, BV1–BV4). Suma zgadza się z kartami (inwentarz, nagłówek).
- **Status w jednym zdaniu (po rundzie 3 fali 0, ostatniej):** powody wstrzymań z pytań (Q47–Q69 = A, ECHO-274) i z nieprzyjętych referencji (ECHO-273) zniknęły: 44 klatki i 7 baz GOTOWYCH; WSTRZYMANE zostają FA, BV1–BV4 i 22 klatki od nich zależne (20 gabinetu, UJ13-07, UJ13-09) do akceptacji obrazów przez właściciela. Fala 0 wykonana w 3 rundach (0,391 USD z 0,60): K1 v2 i K3 v2 = KANDYDAT, UJ11-25 v1 = KANDYDAT, K2 odrzucony w v1, v2 i v3 (BLOCK, limit rund wyczerpany; opcje do właściciela: Flash na UJ8-30 z usunięciem postaci i krzesełka albo pominięcie K2 i UJ11-08a z UJ8-30). Oceny: `media/grafika_seedream/E01_sc9_sc10/OCENA_FALA0_r1.md`, `_r2.md`, `_r3.md`.
- **Stare briefy** `BRIEF_GRAFIKI_E01_sc9_T7.md` i `BRIEF_GRAFIKI_E01_sc10_P3.md` zawierają pełne prompty dla zewnętrznego czatu. Ten brief nie powtarza promptów: opisuje kadr, wejścia, tryb narzędzia i zależności, a treść promptu bierze się z karty (sek. 4) i z odpowiedniego bloku starego briefu (kolumna „prompt źródłowy”). Tam, gdzie się różnią, nadrzędny jest ten brief co do statusu, modelu i wejść.

## 1. Zasady, które obowiązują w każdej klatce

- **Model (ECHO-257).** Seedream 5.5 tylko dla pierwszej referencji nowego widoku lub nowego obiektu (obrazy bazowe). Seedream 5.0 Flash dla klatek START i KONIEC oraz ich poprawek, gdy istnieją referencje wejściowe. Jeżeli Flash nie da 16:9 w pełnej rozdzielczości, wracam do właściciela z wynikiem (bez cichego przełączenia).
- **Najpierw referencje, potem klatki (ECHO-259).** Kolejność: krok 0 (bazy) → klatki. Nowa referencja powstaje tylko wtedy, gdy obiekt nie wystąpił wcześniej albo scenariusz wymaga czegoś, czego istniejący obraz nie pokazuje (ECHO-260). Nowa referencja używa istniejącej jako wejścia.
- **Wygląd decyduje właściciel (ECHO-245).** Pytania o wygląd czekają na odpowiedź hurtem (ECHO-262, ECHO-261); praca idzie dalej na klatkach niezależnych. Klatka zależna od otwartego pytania ma status WSTRZYMANA z numerem pytania i nie ma opisu „na zgadywanie”.
- **Wiek dziecka (ECHO-223, ECHO-230).** Liczb lat nie wpisujemy w prompty, napisy ani opisy do obrazu; dziewczynki na zdjęciu FA opisujemy słowami „młode dziewczynki”, bez liczby.
- **Każda klatka:** usta zamknięte (B-113, K-17), 16:9 pełny kadr bez pasów (B-103, K-14), zero tekstu i liter w obrazie (K-13, K-29; teksty ekranowe tylko w montażu), liczba osób i rekwizytów wg karty („EXACTLY …”), kamera statyczna w opisie kadru, drzwi w stanie z karty. Styl, format, paleta i zakazy: te same co w `BRIEF_GRAFIKI_E01_sc7_sc8.md` sek. 2 i w sek. 2.4 starych briefów sc. 9/T−7 i sc. 10.
- **Kuchnia sc. 10 = kuchnia sc. 7 (ECHO-229):** jedna reguła odbicia — wejściem jest gotowy `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`, nie oryginał M10; wzorce ciągłości (tylko pokój, kolor i światło): przyjęte UJ8-22, UJ8-26, UJ8-30.
- **Płatne wywołania.** Tylko w granicach zlecenia z kwotą (limit tematu ECHO-254: 7 USD łącznie; zakres ECHO-271). Fala 0 wykonana w rundzie 1 zlecenia SEEDREAM-sc9-sc10-FALA0 (limit fali 0,60 USD, wydano 0,187 USD); każde wywołanie jest wpisane do `REJESTR_WYDATKOW_SEEDREAM.json`. Dalsze fale po poleceniu z kwotą.

## 2. Plan ponownego użycia referencji (ECHO-259, ECHO-260)

Stan (ECHO-259): „przyjęta (źródło)”. **Aktualizacja ECHO-273:** właściciel zaakceptował wszystkie referencje z plansz `ref_sc9_sc10_do_akceptacji_1.jpg` i `_2.jpg` (VERA_dzis64, VERA_P3_49, AGA_P3_19, AGA_dzis34_glowny, DABROWSKI_P3_55, DOKTORANTKA_P3_27, KAROLINA_19_3_4_prawo, M03 widok_N, M11, M12, M16, M17 glowny, widok_W, widok_S oraz M03, M08, KAROLINA_19_glowny, AGA_dzis34 z uwag FC 8890bb5), więc dawne „NIEPRZYJĘTA” w tabelach poniżej czytaj jako „przyjęta (ECHO-273)”. Pełna tabela stanów ze źródłami: `docs/produkcja/grafika/INWENTARZ_sc9_sc10.md`, sek. „Stan referencji”.

### 2.1 Postacie

| Postać | Gdzie w sc. 9–10 | Referencja (ścieżka) | Stan | Decyzja |
|---|---|---|---|---|
| Vera dzisiejsza | sc. 9, UJ13-01, -03, -06, -08, -10, -12 | `media/referencje/postacie/VERA_dzis64_glowny.jpg, _3_4_lewo, _profil_lewo, _tyl, _sylwetka` | przyjęta (ECHO-273); twarz porównywana z kadrem filmu sc. 1 (ok. 32 s) `media/E01_ADAM_sceny_finalne/E01_SCENA01_ADAM_Oslo_BSL4_v2.mp4` | użyć; innych wieków Very (`VERA_P1_24`, `VERA_P2_35`, `VERA_P3_49`, `VERA_P4_52`) nie używać w sc. 9 |
| Vera z przeszłości (sc. 10) | sc. 10, kuchnia i gabinet | `media/referencje/postacie/VERA_P3_49_glowny.jpg, _3_4_prawo, _tyl` | przyjęta (ECHO-273) | użyć; nie kopiować twarzy ani stroju z klatek sc. 7 |
| Aga w sc. 10 | sc. 10 | `media/referencje/postacie/AGA_P3_19_glowny.jpg, _3_4_lewo, _tyl` | przyjęta (ECHO-273) | użyć |
| Aga na zdjęciu FA | sc. 9, UJ13-07, -09 (zdjęcie w telefonie) | `media/referencje/postacie/AGA_dzis34_glowny.jpg (tylko twarz i włosy)` | przyjęta (ECHO-273) (przyjęte są tylko widoki 3_4 i tył, sc. 4, ECHO-119) | użyć; ubranie zwykłe, bez fartucha |
| Dwie młode dziewczynki | tylko zdjęcie FA | `brak` | BRAK referencji | nowa (ECHO-260 a); powstaje w FA w 5.5, wygląd do akceptacji właściciela (ECHO-230); wieku nie podajemy |
| Marek Dąbrowski w sc. 10 | UJ11-02, -16, -18, -20, -21, -24 | `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg, _3_4_lewo, _tyl` | przyjęta (ECHO-273); strój wg Q58 = A (ECHO-274) | użyć (Q58 = A: granatowy sweter w serek) |
| Doktorantka | tylko UJ11-02 | `media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg, _3_4_prawo` | przyjęta (ECHO-273) | użyć |
| Karolina (dłonie) | T−7, UJ10-07 | `media/referencje/postacie/KAROLINA_19_glowny.jpg, _3_4_prawo` | `_glowny`: przyjęta (źródło: sc. 2, ECHO-110, ECHO-121); `_3_4_prawo`: przyjęta (ECHO-273) | użyć; twarz i włosy poza kadrem |
| Statyści kolejek | UJ10-04 (13 osób), UJ10-05 (6 osób) | `brak` | nie wymagają referencji (daleko, tył i profil) | opis słowny; nikt w oliwkowej kurtce ani swetrze z naszywką |

### 2.2 Pomieszczenia i rekwizyty

| Miejsce | Gdzie | Referencja (ścieżka) | Stan | Decyzja |
|---|---|---|---|---|
| Pokój Very w Oslo (M17) | sc. 9 | `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_glowny.jpg, _widok_W, _widok_S` | przyjęta (ECHO-273); drzwi uchylone, wąski pas przy oknie, widok_S z ramą okna na pierwszym planie (karta A0.3 pkt 2) | nowe widoki B1 i B2 (ECHO-260 b) z M17 jako wejściem; `widok_N` i `widok_E` nie używać |
| Studio TV (M08) | T−7, UJ10-01…03 | `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg, _widok_W` | przyjęta (źródło: ECHO-187, ECHO-196, wstawka T−10); stacje 2 i 3 nie istnieją | stacja 1 = oryginał; BT1 i BT2 = nowe warianty ścian wideo. Klatki wstawki T−10 (przyjęte, ECHO-187) `media/wstawkaT10/klatki/T10-01_start.jpg` |
| Wejście szpitala (M11) | T−7, UJ10-04 | `media/referencje/miejsca/M11_SZPITAL_WEJSCIE_KOLEJKA_widok_N.jpg` | przyjęta (ECHO-273) | użyć bez zmian (kartki na szybach puste); `glowny` i `widok_W` nie używać (murek w rogu) |
| Apteka (M12) | T−7, UJ10-05 | `media/referencje/miejsca/M12_APTEKA_KOLEJKA_glowny.jpg` | przyjęta (ECHO-273) (i bez stojaka) | BT3 = nowy widok z pustym stojakiem |
| Korytarz wydziału (M03) | sc. 10, UJ11-01, -03, -04 | `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg, _widok_N, _widok_W` | `_glowny`, `_widok_W`: przyjęta (źródło: sc. 5, ECHO-144); `_widok_N`: przyjęta (ECHO-273) | użyć; drzwi gabinetu wg Q62 |
| Gabinet Marka (M04) | sc. 10, UJ11-02 | `media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg; przyjęta klatka sc. 5 `media/blokP1/referencje/zatwierdzone_klatki_S5/E01_S05_gabinet_K1_od_drzwi.jpg`` | przyjęta (źródło: ECHO-134, ECHO-144, README zatwierdzone_klatki_S5) | użyć obu jako wejścia (ECHO-260); gabinet po latach wg Q68 |
| Kuchnia (M10) | sc. 10, UJ11-05…25 | `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png` | przyjęta (pochodna, źródło: DECYZJE w. 969, 1085–1089, ECHO-263) | K1–K3 = nowe widoki (kamery KA, KC, noc); wzorce: UJ8-22, UJ8-26, UJ8-30 (eksporty HD w `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/`) |
| Gabinet Very (nowa lokacja) | sc. 10, UJ11-26…44 | `brak` | BRAK | nowa (ECHO-260 a, ECHO-228 B): BV1–BV4 w 5.5, do akceptacji właściciela; liczba ramek wg Q50 |
| Okno kuchni z widokiem na Warszawę nocą | UJ11-25 | `wynik K3` | pochodna K3 | Flash na K3; bez szyldów i ludzi |
| Telefon Karoliny | T−7, UJ10-06, -07 | `kadr z filmu sc. 2 (ok. 40 s i 47 s): `media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4`` | kadr do wyciągnięcia (0 USD); wygląd rozstrzyga Q54 | po Q54 = A: kadr z filmu jako referencja; inaczej nowa referencja w 5.5 |
| Pokój Karoliny (M16) | tło UJ10-06/-07 tylko jeśli Q65 ≠ A | `media/referencje/miejsca/M16_POKOJ_KAROLINY_glowny.jpg` | przyjęta (ECHO-273) | nie używany w wariancie domyślnym (nieostre ciemne tło) |

## 3. Krok 0 — obrazy bazowe

Wszystkie w Seedream 5.5 (ECHO-257). Kolejność w ramach kroku: FA, K1 → K2, K3, B1 → B2, BT1, BT2, BT3, BV1 → BV2 → BV3, BV4. Wynik każdej bazy przechodzi Operator → Evaluator → Final Control, a baza z dopiskiem „akceptacja właściciela” (FA, BV1–BV4) dodatkowo zatwierdzenie wyglądu przez właściciela.

#### Baza B1 — sc. 9: pokój Very od strony drzwi, drzwi ZAMKNIĘTE, wolny pas przy prawej kwaterze okna (poprawiony widok_W)

| Pole | Wartość |
|---|---|
| Wejścia | `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_W.jpg`; `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_glowny.jpg` |
| Tryb | Seedream 5.5 |
| Zależy od | — |
| Pytania | — (Q55, Q56 = A, ECHO-274) |
| Stan | GOTOWA |
| Plik wyniku | `E01_SC09_BAZA_widok_od_drzwi.png` |
| Prompt źródłowy | `BRIEF_GRAFIKI_E01_sc9_T7.md` blok B1 |

#### Baza B2 — sc. 9: widok z narożnika przy regale, okno po lewej, bez ramy okna i parapetu na pierwszym planie

| Pole | Wartość |
|---|---|
| Wejścia | wynik B1; `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_S.jpg` (tylko kąt kamery) |
| Tryb | Seedream 5.5 |
| Zależy od | B1 |
| Pytania | — (Q55, Q56 = A, ECHO-274) |
| Stan | GOTOWA |
| Plik wyniku | `E01_SC09_BAZA_widok_z_naroznika.png` |
| Prompt źródłowy | tamże blok B2 |

#### Baza FA — sc. 9: zdjęcie profilowe kontaktu w telefonie: Aga z dwiema małymi dziewczynkami w słonecznym parku (ECHO-230; wieku nie podajemy)

| Pole | Wartość |
|---|---|
| Wejścia | `media/referencje/postacie/AGA_dzis34_glowny.jpg` (tylko twarz i włosy) |
| Tryb | Seedream 5.5 |
| Zależy od | — |
| Pytania | — |
| Stan | WSTRZYMANA (akceptacja wyglądu przez właściciela po obejrzeniu obrazu, ECHO-230) |
| Plik wyniku | `E01_SC09_FOTO_Aga_z_dziewczynkami.png` |
| Prompt źródłowy | tamże sek. 4A blok FA |

#### Baza BT1 — T−7: studio stacji 2 (ściana wideo ciemnoczerwono-grafitowa), studio PUSTE, bez tekstu

| Pole | Wartość |
|---|---|
| Wejścia | `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg` |
| Tryb | Seedream 5.5 |
| Zależy od | — |
| Pytania | — (Q59 = A, ECHO-274) |
| Stan | GOTOWA |
| Plik wyniku | `E01_T07_BAZA_stacja2.png` |
| Prompt źródłowy | tamże blok BT1 |

#### Baza BT2 — T−7: studio stacji 3 (ściana wideo ciemnoszaro-biała), z kierunku widok_W, studio PUSTE

| Pole | Wartość |
|---|---|
| Wejścia | `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_W.jpg` |
| Tryb | Seedream 5.5 |
| Zależy od | — |
| Pytania | — (Q59 = A, ECHO-274) |
| Stan | GOTOWA |
| Plik wyniku | `E01_T07_BAZA_stacja3.png` |
| Prompt źródłowy | tamże blok BT2 |

#### Baza BT3 — T−7: apteka z pustym stojakiem na maseczki za lewą taflą witryny, bez krzyża i napisu

| Pole | Wartość |
|---|---|
| Wejścia | `media/referencje/miejsca/M12_APTEKA_KOLEJKA_glowny.jpg` |
| Tryb | Seedream 5.5 |
| Zależy od | — |
| Pytania | — (Q60, Q61 = A, ECHO-274) |
| Stan | GOTOWA |
| Plik wyniku | `E01_T07_BAZA_apteka_stojak.png` |
| Prompt źródłowy | tamże blok BT3 |

#### Baza K1 — sc. 10: kuchnia wieczorem, kamera KA (plan ogólny jak M10_mirrored), 3 krzesła, bez krzesełka dziecięcego

| Pole | Wartość |
|---|---|
| Wejścia | `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png` (wzorzec ciągłości: tylko pokój, kolor, światło) |
| Tryb | Seedream 5.5 |
| Zależy od | — |
| Pytania | — |
| Stan | KANDYDAT (v2, fala 0 runda 2; v1 odrzucona; przyjęcie: Evaluator i FC; uwagi rekwizytów: kubek ze sztućcami, widelec zamiast łyżki, brak chochli, ścierki i pokrywki; nie poprawiać bazy, wymagania w promptach UJ11-08b i UJ11-09) |
| Plik wyniku | `E01_SC10_BAZA_kuchnia_wieczor_KA_v2.png` |
| Prompt źródłowy | `BRIEF_GRAFIKI_E01_sc10_P3.md` blok K1 |

#### Baza K2 — sc. 10: kuchnia wieczorem, kamera KC od stołu na kuchenkę

| Pole | Wartość |
|---|---|
| Wejścia | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png` (wzorzec ciągłości) |
| Tryb | Seedream 5.5 |
| Zależy od | K1 |
| Pytania | — |
| Stan | ODRZUCONA, BLOCK (v1, v2, v3 odrzucone; v3: jedyna referencja UJ8-30, ale kadr nadal szeroki z widocznym stołem, oknem i kredensem, nie średni plan KC; limit 3 rund wyczerpany, bez ponawiania) |
| Plik wyniku | brak (próby: `E01_SC10_BAZA_kuchnia_wieczor_KC_v3.png`, odrzucona) |
| Prompt źródłowy | tamże blok K2 |

#### Baza K3 — sc. 10: kuchnia nocą, kamera KA, przygaszona lampa, czarne okno ze światłami miasta

| Pole | Wartość |
|---|---|
| Wejścia | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png` (wzorzec ciągłości) |
| Tryb | Seedream 5.5 |
| Zależy od | K1 |
| Pytania | — |
| Stan | KANDYDAT (v2, fala 0 runda 2; v1 odrzucona; wejście K1 v2; przyjęcie warunkowe od przyjęcia K1 v2: Evaluator i FC) |
| Plik wyniku | `E01_SC10_BAZA_kuchnia_noc_KA_v2.png` |
| Prompt źródłowy | tamże blok K3 |

#### Baza BV1 — sc. 10: gabinet Very „przed” (3 ramki, półka z książkami, pudło A na biurku, pudło B i walizka), tylna ściana gładka, bez okna

| Pole | Wartość |
|---|---|
| Wejścia | brak obrazu wejściowego: opis z karty P3 A0.6 pkt 9 i sek. 1 |
| Tryb | Seedream 5.5 |
| Zależy od | — |
| Pytania | — (Q50 = A, ECHO-274) |
| Stan | WSTRZYMANA (akceptacja obrazu przez właściciela, ECHO-228) |
| Plik wyniku | `E01_SC10_BAZA_gabinet_Very_przed.png` |
| Prompt źródłowy | tamże sek. 8 blok BV1 |

#### Baza BV2 — sc. 10: gabinet Very „w trakcie” (1 ramka + 2 jaśniejsze ślady, półka w połowie pusta)

| Pole | Wartość |
|---|---|
| Wejścia | wynik BV1 |
| Tryb | Seedream 5.5 |
| Zależy od | BV1 |
| Pytania | — (Q50 = A, ECHO-274) |
| Stan | WSTRZYMANA (akceptacja obrazu przez właściciela, ECHO-228) |
| Plik wyniku | `E01_SC10_BAZA_gabinet_Very_w_trakcie.png` |
| Prompt źródłowy | tamże blok BV2 |

#### Baza BV3 — sc. 10: gabinet Very, widok na drzwi w prawej ścianie (otwarte do środka, skrzydło przy ścianie)

| Pole | Wartość |
|---|---|
| Wejścia | wynik BV1; wynik BV2 |
| Tryb | Seedream 5.5 |
| Zależy od | BV1, BV2 |
| Pytania | — (Q50 = A, ECHO-274) |
| Stan | WSTRZYMANA (akceptacja obrazu przez właściciela, ECHO-228) |
| Plik wyniku | `E01_SC10_BAZA_gabinet_Very_drzwi.png` |
| Prompt źródłowy | tamże blok BV3 |

#### Baza BV4 — sc. 10: gabinet Very, z boku na biurko z krzesłem przy prawym końcu

| Pole | Wartość |
|---|---|
| Wejścia | wynik BV1; wynik BV2 |
| Tryb | Seedream 5.5 |
| Zależy od | BV1, BV2 |
| Pytania | — (Q50 = A, ECHO-274) |
| Stan | WSTRZYMANA (akceptacja obrazu przez właściciela, ECHO-228) |
| Plik wyniku | `E01_SC10_BAZA_gabinet_Very_z_boku.png` |
| Prompt źródłowy | tamże blok BV4 |

## 4. Bloki klatek

Numeracja bloków: S9-01…12 (UJ13-01…12), T7-01…07 (UJ10-01…07), S10-01…45 (UJ11-01…44; S10-09 = UJ11-08b). „Prompt źródłowy” wskazuje blok starego briefu z pełnym tekstem promptu.

### 4.1 Scena 9 — Vera w Oslo, noc (UJ13-01…12)

#### Blok S9-01 — UJ13-01 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan średni z narożnika przy regale: okno po lewej, Vera po prawej w 3/4, twarzą w lewo, czyta z laptopa; usta zamknięte; w wideo bardzo wolny najazd (do ok. 10%) |
| Postacie | Vera (dzisiejsza) |
| Wnętrze | pokój w Oslo, noc (M17) |
| Wejścia (obrazy) | wynik B2; `media/referencje/postacie/VERA_dzis64_3_4_lewo.jpg`; `media/referencje/postacie/VERA_dzis64_glowny.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: B2 |
| Pytania o wygląd | — (Q55, Q56 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | dokładnie jedna osoba, zero odbić w szybie |
| Plik wyniku | `E01_SC09_UJ13-01_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 190; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 1 |

#### Blok S9-02 — UJ13-02 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | zbliżenie ekranu laptopa na wprost, ok. 80% kadru, kamera statyczna, bez postaci; treść ekranu nieczytelna (tekst dojdzie w montażu) |
| Postacie | brak |
| Wnętrze | pokój w Oslo (M17) |
| Wejścia (obrazy) | `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_glowny.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — |
| Stan | GOTOWA |
| Uwagi | zero liter w obrazie |
| Plik wyniku | `E01_SC09_UJ13-02_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 206; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 2 |

#### Blok S9-03 — UJ13-03 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | zbliżenie twarzy od ramion w górę, 3/4 w lewo, tło nieostre; chłodna poświata ekranu i ciepła lampka z lewej |
| Postacie | Vera |
| Wnętrze | pokój w Oslo (M17) |
| Wejścia (obrazy) | wynik B2; `media/referencje/postacie/VERA_dzis64_3_4_lewo.jpg`; `media/referencje/postacie/VERA_dzis64_glowny.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: B2 |
| Pytania o wygląd | — (Q55, Q56 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | usta zamknięte, bez łez |
| Plik wyniku | `E01_SC09_UJ13-03_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 219; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 3 |

#### Blok S9-04 — UJ13-04 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | insert z góry pod kątem ok. 60°: strona tytułowa wydruku na stosie A zajmuje ok. 2/3 kadru, puste linie bez liter, brzeg pliku B nieostry |
| Postacie | brak |
| Wnętrze | biurko Very (M17) |
| Wejścia (obrazy) | `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_W.jpg` (papier, blat, lampka) |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — (Q55 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | liczba wydruków wg karty A0.3 pkt 4 (3 stosy + 1 zszyty + 1 plik B) |
| Plik wyniku | `E01_SC09_UJ13-04_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 232; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 4 |

#### Blok S9-05 — UJ13-05 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | zbliżenie blatu z boku, ok. 35°: stos A z wydrukiem na wierzchu, z prawej płasko plik kartek B; w kadrze żadnej dłoni, twarzy brak |
| Postacie | brak (tylko prawa dłoń w klipie) |
| Wnętrze | biurko Very (M17) |
| Wejścia (obrazy) | wynik B1 |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: B1 |
| Pytania o wygląd | — (Q55, Q56 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | jedna dłoń w klipie, bez drugiej |
| Plik wyniku | `E01_SC09_UJ13-05_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 243; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 5 |

#### Blok S9-06 — UJ13-06 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan średni ciaśniej niż UJ13-01, ten sam kierunek: Vera siedzi, telefon leży przy prawej dłoni ekranem do góry, wygaszony |
| Postacie | Vera |
| Wnętrze | pokój w Oslo (M17) |
| Wejścia (obrazy) | wynik B2; `media/referencje/postacie/VERA_dzis64_3_4_lewo.jpg`; `media/referencje/postacie/VERA_dzis64_glowny.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: B2 |
| Pytania o wygląd | — (Q55, Q56 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | telefon bez logo i napisów |
| Plik wyniku | `E01_SC09_UJ13-06_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 257; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 6 |

#### Blok S9-07 — UJ13-07 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | zbliżenie telefonu w prawej dłoni, ekran na wprost ok. 60% kadru: kontakt „Aga” ze zdjęciem FA, puste pole na imię (tekst w montażu) |
| Postacie | tylko prawa dłoń Very; na zdjęciu Aga i dwie małe dziewczynki |
| Wnętrze | blat i ciepła plama lampki, nieostre |
| Wejścia (obrazy) | wynik UJ13-06 START; wynik FA |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: UJ13-06 START, FA |
| Pytania o wygląd | — (Q55, Q56 = A, ECHO-274) |
| Stan | WSTRZYMANA (FA: akceptacja wyglądu przez właściciela, ECHO-230) |
| Uwagi | TYMCZASOWA do akceptacji FA przez właściciela (ECHO-230) |
| Plik wyniku | `E01_SC09_UJ13-07_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 270; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 7 |

#### Blok S9-08 — UJ13-08 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | zbliżenie twarzy 3/4 w lewo, nieco z dołu i ciaśniej niż UJ13-03, wzrok w dół na telefon poza kadrem; ciepła poświata od dołu |
| Postacie | Vera |
| Wnętrze | pokój w Oslo (M17) |
| Wejścia (obrazy) | wynik B2; `media/referencje/postacie/VERA_dzis64_3_4_lewo.jpg`; `media/referencje/postacie/VERA_dzis64_glowny.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: B2 |
| Pytania o wygląd | — (Q55, Q56 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | usta zamknięte |
| Plik wyniku | `E01_SC09_UJ13-08_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 284; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 8 |

#### Blok S9-09 — UJ13-09 START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | zbliżenie prawej dłoni z telefonem ok. 15 cm nad blatem, kciuk przy dolnej krawędzi, w jednym kadrze miejsce odłożenia; twarzy brak |
| Postacie | tylko prawa dłoń Very |
| Wnętrze | biurko Very (M17) |
| Wejścia (obrazy) | wynik UJ13-07 START; wynik B1 |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: UJ13-07 START, B1 |
| Pytania o wygląd | — (Q55, Q56 = A, ECHO-274) |
| Stan | WSTRZYMANA (FA: akceptacja wyglądu przez właściciela, ECHO-230) |
| Uwagi | TYMCZASOWA do akceptacji FA (ECHO-230) |
| Plik wyniku | `E01_SC09_UJ13-09_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 297; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 9 |

#### Blok S9-10 — UJ13-10 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | plan pełny od strony drzwi (B1), Vera cała, ok. 1/3 wysokości kadru, siedzi przy biurku; kamera statyczna |
| Postacie | Vera (od tyłu) |
| Wnętrze | pokój w Oslo (M17) |
| Wejścia (obrazy) | wynik B1; `media/referencje/postacie/VERA_dzis64_tyl.jpg`; `media/referencje/postacie/VERA_dzis64_sylwetka.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: B1 |
| Pytania o wygląd | — (Q55, Q56 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | tryb klatek; drzwi zamknięte |
| Plik wyniku | `E01_SC09_UJ13-10_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 315; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 10 |

#### Blok S9-10 — UJ13-10 KONIEC (tryb klatek, po klatce START)

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | ten sam kadr: Vera stoi przy prawej kwaterze okna, krzesło odsunięte ok. 30 cm, telefon ekranem w dół na blacie |
| Postacie | Vera (od tyłu) |
| Wnętrze | pokój w Oslo (M17) |
| Wejścia (obrazy) | wynik UJ13-10 START; `media/referencje/postacie/VERA_dzis64_tyl.jpg`; `media/referencje/postacie/VERA_dzis64_sylwetka.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: UJ13-10 START |
| Pytania o wygląd | — (Q55, Q56 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | stopy na podłodze, wolna podłoga na prawo od końca biurka, przed prawą kwaterą okna i dolnym brzegiem zasłony, ok. 0,8 m; zasłona może lekko zasłaniać Verę |
| Plik wyniku | `E01_SC09_UJ13-10_koniec.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 315; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 10 |

#### Blok S9-11 — UJ13-11 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | widok przez prawą kwaterę okna: nocne miasto nad wodą, wzgórza, brzeg zasłony, słaby odblask lampki; bez postaci |
| Postacie | brak |
| Wnętrze | okno pokoju w Oslo (M17) |
| Wejścia (obrazy) | `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_glowny.jpg`; `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_W.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — (Q56 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | zero odbicia postaci w szybie |
| Plik wyniku | `E01_SC09_UJ13-11_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 336; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 11 |

#### Blok S9-12 — UJ13-12 START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | zbliżenie profilu Very w lewo ku szybie od strony biurka, tło ciemna prawa ściana i zasłona, nieostre |
| Postacie | Vera (profil) |
| Wnętrze | pokój w Oslo (M17) |
| Wejścia (obrazy) | `media/referencje/postacie/VERA_dzis64_profil_lewo.jpg`; `media/referencje/postacie/VERA_dzis64_glowny.jpg`; `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_glowny.jpg` (światła miasta) |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — |
| Stan | GOTOWA |
| Uwagi | jeśli Evaluator wykryje wieżę w tle, klatka dziedziczy Q56 |
| Plik wyniku | `E01_SC09_UJ13-12_start.png` |
| Źródło | `KARTY_UJEC_scena8.md` w. 345; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 12 |

### 4.2 Wstawka T−7 — ekrany, kolejki, telefon Karoliny (UJ10-01…07)

#### Blok T7-01 — UJ10-01 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | pełny kadr ekranu odbiornika: puste studio z kierunku widok_N (ściana wideo pośrodku, biurko u dołu), całość lekko nieostra; miejsce na pasek w dolnej ćwiartce |
| Postacie | brak |
| Wnętrze | studio TV (M08), puste |
| Wejścia (obrazy) | `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — (Q59, Q63 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | zero tekstu i logo |
| Plik wyniku | `E01_T07_UJ10-01_start.png` |
| Źródło | `KARTY_UJEC_wstawka_T7.md` w. 179; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 13 |

#### Blok T7-02 — UJ10-02 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | odbiornik pod kątem ok. 25° z lewej, ekran ok. 85% kadru, czarna ramka u góry i z prawej, ciemne puste tło; na ekranie studio w wariancie ciemnoczerwono-grafitowym |
| Postacie | brak |
| Wnętrze | studio TV (M08), puste |
| Wejścia (obrazy) | wynik BT1 |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BT1 |
| Pytania o wygląd | — (Q59, Q63 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | inny kąt niż UJ10-01 |
| Plik wyniku | `E01_T07_UJ10-02_start.png` |
| Źródło | `KARTY_UJEC_wstawka_T7.md` w. 195; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 14 |

#### Blok T7-03 — UJ10-03 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | pełny kadr ekranu jak UJ10-01, ale studio ciemnoszaro-białe z kierunku widok_W (biurko z lewej, ściana wideo ukośnie) |
| Postacie | brak |
| Wnętrze | studio TV (M08), puste |
| Wejścia (obrazy) | wynik BT2 |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BT2 |
| Pytania o wygląd | — (Q59, Q63 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | jeden plan, bez najazdu |
| Plik wyniku | `E01_T07_UJ10-03_start.png` |
| Źródło | `KARTY_UJEC_wstawka_T7.md` w. 209; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 15 |

#### Blok T7-04 — UJ10-04 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan ogólny z placu na wprost fasady szpitala, ludzie ok. 1/6 wysokości kadru, dokładnie 13 osób w kolejce, każda raz, nikt blisko kamery; dzień |
| Postacie | statyści bez referencji (opis słowny, bez maseczek, nikt w oliwkowej kurtce) |
| Wnętrze | wejście szpitala (M11) |
| Wejścia (obrazy) | `media/referencje/miejsca/M11_SZPITAL_WEJSCIE_KOLEJKA_widok_N.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — (Q60, Q61 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | drzwi szpitala zamknięte; kartki na szybach puste |
| Plik wyniku | `E01_T07_UJ10-04_start.png` |
| Źródło | `KARTY_UJEC_wstawka_T7.md` w. 219; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 16 |

#### Blok T7-05 — UJ10-05 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan ogólny z chodnika ukośnie z południowego zachodu na witrynę apteki z pustym stojakiem; dokładnie 6 osób, ludzie ok. 1/3 wysokości kadru; inny kąt niż UJ10-04 |
| Postacie | statyści bez referencji |
| Wnętrze | apteka (M12) |
| Wejścia (obrazy) | wynik BT3 |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BT3 |
| Pytania o wygląd | — (Q60, Q61 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | drzwi apteki zamknięte; druga od drzwi osoba w szarym płaszczu |
| Plik wyniku | `E01_T07_UJ10-05_start.png` |
| Źródło | `KARTY_UJEC_wstawka_T7.md` w. 241; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 17 |

#### Blok T7-06 — UJ10-06 START

| Pole | Wartość |
|---|---|
| Czas klipu | 10 s |
| Kadr | detal z góry prostopadle do ekranu: telefon Karoliny ekranem do góry na środku ciemnego matowego blatu, ok. 70% wysokości kadru; treść wiadomości (18:23) dojdzie w montażu |
| Postacie | brak |
| Wnętrze | ciemny blat, bez innych przedmiotów |
| Wejścia (obrazy) | `media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4` (kadr ok. 40 s i 47 s do wyciągnięcia, 0 USD, ECHO-260; osobnego obrazu telefonu nie ma) |
| Tryb narzędzia | Flash na referencji telefonu z filmu sc. 2 (0 USD wyciągnięcie kadru); przy Q54 inne niż A nowa referencja telefonu w 5.5 |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — (Q54, Q65 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | wygląd telefonu rozstrzyga Q54; po zmianie wariantu nowa referencja telefonu (5.5) |
| Plik wyniku | `E01_T07_UJ10-06_start.png` |
| Źródło | `KARTY_UJEC_wstawka_T7.md` w. 260; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 18 |

#### Blok T7-07 — UJ10-07 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | zbliżenie dłoni z boku i lekko z dołu: telefon pionowo w obu dłoniach, ekran odchylony od kamery, widać tylko poświatę na kciukach; ostrość na kciukach |
| Postacie | tylko dwie dłonie Karoliny, dziesięć palców, bez twarzy i włosów |
| Wnętrze | ciemne rozmyte tło, odległa ciepła lampka |
| Wejścia (obrazy) | wynik UJ10-06 START; `media/referencje/postacie/KAROLINA_19_glowny.jpg`; `media/referencje/postacie/KAROLINA_19_3_4_prawo.jpg` (skóra, rękawy) |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: UJ10-06 START |
| Pytania o wygląd | — (Q54, Q65 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | liczba palców sprawdzana na każdej klatce |
| Plik wyniku | `E01_T07_UJ10-07_start.png` |
| Źródło | `KARTY_UJEC_wstawka_T7.md` w. 277; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc9_T7.md` blok 19 |

### 4.3 Scena 10 — kuchnia i gabinet Very (UJ11-01…44)

#### Blok S10-01 — UJ11-01 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | plan ogólny korytarza wydziału od tyłu, okna z lewej, drzwi z prawej, Vera idzie z teczką w lewej ręce, drzwi Marka (drugie po prawej) uchylone na ok. 25 cm; korytarz pusty |
| Postacie | Vera (od tyłu) |
| Wnętrze | korytarz UW (M03) |
| Wejścia (obrazy) | `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_tyl.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — (Q62, Q47 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | drzwi gabinetu: wg Q62 |
| Plik wyniku | `E01_SC10_UJ11-01_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 383; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 1 |

#### Blok S10-02 — UJ11-02 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | POV Very przez szparę, kamera statyczna: lewe ok. 55% kadru ciemne skrzydło drzwi (nieostre), z prawej przez szparę biurko i okno; Marek i doktorantka przy biurku; Very w kadrze nie ma |
| Postacie | Marek, doktorantka |
| Wnętrze | gabinet Marka (M04) |
| Wejścia (obrazy) | `media/blokP1/referencje/zatwierdzone_klatki_S5/E01_S05_gabinet_K1_od_drzwi.jpg` (przyjęta klatka z sc. 5); `media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg`; `media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — (Q68, Q58 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | doktorantka ma jasne włosy jak Vera: w kadrze tylko ona |
| Plik wyniku | `E01_SC10_UJ11-02_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 395; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 2 |

#### Blok S10-03 — UJ11-03 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | zbliżenie Very od piersi, 3/4 w prawo (ku szparze poza kadrem), tło okna korytarza nieostre; sama w kadrze |
| Postacie | Vera |
| Wnętrze | korytarz UW (M03) |
| Wejścia (obrazy) | `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_widok_W.jpg`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — (Q62, Q47 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | bez skrawka drzwi na pierwszym planie |
| Plik wyniku | `E01_SC10_UJ11-03_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 413; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 3 |

#### Blok S10-04 — UJ11-04 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan średni od tyłu ok. 3 m za Verą, kamera statyczna, uchylone drzwi Marka po prawej w pierwszym planie średnim |
| Postacie | Vera (od tyłu) |
| Wnętrze | korytarz UW (M03) |
| Wejścia (obrazy) | `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_tyl.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | brak bloków wejściowych |
| Pytania o wygląd | — (Q62, Q47 = A, ECHO-274) |
| Stan | GOTOWA |
| Uwagi | bez postaci w szparze |
| Plik wyniku | `E01_SC10_UJ11-04_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 422; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 4 |

#### Blok S10-05 — UJ11-05 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | plan ogólny kuchni, KA: kuchenka i lodówka z lewej, otwarte przejście w tylnej ścianie, okrągły stół z 3 krzesłami z prawej; w klatce startowej dokładnie jedna osoba (Aga jeszcze poza kadrem lub w przejściu) |
| Postacie | Aga (plecak na prawym ramieniu) |
| Wnętrze | kuchnia wieczorem (M10 odbita) |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q47, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | w klipie dwie osoby; Vera siedzi na tylnym krześle |
| Plik wyniku | `E01_SC10_UJ11-05_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 432; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 5 |

#### Blok S10-06 — UJ11-06 START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | plan średni dwójki, KA bliżej i niżej: Aga LEWA przy otwartej lodówce, Vera PRAWA na tylnym krześle z białym kubkiem |
| Postacie | Aga, Vera |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q47, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | dokładnie dwie osoby |
| Plik wyniku | `E01_SC10_UJ11-06_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 447; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 6 |

#### Blok S10-07 — UJ11-07 START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | zbliżenie Very od piersi, 3/4, wzrok w dół na stół; tło kredens i okno z firanką, nieostre |
| Postacie | Vera |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q47, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | sama w kadrze |
| Plik wyniku | `E01_SC10_UJ11-07_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 460; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 7 |

#### Blok S10-08 — UJ11-08a START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | plan średni Agi samej przy kuchence, KC od stołu: kuchenka elektryczna, półka, blat, lodówka |
| Postacie | Aga |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K2; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K2 |
| Pytania o wygląd | — (Q49 = A, ECHO-274) |
| Stan | CZEKA NA K2/K1 (K2 odrzucony w v1–v3, BLOCK; K1 v2 kandydat; opcje: Flash na UJ8-30 albo UJ11-08a z UJ8-30) |
| Uwagi | kuchenka elektryczna, bez płomienia |
| Plik wyniku | `E01_SC10_UJ11-08a_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 470; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 8 |

#### Blok S10-09 — UJ11-08b START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | plan średni szeroki, KA: garnek jeszcze na kuchence, Aga przy niej, Vera PRAWA na tylnym krześle |
| Postacie | Aga, Vera |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q47, Q64, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Wymaganie do promptu | WYMAGANIE REKWIZYTU (runda 3): na blacie przy kuchence leży jedna złożona ścierka; K1 v2 jej nie ma, baza nie jest poprawiana, ścierka ma wejść do promptu klatki. |
| Uwagi | tryb klatek; dwie osoby |
| Plik wyniku | `E01_SC10_UJ11-08b_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 482; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 9 |

#### Blok S10-09 — UJ11-08b KONIEC (tryb klatek, po klatce START)

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | ten sam kadr: garnek na stole, Aga siedzi na lewym krześle, ścierka wg Q64 |
| Postacie | Aga, Vera |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik UJ11-08b START; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: UJ11-08b START |
| Pytania o wygląd | — (Q47, Q64, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | krzesło odsunięte ręką |
| Plik wyniku | `E01_SC10_UJ11-08b_koniec.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 482; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 9 |

#### Blok S10-10 — UJ11-09 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | zbliżenie Agi od piersi, 3/4 w prawo (ku matce), tło tylna ściana z przejściem, nieostra |
| Postacie | Aga |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Wymaganie do promptu | WYMAGANIE REKWIZYTU (runda 3): w garnku na kuchence stoi jedna chochla; K1 v2 jej nie ma, baza nie jest poprawiana, chochla ma wejść do promptu klatki. |
| Uwagi | sama w kadrze |
| Plik wyniku | `E01_SC10_UJ11-09_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 497; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 10 |

#### Blok S10-11 — UJ11-10 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | zbliżenie Very 3/4 w lewo na Agę, tło kredens i okno, nieco wyższy kąt niż UJ11-07 |
| Postacie | Vera |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q47, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | sama w kadrze |
| Plik wyniku | `E01_SC10_UJ11-10_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 506; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 11 |

#### Blok S10-12 — UJ11-11 START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | plan średni Agi przy stole od pasa (garnek i talerz), KA, wzrok w dół i w prawo |
| Postacie | Aga |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q64, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | Very w kadrze nie ma |
| Plik wyniku | `E01_SC10_UJ11-11_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 517; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 12 |

#### Blok S10-13 — UJ11-12 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | zbliżenie Very z wyższego kąta, wzrok w stół, tło blat i kubek |
| Postacie | Vera |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q47, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | sama w kadrze |
| Plik wyniku | `E01_SC10_UJ11-12_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 530; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 13 |

#### Blok S10-14 — UJ11-13 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | plan zbliżony Agi od pasa, łyżka w dłoni, niższy kąt, wzrok w prawo |
| Postacie | Aga |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | sama w kadrze |
| Plik wyniku | `E01_SC10_UJ11-13_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 539; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 14 |

#### Blok S10-15 — UJ11-14 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | duże zbliżenie twarzy Very, wzrok w dół, inna wielkość niż UJ11-10 i -12 |
| Postacie | Vera |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q47, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | sama w kadrze |
| Plik wyniku | `E01_SC10_UJ11-14_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 546; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 15 |

#### Blok S10-16 — UJ11-15 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | plan średni dwójki przy stole, KA nisko na wysokości blatu: Aga LEWA (profil), Vera PRAWA (3/4), garnek na środku |
| Postacie | Aga, Vera |
| Wnętrze | kuchnia wieczorem |
| Wejścia (obrazy) | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K1 |
| Pytania o wygląd | — (Q47, Q64, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | dokładnie dwie osoby |
| Plik wyniku | `E01_SC10_UJ11-15_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 553; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 16 |

#### Blok S10-17 — UJ11-16 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan ogólny kuchni nocą, KA: kuchenka z lewej, stół z prawej, zlew pod czarnym oknem; Vera siedzi na tylnym krześle, Marek przy zlewie |
| Postacie | Vera, Marek |
| Wnętrze | kuchnia nocą |
| Wejścia (obrazy) | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K3 |
| Pytania o wygląd | — (Q47, Q58, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | dokładnie dwie osoby |
| Plik wyniku | `E01_SC10_UJ11-16_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 562; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 17 |

#### Blok S10-18 — UJ11-17 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | zbliżenie Very siedzącej 3/4 w prawo (na plecy Marka), tło kredens, nocne światło |
| Postacie | Vera |
| Wnętrze | kuchnia nocą |
| Wejścia (obrazy) | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K3 |
| Pytania o wygląd | — (Q47, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | sama w kadrze |
| Plik wyniku | `E01_SC10_UJ11-17_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 572; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 18 |

#### Blok S10-19 — UJ11-18 START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | plan średni Marka samego przy zlewie, z tyłu w 3/4, czarne okno przed nim |
| Postacie | Marek |
| Wnętrze | kuchnia nocą |
| Wejścia (obrazy) | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_tyl.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K3 |
| Pytania o wygląd | — (Q58 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | Very w kadrze nie ma |
| Plik wyniku | `E01_SC10_UJ11-18_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 580; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 19 |

#### Blok S10-20 — UJ11-19 START

| Pole | Wartość |
|---|---|
| Czas klipu | 8 s |
| Kadr | plan zbliżony Very siedzącej od pasa, dłonie na blacie, niższy kąt niż UJ11-17, wzrok w prawo |
| Postacie | Vera |
| Wnętrze | kuchnia nocą |
| Wejścia (obrazy) | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K3 |
| Pytania o wygląd | — (Q47, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | sama w kadrze |
| Plik wyniku | `E01_SC10_UJ11-19_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 592; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 20 |

#### Blok S10-21 — UJ11-20 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan średni Marka przy zlewie od przodu-boku, okno częściowo za nim |
| Postacie | Marek |
| Wnętrze | kuchnia nocą |
| Wejścia (obrazy) | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K3 |
| Pytania o wygląd | — (Q58 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | sam w kadrze |
| Plik wyniku | `E01_SC10_UJ11-20_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 600; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 21 |

#### Blok S10-22 — UJ11-21 START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | zbliżenie Marka 3/4 w lewo, tło czarne okno ze światłami miasta, nieostre |
| Postacie | Marek |
| Wnętrze | kuchnia nocą |
| Wejścia (obrazy) | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K3 |
| Pytania o wygląd | — (Q58 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | sam w kadrze |
| Plik wyniku | `E01_SC10_UJ11-21_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 607; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 22 |

#### Blok S10-23 — UJ11-22 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | zbliżenie Very siedzącej prawie en face, wzrok lekko w prawo, bliżej i wyżej niż UJ11-17 |
| Postacie | Vera |
| Wnętrze | kuchnia nocą |
| Wejścia (obrazy) | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K3 |
| Pytania o wygląd | — (Q47, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | sama w kadrze |
| Plik wyniku | `E01_SC10_UJ11-22_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 618; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 23 |

#### Blok S10-24 — UJ11-23 START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | plan średni Very przy stole od kolan, KA bliżej, kamera statyczna, po lewej wolna podłoga za lewym krzesłem ku przejściu |
| Postacie | Vera |
| Wnętrze | kuchnia nocą |
| Wejścia (obrazy) | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K3 |
| Pytania o wygląd | — (Q47, Q49 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | jeden plan przez cały klip |
| Plik wyniku | `E01_SC10_UJ11-23_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 623; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 24 |

#### Blok S10-25 — UJ11-24 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan średni Marka przy zlewie od strony stołu na prawą ścianę, oparty plecami o zlew, twarz 3/4 w lewo |
| Postacie | Marek |
| Wnętrze | kuchnia nocą |
| Wejścia (obrazy) | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K3 |
| Pytania o wygląd | — (Q58 = A, ECHO-274) |
| Stan | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) |
| Uwagi | start = koniec UJ11-21 |
| Plik wyniku | `E01_SC10_UJ11-24_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 638; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 25 |

#### Blok S10-26 — UJ11-25 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | widok przez okno kuchni (POV Marka), statyczny: rozproszone światła okien i latarni, kamienice w oddali, słabe odbicie ciemnej kuchni w szybie |
| Postacie | brak |
| Wnętrze | okno kuchni nocą |
| Wejścia (obrazy) | wynik K3 |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: K3 |
| Pytania o wygląd | — |
| Stan | KANDYDAT (v1, fala 0; przyjęcie: Evaluator i FC) |
| Uwagi | bez ludzi i czytelnych szyldów |
| Plik wyniku | `E01_SC10_UJ11-25_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 645; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 26 |

#### Blok S10-27 — UJ11-26 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | plan średni Very przy lewym końcu biurka: ściana ze zdjęciami i półka z lewej, pudło A na biurku, pudło B i walizka pod ścianą |
| Postacie | Vera |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV1; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV1 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 (ECHO-228) |
| Plik wyniku | `E01_SC10_UJ11-26_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 651; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 27 |

#### Blok S10-28 — UJ11-27 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | detal dłoni Very (bez twarzy), ściana i brzeg pudła A; zdjęcie zdejmowane ze ściany z boku wzdłuż ściany |
| Postacie | tylko dłonie Very |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV1; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV1 |
| Pytania o wygląd | — (Q47, Q50, Q69, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-27_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 659; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 28 |

#### Blok S10-29 — UJ11-28 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan pełny Agi w otwartych drzwiach (prawa ściana), kamera z wnętrza od strony Very, Very w kadrze nie ma |
| Postacie | Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV3 |
| Pytania o wygląd | — (Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-28_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 666; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 29 |

#### Blok S10-30 — UJ11-29 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | plan zbliżony Agi w progu od pasa, 3/4 w lewo, tło futryna i jasny korytarz nieostro |
| Postacie | Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV3 |
| Pytania o wygląd | — (Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-29_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 674; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 30 |

#### Blok S10-31 — UJ11-30 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | zbliżenie Very z boku, wzrok w dół do pudła, dłonie z książką na dole kadru |
| Postacie | Vera |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV2 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | okno ust z audio v4, nie blokuje |
| Plik wyniku | `E01_SC10_UJ11-30_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 684; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 31 |

#### Blok S10-32 — UJ11-31 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | zbliżenie Agi w progu od piersi, 3/4 w lewo, bliżej niż UJ11-29; stoi |
| Postacie | Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV3 |
| Pytania o wygląd | — (Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-31_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 695; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 32 |

#### Blok S10-33 — UJ11-32 START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | plan średni Very przy biurku z wyższego kąta (widać pudło A), wzrok w pudło, książka w prawej ręce |
| Postacie | Vera |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV2 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-32_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 704; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 33 |

#### Blok S10-34 — UJ11-33 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | duże zbliżenie twarzy Agi, 3/4 w lewo |
| Postacie | Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV3 |
| Pytania o wygląd | — (Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-33_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 713; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 34 |

#### Blok S10-35 — UJ11-34 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | zbliżenie Very 3/4 bardziej en face niż UJ11-30, wzrok w prawo na córkę |
| Postacie | Vera |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV2 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-34_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 721; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 35 |

#### Blok S10-36 — UJ11-35 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | plan ogólny gabinetu z boku na biurko, kamera statyczna: Vera LEWA przy pudle A, drzwi przy prawej krawędzi, krzesło przy prawym końcu biurka |
| Postacie | Vera, Aga (w drzwiach lub wchodzi) |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV4; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV4 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | tryb klatek; dwie osoby |
| Plik wyniku | `E01_SC10_UJ11-35_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 731; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 36 |

#### Blok S10-36 — UJ11-35 KONIEC (tryb klatek, po klatce START)

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | ten sam kadr: Aga siedzi na krześle przy prawym końcu biurka, Vera stoi po lewej |
| Postacie | Vera, Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik UJ11-35 START; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: UJ11-35 START |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | krzesło odsunięte ręką |
| Plik wyniku | `E01_SC10_UJ11-35_koniec.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 731; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 36 |

#### Blok S10-37 — UJ11-36 START

| Pole | Wartość |
|---|---|
| Czas klipu | 12 s |
| Kadr | zbliżenie Agi siedzącej od piersi, 3/4 w lewo w górę (matka stoi) |
| Postacie | Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV4; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV4 |
| Pytania o wygląd | — (Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | długość 12 s (Q83) nie zmienia klatki |
| Plik wyniku | `E01_SC10_UJ11-36_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 743; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 37 |

#### Blok S10-38 — UJ11-37 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | plan zbliżony Very stojącej od pasa, niski kąt z poziomu siedzącej Agi, wzrok w prawo w dół |
| Postacie | Vera |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV2 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-37_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 753; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 38 |

#### Blok S10-39 — UJ11-38 START

| Pole | Wartość |
|---|---|
| Czas klipu | 5 s |
| Kadr | duże zbliżenie Agi, inna wielkość niż UJ11-36, wzrok w lewo w górę |
| Postacie | Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV3 |
| Pytania o wygląd | — (Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | okno ust z audio v4, nie blokuje |
| Plik wyniku | `E01_SC10_UJ11-38_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 760; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 39 |

#### Blok S10-40 — UJ11-39 START

| Pole | Wartość |
|---|---|
| Czas klipu | 10 s |
| Kadr | plan średni Very przy biurku od pasa, 3/4, dłonie na blacie obok pudła A, wzrok w prawo na córkę |
| Postacie | Vera |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV2 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-39_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 769; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 40 |

#### Blok S10-41 — UJ11-40 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan zbliżony dwójki z boku od pasa: Vera LEWA stoi przy biurku, Aga PRAWA siedzi, biurko między nimi |
| Postacie | Vera, Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV4; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV4 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | dokładnie dwie osoby |
| Plik wyniku | `E01_SC10_UJ11-40_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 779; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 41 |

#### Blok S10-42 — UJ11-41 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | zbliżenie Agi siedzącej 3/4 w lewo w górę |
| Postacie | Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV3 |
| Pytania o wygląd | — (Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-41_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 784; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 42 |

#### Blok S10-43 — UJ11-42 START

| Pole | Wartość |
|---|---|
| Czas klipu | 7 s |
| Kadr | zbliżenie Very 3/4 |
| Postacie | Vera |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV2 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | czeka też na akceptację BV1–BV4 |
| Plik wyniku | `E01_SC10_UJ11-42_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 792; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 43 |

#### Blok S10-44 — UJ11-43 START

| Pole | Wartość |
|---|---|
| Czas klipu | 4 s |
| Kadr | plan zbliżony dwójki z boku z wyższego kąta niż UJ11-40: Vera LEWA odwrócona do pudła, Aga PRAWA siedzi i patrzy na nią |
| Postacie | Vera, Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV4; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV4 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | dokładnie dwie osoby |
| Plik wyniku | `E01_SC10_UJ11-43_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 801; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 44 |

#### Blok S10-45 — UJ11-44 START

| Pole | Wartość |
|---|---|
| Czas klipu | 6 s |
| Kadr | plan ogólny gabinetu „w trakcie”: Vera LEWA przy pudle A, Aga PRAWA na krześle, pudło B i walizka pod lewą ścianą, otwarte drzwi z prawej; bardzo wolny odjazd w wideo |
| Postacie | Vera, Aga |
| Wnętrze | gabinet Very |
| Wejścia (obrazy) | wynik BV2; wynik BV4; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` |
| Tryb narzędzia | Seedream 5.0 Flash (ECHO-257: są referencje wejściowe) |
| Zależności | klatki i bazy: BV2, BV4 |
| Pytania o wygląd | — (Q47, Q50, Q49 = A, ECHO-274) |
| Stan | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) |
| Uwagi | dokładnie dwie osoby |
| Plik wyniku | `E01_SC10_UJ11-44_start.png` |
| Źródło | `KARTY_UJEC_P3.md` w. 806; prompt źródłowy: `BRIEF_GRAFIKI_E01_sc10_P3.md` blok 45 |

## 5. Pytania o wygląd (zamknięte, ECHO-274) i bramki akceptacji

Pytania dotyczą wyłącznie wyglądu (ECHO-245). **Wszystkie zamknięte wariantem A (ECHO-274, właściciel, 2026-12-10)**; wariant A jest w arkuszu `docs/produkcja/DECYZJE_DO_WLASCICIELA_sc9-12.md`. Poniższa tabela liczy pozycje, których wygląd zależy od pytania (z dziedziczeniem przez bazy i klatki wejściowe).

| Pytanie | Sprawa | Wariant domyślny | Klatki | Bazy |
|---|---|---|---|---|
| Q47 | kolor włosów Very w sc. 10 | A: jasne z siwizną | 30 | 0 |
| Q49 | ten sam strój Very i Agi w kuchni i w gabinecie | A: ten sam strój | 38 | 0 |
| Q50 | liczba ramek na ścianie gabinetu Very | A: 3 ramki, potem 1 i 2 jasne ślady | 20 | 4 |
| Q54 | wygląd telefonu Karoliny | A: jak w gotowym filmie sc. 2 | 2 | 0 |
| Q55 | liczba wydruków na biurku Very | A: 3 stosy + zszyty wydruk + plik kartek + telefon | 10 | 2 |
| Q56 | biała podświetlona wieża za oknem Very | A: zostaje | 10 | 2 |
| Q58 | strój Marka w sc. 10 | A: granatowy sweter w serek | 6 | 0 |
| Q59 | puste studio na ekranach TV | A: puste studio | 3 | 2 |
| Q60 | zielony krzyż i znak szpitala (bez napisów) | A: bez symboli | 2 | 1 |
| Q61 | pora dnia kolejek (dzień) | A: dzień | 2 | 1 |
| Q62 | które drzwi na korytarzu to gabinet Marka | A: drugie po prawej | 3 | 0 |
| Q63 | „kilka ekranów” jako seria trzech ujęć albo podzielony ekran | A: seria trzech ujęć | 3 | 0 |
| Q64 | położenie ścierki po przeniesieniu garnka | A: złożona na stole obok garnka | 4 | 0 |
| Q65 | tło za Karoliną o 18:23 | A: ciemne, nieostre tło | 2 | 0 |
| Q68 | gabinet Marka po latach bez zmian | A: bez zmian | 1 | 0 |
| Q69 | zdjęcie zdejmowane ze ściany „tyłem do kamery” | A: kamera z boku wzdłuż ściany | 1 | 0 |

**Odpowiedź właściciela (ECHO-274):** „Q47 A, Q49 A, Q50 A, Q54 A, Q55 A, Q56 A, Q58 A, Q59 A, Q60 A, Q61 A, Q62 A, Q63 A, Q64 A, Q65 A, Q68 A, Q69 A”. Nie obejmuje akceptacji obrazów BV1–BV4 (ECHO-228) ani FA (ECHO-230).

Zostały dwie bramki akceptacji: BV1–BV4 (20 klatek gabinetu UJ11-26…44) i FA (UJ13-07, UJ13-09 jako TYMCZASOWE). Odbiór referencji zamknięty (ECHO-273).

**Fala 0 (wykonana w rundzie 1):** bazy K1, K2, K3 i klatka UJ11-25 (Flash na K3), po jednym wariancie, 0,187 USD. Wyniki: K1 v1 odrzucona, K2 v1 odrzucona, K3 v1 kandydat, UJ11-25 v1 kandydat (OCENA_FALA0_r1.md). Plan dalszych fal: INWENTARZ, sek. „Stan referencji i fala 0”.

## 6. Rozbieżności źródeł (procedura naprawcza zlecenia)

| Sprawa | Wartość A | Wartość B | Decyzja w pakiecie |
|---|---|---|---|
| Zasięg Q55 (D-S9-3, wydruki) w sc. 9 | karta `KARTY_UJEC_scena8.md` w. 100 i ARK w. 48: B1, B2, UJ13-01, -04, -05, -06, -10 (arkusz: „2 obrazy bazowe + 6 klatek”) | ten brief po dziedziczeniu: dodatkowo UJ13-03, -07, -08, -09 (dołączają B2 lub wynik UJ13-06), razem 10 klatek; stary brief sc9_T7 w. 293 i 405: nagłówki bloków 3 i 8 bez zależności, choć dołączają B2 | Q55 = A (ECHO-274), dla wszystkich 10 klatek |
| Zasięg Q56 (D-S9-2, wieża) w sc. 9 | karta w. 99 i ARK w. 49: B1, B2, UJ13-01, -06, -10, -11 („2 obrazy bazowe + 5 klatek”) | ten brief po dziedziczeniu: dodatkowo UJ13-03, -05, -07, -08, -09, razem 10 klatek | Q56 = A (ECHO-274), dla wszystkich 10 klatek |
| Q48 (kuchenka elektryczna czy gazowa) | ARK w. 41: otwarte, domyślnie elektryczna | karta P3 A0.6 pkt 1: wynika z ECHO-229, kuchenka elektryczna jak w przyjętych klatkach sc. 7 | te same wartości (elektryczna); Q48 nie wstrzymuje klatek, rozbieżność tylko statusu pytania w arkuszu |
| Liczba obrazów w kartach | karta sc. 9 sek. 5 w. 381: „5 obowiązkowych”; karta P3 sek. 5: „13 × ok. 0,04 USD” | ten brief: 13 baz + 67 klatek | liczby z sek. 5 kart są sprzed ECHO-228/229/230/257; obowiązuje tabela z sek. 7 |

## 7. Szacunek kosztu (tylko obrazy; bez wideo)

Stawki wg ECHO-257: Flash 0,018 USD za obraz (referencje wejściowe bez opłaty); 5.5 — 0,035 USD za obraz 2K i 0,008 USD za każdą referencję. Wskaźnik empiryczny z planu sc. 7 (ECHO-271): 1,7 USD / 35 klatek = ok. 0,049 USD na klatkę (średnio ok. 2,7 przebiegu wraz z poprawkami).

| Pozycja | Liczba | Nominalnie (1 przebieg) | Realistycznie |
|---|---|---|---|
| Bazy 5.5, 1 wariant | 13 | 0.62 USD | 1.87 USD (3 warianty jak w REF-sc7-sc8-GENERACJA) |
| Klatki Flash | 67 | 1.21 USD | 3.25 USD (wskaźnik z sc. 7) |
| **Razem** | | **1.83 USD** | **3.88 USD** (1 wariant baz) do **5.12 USD** (3 warianty) |
| Fala 0 r2 (K1–K3 + UJ11-25) | 3 + 1 | 0.19 USD | ok. 0.56 USD |

Liczby klatek i baz się nie zmieniły (13 + 67), więc koszt całości jest ten sam; r2 zmienia tylko to, ile z niego można wydać od razu (fala 0: 0,19 USD nominalnie, wzór: K1 2 referencje, K2 i K3 po 3, po 0,035 + 0,008 za referencję, plus jedna klatka Flash 0,018). Odbiór referencji nic nie kosztuje (pliki istnieją).

**Runda 3 (ostatnia):** K2 v3 (Seedream 5.5, jedyna referencja UJ8-30), 0,043 USD, ODRZUCONY; razem fala 0 0,391 USD, rejestr 1,403 USD z 7. Oceny: `OCENA_FALA0_r3.md`.

**Wykonanie fali 0 (runda 1):** faktycznie 0,187 USD (K1 0,051; K2 0,059; K3 0,059; UJ11-25 0,018), zgodnie z planem 0,19 USD; rejestr po fali 1,199 USD z 7 USD. Powtórka K1 i K2 (nowy wariant) to ok. 0,11 USD i wymaga zgody, bo zlecenie dopuszczało jeden wariant.

Limit tematu ECHO-254: 7 USD; według ECHO-271 wydano 1,012 USD, plan sc. 7 ok. 1,7 USD, zostaje ok. 4,29 USD. Wariant „realistycznie z 3 wariantami baz” (5.12 USD) przekracza ten zapas, więc przed pełną generacją sc. 9–10 potrzebna jest nowa zgoda właściciela albo ograniczenie do 1 wariantu bazy (3.88 USD, mieści się). Stan wydatków może być nowszy niż dane z ECHO-271; kwotę sprawdzam przed startem.

Nie wliczono wideo (Seedance): `KARTY_UJEC_scena8.md` sek. 6 ok. 4,12 USD, `KARTY_UJEC_wstawka_T7.md` ok. 2,57 USD, `KARTY_UJEC_P3.md` ok. 17,21 USD; wideo tylko za osobną zgodą z kwotą.

## 8. Nazwy plików i co odesłać

- Wzór: `E01_<SC09|T07|SC10>_<oznaczenie ujęcia>_<start|koniec>.png`, np. `E01_SC09_UJ13-01_start.png`, `E01_T07_UJ10-04_start.png`, `E01_SC10_UJ11-08b_koniec.png`. Bazy: `E01_SC09_BAZA_…`, `E01_T07_BAZA_…`, `E01_SC10_BAZA_…` (nazwy w sek. 3).
- Katalog wyników: `media/grafika_wyniki/E01_sc9_sc10/` (analogicznie do `E01_sc7_sc8`); nic w tym pakiecie tam nie powstaje.
- Format PNG 16:9, docelowo 1920x1080. Każdy wynik: plik, `.md` z metadanymi (tryb, wejścia, kwota), werdykt Evaluatora, Final Control.

## 9. Źródła

- `docs/produkcja/wideo/KARTY_UJEC_scena8.md` (A0.3, sek. 1–6), `KARTY_UJEC_wstawka_T7.md` (A0.3, sek. 1–6), `KARTY_UJEC_P3.md` (A0.5, A0.6, sek. 1–6).
- `autobot/zlecenia/KARTY-sc9-A03.md`, `KARTY-sc9-sc10-SYNC-01.md`, `PRZYG-sc9-sc10-ZDJECIA.md`.
- `docs/produkcja/wideo/ANALIZA_gotowosci_scena9_Oslo_i_T7.md`, `ANALIZA_gotowosci_scena10_P3.md`, `docs/produkcja/DECYZJE_DO_WLASCICIELA_sc9-12.md`.
- `autobot/DECYZJE.md`: ECHO-223, -228, -229, -230, -231, -245, -254, -257, -259, -260, -261, -262, -263…-268, -271.
- `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md`, `BRIEF_GRAFIKI_E01_sc10_P3.md` (prompty źródłowe), `BRIEF_GRAFIKI_E01_sc7_sc8.md` i `media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md` (wzór), `media/referencje/INWENTARZ_REF_sc7_sc8.md` (wzór inwentarza referencji).
