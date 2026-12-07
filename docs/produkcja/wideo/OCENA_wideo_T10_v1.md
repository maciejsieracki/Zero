# OCENA — ZERO-E01-T10-WIDEO-010 — wstawka T−10 (serwis TV), v1

Rola: niezależny Evaluator. Data: 2026-12-07. Oceniany plik: `media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV.mp4`
(854x480, 24 kl/s, 28,500 s, 3,04 MB). Nie czytano raportów Operatora, KONTROLA_czasow_T10.md, json obok filmu, meta klipów,
logów kosztów ani skryptów. Wycinki i klatki: scratchpad `ewal_t10_wideo/`. Koszt oceny: 0 (bez STT, bez generacji).

## Werdykt: **FAIL** (jedna poprawka montażowa, koszt 0) + uwagi

| K | Wynik | Ustalenia (z pomiaru i obejrzanych klatek) |
|---|---|---|
| K1 Treść | PASS | Ścieżka mowy = take ElevenLabs `104_…PQw4j7YWyRPYDj4mf6uC` (tekst = scenariusz dosłownie, „WHO” czytane „Wu Ha O”). Wszystkie 4 odcinki mowy take'u odnalezione w filmie w kolejności (korelacja 0,86–0,99): „Światowa…Genewie.” 4,505–8,815; „Temat.” 9,715–10,105; „Niezidentyfikowane…Skandynawii.” 10,725–15,615; „Rzecznik WHO…niepokoju.” 16,502–22,122 s. Usunięto tylko 0,135 s ciszy w pauzie (take 9,28–9,53) — żadnej głoski. UJ6-04 (23,5–28,5) bez mowy: odwraca kartkę 24,0–25,3, potem odwraca się do kamery. Uwaga: weryfikacja tożsamością audio z take'iem, nie STT. |
| K2 Usta | PASS | Klatki co 0,1 s: start fraz Δ = 0,00 / +0,08 / +0,08 / 0,00 s; końce fraz ≤0,1 s. Brak odcinków ≥0,4 s niezgodności. Usta zamknięte w pauzach (9,0–9,7; 10,2–10,7; 14,06–14,18; 15,7–16,4; od 22,0) oraz w całym UJ6-01 i UJ6-04. |
| K3 Obraz | PASS-WITH-NOTES | Prezenterka i studio zgodne z planszą FINAL v2; kartki: UJ6-01 = 2, UJ6-02 = 2, UJ6-04 = 2 (w 23,5–24,0 druga kartka częściowo zasłonięta paskiem). Cięcia czyste (96, 384, 564), brak czarnych klatek i migotania, brak napisów/logo poza paskiem, brak zniekształceń twarzy/rąk. **(a) UJ6-03 jest rozciągnięty**: klatki źródła 9–166 (158) rozłożone na 180 klatek = tempo 0,878×, realizowane powtórzeniem co ~7.–8. klatki (różnica ~0,02 vs 1–5 dla zwykłych) → rytmiczne „przycięcie” ok. 3 Hz, najbardziej w ruchu głowy 22,7–23,4 s. Mruganie 0,29 s (UJ6-02: 0,25 s) — zwolnienie samo w sobie mało widoczne, przycięcia tak. **(b) Uśmiech w UJ6-02 razi**: szeroki uśmiech z zębami i uniesionymi policzkami przy „Organizacja Zdrowia” (5,4–5,8), „Niezidentyfikowane” (11,0–11,4) i „i Skandynawii” (14,4–15,3) — przeczy tonowi „zarządzany niepokój”. UJ6-03 ton poprawny. UJ6-01: oczy spuszczone 0,2–2,3 s (czyta kartki) — dopuszczalne. |
| K4 Pasek WHO | PASS | „WHO — POSIEDZENIE KRYZYSOWE” identyczny we wszystkich 684 klatkach (0–683), czytelny w 480p (wys. liter ~20 px), bez logo kanału i marek. |
| K5 Dźwięk | **FAIL** | Dżingiel 0,0–3,9 s, nie zachodzi na mowę (start 4,505). **Poziom**: wzmocnienie względem pliku dżingla −22,1 dB (korpus 0,75–2,0 s), −20,8 dB (ogon); średnio −21,2 dB. Wzorzec sceny 5 zmierzony na v8 (różnica v8−v7 vs `scena05_…v1_amoll.mp3`): −18,8 dB przed/po dialogu, −23,2 dB pod dialogiem (zgodne z ECHO-184). Odchyłka −2,4 dB (korpus −3,3 dB) > ±0,5 dB. Uwaga: dżingiel jako plik jest o 5,5 LU głośniejszy od muzyki sc. 5 (−10,0 vs −15,5 LUFS), więc przy −18,8 dB zabrzmi ok. 5,5 LU głośniej niż muzyka sc. 5 (−28,8 vs −34,3 LUFS) — patrz ABC niżej. Tło studia −44,9 dBFS RMS vs mowa −22,1 → ok. 23 dB pod mową, szum, nie element główny. Szelest kartki 24,0–24,6 s = podniesienie i odwrócenie kartki (24,0–24,7) — zgrany; odłożenie (25,1–25,3) bez dźwięku (drobne). |
| K6 Długość/plik | PASS | 28,500 s (obraz i audio), 3,04 MB < 90 MB. Cięcia 0–4 / 4–16 / 16–23,5 / 23,5–28,5 s. |

## Co poprawić

1. **K5 (wymagane, montaż, koszt 0):** ustawić stałe wzmocnienie dżingla −18,8 dB względem pliku (+2,4 dB do obecnego; usunąć różnicę korpus/ogon), rampa 0,5 s na wejściu bez zmian; sprawdzić, że wybrzmienie kończy się przed 4,5 s.
   - **ABC dla właściciela** (bo wzorzec „wzmocnienia” i wzorzec „głośności słyszanej” dają tu przeciwne kierunki): A) −18,8 dB względem pliku (jak ECHO-184; dżingiel ~−28,8 LUFS, wyraźny); B) głośność słyszana równa muzyce sc. 5 (~−34,3 LUFS, czyli ok. −24,3 dB wzgl. pliku; ciszej niż teraz); C) zostaje jak jest (−30,9 LUFS). Rekomendacja: A (litera ECHO-184).
2. **K3a (zalecane, montaż, koszt 0):** UJ6-03 — zamiast powtarzania klatek zastosować interpolację ruchu (np. `minterpolate` mci) przy tym samym tempie 0,878×, by usunąć przycięcia ~3 Hz; bez zmiany osi czasu i synchronizacji ust.
3. **K3b (decyzja właściciela):** uśmiech w UJ6-02. Montażowo nie da się go usunąć. Jeśli razi — ponowienie UJ6-02 (12 s, prompt: neutralna, poważna mimika, bez uśmiechu z zębami), szacunek ok. 0,95 USD (proporcjonalnie do 2,30 USD za 29 s; dokładny koszt do potwierdzenia przez Operatora) — wymaga nowej zgody (limit ECHO-187 wyczerpany).

Uwaga drobna: w UJ6-04 pasek zasłania częściowo drugą kartkę w 23,5–24,0 s; kartki są dwie — nie jest to błąd ciągłości.
