# RAPORT G r3 — KLATKI-sc7-sc8-SEEDREAM-G (Operator)

**GOAL (dosłownie):** generator Seedream buduje zlecenia z sekcji G. Dla 19 klatek „od nowa” tworzy żądanie bez wadliwego obrazu GPT (tylko opis klatki i przyjęte referencje). Na koniec wykonuje się płatny pilot 3 klatek w Seedream 5.5 z limitem 0,30 USD.

**STATUS: gotowe do EVAL** (po decyzji A). B1, B2, N1, N2 wykonane, bez kosztów i sieci. Pilot czeka na ECHO-259.

## Poprawki
- **B1:** CAMERA K1 dosłownie z briefu w. 292. Rekwizyty pełne (drzwi, blat), wróciło też zdanie o pustych krzesłach. „Lowered” usunięte (G w. 305).
- **B2:** CAMERA K2 dosłownie z briefu w. 624. Drzwi stoją „in the wall opposite the blackboard”.
- **UJ9-16:** pełne zdania CAMERA i SHOT.
- **Usuwanie:** skrót zmienia tylko sformułowanie. Usunięte jest tylko to, co stoi dosłownie gdzie indziej:
  - w Avoid: paski, ramki i dymki, „extra hands/limbs”, „bowing”, zakaz tekstu;
  - w poprawkach G: „mouth closed” i „black flats” w UJ8-16 (w. 316 i 363).
  - Rysy twarzy i strój skrócone jak w r2 (EVAL N3).
- **N2:** „All mouths CLOSED, lips together” jest w opisie.
- Poprawki G stoją na początku promptu.
- **N1:** `ref_pochodne/M10_mirrored.png` = `ImageOps.mirror(M10_glowny)` (PNG, `--pochodne`).
  - Meta: źródło, SHA źródła i pliku, decyzja. Kontrola SHA w dry-runie.
  - Przypis: FC_GRAF_sc7_D2_BRIEF w. 39 i DEC w. 1730/1746 (korekta 2224a20).
  - Orientacji nie opisuję już słowami.

## Dopisek: decyzja A (DEC w. 1751)
- `LIMIT_SLOW` = 650 (przypis w kodzie i README). Pilot: UJ8-02 645, UJ8-16 549, UJ9-16 529 słów, wszystkie gotowe; 0,177 USD.
- Przy 650 słowach UJ8-17 (579) mieści się w limicie, więc test limitu przeszedł na UJ8-04 (746).
- JSON i PROMPTY_PILOT_G.md wygenerowane ponownie (zmiana `limit_slow` i `za_dlugi`; bez tego dry-run zgłasza nieaktualny JSON).

## Testy (`unshare -rn`, 43 × OK)
- Dry-run 32 wierszy G: rc 0, 0 błędów, 0 żądań.
- K1 i K2 dosłownie, drzwi UJ8-16, „All mouths CLOSED”, UJ8-21 z M10_mirrored.
- Piksele M10_mirrored to odbicie źródła, SHA się zgadza.
- 62 obrazy w 17 żądaniach, żaden nie jest obrazem GPT tej klatki.
- Kod 2: blokady, konflikt, brak pliku, limit (UJ8-04), ECHO-259 (także pilot 3 klatek).
- Atrapa:
  - awaria → kod 5 i wpis `blad`;
  - `--ponow` → 3 pliki, 0,177 USD;
  - nadpisanie, udany wpis, klatka spoza listy → kod 2.
- Macierz: DIFF = 0. Skan: polecenie (błąd) 0.
