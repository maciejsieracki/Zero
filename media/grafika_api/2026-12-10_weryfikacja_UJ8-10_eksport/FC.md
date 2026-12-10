# FC — GRAF-API-014, eksport HD UJ8-10 (wersja c04f983)

Final Control niezależny, 2026-12-10. Źródło: `git fetch` + `git show` (tylko odczyt), Python `-I`, Pillow 13.0.0. Gałąź jest już na 30e065c; plik PNG bez zmian od c04f983.

**WERDYKT FC: BLOCK — potwierdzam EVAL.**

## Ocenione bajty (c04f983 = origin @ 30e065c)

786 455 B, **SHA-256 `03f557408da835f69e2ae3dc371e3ff5f4c35fc64af54760e0360184d59b8423`** — zgodne z EVAL.

## Sprawdzenia

1. **Integralność.**
   - 16bddfd: 786 445 B, SHA `ce0999a73268cc041d701d01ce52866045c54042f22b2aa18cf6d7b4fb48194c`. Brak IEND, 7. chunk IDAT ma złą CRC, PIL: `broken PNG file (chunk b'ha\x17\x88')`. Zgodny prefiks 393 216 B, pierwszy błędny wiersz: 243.
   - c04f983: brak IEND, ostatni IDAT ma 65 386 z 65 536 B i złą CRC, PIL: `image file is truncated`. Wiersze 0–478 poprawne, od wiersza 479 brak danych (601 z 1080 wierszy).
2. **Manifest a Lanczos.** Oryginał `09e097d30c334c7af862d877b5a784ded6cb6c1d7628616afa8dcb2840d90c86` (1671×941 RGB) → LANCZOS 1920×1080 → PNG 1 896 866 B, SHA `eed8e95ee368bf5ce1e93d4d1c1f303346ae299a811557bdd977b7ca62e5b474`. Ten SHA jest identyczny z MANIFEST.json i SHA256SUMS.txt. Plik c04f983 to dokładnie pierwsze 786 455 B tego pliku. Wniosek: lokalny eksport był poprawny, a do repo trafił ucięty transfer.
3. **Werdykt.** BLOCK, a nie WAIT. Ocenie podlegają opublikowane bajty, a te nie są prawidłowym PNG i nie zgadzają się z manifestem. Do tego MANIFEST zawiera wpisy `evaluator`/`final_control` „PASS”, których żaden niezależny odbiór nie wydał. WAIT procesowy oznaczałby brak danych do oceny, a tutaj dane są i są wadliwe. Przyczyna jest łatwa do usunięcia, ale werdykt dotyczy tych bajtów.

## Następny krok dla wykonawcy

1. Wygenerować PNG na nowo w checkoutcie (Lanczos z oryginału, Pillow 13.0.0) i zrobić zwykły `git add` + commit. Nie wgrywać pliku porcjami przez API.
2. Po commicie sprawdzić, że `git show HEAD:<ścieżka> | sha256sum` daje `eed8e95e…b474` przy 1 896 866 B.
3. Usunąć z MANIFEST.json pola PASS Evaluatora/FC.
4. Zgłosić rundę 2 do nowego EVAL/FC.
