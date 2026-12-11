# RAPORT FALA paczka A, r2 (Operator platny, ECHO-279/280)

Seedream 5.5, prompty i referencje po naprawie (2f61127). Kolejnosc wg zlecenia. Wszystko to kandydaci do EVAL, nie przyjete. UJ8-12 i UJ8-19 nie generowane. Bledow wywolan 0, bez obejsc. Klucz tylko jako proxy-injected.

| Klatka | Plik (wyniki/przejecie/) | Runda | USD | SHA-256 (skrot 12) | Uwagi (tylko widoczne) |
|---|---|---|---|---|---|
| UJ8-01 START | UJ8-01_START_5.5_r2.png | 2/3 | 0,043 | a8568f081f56 | - |
| UJ8-03 START | UJ8-03_START_5.5_r2.png | 2/3 | 0,067 | b3c85c2da38f | - |
| UJ8-05-06 START | UJ8-05-06_START_5.5_r2.png | 2/3 | 0,067 | 0d862174d41e | - |
| UJ8-09 START | UJ8-09_START_5.5_r2.png | 2/3 | 0,051 | 4ffb125c5331 | Marek nadal widoczny jako nogi na krzesle w tle (prompt kazal bez niego); okna widoczne |
| UJ8-17 START | UJ8-17_START_5.5_r2.png | 2/3 | 0,067 | daf979a67cdf | Jedne drzwi z lewej; ale trzy okna z widokiem miasta na tylnej scianie (plan: okna za kamera) |
| UJ8-02 START | UJ8-02_START_5.5_r3.png | 3/3 (OSTATNIA) | 0,067 | 141fbb673115 | Brak okien, jedne drzwi, Vera zolta, Marek biala kreda; dwa krzesla stloczone za parą, blisko kamery |
| UJ8-17 KONIEC | UJ8-17_KONIEC_5.5_r1.png | 1/3 | 0,059 | bf9c6b3c53cd | z --przyjeta UJ8-17_START=...r2.png; nieogladana |

Uwaga: UJ8-02 nazwany _r3 (licznik: 3/3, wczesniejszy pilot liczony jako r1); po tej probie brak kolejnych. Uwagi do 01, 03, 05-06 i KONIEC nie spisane (nie ogladane), ocena po stronie Evaluatora.

**Suma kosztu: 0,421 USD** (rejestr 8,348 -> 8,769 USD, bez limitu).

## Kontrole
- SHA-256 7 plikow = rejestr (7/7 zgodne); liczniki w LICZNIK_RUND_P0.json zapisane, bez resetu.
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: blad 0.
- Nic nie opublikowano na zewnatrz.
