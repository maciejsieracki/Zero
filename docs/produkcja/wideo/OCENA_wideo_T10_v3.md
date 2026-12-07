# OCENA — ZERO-E01-T10-WIDEO-010 — wstawka T−10, v3 (runda 3)

Rola: niezależny Evaluator. Data: 2026-12-07. Plik: `media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v3.mp4`
(commit 8941544; 683 klatek, obraz 28,458 s / audio 28,470 s, 2,89 MB). Bez raportu Operatora, skryptów i json. Koszt 0 (bez STT).
Oś v3: cięcia 4,750 / 16,750 / 23,458 s; mowa 5,255–9,50, „Temat.” 10,465, 11,475–16,18, 17,255–22,93 s.

## Werdykt: **PASS-WITH-NOTES**

| Punkt | Wynik | Pomiar / obejrzane klatki |
|---|---|---|
| (1) „Rzecznik WHO…” | PASS* | Fraza to w całości nowe nagranie `WHO_T10_proba1.mp3` (zgodność 0,994; 17,255–22,925 s; długość 5,67 s, stara 5,61 s). **Wymowa:** w starym take'u (v2) po „Rzecznik” samogłoska zaczyna się bez spadku energii i bez szumu (stosunek pasma 2,5–8 kHz do <1 kHz od −37 do −50 dB), co odpowiada półsamogłosce „ł”. W nowym jest przewężenie: spadek energii o ok. 25 dB i szum frykatywny (od −15 do −16 dB), czyli spółgłoska „w”. Słabszy niż „w” w „Genewie” (ok. −2 dB), ale jakościowo zgodny. *Potwierdzić odsłuchem właściciela. **Głośność:** −23,9 LUFS wobec −22,5 / −24,3 dla pozostałych fraz. **Barwa:** środek ciężkości widma 624 Hz wobec 608 / 639 Hz, rozkład pasm zgodny. **Szew:** tło ciągłe (−42 dB), brak skoku. Tekst sprawdzony strukturą i długością, nie STT. Frazy 1–3 to take 104, kompletne, w kolejności. |
| (2) Ukłony i ruch | PASS | **UJ6-01** (0–4,75 s): oczy otwarte cały czas, zero ukłonu, praktycznie statyczny obraz (różnice klatek 0,02–0,26). Odtwarzanie tam i z powrotem jest niewidoczne: brak mrugnięć, ruchu włosów i dłoni, które mogłyby się cofać. Uwaga: 4,75 s bez mrugnięcia, kadr ogólny, akceptowalne. **UJ6-02:** głowa ±5 px, bez pochyleń. **UJ6-03:** broda w całości nad paskiem; jedyne powtórzone klatki to 3 na starcie (statyczne); ruch głowy ≤ 8 px przy mowie, a na ostatnich ~0,4 s (23,0–23,45) drobne uniesienie i opuszczenie głowy. To naturalny ruch mówiącej osoby, nie ukłon. **UJ6-04:** bez zmian względem v2. |
| (3) Usta | PASS | Start fraz: otwarcie 5,2 / 10,5 / 11,54 / 17,3 s przy dźwięku od 5,255 / 10,465 / 11,47 / 17,255 s, czyli Δ od −0,05 do +0,07 s. Końce ≤ 0,1 s. Brak odcinków ≥ 0,4 s niezgodności. W nowej frazie pojedyncze rozjazdy sylab ≤ 0,2 s (np. pauza 21,1 s przy otwartych ustach). Między frazami i w UJ6-01/04 usta zamknięte. |
| (4) Dżingiel v2c | PASS | Stem = v3 − `T10_v3_bez_muzyki.mp4`. Wzmocnienie w korpusie 0,5–3,5 s: od −18,78 do −18,98 dB (±0,5 od −18,8). Rampa 0–0,5 s (−33,7 → −21,2 dB). Koniec wybrzmienia (>−60 dBFS) 3,84 s, pierwsze słowo 5,255 s. Głośność −28,7 LUFS, czyli ok. 5 LU pod mową. **Charakter:** 0–1,3 s rytmiczne uderzenia (~230 Hz z harmonicznymi), potem sygnał ~1,05 kHz wygasający do 3,8 s. Pasuje do „sygnału serwisu”; do odsłuchu właściciela. **Uwaga:** rampa 0,5 s tłumi pierwsze uderzenie o ok. 15 dB, bo plik zaczyna się pełnym poziomem. Dla dżingla rozważyć wejście bez rampy (montaż, koszt 0). |
| (5) Szelest kartki | PASS | Podniesienie: obraz 23,9–24,2 s, dźwięk 23,95–24,30 s. Odłożenie: kartka dotyka blatu 25,1–25,2 s, dźwięk 25,05–25,20 s. |
| (6) Pasek, długość | PASS | Pasek identyczny we wszystkich 683 klatkach (maks. odchyłka 3,9/255, kodowanie). 28,46 s, 2,89 MB. Audio dłuższe od obrazu o 12 ms (pomijalne). |

Uśmiech w UJ6-02 — bez oceny (decyzja właściciela).

## Uwagi (nieblokujące, koszt 0)
1. Dżingiel: zdjąć rampę wejścia albo skrócić ją do ~20 ms, żeby nie gasić pierwszego uderzenia.
2. Wymowę „wu-ha-o” i charakter dżingla potwierdzić odsłuchem właściciela. Pomiar wskazuje poprawę, nie zastępuje ucha.

---

## Dodatek: v4 (commit d271639, ECHO-192, dżingiel v2a) — **PASS**

Plik: `media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v4.mp4` (28,47 s, 2,89 MB). Pomiar własny, koszt 0.

| Punkt | Wynik | Pomiar |
|---|---|---|
| (1) Obraz = v3 | PASS | 683/683 klatek identycznych bit w bit po dekodowaniu (różnica 0,0). Oceny obrazu, ust, paska i szelestu z v3 obowiązują bez zmian. |
| (2) Mowa = v3 | PASS | Od 5,2 s różnica v4−v3 = −34,6 dB względem sygnału. Ścieżka bez muzyki to szum kodeka: v4 minus `T10_v3_bez_muzyki` daje −59,9 dB (w v3 −58,9 dB). |
| (3) Poziom v2a | PASS | Stem zgodny z plikiem v2a (0,95). Wzmocnienie w korpusie 0,5–3,0 s: od −18,79 do −19,00 dB (±0,5 od −18,8). Szczyt stemu −16,02 dBFS przy oczekiwanym liniowo −16,04, więc **bez limitera**. Rampa wejścia 0,5 s jak w v3: pierwsze 0,25 s ok. −11 dB pod korpusem. |
| (4) Brak nachodzenia | PASS | Wybrzmienie v2a (>−60 dBFS) kończy się na 2,96 s, pierwsze słowo na 5,255 s; odstęp 2,3 s. |

Uwagi:
- Sam plik `E01_M_wstawkaT10_dzingiel_TV_v2a.mp3` po dekodowaniu ma szczyt +2,76 dBFS (zbyt gorący zapis źródła, możliwe przesterowanie w samym pliku). W miksie po −18,8 dB nie powoduje przesterowania.
- Uwaga o rampie wejścia (z v3) dotyczy też v4.

---

## Dodatek 2: v5 (commit 3ca028f, ECHO-193, rampa dżingla ~20 ms) — **PASS**

Plik: `media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v5.mp4` (28,47 s, 2,89 MB). Pomiar własny, koszt 0.

| Punkt | Wynik | Pomiar |
|---|---|---|
| (1) Obraz = v4 | PASS | 683/683 klatek identycznych po dekodowaniu (różnica 0,0). |
| (2) Mowa = v4 | PASS | Od 5,2 s różnica v5−v4 = −34,4 dB względem sygnału, tyle samo co v4−v3 (szum kodeka). v5 minus `T10_v3_bez_muzyki` daje −58,6 dB. |
| (3) Korpus | PASS | Wzmocnienie w oknach 0,5 s (0,5–3,0 s): od −18,85 do −18,89 dB; średnio −18,90 dB. Bez limitera: na 200 najwyższych próbkach pliku stosunek −19,0 dB, na szczycie −19,1 dB, czyli ≤ 0,2 dB od korpusu (kodek). |
| (4) Pierwsze 0,25 s | PASS | −19,00 dB, czyli 0,1 dB pod korpusem. Rampa: 0–20 ms −20,8 dB, od 20 ms −19,0 dB. |
| (5) Trzask / klip | PASS | Pierwsze próbki ~1e-5. Narastanie energii stemu ciągłe: 0,00 s −90 dB, 0,02 s −62 dB, 0,04 s −29 dB. Maksymalny skok próbka-próbka w pierwszych 0,1 s 0,026, jak w dalszej części (0,024). Szczyt miksu −7,2 dBFS, 0 próbek ≥ 0,999. |
| (6) Wybrzmienie | PASS | Plik v2a > −60 dBFS do 2,96 s. Stem w 3,0–5,1 s na poziomie szumu kodeka (−63…−71 dB). Pierwsze słowo 5,255 s. |

Uwaga z v3/v4 o rampie jest załatwiona. Pozostaje tylko odsłuch właściciela (wymowa „wu-ha-o”, charakter dżingla).

---

## Dodatek 3: v6 (commit 0a50ae6, ECHO-194: pasek do cięcia na zbliżenie, koniec przed obrotem głowy) — **PASS-WITH-NOTES**

Plik: `media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v6.mp4` (608 klatek, obraz 25,333 s, audio 25,344 s, 2,67 MB). Pomiar własny, koszt 0.

| Punkt | Wynik | Pomiar |
|---|---|---|
| (1) Pasek | PASS | Klatki 0–401: pasek zgodny z wzorcem (odchyłka ≤ 2,7/255). Klatki 402–607: brak paska (odchyłka ≥ 76/255); przejście dokładnie 401 → 402. W zbliżeniu (402, 450, 560) i w UJ6-04 pod dawnym paskiem widać czysty obraz: szyja, włosy, biurko, bez cieni, ramek i duchów. Jakość przekodowanego odcinka 402–607 względem v5 (poza obszarem paska): PSNR 43,6 dB, ostrość identyczna (Laplacian 227/212/221 vs 228/212/220). |
| (2) Koniec | PASS | W v5 obrót głowy w lewo zaczyna się ok. klatki 622–624 (przesunięcie twarzy, spadek dopasowania z 0,99 do 0,92). W v6 twarz stoi od 590 do 607 (przesunięcie ≤ 2 px), więc koniec wypada ok. 0,6 s przed obrotem. Kartka odłożona: ruch na blacie wygasa w klatce 605 (różnice 8,0 → 0,8 → 0,2), ostatnie 2 klatki nieruchome. Prezenterka patrzy prosto. |
| (3) Wyciszenie końca | PASS-WITH-NOTES | Audio = v5 do ~24,9 s, potem wyciszenie do −78 dB na 25,32 s. Szczyt szelestu odłożenia (25,16 s) zachowany: −40,3 dB wobec −39,0 w v5, czyli −1,3 dB; wybrzmienie 25,20–25,24 s cichsze o 5–8 dB. Szelest nie jest ucięty w połowie, ale wyciszenie zaczyna się ok. 0,25 s przed nim. Do rozważenia start wyciszenia ok. 25,2 s (koszt 0). Nieblokujące. |
| (4) Mowa, usta, dżingiel | PASS | Audio 0–24,9 s: v6−v5 = −62,8 dB względem sygnału, czyli identyczne (dżingiel v2a z rampą 20 ms i mowa jak v5). Obraz 0–401 i treść 402–607 jak w v5, więc synchronizacja ust bez zmian. |
| (5) Klatki 0–401 | PASS | Średnia różnica v6−v5 0,05/255 (maks. 0,61), PSNR ~93 dB: praktycznie identyczne. |

---

## Dodatek 4: v7 (commit ecdaff5, ECHO-195: krótsze UJ6-01, oś −44 klatki) — **PASS**

Plik: `media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v7.mp4` (564 klatki, 23,500 s, 2,57 MB). Pomiar własny, koszt 0.

| Punkt | Wynik | Pomiar |
|---|---|---|
| (1) Przesunięcie | PASS | Obraz: v7[i] = v6[i+44] dla i ≥ 70. Średnia różnica 0,61/255 przy przesunięciu 44 klatek; przy 43 i 45 klatkach różnica wyraźnie większa (1,63 i 3,05). Klatki 0–69 = v6 (maks. 0,75). Cięcia: 70 (2,917 s), 358 (14,917 s), 519 (21,625 s); w v6 były na 114, 402 i 563, czyli −44. Mowa: każda z 4 fraz dokładnie −1,8330 s względem v6 (zgodność 0,97–0,99). Tło studia nie jest przesunięte, tylko leci ciągle od 0 s; dlatego v7−v6 po przesunięciu daje −1 dB. Nieistotne, bo to jednorodny szum. |
| (2) Cięcie UJ6-01→02 | PASS | Ostatnie 12 klatek UJ6-01 praktycznie nieruchome (różnice 0,01–0,02/255): brak ruchu wstecz, mrugnięć i ruchu włosów. Cięcie czyste, bez klatki pośredniej i zacięcia. |
| (3) Dżingiel | PASS | 0–2,75 s audio identyczne z v6 (dżingiel v2a −18,8 dB, rampa 20 ms). Wyciszenie 2,80–2,90 s przypada tam, gdzie dżingiel w miksie ma już −74…−78 dBFS, ok. 30 dB pod tłem (−45 dB): nie ucina słyszalnego ogona. Poziom miksu 2,6–3,2 s = v6. Nie nachodzi na mowę. |
| (4) Pierwsze słowo, usta | PASS | Mowa od 3,422 s, czyli 0,505 s po cięciu. Usta otwierają się 3,4 s (Δ ≈ −0,02 s). Obraz i mowa przesunięte o tę samą wartość, więc pozostałe Δ jak w v3–v6. |
| (5) Pasek WHO | PASS | Ostatnia klatka z paskiem 357, pierwsza bez paska 358, czyli dokładnie na cięciu do UJ6-03. |
| (6) Szelest końcowy | PASS | Podniesienie kartki 22,12–22,55 s i odłożenie (szczyt 23,325 s) mają ten sam poziom w paśmie >3 kHz co v6. Wyciszenie 23,37–23,50 s zaczyna się po szczycie odłożenia; ogon zachowany lepiej niż w v6. Koniec pliku bez trzasku: ostatnie próbki ~1e-6, maks. skok w ostatnich 0,2 s 0,012. |

Uwaga z Dodatku 3 (wyciszenie tła przed szelestem) jest załatwiona.
