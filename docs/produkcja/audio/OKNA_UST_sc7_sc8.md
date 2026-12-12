# Okna ust sc. 7 i sc. 8 z finalnego audio (ECHO-213)

> **ECHO-391 (R2): dyżurna/dyspozytorka wypada ze sceny 8 (E01-S06-001 NIEUŻYWANA, plik nagrania zostaje); telefon dzwoni na biurku Marty, odbiera siedząc. Opisy dyżurnej poniżej = historia. Wiersz UJ9-02 oraz „Marta idzie do telefonu” (przerwa S06-001→002) nieaktualne; okna ust Marty/Tomka bez zmian, czasy w nowym filmie wg planu przebudowy.**

Operator (AutoBot), 2026-12-09, temat KARTY-ECHO213-sc7-sc8. Wyzwalacz: ECHO-213; zgoda właściciela z 2026-12-09:
„Tak, ruszaj z czasami mówienia dla 7 i 8”. Plik zawiera pomiar. Okna obowiązujące dla wideo są w kartach
`docs/produkcja/wideo/KARTY_UJEC_P2.md` (A0.4) i `KARTY_UJEC_scena6.md` (A0.4).

## 1. Mapowanie i wersja obowiązująca

- **Sc. 7 w filmie = ujęcia UJ8-xx**, karta `KARTY_UJEC_P2.md` („Sekwencja w filmie: scena 7”, A0). **Sc. 8 w filmie = UJ9-xx**,
  karta `KARTY_UJEC_scena6.md` (nagłówek „Scena 6 [w filmie: scena 8]”). W `media/grafika_wyniki/E01_sc7_sc8/` jest to samo:
  `E01_SC07_UJ8-01_start`, `E01_SC08_UJ9-02_start`, `E01_SC08_UJ9-03_start`.
- **Sc. 7: v6** (`E01_SCENA07_audio_v6.flac`, stem `E01_SCENA07_stem_mowa_v6.flac`, oś `E01_SCENA07_os_v6.json`). Runda 6
  (luka muzyki 92–95,9 s, ECHO-206/214) dostała ocenę PASS-WITH-NOTES (`OCENA_AUDIO_sc7_r6.md`) i Final Control PASS
  (`FC_AUDIO_sc7_sc8.md`, punkt odniesienia v6). ECHO-213 wymienia v5, ale stem mowy v5 i v6 ma ten sam sha256
  (`652314…3855`). Dla okien ust wersje są więc równoważne. Nowszej wersji sc. 7 nie ma.
- **Sc. 8: v3** (`E01_SCENA08_audio_v3.flac`, stem `E01_SCENA08_stem_mowa_v3.flac`, oś `E01_SCENA08_os_v3.json`). Final Control
  PASS. Nowszej wersji nie ma.
- Długości wg ffprobe (miks = stem mowy): sc. 7 **147,792 s** (147,791688), sc. 8 **88,833 s** (88,833354). Suma odcinków
  montażu (out − in) ujęć z osi JSON: 147,792 i 88,833. Wyniki są zgodne.

## 2. Metoda

- Sygnał: **stem mowy** (mono, 48 kHz). Muzyka, tło i efekty nie wpływają na wynik.
- **Koniec okna:** `ffmpeg silencedetect` na stemie przy −35 i −40 dB, d = 0,2 s. Koniec mowy kwestii to początek ciszy po
  jej ostatnim odcinku. Obowiązuje **późniejszy** z dwóch wyników.
- **Start okna:** początek pierwszego odcinka mowy przy −40 dB (przy −35 różnica wynosi najwyżej 0,038 s). Sprawdziłem wdech:
  przy żadnej kwestii przed startem nie ma odcinka > −40 dBFS oddzielonego od mowy (ramki 10 ms, od 50 ms przed startem).
  Pierwsze 40–100 ms przeanalizowałem (płaskość widma, centroid, okresowość). Bezdźwięczny, nieokresowy początek mają
  P2-001 „Tu”, P2-006 i S06-005 „Co?” (afrykata, centroid 7–9 kHz), P2-014 „Pod”, S06-003 „Kiedy”, S06-008 „Tak” i P2-012
  „Vera”. To spółgłoski z początku tekstu, przy których usta się otwierają. **Wdechu nie wykryto.** Szum przed niektórymi
  startami (−44…−50 dBFS) leży poniżej progu i nie wchodzi do okna.
- **Przypisanie odcinków do kwestii:** pozycje plików z JSON (`start_pliku_s`–`koniec_pliku_s`) służą wyłącznie do wskazania,
  który odcinek sygnału należy do której kwestii. Wartości okien pochodzą tylko z sygnału.
- **Wyjątek P2-003 → P2-004** (ciąg „musimy — / — wbudować”): przerwa 0,09 s jest krótsza niż d = 0,2, więc silencedetect jej
  nie dzieli. Podział zrobiłem na ramkach szczytowych 10 ms. Vera: ostatnia ramka > −35 dB kończy się w 31,12 s, > −40 dB
  w 31,13 s. Marek: pierwsza ramka > −40 dB zaczyna się w 31,22 s.
- **Czas klipu** = czas sceny − `start_s` ujęcia + `in_s` (oś montażu z `os_v6.json` / `os_v3.json`). Tę samą oś karty dostały
  w tabeli A0.4.
- **Pauzy > 0,2 s:** cisze silencedetect wewnątrz kwestii. Podaję granice przy −40 dB (krótsza, ostrożniejsza pauza). Pauzy
  widoczne tylko przy −35 dB są oznaczone („tylko −35”): w tym miejscu słychać ciche wybrzmienie, więc domknięcie ust
  jest opcjonalne. Granicę tekstu w pauzie przypisałem według interpunkcji.
- **Granice słów/fraz:** segmenty mowy w ramkach szczytowych 10 ms (> −40 dBFS, przerwy ≥ 0,05 s, segment ≥ 30 ms). Bez
  wymuszonego dopasowania tekstu (forced alignment) słów w ciągłej mowie nie da się rozdzielić. Segmenty są więc granicami
  słów lub fraz wykrywalnymi w sygnale, a nie pełną transkrypcją czasową.
- Pomiar wykonałem własnymi skryptami poza repo (ffmpeg + numpy). Okien nie przepisywałem z kart, raportów ani JSON.

## 3. Tabela wszystkich kwestii (26)

| Sc. | Ujęcie | Kwestia (plik) | Kto mówi / kadr | Start −40 / −35 [s sceny] | Koniec −35 / −40 [s sceny] | **Okno [s sceny]** | Ujęcie na osi: start_s, in–out | **Okno [s klipu]** | Pauzy > 0,2 s [s klipu] i granica tekstu | Segmenty mowy (granice słów/fraz, przerwy ≥ 0,05 s) [s klipu] |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | UJ8-03 | E01-P2-001 (`E01-P2-001_v3.mp3`) | Vera — w kadrze (plan średni, sama) | 9,496 / 9,508 | 18,934 / 18,934 | **9,50–18,93** | 8,000; 0,000–12,125 | **1,50–10,93** | — | 1,50–1,86; 1,91–6,00; 6,06–7,59; 7,64–8,31; 8,36–8,71; 8,77–8,86; 8,91–9,06; 9,12–10,93 |
| 7 | UJ8-04 | E01-P2-002 (`E01-P2-002.mp3`) | Marek — w kadrze (zbliżenie, sam) | 22,124 / 22,134 | 28,530 / 28,558 | **22,12–28,56** | 20,125; 0,000–8,792 | **2,00–8,43** | 2,90–3,35 [„Masz rację.” / „Diabeł…”] | 2,00–2,91; 3,34–8,00; 8,05–8,43 |
| 7 | UJ8-05/06 | E01-P2-003 (`E01-P2-003.mp3`) | w kadrze oboje (zbliżona dwójka) | 29,418 / 29,418 | 31,120 / 31,130 | **29,42–31,13** | 28,917; 1,000–7,000 | **1,50–3,21** | 2,12–2,35 (tylko −35) [„Właśnie.” / „Więc musimy —” (tylko −35)] | 1,50–2,13; 2,27–3,21 |
| 7 | UJ8-05/06 | E01-P2-004 (`E01-P2-004.mp3`) | w kadrze oboje (zbliżona dwójka) | 31,220 / 31,220 | 33,125 / 33,167 | **31,22–33,17** | 28,917; 1,000–7,000 | **3,30–5,25** | 4,59–4,92 [„…filtr.” / „Tak.”] | 3,30–4,59; 4,91–5,24 |
| 7 | UJ8-08 | E01-P2-005 (`E01-P2-005_v2.mp3`) | Marek — w kadrze (plan średni); Vera nieostra przy krawędzi albo poza kadrem | 41,409 / 41,418 | 43,256 / 43,283 | **41,41–43,28** | 39,917; 0,000–3,750 | **1,49–3,37** | — | 1,49–1,98; 2,09–3,35 |
| 7 | UJ8-09 | E01-P2-006 (`E01-P2-006_v2.mp3`) | Vera — w kadrze (zbliżenie) | 44,029 / 44,029 | 44,510 / 44,583 | **44,03–44,58** | 43,667; 0,917–2,083 | **1,28–1,83** | — | 1,28–1,82 |
| 7 | UJ8-10 | E01-P2-007 (`E01-P2-007.mp3`) | Marek — w kadrze (zbliżenie) | 45,247 / 45,253 | 50,477 / 50,491 | **45,25–50,49** | 44,833; 1,083–8,000 | **1,50–6,74** | — | 1,50–3,47; 3,52–3,85; 3,90–4,32; 4,42–6,74 |
| 7 | UJ8-12 | E01-P2-008 (`E01-P2-008_v3.mp3`) | Vera — w kadrze (zbliżenie) | 57,256 / 57,256 | 59,687 / 59,767 | **57,26–59,77** | 55,750; 0,000–4,333 | **1,51–4,02** | — | 1,51–2,36; 2,41–3,73; 3,80–3,99 |
| 7 | UJ8-13 | E01-P2-009 (`E01-P2-009.mp3`) | Marek — w kadrze (zbliżenie) | 60,502 / 60,505 | 61,383 / 61,394 | **60,50–61,39** | 60,083; 1,083–6,000 | **1,50–2,39** | — | 1,50–2,39 |
| 7 | UJ8-16 | E01-P2-010 (`E01-P2-010.mp3`) | Marek — w kadrze (plan średni, twarz 3/4, wzrok w dół) | 75,300 / 75,306 | 78,519 / 78,530 | **75,30–78,53** | 74,000; 0,000–7,000 | **1,30–4,53** | 2,30–2,63 [„Jest późno.” / „Jutro…”] | 1,30–2,31; 2,62–4,53 |
| 7 | UJ8-17 | E01-P2-011 (`E01-P2-011_v3.mp3`) | Vera — w kadrze (plan średni) | 81,425 / 81,427 | 83,613 / 83,669 | **81,42–83,67** | 81,000; 1,083–7,000 | **1,51–3,75** | — | 1,50–1,56; 1,62–3,74 |
| 7 | UJ8-21 | E01-P2-012 (`E01-P2-012_v3.mp3`) | Marek — w kadrze (plan średni) | 101,188 / 101,226 | 104,434 / 104,476 | **101,19–104,48** | 99,917; 0,000–4,917 | **1,27–4,56** | 2,25–2,53 (tylko −35) [„Vera —” / „gdzie…” (tylko −35)] | 1,27–2,35; 2,51–2,54; 2,60–4,55 |
| 7 | UJ8-22 | E01-P2-013 (`E01-P2-013_v2.mp3`) | Vera — w kadrze (plan średni) | 105,335 / 105,336 | 108,101 / 108,111 | **105,33–108,11** | 104,833; 1,000–4,708 | **1,50–4,28** | — | 1,50–2,23; 2,30–2,59; 2,72–4,27 |
| 7 | UJ8-23 | E01-P2-014 (`E01-P2-014.mp3`) | Marek — w kadrze (plan średni-ogólny, usta małe) | 109,047 / 109,047 | 111,111 / 111,132 | **109,05–111,13** | 108,542; 1,000–7,000 | **1,51–3,59** | 2,72–2,98 (tylko −35) [„Pod czerwonym.” / „Już widzę.” (tylko −35)] | 1,51–1,73; 1,79–3,59 |
| 7 | UJ8-25 | E01-P2-015 (`E01-P2-015_v2.mp3`) | Aga — w kadrze (zbliżona dwójka z Verą) | 120,047 / 120,049 | 123,686 / 123,690 | **120,05–123,69** | 118,542; 0,000–5,167 | **1,51–5,15** | — | 1,51–2,04; 2,11–2,33; 2,45–4,46; 4,54–4,80; 4,86–5,15 |
| 7 | UJ8-26 | E01-P2-016 (`E01-P2-016.mp3`) | Vera — w kadrze (zbliżenie) | 124,099 / 124,099 | 126,321 / 126,336 | **124,10–126,34** | 123,708; 0,917–5,000 | **1,31–3,54** | 1,97–2,21 [„Powiedział?” / „To znaczy…”] | 1,31–1,98; 2,21–3,54 |
| 7 | UJ8-27 | E01-P2-017 (`E01-P2-017_v7.mp3`) | Aga — w kadrze (plan średni-ogólny KA, twarz z profilu ku tacie; trzy osoby) [ECHO-213 r2: było „profil, trzy osoby”] | 129,301 / 129,301 | 131,908 / 131,961 | **129,30–131,96** | 127,792; 0,000–5,000 | **1,51–4,17** | 1,67–1,88; 2,77–3,11 [wewnątrz „Pap-paaaa” (zwarcie p, odczyt z tekstu) / „Pappaaaaa.” / „Jutro park?”] | 1,51–1,68; 1,87–2,77; 3,10–3,57; 3,66–4,00; 4,08–4,17 |
| 7 | UJ8-28 | E01-P2-018 (`E01-P2-018.mp3`) | Marek — w kadrze (zbliżona dwójka z Agą) | 135,097 / 135,100 | 136,923 / 136,940 | **135,10–136,94** | 132,792; 0,000–7,000 | **2,31–4,15** | 3,17–3,43 [„Jutro park.” / „Obiecuję.”] | 2,31–2,99; 3,06–3,18; 3,49–4,15 |
| 8 | UJ9-02 **[WYPADA, ECHO-391: nie używać]** | E01-S06-001 (`E01-S06-001_v3.mp3`) | dyżurna — w kadrze (plan średni, sama) | 5,500 / 5,501 | 8,984 / 9,032 | **5,50–9,03** | 4,000; 0,000–8,000 | **1,50–5,03** | 3,92–4,38 [„…na wewnętrznym.” / „Numer trzy.”] | 1,50–2,13; 2,30–3,05; 3,12–3,93; 4,38–5,00 |
| 8 | UJ9-04 | E01-S06-002 (`E01-S06-002_v2.mp3`) | Marta — w kadrze (plan średni, sama) | 20,492 / 20,496 | 21,705 / 21,724 | **20,49–21,72** | 19,000; 0,000–5,000 | **1,49–2,72** | — | 1,49–2,72 |
| 8 | UJ9-06 | E01-S06-003 (`E01-S06-003_v2.mp3`) | Marta — w kadrze (duże zbliżenie) | 34,508 / 34,510 | 34,929 / 34,938 | **34,51–34,94** | 33,000; 0,000–11,000 | **1,51–1,94** | — | 1,51–1,94 |
| 8 | UJ9-07 | E01-S06-004 (`E01-S06-004.mp3`) | Marta — w kadrze (plan zbliżony z boku) | 45,505 / 45,507 | 47,453 / 47,484 | **45,51–47,48** | 44,000; 0,000–6,000 | **1,51–3,48** | 2,20–2,60 [„Rozumiem.” / „Przekażę dalej.”] | 1,50–2,20; 2,59–3,47 |
| 8 | UJ9-09 | E01-S06-005 (`031_1795776973_f0UqNzqYf8HyC83PXKbC.mp3`) | Tomek — w kadrze (dwójka z Martą) | 56,467 / 56,467 | 57,103 / 57,104 | **56,47–57,10** | 55,000; 0,000–2,417 | **1,47–2,10** | — | 1,47–2,09 |
| 8 | UJ9-10 | E01-S06-006 (`E01-S06-006_v4.mp3`) | Marta — w kadrze (zbliżenie) | 57,838 / 57,839 | 63,955 / 63,985 | **57,84–63,98** | 57,417; 1,083–8,000 | **1,50–7,65** | 4,73–5,00; 6,38–6,80 (tylko −35) [„…godzin.” / „ESA…” / „…kontaktu.” / „Z Piotrem też.” (tylko −35)] | 1,51–4,75; 5,11–6,39; 6,50–6,67; 6,80–7,65 |
| 8 | UJ9-11/12 | E01-S06-007 (`E01-S06-007.mp3`) | Tomek — w kadrze (zbliżenie) | 66,337 / 66,337 | 68,596 / 68,598 | **66,34–68,60** | 64,333; 1,000–5,583 | **3,00–5,26** | 4,09–4,43 [„Pewnie zakłócenia.” / „Zdarzało się.”] | 3,01–4,10; 4,43–5,27 |
| 8 | UJ9-13 | E01-S06-008 (`E01-S06-008.mp3`) | Marta — w kadrze (plan zbliżony) | 69,299 / 69,300 | 71,326 / 71,332 | **69,30–71,33** | 68,917; 1,083–6,000 | **1,47–3,50** | 2,13–2,42 [„Tak.” / „Pewnie zakłócenia.”] | 1,47–2,14; 2,42–3,50 |

„Kto mówi / kadr” pochodzi z sek. 4 kart (pole „Kadr”). We wszystkich 25 ujęciach z mową mówiący jest w kadrze, a w
UJ8-05/06 oboje mówiący. Kwestii spoza kadru brak. UJ8-23: plan średni-ogólny, usta są małe, okno obowiązuje bez zmian.

## 4. Sześć losowych okien z obliczeniem (random.Random(213), po 3 z każdej sceny)

- sc. 7, UJ8-08 E01-P2-005: start −40 = 41,409, −35 = 41,418; koniec −35 = 43,256, −40 = 43,283 → koniec = max = 43,283. Klip: 41,409 − 39,917 + 0,000 = 1,49; 43,283 − 39,917 + 0,000 = 3,37 → **1,49–3,37**.
- sc. 7, UJ8-23 E01-P2-014: start −40 = 109,047, −35 = 109,047; koniec −35 = 111,111, −40 = 111,132 → koniec = max = 111,132. Klip: 109,047 − 108,542 + 1,000 = 1,51; 111,132 − 108,542 + 1,000 = 3,59 → **1,51–3,59**.
- sc. 7, UJ8-12 E01-P2-008: start −40 = 57,256, −35 = 57,256; koniec −35 = 59,687, −40 = 59,767 → koniec = max = 59,767. Klip: 57,256 − 55,750 + 0,000 = 1,51; 59,767 − 55,750 + 0,000 = 4,02 → **1,51–4,02**.
- sc. 8, UJ9-09 E01-S06-005: start −40 = 56,467, −35 = 56,467; koniec −35 = 57,103, −40 = 57,104 → koniec = max = 57,104. Klip: 56,467 − 55,000 + 0,000 = 1,47; 57,104 − 55,000 + 0,000 = 2,10 → **1,47–2,10**.
- sc. 8, UJ9-02 E01-S06-001: start −40 = 5,500, −35 = 5,501; koniec −35 = 8,984, −40 = 9,032 → koniec = max = 9,032. Klip: 5,500 − 4,000 + 0,000 = 1,50; 9,032 − 4,000 + 0,000 = 5,03 → **1,50–5,03**.
- sc. 8, UJ9-04 E01-S06-002: start −40 = 20,492, −35 = 20,496; koniec −35 = 21,705, −40 = 21,724 → koniec = max = 21,724. Klip: 20,492 − 19,000 + 0,000 = 1,49; 21,724 − 19,000 + 0,000 = 2,72 → **1,49–2,72**.

## 5. Zgłoszenia (audio bez zmian)

- **Okno a cięcie:** wszystkie 26 okien mieszczą się w odcinkach montażu swoich ujęć i żadna kwestia nie przechodzi przez
  cięcie. Najmniejszy zapas ma **UJ8-25** (P2-015): mowa kończy się w 123,69 s, cięcie wypada w 123,708 s, zapas 0,02 s
  (mniej niż 1 klatka przy 24 kl./s). Ostatnia sylaba „parku!” trafia na ostatnią klatkę ujęcia. Nie przycinać UJ8-25
  przed out = 5,167 s. Zapas ≤ 0,40 s mają też UJ8-04 (0,36), UJ8-08 (0,38), UJ8-09 (0,25), UJ8-12 (0,32), UJ8-21 (0,36),
  UJ9-09 (0,31), UJ9-10 (0,35) i UJ9-11/12 (0,32).
- **Pary pytanie → odpowiedź > 1 s (ECHO-172/176):** P2-017 „Jutro park?” → P2-018 „Jutro park. Obiecuję.” **3,14 s**. Karta
  przewiduje tu akcję: UJ8-28 podnosi Agę w 0,3–1,8 s, przed mową. Inne pary z „?” mieszczą się w 1 s: P2-005 → 006
  0,75 s; P2-006 → 007 0,66 s; P2-012 → 013 0,86 s; S06-005 → 006 0,73 s. S06-003 „Kiedy?” ma odpowiedź w słuchawce, bez audio.
- **Inne odpowiedzi > 1 s (wszystkie z akcją zapisaną w karcie lub JSON):** P2-001 → 002 3,19 s („patrzy, milczy”,
  UJ8-03 → 04); P2-010 → 011 2,89 s (wyjątek w `os_v6.json`: stuka stosem o blat, UJ8-16); S06-006 → 007 2,35 s (Tomek
  patrzy 2 s, UJ9-11/12); S06-001 → 002 11,46 s (Marta idzie do telefonu, UJ9-03). Pozostałe przerwy > 1 s wypadają
  między ujęciami bez mowy lub przy zmianie miejsca: sc. 7 004 → 005 8,24; 009 → 010 13,91; 011 → 012 17,52 (laboratorium →
  kuchnia); 014 → 015 8,91; 016 → 017 2,96 (Marek wraca); sc. 8 002 → 003 12,78; 003 → 004 10,57; 004 → 005 8,98.
- **Różnice względem dotychczasowych okien kart (A0.3):** wynikają głównie z nowych nagrań (P2-001_v3, -005_v2, -006_v2,
  -008_v3, -011_v3, -012_v3, -013_v2, -015_v2, -017_v7, S06-001_v3, -002_v2, -003_v2, -006_v4) oraz z reguły „późniejszy
  koniec z −35/−40”. Największe: UJ8-03 11,37 → 10,93; UJ8-12 3,49 → 4,02; UJ8-27 3,95 → 4,17. UJ8-09 i UJ9-10 dostały okna
  po raz pierwszy (wcześniej „brak audio”).

## 6. Ruch ciała a efekty w zaakceptowanym audio (ECHO-213 r3, 2026-12-09)

**Źródło liczb (PORZADKI-sc7-sc8 r3):** kolumna „Dźwięk wg osi JSON” to `start_s`–`koniec_s` każdego efektu z `E01_SCENA07_os_v6.json` / `E01_SCENA08_os_v3.json`, przeliczone na sekundy klipu (− `start_s` ujęcia + `in_s`); kolumna „Kontrola” to tylko kontrola: plik źródłowy efektu (wycinek z JSON), ramki 10 ms do 20 dB od szczytu, położony na tej samej osi. Efektów kroków w audio nie ma.
[było: „Sygnał: stemy efektów `E01_SCENA07_stem_efekty_v6.flac` i `E01_SCENA08_stem_efekty_v3.flac`. Dla każdego efektu z osi JSON mierzyłem ramki 10 ms w odległości do 20 dB od szczytu, a wynik podaję w sekundach klipu.” — metody w kolumnie były pomieszane (stem / JSON), FC_PORZADKI_sc7_sc8 pkt 4]

| Ujęcie | Akcja w opisie karty | **Dźwięk wg osi JSON** [s klipu] | Kontrola (sygnał źródła, −20 dB) [s klipu] | Zgodne |
|---|---|---|---|---|
| UJ8-02 | strzałka 0–1,5; znak Very 1,5–3,0 | kreda: strzalka Marka 0,30–1,20; kreda: znak poprawki Very 1,85–2,75; kreda: krotkie stukniecie 2,44–2,84 | 0,30–1,16; 1,85–2,71; 2,60–2,65 | tak |
| UJ8-07 | Vera siada 0,8–1,8; Marek 1,5–3,0 | kreda odlozona na polke (2x) 0,20–0,82; krzeslo drewniane: Vera siada 1,30–1,90; krzeslo drewniane: Marek siada 2,40–3,00 | 0,20–0,76; 1,30–1,44; 2,40–2,83 | tak |
| UJ8-15 | wstaje 0,6–1,8; zgarnia kartki od 3,5, szelest do ok. 4,2 | krzeslo drewniane: Marek wstaje 0,90–2,26; kartki zgarniane z blatu 3,46–4,22 (wg ECHO-222; oś pliku efektu sięga 5,06, ogon cichy i poza out 5,0, przycięty w montażu) [ECHO-233: było 3,46–5,06] | 0,90–1,96; 3,60–4,17 | tak |
| UJ8-16 | składa 0–1,1; stuk 4,7; bierze stos 4,7–7,0 | kartki skladane w stos −0,04–0,96; stos kartek stukniety o blat 4,58–5,03; stos kartek brany w obie rece (P4: UJ8-16 1:1) 5,48–6,18 | 0,10–0,67; 4,70–4,76; 5,62–6,18 | tak |
| UJ8-17 | wstaje 3,5–4,9 (było 4,0–5,0 w r2) | krzeslo drewniane: Vera wstaje 3,50–4,86 | 3,50–4,13 | poprawione |
| UJ8-18 | klamka 0,8; drzwi zamknięte 2,7 | klamka i otwarcie drzwi 0,49–2,49; zamkniecie drzwi 2,63–4,11 | 0,80–1,44; 2,70–3,04 | tak |
| UJ8-20 | przewraca kartkę ok. 2,4 (r4: było 2,3; pierwotnie 2,5) | lyzka drewniana w garnku −0,07–4,13; kartka przewrocona 2,38–3,08 | 0,00–4,13; 2,52–3,08 | poprawione |
| UJ8-23 | kartki 3,6–4,3; wstaje 3,9–5,3 (było „w pauzie”) | lyzka w garnku (tlo, tylko w pauzach) 2,88–6,88; kartki odlozone na stol 3,46–4,26; krzeslo odsuniete (wstaje) 3,90–5,26 | 2,90–6,86; 3,60–4,17; 3,90–4,96 | poprawione |
| UJ8-24 | bieg 0,5–2,6 | bieg dziecka do kuchni 0,22–2,70 | 0,40–2,54 | tak |
| UJ8-27 | bieg Agi 0,3–1,3; wydruk 2,0–2,8 | bieg dziecka do taty 0,13–1,33; wydruk polozony na stole 2,05–2,65 | 0,31–1,22; 2,10–2,17 | tak |
| UJ8-28 | podnosi 0,3–1,8; śmiech od 4,2 | szelest ubran: podnosi Age 0,30–1,50; smiech Agi 4,25–7,05 | 0,40–1,35; 4,25–7,05 | tak |
| UJ9-03 | długopis 2,5–3,3; wstaje 3,3–4,3 | dlugopis odlozony na blat 2,89–3,34; krzeslo obrotowe: Marta wstaje 3,79–4,99 | 3,00–3,23; 3,80–4,58 | tak |
| UJ9-04 | zdejmuje słuchawkę 0,3–1,2 | sluchawka zdjeta z widelek 0,04–1,04 | 0,45–0,71 | tak |
| UJ9-07 | odwiesza 4,5–5,0 | sluchawka odlozona na widelki 4,20–5,20 | 4,80–4,86 | tak |
| UJ9-14 | siada 2,6–3,6, przysuwa 3,6–4,4 | krzeslo obrotowe: Marta siada 2,99–4,19 | 3,00–3,78 | tak |
| UJ9-17 | zaczyna pisać 2,0–3,0 | klawisze - powrot do pracy (jak sc. 6) 2,17–3,67 | 2,50–3,66 | tak |

**Ślad „było → jest” (PORZADKI-sc7-sc8):** dawna kolumna „Dźwięk (sygnał)” (pomiar na stemie) → kolumny oś + kontrola powyżej. Było m.in.: UJ8-02 kreda 0,30–1,15; 1,85–2,70; UJ8-07 krzesło 1,30–1,44; 2,40–2,60; UJ8-15 krzesło 0,90–1,96, kartki 3,46–4,22 [r4: było 3,60–5,16]; UJ8-16 0,10–0,67; 4,70; 5,60–6,15; UJ8-17 krzesło 3,50–4,13 (JSON 3,50–4,86); UJ8-18 0,80; 2,70; UJ8-20 szelest 2,27–3,21, pierwszy szczyt 2,28 (= łyżka), środek energii 2,75 → r2: kartka 2,38–3,08, szczyt 2,52; UJ8-23 kartki 3,64–4,36, krzesło 3,90–5,30 → r2: 3,46–4,26 i 3,90–5,26; UJ8-24 0,40–2,52; UJ8-27 0,30–1,21; 2,10; UJ8-28 0,40–1,35; 4,25; UJ9-03 3,00–3,22, krzesło 3,80–4,61; UJ9-04 0,45; UJ9-07 4,80; UJ9-14 krzesło 3,00–3,81; UJ9-17 klawisze 2,50–3,49.
