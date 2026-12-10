# EVAL_d — GRAF-API-012, węzeł d: kompletność paczki eksportów HD UJ8-22, UJ8-26, UJ8-30 (runda 1)

- **Rola:** Evaluator niezależny. **Podstawa:** kopia gałęzi produkcyjnej `src7` (tylko odczyt), `python3 -I`, PIL 13.0.0.
- **Źródła:** ZLECENIE.md, EVAL_b i FC GRAF-API-006, DECYZJE (noty 695da97 i 581464d, nota przyjęcia GRAF-API-006), paczka `eksporty_hd_paczka_01/`, oryginały w `paczka_01_21_do_weryfikacji/`.

## 1. SHA-256 (policzone samodzielnie)

- `sha256sum -c SHA256SUMS.txt`: 7/7 OK (3 PNG, 3 .md, manifest).
- SHA PNG = pole `sha256` w manifeście: TAK dla wszystkich 3. Bajty = `bytes`: TAK.
- SHA oryginałów = `original_sha256` w manifeście = SHA256SUMS paczki 01: TAK (`d02a1c8a…1787`, `b3174100…c0e7`, `8cedc9c9…3ce6`).
- Sam plik SHA256SUMS.txt nie ma sumy, ale z natury nie może zawierać własnej. Nie traktuję tego jako braku.

## 2. Czy PNG się zmieniły

- Commit ab355d7 zmienia tylko `MANIFEST_EKSPORTY_HD_P01.json` i `SHA256SUMS.txt`. PNG i .md są nietknięte.
- SHA PNG są identyczne z ocenionymi w GRAF-API-006 (`a6eba878…1470`, `a4c39a0c…630b`, `4e9895fa…f920`).
- Kontrolnie powtórzyłem Lanczos 1672×941→1920×1080 z oryginału: dla wszystkich 3 różnica ma bbox `None` i max 0 (0 różnych px). Werdykt obrazowy CLEAR z GRAF-API-006 pozostaje ważny bez nowej oceny obrazu.

## 3. Elementy paczki według 695da97

| Element | Stan w manifeście | Ocena |
|---|---|---|
| Plik natywny | `original` (ścieżka do przyjętej klatki P01) + `original_sha256` | TAK |
| Maski i łaty | brak, bo nie było retuszu (0 px różnicy) | n/d |
| Prompt i negatyw | brak, bo to tylko eksport bez generacji | n/d |
| Parametry | `export_transform`: źródło 1672×941, cel 1920×1080, `crop: null`, `pad: null`, Lanczos, RGB | TAK |
| Narzędzie | `tool`: „Pillow 13.0.0 (Image.Resampling.LANCZOS)” (zgodne z moim odtworzeniem w 13.0.0) | TAK |
| Skala eksportu | `scale.x` 1,14833, `scale.y` 1,14772 (= 1920/1672, 1080/941, sprawdzone) | TAK |
| SHA-256 każdego pliku | SHA256SUMS: PNG, .md, manifest | TAK |

- Próg 581464d: ×1,148 ≤ ×1,5, a źródłem jest cała klatka, nie wycinek. TAK.
- Uwaga drobna (bez wpływu na werdykt): raporty `.md` nadal nie podają skali liczbowo. Wystarcza jednak manifest, czyli część paczki, której wymagał FIX z FC GRAF-API-006.

## 4. Werdykt

| Eksport | Obraz | Paczka (695da97) | **Werdykt** |
|---|---|---|---|
| UJ8-22 | CLEAR (PNG bez zmian, 0 px) | kompletna | **CLEAR** |
| UJ8-26 | CLEAR | kompletna | **CLEAR** |
| UJ8-30 | CLEAR | kompletna | **CLEAR** |

- WAIT procesowy z GRAF-API-006 jest zamknięty: FIX wymagał skali i wymiarów eksportu, a manifest dodał też wersję narzędzia i pełne SHA256SUMS.
- Nowe błędy do rejestru: brak.

DEPLOY/PUSH: NIE WYKONANO (bez commita, bez płatnego API).
