# Fix instructions for the image chat: E01 scenes 7 and 8, three rejected START frames (version 2)

> **ZERO-DOC-12/R1** · S07. W odcinku 2 po v40 zastosowano v41 i bliższy plan w przedziale [2025, 2086) klatek, aby ominąć dryf krzesła. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


**Dla właściciela (PL):** wklej czatowi graficznemu cały ten plik albo jego link raw (na dole). Czat sam pobiera wszystkie pliki z GitHuba. Dotyczy trzech klatek START odrzuconych w wewnętrznej ocenie r1 (`docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_r1.md`, rejestr `WIDEO-E01-K-001…003`). Źródła decyzji: ECHO-216, ECHO-217, ECHO-219.

---

## 0. What this is and how it will be judged

Three START frames that you delivered earlier were checked by the internal verification (Claude, independent Evaluator, round r1) and were **rejected (BLOCK)**. This file tells you exactly what was wrong and gives you a new, complete prompt for each one.

- Every frame you deliver from this file is **preliminary**. Your own check (`INITIAL_QA_PASS`) is only the first stage. Each new file then goes through the **internal verification** (independent Evaluator + separate Final Control, procedure `INSTRUKCJA_WERYFIKACJI_ZDJEC.md`). Only that verification can accept a frame (ECHO-219). An upload to Git is never an acceptance.
- These are **run 2 of 5** for each of the three frames (the counter started with the internal round r1 on 2026-12-09 and is never reset).
- Make the three frames **in this order**: Frame 1 (UJ8-01), Frame 2 (UJ9-02), Frame 3 (UJ9-03). One image per message.
- The **old rejected files stay where they are**. Do not overwrite, rename or delete them. Every new file gets the suffix `_v2`.

**Path to URL rule.** Any repository path becomes a raw URL with this prefix:
`https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/`

**If any file cannot be downloaded:** stop, write the exact URL and the error, and wait. Do not guess the content and do not replace it with another file.

**Background documents (read before you start):**

- Evaluation r1 with the evidence (Polish): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_r1.md
- Register of fixes, entries WIDEO-E01-K-001…003 with the orchestrator's rulings (Polish): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md
- Brief (blocks 1, 31, 32; §2–§4 cards): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md
- Shot cards scene 7 (UJ8-01): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_P2.md
- Shot cards scene 8 (UJ9-02, UJ9-03; the file name says „scena6”, it holds scene 8): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_scena6.md
- Verification checklist V-01…V-65 (use it on every image before you hand it over): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md
- The general instruction for scenes 7–8 (still valid for everything this file does not change): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_DLA_CZATU.md

## 1. Style frames (attach first, style only)

Attach these 12 frames first, in two messages of 6 with the note „style reference, wait”. They are the reference for drawing style, light and colour ONLY, never for faces, ages, open mouths or props.

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t010.5s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t040.0s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t050.0s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t076.0s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t084.0s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t100.0s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t001.5s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t006.0s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t012.0s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t040.0s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t057.0s.png
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t069.0s.png

## 2. Rules for all three frames

- **Prompt use.** Paste the positive prompt and the negative prompt exactly as written. The positive prompt describes only what must be in the picture; everything that must be absent is in the negative prompt. If your tool has no separate negative-prompt field, send the negative list as a second paragraph starting with „Avoid:”.
- **Format.** PNG, 1920×1080, 16:9, full frame, **RGB (no alpha channel)**. The old UJ8-01 was RGBA; that is not wanted.
- **Generate the whole image again, not a small patch.** The r1 errors on UJ8-01 were traces of a previous local mask (grey strips, grey outline). If you nevertheless edit a previous image, the mask must cover the whole problem area up to the image edges, including shadows and reflections (V-62, V-63), and you must check the mask border at 1:1 and at 2–3× zoom.
- **Sides** are always frame-left / frame-right (the viewer's left and right).
- **Previous rejected version as input.** Where a block below lists the rejected v1 file, it is attached only for what the block names (for example the board drawing or Marta's pose). Its errors listed in point 1 of the block must not be copied.
- **Dependencies.** Later blocks that attach a result of these blocks must use the `_v2` file once it is accepted, never the rejected v1:
  - block 18 (UJ8-19, same K3 framing, board state B) attaches `E01_SC07_UJ8-01_start_v2.png`;
  - block 32 END frame (UJ9-03 koniec) attaches `E01_SC08_UJ9-03_start_v2.png`; block 42 (UJ9-14) uses the UJ9-03 END and START frames.
  - **Do not make the UJ9-03 END frame now.** It waits until START v2 has passed the internal verification.
- **After each image**, run the self-check list of that frame (point 5) and the full checklist `INSTRUKCJA_WERYFIKACJI_ZDJEC.md`. Hand the frame over only with `INITIAL_QA_PASS`. If a check fails, fix it first.

---

## FRAME 1 — WIDEO-E01-K-001 — scene 7, UJ8-01 START (block 1, camera K3, insert of the blackboard)

Rejected file: `media/grafika_wyniki/E01_sc7_sc8/E01_SC07_UJ8-01_start.png` (commit `b902682`, SHA-256 `25cb2ef5…a200f4`). Shot card: insert, 4 s, nobody in frame, board state A, warm desk-lamp light from frame-left, nothing moves.

### 1.1 What was wrong (evaluation r1, §1)

| ID | Point | Wrong in v1 (evidence) | Required |
|---|---|---|---|
| F1 | V-07 | Whole wall cool grey and evenly lit: mean RGB bottom 142/129/124, right edge 124/123/129, top 121/118/123. Warm light only in a thin strip at the left edge (x < 120). M09 has the same wall at about 140/109/69 (lit) and 101/78/49 (shadow). The insert sits between warm K1/K2 shots, so the light would jump; UJ8-19 copies this frame. | Warm beige-olive painted wall; only light = warm desk lamp at frame-left, clear fall-off toward frame-right. |
| F2 | V-41 | Wall is a smooth cool gradient, not the painted plaster of M09. Two metal brackets above the frame at x≈355 and x≈1565, y≈65, which M09 does not have. | Plaster texture of M09; frame hangs flush, plain wall above it. |
| F3 | V-03 / V-04 | Mask traces from the earlier grey-frame version: grey rectangular strips on the wooden ledge under both chalk sticks (x≈867–948 and x≈978–1048, y≈955–962) and a thin grey outline around the wooden frame (left and top edges, e.g. x≈75–80, y≈80–85). | Ledge and frame in continuous wood; chalk lies directly on the wood. |
| — | continuity | The board drawing itself was TRUE (state A, abstract boxes and arrows, no letters). | Keep the v1 board drawing line for line. |

### 1.2 Positive prompt

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached laboratory image M09. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, late evening in an old university laboratory. The one and only light source is a warm desk lamp standing just outside the frame on the frame-LEFT side: warm golden lamplight falls on the left part of the wall and the left part of the board and fades smoothly toward the frame-RIGHT edge, which rests in soft warm brown shade. Colour grade: a faded warm-neutral palette of beige, faded gold, olive and matte brown, the same as the attached M09 laboratory image. THE WALL: the same old painted plaster wall as in M09, warm beige-olive with soft uneven brush texture and a light patina; lit part about RGB 140/109/69, shaded part about RGB 101/78/49. The wall shows as a band around the board on all four sides. THE BOARD: exactly ONE green blackboard seen straight on, filling most of the frame, in a dark-brown wooden frame; the outer edge of the wooden frame meets the beige plaster directly; the frame hangs flush on the wall and the plaster above the frame is plain and continuous. BOARD DRAWING: copy the abstract schematic from the attached previous version E01_SC07_UJ8-01_start.png line for line: the same rectangles, arrows, the small circle and the end ticks, in the same places, white chalk lines and yellow chalk lines side by side, made purely of shapes and lines. Board state A: the space between the two central rectangles is clean dark-green board. CHALK LEDGE: one continuous dark-brown wooden ledge along the whole bottom of the frame, the same wood colour and grain as the frame from end to end; on it, lying directly on the wood near the centre, exactly ONE white chalk stick and exactly ONE yellow chalk stick. CAMERA K3: in the middle of the room, straight on to the board at board-centre height, static. An empty, quiet room; the picture holds only the wall, the board, the ledge and the two chalk sticks.
```

### 1.3 Negative prompt

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, film grain, people, hands, shadows of people, readable equations, letters on the board, cool grey wall, blue-grey wall, smooth gradient wall, evenly lit wall, flat lighting, overhead fluorescent light, cold light, metal brackets, hooks above the board, mounting clips, grey strip on the ledge, grey patches under the chalk, grey outline around the frame, grey metal frame, visible mask edge, patch seam, colour halo, white arrow between the central rectangles, yellow correction mark, extra chalk, windows, door, transparency
```

### 1.4 Attach (raw URLs)

Source matrix of block 1: M09 main image (the B1 result is not in the repository, so M09 is used, as block 1 allows). Dependency matrix, brief 5.0: block 1 attaches the result of B1 (if it exists); status: gotowy [D6B r2: was without B1]. Added for this fix (evaluation r1 FIX: „this version + M09”): the rejected v1, only as the source of the board drawing.

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg (wall colour, plaster texture, wood, light)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/E01_SC07_UJ8-01_start.png (board drawing ONLY; its wall, light, brackets, ledge and outline are the errors)

### 1.5 Self-check before handing over

- [ ] **Framing:** K3 straight on; board fills most of the frame; wall band visible on all four sides; 1920×1080 RGB, no bars.
- [ ] **Wall and colours:** wall warm beige-olive with plaster texture; sample left third of the wall ≈ 140/109/69 (red clearly above blue, roughly R−B ≥ 50); right third darker and still warm (R > G > B). A grey or bluish wall (R≈G≈B) = fail.
- [ ] **Light:** one warm lamp from frame-left, visible fall-off to the right; no overhead light.
- [ ] **Props:** 1 board, 1 white + 1 yellow chalk on the ledge; drawing identical to v1; state A (gap between the two central rectangles empty); no letters or digits (zoom 3×).
- [ ] **Edit traces:** zoom 3× on the ledge under both chalk sticks (x≈850–1060, y≈940–970) = wood only; zoom 2× on the frame corners = wood meets plaster directly; no brackets above the frame.
- [ ] N/A for this frame: people, faces, ages, phone side, free aisle, empty chairs.

### 1.6 File names

- `E01_SC07_UJ8-01_start_v2.png`
- report: `E01_SC07_UJ8-01_start_v2.md` (same format as the v1 report; RUN: 2 of 5; mark `PRZEKAZANE DO CLAUDE — NIEZAAKCEPTOWANE`)

### 1.7 Where to save

Branch `claude/friendly-franklin-mn4e88`, folder `media/grafika_wyniki/E01_sc7_sc8/`, PNG and report in one commit; v1 stays untouched. Then add one line „Wynik Grafiki” under entry WIDEO-E01-K-001 in `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md`: path, commit, SHA-256, state `W POPRAWIE → do oceny r2`.

---

## FRAME 2 — WIDEO-E01-K-002 — scene 8, UJ9-02 START (block 31, medium shot of the duty officer)

Rejected file: `media/grafika_wyniki/E01_sc7_sc8/E01_SC08_UJ9-02_start.png` (commit `b902682`, SHA-256 `5a61d3e6…e635e8`). Shot card: duty officer ALONE in the foreground, at her desk in the last row, standing next to her empty chair, arms along her body, looking frame-LEFT; back wall with the long interior window behind her, glass doors out of frame; she speaks later (mouth window 1.50–5.03 s, ECHO-213), so the START mouth is closed. **Orchestrator ruling (ECHO-219):** framing per card and brief; the tighter framing is rejected.

### 2.1 What was wrong (evaluation r1, §2)

| ID | Point | Wrong in v1 (evidence) | Required |
|---|---|---|---|
| F1 | V-51 | No empty chair of the duty officer and no desk of hers in the frame; she stands at the far right edge (x 1540–1900) against the room. The author chose a tighter framing on their own. | Her own empty black swivel chair right next to her on the frame-LEFT, and the edge of her desk visible. |
| F2 | V-42 (V-59) | At least two empty chair backs in the background without an operator: x≈290–440 and x≈730–915, y≈740–800. Only her own chair may be empty. | Every background chair occupied by a seated, working operator. |
| Note | V-07 / V-06 | She looks pasted in: sharp line and flat frontal light, while the sun falls on the background from the left. | One shared light: warm window sun also on her. |
| — | kept | TRUE in v1 and to keep: face = DYZURNA_30_glowny, about 30, high dark-brown ponytail, white collared blouse, dark high-waisted trousers, lips together, gaze frame-left, back wall interior window with 2 panes and 1 mullion, no glass doors, unreadable screens, no bow. | — |

### 2.2 Positive prompt

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames; the woman and the room are painted in one single consistent style and light, as one scene. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, the picture fills the whole frame from edge to edge. TIME AND LIGHT: present day, Warsaw, late afternoon in a large power-grid dispatch control room: cool working light of the room plus warm streaks of afternoon sunlight coming from the frame-LEFT side; the same warm sunlight touches the duty officer's left cheek, hair, collar and shoulder and casts her soft shadow on the desk side, so she shares the light of the room. LOCATION: the last row of desks by the back wall of the room. Background: the back wall from the attached image M02_PSE_SALA_PL_widok_S_v5, light-grey wall panels and ONE long interior window made of exactly TWO glass panes split by ONE vertical mullion, softly out of focus; this part of the back wall is a closed wall with that interior window, and the glass doors of the room lie outside the frame. CHARACTER: the duty officer, a woman of about 30 (the same woman as in the attached duty-officer images, same face): pleasant, attentive face, small nose, dark eyes, soft eyebrows; long dark-brown hair in a HIGH ponytail with a few strands at the face; a cream-white collared blouse; dark high-waisted trousers; black flats; both hands empty. SHOT: medium-wide shot from mid-thigh up, static camera at standing eye level, of the duty officer alone at her own desk in the last row. She stands in the right-centre of the frame, her body between about 55 percent and 80 percent of the frame width, body three-quarter toward the camera, head and eyes turned frame-LEFT toward the front of the room; arms hanging relaxed along her sides; calm, attentive face; mouth closed, lips together. Directly frame-LEFT of her, within arm's reach, stands HER OWN EMPTY black swivel office chair with a five-star base, turned slightly away from the desk as if she has just stood up. In the lower-left part of the frame the near edge of HER desk: a grey desk top with two monitors showing soft blurred abstract shapes, a keyboard with blank keys and one black desk telephone with its handset resting on the cradle. BACKGROUND PEOPLE: in the mid-ground between her and the back wall, exactly SIX seated operators at their desks, each sitting on his or her own chair, each working with hands on the keyboard or mouse and eyes on the monitors, softly out of focus; every chair in the background carries a seated operator. The operators are adults of mixed ages in grey, beige or olive sweaters and white shirts; the men have grey or dark hair, the women have short hair or loose shoulder-length hair. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear; five fingers on each visible hand, two arms, two hands; upright posture; sides given as frame-left / frame-right; furniture solid; every surface, screen and paper shows plain unmarked texture or soft blurred shapes; static camera.
```

### 2.3 Negative prompt

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, glass door, handset in hand, phone in hand, raised hand, empty chair in the background, empty office chair without operator, unoccupied desk in the background, standing person in the background, second woman with a ponytail, woman with a bun, man in a light-blue shirt, tight close-up, figure cut by the frame edge, pasted-in look, cut-out outline, flat frontal lighting, mismatched lighting, sharp background
```

### 2.4 Attach (raw URLs)

Same matrix as block 31 (dependency matrix, brief 5.0: attaches no other block's result; status: gotowy), plus the rejected v1 as the reference for the face, pose and back wall that were TRUE (evaluation r1 FIX: „this version + widok_S_v5 + DYZURNA_30_3_4_lewo”).

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M02_PSE_SALA_PL_widok_S_v5.jpg (back wall; keep the glass doors out of frame)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DYZURNA_30_glowny.jpg (face, age, hair, clothes)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DYZURNA_30_3_4_lewo.jpg (three-quarter, looking frame-left)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/E01_SC08_UJ9-02_start.png (face, expression and back-wall window ONLY; its framing, empty background chairs and flat light are the errors)

### 2.5 Self-check before handing over

- [ ] **Framing:** medium-wide from mid-thigh up; she stands between about 55 % and 80 % of the width, fully inside the frame; static eye-level camera.
- [ ] **Empty chair and desk:** her own black swivel chair, empty, directly frame-LEFT of her; edge of her desk with 2 monitors, keyboard and desk phone (handset on the cradle) visible in the lower-left part.
- [ ] **No empty chairs in the background:** count every chair visible behind her; each one has a seated, working operator (V-42, V-59). Exactly 6 background operators, all seated, nobody standing.
- [ ] **Walls and colours:** back wall light-grey panels; interior window = 2 panes + 1 mullion; glass doors not visible; warm sun from frame-left also lights her hair, cheek and shoulder; no cut-out edge around her (zoom 2× on hair and shoulder).
- [ ] **Character:** face = DYZURNA_30_glowny; age about 30; high dark-brown ponytail; cream-white collared blouse; dark high-waisted trousers; hands empty and along the body, five fingers each if visible; lips together; gaze frame-left; upright, no bow.
- [ ] **Background people:** none looks like Marta (low bun, graphite zip jacket), Tomek (light-blue shirt, short brown tousled hair) or the duty officer herself (high ponytail, cream blouse) — zoom 2× on every face.
- [ ] **Phone side:** the desk telephone is on her desk with the handset on the cradle; she holds no phone.
- [ ] **Text:** screens, keyboard and phone unreadable (zoom 3×).
- [ ] N/A for this frame: free aisle on the right (UJ9-03 only).

### 2.6 File names

- `E01_SC08_UJ9-02_start_v2.png`
- report: `E01_SC08_UJ9-02_start_v2.md` (RUN: 2 of 5; `PRZEKAZANE DO CLAUDE — NIEZAAKCEPTOWANE`)

### 2.7 Where to save

Branch `claude/friendly-franklin-mn4e88`, folder `media/grafika_wyniki/E01_sc7_sc8/`, PNG and report in one commit; v1 stays untouched. Then add „Wynik Grafiki” under entry WIDEO-E01-K-002 in `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (path, commit, SHA-256, state).

---

## FRAME 3 — WIDEO-E01-K-003 — scene 8, UJ9-03 START (block 32, TRYB KLATEK; it also blocks the END frame) — DESK-PHONE VARIANT (ECHO-224)

> **Change (ECHO-224 = Q39 B, 2026-12-09) — trace „było → jest”:** było — variant A: medium-wide shot from the front-left of Marta's desk, like UJ7-02 but wider, a free aisle by the windows on the frame-RIGHT, Marta walks out of the frame on the RIGHT toward a wall telephone; the front wall (screen, speaker panel, the planned wall telephone) kept outside the frame so that D6 was not pre-empted (full earlier text of this section: commit `9e6e671`). Jest — **D6 is decided: there is no telephone on any wall.** Marta answers the black DESK telephone on the empty desk directly to her LEFT in her own console (as in `UJ7-01_start_v5.jpg`, accepted scene 6). New framing from behind-right, so that her whole path (stand up, two steps to the frame-LEFT) stays inside the frame. Source: shot card `KARTY_UJEC_scena6.md` UJ9-03 and A0.5; brief block 32.

> **Change (KARTY-sc8-D6B r2, 2026-12-09) — trace „było → jest”:** było — „Marta's desk (second row)”, camera „between the second and the third row … the third row stays behind the camera”, neighbour's chair „pushed in” → jest — per `UJ7-01_start_v5` (accepted): three occupied rows stand in front of Marta's console, so her console is the **fourth row** counted from the screen, the camera stands between the fourth and the fifth row, and the neighbour's empty chair stands **pulled back about 0.5 m** from its desk. Positive prompt below = brief block 32 start frame after the same change.

Rejected file: `media/grafika_wyniki/E01_sc7_sc8/E01_SC08_UJ9-03_start.png` (commit `b902682`, SHA-256 `8b9ce657…a176569`). New shot card: **medium-wide shot from behind and slightly to the right of Marta**, camera at standing eye height in the gap between Marta's fourth row (counted from the wall screen) and the fifth row behind it, about 2.5 m behind her chair [D6B r2: was „between the second and the third row”]; Marta in the RIGHT half, three-quarter from behind; the empty neighbouring desk with its black desk telephone in the centre-left; static camera. In the clip she turns her head over her right shoulder, puts the pen down (3.00 s), stands up so that her chair rolls back (3.80–4.73 s, measured on the effects stem of the accepted audio v3), takes two steps to the frame-LEFT and stops in front of the neighbour's desk telephone (END frame: her chair pushed back 0.5 m and empty, pen on her desk right of the keyboard, Marta standing at the neighbour's desk, right hand just above the handset that still lies on the hook).

### 3.1 What was wrong (evaluation r1, §3) and what applies now

| ID | Point | Wrong in v1 (evidence) | Required now (ECHO-224) |
|---|---|---|---|
| F1 | V-49 / V-51 (V-39) | Framing identical to UJ7-02, not wider; occupied desks at the right edge where Marta had to walk. | New camera from behind-right (see above). Her path goes to the frame-LEFT along her own console; the right edge may show working operators. |
| F2 | V-15 | Background operator in a light-blue collared shirt with short brown hair = looks like Tomek („second Tomek”, B-182). | Unchanged: every background person clearly different from Tomek, Marta and the duty officer. |
| F3 | V-52 / V-60 (D6) | Front wall visible with an empty place for the planned wall telephone. | Was: front wall outside the frame. Now: the front wall may be visible in the depth exactly as in scenes 3 and 6 (screen, cabinet, plant, speaker panel), with plain wall surface around them. |
| — | kept | Marta's face = MARTA_38_glowny, 38, low loose bun, graphite zip jacket with stand-up collar, dark T-shirt; 2 hands with 5 fingers; lips together; pen in her RIGHT hand; desk: 2 monitors, keyboard with blank keys, 1 mouse, ONE black desk phone at the RIGHT monitor, headset with microphone, black work smartphone; no beige private phone; chair pulled in. | Same. |

### 3.2 Positive prompt (= brief block 32, start frame)

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached input images. FORMAT: one single still image, landscape 16:9 widescreen (target 1920x1080); the picture fills the whole frame from edge to edge as one continuous film frame. TIME AND LIGHT: present day, Warsaw, late afternoon: cool working light of a large power-grid dispatch control room plus warm streaks of afternoon sunlight from the large windows. THE ROOM (power-grid dispatch control room, the same room as in the attached room images, fixed geography): on the FRONT WALL exactly ONE large wall screen showing a calm GREEN map of Poland with thin white grid lines; to the left of the screen, at the same wall, a grey metal TWO-DOOR cabinet with two vertical handles in the middle (closed) and a potted plant; to the right of the screen a black speaker panel; the rest of the front wall is a plain wall surface. The right side wall is a row of large windows with afternoon sun. Rows of desks face the screen; every desk has two monitors, a keyboard and exactly ONE black desk telephone; black swivel chairs. A free strip of floor runs between the front wall and the first row of desks; a central aisle with cable trays in the floor runs from the glass doors to the screen; a free aisle runs along the windows at the ends of the rows. The glass doors of the room are CLOSED. Every desk visible in the frame is occupied by a seated, working operator; the ONLY empty places are the desk immediately to Marta's LEFT in her own console (an absent colleague; its empty chair stands pulled back about 0.5 m from that desk, facing the desk, in front of its monitors) and Marta's own chair while she is away from it. Background operators are adults of mixed ages in grey or beige sweaters, olive shirts and white shirts, with grey hair, dark short hair or loose shoulder-length hair, clearly different from Marta, Tomek and the duty officer; they sit and stay softly out of focus. MARTA'S DESK (fourth row counted from the wall screen: three rows of occupied desks stand between her console and the screen, and one more occupied row stands behind her console; right half of the room, facing the screen): exactly two monitors showing only soft abstract blurred shapes, one keyboard with plain blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair. THE DESK TELEPHONE MARTA ANSWERS: on the empty desk immediately to Marta's LEFT, at the LEFT end of that desk next to its left monitor, about 20 cm from the front edge: a black office desk telephone, the same model as on every desk of the room (as in the attached scene-6 frames): a low, angled black base, the handset lying lengthwise on the hook along the LEFT side of the base, a black coiled spiral cord from the handset to the base, a keypad and a small grey display on the right part with plain blank keys, one small green line light. Marta's own desk keeps its own single black desk telephone next to her RIGHT monitor, in its place. CHARACTERS: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face, focused intelligent look, alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes. Her private phone stays inside her jacket pocket. SHOT (START FRAME): medium-wide shot from behind and slightly to the right of Marta: the camera stands at standing eye height in the gap between Marta's fourth row and the fifth row behind it, about 2.5 m behind Marta's chair; the fifth row stays behind the camera. Marta sits at her desk in the RIGHT half of the frame, seen in three-quarter view from behind, on her swivel chair pulled in to the desk, facing her monitors, the black pen in her RIGHT hand above the desk. In the centre-left of the frame, in the same console immediately to her LEFT, the empty desk of the absent colleague with its empty chair pulled back about 0.5 m from the desk, in front of its monitors, and its black desk telephone at the left end (handset on the hook, small green line light glowing). Beyond the left end of the console the central aisle with cable trays; in the depth at the upper left the wall screen with the green map; the windows with afternoon sun at the right. Focused, neutral face, mouth closed. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear of people and objects; all mouths CLOSED, lips together; five fingers on each visible hand, two arms and two hands per person; upright posture; sides are given as frame-left / frame-right (the viewer's left and right); furniture is solid and every person stays clear of it; every screen, paper, keyboard and phone button shows plain blank texture or soft blurred shapes; static camera.
```

### 3.3 Negative prompt

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wall telephone, wall-mounted phone, phone on the wall, telephone on the front wall, two wall screens, mirrored room, map of Japan, red or orange map, standing extras, open glass door, two desk phones on one desk, chair fallen over, person passing through a chair, Marta sitting on the neighbour chair, handset at the ear, light-blue shirt in the background, man with short brown hair in a light-blue collared shirt, second Tomek, background woman with a low bun, background woman with a high ponytail, cream blouse in the background, graphite jacket in the background, standing person in the background, beige phone case, phone in hand, pen in left hand, masculine face on Marta, Tomek's face on Marta, older-looking Marta
```

### 3.4 Attach (raw URLs)

Same as block 32 in the brief (dependency matrix, brief 5.0: block 32 START attaches no other block's result, status: gotowy; the END frame attaches this START, status: gotowy). Do NOT attach the rejected v1: its camera is the old variant.

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/scena5/klatki/UJ7-01_start_v5.jpg (accepted scene 6: the empty desk directly to Marta's LEFT with its black desk telephone; room orientation)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/scena5/klatki/S6-stanowisko_ref_v6.jpg (Marta's desk and the desk-telephone model)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M02_PSE_SALA_PL_popoludnie_v6.jpg (full room; board `REF_sala_pelna_FINAL_do_akceptacji.jpg` accepted as the base of scene 8, ECHO-225)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_tyl.jpg (three-quarter from behind)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_3_4_prawo.jpg (needed later when she turns her head)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_glowny.jpg (face, age, hair, clothes)

For the self-check only (do NOT attach to the generator, it would pull his face into the image): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/TOMEK_35_glowny.jpg

### 3.5 Self-check before handing over

- [ ] **Framing:** camera behind-right of Marta at standing eye height; Marta in the RIGHT half, three-quarter from behind; the fifth row (behind Marta's fourth row) is behind the camera [D6B r2: was „the third row”]; static camera.
- [ ] **Neighbour's desk:** directly to Marta's LEFT in the same console, centre-left of the frame, empty, its empty chair pulled back about 0.5 m from the desk and facing it, as in UJ7-01_start_v5 [D6B r2: was „chair pushed in”]; ONE black desk telephone at its LEFT end next to its left monitor, handset on the hook along the left side of the base, coiled black cord, small green light; free floor between the desks' edge and the chairs for two steps.
- [ ] **Walls:** no telephone on any wall; front wall (if visible in the depth) exactly as in scenes 3 and 6: one screen with the green map, the cabinet and plant on its left, the speaker panel on its right; windows with afternoon sun on the frame-right. Room not mirrored (compare with UJ7-01_start_v5).
- [ ] **Props:** 2 monitors, 1 keyboard with blank keys, 1 mouse on the right, exactly 1 black desk phone at Marta's RIGHT monitor, headset with microphone, 1 black work smartphone; no beige phone; chair pulled in; pen in her RIGHT hand.
- [ ] **Empty chairs in the background:** every other visible desk has a seated, working operator; nobody standing.
- [ ] **Marta vs Tomek:** Marta's face matches MARTA_38_glowny; zoom 2× on every background face: nobody in a light-blue shirt, nobody with Tomek's hair and collared shirt, no woman with a low bun or high ponytail.
- [ ] **Anatomy and mouth:** two hands with five fingers each (zoom 3×); lips together; upright, no bow.
- [ ] **Text:** screens, keyboard, phones unreadable (zoom 3×).

### 3.6 File names

- `E01_SC08_UJ9-03_start_v2.png`
- report: `E01_SC08_UJ9-03_start_v2.md` (RUN: 2 of 5; `PRZEKAZANE DO CLAUDE — NIEZAAKCEPTOWANE`)
- The END frame `E01_SC08_UJ9-03_koniec.png` is **not** made now; it waits for the internal verification of START v2 and will then use START v2 as its base (brief block 32, end-frame prompt).

### 3.7 Where to save

Branch `claude/friendly-franklin-mn4e88`, folder `media/grafika_wyniki/E01_sc7_sc8/`, PNG and report in one commit; v1 stays untouched. Then add „Wynik Grafiki” under entry WIDEO-E01-K-003 in `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (path, commit, SHA-256, state).

---

## 4. After the three frames

- Return a short list: file name → what differs from the prompt → your preliminary verdict.
- The frames then go to the **internal verification** (independent Evaluator r2 on the exact bytes, then a separate Final Control). Only that verification accepts or rejects them (ECHO-219). A rejection comes back as a new entry or note in the same register with evidence, and the next version gets `_v3`.
- This file (raw): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc7_sc8_poprawki.md
