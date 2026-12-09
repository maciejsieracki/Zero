# Kontrola wstępna — E01_SC07_UJ8-01_start

- **FILE:** `E01_SC07_UJ8-01_start.png`
- **SHOT:** Blok 1, UJ8-01 START, kamera K3, statyczny insert tablicy
- **VERDICT / REVIEW STAGE:** `INITIAL_QA_PASS` — Dot / pojedyncza klatka statyczna.
- **HANDOFF / ACCEPTANCE:** **PRZEKAZANE DO CLAUDE — NIEZAAKCEPTOWANE.**
- **COUNTS:** 0 osób; 0 dłoni; 1 zielona tablica; 1 biała i 1 żółta kreda.
- **VERSION CHECKED:** A, drewniana rama r1; 1920 × 1080; SHA-256 `25cb2ef54f00cb9ca14975fb80560256c95539ba7bc1fc34fff704256fa200f4`.
- **INPUTS / CONTINUITY:** M09 główny, M09 N jako potwierdzenie materiału oraz baza B1. Stan A, bez znaków wprowadzanych w UJ8-02. Brief blob `d199bf3a1de7e3c67f731752d766a0bae14ade08`; [instrukcja kontroli](https://github.com/maciejsieracki/Zero/blob/60ba4b4d45b833f5b4d29937eb20ebb377b66a08/media/grafika_brief/INSTRUKCJA_WERYFIKACJI_ZDJEC.md).

## Findings — dowody wstępne
- F1: V-01 / format: odczytano pełne PNG 1920 × 1080; kanał alfa nie wprowadza przezroczystej ramki.
- F2: V-04 / K-31: wcześniejsza kontrola dokładnych bajtów: 123 797 zmian RGB w masce ramy i półki, zero poza maską, zero w obszarze obu kred. Nie naruszono pola schematu.
- F3: V-25 / V-44: dwie kredy leżą na półce; schemat abstrakcyjny, bez czytelnych liter i bez zmiany A→B. Ciepłe światło z lewej.

- **N/A:** Kontrola twarzy, ust, dłoni i ukłonów: brak postaci. Drzwi i okna poza insertem.
- **NOTES:** Nie zalicza UJ8-02 ani późniejszego przejścia A→B.
- **FIX:** Brak zlecenia poprawki w tej wersji w zakresie wstępnym. Dalszy niezależny Ewaluator i odrębny Final Control Claude sprawdzają dokładnie te bajty.
- **RUN:** 2. oceniona wersja tego wariantu (wersja z szarą ramą → drewniana r1).
- **AUTHOR'S COMMENT MISSED:** Nie przypisujemy temu plikowi wyniku dla klipu ani niezależnej akceptacji Claude.
