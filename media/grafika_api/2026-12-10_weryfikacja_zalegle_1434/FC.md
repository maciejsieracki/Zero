# FC — GRAF-API-012-weryfikacja-zalegle-1434 (Final Control, runda 1)

Rola: Final Control (nie byłem Evaluatorem ani zlecającym). Podstawa: obrazy z `src7` (tylko odczyt), otwarte i powiększone przeze mnie; `python3 -I`, PIL 13.0.0. Wycinki i skrypty: `/tmp/claude-0/s/401935945138/scratchpad/fc_012/`. Bez commita, bez płatnego API. Nie wystawiam READY_FOR_DEPLOY.

## Werdykty

| Pozycja | EVAL | **FC** | Przebieg |
|---|---|---|---|
| UJ8-01 START v3 | BLOCK + WAIT proc. | **BLOCK + WAIT proc.** (FIX zmieniony: pełna regeneracja) | 3/5 FAIL → następny 4/5 |
| UJ8-20 START v2 | WAIT proc. | **WAIT proc.** (obraz bez FALSE) | 2/5 |
| UJ8-21 START v2 | BLOCK | **BLOCK** (zarzut ust obalony) | 2/5 FAIL → 3/5 |
| UJ8-23 START v2 | BLOCK | **BLOCK** (tabliczka przeklasyfikowana na UWAGĘ B-187) | 2/5 FAIL → 3/5 |
| UJ9-15 START v2 | CLEAR | **CLEAR** | 2/5 |
| UJ9-17 START v2 | BLOCK + WAIT proc. | **BLOCK + WAIT proc.** | 2/5 FAIL → 3/5 |
| Eksporty HD UJ8-22/-26/-30 | CLEAR | **CLEAR** (każdy); zestaw §2 niepełny (brak UJ8-10) | eksport, nie przebieg |

Zmiany werdyktów: brak. Zmiany w uzasadnieniach i FIX: UJ8-01 (metoda FIX), UJ8-21 (usta), UJ8-23 (tabliczka), eksporty (brak UJ8-10).

## 1. Zlecenie i ID

- `ZLECENIE.md` jest w commicie 1b7fb36 (15:10:51 UTC) i potem się nie zmieniało. Oceny: EVAL_d b704c52 (15:12:50), EVAL_a 14f4b47 (15:16:00), EVAL_c 4ef782d (15:17:30), EVAL_b 83ea6de (15:18:06). **Zlecenie powstało przed ocenami: TAK.**
- ID `GRAF-API-012` jest spójne w katalogu, nagłówku, plikach EVAL i commitach.
- Uwagi formalne: (a) zlecenie wymienia ab355d7 wśród commitów „14:34–14:44”, a ab355d7 ma 15:16 CET; (b) „przegląd ok. 16:12” CET jest późniejszy niż commit zlecenia (16:10:51 CET); (c) b704c52 łączy w jednym commicie GRAF-API-011 i 012. Nie wpływa na werdykty.

## 2. BLOCK — sprawdzenie na obrazie

**UJ8-01 v3 — POTWIERDZONY.** Kolumna x=75 jest szarokremowa przy pomarańczowym drewnie x=76–78 (y=300: 166/139/125 przy 167/112/77; y=600: 234/223/200 przy 212/143/96). Odbarwione wiersze x=75 (chroma < 0,6 sąsiada): P01 648, v3 469. Usunięty jest tylko odcinek y≈96–225, reszta (y 241–431, 548–722, 855–954) zostaje (`u01_left_p1_vs_v3_x6_y250.png`, ×6, P01|v3). Prawa (x≈1843) i górna (y=81) krawędź są czyste. **Korekta FIX EVAL_a:** paczka §3.1(c) mówi „if … any … seam … is visible at 1:1 or ×3, discard it and regenerate the whole frame”. Druga maska na tym samym śladzie jest niezgodna z §3.1(c) i B-234 („inna geometria”), więc FIX = pełna regeneracja. WAIT proc.: brak plików masek M1/M2, promptu i parametrów. Skala ×1,0 jest zapisana w `.md` („identity export”), więc tego punktu EVAL_a nie potwierdzam.

**UJ8-21 v2 — POTWIERDZONY (miejsce i ściana), OBALONY (usta).**
- Marek siedzi na krześle po lewej stronie stołu, przed ścianą z obrazkiem. Tylne krzesło przed kredensem jest puste (`u21_full.png`). Karta P2 §3 przewiduje „Krzesło Marka (tylne) — siedzi”, a w UJ8-20 v2 i UJ8-23 v2 siedzi przed kredensem → B-240/K-48.
- Ściana jest rozciągnięta: lodówka–przejście ≈790 px przy przejściu z ościeżnicą ≈520 px (≈1,5), w UJ8-23 v2 ≈310:385 (≈0,8). Krzesełko stoi na LEWO od makaty, a w UJ8-20 v2 i UJ8-23 v2 na prawo → K-36. To ta sama przyczyna co B-240 (ścianę poszerzono pod Marka).
- **Usta:** zamknięte, szerokość 528–566/568 px = **≈38–40 px** (`u21_face_x4.png`, pomiar progowy y 406–409). **START nie ma okna mowy:** klip 0–4,917 s, mowa 1,27–4,56 s, klatka START to t=0 („0–1,1 czyta”). Według dopisu B-112 liczy się tylko, że usta są zamknięte, a są → V-17 TRUE. Tak samo FC GRAF-API-006 (UJ8-25) i STATUS (UJ8-05-06). Ocena EVAL_b „w kierunku F” jest obalona. W FIX zostaje ≥ ok. 40 px jako zalecenie K-17 („będą widoczne” w klipie z mową).

**UJ8-23 v2 — POTWIERDZONY (wzrok), PRZEKLASYFIKOWANY (lodówka).**
- Wzrok: głowa jest frontalna, tęczówki wyśrodkowane w szparach, powieki opuszczone (`u23_eyes_x10.png`, `u23_marek_x2.png`). Wzrok idzie w dół i na wprost ku blatowi, a kartki są z boku, w kadrze-prawo na wysokości piersi. V-20/V-51 FALSE, regresja względem P01 (B-189).
- Tabliczka lodówki (x≈422–447, y≈263–270): przy ×3–×7 widać kreski podobne do znaków (`u23_fridge_x7.png`), ale żadnego czytelnego znaku. W 480p tabliczka jest jednolita (`u23_fridge_480p_x8.png`). Kryterium B-187 mówi „resztki 1–5 px niewidoczne w 480p = UWAGA, nie FAIL”, więc to UWAGA B-187, a nie samodzielny powód BLOCK. W FIX zostaje, bo maska i tak jest otwierana.

**UJ9-17 v2 — POTWIERDZONY.** Natywny 17 vs 15: zmiany tylko w masce (bbox 1008–1169 × 403–434), 0 px poza maską. Tuż pod dolną krawędzią maski zostały niezmienione piksele dolnego obrysu STAREJ tęczówki: lewe oko y=433, x 1019–1025, L 40–67; prawe oko y=426, x 1126–1132, L 79–106. Teraz leżą pod białkiem jako ciemna wcinka w linii powieki (`u17_Leye_low_15vs17_x8.png`, `u17_Reye_low_15vs17_x8.png`). **Korekta dowodu EVAL_c:** właściwym odniesieniem jest dalsza linia dolnej powieki (L ≈90–125 lewe, ≈120–137 prawe), a nie skóra „150–220”. Kontrast jest więc ok. 2×, a nie 3–4×. Ślad jest subtelny, ale widoczny przy ×4 → B-242 → FAIL (B-234). WAIT proc.: brak `_produkcja.md`, czyli brak promptu, negatywu i parametrów.

## 3. CLEAR — sprawdzenie krytyczne

**UJ9-15 v2 — CLEAR potwierdzony.**
- Strefa B-236 (x 900–1140, y 450–700, ×3): tło jest jednolicie miękkie, bez schodka (`u15_seam_x3.png`).
- Mapa krawędzi (`u15_edges.png`): w tle 0 ostrych wysp, ostre są tylko postać, monitor, telefon i oparcie fotela (pierwszy plan).
- Nad każdym oparciem jest operator (`u15_bg_chairs.png`). Ekrany i telefon są bez znaków.
- Eksport = Lanczos(natywny), bbox różnicy None.
- Paczka (695da97): natywny ✔; masek nie było; prompt i negatyw dosłownie oraz parametry w `_produkcja.md` ✔; skala liczbowo (×1,14833/×1,14772) w `.md` ✔; SHA PNG i natywnego ✔.
- Brak pola skali w manifeście to **uwaga formalna, nie WAIT**. 695da97 wymaga skali w paczce, nie w JSON. Precedens FC GRAF-API-006: WAIT eksportów był dlatego, że skali nie było liczbowo NIGDZIE, a UJ8-25 v2 przyjęto z tym samym układem manifestu i skalą „około ×1,148” w `.md`.
- Pytanie techniczne do orkiestratora: K-52 („SHA-256 każdego pliku”, `sha256sum -c`) a brak SHA `.md`/`_produkcja.md`. FC-006 uznał to za wykraczające poza 695da97. Stosuję ten precedens.

**UJ8-20 v2 — WAIT procesowy potwierdzony.**
- Diff natywny–P01: bbox 1215–1318 × 335–450 (głowa), 0 poza nim. Eksport = Lanczos(natywny).
- Edycja lokalna bez pliku maski, promptu, negatywu i parametrów → K-52 = WAIT.
- **Wzrok:** głowa jest skręcona w kadr-prawo i pochylona, tęczówki w prawych kącikach, powieki przymknięte (`u20_marek_x3.png`, `u20_eyes_x15.png`). Kierunek prawo-dół trafia w kartki, w ich górną część. V-20 TRUE z uwagą (bez numeru rejestru).
- Uzasadnienie EVAL_a „K-007 otwarte, więc nie CLEAR” jest koliste: K-007 to zarzut, który ta poprawka usuwa. Podstawą WAIT jest wyłącznie K-52.

**Eksporty HD — CLEAR potwierdzony, ale zestaw niepełny.**
- `sha256sum -c` daje 7/7 OK. Lanczos(oryginał) = eksport (bbox None) dla 22/26/30. Manifest ma skalę, narzędzie, crop/pad null. ab355d7 zmienia tylko manifest i SHA256SUMS.
- **Ukryta luka:** paczka 01 §2/§0.3 (w. 40, 103, 156) przewiduje **4** eksporty: UJ8-10, -22, -26, -30. Eksportu `E01_SC07_UJ8-10_start_1920x1080.png` nie ma w żadnym katalogu `src7` ani w historii git.
- Tej luki nie wykrył EVAL_d (zakres zlecenia obejmował 3), FC-006 ani STATUS. Trzy eksporty są CLEAR, ale pozycja UJ8-10 pozostaje otwarta (ECHO-248: przekazana drugiej sesji).

## 4. Liczniki (B-237: liczą się przebiegi ocenione)

- UJ8-01: r1 (b902682) = 1, P01 = 2, **v3 = 3/5**. Według K-001 „paczka 01 = przebieg 2 z 5” i paczki §3.1 „pass 3 of 5” reguła „P01 = przebieg 1” tu nie obowiązuje.
- UJ8-20: P01 = 1, **v2 = 2/5**. UJ8-23 START: P01 = 1, **v2 = 2/5**.
- UJ8-21, UJ9-15, UJ9-17: P02 = 1 (STATUS: „1/5 FAIL”), **v2 = 2/5**. R1–R3 z `_produkcja` to próby wewnętrzne wykonawcy.
- Eksporty: bez licznika, bo nie ma generacji.

## 5. Nowe błędy — rejestr i scalenia

Nowych numerów B nie ma. Wszystko pasuje do istniejących pozycji:
- UJ8-01 F1 → **B-234** (V-62), K-001;
- UJ8-21 miejsce i ściana → **B-240** (K-48), a skala ściany jako skutek → K-36. Jedno zgłoszenie, nie dwa;
- UJ8-23 wzrok → **B-189** (regresja), tabliczka → **B-187** (UWAGA);
- UJ9-17 → **B-234/B-190** (ten sam mechanizm co w FC_P02, mniejszy zasięg);
- braki paczek → **K-52**/695da97;
- brak eksportu UJ8-10 → pozycja paczki §2 (proces), bez B.

Uwaga do tematu reguł (propozycja, nie scalam): w B-234 dopisać „po zmianie kierunku wzroku maska obejmuje cały dolny obrys starej tęczówki aż do linii powieki”. Dwa przypadki: UJ9-17 v1 i v2.

## 6. FIX

```text
FIX UJ8-01 START v3 → v4 (przebieg 4/5): per package 01 §3.1(c) the local edit left a trace, so DISCARD it and REGENERATE THE WHOLE FRAME with prompt §3.1(d) without the EDIT SCOPE sentence. Copy the board drawing line for line from E01_SC07_UJ8-01_start.png (P01); keep wall ochre, ledge wood with both chalk sticks (as in v3, y 961–962 ≈214/139/85), board state A. All four outer frame edges: brown frame wood meets ochre plaster in ONE clean warm line; no pale/cream/grey 1-px outline (check x≈75 full height, y≈81, x≈1846). Deliver: native, prompt+negative verbatim, parameters, scale, SHA-256 of every file.
```

```text
FIX UJ8-21 START v2 → v3 (3/5): full regeneration per EVAL_b FIX (Marek on the BACK chair in front of the dresser, left chair empty; back-wall proportions and high chair to the RIGHT of the wall hanging as in UJ8-20 v2 / UJ8-23 v2). Mouth closed; for the speech clip keep the mouth clearly visible, ≥ about 40 px wide at 1920x1080. Package: prompt+negative, parameters, scale, SHA.
```

```text
FIX UJ8-23 START v2 → v3 (3/5): local edit on E01_SC07_UJ8-23_start_v2_native.png: (1) Marek's irises toward frame-RIGHT and down so the gaze ends on the three sheets in his LEFT hand; head, lids, mouth unchanged; (2) refrigerator plate x≈422–447, y≈263–270 (export) → plain blank plate. Masks only there, 0 px outside; one Lanczos export; deliver mask, prompt+negative, parameters, scale, SHA.
```

```text
FIX UJ9-17 START v2 → v3 (3/5): per EVAL_c FIX, but the new mask must include the old iris outline down to and including the lower-lid line: native left eye x 1017–1028, y 431–435; right eye x 1124–1134, y 425–428; repaint to the continuing lower-lid line (left L≈90–125, right L≈120–137). Base = UJ9-15 v2 native b50929eb…; 0 px outside the mask; add _produkcja.md (tool, call, prompt+negative verbatim), mask SHA, scale.
```

Bez zmian obrazu: UJ8-20 (maska głowy z SHA, prompt i negatyw, parametry, skala liczbowo w manifeście), UJ9-15 (pole skali w manifeście, formalnie), eksporty (dostarczyć `E01_SC07_UJ8-10_start_1920x1080.png`: Lanczos 1671×941→1920×1080, skala x/y osobno).

## 7. Najsłabszy węzeł

**Węzeł b.** Dwa z czterech zarzutów wymagały korekty. Usta: ocena „w kierunku F” bez sprawdzenia, że START leży przed oknem mowy (dopis B-112). Tabliczka: FALSE wbrew progowi B-187. Werdykty się utrzymały, bo opierają się na B-240 i V-20.

Najsłabszy punkt tematu jako całości to zakres zlecenia. „Kontrola wszystkich” objęła 3 eksporty, choć paczka §2 wymaga 4. Brak UJ8-10 przeszedł niezauważony przez FC-006, EVAL_d i STATUS.

Pozostałe drobne korekty: węzeł a (FIX niezgodny z §3.1(c); kolisty argument K-007), węzeł c (zawyżone odniesienie jasności w dowodzie UJ9-17).

DEPLOY/PUSH: NIE WYKONANO.
