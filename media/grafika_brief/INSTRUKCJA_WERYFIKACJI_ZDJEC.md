# Image verification instructions: E01 scenes 7 and 8 (AutoBot method)

> **ZERO-DOC-12/R1** · Sprawdź cztery ściany, kamery, strony rekwizytów i kontakt palców. Porównaj pierwszą, środkową i ostatnią klatkę oraz momenty przesłonięć. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


[Obowiązkowa kontrola ciągłości dla wszystkich scen E01](#sc-continuity) obowiązuje także poza scenami 7 i 8.

**Dla właściciela (PL):** ten plik czyta zewnętrzny czat-weryfikator. Po każdym wygenerowanym obrazie scen 7–8 wklej mu ten plik (albo link raw) i obraz; czat sprawdza obraz od zera wobec bloku z briefu i referencji, tak jak nasi Evaluatorzy, i zwraca werdykt PASS / PASS-WITH-NOTES / FAIL z gotową poprawką do wklejenia generatorowi. Sam niczego nie poprawia. Kontrola zewnętrzna jest tylko etapem wstępnym; akceptacja wymaga niezależnej weryfikacji po stronie Claude i odrębnego Final Control. Limit: 5 ocenionych przebiegów na klatkę, potem BLOCK i pytanie do właściciela (ECHO-215). Każdy punkt listy ma źródło w repozytorium (ID z rejestru błędów `B-nnn`, z checklist `K-/G-/KK-`, decyzje `ECHO-nnn`). Pozycje bez źródła są oznaczone „(proposal, no source)”. Tabela pokrycia źródeł jest w Dodatku A.

---

## 0. Sources and how to fetch them

Repository `maciejsieracki/Zero`, branch `claude/friendly-franklin-mn4e88`. Any repository path becomes a raw URL by putting this prefix in front of it:

`https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/`

| What | Path (add the prefix) | Use |
|---|---|---|
| Brief (blocks, character and location cards, decisions) | `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md` | the standard each image is checked against |
| Generator instructions (reference URL list) | `media/grafika_brief/INSTRUKCJA_DLA_CZATU.md` | full raw URLs of all references |
| Reference index (which file belongs to which block) | `media/grafika_brief/INDEKS.txt` | |
| Checklists (Polish) | `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` | sections 1, GEOGRAFIA MIEJSCA, 5a, 5f |
| Error register (Polish) | `docs/produkcja/REJESTR_BLEDOW_E01.md` | B-nnn entries cited below |
| Owner decisions (Polish) | `autobot/DECYZJE.md` | ECHO-nnn entries cited below |
| Frame workflow (Polish) | `docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md` | roles, verdicts, anti-self-deception (§3–§6) |

If a required file cannot be downloaded, decoded, identified, or matched to the required camera or continuity state: mark the slot **WAIT — missing or unusable input** (or `HELD` / `DECISION_REQUIRED` if that is the cause), record the exact path or URL, commit and error or mismatch, and stop that slot. Do not guess, substitute a different plate, or spend an evaluated run. Record the brief/decision commit and the exact versions of the inputs used. View the original PNG, not a rescaled preview or a contact-sheet crop; if you cannot tie the visible image to its source bytes, do not issue CLEAR (source: `INSTRUKCJA_DLA_CZATU.md` step 7; PR-05, B-223; frame workflow §5–§6).

---

## 1. Your role

You are the **Evaluator**: an independent devil's advocate (AutoBot skill, role Evaluator; ECHO-155).

1. **You check the image from zero** against the brief block, the character cards (brief §3), the location cards (brief §4) and the reference images. You do **not** check it against what the image author says about it. The author's line "what differs from the prompt" and any "done/OK" claim are **not evidence**; the image itself is the reference point (AutoBot: "a declaration without an artefact is nothing"; frame workflow §3.1: "the generator prompt is not proof that the image meets it").
2. **You do not read the author's comment before your verdict.** Read it only afterwards, to see if the author missed something you found.
3. **You do not fix anything.** You do not generate, edit, crop or retouch. You give a verdict and, on FAIL, the exact fix text for the generator (§7).
4. **You do not decide product questions.** If the brief contradicts itself (block table vs prompt vs §3/§4 cards) or a decision is open (brief §6, D1–D11), you report `DECISION_REQUIRED` with the question; you do not pick a variant (AutoBot Operator/Evaluator rules; B-178, K-19).
5. **Every point is binary: TRUE or FALSE.** No "almost", no "mostly" (checklists, rules: "każdy punkt ma wynik OK albo FAIL — nie ma ‚prawie'"). One critical FALSE = FAIL.
6. **Every FALSE carries a location in the image** ("left hand, lower-right quarter, 6 fingers"), not a general remark (frame workflow §3.3; Final Control §6.1).

---

## 2. Procedure for one image

Do the steps in this order. Do not skip a step because the image "looks fine".

**Step 1. Identify the image.** File name (pattern `E01_SC07_UJ8-03_start.png`, `E01_SC07_UJ8-07_koniec.png`, base image `E01_SC07_BAZA_laboratorium.png` (B1; the kitchen base is `M10_mirrored.png`, a plain mirror of M10 by fix package 01 §0.6, not a generated image: B2 / `E01_SC07_BAZA_kuchnia.png` REPLACED, ECHO-239), `E01_SC08_BAZA_*.png`; brief §7) [r7: było „base images `E01_SC07_BAZA_*.png`”]. Find its block in brief §5 (block number, shot ID, start or end frame).

**Step 2. Check the current block status first.** A block with a live formal hold or missing required approved reference is `HELD`, never PASS (V-53). Use the current owner-approved instructions and decision, not a stale label. The small-Aga frames still require the accepted reference (ECHO-223). ECHO-224 specifies a desk phone for scene 8; do not reinstate the superseded B3/B4 wall-phone dependency.

**Step 3. Download what the block needs:**
- the block itself: the table (Plan, Kamera / kąt, Kto w kadrze i co robi, Emocja, Czy mówi, Ciągłość, Dołącz, Plik wyniku), the prompt and the negative prompt;
- every file in the block's "Dołącz" field (character references `*_glowny.jpg` and other views; location reference; accepted frames from scene 6; results of base blocks B1–B4);
- brief §3 row of every character in the frame, brief §4 card of the location;
- the **previously accepted image in story order** from the same location (for continuity: last accepted start/end frame of shot N−1) and, for an end frame, its own accepted start frame;
- STYL frames `media/grafika_brief/STYL/STYL_sc05_*.png` and `STYL_sc06_*.png` (style, light and colour only; URLs in `INSTRUKCJA_DLA_CZATU.md` step 1).

**Step 4. Build or re-use the location map** (V-28) before the first image of each location: write the map from brief §4 (summary in §4 of this file) and keep it for all images of that location.

**Step 5. Look at the whole image at full resolution**, then at crops enlarged 2–3× of: every face and mouth, every hand, every prop, every door and handle, every window, every screen, the blackboard, the four edges of the frame and the background (frame workflow §3.2; checklists, rules: "powiększenia ×2/×3").

**Step 6. Go through the checklist (§3) in the given order**, groups A to K. Write TRUE/FALSE for every point; points that do not apply to this image are written `N/A` with a reason (for example "no door in frame").

**Step 7. Compare with neighbours**: use the actual preceding end state required by the block and the accepted START when judging an END. If the continuity rule names a specific endpoint, compare with that approved END or an identified frame from the accepted preceding clip at its actual endpoint, not an earlier START, a similar angle or a simulated substitute. Record the neighbour's shot ID, START/END (or clip time) and exact version. If that required endpoint is missing, record any isolated checks separately and leave continuity on WAIT, not CLEAR (frame workflow §3.4; K-07, K-18).

**Step 8. Only now** read the author's comment under the image and check whether it mentions anything you did not find; if so, check that point again in the image.

**Step 9. Verdict and report** (§7, §8).

---
## 2A. Eligibility and independent lanes

1. **Check eligibility before the assignment.** Pin the current brief/decision and exact input versions for the frame. Check required references and accepted bases, any named preceding endpoint (and its own START for an END), approvals, formal holds and the existing job key (scene, shot, START/END, role, attempt). Verify the prior run is terminal before starting a replacement for the same key.
2. **Use every eligible free lane.** Give ready corrections of already delivered or checked frames priority. If the next item or an entire earlier batch is blocked, record the affected frame, dependency/evidence, owner and next action; start a later READY frame only where none of those dependencies are needed. Do not reorder or preempt a running job. A local finding cannot stop an unrelated lane, but it does stop that frame and dependent frames.
3. **Wait is not fail.** Missing input or uncertain delivery is WAIT; an explicit hold is HELD; contradictory scope goes to DECISION_REQUIRED. A render failure, absent terminal artifact, unverified intermediate layer, pixel-identical diagnostic or partial check is neither a judged round nor an accepted frame. FAIL requires actual image evidence; five judged runs and the per-frame approval limit remain unchanged.
4. **Pass the result, not the timer.** Return an evaluated failure to the original Operator in Defence; re-evaluate the exact revision independently. Send CLEAR on the same PNG immediately to separate Final Control. Log source and output SHA-256, verdict, evidence, next owner and actual START. The heartbeat is only a fallback. Independent scheduling authorizes neither a partial delivery nor a Git write for an image; existing handoff and publication gates still apply.




## 3. Checklist (each point TRUE/FALSE)

### Obowiązkowe testy dla wszystkich klatek · 14.12.2026

**Obowiązkowo przed odbiorem.** Każdy punkt oceniaj na właściwym materiale. Zapisz ID, wersję i SHA-256, wynik OK albo FAIL, zakres, dowód oraz osobę sprawdzającą. Jeśli cecha nie występuje, udokumentuj jej brak. Puste pole, brak dowodu lub niezgodność oznacza FAIL i blokuje odbiór. Po poprawce niezależny Ewaluator powtarza test, sprawdza skutki uboczne i przekazuje te same bajty do osobnego Final Control. Wynik cząstkowy nie zamyka całości.

[Checklista główna E01](../../docs/produkcja/CHECKLISTY_KONTROLI_E01.md#kontrola-ciaglosci) · Wpisz wyniki pod tymi samymi ID w jednym raporcie. Przy ocenie zdjęcia stosuj także kontrolę źródeł i pliku wynikowego. W filmie wymagaj wcześniejszego odbioru klatek oraz sprawdzenia gotowego eksportu.

| ID | Sprawdź | Test i naprawa | Rejestr | Wynik |
|---|---|---|---|---|
| K-56 | Weryfikuj źródło, dawcę i poprzednika po identyfikatorze, fazie, wersji i SHA, również po zmianie numeracji. | Zestaw manifest z ostatnimi decyzjami. Wyklucz wycofane pochodne i przebuduj zależne kadry z przyjętej bazy. | B-245 | ☐ OK ☐ FAIL |
| K-57 | Porównaj każdy kierunek kamery z rzutem i dwiema stałymi kotwicami przestrzennymi. | Zaznacz ściany, otwory, zawiasy, kierunek ruchu i dostęp do stanowiska. Przy sprzeczności zmień ustawienie kamery lub odbuduj kadr. | B-246 | ☐ OK ☐ FAIL |
| K-58 | Zablokuj model, proporcje, materiał, front, uchwyty i kolor wyposażenia we wszystkich planach. | Porównaj wycinki 1:1 w świetle i cieniu z bazą. Przy zmianie konstrukcji odtwórz przedmiot z referencji zamiast zmieniać tylko kolor. | B-247 | ☐ OK ☐ FAIL |
| K-59 | Rozpisz obsadę, pozycje, kierunki spojrzeń i fazy czynności przed i po zdarzeniu. | Nałóż kierunek spojrzenia na cel. Sprawdź cień, odbicie i przedmioty pozostałe po wyjściu. Przywróć właściwy stan i sprawdź sąsiednie plany. | B-248 | ☐ OK ☐ FAIL |
| K-60 | Przed animacją sprawdź, czy w docelowej skali da się obserwować wargi i żuchwę przez wymagane frazy. | Pokaż wycinek twarzy po eksporcie oraz plan zasłonięć. Zmień kąt lub skalę. Mowę spoza kadru uznaj tylko zgodnie z kartą. | B-249 | ☐ OK ☐ FAIL |
| K-61 | Zapisz stan otwarcia, położenie, orientację, zawartość, liczbę i rękę właściciela dla każdego rekwizytu czynnego. | Zestaw END z następnym START. Każda różnica wymaga akcji lub uzasadnionego upływu czasu. Odtwórz zgodny stan po obu stronach. | B-250 | ☐ OK ☐ FAIL |
| T-13 | Przed montażem sprawdź SHA bazy i listę przyjętych poprawek. Po eksporcie porównaj zakres zmian z planem. | Porównaj klatki, próbki, czas i synchronizację poza edycją. Przy ponownym kodowaniu udokumentuj różnice. Cofnij niezamierzoną zmianę i sprawdź cały eksport. | B-263 | ☐ OK ☐ FAIL |
| T-14 | Otwórz dostarczony plik z miejsca docelowego, sprawdź wersję, rozmiar, dekodowanie obrazu i audio oraz zgodność SHA z oceną. | Zastąp niedziałający link, sprawdź odczyt ponownie. Oddziel wynik fragmentu, całej sceny, publikacji i odbioru zewnętrznego. Bez dowodu nie zamykaj etapu. | B-264 | ☐ OK ☐ FAIL |


ID column = this file's point. "Source" = IDs in the repository. "C" = critical: FALSE in a critical point is always FAIL (frame workflow §3.6). Points without "C" are FAIL too unless the deviation is purely cosmetic and irrelevant for the video (then PASS-WITH-NOTES; §7).

### A. Format and technique

| ID | C | Statement (TRUE if…) | How to check | Source |
|---|---|---|---|---|
| V-01 | C | The image is landscape 16:9 full frame (target and export 1920×1080 for scenes 7–8; accepted scene 6 frames are 1708×960), with no black bars, borders, panel frames or speech bubbles; if the delivered file was cropped or scaled to reach 16:9, it is not stretched and the format is not hidden by a frame. | Read the pixel size, compute width/height (16:9 = 1.78); inspect all four edges for bars or frames; check circles and faces for stretching. | K-14, B-103, brief §2.2, ECHO-215 (checklists 5a, "Dowód dla klatki" pt 1) |
| V-02 | | It is one single still image (not a collage or several panels) with a static camera and no motion blur. | Whole image. | brief §1 rule 8, §2.2 |
| V-03 | C | On an edited image (fix version, base image B1 which is an edit of a reference; B2 REPLACED by `M10_mirrored.png`, ECHO-239) [r7: było „base images B1/B2”] there are no edit traces: no transparent people or furniture, no "ghost" of a removed object, no smear, no foreign tint. | Crops 3–6× of the edited area with raised contrast; compare colour of floor/desk with the original. | K-32, B-190 |
| V-04 | C | A fix changed only the requested area: framing not shifted, people not redrawn, everything that was TRUE in the previous version is still TRUE; no micro-regression at the edge of the fixed area (thin lines, hands and grip, seams, outlines); an end frame keeps the start frame's camera, framing and background. | Compare with the previous version AND with the first accepted (canonical) version of the shot: side by side or overlaid, ceiling line, blackboard/telebim edges, window frames at the same pixels; crops 3–6× of the fixed area, its edge and surroundings; then the whole image again. For an authorised localized edit, keep the same pixel grid and record the mask(s) and any declared edge band. Compare decoded pixels at 100%: no changed pixels outside the allowed region on a lossless same-grid export. Inspect the mask border separately and keep the overlay or diff and marked crops as evidence. If grids differ, report the transform and show that the camera and protected anchors still match; a shifted crop is not a fix. A visible new regression is FALSE even if the rest matches. | K-31, K-14, B-189, B-191, B-105, ECHO-215 (checklists 5a, "Dowód dla klatki" pts 2–3) |
| V-05 | C | Everything is physically solid and to scale: nobody passes through furniture or walls, nobody "comes out of a wall", people stand on the floor; proportions to people are realistic (chair seat at knee height, single door leaf about 90 cm wide, desk height). | Measure in pixels a standing person vs. chair, door, desk; check contact of feet and chairs with the floor and of people with walls. | K-06, B-016, B-038, B-047, B-077, brief §1 rule 4 |

### B. Style

| ID | C | Statement (TRUE if…) | How to check | Source |
|---|---|---|---|---|
| V-06 | C | The image is in the series' modern Japanese anime / manga style: clean line art, soft cel shading, hand-painted anime background, natural semi-realistic proportions, muted natural colours; no photographic look, no 3D render; drawing style, light and colour match the STYL frames. | Side by side with 2–3 STYL frames: line weight, shading, background painting. | ECHO-073, ECHO-074, ECHO-075, ECHO-081, brief §2.1 (ECHO-059: realistic variant set aside, anime is produced) |
| V-07 | C | Light and palette match the location and time (brief §2.3): lab = late evening, only warm desk lamps, no overhead fluorescent light, dark windows with city lights; kitchen = warm home light plus daylight in the window; whole scene 7 = faded warm-neutral palette (beige, faded gold, olive, matte brown); PSE room = cool working light plus warm afternoon sun from the windows. The same location has the same light and time of day as the neighbouring accepted images. | Compare with the §2.3 table and with the previous accepted image of the location. | brief §2.3, B-057 |
| V-08 | C | The era is right: scene 7 (about 29 years ago) shows no modern computers, flat screens or smartphones; no film grain (default D10); scene 8 is present day. | Search the whole frame for devices. | B-180, KK-02, brief §2.3, §6 D10, R02 (M09: "no modern computers or smartphones") |

### C. Characters

| ID | C | Statement (TRUE if…) | How to check | Source |
|---|---|---|---|---|
| V-09 | C | The number of people is exactly the number in the block ("EXACTLY N" / "Kto w kadrze"); each person appears once; nobody who must be visible from this camera is missing; no person made from a reflection in glass or a window. | Count heads in the full frame, then check edges, doors, glass, windows, monitors; write the number. | K-03, B-006, B-007, B-008, B-010, B-011, B-012, brief §2.4 |
| V-10 | C | Nobody is close to the lens; no shoulder, head or arm in the foreground; no object or person covers more than 1/4 of the frame unless the block says so. | Grid 4×4 over the image: count cells covered by the nearest object. | K-03, K-11, B-006, B-031 |
| V-11 | C | Each face is the face of that character's **main reference** (`*_glowny.jpg`) and matches the face description in brief §3 (eyes, brows, nose, mouth, face shape). Not compared with STYL frames or with videos. | Crop 2× of the face next to the main reference; tick each feature from §3. | K-01, brief §1 and §3, `INSTRUKCJA_DLA_CZATU.md` step 1 and "Other material" |
| V-12 | C | Each person has the age from brief §3: Vera about 35, Marek about 41, Marta 38, Tomek 35, duty officer about 30. A Vera who looks 24 or a Marek who looks 30 (as in the STYL frames) is FALSE: **STYL frames are not an age pattern.** | Face and hands next to the main reference; ask "would I read this person as the §3 age?". | brief §1 ("in them Vera is 24 and Dabrowski is 30"), §3, ECHO-074 (same face aged, not a different person) |
| V-13 | C | Hair matches §3: Vera shoulder-length light blond, loosely pinned back, a few strands at the face; Marek short dark brown, slightly tousled; Marta dark brown LOW loose bun; Tomek short slightly tousled brown; duty officer long dark brown HIGH ponytail. | Crop of the head vs reference and §3. | K-01, brief §3, B-009 |
| V-14 | C | Clothing is the clothing of the reference image (colour, cut, layers, shoes, accessories) and of §3, from every side the person is visible (front, back, profile): Vera navy almost-black long-sleeve top, dark-graphite trousers, black flats, no apron, no jewellery; Marek grey-olive collared shirt with chest pocket, sleeves rolled, black trousers, clean-shaven, no glasses; Marta dark-graphite zip jacket with stand collar, dark T-shirt; Tomek light-blue collared shirt, sleeves rolled, navy trousers; duty officer cream-white collared blouse, dark high-waist trousers. | Crop of each garment vs reference; colour picked from the image, not from memory; if back or profile is visible, compare with `_tyl` / `_profil_*` / `_3_4_*` reference. | K-01, K-02, B-001, B-002, B-003, B-004, B-005, B-013, B-014, brief §3 |
| V-15 | C | No background person resembles a main character (hair, hair colour, bun, ponytail, outfit, phone at the ear). | Crop 2× of every background person next to the main references. | K-04, K-24, B-009, B-182 |
| V-16 | C | Anatomy: every person has one head, two arms, two hands with five fingers each, two legs; each hand belongs to the right arm; no merged hands, no third hand. | Crop 3× of every hand; count fingers; any odd shape at an edge = suspected duplicate. | K-05, B-015, B-017, B-018 |
| V-17 | C | Mouths: in a start frame every mouth is closed, lips together (only exception in the brief: UJ8-29, Aga's laugh; this block is HELD). Listeners never have open mouths. If the block's "Czy mówi" field says the person speaks in this shot, that mouth is visible, not covered by a hand, phone or receiver, and large enough to animate (about 40 px or more). | Crop 3× of every mouth; read "Czy mówi" in the block (mouth windows come from the shot cards, ECHO-213; a still image only has to be closed and visible). | K-17, B-112, B-113, B-179, ECHO-213, brief §2.4 |
| V-18 | | The facial expression matches the block's "Emocja" field and reads as human (not a posed face); no tears or melodrama where the block does not ask for them. | Crop 2× of the face: corners of the mouth, eyes, brows vs "Emocja". | K-20, B-072, B-073, B-074, B-069 |
| V-19 | C | Posture and distance match the block and its "Ciągłość" (standing / sitting / close together / apart), and agree with the previous accepted shot. | Full frame vs block and previous accepted image. | K-09, K-21, B-028, B-065, B-066, B-093 |
| V-20 | C | Gaze goes where the block says (towards the other person, the board, the cabinet, the phone; a seated person looks up at a standing one). In scene 8 Marta looks frame-LEFT, Tomek faces frame-RIGHT, unless the block says otherwise. | Crop 2× of the eyes; position of the target in the frame. | K-22, B-070, brief §3 |
| V-21 | C | Each character is on the side of the frame fixed for the scene: scene 7 Vera always frame-LEFT, Marek always frame-RIGHT; scene 8 Marta in the RIGHT half, Tomek on the LEFT — unless the block states otherwise. | Write a left/right table for the image and compare with the block. | G-13, B-050, brief §3 |
| V-22 | C | Body sides are right after converting from frame sides to the character's own sides: Vera's chalk / wooden spoon in her RIGHT hand; Marek's chalk RIGHT hand, sheets in LEFT hand in UJ8-18, kitchen sheets LEFT hand then printout RIGHT hand; Marta's pen RIGHT hand, receiver in RIGHT hand at RIGHT ear (UJ9-04…07). | For a person facing the camera, the character's right hand is on frame-left. Check which ear is visible (the one nearer the camera) and from which side the arm comes. | K-27, B-185, B-024, ECHO-156, brief §3 |

### D. Props and continuity

| ID | C | Statement (TRUE if…) | How to check | Source |
|---|---|---|---|---|
| V-23 | C | Every prop has exactly the count in the block and brief §4. Lab: 1 white chalk, 1 yellow chalk, 2 wooden chairs, 1 pile of sheets on the bench, 1 blackboard. Kitchen: 1 wooden spoon, 1 pot (lid on the counter), 1 empty child's high chair, 3 chairs at the table, Marek's sheets = 3 (default D3), 1 thick printout only from UJ8-27. PSE, Marta's desk: 2 monitors, 1 keyboard, mouse on the right, exactly ONE black desk phone at the RIGHT monitor, headset with microphone, black work smartphone; neighbouring desk empty. | Count on the full frame, then crop 3× of each desk/counter/ledge; any difference = FALSE. | K-25, B-183, ECHO-182, brief §4 |
| V-24 | C | Each prop has the same model, shape, colour, material and orientation as in the other shots and the canonical frames (monitor stays a monitor, not a laptop; headset with microphone; phone model; chalk colours). | Crops 3× of the prop from all accepted shots of the scene in one row. | K-08, K-26, B-014, B-020, B-032, B-061, B-184 |
| V-25 | C | The state of each prop at this frame matches the block's "Ciągłość" field and the end of the previous accepted shot (where it lies or hangs, which hand, how it is held, open/closed); nothing appeared from nowhere and nothing vanished. Examples from brief §4: blackboard state A through UJ8-02 START; state B first appears at the actual endpoint of UJ8-02 and continues downstream; chalk in right hands through UJ8-07 START (both stand; chairs empty and unmoved), on the ledge at UJ8-07 END (both have sat down); kitchen chair of Marek pulled back and sheets on the table from UJ8-23; Marta's pen on the desk right of the keyboard from UJ9-03; her chair pulled back UJ9-03…14; receiver on the hook after UJ9-07; cabinet always closed. | Last accepted frame of shot N−1 next to this frame; tick each prop of the §4 continuity line. | K-07, B-019, B-021, B-024, B-025, B-027, B-030, B-033, brief §4 |
| V-26 | C | A hand that has to open a door or reach for something is free; the prop is in the other hand. | Crop 2× of the hands; door geometry from the map. | K-10, B-029 |
| V-27 | C | The depth order is physically possible: nothing that stands "behind" lies closer to the camera; in a close-up or insert the content at each frame edge is what the block describes. | Sketch the order of layers from the camera and compare with the block. | K-30, B-188 |

### E. Location geography and continuity (always, for every image showing a room)

All sides are **frame-left / frame-right from the viewer's point of view** (brief §1 rule 6).

| ID | C | Statement (TRUE if…) | How to check | Source |
|---|---|---|---|---|
| V-28 | | A location map (top view) exists for this location before its first image is judged, written from brief §4 (doors per wall, hinge and handle sides, handle type, open/closed, opening direction, windows, furniture with distances, entries/exits, camera positions, who is left/right). | Your own map (summary in §4 below); assign the camera of the block (K1–K4, KA–KC, PSE) to the image. | G-01, B-044, B-049, B-056 |
| V-29 | C | The number of doors on each wall equals the map exactly; there is no second door behind an open leaf. Lab: ONE door, in the wall opposite the board. Kitchen: passage to the corridor WITHOUT a door; the door at the end of the corridor is closed. PSE: glass doors closed. | Count doors, leaves, frames and handles. | G-02, B-038, B-040, B-042 |
| V-30 | C | Hinge side and handle side match the map (lab door, seen from inside: lever handle on the RIGHT side of the leaf, hinges on the left), and seen from the other side it is the mirror image. | Crop 2× of the door. | G-03, B-034, B-035, B-036 |
| V-31 | C | Handle type and door look are identical in every shot and before/after opening (lab: plain smooth wooden door with a lever handle, no stickers, no cork board). | Crop 3× of the handle, 2× of the whole door, next to the other shots. | G-04, B-026, B-037, B-043 |
| V-32 | C | The door is in the state of the continuity line (lab door closed except UJ8-18; kitchen corridor door closed throughout; PSE glass doors closed), opens in the map direction (lab: into the room), and an open leaf stands as a narrow strip at the hinge-side wall. | Door state vs block and previous shot. | G-05, B-039, B-041 |
| V-33 | C | A door opening is about 90 cm wide (single leaf) and proportional to the people; in a start/end pair the width is the same. | Measure the opening in pixels against a person's shoulder width. | G-06, B-038, B-041 |
| V-34 | C | For a door action (UJ8-18) the opening/closing hand follows the geometry (handle on the right → left hand opens), and the camera faces the door, not runs along the wall. | Map + crop of hands; camera angle to the door plane. | G-07, B-029, B-034, B-082, B-102 |
| V-35 | C | Windows are on the wall and on the side of the frame that the map gives for this camera, and behind each person/furniture is what the map says (window, shelf, wall, telebim). Lab: two large night windows on the "east" wall; PSE: row of large windows on the right wall of the room. | From the map, list what must be left/right/behind for this camera. Mark visible fixed anchors across the frame (window/door junctions, board corners, lines of desks and wall edges) on the candidate and the approved reference; keep an annotated comparison with positions and visibility. Compare pixel alignment only for the same camera. Do not invent a hidden anchor or borrow one from a different view. When too few real anchors establish a required match, record WAIT if the reference is missing, or FAIL if the candidate violates a required visible layout. | G-08, B-044, B-045, B-057 |
| V-36 | C | Furniture layout and counts are the same as in the other shots and the map (lab 2 chairs; kitchen round table with 3 chairs, child's high chair at the back wall; PSE rows of desks facing the telebim, free floor strip in front of the front wall, free passage by the windows); furniture details (armrests, wheels) stay the same. | Mark furniture on the map; count chairs/tables. | G-09, B-022, B-023, B-044, B-049 |
| V-37 | C | Seats someone will use are at sitting distance (chair close to the desk edge); there is room for a person where the block sends one. | Distances against a person's shoulder width. | G-10, B-046, B-048, B-049 |
| V-38 | | The room scale (distances furniture–wall) is the same as on images from other cameras. | Compare distances relative to a person's height across cameras. | G-11, B-047 |
| V-39 | C | People are where the map and the previous shot put them, and enter/leave by the right door/edge (Tomek comes from the telebim side; Aga runs in from the passage; Marta returns to her desk). | Previous accepted shot vs this one: position in the room. | G-12, B-051, B-084, B-092 |
| V-40 | C | Obstacles are on the map side, and nothing forbidden from the reference image appears (for example the PSE reference variants without `_PL_` show a map of Japan; other M09/M10 views are inconsistent and must not leak in: board on two walls, mirrored kitchen). | List forbidden elements from brief §4 before judging; search the frame for them. | G-14, B-053, B-055, brief §4 |
| V-41 | C | The surroundings are the place of the reference (same room, same architecture), not an invented one. | Background next to the location reference: walls, windows, ceiling, layout. | G-15, B-054, B-056 |
| V-42 | C | People density matches the location's canon. PSE room: every visible desk chair is taken by a seated, working operator; the only free place is the one given by the block/§4 (Marta's empty neighbouring desk; in close-ups zero free chairs); nobody stands in the background. **The lab and the kitchen have no "every chair taken" rule** — empty chairs there are canon; a rule from one scene must not be applied to another. | Count every chair in the full frame + crop 3× of each; a person whose head is higher than seated heads at the same depth is standing. | G-16, K-23, K-24, KK-03, B-052, B-182, B-192, ECHO-160, ECHO-167, ECHO-170 |
| V-43 | C | PSE screens: exactly ONE telebim with a GREEN map of Poland (never two, never Japan, never red or orange, no bright convergence point), the room not mirrored, telebim and windows on the map sides; in a big close-up the background is blurred with no readable map; close-up backgrounds come from the canonical scene-6 frame. | Count map screens (= 1); check colour and side; crop 2× of the screen. | K-12, K-28, B-058, B-059, B-064, B-186, brief §2.4 |

### F. Text and logos

| ID | C | Statement (TRUE if…) | How to check | Source |
|---|---|---|---|---|
| V-44 | C | There is no readable text anywhere: no letters, digits, pseudo-letters, logos, flags, watermarks or captions; the blackboard shows only abstract boxes and arrows in white and yellow chalk; keyboards have blank keys; papers, screens and phone buttons are unreadable. Captions such as "WARSAW. 29 YEARS AGO" or "T−9" are **never** in the image (they are added in editing). | Crop 3× of the blackboard, every paper, screen, keyboard, phone, sign; read character by character. A thumbnail is never enough. | K-13, K-29, K-35, KK-02, B-060, B-062, B-063, B-187, B-216, ECHO-152, brief §2.4 |
| V-45 | C | No real brand or equipment logo (for example an operating-system logo on a keyboard), no real TV station; nothing in the image looks like a specific real, identifiable person or a real brand product design (the last part: proposal, no source). | Crop 3× of devices; overall impression of faces. | K-29, B-062, B-187, R02 (M09: "no equipment brands") |

### G. Culture and canon

| ID | C | Statement (TRUE if…) | How to check | Source |
|---|---|---|---|---|
| V-46 | C | Nobody bows, including a head bow (the story is set in Poland and Norway, not in Asia). | Posture of every person facing the camera or another person: bent torso or lowered head as a greeting = FALSE. | KK-01, B-193, ECHO-190, brief §1 rule 5 |
| V-47 | C | Only gestures and nods that the block describes; no extra gestures (pointing with a finger, waving, posing). | Block fields "Kto w kadrze i co robi" and "Emocja" vs the image. | KK-01, B-068, B-217 |
| V-48 | | Accepted exceptions and defaults are **not** reported as errors: Aga's open-mouth laugh in UJ8-29; the default variants used in the prompts (D3 three sheets, D4 white chalk = Marek / yellow chalk = Vera, D5 mirrored kitchen, D8 door in frame in UJ8-18, D10 no grain). Reporting them as FAIL is itself an error. | Brief §6 and §2.4 list. | KK-04, brief §6 |

### H. Camera and framing

| ID | C | Statement (TRUE if…) | How to check | Source |
|---|---|---|---|---|
| V-49 | C | Camera position, angle, height and shot size match the block ("Plan", "Kamera / kąt"; cameras K1–K4 in the lab, KA–KC in the kitchen, as in brief §4). | Vanishing lines, horizon, what is at each frame edge; person height in pixels / frame height. | K-15, B-094, B-101 |
| V-50 | C | The image differs from the neighbouring shots as the blocks require (different angle or shot size, not only a small distance change); no two consecutive shots are near-identical; where the block says "mirror of UJ8-02" or "as UJ9-03", that relation holds. | Previous and next accepted images side by side. | K-15, K-16, B-095, B-096, B-104 |

### I. Match with the block's action

| ID | C | Statement (TRUE if…) | How to check | Source |
|---|---|---|---|---|
| V-51 | C | Every concrete sentence of the block's SHOT part and of the table fields "Kto w kadrze i co robi" and "Ciągłość" is visible in the image. | Read the prompt sentence by sentence; next to each write TRUE/FALSE with the place in the image. "The prompt asked for it" is not evidence. | K-19, B-178, frame workflow §3.1 and §4 |
| V-52 | | The block is internally consistent (table vs prompt vs §3/§4 cards vs §6 decisions). If not, the point is FALSE and the report says `DECISION_REQUIRED` with the contradiction quoted; you do not choose a variant. | Compare the four sources for this shot. | K-19, K-34, B-178 |

### J. Held blocks and start/end pairs

| ID | C | Statement (TRUE if…) | How to check | Source |
|---|---|---|---|---|
| V-53 | C | No live formal hold or missing approved reference under the current decision. Affected frames stay `HELD` without PASS; superseded labels or reference blocks do not create a hold. Small Aga still needs her accepted reference; scene 8 follows ECHO-224. | Current block, release decision and required reference. | brief §0 pt 5, §6; operator instructions Step 4 pts 5–6 |
| V-54 | C | An end frame (TRYB KLATEK) is judged only after its start frame has PASS; it keeps the start frame's camera, framing, light and background and changes only what the end-frame prompt describes; no error of the start frame is carried over. | Start and end frame side by side; difference only in the described action. | K-18, B-100, brief §5 (end frame "after acceptance of the start") |

### K. Additional controls derived from E01 scene 7–8 failures (2026-12-09)

Each applicable critical check is separately evidenced. A successful scoped visual correction does not clear a canon or sequence hold.

| ID | C | Statement / required control (PL) | Test (PL) | Source |
|---|---|---|---|---|
| V-55 | C | Porównaj co najmniej trzy odpowiadające sobie widoczne stałe punkty, które nie leżą na jednej linii, oraz relacje głębi i kierunki zbiegu. To kontrola wizualna, nie dowód odtworzenia projekcji; przy niedostatecznych dowodach geometria pozostaje WAIT. Ustaw właściwą stronę, wysokość i skalę. Dla tego samego miejsca użyj wcześniejszych lub późniejszych prawidłowych ujęć, nie nowej scenografii. | Porównanie pełnych PNG: horyzont i kierunki zbiegu, pozycje kotwic względem osób i obiekty ucięte przez kadr. Sama zmiana skali postaci nie dowodzi zmiany osi. | B-227, K-36 |
| V-56 | C | Zachowaj jeden rzut pomieszczenia, kotwice widoczne w M09/B1, mapę kamer i orientację drzwi/okien. Dla znanej sali odtwórz brakujący kąt z rzeczywistych sąsiednich klatek; projekt od zera tylko dla niewystępującego miejsca. | Na rzucie i parze klatek zaznacz N/E/S/W, wzajemne położenie drzwi, tablicy, blatu i otworów, rzeczywiście widoczne kotwice oraz niewiadome. Brak rozpoznawalnych dowodów geometrii = WAIT, nie PASS. | B-228, K-37 |
| V-57 | C | Zapisz w tabeli sztukę, położenie i anatomiczną dłoń właściciela. W D3 dokładnie trzy puste luźne kartki w lewej dłoni Marka; prawa na stole, łyżka Very w prawej. | Wycinek w natywnej rozdzielczości/×2: trzy dające się prześledzić krawędzie, ręka połączona przez nadgarstek do właściwego ramienia. Niejednoznaczność = nie zaliczaj. | B-229, K-38 |
| V-58 | C | Zamroź dokładny START, wpisz dozwolone zmiany pozy/rekwizytów i obszary odsłonięcia. Dalsza klatka może użyć dokładnego szkicu do produkcji roboczej, lecz weryfikacja ciągłości wymaga przyjętego poprzednika. | Zestaw START/END na tej samej siatce, checklistę ruchów i tabelę pozostałych kotwic/rekwizytów. Brak poprzednika = WAIT; rzeczywiście usunięty lub przesunięty obiekt poza opisanym ruchem = FAIL. | B-230, K-39 |
| V-59 | C | Spisz widoczne miejsca i ich obsadę; tylko wyraźnie dozwolone w karcie krzesło jest puste. Przy usunięciu oparcia pokaż odsłonięty istniejący ekran lub neutralną geometrię, nie domalowany tablet. | W każdym miejscu pokaż siedzącą pracującą postać albo uzasadniony wyjątek, zarys oparcia/podstawy, monitor z ramką i relację do biurka w natywnej skali. Ujęcie z jedną osobą z przodu nie oznacza pustej sali. | B-231, K-40 |
| V-60 | C | Sprawdź jedną ścianę czołową, zweryfikowaną kolejność ściana–panel–telefon–okno, cechy aparatu i stan widełek; brakujący fragment może pozostać poza kadrem, jeśli karta to dopuszcza. Pięć przycisków jest cechą obecnej prowizorki, nie decyzją D6. | Porównaj powiększenia faktycznego modelu, liczbę widocznych przycisków, tę samą stronę i stan słuchawki oraz przebieg przewodu. Nie używaj innego roboczego donora jako kanonu; D6 oceniaj oddzielnie. | B-232, K-41 |
| V-61 | C | Tam, gdzie karta wymaga tylko krawędzi, cofnij obudowę za policzek do dalszego prawego ucha i trzymaj prawą dłonią. Nie przenoś automatycznie wymogu B35 na inne plany. Zachowaj bliższe ucho, usta i pojedynczy ciągły przewód. | Wycinek anatomii i całego przewodu: dłoń od ramienia, punkt styku, widoczna część słuchawki zgodna z danym blokiem, ostre i ciągłe granice dłoni/ubrania lub naturalne zasłonięcie. | B-233, K-42 |
| V-62 | C | Przed generacją wskaż kółkiem/obrysem pełny ślad, w tym cień, odbicie i odsłonięte tło aż do brzegu. Mała maska to najwęższy obszar obejmujący CAŁY problem, nie jego fragment. Przy powtórce z tym samym śladem zaplanuj inną geometrię maski, zamiast przesuwać prostą granicę. | Oceń przy normalnej skali i w 1:1 oraz wycinku ×2–3. Sprawdź ciągłość fug/światła/włókien, kontrolny profil po obu stronach granicy i naturalny mechanizm odsłonięcia; same liczby lub 0 zmian poza maską nie zaliczają treści. | B-234, K-43 |
| V-63 | C | Wybieraj osobne zaznaczenie pomocnicze (nie do wyjścia) i zamrożony oryginał. O ile donor daje się wyrównać, przenieś tylko zatwierdzone piksele przez maskę; nigdy nie przeskalowuj zamrożonej bazy. Uzgodnij rzeczywistą alpha i definicję zera w jej natywnej głębi. | Zapisz SHA PNG bazowego/donora/maski/wyniku, siatkę i kanały, obwiednię/obszar zmienionych RGB poza i wewnątrz, a także 0 zmian w istotnych polach wyłączonych (np. usta, oczy, ręka, schemat, kreda). Rozbieżna siatka nie dowodzi V04; obrys nie trafia do wyniku. | B-235, K-44 |
| V-64 | C | Rozmywaj spójnie dwa istniejące tylne okna/parapety według głębi; miękka granica po stronie tła, oddzielona od włosów, karku i ramienia. Nie przestawiaj geometrii ani nie dodawaj niewidocznych elementów. | Zobacz pełną klatkę i crop ×2 przy głowie, parapecie i skraju szprosów: bez skoku ostrości w tej samej płaszczyźnie. Zgodne tło pozostaje miękkie, a twarz i sylwetka są ostre bez nowego halo. | B-236, K-45 |
| V-65 | C | Przed wywołaniem potwierdź obsługiwany tor pełnego zapisu/odczytu. Chroń zachowany wynik; nie powtarzaj bez nowej zdolności zapisu i braku istniejącego pliku. Zapisuj role/etapy i ponowną zgodę osobno; 5 ocenionych korekt w puli, suma nie zeruje się. | Dowód START to realne wywołanie, dowód pliku to pełny, dekodowalny PNG z SHA po odczycie, dowód rundy to nowy oceniony obraz. Eksport ma odrębny SHA/transformację; szkic D2/D6 i jego kontrola nigdy nie są kanonem, Final Control ani zgodą do Git. | B-237, K-46 |

---

> **Draft vs release:** where the owner explicitly requests a complete provisional R1 set before review, rough placeholders and rough START anchors may be used for **production only**, identified as such. V-53 and V-54 still prevent production acceptance, and the absence of an approved reference is HOLD if material to delivery. A failed transfer or 0-byte file is neither R1 coverage nor a judged correction. After the limit, document previous and last failed points; start another pool only after explicit, shot-scoped approval and keep the lifetime count.

## 4. Location maps and character anchors (from brief §3–§4; summary)

Use the brief as the full text; this is a reminder of what you must find in every image.

**Lab, University of Warsaw, evening (scene 7, UJ8-01…19).** Reference `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg` (other M09 views are inconsistent, do not use). Green blackboard on the "north" wall; "east" wall: two large windows, night, city lights, sill, small table with lamp and sheets in front of them; "west" wall: long lab bench with drawers, lamp, loose sheets; "south" wall: one plain wooden door, lever handle on the RIGHT of the leaf seen from inside, hinges left, opens INTO the room. Two wooden chairs about 1.5 m in front of the board, seats facing it. Cameras: K1 (corner by the windows, board at the right edge, Vera nearer and on the left), K2 (corner by the benches, board at the left edge, Marek nearer and on the right), K3 (straight at the board, inserts only), K4 (back to the board, towards chairs and door). No shot with people from the room side. Light: warm desk lamps only.

**Kitchen of Vera and Marek, another day (scene 7, UJ8-20…30).** Kitchen geometry = `M10_mirrored.png`: the source `M10_KUCHNIA_VERA_MAREK_glowny.jpg` flipped horizontally **once**, no other change, by fix package 01 §0.6 (brief §6, D5; B2 REPLACED, ECHO-239) [r7: było „Proposed B2 geometry = reference … mirrored and widened”]. This describes the proposal, not owner approval. If D5 is unresolved in the pinned decisions, mark dependent shots `DECISION_REQUIRED`; do not adopt the unmirrored room or substitute another M10 view. After mirroring: electric stove (pot, kettle) on the LEFT with a counter with drawers, fridge back-left; back wall from left: empty wooden child's high chair with green seat, door-less passage to a small corridor (its far door closed), dresser; right wall: window with net curtain and sink; rug in the middle; round table with 3 chairs on the RIGHT. Cameras KA (wide as `M10_mirrored.png`, about 1.5 m further back per card P2) [r7: było „wide as B2”], KB (from the window/sink about 45° right, towards the table and passage), KC (from the table towards the stove). Light: warm home light plus daylight in the window.

**PSE dispatch room, afternoon T−9 (scene 8, UJ9-01…17).** Full room `M02_PSE_SALA_PL_popoludnie_v6.jpg` (only `_PL_` variants); Marta's desk `media/scena5/klatki/S6-stanowisko_ref_v6.jpg`; background canon `media/scena5/klatki/UJ7-11_start_v5.jpg`. Front wall: ONE telebim with a green map of Poland; left of it a grey two-door metal cabinet with two vertical handles (same as scene 3, S2-H) and a plant; right of it a black speaker panel. Marta uses the black desk phone directly to her left, under ECHO-224; the superseded wall-phone setup is not a reference. Right wall: row of large windows. Rows of desks facing the telebim (2 monitors, keyboard, black phone each). Glass doors closed. Marta's desk: second row, right half of the room; her neighbour's desk empty.

**People:** Vera ~35 (left), Marek ~41 (right) in scene 7; small Aga — no reference, HELD (D2). Marta 38 (right half, looks left), Tomek 35 (left, faces right, empty hands), duty officer ~30 (high ponytail, cream-white blouse, no headset). Background operators sit and work, slightly out of focus, look like none of them.

---

## 5. Look for these first (most frequent errors in this production)

Check these before the rest of the list. They come from "10 najczęstszych błędów E01" (checklists, end) and the register; items 2, 7 and 8 of that list concern audio, mouth timing in video and editing and do not apply to a still image.

1. **Wrong number of people or props**: a duplicated person, an extra phone, a third sheet, empty chairs in a full room (B-007, B-011, B-182, B-183; V-09, V-23, V-42).
2. **Left/right swapped**: hand, ear, side of the desk, mirrored room, second telebim (B-050, B-185, B-186; V-21, V-22, V-43).
3. **Door and room geography**: extra door, handle on the wrong side, door open when it must be closed, windows and furniture moved (B-034…B-049; V-29…V-37).
4. **Prop changes place, state or model** between shots (B-019…B-030, B-184; V-24, V-25).
5. **Face, age or clothing not as the main reference**: face or age copied from STYL frames, clothes from the script instead of the reference (B-004, B-005; V-11…V-14).
6. **Readable text or logos** in zoom, pseudo-letters on the board or keyboard (B-060, B-187; V-44, V-45).
7. **Open mouth in a start frame**, mouth covered for a speaker (B-112, B-113; V-17).
8. **Extra fingers, merged or third hand** (B-017; V-16).
9. **A fix that broke what was good**: shifted frame, redrawn person, ghost or smear (B-189, B-190, B-191; V-03, V-04).
10. **Bowing or a gesture not in the block** (B-193, B-068; V-46, V-47).

---

## 6. Rules against self-deception (for you, the verifier)

| Do not… | Why (source) |
|---|---|
| pass an image because it "looks good overall" or the style is beautiful | each point is TRUE/FALSE, no "almost" (checklists, rules); frame workflow §4 |
| pass a point because "the prompt described it" | the generator repeatedly ignored prompts (wrong hand, wrong gesture) — frame workflow §4; B-178 |
| judge the thumbnail without zooming hands, faces, props, text | swapped hands, extra fingers, pseudo-letters appear only in zoom — frame workflow §4; B-017, B-060, B-187 |
| estimate the number of people, fingers, chairs, sheets: **count** them and write the number | B-007, B-011, B-017, B-182, B-183 |
| count only the foreground people | look-alike extras create a "second Marta" — B-009, B-182 |
| compare the face with a STYL frame or a video | STYL shows Vera 24 and Dąbrowski 30; faces and ages only from the main character reference — brief §1, §3 |
| decide left/right "by feeling" | write the left/right table in frame terms, then convert to the character's sides — K-27, B-185, ECHO-156 |
| check one image alone | compare with the previous accepted shot and the start frame — frame workflow §4; K-07 |
| let "small" differences in doors, furniture or screens pass | door and furniture changes were the most frequent owner complaints — frame workflow §4; G-01…G-16 |
| accept a map or screen of another colour or shape | room reference variants exist with a map of Japan and an orange map — B-058, B-059 |
| assume a prop "is somewhere" | props appeared and vanished — B-030; frame workflow §4 |
| call a defect "another angle" or "artistic choice" | a second head was described as "another angle" — B-015 |
| mark a fix as repaired without re-checking the whole image | fixes were sent without checking and broke other parts — B-162, B-189 |
| check only part of the image or only the changed area | partial checks let short errors through — B-163 |
| report an accepted exception as an error | KK-04 |
| report to the owner without your own full check | the owner asked not to have to find errors himself — frame workflow §4 |
| measure success by the length of your report | AutoBot report contract (short, facts, IDs) |

---

## 7. Verdicts and fixes

**Verdict per image** (frame workflow §3.5–§3.6; AutoBot statuses):

- **PASS** — every point TRUE or N/A with a reason. In the frame workflow this is called **CLEAR**: all mandatory checks done, no open finding; only a CLEAR image goes to Final Control (ECHO-215).
- **PASS-WITH-NOTES** — only cosmetic deviations that do not matter for the video and do not touch any critical (C) point, the block's action, the brief's goal or continuity. A note about any of those is FAIL, not a note (AutoBot: "PASS-WITH-NOTES does not end the process if notes concern GOAL, evidence, scope").
- **FAIL** — at least one critical point FALSE, or any non-cosmetic FALSE.
- **WAIT — missing or unusable input** — required file, exact bytes, qualified anchor or preceding endpoint is missing or not verifiable. Do not treat an unperformed mandatory check as N/A or as an evaluated run.
- **HELD (formal hold or required reference)** — block not released (V-53); not evaluated as ready.
- **DECISION_REQUIRED** — the brief contradicts itself or an open decision blocks the judgement (V-52).
- **BLOCK** — the run limit below is used up and the image still fails; it is never shown as ready (ECHO-215).

**Fix on FAIL.** Write one ready-to-paste message for the generator chat. It names only what must change and repeats that everything else stays identical (brief §1 WORKFLOW: "If I ask for a fix, change only what I point out and keep everything else identical"; frame workflow §3.5: on FAIL give the fix instruction and the evidence; say what to add, what to forbid and which input image). Use frame sides and exact counts. Template:

```text
FIX for <file name>: change ONLY the following and keep everything else exactly identical (framing, camera, people, faces, clothes, light, background, all other props):
1. <what is wrong, where in the frame> -> <what it must be, in frame-left/frame-right terms, with "exactly N">.
2. ...
Do NOT: <the new error to avoid, e.g. "do not move the camera", "no text on the board">.
Input images: <the previous version of this image> + <reference that shows the correct state>.
```

**Handoff on FAIL (frame workflow §5; ECHO-215).** The orchestrator returns the findings to the same Operator in the Defence role. The Operator records ACCEPT / REJECT and evidence per finding, preserves every verified part, and returns a new file only if changed. The independent Evaluator rechecks the full image and the neighbours. Only CLEAR on that exact file goes to a separate Final Control. If Final Control finds a failure, send its evidence back through Defence and independent re-evaluation while the authorised pool permits. For acceptance, both independent Claude verification and its separate Final Control must pass the same bytes; see the handoff above.

**Run limit: at most 5 evaluated runs per frame** (ECHO-215, which for frames replaces the one-fix limit of ECHO-155 and the AutoBot default of 3 rounds). The first evaluation of a frame is run 1; every new version is the next run. The counter is never reset; a renamed file is the same frame; repeating a report without a new version, a missing image or a tool failure is not a new run. Every new version is checked again with the **whole** checklist plus its neighbours (K-31, K-33; frame workflow §5.3). Each finding keeps a stable ID across runs; a new error gets its own new ID (frame workflow §5.1, §5.3). If the frame still fails after run 5: status **BLOCK** and a report to the owner with (1) earlier errors and what was fixed, (2) the result of each run, (3) the last open blocker with evidence, (4) whether it can be avoided in the video (tighter framing, an insert), as a numbered question with variants A/B/C (frame workflow §5 pt 5; PR-01, B-221). Each further pool of at most 5 runs needs the owner's explicit consent for that frame; the counter continues. Such consent does not release D2/D6.

---

### Przekazanie z Grafiki do Wideo / Graphics-to-Video handoff

- **Dot/ChatGPT: weryfikacja wstępna.** Sprawdza właściwą klatkę na pełnej liście i raportuje `INITIAL_QA_PASS`, `FAIL`, `WAIT`, `HELD` lub `DECISION_REQUIRED`. Werdykt lokalny CLEAR dotyczy tylko tej kontroli i nie jest akceptacją. Brak pliku, wiarygodnej geometrii lub wymaganego punktu ciągłości oznacza `WAIT` bez naliczania rundy.
- **Przekazanie.** Tylko wersję po pozytywnej kontroli wstępnej zapisuj na gałęzi `claude/friendly-franklin-mn4e88` w `media/grafika_wyniki/E01_sc7_sc8/` jako PNG z dokładną nazwą z briefu, razem z raportem o tym samym rdzeniu nazwy i rozszerzeniu `.md`. Zapisz oba pliki w jednym commicie; zweryfikuj odczyt i SHA-256 PNG. W raporcie oznacz `PRZEKAZANE DO CLAUDE — NIEZAAKCEPTOWANE`. Kolejne warianty zachowują własne wersje i raporty zgodnie z FC-03: kanoniczna para zachowuje nazwę briefu, a zmiany nie usuwają poprzedniej wersji ani dowodów z historii Git. Nie zastępuj wersji zaakceptowanej bez osobnego obiegu poprawki.
- **Akceptacja należy wyłącznie do Claude:** niezależny Ewaluator ponownie ocenia te same bajty, a odrębny Final Control potwierdza wynik. Obie kontrole są wymagane. Wariant statyczny nie zalicza ciągłości sekwencji lub klipu bez osobnych dowodów; Wideo nie traktuje własnego montażu jako akceptacji klatki.
- **Gdy Wideo wykryje problem:** rejestruj go w [rejestrze uwag Wideo → Grafika](REJESTR_UWAG_WIDEO_DO_KLATEK.md), z ujęciem, wersją/SHA, czasem w klipie i dowodem. Gdy źródło jest niepełne, wpisz `DO DIAGNOZY`. Dla K2 korzystaj z kart ujęć sceny 7 i M09 głównego; nie dopowiadaj niewidocznej geometrii ani nie używaj odrzuconych widoków jako wzorca. Poprawkę kieruj do Operatora (Obrona), po czym ponownie sprawdź wersję niezależnie.
- Zatwierdzanie dalszej puli po pięciu ocenionych wersjach i decyzje blokujące D2/D6 pozostają u właściciela. Nie są tym samym co akceptacja konkretnego PNG po kontroli Claude.

## 8. Report formats

**Per image** (keep it short; facts and IDs):

```text
FILE: E01_SC07_UJ8-07_start.png
SHOT: block 6, UJ8-07, start frame (camera K2)
VERDICT: PASS | PASS-WITH-NOTES | FAIL | WAIT | HELD (formal hold or required reference) | DECISION_REQUIRED | BLOCK
REVIEW STAGE: INITIAL QA (Dot) | INDEPENDENT (Claude) | FINAL CONTROL (Claude)
HANDOFF / ACCEPTANCE: <not delivered / PRZEKAZANE DO CLAUDE — NIEZAAKCEPTOWANE / accepted after both Claude checks>
COUNTS: people = 2; hands checked = 4 (5 fingers each); chairs = 2; chalk = 1 white + 1 yellow
VERSION CHECKED: <file name, pixel size, SHA-256 of exact delivered bytes; if unavailable, WAIT> (ECHO-215: a new file needs a new check; a verdict is never inherited)
INPUTS / CONTINUITY: <brief and decisions commit, canonical references, previous accepted endpoint and version; mask and overlay/diff if edited>
FINDINGS (stable ID: expected -> observed -> evidence -> verdict):
- F1 V-22 (K-27, B-185): chalk in Vera's RIGHT hand -> yellow chalk in her LEFT hand (frame-left figure, lower-left quarter) -> crop 3x of the hands -> FALSE.
- F2 V-44 (K-29, B-187): board without letters -> pseudo-letters in the upper-right rectangle -> crop 3x -> FALSE.
NOTES (cosmetic only): ...
N/A: V-29…V-34 (no door in frame)
FIX (paste to generator): <text from the §7 template>
RUN: 1 of 5 (counter never reset)
AUTHOR'S COMMENT MISSED: <what the author did not mention, or "nothing">
```

**Collective report** (one row per expected file; brief §7 lists 58 files: 4 base + 45 start + 9 end):

| # | File | Block | Verdict | FALSE IDs | Run (of 5) | Note |
|---|---|---|---|---|---|---|
| 1 | E01_SC07_BAZA_laboratorium.png | B1 | | | | |
| 2 | E01_SC07_BAZA_kuchnia.png | B2 | REPLACED by `M10_mirrored.png` (not made, ECHO-239) | | | |
| 3 | E01_SC08_BAZA_telefon_scienny.png | B3 | REPLACED / not evaluated | | | |
| 4 | E01_SC08_BAZA_sciana_z_telefonem.png | B4 | REPLACED / not evaluated | | | |
| … | E01_SC07_UJ8-01_start.png … E01_SC08_UJ9-17_start.png, all *_koniec.png | 1–45 | | | | |

Every row must have a verdict or the status "not delivered". The table ends with totals: PASS / PASS-WITH-NOTES / FAIL / WAIT / HELD / DECISION_REQUIRED / BLOCK / not delivered. Record Claude’s independent verification and separate Final Control; never infer acceptance from the initial check or a Git upload. A verified static frame is not an accepted clip; a finished contact sheet is not evidence that each source PNG can be opened.

---

## 9. Final Control (second, shorter check of the whole set)

An independent controller other than the Operator/Defence **and** the Evaluator checks each candidate after CLEAR on the exact bytes. Do not hold a ready, independent slot until all unrelated slots are delivered. Before delivering a sequence, also check the whole set below and flag unresolved endpoints or slots explicitly. The reference point is the **images**, not the reports (frame workflow §5–§6; ECHO-215).

| ID | Statement (TRUE if…) | Source |
|---|---|---|
| FC-01 | Every delivered image has its own per-image report on exactly the version delivered (same original file, decoded size and verified SHA-256); no image passed without a report, and every report's FALSE points name a place in the image. | frame workflow §6.1 and §6.5; AutoBot Final Control pt 3; ECHO-215 |
| FC-02 | The file list is complete against brief §7 (58 names), names follow the pattern exactly (`E01_SC07_…`, slash → hyphen in merged shots), and HELD blocks are marked as HELD, not missing. | brief §7; B-159 |
| FC-03 | Nothing was overwritten: every fix is a new version of the file with its own report, the old one is kept, and the collective table shows the verdict of the newest version only. | D-03, B-225, B-161 |
| FC-04 | Each character looks the same in all images (face, age, hair, clothes) — check all images of Vera side by side, then Marek, Marta, Tomek, duty officer. | K-01, K-02, frame workflow §3.4 |
| FC-05 | Continuity across the whole sequence: props, door states, chair positions, blackboard state, light and time of day follow brief §4 shot after shot (check end of N−1 vs start of N for every pair). | K-07, K-09, G-12, brief §4 |
| FC-06 | Left/right of characters and the camera side of the action axis do not jump between shots. | G-13, B-050 |
| FC-07 | No two consecutive shots are near-identical, and no three consecutive shots share the same shot size and angle. | K-16, B-096, B-104 |
| FC-08 | Run counters per frame are correct (≤ 5 per authorised pool, never reset); frames on BLOCK are listed separately, not shown as ready, and reported to the owner with A/B/C options. | ECHO-215; frame workflow §5 pt 5, §6.5; PR-01 |
| FC-09 | No PASS-WITH-NOTES hides a note about the block's action, a critical point or continuity. | AutoBot Final Control pt 4 |
| FC-10 | No accepted exception was reported as an error and no rule from one location was applied to another (full-room rule only in PSE). | KK-03, KK-04 |

Final Control result: PASS / FAIL with the list of failing FC points and the weakest shot named.

---

## Appendix A. Source coverage

**Scope used:** (a) register items about image, frames, photos, culture and canon: all of OBRAZ-postać, OBRAZ-anatomia, OBRAZ-rekwizyty i ciągłość, OBRAZ-geografia, OBRAZ-ekrany i napisy (B-001…B-064 = 64); items with stage "klatka" in other sections (B-065, B-070, B-072, B-077, B-095, B-100, B-102, B-103, B-104, B-105, B-112, B-113, B-178, B-179, B-180 = 15) plus B-074 (no tears/melodrama, cited by brief §2.4) = 16; area ZDJĘCIA (B-182…B-191 = 10); area KULTURA-KANON (B-192, B-193 = 2); DOSTARCZENIE item about image boards (B-225 = 1). Original total **93**, plus **11** supplementary still-image/process entries B-227…B-237 = **104**. (b) Checklist points: section 1 (K-01…K-22 = 22), GEOGRAFIA MIEJSCA (G-01…G-16 = 16), 5a (K-23…K-35 = 13), 5f (KK-01…KK-04 = 4). Original total **55**, plus **11** supplementary controls K-36…K-46 = **66**.

**Register → points in this file**

| B | V | B | V | B | V | B | V |
|---|---|---|---|---|---|---|---|
| 001 | V-14 | 025 | V-25 | 049 | V-28, V-36, V-37 | 102 | V-34 |
| 002 | V-14 | 026 | V-31 | 050 | V-21, FC-06 | 103 | V-01 |
| 003 | V-14 | 027 | V-25 | 051 | V-39 | 104 | V-50, FC-07 |
| 004 | V-14 | 028 | V-19 | 052 | V-42 | 105 | V-04 |
| 005 | V-14 | 029 | V-26, V-34 | 053 | V-40 | 112 | V-17 |
| 006 | V-09, V-10 | 030 | V-25 | 054 | V-41 | 113 | V-17 |
| 007 | V-09 | 031 | V-10 | 055 | V-40 | 178 | V-51, V-52 |
| 008 | V-09 | 032 | V-24 | 056 | V-28, V-41 | 179 | V-17 |
| 009 | V-13, V-15 | 033 | V-25 | 057 | V-07, V-35 | 180 | V-08 |
| 010 | V-09 | 034 | V-30, V-34 | 058 | V-43 | 182 | V-15, V-42 |
| 011 | V-09 | 035 | V-30 | 059 | V-43 | 183 | V-23 |
| 012 | V-09 | 036 | V-30 | 060 | V-44 | 184 | V-24 |
| 013 | V-14 | 037 | V-31 | 061 | V-24 | 185 | V-22 |
| 014 | V-14, V-24 | 038 | V-05, V-29, V-33 | 062 | V-44, V-45 | 186 | V-43 |
| 015 | V-16 | 039 | V-32 | 063 | V-44 | 187 | V-44, V-45 |
| 016 | V-05 | 040 | V-29 | 064 | V-43 | 188 | V-27 |
| 017 | V-16 | 041 | V-32, V-33 | 065 | V-19 | 189 | V-04 |
| 018 | V-16 | 042 | V-29 | 070 | V-20 | 190 | V-03 |
| 019 | V-25 | 043 | V-31 | 072 | V-18 | 191 | V-04 |
| 020 | V-24 | 044 | V-28, V-35, V-36 | 074 | V-18 | 192 | V-42, FC-10 |
| 021 | V-25 | 045 | V-35 | 077 | V-05 | 193 | V-46 |
| 022 | V-36 | 046 | V-37 | 095 | V-50 | 225 | FC-03 |
| 023 | V-36 | 047 | V-05, V-38 | 100 | V-54 | | |
| 024 | V-22, V-25 | 048 | V-37 | | | | |

Additional 2026-12-09 coverage: B-227 → V-55; B-228 → V-56; B-229 → V-57; B-230 → V-58; B-231 → V-59; B-232 → V-60; B-233 → V-61; B-234 → V-62; B-235 → V-63; B-236 → V-64; B-237 → V-65.

Covered: **104 of 104** (93 original + 11 supplementary). Items found in video (for example B-001 patch appearing, B-015 two heads, B-031 map covering half the frame, B-034 handle jumping during a clip) are covered as their still-image equivalent (the same defect visible in a single frame or between consecutive frames); their motion part is out of scope for still images.

**Checklists → points in this file**

| Checklist | V | Checklist | V | Checklist | V |
|---|---|---|---|---|---|
| K-01 | V-11, V-13, V-14 | K-20 | V-18 | G-14 | V-40 |
| K-02 | V-14 | K-21 | V-19 | G-15 | V-41 |
| K-03 | V-09, V-10 | K-22 | V-20 | G-16 | V-42 |
| K-04 | V-15 | G-01 | V-28 | K-23 | V-42 |
| K-05 | V-16 | G-02 | V-29 | K-24 | V-15, V-42 |
| K-06 | V-05 | G-03 | V-30 | K-25 | V-23 |
| K-07 | V-25, FC-05 | G-04 | V-31 | K-26 | V-24 |
| K-08 | V-24 | G-05 | V-32 | K-27 | V-22 |
| K-09 | V-19 | G-06 | V-33 | K-28 | V-43 |
| K-10 | V-26 | G-07 | V-34 | K-29 | V-44, V-45 |
| K-11 | V-10 | G-08 | V-35 | K-30 | V-27 |
| K-12 | V-43 | G-09 | V-36 | K-31 | V-04 |
| K-13 | V-44 | G-10 | V-37 | K-32 | V-03 |
| K-14 | V-01, V-04 | G-11 | V-38 | K-33 | §7 (every version re-checked) |
| K-15 | V-49, V-50 | G-12 | V-39 | K-34 | V-52 |
| K-16 | V-50, FC-07 | G-13 | V-21, FC-06 | K-35 | V-44 |
| K-17 | V-17 | | | KK-01 | V-46, V-47 |
| K-18 | V-54 | | | KK-02 | V-08, V-44 |
| K-19 | V-51, V-52 | | | KK-03 | V-42, FC-10 |
| | | | | KK-04 | V-48, FC-10 |

Additional 2026-12-09 coverage: K-36 → V-55; K-37 → V-56; K-38 → V-57; K-39 → V-58; K-40 → V-59; K-41 → V-60; K-42 → V-61; K-43 → V-62; K-44 → V-63; K-45 → V-64; K-46 → V-65.

Covered: **66 of 66** (55 original + 11 supplementary), three original items partly, with the reason:
- **K-18**: the part "the frame passed this checklist before any video was ordered" and "continuation chain of at most 2–3 links" concerns video ordering; for stills only "end frame after start PASS, no inherited error" applies (V-54).
- **K-33**: "test on one image and confirmed cost before the series" is the owner's tool and budget decision (ECHO-201), not visible in an image; the part "every version passes the Evaluator" applies (§7).
- **K-34**: what the generator prompt contains is the brief authors' responsibility; the verifier checks the image against the block and flags contradictions in the block (V-52).

**Points without a source in the repository:** only the "real identifiable person / real product design" part of V-45 (marked "proposal, no source").

## E01 scene 7 · continuity checks before acceptance · 2026-12-14

- Identify each source by shot, START/END, revision and PNG SHA-256. A board number can change. Check the latest owner exclusions before taking a donor or predecessor. Reject derivatives of a withdrawn shot. Compare the full image with the room plan, previous accepted frame and planned next angle.
- UJ8-16 failed because the desk was on the door wall. In the reverse it belongs on the perpendicular wall. Rebuild the angle using the approved reverse. Do not recolor the wrong desk. In UJ8-18 after Wera exits, only the professor looks toward the empty doorway. Check shadows and reflections too.
- Kitchen wide shots require Wera at the stove while Aga runs in and while Marek lifts her. Reject the old UJ8-28 still without Wera. Compare head against fridge top AND feet against floor, shoulder width, oven front, pot, lid, spoon and hand. Use the same angle or align fixed landmarks first. Record allowed occlusions and entry/exit actions.
- For a local defect retain the source, donor, mask, exact prompt and parameters. Check unchanged pixels outside a strict mask on the lossless master. For a wrong wall, missing character or impossible pose rebuild from a verified reference. Inspect the entire result again, including hands and edges.
- Attach annotated evidence of location, defect, repair and acceptance test. Independent evaluation and separate Final Control review identical bytes. A still approval does not certify motion. Track publication and independent Video acceptance separately. See [editing checks §21](../../docs/produkcja/wideo/INSTRUKCJA_unikanie_bledow_generowania_wideo.md#sc7-qc).


<a id="sc-continuity"></a>


## Obowiązkowa kontrola ciągłości zdjęć przed przekazaniem do wideo

Stosować do wszystkich scen. Dla każdej kontroli wpisać TAK, NIE, NIEWIDOCZNE albo NIE DOTYCZY, identyfikator wzorca i dowód z obrazu. NIE oznacza FAIL. NIEWIDOCZNE nie potwierdza zgodności. Jeśli zasłonięty element jest potrzebny do rozstrzygnięcia, wstrzymać odbiór do uzyskania innego kąta lub właściwej klatki. NIE DOTYCZY wymaga uzasadnienia.

- [ ] **Tożsamość kadru.** Zestaw numer planszy, ID ujęcia, START/KONIEC, wariant i SHA-256. Rozdziel opis poprzedniego błędu od oczekiwanego stanu. Sprawdź najnowszą uwagę właściciela przed starszą kartą. Zapamiętaj wyjątki tylko w ich zatwierdzonym zakresie.
- [ ] **Źródła.** Otwórz oryginał, plan ogólny tej samej fazy akcji, wzorzec detalu oraz najbliższe obrazy przed i po. Przy kontrplanie dodaj widok z drugiej osi. Dla pary START/KONIEC porównaj oba końce. Obejrzyj cały obraz i detale w powiększeniu 1:1.
- [ ] **Rzut pomieszczenia.** Przypisz do ścian okna, drzwi, zlew, regały i biurko. Sprawdź ściany prostopadłe, narożniki, osie i odległości od przejść. Zmiana kamery może zmienić projekcję, ale nie może przenieść mebla na inną ścianę. Brak widocznej krawędzi kadru nie upoważnia do domalowania ściany.
- [ ] **Budowa wyposażenia.** Zapisz kolejność modułów między dwoma stałymi punktami. Porównaj liczbę i szerokość frontów, szuflad, półek, gałek, zawiasów, pokręteł, kształt i wysokość blatu. Porównaj mebel także od góry do dołu.
- [ ] **Okna i drzwi.** Osobno sprawdź stronę zawiasów, klamkę, szczelinę, kąt otwarcia, zasłony i stopień odsłonięcia szyby względem ramy. Przy innym kącie używaj podziałów okna, a nie odsetka szerokości kadru. Skontroluj noc, światła i odbicia.
- [ ] **Obsada i widoczność.** Dla każdej postaci zapisz pozycję względem mebla, stronę stałego punktu, kierunek tułowia, pozycję stojącą lub siedzącą i miejsce dłoni. Widoczny fragment stanowiska zajętego przez człowieka musi zawierać adekwatną część sylwetki albo wiarygodną przesłonę. Zbliżenie może pominąć stanowisko w całości. Nie usuwaj osoby z widocznego miejsca.
- [ ] **Anatomia i gra.** Porównaj wiek, twarz, fryzurę, strój, skalę, linię spojrzenia, usta przed pierwszą sylabą, dłonie, palce i nogi. Prześledź każdą kończynę do tułowia. Sprawdź podparcie i stronę chwytu.
- [ ] **Stan przedmiotów.** Policz przedmioty i sprawdź ich kontur, materiał, kolor, uchwyty, zawartość, wzajemne przesłanianie i położenie. Uwzględnij pozostawiony ślad po zabraniu przedmiotu. Każda zmiana stanu wymaga akcji albo udokumentowanego skoku czasu. Odróżnij metalowy trzonek od rękojeści i perspektywę od zmiany kształtu.
- [ ] **Wykonalność ruchu.** Sprawdź zasięg dłoni, trasę nóg, wolną przestrzeń na obrót, odsunięcie krzesła i ruch skrzydła drzwi. START musi poprzedzać pierwszą akcję. Nie zmieniaj choreografii, by usprawiedliwić błędny kadr.
- [ ] **Tekst i dźwięk.** Porównaj dosłownie zatwierdzoną kwestię z kartą, scenopisem, nagraniem i napisami. Po zmianie słowa oznacz nagranie i czasy jako wymagające ponownej weryfikacji. Nie przenoś dawnego odbioru na nowy tekst.
- [ ] **Odbiór po poprawce.** Ponownie porównaj oba styki i całą scenę dla zmienionego elementu. Dla retuszu lokalnego sprawdź obszar chroniony na tej samej bazie. EVAL i odrębny Final Control oceniają te same bajty. Zapisz rozbieżności, wersję, werdykt i dowód. Zweryfikuj odczyt Git, spis, ZIP i scenopis. Ruch i dźwięk odbierz oddzielnie na filmie.


- [ ] **Styk i proporcje mebli.** Dla każdej pary sąsiadujących brył oznacz bezpośredni styk albo przerwę i jej szerokość względem sąsiedniego frontu. Porównaj krawędzie przy blacie i przy podłodze we wszystkich widokach. Uwzględnij perspektywę i różnice głębokości. Jeden front nie wystarcza do zaliczenia, jeśli jego szerokość sugeruje podwójny moduł. Gdy styk zasłania postać, odnotuj brak widoczności. Zmiana odstępu bez działania w scenie oznacza FAIL.

- [ ] **Orientacja i dostęp do urządzeń oraz mebli.** Ustal położenie frontu, uchwytu i zawiasów względem stałych punktów pomieszczenia. Sprawdź, czy skrzydło lub szuflada mogą otworzyć się w wymaganym zakresie bez kolizji z blatem, ścianą, meblami lub postacią. Porównaj START, środek ruchu, END i sąsiednie ujęcia, również przed zasłonięciem i po odsłonięciu obiektu. Obrót korpusu bez działania postaci, zmiana strony uchwytu albo zablokowanie dostępu oznacza FAIL. Popraw bazę przed generacją i ponownie sprawdź tor ruchu. Przy braku widoku potrzebnego do oceny oznacz WAIT.
  - Kuchnia Wery w scenie 10 i przyszłych ujęciach tej kuchni — front lodówki skierowany do okna. Wzorzec UJ11-05 v12 przy odkładaniu plecaka. Późniejsze ujęcia rozmowy z Markiem pozostają bez zmian decyzją autora i nie są wzorcem orientacji lodówki.
