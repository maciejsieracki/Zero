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
