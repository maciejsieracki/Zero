# FC — GRAF-API-015: UJ9-17 START R3 (przebieg 3/5)

FC niezależny. S = src9 @ 4113ac3, obraz 7995666. Dowody: `/tmp/claude-0/s/401935945138/scratchpad/g015fc/`. Pomiary przed lekturą EVAL i raportów wykonawcy.

**WERDYKT: BLOCK + WAIT procesowy.** 3/5 FAIL → 4/5.

## 1. Te same bajty
- HD `E01_SC08_UJ9-17_start_v3.png`: `60dfb9664a999ddcae1d308c067524bcd2980247c5f790fab94392dbaffcd93e`, zgodne z EVAL.
- Natywny `_v3_native.png`: `4c3dbda8737c6d305a7413a3e3c19f8ee62ab2a882f903e2ab063d4df2841509`, zgodne z EVAL.
- Maska `c23f00fb…`, baza `b50929eb…`; IEND OK; `sha256sum -c` 11/11.
- HD to natywny po Lanczos, różnica 0. Skala ×1,148, czyli ≤ ×1,5 (K-49 T).

## 2. Pomiary własne
- R3 względem bazy: 1632 px zmienionych, **0 poza maską**. Maska ma 1688 px w 2 składowych i obejmuje prostokąty FIX (60/60 i 44/44).
- R3 względem v2: zmieniono tylko **15 px**, po jednym wierszu: L y 433, x 1019–1026; P y 426, x 1126–1132. Pozostałe piksele prostokątów FIX są takie jak w v2.
- **Lewe oko: T.** Linia dolnej powieki jest ciągła: y 433 ma L 98–112, potem 108–125 za maską.
- **Prawe oko: F (V-03, V-62/K-43; B-234/B-190).** Zarzut EVAL POTWIERDZONY. Natywnie:
  - (1134, 425) = 128 i (1133–1134, 426) = 153/176. Te piksele leżą w prostokącie FIX i są bajtowo takie jak w bazie.
  - (1135–1136, 425) = 196/192. To jasny róg starej twardówki, jaśniejszy od nowej twardówki (157–166).
  - Linia powieki ma przerwę +30…+50 przy L 124–135. Próg B-190 wynosi 20.
  - W HD to x 1301–1304, y 488–489: (1302, 488) = 131 obok (1304, 488) = 200.
  - Stopień tonu twardówki HD x 1304–1305, y 485–487 (+11…+20): POTWIERDZONY.
  - Widoczne przy ×4 (`hd_eyes_x4.png`) i ×8 (`hd_R_x8.png`); B-242 wyklucza CLEAR.
- Poza maską kadr jest bajtowo równy przyjętemu UJ9-15 v2. Pozostałe punkty A–K i K-47…K-55 potwierdzam jak EVAL §3, w tym K-55: lokalna edycja zgodna z FIX.

## 3. Przeoczone przez EVAL
- **N-1, nowa uwaga bez numeru rejestru.** Prawa tęczówka (kadr-prawo) nie ma odblasku: maksymalne L wynosi 181, a w bazie 255. Lewa ma odblask (1018, 412) = 217. Asymetria widoczna przy ×4, pochodzi z dawcy v2; EVAL pisze „oczy symetryczne”. Sama nie blokuje.
- **Paczka.** `_produkcja.md` dla dawcy nie podaje narzędzia, promptu, negatywu ani parametrów („nie odnaleziono”). Piksele dawcy są w masce wyniku. Brak elementu z 695da97/K-52 oznacza WAIT procesowy. FC_R3 dał PASS mimo tego braku. Zgadzam się z EVAL.
- Maska pokrywa prostokąty FIX, przemalowano jeden wiersz; pokrycie to nie naprawa (B-234).

## 4. FIX dla 4/5

```text
FIX UJ9-17 START v3 → v4 (4/5): local edit, start from E01_SC08_UJ9-17_start_v3_native.png (4c3dbda8…), base check vs UJ9-15 v2 native (b50929eb…). Change ONLY:
1. Right eye (frame-right) lower-lid junction: native x 1130–1138, y 420–427 (HD x 1298–1307, y 482–490). Repaint pixels (1134,425), (1133–1134,426) and (1135–1136,425) so the lower-lid line runs continuously at L≈124–135 from (1132,426) to (1137,426), and the sclera above has no step >10 levels (target L≈160–170, no 190+ speck).
2. Optional, N-1: one small catchlight in the right iris matching the left eye's (L≈215, about 2×2 px), native x 1119–1123, y 407–411 (HD x 1285–1290, y 467–472).
Do NOT touch: left eye, iris shapes and gaze, upper lids, lashes, brows, mouth, anything outside these boxes; 0 px outside the mask; one Lanczos 1672×941→1920×1080.
Deliver: native, mask + SHA, script, scale; plus the v2 iris-donor tool, prompt and negative verbatim with parameters — or an orchestrator note with a commit that waives them.
```

Wejścia: tylko v3 native i baza UJ9-15 v2.

## 5. Licznik i inwentarz (ECHO-252)
- Licznik 3/5 FAIL; dalej Operator (Obrona) `/root/uj916`, Evaluator, FC.
- **Klasyfikacja: do wykorzystania po drobnej poprawce.** 99,9 % kadru jest bajtowo równe przyjętemu UJ9-15 v2. Wada to około 4 px na linii jednej powieki i brak w paczce, więc ponowna generacja nie jest potrzebna.

Bez commita.
