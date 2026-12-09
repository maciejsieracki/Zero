# Fixes for package 01: E01 scenes 7–8 (21 frames) + UJ9-03

**Dla właściciela (PL):** to plik dla zewnętrznego agenta graficznego. Agent sam pobiera wszystkie pliki z GitHuba (raw URL). Zawiera wszystkie błędy z Final Control czterech węzłów paczki 01 (P01-a…d), gotowe prompty i listy kontrolne. Decyzje z 2026-12-09: D2 (ECHO-223) — klatki z małą Agą czekają już tylko na zatwierdzony obraz wzorcowy dziecka; D6 (ECHO-224) — telefonu ściennego nie ma, Marta odbiera telefon biurkowy przy pustym stanowisku obok, więc klatki sc. 8 zależne od D6 (i UJ9-03) czekają na nową kartę i nowe prompty; D7 (ECHO-225) — plansza `REF_sala_pelna_FINAL_do_akceptacji.jpg` jest bazą sc. 8. Klatki ON HOLD są opisane (błędy niezależne od inscenizacji), ale nie wolno ich generować, dopóki orkiestrator ich nie zwolni.

---

## 0. Read this first

**What happened.** The 21 frames of `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/` went through the internal verification in four nodes (P01-a, P01-b, P01-c, P01-d). Each node had an independent Evaluator and a separate Final Control (FC). **4 frames are ACCEPTED** (UJ8-10, UJ8-22, UJ8-26, UJ8-30). **17 frames are REJECTED.** This file lists every error found by Final Control, with evidence, and tells you exactly how to fix each frame.

**Status of anything you deliver (ECHO-219).** Frames on Git are **preliminary**. Your own check is only the first stage (`INITIAL_QA_PASS`). Only the internal verification (independent Evaluator + separate Final Control) accepts or rejects a frame. An upload to Git is never an acceptance.

**Sources of truth.** Final Control decides. Where FC and the Evaluator disagree, FC wins.

| Node | Frames | Final Control (decides) | Evaluator r1 (details, evidence) |
|---|---|---|---|
| P01-a | UJ8-01, -04, -10, -11, -12 | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_a.md | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_P01_a_r1.md |
| P01-b | UJ8-20, -22, -23 START, -23 KONIEC, -24 | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_b.md | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_P01_b_r1.md |
| P01-c | UJ8-25, -26, -29, -30 | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_c.md | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_P01_c_r1.md |
| P01-d | UJ9-02, -04, -05, -06, -07, -10, -16 | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_d.md | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_P01_d_r1.md |

Coordinates in this file are pixels of the **package-01 file** named in each entry (1672×941, except UJ8-01 and UJ9-16, which are 1920×1080), x from the left edge, y from the top edge.

**Path to URL rule.** Any repository path becomes a raw URL with this prefix:
`https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/`

**If any file cannot be downloaded:** stop, write the exact URL and the error, and wait. Do not guess the content and do not replace the file with another one.

**Background documents.**

- Brief (blocks, §2–§4 character and location cards, §6 decisions D1–D11): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md
- General instruction for scenes 7–8 (still valid where this file says nothing): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_DLA_CZATU.md
- Earlier fix file for UJ8-01, UJ9-02, UJ9-03 (replaced by this file for those three frames): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc7_sc8_poprawki.md
- Verification checklist V-01…V-65 (run it on every image): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md
- Error register B-… and checklists K-… (owner's checks, including K-17 mouth size and K-36 fixed camera anchors): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/REJESTR_BLEDOW_E01.md and https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/CHECKLISTY_KONTROLI_E01.md
- Register of fixes WIDEO-E01-K-001…K-018 (one entry per rejected frame): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md
- Shot cards scene 7 and scene 8 (the scene-8 file is named „scena6”), state after ECHO-213: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_P2.md and https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_scena6.md

### 0.1 Pass limit (ECHO-215, ECHO-219)

Each frame has at most **5 evaluated passes**. The counter started with the first internal evaluation (r1, 2026-12-09) and is never reset. After pass 5 without acceptance the frame is BLOCKED until the owner approves a new pool for that frame.

| Frame | Pass 1 | Pass 2 | Your delivery from this file |
|---|---|---|---|
| UJ8-01 | r1 on `E01_SC07_UJ8-01_start.png` (commit `b902682`) | package 01 | **pass 3 of 5** |
| UJ9-02 | r1 on `E01_SC08_UJ9-02_start.png` (commit `b902682`) | package 01 | **pass 3 of 5** |
| UJ9-03 | r1 on `E01_SC08_UJ9-03_start.png` (commit `b902682`) | (not delivered) | **pass 2 of 5** |
| the other 14 rejected frames | package 01 | — | **pass 2 of 5** |
| the 4 accepted frames | package 01 (ACCEPTED) | — | export only, no new pass |

### 0.2 Files: never overwrite

- Do **not** overwrite, rename or delete any existing file (package 01 and the three older files in `media/grafika_wyniki/E01_sc7_sc8/` stay as they are).
- New versions get the suffix `_v2`. Exceptions with the next number, because their package-01 file already was the second version: **UJ8-01 → `_v3`** and **UJ9-02 → `_v3`**.
- Exports of accepted frames are not new versions; they get the suffix `_1920x1080` (example `E01_SC07_UJ8-10_start_1920x1080.png`).
- Save everything into a **new package folder**: `media/grafika_wyniki/E01_sc7_sc8/paczka_02_do_weryfikacji/`, with:
  - every PNG plus its report `.md` (same format as package 01: status line `PRZEKAZANE DO NIEZALEŻNEJ WERYFIKACJI — NIEZAAKCEPTOWANE DO WIDEO`, size, bytes, SHA-256, scope, open points, **RUN: n of 5**);
  - `MANIFEST.json` with the same fields as package 01 (`image`, `report`, `shot`, `sha256`, `bytes`, `width`, `height`, `status`, `initial_qc`, `scope`, `holds`; top level `project`, `episode`, `review_package` = `"02"`, `status`, `production_accepted: false`, `total`, `scene_counts`) plus four fields per item: `pass` (e.g. `"3/5"`), `method` (`local_edit`, `full_regeneration` or `export_only`), `replaces` (package-01 path and SHA-256 of the frame it replaces) and, for exports, `export_transform` (source SHA-256, source size, filter, target size);
  - `SHA256SUMS.txt` in the same format as package 01 (`<sha256>  <file name>`);
  - `README.md` with the same table as package 01.
- Package-01 reference: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/MANIFEST.json and https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/SHA256SUMS.txt
- Branch `claude/friendly-franklin-mn4e88`. One commit per finished frame (PNG + report), then the manifest files. After the commit, add one line „Wynik Grafiki” under the frame's entry in `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md`: path, commit, SHA-256, state `W POPRAWIE → do oceny`.

### 0.3 Export 1920×1080 (V-01, applies to every frame, accepted ones included)

- Every delivered frame is a **PNG, 1920×1080, 16:9, 8-bit RGB without alpha**, full frame, no bars.
- Frames that exist at 1672×941 (and UJ8-10 at 1671×941) are **rescaled, never regenerated**: one resize to exactly 1920×1080 with a Lanczos filter, lossless PNG, no crop, no sharpening, no denoise, no colour change. Record the source SHA-256 and the transformation in the report and in `export_transform`. The aspect change is below 0.1 % and is accepted.
- This applies to the 4 ACCEPTED frames (section 2) and, once released, to UJ9-10 (FC asks for the export only; the new scene-8 card may replace it by a new frame, section 4).
- For a **local edit**, work on the native package-01 file at its own size (1672×941), with the frozen original as base, then export the finished edit once to 1920×1080. Never upscale the base before editing (V-63).
- For a **full regeneration**, generate natively at 16:9; if the tool returns another 16:9 size, apply the same single resize step and record it.

### 0.4 Masks and full regeneration (V-62, V-63, B-234, B-235)

- **Masked patches are forbidden where a previous mask left traces.** Package 01 failed several times on exactly this (UJ8-01 grey strips, UJ8-23 END ghost leg, UJ9-02 patch stripes; earlier UJ9-04 R2–R7 and UJ9-05 R3–R5). For those frames this file prescribes either a full regeneration or a mask with a **new, larger geometry**.
- **Local edit** (only where this file says so): the mask covers the **whole problem** named in (b) of that frame, including shadows, reflections and the revealed background, up to natural boundaries (object outlines, edges of walls, the image edge). Protected areas named in (c) stay byte-identical. Keep the frozen original, a separate mask file and the result; record their SHA-256 and the changed-pixel count inside and outside the mask (outside = 0). Check the mask border at 1:1 and at ×2–3. If **any** seam, halo, grey strip, ghost or semi-transparent shape is visible, discard the edit and do a full regeneration from the inputs listed in (f).
- **Full regeneration** (V-63): a completely new image from the inputs listed in (f). Never upscale, crop or re-frame an old PNG and deliver it as the new frame. An old PNG may be attached only for the purpose that (f) names.
- A pixel-count of „0 changes outside the mask” is never proof that the content is right (V-62).

### 0.5 Prompts

- Paste the positive prompt (d) and the negative prompt (e) exactly as written. The positive prompt describes only what must be in the picture. Everything that must be absent is in the negative prompt. If your tool has no negative field, send (e) as a second paragraph starting with „Avoid:”.
- A positive prompt that starts with **EDIT SCOPE** is for the local edit on the attached base image. If the edit fails and you switch to a full regeneration, delete the EDIT SCOPE sentence and use the rest of the prompt unchanged.
- Sides are always frame-left / frame-right (the viewer's left and right).

### 0.6 Dependencies

- Each block keeps the input matrix of its source block in the brief (field „Dołącz”). Where this file adds an input, it says why.
- **A block that attaches the result of another block inherits that block's decisions and statuses.** If the input is HELD (D2, D6) or WAIT, the frame that uses it is HELD or WAIT too.
- The brief's base image **B2** (kitchen, mirrored M10) is **not in the repository**. Kitchen blocks: attach your own B2 result `E01_SC07_BAZA_kuchnia.png` if you still have it, otherwise the M10 image and mirror it left-to-right before use (brief §4.2, D5).
- **Owner decisions of 2026-12-09 (they override the brief where they differ):**
  - **D2 decided (ECHO-223):** small Aga looks like a young child whose look fits her approved voice; her face is visible. Her age is **never written as a number** in prompts or any text: prompts say „young child”. UJ8-25 and UJ8-29 wait only for the **approved child reference image**.
  - **D6 decided (ECHO-224):** **there is no wall telephone** in the dispatch room. Marta answers the **desk telephone at the empty neighbouring workstation**. The room looks as in scenes 3 and 6. The scene-8 staging (about 10 shots UJ9-…) will be rewritten in the card; base images **B3 and B4 (wall phone) are cancelled**. Every scene-8 negative prompt in this file carries „wall telephone, wall-mounted phone”.
  - **D7 decided (ECHO-225):** the full-room board https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg is the **base of every scene-8 shot with desks**; it is attached to every scene-8 frame in this file.
- Chains in this file: UJ8-23 START v2 → UJ8-23 KONIEC v2 → UJ8-24 START v2 (chair position); UJ8-01 v3 → block 18 (UJ8-19, same K3 framing); UJ9-03 START v2 → UJ9-03 KONIEC → UJ9-14. A later frame may be produced from the exact bytes of the earlier one; its continuity check waits until the earlier one is accepted (K-39, B-230).

### 0.7 Checks that apply to every frame (add them to each self-check list)

- **K-17 / V-17 mouth:** in every START frame all mouths are closed, lips together. If the person speaks in the shot (field „Czy mówi” in the brief), the whole mouth is visible, uncovered, and wide enough to animate, measured at 1920×1080: **about 40 px or more** in single-person shots and close-ups; **about 29 px or more** in two-person shots where the shot card foresees a small mouth (owner decision ECHO-226; in scenes 7–8 the card says this only for UJ8-23). Measure the mouth width in pixels after export and write it in the report. If it is smaller than the threshold, say so in the report; do not hide it.
- **K-36 / V-55 fixed camera anchors:** pick at least three fixed points of the set that do not lie on one line (for example a door corner, a window corner and a table edge) and compare their positions and the vanishing directions with the neighbouring accepted frame named in the entry. A change in the size of the people alone does not prove a camera change.
- **V-62 / V-63:** for local edits, the mask and diff evidence of 0.4.
- **Text:** zoom ×3 on screens, keys, papers, labels and boards: no letters, numbers or logos.
- **Anatomy:** five fingers per visible hand, every hand joined to its arm (zoom ×3).
- **People count** exactly as the prompt says; nobody bows.

---

## 1. Summary of the 21 frames (+ UJ9-03)

Fix types: **local edit** · **full regeneration** · **export 1920×1080 only** · **ON HOLD** (D2: waiting for the approved child reference image; D6: staging changes, new card and prompts will follow).

| # | Frame | FC verdict (node) | Fix type | Can be done now? | Pass | Output file |
|---|---|---|---|---|---|---|
| 1 | UJ8-01 START | REJECTED (a) | local edit with new mask geometry; full regeneration if any trace remains | **yes** | 3/5 | `E01_SC07_UJ8-01_start_v3.png` |
| 2 | UJ8-04 START | REJECTED (a) | local edit | **yes** | 2/5 | `E01_SC07_UJ8-04_start_v2.png` |
| 3 | UJ8-10 START | **ACCEPTED** (a) | export 1920×1080 only | **yes** | — | `E01_SC07_UJ8-10_start_1920x1080.png` |
| 4 | UJ8-11 START | REJECTED (a) | local edit | **yes** | 2/5 | `E01_SC07_UJ8-11_start_v2.png` |
| 5 | UJ8-12 START | REJECTED (a) | local edit | **yes** | 2/5 | `E01_SC07_UJ8-12_start_v2.png` |
| 6 | UJ8-20 START | REJECTED (b) | local edit | **yes** | 2/5 | `E01_SC07_UJ8-20_start_v2.png` |
| 7 | UJ8-22 START | **ACCEPTED** (b) | export 1920×1080 only | **yes** | — | `E01_SC07_UJ8-22_start_1920x1080.png` |
| 8 | UJ8-23 START | REJECTED (b) | full regeneration | **yes** (camera per FC P01-b; K-17 threshold ≈ 29 px, ECHO-226) | 2/5 | `E01_SC07_UJ8-23_start_v2.png` |
| 9 | UJ8-23 KONIEC | REJECTED (b) | full regeneration as derivative of the new START | **yes, after #8** | 2/5 | `E01_SC07_UJ8-23_koniec_v2.png` |
| 10 | UJ8-24 START | REJECTED (b) | local edit | **yes, after #9** | 2/5 | `E01_SC07_UJ8-24_start_v2.png` |
| 11 | UJ8-25 START | REJECTED (c) | **ON HOLD: waiting for the approved child reference image** (D2 decided), then local edit | **no — ON HOLD** | 2/5 | `E01_SC07_UJ8-25_start_v2.png` |
| 12 | UJ8-26 START | **ACCEPTED** (c) | export 1920×1080 only | **yes** | — | `E01_SC07_UJ8-26_start_1920x1080.png` |
| 13 | UJ8-29 START | REJECTED (c) | **ON HOLD: waiting for the approved child reference image** (D2 decided), then local edit | **no — ON HOLD** | 2/5 | `E01_SC07_UJ8-29_start_v2.png` |
| 14 | UJ8-30 START | **ACCEPTED** (c) | export 1920×1080 only | **yes** | — | `E01_SC07_UJ8-30_start_1920x1080.png` |
| 15 | UJ9-02 START | REJECTED (d) | full regeneration | **yes** (not a phone shot; D6 does not apply) | 3/5 | `E01_SC08_UJ9-02_start_v3.png` |
| 16 | UJ9-04 START | REJECTED (d) | **HOLD — staging changes** (desk phone at the empty neighbouring workstation, no wall phone); new card and prompts will follow | **no — ON HOLD** | 2/5 | `E01_SC08_UJ9-04_start_v2.png` |
| 17 | UJ9-05 START | REJECTED (d) | **HOLD — staging changes** (desk phone at the empty neighbouring workstation, no wall phone); new card and prompts will follow | **no — ON HOLD** | 2/5 | `E01_SC08_UJ9-05_start_v2.png` |
| 18 | UJ9-06 START | REJECTED (d) | **HOLD — staging changes** (desk phone at the empty neighbouring workstation, no wall phone); new card and prompts will follow | **no — ON HOLD** | 2/5 | `E01_SC08_UJ9-06_start_v2.png` |
| 19 | UJ9-07 START | REJECTED (d) | **HOLD — staging changes** (desk phone at the empty neighbouring workstation, no wall phone); new card and prompts will follow | **no — ON HOLD** | 2/5 | `E01_SC08_UJ9-07_start_v2.png` |
| 20 | UJ9-10 START | REJECTED (d) | **HOLD — staging changes** (desk phone at the empty neighbouring workstation, no wall phone); new card and prompts will follow | **no — ON HOLD** | 2/5 | `E01_SC08_UJ9-10_start_v2.png` |
| 21 | UJ9-16 START | REJECTED (d) | full regeneration | **yes** (not a phone shot; D6 does not apply) | 2/5 | `E01_SC08_UJ9-16_start_v2.png` |
| + | UJ9-03 START (not in package 01) | REJECTED r1 (WIDEO-E01-K-003) | **HOLD — staging changes** (her walk to the phone now goes to the empty neighbouring workstation), then full regeneration | **no — ON HOLD** (section 5) | 2/5 | `E01_SC08_UJ9-03_start_v2.png` |

**Order of work now:** (1) the four exports of section 2; (2) UJ8-01; (3) UJ8-04, UJ8-11, UJ8-12; (4) UJ8-20; (5) UJ8-23 START → UJ8-23 KONIEC → UJ8-24 START; (6) UJ9-02; (7) UJ9-16. **Do not touch the ON HOLD frames** (section 4: UJ8-25, UJ8-29, UJ9-04, -05, -06, -07, -10; section 5: UJ9-03) until the orchestrator releases them.

---

## 2. ACCEPTED — DO NOT CHANGE

These four frames passed Evaluator and Final Control. **Do not edit, regenerate or retouch them.** The only task is the lossless export to 1920×1080 described in 0.3. Their content is the **continuity pattern** for their neighbours: where a neighbour has to match, it matches these frames, never the other way round.

| Frame | Package-01 file (size, SHA-256) | Task | Continuity pattern for |
|---|---|---|---|
| UJ8-10 START (K2) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-10_start.png (**1671×941**, `09e097d3…0c86`) | export → `E01_SC07_UJ8-10_start_1920x1080.png` | **UJ8-04**: the window pillar of the K2 wall (x 521–649 ≈ 128 px against a window ≈ 477 px, ratio ≈ 0.27); Marek's face, hair and shirt in K2. FC note: the lamp table geometry of K2 stays WAIT until B1; that is not a change request. |
| UJ8-22 START (KC) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-22_start.png (1672×941, `d02a1c8a…1787`) | export → `E01_SC07_UJ8-22_start_1920x1080.png` | all KC kitchen frames (**UJ8-25**): plain magnets on the refrigerator, the container on top of the refrigerator, anchor order refrigerator → wall hanging → framed picture → high chair, 1 pot, lid on the counter, spoon in Vera's right hand. |
| UJ8-26 START (KC) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-26_start.png (1672×941, `b3174100…c0e7`) | export → `E01_SC07_UJ8-26_start_1920x1080.png` | **UJ8-25**: Vera's face, bun and navy top in KC; wooden spoon raised above the pot in her right hand (end state of UJ8-25). |
| UJ8-30 START (KC) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-30_start.png (1672×941, `8cedc9c9…3ce6`) | export → `E01_SC07_UJ8-30_start_1920x1080.png` | **UJ8-29**: wooden spoon held in the right hand, **lowered at the hip**, left hand free; 1 pot and kettle on the stove, lid on the counter, empty high chair, anchor order refrigerator → wall hanging → framed picture → high chair. UJ8-29 is adapted to this frame. |

Self-check for each export: 1920×1080, RGB, no alpha; SHA-256 of the source equals the value above; visual compare source vs export side by side (same content, same colours); `export_transform` filled in.

---

## 3. REJECTED — fix now

### 3.1 UJ8-01 START — block 1, camera K3, insert of the blackboard — REJECTED (FC P01-a) — pass 3 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-01_start.png (1920×1080, SHA-256 `c585a7244e1e773a4e27d808e2f597c17fbd585f0341321525a1aab2326a9e97`). Register: WIDEO-E01-K-001. Card: insert, 4 s, nobody in frame, board state A, warm desk-lamp light from frame-left.

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | Discoloured grey strip on the wooden ledge under both chalk sticks (a remnant of the earlier mask). | FC crop `01chalk` (x 820–1100, y 930–990, ×4): a light rectangle under both chalk sticks at y ≈ 960–962. Evaluator: y 961–962, x 867–948 and x 978–1048, RGB ≈ 154–179/117–137/100–118, while the rest of the ledge glows at ≈ 205–235/133–151/83–92. | M09 wood of the ledge; K-001 point 2 | V-03 (C), V-04, B-234, B-235 |
| E2 | Light-grey outline along the left and the top outer edge of the wooden frame. | FC crops `01tl`, `01tr`. Evaluator: a grey line at y = 81 on the top frame and a grey outline at x ≈ 1843–1847. | brown wood of the frame; M09 | V-03 (C), B-234 |

TRUE in package 01, keep: warm ochre wall (RGB 159/128/84 bottom, 139/119/83 right edge; M09 ≈ 140/109/69), no brackets above the frame, 0 people, 1 white + 1 yellow chalk stick, board state A, no text.

**(b) Exact fix**

- E1: repaint the ledge under the chalk sticks, x 820–1100, y 930–990, as continuous ledge wood with the same orange lamp glow as the rest of the ledge (target ≈ 205–235/133–151/83–92); both chalk sticks lie directly on the wood, at their present positions.
- E2: repaint the outer edge of the wooden frame — the full left edge, the full top edge (including y ≈ 81) and the right edge at x ≈ 1843–1847 — so the brown frame wood meets the ochre plaster directly in one clean line.
- Everything else stays identical (B-235).

**(c) Method — local edit with a new mask geometry; full regeneration if any trace remains**

- FC P01-a prescribes a local mask on the ledge band and the outer frame outline. Because the previous mask left traces at these exact places, the mask must have a **new, larger geometry** (V-62): mask M1 = the **whole chalk ledge** from its left end to its right end, full ledge height plus 6 px above and below; mask M2 = a **closed band about 12 px wide along the entire outer perimeter of the frame**, straddling the wood/plaster edge.
- Protected (0 changed pixels): the board surface and the whole drawing, both chalk sticks, the wall outside M2.
- If after the edit any grey strip, seam or halo is visible at 1:1 or ×3, discard it and **regenerate the whole frame** with prompt (d) without the EDIT SCOPE sentence; in that case the board drawing must be copied line for line from the package-01 file.

**(d) Positive prompt**

```text
EDIT SCOPE: work on the attached image E01_SC07_UJ8-01_start.png from package 01; repaint only the chalk ledge and the outer edge band of the wooden frame, and keep every other pixel identical. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached laboratory image M09. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, late evening in an old university laboratory. The one and only light source is a warm desk lamp standing just outside the frame on the frame-LEFT side: warm golden lamplight falls on the left part of the wall and the left part of the board and fades smoothly toward the frame-RIGHT edge, which rests in soft warm brown shade. Colour grade: a faded warm-neutral palette of beige, faded gold, olive and matte brown, the same as the attached M09 laboratory image. THE WALL: the same old painted plaster wall as in M09, warm beige-olive ochre with soft uneven brush texture and a light patina; lit part about RGB 140/109/69 to 159/128/84, shaded part about RGB 101/78/49. The wall shows as a band around the board on all four sides. THE BOARD: exactly ONE green blackboard seen straight on, filling most of the frame, in a dark-brown wooden frame; along all four sides the outer edge of the wooden frame meets the ochre plaster directly in one clean brown line; the frame hangs flush on the wall and the plaster above the frame is plain and continuous. BOARD DRAWING: the abstract schematic of the attached image, line for line: the same rectangles, arrows, the small circle and the end ticks, in the same places, white chalk lines and yellow chalk lines side by side, made purely of shapes and lines. Board state A: the space between the two central rectangles is clean dark-green board. CHALK LEDGE: one continuous dark-brown wooden ledge along the whole bottom of the frame, the same wood colour, grain and warm orange lamp glow from end to end, about RGB 205-235/133-151/83-92 in the lit part; on it, lying directly on the wood near the centre, exactly ONE white chalk stick and exactly ONE yellow chalk stick, in their present places. CAMERA K3: in the middle of the room, straight on to the board at board-centre height, static. An empty, quiet room; the picture holds only the wall, the board, the ledge and the two chalk sticks.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, people, hands, shadows of people, readable equations, letters on the board, cool grey wall, blue-grey wall, smooth gradient wall, evenly lit wall, flat lighting, overhead fluorescent light, cold light, metal brackets, hooks above the board, mounting clips, grey strip on the ledge, grey patches under the chalk, discoloured ledge, light rectangle under the chalk, grey outline around the frame, grey line on the frame, grey metal frame, visible mask edge, patch seam, colour halo, white arrow between the central rectangles, yellow correction mark, extra chalk, windows, door, transparency, alpha channel
```

**(f) Attach (raw URLs)** — source matrix of block 1: M09 main image (or the B1 result; B1 is not in the repository, so M09). Added for this fix: the package-01 file as the base of the local edit and the source of the board drawing.

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg (wall colour, plaster, wood, light)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-01_start.png (base of the edit; board drawing, wall and chalk are TRUE; ledge strip and frame outline are the errors)
- Dependency: block 18 (UJ8-19, same K3 framing, board state B) must attach `E01_SC07_UJ8-01_start_v3.png` once it is accepted, and inherits its status.

**(g) Self-check before handing over**

- [ ] Ledge zoom ×3 on x 820–1100, y 930–990: wood only, colour equal to the rest of the ledge (sample both sides of the mask border: difference below about 10 per channel); both chalk sticks unchanged.
- [ ] Frame zoom ×2 on all four corners and along the top edge at y ≈ 81 and the right edge at x ≈ 1843–1847: brown wood meets ochre plaster directly, no grey line.
- [ ] Diff against the package-01 file: 0 changed pixels outside M1 + M2; 0 changed pixels on the drawing and the chalk sticks (V-63). SHA-256 of base, masks and result in the report.
- [ ] Wall: left third ≈ 140/109/69 or warmer (R − B ≥ 50), right third darker and still warm (R > G > B).
- [ ] K-36 anchors: the four board corners and both ledge ends stay at the same pixel positions as in package 01.
- [ ] K-17: N/A (nobody in frame). Text: zoom ×3, no letters or digits on the board.
- [ ] 1920×1080, 8-bit RGB, no alpha.

**(h) Output:** `E01_SC07_UJ8-01_start_v3.png` + `E01_SC07_UJ8-01_start_v3.md` (RUN: 3 of 5).

---

### 3.2 UJ8-04 START — block 4, camera K2, Marek close-up — REJECTED (FC P01-a; the Evaluator had CLEAR, FC overrules) — pass 2 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-04_start.png (1672×941, SHA-256 `16dc0b42cae6b9e094468f267e2d2aebc20043a7fe2f2f7fcd646c8752e89b45`). Register: WIDEO-E01-K-004. Marek speaks in this shot (mouth window 2.00–8.43 s).

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | The wall pillar between the two windows is far too wide. | FC crop `04top`, at the top edge (y = 20, where hair does not cover it): pillar x 689–1130 ≈ 440 px against a window ≈ 550 px, ratio ≈ 0.8. | UJ8-10 (same K2, same wall, ACCEPTED): pillar x 521–649 ≈ 128 px against a window ≈ 477 px, ratio ≈ 0.27. M09 (crop `m09win`): ratio ≈ 0.4–0.6. | V-55, V-56 (C), B-228 |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: Marek's face, hair, shirt and chest pocket on his left (`DABROWSKI_P2_41_glowny`), mouth closed, gaze frame-left, chalk hand out of frame, soft windows (B-236).

**(b) Exact fix**

- E1: narrow the pillar to about **one third of a window's width**: at y = 20 the pillar is ≈ 150–200 px wide (ratio 0.27–0.36 against the ≈ 550 px window), centred where it is now (centre x ≈ 910, i.e. about x 820–1000 at y = 20). Both window openings extend toward it with the same sash bars, the same night-city pattern and the same soft focus.
- Windows' outer frames, sill, Marek and everything else unchanged. Then export (0.3).

**(c) Method — local edit**

- Mask: the background band of the pillar and the inner halves of both windows, x ≈ 640–1180, from the top edge down to the sill line, with its border on the background side about 4–6 px away from Marek's hair and shoulder outline (K-45).
- Protected: Marek (hair, face, ear, shirt), the sill, the outer window frames, the blackboard edge.
- Blur in the mask must match the existing depth blur of the windows (V-64, B-236).

**(d) Positive prompt**

```text
EDIT SCOPE: work on the attached image E01_SC07_UJ8-04_start.png from package 01; repaint only the wall pillar between the two background windows and the inner parts of the two windows next to it, and keep Marek and every other pixel identical. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, late evening in an old university laboratory: warm desk lamps are the only light, the ceiling lights are switched off; the tall windows are dark with distant night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette of beige, faded gold, olive and matte brown; period furniture and objects of that time. THE LABORATORY (fixed layout, as in the attached M09 image): exactly ONE green blackboard with an abstract schematic of rectangles and arrows in white and yellow chalk, made purely of shapes and lines; on the east wall two tall windows standing close together, separated by a narrow wall pillar about one third of one window's width, with a window sill; along the west wall a long laboratory bench with brown wooden drawers. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background the two tall dark windows with night city lights. CHARACTER: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket on his left side, sleeves rolled to the elbows; black trousers. SHOT: close-up of Marek alone from the chest up, three-quarter view, looking frame-LEFT and slightly up at the blackboard; eyebrows slightly drawn together; mouth closed, lips together, the whole mouth clearly visible; his right hand with the white chalk lowered below the bottom edge of the frame. BACKGROUND DETAIL: behind him the two tall night windows stand close together; the wall pillar between them is narrow, about one third of one window's width (at the top edge of the frame about 180 px of pillar against window openings about 550 px wide), the same proportion as in the attached accepted frame UJ8-10 and in M09; both windows, the pillar and the sill are softly and evenly out of focus with one continuous depth blur. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; five fingers on each visible hand; upright posture; sides given as frame-left / frame-right; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, second person, shoulder in foreground, bowing, open mouth, wide wall pillar, broad wall between the windows, single window, third window, sharp window bars, sharp sill, patch of sharp focus, halo around the hair, visible mask edge, patch seam, overhead fluorescent light, modern computer, smartphone, tie, glasses
```

**(f) Attach (raw URLs)** — source matrix of block 4: B1 result (not in the repository, so M09) + two Marek images. Added: the package-01 file (base of the edit) and the accepted UJ8-10 (pillar proportion).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_3_4_lewo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-04_start.png (base; Marek is TRUE, the pillar is the error)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-10_start.png (ACCEPTED; pillar-to-window ratio ≈ 0.27)

**(g) Self-check before handing over**

- [ ] Measure at y = 20: pillar width / window width between 0.27 and 0.36; write both values in the report.
- [ ] Compare with UJ8-10 side by side: same kind of wall, same pillar proportion, same window pattern.
- [ ] Zoom ×2 at hair, ear and shoulder: no halo, no sharp island in the background, one continuous blur (V-64).
- [ ] Diff against the package-01 file: 0 changed pixels outside the mask; 0 on Marek (V-63).
- [ ] K-17: Marek speaks; mouth closed, fully visible; mouth width ≥ 40 px after export (write the value).
- [ ] K-36 anchors: blackboard edge, sill line and outer window corners at the same positions as in package 01.
- [ ] Export 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-04_start_v2.png` + `.md` (RUN: 2 of 5).

---

### 3.3 UJ8-11 START — block 10, camera K4, close two-shot — REJECTED (FC P01-a) — pass 2 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-11_start.png (1672×941, SHA-256 `c73b1d429072397b00e7a9b9ce5acd251a3806255f6b3af188f8cbb3c7a7c536`). Register: WIDEO-E01-K-005.

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | The door leaf is about twice too wide. | FC: leaf x ≈ 855–1565 (≈ 710 px); top of the leaf to the handle ≈ 390 px, so the leaf is ≈ 1.8 m wide (crop `11door`). | UJ8-12, same door: leaf ≈ 260 px at ≈ 300 px from the top to the handle ≈ 0.9 m; brief §4.1 (one plain door). | V-31, V-33 (C), B-228 |
| E2 | Vera has a slight smile; the block's negative prompt has „smiling”, the card wants soft eyes and a neutral face. | FC note, Evaluator crops `11v`, `11m`. | block 10 | V-18 |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: handle on the right, hinges on the left, door closed; Vera left, Marek right; mouths closed; the missing end of the bench on the right is acceptable in this tight two-shot.

**(b) Exact fix**

- E1: the leaf becomes **half as wide (≈ 355 px, ≈ 0.9 m)** with the same height. The handle edge stays: right frame at x ≈ 1565 and the lever handle at x ≈ 1490 where they are now. The hinge edge with its frame moves from x ≈ 855 to **x ≈ 1210** (partly behind Marek's head), two hinges on that edge. The freed band **x ≈ 855–1210 becomes plain wall**, same colour, texture and lamp light as the wall left of the door.
- E2: Vera's mouth neutral: lips together in a straight, relaxed line, mouth corners level; eyes and gaze unchanged.
- Everything else unchanged; then export.

**(c) Method — local edit (two masks)**

- M1: the door, its frame and the freed band, x ≈ 840–1580, from the top edge down to the top of the chair backs and Marek's shoulders, with the border on the background side along Marek's hair and shoulders.
- M2: Vera's lips and mouth corners only, a box of about 80×40 px around the mouth (centre ≈ x 540, y 385).
- Protected: both faces outside M2, Marek's hair, both bodies, the window at the left, the chairs.

**(d) Positive prompt**

```text
EDIT SCOPE: work on the attached image E01_SC07_UJ8-11_start.png from package 01; repaint only the door with its frame plus the wall band next to it, and Vera's lips; keep every other pixel identical. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, late evening in an old university laboratory: warm desk lamps are the only light, the ceiling lights are switched off; the window is dark with distant night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette of beige, faded gold, olive and matte brown. CAMERA K4: standing at the blackboard with its back to the board, looking into the room toward the south wall with the closed wooden door; the window at the LEFT side of the frame. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, natural bare face; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket on his left side, sleeves rolled to the elbows. SHOT: close two-shot, straight on, of the two seated on plain wooden chairs facing the camera: Vera frame-LEFT looking frame-RIGHT at Marek with soft eyes and a calm, neutral mouth, lips together in a straight relaxed line with level corners; Marek frame-RIGHT looking at the blackboard just above the lens, neutral face, mouth closed. THE DOOR behind Marek: ONE single plain smooth dark-brown wooden door leaf about 0.9 m wide and about 2 m high, half of its earlier width, in a matching wooden frame; its right edge with the frame and the metal lever handle stays at the frame-RIGHT side (handle at about x 1490 of the base image); its left hinge edge with the frame stands at about x 1210 of the base image, partly behind Marek's head, with two hinges on that edge; the door is closed. The wall band between about x 855 and x 1210 of the base image is plain warm painted wall, the same colour, texture and lamp light as the wall to the left of the door. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; sides given as frame-left / frame-right; solid furniture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, smiling, smirk, raised mouth corners, double door, wide door, two door leaves, open door, handle on the left, hinges on the right, second door, door frame ghost, visible mask edge, patch seam, halo around the hair, overhead fluorescent light, tie, glasses
```

**(f) Attach (raw URLs)** — source matrix of block 10: B1 result (not in the repository, so M09) + Vera + Marek. Added: the package-01 file (base) and package-01 UJ8-12 (door width; its door is TRUE, the frame itself is rejected for other reasons).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-11_start.png (base)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-12_start.png (door width only)

**(g) Self-check before handing over**

- [ ] Door: leaf width ≈ 355 px (± 30) and width / (top-to-handle distance) ≈ 0.9 — the same ratio as UJ8-12 (≈ 260/300). One leaf, handle right, hinges left, closed.
- [ ] Freed wall band x ≈ 855–1210: same colour and light as the wall left of the door (sample both sides), no door-frame ghost (zoom ×3).
- [ ] Vera's mouth: lips together, corners level (zoom ×3); eyes unchanged.
- [ ] Diff: 0 changed pixels outside M1 + M2; 0 on both faces outside M2.
- [ ] K-17: nobody speaks in this shot; both mouths closed. K-36 anchors: window frame at the left, chair backs, handle position equal to package 01.
- [ ] Export 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-11_start_v2.png` + `.md` (RUN: 2 of 5).

---

### 3.4 UJ8-12 START — block 11, camera K1, Vera close-up — REJECTED (FC P01-a; weakest frame of node a) — pass 2 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-12_start.png (1672×941, SHA-256 `7afe329a5005f489423f4e5983372ae04b530da538470fadd12c46494f849d49`). Register: WIDEO-E01-K-006. Vera speaks in this shot (mouth window 1.51–4.02 s).

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | The cabinets of the west bench are cream-white. | x 775–1490, y 600–941 (about 40 % of the frame together with E2). | M09: brown wooden drawer cabinets with a light-grey worktop. | V-41, V-36 (C), B-228 |
| E2 | A microscope stands on the bench. | x ≈ 1230–1350, y ≈ 400–615. | brief §4.1 and M09: lamp and one pile of sheets only. | V-23, V-25 (C) |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: door (handle right, ≈ 0.9 m), blackboard at the right edge with both chalk sticks on the ledge, mouth closed, gaze frame-right, no halo.

**(b) Exact fix**

- E1: the cabinets x 775–1490, y 600–941 become **brown wooden drawer cabinets with small pulls and a light-grey worktop**, as in M09.
- E2: the microscope is removed; its place x ≈ 1230–1350, y ≈ 400–615 shows the bench worktop and the wall behind it. On the bench stay exactly one desk lamp and one pile of sheets.
- Everything else identical; then export.

**(c) Method — local edit (two masks)**

- M1: x ≈ 760–1505, y ≈ 590–941 (the whole cabinet run down to the bottom edge, with its shadows).
- M2: x ≈ 1215–1365, y ≈ 390–630 (the microscope with its shadow on the worktop).
- Protected: Vera, the lamp, the pile of sheets, the door, the blackboard.

**(d) Positive prompt**

```text
EDIT SCOPE: work on the attached image E01_SC07_UJ8-12_start.png from package 01; repaint only the bench cabinets in the lower part of the background and the spot on the bench worktop where the instrument stood; keep Vera and every other pixel identical. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, late evening in an old university laboratory: warm desk lamps are the only light, the ceiling lights are switched off; colour grade slightly warm-desaturated, a faded warm-neutral palette of beige, faded gold, olive and matte brown; period furniture and objects of that time. CAMERA K1: in the corner by the windows next to the RIGHT end of the blackboard, looking diagonally back into the room; the blackboard runs along the RIGHT edge of the frame with exactly ONE white and ONE yellow chalk stick on its ledge; in the background the long laboratory bench along the west wall and the wall with the closed wooden door, lever handle on the RIGHT side of the leaf. CHARACTER: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, natural bare face; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline. SHOT: close-up of Vera alone, head and shoulders, seated, three-quarter view, looking frame-RIGHT at Marek who is off-frame; quiet, serious face; mouth closed, lips together, the whole mouth clearly visible. THE BENCH behind her: one continuous run of brown wooden drawer cabinets with small metal pulls under a light-grey worktop, the same wood and drawers as in M09, reaching down to the bottom edge of the frame; on the worktop exactly ONE desk lamp and exactly ONE loose pile of blank paper sheets, with plain worktop and plain wall between them; the whole bench softly out of focus. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; upright posture; sides given as frame-left / frame-right; solid furniture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, second person, bowing, open mouth, white cabinets, cream cabinets, painted cabinets, modern laboratory furniture, microscope, scientific instrument, beakers, flasks, laboratory glassware, extra lamp, second pile of papers, visible mask edge, patch seam, halo, overhead fluorescent light, modern computer, smartphone, make-up, jewellery
```

**(f) Attach (raw URLs)** — source matrix of block 11: B1 result (not in the repository, so M09) + two Vera images. Added: the package-01 file (base).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg (brown drawer cabinets, grey worktop)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-12_start.png (base)

**(g) Self-check before handing over**

- [ ] Cabinets x 775–1490, y 600–941: brown wood with drawers and pulls, light-grey worktop, compared with M09 side by side.
- [ ] Bench objects: exactly 1 lamp + 1 pile of sheets; no instrument; spot x ≈ 1230–1350, y ≈ 400–615 clean at ×3.
- [ ] Diff: 0 changed pixels outside M1 + M2; 0 on Vera.
- [ ] K-17: Vera speaks; mouth closed, fully visible, width ≥ 40 px after export (write the value).
- [ ] K-36 anchors: door handle, blackboard edge, bench end at the same positions as in package 01.
- [ ] Export 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-12_start_v2.png` + `.md` (RUN: 2 of 5).

---

### 3.5 UJ8-20 START — block 19, camera KA, wide kitchen — REJECTED (FC P01-b) — pass 2 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-20_start.png (1672×941, SHA-256 `bf0cdd7aca6b95a9fb298abdc9222e2a1bfd7fdd63dbc3aa75b2d415e1f24579`). Register: WIDEO-E01-K-007.

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | Marek is not reading the sheets: his head is turned toward frame-left and his eyelids are lowered onto the table top. | FC crop `c20_eyes`; Evaluator crop `20_meyes` (eyes x ≈ 1245–1305, y ≈ 395–415). The sheets are at frame-right, x ≈ 1295–1370, y ≈ 455–540. | Card and block 19: „Marek czyta kartki” (reads the sheets). | V-20, V-51 (C) |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: exactly 3 sheets in Marek's left hand, right hand on the table (V-57, B-229), Vera's spoon in her right hand, mouths closed, hallway door closed, high chair empty, 2 people.

**(b) Exact fix**

- E1: change **only Marek's head and eyes**: the head tilts slightly down and turns toward frame-right; the eyes look down at the 3 sheets in his left hand (gaze line ends inside x ≈ 1295–1370, y ≈ 455–540). Face identity, hair, mouth closed.
- Everything else identical; then export.

**(c) Method — local edit**

- Mask: Marek's head from the crown to the chin plus the neck and about 10 px of background around it (about x 1215–1335, y 320–450 of the package-01 file).
- Protected: shirt and collar below the neck, both hands, the sheets, the table, Vera.

**(d) Positive prompt**

```text
EDIT SCOPE: work on the attached image E01_SC07_UJ8-20_start.png from package 01; repaint only Marek's head and eyes; keep every other pixel identical. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded); period household objects of that time. THE KITCHEN (small, lived-in apartment kitchen, the attached M10 image mirrored left-to-right; layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat, then an empty open doorway into a small hallway whose far door is CLOSED, a light switch beside the doorway, then a dresser; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs. CAMERA KA: wide view of the whole kitchen, the stove fully in frame at the left, the space near the camera clear. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): angular face, pale blue-grey eyes, shoulder-length light-blond hair loosely pinned back, a navy, almost black long-sleeve top, dark-graphite trousers, black flats. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, short dark-brown slightly tousled hair, clean-shaven, a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows, black trousers. SHOT: wide shot of the kitchen. Vera stands frame-LEFT at the stove, side-on, stirring the pot with exactly ONE wooden spoon in her RIGHT hand. Marek sits frame-RIGHT on the back chair of the round table, in front of the dresser, body toward the camera, reading: his head tilts slightly down and turns toward frame-RIGHT, his eyes look down at the exactly THREE loose blank sheets held in his LEFT hand at the frame-right side of his body; his right hand rests flat on the table. The child's high chair against the back wall is EMPTY. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; mouths closed, lips together; five fingers on each visible hand; upright posture; sides given as frame-left / frame-right; solid furniture; papers show plain unmarked texture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, closed eyes, eyes looking at the table, head turned to the left, looking at Vera, looking at the camera, child, toys, readable text on papers, fourth sheet, visible mask edge, halo around the head
```

**(f) Attach (raw URLs)** — source matrix of block 19: B2 result (not in the repository; attach your own B2 or the M10 image mirrored) + Vera + Marek. Added: the package-01 file (base).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg (mirror left-to-right; B2 substitute)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-20_start.png (base)

**(g) Self-check before handing over**

- [ ] Zoom ×3 on Marek's eyes: irises point down-right; the line from the eyes ends on the sheets (x ≈ 1295–1370, y ≈ 455–540); eyes open.
- [ ] Same face as `DABROWSKI_P2_41_glowny`; mouth closed (K-17: he does not speak in UJ8-20).
- [ ] K-38: exactly 3 sheets in the LEFT hand, right hand on the table, wrist joined to the right arm.
- [ ] Diff: 0 changed pixels outside the head mask.
- [ ] K-36 anchors: doorway edges, dresser corner, table edge at the same positions as in package 01 (UJ8-24 shares this grid).
- [ ] Export 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-20_start_v2.png` + `.md` (RUN: 2 of 5).

---

### 3.6 UJ8-23 START — block 22, camera KA closer — REJECTED (FC P01-b; the Evaluator had CLEAR, FC overrules) — pass 2 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_start.png (1672×941, SHA-256 `20eb07c38c2fdb0d81f9de909844fdf34d9bd78c024d075e1f40b6b5c0ec0ab2`). Register: WIDEO-E01-K-008. Marek speaks (mouth window 1.51–3.59 s); card: „plan średnio-ogólny, ciaśniejszy niż UJ8-20 … usta małe”.

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | The frame is far too wide: only ≈ 1.15× tighter than UJ8-20. The cut to UJ8-24 would look almost identical. | Vera's height 695 px against 602 px in UJ8-20; the doorway 230 px against 187 px. | Card: medium-wide, tighter than UJ8-20. B-227 names exactly this frame („too wide”). | B-227, V-49, V-50, V-55 / K-36 |
| E2 | Marek's mouth is ≈ 18 px wide. | FC crop `c23_mouth`. | K-17 / V-17. FC raised DECISION_REQUIRED (40 px unreachable in this two-shot); **decided by the owner (ECHO-226): threshold ≈ 29 px after export** for this two-person shot with a „small mouth” card. | K-17, V-17 |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: Marek with 3 sheets in his LEFT hand, right hand on the table, eyes on the sheets, brown eyes (V-57, B-229, V-20); the chair under him complete (V-05); Vera's spoon in her RIGHT hand (V-22); doorway empty, hallway door closed, high chair empty (V-29, V-32).

**(b) Exact fix**

- E1: a **new START** with camera KA moved closer: the picture equals the area **x 140–1440, y 110–841** of the package-01 file (FC mock `mock23`): Vera at the frame-left edge, the ceiling lamp and the front edge of the rug outside the frame. People and furniture become ≈ 1.29× larger than in package 01, i.e. ≈ 1.5× tighter than UJ8-20.
- E2: with this framing the mouth reaches ≈ 29 px after export (FC P01-b), which is the threshold set by the owner for this shot (ECHO-226). Turn Marek's face toward the camera enough that his whole mouth is visible; measure and report the mouth width.
- Keep all TRUE points.

**(c) Method — full regeneration** (V-63: never crop or upscale the package-01 PNG and deliver it as the new frame). Inputs in (f). The package-01 file is attached only as the framing guide (the crop above) and for the TRUE poses.

**(d) Positive prompt**

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded); period household objects of that time. THE KITCHEN (small, lived-in apartment kitchen, the attached M10 image mirrored left-to-right; the same kitchen as in the attached frames UJ8-20 and UJ8-24): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat, then an empty open doorway into a small hallway whose far door is CLOSED, a light switch beside the doorway, then a dresser; at the RIGHT a round table with exactly THREE chairs; on the table a plate on a placemat and a mug with cutlery, as in the attached frame UJ8-24. CAMERA KA, CLOSER: the same direction and height as the wide KA view of the attached frame UJ8-20, moved forward into the kitchen, so that the picture shows exactly the area x 140 to 1440 and y 110 to 841 of the attached frame UJ8-23 of package 01: a medium-wide shot of the round table, the back chair, the doorway and the dresser, with Vera at the stove at the LEFT edge of the frame; the ceiling lamp and the front edge of the rug lie outside the frame. People and furniture appear about one and a half times larger than in UJ8-20. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket on his left side, sleeves rolled to the elbows; black trousers; dark-grey shoes. Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): angular face, high cheekbones, pale blue-grey eyes, shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline; dark-graphite straight trousers; black flats. SHOT (START FRAME): Marek sits on the back chair of the table, in front of the dresser, body toward the camera, reading exactly THREE loose blank sheets held in his LEFT hand, his right hand resting flat on the table, his eyes on the sheets; his face is turned toward the camera so that his whole mouth is clearly visible and as large as this framing allows; mouth closed, lips together. The back chair under him is complete: seat, backrest and four legs on the floor. Vera stands at the stove at the frame-LEFT edge, side-on, stirring with exactly ONE wooden spoon in her RIGHT hand, mouth closed. The doorway is empty and the far hallway door is closed; the child's high chair, where it appears in the frame, is empty. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; five fingers on each visible hand; upright posture; sides given as frame-left / frame-right; solid furniture; papers show plain unmarked texture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wide shot, whole kitchen, ceiling lamp in frame, full rug, same framing as UJ8-20, over-the-shoulder shot, shoulder in foreground, mouth hidden by the sheets, face turned away, fourth sheet, sheets in the right hand, person passing through the table, open hallway door, child, upscaled image, blurry upscale
```

**(f) Attach (raw URLs)** — source matrix of block 22: B2 result (not in the repository; your own B2 or the M10 image mirrored) + Marek + Vera. Added: package-01 UJ8-23 START (framing guide and TRUE poses only), UJ8-20 (KA camera direction and anchors; its Marek gaze is the error of that frame), UJ8-24 (table props).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg (mirror left-to-right; B2 substitute)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_start.png (framing guide x 140–1440, y 110–841; poses)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-20_start.png (KA anchors)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png (plate, placemat, mug with cutlery)

**(g) Self-check before handing over**

- [ ] Scale: measure Vera's height and the doorway width; both ≥ 1.45× the UJ8-20 values (602 px and 187 px at 1672 width, i.e. ≥ 873 px tall-equivalent or Vera cut by the frame, doorway ≥ 271 px at 1672 width / ≥ 311 px at 1920 width).
- [ ] Lamp and front rug edge outside the frame; Vera at the left edge.
- [ ] K-36 anchors: doorway edges, dresser corner and table edge keep the KA vanishing directions of UJ8-20 (same camera direction, closer).
- [ ] K-17 (ECHO-226, two-person shot, card „usta małe”): Marek speaks; mouth closed and fully visible; mouth width **≥ about 29 px** at 1920×1080 (write the value). Below that = FAIL.
- [ ] K-38: exactly 3 sheets in the LEFT hand, right hand flat on the table; Vera's spoon in the RIGHT hand.
- [ ] The chair under Marek complete (4 legs countable at ×2); 2 people; no text.
- [ ] 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-23_start_v2.png` + `.md` (RUN: 2 of 5).

---

### 3.7 UJ8-23 KONIEC — block 22 end frame — REJECTED (FC P01-b; weakest frame of node b) — pass 2 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_koniec.png (1672×941, SHA-256 `ad9dced1136c45edb5ec1eb5d4e1c2ff08329817432f5bfef823418112c2221d`). Register: WIDEO-E01-K-009.

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | Mask traces under the table where Marek was removed: a semi-transparent „ghost” leg and a blurred smear. | FC crop `c23k_under`: ghost leg at x ≈ 1160, smear x ≈ 1280–1325, y ≈ 655–735. Evaluator: dark trouser remnant x ≈ 1160–1205, y ≈ 660–675; ghost leg x ≈ 1160–1170, y ≈ 675–755; blurred chair leg x ≈ 1300–1320, y ≈ 650–730. | START: clean floor and solid furniture. | V-03, V-62 (C), B-190, B-234 |
| E2 | The seat of the back chair is incomplete. | FC crop `c23k_under`. | a complete chair (seat, backrest, 4 legs). | V-05, V-62, B-234 |
| E3 | The back chair still stands pushed in; the card wants it pushed back toward the dresser. | Its legs are at the same places as in START (x ≈ 1205–1215 and 1305–1320). | Card §3 and block 22: „krzesło odsunięte ku kredensowi”. | V-25 (C), V-58 |
| E4 | The end frame must be a controlled derivative of the (new) START. | START is rejected (3.6), so this END must be redone from the new START. | K-39, B-230 | V-54, V-58, B-230 |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: Marek gone, doorway empty, 3 sheets on the table, Vera unchanged.

**(b) Exact fix**

- Start from the exact bytes of the new `E01_SC07_UJ8-23_start_v2.png`. Allowed changes, nothing else: Marek removed; the 3 sheets lie on the table next to the plate; the back chair complete (seat, backrest, 4 legs on the floor), sharp and empty, **pushed back from the table toward the dresser by about half a seat width**; under the table clean floor with the four table legs and the table's soft shadow.
- Vera, the stove, the doorway, the dresser, all other props and the light identical to START v2.

**(c) Method — full regeneration of the changed area as a derivative of START v2**

- Base = START v2 (frozen). Mask = the whole area of Marek, his chair and everything under and around the table down to the floor, up to natural boundaries (table edge, dresser front, floor boards). Outside the mask: START v2 pixels, 0 changes.
- Write the list of allowed changes and the mask area in the report (K-39). If any ghost or semi-transparent shape appears, redo the masked area with a different mask geometry, never patch on the patch.
- Make it right after START v2; its continuity check waits until START v2 is accepted.

**(d) Positive prompt**

```text
EDIT SCOPE: work on your new image E01_SC07_UJ8-23_start_v2.png; keep the camera, framing, light and every pixel outside the area of Marek, the back chair and the floor under the table identical, and repaint that area. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached START frame. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: the same warm homely light and daylight as in the attached START frame. THE KITCHEN: the same kitchen, camera and framing as in the attached START frame: the stove with its pot at the frame-LEFT edge, the empty open doorway with the closed far hallway door, the dresser, the round table with a plate on a placemat and a mug with cutlery. CHARACTER: Vera, the same woman as in the attached START frame, in the same pose: standing at the stove at the frame-LEFT edge, side-on, stirring with exactly ONE wooden spoon in her RIGHT hand, mouth closed. SHOT (END FRAME): Marek has left the kitchen. Exactly THREE loose blank sheets lie on the table next to the plate. The back chair of the table stands complete, sharp and empty, with its seat, backrest and four legs standing on the floor, pushed back from the table toward the dresser by about half a seat width. Under the table the floor shows clean wooden boards, the four table legs and the soft shadow of the table top. The doorway is empty. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; solid furniture with crisp outlines; papers show plain unmarked texture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, Marek, man, legs under the table, trouser remnant, ghost leg, semi-transparent leg, translucent furniture, blurred smear, smudge on the floor, chair missing its seat, chair with three legs, chair pushed in, chair floating, person in the doorway, open hallway door, child, visible mask edge, patch seam, halo
```

**(f) Attach (raw URLs)** — source matrix of block 22 (END): the START result + B2 + Marek + Vera. The START result is your own `E01_SC07_UJ8-23_start_v2.png`; this frame inherits its status (WAIT until START v2 is accepted).

- your `E01_SC07_UJ8-23_start_v2.png` (base; once committed: `media/grafika_wyniki/E01_sc7_sc8/paczka_02_do_weryfikacji/E01_SC07_UJ8-23_start_v2.png` with the prefix rule)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg (mirror; B2 substitute)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg (block matrix; used only to check that Marek is absent)

**(g) Self-check before handing over**

- [ ] Zoom ×3 under the table (the whole area between the table legs and the floor): continuous floor boards, no translucent or blurred shape, no dark remnant.
- [ ] Back chair: seat, backrest and 4 legs countable; its legs moved toward the dresser by ≈ half a seat width compared with START v2 (write the pixel shift).
- [ ] Exactly 3 sheets on the table, plate and mug unchanged; doorway empty; 1 person.
- [ ] Diff START v2 → KONIEC v2: changes only inside the mask; 0 on Vera, stove, doorway, dresser (V-58, K-39).
- [ ] K-36 anchors identical to START v2 (same camera).
- [ ] 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-23_koniec_v2.png` + `.md` (RUN: 2 of 5).

---

### 3.8 UJ8-24 START — block 23 start frame, camera KA wide — REJECTED (FC P01-b) — pass 2 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png (1672×941, SHA-256 `c1a80f4fcf1ac4bf713e5761f1c110271f2f51ce7be7bd38e6e03d5d14d6dd99`). Register: WIDEO-E01-K-010. The END frame of UJ8-24 (with Aga) stays ON HOLD (D2: approved child reference image).

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | The back chair has a backrest but no seat and no legs. | FC crop `c24_chair`: backrest above the table at x ≈ 1200–1276 (y ≈ 470–557); under the table only floor and table legs (Evaluator crops `24_under3`, `2024_under`). | a complete chair (block 23, card §3). | V-05, V-36 (C) |
| E2 | The chair stands pushed in. | Same position as in UJ8-20. | Card §3, column UJ8-24: „odsunięte, puste”; must match the corrected UJ8-23 KONIEC. | V-25, V-58 (C) |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: Vera with the spoon in her right hand, doorway empty, hallway door closed, 3 sheets, plate on placemat, mug with cutlery, empty high chair; shares the grid with UJ8-20.

**(b) Exact fix**

- E1 + E2: paint the **complete, empty back chair** (backrest, seat, 4 legs on the floor) **pushed back from the table toward the dresser by about half a seat width** — the same room position as in the corrected UJ8-23 KONIEC v2. Its seat and front legs show below the table edge and between the table and the dresser.
- Everything else identical; then export.

**(c) Method — local edit**

- Mask: the whole chair zone, about x 1180–1300, y 450–770 of the package-01 file (backrest, the area between the table and the dresser, the area under the table down to the floor, with the chair's shadow).
- Protected: the table top with the sheets, plate and mug, the dresser front, the table legs.
- Do this after UJ8-23 KONIEC v2 exists, and match its chair position.

**(d) Positive prompt**

```text
EDIT SCOPE: work on the attached image E01_SC07_UJ8-24_start.png from package 01; repaint only the back chair of the round table and the floor around it; keep every other pixel identical. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette. THE KITCHEN (the attached M10 image mirrored left-to-right; the same kitchen as in the attached package-01 image): the stove with exactly ONE pot and a kettle at the LEFT, the lid on the counter; the refrigerator; on the back wall the empty child's high chair with a green seat, the empty open doorway with the closed far hallway door and a light switch beside it, the dresser; the window with a net curtain and the sink on the right wall; the rug; at the RIGHT the round table with exactly THREE chairs. CAMERA KA: wide view of the whole kitchen, the stove fully in frame at the left, the space near the camera clear. CHARACTER: Vera, a woman of about 35 (the same woman as in the attached Vera image, same face), light-blond hair loosely pinned back, a navy, almost black long-sleeve top, dark-graphite trousers, black flats. SHOT (START FRAME): wide shot of the kitchen: Vera stands frame-LEFT at the stove stirring with exactly ONE wooden spoon in her RIGHT hand, mouth closed. The back chair of the round table, in front of the dresser, stands complete and empty, with its backrest, seat and four legs standing on the floor, pushed back from the table toward the dresser by about half a seat width, in the same room position as in the corrected UJ8-23 END frame; its seat and front legs show below the table edge. On the table exactly THREE loose blank sheets, a plate on a placemat and a mug with cutlery. The doorway is empty; the child's high chair is empty; Vera is the only person in the kitchen. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; five fingers on each visible hand; solid furniture with crisp outlines; papers show plain unmarked texture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, chair missing its seat, floating backrest, chair without legs, chair pushed in, translucent chair, ghost leg, child, child touching the stove, child climbing the high chair, visible mask edge, patch seam
```

**(f) Attach (raw URLs)** — source matrix of block 23 (start): B2 result (not in the repository; your own B2 or M10 mirrored) + Vera. Added: the package-01 file (base) and your UJ8-23 KONIEC v2 (chair position).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg (mirror; B2 substitute)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png (base)
- your `E01_SC07_UJ8-23_koniec_v2.png` (chair position; this frame inherits its status)

**(g) Self-check before handing over**

- [ ] Chair: backrest, seat and 4 legs on the floor countable at ×2; empty; between the table and the dresser.
- [ ] Chair position equals UJ8-23 KONIEC v2 relative to table and dresser (pushed back ≈ half a seat width).
- [ ] Diff: 0 changed pixels outside the chair mask; table props unchanged.
- [ ] K-36 anchors: doorway, dresser corner, table edge at the same positions as in package 01 and UJ8-20.
- [ ] K-17: nobody speaks; Vera's mouth closed. 1 person.
- [ ] Export 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-24_start_v2.png` + `.md` (RUN: 2 of 5).

---

### 3.9 UJ9-02 START — block 31, medium shot of the duty officer — REJECTED (FC P01-d) — pass 3 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-02_start.png (1672×941, SHA-256 `ad6d1a167fb4d5907561deea7892c917bfa4bfc5ae5e1279917f3507a24c985e`). Register: WIDEO-E01-K-002 (updated). She speaks later in the shot (mouth window 1.50–5.03 s). Not a phone shot: D6 does not apply. Orchestrator ruling (ECHO-219): framing per card and brief, her own empty chair and her own desk visible.

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | An empty chair back without an operator remains in front of a seated operator at the left edge. | x ≈ 37–130, y ≈ 607–637 (FC crop `c02_left` ×3). | Card: only the duty officer's own chair may be empty. | V-42, V-59, B-231 |
| E2 | Patch trace: horizontal stripes in a dark „monitor” and a stepped edge of an operator's shoulder. | stripes x ≈ 640–745, y ≈ 550–612; stepped shoulder x ≈ 720–745 (FC crop `c02_patch` ×4). FC repaint zone: x ≈ 620–800, y ≈ 530–630. | clean monitor back, continuous shoulder line | V-03, V-62, B-234 |
| E3 | Operators face in two directions: the red-haired woman, the blonde woman and the man in a jacket sit facing the camera; the bald operator, the operator with a headset and the grey-haired operator sit with their backs to the camera, with their monitors at the back wall. | FC finding F1. | All rows face the wall screen (front wall), i.e. toward the camera in this shot. | V-36, G-09 |
| E4 | The empty chair (x ≈ 860–1220) stands at the grey-haired operator's workstation; the duty officer's own desk is not visible. | FC finding F2, crop `c02_desk` ×2. | Card / K-002: she stands at **her own** desk next to **her own** empty chair. | K-002, B-231, V-51 |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: face, high ponytail, cream-white blouse, mouth closed, gaze frame-left (crop `face` ×3); back-wall interior window; no glass doors.

**(b) Exact fix**

- E3: **every operator faces the camera** (all desks face the wall screen behind the camera); the camera sees the plain backs of their monitors.
- E4: right in front of her empty chair, a piece of **her own desk with her own monitor**; the grey-haired operator sits at **another** desk.
- E1: every background chair carries a seated, working operator; nothing remains of the chair back at x ≈ 37–130.
- E2: the area x ≈ 620–800, y ≈ 530–630 shows a clean monitor back and a continuous shoulder line.
- Deliver at 1920×1080.

**(c) Method — full regeneration** (two passes of masked patches already left traces here: B-234). Inputs in (f). The package-01 file is attached only for the duty officer's face, expression and the back-wall window.

**(d) Positive prompt**

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames; the woman and the room are painted in one single consistent style and light, as one scene. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: present day, Warsaw, late afternoon in a large power-grid dispatch control room, the same room as in the attached full-room board REF_sala_pelna_FINAL: cool working light of the room plus warm streaks of afternoon sunlight coming from the frame-LEFT side; the same warm sunlight touches the duty officer's left cheek, hair, collar and shoulder and casts her soft shadow on the desk side, so she shares the light of the room. LOCATION: the last row of desks by the back wall of the room. Background: the back wall from the attached image M02_PSE_SALA_PL_widok_S_v5, light-grey wall panels and ONE long interior window made of exactly TWO glass panes split by ONE vertical mullion, softly out of focus; this part of the back wall is a closed wall with that interior window, and the glass doors of the room lie outside the frame. CAMERA: static, at standing eye level, in front of the last row, looking toward the back wall. All desks of the room face the front wall with the wall screen, which lies behind the camera, so every seated operator faces the camera and the camera sees the plain dark backs of their monitors. CHARACTER: the duty officer, a woman of about 30 (the same woman as in the attached duty-officer images, same face): pleasant, attentive face, small nose, dark eyes, soft eyebrows; long dark-brown hair in a HIGH ponytail with a few strands at the face; a cream-white collared blouse; dark high-waisted trousers; black flats; both hands empty. SHOT: medium-wide shot from mid-thigh up, the duty officer alone in the foreground at her own desk in the last row. She stands in the right-centre of the frame, her body between about 55 percent and 80 percent of the frame width, body three-quarter toward the camera, head and eyes turned frame-LEFT toward the front of the room; arms hanging relaxed along her sides; calm, attentive face; mouth closed, lips together, the whole mouth clearly visible. Directly frame-LEFT of her, within arm's reach, stands HER OWN EMPTY black swivel office chair with a five-star base, turned slightly away from the desk as if she has just stood up. Right in front of that chair, in the lower-left part of the frame, the near edge of HER OWN desk with HER OWN monitor (its plain dark back toward the camera), a keyboard with blank keys and one black desk telephone with its handset resting on the cradle. BACKGROUND PEOPLE: along the rest of the last row and the row in front of it, in the left half of the frame, exactly SIX seated operators, each at his or her own desk with its own monitor, each on his or her own chair, all facing the camera, hands on the keyboard or mouse, eyes on their monitors, softly out of focus; every chair in the background carries its seated operator; the grey-haired operator sits at his own desk, a separate workstation from the duty officer's desk. The operators are adults of mixed ages in grey, beige or olive sweaters and white shirts; the men have grey or dark hair, the women have short hair or loose shoulder-length hair. At the frame-LEFT edge a seated operator works at a complete desk with a clean, straight monitor back. RULES: EXACTLY ONE person in the foreground plus the six seated background operators, each person appearing ONCE; the space near the camera is clear; five fingers on each visible hand, two arms, two hands; upright posture; sides given as frame-left / frame-right; solid furniture; every surface, screen, key and paper shows plain unmarked texture or soft blurred shapes; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, brand name on monitors, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, glass door, handset in hand, phone in hand, raised hand, wall telephone, wall-mounted phone, empty chair in the background, empty chair back, empty office chair without operator, unoccupied desk in the background, operator with his back to the camera, operators facing the back wall, monitors at the back wall, standing person in the background, second woman with a ponytail, woman with a bun, man in a light-blue shirt, horizontal stripes on a monitor, stepped shoulder outline, patch seam, visible mask edge, tight close-up, figure cut by the frame edge, pasted-in look, cut-out outline, flat frontal lighting, mismatched lighting, sharp background
```

**(f) Attach (raw URLs)** — source matrix of block 31: widok_S_v5 + DYZURNA_30_glowny + DYZURNA_30_3_4_lewo. Added: the full-room board (ECHO-225, base of every scene-8 shot with desks) and the package-01 file (face, expression and back-wall window only).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M02_PSE_SALA_PL_widok_S_v5.jpg (back wall; glass doors out of frame)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg (room, desks, operators; accepted base, ECHO-225)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DYZURNA_30_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DYZURNA_30_3_4_lewo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-02_start.png (face, expression, back-wall window ONLY)

**(g) Self-check before handing over**

- [ ] Her own empty black swivel chair directly frame-left of her; her own desk edge with her monitor, blank keyboard and desk phone (handset on the cradle) in front of that chair.
- [ ] K-40 seat census: list every visible seat; each has a seated, working operator except her own chair; exactly 6 background operators, all facing the camera, nobody standing; nothing at x ≈ 37–130 that looks like an empty chair back.
- [ ] Zoom ×4 on all monitor backs and shoulder outlines: no stripes, no stepped edges, no seams.
- [ ] Monitor frames and keyboards: no logos or letters (zoom ×3; the LG logo of UJ9-04 is the warning case, B-187).
- [ ] Background faces: nobody resembles Marta (low bun, graphite zip jacket), Tomek (light-blue shirt, short brown tousled hair) or the duty officer herself.
- [ ] K-17: she speaks later; mouth closed, fully visible, width ≥ 40 px at 1920×1080 (write the value).
- [ ] K-36 anchors: interior window mullion, back-wall panel joints and her desk edge consistent with widok_S_v5 and the room board.
- [ ] Light: warm sun from frame-left also on her hair and shoulder; no cut-out edge (zoom ×2).
- [ ] 1920×1080 RGB.

**(h) Output:** `E01_SC08_UJ9-02_start_v3.png` + `.md` (RUN: 3 of 5).

---

### 3.10 UJ9-16 START — block 44, insert of the closed cabinet — REJECTED (FC P01-d; the Evaluator had CLEAR, FC overrules) — pass 2 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-16_start.png (1920×1080, SHA-256 `7fba9c5a811648f296dbe3a8bd885d0012bb8af8267e23502ea24b881b79e091`). Register: WIDEO-E01-K-018. Not a phone shot: D6 does not apply.

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | The cabinet is seen from the wrong side (from its LEFT), so the eye line from UJ9-15 to UJ9-16 reverses. | Left side panel visible (FC crop `c16_side` ×2, x ≈ 330–460); right side panel absent (crop `c16_topR` ×3); the top edge falls toward the right, from y ≈ 45 at x ≈ 440 to y ≈ 135 at x ≈ 1410. | Block 44 and card: camera „from the direction of Marta's desk”; Marta sits in the right half of the room by the windows and in UJ9-15 looks to the LEFT. The Evaluator checked only the order plant – cabinet – screen, which is the same from both sides. | V-51, V-55 / K-36, B-227 |

TRUE, keep: two vertical handles (crop `c16_handles`), the box on top (`c16_box`), the plain plate (`c16_plate`), the cabinet model of S2-H; both doors closed; no folder, people or text; plant at the left, green map at the right; already 1920×1080.

**(b) Exact fix**

- The same cabinet seen from its **front-RIGHT**, from the eye height of a seated person, slightly from below: a **narrow strip of the right side panel** visible, the left side panel hidden; the **top edge slopes gently down toward frame-left**; the plant at frame-left; the soft edge of the green map at the right edge.

**(c) Method — full regeneration** (the camera changes). The package-01 file is attached only for the cabinet details (handles, box, plate).

**(d) Positive prompt**

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows on the right side of the room. THE OBJECT: the grey metal TWO-DOOR cabinet of this room, the same cabinet as in the attached frame S2-H and in the attached package-01 image: two vertical handles side by side in the middle, a small box on top, a plain smooth metal plate; both doors fully CLOSED and flush; it stands against the front wall of the dispatch room, to the left of the large wall screen, with a potted plant on its left, as in the attached room images. CAMERA: static, at the eye height of a seated person, placed at the front-RIGHT of the cabinet, in the direction of Marta's desk in the right half of the room, looking slightly up at the cabinet. The front of the cabinet faces the camera at a slight angle; a narrow strip of the cabinet's RIGHT side panel is visible along its right edge, and the left side panel stays hidden behind the front; the top edge of the cabinet slopes gently down toward frame-LEFT. SHOT: close shot of the cabinet filling the centre of the frame; the potted plant at frame-LEFT; along the frame-RIGHT edge a soft, out-of-focus strip of the calm GREEN map on the wall screen. A quiet, empty corner of the room; the cabinet surfaces are plain grey metal. RULES: the picture holds only the cabinet, the plant, the wall and the edge of the wall screen; solid furniture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, label, sticker, warning sign, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, people, person, hands, shadows of people, open cabinet door, door ajar, yellow folder, folder, left side panel of the cabinet, view from the left, top edge falling to the right, high angle, wall telephone, wall-mounted phone, red map, orange map, second cabinet, different cabinet model, single-door cabinet
```

**(f) Attach (raw URLs)** — source matrix of block 44: M02 main v6 (cabinet) + S2-H frame 3.5 s. Added: the room board (ECHO-225) and the package-01 file (cabinet details only).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M02_PSE_SALA_PL_glowny_v6.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/scena2/wideo/S2-H_klatka_3.5s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg (position of the cabinet in the room; ECHO-225)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-16_start.png (handles, box, plate ONLY; its camera side is the error)

**(g) Self-check before handing over**

- [ ] Right side panel: a narrow strip visible; left side panel: hidden.
- [ ] Top edge: the left end is lower than the right end (write both y values); gentle slope.
- [ ] K-36 anchors: cabinet top corners, handle pair, map edge consistent with a camera at the front-right; plant left, map right; compare with Marta's gaze direction in UJ9-15 (left and up).
- [ ] Two handles, box on top, plain plate, both doors closed and flush (zoom ×3 on the door gap); same model as S2-H.
- [ ] No people, no text (zoom ×3 on the plate and the box).
- [ ] 1920×1080 RGB.

**(h) Output:** `E01_SC08_UJ9-16_start_v2.png` + `.md` (RUN: 2 of 5).

---

## 4. ON HOLD — do not generate until the orchestrator releases them

**Do not generate, edit or export these frames now. The orchestrator will release them.** Their errors are described here so that the fix is ready the moment they are released. The owner decided D2 and D6 on 2026-12-09:

- **D2 (ECHO-223) — UJ8-25, UJ8-29: waiting for the approved child reference image; the orchestrator will release them.** Small Aga looks like a young child whose look fits her approved voice; her face is visible; her age is never written as a number. The prompts below are ready; when released, attach the approved reference image of small Aga (its look overrides the hair and clothing in the prompt).
- **D6 (ECHO-224) — UJ9-04, UJ9-05, UJ9-06, UJ9-07, UJ9-10: HOLD — staging changes (desk phone at the empty neighbouring workstation, no wall phone); new card and prompts will follow.** Below are only the image errors that do not depend on the staging; each one says whether it stays valid. Already now every scene-8 negative prompt carries „wall telephone, wall-mounted phone”, and the base of every scene-8 shot with desks is the full-room board (ECHO-225): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg
- FC P01-d also confirms: UJ9-02 and UJ9-16 are **not** D6 frames (blocks 31 and 44); they are in section 3 and can be done now.

### 4.1 UJ8-25 START — block 24, camera KC, close two-shot Vera + Aga — REJECTED (FC P01-c) — ON HOLD (D2: waiting for the approved child reference image) — pass 2 of 5 when released

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-25_start.png (1672×941, SHA-256 `32922d534d13928dbb830c0dab76c65142db61c8074b8e6706c80fef085b5c08`). Register: WIDEO-E01-K-011. Aga speaks in this shot (mouth window 1.51–5.15 s).

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| H | Block 24 was HELD (D2); Aga's look was a working draft. | brief block 24 „WSTRZYMANE (mała Aga, decyzja D2)”. | V-53; now D2 decided, waiting for the approved child reference image. | V-53 |
| E1 | Aga's face shows a calm, closed-mouth smile, eyes at normal size, eyebrows at rest. | Aga x ≈ 1110–1360 (FC); Evaluator crop `25_aga_face` x ≈ 1120–1380, y ≈ 320–560. | Card „Emocja”: „Aga: przejęcie, oczy szeroko” (eager, eyes wide); block prompt „eyes wide, eyebrows raised”. | V-18, V-51 |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: Vera's spoon in her right hand above the pot (5 fingers), Vera as her reference, Aga's hands, mouths closed, 2 people, hallway door closed. Non-blocking FC note N1: the pot lid lies by the container here, by the refrigerator in UJ8-22/UJ8-30 — unify with UJ8-22/UJ8-30 only if the released fix touches the counter.

**(b) Exact fix (after release):** change **only Aga's face**: eyes wide open, eyebrows raised, a light breathless inhale, mouth closed with lips together, the whole mouth visible; her face matches the approved child reference image. Everything else unchanged; then export.

**(c) Method — local edit (after release):** mask Aga's face and hairline, about x 1110–1380, y 320–560; protected: Vera, Aga's hands and body, the stove and the pot.

**(d) Positive prompt (ready; use after release)**

```text
EDIT SCOPE: work on the attached image E01_SC07_UJ8-25_start.png from package 01; repaint only the small girl's face; keep every other pixel identical. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette. THE KITCHEN (the attached M10 image mirrored left-to-right): the electric stove with exactly ONE pot and a kettle, the lid on the counter, the refrigerator, a shelf and the kitchen wall in the background, the same anchors as in the attached accepted frame UJ8-22. CAMERA KC: from the table side looking toward the stove. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): pale blue-grey eyes, light-blond hair loosely pinned back with a few loose strands, a navy, almost black long-sleeve top. Aga, a young child with a child's proportions, the same girl as in the attached approved child reference image, same face: large dark eyes, straight dark eyebrows, a small straight nose, fair skin, short dark-brown hair, a plain pastel sweater. SHOT: close two-shot: Vera frame-LEFT at the stove, holding exactly ONE wooden spoon raised above the pot in her RIGHT hand, looking down at Aga with a half-smile, mouth closed; Aga frame-RIGHT, much shorter, standing next to her and looking up at her, eager and catching her breath: eyes wide open, eyebrows raised high, a light quick inhale, mouth closed with lips together, the whole mouth clearly visible, her face fully visible. Aga's hands stay by her body, away from the stove and the pot. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; five fingers on each visible hand; upright posture; sides given as frame-left / frame-right; solid furniture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, nodding greeting, open mouth, calm smile, half-closed eyes, relaxed eyebrows, sleepy face, apron, child touching the stove, child touching the pot, child holding her mother's clothes, toys, jewellery, teenager, older girl, visible mask edge, halo around the face
```

**(f) Attach (raw URLs, after release)** — source matrix of block 24: B2 result (not in the repository; your own B2 or M10 mirrored) + Vera + the approved child reference image (named by the orchestrator on release). Added: the package-01 file (base) and the accepted UJ8-26 / UJ8-22 (KC continuity of Vera and the kitchen).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg (mirror; B2 substitute)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- the approved reference image of small Aga — **not in the repository yet**; the orchestrator gives its path on release
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-25_start.png (base)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-26_start.png (ACCEPTED; Vera in KC, spoon raised)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-22_start.png (ACCEPTED; KC anchors)

**(g) Self-check (after release)**

- [ ] Aga's face matches the approved child reference image; eyes wide, eyebrows raised (zoom ×3); mouth closed.
- [ ] K-17: Aga speaks; this two-shot card does not foresee a small mouth, so the threshold is **≈ 40 px** at 1920×1080 (write the value; if lower, report it).
- [ ] Diff: 0 changed pixels outside the face mask; Vera and the spoon unchanged.
- [ ] K-36 anchors: refrigerator edge, shelf, stove front at the same positions as in package 01, consistent with UJ8-22 / UJ8-26.
- [ ] Export 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-25_start_v2.png` + `.md` (RUN: 2 of 5).

---

### 4.2 UJ8-29 START — block 28, camera KA, key frame of the kitchen — REJECTED (FC P01-c; weakest frame of node c) — ON HOLD (D2: waiting for the approved child reference image) — pass 2 of 5 when released

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-29_start.png (1672×941, SHA-256 `84599290f2abaff8d9577b0406e77a5751311a5bda3204a91eeed2b94700aaef`). Register: WIDEO-E01-K-012.

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| H | Block 28 was HELD (D2). | brief block 28. | V-53; now waiting for the approved child reference image. | V-53 |
| E1 | The table holds only the thick printout; the 3 sheets, the plate on its placemat and the mug with cutlery have vanished. | FC/Evaluator crops `29_table`, `29_chairs` (table x ≈ 1015–1340, y ≈ 550–630). In UJ8-24 START these props lie at x ≈ 1100–1310, y ≈ 530–615. | Card §3, column UJ8-29–30: „Kartki Marka: na stole”; UJ8-23 KONIEC and UJ8-24 START. | V-25, B-030, B-230 |
| E2 | Vera stirs the pot with the spoon in her right hand. | FC crop `29_vera` (found by FC, missed by the Evaluator). | Card §3 (UJ8-29–30): spoon „w prawej, opuszczona przy biodrze”; card §4: „Vera nieruchomo”; accepted UJ8-30 has the spoon at the hip (`30_hand`), so the spoon would jump at the cut 29 → 30. | V-25, V-58 |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: Aga sits on Marek's LEFT forearm, his right hand on her back, correct finger count (`29_marek`), consistent with UJ8-28; Aga's laugh is the allowed open mouth; 3 people; empty high chair; hallway door closed; anchor order refrigerator → wall hanging → picture → high chair as in UJ8-24 and UJ8-30. Notes (non-blocking, FC): the light switch beside the doorway (UJ8-24: x ≈ 755, y ≈ 398) is probably hidden by Aga's legs and Marek's arm — acceptable; the pot lid position should match UJ8-30.

**(b) Exact fix (after release, one edit):** lower Vera's right arm with the spoon along her hip, as in UJ8-30, and she stands still; on the table add exactly 3 empty loose sheets, the plate on its placemat and the mug with cutlery as in UJ8-24; the printout stays on the table edge on the doorway side; nothing else changes. If the approved child reference differs from the draft Aga, Aga's face and hair follow the reference (the orchestrator says on release whether that is part of the edit).

**(c) Method — local edit (after release):** mask M1 = Vera's right arm, hand and spoon plus the pot area where the spoon was; mask M2 = the table top x ≈ 1015–1340, y ≈ 530–630 with the props' shadows. Protected: Marek, Aga, Vera's face, the printout.

**(d) Positive prompt (ready; use after release)**

```text
EDIT SCOPE: work on the attached image E01_SC07_UJ8-29_start.png from package 01; repaint only Vera's right arm with the spoon and the table top; keep every other pixel identical. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette. THE KITCHEN (the attached M10 image mirrored left-to-right, the same kitchen as in the attached frame UJ8-24): the stove with exactly ONE pot and a kettle at the LEFT, the lid on the counter; the refrigerator; on the back wall the EMPTY child's high chair with a green seat, the empty open doorway with the closed far hallway door, the dresser; the round table with exactly THREE chairs at the RIGHT. CAMERA KA: wide view of the whole kitchen, the stove fully in frame at the left. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): light-blond hair loosely pinned back, a navy, almost black long-sleeve top, dark-graphite trousers. Marek, a man of about 41 (the same man as in the attached Marek images, same face): short dark-brown hair, a grey-olive collared shirt with rolled sleeves, black trousers. Aga, a young child with a child's proportions, the same girl as in the attached approved child reference image, same face, her face visible. SHOT: wide shot of the kitchen. Vera stands still at the stove at frame-LEFT, her RIGHT arm lowered along her hip, holding exactly ONE wooden spoon in her RIGHT hand with the spoon pointing down beside her thigh, exactly as in the attached accepted frame UJ8-30; her left hand free; a calm half-smile, mouth closed. In the back, between the table and the EMPTY child's high chair, in front of the doorway, Marek holds Aga: she sits on his LEFT forearm, his right hand on her back, her arms around his neck; Aga laughs happily with squinted eyes and an open laughing mouth; Marek smiles with his mouth closed. ON THE TABLE: exactly THREE loose blank sheets, a plate on a placemat and a mug with cutlery, in the same places as in the attached frame UJ8-24, and the one thick printout on the table edge on the doorway side. RULES: EXACTLY THREE people in the whole frame, each appearing ONCE; Aga's laughing mouth is the one open mouth, every other mouth closed; five fingers on each visible hand; sides given as frame-left / frame-right; solid furniture; papers show plain unmarked texture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, duplicated child, child floating, extra person, bowing, spoon in the pot, stirring, raised spoon, Vera's arm over the stove, empty table, missing plate, missing mug, fourth sheet, second printout, open hallway door, readable printout, visible mask edge, patch seam, teenager, older girl
```

**(f) Attach (raw URLs, after release)** — source matrix of block 28: B2 result (not in the repository; your own B2 or M10 mirrored) + Vera + Marek + the approved child reference image. Added: the package-01 file (base), UJ8-24 (table props) and the accepted UJ8-30 (spoon at the hip).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg (mirror; B2 substitute)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg
- the approved reference image of small Aga — **not in the repository yet**; the orchestrator gives its path on release
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-29_start.png (base)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png (table props)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-30_start.png (ACCEPTED; spoon at the hip)

**(g) Self-check (after release)**

- [ ] Vera: spoon in the RIGHT hand at the hip, pointing down, as in UJ8-30 (side by side); left hand free; 5 fingers.
- [ ] Table: exactly 3 sheets (3 separate edges at ×2), plate on placemat, mug with cutlery at the UJ8-24 places; printout on the doorway-side edge.
- [ ] Aga on Marek's LEFT forearm, his right hand on her back; Aga's face matches the approved reference.
- [ ] K-17: nobody speaks (Aga's laugh is a separate sound; the open laughing mouth is the allowed exception).
- [ ] Diff: 0 changed pixels outside M1 + M2. K-36 anchors: doorway, dresser, refrigerator at the UJ8-24 positions.
- [ ] Export 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-29_start_v2.png` + `.md` (RUN: 2 of 5).

---

### 4.3 Scene 8, D6 frames — HOLD — staging changes (desk phone at the empty neighbouring workstation, no wall phone); new card and prompts will follow

For each frame: the FC errors, whether they stay valid under the new staging, the output name, and the self-check points that will carry over. **(d) positive prompts, (c) methods and (f) inputs come with the new card.** Inputs that will be used in every case: the room board https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg (ECHO-225), https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_glowny.jpg and https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_3_4_lewo.jpg, the desk canon https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/scena5/klatki/S6-stanowisko_ref_v6.jpg. The brief's B3/B4 (wall phone) are cancelled.

**(e) Negative prompt — fixed part for all five frames (the new card adds to it):**

```text
text, letters, numbers, logo, brand name on monitors, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, extra fingers, extra hands, extra limbs, detached fingertips, floating fingers, duplicated person, extra person, bowing, open mouth, tears, wall telephone, wall-mounted phone, phone on the wall, second telephone, empty chair in the background, operators facing the windows, desks under the windows, red map, orange map, recognisable landmark tower in the window, visible mask edge, patch seam
```

**Self-check points that carry over to every D6 frame:** K-40 seat census (every visible seat occupied except the cards' empty workstation); rows of desks face the wall screen; free aisle along the windows; monitor frames and keys without logos (zoom ×3); hand joined to the forearm and 5 fingers (K-42); one continuous handset cord; K-17 at about 40 px (single-person shots); K-36 anchors against the room board; 1920×1080 RGB.

#### UJ9-04 START (block 33) — REJECTED (FC P01-d) — HOLD (D6 staging) — pass 2 of 5 when released

File: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-04_start.png (1672×941, SHA-256 `98a05252f3135ba09d43e2a427fba4a43633cfb48e9f5cb9c13daa5518677eb7`). Register: WIDEO-E01-K-013.

| ID | Error (FC P01-d, details from the Evaluator) | Evidence | Status under the new staging | Register |
|---|---|---|---|---|
| H | HELD by D6. | block 33 „ZALEŻNE OD D6”. | D6 decided: no wall phone; the shot is re-staged at the desk phone of the empty neighbouring workstation. | V-53 |
| E1 | Background operators sit facing the windows instead of the wall screen; desks stand under the windows; no free aisle by the windows. | Evaluator crop `bg` ×2. | **Stays valid** (room geometry): rows face the wall screen, free aisle along the windows. | V-36, G-09 |
| E2 | Readable „LG” on a monitor frame. | x ≈ 1575, y ≈ 663 (FC crop `c04_logo` ×4). | **Stays valid**: monitor frames plain. | V-45, B-187 |
| V-01 | Size 1672×941. | file header | **Stays valid**: deliver 1920×1080. | B-235 |
| N | (non-blocking, FC) A recognisable Palace of Culture tower in the window (also UJ9-05, UJ9-10). | FC note „V-45?”, to be decided. | Open; keep the city view generic and soft until the orchestrator decides. | V-45 |

Superseded by D6: the TRUE finding „wall phone with 5 buttons and the handset on the right” no longer applies — there is no wall phone. **Output:** `E01_SC08_UJ9-04_start_v2.png` (expected method: full regeneration on the new staging).

#### UJ9-05 START (block 34) — REJECTED (FC P01-d) — HOLD (D6 staging) — pass 2 of 5 when released

File: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-05_start.png (1672×941, SHA-256 `39933eb6c668cb4a2d78b1e49c1e0f6b2c0702a91702554f99b6584e2618922e`). Register: WIDEO-E01-K-014.

| ID | Error | Evidence | Status under the new staging | Register |
|---|---|---|---|---|
| H | HELD by D6. | block 34. | D6 decided; re-staged at the desk phone. | V-53 |
| E1 | Three detached fingertips at the handset, with no hand and no forearm joined to the right arm. | x ≈ 680–720, y ≈ 450–550 (FC crop `c05_hand` ×3). | **Stays valid** (anatomy): the fingers belong to a hand joined through the wrist to her raised right forearm, which shows next to the hand; only the edge of the handset behind the cheek; mouth and near cheek visible. | V-16, V-61, B-233 |
| V-01 | Size 1672×941. | file header | **Stays valid**. | B-235 |
| N | Palace of Culture tower in the window (see UJ9-04). | FC note | Open. | V-45 |

Method on release: **full regeneration** (masked patches on this frame left traces in R3–R5, B-234). **Output:** `E01_SC08_UJ9-05_start_v2.png`.

#### UJ9-06 START (block 35) — REJECTED (FC P01-d; weakest frame of node d) — HOLD (D6 staging) — pass 2 of 5 when released

File: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-06_start.png (1672×941, SHA-256 `5ccc2d904d1cbea2e33bd3bb9c4aaa3b185f556825f4c860dab464e0442df148`). Register: WIDEO-E01-K-015.

| ID | Error | Evidence | Status under the new staging | Register |
|---|---|---|---|---|
| H | HELD by D6. | block 35. | D6 decided; re-staged. | V-53 |
| E1 | The background shows a readable map of Poland; the card wants the background completely out of focus. | Evaluator crop `bg`, FC crop `c06_bg` ×4. | **Stays valid** unless the new card changes the background: big close-up, background one even blur. | V-43, V-51 |
| E2 | A second telephone with a handset hangs on the wall behind her (x ≈ 600–646, y ≈ 420–490) while she holds a handset; the wall screen behind her contradicts her facing the phone. | FC crop `c06_bg` ×4. | **Stays valid and stricter**: no wall phone exists at all (D6). | V-23, V-25, V-35 |
| E3 | Empty chairs in the background, no operators. | Evaluator, FC. | **Stays valid**: every visible seat occupied (K-40). | V-42, B-231 |
| E4 | The whole hand and the whole handset are visible; the card wants only the edge behind the cheek. | Evaluator crop `hand`. | **Depends on the new card** (the hand/handset rule will be restated there). | V-61, B-233 |
| V-01 | Size 1672×941. | file header | **Stays valid**. | B-235 |

Method on release: **full regeneration**. **Output:** `E01_SC08_UJ9-06_start_v2.png`.

#### UJ9-07 START (block 36) — REJECTED (FC P01-d) — HOLD (D6 staging) — pass 2 of 5 when released

File: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-07_start.png (1672×941, SHA-256 `32eb9ab903e777b7601f2b98ae97e2e708b43bb4c5191fa4f8860912ee84dae3`). Register: WIDEO-E01-K-016.

| ID | Error | Evidence | Status under the new staging | Register |
|---|---|---|---|---|
| H | HELD by D6. | block 36. | D6 decided; re-staged. | V-53 |
| E1 (F3) | The phone base is a different model than in UJ9-04: a hook on top instead of a recess with the handset on the right; the cord leaves at the lower left; the handset is angular and darker. | FC finding F3; Evaluator note V-24. | **Superseded in its object** (the wall phone is gone), **the rule stays valid**: the desk phone that Marta uses must be one and the same model, colour, cradle side and cord exit in every scene-8 shot (B-232, K-41). | V-24, V-60, B-232 |
| V-01 | Size 1672×941. | file header | **Stays valid**. | B-235 |

TRUE in package 01 (carry over): the hand joined to the forearm, mouth free and visible (`c07_hand` ×2). **Output:** `E01_SC08_UJ9-07_start_v2.png`.

#### UJ9-10 START (block 39) — REJECTED (FC P01-d) — HOLD (D6 staging) — pass 2 of 5 when released

File: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-10_start.png (1672×941, SHA-256 `60f473e59d3b9532f86d541de5e34584d9774fdd090119a618803c86f982a462`). Register: WIDEO-E01-K-017.

| ID | Error | Evidence | Status under the new staging | Register |
|---|---|---|---|---|
| H | HELD by D6. | block 39. | D6 decided; re-staged — the background (front wall by the wall phone) may change. | V-53 |
| V-01 | Size 1672×941; FC asks only for the export. | file header | **Stays valid**: export 1920×1080 (0.3), unless the new card asks for a new frame. | B-235 |
| N | Palace of Culture tower in the window (see UJ9-04). | FC note | Open. | V-45 |

FC found no other image error: face and clothes match `MARTA_38_3_4_lewo`. The Evaluator's note (head at ≈ 0.52 of the width, „move Marta slightly right”) was **not** confirmed by FC and is **not** a fix. **Output:** `E01_SC08_UJ9-10_start_v2.png` (export of the package-01 file, or a new frame if the new card says so).

---

## 5. UJ9-03 START (Marta, block 32) — not in package 01 — HOLD — staging changes (desk phone at the empty neighbouring workstation, no wall phone); new card and prompts will follow

Rejected file (internal r1): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/E01_SC08_UJ9-03_start.png (commit `b902682`, SHA-256 `8b9ce657f6193f30a99412d041994809d1883a279e216e90fc6489f83a176569`). Register: WIDEO-E01-K-003. Earlier fix prompt: section „FRAME 3” of https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc7_sc8_poprawki.md — **do not use it as it stands.**

**Does D6 concern UJ9-03? Yes.** Block 32 was not marked „ZALEŻNE OD D6”, but in this clip Marta puts the pen down, stands up and walks off toward the phone. With D6 = desk phone at the empty neighbouring workstation (ECHO-224), her destination and probably her exit direction change, and the card will be rewritten. The START frame must show where she goes, so it waits for the new card. Pass counter: next delivery = **pass 2 of 5**; output `E01_SC08_UJ9-03_start_v2.png`.

**(a) Errors of r1 and the earlier fixes — which stay valid with the desk-phone staging**

| ID | Error (r1, K-003) | Evidence | Status with the desk-phone staging | Register |
|---|---|---|---|---|
| F1 | Framing 1:1 with UJ7-02, not wider; at the right edge (x 1450–1920) a row of desks with two seated operators; the windows in the depth; the END frame would walk Marta through occupied desks. | K-003 point 1. | **Depends on the new card.** The earlier fix (wider frame, free aisle on the RIGHT) assumed the walk to a wall phone to the right. Valid in any case: the frame is wider than UJ7-02 and shows a free path from her chair to her destination; her destination (the empty neighbouring workstation) is in frame or on the side she exits. | V-49, V-51, V-39 |
| F2 | A background operator (x ≈ 870–1000, y ≈ 380–640) in a light-blue collared shirt with short brown hair looks like Tomek. | K-003 point 2. | **Stays valid**: nobody in the background resembles Tomek, Marta or the duty officer. | V-15, B-182 |
| F3 | Front wall visible top-left; after the speaker panel (x ≈ 195–255) an empty wall (x ≈ 255–330) where the brief put the wall phone. | K-003 point 3. | **Changed by D6**: there is no wall phone anywhere; if the front wall is in frame it shows the speaker panel and plain wall only. The earlier choice „front wall out of frame” may stay. | V-52, V-60 |
| P1 | Marta's look and desk props (TRUE in r1): face `MARTA_38_glowny`, low loose bun, graphite zip jacket, dark T-shirt; pen in her RIGHT hand; 2 monitors, blank keyboard, 1 mouse, exactly ONE black desk phone at the RIGHT monitor, headset with microphone, black work smartphone; chair pulled in; no beige private phone. | K-003 „kept”. | **Stays valid.** | V-11…V-14, V-23 |
| P2 | Empty neighbouring workstation. The earlier prompt put it on the frame-LEFT of Marta's desk, chair pushed in. | earlier fix file, FRAME 3. | **Now part of the staging**: it holds the desk phone Marta will answer; its side and its phone come from the new card. | ECHO-224 |
| New (package-01 findings for scene 8, apply here too) | Rows of desks face the wall screen; free aisle along the windows (UJ9-04 E1); monitor frames without logos (UJ9-04 E2, B-187); every visible seat occupied (UJ9-02 E1/E4, B-231); generic soft city view in the windows (FC note V-45). | FC P01-d. | **Stay valid.** | G-09, V-45, B-187, B-231 |

**(b)–(d) Fix and prompt:** will follow with the new card. **(e) Negative prompt — fixed part already now:**

```text
text, letters, numbers, logo, brand name on monitors, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, two desk phones at Marta's desk, chair fallen over, person passing through a chair, light-blue shirt, man with short brown hair in a light-blue collared shirt, second Tomek, background woman with a low bun, background woman with a high ponytail, cream blouse in the background, graphite jacket in the background, operators facing the windows, empty chair in the background, standing person in the background, mirrored room, same framing as UJ7-02, beige phone case, phone in hand, pen in left hand, masculine face on Marta, Tomek's face on Marta, recognisable landmark tower in the window
```

**(f) Inputs that stay in any case:** the source matrix of block 32 plus the room board (ECHO-225):

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/scena5/klatki/S6-stanowisko_ref_v6.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/scena5/klatki/UJ7-02_start_v6.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_3_4_prawo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg
- for the self-check only (never attach it to the generator): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/TOMEK_35_glowny.jpg

**(g) Self-check points that carry over:** wider than UJ7-02 (overlay); free floor path from her chair to her destination; K-40 seat census; Marta vs Tomek face check at ×2; props P1 counted; K-17: Marta does not speak in UJ9-03 (mouth closed); K-36 anchors against S6-stanowisko_ref_v6 and the room board; room not mirrored; 1920×1080 RGB. The END frame `E01_SC08_UJ9-03_koniec.png` is made only after START v2 is accepted.

**(h) Output:** `E01_SC08_UJ9-03_start_v2.png` + `.md` (RUN: 2 of 5).

---

## 6. Owner decisions applied in this file (2026-12-09)

| Decision | What it changes here |
|---|---|
| **ECHO-226 (Q87 = A)** — replaces the earlier open question on UJ8-23 | FC P01-b found that K-17's ≈ 40 px mouth is geometrically unreachable in the UJ8-23 two-shot (≈ 29 px after export with the FC camera). The owner decided: in **two-person shots where the card foresees a small mouth, the K-17 threshold is ≈ 29 px** after export to 1920×1080; single-person shots and close-ups keep ≈ 40 px. **UJ8-23 START** keeps the closer camera of FC P01-b (crop x 140–1440, y 110–841) with the 29 px threshold (3.6). In scenes 7–8 only UJ8-23 has „usta małe” in the card; the other speaking two-shot, UJ8-25 (Aga), stays at ≈ 40 px. |
| **ECHO-223 (D2)** | Small Aga: a young child whose look fits her approved voice, face visible, age never written as a number. UJ8-25 and UJ8-29 wait only for the approved child reference image (4.1, 4.2). The UJ8-24 END frame waits for the same image. |
| **ECHO-224 (D6)** | No wall telephone; Marta answers the desk phone at the empty neighbouring workstation; room as in scenes 3 and 6. UJ9-04, -05, -06, -07, -10 and UJ9-03: HOLD until the new card (4.3, 5). „wall telephone, wall-mounted phone” in every scene-8 negative prompt. B3/B4 cancelled. |
| **ECHO-225 (D7)** | `REF_sala_pelna_FINAL_do_akceptacji.jpg` is the base of every scene-8 shot with desks; attached in 3.9, 3.10, 4.3, 5. |

---

## 7. Coverage: every FC error → this file

| Frame | FC verdict | Errors in FC (image errors + V-01 export) | Covered here | IDs |
|---|---|---|---|---|
| UJ8-01 | REJ | 2 + 0 (already 1920×1080) | 2 | E1, E2 (3.1) |
| UJ8-04 | REJ | 1 + 1 | 2 | E1, V-01 (3.2) |
| UJ8-10 | ACC | 0 + 1 | 1 | export (2) |
| UJ8-11 | REJ | 2 + 1 | 3 | E1, E2, V-01 (3.3) |
| UJ8-12 | REJ | 2 + 1 | 3 | E1, E2, V-01 (3.4) |
| UJ8-20 | REJ | 1 + 1 | 2 | E1, V-01 (3.5) |
| UJ8-22 | ACC | 0 + 1 | 1 | export (2) |
| UJ8-23 START | REJ | 2 + 1 | 3 | E1, E2, V-01 (3.6) |
| UJ8-23 KONIEC | REJ | 4 + 1 | 5 | E1, E2, E3, E4, V-01 (3.7) |
| UJ8-24 START | REJ | 2 + 1 | 3 | E1, E2, V-01 (3.8) |
| UJ8-25 | REJ | 2 (hold D2, face) + 1 | 3 | H, E1, V-01 (4.1) |
| UJ8-26 | ACC | 0 + 1 | 1 | export (2) |
| UJ8-29 | REJ | 3 (hold D2, table props, spoon F1) + 1 | 4 | H, E1, E2, V-01 (4.2) |
| UJ8-30 | ACC | 0 + 1 | 1 | export (2) |
| UJ9-02 | REJ | 4 + 1 | 5 | E1, E2, E3 (F1), E4 (F2), V-01 (3.9) |
| UJ9-04 | REJ | 3 (hold D6, operators/aisle, LG) + 1 | 4 | H, E1, E2, V-01 (4.3) |
| UJ9-05 | REJ | 2 (hold D6, fingertips) + 1 | 3 | H, E1, V-01 (4.3) |
| UJ9-06 | REJ | 5 (hold D6 + 4 errors) + 1 | 6 | H, E1–E4, V-01 (4.3) |
| UJ9-07 | REJ | 2 (hold D6, phone model F3) + 1 | 3 | H, E1, V-01 (4.3) |
| UJ9-10 | REJ | 1 (hold D6) + 1 | 2 | H, V-01 (4.3) |
| UJ9-16 | REJ | 1 (F4) + 0 (already 1920×1080) | 1 | E1 (3.10) |

Non-blocking FC notes are listed too but not counted: UJ8-10 lamp-table geometry WAIT; UJ8-22 continuity with UJ8-21 open; UJ8-25/29/30 pot-lid position; UJ8-29 light switch; UJ8-30 fridge labels; UJ9-04/05/10 Palace of Culture (V-45?); UJ8-04/10 Marek looks younger than 41 (consistent with his reference, not blocking).

This file (raw): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md
