# EVAL r2 — GRAF-API-014, eksport HD UJ8-10 (wersja f2aa429)

Evaluator niezależny, 2026-12-10. Źródło: `git fetch` + `git show f2aa429:` (tylko odczyt), Python `-I`, Pillow 13.0.0.

**WERDYKT: WAIT** (bajty obrazu poprawne, do usunięcia nieprawdziwe wpisy PASS w MANIFEST)

## Ocenione bajty

`E01_SC07_UJ8-10_start_1920x1080.png` @ f2aa429, 1 896 866 B:
**SHA-256 `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`**

## Wyniki

1. **Integralność: TAK.** 31 chunków, wszystkie CRC poprawne, ostatni IEND, brak bajtów po nim. PIL wczytuje cały obraz 1920×1080 RGB.
2. **Manifest: TAK.** `output_sha256` w MANIFEST.json i SHA256SUMS.txt = SHA pliku.
3. **Lanczos: TAK.** Oryginał `09e097d30c334c7af862d877b5a784ded6cb6c1d7628616afa8dcb2840d90c86` (1671×941 RGB) → LANCZOS 1920×1080: 0 różnych pikseli, max różnica 0. Skala ×1,149 / ×1,148 (≤ ×1,5). Bez kadrowania i zmiany treści.
4. **Wpisy PASS: NIE.** `evaluator` i `final_control` w MANIFEST nadal brzmią „PASS … independently reproduced / independent FC checked”. Żaden niezależny odbiór tego nie wydał: r1 EVAL i FC = BLOCK, r2 jeszcze trwa. Warunek r1 („usunąć z MANIFEST wpisy PASS”) nie został spełniony. Plik SHA256SUMS nie obejmuje .md — zgodnie z 695da97.
5. **Ogląd: TAK.** Cały kadr i powiększenia ×2 (szyja/kołnierz, lampa/biurko, tło): brak pasów, ucięć, przesunięć, szumu blokowego. Kadr pełny, zgodny z oryginałem.

## Warunek CLEAR

Usunąć z MANIFEST.json pola `evaluator`/`final_control` albo zastąpić je odwołaniem do faktycznych plików EVAL_r2.md i FC r2 (po ich wydaniu). Obraz nie wymaga zmian. Jeśli zmieni się tylko MANIFEST, SHA PNG zostaje ten sam i ten werdykt dotyczy tych samych bajtów.

## Po werdykcie: raport `.md` wykonawcy

`E01_SC07_UJ8-10_start_1920x1080.md` (bez zmian od r1) też twierdzi, że Ewaluator i FC „niezależnie przyjęli” bajty. Parametry są zgodne z moim pomiarem, ale wzmianka o PASS wymaga tej samej poprawki co MANIFEST. Werdykt bez zmian: **WAIT**.
