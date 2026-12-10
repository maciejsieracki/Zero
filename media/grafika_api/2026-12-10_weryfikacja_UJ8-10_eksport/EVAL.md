# EVAL — GRAF-API-014, eksport HD UJ8-10 (wersja c04f983)

Evaluator niezależny, 2026-12-10. Źródło: kopia gałęzi @ 58d25c0 (tylko odczyt). Punkt odniesienia: bajty, nie raporty `.md`.

**WERDYKT: BLOCK**

## Ocenione bajty

`E01_SC07_UJ8-10_start_1920x1080.png` (c04f983 = stan @ 58d25c0), 786 455 B:
**SHA-256 `03f557408da835f69e2ae3dc371e3ff5f4c35fc64af54760e0360184d59b8423`**

## Wyniki

1. **SHA ≠ manifest.** `MANIFEST.json` `output_sha256` i `SHA256SUMS.txt` = `eed8e95e…b474`. Plik ma `03f55740…8423`. NIE.
2. **Plik jest uszkodzony.** IHDR 1920×1080 RGB, ale PNG jest ucięty: ostatni IDAT ma 65 386 z 65 536 B, zła CRC, brak IEND. PIL: `image file is truncated`. Wymiary z nagłówka 1920×1080, skala ×1,149 / ×1,148 (≤ ×1,5) — ale obrazu nie da się poprawnie zdekodować.
3. **Porównanie z Lanczos.** Oryginał `09e097d3…0c86` (1671×941 RGB) → PIL 13.0.0 LANCZOS 1920×1080, zapis PNG = dokładnie `eed8e95e…b474` (1 896 866 B). Plik c04f983 to **pierwsze 786 455 B tego pliku** (41 %). Przy wymuszonym dekodowaniu: wiersze 0–478 identyczne, od 479 brak treści — różnych pikseli 1 153 920 z 2 073 600, max 255, średnia 39,70. Treść dolnych 56 % kadru nie istnieje.
4. **Kompletność paczki (695da97, K-52).** Oryginał ze ścieżką i SHA: TAK. Skala: wynika z transform (1671×941→1920×1080). Narzędzie/parametry: Pillow 13.0.0 LANCZOS, jeden resize, bez kadrowania: TAK. SHA pliku binarnego: podane, ale niezgodne z bajtami. Pola `evaluator`/`final_control` w MANIFEST wpisane przez wykonawcę jako „PASS” przed niezależną oceną — niedopuszczalne, nieprawdziwe dla tych bajtów.
5. **Dwie wersje.** 16bddfd: 786 445 B, SHA `ce0999a7…194c`; pierwsze 393 216 B zgodne z poprawnym plikiem, dalej śmieci (zła CRC IDAT nr 6, nieprawidłowy chunk `ha\x17\x88`). c04f983: 786 455 B — poprawny prefiks, ale nadal ucięty. Obie to uszkodzone transfery tego samego poprawnego pliku `eed8e95e…` (wygląda na przerwane/porcjowane wgranie); c04f983 nie naprawił problemu, tylko wydłużył poprawną część.

Przyjęcie oryginału: FC_KLATEK_sc7_sc8_P01_a.md — „UJ8-10 | CLEAR | PRZYJĘTA (statycznie)”; SHA w SHA256SUMS paczki 01 = `09e097d3…0c86`, jak §2 POPRAWKI.

## Uzasadnienie i warunek odblokowania

Eksport nie jest prawidłowym PNG i nie odpowiada manifestowi. Treść poprawnego eksportu jest znana i odtwarzalna (`eed8e95e…`), więc to wada dostarczenia, nie generowania. Odblokowanie: wgrać pełny plik 1 896 866 B z SHA `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`, sprawdzić `sha256sum` po commicie, usunąć z MANIFEST wpisy „PASS” Evaluatora/FC.

## Po werdykcie: raport `.md` wykonawcy

`E01_SC07_UJ8-10_start_1920x1080.md` podaje SHA `eed8e95e…`, Lanczos, „0 różnic” oraz „Ewaluator: PASS, Final Control: PASS”. Parametry zgadzają się z moją rekonstrukcją, ale opisują plik, którego w repo nie ma. Deklarowane PASS dotyczą innych bajtów niż opublikowane i nie zastępują tego odbioru. Werdykt bez zmian: **BLOCK**.
