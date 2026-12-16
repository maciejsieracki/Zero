# Instructions for the image chat: E01 scene 11 (old scene 7, T−7, hospital video-conference room), step by step

> **ZERO-DOC-12/R1** · S11 po akceptacji v8b. Kontroluj liczbę krzeseł, jednolity tył laptopa i dłoń na szybie. Lekarz mówi od szerokiego planu. Myśl Agi bez ruchu ust. W razie rozbieżności pierwszeństwo mają [decyzje montażowe](../../docs/produkcja/ODCINKI_01_02_MONTAZ.md) i [testy Q01–Q15](../../docs/produkcja/QA_ODCINKI_01_02.md). Starsze zatwierdzenia dotyczą ówczesnych wersji.


Everything you need is in the public GitHub repository `maciejsieracki/Zero`, branch `claude/friendly-franklin-mn4e88`. The owner will NOT download, move or attach any file by hand: fetch every file yourself from the raw URLs below.

**Path to URL rule:** any repository path written in the brief (for example `media/referencje/postacie/AGA_dzis34_glowny.jpg`) becomes a raw URL by putting this prefix in front of it:

`https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/`

Example: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_dzis34_glowny.jpg

**Priority rule:** if the brief and the shot cards disagree, **the brief wins**. If a brief map (section 4) and a reference image disagree, the map wins.

**Acceptance rule (decision ECHO-219):** your own check of an image (even a "PASS") is only a preliminary check. An image is accepted or rejected only by the internal verification on Claude's side (Evaluator + Final Control). Never write that an image is "accepted".

## Step 1. Download the 12 STYL frames and look at them

Use them ONLY as the reference for drawing style, light and colour. Do NOT take faces, ages, places, open mouths or props from them: they come from scenes 5 and 6 (Vera at 24, Dabrowski at 30, Marta with a phone). Scene 11 needs Aga at 34, the Berlin doctor at about 45, Pawel at 38 and a resident at 28.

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

- Brief: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc11.md (page view: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc11.md)

The brief is in Polish; the prompts inside it are in English. Read sections 0–7. Section 1 holds the base instruction: follow its English block as if the owner had pasted it. Section 2 is light, rules and the list of mistakes from scenes 7–8 that must not come back; section 3 the characters; section 4 the locations (fixed maps); section 5 the blocks (base images BZ1–BZ3, then shot blocks 1–12); section 6 the open decisions; section 7 the file names.

Counts: the shot cards have **12 shots**; the brief has **12 start-frame prompts** (one per shot), **1 end-frame prompt** (block 9, shot UJ12-10) and **3 base images** (BZ1–BZ3).

## Step 3. Characters in this scene and their references

Use ONLY these files for faces, age, hair, body and clothing. The main image of each person is the `_glowny` file.

| Who | Age in scene 11 | Main image | Other views used by the blocks |
|---|---|---|---|
| **Aga** (doctor; at the table looks frame-LEFT, at the glass frame-RIGHT) | 34; dark-brown chin-length bob; long white coat, dusty-rose T-shirt, navy trousers, stethoscope, blank ID badge | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_dzis34_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_dzis34_3_4_lewo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_dzis34_profil_lewo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_dzis34_profil_prawo.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_dzis34_tyl.jpg ; https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_dzis34_sylwetka.jpg |
| **The doctor from Berlin** (only as his own webcam picture, looks into the lens) | about 45; glasses with dark frames; black shirt under an open white coat | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/LEKARZ_BERLIN_45_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/LEKARZ_BERLIN_45_3_4_lewo.jpg |
| **Pawel** (Aga's husband, surgeon; behind the glass, frame-LEFT) | 38; tousled dark-brown hair, stubble; sage-green scrubs | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/PAWEL_38_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/PAWEL_38_3_4_prawo.jpg |
| **The resident** (behind the glass, frame-RIGHT) | 28; dark hair in a low bun; light mint-green scrubs | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/REZYDENTKA_28_glowny.jpg | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/REZYDENTKA_28_3_4_lewo.jpg |

**Warning — other ages and versions exist in the same folder. Never use them for scene 11:** `AGA_P3_19_*` (Aga at 19), `LEKARZ_BERLIN_45_*_v1_bez_fartucha` (archival doctor without the white coat), any `VERA_*` or `DABROWSKI_*`, the STYL frames. The four small doctors on the screen tiles have no reference: light-blond or grey hair, light-blue or grey tops, and none of them may look like Aga or Pawel.

## Step 4. Location references and what to use each one for

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_glowny.jpg — master view of the room (south-west corner, looking north). In it the door is ajar and the screens show sky: the brief closes the door and puts the video call on the screens. Keep its DARK NAVY wall colour and dim light exactly.
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M13_SZPITAL_SALA_WIDEOKONFERENCJI_widok_E.jpg — ONLY for materials, the glass and the look and light of the corridor behind it; it is attached only to base block BZ3 and is NOT part of the base instruction (brief section 1): open it only when you reach BZ3. Its geometry is WRONG for this room: the table runs away from the camera (west–east) instead of north–south, and a door stands left of the glass, on the wall where the main view has the screens. Never copy its layout: the room layout always comes from the main view and the block text (one door, on the west wall; decision S11-D3, default variant). All later blocks take the corridor from your BZ3 result.

Do NOT use `M13_…_widok_N`, `_widok_S`, `_widok_W` (they repeat the same view from other spots) or `M06_SZPITAL_KORYTARZ_ODDZIALU_*` (daytime corridor with outside windows). The Berlin doctor's office has no reference: the brief describes it (decision S11-D2).

## Step 5. Open decisions, the block × decision matrix and the order of work

Every block header in the brief carries the label "ZALEŻNE OD …" (= depends on …) with ALL open decisions its prompt depends on. **No decision of this scene is a block (BLOKADA) or a wait.** Rule: generate the default variant written in the block and add `_DOMYSLNY` to the file name before `.png`.

| Decision | What it is | Default variant in the prompts |
|---|---|---|
| S11-D1 | colour of the scene | cool: dark navy room lit by the cold screen glow, cool-white corridor |
| S11-D2 | background of the Berlin doctor's webcam (no reference exists) | dark out-of-focus office, plain wall, warm desk lamp at the frame-right edge |
| S11-D3 | the door seen in the east view | one door only, on the west wall, outside the east-view frames; plain dark navy wall left of the glass |
| S11-D4 | what shot UJ12-08 shows | the doctor's webcam picture, identical to block 2 |
| S11-D5 | Pawel laughing / the unspoken thought | video and sound only — no image changes |
| S11-D6 | pronunciation check of one audio file | audio only — no image changes |

**Block × decision matrix** (the same in the brief, the shot cards and the readiness analysis):

| Block | Label |
|---|---|
| BZ1 | ZALEŻNE OD S11-D1, S11-D2 |
| BZ2 | ZALEŻNE OD S11-D1 |
| BZ3 | ZALEŻNE OD S11-D1 |
| 1 | ZALEŻNE OD S11-D1, S11-D2 |
| 2 | ZALEŻNE OD S11-D2 |
| 3 | ZALEŻNE OD S11-D1 |
| 4 | ZALEŻNE OD S11-D2 |
| 5 | ZALEŻNE OD S11-D1, S11-D2 |
| 6 | ZALEŻNE OD S11-D1 |
| 7 | ZALEŻNE OD S11-D2, S11-D4 |
| 8 | ZALEŻNE OD S11-D1 |
| 9 | ZALEŻNE OD S11-D1, S11-D3 |
| 10 | ZALEŻNE OD S11-D1 |
| 11 | ZALEŻNE OD S11-D1 |
| 12 | ZALEŻNE OD S11-D1 |

**You may generate ALL blocks NOW** (BZ1–BZ3 and 1–12, including the end frame of block 9), each in its default variant with `_DOMYSLNY` in the file name.

**Order of work** (some blocks attach your own earlier results, marked „wynik bloku …” in the brief — use your own earlier image, not a repository file):

1. STYL frames (step 1), brief (step 2), characters (step 3), base instruction from brief section 1 → reply "Ready. Waiting for block 2."
2. **Block 2** (the doctor's webcam picture; it must exist before BZ1, which shows it on the wall screen).
3. **BZ1**, then **BZ2** (edit of BZ1), then **BZ3**.
4. **Blocks 1, 3, 4, 5, 6, 7, 8**, then **block 9 start**, then **block 9 end** (two separate images, two messages), then **blocks 10, 11, 12**.
5. For each block: download every repository path in its „Dołącz” field (prefix rule) and use the prompt and the negative prompt exactly as written.

## Step 6. What NOT to generate or draw

- No image that is not a block of the brief: no extra variants, no images for scenes 10 or 12, no video, no audio.
- No second version of a block unless the owner asks for a fix.
- No people outside the brief (nobody in the corridor except in blocks 9 and 10; nobody else in the room), no props outside the brief (no cups, notes, phones, papers in hands), no wall fixtures or handles that the reference images do not show.
- No text, numbers, logos, flags or video-call interface anywhere; the wall clock shows only tick marks.
- No copied framing between blocks, except block 7, which by design is the same picture as block 2.

## Step 7. Rules for every image (they override everything else)

- 16:9 landscape, about 1920x1080, full frame.
- Exactly the number of people the block states for the whole frame (field „Liczba osób na klatce startowej”); people on the screens are described separately.
- Mouths closed in every frame. Nobody bows. Only the Berlin doctor looks into the lens.
- Left and right are always from the viewer's point of view (frame-left, frame-right).
- The room door (west wall) is CLOSED whenever it is visible.
- Wall colour and light exactly as in the M13 references (dark navy, dim, cold light); the empty chairs in the room are correct (Aga is alone in the room).

## Step 8. Check every image before you send it

Apply the verification checklist: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md

It was written for scenes 7–8; for scene 11 use its procedure and checklist A–J unchanged, but take the location map, character anchors and prop counts from sections 3–4 of the scene-11 brief and the list of known mistakes from brief section 2.5. Write the result (TRUE/FALSE per point, verdict) under the image — it is a preliminary check only (ECHO-219).

## Step 9. File names and what to return after each image

- Exactly **one image per message**, PNG.
- File name from the block's „Plik wyniku” line, pattern `E01_SC11_UJ12-03_start_DOMYSLNY.png`, `E01_SC11_UJ12-04-05_start_DOMYSLNY.png`, `E01_SC11_UJ12-10_koniec_DOMYSLNY.png`; base images `E01_SC11_BAZA_sala_rozmowa_DOMYSLNY.png`, `E01_SC11_BAZA_sala_ciemna_DOMYSLNY.png`, `E01_SC11_BAZA_korytarz_POV_DOMYSLNY.png`.
- Under the image: the file name, one line on anything that differs from the prompt, and the verification result. Then **wait for the word "dalej"**.
- Results folder: `media/grafika_wyniki/E01_sc11/` (it is created with the first upload; until then the link leads to the parent folder https://github.com/maciejsieracki/Zero/tree/claude/friendly-franklin-mn4e88/media/grafika_wyniki). Each image goes there with its verification report of the same name `.md` (same pattern as `media/grafika_wyniki/E01_sc7_sc8/`).
- Remarks from the video team about frames go to ONE shared register, one entry per problem: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md (page: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md). Do not create a second file.

## Step 10. If a file cannot be downloaded or is missing

Stop. Write the exact URL that failed and the error, then wait for the owner's answer. Do NOT guess what the file shows, do NOT replace it with another file and do NOT draw the block without it.

## Other material you may read (text, in Polish)

- shot cards for scene 11 (UJ12-…; section A0.3 is the up-to-date part): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_scena7.md
- readiness analysis of scene 11: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/ANALIZA_gotowosci_scena11.md
- scene numbering (film number versus old number): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/NUMERACJA_SCEN_E01.md
- error register: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/REJESTR_BLEDOW_E01.md
- checklists: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/CHECKLISTY_KONTROLI_E01.md
- mistakes found in the scene 7–8 frames (do not repeat): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/grafika/OCENA_KLATEK_sc7_sc8_r1.md
- finished scene 4 (same hospital, same Aga and Pawel costumes, daytime; costume continuity only): https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/media/E01_ADAM_sceny_finalne/E01_SCENA04_ADAM_Szpital_Aga_v2.mp4

**Not a pattern:** any folder named `odrzucone/`, older versions of files, and every reference listed as forbidden in step 3.
