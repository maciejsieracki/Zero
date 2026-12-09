# Instructions for the image chat: E01 scene 12 (Marta's living room, T-6) and insert T-5 (step by step)

Everything you need is in the GitHub repository `maciejsieracki/Zero`, branch `claude/friendly-franklin-mn4e88`. The owner will NOT download or attach any file by hand: fetch every file yourself from the raw URLs below. All files are loose in the repository (no zip package).

**Path to URL rule:** any path written in the brief (for example `media/referencje/postacie/MARTA_38_glowny.jpg`) becomes a raw URL by putting this prefix in front of it:

`https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/`

Example: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_glowny.jpg

**If the brief and the shot cards differ, the brief wins** (it is newer and already contains the corrections of section A0.3 of both cards).

## Step 1. Download the 12 STYL frames and look at them

Use them ONLY as the reference for the drawing style: line art, cel shading and the way backgrounds are painted. Do NOT take faces, ages, mouths or props from them: they show scenes 5 and 6 (Vera at 24, Dabrowski at 30, Marta at the power-grid control room). The `STYL_sc06_*` frames show Marta at the same age and in the same clothes as in scene 12, but her face still comes from the character references of step 3. Send them in two messages of 6 if one message cannot take 12 images.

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

- Brief: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc12_T5.md (page view: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc12_T5.md)

Read sections 0–8 of the brief (in Polish; the prompts are in English). Section 1 holds the base instruction: follow its English block as if the owner had pasted it. Sections 2–4 describe style, characters and locations, section 5 holds the blocks (base images and one block per shot), section 6 the open decisions, section 7 the file names.

**Numbers to check yourself:** scene 12 has 14 shots (UJ16-01…14) and insert T-5 has 6 shots (UJ14-01, -02, -03, -04, -05 and one combined clip UJ14-06/07): 20 shots = 20 start-frame prompts in the brief (blocks 1–20). End frames: 0. Base images: 3 (B1, BT1, BT2). Total: 23 images.

## Step 3. Characters in these sequences and their references

| Who | Where | MAIN reference (use first) | Other references to use | Warnings |
|---|---|---|---|---|
| **Marta**, 38, Karolina's mother | scene 12, blocks 1, 3, 5, 7, 9, 11, 14 | `MARTA_38_glowny.jpg` | `MARTA_38_profil_prawo.jpg`, `MARTA_38_3_4_prawo.jpg` (as each block lists) | Same face and clothes as in the finished scene 6 video (dark-graphite zip-up sweatshirt jacket, low loose bun). |
| **Karolina**, 19 | scene 12, blocks 1–4, 6, 8, 10, 14 (block 13: the start frame shows only the table with the plate and the fork; her hand enters in the video); T-5 blocks 19 (LEFT hand only) and 20 (phone in her LEFT hand at her LEFT ear, profile to frame-left) | `KAROLINA_19_glowny.jpg` | `KAROLINA_19_3_4_lewo.jpg`, `KAROLINA_19_profil_lewo.jpg` | Sleeves rolled up to mid-forearm. `AGA_P3_19_*` is another girl of the same age with dark hair: NOT Karolina, do not use. |
| **The epidemiologist**, a woman of about 50 | T-5 blocks 15–18 | `EPIDEMIOLOG_50_glowny.jpg` | `EPIDEMIOLOG_50_3_4_prawo.jpg` (blocks 15, 18) | `RZECZNICZKA_WHO_50_*` (WHO spokeswoman, same age) is NOT the epidemiologist. No microphone, no earpiece. |
| **Presenter on the living-room TV** | blocks B1, 1, 3, 14 | none | — | Only a tiny blurred picture on the TV screen, not a person in the room. `PREZENTERKA_35_40_*` (the T-10 presenter) is NOT used. |
| **Michal** | — | — | — | Never in the frame (he is only the sender of the message, added in editing). |

Character reference URLs:

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_profil_prawo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/MARTA_38_3_4_prawo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/KAROLINA_19_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/KAROLINA_19_3_4_lewo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/KAROLINA_19_profil_lewo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/EPIDEMIOLOG_50_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/EPIDEMIOLOG_50_3_4_prawo.jpg

**Location references.** Use them for the room layout, furniture, props, windows and light:

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M15_SALON_MARTY_widok_E.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M16_POKOJ_KAROLINY_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M16_POKOJ_KAROLINY_widok_E.jpg
- Chair pattern for BT1 and BT2 (accepted T-10 frame): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/wstawkaT10/klatki/T10-04_start_v4.jpg

Warnings: `M15_…_widok_E` is the ONLY master of Marta's living room; the other M15 views have a different furniture layout — do not use them. All M16 views show an open door or a door frame in the foreground: in blocks 19 and 20 the camera stands inside the room, the foreground is clear and the door is closed behind the camera. Do not use `M16_POKOJ_KAROLINY_zero_day.jpg` (another time and state of the room). From `T10-04_start_v4.jpg` take ONLY the look of the dark office chair: the presenter and the two sheets of paper on that desk do NOT belong to T-5.

## Step 4. Order of work

1. STYL frames (step 1), then the brief (step 2).
2. Send the „WKLEJ NAJPIERW” block from section 1 of the brief with the images listed under it; wait for „Ready”.
3. Base block **B1** (living room with the plate, fork, book and TV picture). Its result `E01_SC12_BAZA_salon_widok_E_DOMYSLNY.png` is an image YOU make; blocks 1–14 attach it as „wynik bloku B1”: use your own earlier result, not a repository file.
4. Blocks **1–14** (scene 12) in order.
5. Base blocks **BT1, BT2** (studio with the chair), then blocks **15–20** (insert T-5) in order. Blocks 15–18 attach your own BT1/BT2 results.
6. For each block: download every repository path in its „Dołącz” field (prefix rule), use the prompt and the negative prompt exactly as written, one start frame per block.

## Step 5. Dependent blocks (what you can make NOW)

**Nothing in this brief is BLOKADA and nothing has to wait: you can make all 23 images now** (5 with a plain name: BT1, BT2, blocks 15, 16, 18; 18 with `_DOMYSLNY`: B1, blocks 1–14, 17, 19, 20). A block that attaches the result of another block (for example B1 as the background) inherits that block's decisions. Each block header says either **NIEZALEŻNE** (independent: plain file name) or **ZALEŻNE OD …** (depends on open decisions: draw the default variant already written in the prompt and save the file with `_DOMYSLNY` before `.png`, exactly as the block's „Plik wyniku” line shows). If the owner decides otherwise, only the blocks of that decision will be redone. The matrix below is computed from the prompt text and is identical to the block headers:

| Block | Shot | Header marker | File name now |
|---|---|---|---|
| B1 | obraz bazowy | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_BAZA_salon_widok_E_DOMYSLNY.png` |
| 1 | UJ16-01 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-01_start_DOMYSLNY.png` |
| 2 | UJ16-02 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-02_start_DOMYSLNY.png` |
| 3 | UJ16-03 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-03_start_DOMYSLNY.png` |
| 4 | UJ16-04 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-04_start_DOMYSLNY.png` |
| 5 | UJ16-05 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-05_start_DOMYSLNY.png` |
| 6 | UJ16-06 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-06_start_DOMYSLNY.png` |
| 7 | UJ16-07 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-07_start_DOMYSLNY.png` |
| 8 | UJ16-08 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-08_start_DOMYSLNY.png` |
| 9 | UJ16-09 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-09_start_DOMYSLNY.png` |
| 10 | UJ16-10 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-10_start_DOMYSLNY.png` |
| 11 | UJ16-11 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-11_start_DOMYSLNY.png` |
| 12 | UJ16-12 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-12_start_DOMYSLNY.png` |
| 13 | UJ16-13 | ZALEŻNE OD S12-D1, S12-D2 | `E01_SC12_UJ16-13_start_DOMYSLNY.png` |
| 14 | UJ16-14 | ZALEŻNE OD S12-D1, S12-D2, D-T7-7 | `E01_SC12_UJ16-14_start_DOMYSLNY.png` |
| BT1 | obraz bazowy | NIEZALEŻNE | `E01_T05_BAZA_studio_glowny_krzeslo.png` |
| BT2 | obraz bazowy | NIEZALEŻNE | `E01_T05_BAZA_studio_widok_N_krzeslo.png` |
| 15 | UJ14-01 | NIEZALEŻNE | `E01_T05_UJ14-01_start.png` |
| 16 | UJ14-02 | NIEZALEŻNE | `E01_T05_UJ14-02_start.png` |
| 17 | UJ14-03 | ZALEŻNE OD T5-D3 | `E01_T05_UJ14-03_start_DOMYSLNY.png` |
| 18 | UJ14-04 | NIEZALEŻNE | `E01_T05_UJ14-04_start.png` |
| 19 | UJ14-05 | ZALEŻNE OD T5-D4, T5-D5, D-T7-7 | `E01_T05_UJ14-05_start_DOMYSLNY.png` |
| 20 | UJ14-06/07 | ZALEŻNE OD T5-D4, D-T7-7 | `E01_T05_UJ14-06-07_start_DOMYSLNY.png` |

Decisions (default variant = what the prompts already say):
- **S12-D1** (picture on the living-room TV: tiny blurred presenter at a desk with a plain dark band at the bottom): B1 and blocks 1–14 (blocks 2 and 4–13 through your attached B1 result).
- **S12-D2** (plate: untouched home-cooked dinner, gone cold, dish not named; the look from your B1 result stays the same in every later block): B1 and blocks 1–14 (directly or through your attached B1 result).
- **D-T7-7** (Karolina's phone: smooth unmarked light-blue back, rose-copper frame, dark screen — as in the finished scene 2 video): blocks 1, 2, 3, 8, 14, 19, 20.
- **T5-D3** (UJ14-03 on the same camera-1 axis as UJ14-02, closer framing): block 17.
- **T5-D4** (Karolina in her own room M16, on the edge of the bed, daylight): blocks 19, 20.
- **T5-D5** (phone insert generated, chat made of blank grey shapes): block 19.

## Step 6. Rules for every image (they override everything else)

- 16:9 landscape, about 1920x1080, full frame edge to edge.
- Every screen, paper and sign blank or blurred: the TV news bar, the „T-6” and „T-5” captions, the name „Michal”, 09:47 and the message text are added later in editing.
- Exactly the number of people the block states in the whole frame, each once; the only seats are those the block describes (no empty chair suggesting a missing person); no second copy of a person.
- Mouths closed on every start frame. Heads upright: people in this film greet only with words.
- Doors closed and out of the frame. Prop counts exactly as stated (one plate, one fork, one book, one phone).
- Colour and light exactly as in the attached location image; one clean version of the picture; only what the block describes; the framing exactly as the block's SHOT says, a framing of its own unless the block says it repeats one.
- Left and right are always from the viewer's point of view (frame-left, frame-right).

**What NOT to generate:** end frames, an extra frame for UJ14-07 (one combined clip, decision T5-D2), any image with readable text, any video or audio.

## Step 7. Check every image, then what to return

- After each image, check it with the procedure of `media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md`: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md — it was written for scenes 7–8: apply its procedure, checklist A–J, rules against self-deception, verdicts and report format, but take the location maps, character anchors and prop counts from sections 3–4 of THIS brief (not from its section 4). Fix and re-check before you hand an image over.
- Exactly **one image per message**, PNG. Under the image: the file name from the block's „Plik wyniku” line (pattern `E01_SC12_UJ16-04_start.png`, `E01_SC12_UJ16-01_start_DOMYSLNY.png`, `E01_T05_UJ14-01_start.png`, `E01_T05_UJ14-06-07_start_DOMYSLNY.png`; base images `E01_SC12_BAZA_salon_widok_E_DOMYSLNY.png`, `E01_T05_BAZA_studio_glowny_krzeslo.png`, `E01_T05_BAZA_studio_widok_N_krzeslo.png`), one line on anything that differs from the prompt, and your verification verdict.
- Then **wait for the word "dalej"** before the next block. If the owner writes what to fix, change only that.
- Results go to `media/grafika_wyniki/E01_sc12_T5/` in the repository (the folder is created with the first upload; pattern: https://github.com/maciejsieracki/Zero/tree/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8), each image with a verification report of the same name `.md`.
- **Your verdict is only a preliminary check (ECHO-219).** Acceptance or rejection is given only by Claude's internal verification; a note such as „accepted” in your report is not an acceptance.
- Remarks from the video team about frames are collected in one shared register (one entry per problem; answer in the same entry): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md)

## Step 8. If a file cannot be downloaded

Stop. Write the exact path or URL that failed and the error you got, then wait for the owner's answer. Do NOT guess what the file shows, do NOT replace it with another file and do NOT draw the block without it. A missing reference means **BLOKADA** for that block until the file is available.

## Other material you may look at (understanding only; the brief and its „Dołącz” fields always win)

Large videos may not open through the raw URL; then use the github.com page link; if that fails too, write which file failed and wait (step 8). Not a pattern: any folder `odrzucone/` and older versions of files.

- CURRENT scene 2, Nowy Swiat (Karolina, her olive jacket and her phone: rose-copper frame at about 40 s, light-blue back at about 47 s — decision D-T7-7): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4 (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4)
- CURRENT scene 6, power-grid control room (Marta's look): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v5.mp4 (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_SCENA06_ADAM_PSE_Marta_i_Karolina_v5.mp4)
- CURRENT T-10 TV news insert (the same studio; the presenter and the bar are NOT for T-5): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v8.mp4 (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v8.mp4)
- All character references (other people and ages too — use only the files named above): https://github.com/maciejsieracki/Zero/tree/claude/friendly-franklin-mn4e88/media/referencje/postacie
- All location references: https://github.com/maciejsieracki/Zero/tree/claude/friendly-franklin-mn4e88/media/referencje/miejsca

**Documents (text, in Polish):**

- shot cards, scene 12 (UJ16-…; section A0.3 overrides the rest): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_scena9.md (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_scena9.md)
- shot cards, insert T-5 (UJ14-…; section A0.3 overrides): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_wstawka_T5.md)
- readiness analysis of both sequences: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/ANALIZA_gotowosci_scena12_i_T5.md (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/ANALIZA_gotowosci_scena12_i_T5.md)
- scene numbering (film number versus old number): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/NUMERACJA_SCEN_E01.md
- error register (mistakes already made): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/REJESTR_BLEDOW_E01.md
- checklists the images are checked against: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/CHECKLISTY_KONTROLI_E01.md
- R01, character style spec: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/referencje/R01_postacie_E01_anime_spec.md
- R02, location style spec for scenes 1–10: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md
- A02, visual guide: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/pakiet/A02_przewodnik_wizualny.md
- A06, props and continuity bible (Karolina's phone): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/pakiet/A06_biblia_rekwizytow_i_ciaglosci.md
