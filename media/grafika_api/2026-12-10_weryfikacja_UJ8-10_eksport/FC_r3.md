# FC r3 — GRAF-API-014, eksport HD UJ8-10 (commit 171aca7)

Niezależny Final Control, 2026-12-10. Wcześniej nie pełniłem w tym temacie roli Evaluatora ani FC. Sprawdziłem po `git fetch`, tylko przez odczyt, na origin/claude/friendly-franklin-mn4e88 (fc2056f). 171aca7 jest przodkiem tej gałęzi.

**WERDYKT FC: CLEAR. Eksport przyjęty, potwierdzam EVAL_r3.**

## Sprawdzenia

1. **PNG: TAK.** Ma 1 896 866 B i SHA-256 `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`. To ten sam SHA co w EVAL_r3. Plik kończy się chunkiem IEND z CRC `ae426082`.
2. **Bajty bez zmian względem f2aa429: TAK.** Blob PNG `9d749ca` i SHA256SUMS `aba0237` są identyczne. Ustalenia z r2 nadal obowiązują: Lanczos daje 0 różnic, a skala wynosi ×1,149.
3. **Diff f2aa429 → origin: TAK.** Zmieniono tylko MANIFEST.json i .md. Zniknęły fałszywe PASS (`evaluator`, `final_control` oraz zdanie „niezależnie przyjęli”). Pole `review` zawiera r2 z werdyktem WAIT i linkami do 1a79a2b. Werdykty w podlinkowanych plikach to BLOCK w r1 i WAIT w r2, więc się zgadzają. JSON jest poprawny. `output_sha256` jest zgodne z PNG.
