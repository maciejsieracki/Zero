# RAPORT — PORZADKI-sc7-sc8-05, runda 5 (Operator)

**GOAL:** każda sekcja §3 paczki 01 oraz tabele §0.1 i §1 podają przebieg i nazwę pliku wyniku zgodne ze STATUS_WERYFIKACJI_2026-12-10 i ze stanem plików w repo, a żadne pole (h) nie wskazuje istniejącego pliku jako nowego wyniku.

**Podstawa:** EVAL 3aefdca (FAIL F1), nota r5 w `autobot/DECYZJE.md`.

**STATUS:** DONE.

## F1: współrzędne §3.4 (UJ8-12)
- **Rozmiary sprawdzone w PIL:** `v3_native` ma 1672×941, eksport `v3` ma 1920×1080. Współczynniki: x 0,87083, y 0,87130.
- **Przeliczenie własne** (natywne, w nawiasie HD z FIX FC 008 §6):
  - blat x 759–1485, y 531–610 (872–1705 / 610–700);
  - styk x 1363–1402, y 582–592 (1565–1610 / 668–680). Wynik zgadza się z FC 008 l. 20, gdzie podano natywnie 1366–1400 / 585–589;
  - ściana x 1254–1358, y 423–444 (1440–1560 / 485–510), szew x≈1256 (1442).
- **Dowód wizualny** w `docs/produkcja/grafika/dowody_PORZADKI_05_r5/`, 7 plików JPG, każdy poniżej 60 kB. Prostokąty na obu plikach, obejrzane przez Read:
  - przeliczone prostokąty na pliku natywnym leżą na blacie, styku i ścianie, tak jak liczby HD na eksporcie HD;
  - liczby HD wpisane dosłownie na plik natywny (`…_HD_doslownie_BLAD.jpg`) trafiają w szafki i ramę tablicy, co potwierdza F1.
- **Zmiany w §3.4:**
  - (b) przepisane na przebieg 4, z jawnym opisem układu (natywny 1672×941, HD w nawiasie, przelicznik 1920/1672). Cele przebiegu 2 (szafki, mikroskop) przeniesione do śladu;
  - (c) ma współrzędne natywne, a zdanie „Prompt (d) describes the pass-2 edit…” zostało usunięte;
  - (d): w EDIT SCOPE są teraz współrzędne natywne i dopisek, że są to piksele obrazu 1672×941;
  - (g): 3 pozycje mają współrzędne natywne z HD w nawiasie.

## Punkty 2 i 3
- **§3.7:** bazą jest „przyjęty UJ8-23 START v3 lub późniejszy”. Zmiana objęła (b), (c), (g) oraz bazę w (d).
- **§3.10 (h):** `E01_SC08_UJ9-16_start_v2.png` jest wyjściem 2/5, bo STATUS nie ma ocenionego przebiegu po P01. Dopisałem „jeśli plik o tej nazwie istnieje na dowolnej gałęzi, następny wolny `_vN`”. Ślad mówi o wpisie właściciela b02b7bf (v2 poza repo). Na żadnej gałęzi `origin` nie ma pliku `UJ9-16_start_v*`.

## Kontrole
- Bloki kodu: 20/20; zmienione 2, tylko EDIT SCOPE §3.4 i baza §3.7, reszta identyczna (skrypt).
- Ślady są pełne i stoją poza blokami kodu.
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.

## Poza zakresem
STATUS, sekcja C (UJ8-12): ten sam rozjazd układu (zgłasza orkiestrator).

**Pliki:** paczka, raport i katalog dowodów. **PUSH:** wykonany (hash w odpowiedzi Operatora).
