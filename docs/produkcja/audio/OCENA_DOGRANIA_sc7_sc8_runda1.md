# OCENA — ZERO-E01-AUDIO-015 dogrania sc. 7 i 8, runda 1

Evaluator (adwokat diabła), 2026-12-07. Przedmiot: commit `0a112aa`, raport `DOGRANIA_sc7_sc8_runda1.md`,
16 plików `media/elevenlabs_nowe/E01/E01-*_v2.mp3`, próby `_v2_probaN`, log `DOGRANIA_sc7_sc8_r1_koszt_log.json`,
skrypt `gen_dogrania_sc7_sc8_r1.py`. Podstawa: ECHO-202, ECHO-203, ECHO-204.

Metoda: własne narzędzia (ffmpeg + numpy/scipy, skrypty w katalogu roboczym Evaluatora, poza repozytorium). Skryptów
Operatora nie uruchamiano. Nic płatnego (TTS/STT) nie wywołano. Koszt oceny: 0.

**Werdykt ogólny: PASS-WITH-NOTES.** Żadna kwestia nie dostaje FAIL na podstawie pomiaru. Dwie wymagają odsłuchu, który
może zmienić werdykt na ponowne nagranie (P2-012, S06-001).

## 1. Końcówka, początek, długość (pomiar własny: mono 48 kHz, ramki 10 ms, wartość szczytowa)

| ID | Ost. 10 ms [dBFS] | Zanik −35→−50 [ms] | Maks. spadek/ramkę [dB] | Cisza końcowa [s] | Mowa od–do [s] | Mowa [s] | Stary plik: ost. 10 ms |
|---|---|---|---|---|---|---|---|
| S06-006 | −51,7 | 50 | 5,7 | 0,04 | 0,10–5,98 | 5,88 | −63,4 (bez „Z Piotrem też.”) |
| S06-003 | −58,5 | 50 | 9,2 | 0,08 | 0,09–0,52 | 0,43 | −17,5 (ucięty) |
| S06-001 | −83,7 | 90 | 20,8 | 0,06 | 0,03–3,70 | 3,67 | −34,6 (ucięty) |
| S06-002 | −63,7 | 60 | 5,7 | 0,07 | 0,11–1,32 | 1,21 | −44,7 (ucięty) |
| P2-005 | −76,5 | 70 | 15,8 | 0,06 | 0,12–1,96 | 1,84 | −31,6 (ucięty) |
| P2-008 | −79,9 | 130 | 7,0 | 0,19 | 0,11–2,57 | 2,46 | −24,8 (ucięty) |
| P2-012 | −83,1 | 60 | 9,1 | 0,25 | **0,02**–2,98 | 2,96 | −15,4 (ucięty) |
| P2-013 | −83,2 | 80 | 8,4 | 0,21 | 0,07–2,84 | 2,77 | −39,9 (ucięty) |
| P2-006 | −73,2 | 230 | 9,9 | 0,16 | 0,10–0,50 | 0,40 | Q25 |
| P3-003 | −83,0 | 140 | 7,0 | 0,23 | 0,09–1,08 | 0,99 | Q25 |
| P3-004 | −69,8 | 150 | 4,5 | 0,12 | 0,10–0,59 | 0,49 | Q25 |
| S07-002 | −83,4 | 110 | 7,5 | 0,26 | 0,19–1,24 | 1,05 | Q25 |
| S07-005 | −73,5 | 60 | 12,8 | 0,11 | 0,11–5,52 | 5,41 | −52,2 |
| S09-005 | −72,4 | 200 | 7,3 | 0,24 | 0,21–1,25 | 1,04 | Q25 |
| S09-008 | −56,5 | 100 | 5,7 | 0,10 | 0,08–0,93 | 0,85 | Q25 |
| S12-005 | −89,6 | 50 | 9,1 | 0,20 | 0,18–0,76 | 0,58 | Q25 |

- Wszystkie 16: ostatnie 10 ms < −50 dBFS, zanik bez skoku > 21 dB na ramkę. Wyniki Operatora potwierdzone co do 0,1 dB.
- Ponowne nagranie 7 kwestii spoza Q25 było zasadne: stare pliki kończą się mową w ostatniej ramce (−15…−45 dBFS).
- **S06-006:** mowa („też”) wybrzmiewa do −60 dBFS ok. 0,38 s przed końcem pliku. Potem jest szerokopasmowy oddech
  (szczyt ok. −40 dBFS), ucięty przy ok. −50 dBFS. Kryterium jest spełnione z zapasem tylko 1,7 dB. W montażu trzeba
  dać wyciszenie 30–50 ms albo ciąć w ciszy po „też”.
- **Początek:** P2-012 zaczyna się w 1. ramce (−50 → −36 → −30 dBFS), bez ciszy na wejściu (stary plik miał 0,19 s).
  „W” jest obecne (STT je słyszy), ale nie można wykluczyć ucięcia kilku ms oddechu lub frykcji. S06-001 (start 0,03 s)
  narasta przez 3 ramki, więc ucięcia nie widać. Pozostałe pliki startują po ≥ 0,07 s ciszy.
- Cisza końcowa < 0,1 s (A-04) w 5 plikach: S06-006, -003, -001, -002, P2-005. Zgadzam się z Operatorem, że to
  kwestia montażu, a nie wada nagrania.

## 2. Tekst

- Tekst w logu = pole TEKST DO WKLEJENIA z `E01_elevenlabs_kwestie.txt` dla 14 kwestii, bez zmian. Dwa świadome
  odstępstwa: S06-006 (scenariusz L1393 „ESA nie ma kontaktu. Z Piotrem też.”, ECHO-111 8A; wymowa „Ares cztery”, „Esa”)
  oraz S07-005 („wu-ha-o”, WY-01). S06-001 „masz pilny” = scenariusz L1366.
- Struktura: liczba maksimów energii (jądra sylab) jest zgodna z liczbą sylab tekstu (S06-006: 24/29, S07-005: 26/25,
  P2-013: 14/14, S06-001: 12/13, P2-012: 11/13). Liczba segmentów mowy jest zgodna ze starymi plikami. Nie ma
  dodatkowych ani brakujących fraz.
- **S06-001 „pilny/pilne”:** formanty końcowej samogłoski (F1/F2 ok. 590/1784 Hz) są bliskie [ɨ] z „trzy” w tym samym
  pliku (561/1777) i ze starym plikiem, który STT czyta jako „pilny” (558/1822). Pomiar skłania się ku „pilny”, ale nie
  odróżnia też próby 1 (STT „pilne”). **Rozstrzyga odsłuch.**
- **P2-012:** STT czyta wybraną próbę jako „Wiera”, a próbę 1 z kontekstem jako „Wera”. Chodzi o imię głównej postaci.
  Jeśli odsłuch potwierdzi „Wiera”, trzeba nagrać ponownie (np. z zapisem fonetycznym „Wera” w polu tekstu).
- **S09-008 „Co?”:** w pliku są dwa segmenty. Najpierw 0,08–0,27 s bezdźwięcznego szumu w wysokich pasmach (wdech lub
  zaskoczenie, zgodnie ze znacznikiem „startled”), potem przerwa i samo „Co?”. STT słyszy jedno „Co?”. Odsłuch ma
  potwierdzić, że to nie zaczęte drugie „C…”.
- **P3-004 „Tak.”:** dźwięczne „Ta”, zwarcie 60 ms, wybuch „k” i wydech. Struktura pasuje do jednego słowa.

## 3. Głos

- voice_id w logu (wszystkie 29 wywołań TTS) = skrypt = `spec_tts_E01_brakujace.json` = `indeks.json` (nazwy głosów):
  Vera/Luiza `C8ZVS…`, Dąbrowski/Matt `jGk1s…`, Marta/Alicja `ldzFb…`, dyżurna/Ania `F4S1Q…`, Aga/Kinga `hq1SD…`,
  Karolina/Natalia `AwWFx…`, Paweł/Jarosław `ihTsq…`, Lekarz/Liam `4uhvF…`. Każda postać ma jeden głos we wszystkich próbach.
- Akustycznie porównano średnie MFCC 1–12 (standaryzowane) z centroidem i z 5 najbliższymi z 84 starych plików serii
  ECHO-104 oraz F0 (YIN).
  - Najbliższy centroid jest właściwą postacią w 13/16 plików. Wyjątki: P3-004 i S09-005 (niżej) oraz S06-001, dla którego jedynym wzorcem Ani jest stary plik (odległość 0,92, mała). Pięciu najbliższych sąsiadów to ta sama postać w P2-005,
    -006, -008, -012, -013.
  - F0 nowych plików mieści się w zakresie postaci: Matt 118–127 Hz (wzorzec 121), Liam 120 (114), Ania 262 (274),
    Aga 203–208 (206).
- **Q25:** nowe pliki są dalej od starego „cudzego” pliku niż od właściwej postaci w P3-003 (3,38 wobec 2,03), S07-002
  (4,49 wobec 3,31; F0 203 Hz wobec 121 Hz w pliku Matta) i S12-005 (4,44 wobec 3,09). P2-006: najbliższa Vera (5/5).
  W P3-004 i S09-008 (jedna sylaba) MFCC jest zdominowane przez głoskę. Bliżej jest stary plik z tym samym słowem
  („Tak.” Klary, „Co?” Macieja), więc tej miary nie da się użyć. Dowodem pozostaje voice_id. F0: P3-004 228 Hz (Vera 209),
  S09-008 267 Hz (Karolina 212).
- **Uwagi:**
  - S09-005 Marta: najbliższy centroid to Matt (rejestr „low, no comfort”), Marta jest dopiero 5. F0 188 Hz, czyli głos
    kobiecy. Od starego pliku Kingi plik jest dalej (3,89) niż od Marty (3,51). Potrzebny odsłuch porównawczy z S09-003 i S09-009.
  - P2-008: ponad połowa ramek dźwięcznych ma F0 ok. 100 Hz (chrypa, *vocal fry*), a stary plik ok. 193 Hz. Barwa (MFCC)
    to Vera. Odsłuch ma sprawdzić, czy chrypa nie przeszkadza.

## 4. Kredyty

Suma w logu: 803 = 771 (29 TTS) + 32 (47 STT). Liczba wywołań TTS = 29, zgodnie z raportem. Licznik konta:
49 569 → 50 387 = 818. Przyjęto większą wartość, 818 ≤ 3000. Zakres pierwotny ECHO-203 przeliczony z logu: 466 ≤ 600.
Różnica 15 jest opisana (jedno STT bez nagłówka i opóźnienie licznika). Zgodne.

## 5. Nadpisania, sekrety, rozmiary

`git show --name-status 0a112aa`: 48 plików, wyłącznie `A` (dodania). Stare `E01-*.mp3` są nietknięte. Klucz w skrypcie
to `'proxy-injected'`. W logu i raporcie nie ma klucza ani nagłówka `xi-api-key` (sprawdzono wzorcem `sk_…`). Największy
plik ma 105 kB (< 90 MB). Próby sprawdzono sumami MD5: każdy `_v2` jest identyczny z próbą wskazaną w logu. Wyjątek to
S12-005, który jest przycięty.

## 6. Pominięte kwestie

Pominięcie wszystkich sześciu jest uzasadnione otwartą decyzją:
- P2-016: decyzja 7 w `ANALIZA_gotowosci_scena7_P2.md` („dotyczy kwestii Very P2-016”).
- P2-015 i P2-017: decyzja 7 (głos i język małej Agi).
- P3-015 i P3-022: [ECHO-319: zamknięte — gabinet po polsku, bez napisów; nagrania PL zgodne ze scenariuszem] było: scenariusz „po norwesku” w gabinecie, RG-03/Q3.
- S06-005: decyzja 4 w `ANALIZA_gotowosci_scena8_PSE_Ares.md` (zostaje plik 031 albo nowe wykonanie).

## 7. S12-005 — cięcie

Plik `_v2` to próba 2 (korelacja 0,9988 przy przesunięciu 0). Mowa w próbie 2: 0,18–0,76 s i 1,14–1,64 s. Przed drugim
„Co?” sygnał rośnie od 1,10 s (−66 dBFS). Cięcie przy 1,00 s wypada w ciszy −83…−90 dBFS, 100 ms przed tym wzrostem.
Ostatnie 20 ms ma szczyt 6·10⁻⁵ (−84 dBFS), a ostatnia próbka ≈ 0. Nie ma śladu drugiego „Co?” ani trzasku.
Pozostaje uwaga: intonacja pierwszego „Co?” mogła zostać wygenerowana jako niekońcowa, co rozstrzyga tylko odsłuch.

## 8. Werdykty per kwestia

| ID | Werdykt | Uwaga |
|---|---|---|
| S06-006 | PASS-WITH-NOTES | ucięty oddech po „też” (−50 dBFS), w montażu wyciszenie; okna +1,31 s |
| S06-003 | PASS | |
| S06-001 | PASS-WITH-NOTES | „pilny/pilne” do odsłuchu (pomiar skłania się ku „pilny”) |
| S06-002 | PASS | |
| P2-005 | PASS | |
| P2-008 | PASS-WITH-NOTES | chrypa (F0 ok. 100 Hz w ponad połowie ramek), odsłuch |
| P2-012 | PASS-WITH-NOTES | „Wiera” wg STT i start bez ciszy, odsłuch; przy „Wiera” ponowne nagranie |
| P2-013 | PASS | |
| P2-006 | PASS | |
| P3-003 | PASS | |
| P3-004 | PASS-WITH-NOTES | głos potwierdzony tylko przez voice_id i F0 (jedna sylaba) |
| S07-002 | PASS | |
| S07-005 | PASS-WITH-NOTES | „wu-ha-o” do odsłuchu (WY-03) |
| S09-005 | PASS-WITH-NOTES | MFCC bliżej Matta (rejestr niski), F0 kobiecy, odsłuch porównawczy z Martą |
| S09-008 | PASS-WITH-NOTES | wdech na początku (0,08–0,27 s), odsłuch, czy to nie drugie „C…” |
| S12-005 | PASS | cięcie czyste |

**Do ponownego nagrania bezwarunkowo: brak.** Warunkowo, po odsłuchu: P2-012 (jeśli „Wiera”) i S06-001 (jeśli „pilne”).
