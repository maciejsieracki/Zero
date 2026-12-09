# Instructions for the image chat: E01 scene 10 (old block P3, "betrayal"), step by step

Everything you need is in the GitHub repository `maciejsieracki/Zero`, branch `claude/friendly-franklin-mn4e88`. The owner will NOT download or attach any file by hand: fetch every file yourself from the raw URLs below.

**Path to URL rule:** any path written in the brief (for example `media/referencje/postacie/VERA_P3_49_glowny.jpg`) becomes a raw URL by putting this prefix in front of it:

`https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/`

Example: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg

## Step 1. Download the 12 STYL frames and look at them

Use them ONLY as the reference for drawing style, light and colour (line art, shading, palette). Do NOT take faces, ages, places, open mouths or props from them: they come from scenes 5 and 6, where Vera is 24 and Dabrowski is 30, and Marta (another character) holds a phone. Scene 10 needs Vera at about 49, Aga at 19, Marek at about 55 and a doctoral student at about 27.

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

## Step 2. Download the brief, then read it

- Brief: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md (page view: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md)

The brief is in Polish; the prompts inside it are in English. Read sections 1–7. Section 1 holds the base instruction: follow its English block as if the owner had pasted it. Section 2 is style and the rules, section 3 the characters, section 4 the locations (with fixed maps), section 5 the blocks (base images K1–K3 and BV1–BV4, then shot blocks 1–45), section 6 the open decisions, section 7 the file names.

Counts: the shot cards have **45 shots**; the brief has **45 start-frame prompts** (one per shot) and **2 end-frame prompts** (UJ11-08b and UJ11-35).

## Step 3. Characters in this scene and their references

Use ONLY these files for faces, age, hair, body and clothing. The main image of each person is the `_glowny` file; the other views help with turned heads and backs.

| Who | Age in scene 10 | Main image | Other views used by the blocks |
|---|---|---|---|
| **Vera** (the mother; always frame-LEFT) | about 49; light-blond hair with grey strands in a low bun; black blazer, cream blouse | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_tyl.jpg |
| **Aga** (her daughter; always frame-RIGHT) | 19; dark-brown chin-length bob; taupe sweater, jeans | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_tyl.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_sylwetka.jpg |
| **Marek Dabrowski** (Vera's husband; always frame-RIGHT) | about 55; short grey hair; navy V-neck sweater over a cream shirt | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_tyl.jpg |
| **The doctoral student** (only block 2, seen through a door gap) | about 27; ash-blond shoulder-length hair; cream linen blouse | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DOKTORANTKA_P3_27_3_4_prawo.jpg |

**Warning — references of other ages exist in the same folder. Never use them for scene 10:** `VERA_P1_24_*`, `VERA_P2_35_*`, `VERA_P4_52_*`, `VERA_dzis64_*`, `AGA_dzis34_*`, `DABROWSKI_P1_30_*`, `DABROWSKI_P2_41_*`; small Aga (scene 7) does not appear here. Vera and the doctoral student are both blond: they are never in the same frame.

## Step 4. Location references and what to use each one for

Use them for room layout, furniture, doors, windows and light. The brief's maps (section 4) win over any image that disagrees.

**Corridor and Marek's office (blocks 1–4) — usable now:**

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg (corridor; NOTE: the cork board on the nearest door must NOT be drawn)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_widok_W.jpg (corridor windows, background of block 3)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/blokP1/klatki/UJ3-01_start_v3.jpg (accepted frame from scene 5: the correct look of the corridor doors — frosted glass pane, hinges left, lever handle right; the person in it is Vera at 24: do not copy her)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg (Marek's office seen from the door)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_widok_N.jpg (office window wall)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/blokP1/klatki/UJ3-10_start.jpg (accepted frame from scene 5: the same office; the people in it are 25 years younger (scene 5 → scene 10 = 25 years): do not copy them)

**Kitchen (base blocks K1–K3, shot blocks 5–26) — WAIT for the owner's word that decision P3-D2 is made.** The stove is ELECTRIC (round hotplates, as in the main kitchen image; decision P3-D11, default variant): the east view shows gas burners — replace them, never draw a flame.

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_E.jpg (evening wide shots; base of K1)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_N.jpg (window wall; base of K2)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_S.jpg (wall with the doorway; background of close-ups)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_widok_W.jpg (night wide shots; base of K3; the refrigerator on its back wall must be removed)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg (the city view in the window, block 26)

The child's high chair in all kitchen images must NOT appear (Aga is 19).

**Vera's office (base blocks BV1–BV4, shot blocks 27–45) — BLOCKED (BLOKADA):** there is no reference image of this room in the repository (decision P3-D1). Do NOT generate BV1–BV4 or blocks 27–45, and do NOT invent the room, until the owner writes that P3-D1 is decided.

## Step 5. Open decisions, which blocks they touch, and the order of work

Every block header in the brief lists ALL the open decisions its prompt depends on ("Decyzje: ..."). The full list (brief section 6):

| Decision | What it is | Default variant written in the prompts | What you do while it is open |
|---|---|---|---|
| P3-D1 | a reference image for Vera's office (none exists) | — | **BLOKADA: do not generate** |
| P3-D2 | kitchen continuity with scene 7 (mirror, number of chairs) | the scene-10 card: not mirrored, 4 chairs | **wait for the owner's word** |
| P3-D3 | which corridor door is Marek's office | the second door on the right | default variant, file `_DOMYSLNY` |
| P3-D4 | Marek's office unchanged after 25 years | unchanged | default variant, file `_DOMYSLNY` |
| P3-D5 | Vera's hair colour at 49 | as in `VERA_P3_49_*` | default variant, file `_DOMYSLNY` |
| P3-D6 | Marek's clothes at 55 | as in `DABROWSKI_P3_55_*` (navy V-neck sweater) | default variant, file `_DOMYSLNY` |
| P3-D7 | language of the office dialogue | audio only, no image block | — |
| P3-D11 | gas or electric stove | **electric** (as in the scene 7–8 kitchen); no flame anywhere | default variant, file `_DOMYSLNY` |
| P3-D12 | number of frames on the wall of Vera's office | UJ11-26: 3 frames; from UJ11-28: 1 frame + 2 lighter rectangles | default variant, file `_DOMYSLNY` |
| P3-D13 | where the dish towel lies after the pot is carried | folded on the table next to the pot | default variant, file `_DOMYSLNY` |
| P3-D14 | UJ11-27: how the photograph is "turned away" | camera along the wall, only edge and back of the frame | default variant, file `_DOMYSLNY` |

P3-D8, P3-D9 and P3-D10 are not used (a gap in the numbering).

**Block × decision matrix** (the same in the brief, the shot cards and the readiness analysis):

| Blocks | Decisions |
|---|---|
| K1–K3 | P3-D2, P3-D11 |
| BV1–BV4 | P3-D1, P3-D12 |
| 1, 3, 4 | P3-D3, P3-D5 |
| 2 | P3-D4, P3-D6 |
| 5–26 | P3-D2, P3-D11; also P3-D5: 5, 6, 7, 9, 11, 13, 15, 16, 17, 18, 20, 23, 24; P3-D6: 17, 19, 21, 22, 25; P3-D13: 9, 12, 16 |
| 27–45 | P3-D1, P3-D12; also P3-D5: 27, 28, 31, 33, 35, 36, 38, 40, 41, 43, 44, 45; P3-D14: 28 |

No block is free of open decisions. **Rule:** without a decision, generate the default variant described in the block and add `_DOMYSLNY` to the file name before `.png` (for example `E01_SC10_UJ11-01_start_DOMYSLNY.png`). Exceptions: P3-D1 = never generate; P3-D2 = wait.

Order of work:

1. STYL frames (step 1), brief sections 1–7 (step 2), characters (step 3).
2. Section 5, **blocks 1–4** in order (corridor, door gap), default variant, files `_DOMYSLNY`. For each block: download every repository path in its „Dołącz” field (prefix rule), use the prompt and the negative prompt exactly as written.
3. Only after the owner writes that **P3-D2** is decided: **K1, K2, K3**, then **blocks 5–26** (other open decisions: default variant, `_DOMYSLNY`). Results of K1–K3 (`E01_SC10_BAZA_*.png`) are images YOU make; later blocks attach them as „wynik bloku …”: use your own earlier result, not a repository file.
4. Only after the owner writes that **P3-D1** is decided: **BV1–BV4**, then **blocks 27–45** (other open decisions: default variant, `_DOMYSLNY`).
5. Blocks marked TRYB KLATEK (start + koniec) — blocks 9 (UJ11-08b) and 36 (UJ11-35): start frame and end frame as two separate images, each in its own message.

## Step 6. Rules for every image (they override everything else)

- 16:9 landscape, about 1920x1080, no black bars and no frames.
- No text, letters, numbers, logos or captions anywhere.
- Exactly the number of people the block states for the whole frame (field „Liczba osób na klatce startowej”); no extra people.
- Mouths closed in every frame.
- No bowing, not even a small head bow; nobody looks at the camera.
- Left and right are always from the viewer's point of view (frame-left, frame-right).
- Corridor doors: hinges on the left, lever handle on the right, frosted pane, no notice boards (decision ECHO-142).

## Step 7. Check every image before you send it

After each image, apply the verification checklist: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md

It was written for scenes 7–8; for scene 10 use its procedure and checklist A–J unchanged, but take the location maps, character anchors and prop counts from sections 3–4 of the scene-10 brief (not from its section 4). Write the result (TRUE/FALSE per point, verdict) under the image. If a point fails, fix the image before sending it as final.

## Step 8. What to return after each image

- Exactly **one image per message**, PNG.
- Under the image: the file name from the block's „Plik wyniku” line (pattern `E01_SC10_UJ11-03_start.png`, `E01_SC10_UJ11-08b_koniec.png`; while a decision of the block is open: `E01_SC10_UJ11-03_start_DOMYSLNY.png`, see step 5), one line on anything that differs from the prompt, and the verification result.
- Then **wait for the word "dalej"** before the next block. If the owner writes what to fix, change only that.
- The owner uploads the finished images and their verification reports to `media/grafika_wyniki/E01_sc10/` (same pattern as `media/grafika_wyniki/E01_sc7_sc8/`).
- Remarks from the video team about frames go to ONE shared register, one entry per problem: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md). Do not create a second file.

## Step 9. If a file cannot be downloaded or is missing

Stop. Write the exact path or URL that failed and the error you got, then wait for the owner's answer. Do NOT guess what the file shows, do NOT replace it with another file and do NOT draw the block without it. A missing reference means **BLOKADA** for that block (this already applies to Vera's office, step 4).

## Other material you may read (text, in Polish)

- shot cards for scene 10 (UJ11-…), the source of the blocks: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_P3.md
- readiness analysis of scene 10: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/ANALIZA_gotowosci_scena10_P3.md
- scene numbering (film number versus old number): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/NUMERACJA_SCEN_E01.md
- error register (mistakes already made): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/REJESTR_BLEDOW_E01.md
- checklists the finished images are checked against: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/CHECKLISTY_KONTROLI_E01.md
- character style spec R01: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/referencje/R01_postacie_E01_anime_spec.md
- location style spec R02: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md
- finished scene 5 (the same corridor and office 25 years earlier; style and door continuity only): https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_SCENA05_ADAM_UW_Vera_i_Dabrowski_v7.mp4

**Not a pattern:** any folder named `odrzucone/`, older versions of files, and every reference of another age listed in step 3.
