# EVAL REF-sc7-sc8-GENERACJA r1: P2 (lab M09, kadr K2)

**Werdykt: PASS-WITH-NOTES. Referencja TYMCZASOWA: `M09_UW_LABORATORIUM_TABLICA_K2_v2.jpg`.**

## Integralność
- SHA v1, v2 i v3 (`8347986f…`, `8981b7b6…`, `5102165…`) zgadzają się z meta. SHA wejść (glowny `ad7fd961…`, widok_S `d99f0b56…`, UJ8-10 JPEG `c01abe43…`) zgadzają się z plikami.
- Źródłowy PNG UJ8-10 ma SHA `eed8e95e…b474`, zgodny z ODBIORY. Rozdzielczość JPEG to 1920×1080, PSNR 47,8 dB, maks. |Δ| = 15, średnio 0,70. Wizualnie obraz jest identyczny, treść się nie zmieniła.
- Plik pomocniczy mieści się w allowliście (wzorzec `M09_*`, `_K2_`). Meta oznacza go jako `to_nie_wariant: true`. Uwaga: pole `"reason": "brak wyniku"` w meta wariantów jest mylące.

## Cechy (KP2 w. 158–177, ST w. 317, BR w. 120–124)
| Cecha | v1 | v2 | v3 |
|---|---|---|---|
| Tablica przy lewej krawędzi, na osobnej ścianie | TAK | TAK | NIE (na tej samej ścianie co okna) |
| Dwa okna z filarem, w każdym słupek (UJ8-10) | CZĘŚCIOWO | CZĘŚCIOWO | CZĘŚCIOWO |
| Stolik z lampką przed oknami, noc, miasto | TAK | TAK | TAK |
| Blat W z szufladami po prawej, blisko kamery | TAK | CZĘŚCIOWO (na ścianie z drzwiami) | TAK |
| Jedne drzwi w tle, na prawo od okien, zawiasy L, klamka P | NIE (na ścianie tablicy) | TAK | TAK |
| Krzesła ok. 1,5 m od tablicy, siedziskami do niej | NIE (przy ścianie, tyłem) | TAK | NIE |
| Brak postaci i przecieku Marka z UJ8-10 | TAK | TAK | TAK |
| Brak dodatkowych mebli | TAK | TAK | NIE (trzecie krzesło za blatem) |
| Ciepłe lampki, styl jak glowny | TAK | TAK | TAK |

Filar we wszystkich wariantach ma ok. 0,2 szerokości okna. W UJ8-10 to ok. 0,3.

## Uwagi do v2 (warunki użycia)
1. **Blat zachodni** stoi przy ścianie z drzwiami. W planie (KP2 §1) blat jest na ścianie W, a drzwi na ścianie S. Ujęcie bardziej patrzy na wschód niż na południowy wschód. Do promptów klatek wolno brać z v2 tylko: tablicę przy lewej krawędzi, okna, stolik, wygląd i stronę drzwi. Położenie blatu trzeba podać słowami z KP2.
2. **Tablica:** v2 ma schemat z pseudoznakami, choć prompt zabraniał pisma. Nie jest to wzorzec stanu B (P4) ani treści tablicy, bo ST w. 317 zarzuca pseudoznaki.
3. **Filar** jest węższy niż w UJ8-10. Proporcje filara trzeba podać słowami („ok. 1/3 szerokości okna”) albo wziąć z UJ8-10.
4. Status TYMCZASOWA. v2 nie zastępuje przyjętego M09 glowny ani UJ8-10.

## Dlaczego nie v1 i v3
- **v1:** drzwi są na ścianie tablicy, a krzesła stoją przy ścianie, tyłem do tablicy.
- **v3:** tablica i okna są na jednej płaszczyźnie, krzesła stoją tyłem do tablicy, a w kadrze jest zbędne trzecie krzesło.
