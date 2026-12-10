# FC r2 — GRAF-API-014, eksport HD UJ8-10 (wersja f2aa429)

Final Control niezależny, 2026-12-10. Źródło: `git fetch` + `git show f2aa429:` (tylko odczyt), `python3 -I`, Pillow 13.0.0. Na origin (712f04a) PNG i MANIFEST są bez zmian względem f2aa429.

**WERDYKT FC: WAIT (procesowy) — potwierdzam EVAL_r2.**

## Ocenione bajty

1 896 866 B, **SHA-256 `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`**. To ten sam SHA co w EVAL_r2, MANIFEST.json i SHA256SUMS.txt.

## Sprawdzenia

1. **PNG: TAK.** 31 chunków, 0 złych CRC, IEND na końcu pliku. Obraz 1920×1080 RGB wczytuje się w całości.
2. **Lanczos: TAK.** Oryginał `09e097d30c334c7af862d877b5a784ded6cb6c1d7628616afa8dcb2840d90c86` (ten sam w 6baafee i f2aa429; 1671×941) → LANCZOS 1920×1080: 0 różnych pikseli, a ponowny zapis daje identyczny SHA. Skala ×1,149 / ×1,148, czyli ≤ ×1,5.
3. **Paczka wg K-52/695da97.** Ma oryginał, SHA, transformację i SHA eksportu. SHA256SUMS obejmuje tylko plik binarny, co jest poprawne. Kompletność: TAK.
4. **Fałszywe wpisy PASS.** Fałszywe są `evaluator` („independently reproduced”) i `final_control` („independent FC checked”) w MANIFEST.json oraz zdanie w .md „Ewaluator i Final Control niezależnie przyjęli”. W rzeczywistości r1 EVAL i FC wydały BLOCK, a r2 nie było jeszcze przy commicie. Wpisy powstały dla zniszczonych bajtów (16bddfd/c04f983). Paczka jest kompletna, ale **nieprawdziwa**: deklaruje odbiór, którego nie było, a odbiorca (Wideo) może się na nim oprzeć. To nie jest uwaga formalna, przy której wolno dać CLEAR (B-242). Warunek r1 nie został spełniony. Obraz jest poprawny.

## Następny krok dla wykonawcy

1. PNG zostawić bez zmian.
2. W MANIFEST.json usunąć pola `evaluator` i `final_control` albo zastąpić je odwołaniem do EVAL_r2.md i FC_r2.md (WAIT). Poprawić zdanie o PASS w .md.
3. Zrobić zwykły commit. Sprawdzić, że SHA PNG = `eed8e95e…b474`.
4. Zgłosić r3. Do sprawdzenia są tylko MANIFEST i .md przy tym samym SHA.
