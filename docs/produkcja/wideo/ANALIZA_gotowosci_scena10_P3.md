# E01 — Analiza gotowości: scena 10 (dawny blok P3, „Zdrada”), UJ11

Temat: PRZYGOTOWANIE-sc10-P3, 2026-12-09. Wyzwalacz (właściciel): „Zajmij się aktualizacjami i dokładnymi opisami kolejnych
dwóch scen oraz paczką zdjęć, ujęć do tych kolejnych dwóch scen.” Ten dokument obejmuje scenę 10; scenę 9 i wstawkę T−7
opracowuje osobny temat. Nic nie generowano, koszt 0 (grafika i wideo wstrzymane: ECHO-201, ECHO-202). Obowiązująca karta:
`docs/produkcja/wideo/KARTY_UJEC_P3.md` (sek. A0 nadrzędna, w tym nowe A0.3 i A0.4). Brief klatek:
`docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md`; instrukcja dla czatu: `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc10.md`.

## 1. Dlaczego ta sekwencja jest następna

- Kolejność filmu (`docs/produkcja/NUMERACJA_SCEN_E01.md`): … 7 (P2), 8 (dawna 6), **9** (dawna 8, Vera, Oslo), wstawka
  T−7, **10 = blok P3**, 11 (dawna 7) …
- Sceny 7–8 mają brief i pierwsze klatki z zewnętrznego czatu (`media/grafika_wyniki/E01_sc7_sc8/`); kolejne dwie sceny to 9 i 10
  (ECHO-157: „następna” = następna pozycja w filmie, łącznie z blokami przeszłości).
- Scenariusz: SCENA 10 [dawniej: blok P3], „VERA MA OKOŁO 49 LAT”, napis „WARSAW. 15 YEARS AGO”.

## 2. Stan gotowości w skrócie

| Element | Stan | Źródło |
|---|---|---|
| Karta ujęć (45 klipów, 255 s) | jest; **aktualizacja ECHO-213, data 2026-12-09:** okna ust i montaż wg zaakceptowanej ścieżki — karta A0.5 (montaż 201,625 s); A0 uzupełniona o A0.3 (okna z plików) i A0.4 (drzwi, liczby osób, usta, rekwizyty, zakazy); kopia sprzed zmian w `docs/produkcja/wideo/_kopie_przed_PRZYGOTOWANIE-sc10-P3/` | `KARTY_UJEC_P3.md` |
| Zgodność kart ze scenariuszem po ECHO-209/210 | **zgodne** — 25 kwestii kart = 25 kwestii scenariusza; „Wiem o Kaśce.” i „To ja wiem.” niosą treść (ECHO-209 wymienia „Wiem o Kaśce” jako wyjątek); ECHO-210 dotyczy E03 | scenariusz SCENA 10; ECHO-209, -210 |
| Audio kwestii | 23 z 25. P3-003 i P3-004 nagrane ponownie właściwymi głosami (`_v2`). **Brak P3-015 „Tak.” i P3-022 „Co?”** (język, Q-05) | `media/elevenlabs_nowe/E01/`; `DOGRANIA_sc7_sc8_runda1.md` |
| Referencje postaci | **są w tym wieku:** `VERA_P3_49_*`, `AGA_P3_19_*`, `DABROWSKI_P3_55_*`, `DOKTORANTKA_P3_27_*` (po 7 widoków) | `media/referencje/postacie/`; R01 6.5.4, 6.7.2, 6.21.1 |
| Referencje miejsc | korytarz M03 i gabinet Marka M04 — są (+ zaakceptowane klatki sceny 5); kuchnia M10 — jest, widoki niespójne, potrzebne warianty wieczór/noc (K1–K3); **gabinet Very — BRAK** | `media/referencje/miejsca/`; karta sek. 1, 5 |
| Muzyka | wersja robocza `media/muzyka/E01/E01_M_scena10_TM02w3_przeszlosc_v1.mp3` | karta A0.2 |
| Napis | „WARSAW. 15 YEARS AGO”, montaż `narzedzia/napis_czasu.sh` | ECHO-151, -152 |
| Plansza klatek | nie istnieje | ECHO-164 Q02, ECHO-187 |

**Wiek postaci (sprawdzony):** scenariusz — Vera ok. 49, Aga 19, doktorantka ok. 27; Dąbrowski ok. 55 = 30 (scena 5) + 25 lat
(R01, A03 RZ-08). Referencje P3 mają dokładnie te wieki i zostały zrobione z twarzy dzisiejszej Very (64), dzisiejszej Agi (34)
i Dąbrowskiego z P1 (30) — pole `reference_ids` w `.meta.json` — więc tożsamość jest ciągła. **`AGA_P3_19_*` to referencja do tej
sceny** (R01 6.7.2: „19 l. (Blok P3)”). Decyzja D2 (wiek małej Agi w scenie 7) tej sceny nie blokuje: przy 4–5 latach w scenie 7
(29 lat temu) Aga ma tu 18–19 lat, zgodnie ze scenariuszem; gdyby D2 przyjęła 6–7 lat, wyszłoby 20–21 — wtedy do sprawdzenia.

**Wniosek (runda 2, z macierzy blok × decyzja w sek. 8):** żaden blok nie jest wolny od decyzji. **Bloki 1–4** (UJ11-01…04:
korytarz, szpara) zależą od P3-D3, P3-D4, P3-D5, P3-D6 — bez decyzji czat robi wariant domyślny i oznacza plik `_DOMYSLNY`.
**Kuchnia** (K1–K3, UJ11-05…25, 22 ujęcia) — prompty gotowe, czekają na decyzję P3-D2 (ciągłość kuchni ze sceną 7); zależą też
od P3-D11 (wszystkie), P3-D5, P3-D6, P3-D13. **Gabinet Very** (BV1–BV4, UJ11-26…44, 19 ujęć) — **BLOKADA**: brak referencji
lokacji (P3-D1); zależą też od P3-D12 (wszystkie), P3-D5, P3-D14.

## 3. Zgodność karty z rejestrem błędów i checklistami — znalezione i poprawione

| Nr | Co było w karcie | Problem | Poprawka (karta A0.4) | Źródło |
|---|---|---|---|---|
| Z1 | drzwi korytarza: „klamka przy LEWEJ, zawiasy po prawej … zgodnie z kartą P1”; „tablica korkowa na jednych drzwiach” | sprzeczne z zaakceptowaną sceną 5 | zawiasy po LEWEJ, klamka-dźwignia po PRAWEJ, szybka matowa, bez tablic | ECHO-138, ECHO-142; G-03, G-04 |
| Z2 | UJ11-02: skrzydło drzwi w PRAWYCH 55 % kadru | wynik złej strony zawiasów | skrzydło w LEWYCH 55 %, widok przez szparę z prawej | jw. |
| Z3 | „drugie drzwi po prawej” | trzy różne źródła | do decyzji P3-D3, domyślnie jak karta | karta P1; ECHO-142; A05 SL-UW-02 |
| Z4 | UJ11-05: „EXACTLY TWO people” | na klatce startowej Agi jeszcze nie ma | klatka startowa: 1 osoba | K-03; ocena briefu sc. 7–8 r1 U3 |
| Z5 | brak zapisu stanu ust na klatkach | ryzyko otwartych ust (UJ11-02 szept, UJ11-21) | usta zamknięte na każdej klatce | B-113, K-17 |
| Z6 | rekwizyty bez liczb (ścierka, podstawka, ramki „kilka”) | ECHO-182 | liczby wprost; ramki — P3-D12; ścierka po UJ11-08b — P3-D13 | ECHO-182; K-25 |
| Z7 | lodówka na `widok_W` na ścianie W | łamie mapę sek. 1 | w ujęciach nocnych od wschodu lodówki nie ma w kadrze | G-09, G-14 |
| Z8 | kuchnia sc. 7 (brief: lustro, 3 krzesła, kuchenka elektryczna) vs sc. 10 (karta: bez lustra, 4 krzesła, gaz) | ta sama kuchnia w dwóch scenach | do decyzji P3-D2 i P3-D11 (runda 2: domyślnie kuchenka elektryczna jak w sc. 7–8) | brief sc. 7–8 D5; G-09 |
| Z9 | okna ust z sek. 4 (16 z 25 rozbieżności > 40 ms) i stare pliki Q25 | ECHO-180 | tabela A0.3 z pomiaru plików, w tym `_v2` | `AUDYT_czasow_dialogow_E01.md` sek. 4; B-197, B-199 |
| Z10 | ukłony | ECHO-190 | „no head bow” przy wejściach/wyjściach (UJ11-05, -23, -28, -35, -42) | B-193, KK-01; ocena sc. 7–8 r1 U2 |
| Z11 | referencje innego wieku | ryzyko zmiany twarzy | lista zakazanych referencji w A0.4 pkt 7 i w briefie sek. 3 | ECHO-155; ocena sc. 7–8 r2 N1 |

Fabuła, kwestie, kolejność i długości ujęć — bez zmian.

## 4. Lista ujęć (45 klipów, 255 s) i gotowość do klatek

Tryb: **S** — jedna klatka startowa; **K** — klatka startowa i końcowa (obie do akceptacji). „Osoby” = na klatce startowej.

| Ujęcie | Treść | Tryb | Klip [s] | Kwestia | Osoby | Gotowe do klatek? |
|---|---|---|---|---|---|---|
| UJ11-01 | korytarz, Vera idzie z teczką | S | 5 | — | 1 | wariant domyślny, plik `_DOMYSLNY` (decyzje: P3-D3, P3-D5) |
| UJ11-02 | przez szparę: Marek i doktorantka | S | 5 | — | 2 | wariant domyślny, plik `_DOMYSLNY` (decyzje: P3-D4, P3-D6) |
| UJ11-03 | twarz Very | S | 5 | — | 1 | wariant domyślny, plik `_DOMYSLNY` (decyzje: P3-D3, P3-D5) |
| UJ11-04 | Vera idzie dalej | S | 4 | — | 1 | wariant domyślny, plik `_DOMYSLNY` (decyzje: P3-D3, P3-D5) |
| UJ11-05 | Aga wraca (wieczór) | S | 6 | — | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11) |
| UJ11-06 | „Mamo, jest coś do jedzenia?…” | S | 7 | P3-001 | 2 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11) |
| UJ11-07 | „Zupa w garnku. Podgrzej.” | S | 7 | P3-002 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11) |
| UJ11-08a | Aga podgrzewa zupę | S | 6 | — | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D11) |
| UJ11-08b | przenosi garnek, siada | K | 7 | — | 2 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11, P3-D13) |
| UJ11-09 | „Wszystko dobrze?” | S | 4 | P3-003_v2 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D11) |
| UJ11-10 | „Tak.” | S | 5 | P3-004_v2 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11) |
| UJ11-11 | „Tata dzwonił…” | S | 7 | P3-005 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D11, P3-D13) |
| UJ11-12 | „Idź, jeśli chcesz.” | S | 6 | P3-006 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11) |
| UJ11-13 | „Mamo.” | S | 5 | P3-007 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D11) |
| UJ11-14 | „Aga. Zjedz zupę.” | S | 5 | P3-008 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11) |
| UJ11-15 | Aga je, Vera nie pije | S | 6 | — | 2 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11, P3-D13) |
| UJ11-16 | kuchnia nocą, cisza | S | 4 | — | 2 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D6, P3-D11) |
| UJ11-17 | „Wiem o Kaśce.” | S | 5 | P3-009 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11) |
| UJ11-18 | „Vera —” | S | 7 | P3-010 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D6, P3-D11) |
| UJ11-19 | „Nie chcę wyjaśnień…” | S | 8 | P3-011 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11) |
| UJ11-20 | Marek odwraca się | S | 4 | — | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D6, P3-D11) |
| UJ11-21 | „Nie wiem.” | S | 7 | P3-012 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D6, P3-D11) |
| UJ11-22 | Vera kiwa głową | S | 4 | — | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11) |
| UJ11-23 | „To ja wiem.”, wychodzi | S | 7 | P3-013 | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D5, P3-D11) |
| UJ11-24 | Marek przy zlewie | S | 4 | — | 1 | czeka na P3-D2 (decyzje: P3-D2, P3-D6, P3-D11) |
| UJ11-25 | Warszawa za oknem | S | 4 | — | 0 | czeka na P3-D2 (decyzje: P3-D2, P3-D11) |
| UJ11-26 | gabinet Very, pakowanie | S | 5 | — | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |
| UJ11-27 | dłonie: zdjęcie do pudła | S | 4 | — | 1 (dłonie) | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12, P3-D14) |
| UJ11-28 | Aga w drzwiach | S | 4 | — | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D12) |
| UJ11-29 | „Naprawdę wyjeżdżasz.” | S | 6 | P3-014 | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D12) |
| UJ11-30 | „Tak.” | S | 5 | P3-015 **brak** | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |
| UJ11-31 | „Do Norwegii.” | S | 5 | P3-016 | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D12) |
| UJ11-32 | „Jest projekt w Oslo…” | S | 7 | P3-017 | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |
| UJ11-33 | „To nie dlatego.” | S | 5 | P3-018 | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D12) |
| UJ11-34 | „Nie tylko dlatego.” | S | 5 | P3-019 | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |
| UJ11-35 | Aga podchodzi i siada | K | 6 | — | 2 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |
| UJ11-36 | „Nie musisz uciekać…” | S | 12 | P3-020 | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D12) |
| UJ11-37 | „Aga.” | S | 5 | P3-021 | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |
| UJ11-38 | „Co?” | S | 5 | P3-022 **brak** | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D12) |
| UJ11-39 | „Muszę wyjechać…” | S | 10 | P3-023 | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |
| UJ11-40 | Aga patrzy na matkę | S | 4 | — | 2 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |
| UJ11-41 | „Wrócisz?” | S | 6 | P3-024 | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D12) |
| UJ11-42 | „Zadzwonię, kiedy dojadę.” | S | 7 | P3-025 | 1 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |
| UJ11-43 | cisza | S | 4 | — | 2 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |
| UJ11-44 | Vera pakuje, Aga patrzy | S | 6 | — | 2 | **BLOKADA P3-D1** (decyzje: P3-D1, P3-D5, P3-D12) |

Liczba ujęć: 45 (identyczna z kartą sek. 4 i 6). Liczba promptów klatek startowych w briefie: 45; końcowych: 2.

## 5. Audio — lista kwestii (nic nie nagrywano)

Głosy wg `media/elevenlabs_nowe/spec_tts_E01_brakujace.json` i `docs/produkcja/audio/DOGRANIA_sc7_sc8_runda1.md` sek. 1:
**Vera = Luiza** („Crisp, Rich and Expressive”), **Aga (19) = Kinga** („Warm & Energetic”, głos dorosłej Agi — właściwy dla 19 lat;
ECHO-207/212 dotyczą wyłącznie małej Agi), **Dąbrowski = Matt** („Deep & Calm”). Pomiar: −35 dBFS, ramki 10 ms (jak audyt).

| ID | Postać | Tekst (scenariusz = spec) | Plik | Mowa [s] | Stan |
|---|---|---|---|---|---|
| P3-001 | Aga | „Mamo, jest coś do jedzenia? Byłam na wykładzie do ósmej.” | `E01-P3-001.mp3` | 3,74 | jest; mowa do końca pliku — odsłuch (B-128) |
| P3-002 | Vera | „Zupa w garnku. Podgrzej.” | `E01-P3-002.mp3` | 1,97 | jest |
| P3-003 | Aga | „Wszystko dobrze?” | `E01-P3-003_v2.mp3` | 0,99 | jest (Q25 załatwione, ECHO-204) |
| P3-004 | Vera | „Tak.” | `E01-P3-004_v2.mp3` | 0,49 | jest (Q25 załatwione) |
| P3-005 | Aga | „Tata dzwonił. Pyta, czy przyjdę w sobotę na obiad.” | `E01-P3-005.mp3` | 3,13 | jest |
| P3-006 | Vera | „Idź, jeśli chcesz.” | `E01-P3-006.mp3` | 1,47 | jest |
| P3-007 | Aga | „Mamo.” | `E01-P3-007.mp3` | 0,51 | jest; do końca pliku (B-128) |
| P3-008 | Vera | „Aga. Zjedz zupę.” | `E01-P3-008.mp3` | 1,74 | jest; do końca pliku (B-128) |
| P3-009 | Vera | „Wiem o Kaśce.” | `E01-P3-009.mp3` | 0,99 | jest; do końca pliku (B-128); zostaje mimo ECHO-209 (treść) |
| P3-010 | Dąbrowski | „Vera --” | `E01-P3-010.mp3` | 0,70 | jest; wymowa „Wera” do odsłuchu (por. P2-012 STT „Wiera”) |
| P3-011 | Vera | „Nie chcę wyjaśnień. Chcę wiedzieć, czy to już koniec.” | `E01-P3-011.mp3` | 3,52 | jest |
| P3-012 | Dąbrowski | „Nie wiem.” | było `E01-P3-012.mp3` → jest `E01-P3-012_v4.mp3` (aktualizacja ECHO-213, data 2026-12-09) | było 1,99 → jest 0,60 (okno UJ11-21 było 2,50–3,10 → jest 2,50–3,30 wg sygnału ścieżki v3, aktualizacja ECHO-213 r2) | jest; było: pauza 0,73 s między słowami — odsłuch → `_v4` zastępuje stary plik |
| P3-013 | Vera | „To ja wiem.” | `E01-P3-013.mp3` | 0,64 | jest; zostaje (odpowiedź z treścią na „Nie wiem.”) |
| P3-014 | Aga | „Naprawdę wyjeżdżasz.” | `E01-P3-014.mp3` | 1,33 | jest po polsku; scenariusz zgodny (ECHO-319, było: po norwesku, Q-05) |
| P3-015 | Vera | „Tak.” | — | — | **BRAK** (Q-05, język) |
| P3-016 | Aga | „Do Norwegii.” | `E01-P3-016.mp3` | 0,89 | jest po polsku (Q-05) |
| P3-017 | Vera | „Jest projekt w Oslo. Dostałam finansowanie.” | `E01-P3-017.mp3` | 2,92 | jest po polsku (Q-05) |
| P3-018 | Aga | „To nie dlatego.” | `E01-P3-018.mp3` | 0,91 | jest po polsku (Q-05) |
| P3-019 | Vera | „Nie tylko dlatego.” | `E01-P3-019.mp3` | 1,13 | jest po polsku (Q-05) |
| P3-020 | Aga | „Nie musisz uciekać. To ty powinnaś zostać. On powinien wyjść.” | `E01-P3-020.mp3` | 4,22 | jest po polsku (Q-05) |
| P3-021 | Vera | „Aga.” | `E01-P3-021.mp3` | 0,51 | jest; do końca pliku (B-128) |
| P3-022 | Aga | „Co?” | — | — | **BRAK** (Q-05, język) |
| P3-023 | Vera | „Muszę wyjechać. To było moje. Ten projekt, ta praca. Muszę to zrobić sama, bez -- bez tego wszystkiego.” | `E01-P3-023.mp3` | 7,47 | jest po polsku (Q-05) |
| P3-024 | Aga | „Wrócisz?” | `E01-P3-024.mp3` | 0,70 | jest po polsku (Q-05) |
| P3-025 | Vera | „Zadzwonię, kiedy dojadę.” | `E01-P3-025.mp3` | 1,65 | jest; do końca pliku (B-128) |

Teksty plików zgodne z aktualnym scenariuszem (porównanie z polem `text` spec). Skrótów w tej scenie nie ma (ECHO-189 nie dotyczy).
Do nagrania po decyzji Q-05: P3-015 (Luiza), P3-022 (Kinga); wariant norweski odpadł (ECHO-319: gabinet po polsku, bez napisów), więc P3-014…025 zostają.
Odsłuch (bez kosztu): P3-001, -007, -008, -009, -021, -025 (mowa do końca pliku), P3-010 (wymowa imienia), P3-012 (pauza; aktualizacja ECHO-213, data 2026-12-09: zastąpione plikiem `E01-P3-012_v4.mp3`).

## 6. Ryzyka

| Nr | Ryzyko | Skutek | Zapobieganie | Źródło |
|---|---|---|---|---|
| R1 | brak referencji gabinetu Very | 19 ujęć bez spójnego miejsca | P3-D1; obrazy BV1–BV4 dopiero po zgodzie | karta sek. 5 pkt 3 |
| R2 | dwie wersje tej samej kuchni (sc. 7 i 10) | widz widzi inną kuchnię | P3-D2 przed blokami kuchni | brief sc. 7–8 D5 |
| R3 | drzwi korytarza inne niż w scenie 5 | błąd ciągłości | A0.4 pkt 1; klatka `UJ3-01_start_v3` jako wzór | ECHO-142; G-04 |
| R4 | Vera i doktorantka — dwie blondynki | zdublowana postać | nigdy w jednym kadrze; UJ11-02 bez Very | karta sek. 7 pkt 3 |
| R5 | twarze z referencji innego wieku | Vera 35/64, Aga 34 zamiast 49/19 | lista zakazanych referencji | ECHO-155 |
| R6 | ruch i siadanie (UJ11-05, -08a, -08b, -23, -35) | przenikanie przez meble | tryb klatek tam, gdzie karta; wolna droga w poleceniu | S2-L; G-10, G-12 |
| R7 | krzesełko dziecięce z referencji M10 | błąd epoki (Aga 19) | K1–K3 bez krzesełka; negative | karta sek. 1 |
| R8 | ukłon przy wejściu/wyjściu | odrzucenie klipu | „no head bow” | ECHO-190; B-193 |
| R9 | tekst na grzbietach książek, kartkach, szyldach za oknem | nieczytelne napisy | „no text”; negative | K-13 |
| R10 | brak audio P3-015, P3-022 i język gabinetu | UJ11-30, -38 bez dźwięku; [ECHO-319: zamknięte — scenariusz po polsku, nagrania zgodne] | Q-05; klatki nie zależą od audio | B-123, B-199 |

## 7. Koszt (bez zmian względem karty)

Wideo: 45 klipów, 255 s × 0,0675 USD ≈ **17,21 USD** (z zapasem 20–30 % ≈ 20,7–22,4 USD) — tylko za zgodą z kwotą. Obrazy przez
zewnętrzny czat (opłacone z góry, ECHO-141/201). **Aktualizacja ECHO-213, data 2026-12-09:** długość montażu wg zaakceptowanej ścieżki `E01_SCENA10_dialog_v3.flac` = **201,625 s** (generowanie bez zmian 255 s; in–out klipów w karcie A0.5). Audio: P3-015 i P3-022 ok. 2 × 15–20 kredytów (przelicznik ok. 0,5 kredytu na
znak, analiza sc. 7 sek. 9), po decyzji Q-05.

## 8. Decyzje do właściciela („DO DECYZJI”, z wariantem domyślnym)

Te same numery, warianty domyślne i ta sama macierz co w briefie (nagłówki bloków, sek. 6), karcie (A0.4 pkt 10) i instrukcji
czatu (krok 5). **P3-D8…P3-D10 są nieużywane** (luka w numeracji); numery P3-D… są niezależne od D… briefu sc. 7–8. Bez decyzji:
P3-D1 — nie generować; P3-D2 — czekać; pozostałe — wariant domyślny, plik `_DOMYSLNY`.

**Macierz blok × decyzja (z treści promptów briefu):**

| Bloki briefu (ujęcia) | Decyzje |
|---|---|
| K1–K3 | P3-D2, P3-D11 |
| BV1–BV4 | P3-D1, P3-D12 |
| 1, 3, 4 (UJ11-01, -03, -04) | P3-D3, P3-D5 |
| 2 (UJ11-02) | P3-D4, P3-D6 |
| 5–26 (UJ11-05…25) | P3-D2, P3-D11; dodatkowo P3-D5: 5, 6, 7, 9, 11, 13, 15, 16, 17, 18, 20, 23, 24; P3-D6: 17, 19, 21, 22, 25; P3-D13: 9, 12, 16 |
| 27–45 (UJ11-26…44) | P3-D1, P3-D12; dodatkowo P3-D5: 27, 28, 31, 33, 35, 36, 38, 40, 41, 43, 44, 45; P3-D14: 28 |

1. **P3-D1 — gabinet Very:** zgoda na wygenerowanie referencji lokacji BV1–BV4 wg układu karty (tylna ściana bez okna —
   propozycja). Domyślnie: BLOKADA UJ11-26…44.
2. **P3-D2 — kuchnia sc. 7 vs sc. 10:** (a) geometria karty P3 (bez lustra, 4 krzesła) — domyślnie; (b) kuchnia jak obraz
   bazowy sceny 7 (lustro, 3 krzesła) i przepisanie osi kuchni w karcie P3. Bloki kuchni czekają.
3. **P3-D3 — drzwi gabinetu Marka:** domyślnie „drugie drzwi po prawej” (karta P3).
4. **P3-D4 — gabinet Marka po 25 latach:** domyślnie bez zmian.
5. **P3-D5 — włosy Very w P3** (RZ-10): domyślnie jak referencja.
6. **P3-D6 — strój Dąbrowskiego w P3** (RZ-09): domyślnie jak referencja.
7. **P3-D7 — język gabinetu (Q-05):** wpływa tylko na audio (P3-014…025) i nagranie P3-015, P3-022.
8. **P3-D11 — kuchenka:** domyślnie **elektryczna** (ciągłość z briefem sc. 7–8 sek. 4.2 i M10 `glowny`; karta P3 sek. 4 zakładała gaz).
9. **P3-D12 — ramki na ścianie:** domyślnie UJ11-26: 3 ramki, bez pustych miejsc; UJ11-27 zdejmuje jedną; od UJ11-28: 1 ramka + 2 jaśniejsze prostokąty (karta sek. 3, plan UJ11 PK8, A05 SL-UW-04).
10. **P3-D13 — ścierka po UJ11-08b:** domyślnie na stole obok garnka.
11. **P3-D14 — UJ11-27 zdjęcie „tyłem”:** domyślnie kamera z boku wzdłuż ściany.
12. (Informacyjnie) UJ11-36: 12 s czy 8 s (karta sek. 4) — bez wpływu na klatkę.
