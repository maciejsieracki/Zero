# OCENA — GRAF-sc9-ZDJECIE-TELEFON-ECHO230, runda 1

Evaluator, commit operatora `82edd81`. Liczone od zera, bez skryptów operatora.

**WERDYKT: PASS** (z uwagami niblokującymi).

| # | Punkt | Wynik | Dowód |
|---|---|---|---|
| 1 | Allowlista, usunięcia | TAK | `git show --stat`: 2 pliki z allowlisty (+158/−38). Usunięte: stare prompty bloków 7 i 9, wiersze „34”/„BLOKADA” postaci, D-S9-1 „WSTRZYMANE”. Wszystkie wynikają z GOAL. |
| 2 | Zgodność z kartą | TAK | Karta `KARTY_UJEC_scena8.md` sek. 2, A0.3 pkt 8, UJ13-07: Aga (twarz i włosy z `AGA_dzis34_glowny`, bez fartucha) + 2 małe dziewczynki, słoneczny park, ciepłe dzienne kolory, dokładnie 3 postacie, okrągłe zdjęcie kontaktu. FA = kwadrat 1:1 do kadrowania w koło. Prompt i negative identyczne w briefie i instrukcji (diff). |
| 3 | Wiek liczbą | TAK | Grep (cyfry, EN/PL słownie, years/old/aged/lat/wiek) po obu plikach, z pominięciem nazw plików: 0 trafień przy Adze i dziewczynkach. Liczby występują tylko w nazwach plików `AGA_dzis34_*`, `AGA_P3_19_*` (nie da się ich usunąć). |
| 4 | Negacje w pozytywnym | TAK | W prompcie FA: 0 × no/not/without/never/nobody/n't; zakazy (fartuch, stetoskop, teenager, extra person) tylko w negative. |
| 5 | ON HOLD | TAK | Bloki 7 i 9: „ON HOLD — brak promptu”, 17 promptów startowych (policzone). Karta: UJ13-06 „ekran widoczny dla kamery” = NIGDY; UJ13-08 telefon poza kadrem; UJ13-10+ telefon ekranem w dół. Zdjęcie widać tylko w UJ13-07 i UJ13-09. |
| 6 | Macierz z pól „Dołącz” | TAK | Zbudowana z pól bloków: 6 ← B2; 7 ← blok 6 + FA; 8 ← B2; 9 ← blok 7 + B1; FA ← tylko pliki repo. Żaden inny blok (1–19, B1–BT3) nie dołącza FA, 7 ani 9. Status 9 dziedziczy po 7. Macierze w obu plikach identyczne. |
| 7 | URL | TAK dla nowych | 13 nowych raw URL (12 STYL + Aga) = 200. Istniejące wcześniej linki `github.com/.../tree/...` (3) zwracają 400 na `curl -sI` i GET — sprzed tego commitu. |
| 8 | Tabela lekcji | TAK | 7 wierszy, każdy: źródło (B-nnn, FC, OCENA) → konkretna zmiana w bloku FA. |
| 9 | Włosy | nie wymaga decyzji | Obraz `AGA_dzis34_glowny`: prosty bob tuż nad ramionami, grzywka na bok. Karta sama każe brać włosy z referencji; „do ramion z grzywką” to opis tego samego, mniej dokładny. Operator jawnie to odnotował (4A.1). |
| 10 | Sekrety, ID modeli | TAK | Grep dodanych linii: 0 trafień. |

## Uwagi (bez wpływu na werdykt)
1. Instrukcja, wiersz Karoliny: „`AGA_P3_19_*` (another girl of the same age…)” pośrednio wiąże wiek Agi ze sceny 10 z liczbą 19 Karoliny. Tekst sprzed commitu, nie dotyczy zdjęcia. Przy okazji: „another girl with similar dark hair”.
2. Prompt FA: „crouches… from the knees up” — u kucającej Agi kolana mogą wypaść nisko w kadrze. Sprawdzić przy akceptacji.
3. Linki `tree/` z kodem 400 naprawić w osobnym temacie.
4. Krok 5 instrukcji nadal wymienia blok 7 w „nie zmienia klatki”. To poprawne, ale zbędne, dopóki blok jest ON HOLD.
