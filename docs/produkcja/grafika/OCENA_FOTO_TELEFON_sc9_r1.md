# OCENA — GRAF-sc9-ZDJECIE-TELEFON-ECHO230, r1

Evaluator, commit `82edd81`. Liczone od zera.

**WERDYKT: PASS** (uwagi niblokujące).

| # | Punkt | Wynik | Dowód |
|---|---|---|---|
| 1 | Allowlista | TAK | `--stat`: 2 pliki z allowlisty. Usunięte: prompty bloków 7/9, „34”/„BLOKADA” postaci, D-S9-1 „WSTRZYMANE”. Wszystkie usunięcia wymaga GOAL. |
| 2 | Karta | TAK | Karta sc. 9 (sek. 2, A0.3 pkt 8, UJ13-07): Aga (twarz i włosy z referencji, bez fartucha), dwie małe dziewczynki, słoneczny park, 3 postacie, okrągłe zdjęcie. FA 1:1 do koła. Prompt i negative identyczne w obu plikach. |
| 3 | Wiek | TAK | Grep: cyfry, liczebniki PL/EN, years/old/aged/lat/wiek. Przy Adze i dziewczynkach 0 trafień poza nazwami plików `AGA_dzis34_*`, `AGA_P3_19_*`. |
| 4 | Negacje | TAK | Prompt FA: 0 × no/not/without/never/n't. Zakazy tylko w negative. |
| 5 | ON HOLD | TAK | Bloki 7 i 9 nie mają promptu; 17 promptów startowych. W UJ13-06 karta zabrania pokazywać ekran, w UJ13-08 telefon jest poza kadrem, od UJ13-10 leży ekranem w dół. Zdjęcie widać tylko w UJ13-07 i UJ13-09. |
| 6 | Macierz | TAK | Z pól „Dołącz”: 6←B2; 7←6+FA; 8←B2; 9←7+B1; FA←pliki repo. Żaden inny blok nie dołącza FA, 7 ani 9; blok 9 dziedziczy status. Macierze w obu plikach identyczne. |
| 7 | URL | TAK (nowe) | 13 nowych raw URL = 200. Trzy starsze linki `tree/` dają 400 (sprzed commitu). |
| 8 | Lekcje | TAK | 7 wierszy: źródło (B-nnn/FC/OCENA) → konkretna zmiana. |
| 9 | Włosy | bez decyzji | Referencja: prosty bob tuż nad ramionami, grzywka na bok. Karta każe brać włosy z referencji; jej opis jest tylko mniej dokładny. |
| 10 | Sekrety/modele | TAK | 0 trafień w dodanych liniach. |

## Uwagi
1. Instrukcja, wiersz Karoliny: „`AGA_P3_19_*` (another girl of the same age…)” pośrednio wiąże wiek Agi z liczbą 19. Tekst sprzed commitu; proponowane: „another girl with similar dark hair”.
2. Prompt FA: „crouches… from the knees up”. Przy akceptacji sprawdzić kadr kolan.
3. Linki `tree/` (400) poprawić w osobnym temacie.
