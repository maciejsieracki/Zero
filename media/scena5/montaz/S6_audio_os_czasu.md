# SCENA 6 (dawniej scena 5) — Centrum PSE, popołudnie, T−9: oś czasu audio (PODGLĄD do odsłuchu)

**Aktualna wersja: v2** — `media/scena5/montaz/S6_audio_podglad_v2.mp3` (73,7 s), oś czasu `S6_audio_podglad_v2.json`.
v2 = v1 + trzy efekty z ElevenLabs Sound Effects (ECHO-158): skrzyp krzesła obrotowego (UJ7-06, UJ7-15) i szelest kurtki
(UJ7-15); szczegóły w sek. 10. Odsłuch tylko nowych miejsc: `S6_odsluch_krzeslo_kurtka.mp3` (v2 27–34 s + 0,5 s ciszy + 67–73,7 s).
Poprzednia wersja v1 (`S6_audio_podglad.mp3/.json`) bez zmian.
Skrypt: `media/scena5/montaz/zloz_audio_S6_podglad.py` (buduje v2; `--v1` = bez nowych efektów; biblioteka
`narzedzia/zloz_audio_scen.py`). Płatne w v1: tylko kontrolne STT (ElevenLabs speech-to-text); w v2: 4 próbki efektów (sek. 10).

Wideo jeszcze nie istnieje: **to audio jest wzorcem**. Usta Marty mają się zacząć dokładnie w chwili „mowa od” (kolumna
„W klipie” = sekunda w generowanym klipie wg karty). Wszystkie kwestie w tempie 1,0 (żadnego przyspieszania).

## 1. Montaż — ujęcia (wycinki z klipów o długości z kart)

| Ujęcie | Klip z karty (s) | Wycinek w klipie (s) | Czas w scenie (s) |
|---|---|---|---|
| UJ7-01 sala, Marta przy konsoli | 4 | 0,0–4,0 | 0,0–4,0 |
| UJ7-02 Marcin przez radio | 12 | 0,0–8,9 | 4,0–12,9 |
| UJ7-03 „Daj mi pół godziny…”, zdejmuje słuchawki | 9 | 1,0–9,0 | 12,9–20,9 |
| UJ7-04 telefon wibruje, dłoń odbiera | 4 | 0,0–4,0 | 20,9–24,9 |
| UJ7-05 „Hej. Co tam?” | 5 | 0,5–3,9 | 24,9–28,3 |
| UJ7-06 Karolina „Mamo, byliśmy…” | 7 | 1,1–5,5 | 28,3–32,7 |
| UJ7-07 „Tej w Zachęcie?” | 5 | 1,1–3,3 | 32,7–34,9 |
| UJ7-08 Karolina „…przypomina tatę” | 10 | 1,1–8,0 | 34,9–41,8 |
| UJ7-09/10 cisza, „I co? Przypomina?” | 8 | 1,0–6,8 | 41,8–47,6 |
| UJ7-11 Karolina „Nie wiem…” | 9 | 1,1–6,3 | 47,6–52,8 |
| UJ7-12 „Tak. Idź oglądać wystawę…”, rozłącza | 9 | 1,1–9,0 | 52,8–60,7 |
| UJ7-13 chwila, która zostaje | 4 | 1,0–4,0 | 60,7–63,7 |
| UJ7-14 SMS do Agi | 5 | 0,0–5,0 | 63,7–68,7 |
| UJ7-15 chowa telefon, wraca do monitorów | 5 | 0,0–5,0 | 68,7–73,7 |

Wycinki = plan (`PLAN_scena5_szczegolowy.md` sek. 7) z poprawkami z kart (karty nowsze). Długości klipów do generowania bez zmian (96 s).

## 2. Oś czasu — kwestie i efekty

Poziomy: Marta w kadrze −26 LUFS; Marcin (radio) i Karolina (telefon) −28 LUFS po filtrze pasmowym; tło −45 LUFS.

| Czas w scenie (s) | Ujęcie | W klipie (s) | Zdarzenie / kwestia | Plik | Poziom |
|---|---|---|---|---|---|
| 0,0–73,7 | całość | — | tło sali (klawiatury, kliknięcia; bez buczenia, bez głosów), pętla 0–21 s z przenikaniem 1 s | `efekty/S2_tlo_biuro_bez_buczenia.mp3` | −45 LUFS |
| 3,55–3,90 | UJ7-01 | 3,55 | trzask radia — wejście (tymczasowy, syntetyczny) | lokalnie (ffmpeg) | szczyt −40 dBFS |
| 5,25–12,65 | UJ7-02 | 1,25–8,65 | cichy szum radia pod głosem Marcina (tymczasowy, syntetyczny) | lokalnie (ffmpeg) | −50 LUFS |
| **5,50–12,36** | UJ7-02 | **1,50–8,36** | MARCIN (radio): „Izolacja wygląda na R-17 jak myśleliśmy. Mogę naprawić ale potrzebuję zgody na odłączenie czasowe.” | `085_…QBrx0BLJ7UoB64g0G1Pe.mp3` | −28 LUFS |
| 7,0–9,5 | UJ7-02 | 3,0–5,5 | Marta wpisuje notatkę na klawiaturze | wycinek tła `S2_tlo_biuro…` 1,5–4,0 s | −47 LUFS |
| 12,55–12,80 | UJ7-02 | 8,55 | trzask radia — koniec (tymczasowy) | lokalnie | szczyt −42 dBFS |
| **13,40–16,36** | UJ7-03 | **1,50–4,46** | MARTA: „Daj mi pół godziny. Sprawdzę obciążenie na odcinku.” | `094_…LGAjeUktkHHq6PLfrjEH.mp3` | −26 LUFS |
| 20,20 | UJ7-03 | 8,30 | słuchawki kładzione na blat (zastępczo: stuknięcie zeszytu) | `efekty_S5/S5_zeszyt_na_blat_v2.mp3` | szczyt −34 dBFS |
| **21,10–23,10** | UJ7-04 | **0,20–2,20** | wibracja telefonu — start = rozświetlenie ekranu z karty | `dzwieki_dodatkowe/S1_telefon_wibracja.mp3` | −36 LUFS |
| **25,90–27,64** | UJ7-05 | **1,50–3,24** | MARTA (odbiera, miękko): „Hej. Co tam?” | `089_…ALav1qmrEMc9xwPdiETi.mp3` | −26 LUFS |
| **28,70–31,90** | UJ7-06 | **1,50–4,70** | KAROLINA (telefon): „Mamo, byliśmy z Michałem na tej wystawie o której mówiłam.” | `091_…B6YCwMNVFJy3ntNMuodw.mp3` | −28 LUFS |
| 31,90–32,45 | UJ7-06 | 4,70–5,25 | **(v2)** skrzyp krzesła obrotowego — koniec obrotu o ok. 30° od monitorów; akcent 32,00–32,25, **po** ostatnim słowie Karoliny (bez nakładania na mowę) | `sfx/S6_krzeslo_obrotowe_skrzyp_v1.mp3` 0,50–1,05 s | −40 LUFS |
| **33,10–34,28** | UJ7-07 | **1,50–2,68** | MARTA: „Tej w Zachęcie?” | `079_…DUj0AFdoXlBRDl2S1HU8.mp3` | −26 LUFS |
| **35,30–41,24** | UJ7-08 | **1,50–7,44** | KAROLINA (telefon): „Tak. I jest jeden obraz, ten wielki z wodospadem, i Michał powiedział, że mu przypomina tatę.” | `081_…sxfHPfG3njPSF8gdpicQ.mp3` | −28 LUFS |
| 41,24–45,30 | UJ7-08 → 09/10 | 7,44 → 4,50 | **cisza po stronie Marty: 4,06 s** (0,56 s końcówki UJ7-08 + 3,0 s ciszy + 0,5 s na wdech); samo tło | — | tło −45 LUFS |
| **45,30–47,02** | UJ7-09/10 | **4,50–6,22** | MARTA (innym głosem): „I co? Przypomina?” | `093_…lLXPIVe5mn6EXn8KDrwU.mp3` | −26 LUFS |
| **48,00–52,26** | UJ7-11 | **1,50–5,76** | KAROLINA (telefon): „Nie wiem. Może trochę. Mamo — wszystko dobrze?” (plik od 0,46 s — wycięte dodatkowe „Mhm.”) | `092_…u4glfqDuN9gkcoGVnWwf.mp3` | −28 LUFS |
| **53,20–57,20** | UJ7-12 | **1,50–5,50** | MARTA: „Tak. Idź oglądać wystawę. Dobranoc kochanie.” | `084_…F4u3RAU12W9AuY4nTPpJ.mp3` | −26 LUFS |
| 59,0–59,7 | UJ7-12 | 7,3–8,0 | rozłączenie kciukiem — **bez dźwięku** (karta: „klik rozłączenia — nie dodajemy”) | — | — |
| 57,2–64,5 | UJ7-12 → 14 | — | chwila po rozłączeniu: 7,3 s samego tła | — | tło −45 LUFS |
| 64,50 | UJ7-14 | 0,80 | służbowy telefon kładziony na blat (zastępczo: stuknięcie zeszytu) | `efekty_S5/S5_zeszyt_na_blat_v2.mp3` | szczyt −38 dBFS |
| 65,9–67,9 | UJ7-14 | 2,2–4,2 | stuknięcia kciuków (SMS do Agi), pauza przed ostatnim (tymczasowe, syntetyczne) | lokalnie (ffmpeg) | szczyt −40 dBFS |
| 69,55–70,70 | UJ7-15 | 0,85–2,00 | **(v2)** szelest kurtki — telefon wsuwany do prawej kieszeni (ruch K 1,0–2,0) | `sfx/S6_kurtka_szelest_v1.mp3` 0–1,15 s | −40 LUFS |
| 70,70–71,90 | UJ7-15 | 2,00–3,20 | **(v2)** skrzyp krzesła obrotowego — obrót z powrotem do monitorów | `sfx/S6_krzeslo_obrotowe_skrzyp_v1.mp3` 0–1,2 s | −39 LUFS |
| 72,2–73,7 | UJ7-15 | 3,5–5,0 | klawisze — powrót do pracy | wycinek tła `S2_tlo_biuro…` 9,0–10,5 s | −47 LUFS |
| 71,7–73,7 | UJ7-15 | 3,0–5,0 | wyciszenie tła 2 s (pod DISSOLVE/CUT do P2, Q-03) | — | — |

Przerwy między kwestiami: 1,04 / (akcja: słuchawki, telefon) / 1,06 / 1,20 / 1,02 / **4,06 (cisza ze scenariusza)** / 0,98 / 0,94 s.

## 3. Okna mowy: nagranie vs karta

„Mowa od” = początek mowy w pliku (obwiednia RMS, ramka 20 ms ≥ szczyt −20 dB) ustawiony na początek okna z karty.

| ID | Postać | Mowa w scenie (s) | Okno z karty w scenie (s) | Koniec: różnica | Mowa netto (s) |
|---|---|---|---|---|---|
| E01-S05-001 | MARCIN | 5,50–12,36 | 5,50–12,45 | −0,09 | 6,86 |
| E01-S05-002 | MARTA | 13,40–16,36 | 13,40–16,67 | −0,31 | 2,96 |
| E01-S05-003 | MARTA | 25,90–27,64 | 25,90–27,76 | −0,12 | 1,74 |
| E01-S05-004 | KAROLINA | 28,70–31,90 | 28,70–32,17 | −0,27 | 3,20 |
| E01-S05-005 | MARTA | 33,10–34,28 | 33,10–34,38 | −0,10 | 1,18 |
| E01-S05-006 | KAROLINA | 35,30–41,24 | 35,30–41,32 | −0,08 | 5,94 |
| E01-S05-007 | MARTA | 45,30–47,02 | 45,30–47,10 | −0,08 | 1,72 |
| E01-S05-008 | KAROLINA | 48,00–52,26 | 48,00–52,77 | −0,51 (wycięte „Mhm.”) | 4,26 |
| E01-S05-009 | MARTA | 53,20–57,20 | 53,20–57,24 | −0,04 | 4,00 |

Żadna kwestia nie jest dłuższa niż okno — nie trzeba wydłużać żadnego ujęcia.

**Momenty słów do reakcji w obrazie (czas w klipie):** UJ7-02 „jak myśleliśmy” 3,74–4,50 (karta: kiwnięcie ok. 2,8 → przesunąć
na ok. 4,5), „zgody na odłączenie” 6,86–7,88 (karta 7,5 — zgodne); UJ7-03 „pół godziny” 1,96–2,58, „Sprawdzę” od 2,98;
UJ7-08 „przypomina tatę” 6,56–7,48 (karta 7,0–7,5 — zgodne); UJ7-09/10 „I co?” 4,50–4,86, „Przypomina?” 5,46–6,12;
UJ7-11 „wszystko dobrze?” 4,98–5,72 (karta: brwi ok. 4,5 → przesunąć na ok. 5,0); UJ7-12 „Dobranoc kochanie” 4,50–5,48.

## 4. Kontrola tekstu (STT ElevenLabs scribe_v1, język polski)

| ID | Tekst ze scenariusza | STT | Wynik |
|---|---|---|---|
| 001 | Izolacja wygląda na R-17 jak myśleliśmy. Mogę naprawić ale potrzebuję zgody na odłączenie czasowe. | Izolacja wygląda na R17, jak myśleliśmy. Mogę naprawić, ale potrzebuję zgody na odłączenie czasowe. | OK („er-siedemnaście”) |
| 002 | Daj mi pół godziny. Sprawdzę obciążenie na odcinku. | identycznie | OK |
| 003 | Hej. Co tam? | Hej, co tam? | OK („Hej” przeciągnięte, jak w karcie) |
| 004 | Mamo, byliśmy z Michałem na tej wystawie o której mówiłam. | identycznie | OK (forma żeńska „mówiłam”; ostatnie słowo nie jest ucięte — kończy się 3,28 s, plik 3,44 s) |
| 005 | Tej w Zachęcie? | identycznie | OK |
| 006 | Tak. I jest jeden obraz, ten wielki z wodospadem, i Michał powiedział, że mu przypomina tatę. | identycznie (kropka po „wodospadem”) | OK |
| 007 | I co? Przypomina? | identycznie | OK (pauza 0,62 s po „I co?” — jak w karcie) |
| 008 | Nie wiem. Może trochę. Mamo -- wszystko dobrze? | **Mhm.** Nie wiem. Może trochę. Mamo, wszystko dobrze? | **ODCHYLENIE: dodatkowe „Mhm.” 0,10–0,46 s** — w miksie wycięte; po wycięciu STT: „Nie wiem. Może trochę. Mamo, wszystko dobrze?” |
| 009 | Tak. Idź oglądać wystawę. Dobranoc kochanie. | Tak. Idź oglądać wystawę. Dobranoc, kochanie. | OK (pauzy 0,60 i 0,84 s) |
| tło | — | [dźwięk pisania na klawiaturze] | OK, bez głosów |
| efekty | — | wibracja / stuknięcie / szelest | OK, bez głosów |
| cały miks | — | wszystkie 9 kwestii w kolejności scenariusza, poza nimi tylko [klawiatura] i [wibracje telefonu] | OK |

## 5. Poziomy w gotowym miksie (pomiar w miksie, EBU R128)

| Element | Integralny (LUFS) | Maks. chwilowy (LUFS) |
|---|---|---|
| Marta 002 / 003 / 005 / 007 / 009 (z tłem) | −26,6 / −25,7 / −26,0 / −26,8 / −26,3 | −21,2 … −24,2 |
| Marcin 001 (z szumem radia i tłem) | −28,3 | −24,5 |
| Karolina 004 / 006 / 008 | −28,5 / −28,4 / −28,3 | −23,1 … −24,1 |
| tło samo (0,5–3,5 s) / w ciszy 3 s / po rozłączeniu | −43,4 / −42,9 / −46,2 | ok. −37 |
| wibracja telefonu | −35,6 | −33,8 (10 dB ciszej niż mowa) |
| słuchawki na blat / telefon na blat / kciuki | −48,5 / −53,5 / −50,5 | ≤ −46,7 |
| klawisze Marty (UJ7-02 / UJ7-15) | ok. −47 | ≤ −44,4 |
| (v2) skrzyp UJ7-06 / kurtka / skrzyp UJ7-15 (z tłem) | −40 / −40 / −39 (sam efekt) | −40,5 / −39,2 / −36,8 |
| **cały miks** | **v1 −28,4; v2 −28,6** | true peak **−8,4 dBFS** w obu (przesteru brak) |

Pasmo < 200 Hz w samym tle: −70 LUFS (brak buczenia). Krawędzie każdego pliku: fade 10–30 ms (bez trzasków; jedyne ostre
impulsy w miksie to zamierzone stuknięcia kciuków 65,9–67,9 s).

## 6. Zmiany względem kart / planu

1. Wycinki montażowe wg planu sek. 7, z kartami: UJ7-09/10 od 1,0 s (plan 1,5), UJ7-14 0–5 s (plan 0–6), UJ7-15 0–5 s.
2. UJ7-11 kończy się na 6,3 s klipu (plan 6,8): po wycięciu „Mhm.” kwestia 008 kończy się 0,51 s wcześniej; inaczej przerwa
   przed „Tak.” byłaby 1,46 s. Akcja z karty 6,3–9,0 („patrzy przed siebie, palce zaciskają się”) wypada z montażu.
3. Okno Karoliny w UJ7-11: 1,50–5,76 (karta 1,50–6,27).
4. Reakcje w obrazie do przesunięcia (sek. 3): kiwnięcie w UJ7-02 z ok. 2,8 na ok. 4,5 s; brwi w UJ7-11 z ok. 4,5 na ok. 5,0 s.
5. Żadne ujęcie nie zostało wydłużone, żadna kwestia nie jest przyspieszona ani zwolniona.

## 7. Braki (v1: niczego nie generowałem; v2: tylko krzesło i kurtka — pakiet pozostałych efektów NIE, ECHO-158 2B)

| Brak | Opis do ewentualnego wygenerowania | Szacunkowy koszt |
|---|---|---|
| gwar lokalu pod Karoliną („cicho, jakby z knajpy”) | „quiet café interior, soft murmur of a few people, cups, no music, no intelligible words”, 10 s, pętla | efekt ElevenLabs — cena za sekundę efektu nie jest w dokumentacji projektu (do odczytania w aplikacji przed generowaniem); obecnie brak w miksie |
| gwar rozmów sali (uwaga właściciela B24: „normalny biurowy harmider”) | „busy control room, muffled unintelligible chatter of many operators, keyboards, no phones ringing, no hum”, 20–30 s | jw.; obecne tło ma tylko klawiatury |
| oddech Marty przed „I co? Przypomina?” (karta: „tylko jeśli właściciel zaakceptuje”) | cichy wdech kobiety, 0,4 s | jw. (albo bez kosztu: wycinek oddechu z istniejących nagrań Marty — do odsłuchu) |
| ~~skrzyp krzesła, szelest kurtki~~ | **wygenerowane w v2 (ECHO-158), sek. 10** | — |
| słuchawki odkładane na blat; telefon kładziony na blat | „headset placed on an office desk, soft plastic tap”; „smartphone placed face down on a desk” | jw.; obecnie zastępczo stuknięcie zeszytu |
| stuknięcia kciuków w ekran; szum/trzask radia | „thumbs tapping on a phone glass screen, slow”; „two-way radio squelch and soft static” | jw.; obecnie tymczasowe syntetyczne (ffmpeg, bez kosztu) |
| (opcjonalnie) nowa wersja 008 bez „Mhm.” | „Nie wiem. Może trochę. [pause] Mamo, wszystko dobrze?” (głos Karoliny, Natalia) | TTS 1 kredyt/znak: ok. 50 znaków + tagi ≈ 100 kredytów — niepotrzebne, jeśli wycięcie wystarczy |

## 8. Pytania do właściciela

- **P1 Długość sceny:** jest 73,7 s; scenariusz „ok. 2 min”, karty 96 s klipów. A) zostawić 73,7 s (proponuję — dialog jest
  stały, dłuższe przerwy łamią zasadę „przerwa ≤ 1 s”); B) wydłużyć tylko chwile bez dialogu (UJ7-01, UJ7-13, UJ7-15) do ok. 85 s;
  C) pełne klipy z kart (96 s, przerwy w rozmowie 2–5 s).
- **P2 Cisza przed „I co? Przypomina?”:** jest 4,06 s. A) zostawić (karty); B) skrócić UJ7-08 do 7,6 s → ok. 3,6 s; C) wejście
  UJ7-09/10 od 1,5 s → ok. 3,5 s (jak w planie).
- **P3 „Mhm.” Karoliny w 008:** A) wycięte (tak jest w miksie); B) zostawić (naturalne zawahanie, UJ7-11 do 6,8 s); C) nowe nagranie.
- **P4 Oddech przed „I co?”:** A) bez (tak jest); B) wycinek z istniejących nagrań Marty (bez kosztu); C) nowy efekt (płatny).
- **P5 Gwar lokalu pod Karoliną:** A) bez (tak jest); B) wygenerować gwar kawiarni i podłożyć ok. −50 LUFS w paśmie telefonu;
  C) użyć tła ulicy ze sceny 1 w paśmie telefonu (to nie jest „knajpa” — nie polecam).
- **P6 Tło pod kwestiami:** A) stałe −45 LUFS (tak jest); B) ściszane o 6 dB pod mową (plan sek. 2a); C) ściszone tylko w 3 s ciszy (D8).
- **P7 Rozłączenie:** A) bez dźwięku (karta; tak jest); B) ciche stuknięcie kciuka; C) sygnał końca połączenia.
- **P8 Efekty tymczasowe (szum radia, kciuki):** A) zostawić; B) usunąć; C) zastąpić wygenerowanymi (koszt jak w sek. 7).

## 9. Inne ustalenia z kontroli

- **Tło `media/elevenlabs_projekt/tla/S6_tlo_PSE_2026-12-05T09-01-58.mp3` zawiera zrozumiałe słowa** (STT: „Tak. Siedzi? To masz
  tą ręką.”) i buczenie (pasmo < 200 Hz: −47 LUFS). Tu nieużyte; używa go stary skrypt sceny 2 (`narzedzia/zloz_audio_scen.py`,
  `SCENA2_audio_pelne_v2`). Pozostałe dwa pliki `S6_tlo_PSE_*` — STT: tylko kliknięcia myszy.
- `dzwieki_dodatkowe/S1_telefon_wibracja.mp3`: po dekodowaniu szczyt +2,9 dBFS (przester w źródle) i pierwsza próbka 0,86
  (trzask na starcie); to jedno ciągłe brzęczenie 1,7 s, nie dwa impulsy. W miksie: −36 LUFS, wejście 10 ms — trzasku brak.
- Marta = głos „Alicja” (jak w scenach 1–2). W historii są też wersje głosem „Aleksandra AGK” (pliki 095–100) — nieużyte;
  097 ma dodatkowe słowo („Hej, kochanie. Co tam?”).
- Nagrania Marty 007 i 009 są ciche w źródle (−35 LUFS) i podniesione o ok. 9 dB do −26 LUFS — sprawdzić odsłuchem szum.
  Nagrania Marty pochodzą z tej samej partii co stare kwestie sceny 2, które właściciel uznał za „z pudełka”; tu dodana ta
  sama korekcja co w sc. 2 (−4 dB 400 Hz, +2 dB 3,5 kHz), bez izolatora głosu (płatny).
- Plan sek. 7 i karty różnią się długościami klipów (UJ7-02 10/12 s, -06 6/7, -08 9/10, -11 8/9, -14 6/5) i czasami
  (ekran telefonu 0,3/0,2 s; kciuki 2,6–4,8/2,2–4,2 s) — przyjęte karty (nowsze).

## 10. v2 — skrzyp krzesła i szelest kurtki (ECHO-158)

Zgoda właściciela: ECHO-158 3A (wyłącznie krzesło i kurtka, ok. 0,10 USD). ElevenLabs Sound Effects, 2 próbki każdego efektu:

| Plik (`media/scena5/montaz/sfx/`) | Polecenie | Długość | Analiza | Wybór |
|---|---|---|---|---|
| `S6_krzeslo_obrotowe_skrzyp_v1.mp3` | „subtle creak of an office swivel chair rotating slowly, quiet indoor, no voices” | 1,5 s | jeden ciągły skrzyp narastający 0–0,85 s, potem cisza; −34,7 LUFS, szczyt −11,5 dBFS | **wybrany** (płynny jak powolny obrót) |
| `S6_krzeslo_obrotowe_skrzyp_v2.mp3` | jw. | 1,5 s | poszarpany (4 osobne trzaski z przerwami do −71 dB), −39,2 LUFS | odrzucony |
| `S6_kurtka_szelest_v1.mp3` | „soft fabric rustle of a nylon jacket as a phone slides into a pocket, close, quiet, no voices” | 1,2 s | równy szelest 0,2–0,9 s (jak wsuwanie), −39,9 LUFS, szczyt −27,2 dBFS | **wybrany** |
| `S6_kurtka_szelest_v2.mp3` | jw. | 1,2 s | szelest gaśnie po 0,5 s (krótszy niż ruch 1 s), −42,6 LUFS | odrzucony |

Kontrola wszystkich czterech: brak głosów (autokorelacja 80–400 Hz: kurtka ≤ 0,22; skrzyp do 0,58 — to ton skrzypu, nie
mowa), brak buczenia (pasmo < 200 Hz ≤ 1% widma), brak szumu tła poza zdarzeniem.

Umieszczenie: UJ7-06 — wariant z narostem od 31,35 s nakładał się na końcówkę „mówiłam” (stosunek mowa/efekt tylko 5,6 dB),
więc narost wycięto, efekt startuje 31,90 s (koniec mowy), akcent 32,00–32,25 s (koniec obrotu S 30,7–32,2). UJ7-15 — kurtka
69,55–70,70, skrzyp 70,70–71,90 (obrót K 2,0–3,2), przed klawiszami 72,2. Fade na brzegach 5–30 ms, filtr górnoprzepustowy 120 Hz.

Kontrola v2 względem v1: długość 73,7 s (identyczna); 9 kwestii w tych samych czasach (oś czasu identyczna, korelacja w oknach
mowy: przesunięcie 0 próbek; r = 1,000, wyjątek 001: r = 0,995 — losowy syntetyczny szum radia, generowany przy każdym
złożeniu); Karolina 004 (28,70–31,90): poziom v1 −28,71 dB = v2 −28,71 dB, efekt w tym oknie < −96 dB (brak nakładania);
cały miks −28,4 → −28,6 LUFS (bramkowanie R128: ciche bloki z efektami przechodzą bramkę względną), true peak −8,4 dBFS.

Kredyty ElevenLabs (odczyt `GET /v1/user/subscription`): przed 32 754 / po 32 814 → **60 kredytów** za 4 próbki
(ok. 0,01–0,02 USD przy planie Creator; mieści się w zgodzie 0,10 USD).
