# E01 — Analiza gotowości: scena 11 (dawna scena 7, T−7, sala wideokonferencji), UJ12

Temat: PRZYGOTOWANIE-sc11, 2026-12-09. Wyzwalacz (właściciel, 2026-12-09): „żeby nie marnować czasu, przygotuj zmiany do scenariusza kolejnych scen oraz wszystkie wytyczne co do wygenerowania zdjęć dla ujęć”. Nic nie generowano, koszt 0. Obowiązująca karta: `docs/produkcja/wideo/KARTY_UJEC_scena7.md` (A0.3 nadrzędna). Brief klatek: `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc11.md`; instrukcja dla czatu: `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc11.md`. Scenę 12 i wstawkę T−5 przygotowuje inny Operator.

## 1. Dlaczego ta scena jest następna

- Kolejność filmu (`docs/produkcja/NUMERACJA_SCEN_E01.md`): … 9 (dawna 8), wstawka T−7, 10 (blok P3), **11 (dawna 7, T−7)**, 12 (dawna 9) … Sceny 9 i 10 mają gotowe briefy (PASS w FC).
- ECHO-220: termin gotowości sc. 11 i 12+T−5 — „jutro”; od odblokowania GPT klatki może generować i weryfikować także sesja Claude.

## 2. Stan gotowości w skrócie

| Element | Stan | Źródło |
|---|---|---|
| Karta ujęć (12 klipów, 79 s; montaż 71,125 s — aktualizacja ECHO-213, data 2026-12-09) | jest; dodana A0.3 (geografia, ciągłość, liczby osób, rekwizyty, usta, zakazy, okna mowy z plików, decyzje S11-D1…D6); kopia sprzed zmian w `docs/produkcja/wideo/_kopie_przed_PRZYGOTOWANIE-sc11/` | karta A0.3 |
| Zgodność ze scenariuszem | **zgodna** — 5 kwestii karty = 5 kwestii SCENY 11 słowo w słowo; akcja (rozłącza, wstaje, idzie do okna, Paweł z rezydentką, dłoń na szybie, twarz) zgodna | scenariusz L1622–1660 |
| Zgodność z DECYZJE | ECHO-138/142 (jawny stan drzwi, klamka-dźwignia) — drzwi zamknięte w każdym kadrze; ECHO-190 — „bowing, head bow” w negative każdego bloku; ECHO-209/210 — w scenie brak „Wiem.”; ECHO-212 — dotyczy małej Agi, tu głos Kinga; ECHO-189 — `S07-005_v2` z „wu-ha-o”; ECHO-218 i ECHO-219 — sek. 6 i 8 | `autobot/DECYZJE.md` |
| Audio kwestii | **5/5 nagrane** (w tym `S07-002_v2` Kinga i `S07-005_v2` „wu-ha-o”); okna przeliczone z plików; odsłuch WY-03 „wu-ha-o” otwarty (S11-D6) | sek. 5 |
| Efekty i muzyka | brak (klik touchpada, krzesło, dłoń o szybę, ton łącza; muzyka sceny 11 — w `media/muzyka/E01/` brak pliku) | ECHO-174, ECHO-179 |
| Referencje postaci | **komplet w tym wieku:** `AGA_dzis34_*`, `LEKARZ_BERLIN_45_*`, `PAWEL_38_*`, `REZYDENTKA_28_*` (po 7 widoków); ostrzeżenie: `AGA_P3_19_*`, `LEKARZ_…_v1_bez_fartucha` | `media/referencje/postacie/` |
| Referencje miejsc | M13 `glowny` i `widok_E` — są (drzwi uchylone, ekrany z „niebem”, drzwi na `widok_E` sprzeczne z mapą → BZ1–BZ3 i S11-D3); **gabinet lekarza w Berlinie — brak** (S11-D2, tło opisowe); korytarz wieczorem — z `widok_E` (BZ3). Geometria `widok_E` sprzeczna z `glowny` (stół W–E, drzwi na ścianie ekranów) — używany tylko jako referencja materiałów i światła w BZ3 | karta sek. 1, 5 |
| Brief, instrukcja czatu | są; 12 bloków ujęć = 12 ujęć karty, 1 klatka końcowa, 3 obrazy bazowe | brief sek. 5 |
| Plansza klatek | nie istnieje | ECHO-164 Q02, ECHO-187 |

S11-D2 nie jest BLOKADĄ jak P3-D1 w scenie 10: tam brakowało miejsca akcji dla 19 ujęć, a tu chodzi tylko o rozmyte tło kamerki lekarza, opisane w karcie sek. 1 (ciemna ściana, lampka), bez żadnej akcji w tym miejscu.

**Wniosek (z macierzy w sek. 7):** żadna decyzja tej sceny nie blokuje obrazów i żadna nie każe czekać. **TERAZ można generować wszystkie bloki: BZ1–BZ3 i 1–12 (z końcem bloku 9), każdy w wariancie domyślnym z dopiskiem `_DOMYSLNY`.** Żaden blok nie jest wolny od decyzji.

## 3. Zgodność karty z rejestrem błędów i ocenami — znalezione i poprawione (karta A0.3)

| Nr | Co było w karcie | Problem | Poprawka | Źródło |
|---|---|---|---|---|
| Z1 | A0.2: S07-002 „BRAK AUDIO”, S07-005 „do ponownego nagrania” | nieaktualne — są `_v2` | dopisek w A0.2, tabela A0.3 pkt 7 | `DOGRANIA_sc7_sc8_runda1.md`; B-199 |
| Z2 | okna ust sek. 4 (4 z 5 rozbieżności > 40 ms; UJ12-03 0,4 s z planu) | ECHO-180 | okna z pomiaru plików (A0.3 pkt 7), w sek. 4 dopisek „NIEAKTUALNE” | B-197; `AUDYT_czasow_dialogow_E01.md` sek. 4 |
| Z3 | sek. 3: UJ12-10 drzwi „lewa krawędź, jeśli w kadrze” vs mapa sek. 1 (drzwi w ścianie W) | widok na E nie może pokazać drzwi z ściany W; `widok_E` ma drzwi przy szybie | S11-D3 (domyślnie wg mapy) | G-09, G-14 |
| Z4 | brak liczby osób na klatce startowej, ekrany liczone razem z salą | ryzyko „EXACTLY N” błędnie policzonego | tabela A0.3 pkt 3 | K-03; B-006…B-008 |
| Z5 | brak zapisu ust na klatkach lekarza i Pawła | ryzyko otwartych ust | A0.3 pkt 5 | B-113, K-17 |
| Z6 | rekwizyty bez liczb (laptop, zegar, kafelki) | ECHO-182 | A0.3 pkt 4 | K-25 |
| Z7 | kafelki: tylko zakaz „nikt jak Aga” | sobowtór w sc. 7–8 | A0.3 pkt 3 + opis kafelków w briefie | `OCENA_KLATEK_sc7_sc8_r1.md` F2 (UJ9-03); B-182 |
| Z8 | ścieżka lokalna planszy w nagłówku karty | ścieżka spoza repo | usunięta | `OCENA_PRZYGOTOWANIE_sc9_T7_r1.md` N4 |

Fabuła, akcja, kwestie, kolejność i długości ujęć — bez zmian.

## 4. Lista ujęć (12 klipów, 79 s) i gotowość do klatek

Tryb: **S** — jedna klatka startowa; **K** — klatka startowa i końcowa. „Osoby” = fizycznie w kadrze na klatce startowej.

| Blok | Ujęcie | Treść | Tryb | Klip [s] | Kwestia (plik) | Osoby | Gotowość / zależność |
|---|---|---|---|---|---|---|---|
| BZ1 | — | sala, rozmowa na ekranach | baza | — | — | 0 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1, S11-D2 |
| BZ2 | — | sala, ekrany wygaszone | baza | — | — | 0 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1 |
| BZ3 | — | korytarz przez szybę | baza | — | — | 0 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1 |
| 1 | UJ12-01 | Aga czeka na rozmowie | S | 4 | — | 1 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1, S11-D2 |
| 2 | UJ12-02 | lekarz: „Śmiertelność…” | S | 11 | S07-001 | 1 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D2 |
| 3 | UJ12-03 | Aga: „Mechanizm?” | S | 4 | S07-002_v2 | 1 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1 |
| 4 | UJ12-04/05 | lekarz: „Chromosom Y…” | S | 15 | S07-003 | 1 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D2 |
| 5 | UJ12-06 | cisza na połączeniu | S | 4 | — | 1 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1, S11-D2 |
| 6 | UJ12-07 | Aga: „Ktoś to zaprojektował.” | S | 5 | S07-004 | 1 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1 |
| 7 | UJ12-08 | lekarz: „Mechanizm wyklucza…” | S | 10 | S07-005_v2 | 1 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D2, S11-D4 |
| 8 | UJ12-09 | kiwa głową, rozłącza | S | 4 | — | 1 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1 |
| 9 | UJ12-10 | wstaje, idzie do szyby | K | 6 | — | 3 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1, S11-D3 |
| 10 | UJ12-11 | POV: Paweł i rezydentka | S | 5 | — | 2 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1 |
| 11 | UJ12-12 | dłoń na szybie (insert) | S | 5 | — | 0 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1 |
| 12 | UJ12-13 | twarz Agi przy szybie | S | 6 | — | 1 | TERAZ, `_DOMYSLNY` — ZALEŻNE OD S11-D1 |

Liczba ujęć: 12 (= karta sek. 4 i 6). Prompty klatek startowych w briefie: 12; końcowych: 1; obrazy bazowe: 3.

## 5. Audio — kwestie i okna (pomiar 2026-12-09, nic nie nagrywano)

Pomiar: ffprobe (długość), dekodowanie mono 48 kHz, szczyt w ramkach 10 ms, mowa = ≥ 3 ramki > −35 dBFS, przerwy < 0,2 s scalone; kontrolnie `silencedetect` −35 i −40 dB, d = 0,2 s. Koniec mowy i początek pauzy wewnątrz kwestii = późniejszy z dwóch pomiarów (runda 2, ocena r1 U3; runda 3, ocena r2 N5: granica pauzy przed „Nikt…” w S07-003 = 10,01 s wg −35 dB (−40 dB: 10,05), nie 9,88; w klipie 11,41–11,82; tą samą regułą poprawione początki pauz w S07-001, S07-003 i S07-005_v2, karta A0.3 pkt 7). Okna ust się nie zmieniają: w S07-001 i S07-003 `silencedetect` −35 dB wykrywa wybrzmienie do 6,97 i 12,40 s (−40 dB: 6,98 i 12,42), więc okna kończą się przy 8,41 i 13,80 s. Głosy: lekarz = Liam, Aga = Kinga (`DOGRANIA_sc7_sc8_runda1.md` sek. 1).

**Aktualizacja ECHO-213, data 2026-12-09:** okna ust „było → jest” wg zaakceptowanej ścieżki `media/audio_scen/E01/E01_SCENA11_dialog_os_v2.json` (karta `KARTY_UJEC_scena7.md` A0.4); montaż sceny **71,125 s** (generowanie 79 s bez zmian).

| ID | Postać | Tekst (= scenariusz) | Plik | Mowa w pliku [s] | Okno ust w klipie | Stan |
|---|---|---|---|---|---|---|
| S07-001 | Lekarz | „Śmiertelność wynosi już kilkadziesiąt procent wśród hospitalizowanych. Samo leczenie objawowe nie daje efektów.” | `E01-S07-001.mp3` | 0,06–6,97 (6,91) | 1,50–8,41 → **1,50–8,45** (ECHO-213) | jest |
| S07-002 | Aga | „Mechanizm?” | `E01-S07-002_v2.mp3` | 0,19–1,24 (1,05) | 1,50–2,55 → **1,50–2,64** (ECHO-213) | jest (Q25 załatwione); dłuższe niż cel 0,40 s — Aga czeka od 2,55 s |
| S07-003 | Lekarz | „Chromosom Y. … Nikt nie ewoluuje z taką precyzją.” | `E01-S07-003.mp3` | 0,10–12,40 (12,30) | 1,50–13,80 → **1,50–13,92** (ECHO-213) | jest |
| S07-004 | Aga | „Ktoś to zaprojektował.” | `E01-S07-004.mp3` | 0,18–1,57 (1,39) | 1,50–2,89 → **1,50–3,03** (ECHO-213) | jest |
| S07-005 | Lekarz | „Mechanizm wyklucza ewolucję naturalną. WHO i Interpol prowadzą śledztwo.” | `E01-S07-005_v2.mp3` | 0,11–5,52 (5,41) | 1,50–6,91 → **1,50–6,92** (ECHO-213) | jest; **odsłuch „wu-ha-o” (WY-03) — S11-D6** |

**Brakujące nagrania kwestii: brak.** Nie używać: `E01-S07-005.mp3` (WHO literowo, ECHO-189), plik 047 (głos Dąbrowskiego, B-199), pliki `_proba1`. Brakujące dźwięki nie-mowy: klik touchpada (UJ12-09 ok. 1,4 s), krzesło na kółkach (UJ12-10 0,8–1,8 s), dotyk dłoni o szkło (UJ12-12 ok. 2,8 s), ton łącza, tło oddziału; muzyka sceny 11 — brak pliku (najpierw przegląd `media/muzyka/E01/`, ECHO-174). Każda kwestia mieści się w klipie z zapasem ≥ 1,2 s (najmniej UJ12-04/05: 1,20 s). **Ryzyko (ocena r2 N4):** zapas 1,20 s w UJ12-04/05 jest najmniejszy w scenie, a karta nie ma reguły minimalnego zapasu po mowie. Jeśli wideo wydłuży wybrzmienie albo montaż przesunie start mowy, końcówka „…z taką precyzją.” może dojść do cięcia. Odnotowane bez zmiany reguł. Tempo (ECHO-172/176): odpowiedzi ≤ 1,0 s po poprzedniej kwestii w montażu; „Cisza na połączeniu” (UJ12-06) i fragmenty bez dialogu (UJ12-09…13) zapisane w scenariuszu — nie skracamy.

## 6. Ryzyka

| Nr | Ryzyko | Skutek | Zapobieganie | Źródło |
|---|---|---|---|---|
| R1 | kolor ścian/światło inne niż M13 (szare, ciepłe, równe) | skok światła między ujęciami | prompt „dark navy … exactly the colour of the attached room image”; negative „grey walls, warm golden light” | `OCENA_KLATEK_sc7_sc8_r1.md` UJ8-01 F1 |
| R2 | sobowtór: druga Aga na kafelku, ktoś jak Paweł w korytarzu, twarz w odbiciu szyby | odrzucenie klatki | opis kafelków; korytarz pusty poza blokami 9–10; negative „reflection of a face in the glass, look-alike person” | B-006, B-182; karta sek. 0 |
| R3 | drzwi otwarte albo dodatkowe drzwi przy szybie | błąd ciągłości | drzwi zamknięte w każdym prompcie sali; S11-D3 | ECHO-138/142 (zasada); karta sek. 0 |
| R4 | napisy i interfejs na ekranach, laptopie, zegarze | nieczytelny tekst | „text, user interface, readable clock numerals” w negative | K-13; karta sek. 0 |
| R5 | lekarz patrzy w bok / Aga patrzy w kamerę | zła oś | lekarz: „looks straight into the lens”, bez „looking at camera” w negative; Aga: „looking at camera” w negative | karta sek. 1 „Oś akcji” |
| R6 | UJ12-10: przenikanie przez krzesło/stół, droga przez meble | odrzucenie klipu | tryb klatek, wolna przerwa 1 m i pas 1 m w prompcie; kontrola co 0,25 s | S2-L; G-10, G-12 |
| R7 | bloki 3/6/8 i 1/5 zrobione jako ten sam kadr | brak różnicy planu | plan i kąt zapisane w prompcie | `OCENA_KLATEK_sc7_sc8_r1.md` UJ9-03 V-04 |
| R8 | ukłon lekarza przy kończeniu rozmowy | odrzucenie klipu | „bowing, head bow” w negative | ECHO-190, B-193 |
| R9 | „wu-ha-o” brzmi jak „łu-ha-o” | ponowne nagranie i przeliczenie okna UJ12-08 | odsłuch WY-03 przed wideo (S11-D6) | B-207, ECHO-189 |
| R10 | czat przypisze sobie akceptację | klatka bez kontroli trafi do wideo | ECHO-219 w instrukcji i briefie | ECHO-217 KOREKTA, ECHO-219 |

## 7. Decyzje do właściciela i macierz blok × decyzja

Te same numery, warianty domyślne i ta sama macierz co w briefie (nagłówki bloków, sek. 6), karcie (A0.3 pkt 9) i instrukcji czatu (krok 5); macierz policzona skryptem z treści promptów briefu. Bez decyzji: wariant domyślny, plik `_DOMYSLNY` (brak BLOKADY i brak „czekać”).

| Blok | Zależność |
|---|---|
| BZ1 | ZALEŻNE OD S11-D1, S11-D2 |
| BZ2 | ZALEŻNE OD S11-D1 |
| BZ3 | ZALEŻNE OD S11-D1 |
| 1 | ZALEŻNE OD S11-D1, S11-D2 |
| 2 | ZALEŻNE OD S11-D2 |
| 3 | ZALEŻNE OD S11-D1 |
| 4 | ZALEŻNE OD S11-D2 |
| 5 | ZALEŻNE OD S11-D1, S11-D2 |
| 6 | ZALEŻNE OD S11-D1 |
| 7 | ZALEŻNE OD S11-D2, S11-D4 |
| 8 | ZALEŻNE OD S11-D1 |
| 9 | ZALEŻNE OD S11-D1, S11-D3 |
| 10 | ZALEŻNE OD S11-D1 |
| 11 | ZALEŻNE OD S11-D1 |
| 12 | ZALEŻNE OD S11-D1 |

1. **S11-D1 — barwa sceny (RZ-05):** A chłodna (domyślnie; BEAT L17, A05 KL-04c, M13); B ciepła, złocista (NOTA L24) — nowa wersja M13 i 12 obrazów sali.
2. **S11-D2 — tło gabinetu lekarza:** A ciemny, nieostry gabinet z ciepłą lampką (domyślnie, karta sek. 1); B jasny szpitalny pokój lekarski; C inne.
3. **S11-D3 — drzwi w widoku na wschód:** A jedne drzwi w ścianie W, poza kadrem widoków na E (domyślnie, mapa karty); B drzwi przy szybie jak na `widok_E` (zmiana geografii).
4. **S11-D4 — Q-08, kadr UJ12-08:** A lekarz (domyślnie, karta); B twarz Agi słuchającej, lekarz z offu (zmiana kadru i akcji).
5. **S11-D5 — Q-09 / Q-06:** A bez śmiechu Pawła, myśl niewypowiedziana (domyślnie); B śmiech / szept z offu. Tylko wideo i audio.
6. **S11-D6 — „wu-ha-o” w `S07-005_v2`:** A przyjąć; B nagrać ponownie. Tylko audio.

## 8. Koszt i ECHO-218

- **Wideo:** 12 klipów, suma 79 s × 0,0675 USD/s (Seedance 480p) = **5,33 USD** (z zapasem 20–30 % ≈ 6,40–6,93 USD) — tylko za zgodą z kwotą (ECHO-201/202). Wiersze: UJ12-01 4, -02 11, -03 4, -04/05 15, -06 4, -07 5, -08 10, -09 4, -10 6, -11 5, -12 5, -13 6 s. Aktualizacja ECHO-213, data 2026-12-09: długość montażu wg ścieżki `E01_SCENA11_dialog_v2.flac` = **71,125 s**.
- **Obrazy:** 16 (3 bazowe + 12 startowych + 1 końcowa) przez czat GPT (opłacone z góry, ECHO-141) albo przez sesję Claude po odblokowaniu GPT (ECHO-220; koszt do potwierdzenia przy pierwszym użyciu).
- **Audio:** 0 (komplet kwestii); ewentualnie S07-005 ponownie (S11-D6 B) — kilkadziesiąt kredytów.
- **ECHO-218:** pierwsze klipy wideo tej sceny mogą być też testem dźwięku natywnego Seedance — generowane z dźwiękiem natywnym i **bez zakazu muzyki i mowy** w poleceniu; właściciel słucha wersji z samym dźwiękiem Seedance, decyzja A/B/C po odsłuchu. Koszt klipu z dźwiękiem = bez dźwięku. Zapisy „bez muzyki” w karcie dotyczą klipów docelowych.

## 9. Następne kroki

1. Klatki wg briefu (czat GPT albo sesja Claude), wszystkie `_DOMYSLNY`, w kolejności z briefu sek. 0 pkt 2.
2. Wewnętrzna weryfikacja (Evaluator → Final Control, ECHO-215/219), uwagi w `REJESTR_UWAG_WIDEO_DO_KLATEK.md`.
3. Decyzje S11-D1…D6 (krótkie odpowiedzi A/B); odsłuch WY-03.
4. Plansza klatek z werdyktami → „tak” właściciela → wideo po jednym ujęciu, z kwotą.
