# RAPORT REF-sc7-sc8-GENERACJA r2 (Operator, P1 K1)

**GOAL:** 3 warianty `M09_UW_LABORATORIUM_TABLICA_K1_r2_v1…v3` z SHA i meta, koszt ≤ 0,20 USD, DIFF = 0, skan błąd = 0.

## Pary mogące się wykluczać (spisane przed wywołaniem)
1. **Wierność glowny a nowy kadr i przestawione krzesła** (KP2 w. 162). Z glowny bierzemy tylko wygląd. Kadr i rozstawienie wyznacza tekst, który ma pierwszeństwo.
2. **Schemat z glowny a zakaz tekstu.** Zakaz „writing on boards” usunięty. Tablica zachowuje biało-żółty schemat, bez liter. Zakaz tekstu obejmuje tylko tabliczki, kartki i plakaty.
3. **Okna w glowny a K1.** Kamera stoi przy oknach (KP2 w. 169), więc okien nie widać, a „windows” jest w negatywie. Stolik przy oknach (KP2 w. 161–162) też jest za kamerą. Widoczna jest jedna lampka, na blacie.
4. **Stan tablicy A czy B** (KP2 w. 220). Zgodnie z poprawką EVAL zostaje schemat z glowny bez dopisków.
5. **Kierunki umowne z r1 a pasy kadru.** Kierunki usunięte, zostały tylko pasy kadru.
6. **Negatyw „counter on the wall with the door” a blat do narożnika.** Dotyczą różnych ścian, więc sprzeczności nie ma.
7. **Drzwi „bliżej kamery” a „lewa ⅓”.** Oba sformułowania zgadzają się z KP2 w. 163 i ST w. 305.

## Wejścia i źródła
- Jedyne wejście: `M09_…_glowny.jpg` (`ad7fd961…`). Nie użyto `widok_S` ani obrazów GPT sc. 7–8.
- Źródła cech: KP2 w. 158–165, 169–171, 220, 222 oraz ST w. 305 i 308. Każda cecha ma w meta swoje plik:wiersz.

## Przebieg
- Dry-run: 0,084–0,129 USD.
- Jeden przebieg `--execute --budget-usd 0.20`, `max_retries 0`, klucz `proxy-injected`. Wynik: 3 OK, 0 błędów, 0 ponowień.
- Koszt wg szacunku górnego: 0,129 USD. Łącznie w rejestrze: 1,012 / 7 USD.

| Plik (`miejsca/`) | SHA-256 |
|---|---|
| `M09_UW_LABORATORIUM_TABLICA_K1_r2_v1.jpg` | `55dd88a7…` |
| `…_K1_r2_v2.jpg` | `e3347dc2…` |
| `…_K1_r2_v3.jpg` | `5cd62761…` |

- Meta zawiera pełny prompt, wejście z SHA, źródła plik:wiersz, koszt oraz stan TYMCZASOWA (ECHO-261). Wszystkie 3 warianty mają ten sam prompt.
- Do rejestru wydatków dopisano 3 wpisy, a log dopisał się sam.
- Pliki r1 nietknięte. Wyników nie oceniam.
- Kontrole: DIFF RAZEM = 0, polecenie (błąd) 0.
