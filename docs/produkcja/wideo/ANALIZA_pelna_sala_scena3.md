# Scena 3 (dawna 2, Centrum PSE) — analiza „pełnej sali”: które ujęcia od nowa i za ile

Data: 2026-12-07. Operator (AutoBot), **tylko analiza, nic nie wygenerowano, koszt 0 USD.**
Podstawa: ECHO-114 (pełna sala, jedno wolne miejsce), ECHO-160 (każde widoczne biurko zajęte; wzór gęstości = plan
ogólny), ECHO-164 Q03 = A (scena 3 poprawiana teraz: najpierw zakres i koszt, generowanie po zgodzie), ECHO-153
(audio → okna → wideo), ECHO-137 (drzwi). Numeracja: scena 3 w filmie = folder `media/scena2`, ujęcia `S2-…`.

Plik w odcinku: `media/E01_ADAM_sceny_finalne/E01_SCENA03_ADAM_Centrum_PSE_Normalna_sroda.mp4` (62,23 s, 854×480,
24 kl./s) — bajt w bajt ten sam co `media/scena2/montaz/S2_podglad_A-L.mp4`.
Plansza: `media/scena2/klatki/S3_sala_przeglad.jpg` (po jednej klatce z każdego ujęcia, podpis: ujęcie, czas, ocena).
Klatki robocze co 0,5 s i arkusze 2×2 na ujęcie: scratchpad `s3_sala/` (nie w repo).

## 1. Granice ujęć (wykrycie cięć ffmpeg `scene>0,25` + długości w `montaz/` i `miks_podglad_scena2.py`)

| Ujęcie | Czas w filmie | Długość w montażu | Klip źródłowy | Wycinek z klipu | Długość generowana (spec) | Tryb generowania |
|---|---|---|---|---|---|---|
| A | 0,00–10,06 | 10,04 | `wideo/S2-A.mp4` | 0–10,04 | 10 s | referencje (Marta, Tomek, sala `glowny`) |
| B | 10,06–15,15 | 5,085 | `wideo/S2-B.mp4` | 0–5,06 (+dociągnięcie audio) | 5 s | referencje + głos |
| C | 15,15–20,15 | 5,0 | `wideo/S2-C.mp4` | 1,0–6,0 | 6 s | referencje + głos |
| D | 20,15–25,15 | 5,0 | `wideo/S2-D.mp4` | 1,0–6,0 | 6 s | referencje + głos |
| E | 25,15–28,15 | 3,0 | `wideo/S2-E.mp4` | 1,0–4,0 | 4 s | referencje + głos |
| F | 28,15–31,36 | 3,2 | `wideo/S2-F.mp4` | 1,0–4,2 | 5 s | referencje + głos |
| G | 31,36–36,36 | 5,0 | `wideo/S2-G.mp4` | 0–5,0 | 5 s | referencje |
| H | 36,36–41,36 | 5,0 | `wideo/S2-H.mp4` | 0–5,0 | 5 s | referencje |
| I | 41,36–46,73 | 5,375 | `wideo/S2-I_aga.mp4` (= S2-I od 1,0 s, 0–3,75 s zwolnione ×1,3) | 0–5,375 | 9 s | referencje + głos |
| J | 46,73–52,23 | 5,5 | `wideo/S2-J.mp4` | 0,5–6,0 | 6 s | referencje + głos |
| L | 52,23–62,23 | 10,0 | `wideo/S2-L.mp4` (v3) | 0–10,0 | 10 s | pierwsza + ostatnia klatka |

Klatki startowe: w `media/scena2/klatki/` jest tylko komplet dla L (`S2-L_v3_pierwsza_klatka.jpg`,
`S2-L_v3_ostatnia_klatka.jpg`); A–J generowano z referencji, bez klatki startowej — dla nich klatkę startową trzeba
zrobić od zera (najprościej: edycja pierwszej klatki obecnego klipu, jak w scenie 6).

## 2. Ocena ujęć (liczby szacunkowe, ±3; „stanowisko” = biurko z monitorami)

| Ujęcie | Czy widać salę | Stanowisk w kadrze | Zajęte / puste | Miejsce Marty | Ocena |
|---|---|---|---|---|---|
| A | tak, plan ogólny, ostro | ok. 28 | **0** / ok. 28 (w sali tylko Tomek i Marta) | tak (ten sam widok co L) | **do poprawy** |
| B | tak, za Tomkiem, ostro | ok. 14 | ok. 6 / ok. 8 (lewa krawędź, rząd za Tomkiem) | nie | **do poprawy** |
| C | tak, za Martą, ostro | ok. 16 | ok. 5 / ok. 11 (puste krzesła po obu stronach Marty) | tak (siada) | **do poprawy** |
| D | tak, rzędy w głębi, ostro | ok. 20 | **0** / ok. 20 (poza Martą) | tak (siedzi) | **do poprawy** |
| E | tak, zbliżenie, tło nieostre | ok. 8 | ok. 2 / ok. 6 | nie | **do poprawy** (tło nieostre — niższy priorytet) |
| F | tak, szeroko za Tomkiem, ostro | ok. 25 | **0** / ok. 25 | niejednoznaczne | **do poprawy** |
| G | tak, detal blatu, tło nieostre | ok. 8 | ok. 3 / ok. 5 | tak (jej blat) | **do poprawy** (tło nieostre — niższy priorytet) |
| H | tak: 0–1,3 s plan sali, potem w oknie obok szafy | ok. 15 + 6 | **0** / wszystkie | nie | **do poprawy** |
| I | tak, rzędy za postaciami i za szybą | ok. 15 | **0** / ok. 15 | nie | **do poprawy** |
| J | tak, za szybą, nieostro | ok. 6 | ok. 3 / ok. 3 (puste krzesło w środku kadru po wyjściu Marty, 52,0 s) | nie | **do poprawy** (tło nieostre — niższy priorytet) |
| L | tak, plan ogólny, ostro | ok. 30 | **0** / ok. 29 (poza Martą) | tak (siada ok. 5,4 s) | **do poprawy** |

Wynik: **żadne ujęcie nie spełnia ECHO-114/160; brak ujęć „nie dotyczy”** (nawet zbliżenie E i detal G mają w tle
widoczne biurka z pustymi krzesłami). Najgorsze (sala ostra, zero ludzi): A, D, F, H, I, L.

## 3. Plan pracy (metoda ECHO-153 + wzór sceny 6)

Dla każdego ujęcia do poprawy, w tej kolejności:
1. **Audio bez zmian.** Dźwięk ujęcia = obecny miks z filmu (`miks_podglad_scena2.py`, `SCENA2_audio_FINAL.*`
   + nowe kwestie Marty z `elevenlabs_nowe/E01_S02_marta_czysta/izolowane/`). Długość ujęcia w montażu bez zmian.
2. **Klatka startowa od nowa z pełną salą** (0,04 USD): edycja pierwszej klatki obecnego klipu wg wzoru
   `media/scena5/klatki/UJ7-01_start_v2.jpg` (`.meta.json`: „Edit ONLY the people in the room … every desk occupied by
   a seated operator … EXACTLY ONE desk stays free … nobody standing, nobody in the doorway … no one resembles Marta”),
   referencja sali `media/referencje/miejsca/M02_PSE_SALA_PL_*` (widok jak w specu ujęcia). Wolne biurko = biurko Marty,
   widoczne tylko w A i L (oraz H/I/J, gdy Marta stoi); w pozostałych kadrach wszystkie widoczne biurka zajęte.
   Kontrola klatki wg punktu z ECHO-160 przed wideo; plansza do akceptacji właściciela.
3. **Wideo z klatką startową** (Seedance 2.5 Flash 480p, ok. 0,0675 USD/s) z oknami mowy jak niżej; prompt jak w
   `zbuduj_spec_scena2.py` + blok „pełna sala, operatorzy siedzą i pracują, nikt nie wstaje”. Zapas 1 s na początku
   ujęć z mową (wycinany w montażu).
4. **Montaż** w miejsce starego ujęcia: ten sam wycinek długości, ten sam dźwięk, przebudowa
   `E01_SCENA03_…mp4` — długość sceny 62,23 s bez zmian.

Okna mowy w czasie ujęcia w filmie (zmierzone z plików audio, `silencedetect -40 dB`; w generowanym klipie +1 s zapasu):

| Ujęcie | Kto | Okno ust (czas ujęcia) | Pauzy (usta zamknięte) |
|---|---|---|---|
| B | Tomek „Dobry. Rogowiec…” | 1,95–5,04 | 2,56–2,95 |
| C | Marta „Wiem. Widziałam…” | 1,20–4,82 | 1,75–2,02; 3,08–3,48 |
| D | Tomek „Od siódmej.” | 0,45–1,11 | — |
| E | Marta „To czekamy na raport…” | 0,10–2,14 | 1,28–1,54 |
| F | Tomek „Nic pilnego…” | 0,25–2,65 | 1,35–1,66 |
| I | Marta (nowa kwestia „Aga”, take3) | 2,39–4,92 | 2,98–3,28 |
| J | Tomek „Co?” / Marta „Nieważne…” | 0,20–0,92 / 1,90–4,87 | Marta 3,88–4,08 |

A, G, H, L — bez mowy (A: drzwi, G: teczka, H: szafa, L: siadanie; efekty kładzione jak dotąd na klatki — po nowym
wideo trzeba ponownie zmierzyć momenty drzwi, szafy, krzesła i przesunąć efekty, bez zmiany ich długości).

Proponowane długości generowane (≥ wycinek + zapas): A 10, B 6 (dotąd 5, bez zapasu — mowa kończy się 5,04 s),
C 6, D 6, E 4, F 5, G 5, H 5, I 7 (dotąd 9 s + zwolnienie ×1,3; nowa kwestia jest krótka, 5,375 + 1 s zapasu),
J 6, L 10 (pierwsza + ostatnia klatka) = **70 s**.

## 4. Koszt (stawki: klatka 0,04 USD; wideo 0,0675 USD/s)

| Wariant | Ujęcia | Klatki | Wideo | **Razem** |
|---|---|---|---|---|
| **Pełny** | A B C D E F G H I J L (11) | 12 (11 startowych + końcowa L) = 0,48 | 70 s = 4,73 | **ok. 5,21 USD** |
| **Tańszy** (sala ostra i dobrze widoczna) | A B C D F H I L (8); bez E, G, J (tło nieostre, są w nim ludzie) | 9 = 0,36 | 55 s = 3,71 | **ok. 4,07 USD** |
| Minimalny (bez ruchu ust) | A H L (3) | 4 = 0,16 | 25 s = 1,69 | ok. 1,85 USD — ale B, C, D, F, I nadal z pustą salą tuż po pełnym planie ogólnym (skok ciągłości); niezalecany |

Rezerwa na poprawki: dotychczas ok. 1 na 5 ujęć wymagało drugiej wersji (I, L ×2) — doliczyć ok. 1,0 USD
(pełny: do ok. 6,2 USD; tańszy: do ok. 5,1 USD). Dla porównania: obecne wideo sceny kosztowało ok. 5,5 USD + poprawki L.

## 5. Ryzyka

1. **Synchronizacja ust (B, C, D, E, F, I, J).** Obecne ujęcia były dopasowywane ręcznie (przesunięcia wejść kwestii,
   I zwolnione ×1,3). Nowy klip może dać ruch ust w innym miejscu niż okno, a audio ma zostać bez zmian — więc
   przesunięcia są możliwe tylko w granicach pauz. Ryzyko powtórki ok. 1 na 4 ujęcia z mową. Tańszy wariant nie usuwa
   tego ryzyka (zostają B, C, D, F, I); jedynie wariant minimalny jest go pozbawiony.
2. **Ciągłość z sąsiednimi ujęciami.** Zmiana trybu z „referencje” na „klatka startowa” może zmienić ruch kamery i
   gesty (zjazd w A, siadanie w C, podanie raportu w H, odejście Marty w J). Gęstość ludzi musi być jednakowa we
   wszystkich ujęciach (wzór = nowa klatka A). Jeśli zrobimy tylko część (wariant tańszy), E, G, J zostaną z rzadkim
   tłem — przy nieostrym tle mało widoczne, ale porównywalne obok C/D. Postaci tła nie mogą przypominać Marty/Tomka
   (ciemna kurtka, kok / jasnoniebieska koszula) ani wstawać — w scenie 6 generator dorysował stojącego (UJ7-06).
3. **Plecak (ECHO-114, ECHO-110).** Scenariusz: plecak na oparciu **pustego krzesła obok** Marty (C, L); w D wisi na
   jej własnym krześle (znany błąd). Przy „pełnej sali” to sąsiednie puste krzesło czyta się jako **drugie wolne
   miejsce**. Do decyzji właściciela przed generowaniem: (a) krzesło obok jest dodatkowym krzesłem bez stanowiska
   (bez monitorów), albo (b) plecak na oparciu krzesła Marty w całej scenie (wymaga zmiany scenariusza/ECHO-110).
   Przy nowych klatkach C, D, L poprawić też D (plecak w tym samym miejscu co w C i L).
4. **Drzwi (ECHO-137, INSTRUKCJA §19).** A: szklane drzwi po prawej otwierane i zamykane przez Martę — w prompcie
   obowiązkowo pełny blok `drzwi_blok()` (zawias, klamka, kierunek, ręka, czas, zakazy: brak przenikania, brak drugich
   drzwi, szerokość otworu stała). I, J: drzwi zamknięte cały klip, nikt z tła nie stoi w drzwiach ani za szybą przy
   klamce. H: szafa — generator poprzednio zrobił przenikanie wewnątrz klipu (otwarcia nie widać); nowy klip może to
   naprawić albo pogorszyć.
5. **Miejsce Marty.** Wolne biurko musi być tym samym biurkiem w A (przed wejściem) i w L (siada) — kamera A i L to ten
   sam widok `glowny`, więc klatki A i L robić razem i porównać pozycję biurka; ostatnia klatka L musi mieć pełną salę.
6. **Mapa i światło.** Każda edycja klatki: jeden telebim, zielona mapa Polski (nie Japonii), poranne światło, bez
   napisów na monitorach.

## 6. Pytania do właściciela (proponowane, do zadania przez orkiestratora)

- Wariant: pełny (11 ujęć, ok. 5,21 USD + rezerwa) / tańszy (8 ujęć, ok. 4,07 USD + rezerwa) / minimalny (3 ujęcia, ok. 1,85 USD).
- Plecak: dodatkowe krzesło bez stanowiska obok Marty / plecak na jej własnym krześle przez całą scenę.
