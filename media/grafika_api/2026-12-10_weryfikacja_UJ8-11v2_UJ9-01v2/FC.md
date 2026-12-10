# FC — GRAF-API-009-weryfikacja-UJ8-11v2-UJ9-01v2 (runda 1)

**Rola:** Final Control, osobny agent (nie Evaluator, nie zlecający). Baza: kopia `src5` @ 4ec48ea. `sha256sum -c` UJ8-11: 9/9 OK, UJ9-01: 0 błędów. Wycinki własne ×2–×6 z autokontrastem: `/tmp/claude-0/s/401935945138/scratchpad/fc_009/`. Bez READY_FOR_DEPLOY.

| Klatka | EVAL | FC |
|---|---|---|
| `E01_SC07_UJ8-11_start_v2.png` | a BLOCK | **BLOCK — potwierdzony** (jedna korekta uzasadnienia, zob. 2d) |
| `E01_SC08_UJ9-01_start_v2.png` | b BLOCK | **BLOCK — potwierdzony** (dopisane 2 ukryte uwagi WAIT, zob. 4) |

## 1. Zlecenie i ID
- Wyzwalacz 4ec48ea powstał 14:48:57 UTC. ZLECENIE 14eee5a: 14:51:49, przed EVAL a (a7a0492, 14:57:16) i EVAL b (00f8d29, 14:57:49; 86ab86c dopisuje tylko sekcję „po werdykcie”). Kolejność TRUE.
- ID GRAF-API-009 jest spójne w ZLECENIE, EVAL_a, EVAL_b, w commitach i w `STATUS_WERYFIKACJI` (w. 47). W żadnym innym ZLECENIE nie występuje. TRUE.
- Uwaga do zlecenia FC: `KARTY_UJEC_P2.md` nie zawiera UJ9 (0 trafień). Karta UJ9-01 to `KARTY_UJEC_scena6.md`, którą słusznie przyjął EVAL b.

## 2. UJ8-11 v2
a) **Resztki starej wargi: POTWIERDZONE** (`a_mouth_v2_x6_ac`, `a_mouth_r5_x6`). W punkcie (586–587, 432–433) luminancja wynosi 148–156 przy medianie skóry 170, czyli Δ≈15–22. To prawy koniec dolnej wargi R5. Łuk x 570–578, y 438–440 ma 164–167 przy 172 (Δ≈5–8), to dolny brzeg cienia wargi R5. Oba ślady leżą w masce (natywnie 475–520 × 359–385, co na eksporcie daje ≈545–597 × 412–442). Widoczne przy ×3 z kontrastem, więc według §0.4 („**any** … ghost … visible, discard the edit”) i B-242 jest BLOCK.
b) **§3.3(c) wyklucza łatę: POTWIERDZONE.** Cytat: „**(c) Method — full regeneration** … Why not a local edit: … exactly where masks left seams and halos before (§0.4, B-234). **No masks M1/M2.**”. Dawna M2 to „Vera's lips and mouth corners only”, a §0.4 mówi: „Local edit (**only where this file says so**)”. Łata ust R7 to M2.
c) **Braki w paczce: POTWIERDZONE.** `_produkcja.md` i MANIFEST zawierają tylko R7: prompt (negatyw jest wpleciony w prompt, nie ma osobnego pola) oraz „seed, strength, service model version unknown”. Promptu, negatywu i parametrów R5, czyli przebiegu, z którego pochodzi 99,96 % kadru, nie ma nigdzie. K-52/695da97 daje WAIT procesowy, objęty przez BLOCK.
d) **Drzwi** (`a_door_lines`, `a_handle_x3`): dźwignia x≈812–883, szyld ≈864–888, y≈473; krawędź skrzydła od strony klamki ≈903, futryna ≈935; futryna od strony zawiasów ≈467–470. Wobec x≈800 klamka leży o +12 (początek dźwigni) do +50 (środek), wobec y 510 o −37. Krawędź wobec x≈860 przesuwa się o +43, futryna o +75. **Źródło ±35:** §3.3(g) „leaf width ≈ 410 px (**± 35**)” i nota r4 (N2) „the ± 35 px **width** tolerance”. Tolerancja dotyczy szerokości skrzydła, nie położenia krawędzi. EVAL a oznaczył krawędź jako „FALSE przy ścisłym odczycie (więcej niż ±35)” i to jest **błędne zastosowanie** tolerancji. Twarde warunki są TRUE (lewa połowa 935 < 960, ściana ≈134 px, klamka między głowami, szerokość ≈407). Status: **UWAGA** (drzwi o ≈+45 w prawo, klamka za wysoko, stosunek ≈1,0 zamiast ≈0,9). Nie daje BLOCK, trafia do FIX.
e) **Usta ≈40 px: POTWIERDZONE.** Wiersz y=426, ciemna linia x 549–589, czyli ≈41 px. Prosta, kąciki poziomo, nikt nie mówi (K-17 n/d okna). Kształt TRUE, technika FALSE (pkt a).

## 3. UJ9-01 v2
a) **Długopis w LEWEJ ręce: POTWIERDZONE, BLOCK.** Źródła określają rękę: karta sc. 6 UJ9-01 (w. 337, 345, tabela w. 314: „w PRAWEJ ręce”), blok 30 „Ciągłość”, brief w. 111, V-22 (C) „Marta's pen RIGHT hand”. Prompt R8 też: „pen in her RIGHT hand”. Obraz (`b_arm_x3_ac`, `b_marta_x2`): twarz z profilu w lewo kadru, widać lewe ucho. Ramię wychodzi z barku po stronie kamery (≈1293, 687), łokieć ≈1267/763, dłoń z długopisem ≈1250/747. Postać zwrócona w lewo-w głąb, więc ręka od strony kamery to LEWA.
b) **Przewód i plama: POTWIERDZONE, BLOCK** (`b_mid_x6` wobec `b_mid_r8_x6`). Przewód biegnie zza lewego monitora (≈1113, 722) do ≈1136, 740 i kończy się w powietrzu. W poprzek blatu, w miejscu telefonu R8, leży ciemna smuga y≈732–736, x≈1098–1135. Wszystkie punkty są w masce (255). To B-234.
c) **Zarzuty FC_P02: USUNIĘTE, potwierdzam** (`b_kanon_vs_v2`, zestawienie z `UJ7-01_start_v5`). Na pierwszym planie są operator z papierami po lewej i operator w bieli po prawej, jak w kanonie. Po lewej stronie przejścia biurka są zajęte (3 osoby). Roślina stoi na niskiej szafce przy szafie. Kotwice (telebim, panele, okna, szklane drzwi, kanał) są zgodne.

## 4. BLOCK/WAIT i ukryte uwagi
- Żaden BLOCK nie powinien być WAIT. W UJ9-01 źródła określają rękę, a obraz rozstrzyga sprawę. Ślady łat w obu klatkach są widoczne (B-242).
- **UJ8-11:** werdykt nic nie ukrywa (K-52 jest wpisany jawnie). Korekta dotyczy tylko pkt 2d. Ponadto „Kierunek poprawy” EVAL a, który proponuje warunkową edycję lokalną ust, jest sprzeczny z §3.3(c). To pytanie techniczne do orkiestratora, nie wariant naprawy.
- **UJ9-01, dwie ukryte uwagi:** (1) EVAL b pisze „paczka w porządku”, a `_produkcja.md` nie zawiera parametrów R8/R9 (model, seed, ustawienia), więc K-52 jest niespełniony i daje WAIT procesowy. (2) Słuchawek, smartfona i myszy (brief w. 138) nie widać (`b_desk_marta_x3`). EVAL b uznał to za „nie da się stwierdzić” bez WAIT, a §4 ORKIESTRACJI każe dać WAIT z powodem. Obie uwagi są objęte BLOCK, ale muszą wejść do kontroli v3.

## 5. Nowe błędy (scalone z rejestrem)
- **N-b1 (EVAL b) = duplikat B-185** („nikt nie ustalił, która strona twarzy jest bliżej kamery”, „Operator błędnie zgłosił lewą rękę”, kontrola „skąd wchodzi ramię”). Nie zakładać nowego ID. Dopisać wystąpienie: UJ9-01 r7 i v2, błąd oceniającego (fałszywe TRUE).
- **Metryka F1:** na `…_r7.png` (`b_r7_arm_x25`) ułożenie jest identyczne: ramię przy lewym konturze, widać lewe ucho. EVAL P02-d w. 17 wpisał „długopis w PRAWEJ (`01_marta` ×2)”, a FC_P02 w. 27 potwierdził BLOCK z innych powodów, nie kwestionując ręki. Wynik: **przeoczenie EVAL d (1, fałszywe TRUE V-22 C) i FC_P02 (1, niewykryte)**.
- F2 = B-234 (bez nowego ID). Duch ust UJ8-11 = B-234/B-190.
- **Kandydat (do tematu reguł):** wykonawca zastępuje metodę zapisaną w paczce poprawek („full regeneration, no masks”) łatą maską na własnym przebiegu pośrednim (UJ8-11 v2, „mouth-only”). Rejestr nie ma wpisu o niezgodności metody z paczką (B-234/B-235 opisują skutki, nie wybór metody). Reguła: „sprawdź (c) paczki wobec MANIFEST/`_produkcja.md`, zanim ocenisz piksele”.

## 6. Minimalne FIX
```text
FIX for E01_SC07_UJ8-11_start_v2.png (pass 3 of 5): full regeneration exactly per POPRAWKI_PACZKA_01 §3.3 (d)(e)(f), no mask, no patch on any earlier run; Vera's neutral level mouth must come from the generation itself. Door: hinge-edge frame x≈450, handle-edge frame x≈860, lever x≈800 y≈510 (current v2: ≈470 / ≈935 / ≈850,473 — about 45 px too far right, handle too high). Keep everything that is TRUE in v2. Package: native file, prompt + negative verbatim, model/seed/settings of the run that produced the frame, scale, SHA-256.
```
```text
FIX for E01_SC08_UJ9-01_start_v2.png: (1) the black pen moves from Marta's LEFT hand (arm along the frame-left, camera-side contour of her back) to her RIGHT hand: right forearm from behind her torso, pen above the sheet; left hand on the desk edge or keyboard. (2) Desk x≈1095–1140, y≈720–745: remove the cable ending in mid-air and the dark smear of the removed phone; clean desk, cable behind the monitor stand or none. Keep all else identical. Mask must cover the whole arm-to-shoulder area and the whole trace incl. shadow (B-234). Check after: arm ×4 (shoulder–elbow–hand), mask edge ×3, headset + smartphone on Marta's desk visible or declared hidden; package with model/seed/settings for every run.
```

## 7. Najsłabszy węzeł
**Węzeł b** (wśród ocen tego tematu). F1 trafił, ale pominął K-52 („paczka w porządku” bez parametrów) i zostawił „nie da się stwierdzić” bez WAIT. W całym łańcuchu najsłabsze ogniwa to wykonawca UJ8-11 v2 (metoda wbrew §3.3(c)) oraz EVAL P02-d/FC_P02, które przepuściły V-22.

**Pytanie techniczne do orkiestratora:** czy R5 (dobre drzwi i pozy) wolno dołączyć do (f) jako wzór kadru przy pełnej regeneracji? §0.4 dopuszcza stary PNG tylko w roli nazwanej w (f).

DEPLOY/PUSH: NIE WYKONANO. Commit: nie wykonano.
