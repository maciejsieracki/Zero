# Fixes for package 01: E01 scenes 7–8 (21 frames) + UJ9-03

**Dla właściciela (PL):** to plik dla zewnętrznego agenta graficznego. Agent sam pobiera wszystkie pliki z GitHuba (raw URL). Zawiera wszystkie błędy z Final Control czterech węzłów paczki 01 (P01-a…d), gotowe prompty i listy kontrolne. Decyzje z 2026-12-09: D2 (ECHO-223) — wzorce małej Agi A–D są zatwierdzone (ECHO-246): UJ8-25, UJ8-27 i UJ8-28 powstają z briefu według INSTRUKCJA_DLA_CZATU, tabela A; UJ8-24 KONIEC i UJ8-29 czekają już tylko na przyjęty UJ8-24 START v2 (§3.8) [GRAF-sc7-D2-BRIEF r1, ECHO-246: było „klatki z małą Agą czekają już tylko na zatwierdzony obraz wzorcowy dziecka”]; D6 (ECHO-224) — telefonu ściennego nie ma, Marta odbiera telefon biurkowy przy pustym stanowisku obok, klatki sc. 8 powstają według INSTRUKCJA_DLA_CZATU, tabela A (FC_KARTY_sc8_D6B); wstrzymane są tylko klatki D2 sc. 7 zależne od UJ8-24 START v2 [GRAF-sc7-D2-BRIEF r1, ECHO-246: było „wstrzymane są tylko klatki D2 sc. 7”]; D7 (ECHO-225) — plansza `REF_sala_pelna_FINAL_do_akceptacji.jpg` jest bazą sc. 8. Zgodnie z ECHO-227 pkt 3 ujęcia ON HOLD **nie mają w tym pliku promptów** — tylko tabela „ON HOLD — nie generować, czeka na: …” (sekcja 4); prompty dla nich powstaną dopiero po zwolnieniu przez orkiestratora. Wersja r2–r4 tego pliku poprawia błędy z oceny `docs/produkcja/grafika/OCENA_POPRAWKI_PACZKA_01_r1.md` (tabela niżej).


## Lessons from package 01 → what this file changes (ECHO-227, readiness gate)

| # | Lesson from package 01 and from the r1 review of this file | What changed in this file |
|---|---|---|
| L1 | Frames were generated before the blocking decisions (D2, D6, D7) were closed; a „HOLD” label next to a ready prompt was not enough (ECHO-227 point 3). | Section 4 is now only the table „ON HOLD — nie generować, czeka na: …”. No frame that waits for a decision or a reference has a prompt here. |
| L2 | The kitchen base was ambiguous: two alternatives (a B2 result kept by the agent, or M10 mirrored), and prompts said „M10 mirrored” after a file that might already be mirrored (risk of a double mirror and of two kitchen bases). | One rule (0.6): you mirror M10 once yourself, save it as `M10_mirrored.png` and attach that file; every kitchen prompt says „the attached M10_mirrored image (already mirrored — use as is)”. The brief's B2 is not used. |
| L3 | Prompts asked for the attached STYL images, but no attach list named them. | Every attach list (f) whose prompt names them lists the 12 STYL raw URLs. |
| L4 | A held frame (UJ8-29) attached a rejected frame (UJ8-24 of package 01) as its pattern. | Inputs are only repository files that are accepted references, or your own results that this file names; a frame that attaches a result inherits its status (0.6). UJ8-29 waits for the accepted UJ8-24 START v2 (section 4). |
| L5 | A register entry (WIDEO-E01-K2-001, „blokuje wykonanie”) was not addressed. | 3.2 states what K2-001 means for UJ8-04 and what you do. |
| L6 | FC wrote „windows unchanged” while the mask covered the inner halves of the windows. | 3.2 now prescribes a full regeneration without a mask (the v2 mask left traces, FC GRAF-API-010) and says what the two windows and the pillar must look like, with the ratio 0.27–0.36 for each window. [PORZADKI-sc7-sc8-04 r1: was „3.2 says exactly which window parts are in the mask, what changes there and what stays.”] |
| L7 | A check referred to another frame (UJ9-15) without a file. | 3.10 names the source to compare with (the UJ9-15 shot card; no UJ9-15 frame exists yet). |
| L8 | Output names did not follow 0.2 (an export named `_v2`). | Exports always end in `_1920x1080`; new versions in `_v2` / `_v3` (0.2, section 4). |
| L9 | Masked patches left traces (grey strips, ghost leg, stripes); frames came at 1672×941. | Unchanged from r1: new mask geometry or full regeneration (0.4); single Lanczos export to 1920×1080 (0.3). |
| L10 | A list of forbidden frames came out incomplete: it missed frames that attach the result of a held block (r2 review), and INSTRUKCJA_DLA_CZATU step 6 still said „make blocks 30–45 in order”. | Section 0 starts with a whitelist of the only 10 frames that may be generated in this fix package; other sc8 frames: INSTRUKCJA table A; held: D2 rows of section 4. Section 4 lists every held frame with the block it inherits the hold from, checked by a script over all attach lists (transitive closure, difference 0). |

---

## 0. Read this first

**OVERRIDING RULE — STATUS binds the frame state:** the state of a frame (pass, FIX, edit areas, export status) is bound by `media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md` and the FC file it names; where this package differs, STATUS wins („Stan klatki (przebieg, FIX, obszary edycji, status eksportu) wiąże wg `media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md` i wskazanego tam FC; przy rozbieżności z paczką wygrywa STATUS”). Every frame state given in this package names its FC or STATUS file and the date it was read.

[PORZADKI-sc7-sc8-05 r7: paragraph added (nota orkiestratora 66b9ce0, point 1); was: none — section 0 began directly with the WHITELIST below]

**WHITELIST — W tej paczce wolno wygenerować WYŁĄCZNIE te klatki (you may generate ONLY these frames in this package):**

| # | Frame | Brief block | Section | Attaches the result of a held block? |
|---|---|---|---|---|
| 1 | UJ8-01 START → `E01_SC07_UJ8-01_start_v4.png` (pass 4 of 5) | 1 | 3.1 | no — attaches only M09, the package-01 file and the STYL frames |
| 2 | UJ8-04 START → `E01_SC07_UJ8-04_start_v3.png` [PORZADKI-sc7-sc8-04 r2: was „`E01_SC07_UJ8-04_start_v2.png`”] | 4 | 3.2 | no — M09, Marek references, package-01 UJ8-04 (framing guide and Marek's TRUE pose only; full regeneration, not a base) and accepted UJ8-10, STYL [PORZADKI-sc7-sc8-04 r1: was „no — M09, Marek references, package-01 UJ8-04 and accepted UJ8-10, STYL”] |
| 3 | UJ8-11 START → `E01_SC07_UJ8-11_start_v3.png` [PORZADKI-sc7-sc8-04 r2: was „`E01_SC07_UJ8-11_start_v2.png`”] | 10 | 3.3 | no — M09, Vera and Marek references, package-01 UJ8-11 (framing guide only) and UJ8-12, `M09…widok_S` (door position only; the blackboard on the RIGHT wall of that image is NOT valid), STYL [PORZADKI-sc7-sc8-02 r3: was „… package-01 UJ8-11 and UJ8-12, STYL”]; R5 `DOWOD_UJ8-11_R5_native.png` (framing, poses and door side only; never the mouths) [PORZADKI-sc7-sc8-04 r1: R5 added] |
| 4 | UJ8-12 START → `E01_SC07_UJ8-12_start_v4.png` (pass 4 of 5) | 11 | 3.4 | no — `E01_SC07_UJ8-12_start_v3_native.png` (base, FC GRAF-API-008) and M09 |
| 5 | UJ8-20 START → no new image: complete the package of the delivered `E01_SC07_UJ8-20_start_v2.png` (mask, prompt and negative, edit parameters; FC GRAF-API-012) | 19 | 3.5 | no — nothing is generated |
| 6 | UJ8-23 START → `E01_SC07_UJ8-23_start_v3.png` (pass 3 of 5) | 22 start | 3.6 | no — M10_mirrored, references, package-01 UJ8-20 / UJ8-23 / UJ8-24 START (UJ8-24 START is not held), STYL |
| 7 | UJ8-23 KONIEC → `E01_SC07_UJ8-23_koniec_v2.png` | 22 end | 3.7 | no — the accepted UJ8-23 START (whitelist #6; none yet: v2 FAIL), M10_mirrored, references; WAIT until that START is accepted |
| 8 | UJ8-24 START → `E01_SC07_UJ8-24_start_v2.png` | 23 start | 3.8 | no — M10_mirrored, Vera, package-01 UJ8-24 START, your UJ8-23 KONIEC v2 (whitelist #7), STYL |
| 9 | UJ9-02 START → `E01_SC08_UJ9-02_start_v3.png` | 31 | 3.9 | no — widok_S_v5, room board, duty-officer references, STYL (accepted files only) |
| 10 | UJ9-16 START → `E01_SC08_UJ9-16_start_v2.png` | 44 | 3.10 | no — M02 main v6, S2-H frame, room board, package-01 UJ9-16, STYL |

[PORZADKI-sc7-sc8-05 r2: whitelist rows 1, 4, 5, 6, 7 (file names per STATUS_WERYFIKACJI and FC GRAF-API-008/-012; no existing file named as a new output), was: „| 1 | UJ8-01 START → `E01_SC07_UJ8-01_start_v3.png` | 1 | 3.1 | no — attaches only M09, the package-01 file and the STYL frames |” / „| 4 | UJ8-12 START → `E01_SC07_UJ8-12_start_v2.png` | 11 | 3.4 | no — M09, Vera references, package-01 UJ8-12, STYL |” / „| 5 | UJ8-20 START → `E01_SC07_UJ8-20_start_v2.png` | 19 | 3.5 | no — M10_mirrored, Vera and Marek references, package-01 UJ8-20, STYL |” / „| 6 | UJ8-23 START → `E01_SC07_UJ8-23_start_v2.png` | 22 start | 3.6 | no — M10_mirrored, references, package-01 UJ8-20 / UJ8-23 / UJ8-24 START (UJ8-24 START is not held), STYL |” / „| 7 | UJ8-23 KONIEC → `E01_SC07_UJ8-23_koniec_v2.png` | 22 end | 3.7 | no — your UJ8-23 START v2 (whitelist #6), M10_mirrored, references |”]

The lossless exports of section 2 (UJ8-10, -22, -26, -30 → `_1920x1080`) are exports, not generations. UJ8-22, -26 and -30 are accepted; UJ8-10: ACCEPTED by independent EVAL and FC GRAF-API-014 r3 (cc2d2900), SHA-256 eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474; export already published, no further upload (`media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md`, section A, read 2026-12-10). [PORZADKI-sc7-sc8-05 r7: was „UJ8-22, -26 and -30 are accepted; UJ8-10 is delivered (16bddfd/c04f983), under verification; do not re-export or overwrite.”] [PORZADKI-sc7-sc8-05 r6: was „The four lossless exports of section 2 (UJ8-10, -22, -26, -30 → `_1920x1080`) are exports, not generations; they are allowed too.”]

**Scene 8 instruction — accepted (r4, ECHO-232).** Było (r3): „Every other sc7–8 frame is ON HOLD. Do not run INSTRUKCJA_DLA_CZATU step 4–6 blocks 30–45 until a new sc8 instruction is published (the sc8 desk-phone rewrite is still under review).” → jest: the scene-8 desk-phone instruction is accepted by Final Control (https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/FC_KARTY_sc8_D6B.md). Scene-8 blocks 30–45, **except blocks 31 (UJ9-02) and 44 (UJ9-16)**, are made according to https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/INSTRUKCJA_DLA_CZATU.md, step 4, **table A („gotowe”)**, from the brief blocks, as new frames, not as fixes from this file. Blocks 31 (UJ9-02) and 44 (UJ9-16) remain pending in Table B until their respective corrections from this file (§§3.9–3.10) pass the required check. They are not READY for the Table A path. [PORZADKI-sc7-sc8-01: było „Scene-8 blocks 30–45 are made according to … table A” with no exception → jest: blocks 31 and 44 excluded, as in INSTRUKCJA tables A/B.] Of the scene-7 frames with small Aga, UJ8-24 KONIEC and UJ8-29 stay ON HOLD (section 4); UJ8-25, UJ8-27 and UJ8-28 are made from the brief per INSTRUKCJA_DLA_CZATU table A, not from this file. [GRAF-sc7-D2-BRIEF r1, ECHO-246: było „The scene-7 frames with small Aga (D2 rows of section 4) stay ON HOLD.”] In this fix package you generate only the whitelist above.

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

| # | Frame | Evaluated passes so far (source: STATUS_WERYFIKACJI_2026-12-10 and the FC files in `media/grafika_api/`) | Your delivery from this file |
|---|---|---|---|
| 1 | UJ8-01 START | 1: r1 on `E01_SC07_UJ8-01_start.png` (commit `b902682`); 2: package 01; 3: `E01_SC07_UJ8-01_start_v3.png` — FC GRAF-API-012: BLOCK (FAIL) | **pass 4 of 5** → `E01_SC07_UJ8-01_start_v4.png` (full regeneration, 3.1 (c)) |
| 2 | UJ8-04 START | 1: package 01; 2: `E01_SC07_UJ8-04_start_v2.png` — FC GRAF-API-010: BLOCK | **pass 3 of 5** → `E01_SC07_UJ8-04_start_v3.png` |
| 3 | UJ8-10 START | 1: package 01 — ACCEPTED | export only, no new pass |
| 4 | UJ8-11 START | 1: package 01; 2: `E01_SC07_UJ8-11_start_v2.png` — FC GRAF-API-009: BLOCK | **pass 3 of 5** → `E01_SC07_UJ8-11_start_v3.png` |
| 5 | UJ8-12 START | 1: package 01; 2: `E01_SC07_UJ8-12_start_v2.png` — FC GRAF-API-005: BLOCK; 3: `E01_SC07_UJ8-12_start_v3.png` — FC GRAF-API-008: FAIL | **pass 4 of 5** → `E01_SC07_UJ8-12_start_v4.png` |
| 6 | UJ8-20 START | 1: package 01; 2: `E01_SC07_UJ8-20_start_v2.png` — FC GRAF-API-012: image without error, WAIT (process: package incomplete) | no new image and no new pass: complete the v2 package (mask, prompt and negative, edit parameters) |
| 7 | UJ8-22 START | 1: package 01 — ACCEPTED; export delivered | export done (`E01_SC07_UJ8-22_start_1920x1080.png` exists), no new pass |
| 8 | UJ8-23 START | 1: package 01; 2: `E01_SC07_UJ8-23_start_v2.png` — FC GRAF-API-012: BLOCK (FAIL) | **pass 3 of 5** → `E01_SC07_UJ8-23_start_v3.png` |
| 9 | UJ8-23 KONIEC | 1: package 01 | **pass 2 of 5** → `E01_SC07_UJ8-23_koniec_v2.png` (after #8 is accepted) |
| 10 | UJ8-24 START | 1: package 01 | **pass 2 of 5** → `E01_SC07_UJ8-24_start_v2.png` (after #9) |
| 11 | UJ8-25 START | 1: package 01; 2: `E01_SC07_UJ8-25_start_v2.png` — FC GRAF-API-006: CLEAR, ACCEPTED | ACCEPTED — do not generate |
| 12 | UJ8-26 START | 1: package 01 — ACCEPTED; export delivered | export done (`E01_SC07_UJ8-26_start_1920x1080.png` exists), no new pass |
| 13 | UJ8-29 START | 1: package 01 | ON HOLD (section 4); pass 2 of 5 on release |
| 14 | UJ8-30 START | 1: package 01 — ACCEPTED; export delivered | export done (`E01_SC07_UJ8-30_start_1920x1080.png` exists), no new pass |
| 15 | UJ9-02 START | 1: r1 on `E01_SC08_UJ9-02_start.png` (commit `b902682`); 2: package 01 | **pass 3 of 5** → `E01_SC08_UJ9-02_start_v3.png` |
| 16 | UJ9-04 START | 1: package 01 | not from this file (INSTRUKCJA table A, block 33); counter in STATUS_WERYFIKACJI |
| 17 | UJ9-05 START | 1: package 01 | not from this file (INSTRUKCJA table A, block 34); counter in STATUS_WERYFIKACJI |
| 18 | UJ9-06 START | 1: package 01 | not from this file (INSTRUKCJA table A, block 35); counter in STATUS_WERYFIKACJI |
| 19 | UJ9-07 START | 1: package 01 | not from this file (INSTRUKCJA table A, block 36); counter in STATUS_WERYFIKACJI |
| 20 | UJ9-10 START | 1: package 01 | not from this file (INSTRUKCJA table A, block 39); counter in STATUS_WERYFIKACJI |
| 21 | UJ9-16 START | 1: package 01 | **pass 2 of 5** → `E01_SC08_UJ9-16_start_v2.png` |
| + | UJ9-03 START (not in package 01) | counter per STATUS_WERYFIKACJI (it leads the count): 1: package 02 `E01_SC08_UJ9-03_start_1920x1080.png` — FC_P02: BLOCK (FAIL 1/5); the earlier r1 on `E01_SC08_UJ9-03_start.png` (commit `b902682`) is not counted by STATUS | **pass 2 of 5**, not from this file (INSTRUKCJA table A, block 32) |

[PORZADKI-sc7-sc8-05 r3: row 9 of the table above, was „| 9 | UJ8-23 KONIEC | 1: package 01 | **pass 2 of 5** → `E01_SC07_UJ8-23_koniec_v2.png` (after #8) |”]

[PORZADKI-sc7-sc8-05 r2: §0.1 rows 1, 6, 8 and + after FC GRAF-API-012 and the orchestrator note before r2 (UJ9-03: STATUS leads the counter; the old §0.1 counted r1 b902682 as pass 1, STATUS counts package 02 as 1/5 — discrepancy recorded here), was: „| 1 | UJ8-01 START | 1: r1 on `E01_SC07_UJ8-01_start.png` (commit `b902682`); 2: package 01; 3: `E01_SC07_UJ8-01_start_v3.png` — GRAF-API-012 (Evaluator; Final Control pending): BLOCK | **pass 4 of 5** → `E01_SC07_UJ8-01_start_v4.png`, only if Final Control GRAF-API-012 rejects v3 |” / „| 6 | UJ8-20 START | 1: package 01; 2: `E01_SC07_UJ8-20_start_v2.png` — GRAF-API-012 (Evaluator; Final Control pending): WAIT (process: package incomplete) | no new image now: complete the v2 package; **pass 3 of 5** → `E01_SC07_UJ8-20_start_v3.png` only if Final Control GRAF-API-012 rejects the image |” / „| 8 | UJ8-23 START | 1: package 01; 2: `E01_SC07_UJ8-23_start_v2.png` — GRAF-API-012 (Evaluator; Final Control pending): BLOCK | **pass 3 of 5** → `E01_SC07_UJ8-23_start_v3.png`, after Final Control GRAF-API-012 |” / „| + | UJ9-03 START (not in package 01) | r1 on `E01_SC08_UJ9-03_start.png` (commit `b902682`); package 02 `E01_SC08_UJ9-03_start_1920x1080.png` — FC_P02: BLOCK | not from this file (INSTRUKCJA table A, block 32); counter in STATUS_WERYFIKACJI |”]

[PORZADKI-sc7-sc8-04 r2: rows UJ8-04 and UJ8-11 added (counters from STATUS_WERYFIKACJI_2026-12-10, section C); was „| the other 14 rejected frames | package 01 | — | **pass 2 of 5** |”] [PORZADKI-sc7-sc8-04 r3: this note moved from between the table rows (it stood after the row „the other 12 rejected frames” and before the row „the 4 accepted frames”) to below the table]

[PORZADKI-sc7-sc8-05 r1: was (the whole table above, row by row): | Frame | Pass 1 | Pass 2 | Your delivery from this file | / |---|---|---|---| / | UJ8-01 | r1 on `E01_SC07_UJ8-01_start.png` (commit `b902682`) | package 01 | **pass 3 of 5** | / | UJ9-02 | r1 on `E01_SC08_UJ9-02_start.png` (commit `b902682`) | package 01 | **pass 3 of 5** | / | UJ9-03 | r1 on `E01_SC08_UJ9-03_start.png` (commit `b902682`) | (not delivered) | **pass 2 of 5** | / | UJ8-04 | package 01 | `E01_SC07_UJ8-04_start_v2.png` (FC GRAF-API-010: BLOCK) | **pass 3 of 5** | / | UJ8-11 | package 01 | `E01_SC07_UJ8-11_start_v2.png` (FC GRAF-API-009: BLOCK) | **pass 3 of 5** | / | the other 12 rejected frames | package 01 | — | **pass 2 of 5** | / | the 4 accepted frames | package 01 (ACCEPTED) | — | export only, no new pass | → is: one row per frame of section 1 (21 + UJ9-03, the same frames and order as section 1; the old table counted 16 rejected package-01 frames against 17 in section 1), passes from STATUS_WERYFIKACJI_2026-12-10 and the FC files, next file names checked with `find media/grafika_wyniki`]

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
- This applies to the 4 ACCEPTED frames (section 2). UJ9-10 is made per INSTRUKCJA table A (block 39), outside this fix package; if it is ever delivered as an export of the package-01 file, its name is `E01_SC08_UJ9-10_start_1920x1080.png` (0.2).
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
- **A block that attaches the result of another block inherits that block's decisions and statuses.** If the input is HELD (D2) or WAIT, the frame that uses it is HELD or WAIT too.
- **Kitchen base — one rule (replaces the brief's B2).** The brief's base image B2 is not in the repository and is not used here; your own earlier B2 result is not used either (it was never evaluated, ECHO-219). For every kitchen frame:
  1. download https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg;
  2. flip it horizontally (left-right) **once**, with no other change (no crop, no resize, no colour change), and save it as **`M10_mirrored.png`**;
  3. check `M10_mirrored.png`: the stove with the kettle and the refrigerator stand at the frame-LEFT, the round table and the window with the sink at the frame-RIGHT. If the stove is at the frame-right, you have the original: start again from step 1;
  4. attach `M10_mirrored.png` (never the original M10 file) wherever an attach list (f) names it; write its SHA-256 in the report.
  
  Every kitchen prompt says „the attached M10_mirrored image (already mirrored — use as is)”: the attached file is used exactly as it is, it is never flipped again.
- **Owner decisions of 2026-12-09 (they override the brief where they differ):**
  - **D2 decided (ECHO-223):** small Aga looks like a young child whose look fits her approved voice; her face is visible. Her age is **never written as a number** in prompts or any text: prompts say „young child”. The child references A–D are **approved** (ECHO-246, `media/referencje/postacie/AGA_P2_mala_*.png`): UJ8-25, UJ8-27 and UJ8-28 are released to the brief (INSTRUKCJA table A); UJ8-24 END and UJ8-29 still wait for the accepted UJ8-24 START v2 (section 4). [GRAF-sc7-D2-BRIEF r1, ECHO-246: było „UJ8-24 END, UJ8-25, UJ8-27, UJ8-28 and UJ8-29 wait for the **approved child reference image**; UJ8-29 also waits for the accepted UJ8-24 START v2 (section 4).”]
  - **D6 decided (ECHO-224):** **there is no wall telephone** in the dispatch room. Marta answers the **desk telephone at the empty neighbouring workstation**. The room looks as in scenes 3 and 6. The scene-8 staging follows the accepted card (FC_KARTY_sc8_D6B; INSTRUKCJA table A); base images **B3 and B4 (wall phone) are cancelled**. Every scene-8 negative prompt in this file carries „wall telephone, wall-mounted phone”.
  - **D7 decided (ECHO-225):** the full-room board https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg is the **base of every scene-8 shot with desks**; it is attached to every scene-8 frame in this file.
- Chains in this file: UJ8-23 START v3 → UJ8-23 KONIEC v2 → UJ8-24 START v2 (chair position); UJ8-01 v4 is made in this file (3.1; v3 has FAIL, FC GRAF-API-012). [PORZADKI-sc7-sc8-05 r3: was „Chains in this file: UJ8-23 START v2 → UJ8-23 KONIEC v2 → UJ8-24 START v2 (chair position); UJ8-01 v3 is made in this file (3.1).”] Block 18 (UJ8-19, same K3 framing) is not part of this fix package and is not made from this file; it is in INSTRUKCJA **table B** (WAIT): it waits for the acceptance of UJ8-01 (v4 or later, 3.1), and only then, after a new instruction from the owner, is it made with its input „result of block 1” = the accepted UJ8-01 (v4 or later). [PORZADKI-sc7-sc8-05 r3: was „it waits for the acceptance of `E01_SC07_UJ8-01_start_v3.png` (3.1), and only then, after a new instruction from the owner, is it made with its input „result of block 1” = the accepted UJ8-01 v3.”] [PORZADKI-sc7-sc8-01: było „it belongs to INSTRUKCJA table A, where its input „result of block 1” is the accepted UJ8-01 v3” → jest: table B, waiting for UJ8-01 v3.] Held chain (section 4, no prompts here): UJ8-24 START v2 → UJ8-29. A later frame may be produced from the exact bytes of the earlier one; its continuity check waits until the earlier one is accepted (K-39, B-230).

### 0.7 Checks that apply to every frame (add them to each self-check list)

- **K-17 / V-17 mouth:** in every START frame all mouths are closed, lips together. If the person speaks in the shot (field „Czy mówi” in the brief), the whole mouth is visible, uncovered, and wide enough to animate, measured at 1920×1080: **about 40 px or more** in single-person shots and close-ups; **about 29 px or more** in two-person shots where the shot card foresees a small mouth (owner decision ECHO-226; in scenes 7–8 the card says this only for UJ8-23). Measure the mouth width in pixels after export and write it in the report. If it is smaller than the threshold, say so in the report; do not hide it.
- **K-36 / V-55 fixed camera anchors:** pick at least three fixed points of the set that do not lie on one line (for example a door corner, a window corner and a table edge) and compare their positions and the vanishing directions with the neighbouring accepted frame named in the entry. A change in the size of the people alone does not prove a camera change.
- **V-62 / V-63:** for local edits, the mask and diff evidence of 0.4.
- **Text:** zoom ×3 on screens, keys, papers, labels and boards: no letters, numbers or logos.
- **Anatomy:** five fingers per visible hand, every hand joined to its arm (zoom ×3).
- **People count** exactly as the prompt says; nobody bows.

---

## 1. Summary of the 21 frames (+ UJ9-03)

Fix types: **local edit** · **full regeneration** · **export 1920×1080 only** · **ON HOLD** (section 4: no prompt in this file; do not generate).

| # | Frame | FC verdict (node) | Fix type | Can be done now? | Pass | Output file |
|---|---|---|---|---|---|---|
| 1 | UJ8-01 START | REJECTED (a); v3 FAIL (FC GRAF-API-012) | full regeneration (3.1 (c): a trace remained on the frame edge) | **yes** | 4/5 | `E01_SC07_UJ8-01_start_v4.png` |
| 2 | UJ8-04 START | REJECTED (a) | full regeneration, no mask (see 3.2) [PORZADKI-sc7-sc8-04 r1: was „local edit”] | **yes** | 3/5 | `E01_SC07_UJ8-04_start_v3.png` [PORZADKI-sc7-sc8-04 r2: was „2/5”, „`E01_SC07_UJ8-04_start_v2.png`”] |
| 3 | UJ8-10 START | **ACCEPTED** (a) | export 1920×1080 only | **ACCEPTED by independent EVAL and FC GRAF-API-014 r3 (cc2d2900), SHA-256 eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474; export already published, no further upload** | — | `E01_SC07_UJ8-10_start_1920x1080.png`: ACCEPTED by independent EVAL and FC GRAF-API-014 r3 (cc2d2900), SHA-256 eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474; export already published, no further upload (`media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md`, section A, read 2026-12-10) |
| 4 | UJ8-11 START | REJECTED (a) | full regeneration (door moves to frame-LEFT, see 3.3) [PORZADKI-sc7-sc8-02 r3: was „local edit”] | **yes** | 3/5 | `E01_SC07_UJ8-11_start_v3.png` [PORZADKI-sc7-sc8-04 r2: was „2/5”, „`E01_SC07_UJ8-11_start_v2.png`”] |
| 5 | UJ8-12 START | REJECTED (a) | local edit | **yes** | 4/5 | `E01_SC07_UJ8-12_start_v4.png` |
| 6 | UJ8-20 START | REJECTED (b); v2 image without error, WAIT process (FC GRAF-API-012) | complete the v2 package only (mask, prompt and negative, edit parameters) | **yes — package only, no new image** | 2/5 (no new pass) | none (`E01_SC07_UJ8-20_start_v2.png` is delivered; do not overwrite) |
| 7 | UJ8-22 START | **ACCEPTED** (b) | export 1920×1080 only | **done** (export exists) | — | none (`E01_SC07_UJ8-22_start_1920x1080.png` is delivered; do not re-export) |
| 8 | UJ8-23 START | REJECTED (b); v2 FAIL (FC GRAF-API-012) | full regeneration | **yes** (camera per FC P01-b; K-17 threshold ≈ 29 px, ECHO-226) | 3/5 | `E01_SC07_UJ8-23_start_v3.png` |
| 9 | UJ8-23 KONIEC | REJECTED (b) | full regeneration as derivative of the new START | **yes, after #8 is accepted** | 2/5 | `E01_SC07_UJ8-23_koniec_v2.png` |
| 10 | UJ8-24 START | REJECTED (b) | local edit | **yes, after #9** | 2/5 | `E01_SC07_UJ8-24_start_v2.png` |
| 11 | UJ8-25 START | REJECTED (c); v2 **ACCEPTED** (FC GRAF-API-006) | none | **no — ACCEPTED, do not generate** | — | none (`E01_SC07_UJ8-25_start_v2.png` is accepted) |
| 12 | UJ8-26 START | **ACCEPTED** (c) | export 1920×1080 only | **done** (export exists) | — | none (`E01_SC07_UJ8-26_start_1920x1080.png` is delivered; do not re-export) |
| 13 | UJ8-29 START | REJECTED (c) | **ON HOLD — section 4** (no prompt in this file) | **no — ON HOLD** | 2/5 on release | see section 4 |
| 14 | UJ8-30 START | **ACCEPTED** (c) | export 1920×1080 only | **done** (export exists) | — | none (`E01_SC07_UJ8-30_start_1920x1080.png` is delivered; do not re-export) |
| 15 | UJ9-02 START | REJECTED (d) | full regeneration | **yes** (not a phone shot; D6 does not apply) | 3/5 | `E01_SC08_UJ9-02_start_v3.png` |
| 16 | UJ9-04 START | REJECTED (d) | not in this fix package: new frame per INSTRUKCJA table A, block 33 (r4; było „ON HOLD — section 4”) | via INSTRUKCJA | — | per INSTRUKCJA |
| 17 | UJ9-05 START | REJECTED (d) | not in this fix package: new frame per INSTRUKCJA table A, block 34 (r4; było „ON HOLD — section 4”) | via INSTRUKCJA | — | per INSTRUKCJA |
| 18 | UJ9-06 START | REJECTED (d) | not in this fix package: new frame per INSTRUKCJA table A, block 35 (r4; było „ON HOLD — section 4”) | via INSTRUKCJA | — | per INSTRUKCJA |
| 19 | UJ9-07 START | REJECTED (d) | not in this fix package: new frame per INSTRUKCJA table A, block 36 (r4; było „ON HOLD — section 4”) | via INSTRUKCJA | — | per INSTRUKCJA |
| 20 | UJ9-10 START | REJECTED (d) | not in this fix package: new frame per INSTRUKCJA table A, block 39 (r4; było „ON HOLD — section 4”) | via INSTRUKCJA | — | per INSTRUKCJA |
| 21 | UJ9-16 START | REJECTED (d) | full regeneration | **yes** (not a phone shot; D6 does not apply) | 2/5 | `E01_SC08_UJ9-16_start_v2.png` |
| + | UJ9-03 START (not in package 01) | REJECTED r1 (WIDEO-E01-K-003); package 02 FAIL 1/5 (FC_P02, STATUS) | not in this fix package: new frame per INSTRUKCJA table A, block 32 (r4; było „ON HOLD — section 4”) | via INSTRUKCJA | 2/5 (STATUS) | per INSTRUKCJA |

[PORZADKI-sc7-sc8-05 r6: row 3 of the table above, was „| 3 | UJ8-10 START | **ACCEPTED** (a) | export 1920×1080 only | **yes** | — | `E01_SC07_UJ8-10_start_1920x1080.png` |”]

[PORZADKI-sc7-sc8-05 r7: row 3 of the table above, was „| 3 | UJ8-10 START | **ACCEPTED** (a) | export 1920×1080 only | **no — delivered (16bddfd/c04f983), under verification; do not re-export or overwrite** | — | none (`E01_SC07_UJ8-10_start_1920x1080.png` is delivered (16bddfd/c04f983), under verification; do not re-export or overwrite) |”]

[PORZADKI-sc7-sc8-05 r3: row 9 of the table above, was „| 9 | UJ8-23 KONIEC | REJECTED (b) | full regeneration as derivative of the new START | **yes, after #8** | 2/5 | `E01_SC07_UJ8-23_koniec_v2.png` |”]

[PORZADKI-sc7-sc8-05 r2: §1 rows 1, 6, 8 and + after FC GRAF-API-012 and STATUS, was: „| 1 | UJ8-01 START | REJECTED (a) | local edit with new mask geometry; full regeneration if any trace remains | **only if Final Control GRAF-API-012 rejects v3** | 4/5 | `E01_SC07_UJ8-01_start_v4.png` |” / „| 6 | UJ8-20 START | REJECTED (b) | local edit | **no new image now** (v2 in GRAF-API-012: WAIT, complete the package) | 3/5 only if Final Control GRAF-API-012 rejects the image | `E01_SC07_UJ8-20_start_v3.png` (only then) |” / „| 8 | UJ8-23 START | REJECTED (b) | full regeneration | **after Final Control GRAF-API-012** (camera per FC P01-b; K-17 threshold ≈ 29 px, ECHO-226) | 3/5 | `E01_SC07_UJ8-23_start_v3.png` |” / „| + | UJ9-03 START (not in package 01) | REJECTED r1 (WIDEO-E01-K-003) | not in this fix package: new frame per INSTRUKCJA table A, block 32 (r4; było „ON HOLD — section 4”) | via INSTRUKCJA | — | per INSTRUKCJA |”]

[PORZADKI-sc7-sc8-05 r1: rows 1, 5, 6, 7, 8, 11, 12 and 14 of the table above, was: „| 1 | UJ8-01 START | REJECTED (a) | local edit with new mask geometry; full regeneration if any trace remains | **yes** | 3/5 | `E01_SC07_UJ8-01_start_v3.png` |” / „| 5 | UJ8-12 START | REJECTED (a) | local edit | **yes** | 2/5 | `E01_SC07_UJ8-12_start_v2.png` |” / „| 6 | UJ8-20 START | REJECTED (b) | local edit | **yes** | 2/5 | `E01_SC07_UJ8-20_start_v2.png` |” / „| 7 | UJ8-22 START | **ACCEPTED** (b) | export 1920×1080 only | **yes** | — | `E01_SC07_UJ8-22_start_1920x1080.png` |” / „| 8 | UJ8-23 START | REJECTED (b) | full regeneration | **yes** (camera per FC P01-b; K-17 threshold ≈ 29 px, ECHO-226) | 2/5 | `E01_SC07_UJ8-23_start_v2.png` |” / „| 11 | UJ8-25 START | REJECTED (c) | **ON HOLD — section 4** (no prompt in this file) | **no — ON HOLD** | 2/5 on release | see section 4 |” / „| 12 | UJ8-26 START | **ACCEPTED** (c) | export 1920×1080 only | **yes** | — | `E01_SC07_UJ8-26_start_1920x1080.png` |” / „| 14 | UJ8-30 START | **ACCEPTED** (c) | export 1920×1080 only | **yes** | — | `E01_SC07_UJ8-30_start_1920x1080.png` |” → is: passes and file names from STATUS_WERYFIKACJI_2026-12-10 and the FC files; no row names an existing file as a new result]

**Dispatch priority for READY items (not a single global queue):** (1) UJ8-10 export: ACCEPTED by independent EVAL and FC GRAF-API-014 r3 (cc2d2900), SHA-256 eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474; export already published, no further upload (`media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md`, section A, read 2026-12-10); the exports of UJ8-22, UJ8-26 and UJ8-30 are accepted (section 2); [PORZADKI-sc7-sc8-05 r7: was „(1) no export to make: UJ8-10 is delivered (16bddfd/c04f983), under verification; do not re-export or overwrite; the exports of UJ8-22, UJ8-26 and UJ8-30 are accepted (section 2);”] [PORZADKI-sc7-sc8-05 r6: was „(1) the export of UJ8-10 (section 2; the exports of UJ8-22, UJ8-26 and UJ8-30 are accepted);”] (2) UJ8-01; (3) UJ8-04, UJ8-11, UJ8-12; (4) UJ8-20: complete the v2 package only, no new image; [PORZADKI-sc7-sc8-05 r3: was „(1) the four exports of section 2; (2) UJ8-01; (3) UJ8-04, UJ8-11, UJ8-12; (4) UJ8-20;”] (5) UJ8-23 START → UJ8-23 KONIEC → UJ8-24 START; (6) UJ9-02; (7) UJ9-16. The independent-lane rule in INSTRUKCJA_DLA_CZATU Step 4 applies; it cannot bypass any required input, verification or actual dependency in a chain. **Do not touch the ON HOLD frames** (section 4: UJ8-24 END and UJ8-29 — waiting for the accepted UJ8-24 START v2) until the orchestrator releases them; UJ8-25, UJ8-27 and UJ8-28 are not part of this fix package (brief, INSTRUKCJA table A). [GRAF-sc7-D2-BRIEF r1, ECHO-246: było „(section 4: UJ8-24 END, UJ8-25, UJ8-27, UJ8-28, UJ8-29 — D2, waiting for the accepted reference image of small Aga, ECHO-234) until the orchestrator releases them with new prompts”] In this fix package only the whitelist in section 0 may be generated. sc8 blocks 30–45 except 31 and 44: generate per INSTRUKCJA_DLA_CZATU.md table A (FC_KARTY_sc8_D6B accepted); this file does not hold them. Blocks 31 (UJ9-02) and 44 (UJ9-16) are INSTRUKCJA table B rows made only from this file, steps (6) and (7) above (sections 3.9, 3.10). [PORZADKI-sc7-sc8-01: było „sc8 blocks 30–45: generate per … table A” with no exception → jest: 31 and 44 excluded.] [r4: było — the list also named UJ9-01, UJ9-03 START/KONIEC, UJ9-04…-14, UJ9-15, UJ9-17 → jest — removed, INSTRUKCJA table A]

---

## 2. ACCEPTED — DO NOT CHANGE

These four frames passed Evaluator and Final Control. **Do not edit, regenerate or retouch them.** The only task is the lossless export to 1920×1080 described in 0.3. Their content is the **continuity pattern** for their neighbours: where a neighbour has to match, it matches these frames, never the other way round.

| Frame | Package-01 file (size, SHA-256) | Task | Continuity pattern for |
|---|---|---|---|
| UJ8-10 START (K2) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-10_start.png (**1671×941**, `09e097d3…0c86`) | export `E01_SC07_UJ8-10_start_1920x1080.png` (`media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/UJ8-10_START_v2/`): ACCEPTED by independent EVAL and FC GRAF-API-014 r3 (cc2d2900), SHA-256 eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474; export already published, no further upload (`media/grafika_api/STATUS_WERYFIKACJI_2026-12-10.md`, section A, read 2026-12-10) | **UJ8-04**: the window pillar of the K2 wall (x 521–649 ≈ 128 px against a window ≈ 477 px, ratio ≈ 0.27); Marek's face, hair and shirt in K2. FC note: the lamp table geometry of K2 stays WAIT until B1; that is not a change request. |
| UJ8-22 START (KC) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-22_start.png (1672×941, `d02a1c8a…1787`) | DONE: export `E01_SC07_UJ8-22_start_1920x1080.png` delivered and accepted (FC GRAF-API-012: CLEAR; 615cae6); do not re-export | all KC kitchen frames (**UJ8-25**): plain magnets on the refrigerator, the container on top of the refrigerator, anchor order refrigerator → wall hanging → framed picture → high chair, 1 pot, lid on the counter, spoon in Vera's right hand. |
| UJ8-26 START (KC) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-26_start.png (1672×941, `b3174100…c0e7`) | DONE: export `E01_SC07_UJ8-26_start_1920x1080.png` delivered and accepted (FC GRAF-API-012: CLEAR; 615cae6); do not re-export | **UJ8-25**: Vera's face, bun and navy top in KC; wooden spoon raised above the pot in her right hand (end state of UJ8-25). |
| UJ8-30 START (KC) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-30_start.png (1672×941, `8cedc9c9…3ce6`) | DONE: export `E01_SC07_UJ8-30_start_1920x1080.png` delivered and accepted (FC GRAF-API-012: CLEAR; 615cae6); do not re-export | **UJ8-29**: wooden spoon held in the right hand, **lowered at the hip**, left hand free; 1 pot and kettle on the stove, lid on the counter, empty high chair, anchor order refrigerator → wall hanging → framed picture → high chair. UJ8-29 is adapted to this frame. |

[PORZADKI-sc7-sc8-05 r6: §2 row UJ8-10, column „Task”, was „export → `E01_SC07_UJ8-10_start_1920x1080.png` — STILL TO DO (FC GRAF-API-012: the set of §2 lacks UJ8-10)”]

[PORZADKI-sc7-sc8-05 r7: §2 row UJ8-10, column „Task”, was „export → `E01_SC07_UJ8-10_start_1920x1080.png` — delivered (16bddfd/c04f983), under verification; do not re-export or overwrite (`media/grafika_wyniki/E01_sc7_sc8/eksporty_hd_paczka_01/UJ8-10_START_v2/`)”]

[PORZADKI-sc7-sc8-05 r2: §2 table, column „Task” of all four rows (exports UJ8-22/-26/-30 accepted, UJ8-10 still to do), was: „| UJ8-10 START (K2) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-10_start.png (**1671×941**, `09e097d3…0c86`) | export → `E01_SC07_UJ8-10_start_1920x1080.png` | **UJ8-04**: the window pillar of the K2 wall (x 521–649 ≈ 128 px against a window ≈ 477 px, ratio ≈ 0.27); Marek's face, hair and shirt in K2. FC note: the lamp table geometry of K2 stays WAIT until B1; that is not a change request. |” / „| UJ8-22 START (KC) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-22_start.png (1672×941, `d02a1c8a…1787`) | export → `E01_SC07_UJ8-22_start_1920x1080.png` | all KC kitchen frames (**UJ8-25**): plain magnets on the refrigerator, the container on top of the refrigerator, anchor order refrigerator → wall hanging → framed picture → high chair, 1 pot, lid on the counter, spoon in Vera's right hand. |” / „| UJ8-26 START (KC) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-26_start.png (1672×941, `b3174100…c0e7`) | export → `E01_SC07_UJ8-26_start_1920x1080.png` | **UJ8-25**: Vera's face, bun and navy top in KC; wooden spoon raised above the pot in her right hand (end state of UJ8-25). |” / „| UJ8-30 START (KC) | https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-30_start.png (1672×941, `8cedc9c9…3ce6`) | export → `E01_SC07_UJ8-30_start_1920x1080.png` | **UJ8-29**: wooden spoon held in the right hand, **lowered at the hip**, left hand free; 1 pot and kettle on the stove, lid on the counter, empty high chair, anchor order refrigerator → wall hanging → framed picture → high chair. UJ8-29 is adapted to this frame. |”]

Self-check for each export: 1920×1080, RGB, no alpha; SHA-256 of the source equals the value above; visual compare source vs export side by side (same content, same colours); `export_transform` filled in.

---

## 3. REJECTED — fix now

### 3.1 UJ8-01 START — block 1, camera K3, insert of the blackboard — REJECTED (FC P01-a; v3 = pass 3: FC GRAF-API-012 BLOCK, full regeneration) — pass 4 of 5

[PORZADKI-sc7-sc8-05 r2: was „3.1 UJ8-01 START — block 1, camera K3, insert of the blackboard — REJECTED (FC P01-a; v3 = pass 3: Evaluator GRAF-API-012 BLOCK, Final Control pending) — pass 4 of 5”]

[PORZADKI-sc7-sc8-05 r1: was „3.1 UJ8-01 START — block 1, camera K3, insert of the blackboard — REJECTED (FC P01-a) — pass 3 of 5”]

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
- the 12 STYL frames (drawing style, light and colour only; faces and ages come from the character images):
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
- Dependency: block 18 (UJ8-19, same K3 framing, board state B) must attach the accepted UJ8-01 v4 or later (`E01_SC07_UJ8-01_start_v4.png` or a later accepted `_vN`; v3 has FAIL, FC GRAF-API-012) once it is accepted, and inherits its status.

[PORZADKI-sc7-sc8-05 r7: was „Dependency: block 18 (UJ8-19, same K3 framing, board state B) must attach `E01_SC07_UJ8-01_start_v3.png` once it is accepted, and inherits its status.”]

**(g) Self-check before handing over**

- [ ] Ledge zoom ×3 on x 820–1100, y 930–990: wood only, colour equal to the rest of the ledge (sample both sides of the mask border: difference below about 10 per channel); both chalk sticks unchanged.
- [ ] Frame zoom ×2 on all four corners and along the top edge at y ≈ 81 and the right edge at x ≈ 1843–1847: brown wood meets ochre plaster directly, no grey line.
- [ ] Diff against the package-01 file: 0 changed pixels outside M1 + M2; 0 changed pixels on the drawing and the chalk sticks (V-63). SHA-256 of base, masks and result in the report.
- [ ] Wall: left third ≈ 140/109/69 or warmer (R − B ≥ 50), right third darker and still warm (R > G > B).
- [ ] K-36 anchors: the four board corners and both ledge ends stay at the same pixel positions as in package 01.
- [ ] K-17: N/A (nobody in frame). Text: zoom ×3, no letters or digits on the board.
- [ ] 1920×1080, 8-bit RGB, no alpha.

**(h) Output:** `E01_SC07_UJ8-01_start_v4.png` + `E01_SC07_UJ8-01_start_v4.md` (RUN: 4 of 5), full regeneration per (c) (FC GRAF-API-012: v3 FAIL, a trace on the left frame edge); never overwrite `E01_SC07_UJ8-01_start_v3.png` (0.2). [PORZADKI-sc7-sc8-05 r1: was „`E01_SC07_UJ8-01_start_v3.png` + `E01_SC07_UJ8-01_start_v3.md` (RUN: 3 of 5).”] [PORZADKI-sc7-sc8-05 r2: was „`E01_SC07_UJ8-01_start_v4.png` + `E01_SC07_UJ8-01_start_v4.md` (RUN: 4 of 5), only if Final Control GRAF-API-012 rejects v3; never overwrite `E01_SC07_UJ8-01_start_v3.png` (0.2).”]

---

### 3.2 UJ8-04 START — block 4, camera K2, Marek close-up — REJECTED (FC P01-a; the Evaluator had CLEAR, FC overrules; v2 BLOCK, FC GRAF-API-010) — pass 3 of 5

[PORZADKI-sc7-sc8-04 r2: was „3.2 UJ8-04 START — block 4, camera K2, Marek close-up — REJECTED (FC P01-a; the Evaluator had CLEAR, FC overrules) — pass 2 of 5”]

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-04_start.png (1672×941, SHA-256 `16dc0b42cae6b9e094468f267e2d2aebc20043a7fe2f2f7fcd646c8752e89b45`). Register: WIDEO-E01-K-004. Marek speaks in this shot (mouth window 2.00–8.43 s).

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | The wall pillar between the two windows is far too wide. | FC crop `04top`, at the top edge (y = 20, where hair does not cover it): pillar x 689–1130 ≈ 440 px against a window ≈ 550 px, ratio ≈ 0.8. | UJ8-10 (same K2, same wall, ACCEPTED): pillar x 521–649 ≈ 128 px against a window ≈ 477 px, ratio ≈ 0.27. M09 (crop `m09win`): ratio ≈ 0.4–0.6. | V-55, V-56 (C), B-228 |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: Marek's face, hair, shirt and chest pocket on his left (`DABROWSKI_P2_41_glowny`), mouth closed, gaze frame-left, chalk hand out of frame, soft windows (B-236).

**(b) Exact fix**

- E1: the new image has a narrow pillar of about **one third of a window's width**. Measured on the native generator file (before the export of 0.3) at y = 20, where hair does not cover the wall: **pillar** = the wall surface between the two inner window reveals; **window** = from its outer frame to its reveal at the pillar; the ratio pillar / window width is **0.27–0.36 for EACH of the two windows separately** (not an average; K-004, FC GRAF-API-010 §6). On a 1672 px wide native file that is a pillar of ≈ 200 px (centre x ≈ 910) against windows of ≈ 600–700 px each; both windows about equally wide. [PORZADKI-sc7-sc8-04 r1: was „E1: narrow the pillar to about **one third of a window's width**: at y = 20 the pillar is **≈ 200 px wide, about x 810–1010** (centred where it is now, centre x ≈ 910). Each window opening widens toward the pillar into the freed wall, so after the edit each window is ≈ 600–700 px wide and the ratio pillar / window width is **0.27–0.36** (measured against the window width after the edit).”]
- **Windows in the new image.** Exactly two tall windows with the look of package 01 and UJ8-10: the same frame colour and profile; in each window exactly **one** vertical centre bar in the middle, so both pane columns are equally wide; horizontal bars at the same heights, continuous across the whole window; dark night sky, soft warm city lights; one continuous depth blur over both windows, the pillar and the sill. Behind both shoulders and in every gap of the hair only the night glass or the narrow pillar, consistent with the neighbouring background: no light beige outline, no vertical streaks, no frame fragments, no ghost bar (FC GRAF-API-010 §6). Then export (0.3). [PORZADKI-sc7-sc8-04 r1: was „**What „windows unchanged” (FC P01-a) means here.** The mask contains the **inner half of each window** (the half next to the pillar), because the windows widen into the freed wall. Inside the mask the windows keep their look: the same frame colour and profile, the same sash pattern (one vertical centre bar per window, horizontal bars at the same heights as in the outer half), the same dark night sky, the same soft warm city lights, the same depth blur. What changes inside the mask, and only this: (1) the pillar becomes narrower; (2) the inner jamb of each window moves to the new pillar edge; (3) the vertical centre bar of each window moves to the middle of the widened window, so both pane columns of a window are equally wide; (4) the glass of the widened part continues the night view of the same window. Outside the mask the **outer half of each window, its outer frame, the sill**, Marek and everything else stay byte-identical. Then export (0.3).”]
- **Register entry WIDEO-E01-K2-001 („UJ8-04 START — DO DIAGNOZY”, „blokuje wykonanie”).** It concerns the geometry of a **wide, empty K2 view**: where the south door stands relative to the two east windows. In UJ8-04 the door is outside the frame (the background shows only the two windows, the pillar and the sill), and the pillar proportion is fixed by the accepted K2 frame UJ8-10 (ratio ≈ 0.27). Ruling for this file: **K2-001 does not hold the UJ8-04 full regeneration.** What you do: make UJ8-04 exactly as written here, keep the door outside the frame, make no wide K2 base and no K2 floor plan, and write nothing in the register entry K2-001 (it stays open for Wideo and Grafika as a wide-view problem). If a future wide K2 frame is ordered, it waits for K2-001. [PORZADKI-sc7-sc8-04 r1: was „K2-001 does not hold the UJ8-04 local edit.”]

**(c) Method — full regeneration**

- **Full regeneration** (§0.4, V-63): a completely new image of block 4 from the inputs in (f). No mask, no patch, no composite: do not edit, stretch, re-map or paste pixels of the package-01 file or of `E01_SC07_UJ8-04_start_v2.png`, and do not crop or upscale an old PNG. Use the positive prompt (d) as written (it has no EDIT SCOPE sentence).
- The package-01 file is attached only as the guide for the framing and for Marek's TRUE pose, gaze and look (list „TRUE, keep” above); its pillar is WRONG (E1). `E01_SC07_UJ8-04_start_v2.png` is not attached.
- Why not a local edit: v2 was a masked local edit and left mask traces (light outline at the left shoulder, vertical streaks, a ghost bar in the left window, frame remnants at the right shoulder, old wall in the hair gap) and a right window with ratio 0.41–0.45 (FC GRAF-API-010; B-234, B-236, K-45). §0.4: „Masked patches are forbidden where a previous mask left traces.”

[PORZADKI-sc7-sc8-04 r1: was „(c) Method — local edit” with: „Mask: the background only, x ≈ 400–1400 (inner half of the left window ≈ x 400–650, the pillar band ≈ x 650–1150, which covers the pillar x 689–1130 named in E1 with a margin of about 20–40 px on each side, inner half of the right window ≈ x 1150–1400), from the top edge down to the sill line, with its border on the background side about 4–6 px away from Marek's hair and shoulder outline (K-45). Protected (0 changed pixels): Marek (hair, face, ear, shirt), the sill, the outer half of each window with its outer frame (x < 400 and x > 1400), the blackboard edge. Blur in the mask must match the existing depth blur of the windows (V-64, B-236).”]

**(d) Positive prompt**

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, late evening in an old university laboratory: warm desk lamps are the only light, the ceiling lights are switched off; the tall windows are dark with distant night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette of beige, faded gold, olive and matte brown; period furniture and objects of that time. THE LABORATORY (fixed layout, as in the attached M09 image): exactly ONE green blackboard with an abstract schematic of rectangles and arrows in white and yellow chalk, made purely of shapes and lines; on the east wall two tall windows standing close together, separated by a narrow wall pillar about one third of one window's width, with a window sill; along the west wall a long laboratory bench with brown wooden drawers. CAMERA K2: in the corner by the laboratory benches next to the LEFT end of the blackboard, looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background the two tall dark windows with night city lights; the framing and Marek's pose as in the attached package-01 frame E01_SC07_UJ8-04_start.png, but with the narrow pillar described below. CHARACTER: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket on his left side, sleeves rolled to the elbows; black trousers. SHOT: close-up of Marek alone from the chest up, three-quarter view, looking frame-LEFT and slightly up at the blackboard; eyebrows slightly drawn together; mouth closed, lips together, the whole mouth clearly visible; his right hand with the white chalk lowered below the bottom edge of the frame. BACKGROUND DETAIL: behind him the two tall night windows stand close together, both about equally wide; the wall pillar between them is narrow: at the top edge of the frame the pillar is between 0.27 and 0.36 of the width of EACH window, each window about three times as wide as the pillar, the same proportion as in the attached accepted frame UJ8-10; each window has exactly one vertical centre bar in its middle, so both pane columns are equally wide, and horizontal bars continuous across the whole window; behind both shoulders and in the gaps of his hair only the dark night glass or the narrow pillar, matching the background next to it; both windows, the pillar and the sill are softly and evenly out of focus with one continuous depth blur. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; five fingers on each visible hand; upright posture; sides given as frame-left / frame-right; static camera.
```

[PORZADKI-sc7-sc8-04 r1: was: (1) at the start of (d), deleted: „EDIT SCOPE: work on the attached image E01_SC07_UJ8-04_start.png from package 01; repaint only the wall pillar between the two background windows and the inner parts of the two windows next to it, and keep Marek and every other pixel identical.” (2) in CAMERA K2, was: „looking diagonally back into the room; the blackboard runs along the LEFT edge of the frame; in the background the two tall dark windows with night city lights.” (3) BACKGROUND DETAIL, was: „BACKGROUND DETAIL: behind him the two tall night windows stand close together; the wall pillar between them is narrow, about one third of one window's width (at the top edge of the frame about 200 px of pillar against window openings about 600 to 700 px wide), the same proportion as in the attached accepted frame UJ8-10 and in M09; both windows, the pillar and the sill are softly and evenly out of focus with one continuous depth blur.” — M09 is no longer named for the proportion: its ratio is ≈ 0.4–0.6, while K-004 (0.27–0.36 for each window) is binding (FC GRAF-API-010 §2)]

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, second person, shoulder in foreground, bowing, open mouth, wide wall pillar, broad wall between the windows, single window, third window, sharp window bars, sharp sill, patch of sharp focus, halo around the hair, light outline around the shoulders, beige outline around the hair, vertical streaks in the background, doubled window bar, ghost window bar, unequal pane columns, window frame fragments on the shoulders, wall colour inside the hair gaps, visible mask edge, patch seam, overhead fluorescent light, modern computer, smartphone, tie, glasses
```

[PORZADKI-sc7-sc8-04 r1: added after „halo around the hair,”: „light outline around the shoulders, beige outline around the hair, vertical streaks in the background, doubled window bar, ghost window bar, unequal pane columns, window frame fragments on the shoulders, wall colour inside the hair gaps,” (FC GRAF-API-010 §2, §6)]

**(f) Attach (raw URLs)** — source matrix of block 4: B1 result (not in the repository, so M09) + two Marek images. Added: the package-01 file (framing guide and Marek's TRUE pose, gaze and look only; NOT a base; its pillar is wrong) and the accepted UJ8-10 (pillar proportion, K2 wall and window pattern). `E01_SC07_UJ8-04_start_v2.png` is not attached (mask traces, FC GRAF-API-010). [PORZADKI-sc7-sc8-04 r1: was „Added: the package-01 file (base of the edit) and the accepted UJ8-10 (pillar proportion).”]

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_3_4_lewo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-04_start.png (framing guide and Marek's TRUE pose, gaze and look only; NOT a base; its wide pillar is wrong) [PORZADKI-sc7-sc8-04 r1: was „(base; Marek is TRUE, the pillar is the error)”]
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-10_start.png (ACCEPTED; pillar-to-window ratio ≈ 0.27; K2 wall and window pattern) [PORZADKI-sc7-sc8-04 r1: was „(ACCEPTED; pillar-to-window ratio ≈ 0.27)”]
- the 12 STYL frames (drawing style, light and colour only; faces and ages come from the character images):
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

**(g) Self-check before handing over**

- [ ] Measure on the native file at y = 20 as defined in (b) (pillar = wall between the inner reveals; window = outer frame to reveal): pillar / window between 0.27 and 0.36 for EACH window separately, not an average; write the pillar width, both window widths and both ratios in the report. [PORZADKI-sc7-sc8-04 r1: was „Measure at y = 20: pillar width (≈ 200 px) / width of each window after the edit, both ratios between 0.27 and 0.36; write all values in the report.”]
- [ ] Windows: exactly two, about equally wide; in each window exactly one centre bar, both pane columns equally wide, horizontal bars continuous across the whole window, no doubled or ghost bar (zoom ×2). [PORZADKI-sc7-sc8-04 r1: was „Windows: still exactly two; outer halves and outer frames identical to package 01; in each window both pane columns equally wide, horizontal bars continuous across the whole window (zoom ×2).”]
- [ ] Compare with UJ8-10 side by side: same kind of wall, same pillar proportion, same window pattern.
- [ ] Zoom ×2–×3 along the whole outline of hair, ear and both shoulders, and in the gaps of the hair: no halo, no light outline, no vertical streaks, no frame fragments, no wall colour where the glass is next to it, no sharp island in the background, one continuous blur (V-64, K-45, B-234). [PORZADKI-sc7-sc8-04 r1: was „Zoom ×2 at hair, ear and shoulder: no halo, no sharp island in the background, one continuous blur (V-64).”]
- [ ] Full regeneration: a new image, not an edit, composite, crop or upscale of package 01 or v2; no mask file in the package; Marek matches his references and the TRUE list (V-63, §0.4). [PORZADKI-sc7-sc8-04 r1: was „Diff against the package-01 file: 0 changed pixels outside the mask; 0 on Marek (V-63).”]
- [ ] K-17: Marek speaks; mouth closed, fully visible; mouth width ≥ 40 px after export (write the value).
- [ ] K-36 anchors: blackboard edge at the frame-left, sill line and outer window corners close to their positions in package 01 (framing guide); the pillar NOT as wide as in package 01. [PORZADKI-sc7-sc8-04 r1: was „K-36 anchors: blackboard edge, sill line and outer window corners at the same positions as in package 01.”]
- [ ] Export 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-04_start_v3.png` + `.md` (RUN: 3 of 5); never overwrite `E01_SC07_UJ8-04_start_v2.png` (0.2). [PORZADKI-sc7-sc8-04 r2: was „`E01_SC07_UJ8-04_start_v2.png` + `.md` (RUN: 2 of 5).”]

---

### 3.3 UJ8-11 START — block 10, camera K4, close two-shot — REJECTED (FC P01-a; v2 BLOCK, FC GRAF-API-009) — pass 3 of 5

[PORZADKI-sc7-sc8-04 r2: was „3.3 UJ8-11 START — block 10, camera K4, close two-shot — REJECTED (FC P01-a) — pass 2 of 5”]

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-11_start.png (1672×941, SHA-256 `c73b1d429072397b00e7a9b9ce5acd251a3806255f6b3af188f8cbb3c7a7c536`). Register: WIDEO-E01-K-005.

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | The door leaf is about twice too wide. | FC: leaf x ≈ 855–1565 (≈ 710 px); top of the leaf to the handle ≈ 390 px, so the leaf is ≈ 1.8 m wide (crop `11door`). | UJ8-12, same door: leaf ≈ 260 px at ≈ 300 px from the top to the handle ≈ 0.9 m; brief §4.1 (one plain door). | V-31, V-33 (C), B-228 |
| E2 | Vera has a slight smile; the block's negative prompt has „smiling”, the card wants soft eyes and a neutral face. | FC note, Evaluator crops `11v`, `11m`. | block 10 | V-18 |
| E3 | The door stands on the wrong side: behind Marek, frame-RIGHT. In K4 (camera looks south) the door is east of the centre of the south wall, so it must be frame-LEFT, behind or beside Vera. [PORZADKI-sc7-sc8-02 r2: added] | Leaf x ≈ 855–1565 of 1672, i.e. the whole door in the right half. | `M09_UW_LABORATORIUM_TABLICA_widok_S.jpg` (door ≈ 25 % of the wall width left of the wall centre); card P2 §1 (door east of centre, fixed in 420f265); DECYZJE notes of 2026-12-10 (canon `widok_S`; scope 22baea7). | DECYZJE 2026-12-10 |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: one leaf, handle on the right side of the leaf, hinges on the left, door closed; Vera left, Marek right; [PORZADKI-sc7-sc8-02 r2: was „handle on the right, hinges on the left, door closed” — the door POSITION of package 01 is not true, see E3]; mouths closed; the missing end of the bench on the right is acceptable in this tight two-shot.

**(b) Exact fix**

- E1 + E3 (coordinates on the 1920×1080 output): ONE leaf **≈ 0.9 m wide (≈ 410 px)**, about 2 m high, in the **LEFT half of the frame**: hinge edge with its frame at **x ≈ 450** (right of the window, partly behind Vera's head and shoulder; at least ≈ 60 px of plain wall between the window reveal and the door frame), handle edge with its frame at **x ≈ 860**, lever handle at **x ≈ 800, y ≈ 510**, visible in the gap between the two heads [PORZADKI-sc7-sc8-02 r4 (N2): was „x ≈ 400 … x ≈ 820 … x ≈ 760”; the window reveal ends at ≈ x 380, so 20 px of wall was less than the ± 35 px width tolerance]; two hinges on the left edge; door closed. Behind Marek (the whole right half, x ≈ 960–1920) **plain wall, no door, no door frame**, same colour, texture and lamp light as the wall between the window and the door. [PORZADKI-sc7-sc8-02 r2: was „the leaf becomes half as wide (≈ 355 px, ≈ 0.9 m) with the same height. The handle edge stays: right frame at x ≈ 1565 and the lever handle at x ≈ 1490 where they are now. The hinge edge with its frame moves from x ≈ 855 to x ≈ 1210 (partly behind Marek's head), two hinges on that edge. The freed band x ≈ 855–1210 becomes plain wall” (base 1672×941)]
- E2: Vera's mouth neutral: lips together in a straight, relaxed line, mouth corners level; eyes and gaze unchanged.
- Everything else as in package 01 (TRUE list: poses, window at the left, chairs, clothes); 1920×1080. [PORZADKI-sc7-sc8-02 r2: was „Everything else unchanged; then export.”]

**(c) Method — full regeneration** (V-63: never crop or upscale the package-01 PNG and deliver it as the new frame). Inputs in (f). The package-01 file is attached only as the framing guide and for the TRUE poses; its door is WRONG (E1, E3). Why not a local edit: moving the door to the other half of the frame means repainting the background along both heads of hair and the whole right half, which is exactly where masks left seams and halos before (§0.4, B-234). No masks M1/M2.

[PORZADKI-sc7-sc8-02 r2: was „(c) Method — local edit (two masks) — M1: the door, its frame and the freed band, x ≈ 840–1580, from the top edge down to the top of the chair backs and Marek's shoulders, with the border on the background side along Marek's hair and shoulders. M2: Vera's lips and mouth corners only, a box of about 80×40 px around the mouth (centre ≈ x 540, y 385). Protected: both faces outside M2, Marek's hair, both bodies, the window at the left, the chairs.”]

**(d) Positive prompt**

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, late evening in an old university laboratory: warm desk lamps are the only light, the ceiling lights are switched off; the window is dark with distant night city lights; colour grade slightly warm-desaturated, a faded warm-neutral palette of beige, faded gold, olive and matte brown. CAMERA K4: standing at the blackboard with its back to the board, looking into the room toward the south wall with the closed wooden door; the window at the LEFT edge of the frame; the framing and the poses as in the attached package-01 frame E01_SC07_UJ8-11_start.png, but with the door moved to the LEFT half as described below. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, natural bare face; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline, sleeves slightly pushed up. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket on his left side, sleeves rolled to the elbows. SHOT: close two-shot, straight on, of the two seated on plain wooden chairs facing the camera: Vera frame-LEFT looking frame-RIGHT at Marek with soft eyes and a calm, neutral mouth, lips together in a straight relaxed line with level corners; Marek frame-RIGHT looking at the blackboard just above the lens, neutral face, mouth closed. THE DOOR in the LEFT half of the frame, behind Vera: ONE single plain smooth dark-brown wooden door leaf about 0.9 m wide and about 2 m high in a matching wooden frame, to the right of the window; its left hinge edge with the frame at about x 450 of 1920, partly hidden behind Vera's head and shoulder, with a clear strip of plain wall between the window and the door frame, with two hinges on that edge; its right edge with the frame at about x 860 of 1920, with the metal lever handle at about x 800, y 510, visible in the gap between the two heads; the door is closed. Behind Marek, in the whole right half of the frame, only plain warm painted wall, the same colour, texture and lamp light as the wall between the window and the door. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; mouths closed, lips together; five fingers on each visible hand; upright posture; sides given as frame-left / frame-right; solid furniture; static camera.
```

[PORZADKI-sc7-sc8-02 r2: was: (1) at the start of (d), deleted: „EDIT SCOPE: work on the attached image E01_SC07_UJ8-11_start.png from package 01; repaint only the door with its frame plus the wall band next to it, and Vera's lips; keep every other pixel identical.” (2) in CAMERA K4, was: „looking into the room toward the south wall with the closed wooden door; the window at the LEFT side of the frame.” (3) the door description, was: „THE DOOR behind Marek: ONE single plain smooth dark-brown wooden door leaf about 0.9 m wide and about 2 m high, half of its earlier width, in a matching wooden frame; its right edge with the frame and the metal lever handle stays at the frame-RIGHT side (handle at about x 1490 of the base image); its left hinge edge with the frame stands at about x 1210 of the base image, partly behind Marek's head, with two hinges on that edge; the door is closed. The wall band between about x 855 and x 1210 of the base image is plain warm painted wall, the same colour, texture and lamp light as the wall to the left of the door.”]

[PORZADKI-sc7-sc8-02 r4 (N2): in (d) was „hinge edge … at about x 400 … right edge … at about x 820 … handle at about x 760”, no wall strip named]

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, smiling, smirk, raised mouth corners, double door, wide door, two door leaves, open door, handle on the left, hinges on the right, second door, door behind the man, door on the right side of the frame, door frame on the right half, door frame ghost, visible mask edge, patch seam, halo around the hair, overhead fluorescent light, tie, glasses
```

[PORZADKI-sc7-sc8-02 r2: added: „door behind the man, door on the right side of the frame, door frame on the right half,” (after „second door,”)]

**(f) Attach (raw URLs)** — source matrix of block 10: B1 result (not in the repository, so M09) + Vera + Marek. Added: the package-01 file (framing guide and TRUE poses only; its door position and width are wrong) and package-01 UJ8-12 (door width; its door is TRUE, the frame itself is rejected for other reasons), and `widok_S` (door east of centre = frame-LEFT in K4). [PORZADKI-sc7-sc8-02 r2: was „Added: the package-01 file (base) and package-01 UJ8-12 …”; `widok_S` added] Added: R5 of pass 2, `DOWOD_UJ8-11_R5_native.png` (1672×941, SHA-256 `d0b189ece01f84bf671aa068903a1426b26397d476dd7769bac9cdef085b029c`; door in the frame-LEFT half, checked), only as the guide for framing, poses and the door side (§0.4: an old PNG only for the purpose named here); NOT a guide for the mouths or the lip area (remnants of the old lip, FC GRAF-API-009), NOT a base. [PORZADKI-sc7-sc8-04 r1: R5 added]

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-11_start.png (framing guide and TRUE poses only; NOT a base; its door at frame-right is wrong) [PORZADKI-sc7-sc8-02 r2: was „(base)”]
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-12_start.png (door width only)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_widok_S.jpg (door position only: east of the wall centre = frame-LEFT in K4; the blackboard on the RIGHT wall of this image is NOT valid — the only blackboard is behind the camera) [PORZADKI-sc7-sc8-02 r2: added]
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_01/uj8_11_v2/DOWOD_UJ8-11_R5_native.png (R5 of pass 2: framing, poses and the door in the frame-LEFT half only; the exact door coordinates are those of (b) and (g), not R5's — its door stands ≈ 45 px too far right with the handle too high, FC GRAF-API-009 §2 d; NEVER a guide for Vera's or Marek's mouth or the lip area — its lower lip left remnants; NOT a base: no mask, no patch on it) [PORZADKI-sc7-sc8-04 r1: added]
- the 12 STYL frames (drawing style, light and colour only; faces and ages come from the character images):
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

**(g) Self-check before handing over**

- [ ] Door: in the LEFT half of the frame (hinge edge ≈ x 450, handle edge ≈ x 860 of 1920, handle visible between the heads; ≥ ≈ 60 px of plain wall between the window reveal and the door frame, the frame does not touch the window) [PORZADKI-sc7-sc8-02 r4 (N2): was „hinge edge ≈ x 400, handle edge ≈ x 820”]; leaf width ≈ 410 px (± 35) and width / (top-to-handle distance) ≈ 0.9 — the same ratio as UJ8-12 (≈ 260/300). One leaf, handle right, hinges left, closed. [PORZADKI-sc7-sc8-02 r2: was „leaf width ≈ 355 px (± 30) …” at frame-right]
- [ ] Right half behind Marek (x ≈ 960–1920): plain wall, NO door, no door frame, no ghost (zoom ×3); same colour and light as the wall between the window and the door. [PORZADKI-sc7-sc8-02 r2: was „Freed wall band x ≈ 855–1210 …”]
- [ ] Vera's mouth: lips together, corners level (zoom ×3); eyes unchanged.
- [ ] Full regeneration: a new image, not a crop or upscale of package 01; faces match the Vera and Marek references (same people as package 01). [PORZADKI-sc7-sc8-02 r2: was „Diff: 0 changed pixels outside M1 + M2; 0 on both faces outside M2.”]
- [ ] K-17: nobody speaks in this shot; both mouths closed. K-36 anchors: window frame at the left edge, chair backs, Vera left / Marek right as in package 01; the door handle NOT where package 01 had it (it moves to the left half). [PORZADKI-sc7-sc8-02 r2: was „handle position equal to package 01”]
- [ ] Export 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-11_start_v3.png` + `.md` (RUN: 3 of 5); never overwrite `E01_SC07_UJ8-11_start_v2.png` (0.2). [PORZADKI-sc7-sc8-04 r2: was „`E01_SC07_UJ8-11_start_v2.png` + `.md` (RUN: 2 of 5).”]

---

### 3.4 UJ8-12 START — block 11, camera K1, Vera close-up — REJECTED (FC P01-a; weakest frame of node a; v2 FC GRAF-API-005 BLOCK, v3 FC GRAF-API-008 FAIL) — pass 4 of 5

[PORZADKI-sc7-sc8-05 r1: was „3.4 UJ8-12 START — block 11, camera K1, Vera close-up — REJECTED (FC P01-a; weakest frame of node a) — pass 2 of 5”]

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-12_start.png (1672×941, SHA-256 `7afe329a5005f489423f4e5983372ae04b530da538470fadd12c46494f849d49`). Register: WIDEO-E01-K-006. Vera speaks in this shot (mouth window 1.51–4.02 s).

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | The cabinets of the west bench are cream-white. | x 775–1490, y 600–941 (about 40 % of the frame together with E2). | M09: brown wooden drawer cabinets with a light-grey worktop. | V-41, V-36 (C), B-228 |
| E2 | A microscope stands on the bench. | x ≈ 1230–1350, y ≈ 400–615. | brief §4.1 and M09: lamp and one pile of sheets only. | V-23, V-25 (C) |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: door (handle right, ≈ 0.9 m), blackboard at the right edge with both chalk sticks on the ledge, mouth closed, gaze frame-right, no halo.

**(b) Exact fix (pass 4: FIX of FC GRAF-API-008, corrected by FC_FIX_UJ8-12_korekta.md)**

Source of the frame state (§0): `media/grafika_api/2026-12-10_weryfikacja_UJ8-12v3_UJ8-02v2/FC_FIX_UJ8-12_korekta.md` (664c160; its FIX replaces points 1–3 of FC GRAF-API-008 §6; STATUS_WERYFIKACJI_2026-12-10, UJ8-12 „KOREKTA FIX”), read 2026-12-10. Areas and protected areas below are copied from that file: pixels of the native base `E01_SC07_UJ8-12_start_v3_native.png` (1672×941), x from the left edge, y from the top edge, written x1–x2 / y1–y2; HD pixels of the export `E01_SC07_UJ8-12_start_v3.png` (1920×1080) in brackets. Each area was drawn on both files and checked (evidence: `docs/produkcja/grafika/dowody_PORZADKI_05_r7/`).

- 1. Worktop (top surface + full front edge), polygon native (762,531)(1465,531)(1465,566)(1487,566)(1487,678)(762,614) (HD (875,609)(1682,609)(1682,650)(1708,650)(1708,778)(875,705)): one continuous light warm-grey worktop as in M09, front edge a darker warm grey; no blue-grey tint, no mask edge.
  - 1a. Orange islands to remove: native 925–1405 / 562–600 (HD 1062–1614 / 645–689) (+ native 1479–1489 / 575–588 (HD 1698–1710 / 660–675)).
  - 1b. Warm lamp-light pool on the worktop around the lamp base: native 980–1340 / 560–650 (HD 1125–1539 / 643–746).
- 2. Backsplash/worktop junction: native 1310–1487 / 580–610 (HD 1504–1708 / 666–700). One clean straight line; record it in a mask.
- 3. Wall seam: native 1248–1360 / 390–452 (HD 1433–1562 / 448–519) (seam x native 1256 (HD 1442)). Smooth into the surrounding gradient.
- PROTECTED (pixel-identical, excluded from every mask):
  - Blackboard + shelf: native x>=1466 where y<=566, and x>=1489 (HD x>=1684 where y<=650, and x>=1710).
  - Lamp shade/arm: native 1080–1255 / 300–530 (HD 1240–1441 / 344–608). Lamp base: native 1075–1170 / 530–586 (HD 1234–1344 / 608–673). Cable: native 1135–1185 / 575–602 (HD 1303–1361 / 660–691).
  - Sheets: native 902–1060 / 558–600 (HD 1036–1217 / 640–689).
  - Vera: everything left of native x 762 (HD x 875) at worktop height; her whole figure.
- Also do NOT touch the door or framing, and do not resize the base. Then export once (0.3).

[PORZADKI-sc7-sc8-05 r5: (b) rewritten for pass 4 (the pass-2 goals E1 cabinets and E2 microscope are done in v3); was „(b) Exact fix” with: „E1: the cabinets x 775–1490, y 600–941 become **brown wooden drawer cabinets with small pulls and a light-grey worktop**, as in M09. E2: the microscope is removed; its place x ≈ 1230–1350, y ≈ 400–615 shows the bench worktop and the wall behind it. On the bench stay exactly one desk lamp and one pile of sheets. Everything else identical; then export.”]

[PORZADKI-sc7-sc8-05 r7: (b) rewritten to the areas and protected areas of FC_FIX_UJ8-12_korekta.md (nota orkiestratora 66b9ce0, point 2); was „**(b) Exact fix (pass 4: FIX of FC GRAF-API-008 §6)** / Coordinates in (b), (c), (d) and (g) of this section: pixels of the native base `E01_SC07_UJ8-12_start_v3_native.png` (1672×941), x from the left edge, y from the top edge. FC GRAF-API-008 §6 gives them in pixels of the HD export `E01_SC07_UJ8-12_start_v3.png` (1920×1080); they are shown in brackets as „HD”. Conversion: native = HD × 1672/1920 (x) and × 941/1080 (y); HD = native × 1920/1672 and × 1080/941 (≈ ×1.148). Each area was drawn on both files and checked (evidence: `docs/produkcja/grafika/dowody_PORZADKI_05_r5/`). / - 1. worktop top surface native x 759–1485, y 531–610 (HD x 872–1705, y 610–700), including around the lamp base, cable and sheets and the strip under the backsplash: one continuous light warm-grey worktop as in M09, with a warm pool of lamp light around the lamp base; no blue-grey tint, no orange islands, no mask edge. / - 2. backsplash/worktop junction native x 1363–1402, y 582–592 (HD x 1565–1610, y 668–680): clean straight edge; record this area in a mask. / - 3. wall native x 1254–1358, y 423–444 (HD x 1440–1560, y 485–510) and the seam at native x ≈ 1256 (HD x ≈ 1442): smooth to the surrounding gradient. / - Do NOT touch Vera, the lamp, the sheets, the door, the blackboard or the framing; do not resize the base again. Then export once (0.3).”]

**(c) Method — local edit on the v3 native file (pass 4, FC GRAF-API-008 §6 as corrected by FC_FIX_UJ8-12_korekta.md)**

- Base: `E01_SC07_UJ8-12_start_v3_native.png` (frozen; do not resize it again). Not the package-01 file.
- Change only the areas of (b), as given in `media/grafika_api/2026-12-10_weryfikacja_UJ8-12v3_UJ8-02v2/FC_FIX_UJ8-12_korekta.md` (664c160, read 2026-12-10): worktop polygon native (762,531)(1465,531)(1465,566)(1487,566)(1487,678)(762,614) (HD (875,609)(1682,609)(1682,650)(1708,650)(1708,778)(875,705)) with 1a the orange islands native 925–1405 / 562–600 and 1479–1489 / 575–588 (HD 1062–1614 / 645–689 and 1698–1710 / 660–675) and 1b the lamp-light pool native 980–1340 / 560–650 (HD 1125–1539 / 643–746); junction native 1310–1487 / 580–610 (HD 1504–1708 / 666–700); wall seam native 1248–1360 / 390–452 (HD 1433–1562 / 448–519). Package: masks of every changed area (cumulative vs P01), parameters or script, zero definition of each mask, SHA-256.
- Protected (pixel-identical, excluded from every mask): blackboard + shelf native x>=1466 where y<=566, and x>=1489 (HD x>=1684 where y<=650, and x>=1710); lamp shade/arm native 1080–1255 / 300–530 (HD 1240–1441 / 344–608); lamp base native 1075–1170 / 530–586 (HD 1234–1344 / 608–673); cable native 1135–1185 / 575–602 (HD 1303–1361 / 660–691); sheets native 902–1060 / 558–600 (HD 1036–1217 / 640–689); Vera: everything left of native x 762 (HD x 875) at worktop height, her whole figure; also the door and the framing.
- Binding for this pass: the FIX of FC_FIX_UJ8-12_korekta.md (it replaces points 1–3 of FC GRAF-API-008 §6); where this section differs from it or from STATUS, they win (§0).

[PORZADKI-sc7-sc8-05 r2: was „(c) Method — local edit (two masks)” with: „M1: x ≈ 760–1505, y ≈ 590–941 (the whole cabinet run down to the bottom edge, with its shadows). M2: x ≈ 1215–1365, y ≈ 390–630 (the microscope with its shadow on the worktop). Protected: Vera, the lamp, the pile of sheets, the door, the blackboard.” — base and areas changed per FC GRAF-API-008 §6 (input: v3_native + M09)]

[PORZADKI-sc7-sc8-05 r7: (c) heading and the lines „Change only …”, „Protected …” and „The FIX … is binding …” rewritten to FC_FIX_UJ8-12_korekta.md; was „**(c) Method — local edit on the v3 native file (pass 4, FC GRAF-API-008 §6)**” / „- Change only the three areas of (b) (native coordinates, HD in brackets): worktop top surface native x 759–1485, y 531–610 (HD x 872–1705, y 610–700), including around the lamp base, cable and sheets and the strip under the backsplash; backsplash/worktop junction native x 1363–1402, y 582–592 (HD x 1565–1610, y 668–680); wall native x 1254–1358, y 423–444 (HD x 1440–1560, y 485–510) and the seam at native x ≈ 1256 (HD x ≈ 1442). Each changed area in a mask; masks cumulative against package 01, with numeric parameters or a script and SHA-256 (FC GRAF-API-008 §6). [PORZADKI-sc7-sc8-05 r5: was „Change only the three areas of the FIX in FC GRAF-API-008 §6 (worktop x 872–1705, y 610–700 with the strip under the backsplash; backsplash/worktop junction x 1565–1610, y 668–680; wall x 1440–1560, y 485–510 and the seam at x ≈ 1442); each changed area in a mask; masks cumulative against package 01, with numeric parameters or a script and SHA-256 (FC GRAF-API-008 §6).” — the numbers were HD pixels applied to the native base]” / „- Protected: Vera, the lamp, the sheets, the door, the blackboard, the framing.” / „- The FIX of FC GRAF-API-008 §6 is binding for this pass; its HD coordinates are converted to native pixels in (b). [PORZADKI-sc7-sc8-05 r5: was „The FIX text of FC GRAF-API-008 §6 is binding for this pass. Prompt (d) describes the pass-2 edit of the package-01 file; where it differs, the FIX wins.”]”]

**(d) Positive prompt**

```text
EDIT SCOPE: work on the attached image E01_SC07_UJ8-12_start_v3_native.png (1672x941 pixels; all coordinates below are pixels of this image, written x1-x2 / y1-y2); change ONLY the following and keep everything else identical: 1. worktop, top surface and full front edge, polygon (762,531)(1465,531)(1465,566)(1487,566)(1487,678)(762,614): one continuous light warm-grey worktop as in M09, front edge a darker warm grey, no blue-grey tint, no mask edge; 1a. remove the orange islands 925-1405 / 562-600 and 1479-1489 / 575-588; 1b. a warm lamp-light pool on the worktop around the lamp base 980-1340 / 560-650; 2. backsplash/worktop junction 1310-1487 / 580-610: one clean straight line; 3. wall seam 1248-1360 / 390-452 (seam x 1256): smooth into the surrounding gradient; PROTECTED, pixel-identical and outside every mask: the blackboard and shelf (x>=1466 where y<=566, and x>=1489), the lamp shade and arm 1080-1255 / 300-530, the lamp base 1075-1170 / 530-586, the cable 1135-1185 / 575-602, the sheets 902-1060 / 558-600, and Vera (everything left of x 762 at worktop height, her whole figure); do not touch the door or the framing and do not resize the base. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, late evening in an old university laboratory: warm desk lamps are the only light, the ceiling lights are switched off; colour grade slightly warm-desaturated, a faded warm-neutral palette of beige, faded gold, olive and matte brown; period furniture and objects of that time. CAMERA K1: in the corner by the windows next to the RIGHT end of the blackboard, looking diagonally back into the room; the blackboard runs along the RIGHT edge of the frame with exactly ONE white and ONE yellow chalk stick on its ledge; in the background the long laboratory bench along the west wall and the wall with the closed wooden door, lever handle on the RIGHT side of the leaf. CHARACTER: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): tall, strong-boned, angular face, high cheekbones, straight nose, pale blue-grey eyes, thin straight eyebrows, firm thin mouth, fair skin, natural bare face; shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline. SHOT: close-up of Vera alone, head and shoulders, seated, three-quarter view, looking frame-RIGHT at Marek who is off-frame; quiet, serious face; mouth closed, lips together, the whole mouth clearly visible. THE BENCH behind her: one continuous run of brown wooden drawer cabinets with small metal pulls under a light-grey worktop, the same wood and drawers as in M09, reaching down to the bottom edge of the frame; on the worktop exactly ONE desk lamp and exactly ONE loose pile of blank paper sheets, with plain worktop and plain wall between them; the whole bench softly out of focus. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; the space near the camera is clear; upright posture; sides given as frame-left / frame-right; solid furniture; static camera.
```

[PORZADKI-sc7-sc8-05 r3: in (d) only the base file name changed; was „EDIT SCOPE: work on the attached image E01_SC07_UJ8-12_start.png from package 01;” → is „EDIT SCOPE: work on the attached image E01_SC07_UJ8-12_start_v3_native.png;” (FC GRAF-API-008 §6); the rest of the prompt unchanged — the areas to change are those of (c) and the FIX]

[PORZADKI-sc7-sc8-05 r4: in (d) the whole EDIT SCOPE sentence rewritten to the three FIX areas of FC GRAF-API-008 §6 (nota orkiestratora, runda 4); was „EDIT SCOPE: work on the attached image E01_SC07_UJ8-12_start_v3_native.png; repaint only the bench cabinets in the lower part of the background and the spot on the bench worktop where the instrument stood; keep Vera and every other pixel identical.” → is the sentence now at the start of the block; the rest of the prompt and the negative prompt unchanged]

[PORZADKI-sc7-sc8-05 r5: in (d) the EDIT SCOPE sentence now gives native pixels of the base (HD pixels of FC GRAF-API-008 converted ×1672/1920, ×941/1080, checked visually); was „EDIT SCOPE: work on the attached image E01_SC07_UJ8-12_start_v3_native.png; change ONLY the following and keep everything else identical: 1. worktop top surface x 872-1705, y 610-700, including around the lamp base, cable and sheets and the strip under the backsplash: one continuous light warm-grey worktop as in M09, with a warm pool of lamp light around the lamp base; 2. backsplash/worktop junction x 1565-1610, y 668-680: clean straight edge; 3. wall x 1440-1560, y 485-510 and the seam at x≈1442: smooth to the surrounding gradient; do not touch Vera, the lamp, the sheets, the door, the blackboard or the framing.”; the rest of the prompt and the negative prompt unchanged]

[PORZADKI-sc7-sc8-05 r7: in (d) only the EDIT SCOPE sentence rewritten to the areas and protected areas of FC_FIX_UJ8-12_korekta.md (native pixels of the attached base; the HD values are in (b)); was „EDIT SCOPE: work on the attached image E01_SC07_UJ8-12_start_v3_native.png (1672x941 pixels; all coordinates below are pixels of this image); change ONLY the following and keep everything else identical: 1. worktop top surface x 759-1485, y 531-610, including around the lamp base, cable and sheets and the strip under the backsplash: one continuous light warm-grey worktop as in M09, with a warm pool of lamp light around the lamp base; 2. backsplash/worktop junction x 1363-1402, y 582-592: clean straight edge; 3. wall x 1254-1358, y 423-444 and the seam at x≈1256: smooth to the surrounding gradient; do not touch Vera, the lamp, the sheets, the door, the blackboard or the framing.”; the rest of the prompt and the negative prompt unchanged]

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, second person, bowing, open mouth, white cabinets, cream cabinets, painted cabinets, modern laboratory furniture, microscope, scientific instrument, beakers, flasks, laboratory glassware, extra lamp, second pile of papers, visible mask edge, patch seam, halo, overhead fluorescent light, modern computer, smartphone, make-up, jewellery
```

**(f) Attach (raw URLs)** — source matrix of block 11: B1 result (not in the repository, so M09) + two Vera images. Pass 4 base (FC GRAF-API-008 §6): `E01_SC07_UJ8-12_start_v3_native.png`; the package-01 file is no longer the base. [PORZADKI-sc7-sc8-05 r2: was „Added: the package-01 file (base).”]

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_glowny.jpg (brown drawer cabinets, grey worktop)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_3_4_prawo.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_01/uj8_12_v3/E01_SC07_UJ8-12_start_v3_native.png (base of pass 4, FC GRAF-API-008) [PORZADKI-sc7-sc8-05 r2: was „https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-12_start.png (base)”]
- the 12 STYL frames (drawing style, light and colour only; faces and ages come from the character images):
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

**(g) Self-check before handing over**

- [ ] Worktop polygon native (762,531)(1465,531)(1465,566)(1487,566)(1487,678)(762,614) (HD (875,609)(1682,609)(1682,650)(1708,650)(1708,778)(875,705)): one continuous light warm-grey worktop as in M09, front edge a darker warm grey; no blue-grey tint; orange islands gone (native 925–1405 / 562–600 and 1479–1489 / 575–588; HD 1062–1614 / 645–689 and 1698–1710 / 660–675); warm lamp-light pool native 980–1340 / 560–650 (HD 1125–1539 / 643–746); no mask edge (zoom ×3).
- [ ] Junction native 1310–1487 / 580–610 (HD 1504–1708 / 666–700): one clean straight line; this area is inside a recorded mask.
- [ ] Wall seam native 1248–1360 / 390–452 (HD 1433–1562 / 448–519), seam x native 1256 (HD 1442): smooth, matching the surrounding gradient (zoom ×3).
- [ ] Diff against `E01_SC07_UJ8-12_start_v3_native.png`: changes only inside the masks of these areas; 0 changed pixels in every PROTECTED area of (b) (blackboard + shelf, lamp shade/arm, lamp base, cable, sheets, Vera); door and framing unchanged; the base not resized.
- [ ] Package: masks of every changed area (cumulative against package 01), numeric parameters or script, zero definition of each mask, SHA-256 (FC_FIX_UJ8-12_korekta.md).
- [ ] K-17: Vera speaks; mouth closed, fully visible, width ≥ 40 px after export (write the value).
- [ ] Export 1920×1080 RGB (one resize of the finished native file, 0.3).

[PORZADKI-sc7-sc8-05 r3: (g) rewritten for the three FIX areas of FC GRAF-API-008 §6; was: „Cabinets x 775–1490, y 600–941: brown wood with drawers and pulls, light-grey worktop, compared with M09 side by side.” / „Bench objects: exactly 1 lamp + 1 pile of sheets; no instrument; spot x ≈ 1230–1350, y ≈ 400–615 clean at ×3.” / „Diff: 0 changed pixels outside M1 + M2; 0 on Vera.” / „K-17: Vera speaks; mouth closed, fully visible, width ≥ 40 px after export (write the value).” / „K-36 anchors: door handle, blackboard edge, bench end at the same positions as in package 01.” / „Export 1920×1080 RGB.”]

[PORZADKI-sc7-sc8-05 r7: (g) items 1–5 rewritten to FC_FIX_UJ8-12_korekta.md; was „- [ ] Worktop native x 759–1485, y 531–610 (HD x 872–1705, y 610–700) (around the lamp base, cable and sheets, and the strip under the backsplash): one continuous light warm-grey worktop as in M09 with a warm pool of lamp light at the lamp base; no blue-grey tint, no orange islands, no mask edge (zoom ×3). [PORZADKI-sc7-sc8-05 r5: was „[ ] Worktop x 872–1705, y 610–700 (around the lamp base, cable and sheets, and the strip under the backsplash): one continuous light warm-grey worktop as in M09 with a warm pool of lamp light at the lamp base; no blue-grey tint, no orange islands, no mask edge (zoom ×3).”]” / „- [ ] Backsplash/worktop junction native x 1363–1402, y 582–592 (HD x 1565–1610, y 668–680): clean straight edge; this area is inside a recorded mask. [PORZADKI-sc7-sc8-05 r5: was „[ ] Backsplash/worktop junction x 1565–1610, y 668–680: clean straight edge; this area is inside a recorded mask.”]” / „- [ ] Wall native x 1254–1358, y 423–444 (HD x 1440–1560, y 485–510) and the seam at native x ≈ 1256 (HD x ≈ 1442): smooth, matching the surrounding gradient (zoom ×3). [PORZADKI-sc7-sc8-05 r5: was „[ ] Wall x 1440–1560, y 485–510 and the seam at x ≈ 1442: smooth, matching the surrounding gradient (zoom ×3).”]” / „- [ ] Diff against `E01_SC07_UJ8-12_start_v3_native.png`: changes only inside the masks of these three areas; 0 on Vera, lamp, sheets, door, blackboard; framing unchanged; the base not resized again.” / „- [ ] Package: masks of every changed area (cumulative against package 01), numeric parameters or script, SHA-256 (FC GRAF-API-008 §6).”]

**(h) Output:** `E01_SC07_UJ8-12_start_v4.png` + `.md` (RUN: 4 of 5); never overwrite `E01_SC07_UJ8-12_start_v2.png` or `E01_SC07_UJ8-12_start_v3.png` (0.2). The binding fix list for this pass is the FIX of FC GRAF-API-008 §6 (summary: STATUS_WERYFIKACJI_2026-12-10, section C). [PORZADKI-sc7-sc8-05 r1: was „`E01_SC07_UJ8-12_start_v2.png` + `.md` (RUN: 2 of 5).”]

---

### 3.5 UJ8-20 START — block 19, camera KA, wide kitchen — REJECTED (FC P01-b); v2 = pass 2: image without error, WAIT process (FC GRAF-API-012) — complete the v2 package, no new pass

[PORZADKI-sc7-sc8-05 r2: was „3.5 UJ8-20 START — block 19, camera KA, wide kitchen — REJECTED (FC P01-b; v2 = pass 2 delivered, Evaluator GRAF-API-012 WAIT, Final Control pending) — pass 3 of 5 only if the v2 image is rejected”]

[PORZADKI-sc7-sc8-05 r1: was „3.5 UJ8-20 START — block 19, camera KA, wide kitchen — REJECTED (FC P01-b) — pass 2 of 5”]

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
EDIT SCOPE: work on the attached image E01_SC07_UJ8-20_start.png from package 01; repaint only Marek's head and eyes; keep every other pixel identical. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded); period household objects of that time. THE KITCHEN (small, lived-in apartment kitchen, the attached M10_mirrored image (already mirrored — use as is); layout fixed for the whole scene): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle, next to it a counter with drawers; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat, then an empty open doorway into a small hallway whose far door is CLOSED, a light switch beside the doorway, then a dresser; on the right wall a window with a net curtain and a sink; a rug in the middle of the floor; at the RIGHT a round table with exactly THREE chairs. CAMERA KA: wide view of the whole kitchen, the stove fully in frame at the left, the space near the camera clear. CHARACTERS: Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): angular face, pale blue-grey eyes, shoulder-length light-blond hair loosely pinned back, a navy, almost black long-sleeve top, dark-graphite trousers, black flats. Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, short dark-brown slightly tousled hair, clean-shaven, a grey-olive collared shirt with a chest pocket, sleeves rolled to the elbows, black trousers. SHOT: wide shot of the kitchen. Vera stands frame-LEFT at the stove, side-on, stirring the pot with exactly ONE wooden spoon in her RIGHT hand. Marek sits frame-RIGHT on the back chair of the round table, in front of the dresser, body toward the camera, reading: his head tilts slightly down and turns toward frame-RIGHT, his eyes look down at the exactly THREE loose blank sheets held in his LEFT hand at the frame-right side of his body; his right hand rests flat on the table. The child's high chair against the back wall is EMPTY. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; mouths closed, lips together; five fingers on each visible hand; upright posture; sides given as frame-left / frame-right; solid furniture; papers show plain unmarked texture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, closed eyes, eyes looking at the table, head turned to the left, looking at Vera, looking at the camera, child, toys, readable text on papers, fourth sheet, visible mask edge, halo around the head
```

**(f) Attach (raw URLs)** — source matrix of block 19: `M10_mirrored.png` (rule 0.6; replaces B2) + Vera + Marek. Added: the package-01 file (base).

- **M10_mirrored.png** — your own left-right mirror of https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg made once by the rule in 0.6 (attach M10_mirrored.png, already mirrored — use as is; this replaces the brief's B2)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-20_start.png (base)
- the 12 STYL frames (drawing style, light and colour only; faces and ages come from the character images):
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

**(g) Self-check before handing over**

- [ ] Zoom ×3 on Marek's eyes: irises point down-right; the line from the eyes ends on the sheets (x ≈ 1295–1370, y ≈ 455–540); eyes open.
- [ ] Same face as `DABROWSKI_P2_41_glowny`; mouth closed (K-17: he does not speak in UJ8-20).
- [ ] K-38: exactly 3 sheets in the LEFT hand, right hand on the table, wrist joined to the right arm.
- [ ] Diff: 0 changed pixels outside the head mask.
- [ ] K-36 anchors: doorway edges, dresser corner, table edge at the same positions as in package 01 (UJ8-24 shares this grid).
- [ ] Export 1920×1080 RGB.

**(h) Output:** no new image and no new pass. v2 is delivered (`E01_SC07_UJ8-20_start_v2.png`, RUN 2 of 5; never overwrite it, 0.2) and its image has no error (FC GRAF-API-012). Deliver only the missing package items for v2: the mask file, the prompt and negative prompt verbatim, the edit parameters. [PORZADKI-sc7-sc8-05 r1: was „`E01_SC07_UJ8-20_start_v2.png` + `.md` (RUN: 2 of 5).”] [PORZADKI-sc7-sc8-05 r2: was „v2 is delivered (`E01_SC07_UJ8-20_start_v2.png`, RUN 2 of 5; never overwrite it, 0.2). Now no new image: complete the v2 package (Evaluator GRAF-API-012 a: WAIT, process). Only if Final Control GRAF-API-012 rejects the image: `E01_SC07_UJ8-20_start_v3.png` + `.md` (RUN: 3 of 5).”]

---

### 3.6 UJ8-23 START — block 22, camera KA closer — REJECTED (FC P01-b; the Evaluator had CLEAR, FC overrules; v2 = pass 2: FC GRAF-API-012 BLOCK) — pass 3 of 5

[PORZADKI-sc7-sc8-05 r2: was „3.6 UJ8-23 START — block 22, camera KA closer — REJECTED (FC P01-b; the Evaluator had CLEAR, FC overrules; v2 = pass 2: Evaluator GRAF-API-012 BLOCK, Final Control pending) — pass 3 of 5”]

[PORZADKI-sc7-sc8-05 r1: was „3.6 UJ8-23 START — block 22, camera KA closer — REJECTED (FC P01-b; the Evaluator had CLEAR, FC overrules) — pass 2 of 5”]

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
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette (warm yellow-beige, wooden furniture, slightly faded); period household objects of that time. THE KITCHEN (small, lived-in apartment kitchen, the attached M10_mirrored image (already mirrored — use as is); the same kitchen as in the attached frames UJ8-20 and UJ8-24): at the LEFT an electric stove with exactly ONE pot (its lid lies on the counter next to the stove) and a kettle; further back on the left a refrigerator; on the back wall, from left to right: exactly ONE empty wooden child's high chair with a green seat, then an empty open doorway into a small hallway whose far door is CLOSED, a light switch beside the doorway, then a dresser; at the RIGHT a round table with exactly THREE chairs; on the table a plate on a placemat and a mug with cutlery, as in the attached frame UJ8-24. CAMERA KA, CLOSER: the same direction and height as the wide KA view of the attached frame UJ8-20, moved forward into the kitchen, so that the picture shows exactly the area x 140 to 1440 and y 110 to 841 of the attached frame UJ8-23 of package 01: a medium-wide shot of the round table, the back chair, the doorway and the dresser, with Vera at the stove at the LEFT edge of the frame; the ceiling lamp and the front edge of the rug lie outside the frame. People and furniture appear about one and a half times larger than in UJ8-20. CHARACTERS: Marek, a man of about 41 (the same man as in the attached Marek images, same face): angular face with a strong brow, dark-brown eyes, straight dark eyebrows, expressive mouth, clean-shaven; short dark-brown slightly tousled hair; a grey-olive collared shirt with a chest pocket on his left side, sleeves rolled to the elbows; black trousers; dark-grey shoes. Vera, a woman of about 35 (the same woman as in the attached Vera images, same face): angular face, high cheekbones, pale blue-grey eyes, shoulder-length light-blond hair loosely pinned back with a few loose strands at the face; a navy, almost black long-sleeve top with a round neckline; dark-graphite straight trousers; black flats. SHOT (START FRAME): Marek sits on the back chair of the table, in front of the dresser, body toward the camera, reading exactly THREE loose blank sheets held in his LEFT hand, his right hand resting flat on the table, his eyes on the sheets; his face is turned toward the camera so that his whole mouth is clearly visible and as large as this framing allows; mouth closed, lips together. The back chair under him is complete: seat, backrest and four legs on the floor. Vera stands at the stove at the frame-LEFT edge, side-on, stirring with exactly ONE wooden spoon in her RIGHT hand, mouth closed. The doorway is empty and the far hallway door is closed; the child's high chair, where it appears in the frame, is empty. RULES: EXACTLY TWO people in the whole frame, each appearing ONCE; the space near the camera is clear; five fingers on each visible hand; upright posture; sides given as frame-left / frame-right; solid furniture; papers show plain unmarked texture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, wide shot, whole kitchen, ceiling lamp in frame, full rug, same framing as UJ8-20, over-the-shoulder shot, shoulder in foreground, mouth hidden by the sheets, face turned away, fourth sheet, sheets in the right hand, person passing through the table, open hallway door, child, upscaled image, blurry upscale
```

**(f) Attach (raw URLs)** — source matrix of block 22: `M10_mirrored.png` (rule 0.6; replaces B2) + Marek + Vera. Added: package-01 UJ8-23 START (framing guide and TRUE poses only), UJ8-20 (KA camera direction and anchors; its Marek gaze is the error of that frame), UJ8-24 (table props).

- **M10_mirrored.png** — your own left-right mirror of https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg made once by the rule in 0.6 (attach M10_mirrored.png, already mirrored — use as is; this replaces the brief's B2)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-23_start.png (framing guide x 140–1440, y 110–841; poses)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-20_start.png (KA anchors)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png (plate, placemat, mug with cutlery)
- the 12 STYL frames (drawing style, light and colour only; faces and ages come from the character images):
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

**(g) Self-check before handing over**

- [ ] Scale: measure Vera's height and the doorway width; both ≥ 1.45× the UJ8-20 values (602 px and 187 px at 1672 width, i.e. ≥ 873 px tall-equivalent or Vera cut by the frame, doorway ≥ 271 px at 1672 width / ≥ 311 px at 1920 width).
- [ ] Lamp and front rug edge outside the frame; Vera at the left edge.
- [ ] K-36 anchors: doorway edges, dresser corner and table edge keep the KA vanishing directions of UJ8-20 (same camera direction, closer).
- [ ] K-17 (ECHO-226, two-person shot, card „usta małe”): Marek speaks; mouth closed and fully visible; mouth width **≥ about 29 px** at 1920×1080 (write the value). Below that = FAIL.
- [ ] K-38: exactly 3 sheets in the LEFT hand, right hand flat on the table; Vera's spoon in the RIGHT hand.
- [ ] The chair under Marek complete (4 legs countable at ×2); 2 people; no text.
- [ ] 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-23_start_v3.png` + `.md` (RUN: 3 of 5) (FC GRAF-API-012: v2 FAIL); never overwrite `E01_SC07_UJ8-23_start_v2.png` (0.2). [PORZADKI-sc7-sc8-05 r1: was „`E01_SC07_UJ8-23_start_v2.png` + `.md` (RUN: 2 of 5).”] [PORZADKI-sc7-sc8-05 r2: was „`E01_SC07_UJ8-23_start_v3.png` + `.md` (RUN: 3 of 5), after Final Control GRAF-API-012; never overwrite `E01_SC07_UJ8-23_start_v2.png` (0.2).”]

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

- Start from the exact bytes of the accepted UJ8-23 START v3 or later (`E01_SC07_UJ8-23_start_v3.png` or the later version accepted in STATUS_WERYFIKACJI; v2 has FAIL, FC GRAF-API-012). Allowed changes, nothing else: Marek removed; the 3 sheets lie on the table next to the plate; the back chair complete (seat, backrest, 4 legs on the floor), sharp and empty, **pushed back from the table toward the dresser by about half a seat width**; under the table clean floor with the four table legs and the table's soft shadow. [PORZADKI-sc7-sc8-05 r3: was „Start from the exact bytes of the new `E01_SC07_UJ8-23_start_v2.png`.”] [PORZADKI-sc7-sc8-05 r5: was „Start from the exact bytes of the accepted `E01_SC07_UJ8-23_start_v3.png` (once accepted; v2 has FAIL, FC GRAF-API-012).”]
- Vera, the stove, the doorway, the dresser, all other props and the light identical to the accepted START (v3 or later). [PORZADKI-sc7-sc8-05 r3: was „Vera, the stove, the doorway, the dresser, all other props and the light identical to START v2.”] [PORZADKI-sc7-sc8-05 r5: was „Vera, the stove, the doorway, the dresser, all other props and the light identical to the accepted START v3.”]

**(c) Method — full regeneration of the changed area as a derivative of the accepted START (v3 or later)**

[PORZADKI-sc7-sc8-05 r5: was „(c) Method — full regeneration of the changed area as a derivative of the accepted START v3”]

[PORZADKI-sc7-sc8-05 r3: was „(c) Method — full regeneration of the changed area as a derivative of START v2”]

- Base = the accepted UJ8-23 START v3 or later (`E01_SC07_UJ8-23_start_v3.png` or the later accepted version; frozen). Mask = the whole area of Marek, his chair and everything under and around the table down to the floor, up to natural boundaries (table edge, dresser front, floor boards). Outside the mask: pixels of that START, 0 changes. [PORZADKI-sc7-sc8-05 r3: was „Base = START v2 (frozen). Mask = the whole area of Marek, his chair and everything under and around the table down to the floor, up to natural boundaries (table edge, dresser front, floor boards). Outside the mask: START v2 pixels, 0 changes.”] [PORZADKI-sc7-sc8-05 r5: was „Base = the accepted START v3, `E01_SC07_UJ8-23_start_v3.png` (frozen).”] [PORZADKI-sc7-sc8-05 r5: was „Outside the mask: START v3 pixels, 0 changes.”]
- Write the list of allowed changes and the mask area in the report (K-39). If any ghost or semi-transparent shape appears, redo the masked area with a different mask geometry, never patch on the patch.
- Make it after a START (v3 or later) is accepted (continuity K-39, B-230). [PORZADKI-sc7-sc8-05 r3: was „Make it right after START v2; its continuity check waits until START v2 is accepted.”] [PORZADKI-sc7-sc8-05 r5: was „Make it after START v3 is accepted (continuity K-39, B-230).”]

**(d) Positive prompt**

```text
EDIT SCOPE: work on the accepted UJ8-23 START image (E01_SC07_UJ8-23_start_v3.png or a later accepted version); keep the camera, framing, light and every pixel outside the area of Marek, the back chair and the floor under the table identical, and repaint that area. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached START frame. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: the same warm homely light and daylight as in the attached START frame. THE KITCHEN: the same kitchen as in the attached M10_mirrored image (already mirrored — use as is), with the camera and framing of the attached START frame: the stove with its pot at the frame-LEFT edge, the empty open doorway with the closed far hallway door, the dresser, the round table with a plate on a placemat and a mug with cutlery. CHARACTER: Vera, the same woman as in the attached START frame, in the same pose: standing at the stove at the frame-LEFT edge, side-on, stirring with exactly ONE wooden spoon in her RIGHT hand, mouth closed. SHOT (END FRAME): Marek has left the kitchen. Exactly THREE loose blank sheets lie on the table next to the plate. The back chair of the table stands complete, sharp and empty, with its seat, backrest and four legs standing on the floor, pushed back from the table toward the dresser by about half a seat width. Under the table the floor shows clean wooden boards, the four table legs and the soft shadow of the table top. The doorway is empty. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; solid furniture with crisp outlines; papers show plain unmarked texture; static camera.
```

[PORZADKI-sc7-sc8-05 r3: in (d) only the base file name changed; was „EDIT SCOPE: work on your new image E01_SC07_UJ8-23_start_v2.png;” → is „EDIT SCOPE: work on your new image E01_SC07_UJ8-23_start_v3.png;” (the accepted START v3); the rest of the prompt unchanged]

[PORZADKI-sc7-sc8-05 r5: in (d) only the base changed; was „EDIT SCOPE: work on your new image E01_SC07_UJ8-23_start_v3.png;” → is „EDIT SCOPE: work on the accepted UJ8-23 START image (E01_SC07_UJ8-23_start_v3.png or a later accepted version);”; the rest of the prompt unchanged]

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, Marek, man, legs under the table, trouser remnant, ghost leg, semi-transparent leg, translucent furniture, blurred smear, smudge on the floor, chair missing its seat, chair with three legs, chair pushed in, chair floating, person in the doorway, open hallway door, child, visible mask edge, patch seam, halo
```

**(f) Attach (raw URLs)** — source matrix of block 22 (END): the START result + `M10_mirrored.png` (rule 0.6; replaces B2) + Marek + Vera. The START result is the **accepted UJ8-23 START (when it exists)**; `E01_SC07_UJ8-23_start_v2.png` has FAIL (FC GRAF-API-012) and is never an input; this frame inherits the status of that START (WAIT until it is accepted). [PORZADKI-sc7-sc8-05 r2: was „The START result is your own `E01_SC07_UJ8-23_start_v2.png`; this frame inherits its status (WAIT until START v2 is accepted).”]

- the accepted UJ8-23 START (base; its file name and path as accepted in STATUS_WERYFIKACJI; none yet) [PORZADKI-sc7-sc8-05 r2: was „your `E01_SC07_UJ8-23_start_v2.png` (base; once committed: `media/grafika_wyniki/E01_sc7_sc8/paczka_02_do_weryfikacji/E01_SC07_UJ8-23_start_v2.png` with the prefix rule)”]
- **M10_mirrored.png** — your own left-right mirror of https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg made once by the rule in 0.6 (attach M10_mirrored.png, already mirrored — use as is; this replaces the brief's B2)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DABROWSKI_P2_41_glowny.jpg (block matrix; used only to check that Marek is absent)

**(g) Self-check before handing over**

- [ ] Zoom ×3 under the table (the whole area between the table legs and the floor): continuous floor boards, no translucent or blurred shape, no dark remnant.
- [ ] Back chair: seat, backrest and 4 legs countable; its legs moved toward the dresser by ≈ half a seat width compared with the accepted START (write the pixel shift). [PORZADKI-sc7-sc8-05 r3: was „[ ] Back chair: seat, backrest and 4 legs countable; its legs moved toward the dresser by ≈ half a seat width compared with START v2 (write the pixel shift).”] [PORZADKI-sc7-sc8-05 r5: was „compared with START v3 (write the pixel shift).”]
- [ ] Exactly 3 sheets on the table, plate and mug unchanged; doorway empty; 1 person.
- [ ] Diff accepted START → KONIEC v2: changes only inside the mask; 0 on Vera, stove, doorway, dresser (V-58, K-39). [PORZADKI-sc7-sc8-05 r3: was „[ ] Diff START v2 → KONIEC v2: changes only inside the mask; 0 on Vera, stove, doorway, dresser (V-58, K-39).”] [PORZADKI-sc7-sc8-05 r5: was „[ ] Diff START v3 → KONIEC v2:”]
- [ ] K-36 anchors identical to the accepted START (same camera). [PORZADKI-sc7-sc8-05 r3: was „[ ] K-36 anchors identical to START v2 (same camera).”] [PORZADKI-sc7-sc8-05 r5: was „[ ] K-36 anchors identical to START v3 (same camera).”]
- [ ] 1920×1080 RGB.

**(h) Output:** `E01_SC07_UJ8-23_koniec_v2.png` + `.md` (RUN: 2 of 5).

---

### 3.8 UJ8-24 START — block 23 start frame, camera KA wide — REJECTED (FC P01-b) — pass 2 of 5

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png (1672×941, SHA-256 `c1a80f4fcf1ac4bf713e5761f1c110271f2f51ce7be7bd38e6e03d5d14d6dd99`). Register: WIDEO-E01-K-010. The END frame of UJ8-24 (with Aga) stays ON HOLD (section 4: the accepted START v2; the child references A–D are approved, ECHO-246). [GRAF-sc7-D2-BRIEF r1, ECHO-246: było „(section 4: approved child reference image and the accepted START v2)”]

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
EDIT SCOPE: work on the attached image E01_SC07_UJ8-24_start.png from package 01; repaint only the back chair of the round table and the floor around it; keep every other pixel identical. STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames and the attached input images. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: Warsaw, about 29 years ago, a different day: warm homely light from the ceiling lamp, daylight in the window; colour grade slightly warm-desaturated, a faded warm-neutral palette. THE KITCHEN (the attached M10_mirrored image (already mirrored — use as is); the same kitchen as in the attached package-01 image): the stove with exactly ONE pot and a kettle at the LEFT, the lid on the counter; the refrigerator; on the back wall the empty child's high chair with a green seat, the empty open doorway with the closed far hallway door and a light switch beside it, the dresser; the window with a net curtain and the sink on the right wall; the rug; at the RIGHT the round table with exactly THREE chairs. CAMERA KA: wide view of the whole kitchen, the stove fully in frame at the left, the space near the camera clear. CHARACTER: Vera, a woman of about 35 (the same woman as in the attached Vera image, same face), light-blond hair loosely pinned back, a navy, almost black long-sleeve top, dark-graphite trousers, black flats. SHOT (START FRAME): wide shot of the kitchen: Vera stands frame-LEFT at the stove stirring with exactly ONE wooden spoon in her RIGHT hand, mouth closed. The back chair of the round table, in front of the dresser, stands complete and empty, with its backrest, seat and four legs standing on the floor, pushed back from the table toward the dresser by about half a seat width, in the same room position as in the corrected UJ8-23 END frame; its seat and front legs show below the table edge. On the table exactly THREE loose blank sheets, a plate on a placemat and a mug with cutlery. The doorway is empty; the child's high chair is empty; Vera is the only person in the kitchen. RULES: EXACTLY ONE person in the whole frame, appearing ONCE; five fingers on each visible hand; solid furniture with crisp outlines; papers show plain unmarked texture; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, film grain, extra fingers, extra hands, extra limbs, duplicated person, extra person, bowing, open mouth, chair missing its seat, floating backrest, chair without legs, chair pushed in, translucent chair, ghost leg, child, child touching the stove, child climbing the high chair, visible mask edge, patch seam
```

**(f) Attach (raw URLs)** — source matrix of block 23 (start): `M10_mirrored.png` (rule 0.6; replaces B2) + Vera. Added: the package-01 file (base) and your UJ8-23 KONIEC v2 (chair position).

- **M10_mirrored.png** — your own left-right mirror of https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M10_KUCHNIA_VERA_MAREK_glowny.jpg made once by the rule in 0.6 (attach M10_mirrored.png, already mirrored — use as is; this replaces the brief's B2)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/VERA_P2_35_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC07_UJ8-24_start.png (base)
- your `E01_SC07_UJ8-23_koniec_v2.png` (chair position; this frame inherits its status)
- the 12 STYL frames (drawing style, light and colour only; faces and ages come from the character images):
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

Checked file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/E01_SC08_UJ9-02_start.png (1672×941, SHA-256 `ad6d1a167fb4d5907561deea7892c917bfa4bfc5ae5e1279917f3507a24c985e`). Register: WIDEO-E01-K-002 (updated). She speaks later in the shot (mouth window 1.50–5.03 s). Not a phone shot. **r4 (ECHO-232):** było — the prompt showed the last row and the row in front of it with six seated operators in the left half of the frame (that row is Marta's console, which holds the empty workstation with the desk phone, ECHO-224) → jest — framing exactly per the accepted scene-8 card, UJ9-02 (https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_scena6.md, heading „### UJ9-02”, and section 1 „Geografia miejsca”) and brief block 31: the frame shows only her own last row by the back wall; Marta's console in the 4th row, with the empty workstation, its black desk telephone and its chair pushed back about 0.5 m, lies behind the camera, outside the frame.

**(a) What is wrong**

| ID | Error | Evidence (area, measurement) | Compared with | Register |
|---|---|---|---|---|
| E1 | An empty chair back without an operator remains in front of a seated operator at the left edge. | x ≈ 37–130, y ≈ 607–637 (FC crop `c02_left` ×3). | Card: only the duty officer's own chair may be empty. | V-42, V-59, B-231 |
| E2 | Patch trace: horizontal stripes in a dark „monitor” and a stepped edge of an operator's shoulder. | stripes x ≈ 640–745, y ≈ 550–612; stepped shoulder x ≈ 720–745 (FC crop `c02_patch` ×4). FC repaint zone: x ≈ 620–800, y ≈ 530–630. | clean monitor back, continuous shoulder line | V-03, V-62, B-234 |
| E3 | Operators face in two directions: the red-haired woman, the blonde woman and the man in a jacket sit facing the camera; the bald operator, the operator with a headset and the grey-haired operator sit with their backs to the camera, with their monitors at the back wall. | FC finding F1. | All rows face the wall screen (front wall), i.e. toward the camera in this shot. | V-36, G-09 |
| E4 | The empty chair (x ≈ 860–1220) stands at the grey-haired operator's workstation; the duty officer's own desk is not visible. | FC finding F2, crop `c02_desk` ×2. | Card / K-002: she stands at **her own** desk next to **her own** empty chair. | K-002, B-231, V-51 |
| V-01 | Size 1672×941. | file header | V-01 | B-235 |

TRUE, keep: face, high ponytail, cream-white blouse, mouth closed, gaze frame-left (crop `face` ×3); back-wall interior window; no glass doors.

**(b) Exact fix (r4, per the scene-8 card UJ9-02 and brief block 31)**

- Framing per card: medium shot from the waist up of the duty officer alone, at her desk in the **last row by the back wall**, standing next to her own chair, three-quarter view, looking frame-LEFT toward the front of the room; background = the back wall with the long interior window, out of focus; glass doors outside the frame.
- Rows in the frame: **only her own last row** (row 5, the left half of the room). Rows 1–4, including **Marta's console in the 4th row** with the empty workstation to Marta's left, its black desk telephone and its chair pushed back about 0.5 m, lie **behind the camera** and are outside the frame (card: Marta is „poza kadrem”).
- People: exactly ONE person in the foreground (card). In the background exactly TWO seated operators at the neighbouring desks of the same last row, softly out of focus, facing the camera (brief block 31: „seated working operators blurred in the background”; the card gives no number, so this file fixes it at two). Every visible chair is occupied except her own (E1, E4).
- E3: the background operators face the camera (all desks face the wall screen behind the camera). E2: clean monitor backs and continuous shoulder lines.
- Deliver at 1920×1080.

**(c) Method — full regeneration** (two passes of masked patches already left traces here: B-234). Inputs in (f): only accepted files. The rejected package-01 frame is not attached.

**(d) Positive prompt**

```text
STYLE: modern Japanese anime and manga style, clean line art, soft cel shading, detailed hand-painted anime background art in the manner of a feature-film anime, natural semi-realistic proportions, muted natural colours, painted illustration look; the same drawing style as the attached STYL frames; the woman and the room are painted in one single consistent style and light, as one scene. FORMAT: one single still image, landscape 16:9 widescreen, 1920x1080 pixels, RGB, the picture fills the whole frame from edge to edge. TIME AND LIGHT: present day, Warsaw, late afternoon in a large power-grid dispatch control room, the same room as in the attached full-room board REF_sala_pelna_FINAL: cool working light of the room plus warm streaks of afternoon sunlight from the windows of the room, coming from the frame-LEFT side; the same warm sunlight touches the duty officer's hair and shoulder, so she shares the light of the room. LOCATION: the last row of desks, by the back wall of the room, in the left half of the room. Background: the back wall from the attached image M02_PSE_SALA_PL_widok_S_v5, light-grey wall panels and ONE long interior window, softly out of focus; this part of the back wall is a closed wall with that interior window. CAMERA: static, at standing eye level, just in front of the last row, looking toward the back wall; the other rows of the room, Marta's console among them, lie behind the camera. CHARACTER: the duty officer, a woman of about 30 (the same woman as in the attached duty-officer images, same face): pleasant, attentive face, small nose, dark eyes, soft eyebrows; long dark-brown hair in a HIGH ponytail with a few strands at the face; a cream-white collared blouse; dark high-waisted trousers; black flats; both hands empty. SHOT: medium shot from the waist up of the duty officer alone in the foreground, at her own desk in the last row. She stands next to her own black swivel office chair, body three-quarter toward the camera, head and eyes turned frame-LEFT toward the front of the room; arms hanging relaxed along her sides; calm, attentive face; mouth closed, lips together, the whole mouth clearly visible. In the lower part of the frame the near edge of HER OWN desk with HER OWN monitor (its plain dark back toward the camera), a keyboard with blank keys and one black desk telephone with its handset resting on the cradle. BACKGROUND PEOPLE: at the neighbouring desks of the same last row, exactly TWO seated operators, each at his or her own desk with its own monitor, each on his or her own chair, facing the camera, hands on the keyboard or mouse, eyes on their monitors, softly out of focus; adults in a grey sweater and a white shirt. RULES: EXACTLY ONE person in the foreground plus the two seated background operators, each person appearing ONCE; the space near the camera is clear; five fingers on each visible hand, two arms, two hands; upright posture; sides given as frame-left / frame-right; solid furniture; every surface, screen, key and paper shows plain unmarked texture or soft blurred shapes; static camera.
```

**(e) Negative prompt**

```text
text, letters, numbers, logo, brand name on monitors, watermark, caption, speech bubble, panel border, black bars, photorealistic, photographic look, 3D render, extra fingers, extra hands, extra limbs, duplicated person, extra person, second person in the foreground, bowing, open mouth, walking, glass door, handset in hand, phone in hand, raised hand, wall telephone, wall-mounted phone, Marta, woman with a low bun, graphite zip jacket, empty workstation with a telephone, chair pushed away from an empty desk, row of desks in front of the camera, front wall, wall screen, green map, empty chair in the background, empty chair back, unoccupied desk in the background, operator with his back to the camera, operators facing the back wall, monitors at the back wall, standing person in the background, third background operator, second woman with a ponytail, man in a light-blue shirt, horizontal stripes on a monitor, stepped shoulder outline, patch seam, visible mask edge, medium-wide shot, full figure, tight close-up, pasted-in look, cut-out outline, flat frontal lighting, mismatched lighting, sharp background
```

**(f) Attach (raw URLs)** — source matrix of block 31: widok_S_v5 + DYZURNA_30_glowny + DYZURNA_30_3_4_lewo. Added: the full-room board (ECHO-225, accepted base of every scene-8 shot with desks) and the STYL frames. Only accepted files; no result of any block.

- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/M02_PSE_SALA_PL_widok_S_v5.jpg (back wall; glass doors out of frame)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/miejsca/REF_sala_pelna_FINAL_do_akceptacji.jpg (room, desks, operators; accepted base, ECHO-225)
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DYZURNA_30_glowny.jpg
- https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/referencje/postacie/DYZURNA_30_3_4_lewo.jpg
- the 12 STYL frames (drawing style, light and colour only; faces and ages come from the character images):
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

**(g) Self-check before handing over**

- [ ] Medium shot from the waist up; she stands next to her own empty chair, three-quarter, eyes frame-left; hands empty along her sides; her own desk edge with monitor, blank keyboard and desk phone (handset on the cradle).
- [ ] Rows: only the last row by the back wall is in the frame; no row of desks between the camera and her; no empty workstation with a telephone and a pushed-back chair; no front wall, no wall screen.
- [ ] K-40 seat census: exactly 2 background operators, both seated, both facing the camera, at the neighbouring desks of the last row; every visible chair occupied except hers; nobody standing.
- [ ] Zoom ×4 on all monitor backs and shoulder outlines: no stripes, no stepped edges, no seams.
- [ ] Monitor frames and keyboards: no logos or letters (zoom ×3; the LG logo of UJ9-04 is the warning case, B-187).
- [ ] Background faces: nobody resembles Marta (low bun, graphite zip jacket), Tomek (light-blue shirt, short brown tousled hair) or the duty officer herself.
- [ ] K-17: she speaks later; mouth closed, fully visible, width ≥ 40 px at 1920×1080 (write the value).
- [ ] K-36 anchors: interior window and back-wall panel joints consistent with widok_S_v5 and the room board; glass doors outside the frame.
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
- the 12 STYL frames (drawing style, light and colour only; faces and ages come from the character images):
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

**(g) Self-check before handing over**

- [ ] Right side panel: a narrow strip visible; left side panel: hidden.
- [ ] Top edge: the left end is lower than the right end (write both y values); gentle slope.
- [ ] K-36 anchors: cabinet top corners, handle pair, map edge consistent with a camera at the front-right; plant left, map right; compare with Marta's gaze direction in UJ9-15. **There is no UJ9-15 frame yet** (block 43 has not been delivered; there is no `E01_SC08_UJ9-15_start.png` in the repository), so compare with the **UJ9-15 shot card**: https://github.com/maciejsieracki/Zero/blob/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_scena6.md#L494-L502 (raw file: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/docs/produkcja/wideo/KARTY_UJEC_scena6.md, heading „### UJ9-15”): Marta sits in the right half of the room, her face in the RIGHT half of the frame, three-quarter view turned frame-LEFT, and her eyes go **to the frame-LEFT and slightly up**, over the monitors, toward the cabinet. The cabinet seen in UJ9-16 must therefore be seen from its front-RIGHT (the side Marta looks from).
- [ ] Two handles, box on top, plain plate, both doors closed and flush (zoom ×3 on the door gap); same model as S2-H.
- [ ] No people, no text (zoom ×3 on the plate and the box).
- [ ] 1920×1080 RGB.

**(h) Output:** `E01_SC08_UJ9-16_start_v2.png` + `.md` (RUN: 2 of 5; STATUS_WERYFIKACJI_2026-12-10 has no evaluated pass after package 01). If a file with this name exists on any branch, use the next free `_vN`; never overwrite (0.2). [PORZADKI-sc7-sc8-05 r5: was „`E01_SC08_UJ9-16_start_v2.png` + `.md` (RUN: 2 of 5).”. Note: the owner's entry b02b7bf in REJESTR_UWAG (K-018) reports a UJ9-16 START v2 outside the repository (native SHA-256 `067c98a8…`, export `d55bf2af…`, WAIT K-52); on 2026-12-10 no file `E01_SC08_UJ9-16_start_v*` exists on any `origin` branch, and STATUS does not count it]

---

## 4. ON HOLD — nie generować, czeka na: … (do not generate; each frame waits for the item named)

ECHO-227 point 3: this file holds **no prompt** for a frame that waits for a decision, a reference image or a new shot card. **Do not generate, edit or export any frame in this table.** When the orchestrator releases a frame, it publishes a new prompt, method and attach list for it; until then nothing here is an instruction to draw. The errors already found in these frames stay in the register (column „Register”, full list: https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md) and in the FC files named in section 0.

| Frame | Block | ON HOLD — nie generować, czeka na: | Inherits HOLD from | Register / FC | Pass on release | Output name on release |
|---|---|---|---|---|---|---|
| UJ8-24 KONIEC (END, with Aga) | 23 end | the accepted UJ8-24 START v2 (3.8); prompt and attach list (small-Aga references A, B, C) in brief block 23 | own: chain 23 start | — (not in package 01) | 1 of 5 | `E01_SC07_UJ8-24_koniec.png` |
| UJ8-29 START | 28 | the **accepted UJ8-24 START v2** (3.8: table props, chair pushed back) — the rejected package-01 UJ8-24 is never its pattern; prompt and attach list (small-Aga references A, B + UJ8-24 START v2) in brief block 28 | 23 start (chain) | WIDEO-E01-K-012; FC P01-c | 2 of 5 | `E01_SC07_UJ8-29_start_v2.png` |

**Update GRAF-sc7-D2-BRIEF r1, ECHO-246 (2026-12-10) — było → jest:** było — five rows, each „D2 (ECHO-223): the approved reference image of small Aga (to be generated and accepted, ECHO-234)”: UJ8-24 KONIEC (+ accepted UJ8-24 START v2), UJ8-25 START (`E01_SC07_UJ8-25_start_v2.png`, K-011), UJ8-27 START + KONIEC, UJ8-28 START, UJ8-29 START (+ accepted UJ8-24 START v2) → jest — the owner approved the small-Aga references A–D (ECHO-246, commit 341bb68); the brief blocks 23–28 now hold the prompts („young child”, no age number, attach A–D). UJ8-25, UJ8-27 and UJ8-28 left this table: UJ8-27 and UJ8-28 are made from brief blocks 26, 27 per INSTRUKCJA table A; UJ8-25 START v2 (`E01_SC07_UJ8-25_start_v2.png`, brief block 24, register K-011) is **ACCEPTED — do not generate** (FC GRAF-API-006 `media/grafika_api/2026-12-10_weryfikacja_D2_eksporty/FC.md`, 9d8979f: CLEAR, accepted by the orchestrator; STATUS_WERYFIKACJI_2026-12-10 section A, read 2026-12-10). Only UJ8-24 KONIEC and UJ8-29 stay here, waiting for the accepted UJ8-24 START v2.

[PORZADKI-sc7-sc8-05 r7: in the paragraph above, was „UJ8-25, UJ8-27 and UJ8-28 left this table: made from brief blocks 24, 26, 27 per INSTRUKCJA table A (UJ8-25 output `E01_SC07_UJ8-25_start_v2.png`, pass 2 of 5, register K-011).”]

**sc8 blocks 30–45 except 31 and 44: generate per INSTRUKCJA_DLA_CZATU.md table A (FC_KARTY_sc8_D6B accepted); this table does not hold them. Blocks 31 and 44 are made only from this file, sections 3.9 and 3.10.** Było (r3): the table also held UJ9-01, UJ9-03 START and KONIEC, UJ9-04…UJ9-14 (D6 or inherited) and, below it, UJ9-15 and UJ9-17 („wait for the new scene-8 instruction”) → jest (r4): those rows are removed; INSTRUKCJA table B holds no HELD scene-8 frame: its only scene-8 rows are blocks 31 and 44, status „W PACZCE POPRAWEK 01” (sections 3.9, 3.10). [PORZADKI-sc7-sc8-01: było „this file does not hold them” and „INSTRUKCJA table B („wstrzymane”) holds no scene-8 frame” → jest: 31 and 44 excluded / named.] Every scene-7 block that is not in the whitelist and not in this table is simply not part of this fix package.

---

## 5. Owner decisions applied in this file (2026-12-09)

| Decision | What it changes here |
|---|---|
| **ECHO-226 (Q87 = A)** — replaces the earlier open question on UJ8-23 | FC P01-b found that K-17's ≈ 40 px mouth is geometrically unreachable in the UJ8-23 two-shot (≈ 29 px after export with the FC camera). The owner decided: in **two-person shots where the card foresees a small mouth, the K-17 threshold is ≈ 29 px** after export to 1920×1080; single-person shots and close-ups keep ≈ 40 px. **UJ8-23 START** keeps the closer camera of FC P01-b (crop x 140–1440, y 110–841) with the 29 px threshold (3.6). In scenes 7–8 only UJ8-23 has „usta małe” in the card; the other speaking two-shot, UJ8-25 (Aga), stays at ≈ 40 px. |
| **ECHO-223 (D2)** | Small Aga: a young child whose look fits her approved voice, face visible, age never written as a number. UJ8-24 END, UJ8-25, UJ8-27, UJ8-28 and UJ8-29 wait for the approved child reference image; UJ8-29 also for the accepted UJ8-24 START v2 (section 4, no prompts). **Update GRAF-sc7-D2-BRIEF r1, ECHO-246:** references A–D approved; UJ8-25, -27, -28 released to the brief (INSTRUKCJA table A); UJ8-24 END and UJ8-29 wait only for the accepted UJ8-24 START v2 (the sentence before stays as history of 2026-12-09). |
| **ECHO-224 (D6)** | No wall telephone; Marta answers the desk phone at the empty neighbouring workstation; room as in scenes 3 and 6. UJ9-03, -04, -05, -06, -07, -10: made per INSTRUKCJA table A (card accepted, FC_KARTY_sc8_D6B); not held in this file. „wall telephone, wall-mounted phone” in every scene-8 negative prompt. B3/B4 cancelled. |
| **ECHO-225 (D7)** | `REF_sala_pelna_FINAL_do_akceptacji.jpg` is the base of every scene-8 shot with desks; attached in 3.9 and 3.10; the other scene-8 frames get it through their brief blocks (INSTRUKCJA table A). |

---

## 6. Coverage: every FC error → this file (held frames: error details in the register, prompts on release)

| Frame | FC verdict | Errors in FC (image errors + V-01 export) | Covered here | IDs |
|---|---|---|---|---|
| UJ8-01 | REJ | 2 + 0 (already 1920×1080) | 2 | E1, E2 (3.1) |
| UJ8-04 | REJ | 1 + 1 | 2 | E1, V-01 (3.2) |
| UJ8-10 | ACC | 0 + 1 | 1 | export (2) |
| UJ8-11 | REJ | 3 + 1 (E3 added by PORZADKI-sc7-sc8-02 r2) | 4 | E1, E2, E3, V-01 (3.3) [PORZADKI-sc7-sc8-02 r3: was „2 + 1”, „3”, „E1, E2, V-01”] |
| UJ8-12 | REJ | 2 + 1 | 3 | E1, E2, V-01 (3.4) |
| UJ8-20 | REJ | 1 + 1 | 2 | E1, V-01 (3.5) |
| UJ8-22 | ACC | 0 + 1 | 1 | export (2) |
| UJ8-23 START | REJ | 2 + 1 | 3 | E1, E2, V-01 (3.6) |
| UJ8-23 KONIEC | REJ | 4 + 1 | 5 | E1, E2, E3, E4, V-01 (3.7) |
| UJ8-24 START | REJ | 2 + 1 | 3 | E1, E2, V-01 (3.8) |
| UJ8-25 | REJ | 2 (hold D2, face) + 1 | 3 | H, E1, V-01 (brief block 24, INSTRUKCJA table A; register K-011) [GRAF-sc7-D2-BRIEF r1, ECHO-246: było „(section 4; register K-011)”] |
| UJ8-26 | ACC | 0 + 1 | 1 | export (2) |
| UJ8-29 | REJ | 3 (hold D2, table props, spoon F1) + 1 | 4 | H, E1, E2, V-01 (section 4; register K-012) |
| UJ8-30 | ACC | 0 + 1 | 1 | export (2) |
| UJ9-02 | REJ | 4 + 1 | 5 | E1, E2, E3 (F1), E4 (F2), V-01 (3.9) |
| UJ9-04 | REJ | 3 (hold D6, operators/aisle, LG) + 1 | 4 | H, E1, E2, V-01 (INSTRUKCJA table A; register K-013) |
| UJ9-05 | REJ | 2 (hold D6, fingertips) + 1 | 3 | H, E1, V-01 (INSTRUKCJA table A; register K-014) |
| UJ9-06 | REJ | 5 (hold D6 + 4 errors) + 1 | 6 | H, E1–E4, V-01 (INSTRUKCJA table A; register K-015) |
| UJ9-07 | REJ | 2 (hold D6, phone model F3) + 1 | 3 | H, E1, V-01 (INSTRUKCJA table A; register K-016) |
| UJ9-10 | REJ | 1 (hold D6) + 1 | 2 | H, V-01 (INSTRUKCJA table A; register K-017) |
| UJ9-16 | REJ | 1 (F4) + 0 (already 1920×1080) | 1 | E1 (3.10) |

Non-blocking FC notes are listed too but not counted: UJ8-10 lamp-table geometry WAIT; UJ8-22 continuity with UJ8-21 open; UJ8-25/29/30 pot-lid position; UJ8-29 light switch; UJ8-30 fridge labels; UJ9-04/05/10 Palace of Culture (V-45?); UJ8-04/10 Marek looks younger than 41 (consistent with his reference, not blocking).

This file (raw): https://raw.githubusercontent.com/maciejsieracki/Zero/claude/friendly-franklin-mn4e88/media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md
