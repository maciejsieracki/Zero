# Zlecenie: REF-sc7-sc8-GENERACJA (zakres 1)

- **Wyzwalacz:** ECHO-259 i ECHO-261 (właściciel, 2026-12-10). Odblokowanie: FC inwentarza fd4be48.
- **GOAL:** powstają warianty referencji P1–P4 (laboratorium K1, K2, K4 oraz tablica w stanie B), po 3 na pozycję, w Seedream 5.5 przyjętym narzędziem `narzedzia/zero_gen obraz`. Do tego 5 klatek wyciągniętych z przyjętego wideo sc. 2 zgodnie z inwentarzem §4b. Każdy wariant ma SHA i opis pochodzenia.
- **Allowlista:** `media/referencje/miejsca/` (nowe pliki `M09_*_K1_*`, `_K2_`, `_K4_`, `_tablica_B_*` wraz z meta), `media/referencje/postacie/` (5 klatek z §4b wraz z meta), `media/referencje/RAPORT_REF_GENERACJA_r1.md`, rejestr wydatków narzędzia zero_gen. Nic nie nadpisywać.
- **Źródła opisu:** inwentarz §4 (pliki i wiersze), karta KP2, sekcja G, brief. Wejściami są wyłącznie przyjęte obrazy z inwentarza.
- **Reguła przeciw samooszukiwaniu:**
  - Zakaz dopisywania wyglądu spoza źródeł.
  - Zakaz obrazów GPT z klatek sc. 7–8 jako wejścia.
  - Zakaz ponawiania płatnego wywołania bez zapisu powodu.
  - Zakaz oceniania własnych wyników. Ocenę robią osobni Evaluatorzy.
- **Kryterium binarne:** istnieje 12 wariantów (P1–P4 × 3) i 5 klatek z wideo, każdy z SHA i meta. Koszt ≤ 0,70 USD, łącznie ≤ 7 USD. Macierz DIFF = 0, skan błąd = 0. PRAWDA/FAŁSZ.
- **Procedura naprawcza:** błąd API kończy się raportem INFRA. Przekroczenie kosztu zatrzymuje pracę.
- **Dalej:** Evaluator na każdą pozycję P1–P4 (wybór najlepszego wariantu albo FAIL) i jeden na klatki z wideo. Potem FC. Referencje są TYMCZASOWE do zatwierdzenia przez właściciela (ECHO-261).

## Runda 2 — tylko węzeł P1 (K1)
- **Wyzwalacz:** powrót po FAIL, runda 2/3 tematu. Evaluatorzy r1: P1 FAIL (EVAL_REF_P1_K1_r1.md); P2 v2, P3 v3, P4 v3, klatki sc. 2 — PASS-WITH-NOTES (nie wracają).
- **Zakres:** 3 nowe warianty P1: `M09_UW_LABORATORIUM_TABLICA_K1_r2_v1/v2/v3.jpg` + meta, raport `media/referencje/RAPORT_REF_GENERACJA_r2.md`, rejestry wydatków (dopisanie). Pliki r1 zostają nietknięte.
- **Poprawka (z EVAL P1):** usunąć widok_S z wejść, drzwi opisać słowami; kadr opisać pasami (lewa ⅓ ściana z drzwiami blisko kamery, środek długi blat do narożnika z tablicą, prawa krawędź tablica; okien nie widać); na tablicy biało-żółty schemat z glowny bez liter (usunąć sprzeczny zakaz „writing on boards”); dwa krzesła ok. 1,5 m od tablicy, siedziskami do niej. Każdą cechę oprzeć na ST w. 305–317 / KP2 (plik:wiersz w meta).
- **Budżet:** ≤ 0,20 USD w tej rundzie (limit tematu podniesiony z 0,70 do 0,85 przez orkiestratora w ramach ECHO-254, łącznie ≤ 7 USD).
- **Reguła przeciw samooszukiwaniu:** jak w r1; dodatkowo zakaz sprzecznych instrukcji w prompcie — przed wywołaniem wypisać w raporcie każdą parę instrukcji, która mogłaby się wykluczać, i rozstrzygnięcie.
- **Kryterium binarne:** 3 warianty K1 r2 z SHA i meta; koszt rundy ≤ 0,20 USD; macierz DIFF = 0, skan błąd = 0.
