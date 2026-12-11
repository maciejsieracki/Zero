# E01 — realne czasy mowy wszystkich kwestii (ECHO-104)

> **Aktualizacja 2026-12-07 (ECHO-148):** kwestia E01-P1-012 (Vera, UJ3-16) zmieniona w ECHO-147 na „Uczyłam się przed wyjazdem. Poza tym mój tata pochodzi z Polski.” — nagranie w filmie `media/elevenlabs_nowe/E01_P1_vera/E01-P1-012_VERA_tata_z_Polski_take2.mp3` (4,27 s; mowa w klipie UJ3-16 1,54–5,82 s). Wiersz E01-P1-012 niżej opisuje stare nagranie (`034_…`) i nie obowiązuje. Kwestie sceny z Karoliną i Michałem w filmie (v21, audio v10, w odcinku od ECHO-149): `REGENERACJA_sceny_1.md`, sekcja 8.

Pomiar: `python3 narzedzia/czasy_realne_E01.py` (ffmpeg silencedetect -40 dB / 0,15 s). **Okno ust w pliku** = od-do mowy liczone od początku pliku MP3; przy układaniu ujęcia dodaj moment wejścia pliku na osi ujęcia (pre-roll 1 s, §12). Kwestie oznaczone „wiele” leżą w jednym pliku z innymi (nagranie dialogu) — okno dotyczy całego pliku.

## Podsumowanie scen

| Scena | Kwestie | Z nagraniem | Cel mowy (s) | Realna mowa netto (s) | Różnica (s) |
|---|---|---|---|---|---|
| SCENA 1 | 12 | 12 | 26.0 | 32.3 (z 12 pojedynczych) | +6.3 |
| SCENA 2 | 8 | 8 | 20.0 | 22.2 (z 8 pojedynczych) | +2.2 |
| SCENA P1 | 13 | 13 | 36.8 | 54.7 (z 13 pojedynczych) | +17.9 |
| SCENA 3 | 1 | 1 | 1.5 | 1.4 (z 1 pojedynczych) | -0.1 |
| SCENA 4 | 11 | 11 | 26.4 | 30.3 (z 11 pojedynczych) | +3.9 |
| WSTAWKA MEDIALNA T-10 | 1 | 1 | 12.8 | 17.0 (z 1 pojedynczych) | +4.2 |
| SCENA 5 | 9 | 9 | 29.0 | 33.5 (z 9 pojedynczych) | +4.5 |
| SCENA P2 | 18 | 18 | 44.2 | 55.5 (z 18 pojedynczych) | +11.3 |
| SCENA 6 | 8 | 8 | 13.5 | 17.4 (z 8 pojedynczych) | +3.9 |
| SCENA P3 | 25 | 25 | 38.9 | 47.1 (z 24 pojedynczych) | +8.9 |
| SCENA 7 | 5 | 5 | 23.6 | 26.5 (z 4 pojedynczych) | +3.3 |
| WSTAWKA MEDIALNA T-5 | 1 | 1 | 8.0 | 12.1 (z 1 pojedynczych) | +4.1 |
| SCENA P4 | 1 | 1 | 1.0 | 0.7 (z 1 pojedynczych) | -0.3 |
| SCENA 9 | 9 | 9 | 16.9 | 13.4 (z 8 pojedynczych) | -2.0 |
| SCENA 10 | 1 | 1 | 2.5 | 2.4 (z 1 pojedynczych) | -0.1 |
| SCENA 11 | 6 | 6 | 22.6 | 22.1 (z 6 pojedynczych) | -0.5 |
| SCENA 12 | 13 | 13 | 29.3 | 23.2 (z 13 pojedynczych) | -6.1 |
| SCENA 13 | 5 | 5 | 11.1 | 9.2 (z 5 pojedynczych) | -1.8 |
| WSTAWKA MEDIALNA T-1 | 1 | 1 | 5.5 | 5.4 (z 1 pojedynczych) | -0.1 |
| SCENA 14 — ZERO DAY | 2 | 2 | 9.0 | 11.2 (z 2 pojedynczych) | +2.2 |

## SCENA 1

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S01-001 | KAROLINA | Skąd ty w ogóle masz takie rzeczy. | 2.5 | 2.85 | 0.00–2.55 | 2.55 | +0.05 | historia wlasciciela |
| E01-S01-002 | MICHAŁ | Mama kupiła na świętego Mikołaja. Powiedziałem, że ładny. | 2.9 | 3.79 | 0.00–3.51 | 3.51 | +0.64 | historia wlasciciela |
| E01-S01-003 | KAROLINA | Mikołaj przynosi dzieciom do szóstego roku życia. | 2.5 | 3.00 | 0.00–3.00 | 3.00 | +0.50 | historia wlasciciela |
| E01-S01-004 | MICHAŁ | A mi przynosi do teraz, bo mama mówi, że jestem grzeczny. | 4.0 | 4.13 | 0.00–3.75 | 3.75 | -0.25 | historia wlasciciela |
| E01-S01-005 | KAROLINA | Moja mama. | 0.8 | 1.15 | 0.00–0.86 | 0.86 | +0.11 | historia wlasciciela |
| E01-S01-006 | MICHAŁ | No weź, odbierz. | 0.8 | 2.69 | 0.00–2.69 | 2.69 | +1.94 | historia wlasciciela |
| E01-S01-007 | KAROLINA | Mamo -- tak, już wychodziłam, wiem, że -- | 2.2 | 3.40 | 0.00–3.18 | 3.18 | +0.93 | historia wlasciciela |
| E01-S01-008 | MARTA | Karolina, czy wzięłaś klucze od piwnicy, bo -- | 2.5 | 3.47 | 0.00–3.22 | 3.22 | +0.72 | historia wlasciciela |
| E01-S01-009 | KAROLINA | Mamo, mam zajęcia za osiem minut. | 2.2 | 3.00 | 0.00–2.80 | 2.80 | +0.55 | historia wlasciciela |
| E01-S01-010 | MARTA | Tak, tak, dobrze, to do wieczora. | 2.2 | 3.32 | 0.00–3.09 | 3.09 | +0.84 | historia wlasciciela |
| E01-S01-011 | MICHAŁ | No to co, kawa po wykładzie? | 2.2 | 2.35 | 0.00–2.04 | 2.04 | -0.21 | historia wlasciciela |
| E01-S01-012 | KAROLINA | Kawa po wykładzie. | 1.1 | 2.04 | 0.17–1.74 | 1.57 | +0.44 | historia wlasciciela |

## SCENA 2

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S02-001 | TOMEK | Dobry. Rogowiec znowu dał znać o sobie. | 2.8 | 3.47 | 0.17–3.26 | 3.09 | +0.29 | historia wlasciciela |
| E01-S02-002 | MARTA | Wiem. Widziałam wieczorem. Mamy Marcina na miejscu? | 2.8 | 4.05 | 0.00–3.71 | 3.71 | +0.91 | historia wlasciciela |
| E01-S02-003 | TOMEK | Od siódmej. | 0.8 | 1.31 | 0.28–0.94 | 0.66 | -0.14 | historia wlasciciela |
| E01-S02-004 | MARTA | To czekamy na raport. Co innego? | 2.4 | 2.43 | 0.00–2.11 | 2.11 | -0.29 | historia wlasciciela |
| E01-S02-005 | TOMEK | Nic pilnego. Normalna środa. | 1.6 | 2.59 | 0.00–2.40 | 2.40 | +0.80 | historia wlasciciela |
| E01-S02-006 | MARTA | Słuchaj -- ta koleżanka Agi Bryk ze studiów, Marta ma na imi | 6.0 | 7.08 | 0.00–6.71 | 6.71 | +0.71 | historia wlasciciela |
| E01-S02-007 | TOMEK | Co? | 0.4 | 0.99 | 0.00–0.72 | 0.72 | +0.32 | historia wlasciciela |
| E01-S02-008 | MARTA | Nieważne, za dużo na głowie. Idę do sali. | 3.2 | 3.00 | 0.00–2.80 | 2.80 | -0.40 | historia wlasciciela |

## SCENA P1

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-P1-001 | VERA | Przepraszam... gabinet profesora Dąbrowskiego? Numer... | 2.0 | 4.52 | 0.17–4.26 | 4.09 | +2.09 | historia wlasciciela |
| E01-P1-002 | STUDENTKA | Drugie piętro, w lewo, ostatnie drzwi. | 2.4 | 2.85 | 0.00–2.63 | 2.63 | +0.23 | historia wlasciciela |
| E01-P1-003 | VERA | Dziękuję. Dziękuję bardzo. | 1.2 | 2.93 | 0.00–2.69 | 2.69 | +1.49 | historia wlasciciela |
| E01-P1-004 | DĄBROWSKI | Vera Strand? | 0.8 | 3.40 | 0.00–3.08 | 3.08 | +2.28 | historia wlasciciela |
| E01-P1-005 | VERA | Tak. Przyjechałam na -- stypendium doktoranckie. Departament | 5.2 | 8.91 | 0.00–8.71 | 8.71 | +3.51 | historia wlasciciela |
| E01-P1-006 | DĄBROWSKI | Doktorem. Jeszcze nie profesorem. Wejdź. | 2.0 | 3.79 | 0.00–3.55 | 3.55 | +1.55 | historia wlasciciela |
| E01-P1-007 | DĄBROWSKI | Twój projekt doktorski -- chromosom Y, mechanizmy selekcji.  | 4.4 | 7.97 | 0.00–7.75 | 7.75 | +3.35 | historia wlasciciela |
| E01-P1-008 | VERA | Dziękuję. | 0.4 | 1.41 | 0.15–1.41 | 1.26 | +0.86 | historia wlasciciela |
| E01-P1-009 | DĄBROWSKI | Mówię "ciekawe", bo jest niekonwencjonalne, nie dlatego, że  | 8.8 | 9.56 | 0.00–9.56 | 9.56 | +0.76 | historia wlasciciela |
| E01-P1-010 | VERA | Rozumiem. | 0.4 | 1.41 | 0.00–1.41 | 1.41 | +1.01 | historia wlasciciela |
| E01-P1-011 | DĄBROWSKI | Po polsku mówisz dobrze jak na pierwsze tygodnie. | 3.2 | 3.00 | 0.00–2.80 | 2.80 | -0.40 | historia wlasciciela |
| E01-P1-012 | VERA | Uczyłam się rok przed przyjazdem. Słowniki, kursy. Wiedziała | 4.4 | 5.56 | 0.00–5.22 | 5.22 | +0.82 | historia wlasciciela |
| E01-P1-013 | DĄBROWSKI | W takim razie -- zaczynamy. | 1.6 | 2.27 | 0.00–1.97 | 1.97 | +0.37 | historia wlasciciela |

## SCENA 3

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S03-001 | VERA | Już po wszystkim. | 1.5 | 1.65 | 0.00–1.38 | 1.38 | -0.12 | historia wlasciciela |

## SCENA 4

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S04-001 | PAWEŁ | Obiad odpada. Mam operację o czternastej i raport po. | 3.6 | 3.32 | 0.00–3.13 | 3.13 | -0.47 | historia wlasciciela |
| E01-S04-002 | AGA | Wiem. Jest zupa w termosie. | 2.0 | 2.43 | 0.00–2.08 | 2.08 | +0.08 | historia wlasciciela |
| E01-S04-003 | PAWEŁ | Kochana jesteś. | 0.8 | 1.41 | 0.00–1.41 | 1.41 | +0.61 | historia wlasciciela |
| E01-S04-004 | AGA | Wiem o tym. | 1.2 | 2.69 | 0.18–2.69 | 2.51 | +1.31 | historia wlasciciela |
| E01-S04-005 | AGA | Kiedy pojawiła się wysypka? | 1.6 | 1.96 | 0.00–1.60 | 1.60 | +0.00 | historia wlasciciela |
| E01-S04-006 | JOANNA | Wczoraj wieczór. Doktor Bryk -- mamy podobny przypadek w sal | 6.8 | 7.00 | 0.00–6.68 | 6.68 | -0.12 | historia wlasciciela |
| E01-S04-007 | AGA | Wszyscy mężczyźni? | 0.8 | 1.65 | 0.00–1.32 | 1.32 | +0.52 | historia wlasciciela |
| E01-S04-008 | JOANNA | Tak. | 0.4 | 0.99 | 0.17–0.76 | 0.60 | +0.20 | historia wlasciciela |
| E01-S04-009 | AGA | Zgłoś do nadzoru epidemicznego. I zbierz wymazy od wszystkic | 4.0 | 4.52 | 0.00–4.33 | 4.33 | +0.33 | historia wlasciciela |
| E01-S04-010 | JOANNA | Już zleciłam. Pani doktor -- myśli pani, że to poważne? | 3.2 | 4.28 | 0.00–3.96 | 3.96 | +0.76 | historia wlasciciela |
| E01-S04-011 | AGA | Nie wiem jeszcze. Dlatego pytam. | 2.0 | 3.24 | 0.18–2.86 | 2.68 | +0.68 | historia wlasciciela |

## WSTAWKA MEDIALNA T-10

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-W10-001 | PREZENTERKA | Światowa Organizacja Zdrowia zwołała dziś nadzwyczajne posie | 12.8 | 17.01 | 0.00–17.01 | 17.01 | +4.21 | historia wlasciciela |

## SCENA 5

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S05-001 | MARCIN | Izolacja wygląda na R-17 jak myśleliśmy. Mogę naprawić ale p | 5.6 | 7.16 | 0.00–6.95 | 6.95 | +1.35 | historia wlasciciela |
| E01-S05-002 | MARTA | Daj mi pół godziny. Sprawdzę obciążenie na odcinku. | 3.2 | 3.47 | 0.00–3.27 | 3.27 | +0.07 | historia wlasciciela |
| E01-S05-003 | MARTA | Hej. Co tam? | 1.2 | 2.12 | 0.00–1.86 | 1.86 | +0.66 | historia wlasciciela |
| E01-S05-004 | KAROLINA | Mamo, byliśmy z Michałem na tej wystawie o której mówiłam. | 4.0 | 3.47 | 0.00–3.47 | 3.47 | -0.53 | historia wlasciciela |
| E01-S05-005 | MARTA | Tej w Zachęcie? | 1.2 | 1.49 | 0.00–1.28 | 1.28 | +0.08 | historia wlasciciela |
| E01-S05-006 | KAROLINA | Tak. I jest jeden obraz, ten wielki z wodospadem, i Michał p | 6.4 | 6.35 | 0.00–6.02 | 6.02 | -0.38 | historia wlasciciela |
| E01-S05-007 | MARTA | I co? Przypomina? | 2.2 | 2.12 | 0.00–1.80 | 1.80 | -0.40 | historia wlasciciela |
| E01-S05-008 | KAROLINA | Nie wiem. Może trochę. Mamo -- wszystko dobrze? | 2.8 | 5.07 | 0.00–4.77 | 4.77 | +1.97 | historia wlasciciela |
| E01-S05-009 | MARTA | Tak. Idź oglądać wystawę. Dobranoc kochanie. | 2.4 | 4.28 | 0.00–4.04 | 4.04 | +1.64 | historia wlasciciela |

## SCENA P2

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-P2-001 | VERA | Tu jest problem. Wektor przy tej sekwencji nie jest wystarcz | 8.8 | 10.45 | 0.00–10.45 | 10.45 | +1.65 | nowe (ECHO-104) |
| E01-P2-002 | DĄBROWSKI | Masz rację. Diabeł tkwi w wariancie rs1799945. | 2.8 | 7.08 | 0.00–6.55 | 6.55 | +3.75 | nowe (ECHO-104) |
| E01-P2-003 | VERA | Właśnie. Więc musimy -- | 1.2 | 1.96 | 0.00–1.71 | 1.71 | +0.51 | nowe (ECHO-104) |
| E01-P2-004 | DĄBROWSKI | -- wbudować drugi filtr. Tak. | 1.6 | 2.43 | 0.00–2.19 | 2.19 | +0.59 | nowe (ECHO-104) |
| E01-P2-005 | DĄBROWSKI | Wiesz, co jest w tym niezwykłe? | 2.4 | 1.96 | 0.00–1.96 | 1.96 | -0.44 | nowe (ECHO-104) |
| E01-P2-006 | VERA | Co? | 0.4 | 0.99 | 0.00–0.72 | 0.72 | +0.32 | historia wlasciciela |
| E01-P2-007 | DĄBROWSKI | Że zaczęłaś ten projekt jako doktorantka i teraz ty wyjaśnia | 6.4 | 5.64 | 0.00–5.26 | 5.26 | -1.14 | nowe (ECHO-104) |
| E01-P2-008 | VERA | Pracowałam nad tym od wielu lat. | 2.4 | 2.12 | 0.00–2.12 | 2.12 | -0.28 | nowe (ECHO-104) |
| E01-P2-009 | DĄBROWSKI | Dlatego mówię. (tekst wg ECHO-209; czasy ze starego nagrania) | 1.2 | 2.27 | 0.00–1.85 | 1.85 | +0.65 | nowe (ECHO-104) |
| E01-P2-010 | DĄBROWSKI | Jest późno. Jutro o ósmej mamy radę wydziału. | 3.2 | 3.63 | 0.00–3.34 | 3.34 | +0.14 | nowe (ECHO-104) |
| E01-P2-011 | VERA | Będę na ósmą. Dobranoc. (tekst wg ECHO-209; czasy ze starego nagrania) | 0.8 | 1.88 | 0.00–1.36 | 1.36 | +0.56 | nowe (ECHO-104) |
| E01-P2-012 | DĄBROWSKI | Vera -- gdzie jest wydruk z serii trzeciej? | 2.3 | 3.08 | 0.19–3.08 | 2.89 | +0.59 | nowe (ECHO-104) |
| E01-P2-013 | VERA | Na twoim biurku, pod czerwonym segregatorem. | 2.0 | 2.85 | 0.00–2.85 | 2.85 | +0.85 | nowe (ECHO-104) |
| E01-P2-014 | DĄBROWSKI | Pod czerwonym. (wstaje, idzie) Już wiem. | 1.3 | 2.27 | 0.00–2.27 | 2.27 | +0.97 | czasy starego nagrania „Już widzę”, do zmierzenia (ECHO-374) |
| E01-P2-015 | AGA | Mamma! Pappa powiedział, że możemy jutro do parku! | 2.7 | 3.63 | 0.00–3.29 | 3.29 | +0.59 | nowe (ECHO-104) |
| E01-P2-016 | VERA | Powiedział? To znaczy, że idziemy. | 1.7 | 2.35 | 0.00–2.35 | 2.35 | +0.65 | nowe (ECHO-104) |
| E01-P2-017 | AGA | Pappaaaaa. Jutro park? | 2.0 | 2.85 | 0.00–2.50 | 2.50 | +0.50 | nowe (ECHO-104) |
| E01-P2-018 | DĄBROWSKI | Jutro park. Obiecuję. | 1.0 | 2.27 | 0.00–1.87 | 1.87 | +0.87 | nowe (ECHO-104) |

## SCENA 6

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S06-001 | DYŻURNA | Marta -- masz pilny na wewnętrznym. Numer trzy. | 2.8 | 3.63 | 0.00–3.63 | 3.63 | +0.83 | nowe (ECHO-104) |
| E01-S06-002 | MARTA | Kowalska, słucham. | 0.8 | 1.41 | 0.00–1.41 | 1.41 | +0.61 | nowe (ECHO-104) |
| E01-S06-003 | MARTA | Kiedy? | 0.4 | 0.52 | 0.00–0.52 | 0.52 | +0.12 | nowe (ECHO-104) |
| E01-S06-004 | MARTA | Rozumiem. Przekażę dalej. | 1.2 | 2.35 | 0.00–2.09 | 2.09 | +0.89 | nowe (ECHO-104) |
| E01-S06-005 | TOMEK | Co? | 0.4 | 0.99 | 0.00–0.72 | 0.72 | +0.32 | historia wlasciciela |
| E01-S06-006 | MARTA | Ares IV milczy od czterdziestu ośmiu godzin. ESA nie ma kont | 4.4 | 5.15 | 0.00–4.70 | 4.70 | +0.30 | nowe (ECHO-104) |
| E01-S06-007 | TOMEK | Pewnie zakłócenia. Zdarzało się. | 1.6 | 2.85 | 0.20–2.46 | 2.26 | +0.66 | nowe (ECHO-104) |
| E01-S06-008 | MARTA | Tak. Pewnie zakłócenia. | 1.9 | 2.12 | 0.00–2.12 | 2.12 | +0.22 | nowe (ECHO-104) |

## SCENA P3

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-P3-001 | AGA | Mamo, jest coś do jedzenia? Byłam na wykładzie do ósmej. | 3.3 | 3.87 | 0.00–3.87 | 3.87 | +0.57 | nowe (ECHO-104) |
| E01-P3-002 | VERA | Zupa w garnku. Podgrzej. | 1.6 | 2.27 | 0.00–2.27 | 2.27 | +0.67 | nowe (ECHO-104) |
| E01-P3-003 | AGA | Wszystko dobrze? | 0.7 | 5.07 | 0.00–4.77 | 4.77 | +4.07 (wiele) | historia wlasciciela |
| E01-P3-004 | VERA | Tak. | 0.4 | 0.99 | 0.17–0.76 | 0.60 | +0.20 | historia wlasciciela |
| E01-P3-005 | AGA | Tata dzwonił. Pyta, czy przyjdę w sobotę na obiad. | 3.0 | 3.40 | 0.00–3.20 | 3.20 | +0.20 | nowe (ECHO-104) |
| E01-P3-006 | VERA | Idź, jeśli chcesz. | 1.2 | 1.96 | 0.00–1.65 | 1.65 | +0.45 | nowe (ECHO-104) |
| E01-P3-007 | AGA | Mamo. | 0.3 | 0.76 | 0.20–0.76 | 0.56 | +0.26 | nowe (ECHO-104) |
| E01-P3-008 | VERA | Aga. Zjedz zupę. | 1.2 | 1.96 | 0.16–1.96 | 1.80 | +0.60 | nowe (ECHO-104) |
| E01-P3-009 | VERA | Wiem o Kaśce. | 1.2 | 1.15 | 0.00–1.15 | 1.15 | -0.05 | nowe (ECHO-104) |
| E01-P3-010 | DĄBROWSKI | Vera -- | 0.4 | 1.15 | 0.00–1.15 | 1.15 | +0.75 | nowe (ECHO-104) |
| E01-P3-011 | VERA | Nie chcę wyjaśnień. Chcę wiedzieć, czy to już koniec. | 3.6 | 4.21 | 0.21–3.72 | 3.51 | -0.09 | nowe (ECHO-104) |
| E01-P3-012 | DĄBROWSKI | Nie wiem. | 0.8 | 2.35 | 0.00–2.35 | 2.35 | +1.55 | nowe (ECHO-104) |
| E01-P3-013 | VERA | To ja wiem. | 1.2 | 1.23 | 0.00–0.87 | 0.87 | -0.33 | nowe (ECHO-104) |
| E01-P3-014 | AGA | Naprawdę wyjeżdżasz. | 0.8 | 2.04 | 0.21–1.58 | 1.38 | +0.58 | nowe (ECHO-104) |
| E01-P3-015 | VERA | Tak. | 0.4 | 0.99 | 0.17–0.76 | 0.60 | +0.20 | historia wlasciciela |
| E01-P3-016 | AGA | Do Norwegii. | 0.8 | 1.23 | 0.00–1.05 | 1.05 | +0.25 | nowe (ECHO-104) |
| E01-P3-017 | VERA | Jest projekt w Oslo. Dostałam finansowanie. | 2.4 | 3.40 | 0.00–3.06 | 3.06 | +0.66 | nowe (ECHO-104) |
| E01-P3-018 | AGA | To nie dlatego. | 1.2 | 1.23 | 0.00–1.02 | 1.02 | -0.18 | nowe (ECHO-104) |
| E01-P3-019 | VERA | Nie tylko dlatego. | 1.2 | 1.57 | 0.15–1.35 | 1.19 | -0.01 | nowe (ECHO-104) |
| E01-P3-020 | AGA | Nie musisz uciekać. To ty powinnaś zostać. On powinien wyjść | 4.0 | 4.75 | 0.00–4.34 | 4.34 | +0.34 | nowe (ECHO-104) |
| E01-P3-021 | VERA | Aga. | 0.4 | 0.68 | 0.00–0.68 | 0.68 | +0.28 | nowe (ECHO-104) |
| E01-P3-022 | AGA | Co? | 0.4 | 0.99 | 0.00–0.72 | 0.72 | +0.32 | historia wlasciciela |
| E01-P3-023 | VERA | Muszę wyjechać. To było moje. Ten projekt, ta praca. Muszę t | 6.8 | 8.20 | 0.24–7.74 | 7.50 | +0.70 | nowe (ECHO-104) |
| E01-P3-024 | AGA | Wrócisz? | 0.4 | 1.49 | 0.00–0.81 | 0.81 | +0.41 | nowe (ECHO-104) |
| E01-P3-025 | VERA | Zadzwonię, kiedy dojadę. | 1.2 | 1.80 | 0.00–1.80 | 1.80 | +0.60 | nowe (ECHO-104) |

## SCENA 7

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S07-001 | LEKARZ Z BERLINA | Śmiertelność wynosi już kilkadziesiąt procent wśród hospital | 5.5 | 7.31 | 0.00–6.98 | 6.98 | +1.48 | nowe (ECHO-104) |
| E01-S07-002 | AGA | Mechanizm? | 0.4 | 7.97 | 0.00–7.75 | 7.75 | +7.35 (wiele) | historia wlasciciela |
| E01-S07-003 | LEKARZ Z BERLINA | Chromosom Y. Wirus rozpoznaje specyficzną sekwencję na ramie | 11.8 | 12.83 | 0.00–12.42 | 12.42 | +0.62 | nowe (ECHO-104) |
| E01-S07-004 | AGA | Ktoś to zaprojektował. | 1.9 | 1.65 | 0.00–1.65 | 1.65 | -0.25 | nowe (ECHO-104) |
| E01-S07-005 | LEKARZ Z BERLINA | Mechanizm wyklucza ewolucję naturalną. WHO i Interpol prowad | 4.0 | 5.96 | 0.00–5.44 | 5.44 | +1.44 | nowe (ECHO-104) |

## WSTAWKA MEDIALNA T-5

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-W05-001 | EPIDEMIOLOG | Śmiertelność u mężczyzn -- we wszystkich udokumentowanych pr | 8.0 | 12.51 | 0.00–12.06 | 12.06 | +4.06 | nowe (ECHO-104) |

## SCENA P4

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-P4-001 | VERA | To było moje. | 1.2 | 1.2 | 0.19–1.18 | 0.99 | -0.21 | nowe v3 (ECHO-359, dluzsze wygaszenie konca), plik E01-P4-001_v3.mp3; stary „Moje.” (E01-P4-001.mp3, 0,68 s) nieaktualny |

## SCENA 9

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S09-001 | KAROLINA | Michał mówi, że jego tata jest w szpitalu od wczoraj. | 5.4 | 3.63 | 0.00–3.63 | 3.63 | -1.77 | nowe (ECHO-104) |
| E01-S09-002 | KAROLINA | Mamo. | 0.5 | 0.91 | 0.00–0.91 | 0.91 | +0.41 | nowe (ECHO-104) |
| E01-S09-003 | MARTA | Słyszę. | 0.5 | 1.49 | 0.00–1.19 | 1.19 | +0.69 | nowe (ECHO-104) |
| E01-S09-004 | KAROLINA | Czy to jest... | 2.0 | 1.31 | 0.00–1.31 | 1.31 | -0.69 | nowe (ECHO-104) |
| E01-S09-005 | MARTA | Nie wiem jeszcze. | 1.5 | 3.24 | 0.18–2.86 | 2.68 | +1.18 (wiele) | historia wlasciciela |
| E01-S09-006 | KAROLINA | On jest zdrowy. Ma gorączkę, ale powiedzieli, że to nie... | 5.5 | 3.87 | 0.00–3.87 | 3.87 | -1.63 | nowe (ECHO-104) |
| E01-S09-007 | MARTA | Karolina. | 0.5 | 0.91 | 0.00–0.91 | 0.91 | +0.41 | nowe (ECHO-104) |
| E01-S09-008 | KAROLINA | Co? | 0.5 | 0.99 | 0.00–0.72 | 0.72 | +0.22 | historia wlasciciela |
| E01-S09-009 | MARTA | Jedz. | 0.5 | 0.91 | 0.00–0.91 | 0.91 | +0.41 | nowe (ECHO-104) |

## SCENA 10

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S10-001 | AUTOMAT | Numer jest chwilowo niedostępny. | 2.5 | 2.43 | 0.00–2.43 | 2.43 | -0.07 | nowe (ECHO-104) |

## SCENA 11

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S11-001 | MARTA | Gdzie jest Tomek? | 1.2 | 1.23 | 0.00–1.23 | 1.23 | +0.03 | nowe (ECHO-104) |
| E01-S11-002 | BEATA | Dzwoniła jego żona. Ma gorączkę od przedwczoraj. I Marek też | 7.5 | 6.69 | 0.00–6.26 | 6.26 | -1.24 | nowe (ECHO-104) |
| E01-S11-003 | MARTA | Dobrze. Przejmujemy ich stanowiska. Ty dajesz radę przy R-sz | 4.1 | 4.05 | 0.00–4.05 | 4.05 | -0.05 | nowe (ECHO-104) |
| E01-S11-004 | BEATA | Dawałam radę na szkoleniu trzy lata temu. | 3.2 | 2.85 | 0.00–2.63 | 2.63 | -0.57 | nowe (ECHO-104) |
| E01-S11-005 | MARTA | To dajesz radę teraz. | 1.6 | 1.49 | 0.00–1.49 | 1.49 | -0.11 | nowe (ECHO-104) |
| E01-S11-006 | MARTA | Agnieszka -- bierz R-dziewiętnaście. Ela -- R-dwadzieścia dw | 5.0 | 6.43 | 0.00–6.43 | 6.43 | +1.43 | nowe (ECHO-104) |

## SCENA 12

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S12-001 | PAWEŁ | Przepraszam, że zawsze mówiłem, że nie umiesz się rozluźnić  | 6.9 | 4.13 | 0.00–4.13 | 4.13 | -2.77 | nowe (ECHO-104) |
| E01-S12-002 | AGA | Nie przepraszaj za to teraz. | 2.5 | 1.72 | 0.18–1.72 | 1.54 | -0.96 | nowe (ECHO-104) |
| E01-S12-003 | PAWEŁ | Miałaś rację, że ta kuchnia jest za mała. | 5.0 | 2.93 | 0.00–2.61 | 2.61 | -2.39 | nowe (ECHO-104) |
| E01-S12-004 | AGA | Paweł. | 0.5 | 0.91 | 0.21–0.68 | 0.47 | -0.03 | nowe (ECHO-104) |
| E01-S12-005 | PAWEŁ | Co? | 0.6 | 0.99 | 0.00–0.72 | 0.72 | +0.12 | historia wlasciciela |
| E01-S12-006 | AGA | Nie rób podsumowania. | 1.5 | 1.65 | 0.00–1.65 | 1.65 | +0.15 | nowe (ECHO-104) |
| E01-S12-007 | PAWEŁ | Dziewczynki są u twojej mamy sąsiadki? | 3.5 | 2.69 | 0.00–2.69 | 2.69 | -0.81 | nowe (ECHO-104) |
| E01-S12-008 | AGA | Tak. U Bożeny. Śpią już pewnie. | 3.6 | 4.05 | 0.00–3.71 | 3.71 | +0.11 | nowe (ECHO-104) |
| E01-S12-009 | PAWEŁ | Dobrze. | 0.6 | 1.31 | 0.00–1.31 | 1.31 | +0.71 | nowe (ECHO-104) |
| E01-S12-010 | PAWEŁ | Aga. | 0.6 | 0.91 | 0.19–0.91 | 0.72 | +0.12 | nowe (ECHO-104) |
| E01-S12-011 | AGA | Jestem. | 0.5 | 0.84 | 0.21–0.84 | 0.62 | +0.12 | nowe (ECHO-104) |
| E01-S12-012 | PAWEŁ | Zostań. | 0.6 | 1.15 | 0.27–1.15 | 0.88 | +0.28 | nowe (ECHO-104) |
| E01-S12-013 | AGA | Jestem tu. Nigdzie nie idę. | 2.9 | 2.35 | 0.19–2.35 | 2.16 | -0.74 | nowe (ECHO-104) |

## SCENA 13

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S13-001 | JOANNA | O której? | 1.1 | 0.99 | 0.33–0.99 | 0.67 | -0.43 | nowe (ECHO-104) |
| E01-S13-002 | AGA | O czwartej czternaście. | 1.7 | 1.65 | 0.00–1.65 | 1.65 | -0.05 | nowe (ECHO-104) |
| E01-S13-003 | AGA | Ilu mamy nowych od północy? | 2.8 | 1.88 | 0.00–1.88 | 1.88 | -0.92 | nowe (ECHO-104) |
| E01-S13-004 | JOANNA | Nie liczyłam. | 1.1 | 1.23 | 0.23–1.23 | 1.00 | -0.10 | nowe (ECHO-104) |
| E01-S13-005 | AGA | Policz. I przygotuj drugie piętro -- będziemy potrzebować mi | 4.4 | 4.05 | 0.00–4.05 | 4.05 | -0.35 | nowe (ECHO-104) |

## WSTAWKA MEDIALNA T-1

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-W01-001 | PREMIER | Ogłaszam stan wyjątkowy na terenie całego kraju. Wzywam wszy | 5.5 | 5.41 | 0.00–5.41 | 5.41 | -0.09 | nowe (ECHO-104) |

## SCENA 14 — ZERO DAY

| ID | Postać | Tekst | Cel (s) | Plik (s) | Okno ust w pliku (s) | Mowa netto (s) | Różnica | Źródło |
|---|---|---|---|---|---|---|---|---|
| E01-S14-001 | RZECZNIK WHO | Wirus Y. Klinicznie HYV-1. Śmiertelność u mężczyzn: sto proc | 7.0 | 9.95 | 0.00–9.71 | 9.71 | +2.71 | nowe (ECHO-104) |
| E01-S14-002 | AGA | To niemożliwe. | 2.0 | 1.88 | 0.00–1.51 | 1.51 | -0.49 | nowe (ECHO-104) |
