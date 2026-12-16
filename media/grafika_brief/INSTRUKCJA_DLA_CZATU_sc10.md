# Instructions for the image chat: E01 scene 10 (old block P3, "betrayal"), step by step

> **ZERO-DOC-12/R1** · S10. Zachowaj pierwotne 22, jedną lampę wiszącą i widoczną tylko prawą dłoń przy zlewie w zbliżeniu. Wejście Agi od tyłu ramki, biurko nieruchome. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Version GRAF-sc10-KUCHNIA-ECHO229, round 1 (2026-12-09). It replaces the previous version in full. The kitchen is the SAME kitchen as in scene 7 (owner decision ECHO-229); Vera's office is made first as four reference images BV1-BV4 for the owner to accept (owner decision ECHO-228).

Everything you need is in the GitHub repository `maciejsieracki/Zero`, branch `claude/friendly-franklin-mn4e88`. The owner will NOT download or attach any file by hand: fetch every file yourself from the raw URLs below.

**Path to URL rule:** any repository path written in the brief becomes a raw URL the same way as in this example; replace the part after the branch name `friendly-franklin-mn4e88/` (here `media/referencje/postacie/VERA_P3_49_glowny.jpg`) with the path you need:

Example: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg

## Step 1. Download the 12 STYL frames and look at them

Use them ONLY as the reference for drawing style, light and colour (line art, shading, palette). Faces, ages, places, mouths and props come only from the character and place images of each block. The STYL frames come from scenes 5 and 6 (Vera and Marek much younger, from an earlier time, and another character with a phone): take nothing else from them. Attach all 12 to every block.

- S01: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t010.5s.png
- S02: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t040.0s.png
- S03: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t050.0s.png
- S04: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t076.0s.png
- S05: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t084.0s.png
- S06: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc05_t100.0s.png
- S07: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t001.5s.png
- S08: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t006.0s.png
- S09: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t012.0s.png
- S10: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t040.0s.png
- S11: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t057.0s.png
- S12: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/STYL/STYL_sc06_t069.0s.png

## Step 2. Download the brief, then read it

- Brief: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md (page view: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc10_P3.md)

The brief is in Polish; the prompts inside it are in English. Section 2 holds the base instruction: follow its English block as if the owner had pasted it. Section 5 holds the location maps, section 6 the block dependency matrix (the same as step 5 below), section 7 the ready blocks (1-4, base images K1-K3, kitchen blocks 5-26), section 8 the office reference images BV1-BV4, section 9 the office blocks 27-45 (ON HOLD, no prompts).

Counts: the shot cards have 45 shots. This version has prompts for 3 kitchen base images (K1-K3), 4 office reference images (BV1-BV4), 26 start frames (blocks 1-26) and 1 end frame (block 9, UJ11-08b) = 34 images. Blocks 27-45 (19 office shots) are ON HOLD.

## Step 3. Characters in this scene and their references

Use ONLY these files for faces, hair, body and clothing. The main image of each person is the `_glowny` file; the other views help with turned heads and backs.

| Who | Look in scene 10 | Main image | Other views |
|---|---|---|---|
| **Vera** (the mother, a middle-aged woman) | light-blond hair with grey strands in a low bun; black blazer, cream blouse | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_lewo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_3_4_prawo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P3_49_tyl.jpg |
| **Aga** (Vera's grown-up daughter, a first-year university student) | dark-brown chin-length bob; taupe sweater, jeans, white sneakers | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_lewo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_3_4_prawo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_tyl.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_P3_19_sylwetka.jpg |
| **Marek Dabrowski** (Vera's husband, a grey-haired middle-aged man) | short grey hair; navy V-neck sweater over a cream shirt | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_3_4_lewo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P3_55_tyl.jpg |
| **The doctoral student** (only block 2, seen through a door gap; a young woman) | ash-blond shoulder-length hair; cream linen blouse | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DOKTORANTKA_P3_27_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DOKTORANTKA_P3_27_3_4_prawo.jpg |

References of other ages exist in the same folder; use only the files in this table: `VERA_P1_24_*`, `VERA_P2_35_*`, `VERA_P4_52_*`, `VERA_dzis64_*`, `AGA_dzis34_*`, `DABROWSKI_P1_30_*`, `DABROWSKI_P2_41_*` are other scenes. Vera and the doctoral student are both blond: they are never in the same frame.

**Where people stand (left and right are FRAME-left and FRAME-right, as in scene 7):** corridor: Vera LEFT. Kitchen in the evening: Aga LEFT (refrigerator, stove, the left chair near the doorway), Vera RIGHT on the back chair in front of the dresser, looking LEFT. Kitchen at night: Vera LEFT on the same back chair, Marek RIGHT at the sink under the window, Vera looking RIGHT.

## Step 4. Location references and what to use each one for

**Corridor and Marek's office (blocks 1-4):**

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_glowny.jpg (corridor; the nearest door in it has a cork board: in this scene the doors are plain)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M03_UW_KORYTARZ_WYDZIALU_widok_W.jpg (corridor windows, background of block 3)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/blokP1/klatki/UJ3-01_start_v3.jpg (accepted scene-5 frame: the look of the corridor doors; the person in it is a much younger Vera: take only the doors)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_glowny.jpg (Marek's office seen from the door)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M04_UW_GABINET_DABROWSKIEGO_widok_N.jpg (office window wall)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/blokP1/klatki/UJ3-10_start.jpg (accepted scene-5 frame of the same office; the people in it are much younger: take only the room)

**Kitchen (base images K1-K3, blocks 5-26) — the SAME kitchen as in scene 7 (ECHO-229).** One rule only:

1. Download https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg .
2. Mirror it left-to-right ONCE yourself and attach the result as `M10_mirrored.png` to every kitchen block. Every kitchen prompt says "the attached kitchen image M10_mirrored.png, already mirrored — use as is": do not mirror it a second time.
3. Check after mirroring: the electric stove with the kettle is at the LEFT edge, the window with curtains and the sink at the RIGHT, the round table with exactly 3 chairs at the right. Use no other kitchen image of the M10 set.

Continuity pattern = accepted frames of scene 7 (room, colour, light; Vera in them is younger and dressed differently: take only the room):

| Frame | Status | Camera | URL |
|---|---|---|---|
| UJ8-22 | FC P01-b: ACCEPTED | KC (from the table toward the stove, medium) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-22_start.png |
| UJ8-26 | FC P01-c: ACCEPTED | KC closer (shelf and refrigerator behind) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-26_start.png |
| UJ8-30 | FC P01-c: ACCEPTED | KC (medium, wider than UJ8-26) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-30_start.png |

Kitchen map (camera KA, after mirroring): LEFT an electric stove with round coil hotplates and knobs on its back panel (no flame anywhere), one cream pot and a black kettle; a wall shelf with a cutting board and a bowl above; a counter with drawers. Back-left a cream refrigerator, handle at the RIGHT edge of its door, hinges left, so the door opens to the LEFT. Back wall from left to right: a red wall hanging, a small landscape picture, a light switch, an open doorway without a door leaf into a short hallway whose far door is closed, a dresser. Right wall: a window with curtains, the sink cabinet, a bin. A rug in the middle. Right: a round table with exactly 3 chairs (left chair on the doorway side, back chair in front of the dresser, front-right chair near the sink). The scene-7 child's high chair is gone (Aga is grown up): clean floor in its place.

Base images: K1 (evening, wide KA), K2 (evening, KC from the table toward the stove), K3 (night, wide KA). They are images YOU make in this chat; later blocks attach them as "wynik bloku K1/K2/K3" (= your own earlier result, not a repository file).

**Vera's office (BV1-BV4, blocks 27-45):** the repository has no image of this room. Make the four reference images BV1-BV4 exactly as section 8 of the brief describes (the back wall is plain, without a window). Send them to the owner and wait for the owner's acceptance. Blocks 27-45 are ON HOLD: they have no prompt yet ("czeka na akceptację BV1–BV4 przez właściciela").

## Step 5. Block dependency matrix and the order of work

Columns: block · shot · attaches (results of other blocks from this chat) · open decisions · status. Status GOTOWY = ready to generate after the readiness gate; WZORZEC DO AKCEPTACJI = generate, then the owner must accept the result before any block attaches it; ON HOLD = no prompt, do not generate. A block inherits the status of every block whose result it attaches. This table is identical to section 6 of the brief, to the block headers in the brief and to section A0.6 of the shot cards.

| Blok | Ujęcie | Dołącza (wyniki bloków) | Decyzje otwarte | Status |
|---|---|---|---|---|
| K1 | — | — | — | GOTOWY |
| K2 | — | K1 | — | GOTOWY |
| K3 | — | K1 | — | GOTOWY |
| BV1 | — | — | P3-D12 | WZORZEC DO AKCEPTACJI |
| BV2 | — | BV1 | P3-D12 | WZORZEC DO AKCEPTACJI |
| BV3 | — | BV1, BV2 | P3-D12 | WZORZEC DO AKCEPTACJI |
| BV4 | — | BV1, BV2 | P3-D12 | WZORZEC DO AKCEPTACJI |
| 1 | UJ11-01 | — | P3-D3, P3-D5 | GOTOWY |
| 2 | UJ11-02 | — | P3-D4, P3-D6 | GOTOWY |
| 3 | UJ11-03 | — | P3-D3, P3-D5 | GOTOWY |
| 4 | UJ11-04 | — | P3-D3, P3-D5 | GOTOWY |
| 5 | UJ11-05 | K1 | P3-D5, P3-STR | GOTOWY |
| 6 | UJ11-06 | K1 | P3-D5, P3-STR | GOTOWY |
| 7 | UJ11-07 | K1 | P3-D5, P3-STR | GOTOWY |
| 8 | UJ11-08a | K2 | P3-STR | GOTOWY |
| 9 | UJ11-08b | K1 | P3-D5, P3-D13, P3-STR | GOTOWY |
| 10 | UJ11-09 | K1 | P3-STR | GOTOWY |
| 11 | UJ11-10 | K1 | P3-D5, P3-STR | GOTOWY |
| 12 | UJ11-11 | K1 | P3-D13, P3-STR | GOTOWY |
| 13 | UJ11-12 | K1 | P3-D5, P3-STR | GOTOWY |
| 14 | UJ11-13 | K1 | P3-STR | GOTOWY |
| 15 | UJ11-14 | K1 | P3-D5, P3-STR | GOTOWY |
| 16 | UJ11-15 | K1 | P3-D5, P3-D13, P3-STR | GOTOWY |
| 17 | UJ11-16 | K3 | P3-D5, P3-D6, P3-STR | GOTOWY |
| 18 | UJ11-17 | K3 | P3-D5, P3-STR | GOTOWY |
| 19 | UJ11-18 | K3 | P3-D6 | GOTOWY |
| 20 | UJ11-19 | K3 | P3-D5, P3-STR | GOTOWY |
| 21 | UJ11-20 | K3 | P3-D6 | GOTOWY |
| 22 | UJ11-21 | K3 | P3-D6 | GOTOWY |
| 23 | UJ11-22 | K3 | P3-D5, P3-STR | GOTOWY |
| 24 | UJ11-23 | K3 | P3-D5, P3-STR | GOTOWY |
| 25 | UJ11-24 | K3 | P3-D6 | GOTOWY |
| 26 | UJ11-25 | K3 | — | GOTOWY |
| 27 | UJ11-26 | BV1 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 28 | UJ11-27 | BV1 | P3-D5, P3-D12, P3-D14, P3-STR | ON HOLD |
| 29 | UJ11-28 | BV3 | P3-D12, P3-STR | ON HOLD |
| 30 | UJ11-29 | BV3 | P3-D12, P3-STR | ON HOLD |
| 31 | UJ11-30 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 32 | UJ11-31 | BV3 | P3-D12, P3-STR | ON HOLD |
| 33 | UJ11-32 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 34 | UJ11-33 | BV3 | P3-D12, P3-STR | ON HOLD |
| 35 | UJ11-34 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 36 | UJ11-35 | BV4 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 37 | UJ11-36 | BV4 | P3-D12, P3-STR, Q83 | ON HOLD |
| 38 | UJ11-37 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 39 | UJ11-38 | BV3 | P3-D12, P3-STR | ON HOLD |
| 40 | UJ11-39 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 41 | UJ11-40 | BV4 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 42 | UJ11-41 | BV3 | P3-D12, P3-STR | ON HOLD |
| 43 | UJ11-42 | BV2 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 44 | UJ11-43 | BV4 | P3-D5, P3-D12, P3-STR | ON HOLD |
| 45 | UJ11-44 | BV2, BV4 | P3-D5, P3-D12, P3-STR | ON HOLD |

Open decisions: the prompts already hold the default variant (variant A of the owner's decision sheet). While a decision listed for a block is open, add `_DOMYSLNY` to the file name before `.png` (for example `E01_SC10_UJ11-01_start_DOMYSLNY.png`). Decision codes in the table: P3-D3 which door is Marek's office; P3-D4 Marek's office unchanged; P3-D5 Vera's hair colour; P3-D6 Marek's clothes; P3-D12 photo frames in Vera's office; P3-D13 the tea towel after the pot is moved; P3-D14 the photo in UJ11-27; P3-STR (Q49) Vera's and Aga's clothes, the same outfit in the kitchen and in the office (default); Q83 the length of UJ11-36, 12 s (default, affects only the clip).

Order of work:

1. Steps 1-4 (STYL frames, brief, characters, places, `M10_mirrored.png`).
2. Wait for the owner's word that the readiness gate is passed (brief section 13).
3. Blocks 1-4 (corridor, door gap).
4. K1, then K2 and K3; then blocks 5-26 in order, each with its base image attached.
5. BV1, then BV2, then BV3 and BV4: send them for the owner's acceptance.
6. Blocks 27-45: ON HOLD. Make nothing for them until the owner publishes their prompts after accepting BV1-BV4.
7. Block 9 is in frame mode (start + end): two separate images, each in its own message.

## Step 6. Rules for every image (they override everything else)

- 16:9 landscape, 1920x1080, the picture fills the whole frame.
- Plain unmarked surfaces wherever text could appear.
- Exactly the number of people the block states for the whole frame.
- Mouths closed in every start frame; upright posture; everyone looks at what the block names.
- Left and right are always from the viewer's point of view (frame-left, frame-right).
- Positive prompts describe what is there; everything to avoid is only in the negative prompt.

## Step 7. Check every image before you send it

Apply the verification checklist: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md

For scene 10 use its procedure and checklist unchanged, with the maps, characters and prop counts of the scene-10 brief (sections 4-5). For every kitchen image also compare with `M10_mirrored.png` and the frames UJ8-22, UJ8-26, UJ8-30: stove LEFT, refrigerator opening to the left, 3 complete chairs. Write the result (TRUE/FALSE per point, verdict) under the image.

## Step 8. What to return after each image

- Exactly one image per message, PNG.
- Under the image: the file name from the block's "Plik wyniku" line (with `_DOMYSLNY` while a decision is open), one line on anything that differs from the prompt, and the verification result.
- Then wait for the word "dalej" before the next block. If the owner writes what to fix, change only that.
- The owner uploads finished images and their reports to `media/grafika_wyniki/E01_sc10/` (pattern: `media/grafika_wyniki/E01_sc7_sc8/`).
- Remarks from the video team go to one shared register: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md

## Step 9. If a file cannot be downloaded or is missing

Stop. Write the exact URL that failed and the error, then wait for the owner's answer. Make the block only with every file it lists.

## Other material you may read (text, in Polish)

- shot cards for scene 10 (section A0.6 is the binding summary): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_P3.md
- shot cards for scene 7 (section 1, kitchen map): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_P2.md
- scene numbering: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/NUMERACJA_SCEN_E01.md
- error register: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/REJESTR_BLEDOW_E01.md
- checklists: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/CHECKLISTY_KONTROLI_E01.md

**Not a pattern:** any folder named `odrzucone/`, older versions of files, and every reference of another age listed in step 3.
