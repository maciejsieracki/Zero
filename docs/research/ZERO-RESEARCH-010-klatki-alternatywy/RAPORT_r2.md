# RAPORT_r2: ZERO-RESEARCH-010-klatki-alternatywy

**STATUS:** READY_FOR_REVIEW

**DOMAIN:** research (obraz, klatki startowe)

**TEMAT:** ZERO-RESEARCH-010-klatki-alternatywy, runda 2, Operator, 2026-12-10. Poprawki według EVAL_r1 (N1–N6) i dodatek W8 (ECHO-254).

**GOAL (dosłownie):** Jedno zestawienie dla właściciela, które porównuje Seedream 5.5 z tańszymi usługami API i z modelami do uruchomienia lokalnie na karcie graficznej. Kryteria to te, które dziś decydują o odrzuceniu klatki. Zestawienie kończy rekomendacja i plan próby bez kosztów.

**ZMIANY (tylko `zestawienie.md` i ten raport):**
- **N1.** Model opisów FLUX 3 Klein: VLM 9 mld (Qwen3.5-9B), Apache 2.0, wymagany przez README [B].
  - README pozwala, żeby opis napisał zewnętrzny VLM według promptów producenta (`pup_prompts_external_vlm.json`, klucz `i2i`) [B]. Ten VLM może być Claude.
  - Werdykt „TAK, 12 GB” ma teraz ten warunek.
  - Droga alternatywna, czyli model opisów kolejno z odciążeniem do RAM: niepotwierdzona.
  - Węzła modelu opisów w rdzeniu ComfyUI nie znaleziono [B].
  - Szczyt kodu referencyjnego bez modelu opisów: 25–31 GB na B200 [B]. Opisany jako kod bez zarządzania pamięcią ComfyUI.
  - Plan testu ma krok 2a (opis pisze Claude) i pomiar szczytu VRAM i RAM.
- **N2.** Próg 5 mln USD oznaczony jako niepotwierdzony. Dodany krok 0 testu: przeczytać LICENSE.md.
- **N3.** FLUX.2 dev: obrazy wynikowe komercyjnie tak, model komercyjnie nie.
- **N4.** Ranking oznaczony jako niepotwierdzony, odczyt pośredni z 2026-12-10.
- **N5.** Paczka liczona z czasu klatki: 1,5–4 h, prąd 1–2 zł. Z lokalnym modelem opisów: 4–12 h, do ok. 5 zł.
- **N6.** Warunki BytePlus:
  - „does not claim ownership” (warunki wideo);
  - w innym dokumencie klauzula „written permission”;
  - Playground tylko niekomercyjnie.
  Wszystko z odczytu pośredniego. Przed publikacją trzeba przeczytać Service Specific Terms.
- **W8.** Nowa sekcja 2.6 „Alternatywy API dla Seedream”: 9 pozycji z co najmniej 4 referencjami, a także cena, licencja, host i nagłówek oraz ocena geometrii (wszystko niepotwierdzone). Rekomendacje:
  - Nano Banana 3, 2K;
  - FLUX 3 Image Klein przez API.

**TESTY:**
- Kryteria 1–6 nadal spełnione.
- Nowe ceny i licencje mają źródło S38–S42 i oznaczenie pewności.
- Płatne wywołania: 0.
- Inne części bez zmian, poza zdaniem w rankingu przy FLUX 3 Klein (warunek N1).

**BLOKADY:**
- Treść warunków BytePlus (strony JS), LICENSE.md Kommunity (huggingface.co), bfl.ai i fal.ai: odczyt tylko pośredni.
- Czas na RTX 5070 nadal niepotwierdzony.

**NASTĘPNY KROK:**
- Evaluator.
- Potem dwie próby:
  - bezpłatna lokalna: UJ8-01, opis pisze Claude;
  - opcjonalna płatna przez API, po zgodzie na kwotę poniżej 0,25 USD: Nano Banana 3 i FLUX 3 Klein wobec Seedream na tej samej klatce.

**DEPLOY:** nie dotyczy.

**PUSH:** NIE WYKONANO
