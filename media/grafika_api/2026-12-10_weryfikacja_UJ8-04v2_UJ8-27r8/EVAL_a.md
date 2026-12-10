# EVAL_a — UJ8-04 START v2 (GRAF-API-010, węzeł a, runda 1)

**Rola:** Evaluator, niezależny. **Klatka:** `media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_01/uj8_04_v2/E01_SC07_UJ8-04_start_v2.png`
**SHA-256:** `6b3a259bc3a9674dc0e5aa47089aa00a85982c28078bb58a73df7cd31c5acc02`, 1920×1080 RGB (bez alfy)
**Ujęcie:** blok 4, UJ8-04 START, K2, zbliżenie Marka. Instrukcja: paczka 01 §3.2 (lokalna edycja tła). Rejestr: WIDEO-E01-K-004.
**Baza:** paczka 01 `E01_SC07_UJ8-04_start.png`, SHA `16dc0b42…9b45` (zgodne z §3.2), 1672×941. Wzorzec proporcji: UJ8-10 (PRZYJĘTA), M09 główny.
**RUN:** 2 z 5 (licznik bez zerowania).

## WERDYKT: **BLOCK** (FAIL obrazu w przebiegu 2/5, z powrotem do Obrony)

Główny cel poprawki, czyli węższy filar, jest osiągnięty tylko częściowo. Przy tym lokalna edycja zostawiła **widoczne ślady maski**: jasną obwódkę po starym filarze przy lewym barku, smugi, ducha starego szczebla okna i resztki ramy przy prawym barku. Są to błędy z rejestru (B-234, B-190, B-236), więc według B-242 / K-50 nie mogą współistnieć z CLEAR. §0.4 paczki mówi wprost: przy jakimkolwiek szwie, halo, duchu albo półprzezroczystym kształcie edycję należy odrzucić i zrobić pełną regenerację.

## Kontrole techniczne (policzone samodzielnie, `python3 -I`, PIL)

- `sha256sum -c SHA256SUMS.txt`: wszystkie 6 plików OK.
- Eksport: plik natywny 1672×941 → 1920×1080 Lanczos. Moja reprodukcja `resize(LANCZOS)` daje różnicę 0 pikseli, maks. 0, więc eksport jest odtwarzalny. Skala ×1,148 / ×1,148, bez wycinka, czyli ≤ ×1,5 (581464d / K-49): **TRUE**.
- Diff plik natywny ↔ baza P01: zmienionych 437 539 px, **poza maską 0**, na Marku 0. Obwiednia zmian x 374–1429, y 0–788; maska (wartości 0/255) x 371–1432, y 0–792. Zgadza się z deklaracją manifestu, ale V-62 mówi jasno: „0 poza maską” nie dowodzi poprawności treści.
- Przy usuwaniu filara maska zachowała 4–6 px pasa przy konturze włosów i barków (zgodnie z §3.2 c). W tym pasie zostały piksele **starej ściany**, które teraz sąsiadują z ciemną szybą. To jest źródło F1, F2 i F4.

## Ustalenia (ID stałe; współrzędne w eksporcie 1920×1080, chyba że zaznaczono „nat.”)

- **F1, V-03 / V-62 / V-64 (C), B-234, B-190, B-236, K-43, K-45.** Lewy bark, x ≈ 700–900, y ≈ 690–780. Między nową ciemną szybą a konturem koszuli biegnie jasnobeżowa obwódka szerokości ok. 10–15 px w kolorze dawnego filara. Nad barkiem, x ≈ 790–850, y ≈ 640–760, są pionowe smugi („grzebień”) na styku ościeża i barku. Widać to w 1:1. Dowód: `eval_04v2/cmp_lshoulder.png` (baza ↔ v2), `c_leftshoulder.png`, `c_leftwin_boost.png`. **FALSE.**
- **F2, V-03 / V-62 (C), B-234.** Prawy bark, x ≈ 1565–1600, y ≈ 755–790: na linii barku zostały jasne fragmenty dawnej ramy okna. Dowód: `cmp_rshoulder.png`. **FALSE.**
- **F3, V-03 (C), B-190; §3.2 (b) „one vertical centre bar … both pane columns equally wide”.** W lewym oknie, równolegle do nowego słupka środkowego (nat. x ≈ 435–495), biegnie półprzezroczysty jaśniejszy pas po starym słupku (nat. x ≈ 375–430). Przy y = 300 jasność wynosi 42–45 wobec szyby 35. Słupek wygląda na podwojony i rozmyty. Kolumny szyb mają ok. 280 i 245 px, więc nie są równe. Dowód: `c_leftwin.png`, `c_leftwin_boost.png`. **FALSE.**
- **F4, V-03 / V-27 (C), B-190.** Kępka włosów na czubku głowy, x ≈ 1195–1260, y ≈ 10–60: w szczelinie kępki nadal widać beżową ścianę starego filara. Tuż obok, poza konturem włosów, jest już granatowa szyba, więc głębia jest niespójna. Dowód: `cmp_tuft.png` (góra baza, dół v2). **FALSE.**
- **F5, V-55 / V-56 (C), B-228 (zarzut E1 z K-004).** Pomiar przy nat. y = 20: sama ściana filara ma x 811–1051, czyli ≈ 241 px (zalecane ≈ 200 przy x 810–1010; w bazie ściana miała 691–1094, ≈ 404). Lewe okno: od ramy zewnętrznej do ościeża ≈ 111–810, czyli ≈ 700, stosunek ≈ 0,34 (mieści się w 0,27–0,36). Prawe okno poszerzyło się tylko o ≈ 32 px (szyba od 1154 → 1122). Ma ≈ 1052–1600, czyli ≈ 550 px, stosunek ≈ 0,44, **poza zakresem 0,27–0,36** i poniżej wymaganych 600–700 px. Poszerzenie jest asymetryczne. Filar jest wyraźnie węższy niż w bazie, ale warunek K-004 dla prawego okna nie jest spełniony. Granica ościeża/ramy jest rozmyta, więc niepewność wynosi ok. ±30 px; nawet przy tej tolerancji stosunek nie mieści się w progu. **FALSE.**
- **Uwaga, bez wpływu na werdykt:** lewa krawędź cienia na filarze (x ≈ 905–935, y ≈ 100–330) ma kształt S. Czytam to jako cień głowy na ścianie, nie jako błąd.

## Checklista §3 (skrót)

- **A:** V-01 TRUE (1920×1080, 16:9, bez pasów); V-02 TRUE; **V-03 FALSE** (F1–F4); **V-04 FALSE** (mikroregresja na krawędzi poprawianego obszaru: barki, włosy); V-05 TRUE.
- **B:** V-06, V-07, V-08 TRUE (anime, ciepła noc, brak współczesnych urządzeń).
- **C:** V-09 = 1 osoba, TRUE. V-10 TRUE. V-11–V-14 TRUE: twarz, włosy i koszula z kieszenią po jego lewej zgadzają się z `DABROWSKI_P2_41_glowny`; Marek wygląda na ok. 41 lat; piksele identyczne z bazą. V-16 N/D (dłoni brak w kadrze; kreda poniżej dolnej krawędzi zgodnie z „Ciągłość”). **V-17 TRUE: usta zamknięte, szerokość od kącika do kącika ≈ 92 px (x ≈ 1008–1100, y ≈ 485), próg 40 px (48eb079), mówi 2,00–8,43 s.** V-18 TRUE (lekko ściągnięte brwi). V-19–V-21 TRUE (patrzy w lewo-w górę, kadr P). V-22 N/D (ręki nie widać).
- **D:** V-23–V-27: kreda poza kadrem zgodnie z blokiem; V-27 FALSE (F4).
- **E:** V-28: mapa z briefu §4.1 / karty K2 (tło: okna E). V-29–V-34 N/D (drzwi poza kadrem; K2-001 nie wstrzymuje tej klatki według §3.2). V-35 TRUE (dwa okna w tle). V-36–V-42 N/D albo TRUE.
- **F:** V-44, V-45 TRUE (brak tekstu i logo w szybach i na ramach).
- **G:** V-46, V-47 TRUE.
- **H:** V-49 TRUE (K2, zbliżenie od piersi); V-50 TRUE (wobec UJ8-10 inny plan i kadr).
- **I:** V-51 FALSE w części „BACKGROUND DETAIL” (proporcja prawego okna F5, „one continuous depth blur” F1/F3).
- **J:** V-53 TRUE (blok zwolniony przez §3.2); V-54 N/D.
- **K:** **V-55 / V-56 FALSE** (F5); V-57–V-61 N/D; **V-62 / V-63 FALSE co do treści** (diff poprawny, ślady widoczne); **V-64 FALSE** (F1: nowe halo); V-65 TRUE (plik dekodowalny, SHA po odczycie).
- **Rejestr uwag:** K-004 nie spełnia warunku zaliczenia (F5 i ślady). K2-001 pozostaje otwarte dla szerokiego K2 i nie dotyczy tej klatki.

## FIX (do wklejenia; zgodnie z §0.4 nie kolejna łatka na tej samej geometrii)

```text
FIX for E01_SC07_UJ8-04_start_v2.png: discard the local edit. Do a FULL REGENERATION of block 4 per POPRAWKI_PACZKA_01 §3.2 (delete the EDIT SCOPE sentence), OR a new local edit whose mask reaches the full outline of Marek's hair and shoulders (no protected 4–6 px band of old wall colour). Keep Marek's face, hair, shirt, closed mouth (≥40 px wide), gaze frame-LEFT, K2 close-up.
1. Behind both shoulders and inside the hair tuft at the top -> only the night window or the narrow pillar, no light beige outline, no vertical streaks, no frame fragments.
2. Left window -> exactly ONE centre bar, both pane columns equally wide, no ghost strip.
3. Pillar at the top edge ≈ 1/3 of a window: both windows each ≈ 600–700 px (native 1672) wide, ratio pillar/window 0.27–0.36 for EACH window (the right window must widen too).
Do NOT: halo around hair or shoulders, doubled window bars, patch seams.
Input images: package-01 UJ8-04 (Marek only), accepted UJ8-10 (pillar proportion), M09 main, DABROWSKI_P2_41_glowny / _3_4_lewo, STYL.
```

## Paczka (695da97 / 17309b6): ocena po werdykcie

Pliki `.md` wykonawcy przeczytałem dopiero po zapisaniu werdyktu. Werdykt się nie zmienia.

- **Elementy paczki:** plik natywny, maska, SHA-256 i skala eksportu są i się zgadzają. Promptu ani negatywu nie ma, ale to uzasadnione: według `_produkcja.md` nie było generatora, tylko kompozyt. Parametry kompozytu są opisane jedynie słownie: punkty przeliczenia wierszowego x [370,476,810,1010,1302,1433] ← [370,407,689,1130,1383,1433], interpolacja liniowa, „miękkie wtopienie”. Brakuje skryptu i pliku pośredniego, więc metody nie da się niezależnie odtworzyć. To uwaga procesowa, nie przyczyna BLOCK.
- **Czego raport nie zauważył:** F1–F4 nie są w nim wymienione. Raport twierdzi „bez powielonej obwódki tła”, a obraz temu przeczy (F1, F4). Metoda tłumaczy też F3: rozciągnięcie starych pikseli okna przeniosło stary słupek, a jego cień został przy granicy maski (nat. x 370–407 to strefa przejściowa).
- **Pomiar filara:** raport podaje 200 px (x 810–1010, stosunek 0,326 wobec „średniej” otworów). Mój pomiar ściany przy y = 20 daje x 811–1051, czyli ≈ 241 px. Uśrednianie okien ukrywa to, że prawe okno nie mieści się w progu (F5).
- Zdanie „Ocena i osobny statyczny Final Control” w raporcie wykonawcy to deklaracja. Nie jest dowodem (§4 orkiestracji).

**Status:** UJ8-04 START v2 = **BLOCK** (FAIL, przebieg 2/5, powrót do Obrony). DEPLOY/PUSH: NIE WYKONANO. Bez commita.

Wycinki i diff: `/tmp/claude-0/s/401935945138/scratchpad/eval_04v2/` (`mask_overlay.png`, `diff_native.png`, `cmp_*.png`, `c_*.png`).
