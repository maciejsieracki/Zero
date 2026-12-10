# EVAL r3 — GRAF-API-014, eksport HD UJ8-10 (commit 171aca7)

Evaluator niezależny, 2026-12-10. Źródło: `git fetch` + `git show` (tylko odczyt). Wcześniej nie oceniałem tego tematu.

**WERDYKT: CLEAR**

## Sprawdzenia

1. **Zakres 171aca7: TAK, zmienione są tylko metadane.** W `UJ8-10_START_v2/` zmieniono wyłącznie `MANIFEST.json` i `.md`. Blob PNG `9d749ca…` jest ten sam w f2aa429, 171aca7 i origin/claude/friendly-franklin-mn4e88 (fc2056f). 171aca7 jest przodkiem tej gałęzi.
2. **PNG: TAK.** Z 171aca7 i z origin: 1 896 866 B, SHA-256 `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`. Ostatnie bajty to chunk IEND z CRC `ae426082`.
3. **Metadane: TAK.**
   - Pola `evaluator` i `final_control` z deklaracją PASS usunięto. W ich miejscu jest `review` (runda 2, WAIT) z odnośnikami do EVAL_r2/FC_r2 w 1a79a2b. Ten commit istnieje i zawiera te pliki.
   - `.md` nie deklaruje już przyjęcia. Opisuje BLOCK w r1 i WAIT w r2, co zgadza się z EVAL_r2 i FC_r2.
   - Na ścieżce nie ma słowa „PASS”. JSON jest poprawny.
   - `output_sha256` i SHA256SUMS.txt = `eed8e95e…b474`, czyli zgadzają się z PNG. `source_sha256` jest zgodne z FC_r2.

Warunki RUNDY 3 są spełnione.
