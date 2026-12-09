# Reference package: small Aga (scene 7, family kitchen) — images for owner acceptance

**Dla właściciela (PL):** to zlecenie na obraz wzorcowy małej Agi (4 obrazy: twarz na wprost, cała sylwetka w stroju ze sceny 7, ¾, ekspresja). Wygląd: „young child”, twarz widoczna, bez liczby lat (ECHO-223). Po Twojej akceptacji (zapis ECHO) odblokują się ujęcia D2 sceny 7: UJ8-24 (koniec), UJ8-25, UJ8-27, UJ8-28, UJ8-29. Ich prompty powstaną dopiero wtedy — w tym pliku ich nie ma (ECHO-227 pkt 3). Lista kontrolna akceptacji: sekcja 5.

**Topic:** GRAF-sc7-REF-MALA-AGA-ECHO223, round 2 (fixes P1–P4 of `docs/produkcja/grafika/OCENA_REF_MALA_AGA_r1.md`). **Trigger:** ECHO-223 (Q38 = B). **Process rules:** ECHO-219 (anything on Git is preliminary; only the internal Evaluator + Final Control accept a frame; the owner accepts the look), ECHO-220 (generation may run in this project's own session), ECHO-227 (readiness gate BG-01…BG-07, table in section 7).

**Path to URL rule.** Any repository path becomes a raw URL with this prefix:
`https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/`

---

## 1. Lessons from the first package (paczka 01) → what changed here (ECHO-227, BG-07)

| # | Lesson from paczka 01 (source) | Register | What changed in this file |
|---|---|---|---|
| L1 | Frames with small Aga were generated with neither a reference image nor decision D2; the brief gave a default variant for held shots, so they were generated anyway (FC P01-b: UJ8-24 END held; FC P01-c: UJ8-25 and UJ8-29 REJECTED with D2 block). | B-238 | D2 is closed by ECHO-223 before this file. This file makes only the reference images. The five D2 shots have **no prompts** here, only the ON HOLD table in section 6. |
| L2 | The child's description was an unconfirmed R01 proposal with an age number written into every child prompt (brief blocks 23–28, the „Aga, a small girl of about …” sentence). | B-238; ECHO-223 | Positive prompts say „young child” with child proportions and carry no age number; every visible trait has a quoted source (section 3). |
| L3 | UJ8-25 START showed Aga with a calm smile, while the card asks for „z przejęciem, oczy szeroko, brwi w górę” (FC P01-c, UJ8-25). | FC P01-c | Image D is an expression reference for exactly that face (eyes wide, eyebrows raised, mouth closed), so D2 frames can attach it. |
| L4 | Prompts asked for „attached STYL frames” while no attach list named them (OCENA_POPRAWKI_PACZKA_01_r1, poz. 1). | POPRAWKI L3 | Every STYL frame shows adult faces (young blond Vera and Marek in sc. 5; Marta and operators in sc. 6), which could leak into a child's face (OCENA_REF_MALA_AGA_r1, P1). So here no STYL frame is attached and no prompt mentions attached STYL frames; the style is written out in text (section 4.1). |
| L5 | A held frame (UJ8-29) attached a rejected paczka-01 frame as its pattern, and did not inherit its status (OCENA_POPRAWKI r1, poz. 2). | POPRAWKI L4 | Inputs are only repository files that are accepted references, or result A of this file. Images B, C, D attach result A and inherit its status: they are made only after the owner has checked A (section 4.0). Paczka-01 frames with Aga are never attached. |
| L6 | Two possible sources for one role (own B2 vs M10; double mirror) (OCENA_POPRAWKI r1, pkt 5). | POPRAWKI L2 | One source per role, one input image: face identity only from `AGA_dzis34_glowny.jpg` (the R01 §6.7.3 chain: `reference_ids` = that image only); hair, eye and skin colours only as text; drawing style only as text. Images of Vera and Marek are never attached (R01 §6.7: „celowego podobienstwa do Very NIE wprowadzono”). |
| L7 | File names and statuses were lost between versions (B-237); exports with wrong suffixes (POPRAWKI L8). | B-237 | Fixed output names (section 4), new versions `_v2`, `_v3`; the accepted file is the only pattern, recorded by an ECHO. |
| L8 | Mouths: frames failed when a speaker's mouth or a closed mouth was wrong (K-17, B-227). | K-17 | All four images have the mouth closed, lips together; the laugh of UJ8-28/-29 is a video matter, the reference stays neutral. |

---

## 2. What this is and where it is used

- **What:** four character reference images of small Aga (the scene-7 look), the same convention as the R01 character references (portrait 3:4, plain light-grey studio background, soft even daylight; R01 §2–§3). Ids follow R01 §6.7.3 (`AGA_P2_mala_*`).
- **Used by (after acceptance):** scene 7 kitchen, shots UJ8-24 (END frame), UJ8-25, UJ8-27, UJ8-28, UJ8-29 (`docs/produkcja/wideo/KARTY_UJEC_P2.md` §4).
- **Light and time of the scene** (card §1, kitchen: „ciepłe światło domowe”, „w oknie dzień”, pora dnia nie podana — LK-07) are applied later in the D2 frame prompts. The reference stays in neutral studio light so it can be placed into any kitchen frame, exactly like `VERA_P2_35_*` and `DABROWSKI_P2_41_*`.

---

## 3. Appearance of small Aga — „young child”, face visible (ECHO-223)

ECHO-223: „wygląd małej Agi dopasowany do zatwierdzonego głosu … twarz widoczna … w promptach opis »young child« bez liczby lat”. The orchestrator's reading keeps the voice match in working notes only; this file writes no age number at all.

| Trait | Value used in the prompts | Source (quote) |
|---|---|---|
| Who | Aga, daughter of Vera and Marek, a small young child | A03 §4.7: „corka Very i Marka”; card §4.2 of the brief: „their small daughter Aga” |
| Build | young child's proportions, softly rounded version of her adult face | R01 §6.7.3: „a child's proportions and a softly rounded version of the same face” |
| Face core | large dark-brown eyes under straight dark eyebrows, a small straight nose, calm lips, soft jaw, fair skin | R01 §6.7 (one face core for all Aga variants): „a soft jaw, large dark-brown eyes under straight dark eyebrows, a small straight nose and calm lips; fair skin”; image `AGA_dzis34_glowny.jpg` |
| Character of the face | cheerful, lively child | A03 §8.13: „a cheerful lively child” |
| Hair | short, dark brown, straight | R01 §6.7.3: „short dark-brown hair”; card P2 §2: „krótkie ciemnobrązowe włosy”; adult Aga: „ciemne” (A03 §4.7), dark-brown straight hair in `AGA_dzis34_glowny.jpg` |
| Family colouring | dark-brown hair and dark-brown eyes as her father; fair skin as both parents | Marek: „dark-brown eyes, straight dark eyebrows” (R01 §6.6 face core) and „dark brown hair” (R01 §6.6.2); Vera: „fair skin”, „pale blue-grey eyes”, „light-blond hair” (R01 §6.5.3) — so Aga's eyes and hair follow Marek and the adult Aga, never Vera's blond/blue-grey. The colours go into the prompts as text only; the parents' images are not attached. Deliberate facial likeness to Vera is NOT added (R01 §6.7: „celowego podobienstwa do Very NIE wprowadzono”, Q-06). |
| Clothes (scene 7) | a plain pastel sweater and simple trousers, plain fabric, everyday children's clothes | card P2 §2: „prosty pastelowy sweterek i spodnie bez napisów”; R01 §6.7.3: „a plain pastel sweater and simple trousers without logos or text”; brief §3: „bez napisów” |
| Props | both hands empty | brief §3: „Rekwizyty: brak; nie dotyka kuchenki, krzesełka” |
| Absent | jewellery, toys, text, logos, adult features, apron | R01 §6.7.3: „no jewelry, no toys, no text or logo, no adult features”; card UJ8-25: „brak fartucha” |
| BRAK DANYCH | exact pastel colour of the sweater; trouser colour; footwear | A03 §4.7 („mala: BRAK DANYCH”), R01 §6.7.3 („kolor wlosow i ubior: BRAK DANYCH”). Left to the generator inside „pastel / simple”; **the accepted image fixes them** for all D2 shots (checklist item 8). |

---

## 4. Images to generate (4)

### 4.0 Order and statuses

| Image | Id / output file | Attach (inputs) | Status |
|---|---|---|---|
| A | `AGA_P2_mala_glowny.png` (front face, bust-up) | `AGA_dzis34_glowny.jpg` (only) | READY TO GENERATE — owner accepts A before B–D |
| B | `AGA_P2_mala_sylwetka.png` (full body, scene-7 clothes) | result A + `AGA_dzis34_glowny.jpg` (the same set as A, nothing else) | waits for the owner's acceptance of A |
| C | `AGA_P2_mala_3_4_lewo.png` (three-quarter, turned to frame-left, looking up) | result A + `AGA_dzis34_glowny.jpg` (the same set as A, nothing else) | waits for the owner's acceptance of A |
| D | `AGA_P2_mala_ekspresja.png` (expression from UJ8-25; **required** — §6 needs it for UJ8-25 and UJ8-27) | result A + `AGA_dzis34_glowny.jpg` (the same set as A, nothing else) | waits for the owner's acceptance of A |

- Results go to `media/grafika_wyniki/E01_sc7_sc8/REF_mala_Aga/`; after acceptance they are copied to `media/referencje/postacie/` under the same ids. New tries: `_v2`, `_v3`.
- Format of all four: portrait 3:4, 1728×2304 px, RGB (R01 §3 pt 7).
- B, C, D inherit the status of A (lesson L5): if A is rejected, B–D are not made.

### 4.1 Attachments (full raw URLs) and style

**Image A — exactly one input image:**
- Face identity (adult Aga; ONLY face structure, eye shape and colour, nose, mouth, skin tone): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/AGA_dzis34_glowny.jpg

**Images B, C, D:** your result `AGA_P2_mala_glowny.png` (image A, after the owner's check) + the same image as A (`AGA_dzis34_glowny.jpg`, URL above). Nothing else.

**Style without STYL attachments.** All 12 STYL frames (`media/grafika_brief/STYL/`) show adult faces (young Vera and Marek in sc. 5; Marta and the operators in sc. 6), so none is attached (OCENA_REF_MALA_AGA_r1, P1). The style is given in words in every prompt: the R01 §2 style block (the same as all character references, including the attached adult Aga image) plus the look of the STYL frames: hand-painted feature-film anime, clean line art, soft cel shading, soft painted shadows, muted natural colours.

### 4.2 Image A — `AGA_P2_mala_glowny.png` (front face)

Prompt:
```text
STYLE: modern Japanese anime and manga style in the manner of a hand-painted feature-film anime, clean line art, soft cel shading, soft painted shadows, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached adult Aga image. FORMAT: one single portrait image, 3:4, 1728x2304 pixels, the picture fills the whole frame. BACKGROUND AND LIGHT: plain light-grey studio background, soft even daylight, the same as the attached adult Aga image. IDENTITY: use the attached adult Aga image as the identity source for the face only: the same facial structure, eye shape and eye colour, nose, mouth and skin tone, shown as this same person when she was a small young child. COLOURS: dark-brown hair, dark-brown eyes, fair skin. CHARACTER: Aga as a small young child, a little girl with a young child's proportions: a large head in relation to the body, short limbs, round soft cheeks and a small chin; a softly rounded young-child version of her adult face. FACE: large dark-brown eyes under straight dark eyebrows, a small straight nose, calm small lips, a soft jaw, fair skin; a cheerful, lively child's face; the whole face clearly visible and evenly lit. HAIR: short dark-brown straight hair, the same dark brown as in the attached adult Aga image. CLOTHES: ordinary everyday children's clothes: a plain pastel sweater in one soft colour, plain fabric, and simple trousers. VIEW: front-facing bust-up portrait (head, shoulders and upper torso), the child faces the camera and looks straight at the viewer, calm friendly expression, mouth closed, lips together. RULES: exactly one person in the picture, Aga alone, appearing once; empty relaxed hands, five fingers on each visible hand; plain background around her.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, print on clothes, picture on sweater, teenager, adult proportions, adult face, make-up, lipstick, jewellery, earrings, necklace, toys, doll, props in hands, bag, white doctor's coat, stethoscope, ID badge, apron, blond hair, light hair, blue eyes, grey eyes, long hair, ponytail, hair bow, second person, adult in frame, duplicated person, extra fingers, extra hands, extra limbs, photorealistic, 3D render, open mouth, teeth showing, bowing, background objects, room interior
```

### 4.3 Image B — `AGA_P2_mala_sylwetka.png` (full body, scene-7 clothes)

Prompt:
```text
STYLE: modern Japanese anime and manga style in the manner of a hand-painted feature-film anime, clean line art, soft cel shading, soft painted shadows, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached image AGA_P2_mala_glowny. FORMAT: one single portrait image, 3:4, 1728x2304 pixels, the picture fills the whole frame. BACKGROUND AND LIGHT: plain light-grey studio background, soft even daylight. IDENTITY: the same small girl as in the attached image AGA_P2_mala_glowny: keep exactly her face, eye colour, eyebrows, nose, mouth, skin tone, hairstyle, hair colour, sweater colour and style; change only the view. The attached adult Aga image is the same person grown up and serves only as a face-identity check. COLOURS: dark-brown hair, dark-brown eyes, fair skin. CHARACTER: Aga as a small young child, a little girl with a young child's proportions: a large head in relation to the body, short arms and legs, round soft cheeks; large dark-brown eyes under straight dark eyebrows, a small straight nose, fair skin; short dark-brown straight hair. CLOTHES (her everyday clothes in the family kitchen): the same plain pastel sweater as in the attached image, plain fabric, and simple trousers in a calm plain colour. VIEW: full-body standing view from the front, the whole figure visible from the top of the head down to the feet, centred in the frame with free space above the head and below the feet, arms relaxed at the sides, empty hands, five fingers on each hand, calm friendly expression, mouth closed, lips together, the face clearly visible. RULES: exactly one person in the picture, Aga alone, appearing once; plain background around her.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, print on clothes, picture on sweater, teenager, adult proportions, long legs, adult face, make-up, jewellery, toys, doll, props in hands, bag, apron, dress, skirt, blond hair, blue eyes, grey eyes, long hair, second person, adult in frame, duplicated person, extra fingers, extra hands, extra limbs, cropped feet, cropped head, photorealistic, 3D render, open mouth, bowing, background objects, room interior
```

### 4.4 Image C — `AGA_P2_mala_3_4_lewo.png` (three-quarter, turned to frame-left, looking up)

Use in D2: UJ8-25 (Aga frame-RIGHT, looks up at Vera on frame-LEFT; card §4 UJ8-25: „Aga PRAWA (niższa, patrzy w górę na mamę)”).

Prompt:
```text
STYLE: modern Japanese anime and manga style in the manner of a hand-painted feature-film anime, clean line art, soft cel shading, soft painted shadows, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached image AGA_P2_mala_glowny. FORMAT: one single portrait image, 3:4, 1728x2304 pixels, the picture fills the whole frame. BACKGROUND AND LIGHT: plain light-grey studio background, soft even daylight. IDENTITY: the same small girl as in the attached image AGA_P2_mala_glowny: keep exactly her face, eye colour, eyebrows, nose, mouth, skin tone, hairstyle, hair colour, sweater colour and style; change only the view. The attached adult Aga image is the same person grown up and serves only as a face-identity check. COLOURS: dark-brown hair, dark-brown eyes, fair skin. CHARACTER: Aga as a small young child, a little girl with a young child's proportions and round soft cheeks; large dark-brown eyes under straight dark eyebrows, a small straight nose, fair skin; short dark-brown straight hair; the same plain pastel sweater. VIEW: three-quarter bust-up portrait (head, shoulders and upper torso), the face and body turned about 45 degrees toward the frame-LEFT (the viewer's left); her eyes look up toward the upper frame-left, the way a small child looks up at a grown-up standing beside her; attentive, friendly face, mouth closed, lips together; both eyes, the nose and the mouth clearly visible. RULES: exactly one person in the picture, Aga alone, appearing once; plain background around her.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, print on clothes, teenager, adult proportions, adult face, make-up, jewellery, toys, props in hands, bag, apron, blond hair, blue eyes, grey eyes, long hair, full profile, face turned away, back view, face turned to frame-right, second person, adult in frame, duplicated person, extra fingers, extra hands, extra limbs, photorealistic, 3D render, open mouth, bowing, background objects, room interior
```

### 4.5 Image D — `AGA_P2_mala_ekspresja.png` (expression of UJ8-25, required)

Use in D2: UJ8-25 START (card: „łapie oddech, patrzy w górę”, „z przejęciem, oczy szeroko, brwi w górę”; the start frame has the mouth closed) and UJ8-27 (eager question to her father). Lesson L3.

Prompt:
```text
STYLE: modern Japanese anime and manga style in the manner of a hand-painted feature-film anime, clean line art, soft cel shading, soft painted shadows, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached image AGA_P2_mala_glowny. FORMAT: one single portrait image, 3:4, 1728x2304 pixels, the picture fills the whole frame. BACKGROUND AND LIGHT: plain light-grey studio background, soft even daylight. IDENTITY: the same small girl as in the attached image AGA_P2_mala_glowny: keep exactly her face, eye colour, eyebrows, nose, skin tone, hairstyle, hair colour, sweater colour and style; change only the expression. The attached adult Aga image is the same person grown up and serves only as a face-identity check. COLOURS: dark-brown hair, dark-brown eyes, fair skin. CHARACTER: Aga as a small young child, a little girl with a young child's proportions and round soft cheeks; large dark-brown eyes under straight dark eyebrows, a small straight nose, fair skin; short dark-brown straight hair; the same plain pastel sweater. VIEW: front-facing head-and-shoulders portrait, the face turned slightly toward the frame-left and tilted up, looking up toward the upper frame-left. EXPRESSION: excited and eager, full of big news: eyes wide open and shining, eyebrows raised high, cheeks lifted and slightly flushed, a child who has just run in and is catching her breath; mouth closed, lips together. RULES: exactly one person in the picture, Aga alone, appearing once; plain background around her.
```

Negative prompt:
```text
text, letters, numbers, logo, watermark, caption, print on clothes, teenager, adult proportions, adult face, make-up, jewellery, toys, props in hands, bag, apron, blond hair, blue eyes, grey eyes, long hair, calm neutral face, sleepy eyes, sad face, crying, tears, frown, open mouth, teeth showing, second person, adult in frame, duplicated person, extra fingers, extra hands, extra limbs, photorealistic, 3D render, bowing, background objects, room interior
```

---

## 5. Owner acceptance checklist (lista kontrolna akceptacji)

Check A first (items 1–9), then B–D (items 1–12). Every item is YES/NO on the full image and on a zoom of the face.

| # | Check | A | B | C | D |
|---|---|---|---|---|---|
| 1 | Clearly a small young child (child proportions, round cheeks); she does not look like a teenager or a baby; the look fits the approved child voice (ECHO-223, ECHO-207) | ☐ | ☐ | ☐ | ☐ |
| 2 | Face clearly visible; recognisable as the same person as adult Aga (`AGA_dzis34_glowny`): eye shape, straight dark eyebrows, small straight nose | ☐ | ☐ | ☐ | ☐ |
| 3 | Eyes dark brown (as Marek and adult Aga), not Vera's blue-grey | ☐ | ☐ | ☐ | ☐ |
| 4 | Hair short, dark brown, straight (not blond) | ☐ | ☐ | ☐ | ☐ |
| 5 | Fair skin, the same tone as Vera and Marek | ☐ | ☐ | ☐ | ☐ |
| 6 | Plain pastel sweater and simple trousers; zero print, text or logo; no jewellery, toys, apron | ☐ | ☐ | ☐ | ☐ |
| 7 | Exactly one person; hands empty, five fingers per visible hand | ☐ | ☐ | ☐ | ☐ |
| 8 | Sweater colour, trouser colour and footwear (B) are acceptable for all D2 shots — after acceptance they are canon (BRAK DANYCH in sources) | ☐ | ☐ | — | — |
| 9 | Drawing style matches the R01 character references (e.g. adult Aga) and the look of the STYL frames (anime, soft cel shading, muted colours); zero text or watermark | ☐ | ☐ | ☐ | ☐ |
| 10 | B: whole figure head to feet, front view, the same face, hair and clothes as A | — | ☐ | — | — |
| 11 | C: turned to frame-LEFT about 45°, looking up; same face as A | — | — | ☐ | — |
| 12 | D: excited — eyes wide, eyebrows raised, mouth closed; same face as A | — | — | — | ☐ |

**Acceptance = the owner's decision recorded as an ECHO in `autobot/DECYZJE.md`** naming the accepted files. Only then the files are copied to `media/referencje/postacie/` and become the only pattern of small Aga. Before that the internal check (Evaluator + Final Control, ECHO-219) verifies items 2–7 and 9–12 on crops.

---

## 6. D2 shots of scene 7 — ON HOLD (no prompts in this file)

These shots stay **ON HOLD — do not generate**. Their frame and video prompts will be written only after the owner accepts the images above (ECHO) and after a new readiness gate (BG-01…BG-07) for those shots. This file holds no D2 prompts (ECHO-227 pt 3; lesson L1).

| Shot | Card (`KARTY_UJEC_P2.md` §4) | Waits for |
|---|---|---|
| UJ8-24 END frame | Aga stands on Vera's frame-right side, looks up | owner acceptance of A (+ B for the run in the video) |
| UJ8-25 | close two-shot Vera–Aga, Aga speaks (window 1,51–5,15 s of the clip) | acceptance of A, C, D |
| UJ8-27 | three people; Aga calls to her father, profile toward him | acceptance of A, B, D |
| UJ8-28 | Marek lifts Aga onto his LEFT forearm; Aga laughs after the line | acceptance of A, B |
| UJ8-29 | three people in one frame; Aga laughs on Marek's arm | acceptance of A, B + accepted UJ8-24 START v2 (POPRAWKI L4) |

UJ8-24 START (kitchen without Aga) does not depend on this package.

---

## 7. Readiness gate BG-01…BG-07 for this package (CHECKLISTY_KONTROLI_E01 §0, B-238)

Scope: the four reference images of section 4 (the D2 shots are outside the scope; they are ON HOLD, section 6).

| ID | Check | Evidence | Result |
|---|---|---|---|
| BG-01 | Blocking decisions closed with ECHO | D2 look and visible face → ECHO-223 (Q38 = B); preliminary status / internal acceptance → ECHO-219; own generation → ECHO-220; gate → ECHO-227. `grep -n "## ECHO-219\|## ECHO-220\|## ECHO-223\|## ECHO-227" autobot/DECYZJE.md` = 4 lines (870, 881, 907, 936). Child-image block Q-10 / RF-Z6 (R01 §6.7.3; A03 RF-Z6): the owner's decision ECHO-223 (Q38 = B) fixes the look and the visible face; that it also lifts Q-10 and allows generating this reference image is the orchestrator's reading below, not an owner's decision. ODCZYT ORKIESTRATORA: Q38 asked exactly whether and how we show the child's face; answer B means consent to generate the reference image; the image still goes through the owner's acceptance before any use. The owner may correct this reading in one sentence. Generation waits for the owner's explicit confirmation (asked as a separate question). Update: closed by owner's decision ECHO-234 (Q90 A); the sentences above stay as history. Open item: footwear / sweater colour = BRAK DANYCH, closed by the owner's acceptance of the image itself (checklist item 8), not by a default variant in a D2 prompt. | ☑ TAK — closed by owner's decision ECHO-234 (Q90 A) |
| BG-02 | Cards final, consistent with accepted audio | **Nie dotyczy:** a reference image has no mouth movement and no sound events, so it depends on no audio. For the later D2 shots the source of the card (`docs/produkcja/wideo/KARTY_UJEC_P2.md` A0.4) is `media/audio_scen/E01/E01_SCENA07_audio_v6.flac`, sha256 `62c5d2412c273c72b766a27ec7693577ababafbb548b1a0ec7f9054d30599d7f` (speech stem `E01_SCENA07_stem_mowa_v6.flac`, sha256 `652314784f9624130a3e3ece10ccef758cdd4dec0c220138117330b7b3413855`); card FC: `docs/produkcja/wideo/FC_KARTY_ECHO213_sc7_sc8.md` STATUS: PASS. | ☑ nie dotyczy |
| BG-03 | All references exist, raw URL = 200 | One attachment URL: `AGA_dzis34_glowny.jpg` → `curl -sI` HTTP 200 (operator r2). Images B–D add only result A of this file. | ☑ TAK |
| BG-04 | Only ready items carry prompts | Prompts exist only for images A–D (section 4). D2 shots: table in section 6 only, zero prompts. | ☑ TAK |
| BG-05 | Dependency matrix consistent | Section 4.0: B, C, D depend on A and inherit its status; D is required (§6 needs it for UJ8-25 and UJ8-27); section 6: every D2 shot depends on accepted A (and B/C/D), UJ8-29 also on UJ8-24 START v2. No ready item depends on a held one. | ☑ TAK |
| BG-06 | Independent Evaluator + Final Control before sending | To be filled by the Evaluator and Final Control of topic GRAF-sc7-REF-MALA-AGA-ECHO223 (their files, PASS, committed before the first image). **This file is not sent before that.** | ☑ TAK — Evaluator r4 PASS (OCENA_REF_MALA_AGA_r4.md) + FC r4 PRZYJĘTA (FC_REF_MALA_AGA.md) |
| BG-07 | Lessons of the previous package applied | Section 1 (L1–L8), each with source (FC P01-b, FC P01-c, OCENA_POPRAWKI_PACZKA_01_r1) and register (B-238, B-237, K-17). | ☑ TAK |

**Sources:** `autobot/DECYZJE.md` (ECHO-207, -219, -220, -223, -227); `docs/produkcja/wideo/KARTY_UJEC_P2.md` §1, §2, §3, §4; `docs/produkcja/grafika/BRIEF_GRAFIKI_E01_sc7_sc8.md` §3, §4.2, §6 D2; `docs/produkcja/referencje/R01_postacie_E01_anime_spec.md` §2, §3, §6.5.3, §6.6.2, §6.7, §6.7.3; `docs/produkcja/pakiet/A03_biblia_postaci.md` §4.7, §8.13; `docs/produkcja/grafika/FC_KLATEK_sc7_sc8_P01_b.md`, `_c.md`; `docs/produkcja/grafika/OCENA_POPRAWKI_PACZKA_01_r1.md`; `docs/produkcja/CHECKLISTY_KONTROLI_E01.md` §0; `docs/produkcja/REJESTR_BLEDOW_E01.md` B-238.
