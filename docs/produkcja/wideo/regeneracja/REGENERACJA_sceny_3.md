# Scena 3 — Oslo, laboratorium BSL-4, T minus 14 dni (Vera, 64 lata): poprawki i zasady do ponownego generowania

Cel: przy generowaniu sceny 3 w lepszej jakości nie powtórzyć błędów i mieć zapisane wszystkie ustalenia.
Dosłowne polecenia klipów: `PROMPTY_sceny_3.md` (kotwice `#uj3-01` … `#uj3-10`); tutaj ich nie kopiuję.
Procedura i zapisy wspólne: `README_REGENERACJA_E01.md`.

Źródła: `docs/produkcja/wideo/KARTY_UJEC_scena3.md` (karty sekunda po sekundzie, sekcje „Podgląd audio” i „Wynik generowania
i montaż”), `docs/produkcja/ujecia/UJ04_scena3.md` (plan, pytania Q-01…Q-11), `INSTRUKCJA_unikanie_bledow_generowania_wideo.md`,
`DECYZJE_karty_ujec.md`, `ZBIORCZE_decyzje_kart_ujec_E01.md`, `media/scena3/zbuduj_spec_scena3.py`, `media/scena3/montaz/zloz_scene3.sh`,
`media/scena3/klatki/*.meta.json`, `media/scena3/referencje/*.meta.json`, `media/scena3/prompty/`, `media/scena3/wideo/zero_gen_log_v1.jsonl`,
historia gita `media/scena3` (2026-12-05). Czego nie ma w źródłach — **BRAK DANYCH**.

---

## 0. Status

| Pozycja | Wartość |
|---|---|
| Plik sceny | `media/E01_ADAM_do_testow/E01_SCENA03_ADAM_Oslo_BSL4_T_minus_14.mp4` — 49,50 s, 854×480, 24 kl./s, AAC (skrypt `media/scena3/montaz/zloz_scene3.sh`, dźwięk `media/scena3/montaz/S3_audio_montaz_49_5s.wav`) |
| Plik roboczy 2+3 | `media/E01_ADAM_do_testow/E01_SCENA02-03_ADAM_PSE_i_Oslo.mp4` (114,77 s; scena 3 od 65,25 s), twarde cięcie. Według decyzji Q-08 A (2026-12-06) w odcinku między sceną 2 a 3 jest blok P1 — ten plik jest roboczy |
| Wersje klipów | wszystkie 10 klipów w wersji v1 (jedno generowanie, 2026-12-05 21:30–21:38 UTC, 3,53 USD); żadnego klipu wideo nie odrzucono |
| **Akceptacja** | **SCENA NIEZAMKNIĘTA.** W `DECYZJE_karty_ujec.md`, `ZBIORCZE_decyzje_kart_ujec_E01.md`, karcie ani w commitach nie ma akceptacji ani zamknięcia sceny 3 przez właściciela (dla porównania scena 2: „Jest ok, możemy zamknąć”). Ostatni commit sceny: `098caae` „montaż całej sceny (49,5 s), dźwięk bez tła, karta z wynikami”. Plik sceny nie jest też wpisany do `media/E01_ADAM_do_testow/README.md`. Znalezione reakcje właściciela dotyczą tylko dźwięku (sek. 4), kolejności (Q-08) i zdania „Karteczka na kamerze zostaje (decyzja właściciela)” zapisanego przy połączeniu scen 2 i 3 |
| Znane odchylenie | UJ3-10: Vera wychodzi później i w inną stronę niż w karcie (sek. 2, poz. 9) — załatane stopklatką, bez powtórki |
| Koszt | wideo 3,53 USD (10 klipów, 52 s); obrazy Seedream (referencje, klatki, 2 odrzucone klatki) ok. 0,63 USD |

---

## 1. Kolejność montażu (stan obecny)

Cięcia zmierzone na pliku sceny (ffmpeg): 4 / 7 / 15 / 18 / 27 / 30 / 33 / 36 / 41 s — zgodne ze skryptem montażu.
Wszystkie klipy: `dreamina-seedance-2-5-flash-261115`, 480p, styl ANIME, `generate_audio: false`; tryb klatek = `ratio: adaptive`.
Klatki i referencje to obrazy Seedream 1708×960 w `media/scena3/klatki/` i `media/scena3/referencje/`.

| Ujęcie | Plik klipu (`media/scena3/wideo/`) | Wycinek z klipu [s] | Czas w scenie [s] | Plan / kamera / kąt | Tryb i obrazy wejściowe | Polecenie |
|---|---|---|---|---|---|---|
| UJ3-01 | `UJ3-01.mp4` (4 s) | 0–4 | 0–4 | ogólny sali z zachodniego końca na wschód; Vera od tyłu przed boksem; statyczna | pierwsza klatka `klatki/UJ3-01_start.jpg` | `PROMPTY_sceny_3.md#uj3-01` |
| UJ3-02 | `UJ3-02.mp4` (4 s) | 0–3 | 4–7 | insert: fiolka na blacie w komorze; statyczna | pierwsza klatka `klatki/UJ3-02_fiolka.jpg` | `#uj3-02` |
| UJ3-03 | `UJ3-03.mp4` (8 s) | 0–8 | 7–15 | średni z boku, Vera po PRAWEJ w profilu patrzy w LEWO na fiolkę; statyczna | referencje: `referencje/03_VERA64_kombinezon_profil_lewo.jpg`, `02_VERA64_kombinezon_glowny.jpg`, `05_M05_glowny_v3_pelny_kadr.jpg` | `#uj3-03` |
| UJ3-04 | `UJ3-04.mp4` (4 s) | 0–3 | 15–18 | zbliżenie ściany: wydruki i odręczna krzywa wzrostu; statyczna; **nakładka „Adam”** w montażu (DejaVu Serif 22 px, x=395, y=300, kolor 0x3a4a9a@0.85) | pierwsza klatka `klatki/UJ3-04_sciana.jpg` | `#uj3-04` |
| UJ3-05 | `UJ3-05.mp4` (9 s) | 0–9 | 18–27 | ogólny (ten sam kadr co UJ3-01); obrót, przejście pod kamerę przemysłową, karteczka na obiektyw; statyczna | pierwsza klatka `klatki/UJ3-01_start.jpg` + ostatnia `klatki/UJ3-05_koniec.jpg` | `#uj3-05` |
| UJ3-06 | `UJ3-06.mp4` (4 s) | 0–3 | 27–30 | insert z dołu: kamera przemysłowa zaklejona żółtą karteczką; statyczna | pierwsza klatka `klatki/UJ3-06_kamera.jpg` | `#uj3-06` |
| UJ3-07 | `UJ3-07.mp4` (4 s) | 1–4 | 30–33 | średni boksu (na ścianę N), Vera wchodzi z PRAWEJ, pochyla się, dłonie w szczelinę; statyczna | pierwsza `klatki/UJ3-07_start.jpg` (pusty kadr) + ostatnia `klatki/UJ3-10_start.jpg` | `#uj3-07` |
| UJ3-08 | `UJ3-08.mp4` (4 s) | 1–4 | 33–36 | zbliżenie twarzy za wizjerem, 3/4, patrzy w lewo-w dół; statyczna; szept | referencje: `referencje/04_VERA64_kombinezon_3_4_lewo.jpg`, `02_VERA64_kombinezon_glowny.jpg` (bez referencji miejsca, bez nagrania głosu) | `#uj3-08` |
| UJ3-09 | `UJ3-09.mp4` (5 s) | 0–5 | 36–41 | zbliżenie dłoni w komorze: odkręca, krótka praca, zakręca fiolkę; statyczna | pierwsza klatka `klatki/UJ3-09_dlonie.jpg` | `#uj3-09` |
| UJ3-10 (+UJ3-11) | `UJ3-10.mp4` (6 s) | 0–6 + stopklatka ostatniej klatki 2,5 s | 41–47 + 47–49,5 | średni boksu (ten sam kierunek co UJ3-07); Vera wychodzi; pusty kadr; **napis „T MINUS 14 DNI”** od 47,0 s (wejście 0,5 s, DejaVu Sans Bold 40 px, środek kadru) | pierwsza `klatki/UJ3-10_start.jpg` + ostatnia `klatki/UJ3-10_koniec.jpg` | `#uj3-10` |

Napis do szeptu „Już po wszystkim.” 33,5–35,3 s (dół kadru, DejaVu Sans 22 px, biały z czarnym obrysem). Plan karty: 47 s;
wynik: 49,5 s (+2,5 s stopklatki w UJ3-10).

---

## 2. Rejestr poprawek

Scena 3 była generowana od razu z kartami sekunda po sekundzie (§14), więc poprawki to głównie zmiany wprowadzone PRZED
wideo na podstawie błędów scen 1–2, poprawki obrazów przygotowawczych i poprawki dźwięku od właściciela.

### 2a. Zmiany względem planu UJ04 wymuszone rejestrem błędów (karta, sek. 0; przyjęte przez właściciela 2026-12-05: „Akceptuję poprawki” — `DECYZJE_karty_ujec.md`)

| # | Plan UJ04 | Ryzyko (błąd z rejestru) | Ustalenie w poleceniu | Co MUSI być powiedziane przy regeneracji |
|---|---|---|---|---|
| 1 | UJ3-03: zbliżenie na wizjer w ostatnich 3 s | S2-H: zmiana planu w klipie = przenikanie | jeden plan średni cały klip, „the framing never changes into a close-up”; zbliżenie = osobne UJ3-08 | bez zmian |
| 2 | UJ3-03: Vera z lewej, patrzy w prawo | S2-A: drzwi śluzy w tle mogłyby się otworzyć | Vera z PRAWEJ, profil w LEWO, boks z lewej, za nią czarny wschodni koniec sali | oś: boks/fiolka zawsze z LEWEJ, kamera przemysłowa z PRAWEJ |
| 3 | UJ3-05: 7 s, droga BRAK DANYCH, „z ręki” | S2-C (dużo akcji), S2-L v1/v2 (chodzenie bez drogi, ruchoma kamera) | 9 s, kamera STATYCZNA, ok. 4 kroki po wolnej podłodze po przekątnej w prawo, TRYB KLATEK, PHYSICAL RULE | bez zmian; „she never climbs on anything and never jumps” |
| 4 | kamera przemysłowa pod sufitem nad wysoką szafą-lodówką | §10: niechciany element referencji wchodzi do wideo; Vera musiałaby na coś wejść | referencja poprawiona: szafa usunięta, kamera ok. 2 m (na wysokości górnej krawędzi szyby boksu) | używać poprawionej referencji (`05_M05_glowny_v3_pelny_kadr.jpg`), nie `M05_OSLO_LAB_BSL4_glowny` |
| 5 | UJ3-07 wejście z prawej, idzie do boksu | S2-L: ruch przy meblach z ruchomą kamerą | kamera statyczna, 2–3 kroki przed szybą, dłonie wsuwa dopiero po zatrzymaniu | bez zmian |
| 6 | UJ3-08 okno szeptu z szacunku (1,5 s) | S2-B, S2-D, §9 | okno z mowy NETTO 1,50–2,88 s, 1 s zapasu, „one short whispered line”, ręce nieruchome | bez zmian |
| 7 | inserty 3 s | minimum generatora 4 s | generować 4 s, w montażu 3 s | bez zmian |
| 8 | UJ3-04 napis „Adam” czytelny w obrazie | generator psuje napisy | krzywa narysowana, podpis nieczytelny; „Adam” nakładką w montażu (D-3) | bez zmian; żadnych liter w obrazie |
| 9 | UJ3-11 jako osobny klip 4 s | skok obrazu przy tym samym kadrze | UJ3-10 6 s, ostatnie 2 s = tło napisu (w praktyce stopklatka 2,5 s) | bez zmian |
| 10 | stan płynu między UJ3-09 a UJ3-10 nieokreślony | ECHO-103: rekwizyty znikają | UJ3-09 neutralne: lewa dłoń trzyma fiolkę tak, że poziomu płynu nie widać; UJ3-10 kończy się pustą fiolką (D-4 bez decyzji właściciela — wariant domyślny) | utrzymać albo rozstrzygnąć D-4 |
| 11 | kombinezon bez obrazu referencyjnego | ECHO-103: opis stroju z referencji | 3 referencje Very w kombinezonie (sek. 2b) | opis z tych referencji w każdym poleceniu |
| 12 | wyjście Very, drzwi śluzy BRAK DANYCH | S2-A: drzwi w kadrze wymagają rozpisania | drzwi śluzy poza kadrem we wszystkich ujęciach, nigdy nie otwierane w kadrze | bez zmian; „No door is visible or opened” |
| 13 | napisy w obrazie | j.w. | napisy PL i „T MINUS 14 DNI” tylko w montażu | bez zmian |

### 2b. Obrazy przygotowawcze (Seedream) — wersje i odrzucenia

| # | Obraz | Co było źle / co zmieniono | Wersja przyjęta | Uwagi do regeneracji |
|---|---|---|---|---|
| 1 | `referencje/01_M05_glowny_v2.jpg` (edycja `M05_OSLO_LAB_BSL4_glowny`) | usunięta wysoka stalowa szafa-lodówka spod kamery; kamera przemysłowa przeniesiona niżej (ok. 2,1 m) | zastąpiona v3 | — |
| 2 | v3: prompty `prompty/01b_M05_glowny_v3.txt` (obrazu brak w repozytorium) i `01c_M05_glowny_v3.txt` → `referencje/01c_M05_glowny_v3.jpg` | kamera jeszcze niżej: na wysokości górnej krawędzi szyby boksu, z widocznym pasem gołych kafli do sufitu | obraz `01c` ma **czarne pasy u góry i u dołu** (sprawdzone wzrokowo) | stąd w poleceniach klatek „Full-frame 16:9 image filling the whole canvas, NO black bars” |
| 3 | `referencje/05_M05_glowny_v3_pelny_kadr.jpg`, `06_M05_widok_N_pelny_kadr.jpg` | wersje pełnoklatkowe (bez pasów); brak plików meta — sposób powstania BRAK DANYCH | używane jako referencja miejsca (UJ3-03) i baza klatek | przy regeneracji wygenerować czystą referencję jednym poleceniem z pełnym kadrem 16:9 |
| 4 | `referencje/02_VERA64_kombinezon_glowny.jpg` (z `VERA_dzis64_glowny`), `03_…_profil_lewo` (+`VERA_dzis64_profil_lewo`), `04_…_3_4_lewo` (+`VERA_dzis64_3_4_lewo`) | brakujące referencje Very w kombinezonie: biały jednoczęściowy kombinezon, biały kaptur, duży PRZEZROCZYSTY wizjer (twarz i usta widoczne), białe rękawice, kieszeń na prawym udzie | przyjęte (D-2 = wizjer przezroczysty — wariant z karty; osobnego wpisu decyzji właściciela brak) | — |
| 5 | `klatki/odrzucone_UJ3-07_start_przesuniety_kadr.jpg` (usunięcie Very z `UJ3-10_start`) | po usunięciu postaci Seedream przesunął kadr (nazwa pliku) — pierwsza klatka UJ3-07 nie pasowałaby do ostatniej (`UJ3-10_start`) | zastąpiona `klatki/UJ3-07_start.jpg` (prompt `k_UJ3-07_start_v3.txt`: pusty kadr z `UJ3-10_koniec`, do fiolki dodany płyn ok. 2/3) | pusty kadr robić z tej samej bazy co klatka z postacią (`UJ3-07_baza_N`), nie przez wymazywanie postaci |
| 6 | `klatki/odrzucone_UJ3-10_koniec_v1.jpg` (z `UJ3-07_baza_N`, pusta fiolka) | powód odrzucenia nie zapisany — BRAK DANYCH | `klatki/UJ3-10_koniec.jpg` (prompt `k_UJ3-10_koniec_v2.txt`); meta podaje jako wejście `klatki/UJ3-07_start.jpg`, a obecny `UJ3-07_start.jpg` powstał później z `UJ3-10_koniec` — kolejność łańcucha niepewna (BRAK DANYCH) | przy regeneracji zrobić obie klatki (pełna i pusta fiolka) z jednej bazy pustego kadru |

Łańcuch edycji (każdy krok = Seedream na wyniku poprzedniego): `M05…glowny` → `01 v2` → `01c v3` → `05 pełny kadr` →
`UJ3-01_start` → `UJ3-05_koniec`; `05` + `06` → `UJ3-07_baza_N` → `UJ3-10_start` / `UJ3-10_koniec` ↔ `UJ3-07_start`;
`05` → `UJ3-02_fiolka` → `UJ3-09_dlonie`; `05` → `UJ3-06_kamera`; `06` → `UJ3-04_sciana`. Żadna klatka nie pochodzi
z klipu 480p.

### 2c. Wynik generowania i odchylenia (kontrola co 0,25 s + zbliżenia; karta „Wynik generowania i montaż”)

| # | Ujęcie | Wynik / odchylenie | Decyzja | Co poprawić przy regeneracji |
|---|---|---|---|---|
| 1 | UJ3-01, -02, -04, -06 | statyczne, zgodne | — | — |
| 2 | UJ3-03 | profil w lewo, zgodny | — | — |
| 3 | UJ3-05 | marsz po podłodze; karteczka wyjęta ok. 4,5 s (karta 3,8–4,6), przyklejona ok. 5,25 s (karta 5,0–5,8) | przyjęte w montażu | — |
| 4 | UJ3-05 | pierwsza klatka = ta sama co UJ3-01 (`UJ3-01_start.jpg`), a karta chciała kadr „niżej i ciaśniej” niż `glowny` | stan faktyczny | dwa ujęcia w tym samym kadrze są rozdzielone 14 s innych ujęć — dopuszczalne; jeśli kadr ma być inny, osobna klatka startowa |
| 5 | UJ3-07 | wejście z prawej, pochylenie przy boksie bez przenikania | wycinek 1–4 s | — |
| 6 | UJ3-08 | usta ruszają się tylko 1,75–2,75 s klipu; szept położony na 1,50 s klipu (33,5 s sceny), mowa w pliku 0,00–1,38 s → dźwięk zaczyna się ok. 0,25 s przed ruchem ust i kończy ok. 0,1 s po | stan faktyczny (uwag właściciela brak) | po regeneracji zmierzyć usta co 0,1 s i ustawić szept na pierwszą klatkę z otwartymi ustami |
| 7 | UJ3-09 | dokładnie dwie dłonie, zakrętka zdjęta i założona | — | — |
| 8 | wszystkie | stopy na podłodze, jedna osoba, brak tekstu | — | — |
| 9 | **UJ3-10** | Vera zostaje przy boksie do ok. 2,5 s, ok. 3,0 s odwraca się przodem do kamery, idzie w stronę kamery i wychodzi **PRAWĄ** krawędzią dopiero ok. 5,5–5,75 s (sprawdzone na klatkach co 1 s). Karta: wyjście do 2,8 s LEWĄ krawędzią w stronę śluzy (zachód = lewo w kadrze na N). **Polecenie w specyfikacji mówi jednak „turns to her RIGHT … leaves the frame through the RIGHT edge”** — sprzeczność karty i polecenia | załatane bez kosztu: stopklatka ostatniej klatki 2,5 s pod napis; powtórka (6 s ≈ 0,41 USD) „tylko na polecenie” — polecenia brak | przed regeneracją rozstrzygnąć kierunek wyjścia (karta i geografia: LEWO, ku śluzie; polecenie: PRAWO) i zapisać jedno w karcie i poleceniu; wyjście ma się zakończyć do 2,8 s (dłuższy pusty kadr pod napis); „she never turns to face the camera” |

### 2d. Dźwięk — poprawki właściciela

| # | Co było | Uwaga właściciela | Rozwiązanie |
|---|---|---|---|
| 1 | tło `S4_tlo_laboratorium_BSL4` (ElevenLabs, 30 s): pasmo < 200 Hz GŁOŚNIEJSZE od reszty (-40,7 vs -46,7 dB) — buczenie | (zasada z sceny 2: bez buczenia) | filtr: 3× górnoprzepustowy 300 Hz, odszumianie, dolnoprzepustowy 12 kHz → `media/scena3/audio/S3_tlo_laboratorium_bez_buczenia.wav` (niskie pasmo -67,1 vs -52,0 dB) |
| 2 | tło ×3 (średnio -42,6 dB) | „w laboratorium jest cicho” (commit `3f226b1`: „tlo laboratorium o 11 dB ciszej (wlasciciel)”) | tło ×0,8, średnio -53,8 dB |
| 3 | tło ×0,8 | „szept OK, ale bez dźwięków i szumu, jakby samochody za oknem” (commit `6331416`) | **tło usunięte całkowicie**; poza szeptem i szelestem cisza cyfrowa (-91 dB) |
| 4 | — | „Karteczka na kamerze zostaje (decyzja właściciela)” (zapis przy połączeniu scen 2 i 3) | bez zmian w obrazie UJ3-05/UJ3-06 |

---

## 3. Jak ma wyglądać — zasady stałe sceny 3

### 3.1 Geografia (M05, jedna sala bez okien; strony to etykiety planu)

- Widok `glowny`: kamera przy śluzie na zachodnim końcu, lekko powyżej oczu, patrzy wzdłuż sali na wschód.
- **Ściana N (lewa w `glowny`):** białe kafle, wydruki z wykresami, wśród nich odręczna krzywa wzrostu.
- **Boks laminarny:** stalowa szafa z przeszkloną komorą dłuższym bokiem wzdłuż ściany N, skośna przednia szyba do środka
  sali, szczelina na ręce u dołu szyby; w komorze drążek, filtr, perforowana ściana tylna; **mała szklana fiolka ze
  srebrnym kapslem i bezbarwnym płynem** przy lewym przednim rogu blatu.
- **Ściana S (prawa w `glowny`):** w rogu przy wschodnim końcu mała biała kamera przemysłowa z czerwoną diodą, na krótkim
  wysięgniku, **ok. 2 m nad podłogą** (górna krawędź szyby boksu), obiektyw na boks. **Pod kamerą NIE ma szafy/lodówki.**
- **Ściana W — śluza:** hermetyczne drzwi zamknięte; w tej scenie poza kadrem we wszystkich ujęciach, nigdy nie otwierane.
- **Wolna podłoga:** pas środkiem sali między szybą boksu a ścianą S. Na podłodze nic nie leży.
- Referencje do użycia: `media/scena3/referencje/05_M05_glowny_v3_pelny_kadr.jpg`, `06_M05_widok_N_pelny_kadr.jpg`
  (nie oryginalne `M05_OSLO_LAB_BSL4_*`, które mają lodówkę i kamerę pod sufitem).

### 3.2 Oś akcji

Kamera filmowa zawsze po południowej, otwartej stronie sali. **Boks, fiolka i ściana z wydrukami zawsze po LEWEJ kadru;
kamera przemysłowa po PRAWEJ.** Vera przy boksie patrzy w LEWO; do kamery przemysłowej idzie w PRAWO (UJ3-05); wraca
w LEWO, wchodząc w kadr z PRAWEJ (UJ3-07). Wyjście w UJ3-10 — do rozstrzygnięcia (sek. 2c poz. 9).

### 3.3 Barwa

Pierwsze zimne ujęcie odcinka: zimna fluorescencja, biel, stal, czerń w głębi; bez ciepłego światła i bez żółci.
Jedyne ciepłe akcenty: czerwona dioda, a od UJ3-05 żółta karteczka. Zdanie o barwie w każdym poleceniu (stała `STYLE`).

### 3.4 Postać (opis z referencji, nie ze scenariusza)

| Postać | Opis w poleceniu | Referencje |
|---|---|---|
| Vera Strand (64) | wysoka, kanciasta twarz, krótkie srebrnosiwe włosy; biały jednoczęściowy kombinezon z białym kapturem i dużym w pełni przezroczystym wizjerem (twarz widoczna), białe rękawice, kieszeń na prawym udzie | `referencje/02_VERA64_kombinezon_glowny.jpg`, `03_…_profil_lewo.jpg`, `04_…_3_4_lewo.jpg` |

W scenie jest **dokładnie jedna osoba**: „EXACTLY ONE person in the whole clip, she appears ONCE; nobody close to the camera;
no second figure and no reflection of a person in the glass”; w insertach „No people, no hands, no reflections of people”
(UJ3-09: dokładnie dwie dłonie).

### 3.5 Ciągłość rekwizytów (karta, sek. 3)

| Rekwizyt | 01 | 02 | 03 | 05 | 06 | 07 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|
| Fiolka | na blacie, pełna, zakręcona | to samo | to samo | w głębi | — | stoi, pełna (ok. 2/3 płynu na klatce startowej) | 0,5–1,2 LEWA trzyma, PRAWA odkręca; 1,2–1,8 kapsel na blat z prawej; 3,0–4,0 zakręca PRAWA; 4,0–4,6 LEWA odstawia na to samo miejsce; poziomu płynu nie widać | na tym samym miejscu, PUSTA, zakręcona |
| Żółta karteczka | w kieszeni na prawym udzie | — | w kieszeni | wyjmuje PRAWĄ, przykleja na obiektyw, dociska palcami | na obiektywie, dioda zasłonięta | (poza kadrem) | — | (poza kadrem) |
| Kamera przemysłowa | dioda świeci | — | — | odsłonięta do ok. 5 s, potem zasłonięta | zasłonięta | — | — | — |
| Ręce Very | wzdłuż ciała | — | wzdłuż ciała | prawa: karteczka, lewa wzdłuż ciała | — | na końcu obie w szczelinie po nadgarstki | w komorze | wysuwa obie, potem wzdłuż ciała |
| Przednia szyba | opuszczona | ta sama | ta sama | ta sama | — | nikt jej nie podnosi | ta sama | ta sama |
| Drzwi śluzy | poza kadrem, zamknięte, w żadnym ujęciu niewidoczne |  |  |  |  |  |  |  |

### 3.6 Kamera

Wszystkie ujęcia STATYCZNE („the camera does not move, zoom, pan or tilt at all”), także przy chodzeniu (UJ3-05, -07, -10).
Plany: ogólny → insert → średni z boku → insert → ogólny → insert → średni → zbliżenie → detal dłoni → średni pusty.
Jeden klip = jeden plan; „No cut inside the clip, no transition, no dissolve”. Zero tekstu, logo, muzyki w obrazie.

---

## 4. Dźwięk (stan obecny, `zloz_scene3.sh`)

| Element | Plik | Obróbka | Czas w scenie |
|---|---|---|---|
| Szept Very „Już po wszystkim.” (E01-S03-001, po polsku) | `media/elevenlabs_historia/064_1795783536_yYbe00yNBZks231aknVN.mp3` (1,65 s; mowa 0,00–1,38 s) | ×1,5, 48 kHz | od 33,50 s (UJ3-08, 1,50 s klipu); napis PL 33,5–35,3 s |
| Szelest karteczki — wyjęcie | wycinek `media/elevenlabs_nowe/efekty/S2_raport_podanie.mp3` 0–0,6 s (zastępczo) | `highpass=120`, ×0,4 | 22,50 s (UJ3-05 ok. 4,5 s) |
| Szelest karteczki — przyklejenie | wycinek tego samego pliku 0,4–1,04 s (zastępczo) | `highpass=120`, ×0,4 | 23,25 s (UJ3-05 ok. 5,25 s) |
| Tło | **brak** (cisza cyfrowa, -91 dB) — decyzja właściciela | — | — |

Pomiar: szept max -9,8 dB. Bez kroków (spokojny chód — zasada ze sceny 2), bez klików kapsla (D-5), bez śluzy (D-6), bez muzyki.
Odrzucone: tło laboratorium z buczeniem; tło po filtrze ×3 („w laboratorium jest cicho”); tło ×0,8 („bez dźwięków i szumu,
jakby samochody za oknem”). Uwaga: karta (sek. 1, 4) i scenariusz (L263 „Szum wentylacji”) przewidywały szum wentylacji —
właściciel wybrał ciszę; przy regeneracji nie przywracać tła bez jego zgody.

---

## 5. Uwagi do regeneracji w lepszej jakości

### 5.1 Obrazy wejściowe

- **Żadna klatka sceny 3 nie pochodzi z klipu 480p** — wszystkie to obrazy Seedream 1708×960; można ich użyć ponownie albo
  wygenerować w wyższej rozdzielczości tymi samymi poleceniami (`media/scena3/prompty/`, `klatki/*.meta.json`).
- Ale łańcuch edycji jest długi (do 5 kroków od `M05…glowny`; sek. 2b) — przy wyższej rozdzielczości lepiej odtworzyć
  czystą referencję sali jednym poleceniem (bez lodówki, kamera ok. 2 m, pełny kadr 16:9 bez czarnych pasów), a z niej
  klatki w 1–2 krokach.
- Klatki UJ3-07 start/koniec i UJ3-10 start/koniec robić z jednej bazy pustego kadru (`UJ3-07_baza_N`): pusty kadr z
  pełną fiolką, ten sam kadr z Verą pochyloną, ten sam kadr z pustą fiolką. Nie wymazywać postaci (przesuwa kadr).
- UJ3-05 korzysta z tej samej klatki startowej co UJ3-01 — świadomie albo osobna klatka (karta chciała ciaśniej).

### 5.2 Fragmenty poleceń do wzmocnienia (względem `PROMPTY_sceny_3.md`)

- **UJ3-10:** jeden kierunek wyjścia zgodny z kartą i geografią; zakończyć wyjście do 2,8 s; „she never turns toward the
  camera”; „she never comes back”; pusty kadr od 2,8 s do końca (pod napis).
- **UJ3-08:** okno szeptu z mowy netto (1,38 s) — po generacji pomiar ust; jeśli zmieni się język nagrania (D-1), przeliczyć okno.
- **UJ3-05:** zostawić „Before 5.0 s the lens is uncovered; exactly one note”, „She never climbs on anything”.
- Wszędzie: „EXACTLY ONE person … no reflection of a person in the glass”, barwa zimna, „STATIC CAMERA”, zero tekstu.
- Szelest karteczki: docelowo osobny efekt (teraz zastępczo wycinki `S2_raport_podanie`).

### 5.3 Sprawy otwarte (bez decyzji właściciela w źródłach)

| Sprawa | Stan |
|---|---|
| **Akceptacja / zamknięcie sceny 3** | brak — scena zmontowana, NIEZAMKNIĘTA |
| UJ3-10: kierunek i moment wyjścia | odchylenie załatane stopklatką; powtórka tylko na polecenie |
| D-1 / Q-04: język szeptu | nagranie polskie; scenariusz L281: „po norwesku — napisy polskie”; `ZBIORCZE_decyzje_kart_ujec_E01.md` sek. 2 pkt 2 wymienia to jako decyzję blokującą („Zostaje polski?”) — BRAK DANYCH o odpowiedzi |
| D-2 / Q-10: wizjer przezroczysty | zastosowany (wariant z karty); osobnego wpisu decyzji brak |
| D-4 / Q-05: co dzieje się z zawartością fiolki | ujęcie neutralne (wariant domyślny) |
| D-5 / D-6: klik kapsla, dźwięk śluzy | domyślnie brak |
| Q-03 / Q-07: przejścia do i ze sceny 3 | BRAK DANYCH (w pliku 2+3 twarde cięcie) |
| Q-08: kolejność | rozstrzygnięta 2026-12-06: scena 2 → blok P1 → scena 3 |
| Pochodzenie `05_…_pelny_kadr` i `06_…_pelny_kadr`, powód odrzucenia `UJ3-10_koniec_v1`, faktyczne wejście `UJ3-10_koniec` | BRAK DANYCH |
| Szum wentylacji ze scenariusza (L263) wobec decyzji „bez tła” | obowiązuje decyzja właściciela (bez tła) |

## 6. Poprawki dokumentów 2026-12-06

- **UJ3-10, kierunek wyjścia Very:** polecenie w `media/scena3/zbuduj_spec_scena3.py` mówiło „turns to her RIGHT … leaves the frame through the RIGHT edge”. Karta ujęć: śluza jest w ścianie W, kadr patrzy na N, więc zachód = lewo i Vera wychodzi lewą krawędzią. Polecenie poprawione na LEFT (zgodnie z geografią i kartą). Zaakceptowany klip v1 powstał z poleceniem RIGHT i Vera wychodzi w prawo — przy regeneracji używać poprawionego polecenia.

## 7. Szept po norwesku (właściciel 2026-12-06, ECHO-109)

- „Zmieńmy już po wszystkim, nagrajmy już ścieżkę dźwiękową po norwesku, bez napisów polskich.”
- Nowe nagranie: `media/elevenlabs_nowe/E01_S03_vera_norweski/E01-S03-001_VERA_NO_szept.mp3` — „Nå er alt over.”, głos „Irene wise and confident” (`6BJSwM3QRbAChpMT6OLF`), eleven_v4, tagi: whispering, very quiet, flat, calm, exhausted, final. Wybrane drugie powtórzenie z `take3.mp3` (2,60–3,80 s; STT scribe_v1: język nor, „Nå er alt over.”, mowa 1,02 s). Pozostałe próby obok (take1: tekst powtórzony dwa razy; take2: „Nå, nå er alt over.”).
- Montaż `media/scena3/montaz/zloz_scene3.sh`: głośność ×1,0 (szczyt -6,4 dB, jak poprzedni polski ×1,5), start pliku 33,69 s → mowa 33,70–34,86 s sceny; ruch ust UJ3-08 33,75–34,75 s. Polski napis usunięty. Napis „T−14” bez zmian.
- Przy regeneracji: okno ust UJ3-08 ok. 1,0 s („one short whispered line”), szept po norwesku, bez napisu.

## 8. UJ3-09 wycięte (właściciel 2026-12-06, ECHO-111)

Cytat: „całą tą scenę wymiany zakrętki po prostu bym usunął, jest niepotrzebne” (zbliżenie dłoni w komorze było źle wygenerowane i nic nie wnosiło).
- `media/scena3/montaz/zloz_scene3.sh`: UJ3-09 usunięte z montażu; scena ma teraz **44,5 s** (UJ3-10 od 36,0 s, stopklatka do 44,5 s). Szept (33,70 s), szelest karteczki i napis T−14 bez zmian.
- Plik testowy sceny 3 i złożenie `…kolejnosc_0-3-1-2-4.mp4` (4:53,8) przebudowane; kontrola co 5 s: przesunięcia 0,000.
- Przy regeneracji w lepszej jakości: **nie generować UJ3-09**. Klatka `klatki/UJ3-09_dlonie.jpg` i klip `wideo/UJ3-09.mp4` zostają tylko jako archiwum.
- Scenariusz: akapit o zbliżeniu dłoni usunięty; wyjście Very w PRAWO, jak w filmie (zasada: obecny film = prawda).
