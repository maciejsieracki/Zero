# Fix instructions for the image chat: E01 scenes 7 and 8, three rejected START frames (version 2)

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

Source matrix of block 1: M09 main image (the B1 result is not in the repository, so M09 is used, as block 1 allows). Added for this fix (evaluation r1 FIX: „this version + M09”): the rejected v1, only as the source of the board drawing.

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

Same matrix as block 31, plus the rejected v1 as the reference for the face, pose and back wall that were TRUE (evaluation r1 FIX: „this version + widok_S_v5 + DYZURNA_30_3_4_lewo”).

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

## FRAME 3 — WIDEO-E01-K-003 — scene 8, UJ9-03 START (block 32, TRYB KLATEK; it also blocks the END frame)

Rejected file: `media/grafika_wyniki/E01_sc7_sc8/E01_SC08_UJ9-03_start.png` (commit `b902682`, SHA-256 `8b9ce657…a176569`). Shot card: medium-wide shot from the front-left of Marta's desk, **like UJ7-02 but wider: desk, chair and a piece of the free aisle by the windows on the RIGHT are visible**; Marta in the RIGHT half; static camera. In the clip she turns her head, puts the pen down, stands up and walks out of the frame on the RIGHT along the free aisle (END frame: chair pushed back 0.5 m and empty, pen on the desk right of the keyboard, Marta at the right edge in the aisle, three-quarter from behind). **Orchestrator ruling (ECHO-219):** card and brief apply unchanged (variant A, no owner decision needed): new, wider framing with a free floor strip by the windows on the RIGHT, no occupied desks at the right edge; the wall telephone either as in the brief or that part of the wall out of frame; fix the Tomek look-alike. The note „owner accepted v4” in the v1 report was a preliminary check, not an acceptance.

**Choice made here:** the front wall (wall screen, speaker panel, wall telephone) is kept **outside the frame**. Reason: in v1 the empty place for the wall telephone was visible on the frame-LEFT, in the depth, while Marta must walk to the RIGHT (evaluation r1 F3). With the front wall out of frame the direction stays clean, and decision D6 is not pre-empted.

### 3.1 What was wrong (evaluation r1, §3)

| ID | Point | Wrong in v1 (evidence) | Required |
|---|---|---|---|
| F1 | V-49 / V-51 (V-39) | Framing identical to UJ7-02 (pixel difference only headset, pen, removed beige phone, hair), not wider. At the right edge (x 1450–1920) another row of desks with two seated operators; the windows are in the depth, not on the right. The END frame would walk Marta through occupied desks. | Camera pulled back, wider; right quarter of the frame = empty sunlit floor of the free aisle by the windows; next desks beyond the right edge. |
| F2 | V-15 | Background operator at x≈870–1000, y≈380–640: light-blue collared shirt, short brown hair = looks like Tomek („second Tomek”, B-182). | Every background person clearly different from Tomek, Marta and the duty officer. |
| F3 | V-52 / V-60 (D6) | Front wall visible top-left; after the speaker panel (x≈195–255) an empty wall (x≈255–330) where the brief puts the wall phone, with no phone; and that place is frame-left in the depth while Marta must go right. | Front wall (screen, panel, phone) outside the frame. |
| — | kept | TRUE in v1 and to keep: Marta's face = MARTA_38_glowny, 38, low loose bun, graphite zip jacket with stand-up collar, dark T-shirt; 2 hands with 5 fingers; lips together; right half, looking frame-left; pen in her RIGHT hand; desk: 2 monitors, keyboard with blank keys, 1 mouse, ONE black desk phone at the RIGHT monitor, headset with microphone on the desk, black work smartphone; no beige private phone; chair pulled in. | — |

### 3.2 Positive prompt

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached scene-6 frames S6-stanowisko_ref_v6 and UJ7-02_start_v6. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, the picture fills the whole frame from edge to edge. TIME AND LIGHT: present day, Warsaw, late afternoon in a large power-grid dispatch control room: cool working light of the room plus warm streaks of afternoon sunlight from the tall windows on the frame-RIGHT side, with warm sunlit patches on the floor. THE ROOM: the same room as in the attached scene-6 frames, in its original orientation: rows of desks with black swivel chairs, each desk with two monitors, a keyboard and a black desk phone; the side wall on the frame-RIGHT is a row of tall bright windows; along these windows, at the ends of the rows, runs a free aisle of empty sunlit floor tiles. The front wall of the room with the wall screen lies behind the frame-LEFT edge, outside the picture; the upper part of the frame shows the ceiling and the tops of the windows. CAMERA AND FRAMING: static camera at seated eye level at the front-left of Marta's desk, the same direction as in the attached UJ7-02 frame but pulled back and wider, so that Marta's whole desk, her chair and the floor around the chair are visible. Frame-LEFT third: Marta's desk with its two monitors showing soft blurred abstract shapes. Centre-right: Marta at her desk. Frame-RIGHT quarter, from about 75 percent of the width to the right edge: a clear band of empty, sunlit floor, the free aisle along the windows at the end of Marta's row, with the tall bright windows above it; the next desks of the room continue beyond the right edge of the frame. Between the right side of Marta's chair and this aisle lies an open strip of floor wide enough for one person to walk. BACKGROUND: in the mid-ground and background on the left and in the centre, further rows of desks; every visible desk has a seated, working operator, softly out of focus; the one empty place is the desk right next to Marta's desk on the frame-LEFT side, with its chair pushed in (an absent colleague). The background operators are adults of mixed ages in grey or beige sweaters, olive shirts and white shirts; the men have grey hair or dark hair and some wear headsets; the women have short hair or loose shoulder-length hair. MARTA'S DESK (second row, right half of the room, facing the front wall): exactly two monitors, one keyboard with blank keys, one mouse on the right, exactly ONE black desk telephone next to the RIGHT monitor, one black over-ear headset with a microphone lying on the desk, one black work smartphone lying on the desk; her black swivel chair pulled in to the desk. CHARACTER: Marta, a woman of 38 (the same woman as in the attached Marta images, same face): her own feminine face with a focused, intelligent look and alert brown eyes; dark-brown hair pinned up in a LOW loose bun with a few loose strands framing the face; a dark-graphite loose zip-up jacket with a stand-up collar over a dark T-shirt; dark straight trousers; dark shoes; her private phone stays inside her jacket pocket. SHOT (START FRAME): Marta in the RIGHT half of the frame, seated on her swivel chair pulled in to the desk, facing her monitors on the frame-LEFT, three-quarter view toward the camera, the black pen held in her RIGHT hand above the desk; focused, neutral face; mouth closed, lips together. RULES: EXACTLY ONE person in the foreground, each person appears ONCE; the area near the camera is clear; five fingers on each visible hand, two arms, two hands; upright posture; sides given as frame-left / frame-right; furniture solid; every surface, screen and paper shows plain unmarked texture or soft blurred shapes; static camera.
```

### 3.3 Negative prompt

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, two desk phones, chair fallen over, person passing through a chair, light-blue shirt, man with short brown hair in a light-blue collared shirt, second Tomek, background woman with a low bun, background woman with a high ponytail, cream blouse in the background, graphite jacket in the background, occupied desk at the right edge, operators at the right edge, desks blocking the aisle, crowded right side, standing person in the background, wall telephone, front wall, speaker panel, wall screen, map on the wall, mirrored room, same framing as UJ7-02, tight framing, beige phone case, phone in hand, pen in left hand, chair pushed back, masculine face on Marta, Tomek's face on Marta, older-looking Marta
```

### 3.4 Attach (raw URLs)

Same matrix as block 32, plus the rejected v1 only for Marta and her desk (evaluation r1: Marta, desk and props stay identical). Marta's images are the face source; the scene-6 frames are the room and desk canon.

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/scena5/klatki/S6-stanowisko_ref_v6.jpg (Marta's desk, canon of scene 6; windows and sunlit free floor on the right)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/scena5/klatki/UJ7-02_start_v6.jpg (camera direction this shot is derived from; the new frame is wider)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_glowny.jpg (face, age, hair, clothes)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_3_4_prawo.jpg (three-quarter; needed later when she turns her head)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/E01_SC08_UJ9-03_start.png (Marta's pose, pen and desk props ONLY; its framing, right-edge desks, Tomek look-alike and visible front wall are the errors)

For the self-check only (do NOT attach to the generator, it would pull his face into the image): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/TOMEK_35_glowny.jpg

### 3.5 Self-check before handing over

- [ ] **Framing:** visibly wider than UJ7-02 (lay v2 over UJ7-02: the whole desk, the whole chair and the floor around the chair are in frame); static camera at seated eye level from the front-left of the desk; Marta in the RIGHT half.
- [ ] **Free aisle on the right:** from about x = 1440 to x = 1920 empty sunlit floor of the aisle by the windows, with windows above it; no desk, chair or person in that band; open floor strip from the right side of her chair to the aisle (her END-frame path).
- [ ] **Walls and colours:** windows on the frame-right with warm afternoon sun; cool room light; front wall, wall screen, speaker panel and wall phone all outside the frame (V-60: that part may stay out of frame). Room not mirrored (compare with S6-stanowisko_ref_v6).
- [ ] **Props:** 2 monitors, 1 keyboard with blank keys, 1 mouse on the right, exactly 1 black desk phone at the RIGHT monitor, headset with microphone on the desk, 1 black work smartphone; no beige phone; chair pulled in; pen in her RIGHT hand.
- [ ] **Phone side:** the only phone at the desk stands next to the RIGHT monitor; no phone in her hand.
- [ ] **Empty chairs in the background:** every visible desk has a seated, working operator; the only empty place is the neighbouring desk on the frame-left with its chair pushed in; nobody standing.
- [ ] **Marta vs Tomek:** Marta's face matches MARTA_38_glowny and does not resemble TOMEK_35_glowny (feminine face, low bun, graphite jacket); zoom 2× on every background face: nobody in a light-blue shirt, nobody with Tomek's short brown tousled hair and collared shirt, no woman with a low bun or high ponytail.
- [ ] **Age:** Marta reads as 38 (adult, neither 25 nor 50); background people are adults of mixed ages.
- [ ] **Anatomy and mouth:** two hands with five fingers each (zoom 3×); lips together; looking frame-left; upright, no bow.
- [ ] **Text:** screens, keyboard, phone unreadable (zoom 3×).

### 3.6 File names

- `E01_SC08_UJ9-03_start_v2.png`
- report: `E01_SC08_UJ9-03_start_v2.md` (RUN: 2 of 5; `PRZEKAZANE DO CLAUDE — NIEZAAKCEPTOWANE`)
- The END frame `E01_SC08_UJ9-03_koniec.png` is **not** made now; it waits for the internal verification of START v2 and will then use START v2 as its base.

### 3.7 Where to save

Branch `claude/friendly-franklin-mn4e88`, folder `media/grafika_wyniki/E01_sc7_sc8/`, PNG and report in one commit; v1 stays untouched. Then add „Wynik Grafiki” under entry WIDEO-E01-K-003 in `media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md` (path, commit, SHA-256, state).

---

## 4. After the three frames

- Return a short list: file name → what differs from the prompt → your preliminary verdict.
- The frames then go to the **internal verification** (independent Evaluator r2 on the exact bytes, then a separate Final Control). Only that verification accepts or rejects them (ECHO-219). A rejection comes back as a new entry or note in the same register with evidence, and the next version gets `_v3`.
- This file (raw): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc7_sc8_poprawki.md
