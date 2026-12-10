# EVAL_b — GRAF-API-006, węzeł b: eksporty HD UJ8-22, UJ8-26, UJ8-30 (runda 1)

- **Rola:** Evaluator niezależny (adwokat diabła). **Podstawa:** kopia `claude/friendly-franklin-mn4e88` @ 8a9fcf2 (tylko odczyt), PIL 13.0.0, `python3 -I`.
- **Źródła:** ZLECENIE.md, ORKIESTRACJA §2/§4, INSTRUKCJA_WERYFIKACJI_ZDJEC §3 A (V-01…V-04), §6–§9, CHECKLISTY „Dowód dla klatki (ECHO-215)”, K-49, K-52, REJESTR B-241/B-242, POPRAWKI_PACZKA_01 §0.3 i §2, DECYZJE (próg ×1,5 — 581464d; lista elementów paczki — 695da97).
- **Przyjęcie oryginałów:** FC_KLATEK_sc7_sc8_P01_b (UJ8-22 PRZYJĘTA) i _c (UJ8-26, UJ8-30 PRZYJĘTE). SHA oryginałów = `SHA256SUMS.txt` paczki 01 = `original_sha256` w manifeście.
- **Kolejność pracy:** pomiary i obraz → werdykt obrazowy zapisany → dopiero potem raporty `.md` wykonawcy (sekcja 4).

## 1. Pomiary (własne)

| Pomiar | UJ8-22 | UJ8-26 | UJ8-30 |
|---|---|---|---|
| SHA-256 eksportu = manifest | TAK `a6eba878…1470` | TAK `a4c39a0c…630b` | TAK `4e9895fa…f920` |
| Bajty = manifest | 2 187 424 TAK | 1 930 128 TAK | 2 280 764 TAK |
| Eksport: wymiary, tryb | 1920×1080 RGB, bez alfy | 1920×1080 RGB | 1920×1080 RGB |
| Oryginał: SHA, wymiary | `d02a1c8a…1787`, 1672×941 RGB | `b3174100…c0e7`, 1672×941 | `8cedc9c9…3ce6`, 1672×941 |
| Skala (bok eksportu / bok źródła) | ×1,1483 (szer.) / ×1,1477 (wys.) | jw. | jw. |
| Własny Lanczos 1672×941→1920×1080 vs eksport | **0 różnych px, max 0, średnia 0** | **0 / 0 / 0** | **0 / 0 / 0** |
| Kontrola: BICUBIC / BILINEAR vs eksport | 30,3% px, max 14 / 41,3%, max 34 | 20,0% / 27,5% | 34,5% / 47,3% |
| Średnie RGB oryginał = eksport | 148,68/105,65/68,51 = | 155,56/112,95/81,27 = | 148,14/109,45/73,64 = |
| Wariancja laplasjanu eksport / własny Lanczos | 129,97 = 129,97 | 111,97 = 111,97 | 153,05 = 153,05 |
| Wskaźnik K-49 („÷1,5 i wróć”) eksportu | 0,788 | 0,558 | 0,896 |
| Krawędzie 3 px: std (pas = ~0) | 35–59 | 41–51 | 35–55 |

Wnioski techniczne:
- **Czysty resize.** Eksport jest bit w bit równy jednemu pełnoklatkowemu przeskalowaniu PIL Lanczos całego oryginału. Inne filtry dają wyraźne różnice, więc zgodność nie jest przypadkowa. Nie ma kadrowania (pełny prostokąt [0,0,1672,941) → [0,0,1920,1080)), pasów, ostrzenia (laplasjan identyczny), odszumiania ani zmiany kolorów (średnie identyczne do 0,01). Deklarację „pixel-identical” sprawdziłem sam: jest prawdziwa.
- **Skala ×1,148 ≤ ×1,5** (581464d, K-49). To nie jest cyfrowe zbliżenie wycinka (B-241), bo źródłem jest cała klatka. Wskaźnik K-49 0,56–0,90 jest ≥ ok. 0,5, zgodny z łagodnym skalowaniem. Klatki P02 z ×1,667–×2 miały 0,29–0,39.
- **Proporcje.** Oryginał ma 1,77683, a 16:9 to 1,77778 (−0,053%). Rozwiązanie: niejednorodna skala (×1,14833 / ×1,14772), czyli rozciągnięcie w poziomie o 0,053% (ok. 1 px), bez kadrowania i pasów. POPRAWKI §0.3 dopuszcza to wprost („aspect change below 0.1 % … accepted”). Na zbliżeniach twarzy i okrągłych pokrywek nie widać rozciągnięcia (V-01 TAK).

## 2. Obraz (Read + powiększenia)

Pełne eksporty obejrzałem narzędziem Read. Zestawienia oryginał | eksport (NEAREST ×2–×3) są w `/tmp/claude-0/s/401935945138/scratchpad/eval_d2b/`: twarze, dłoń z łyżką, krawędzie i rogi, plakietki lodówki, plus mapy różnic ×20 (całe czarne).
- **UJ8-22:** Vera przy kuchni, łyżka w prawej dłoni anatomicznie, 1 garnek, pokrywka na blacie, czajnik, kolejność lodówka → makatka → obraz → krzesełko. Treść jest identyczna z oryginałem. Krawędź czajnika i linie blatu nie mają halo ani schodków.
- **UJ8-26:** zbliżenie Very, łyżka uniesiona w prawej dłoni, usta zamknięte. Rzęsy i kontury nie mają ringingu widocznego w ×2. Plakietki są bez znaków, tak jak w oryginale.
- **UJ8-30:** łyżka opuszczona przy biodrze w prawej dłoni, lewa wolna, 1 garnek i czajnik, pokrywka na blacie, puste krzesełko. Palce i łyżka mają tę samą liczbę i kształt co w oryginale.
- **Artefakty:** tylko lekkie zmiękczenie ×1,15; brak widocznego ringingu, halo i śladów ostrzenia.
- Treści (postacie, geografia, ciągłość) nie oceniam ponownie: eksport jest bit w bit pochodną klatek przyjętych przez FC P01. Uwagi FC P01 (np. ciągłość z UJ8-21) dotyczą oryginału.

## 3. Werdykt obrazowy (zapisany przed lekturą raportów .md)

| Eksport | V-01 | V-02 | V-03/V-04 (brak zmian treści) | K-49 | Werdykt obrazowy |
|---|---|---|---|---|---|
| UJ8-22 | TAK | TAK | TAK (0 px różnicy) | TAK ×1,148 | **CLEAR** (obraz) |
| UJ8-26 | TAK | TAK | TAK | TAK | **CLEAR** (obraz) |
| UJ8-30 | TAK | TAK | TAK | TAK | **CLEAR** (obraz) |

Uwagi bez numeru rejestru: brak. Żadna pozycja B-/K- nie jest widoczna na obrazie (K-50).

Kompletność paczki (695da97, K-52), stan z manifestu przed lekturą .md: plik natywny = przyjęty oryginał P01 ze ścieżką i SHA, TAK. Maski i łaty: n/d (0 px różnicy). Prompt i negatyw: n/d (eksport only). Parametry: Lanczos, RGB, rozmiary, „no crop”, ale **bez wersji narzędzia**. Skala: tylko pośrednio, **bez wartości**. SHA-256: PNG TAK, ale manifest i .md **bez SHA**.

## 4. Raporty .md wykonawcy (czytane po zapisie §3) i werdykt końcowy

Trzy raporty `.md` potwierdzają SHA, bajty, filtr i „zero różnic” (zgodne z moim pomiarem). Nie dodają jednak liczbowej skali, wersji narzędzia ani SHA plików `.md` i manifestu. Odnotowany `blob` gita nie zastępuje SHA-256.

| Eksport | Obraz | Paczka (695da97 / K-52) | **Werdykt** |
|---|---|---|---|
| UJ8-22 | CLEAR | skala bez wartości, parametry bez wersji narzędzia, SHA bez manifestu i .md | **WAIT procesowy** |
| UJ8-26 | CLEAR | jw. | **WAIT procesowy** |
| UJ8-30 | CLEAR | jw. | **WAIT procesowy** |

- Adwokat diabła: transformację można odtworzyć bit w bit z samych rozmiarów i filtra, więc braki są formalne i **nie** dotyczą obrazu. Nota 695da97 wymienia jednak „skalę eksportu” jako osobny element, a ECHO-215 pkt 1 wymaga „wersji narzędzia”. Brak elementu oznacza WAIT, nie CLEAR. Ostatnie słowo należy do FC/orkiestratora: jeśli uzna rozmiary 1672×941 → 1920×1080 za zapis skali, werdykt dla wszystkich trzech eksportów zmienia się na CLEAR bez nowej oceny obrazu.
- **Uzupełnienie zamykające WAIT (bez zmiany PNG):** w każdej pozycji manifestu dopisać `scale` (np. `1.1483 × 1.1477`, ≤ ×1,5), `width/height` eksportu = 1920×1080, `tool` (np. Pillow i wersja) oraz dodać `SHA256SUMS.txt` dla katalogu (PNG, .md, manifest). Nowe bajty PNG wymagałyby nowej oceny. Uzupełnienie samych metadanych jej nie wymaga.
- Nowe błędy do rejestru: brak. Uwaga procesowa: szablon manifestu eksportów nie ma pól „scale” i „tool”.

DEPLOY/PUSH: NIE WYKONANO (bez commita, bez płatnego API).
