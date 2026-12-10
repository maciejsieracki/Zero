# RAPORT REF-sc7-sc8-GENERACJA r1 (Operator)

**GOAL (dosłownie):** powstają warianty referencji P1–P4 (laboratorium K1, K2, K4 oraz tablica w stanie B), po 3 na pozycję, w Seedream 5.5 przyjętym narzędziem `narzedzia/zero_gen obraz`. Do tego 5 klatek wyciągniętych z przyjętego wideo sc. 2 zgodnie z inwentarzem §4b. Każdy wariant ma SHA i opis pochodzenia.

**STATUS: gotowe do EVAL.** Kryterium: 12 wariantów + 5 klatek, każdy plik z SHA i meta. Koszt 0,612 USD (limit 0,70), łącznie 0,883 USD (limit 7). DIFF RAZEM = 0, polecenie (błąd) 0. Jakości wyników nie oceniam.

## Klatki z wideo sc. 2 (0 USD), `postacie/`
- Źródło: `E01_SCENA03_…_sroda_v2.mp4`, SHA `3edadcd4…e3548`. Polecenie: ffmpeg, `-ss` po `-i`, PNG 854×480, bez skalowania.
- Pliki (czas, SHA): `TOMEK_35_sc2_A_5s` (5,0 s, `7cb7b3b8…`), `TOMEK_35_sc2_B_12s` (12,0 s, `808be8d0…`), `TOMEK_35_sc2_F_29s` (29,0 s, `0e174a32…`), `MARTA_38_sc2_H_37s` (37,0 s, `694819fb…`), `MARTA_TOMEK_sc2_I_43s` (43,0 s, `4676eb3a…`).
- Każda ma `.meta.json`: źródło, czas, SHA wideo i klatki, odbiór DEC w. 129.

## Referencje Seedream 5.5, `miejsca/` (bez nadpisań)
| Pozycja | Pliki | Wejścia | USD (szacunek górny) |
|---|---|---|---|
| P1 K1 | `M09_UW_LABORATORIUM_TABLICA_K1_v1…v3` | M09 glowny, widok_S | 3 × 0,051 |
| P2 K2 | `…_K2_v1…v3` | M09, widok_S, UJ8-10 | 3 × 0,059 |
| P3 K4 | `…_K4_v1…v3` | M09, widok_S | 3 × 0,051 |
| P4 tablica B | `M09_UW_LABORATORIUM_tablica_B_v1…v3` | M09 glowny | 3 × 0,043 |

- Dry-run przed wywołaniem: 0,432–0,612 USD. Przebieg: `--execute --budget-usd 0.70`, `max_retries 0`, klucz `proxy-injected`. Wynik: 12 OK, 0 błędów, 0 ponowień.
- Meta każdego wariantu: pełny `prompt_en`, wejścia ze ścieżką i SHA, model, koszt, data, źródła opisu (plik:wiersz) oraz stan TYMCZASOWA (ECHO-261).
- Prompty powstały z KP2 w. 158–177 i 218–222, BR w. 120–125, ST (G) w. 305–317 i DEC w. 1224–1231. Prefiks stylu pochodzi z promptu M09 glowny (R02).
- Wpisy dopisane do `REJESTR_WYDATKOW_SEEDREAM.json` (12) i do logu `zero_gen.log.jsonl`.

## Do wiadomości Evaluatora
- **Pochodna wejściowa:** `M09_UW_LABORATORIUM_TABLICA_K2_wejscie_UJ8-10.jpg` (`c01abe43…`). To konwersja przyjętego PNG UJ8-10 (`eed8e95e…`, FC_r3 w. 5) do JPEG q95, bez skalowania. Narzędzie przyjmuje jako wejście tylko JPEG w `media/referencje`. Plik ma własną meta i nie jest wariantem.
- **UJ8-10 pokazuje Marka.** Prompt K2 każe brać z tego obrazu tylko proporcje okien i filara, bez postaci.
- **Opisy CAMERA K1/K2:** brief zawiera dosłowne opisy (w. 292 i 624, RAPORT_G_r3). Nie użyłem ich, bo §4 ich nie wskazuje. Prompty opierają się na KP2 i G.
