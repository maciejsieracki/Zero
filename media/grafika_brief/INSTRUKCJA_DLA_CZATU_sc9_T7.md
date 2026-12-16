# Instructions for the image chat: E01 scene 9 (Oslo, T-8) and insert T-7 (step by step)

> **ZERO-DOC-12/R1** · S09. Usuń przekładanie dokumentów, wydłuż czytanie o 36 klatek. Spokojny wydech. T−7 zamyka odcinek 2 po S11. Polsat, TVN24 i CNN kolejno z głosem. Różne studia i budynki. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Everything you need is in the GitHub repository `maciejsieracki/Zero`, branch `claude/friendly-franklin-mn4e88`. The owner will NOT download or attach any file by hand: fetch every file yourself from the raw URLs below. All files are loose in the repository (no zip package).

**Path to URL rule:** any path written in the brief (for example `media/referencje/postacie/VERA_dzis64_glowny.jpg`) becomes a raw URL by putting this prefix in front of it:

`https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/`

Example: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_dzis64_glowny.jpg

## Step 1. Download the 12 STYL frames and look at them

Use them ONLY as the reference for the drawing style: line art, cel shading and the way backgrounds are painted. Do NOT take faces, ages, mouths, props or the colour palette from them: they show other characters (Vera at 24, Dabrowski at 30, Marta) in warm Warsaw light, while scene 9 is a cold night in Oslo with Vera at 64. Send them in two messages of 6 if one message cannot take 12 images.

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

- Brief: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md (page view: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc9_T7.md)

Read sections 0–8 of the brief (in Polish; the prompts are in English). Section 1 holds the base instruction: follow its English block as if the owner had pasted it. Sections 2–4 describe style, characters and locations, section 4A the profile photo FA (an image for the owner's acceptance), section 5 holds the blocks (base images and one block per shot), section 6 the open decisions, section 7 the file names.

**Numbers to check yourself:** scene 9 has 12 shots (UJ13-01…12) and insert T-7 has 7 shots (UJ10-01…07): 19 shots; 17 start-frame prompts in the brief, because blocks 7 and 9 (UJ13-07, UJ13-09) are ON HOLD with no prompt. Plus one profile-photo image FA (section 4A). One end frame (UJ13-10). Five base images (B1, B2, BT1, BT2, BT3).

## Step 3. Characters in these sequences and their references

| Who | Where | MAIN reference (use first) | Other references to use | Warnings |
|---|---|---|---|---|
| **Vera**, 64, scientist, alone in her Oslo flat | scene 9, every shot with a person | `VERA_dzis64_glowny.jpg` | `VERA_dzis64_3_4_lewo.jpg` (face turned to frame-left: shots UJ13-01, -03, -06, -08), `VERA_dzis64_profil_lewo.jpg` (UJ13-12), `VERA_dzis64_tyl.jpg` and `VERA_dzis64_sylwetka.jpg` (UJ13-10) | The folder also holds Vera at 24, 35, 49 and 52 (`VERA_P1_24_*`, `VERA_P2_35_*`, `VERA_P3_49_*`, `VERA_P4_52_*`): do NOT use them. In scene 1 of the film she wears a white BSL-4 suit; her face is visible only in the hood (about 32 s of the scene 1 video) — the suit is NOT her costume here. |
| **Aga**, adult, Vera's daughter — only inside the profile photo FA (shown later in the round photo on Vera's phone) | block FA (section 4A); UJ13-07, UJ13-09 ON HOLD (step 5) | `AGA_dzis34_glowny.jpg` | — | Take ONLY her face and hair; NOT the white doctor's coat. `AGA_P3_19_*` is Aga from scene 10: do not use. |
| **Two little girls** (Aga's daughters, young children) — only in that photo | block FA (section 4A) | none — described in block FA | — | Decision D-S9-1 is closed by ECHO-230: generate them as described in block FA; their look is accepted by the owner. Their age is never written as a number. |
| **Karolina**, 19 — only her two hands | UJ10-07 | `KAROLINA_19_glowny.jpg` | `KAROLINA_19_3_4_prawo.jpg` (skin, olive-green sleeves) | Face and hair are NOT in the frame. `AGA_P3_19_*` (another girl of the same age with similar dark hair) is NOT Karolina. |
| **Extras** in the queues | UJ10-04 (13 people), UJ10-05 (6 people) | none (description in the block) | — | Nobody looks like Karolina (olive-green jacket) or Michal (yellow sweater with a dinosaur patch). No face masks. |
| **Presenter** | — | — | — | NOT in T-7: the TV studios on the screens are EMPTY. The T-10 presenter in the finished film is not a pattern. |

Character reference URLs:

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_dzis64_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_dzis64_3_4_lewo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_dzis64_profil_lewo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_dzis64_tyl.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_dzis64_sylwetka.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_dzis34_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/KAROLINA_19_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/KAROLINA_19_3_4_prawo.jpg

**Location references.** Use them for the room layout, furniture, props, windows and light:

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_W.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M17_OSLO_MIESZKANIE_VERY_widok_S.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_N.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M08_STUDIO_TV_INFORMACYJNE_widok_W.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M11_SZPITAL_WEJSCIE_KOLEJKA_widok_N.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M12_APTEKA_KOLEJKA_glowny.jpg

Warnings: `M17_…_widok_W` is the master of Vera's room (but its door is ajar — the base block B1 closes it). `M17_…_widok_S` is ONLY a guide for the camera angle of block B2: it has a window frame, a glass pane, a handle and a sill in the foreground and a bookshelf behind glass — do NOT copy those. Do NOT use `M17_…_widok_N` (mirrored) or `M17_…_widok_E` (desk in the middle of the room). For the hospital use only `widok_N` (the other views have a low wall in the foreground).

## Step 4. Order of work

1. STYL frames (step 1), then the brief (step 2).
2. Send the „WKLEJ NAJPIERW” block from section 1 of the brief with the images listed under it; wait for „Ready”.
3. Section 5, base blocks **B1, B2** in this order (their results `E01_SC09_BAZA_*.png` are images YOU make; later blocks attach them as „wynik bloku …”: use your own earlier result, not a repository file).
4. Blocks **1–12** (scene 9) in order, skipping the ON HOLD blocks 7 and 9. Block 10 is a start + end pair: make the start frame and the end frame as two separate images, each in its own message.
4a. Block **FA** (section 4A of the brief and step 5a below): the profile photo, square 1:1, for the owner's acceptance.
5. Base blocks **BT1, BT2, BT3**, then blocks **13–19** (insert T-7) in order.
6. For each block: download every repository path in its „Dołącz” field (prefix rule), use the prompt and the negative prompt exactly as written.

## Step 5. Held and dependent blocks

- **Skip blocks 7 and 9 (UJ13-07, UJ13-09) — ON HOLD.** They have no prompt in the brief: they wait until the owner accepts the profile photo FA (step 5a). Do not generate these frames.
- Blocks marked **ZALEŻNE OD D-…** depend on an open decision. Make them now, in the default variant already written in the prompts (brief section 6). If the owner decides otherwise, only the blocks of that decision will be redone:
  - D-S9-2 (white tower outside the window): B1, B2, blocks 1, 6, 10, 11 (UJ13-01, -06, -10, -11).
  - D-S9-3 (number of printouts on the desk): B1, B2, blocks 1, 4, 5, 6, 10 (UJ13-01, -04, -05, -06, -10).
  - D-T7-3 (empty studio on the TV screens): BT1, BT2, blocks 13, 14, 15 (UJ10-01, -02, -03).
  - D-T7-4 (no pharmacy cross, no hospital sign) and D-T7-6 (daytime queues): BT3, blocks 16, 17 (UJ10-04, -05).
  - D-T7-5 (dark blurred room around Karolina) and D-T7-7 (look of Karolina's phone: rose-copper frame, light-blue back, dark screen, no logo): blocks 18, 19 (UJ10-06, -07).
- Marked "(nie zmienia klatki)" = the decision does not change the image (D-S9-4, D-S9-5, D-S9-6, D-T7-1): blocks 2, 4, 7, 12, 13, 14, 15, 18. Nothing to do for it.

## Step 5a. Profile photo FA — image for the owner's acceptance BEFORE video (ECHO-230)

Brief section 4A. Decision D-S9-1 is closed by ECHO-230: the photo „Aga with two little girls in a sunny park” is generated from the shot card and the owner accepts its look before any video.

**Lessons from package 01 (scenes 7–8) → what changed here** (ECHO-227):

| Lesson from package 01 (source) | What changed in this block |
|---|---|
| Frames with little Aga were made before decision D2 and without a reference; held shots had a default variant (B-238; FC P01-b, P01-c) | D-S9-1 closed by ECHO-230 before the block; FA is a separate image for acceptance; UJ13-07 and UJ13-09 are ON HOLD with no prompt |
| A held block attached a rejected frame and did not inherit its status (OCENA_POPRAWKI r1, item 2; FC P01-c UJ8-29) | Dependency matrix below: FA → block 7 → block 9; both inherit ON HOLD; no ready block attaches FA or blocks 7/9 |
| Prompts asked for „attached STYL frames” without naming the files (OCENA_POPRAWKI r1, item 1) | The 12 STYL URLs and the Aga reference URL are listed below |
| Two possible sources for one base image (OCENA_POPRAWKI r1, point 5) | One source per role: Aga's face and hair only from `AGA_dzis34_glowny.jpg`; after acceptance the accepted FA file in the repository is the only source of the photo |
| Child's age as a number and negations in positive prompts (ECHO-223; OCENA_POPRAWKI r1, point 3) | Girls: „two little girls, young children”, no number of years; restrictions only in the negative prompt |
| Counting people and objects failed (B-231; FC P01-a, P01-d) | „Exactly three people in the picture” and an acceptance checklist with counting on a zoomed view |
| Files and status lost between versions (B-237) | Fixed result file name; acceptance is recorded first, prompts for blocks 7 and 9 come after |

**Block FA.** This is NOT a film frame: it is a flat picture that will appear inside the round contact photo on Vera's phone. Format: square 1:1 (target 1024x1024); this is the only exception to the 16:9 rule. Exactly three people.

Attach: the 12 STYL frames (drawing style only):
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

and the Aga reference (ONLY her face and hair; NOT the white doctor's coat, stethoscope or badge): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_dzis34_glowny.jpg

Prompt (paste exactly):
```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours; the same drawing style as the attached STYL frames. FORMAT: one single still image, square 1:1 (target 1024x1024), full frame; the three figures sit inside the central circle of the square, with calm park background in the corners, so the picture can be cropped to a round profile photo. SUBJECT: a warm family snapshot used as a phone contact photo. Aga, an adult woman, the same woman as in the attached Aga image, same face: soft jaw, large dark-brown eyes under straight dark eyebrows, fair skin; dark-brown straight hair cut in a bob between chin and shoulders, a soft side-swept fringe, exactly as in the attached Aga image; ordinary casual everyday clothes in soft colours. She crouches between two little girls, young children, one on each side, her arms around their shoulders; the girls are clearly small young children beside her. All three look at the camera and smile gently with closed lips. PLACE AND LIGHT: a sunny city park on a summer afternoon: green grass, leafy trees, warm golden daylight, soft blue sky, a gentle blur in the background. COMPOSITION: medium shot of the three figures from the knees up, centred, faces in the upper middle of the square, eye-level camera. Exactly three people in the picture: Aga and the two girls; open grass and trees around them.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, frame border, round mask drawn on the image, black bars, photorealistic, 3D render, white doctor's coat, stethoscope, ID badge, lanyard, extra person, fourth person, people in the background, duplicated person, extra fingers, extra hands, extra limbs, teenager, adult-looking girls, open mouth, bowing, night, winter, snow, rain, phone frame, phone interface, icons
```

Result file: `E01_SC09_FOTO_Aga_z_dziewczynkami.png` (goes to `media/grafika_wyniki/E01_sc9_T7/`). Check before handing over: exactly three people (count on a zoomed view); Aga's face and hair as in the reference; no coat, stethoscope or badge; the girls clearly small young children; sunny park, warm daylight; no text; mouths closed; the three figures fit inside the circle inscribed in the square. Then wait: the owner accepts or asks for a fix.

**Where the photo is visible:** on the phone screen in UJ13-07 (block 7: screen about 60% of the frame, round contact photo) and in UJ13-09 (block 9: the same contact, screen turned slightly toward the camera). In both shots the **accepted FA image is pasted** into the round photo area (attached to the frame prompt as the only source of the photo, and the round area is filled with the accepted FA cropped to a circle), so the photo is identical in both shots. **UJ13-07 and UJ13-09 (frames and video) are ON HOLD until the owner accepts FA**; their prompts will be added afterwards. UJ13-08 does not depend on FA (the phone is outside the frame).

**Dependency matrix (identical in the brief, section 4A):**

| Block | Attaches (results of other blocks) | Status |
|---|---|---|
| FA (profile photo) | none (repository files only: 12 STYL frames, `AGA_dzis34_glowny.jpg`) | READY: image for owner acceptance (ECHO-230) |
| 6 (UJ13-06) | B2 | ready (FA independent) |
| 7 (UJ13-07) | FA after owner acceptance; result of block 6 | ON HOLD until the owner accepts FA |
| 8 (UJ13-08) | B2 | ready (phone outside the frame; FA independent) |
| 9 (UJ13-09) | result of block 7; B1 | ON HOLD (inherits from block 7) |

## Step 6. Rules for every image (they override everything else)

- 16:9 landscape, about 1920x1080, no black bars and no frames (only exception: the profile photo FA, square 1:1, step 5a).
- No text, letters, numbers, logos, tickers, channel logos, signs or captions anywhere.
- Exactly the number of people the block states in the whole frame; no reflection of a person in windows or screens.
- Mouths closed (nobody speaks in these sequences). No bowing.
- Doors closed. Prop counts exactly as stated.
- Left and right are always from the viewer's point of view (frame-left, frame-right).

## Step 7. Check every image, then what to return

- After each image, check it with the procedure of `media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md`: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md — it was written for scenes 7–8: apply its procedure, checklist A–J, rules against self-deception, verdicts and report format, but take the location maps, character anchors and prop counts from sections 3–4 of THIS brief (not from its section 4). Fix and re-check before you hand an image over.
- Exactly **one image per message**, PNG. Under the image: the file name from the block's „Plik wyniku” line (pattern `E01_SC09_UJ13-01_start.png`, `E01_SC09_UJ13-10_koniec.png`, `E01_T07_UJ10-01_start.png`; base images `E01_SC09_BAZA_…png`, `E01_T07_BAZA_…png`; profile photo `E01_SC09_FOTO_Aga_z_dziewczynkami.png`), one line on anything that differs from the prompt, and your verification verdict.
- Then **wait for the word "dalej"** before the next block. If the owner writes what to fix, change only that.
- Results go to `media/grafika_wyniki/E01_sc9_T7/` in the repository: https://github.com/maciejsieracki/Zero/tree/claude/friendly-franklin-mn4e88/media/grafika_wyniki/
- Remarks from the video team about frames are collected in one shared register (one entry per problem; answer in the same entry): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md)

## Step 8. If a file cannot be downloaded

Stop. Write the exact path or URL that failed and the error you got, then wait for the owner's answer. Do NOT guess what the file shows, do NOT replace it with another file and do NOT draw the block without it.

## Other material you may look at (understanding only; the brief and its „Dołącz” fields always win)

Large videos may not open through the raw URL; then use the github.com page link; if that fails too, write which file failed and wait (step 8). Not a pattern: any folder `odrzucone/` and older versions of files.

- CURRENT scene 1, Oslo BSL-4 laboratory (cold Oslo look; Vera's face in the hood at about 32 s): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_SCENA01_ADAM_Oslo_BSL4_v2.mp4 (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_SCENA01_ADAM_Oslo_BSL4_v2.mp4)
- CURRENT scene 2, Nowy Swiat (Karolina's phone: rose-copper frame at about 40 s, light-blue back in her hand at about 47 s — decision D-T7-7): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4 (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_SCENA02_ADAM_Nowy_Swiat_Michal_i_Karolina_v2.mp4)
- CURRENT T-10 TV news insert (how a TV studio looks in this film; the presenter and the bar are NOT for T-7): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v8.mp4 (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_WSTAWKA_T10_ADAM_serwis_TV_v8.mp4)
- All character references (other ages too — use only the files named above): https://github.com/maciejsieracki/Zero/tree/claude/friendly-franklin-mn4e88/media/referencje/postacie/
- All location references: https://github.com/maciejsieracki/Zero/tree/claude/friendly-franklin-mn4e88/media/referencje/miejsca/

**Documents (text, in Polish):**

- shot cards, scene 9 (UJ13-…; section A0, especially A0.3, overrides the rest): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_scena8.md (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_scena8.md)
- shot cards, insert T-7 (UJ10-…; section A0.3 overrides): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_wstawka_T7.md (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_wstawka_T7.md)
- readiness analysis of both sequences: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/ANALIZA_gotowosci_scena9_Oslo_i_T7.md (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/ANALIZA_gotowosci_scena9_Oslo_i_T7.md)
- scene numbering (film number versus old number): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/NUMERACJA_SCEN_E01.md
- error register (mistakes already made): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/REJESTR_BLEDOW_E01.md
- checklists the images are checked against: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/CHECKLISTY_KONTROLI_E01.md
- R01, character style spec: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/referencje/R01_postacie_E01_anime_spec.md
- R02, location style spec for scenes 1–10: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/referencje/R02_miejsca_E01_sc1-10_anime_spec.md
- A02, visual guide: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/pakiet/A02_przewodnik_wizualny.md
- A06, props and continuity bible (Karolina's phone, RW-05a): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/pakiet/A06_biblia_rekwizytow_i_ciaglosci.md
