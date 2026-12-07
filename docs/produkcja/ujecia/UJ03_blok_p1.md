# ZERO — E01 ADAM — SCENA P1 / BLOK PRZESZLOSCI P1 — podzial na ujecia (UJ03)

> **Aktualizacja 2026-12-07 (ECHO-148):** plan historyczny. Scena 5 (dawny P1) jest zamknięta (ECHO-144); obowiązuje film, `docs/produkcja/wideo/KARTY_UJEC_P1.md` (sekcja A) i scenopis w scenariuszu. Kwestia UJ3-16 zmieniona (ECHO-147): „Uczyłam się przed wyjazdem. Poza tym mój tata pochodzi z Polski.” — wpisy niżej ze starą kwestią („Słowniki, kursy…”) nie obowiązują. Drzwi: zawiasy po lewej, klamka-dźwignia po prawej (ECHO-138/142); krzesło gościa = drewniany fotelik z dwoma podłokietnikami (ECHO-139); Dąbrowski siedzi w UJ3-13/15/16/17 (ECHO-138).

Temat: ZERO-UJECIA-002-blok-p1 (ECHO-044). Rola: Operator, runda 1 z 3 (model Sonnet 5.5, ECHO-042). Data: 2026-11-28; zrodla i hashe sprawdzone ponownie 2026-12-03.
Status: plan podzialu na ujecia w sekundach (ms zostaja na pozniej, ECHO-044 pkt 4). Niczego nie wygenerowano, nie wywolano API ani MCP, nie zalozono kont ani kluczy. Brak rankingu i wyboru narzedzia (ECHO-027).

**Zastrzezenie nadrzedne.** Kanon tresci = scenariusz E01 (rzad 1). Polskie kwestie sa przepisane doslownie (G2). Angielskie brzmienie kwestii jest wylacznie PROPOZYCJA (ECHO-003). Wszystko, czego nie ma w scenariuszu (kadry bez postaci, przejscia, oddech, pozycje L/P, dzwieki zdarzen), jest oznaczone PROPOZYCJA albo ZALOZENIE i nie jest kanonem (G3). Czasy sa policzone z tresci, nie dociagniete do czasu deklarowanego; rozbieznosc jest jawna (sek. 4 i 7).

---

## 1. Naglowek

| Pole | Wartosc |
|---|---|
| ID | UJ03 (temat ZERO-UJECIA-002-blok-p1) |
| Data | 2026-11-28 |
| Sekwencja | SCENA P1 / BLOK PRZESZLOSCI P1, odcinek E01 ADAM (SCEN L177-L254; naglowek bloku L177-L178, scena od L181); pozycja po Scenie 2, przed Scena 3 wg kolejnosci scenariusza (sporna wzgledem dokumentow produkcyjnych: RZ-02) |
| Miejsce | INT. KORYTARZ WYDZIALU BIOLOGII UW / GABINET DABROWSKIEGO -- PRZESZLOSC (SCEN L182); Vera ma 24 lata (SCEN L183) |
| Postacie w sekwencji | Vera Strand (24 l., SCEN L183), Marek Dabrowski (30 l., SCEN L204), studentka (bez imienia, SCEN L193, L196); dalej ewentualni statysci korytarza (OPIS L44) |
| Czas wg scenariusza (etykieta CZAS) | `[CZAS: ok. 4 min]` (SCEN L181) = 240 s |
| Czas wg tabeli rozpiski | 4 min 00s = 240 s (ROZP L1523 i L253 "PRZYJĘTY CZAS P1: 240s"); suma ujec samej rozpiski: 87 s (ROZP L249 "CZAS P1: 87s") |
| Czas wg ANALIZA-001 | 4 min (AN1 d1, wiersz P1: start 5:00, koniec 9:00); PROPOZYCJA analizy: 3 min (AN1 d4), zalezna od przestawienia P1 za Scene 3 |
| Czas tego podzialu | 96 s = 1 min 36 s (suma i rozbicie: sek. 4.3; liczby wyliczone skryptem pomocniczym w scratchpadzie) |

### 1.1 Zrodla i skroty (tylko odczyt; SHA-256 policzone w dniu 2026-12-03)

Hierarchia (zlecenie): SCEN (rzad 1) > ECHO (decyzje wlasciciela) > dokumenty produkcyjne i raport ANALIZA-003 (rzad 4). Sprzecznosci zrodel sa zapisane z dwoma cytatami i nie sa rozstrzygane (G3).

| Skrot | Plik | SHA-256 |
|---|---|---|
| SCEN | `scenariusze/ZERO_mini_serial_E01_ADAM_rev.md` (SCENA P1: L177-L254; zgodny z `MANIFEST.sha256`) | `b0264c950cbafe7181234554136f6cb65a826c12c88a96730917f9c0825f4340` |
| MANIF | `scenariusze/MANIFEST.sha256` | `ae826cc3989822ace0030574c09e60d4a235d63d8ae5f23e3a143d2f3221b205` |
| AN1 | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/raport.md` | `69157791ed43dc12b50ff71fe979b39ab2ade93d88fe0461faa6ec44a12c4839` |
| AN1T | `docs/analiza/ZERO-ANALIZA-001-e01-logika-timing-napiecie/tabela_scen.md` | `f07ab61e727e715b755f9adcc05714ce72e1cb096699a039a7e73a988b775d65` |
| AN3 | `docs/analiza/ZERO-ANALIZA-003-produkcja-e01-spojnosc/raport.md` (rzad 4) | `f5a9a43c127a00d64f3a1889ce390a4808cbc87c864141cef6cf61a7b153dbe1` |
| ROZP | archiwum `ZERO_produkcja_flow/ZERO_E01_rozpiska_sekundowa.md` (sekcja P1: L174-L253; tabela: L1523) | `27a985315822cba2c5387ab9fffa17f5346374d626308476e516dc9dc610c4d0` |
| BEAT | archiwum `ZERO_produkcja_flow/ZERO_E01_BlokP1_beaty_7s_ENG.md` (BEAT 0-16; w AN3: BP1) | `32a97427a95e99ce8303b167ff0ce6c880c7cbad5939ad2dd72cc3e45ccd750a` |
| NOTA | archiwum `ZERO_E01_produkcja/01_nota_rezyserska.md` | `a8d02ff0952ed38ea0ca6cdc95e557179f46a9b2e13b6abfad2914b69ec4f774` |
| POST | `.../02_charakterystyki_postaci.md` | `96db68af07fc1c25ada7bf4032b4bf57f315e7d3369b4c3974a28ef377434f12` |
| OPIS | `.../03_opisy_wizualne_scen.md` (identyczny hash z kopia wgrana przez wlasciciela) | `36b4c783dec70dfa7889f3fc9db1d137bf9bb361fc4830fb0da1c92cc6431492` |
| DZW | `.../04_dzwiek_i_muzyka.md` (identyczny z wgranym) | `411551dfe53cc8be238ee20c1741e951d027aee1799baff820d2a8dd6ec6b0f3` |
| INS | `.../05_inserty_closeup.md` (identyczny z wgranym) | `e0f4b32d1639b72bf4eedab1bf95dda2fe7134b2d9eac903cb6dd93027e84949` |
| PRZ | `.../06_przejscia_scen.md` (identyczny z wgranym) | `bfcf4f77c2bce33a4224e4a2af977b9bed76975d24d4a2568381b377c14670b2` |
| POD | `.../07_podtekst_dialogowy.md` (identyczny z wgranym) | `29f0bd62cd358af71d881cab31674bb76afe5c9d26a7f5207b30ef9839156ba7` |
| NTECH | `.../08_noty_techniczne.md` | `8f173fc023b33fa15b0eddf1f878c1f7444888f784b93100827b9b8bce8293fa` |
| PROD2 | `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` (wzor formatu; sek. 1 wiersz "Jezyk mowy", sek. 4-5, Z8) | `9f1cc804ecbfcdba3ad58236a0d789012d899c184b00b4e723880fc8c932dda2` |
| R003 | `docs/research/ZERO-RESEARCH-003-api-i-mcp-sterowanie/kling.md` (sek. 4, wiersz "Dlugosc") | `7f0058f7e38511cad68e53d2f349c00cac4f726bc8773c7e27d0e170a69ca670` |
| ECHO | `autobot/DECYZJE.md` (ECHO-003, 020, 027, 036, 037, 040, 041, 044, 046, 047, 048; plik zywy, hash z chwili odczytu) | `ab5e996342eeec12b140e6bafc550de9ed73349be6a33e0ab8517d80db32cf1e` |

Katalog archiwum: `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/zero-extract/Zero/ZERO_DO_PRZENIESIENIA/` (poza repozytorium; tylko odczyt). Pliki OPIS, DZW, INS, PRZ, POD z archiwum i wgrane przez wlasciciela maja identyczne SHA-256 (porownane). ECHO-020 (wiedza widza o relacji Vera-Aga) nie dotyczy tresci tej sekwencji: Agi w niej nie ma.

### 1.2 Znaczniki pochodzenia i konwencje

| Znacznik | Znaczenie |
|---|---|
| [SCEN] | tresc z tekstu scenariusza (rzad 1) z numerem linii |
| [ROZP] / [BEAT] / [OPIS] / [INS] / [DZW] / [PRZ] / [POD] / [NTECH] / [NOTA] | szczegol z dokumentu produkcyjnego (rzad 4); nie jest kanonem |
| PROPOZYCJA | propozycja rezyserska lub brzmienie EN; nie jest kanonem; wymaga akceptacji wlasciciela |
| ZALOZENIE | wartosc przyjeta na potrzeby planu, do zmierzenia; zrodla milcza |
| BRAK DANYCH | zrodla milcza; rozstrzygnie plan lokacji i arkusze postaci (sek. 8) albo odpowiedz wlasciciela (sek. 7.3) |

- **Typy ujec:** `z postaciami` (w kadrze Vera i/lub Dabrowski i/lub studentka), `bez postaci` (statysci tla dozwoleni), `insert` (detal rekwizytu), `ekran-grafika` (ekran, mapa, plansza).
- **Czas:** sekundy calkowite liczone od poczatku sekwencji (0 = pierwsza klatka); kazdy "krok" w sek. 3.4 trwa najwyzej 3 s; ujecie ma najmniej 3 s (ZALOZENIE planu, niezalezne od narzedzia: ECHO-046 pkt 4; granice klipu: RZ-18). Przejscia wewnatrz sekwencji to twarde ciecie (0 s), chyba ze zapisano inaczej.
- **Tempo mowy:** 2,5 slowa/s dla wszystkich mowcow (dolna granica ROZP L5 "~2,5–3 słowa/sekundę"; uzasadnienie: SCEN L190 "lekki akcent", L193 "z silnym akcentem" i L211 "sztywno" przemawiaja za dolna, nie gorna granica; BEAT 3 "sztywna uprzejmość kogoś kto liczy słowa w obcym języku"; Dabrowski "patrzy na nią przez chwilę" L217 to pauzy liczone osobno jako wejscie). Czas ujecia dialogowego = wejscie (lub pauza) + mowa + reakcja, zaokraglone w gore do pelnej sekundy, najmniej 3 s (sek. 4.2). Do dlugosci ujecia brana jest dluzsza z wersji PL (kanon) i EN (PROPOZYCJA), bo klip z mowa EN musi sie w nim zmiescic.
- **Pozycje L/P:** SCEN ich nie podaje (BRAK DANYCH). PROPOZYCJA stala dla tej sekwencji: gdy w kadrze sa Vera i Dabrowski, Vera po LEWEJ, Dabrowski po PRAWEJ; w ujeciach pojedynczych Vera patrzy w prawo, Dabrowski w lewo (os 180 stopni). Studentka w ujeciach z Vera: studentka po PRAWEJ. Wyjatek: kierunek marszu w korytarzu (UJ3-04, UJ3-05) wynika ze wskazania studentki (RZ-05, LK-01).
- **Cytaty:** znak " / " w cytacie kanonu oznacza koniec linii w SCEN (tekst bez zmian). Fragmenty w cudzyslowie z oznaczeniem pliku sa cytatami doslownymi.
- **Jezyk w tekscie roboczym:** polski bez diakrytykow; kanon polski cytowany doslownie z diakrytykami; prompty i dialogi EN do wklejenia po angielsku.

---

## 2. Lista zdarzen i kwestii sekwencji (wyciagnieta od zera ze scenariusza)

Podstawa kontroli pelnosci. Kolumna "Ujecie" wskazuje, gdzie pozycja trafia w sek. 3. Frazy kanonu w cudzyslowie sa doslowne. Wskazowki przy nazwie mowcy (np. "(po polsku, sztywno)") sa didaskaliami kwestii i trafiaja do tego samego ujecia co kwestia.

| ID | Linie SCEN | Tresc (kanon doslownie) | Ujecie |
|---|---|---|---|
| Z00 | 177-178 | Naglowek bloku: `BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ` (miejsce i czas bloku; wszystko miedzy liniami `---`) | UJ3-01 |
| Z01 | 181-182 | Naglowek: `SCENA P1  [CZAS: ok. 4 min]` / `INT. KORYTARZ WYDZIAŁU BIOLOGII UW / GABINET DĄBROWSKIEGO -- PRZESZŁOŚĆ` (miejsce i pora: przeszlosc) | UJ3-01 |
| Z02 | 183 | `(VERA MA 24 LATA)` | UJ3-01 |
| Z03 | 185 | "Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa." | UJ3-01 (wskazowka barwy dla calej sekwencji) |
| Z04 | 186 | "Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."" [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”] | UJ3-01 |
| Z05 | 188 | "Korytarz wydziału." | UJ3-01 |
| Z06 | 188-189 | "Vera -- 24 lata, jasna, nieśmiała pewność siebie / kogoś, kto jest mądry i wie o tym, ale jest w nowym miejscu." | UJ3-01, UJ3-02 |
| Z07 | 190 | "Duży plecak, mapa kampusu w ręce" | UJ3-01 |
| Z08 | 190-191 | "lekki akcent, kiedy pyta / o drogę po polsku." (akcent Very w pytaniu o droge) | UJ3-02 |
| K01 | 193-194 | VERA (do przechodzącej studentki, po polsku z silnym akcentem): "Przepraszam... gabinet profesora Dąbrowskiego? Numer..." | UJ3-02 |
| K02 | 196-197 | STUDENTKA (wskazuje): "Drugie piętro, w lewo, ostatnie drzwi." | UJ3-03 |
| K03 | 199-200 | VERA: "Dziękuję. Dziękuję bardzo." | UJ3-04 |
| Z09 | 202 | "Idzie. Zatrzymuje się przed drzwiami. Puka." | UJ3-05 |
| Z10 | 204-206 | "Otwiera MAREK DĄBROWSKI -- 30 lat, nieogolony, w za dużej bluzie, / z kawą w ręce. Widzi ją. Przez sekundę wygląda, jakby zapomniał, / że ktoś miał przyjść." | UJ3-06 |
| K04 | 208-209 | DĄBROWSKI: "Vera Strand?" | UJ3-07 |
| K05 | 211-214 | VERA (po polsku, sztywno): "Tak. Przyjechałam na -- stypendium doktoranckie. / Departament wirusologii. Pan profesor... pan jest / opiekunem naukowym?" | UJ3-08 |
| K06 | 216-218 | DĄBROWSKI (patrzy na nią przez chwilę): "Doktorem. Jeszcze nie profesorem. Wejdź." | UJ3-09 |
| Z11 | 220 | "Wchodzi." | UJ3-10 |
| Z12 | 220-222 | "Gabinet: książki wszędzie, wydruki, tablice z równaniami. / Na biurku kawa, segregatory i coś, co wygląda jak trzy niedokończone / artykuły jednocześnie." | UJ3-10 (osobny insert biurka: tylko PROPOZYCJA PK4) |
| K07 | 224-226 | DĄBROWSKI (zagarniając ze stołu miejsce): "Twój projekt doktorski -- chromosom Y, mechanizmy / selekcji. Czytałem propozycję. Ciekawe podejście." | UJ3-11 |
| K08 | 228-229 | VERA: "Dziękuję." | UJ3-12 |
| K09 | 231-234 | DĄBROWSKI: "Mówię "ciekawe", bo jest niekonwencjonalne, nie dlatego, / że jest łatwe do obrony. W Polsce recenzenci są / konserwatywni. Będziesz musiała uzasadniać każdy krok." | UJ3-13 |
| K10 | 236-237 | VERA (spokojnie): "Rozumiem." | UJ3-14 |
| K11 | 239-241 | DĄBROWSKI (patrzy na nią): "Po polsku mówisz dobrze jak na pierwsze tygodnie." | UJ3-15 |
| K12 | 243-245 | VERA: "Uczyłam się przed wyjazdem. Poza tym mój tata pochodzi z Polski." (ECHO-147; dawniej: "Uczyłam się rok przed przyjazdem. Słowniki, kursy. / Wiedziałam, że tu jadę.") | UJ3-16 |
| Z13 | 247-248 | "Dąbrowski kiwa głową. Coś w jego twarzy -- nie ocena. / Bardziej: zainteresowanie." | UJ3-17 |
| K13 | 250-251 | DĄBROWSKI: "W takim razie -- zaczynamy." | UJ3-18 |
| Z14 | 253 | "Siada przy biurku." (Dabrowski) | UJ3-18 |
| Z15 | 253 | "Vera siada naprzeciwko. Wyjmuje notatnik." | UJ3-19 |
| Z16 | 254 | "Zaczynają." | UJ3-20 |

Uwagi do listy:
- SCEN w tej sekwencji nie ma dzwiekow, muzyki ani ujec; wszystko ponizej poza lista jest zrodlem rzedu 4 albo PROPOZYCJA. Kolejnosc zdarzen w liscie = kolejnosc linii w SCEN.
- Studentka wystepuje w SCEN tylko jako adresat K01 (L193 "przechodzącej studentki") i mowca K02 (L196); ani wyglad, ani wiek nie sa podane (BRAK DANYCH, LK-03).
- Poza sekwencja, ale jej dotyczy: SCEN L53-L54 (NOTA JEZYKOWA) "W scenach przeszłości jej polski / jest mniej płynny (jest młodsza, uczy się)." — wskazowka do wykonania kwestii Very, nie zdarzenie (RZ-03).
- Kto "Wchodzi" (L220) nie jest nazwane w didaskalium; z kontekstu (K06 "Wejdź") wchodzi Vera. Kto "Idzie" (L202) — Vera, z kontekstu.
- Liczby slow kwestii i czasy: sek. 4.1.

## 3. TABELA UJEC

Ujecia sa ponumerowane w kolejnosci scenariusza (UJ3-01...). Tabela jest podzielona na trzy czesci (3A, 3B, 3C) o wspolnym id; razem tworza komplet pol ujecia. Czesc 3.4 rozbija kazde ujecie na kroki po najwyzej 3 s. Czasy: sekundy od poczatku sekwencji. Wiersze ROZP U1-U6 = ujecia rozpiski; BEAT 0-16 = beaty 7 s. W tej sekwencji SCEN, ROZP, BEAT, OPIS i INS nie wskazuja zadnego kadru bez postaci ani insertu (sek. 6.1), wiec wszystkie ujecia bazowe maja typ `z postaciami`; kadry bez postaci sa tylko PROPOZYCJAMI w sek. 6.2.

### 3A. Typ, czas, plan i kamera, obsada i pozycje

| id | typ | czas od-do (s) | dl. (s) | plan i kamera | obsada i pozycje (L/P: PROPOZYCJA) |
|---|---|---|---|---|---|
| UJ3-01 | z postaciami | 0-4 | 4 | Plan szeroki (pelny) korytarza wydzialu, lekki ruch sledzacy za Vera ([ROZP] U1; [BEAT] 0 "Wide shot"; [OPIS] kadr otwierajacy); w rogu kadru napis (sek. 5.3); barwa wg SCEN L185 (kanon doslownie): "Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa." -- wskazowka obowiazuje dla calej sekwencji UJ3-01...UJ3-20, wartosci liczbowe (temperatura barwowa): BRAK DANYCH | Vera wchodzi w kadr (strona wejscia: BRAK DANYCH), duzy plecak, mapa kampusu w reku, rozglada sie ([BEAT] 0); studenci jako statysci w ruchu ([OPIS] "pełen ludzi, ruch") |
| UJ3-02 | z postaciami | 4-9 | 5 | Plan sredni Very zatrzymujacej studentke ([BEAT] 1 "Medium shot"; [ROZP] U1 4-9) | Vera L, studentka P-kadru, przechodzaca; mapa w reku Very |
| UJ3-03 | z postaciami | 9-13 | 4 | Plan sredni studentki wskazujacej droge ([BEAT] 2 "Medium shot studentki") | Studentka P-kadru, wskazuje (kierunek: RZ-05); Vera L-kadru (profil lub plecy), kiwa glowa, skupiona ([BEAT] 2) |
| UJ3-04 | z postaciami | 13-17 | 4 | Zblizenie (close-up) Very ([BEAT] 3) | Vera (patrzy w prawo, za studentka: PROPOZYCJA osi); studentka odchodzi, w tle lub poza kadrem ([BEAT] 3) |
| UJ3-05 | z postaciami | 17-22 | 5 | Plan sredni Very idacej korytarzem i zatrzymujacej sie przed drzwiami ([BEAT] 4 "Medium shot"; [ROZP] U1 12-15 "Idzie" i U2 0-3) | Vera sama; mapa zlozona do plecaka ([BEAT] 4); drzwi gabinetu na koncu korytarza (uklad: BRAK DANYCH) |
| UJ3-06 | z postaciami | 22-26 | 4 | Plan zblizony na drzwi z perspektywy Very, zakonczony zblizeniem twarzy Dabrowskiego w sekundzie zaskoczenia ([BEAT] 5 "Medium shot drzwi z perspektywy Very"; [ROZP] U2 3-7 "Plan zblizony"; [OPIS] "Zbliżenie na tę sekundę"; rozbieznosc planu: RZ-12) | Dabrowski w progu (P-kadru), kawa w reku; Vera L (plecy lub poza kadrem, perspektywa Very) |
| UJ3-07 | z postaciami | 26-29 | 3 | Plan sredni drzwi z perspektywy Very ([BEAT] 5; ten sam kadr co UJ3-06 po sekundzie zaskoczenia) | Dabrowski P w progu, mowi; Vera po L (plecy lub ramie w kadrze) albo poza kadrem, stoi spokojnie w progu ([BEAT] 5: "z perspektywy Very" i jednoczesnie "Vera stoi spokojnie w progu": kadr Very w obrazie BRAK DANYCH) |
| UJ3-08 | z postaciami | 29-36 | 7 | Zblizona dwojka w progu (two-shot) ([BEAT] 6 "Close two-shot"; [ROZP] U3 "Plan zbliżony dwójka przy drzwiach") | Vera L, wyprostowana, sztywna; Dabrowski P, slucha, kawa w reku ([BEAT] 6) |
| UJ3-09 | z postaciami | 36-40 | 4 | Zblizenie (close-up) Dabrowskiego ([BEAT] 7; [ROZP] U3 6-12) | Dabrowski P-kadru (patrzy w lewo); Vera L-kadru, nieostro lub poza kadrem |
| UJ3-10 | z postaciami | 40-44 | 4 | Plan szeroki wnetrza gabinetu, kamera cofa sie w glab ([ROZP] U4 "Plan szeroki, kamera cofając się"; [BEAT] 8 "Medium shot wnętrza z perspektywy Very"; rozbieznosc planu: RZ-12) | Vera wchodzi (L), skanuje wnetrze ([BEAT] 8); Dabrowski w kadrze lub tuz za nia (BRAK DANYCH) |
| UJ3-11 | z postaciami | 44-51 | 7 | Plan sredni Dabrowskiego, przez ramie Very ([BEAT] 9 "Przez ramię, nieformalnie"; [ROZP] U4 4-8) | Dabrowski P, zagarnia rzeczy ze stolu; Vera L-kadru (ramie, plecy), stoi i slucha ([BEAT] 9) |
| UJ3-12 | z postaciami | 51-54 | 3 | Zblizenie (close-up) Very ([BEAT] 10; [ROZP] U5 "naprzemiennie na Verę i Dąbrowskiego") | Vera (patrzy w prawo); Dabrowski nieostro w tle, stoi (w BEAT 10 siada: RZ-08) |
| UJ3-13 | z postaciami | 54-64 | 10 | Plan sredni Dabrowskiego przy biurku ([BEAT] 11 "Medium shot Dąbrowskiego przy biurku") | Dabrowski P, przy biurku, stoi (SCEN L253: siada dopiero po K13); Vera L-kadru (ramie), stoi i slucha ([BEAT] 11) |
| UJ3-14 | z postaciami | 64-67 | 3 | Zblizenie (close-up) Very ([BEAT] 12) | Vera (patrzy w prawo); Dabrowski w tle |
| UJ3-15 | z postaciami | 67-73 | 6 | Plan sredni Dabrowskiego patrzacego uwaznie ([BEAT] 13; [ROZP] U5 12-18) | Dabrowski P; Vera L-kadru (ramie), stoi, neutralna twarz ([BEAT] 13) |
| UJ3-16 | z postaciami | 73-80 | 7 | Zblizenie (close-up) Very ([BEAT] 14; [ROZP] U5 18-26) | Vera; Dabrowski slucha, w tle ([BEAT] 14) |
| UJ3-17 | z postaciami | 80-84 | 4 | Plan sredni lub zblizenie Dabrowskiego bez mowy ([BEAT] 15 "Medium shot"; [ROZP] U5 26-30) | Dabrowski P, kiwa glowa; Vera poza kadrem lub nieostro L |
| UJ3-18 | z postaciami | 84-88 | 4 | Plan sredni Dabrowskiego ([BEAT] 15; [ROZP] U6 0-4 "naprzemienne ujęcia") | Dabrowski P, mowi i siada przy biurku; Vera stoi L-kadru (ramie) |
| UJ3-19 | z postaciami | 88-92 | 4 | Plan zblizony, para przy biurku ([ROZP] U6 4-8; [BEAT] 16) | Vera L siada naprzeciwko Dabrowskiego (P) i wyjmuje notatnik |
| UJ3-20 | z postaciami | 92-96 | 4 | Plan szeroki gabinetu, dwojka przy biurku ([ROZP] U6 8-12 "Plan szeroki dwójki przy biurku"; [BEAT] 16 "Wide shot gabinetu") | Vera L, Dabrowski P, oboje przy biurku; sekwencja konczy sie na tym kadrze |

### 3B. Akcja, kwestie, dzwiek

Kwestie: mowca; PL = kanon doslownie; EN = PROPOZYCJA (z [BEAT], rzad 4, G2). Dzwiek wspolny: ambient korytarza akademickiego "kroki, odległe rozmowy, skrzypienie drzwi" w UJ3-01...UJ3-09, a w gabinecie (UJ3-10...UJ3-20) "cisza, szum wentylacji" ([BEAT] L16); w UJ3-06...UJ3-09 ambient korytarza przycichly (ZALOZENIE, SCEN milczy). Muzyka: SCEN dla P1 milczy; w klipie brak ([BEAT] L16 "Brak muzyki"; PROD2 Z8 "brak muzyki w klipach"), natomiast [DZW] L21 przewiduje delikatny temat przeszlosci (piano lub smyczki): rozbieznosc RZ-06, wybor: Q-07. SFX zdarzen = ZALOZENIE, jesli nie wskazano zrodla.

| id | akcja | kwestie | dzwiek |
|---|---|---|---|
| UJ3-01 | [SCEN] naglowek bloku: "BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ" (L177-L178); naglowek sceny: "INT. KORYTARZ WYDZIAŁU BIOLOGII UW / GABINET DĄBROWSKIEGO -- PRZESZŁOŚĆ" i "(VERA MA 24 LATA)" (L182-L183; etykieta "[CZAS: ok. 4 min]" z L181 jest oznaczeniem metrazu, nie zdarzeniem w obrazie); barwa: "Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa." (L185, dla calej sekwencji); napis: "Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."" (L186); "Korytarz wydziału. Vera -- 24 lata, jasna, nieśmiała pewność siebie / kogoś, kto jest mądry i wie o tym, ale jest w nowym miejscu." (L188-L189); "Duży plecak, mapa kampusu w ręce" (L190). [BEAT] 0 Vera wchodzi i rozglada sie; [ROZP] U1 0-4 "Niepewna w nowym miejscu, ale z cichą pewnością siebie" | brak (nikt nie mowi) | ambient korytarza (zywy, "pełen ludzi, ruch" wg [OPIS] L44); SFX: kroki Very (ZALOZENIE); muzyka: brak w klipie (RZ-06); cisza: brak |
| UJ3-02 | [SCEN] Vera pyta o droge po polsku, z akcentem, przechodzaca studentke; [BEAT] 1 Vera zatrzymuje studentke, z mapa w reku, lekko zdenerwowana; studentka slucha | VERA (do przechodzącej studentki, po polsku z silnym akcentem) PL: "Przepraszam... gabinet profesora Dąbrowskiego? Numer..." / EN: "Excuse me... Professor Dąbrowski's office? The number..." | ambient korytarza; glos Very; SFX: kroki, zatrzymanie (ZALOZENIE); muzyka: brak; cisza: brak |
| UJ3-03 | [SCEN] studentka wskazuje; [BEAT] 2 wskazuje "w górę korytarza", Vera kiwa glowa | STUDENTKA (wskazuje) PL: "Drugie piętro, w lewo, ostatnie drzwi." / EN: "Second floor, turn left, last door." | ambient korytarza; glos studentki; SFX: brak; muzyka: brak; cisza: brak |
| UJ3-04 | [SCEN] Vera dziekuje; [BEAT] 3 wyrazna ulga, sztywna uprzejmosc; studentka odchodzi | VERA PL: "Dziękuję. Dziękuję bardzo." / EN: "Thank you. Thank you very much." | ambient korytarza; glos Very; SFX: kroki oddalajacej sie studentki (ZALOZENIE); muzyka: brak; cisza: brak |
| UJ3-05 | [SCEN] Vera idzie, zatrzymuje sie przed drzwiami, puka; [BEAT] 4 mapa zlozona do plecaka, chwila, oddech | brak | ambient korytarza cichnie w miare marszu (ZALOZENIE); SFX: kroki, pukanie (ok. 21-22 s); muzyka: brak; cisza: ok. 1 s przed pukaniem ([BEAT] 4 "Chwila", ZALOZENIE) |
| UJ3-06 | [SCEN] drzwi otwiera Dabrowski (30 lat, nieogolony, za duza bluza, kawa w reku); widzi ja; przez sekunde wyglada, jakby zapomnial, ze ktos mial przyjsc; [OPIS] sekunda zaskoczenia, potem profesjonalna maska | brak (nikt nie mowi) | ambient korytarza za Vera, cisza gabinetu przed Dabrowskim; SFX: skrzypienie drzwi ([BEAT] L16); muzyka: brak; cisza: ok. 1 s bez mowy (SCEN L205 "Przez sekundę") |
| UJ3-07 | [SCEN] Dabrowski sprawdza nazwisko; [BEAT] 5 Vera stoi spokojnie w progu | DĄBROWSKI PL: "Vera Strand?" / EN: "Vera Strand?" | ambient przycichly; glos Dabrowskiego; SFX: brak; muzyka: brak; cisza: brak |
| UJ3-08 | [SCEN] Vera, po polsku, sztywno, przedstawia cel przyjazdu i pyta o opiekuna; [BEAT] 6 Vera wyprostowana, nieco sztywna, Dabrowski slucha z kawa w reku | VERA (po polsku, sztywno) PL: "Tak. Przyjechałam na -- stypendium doktoranckie. / Departament wirusologii. Pan profesor... pan jest / opiekunem naukowym?" / EN: "Yes. I'm here for the doctoral scholarship. Virology department. You are... the supervisor?" | ambient przycichly; glos Very; SFX: brak; muzyka: brak; cisza: brak |
| UJ3-09 | [SCEN] Dabrowski patrzy na nia przez chwile, poprawia tytul i zaprasza; [BEAT] 7 neutralnie, otwiera drzwi szerzej, cofa sie | DĄBROWSKI (patrzy na nią przez chwilę) PL: "Doktorem. Jeszcze nie profesorem. Wejdź." / EN: "Doctor. Not professor yet. Come in." | ambient przycichly; glos Dabrowskiego; SFX: drzwi otwierane szerzej (ZALOZENIE); muzyka: brak; cisza: ok. 1 s bez mowy przed kwestia (SCEN L217 "przez chwilę") |
| UJ3-10 | [SCEN] Vera wchodzi; gabinet: ksiazki wszedzie, wydruki, tablice z rownaniami; na biurku kawa, segregatory i trzy niedokonczone artykuly; [BEAT] 8 Vera skanuje przestrzen spokojnie, rozpoznaje "swój typ miejsca" | brak | cisza gabinetu i szum wentylacji ([BEAT] L16); SFX: kroki, prog (ZALOZENIE); muzyka: brak; cisza: bez mowy |
| UJ3-11 | [SCEN] Dabrowski zagarnia ze stolu miejsce i mowi o projekcie doktorskim; [BEAT] 9 nieformalnie; Vera stoi i slucha | DĄBROWSKI (zagarniając ze stołu miejsce) PL: "Twój projekt doktorski -- chromosom Y, mechanizmy / selekcji. Czytałem propozycję. Ciekawe podejście." / EN: "Your doctoral project — chromosome Y, selection mechanisms. I read the proposal. Interesting approach." | szum wentylacji; glos Dabrowskiego; SFX: szelest papierow przy zagarnianiu (ZALOZENIE); muzyka: brak; cisza: brak |
| UJ3-12 | [SCEN] Vera dziekuje; [BEAT] 10 krotko, powaznie | VERA PL: "Dziękuję." / EN: "Thank you." | szum wentylacji; glos Very; SFX: brak; muzyka: brak; cisza: brak |
| UJ3-13 | [SCEN] Dabrowski tlumaczy, ze "ciekawe" znaczy niekonwencjonalne, nie latwe do obrony, i ostrzega przed recenzentami; [BEAT] 11 bezposrednio, bez owijania; Vera slucha stojac | DĄBROWSKI PL: "Mówię "ciekawe", bo jest niekonwencjonalne, nie dlatego, / że jest łatwe do obrony. W Polsce recenzenci są / konserwatywni. Będziesz musiała uzasadniać każdy krok." / EN: "I say 'interesting' because it's unconventional — not because it's easy to defend. Polish reviewers are conservative. You'll have to justify every step." | szum wentylacji; glos Dabrowskiego; SFX: brak; muzyka: brak; cisza: brak |
| UJ3-14 | [SCEN] Vera odpowiada spokojnie; [BEAT] 12 bez defensywnosci, krotko, pewnie | VERA (spokojnie) PL: "Rozumiem." / EN: "I understand." | szum wentylacji; glos Very; SFX: brak; muzyka: brak; cisza: brak |
| UJ3-15 | [SCEN] Dabrowski patrzy na nia i ocenia polski Very; [BEAT] 13 patrzy uwaznie; Vera stoi, neutralna twarz | DĄBROWSKI (patrzy na nią) PL: "Po polsku mówisz dobrze jak na pierwsze tygodnie." / EN: "Your Polish is good for your first few weeks here." | szum wentylacji; glos Dabrowskiego; SFX: brak; muzyka: brak; cisza: ok. 1 s bez mowy przed kwestia (SCEN L240 "patrzy na nią") |
| UJ3-16 | [SCEN] Vera mowi o przygotowaniu do przyjazdu; [BEAT] 14 prosto, bez falszywej skromnosci; Dabrowski slucha | VERA PL: "Uczyłam się przed wyjazdem. Poza tym mój tata pochodzi z Polski." (ECHO-147) / EN: "I studied before I left. Besides, my dad is from Poland." | szum wentylacji; glos Very; SFX: brak; muzyka: brak; cisza: brak |
| UJ3-17 | [SCEN] Dabrowski kiwa glowa; w jego twarzy nie ocena, zainteresowanie; [ROZP] U5 26-30 to samo | brak (nikt nie mowi) | szum wentylacji; SFX: brak; muzyka: brak; cisza: 4 s bez mowy (pauza aktorska, SCEN L247) |
| UJ3-18 | [SCEN] Dabrowski zamyka rozmowe wstepna i siada przy biurku; [BEAT] 15 kiwa glowa, siada | DĄBROWSKI PL: "W takim razie -- zaczynamy." / EN: "In that case — let's begin." | szum wentylacji; glos Dabrowskiego; SFX: krzeslo przy siadaniu (ZALOZENIE); muzyka: brak; cisza: brak |
| UJ3-19 | [SCEN] Vera siada naprzeciwko i wyjmuje notatnik | brak | szum wentylacji; SFX: krzeslo, szelest notatnika (ZALOZENIE); muzyka: brak; cisza: bez mowy |
| UJ3-20 | [SCEN] "Zaczynają."; [BEAT] 16 Dabrowski rozklada papiery, oboje pracuja, "cisza robocza"; [ROZP] U6 "Praca. Skupienie." | brak | szum wentylacji, cichy szelest papierow ([BEAT] 16, ZALOZENIE); muzyka: brak w klipie (RZ-06; Q-07); cisza: "cisza robocza" bez mowy ([BEAT] 16) |

### 3C. Przejscie wyjsciowe, zrodlo, uwagi ciaglosci

Przejscia wewnatrz sekwencji: SCEN i dokumenty rzedu 4 ich nie opisuja (BRAK DANYCH); zakladamy twarde ciecie (CUT), ZALOZENIE. Przejscie ostatniego ujecia: sek. 5.2. Liczby slow i czasy kwestii: tylko w sek. 4.1.

| id | przejscie wyjsciowe | zrodlo (SCEN; rozpiska; beat) | uwagi ciaglosci |
|---|---|---|---|
| UJ3-01 | CUT do UJ3-02 (ZALOZENIE); wejscie do sekwencji: sek. 5.1 | SCEN L177-L191; ROZP U1 0-4; BEAT 0; OPIS (kadr otwierajacy) | barwa (SCEN L185): cieplejsza niz Oslo Very, chlodniejsza niz dzisiejsza Warszawa; stala dla UJ3-01...UJ3-20, ewentualne rozroznienie korytarz/gabinet z BEAT L14 to rzad 4 i nie zmienia wskazowki SCEN; wejscie do P1: sek. 5.1; napis w rogu: sek. 5.3; mapa kampusu w reku do UJ3-04; plecak: BRAK DANYCH, gdzie jest po UJ3-05; wlosy i stroj Very: RZ-13 (NTECH L85 "skromny, europejski student"); tlum w tle wg OPIS L44, bez twarzy w zblizeniu |
| UJ3-02 | CUT do UJ3-03 (ZALOZENIE) | SCEN L190-L194; ROZP U1 4-9; BEAT 1 | akcent "lekki" (L190) vs "silny" (L193): RZ-03; studentka: wyglad BRAK DANYCH (LK-03), ta sama osoba w UJ3-02...04; K01 urywa sie na "Numer..." (kropki w SCEN L194) |
| UJ3-03 | CUT do UJ3-04 (ZALOZENIE) | SCEN L196-L197; ROZP U1 9-12; BEAT 2 | "w lewo" (SCEN) vs "w górę korytarza" (BEAT): RZ-05; pietro i droga: LK-01 |
| UJ3-04 | CUT do UJ3-05 (ZALOZENIE) | SCEN L199-L200; ROZP U1 12-15; BEAT 3 | studentka odchodzi (BEAT 3) i nie wraca w kadrze; kierunek marszu Very po tym ujeciu ma byc zgodny ze wskazaniem z UJ3-03 |
| UJ3-05 | CUT do UJ3-06 (ZALOZENIE) | SCEN L202; ROZP U1 12-15 ("Idzie"), U2 0-3; BEAT 4 | czas 5 s = ZALOZENIE (ROZP: 3 s przy drzwiach plus marsz z U1; BEAT ok. 7 s); "drugie pietro" bez ujecia schodow w zadnym zrodle: LK-01; numer na drzwiach w BEAT 4 vs "Numer..." w SCEN L194: numer w obrazie to tekst w kadrze (AN3 R-45), do decyzji Q-05; mapa zlozona do plecaka tylko w BEAT 4 |
| UJ3-06 | CUT do UJ3-07 (ZALOZENIE) | SCEN L204-L206; ROZP U2 3-7; BEAT 5; OPIS ("Kluczowy kadr") | wyglad Dabrowskiego: nieogolony, za duza bluza, kawa w reku, 30 lat (SCEN L204-L205; wiek i imiona: RZ-15; BEAT L11 "bluza akademicka"); kawa: RZ-10; skrzypienie drzwi z BEAT L16; sekunda zaskoczenia, potem "profesjonalna maska" (OPIS), nie kanon |
| UJ3-07 | CUT do UJ3-08 (ZALOZENIE) | SCEN L208-L209; ROZP U2 7-10; BEAT 5 | ujecie 3 s = minimum planu (sek. 1.2); Vera w progu nie mowi |
| UJ3-08 | CUT do UJ3-09 (ZALOZENIE) | SCEN L211-L214; ROZP U3 0-6; BEAT 6 | "sztywno" (L211); EN z BEAT pomija "Przyjechałam na" i "Pan profesor...": RZ-16 |
| UJ3-09 | CUT do UJ3-10 (ZALOZENIE) | SCEN L216-L218; ROZP U3 6-12; BEAT 7 | pauza ok. 1 s (ZALOZENIE: "przez chwilę" bez czasu); od "Wejdź" Dabrowski zwraca sie do Very na "ty" (L218, L225, L241) i tak zostaje; kawa: RZ-10 |
| UJ3-10 | CUT do UJ3-11 (ZALOZENIE) | SCEN L220-L222; ROZP U4 0-4; BEAT 8 | "Wchodzi" = Vera (kontekst L218); biurko i kawa: RZ-09, RZ-10; tablice z rownaniami: tresc rownan nieczytelna lub abstrakcyjna (tekst w kadrze: AN3 R-45); swiatlo gabinetu cieplejsze niz korytarza ([BEAT] L14) |
| UJ3-11 | CUT do UJ3-12 (ZALOZENIE) | SCEN L224-L226; ROZP U4 4-8; BEAT 9 | "ze stołu" (L224) vs "biurko": RZ-09; siadanie: RZ-08; litera "Y" liczona jako slowo |
| UJ3-12 | CUT do UJ3-13 (ZALOZENIE) | SCEN L228-L229; ROZP U5 0-2; BEAT 10 | ujecie 3 s = minimum planu (sek. 1.2); Dabrowski w tle: w BEAT 10 siada, w SCEN L253 siada pozniej (RZ-08) |
| UJ3-13 | CUT do UJ3-14 (ZALOZENIE) | SCEN L231-L234; ROZP U5 2-10; BEAT 11 | najdluzsza kwestia; interpunkcja ROZP: RZ-14; PROPOZYCJA montazowa: przebitka na sluchajaca Vere z materialu UJ3-12 lub UJ3-14 (bez nowego klipu) |
| UJ3-14 | CUT do UJ3-15 (ZALOZENIE) | SCEN L236-L237; ROZP U5 10-12; BEAT 12 | ujecie 3 s = minimum planu (sek. 1.2); "spokojnie" (L236) |
| UJ3-15 | CUT do UJ3-16 (ZALOZENIE) | SCEN L239-L241; ROZP U5 12-18; BEAT 13 | pauza ok. 1 s (ZALOZENIE); kwestia o jezyku polskim, a klip EN: RZ-04; POD L39-L46 to wskazowki aktorskie rzedu 4 |
| UJ3-16 | CUT do UJ3-17 (ZALOZENIE) | SCEN L243-L245; ROZP U5 18-26; BEAT 14 | okno EN (6,0 s) plus wejscie i reakcja wypelnia ujecie co do sekundy (7,0 s) |
| UJ3-17 | CUT do UJ3-18 (ZALOZENIE) | SCEN L247-L248; ROZP U5 26-30; BEAT 15 (pierwsza czesc) | ujecie bez mowy; czas 4 s ze zrodla ROZP (U5 26-30) |
| UJ3-18 | CUT do UJ3-19 (ZALOZENIE) | SCEN L250-L253; ROZP U6 0-4; BEAT 15 | Dabrowski siada przed Vera (SCEN L253), zgodnie z BEAT 15, wbrew BEAT 10 i ROZP U4: RZ-08 |
| UJ3-19 | CUT do UJ3-20 (ZALOZENIE) | SCEN L253; ROZP U6 4-8; BEAT 16 | notatnik: wyglad BRAK DANYCH; plecak: BRAK DANYCH; Vera po LEWEJ, Dabrowski po PRAWEJ (PROPOZYCJA) |
| UJ3-20 | wg kolejnosci SCEN (P1 -> Scena 3): BRAK W `06_przejscia_scen` dla tej pary; wg kolejnosci PRZ (P1 -> Scena 4): `CUT TO` (PRZ L39-L42); PROPOZYCJE PTO-A..C w sek. 5.2, wybor: Q-02 i Q-04 (RZ-02) | SCEN L254; ROZP U6 8-12; BEAT 16 | czas 4 s = ROZP U6 8-12 (BEAT 16 ok. 7 s); "Blok przeszłości otwiera się" (ROZP L243) — znaczenie niejasne, nie interpretuje; ostatni kadr: oboje przy biurku w ciszy roboczej |

### 3.4 Kroki czasowe (kazdy krok najwyzej 3 s)

Starty mowy z sek. 4.1.

| id | krok (s) | co sie dzieje w kroku | zrodlo |
|---|---|---|---|
| UJ3-01 | 0-3 | korytarz wydzialu w ruchu, barwa cieplejsza niz Oslo Very i chlodniejsza niz dzisiejsza Warszawa (SCEN L185); Vera z plecakiem i mapa w kadrze; napis w rogu (ZALOZENIE) | SCEN L186-L190; ROZP U1 0-4 |
| UJ3-01 | 3-4 | Vera rozglada sie i zbliza do przechodzacej studentki | BEAT 0; ROZP U1 |
| UJ3-02 | 4-6 | Vera zatrzymuje studentke; K01 zaczyna sie ok. 5,0 s | SCEN L193-L194; BEAT 1 |
| UJ3-02 | 6-9 | K01 konczy sie (PL ok. 7,0 s, EN ok. 7,8 s); studentka slucha | BEAT 1; sek. 4.1 |
| UJ3-03 | 9-12 | studentka wskazuje; K02 od ok. 9,5 s do ok. 11,9 s | SCEN L196-L197; BEAT 2 |
| UJ3-03 | 12-13 | Vera kiwa glowa, skupiona | BEAT 2 |
| UJ3-04 | 13-16 | K03 od ok. 13,5 s (PL do ok. 14,7 s, EN do ok. 15,9 s); Vera z ulga | SCEN L199-L200; BEAT 3 |
| UJ3-04 | 16-17 | studentka odchodzi, Vera zostaje sama | BEAT 3 |
| UJ3-05 | 17-20 | Vera idzie korytarzem, mapa zlozona do plecaka | SCEN L202; BEAT 4 |
| UJ3-05 | 20-22 | zatrzymuje sie przed drzwiami, chwila, oddech, puka (ok. 21-22 s) | SCEN L202; BEAT 4 |
| UJ3-06 | 22-25 | drzwi sie otwieraja; Dabrowski w progu widzi Vere; przez sekunde wyglada, jakby zapomnial, ze ktos mial przyjsc | SCEN L204-L206; ROZP U2 3-7 |
| UJ3-06 | 25-26 | sekunda zaskoczenia przechodzi w profesjonalna maske (zblizenie) | OPIS "Kluczowy kadr" |
| UJ3-07 | 26-29 | K04 od ok. 26,5 s do ok. 27,3 s; Vera stoi spokojnie w progu | SCEN L208-L209; BEAT 5 |
| UJ3-08 | 29-32 | Vera zaczyna K05 (od ok. 29,5 s), sztywno, wyprostowana | SCEN L211-L214; BEAT 6 |
| UJ3-08 | 32-35 | K05 trwa i konczy sie (PL i EN ok. 34,7 s) | BEAT 6; sek. 4.1 |
| UJ3-08 | 35-36 | Dabrowski slucha, kawa w reku | BEAT 6 |
| UJ3-09 | 36-37 | Dabrowski patrzy na nia przez chwile (ok. 1 s, ZALOZENIE) | SCEN L217 |
| UJ3-09 | 37-40 | K06 od ok. 37,0 s (PL do ok. 39,0 s, EN do ok. 39,4 s); otwiera drzwi szerzej, cofa sie | SCEN L216-L218; BEAT 7 |
| UJ3-10 | 40-43 | Vera wchodzi do gabinetu; kamera cofa sie; ksiazki, wydruki, tablice z rownaniami | SCEN L220-L221; ROZP U4 0-4 |
| UJ3-10 | 43-44 | biurko: kawa, segregatory, trzy niedokonczone artykuly; Vera skanuje wnetrze | SCEN L221-L222; BEAT 8 |
| UJ3-11 | 44-47 | Dabrowski zagarnia ze stolu miejsce; K07 od ok. 44,5 s | SCEN L224-L226; BEAT 9 |
| UJ3-11 | 47-50 | K07 trwa (PL do ok. 48,9 s, EN do ok. 49,7 s) | BEAT 9; sek. 4.1 |
| UJ3-11 | 50-51 | Vera stoi i slucha | BEAT 9 |
| UJ3-12 | 51-54 | Vera K08 od ok. 51,5 s (PL do ok. 51,9 s, EN do ok. 52,3 s); reakcja | SCEN L228-L229; BEAT 10 |
| UJ3-13 | 54-57 | K09 od ok. 54,5 s | SCEN L231-L234; BEAT 11 |
| UJ3-13 | 57-60 | K09 trwa | BEAT 11 |
| UJ3-13 | 60-63 | K09 trwa; konczy sie ok. 63,3 s | sek. 4.1 |
| UJ3-13 | 63-64 | Vera slucha stojac; reakcja | BEAT 11 |
| UJ3-14 | 64-67 | Vera K10 od ok. 64,5 s (PL do ok. 64,9 s, EN do ok. 65,3 s); spokojna, bez defensywnosci | SCEN L236-L237; BEAT 12 |
| UJ3-15 | 67-70 | pauza ok. 1 s; K11 od ok. 68,0 s | SCEN L239-L241; BEAT 13 |
| UJ3-15 | 70-73 | K11 konczy sie (PL ok. 71,2 s, EN ok. 72,0 s); Vera stoi, neutralna twarz | BEAT 13; sek. 4.1 |
| UJ3-16 | 73-76 | Vera K12 od ok. 73,5 s | SCEN L243-L245; BEAT 14 |
| UJ3-16 | 76-79 | K12 trwa (PL do ok. 77,9 s, EN do ok. 79,5 s) | BEAT 14; sek. 4.1 |
| UJ3-16 | 79-80 | Dabrowski slucha; reakcja | BEAT 14 |
| UJ3-17 | 80-83 | Dabrowski kiwa glowa; w twarzy zainteresowanie, nie ocena | SCEN L247-L248; ROZP U5 26-30 |
| UJ3-17 | 83-84 | trzymanie spojrzenia | ROZP U5 26-30 |
| UJ3-18 | 84-87 | K13 od ok. 84,5 s (PL do ok. 86,1 s, EN do ok. 86,5 s) | SCEN L250-L251; BEAT 15 |
| UJ3-18 | 87-88 | Dabrowski siada przy biurku | SCEN L253; BEAT 15 |
| UJ3-19 | 88-91 | Vera siada naprzeciwko i wyjmuje notatnik | SCEN L253; ROZP U6 4-8 |
| UJ3-19 | 91-92 | Vera gotowa do notowania | ROZP U6 4-8 |
| UJ3-20 | 92-95 | plan szeroki: oboje przy biurku, Dabrowski rozklada papiery, zaczynaja prace | SCEN L254; BEAT 16; ROZP U6 8-12 |
| UJ3-20 | 95-96 | cisza robocza, trzymanie kadru do konca sekwencji | BEAT 16 |

## 4. Sumy czasow i porownanie z czasem deklarowanym

### 4.1 Tempo mowy i czas kwestii

Liczba slow liczona skryptem pomocniczym (scratchpad, poza repozytorium): slowo = token zawierajacy litere lub cyfre; "--" i "—" nie sa slowami. Czas = slowa / 2,5 sl/s (dolna granica ROZP L5; uzasadnienie w sek. 1.2). Kolumna "PL przy 3,0" pokazuje gorna granice tempa ROZP dla porownania. Start mowy = poczatek ujecia + wejscie (sek. 4.2).

| kwestia | ujecie | slowa PL (kanon) | slowa EN (PROPOZYCJA) | czas PL (s) | czas EN (s) | PL przy 3,0 (s) | start mowy (s) | koniec PL (s) | koniec EN (s) |
|---|---|---|---|---|---|---|---|---|---|
| K01 | UJ3-02 | 5 | 7 | 2,0 | 2,8 | 1,7 | 5,0 | 7,0 | 7,8 |
| K02 | UJ3-03 | 6 | 6 | 2,4 | 2,4 | 2,0 | 9,5 | 11,9 | 11,9 |
| K03 | UJ3-04 | 3 | 6 | 1,2 | 2,4 | 1,0 | 13,5 | 14,7 | 15,9 |
| K04 | UJ3-07 | 2 | 2 | 0,8 | 0,8 | 0,7 | 26,5 | 27,3 | 27,3 |
| K05 | UJ3-08 | 13 | 13 | 5,2 | 5,2 | 4,3 | 29,5 | 34,7 | 34,7 |
| K06 | UJ3-09 | 5 | 6 | 2,0 | 2,4 | 1,7 | 37,0 | 39,0 | 39,4 |
| K07 | UJ3-11 | 11 | 13 | 4,4 | 5,2 | 3,7 | 44,5 | 48,9 | 49,7 |
| K08 | UJ3-12 | 1 | 2 | 0,4 | 0,8 | 0,3 | 51,5 | 51,9 | 52,3 |
| K09 | UJ3-13 | 22 | 22 | 8,8 | 8,8 | 7,3 | 54,5 | 63,3 | 63,3 |
| K10 | UJ3-14 | 1 | 2 | 0,4 | 0,8 | 0,3 | 64,5 | 64,9 | 65,3 |
| K11 | UJ3-15 | 8 | 10 | 3,2 | 4,0 | 2,7 | 68,0 | 71,2 | 72,0 |
| K12 | UJ3-16 | 11 | 15 | 4,4 | 6,0 | 3,7 | 73,5 | 77,9 | 79,5 |
| K13 | UJ3-18 | 4 | 5 | 1,6 | 2,0 | 1,3 | 84,5 | 86,1 | 86,5 |
| razem | | 92 | 109 | 36,8 | 43,6 | 30,7 | | | |

W zadnym ujeciu nie mowia dwie osoby naraz: kazda kwestia jest w osobnym ujeciu, a okna mowy z tabeli (od startu do konca wersji dluzszej) sie nie nakladaja ([BEAT] L21 "JEDNA osoba mówi na raz"). Wersja EN jest dluzsza o 17 slow (najwiecej w K12 i K03), wiec dlugosci ujec sa liczone wg wersji dluzszej. Tempo PL i EN do ustalenia na nagraniach (AN3 R-18, L-09); polski jako jezyk mowy w generatorze: PROD2 sek. 1 wiersz "Jezyk mowy" i pytanie P-2 (bez rozstrzygania).

### 4.2 Dlugosc ujecia z tresci

Ujecie dialogowe: wejscie (lub pauza) + mowa (dluzsza z PL/EN) + reakcja; wynik zaokraglony w gore do pelnej sekundy, najmniej 3 s. Wejscie i reakcja 0,5 s oraz pauza 1,0 s to ZALOZENIA (SCEN podaje tylko "przez sekundę" L205 i "przez chwilę" L217). Ujecia bez dialogu: wartosc ze zrodla albo ZALOZENIE.

| ujecie | wejscie (s) | mowa max PL/EN (s) | reakcja (s) | suma (s) | przyjeta dl. (s) | podstawa |
|---|---|---|---|---|---|---|
| UJ3-02 | 1,0 (zatrzymanie studentki) | 2,8 | 1,0 | 4,8 | 5 | zaokraglenie w gore (wg EN) |
| UJ3-03 | 0,5 | 2,4 | 0,5 | 3,4 | 4 | zaokraglenie w gore |
| UJ3-04 | 0,5 | 2,4 | 0,5 | 3,4 | 4 | zaokraglenie w gore (wg EN) |
| UJ3-07 | 0,5 | 0,8 | 0,5 | 1,8 | 3 | minimum ujecia 3 s (ZALOZENIE planu, sek. 1.2) |
| UJ3-08 | 0,5 | 5,2 | 0,5 | 6,2 | 7 | zaokraglenie w gore |
| UJ3-09 | 1,0 (pauza "przez chwilę") | 2,4 | 0,5 | 3,9 | 4 | zaokraglenie w gore (wg EN) |
| UJ3-11 | 0,5 | 5,2 | 0,5 | 6,2 | 7 | zaokraglenie w gore (wg EN) |
| UJ3-12 | 0,5 | 0,8 | 0,5 | 1,8 | 3 | minimum ujecia 3 s (ZALOZENIE planu, sek. 1.2) |
| UJ3-13 | 0,5 | 8,8 | 0,5 | 9,8 | 10 | zaokraglenie w gore |
| UJ3-14 | 0,5 | 0,8 | 0,5 | 1,8 | 3 | minimum ujecia 3 s (ZALOZENIE planu, sek. 1.2) |
| UJ3-15 | 1,0 (pauza "patrzy na nią") | 4,0 | 0,5 | 5,5 | 6 | zaokraglenie w gore (wg EN) |
| UJ3-16 | 0,5 | 6,0 | 0,5 | 7,0 | 7 | dokladnie (wg EN) |
| UJ3-18 | 0,5 | 2,0 | 1,5 (siadanie) | 4,0 | 4 | dokladnie (wg EN) |
| UJ3-01 | | | | | 4 | ROZP U1 0-4 (BEAT 0 ok. 7 s, w tym wejscie w kadr; K01 zaczyna sie w UJ3-02) |
| UJ3-05 | | | | | 5 | ZALOZENIE (ROZP U2 0-3 plus marsz z U1 12-15; BEAT 4 ok. 7 s) |
| UJ3-06 | | | | | 4 | ROZP U2 3-7 |
| UJ3-10 | | | | | 4 | ROZP U4 0-4 (BEAT 8 ok. 7 s) |
| UJ3-17 | | | | | 4 | ROZP U5 26-30 |
| UJ3-19 | | | | | 4 | ROZP U6 4-8 |
| UJ3-20 | | | | | 4 | ROZP U6 8-12 (BEAT 16 ok. 7 s) |

### 4.3 Os czasu sekwencji i suma

| ujecie | od (s) | do (s) | dl. (s) |
|---|---|---|---|
| UJ3-01 | 0 | 4 | 4 |
| UJ3-02 | 4 | 9 | 5 |
| UJ3-03 | 9 | 13 | 4 |
| UJ3-04 | 13 | 17 | 4 |
| UJ3-05 | 17 | 22 | 5 |
| UJ3-06 | 22 | 26 | 4 |
| UJ3-07 | 26 | 29 | 3 |
| UJ3-08 | 29 | 36 | 7 |
| UJ3-09 | 36 | 40 | 4 |
| UJ3-10 | 40 | 44 | 4 |
| UJ3-11 | 44 | 51 | 7 |
| UJ3-12 | 51 | 54 | 3 |
| UJ3-13 | 54 | 64 | 10 |
| UJ3-14 | 64 | 67 | 3 |
| UJ3-15 | 67 | 73 | 6 |
| UJ3-16 | 73 | 80 | 7 |
| UJ3-17 | 80 | 84 | 4 |
| UJ3-18 | 84 | 88 | 4 |
| UJ3-19 | 88 | 92 | 4 |
| UJ3-20 | 92 | 96 | 4 |
| **SUMA (20 ujec)** | 0 | 96 | **96 s = 1 min 36 s** |

Rozbicie: ujecia z dialogiem (UJ3-02, 03, 04, 07, 08, 09, 11, 12, 13, 14, 15, 16, 18) = 67 s; ujecia bez dialogu (UJ3-01, 05, 06, 10, 17, 19, 20) = 29 s. Mowa PL (36,8 s) zajmuje mniej niz polowe sekwencji; reszta (ok. 59 s) to akcja, wejscia, pauzy i reakcje.

### 4.4 Porownanie z czasem deklarowanym (jawna rozbieznosc)

Kolumna "roznica" = wartosc zrodla minus 96 s (suma bazowa tego pliku).

| zrodlo | wartosc (s) | roznica (s) | uwaga |
|---|---|---|---|
| SCEN etykieta `[CZAS: ok. 4 min]` (L181) | 240 | +144 | "ok."; w pliku scenariusza nie ma tabeli czasow (AN1 d1); zrodla sie roznia: RZ-01 |
| ROZP tabela "Czas przyjety" (L1523; L253) | 240 | +144 | ROZP L251: "Scena jest dialogowa i powinna mieć przestrzeń — dodajemy czas na reakcje, cisze, rytm polskiego dialogu z akcentem Very." (uzasadnienie rzedu 4; bez dopisanej tresci) |
| ROZP suma pol "Czas ujecia" (15 + 10 + 12 + 8 + 30 + 12; L249) | 87 | -9 | |
| BEAT: 17 beatow (0-16) po "~7 s" | ok. 119 | +23 | liczba przyblizona ("~7 s") |
| AN1 d1 (tabela czasow z etykiet) | 240 | +144 | P1 start 5:00, koniec 9:00 |
| AN1 d4 PROPOZYCJA metrazu | 180 | +84 | "P1 po sc. 3 ma wyzwalacz, wystarcza krócej" (zalezna od zmiany kolejnosci: RZ-02) |
| ten plik (baza, UJ3-01...UJ3-20) | 96 | 0 | wartosc bazowa |
| ten plik z PROPOZYCJAMI PK1-PK5 (sek. 6.2, +15 s) | 111 | +15 | PROPOZYCJE nie sa wliczone do sumy bazowej |
| ten plik przy tempie 2,0 sl/s (ta sama metoda) | 106 | +10 | wariant czulosci |
| ten plik przy tempie 3,0 sl/s (ta sama metoda, minimum 3 s) | 89 | -7 | wariant czulosci |

Uzgodnienie z rozpiska (87 s -> 96 s): UJ3-01...04 = 17 wobec ROZP U1 15 (+2); UJ3-05...07 = 12 wobec ROZP U2 10 (+2); UJ3-08...09 = 11 wobec ROZP U3 12 (-1); UJ3-10...11 = 11 wobec ROZP U4 8 (+3); UJ3-12...17 = 33 wobec ROZP U5 30 (+3); UJ3-18...20 = 12 wobec ROZP U6 12 (0). Razem +9, czyli 87 + 9 = 96.

Wniosek rachunkowy bez rozstrzygania: tresc scenariusza (lista z sek. 2) miesci sie w 96 s przy tempie 2,5 sl/s; scenariusz ma wiec o ok. 144 s mniej tresci niz deklarowany czas (240 s). Nie rozstrzygam, czy wlasciwy jest czas z etykiety, czy wynik przeliczenia (inne zalozenia o tempie, pauzach i akcji). Luka 144 s nie jest wypelniona trescia (zakaz zlecenia); co moze ja czesciowo wypelnic: sek. 6.2 (PK1-PK5, +15 s) i sek. 7.2 (LK-04); pytanie Q-01. ECHO-044 pkt 3 przewiduje jawna rozbieznosc wzgledem czasu deklarowanego i wypelnianie luki tylko PROPOZYCJAMI; ta sekwencja wnosi do niej wartosci 240 s (deklarowany) i 87 s (opisane ujecia rozpiski). Argument rzedu 4 za dluzszym czasem: NOTA L42 "Każdy blok przeszłości to pełna scena z dialogiem — nie przebitki, nie migawki. Gramy czas." (bez liczby sekund; nie rozstrzyga RZ-01).

## 5. Przejscia wejsciowe i wyjsciowe

Kolejnosc sekwencji jest sporna (RZ-02): SCEN i tabela ROZP (L1523) ustawiaja P1 po Scenie 2 i przed Scena 3, a PRZ i NOTA zakladaja Scene 3 przed P1. Plik opisuje obie kolejnosci i nie rozstrzyga (Q-02).

### 5.1 Wejscie do P1

| zrodlo | co mowi |
|---|---|
| SCEN L173, L177-L178 | koniec Sceny 2: "Normalna środa. Marta wraca do swoich monitorów."; potem "---" / "BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ" / "---"; typ przejscia nie jest wskazany |
| SCEN L183-L186 | "(VERA MA 24 LATA)"; "Barwa cieplejsza niż Oslo Very, chłodniejsza niż dzisiejsza Warszawa."; napis w rogu |
| PRZ L8 | "Każde przejście między teraźniejszością a przeszłością musi być odczuwalne — nie jako efekt specjalny, ale jako zmiana "temperatury" obrazu." |
| PRZ L31-L35 | `SCENA 3 → SCENA P1` `DISSOLVE` "Oslo (Vera 64 lata) → Korytarz UW (Vera 24 lata). Powolne przenikanie." "Napis: "WARSZAWA. 40 LAT WCZEŚNIEJ."" (dotyczy kolejnosci Scena 3 -> P1) |
| PRZ | brak wpisu dla pary Scena 2 -> P1 |
| NOTA L28 | "Przejścia między blokami przeszłości a teraźniejszością nie są płynne — są cięciami. Widz ma poczuć skok." (sprzeczne z PRZ L31-L35 `DISSOLVE`: RZ-17) |
| NOTA L37 | "P1 (Vera 24 lata) — wywołany przez scenę 3: widzimy Oslo Verę w laboratorium → cofamy się do początku" |
| AN3 R-02 | "W kolejności SC brakuje opisu przejść 2→P1, P1→3 i 3→4" |

Zapis w UJ03: wejscie wg kolejnosci SCEN (Scena 2 -> P1) = BRAK W ZRODLACH. PROPOZYCJE (wybor: Q-03; luka LK-07): PTW-A CUT twardy na pierwsza klatke UJ3-01 (0 s), napis w P1; PTW-B DISSOLVE jak PRZ L31-L35 (nakladka w P1, czas BRAK DANYCH; sprzeczne z NOTA L28: RZ-17); PTW-C CUT z wyraznym przesunieciem temperatury barwnej: ze zlocistej, nasyconej palety terazniejszosci ([NOTA] L24) do wyblaklej, lekko ziarnistej ([OPIS] L46; SCEN L185). Gdy obowiazuje kolejnosc PRZ (Scena 3 -> P1), wejscie = DISSOLVE z PRZ L31-L35. Wyjscie ostatniego ujecia Sceny 2 jest po stronie pliku tej sceny.

### 5.2 Wyjscie z P1

| zrodlo | co mowi |
|---|---|
| SCEN L254, L257-L263 | koniec P1: "Zaczynają."; dalej "SCENA 3  [CZAS: ok. 2,5 min]" "INT. LABORATORIUM BIOSAFETY LEVEL 4, OSLO -- TERAŹNIEJSZOŚĆ"; "Pierwsze zimne ujęcie w całym odcinku." "Barwa spada natychmiast: fluorescencja, czerń, biel." "Cisza zamiast miejskiego hałasu. Szum wentylacji." |
| PRZ L39-L42 | `SCENA P1 → SCENA 4` `CUT TO` "Gabinet Dąbrowskiego → Szpital Bielański. Powrót do teraźniejszości. Cięcie twarde — bez ceremonii." (dotyczy kolejnosci P1 -> Scena 4) |
| PRZ L24-L27 | `SCENA 2 → SCENA 3` `SMASH CUT` "Ciepłe PSE → zimne Oslo. Bez przejścia, bez muzyki — natychmiastowe cięcie w inny świat." (inna para, analogiczny kontrast barwy) |
| PRZ | brak wpisu dla pary P1 -> Scena 3 |
| DZW L20-L21 | Scena 3: "✗ Brak muzyki" "Szum wentylacji BSL-4"; P1: "✓ Delikatna — temat przeszłości" |

Zapis w UJ03: wyjscie UJ3-20 wg kolejnosci SCEN (P1 -> Scena 3) = BRAK W ZRODLACH. PROPOZYCJE (wybor: Q-04): PTO-A SMASH CUT na Scene 3 (jak PRZ L24-L27; kontrast ciepla i chlodu z SCEN L261-L262); PTO-B CUT TO (jak PRZ L39-L42); PTO-C DISSOLVE (jak PRZ L31-L35, w kierunku od mlodej Very do laboratorium w Oslo). Czas: 0 s dla CUT i SMASH CUT; dla DISSOLVE czas BRAK DANYCH (liczony w pliku Sceny 3). PROPOZYCJA dzwieku: szum wentylacji gabinetu urywa sie na ostatniej klatce UJ3-20, a szum wentylacji laboratorium wchodzi od pierwszej klatki Sceny 3 (SCEN L263), bez mostu muzycznego; ewentualny temat przeszlosci wg Q-07 gasnie przed ciecieciem. Gdy obowiazuje kolejnosc PRZ (P1 -> Scena 4), wyjscie = CUT TO z PRZ L39-L42.

### 5.3 Napis "WARSZAWA. 40 LAT WCZEŚNIEJ." [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”]

| zrodlo | co mowi |
|---|---|
| SCEN L186 | "Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."" |
| ROZP L176; OPIS L44; PRZ L35 | ten sam napis po polsku |
| BEAT L3 | "Napis na ekranie: "WARSAW. 40 YEARS EARLIER."" |
| AN3 R-45 | napisy w obrazie czy w montazu, po polsku czy po angielsku: "Napisy tylko w montażu, po polsku [PRODUKT]" (propozycja analizy, nie decyzja) |
| AN1 N-09 | trzy systemy napisow w blokach P1-P4 (L186, L431, L869); PROPOZYCJA jednego systemu "X LAT WCZEŚNIEJ" |

Zapis w UJ03 (rozbieznosc: RZ-11): w tabeli napis jest ujety jako zdarzenie Z04 w UJ3-01 (od 0 s, ok. 3 s, ZALOZENIE; czas wejscia i wyjscia BRAK DANYCH, AN3 L-10); miejsce realizacji (montaz czy obraz) i jezyk: Q-05. Napis nie zmienia czasow ujec.

## 6. Kadry bez postaci i inserty

### 6.1 Ze zrodel (wlaczone do tabeli sek. 3)

SCEN, ROZP (U1-U6), BEAT (0-16), OPIS i INS nie wskazuja w tej sekwencji zadnego kadru bez postaci ani insertu: INS nie ma zadnego wpisu dla P1 (w pliku brak oznaczenia "P1"); wszystkie ujecia rozpiski i beatow maja w kadrze Vere, Dabrowskiego lub studentke. Jedyny element scenariusza, ktory wyglada na kandydata na detal (biurko, SCEN L221-L222), jest w ROZP U4 i BEAT 8 czescia planu szerokiego gabinetu (UJ3-10); osobny kadr to PROPOZYCJA PK4.

### 6.2 PROPOZYCJE REZYSERSKIE (nie kanon; nie wliczone do sumy 96 s)

Wszystkie bez Very, Dabrowskiego i studentki (statysci tylko jako nieostre sylwetki); bez nowych lokacji, postaci i faktow; bez czytelnego tekstu w kadrze. Czas kazdego: 3 s (minimum planu, sek. 1.2; granice klipu: RZ-18). Wykonanie: osobny klip 3 s bez dialogu. Kolejnosc przy przyjeciu wszystkich: PK1, UJ3-01...UJ3-04, PK2, PK3, UJ3-05...UJ3-10, PK4, UJ3-11...UJ3-20, PK5 (razem +15 s). Kazdy PK mozna przyjac osobno (Q-01).

| id | typ | miejsce w osi (po ujeciu) | czas | opis do promptu (EN, PROPOZYCJA) | rola narracyjna |
|---|---|---|---|---|---|
| PK1 | bez postaci (ujecie ustanawiajace) | przed UJ3-01 (od 0 s; reszta osi przesuwa sie o 3 s) | 3 s | "Static wide shot of a university faculty corridor, cool ceiling light, tall windows, notice boards with paper sheets on the wall, a few blurred students walking far in the background, no faces in focus, slightly faded warm film tone, no readable text, 16:9." | miejsce i epoka przed wejsciem Very (SCEN L182, L185; OPIS L44 "pełen ludzi, ruch", "tablica ogłoszeń"; BEAT L14); nosnik napisu SCEN L186 (Q-05) |
| PK2 | bez postaci (detal) | po UJ3-04 | 3 s | "Close static detail of a corridor notice board covered with paper notices, soft focus, nobody in frame, slightly faded warm film tone, no readable text, 16:9." | oddech miedzy dialogiem a marszem; tablica ogloszen z OPIS L44 i BEAT L14 |
| PK3 | bez postaci (przebitka, cel) | po PK2 (lub po UJ3-04, gdy PK2 pominiete) | 3 s | "Static shot along an empty upper-floor university corridor leading to a closed wooden door at the far end, cool ceiling light, nobody in frame, slightly faded warm film tone, 16:9." | most przestrzenny "drugie piętro ... ostatnie drzwi" (SCEN L197); LK-01 |
| PK4 | insert (detal biurka) | po UJ3-10 | 3 s | "Static close shot of a cluttered academic desk: a coffee cup, binders, three unfinished article manuscripts and loose printouts, warm light, nobody in frame, slightly faded warm film tone, no readable text, 16:9." | rekwizyty wprost z SCEN L221-L222 w osobnym kadrze; stan kawy: RZ-10 |
| PK5 | bez postaci (pusty kadr po wejsciu postaci) | po UJ3-20 | 3 s | "Static shot of a closed office door at the end of an empty university corridor, cool ceiling light, nobody in frame, slightly faded warm film tone, no readable text, 16:9." | pusty kadr po wejsciu postaci i most do przejscia wyjsciowego (ECHO-041 pkt 1; sek. 5.2); zalezy od Q-02 i Q-04 |

Swiadomie pominiete (wprowadzalyby nowy fakt kanonu lub tekst w kadrze): zewnetrzny kadr budynku wydzialu lub kampusu (nowa lokacja), klatka schodowa (nowa przestrzen; zob. LK-01), zegar, tabliczka lub numer na drzwiach (tekst w kadrze: AN3 R-45), czytelne rownania na tablicach, kadr studentki jako postaci z wlasnym wygladem.

## 7. Luki, rozbieznosci i pytania do wlasciciela

### 7.1 Rozbieznosci zrodel (nie rozstrzygam; G3)

Przy kazdej: dwa cytaty z lokalizacja i skutek dla podzialu. W tabeli sek. 3 uzyto wartosci scenariusza (rzad 1) albo wartosci oznaczonej ZALOZENIE.

| id | temat | wersja A | wersja B | skutek dla UJ03 |
|---|---|---|---|---|
| RZ-01 | czas sekwencji | SCEN L181 `SCENA P1  [CZAS: ok. 4 min]`; ROZP L253 `**PRZYJĘTY CZAS P1: 240s = 4 min 00s**` | ROZP L249 `**CZAS P1: 87s ≈ 1 min 27s**` | suma tego pliku 96 s; sek. 4.4; Q-01 |
| RZ-02 | kolejnosc sekwencji | SCEN L177 `BLOK PRZESZŁOŚCI (1) -- WARSZAWA, LATA WCZEŚNIEJ` po Scenie 2 i SCEN L257 `SCENA 3  [CZAS: ok. 2,5 min]` po P1 (zgodnie z ROZP L1523 `\| 3 \| P1 \|`) | PRZ L31 `**SCENA 3 → SCENA P1**` `DISSOLVE`; PRZ L39 `**SCENA P1 → SCENA 4**` `CUT TO`; NOTA L37 `P1 (Vera 24 lata) — wywołany przez scenę 3` (AN3 R-02; AN1 N-05 i E01-18: P1 bez wyzwalacza, PROPOZYCJA P1 po sc. 3) | przejscia wejsciowe i wyjsciowe bez wpisu dla kolejnosci SCEN (sek. 5; LK-05, LK-07); Q-02, Q-03, Q-04 |
| RZ-03 | akcent Very | SCEN L190 `Duży plecak, mapa kampusu w ręce, lekki akcent, kiedy pyta` | SCEN L193 `VERA (do przechodzącej studentki, po polsku z silnym akcentem)`; SCEN L52 `Vera mówi po polsku przez cały E01 -- z wyraźnym norweskim akcentem.`; BEAT L10 `Polski z wyraźnie silnym norweskim akcentem.`; SCEN L53-L54 `W scenach przeszłości jej polski / jest mniej płynny (jest młodsza, uczy się).` | stopien akcentu w UJ3-02 i UJ3-08 nieustalony; Q-06 |
| RZ-04 | jezyk mowy w klipie | SCEN L193 `po polsku z silnym akcentem`; SCEN L211 `VERA (po polsku, sztywno)` | BEAT L19 `Dialog mówiony po ANGIELSKU (lip-sync); polskie napisy w poście.`; BEAT L88 `"Your Polish is good for your first few weeks here."` (AN3 R-47) | kolumna EN w sek. 3 = PROPOZYCJA; kwestia K11 o "polskim" po angielsku; Q-11 |
| RZ-05 | kierunek wskazania | SCEN L197 `Drugie piętro, w lewo, ostatnie drzwi.` | BEAT L36 `Medium shot studentki, wskazuje w górę korytarza:` | kierunek marszu Very w UJ3-04 i UJ3-05: BRAK DANYCH; LK-01 |
| RZ-06 | muzyka | BEAT L16 `Ambient korytarza akademickiego — kroki, odległe rozmowy, skrzypienie drzwi. W gabinecie: cisza, szum wentylacji. Brak muzyki.` (zgodne z PROD2 Z8 "brak muzyki w klipach") | DZW L21 `\| Scena P1 \| ✓ Delikatna — temat przeszłości \| Cieplejsza niż scena 1, bardziej kameralna. Piano lub smyczki. \|` (DZW L49 temat PRZESZŁOŚĆ) | w klipie muzyki nie wpisano; muzyka w montazu: Q-07 |
| RZ-07 | kamera | OPIS L46 `Ręczna jak w scenach Karoliny, ale spokojniejsza.` | ROZP L194 `**Typ:** Plan zbliżony, kamera statyczna z lekkimi przesunięciami` (U2); ROZP L182 `Plan pełny, lekki ruch śledzący za Verą` (U1) | w tabeli plan i ruch wg ROZP/BEAT, bez rozstrzygania recznej i statycznej; Q-08 |
| RZ-08 | kiedy Dabrowski siada | SCEN L253 `Siada przy biurku.` (po K13, L250-L251) | BEAT L74 `Dąbrowski w tle siada. ~7 s.` (BEAT 10, po K08); ROZP L218 `Dąbrowski zagarnia ze stołu miejsce, siada przy biurku:` (U4, w K07) i ROZP L241 `Siada przy biurku.` (U6) | w tabeli wg SCEN: Dabrowski stoi w UJ3-11...17 i siada w UJ3-18; Q-09 |
| RZ-09 | biurko i stol | SCEN L221 `Na biurku kawa, segregatory i coś, co wygląda jak trzy niedokończone` | SCEN L224 `DĄBROWSKI (zagarniając ze stołu miejsce)` | czy to ten sam mebel: BRAK DANYCH; LK-01 |
| RZ-10 | kawa Dabrowskiego | SCEN L205 `z kawą w ręce.` (przy drzwiach); BEAT L56 `Dąbrowski słucha, kawa w ręce.` | SCEN L221 `Na biurku kawa` (w gabinecie) | kiedy kawa trafia z reki na biurko lub czy to druga kawa: BRAK DANYCH; ciaglosc w UJ3-09...UJ3-10, PK4 |
| RZ-11 | napis: jezyk i miejsce | SCEN L186 `Napis dyskretny w rogu: "WARSZAWA. 40 LAT WCZEŚNIEJ."` | BEAT L3 `Napis na ekranie: "WARSAW. 40 YEARS EARLIER."` (AN3 R-45) | napis jako zdarzenie Z04 w UJ3-01; Q-05 |
| RZ-12 | plan klucza kadrow | OPIS L48 `Kluczowy kadr: Twarz Dąbrowskiego gdy otwiera drzwi i widzi Verę — sekunda zaskoczenia, potem profesjonalna maska. Zbliżenie na tę sekundę.`; ROZP L215 `Plan szeroki, kamera cofając się w głąb gabinetu` (U4) | BEAT L49 `Medium shot drzwi z perspektywy Very.` (BEAT 5); BEAT L64 `Medium shot wnętrza gabinetu z perspektywy Very.` (BEAT 8) | UJ3-06 laczy plan zblizony i zblizenie; UJ3-10 plan szeroki wg ROZP; bez wplywu na czasy |
| RZ-13 | wlosy Very | BEAT L10 `Jasne włosy (luźno lub w kucyku)` | NTECH L85 `Jasne włosy, długie lub do ramion.`; SCEN L188 `Vera -- 24 lata, jasna,` (nie okresla, czy chodzi o wlosy) | kostiumu i fryzury nie wpisano do ujec; arkusz postaci (sek. 8) |
| RZ-14 | interpunkcja kwestii | SCEN L232 `Mówię "ciekawe", bo jest niekonwencjonalne, nie dlatego,`; SCEN L245 `Wiedziałam, że tu jadę.` | ROZP L228 `Mówię 'ciekawe' bo jest niekonwencjonalne, nie dlatego że jest łatwe do obrony.`; ROZP L231 `Wiedziałam że tu jadę.` (takze "—" zamiast "--") | kanon PL przepisany z SCEN (G2); roznica nie zmienia liczby slow |
| RZ-15 | wiek i imiona | wiek: SCEN L183 `(VERA MA 24 LATA)`; SCEN L204 `MAREK DĄBROWSKI -- 30 lat`; BEAT L10-L11 i POST L95-L98, NTECH L85 i L92 zgodne; roznica 40 lat = SCEN L186 (Vera 64 l. wg SCEN L37, Dabrowski 70 l. wg SCEN L45) | tytul: SCEN L212-L213 `Pan profesor... pan jest` oraz SCEN L218 `Doktorem. Jeszcze nie profesorem.`; SCEN L45 `Prof. Marek Dąbrowski` (dzis) | brak rozbieznosci w wieku i imionach; tytul "profesor" vs "doktor" to kwestia w scenie, nie sprzecznosc; nazwa "Departament wirusologii" w wydziale biologii (SCEN L182 vs L213) bez weryfikacji (AN1 E01-26) |
| RZ-16 | brzmienie EN K05 | SCEN L212-L214 `Tak. Przyjechałam na -- stypendium doktoranckie. / Departament wirusologii. Pan profesor... pan jest / opiekunem naukowym?` | BEAT L55 `"Yes. I'm here for the doctoral scholarship. Virology department. You are... the supervisor?"` (pomija "Przyjechałam na" i "Pan profesor...") | EN w sek. 3 to PROPOZYCJA; tlumaczenie przeniesione bez zmian z BEAT (G2) |
| RZ-17 | charakter przejscia blok przeszlosci <-> terazniejszosc | PRZ L31-L35 `**SCENA 3 → SCENA P1**` `DISSOLVE` `Powolne przenikanie.`; PRZ L39-L42 `CUT TO` `Cięcie twarde — bez ceremonii.` | NOTA L28 `Przejścia między blokami przeszłości a teraźniejszością nie są płynne — są cięciami.`; PRZ L8 `musi być odczuwalne — nie jako efekt specjalny, ale jako zmiana "temperatury" obrazu.` | wejscie do P1 jako DISSOLVE (PRZ) lub CIECIE (NOTA): sek. 5.1; Q-03 |
| RZ-18 | granice klipu a minimum ujecia 3 s | R003 (kling.md, wiersz "Dlugosc"): dla Klinga 4.0 `3-30 s` (liczby calkowite) | DECYZJE ECHO-048: `klip 4-30 s` (Seedance 2.5, narzedzie docelowe 16A); ECHO-046 pkt 4: `ujecia (UJECIA-001..023) sa niezalezne od narzedzia` | podzial na ujecia nie zalezy od narzedzia; ujecia 3-sekundowe (UJ3-07, UJ3-12, UJ3-14, PK1-PK5) sa krotsze niz klip 4 s: laczenie w klipy zalezy od pliku sceny, nie od tego pliku |

### 7.2 Luki

| id | luka | co moze ja wypelnic (PROPOZYCJA) | czy wymaga decyzji kanonicznej |
|---|---|---|---|
| LK-01 | SCEN nie podaje ukladu przestrzeni: pietra, schodow, drzwi gabinetu, ukladu gabinetu (biurko, stol), stron L/P; "drugie piętro" bez ujecia drogi | stala "Vera L, Dabrowski P" (sek. 1.2); PK3 (korytarz z "ostatnimi drzwiami"); plan lokacji do uzgodnienia (sek. 8) | nie (produkcyjna); Q-10 |
| LK-02 | SCEN nie podaje zadnych dzwiekow tej sekwencji; SFX w sek. 3B to ZALOZENIA (kroki, pukanie, skrzypienie drzwi, szelest papierow, krzeslo, notatnik); pauzy ("przez sekundę", "przez chwilę") bez dlugosci | arkusz sygnalow dzwiekowych (pakiet) | nie |
| LK-03 | studentka bez wygladu, wieku i imienia (SCEN L193, L196) | arkusz postaci statystki | nie |
| LK-04 | tresc scenariusza daje 96 s, czas deklarowany 240 s: luka 144 s (sek. 4.4) | PK1-PK5 (+15 s, sek. 6.2); wolniejsze tempo (przy 2,0 sl/s suma 106 s); po wszystkich PK pozostaje ok. 129 s | tak, jesli ma byc dopisana tresc (G2, G3); Q-01 |
| LK-05 | brak wyzwalacza P1 w terazniejszosci (AN1 N-05, E01-18); wariant AN1: P1 po Scenie 3 | decyzja o kolejnosci (Q-02), nie tresc | tak (kanon: kolejnosc segmentow) |
| LK-06 | glos i jezyk mowy Very i Dabrowskiego w generatorze (jezyk mowy, akcent, profil glosu) | PROD2 sek. 1 wiersz "Jezyk mowy" i pytanie P-2; arkusze glosow (sek. 8) | tak (produkt; ECHO); Q-06, Q-11 |
| LK-07 | brak wpisow PRZ dla par Scena 2 -> P1 i P1 -> Scena 3 (kolejnosc SCEN) | PTW-A..C i PTO-A..C (sek. 5) | tak (wybor wlasciciela); Q-03, Q-04 |

### 7.3 Pytania ABC (odpowiedz wlasciciela = wpis ECHO; plik niczego nie rozstrzyga)

- **Q-01 (metraz P1).** A) zostaje tresc ze scenariusza i rozpiski: 96 s (bez PROPOZYCJI); B) dolozyc kadry PK1-PK5 z sek. 6.2 (111 s; mozna wybrac czesc) i osobnym tematem rozwazyc reszte luki; C) wskazac inny docelowy czas sekwencji (np. 240 s wg etykiety albo 180 s wg AN1 d4) i zlecic osobny temat na tresc, ktora go wypelni (zmiana kanonu wymaga G2, G3).
- **Q-02 (kolejnosc na poczatku odcinka).** A) obowiazuje scenariusz: Scena 2 -> P1 -> Scena 3; B) obowiazuje PRZ i NOTA: Scena 2 -> Scena 3 -> P1 (zmiana kanonu kolejnosci); C) inna kolejnosc wskazana przez wlasciciela (AN3 Q9).
- **Q-03 (przejscie wejsciowe, jesli A w Q-02; RZ-17).** A) PTW-A CUT twardy; B) PTW-B DISSOLVE jak PRZ L31-L35; C) PTW-C CUT z wyraznym przesunieciem temperatury barwnej.
- **Q-04 (przejscie wyjsciowe, jesli A w Q-02).** A) PTO-A SMASH CUT na Scene 3; B) PTO-B CUT TO jak PRZ L39-L42; C) PTO-C DISSOLVE.
- **Q-05 (napis "WARSZAWA. 40 LAT WCZEŚNIEJ." [ECHO-151: napis w filmie po angielsku: „WARSAW. 40 YEARS AGO”]).** A) w montazu, po polsku, zgodnie z SCEN L186; B) w klipie, po polsku; C) w klipie, po angielsku jak BEAT L3 (AN3 Q14).
- **Q-06 (akcent Very, RZ-03).** A) silny (SCEN L193, L52); B) lekki (SCEN L190); C) inny stopien podany przez wlasciciela.
- **Q-07 (muzyka w P1, RZ-06).** A) brak muzyki w klipach, a delikatny temat przeszlosci (piano lub smyczki, DZW L21) dolozony w montazu; B) brak muzyki w calej sekwencji (BEAT L16); C) inna regula wlasciciela.
- **Q-08 (kamera, RZ-07).** A) reczna, spokojna (OPIS L46); B) statyczna z lekkimi przesunieciami (ROZP); C) stabilna w UJ3-01 i UJ3-20, reczna w dialogu.
- **Q-09 (kiedy Dabrowski siada, RZ-08).** A) wg SCEN: siada po K13 (UJ3-18); B) wg BEAT 10: siada po K08; C) wg ROZP U4: siada w trakcie K07.
- **Q-10 (pozycje L/P).** A) Vera L, Dabrowski P (PROPOZYCJA z sek. 1.2); B) odwrotnie; C) inny uklad podany przez wlasciciela.
- **Q-11 (jezyk mowy w klipie, RZ-04; ta sama decyzja co P-2 w PROD2).** A) klip po angielsku, polskie napisy z kanonu; B) klip po angielsku, polski glos w montazu; C) najpierw test polskiej mowy w generatorze i wybor po tescie.

## 8. Powiazania z plikami pakietu

Powiazania tematyczne (tylko sciezki; wartosci oznaczone ZALOZENIE i BRAK DANYCH w tym pliku nalezy uzgodnic z tymi plikami):

| plik | czego dotyczy w tej sekwencji |
|---|---|
| `docs/produkcja/ZERO-PROD-002-scena1-kling/scena1_kling.md` | wzor formatu ujec; pytanie P-2 (jezyk mowy) obejmuje te sekwencje (Q-11) |
| `docs/produkcja/ujecia/UJ02_scena2.md` | sekwencja poprzedzajaca wg SCEN; jej ostatnie ujecie wyznacza wejscie (sek. 5.1) |
| `docs/produkcja/pakiet/A01_biblia_serialu.md` | zasady stale, kolejnosc segmentow i przejscia (RZ-02, sek. 5) |
| `docs/produkcja/pakiet/A02_przewodnik_wizualny.md` | paleta "przeszlosc" i faktura kadru (SCEN L185; OPIS L46) |
| `docs/produkcja/pakiet/A03_biblia_postaci.md` | Vera (24 l.), Dabrowski (30 l.), studentka: wyglad, wlosy, akcent (RZ-03, RZ-13, LK-03) |
| `docs/produkcja/pakiet/A04_arkusze_glosow.md` | glosy Very i Dabrowskiego (LK-06) |
| `docs/produkcja/pakiet/A05_biblia_lokacji.md` | korytarz wydzialu i gabinet: uklad, biurko, stol (LK-01, PK1-PK5) |
| `docs/produkcja/pakiet/A06_biblia_rekwizytow_i_ciaglosci.md` | mapa kampusu, plecak, kawa, notatnik, artykuly na biurku (RZ-10) |
| `docs/produkcja/pakiet/A07_biblia_dzwieku.md` | ambient korytarza i gabinetu, SFX, muzyka (RZ-06, LK-02) |
| `docs/produkcja/pakiet/E01_rejestr_decyzji_kanonicznych.md` | decyzje dotyczace tej sekwencji (Q-02, Q-06) |
| `docs/produkcja/ujecia/UJ04_scena3.md` | Scena 3, kolejna sekwencja wg SCEN; jej pierwsze ujecie wyznacza wyjscie z P1 (sek. 5.2) |
| tabela zbiorcza (ZERO-UJECIA-023) | do tabeli zbiorczej: liczba ujec i suma sekund z sek. 4.3 (bez PK) |

## 9. Zakres i bezpieczenstwo tego pliku

- Zmieniony jest tylko ten plik (allowlista ZERO-UJECIA-002-blok-p1). Pliki wejsciowe (scenariusze, docs, archiwum, uploads) tylko czytane; ich SHA-256 w sek. 1.1.
- Warstwa wykonania aktorskiego (wymowa, tempo, mimika, glos; ECHO-047 pkt 5) i klipy pod narzedzie docelowe (ECHO-048) nie naleza do tego pliku: powstaja w plikach scen. Ten plik zostaje niezalezny od narzedzia (ECHO-046 pkt 4).
- Brak odczytow sieci, kont, kluczy, wywolan API i MCP, brak generowania wideo, brak sekretow. Brak rankingu i wyboru narzedzia (ECHO-027). E03 poza zakresem. Jedna sekwencja E01.
- Liczby (slowa, czasy, sumy, liczba ujec) przeliczone skryptem pomocniczym w scratchpadzie sesji (poza repozytorium) tuz przed oddaniem.
