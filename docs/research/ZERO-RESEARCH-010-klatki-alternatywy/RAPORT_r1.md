# RAPORT_r1: ZERO-RESEARCH-010-klatki-alternatywy

**STATUS:** READY_FOR_REVIEW

**DOMAIN:** research (obraz, klatki startowe)

**TEMAT:** ZERO-RESEARCH-010-klatki-alternatywy, runda 1, Operator, 2026-12-10

**GOAL (dosłownie):** Jedno zestawienie dla właściciela, które porównuje Seedream 5.5 z tańszymi usługami API i z modelami do uruchomienia lokalnie na karcie graficznej. Kryteria to te, które dziś decydują o odrzuceniu klatki. Zestawienie kończy rekomendacja i plan próby bez kosztów.

**ZMIANY:**
- `docs/research/ZERO-RESEARCH-010-klatki-alternatywy/zestawienie.md` (nowy):
  - część dla właściciela: odpowiedź „na Twoim sprzęcie: TAK, pod warunkiem 12 GB VRAM”, weryfikacja „zero kosztu”, ranking z oceną DA SIĘ/ODPADA, rekomendacja, test bez kosztów;
  - tabele: API, lokalne według progów VRAM, sekcja Qwen-Image-Edit GGUF, sterowanie, RTX 50;
  - przypisy i 37 źródeł.
- `RAPORT_r1.md` (ten plik).
- Uwzględnione uzupełnienia W1–W7: wiele referencji, API, komputer właściciela, RTX 5070 12 GB, MoE, Qwen GGUF, ranking.

**TESTY (kryteria końca):**
1. Ceny i licencje: każda ma źródło i datę. Rząd 4–5 oraz odczyty pośrednie oznaczone NIEPOTW. PRAWDA.
2. API: 9 usług (Recraft z „brak danych”). Lokalne: 10 opcji, 3 spełniają W1. Wszystkie 8 punktów wypełnione albo „brak danych”. PRAWDA.
3. Koszt paczki 162 obrazów dla każdej opcji, m.in.:
   - Seedream 5.5: 8,42–10,85 USD;
   - lokalnie: prąd ok. 2–4 zł.
   PRAWDA.
4. Rekomendacja: 2 argumenty za, 2 przeciw, co łatwo i co trudno zmienić. PRAWDA.
5. Płatne wywołania: 0. PRAWDA.
6. Część dla właściciela zwykłym językiem, nazwy techniczne w przypisach. Raport poniżej 400 słów. PRAWDA.

**Wynik merytoryczny:**
- Rekomendacja: FLUX 3 Image Klein lokalnie (do 10 referencji, mieści się w 12 GB, licencja komercyjna dla przychodu poniżej 5 mln USD). Seedream 5.5 zostaje jako zapas.
- Twierdzenie właściciela o zerowym koszcie jest prawie prawdziwe: płaci się prąd i czas, a oszczędność na paczce wynosi ok. 30–40 zł.
- Odpadają: Qwen-Image-2.1 (licencja badawcza), H3-Image i Hunyuan (wyłączona UE), FLUX.2 dev (licencja niekomercyjna).

**BLOKADY:**
- Hosty zablokowane w sieci sesji: bfl.ai, docs.bfl.ai, huggingface.co, runpod.io, docs.comfy.org, comfy.org, artificialanalysis.ai, docs.modelstudio. Dane z nich pochodzą z odczytu pośredniego (NIEPOTW. (P)).
- Brak danych:
  - czas klatki na RTX 5070;
  - jakość anime;
  - czy Remote Control zadziała z sesji w chmurze;
  - pozycja Seedream 5.5 w rankingu.

**NASTĘPNY KROK:**
- Evaluator: weryfikacja.
- Potem bezpłatna próba u właściciela: klatka UJ8-01 (pokój K1 i postacie) w FLUX 3 Klein i w Qwen-Image-Edit-2511, ocena według kryteriów FAIL.

**DEPLOY:** nie dotyczy.

**PUSH:** NIE WYKONANO
