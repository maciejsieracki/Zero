# Ocena klatek sc. 8 — paczka 01, węzeł P01-d, runda 1 (niezależny Evaluator)

- **Materiał:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/`, 7 plików E01_SC08_*. SHA-256 = `SHA256SUMS.txt`.
- **Wzorce:** V-01…V-65, brief, karta sc. 8 (A0.4), M02 `widok_S_v5`/`glowny_v6`, DYZURNA/MARTA, S2-H. Cropy w scratchpadzie.
- **UJ9-03 (Marta, blok 32): brak w paczce**
- **D6 nierozstrzygnięte** → bloki 33–36 i 39 = HELD (V-53).
- **Rozdzielczość:** sześć plików 1672×941, nie 1920×1080 → V-01 FALSE (B-235). Tylko UJ9-16 = 1920×1080.

| Klatka | Werdykt |
|---|---|
| UJ9-02 | **BLOCK** |
| UJ9-04 | **BLOCK** (HELD D6) |
| UJ9-05 | **BLOCK** (HELD D6) |
| UJ9-06 | **BLOCK** (HELD D6) |
| UJ9-07 | **BLOCK** (HELD D6) |
| UJ9-10 | **BLOCK** (HELD D6) |
| UJ9-16 | **CLEAR** |

## UJ9-02 (blok 31) — BLOCK
K-002 sprawdzone: puste czarne krzesło (x≈860–1220, y≈665–941) i krawędź biurka są — TRUE. Twarz, kucyk, koszula, usta zamknięte, wzrok w lewo (`face` ×3) — TRUE.
- **V-42/V-59 (B-231):** puste oparcie x≈37–130, y≈607–637 przed operatorką, która siedzi twarzą do kamery (crop `chairsL` ×3).
- **V-03 (B-234):** ślad łaty: poziome pasy w ciemnym „monitorze” x≈640–745, y≈550–612 i schodkowa krawędź barku operatora x≈720–745 (crop `patch` ×4, kontrast).
- **V-01:** 1672×941.
- **Poprawka:** usuń oparcie x≈37–130 (pokaż istniejący biurko/ekran), przemaluj obszar x≈620–800, y≈530–630 jako czysty tył monitora z ciągłą krawędzią barku; eksport 1920×1080 bez kadrowania.

## UJ9-04 (blok 33) — BLOCK
TRUE: telefon przy lewej krawędzi, słuchawka na widełkach z prawej, 5 przycisków, ciągły przewód (crop `phone` ×2); Marta w prawej połowie, 3/4 w lewo, usta zamknięte, ręce wzdłuż ciała (`face`, `waist`).
- **V-36 (G-09):** operatorzy w tle siedzą przodem do okien, nie do telebimu; biurka stoją pod oknami, brak wolnego przejścia (crop `bg` ×2).
- **V-45 (B-187):** czytelne „LG” na ramce monitora x≈1575, y≈663 (crop `logo` ×5).
- **Poprawka:** rzędy biurek przodem do telebimu (operatorzy zwróceni w lewo kadru), wolny pas przy oknach, ramki monitorów bez znaków.

## UJ9-05 (blok 34) — BLOCK
- **V-16/V-61 (B-233):** przy słuchawce trzy oderwane opuszki x≈680–720, y≈450–550, bez dłoni i przedramienia od prawego ramienia (crop `hand` ×3). Usta zamknięte — TRUE.
- **Poprawka:** pokaż palce prawej dłoni połączone z dłonią za policzkiem i fragment uniesionego prawego przedramienia przy lewej krawędzi.

## UJ9-06 (blok 35) — BLOCK
- **V-43/V-51:** tło ma czytelną mapę Polski, a karta wymaga tła „całkowicie nieostrego” (crop `bg`).
- **V-23/V-25/V-35:** na ścianie za nią drugi aparat ze słuchawką x≈600–646, y≈420–490, a ona trzyma słuchawkę; telebim za plecami przeczy ustawieniu twarzą do telefonu.
- **V-42:** puste krzesła, brak operatorów.
- **V-61:** widać całą dłoń i słuchawkę; karta: tylko krawędź za policzkiem (`hand`).
- **Poprawka:** duże zbliżenie twarzy (broda–czoło), tło jednolicie rozmyte ściana/okno bez telebimu, aparatu i krzeseł; słuchawka tylko krawędzią za prawym policzkiem.

## UJ9-07 (blok 36) — BLOCK (HELD D6 + V-01)
TRUE: aparat przy lewej krawędzi, widełki puste, 5 przycisków (V-60), przewód ciągły (`cord`), prawa ręka/prawe ucho, usta zamknięte i widoczne (`face`, `hand`).
- **Uwaga V-24:** słuchawka kanciasta, ciemniejsza niż w UJ9-04.
- **Poprawka:** eksport 1920×1080; model słuchawki jak w UJ9-04; czekać na D6.

## UJ9-10 (blok 39) — BLOCK (HELD D6 + V-01)
TRUE: jedna osoba, 3/4 w lewo, usta zamknięte, okna nieostre, brak krzeseł. Uwaga V-21: głowa ok. 0,52 szerokości — na granicy prawej połowy.
- **Poprawka:** eksport 1920×1080, Marta lekko w prawo; czekać na D6.

## UJ9-16 (blok 44) — CLEAR
Sprawdzone: V-01 (1920×1080), V-09 (0 osób, 0 cieni), V-23/V-24 (jedna szafa dwudrzwiowa, dwa uchwyty, skrzynka na górze i tabliczka jak w S2-H; crop `handles` ×2,5, `box` ×3), V-25 (oba skrzydła domknięte, brak teczki), V-44/V-45 (tabliczka gładka, kratki to otwory; `plate` ×3, `box`), V-35/V-55 (roślina z lewej, telebim z prawej, jak `glowny_v6`), V-43 (zielona mapa), V-03 (krawędzie uchwytów i szczeliny czyste). Spojrzenie UJ9-15→16: WAIT (montaż).
