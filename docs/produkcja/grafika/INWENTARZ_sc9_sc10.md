# Inwentarz klatek START/KONIEC — E01, sceny 9 (z wstawką T−7) i 10 (67 klatek)

**Stan na:** 2026-12-10, runda 3 (ostatnia) zlecenia SEEDREAM-sc9-sc10-FALA0 (aktualizacja o ECHO-272…274; wcześniej runda 2 PRZYG-sc9-sc10-ZDJECIA, wyzwalacz ECHO-271). Dokument sam niczego nie generuje; fala 0 (K1, K2, K3, UJ11-25) została wykonana osobnym skryptem `media/grafika_seedream/E01_sc9_sc10/fala0.py`, koszt 0,187 USD w rundzie 1 i 0,161 USD w rundzie 2 (`fala0_r2.py`) i 0,043 USD w rundzie 3 (`fala0_r3.py`) (wpisy w `media/grafika_seedream/E01_sc7_sc8/REJESTR_WYDATKOW_SEEDREAM.json`). Towarzyszy mu brief `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_sc10.md`.

**Liczba 67:** karty dają 64 ujęcia (sc. 9: 12, wstawka T−7: 7, sc. 10: 45; UJ11-08 = 08a + 08b). Każde ujęcie ma klatkę START (64). Tryb klatek mają 3 ujęcia (UJ13-10, UJ11-08b, UJ11-35) i dostają po jednej klatce KONIEC (3). 64 + 3 = 67. Zgadza się to z kartami: `KARTY_UJEC_scena8.md` A0.3 pkt 9 (12 startowych + 1 końcowa), `KARTY_UJEC_wstawka_T7.md` A0.3 pkt 7 (7 startowych, trybu klatek brak), `KARTY_UJEC_P3.md` sek. 4 i 6 (45 klipów) oraz `ANALIZA_gotowosci_scena10_P3.md` w. 112 (45 startowych, 2 końcowe). Obrazów bazowych (B1, B2, FA, BT1–BT3, K1–K3, BV1–BV4 = 13) nie liczę do klatek, tak jak w inwentarzu sc. 7–8.

**Podział:** sc. 9 = 13 klatek (12 START + 1 KONIEC), wstawka T−7 = 7 (START), sc. 10 = 47 (45 START + 2 KONIEC).

**Wynik w jednym zdaniu (runda 2 fali 0):** klatki: 22 GOTOWA, 22 CZEKA NA K1, 1 KANDYDAT (UJ11-25), 22 WSTRZYMANA (20 gabinet BV, 2 FA) = 67. Bazy: 5 GOTOWE (B1, B2, BT1, BT2, BT3), 2 KANDYDAT (K1 v2, K3 v2), 1 ODRZUCONA/BLOCK (K2: v1, v2, v3 odrzucone), 5 WSTRZYMANE = 13. K2 v3 (jedyna referencja UJ8-30) nadal szeroki kadr, nie średni plan KC; limit rund wyczerpany. Przyjęcie kandydatów robi osobny Evaluator i FC (ECHO-245).

**Źródła:** karty (`KARTY_UJEC_scena8.md` = sc. 9, `KARTY_UJEC_wstawka_T7.md`, `KARTY_UJEC_P3.md` = sc. 10), zlecenia `KARTY-sc9-A03` i `KARTY-sc9-sc10-SYNC-01`, `ANALIZA_gotowosci_scena9_Oslo_i_T7.md`, `ANALIZA_gotowosci_scena10_P3.md`, `DECYZJE_DO_WLASCICIELA_sc9-12.md` (skrót ARK), `autobot/DECYZJE.md` (ECHO-223, -228…-231, -245, -254, -257, -259, -260, -262…-271), `media/referencje/` i wzór `media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md`.

**Znaczenie stanów:**
- **GOTOWA:** wszystkie wejścia są PRZYJĘTE (sek. „Stan referencji”, ECHO-273) albo są w tym inwentarzu GOTOWE lub KANDYDAT, żadne pytanie o wygląd nie jest otwarte (ECHO-274). Generacja możliwa po wprowadzeniu do kolejki (ECHO-262). Dopisek „zależy od K1/K2: v1 odrzucona” oznacza, że klatka czeka na nowy wariant bazy.
- **CZEKA NA K2/K1:** klatka zależy od K2 (UJ11-08a), którego nie ma (BLOCK), i od K1; nie generować do rozstrzygnięcia.
- **CZEKA NA K1:** klatka zależy od bazy K1 (bezpośrednio albo przez K2/K3), a K1 jest tylko kandydatem; nie generować do przyjęcia K1.
- **KANDYDAT:** obraz wygenerowany (v1), oceniony przez Operatora jako kandydat; przyjęcie robi osobny Evaluator i Final Control, wygląd rozstrzyga właściciel (ECHO-245). Nie jest to przyjęcie.
- **WSTRZYMANA (BV1–BV4 / FA):** baza lub klatka czeka na akceptację obrazów BV1–BV4 (ECHO-228) albo FA (ECHO-230) przez właściciela; ECHO-274 tej akceptacji nie obejmuje (trzeba zobaczyć wygenerowane obrazy).
- **BRAK OBRAZU:** na Git nie ma jeszcze żadnego pliku tej klatki (dla wszystkich 67 klatek tak jest; kolumna nie powtarza tego w wierszach).

Wszystkie ścieżki zaczynają się od katalogu głównego repo. „wynik X” to plik, który powstanie w kroku 0 lub w poprzednim bloku; istniejące pliki podaję z pełną ścieżką.

## Tabela 0 — obrazy bazowe (krok 0)

| Baza | Opis | Wejścia | Tryb | Zależy od | Pytania | Stan | Plik wyniku |
|---|---|---|---|---|---|---|---|
| B1 | sc. 9: pokój Very od strony drzwi, drzwi ZAMKNIĘTE, wolny pas przy prawej kwaterze okna (poprawiony widok_W) | `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_W.jpg`; `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_glowny.jpg` | 5.5 | — | — (Q55, Q56 = A, ECHO-274) | ODRZUCONA (v1 FAIL w EVAL 9985a60; v2 fala 1 r2 odrzucony przez Operatora: stolik z rośliną i lampa nadal przy kotarze; runda 3: v3 edycja i v3b Seedream 5.5 odrzucone, limit rund wyczerpany, STOP i nota do właściciela, ECHO-240) | `E01_SC09_BAZA_widok_od_drzwi.png` |
| B2 | sc. 9: widok z narożnika przy regale, okno po lewej, bez ramy okna i parapetu na pierwszym planie | wynik B1; `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_S.jpg` (tylko kąt kamery) | 5.5 | B1 | — (Q55, Q56 = A, ECHO-274) | ODRZUCONA (v1 FAIL w EVAL; v2 i v3 NIE wygenerowane, bo B1 odrzucony, zależność od B1) | `E01_SC09_BAZA_widok_z_naroznika.png` |
| FA | sc. 9: zdjęcie profilowe kontaktu w telefonie: Aga z dwiema małymi dziewczynkami w słonecznym parku (ECHO-230; wieku nie podajemy) | `media/referencje/postacie/AGA_dzis34_glowny.jpg` (tylko twarz i włosy) | 5.5 | — | — | WSTRZYMANA (akceptacja wyglądu przez właściciela po obejrzeniu obrazu, ECHO-230) | `E01_SC09_FOTO_Aga_z_dziewczynkami.png` |
| BT1 | T−7: studio stacji 2 (ściana wideo ciemnoczerwono-grafitowa), studio PUSTE, bez tekstu | `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg` | 5.5 | — | — (Q59 = A, ECHO-274) | KANDYDAT (v1, fala 1 r1, Operator; przyjęcie: Evaluator i FC) | `E01_T07_BAZA_stacja2.png` |
| BT2 | T−7: studio stacji 3 (ściana wideo ciemnoszaro-biała), z kierunku widok_W, studio PUSTE | `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_W.jpg` | 5.5 | — | — (Q59 = A, ECHO-274) | KANDYDAT (v1, fala 1 r1, Operator; przyjęcie: Evaluator i FC) | `E01_T07_BAZA_stacja3.png` |
| BT3 | T−7: apteka z pustym stojakiem na maseczki za lewą taflą witryny, bez krzyża i napisu | `media/referencje/miejsca/M12_APTEKA_KOLEJKA_glowny.jpg` | 5.5 | — | — (Q60, Q61 = A, ECHO-274) | KANDYDAT (v1, fala 1 r1, Operator; przyjęcie: Evaluator i FC) | `E01_T07_BAZA_apteka_stojak.png` |
| K1 | sc. 10: kuchnia wieczorem, kamera KA (plan ogólny jak M10_mirrored), 3 krzesła, bez krzesełka dziecięcego | `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-22_start_1920x1080.png` (wzorzec ciągłości: tylko pokój, kolor, światło) | 5.5 | — | — | KANDYDAT (v2, runda 2: bez krzesełka, część rekwizytów stołu niezgodna; przyjęcie: Evaluator i FC; v1 odrzucona) | `E01_SC10_BAZA_kuchnia_wieczor_KA.png` |
| K2 | sc. 10: kuchnia wieczorem, kamera KC od stołu na kuchenkę | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-30_start_1920x1080.png` (wzorzec ciągłości) | 5.5 | K1 | — | ODRZUCONA, BLOCK (v1, v2, v3 odrzucone; v3 bez krzesełka i bez osoby, rekwizyty kuchenki zgodne, ale kadr szeroki, stół widoczny; nie ponawiać; opcje: Flash na UJ8-30 z zgodą co do ECHO-257, albo pominąć K2) | `E01_SC10_BAZA_kuchnia_wieczor_KC.png` |
| K3 | sc. 10: kuchnia nocą, kamera KA, przygaszona lampa, czarne okno ze światłami miasta | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/E01_SC07_UJ8-26_start_1920x1080.png` (wzorzec ciągłości) | 5.5 | K1 | — | KANDYDAT (v2, runda 2: lampa przygaszona, pokój ciemniejszy, tkaniny na półkach; przyjęcie: Evaluator i FC; v1 uwagi) | `E01_SC10_BAZA_kuchnia_noc_KA.png` |
| BV1 | sc. 10: gabinet Very „przed” (3 ramki, półka z książkami, pudło A na biurku, pudło B i walizka), tylna ściana gładka, bez okna | brak obrazu wejściowego: opis z karty P3 A0.6 pkt 9 i sek. 1 | 5.5 | — | — (Q50 = A, ECHO-274) | WSTRZYMANA (akceptacja obrazu przez właściciela, ECHO-228) | `E01_SC10_BAZA_gabinet_Very_przed.png` |
| BV2 | sc. 10: gabinet Very „w trakcie” (1 ramka + 2 jaśniejsze ślady, półka w połowie pusta) | wynik BV1 | 5.5 | BV1 | — (Q50 = A, ECHO-274) | WSTRZYMANA (akceptacja obrazu przez właściciela, ECHO-228) | `E01_SC10_BAZA_gabinet_Very_w_trakcie.png` |
| BV3 | sc. 10: gabinet Very, widok na drzwi w prawej ścianie (otwarte do środka, skrzydło przy ścianie) | wynik BV1; wynik BV2 | 5.5 | BV1, BV2 | — (Q50 = A, ECHO-274) | WSTRZYMANA (akceptacja obrazu przez właściciela, ECHO-228) | `E01_SC10_BAZA_gabinet_Very_drzwi.png` |
| BV4 | sc. 10: gabinet Very, z boku na biurko z krzesłem przy prawym końcu | wynik BV1; wynik BV2 | 5.5 | BV1, BV2 | — (Q50 = A, ECHO-274) | WSTRZYMANA (akceptacja obrazu przez właściciela, ECHO-228) | `E01_SC10_BAZA_gabinet_Very_z_boku.png` |

BV1–BV4 dodatkowo wymagają akceptacji właściciela przed jakąkolwiek klatką gabinetu (ECHO-228, karta P3 A0.6 pkt 9); FA wymaga akceptacji wyglądu przed wideo UJ13-07 i UJ13-09 (ECHO-230).

## Tabela A — scena 9 (Oslo, T−8), ujęcia UJ13-01…12

| Nr | Klatka | Blok | Wejścia | Tryb | Stan | Zależy od | Źródło |
|---|---|---|---|---|---|---|---|
| 1 | UJ13-01 START | S9-01 | wynik B2; `media/referencje/postacie/VERA_dzis64_3_4_lewo.jpg`; `media/referencje/postacie/VERA_dzis64_glowny.jpg` | Flash | GOTOWA | B2 | KARTY_UJEC_scena8.md w. 190 |
| 2 | UJ13-02 START | S9-02 | `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_glowny.jpg` | 5.5 (wygenerowana) | KANDYDAT (v2, fala 2A r2, Operator, uwaga: tuszowane kropki przycisków okna w pasku nad ekranem; reszta wad z EVAL r1 usunięta; v1 FAIL; plik `E01_SC09_UJ13-02_start_v2.png`; przyjęcie: Evaluator i FC) | — | KARTY_UJEC_scena8.md w. 206 |
| 3 | UJ13-03 START | S9-03 | wynik B2; `media/referencje/postacie/VERA_dzis64_3_4_lewo.jpg`; `media/referencje/postacie/VERA_dzis64_glowny.jpg` | Flash | GOTOWA | B2 | KARTY_UJEC_scena8.md w. 219 |
| 4 | UJ13-04 START | S9-04 | `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_W.jpg` (papier, blat, lampka) | 5.5 (wygenerowana) | KANDYDAT (v1, fala 2A r1, Operator, uwaga: dodatkowe luźne kartki na brzegach; przyjęcie: Evaluator i FC) | — | KARTY_UJEC_scena8.md w. 232 |
| 5 | UJ13-05 START | S9-05 | wynik B1 | Flash | GOTOWA | B1 | KARTY_UJEC_scena8.md w. 243 |
| 6 | UJ13-06 START | S9-06 | wynik B2; `media/referencje/postacie/VERA_dzis64_3_4_lewo.jpg`; `media/referencje/postacie/VERA_dzis64_glowny.jpg` | Flash | GOTOWA | B2 | KARTY_UJEC_scena8.md w. 257 |
| 7 | UJ13-07 START | S9-07 | wynik UJ13-06 START; wynik FA | Flash | WSTRZYMANA (FA: akceptacja wyglądu przez właściciela, ECHO-230) | UJ13-06 START; FA | KARTY_UJEC_scena8.md w. 270 |
| 8 | UJ13-08 START | S9-08 | wynik B2; `media/referencje/postacie/VERA_dzis64_3_4_lewo.jpg`; `media/referencje/postacie/VERA_dzis64_glowny.jpg` | Flash | GOTOWA | B2 | KARTY_UJEC_scena8.md w. 284 |
| 9 | UJ13-09 START | S9-09 | wynik UJ13-07 START; wynik B1 | Flash | WSTRZYMANA (FA: akceptacja wyglądu przez właściciela, ECHO-230) | UJ13-07 START; B1 | KARTY_UJEC_scena8.md w. 297 |
| 10 | UJ13-10 START | S9-10 | wynik B1; `media/referencje/postacie/VERA_dzis64_tyl.jpg`; `media/referencje/postacie/VERA_dzis64_sylwetka.jpg` | Flash | GOTOWA | B1 | KARTY_UJEC_scena8.md w. 315 |
| 11 | UJ13-10 KONIEC | S9-10 | wynik UJ13-10 START; `media/referencje/postacie/VERA_dzis64_tyl.jpg`; `media/referencje/postacie/VERA_dzis64_sylwetka.jpg` | Flash | GOTOWA | UJ13-10 START | KARTY_UJEC_scena8.md w. 315 |
| 12 | UJ13-11 START | S9-11 | `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_glowny.jpg`; `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_W.jpg` | 5.5 (wygenerowana) | KANDYDAT (v2, fala 2A r2b, Operator: tylko prawa szyba i parapet, bez biurka i lampy, chłodna poświata ekranu odbita w szybie; v1 ZWROT FC; plik `E01_SC09_UJ13-11_start_v2.png`; przyjęcie: Evaluator i FC) | — | KARTY_UJEC_scena8.md w. 336 |
| 13 | UJ13-12 START | S9-12 | `media/referencje/postacie/VERA_dzis64_profil_lewo.jpg`; `media/referencje/postacie/VERA_dzis64_glowny.jpg`; `media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_glowny.jpg` (światła miasta) | 5.5 (wygenerowana) | KANDYDAT (v1, fala 2A r1, Operator; przyjęcie: Evaluator i FC) | — | KARTY_UJEC_scena8.md w. 345 |

## Tabela B — wstawka T−7, ujęcia UJ10-01…07

| Nr | Klatka | Blok | Wejścia | Tryb | Stan | Zależy od | Źródło |
|---|---|---|---|---|---|---|---|
| 14 | UJ10-01 START | T7-01 | `media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg` | 5.5 (wygenerowana) | KANDYDAT (v1, fala 2A r1, Operator; przyjęcie: Evaluator i FC) | — | KARTY_UJEC_wstawka_T7.md w. 179 |
| 15 | UJ10-02 START | T7-02 | wynik BT1 | 5.5 (wygenerowana) | KANDYDAT (v1, fala 2A r1, Operator; przyjęcie: Evaluator i FC) | BT1 | KARTY_UJEC_wstawka_T7.md w. 195 |
| 16 | UJ10-03 START | T7-03 | wynik BT2 | 5.5 (wygenerowana) | KANDYDAT (v1, fala 2A r1, Operator; przyjęcie: Evaluator i FC) | BT2 | KARTY_UJEC_wstawka_T7.md w. 209 |
| 17 | UJ10-04 START | T7-04 | `media/referencje/miejsca/M11_SZPITAL_WEJSCIE_KOLEJKA_widok_N.jpg` | 5.5 (wygenerowana) | KANDYDAT z zastrzeżeniem (v3, fala 2A r3, Operator, jedna próba, jawne przypisanie kolorów i telefonów: brak zieleni/oliwki/khaki, wszyscy w profilu lub tyłem w lewo, dokładnie dwa telefony (jasnobeżowa kurtka i siwy mężczyzna); zastrzeżenie: 14 osób zamiast 13 (ostatnia ucięta przez krawędź), więc telefony u osób 5 i 10 w numeracji; plik `E01_T07_UJ10-04_start_v3.png`; v1 FAIL, v2 odrzucona; przyjęcie: Evaluator i FC; trzecia z 3 rund wykorzystana) | — | KARTY_UJEC_wstawka_T7.md w. 219 |
| 18 | UJ10-05 START | T7-05 | wynik BT3 | 5.5 (wygenerowana) | KANDYDAT (v2, fala 2A r2, Operator, 6 osób, bez zieleni i żółci, uwaga: telefon osoby 6 w ręce bliższej kamery; v1 odrzucona; plik `E01_T07_UJ10-05_start_v2.png`; przyjęcie: Evaluator i FC) | BT3 | KARTY_UJEC_wstawka_T7.md w. 241 |
| 19 | UJ10-06 START | T7-06 | `media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4` (kadr ok. 40 s i 47 s do wyciągnięcia, 0 USD, ECHO-260; osobnego obrazu telefonu nie ma) | Flash | KANDYDAT (v2, fala 2A r2, Operator, Flash, brak cyfr i liter, uwaga: ikony sygnału, Wi-Fi i baterii oraz pasek home na ciemnym ekranie; v1 odrzucona; plik `E01_T07_UJ10-06_start_v2.png`; przyjęcie: Evaluator i FC) | — | KARTY_UJEC_wstawka_T7.md w. 260 |
| 20 | UJ10-07 START | T7-07 | wynik UJ10-06 START; `media/referencje/postacie/KAROLINA_19_glowny.jpg`; `media/referencje/postacie/KAROLINA_19_3_4_prawo.jpg` (skóra, rękawy) | Flash | KANDYDAT z zastrzeżeniem (v3, fala 2A r3, Operator, 5.5 zamiast Flash, widok z boku: telefon jako wąski profil ekranem od kamery, poświata na kciuku, bez zbędnego palca pod telefonem; zastrzeżenie: lewa dłoń pokazuje cztery opuszki i palec, nie tylko kciuk, poświata tylko na prawym kciuku; plik `E01_T07_UJ10-07_start_v3.png`; v1 FAIL, v2 odrzucona; przyjęcie: Evaluator i FC; trzecia z 3 rund wykorzystana) | UJ10-06 START | KARTY_UJEC_wstawka_T7.md w. 277 |

## Tabela C — scena 10 (przeszłość, kuchnia i gabinet), ujęcia UJ11-01…44

| Nr | Klatka | Blok | Wejścia | Tryb | Stan | Zależy od | Źródło |
|---|---|---|---|---|---|---|---|
| 21 | UJ11-01 START | S10-01 | `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_tyl.jpg` | 5.5 (wygenerowana) | KANDYDAT (v1, fala 2A r1, Operator; przyjęcie: Evaluator i FC) | — | KARTY_UJEC_P3.md w. 383 |
| 22 | UJ11-02 START | S10-02 | `media/blokP1/referencje/zatwierdzone_klatki_S5/E01_S05_gabinet_K1_od_drzwi.jpg` (przyjęta klatka z sc. 5); `media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg`; `media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg` | 5.5 (wygenerowana) | KANDYDAT z zastrzeżeniem (v3, fala 2A r3, Operator, 5.5 z pomocniczą klatką układu: Marek siedzi przy biurku zwrócony w 3/4, obie dłonie na blacie, wzrok na kartce; doktorantka tylko lewa dłoń na blacie, podłoga bez kartek; zastrzeżenia: druga kartka przy segregatorach, Marek przy końcu biurka a nie za nim, kolory wciąż ciepłe, powieki doktorantki mocno opuszczone; plik `E01_SC10_UJ11-02_start_v3.png`, pomocnicza `ref_pochodne/E01_SC10_UJ11-02_REF_kadr_v3.png` nie jest kandydatem; v1 ZWROT FC, v2 odrzucona; przyjęcie: Evaluator i FC; trzecia z 3 rund wykorzystana) | — | KARTY_UJEC_P3.md w. 395 |
| 23 | UJ11-03 START | S10-03 | `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_widok_W.jpg`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | 5.5 (wygenerowana) | KANDYDAT (v2, fala 2A r2, Operator, jedna osoba, korytarz za nią pusty; v1 odrzucona; plik `E01_SC10_UJ11-03_start_v2.png`; przyjęcie: Evaluator i FC) | — | KARTY_UJEC_P3.md w. 413 |
| 24 | UJ11-04 START | S10-04 | `media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_tyl.jpg` | 5.5 (wygenerowana) | KANDYDAT (v2, fala 2A r2, Operator, teczka w lewej ręce, cała postać, ok. 3 m; uwaga: głowa zwrócona w stronę szczeliny; v1 odrzucona; plik `E01_SC10_UJ11-04_start_v2.png`; przyjęcie: Evaluator i FC) | — | KARTY_UJEC_P3.md w. 422 |
| 25 | UJ11-05 START | S10-05 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | 5.5 (wygenerowana) | KANDYDAT (v2, fala 2A r2, Operator, Vera na tylnym krześle, lewe puste, jedna łyżka; uwaga: wzrok nie na kubku, kubek na sztućce z K1; v1 FAIL; plik `E01_SC10_UJ11-05_start_v2.png`; przyjęcie: Evaluator i FC) | K1 | KARTY_UJEC_P3.md w. 432 |
| 26 | UJ11-06 START | S10-06 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | 5.5 (wygenerowana) | ODRZUCONA (v3, fala 2A r3, Operator, ostatnia próba z przybliżonym wycinkiem K1: głowa Agi ok. 1/10, usta czytelne, pokrywka na blacie, ale zawiasy lodówki ponownie po prawej (drzwi otwarte w prawo), Aga patrzy w lodówkę a nie na Verę, na stole dwa kubki; plik `E01_SC10_UJ11-06_start_v3.png`; v1 FAIL, v2 odrzucona; 3 z 3 rund wyczerpane, nota do właściciela, ECHO-240) | K1 | KARTY_UJEC_P3.md w. 447 |
| 27 | UJ11-07 START | S10-07 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | 5.5 (wygenerowana) | KANDYDAT (v2, fala 2A r2, Operator, zbliżenie od piersi, jedna osoba, bez czajnika na blacie; v1 odrzucona; plik `E01_SC10_UJ11-07_start_v2.png`; przyjęcie: Evaluator i FC) | K1 | KARTY_UJEC_P3.md w. 460 |
| 28 | UJ11-08a START | S10-08 | wynik K2; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | CZEKA NA K2/K1 (K2 odrzucony w v1–v3, BLOCK; K1 v2 kandydat; opcje: Flash na UJ8-30 albo UJ11-08a z UJ8-30) | K2 | KARTY_UJEC_P3.md w. 470 |
| 29 | UJ11-08b START | S10-09 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | 5.5 (wygenerowana) | KANDYDAT (v1, fala 2A r1, Operator, rekwizyty: ścierka, chochla, pokrywka obecne; przyjęcie: Evaluator i FC) | K1 | KARTY_UJEC_P3.md w. 482; WYMAGANIE do promptu: jedna złożona ścierka na blacie przy kuchence (K1 v2 jej nie ma; bez poprawy bazy) |
| 30 | UJ11-08b KONIEC | S10-09 | wynik UJ11-08b START; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | UJ11-08b START | KARTY_UJEC_P3.md w. 482 |
| 31 | UJ11-09 START | S10-10 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | 5.5 (wygenerowana) | KANDYDAT (v2, fala 2A r2, Operator, zbliżenie, bez stóp, rozmyte tło; uwaga: pokrywka i ścierka leżą na stole zamiast na blacie przy kuchence; v1 FAIL; plik `E01_SC10_UJ11-09_start_v2.png`; przyjęcie: Evaluator i FC) | K1 | KARTY_UJEC_P3.md w. 497; WYMAGANIE do promptu: jedna chochla w garnku na kuchence (K1 v2 jej nie ma; bez poprawy bazy) |
| 32 | UJ11-10 START | S10-11 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | 5.5 (wygenerowana) | KANDYDAT (v2, fala 2A r2, Operator, jedna osoba, bez krzesełka i drugiej Very; v1 odrzucona; plik `E01_SC10_UJ11-10_start_v2.png`; przyjęcie: Evaluator i FC) | K1 | KARTY_UJEC_P3.md w. 506 |
| 33 | UJ11-11 START | S10-12 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K1 | KARTY_UJEC_P3.md w. 517 |
| 34 | UJ11-12 START | S10-13 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K1 | KARTY_UJEC_P3.md w. 530 |
| 35 | UJ11-13 START | S10-14 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K1 | KARTY_UJEC_P3.md w. 539 |
| 36 | UJ11-14 START | S10-15 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K1 | KARTY_UJEC_P3.md w. 546 |
| 37 | UJ11-15 START | S10-16 | wynik K1; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K1 | KARTY_UJEC_P3.md w. 553 |
| 38 | UJ11-16 START | S10-17 | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K3 | KARTY_UJEC_P3.md w. 562 |
| 39 | UJ11-17 START | S10-18 | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K3 | KARTY_UJEC_P3.md w. 572 |
| 40 | UJ11-18 START | S10-19 | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_tyl.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K3 | KARTY_UJEC_P3.md w. 580 |
| 41 | UJ11-19 START | S10-20 | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K3 | KARTY_UJEC_P3.md w. 592 |
| 42 | UJ11-20 START | S10-21 | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K3 | KARTY_UJEC_P3.md w. 600 |
| 43 | UJ11-21 START | S10-22 | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K3 | KARTY_UJEC_P3.md w. 607 |
| 44 | UJ11-22 START | S10-23 | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K3 | KARTY_UJEC_P3.md w. 618 |
| 45 | UJ11-23 START | S10-24 | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K3 | KARTY_UJEC_P3.md w. 623 |
| 46 | UJ11-24 START | S10-25 | wynik K3; `media/grafika_seedream/E01_sc7_sc8/ref_pochodne/M10_mirrored.png`; `media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg`; `media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg` | Flash | CZEKA NA K1 (K1 v2 kandydat, bez przyjęcia; v1 odrzucona) | K3 | KARTY_UJEC_P3.md w. 638 |
| 47 | UJ11-25 START | S10-26 | wynik K3 | Flash | KANDYDAT (v1, fala 0; przyjęcie: Evaluator i FC) | K3 | KARTY_UJEC_P3.md w. 645 |
| 48 | UJ11-26 START | S10-27 | wynik BV1; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV1 | KARTY_UJEC_P3.md w. 651 |
| 49 | UJ11-27 START | S10-28 | wynik BV1; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV1 | KARTY_UJEC_P3.md w. 659 |
| 50 | UJ11-28 START | S10-29 | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV3 | KARTY_UJEC_P3.md w. 666 |
| 51 | UJ11-29 START | S10-30 | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV3 | KARTY_UJEC_P3.md w. 674 |
| 52 | UJ11-30 START | S10-31 | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV2 | KARTY_UJEC_P3.md w. 684 |
| 53 | UJ11-31 START | S10-32 | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV3 | KARTY_UJEC_P3.md w. 695 |
| 54 | UJ11-32 START | S10-33 | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV2 | KARTY_UJEC_P3.md w. 704 |
| 55 | UJ11-33 START | S10-34 | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV3 | KARTY_UJEC_P3.md w. 713 |
| 56 | UJ11-34 START | S10-35 | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV2 | KARTY_UJEC_P3.md w. 721 |
| 57 | UJ11-35 START | S10-36 | wynik BV4; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV4 | KARTY_UJEC_P3.md w. 731 |
| 58 | UJ11-35 KONIEC | S10-36 | wynik UJ11-35 START; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | UJ11-35 START | KARTY_UJEC_P3.md w. 731 |
| 59 | UJ11-36 START | S10-37 | wynik BV4; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV4 | KARTY_UJEC_P3.md w. 743 |
| 60 | UJ11-37 START | S10-38 | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV2 | KARTY_UJEC_P3.md w. 753 |
| 61 | UJ11-38 START | S10-39 | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV3 | KARTY_UJEC_P3.md w. 760 |
| 62 | UJ11-39 START | S10-40 | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV2 | KARTY_UJEC_P3.md w. 769 |
| 63 | UJ11-40 START | S10-41 | wynik BV4; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV4 | KARTY_UJEC_P3.md w. 779 |
| 64 | UJ11-41 START | S10-42 | wynik BV3; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV3 | KARTY_UJEC_P3.md w. 784 |
| 65 | UJ11-42 START | S10-43 | wynik BV2; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV2 | KARTY_UJEC_P3.md w. 792 |
| 66 | UJ11-43 START | S10-44 | wynik BV4; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV4 | KARTY_UJEC_P3.md w. 801 |
| 67 | UJ11-44 START | S10-45 | wynik BV2; wynik BV4; `media/referencje/postacie/VERA_P3_49_glowny.jpg`; `media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg`; `media/referencje/postacie/AGA_P3_19_glowny.jpg`; `media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg` | Flash | WSTRZYMANA (BV1–BV4: akceptacja obrazów przez właściciela, ECHO-228) | BV2; BV4 | KARTY_UJEC_P3.md w. 806 |

## Podsumowanie liczb

| Zakres | START | KONIEC | Razem | GOTOWA | CZEKA (K1 / klatka) | KANDYDAT | ODRZUCONA | WSTRZYMANA |
|---|---|---|---|---|---|---|---|---|
| sc. 9 | 12 | 1 | 13 | 7 | 0 | 4 | 0 | 2 |
| wstawka T−7 | 7 | 0 | 7 | 0 | 0 | 7 | 0 | 0 |
| sc. 10 | 45 | 2 | 47 | 0 | 16 | 10 | 1 | 20 |
| **Razem** | 64 | 3 | 67 | 7 | 16 | 21 | 1 | 22 |

CZEKA: 16 klatek sc. 10 zależnych od K1 (UJ11-08a przez K2, UJ11-08b KONIEC, UJ11-11…24) do przyjęcia K1 v2. UJ10-07 START: v1 FAIL w EVAL, v2 (r2c) odrzucona, v3 (r3) KANDYDAT z zastrzeżeniem. Stan po fali 2A r3.

Podział 22 wstrzymanych klatek: 20 czeka na BV1–BV4 (UJ11-26…44 z UJ11-35 KONIEC), 2 na FA (UJ13-07, UJ13-09). Klatka KANDYDAT: UJ11-25 START.

Bazy: 13, z tego KANDYDAT 5 (BT1, BT2, BT3 v1; K1 v2, K3 v2), ODRZUCONA/BLOCK 3 (K2: v1, v2, v3; B1: v1 FAIL, v2, v3, v3b odrzucone, limit rund wyczerpany; B2: v1 FAIL, v2 i v3 niewykonane), WSTRZYMANE 5 (FA, BV1–BV4). Stany klatek bez zmian do przyjęcia baz.

**Fala 1, runda 1 (2026-12-10):** B1, B2, BT1, BT2, BT3 (Seedream 5.5), po jednej próbie, `fala1_bazy.py`, 0,231 USD; pliki `_v1` w `media/grafika_seedream/E01_sc9_sc10/` (E01_SC09_BAZA_widok_od_drzwi_v1, E01_SC09_BAZA_widok_z_naroznika_v1, E01_T07_BAZA_stacja2_v1, E01_T07_BAZA_stacja3_v1, E01_T07_BAZA_apteka_stojak_v1). Wszystkie KANDYDAT wg Operatora (`OCENA_FALA1_BAZY_r1.md`).

**Fala 1, runda 2 (2026-12-10):** B1 v2 (`fala1_bazy_r2.py`, Seedream 5.5, jedna próba), 0,051 USD, `E01_SC09_BAZA_widok_od_drzwi_v2.png`, odrzucony (`OCENA_FALA1_BAZY_r2.md`). B2 v2 nie generowany. Koszt rundy 0,051 USD; razem w projekcie 1,685 USD z 7.

**Fala 1, runda 3 (2026-12-10, ostatnia):** B1 v3 (edycja Flash na B1 v1, 0,018 USD) i B1 v3b (Seedream 5.5, 0,051 USD), `fala1_bazy_r3.py`; oba odrzucone (`OCENA_FALA1_BAZY_r3.md`), B2 v3 nie generowany. Koszt rundy 0,069 USD; razem w projekcie 1,754 USD z 7. Bez kandydata B1/B2: STOP, nota do właściciela (ECHO-240). Liczby stanów baz bez zmian (KANDYDAT 5, ODRZUCONA/BLOCK 3, WSTRZYMANE 5).

**Fala 2A, runda 1 (2026-12-10):** 20 klatek START niezależnych od B1, B2, K2, BV1–BV4 i FA (`fala2_klatki_a.py`, jedna próba na klatkę, 5.5 z referencjami; Flash tylko UJ10-06), 1,099 USD; pliki `_start_v1.png` w `media/grafika_seedream/E01_sc9_sc10/`. Wg Operatora 14 KANDYDAT (UJ13-02, -04, -11, -12; UJ10-01…04; UJ11-01, -02, -05, -06, -08b, -09), 6 ODRZUCONA (UJ10-05, UJ10-06, UJ11-03, UJ11-04, UJ11-07, UJ11-10). Oceny: `OCENA_FALA2_KLATKI_A_r1.md`. Klatki z kolejki grafika: brak w sc. 9–10 do pominięcia. Razem w projekcie 2,853 USD z 7.

**Fala 2A, runda 2 z 3 (2026-12-10):** poprawki 11 klatek jedną próbą każda (`fala2_klatki_a_r2.py`, 5.5, Flash dla UJ10-06 i UJ10-07) plus UJ10-07 START (UJ10-06 v2 kandydat); pliki `_start_v2.png` (UJ10-07 `_v1`), pliki v1 nietknięte. Wg Operatora 10 KANDYDAT (UJ13-02, UJ10-05, UJ10-06, UJ10-07, UJ11-03, -04, -05, -07, -09, -10), 2 ODRZUCONA (UJ10-04, UJ11-06). Oceny: `OCENA_FALA2_KLATKI_A_r2.md`. Koszt rundy 0,626 USD z limitu 0,90; razem w projekcie 3,479 USD z 7. Odrzucone w r2 mają wyczerpane 2 z 3 rund; trzecia tylko po EVAL i nocie do właściciela (ECHO-240).

**Fala 2A, runda 2 z 3, uzupełnienie r2b (2026-12-10):** zwroty FC UJ13-11 i UJ11-02, po jednej próbie (`fala2_klatki_a_r2b.py`, 5.5), pliki `_start_v2.png`, v1 nietknięte. Wg Operatora UJ13-11 KANDYDAT, UJ11-02 ODRZUCONA. Oceny: `OCENA_FALA2_KLATKI_A_r2b.md`. Koszt 0,126 USD z limitu 0,15; razem w projekcie 3,605 USD z 7.

**Fala 2A, runda 2 z 3, uzupełnienie r2c (2026-12-10):** UJ10-07 START v2, jedna próba (`fala2_klatki_a_r2c.py`, Flash, poprawka z `EVAL_FALA2A_UJ10-07_r1.md`), plik `E01_T07_UJ10-07_start_v2.png`, v1 nietknięty. Wg Operatora ODRZUCONA (`OCENA_FALA2_KLATKI_A_r2c.md`). Koszt 0,018 USD z limitu 0,08; razem w projekcie 3,623 USD z 7.

**Fala 2A, runda 3 z 3, ostatnia (2026-12-10):** UJ10-04, UJ11-06, UJ11-02 (z pomocniczą klatką układu) i UJ10-07, po jednej próbie (`fala2_klatki_a_r3.py`, 5.5), pliki `_start_v3.png`, v1/v2 nietknięte. Wg Operatora KANDYDAT z zastrzeżeniem: UJ10-04, UJ11-02, UJ10-07; ODRZUCONA: UJ11-06 (zawiasy lodówki znów po prawej, Aga patrzy w lodówkę, dwa kubki). Oceny: `OCENA_FALA2_KLATKI_A_r3.md`. Koszt rundy 0,319 USD z limitu 0,40 (w tym 0,067 pomocnicza klatka); razem w projekcie 3,942 USD z 7. Wyczerpane 3 z 3 rund: UJ11-06 do noty dla właściciela (ECHO-240).

Bilans przed aktualizacją (runda 2 PRZYG): klatki GOTOWA 1, WSTRZYMANA 66; bazy GOTOWE 3, WSTRZYMANE 10.

## Pytania o wygląd i liczba zależnych pozycji

**Wszystkie pytania z tabeli zamknięte: ECHO-274, wariant A dla Q47, Q49, Q50, Q54, Q55, Q56, Q58, Q59, Q60, Q61, Q62, Q63, Q64, Q65, Q68, Q69.** Tabela zostaje jako dokumentacja zasięgu; kolumna „Wariant domyślny” jest teraz wariantem obowiązującym. Odpowiedź nie obejmuje akceptacji obrazów BV1–BV4 ani FA.

| Pytanie | Sprawa | Wariant domyślny ARK | Klatki | Bazy |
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

Zgodność z arkuszem (kontrola): Q47 = 30 klatek (arkusz: „28 klatek (+2 końcowe)”), Q58 = 6, Q62 = 3, Q59 = 3 klatki + 2 bazy, Q60 = 2 klatki + 1 baza, Q61 = 2 + 1, Q63 = 3, Q65 = 2, Q68 = 1, Q54 = 2 klatki T−7, Q56 = 2 bazy. Rozbieżności (Q55, Q56 w sc. 9) opisane w sek. 6 briefu.

## Stan referencji (ECHO-259, ECHO-273) i fala 0

**Aktualizacja ECHO-273:** właściciel zaakceptował wszystkie referencje z plansz `ref_sc9_sc10_do_akceptacji_1.jpg` i `_2.jpg` (VERA_dzis64, VERA_P3_49, AGA_P3_19, AGA_dzis34_glowny, DABROWSKI_P3_55, DOKTORANTKA_P3_27, KAROLINA_19_3_4_prawo, M03 widok_N, M11, M12, M16, M17 glowny, widok_W, widok_S) oraz M03, M08, KAROLINA_19_glowny, AGA_dzis34 z uwag FC 8890bb5. W tabeli poniżej dawne „NIEPRZYJĘTA” czytaj jako „przyjęta (ECHO-273)”; opis reguły r2 niżej to historia.

Reguła r2: „przyjęta” tylko wtedy, gdy plik był wejściem materiału, który właściciel zaakceptował, a akceptacja jest zapisana. Samo istnienie pliku w `media/referencje/` (REF-001/REF-002, PASS specyfikacji 15bf3a9) nie jest odbiorem obrazów: ECHO-079 pkt 3 wprost zastrzega „bez automatycznego uznania obrazów za zatwierdzone”, a w `autobot/DECYZJE.md` nie ma wpisu zatwierdzającego pliki spoza sc. 7–8 (ECHO-263 dotyczy tylko kompletu sc. 7–8). Nie wymyślam akceptacji.

| Referencja | Stan | Źródło |
|---|---|---|
| `M03_UW_KORYTARZ_WYDZIALU_glowny`, `_widok_W` | przyjęta (źródło: sc. 5 zamknięta, ECHO-134, ECHO-144; użyte w `media/blokP1/`) | DECYZJE |
| `M03_…_widok_N` | przyjęta (ECHO-273) (w sc. 5 nieużyta) | brak |
| `M04_UW_GABINET_DABROWSKIEGO_glowny` i klatka `media/blokP1/referencje/zatwierdzone_klatki_S5/E01_S05_gabinet_K1_od_drzwi.jpg` | przyjęta (źródło: ECHO-132/-134 K1 v5, ECHO-144; README katalogu: „zatwierdzone przez właściciela 2026-12-07”) | DECYZJE, README |
| `M08_STUDIO_TV_INFORMACYJNE_widok_N`, `_widok_W` | przyjęta (źródło: ECHO-187 klatki T−10, ECHO-196 v7; użyte w `media/wstawkaT10/klatki/`) | DECYZJE |
| `KAROLINA_19_glowny` | przyjęta (źródło: sc. 2 w filmie, ECHO-110 pkt 1B, ECHO-121; wejście w `media/scena1/klatki/gen_obrazy_S1.py`) | DECYZJE |
| `KAROLINA_19_3_4_prawo` | przyjęta (ECHO-273) | brak |
| `AGA_dzis34_3_4_lewo`, `_3_4_prawo`, `_profil_prawo`, `_tyl` | przyjęta (źródło: sc. 4, ECHO-119; wejścia w `media/scena4/`) | DECYZJE |
| `AGA_dzis34_glowny` (wejście FA) | przyjęta (ECHO-273) (sc. 4 jej nie używa) | brak |
| `VERA_dzis64_*` (glowny, 3_4_lewo, profil_lewo, tyl, sylwetka) | przyjęta (ECHO-273) (użyte tylko do referencji `media/scena3/referencje/02–04`; odbioru samej referencji nie ma) | brak |
| `VERA_P3_49_*`, `AGA_P3_19_*`, `DABROWSKI_P3_55_*`, `DOKTORANTKA_P3_27_*` | przyjęta (ECHO-273) (nigdzie nie użyte w przyjętym materiale) | brak |
| `M11_SZPITAL_WEJSCIE_KOLEJKA_*`, `M12_APTEKA_KOLEJKA_*`, `M16_POKOJ_KAROLINY_*`, `M17_OSLO_MIESZKANIE_VERY_*` | przyjęta (ECHO-273) | brak |
| `M10_mirrored.png` oraz wzorce UJ8-22, -26, -30 | przyjęta (źródło: DECYZJE w. 969, 1085–1089; pochodna przyjętego M10, ECHO-263) | DECYZJE |
| `media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4` (kadr telefonu) | przyjęta (źródło: ECHO-121) | DECYZJE |

**Klatka sc. 5 (gabinet K1, wejście UJ11-02):** PRZYJĘTA. Ślad: ECHO-134 („K1 v5 przyjęty”), ECHO-144 (scena 5 zamknięta), README `zatwierdzone_klatki_S5` („zatwierdzone przez właściciela 2026-12-07”). UJ11-02 pozostaje wstrzymana z innego powodu: nieprzyjęte DABROWSKI_P3_55 i DOKTORANTKA_P3_27.

**Fala 0, wynik rundy 1 (2026-12-10):** wykonano K1, K2, K3 (Seedream 5.5) i UJ11-25 START (Flash), po jednym wariancie `_v1`, w `media/grafika_seedream/E01_sc9_sc10/`; razem 0,187 USD z limitu 0,60 USD. Oceny i uzasadnienia: `OCENA_FALA0_r1.md` w tym katalogu. K1 v1 odrzucona (krzesełko dziecięce), K2 v1 odrzucona (kamera nie jest KC, krzesełko), K3 v1 i UJ11-25 v1 kandydat. FA, UJ13-02 i UJ13-12 (zdjęte z fali 0 po EVAL r1 z powodu nieprzyjętych referencji) wchodzą wg planu poniżej.

**Fala 0, wynik rundy 2 (2026-12-10):** K1 v2, K2 v2, K3 v2 (Seedream 5.5), po jednej próbie, `fala0_r2.py`, 0,161 USD (razem fala 0: 0,348 USD z 0,60). K1 v2 KANDYDAT (brak krzesełka; rekwizyty stołu częściowo niezgodne), K2 v2 ODRZUCONY (kamera nadal szeroka KA, nie KC), K3 v2 KANDYDAT. UJ11-25 v1: geometria okna zgodna z K3 v2. Oceny: `OCENA_FALA0_r2.md`. Klatki zależne od K1 mają stan CZEKA NA K1 do przyjęcia K1 przez Evaluatora i FC.

**Fala 0, wynik rundy 3 (2026-12-10):** K2 v3 (Seedream 5.5, jedyna referencja UJ8-30, `fala0_r3.py`), 0,043 USD (razem fala 0: 0,391 USD z 0,60). ODRZUCONY: kadr szeroki. Oceny: `OCENA_FALA0_r3.md`.

**Kolejność fal po ECHO-272…274 (przeliczona):**
1. Fala 0 (zrobiona): K1, K2, K3, UJ11-25.
2. Fala 0b: K2 w BLOCK po 3 rundach (decyzja właściciela: Flash na UJ8-30 albo pominięcie K2), potem ponowna ocena K3 i UJ11-25 na przyjętym K1.
3. Fala 1: bazy B1 → B2, BT1, BT2, BT3 (5.5); klatki niezależne od baz: UJ10-01, UJ10-04, UJ10-06, UJ13-02, UJ13-04, UJ13-11, UJ13-12, UJ11-01, UJ11-02, UJ11-03, UJ11-04 (Flash).
4. Fala 2: klatki zależne od B1/B2 (sc. 9), od K1/K2/K3 (sc. 10, po przyjęciu bazy).
5. Fala 3: FA i BV1 → BV2 → BV3, BV4 (5.5) do akceptacji właściciela; dopiero po niej UJ13-07, UJ13-09 i 20 klatek gabinetu.

## Zależności zewnętrzne spoza pytań
- BV1–BV4 (akceptacja właściciela po obejrzeniu obrazów, ECHO-228): bramka dla 20 klatek UJ11-26…44 (z UJ11-35 KONIEC).
- FA (akceptacja wyglądu, ECHO-230): UJ13-07 i UJ13-09 powstają jako TYMCZASOWE; odrzucenie FA unieważnia je (ECHO-261).
- Odbiór referencji i pytania Q47–Q69: zamknięte (ECHO-273, ECHO-274).
- Zdolność Flash do 16:9 w pełnej rozdzielczości: pierwsza klatka Flash (UJ11-25 v1) wyszła w 2560×1440 bez pasów, ocena w `OCENA_FALA0_r1.md`; potwierdzenie przy Evaluatorze.
