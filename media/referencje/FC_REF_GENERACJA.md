# FC REF-sc7-sc8-GENERACJA (po r2/3)

**Werdykt: PRZYJĘTA Z ZASTRZEŻENIEM.** Komplet TYMCZASOWY (ECHO-261): K1 r2 v1, K2 v2, K4 v3, tablica_B v3 oraz 5 klatek sc. 2. **Najsłabszy węzeł: P2 (K2 v2).**

## Proces
- Zlecenie 05e44ac (20:30) powstało przed r1 24cad66 (20:38). Sekcja „Runda 2” c8cbf55 (20:42) powstała przed r2 60eb126 (20:46). GOAL bez zmian, diff tylko dopisuje. Limit 0,70 → 0,85 USD podniósł orkiestrator jawnie w zleceniu.
- Rejestr tematów: „runda 2/3 (tylko węzeł P1)”. 60eb126 dodaje wyłącznie K1 r2 + meta, raport, rejestr i log. Węzły PwN nie były regenerowane.
- Oba commity: tylko A (dodane), a rejestr i log tylko dopisane (0 usuniętych linii). Nic nie nadpisano.

## Dowód (własny)
- SHA-256 zgodne z meta: K1 r2 v1 `55dd88a7…`, K2 v2 `8981b7b6…`, K4 v3 `7bc14ee7…`, tablica_B v3 `207465d6…`, klatka I 43 s `4676eb3a…`, `_K2_wejscie` `c01abe43…`. Źródło PNG UJ8-10 `eed8e95e…`.
- Obejrzane: 4 obrazy kompletu i klatka I. Opisy EVAL zgadzają się z obrazami.

## Spójność pokoju
Wspólny plan: tablica N, drzwi S, blat W, okna E. K1 i K4 są zgodne. Rozbieżności:
1. K2: blat przy ścianie z drzwiami (S); w K1 ten odcinek ściany jest pusty.
2. K1: sala węższa niż w K4 (ok. 3 m wobec ok. 5 m).
3. Krzesła są w każdym kadrze inaczej: ok. 0,5 m od tablicy w K1, przy ścianie S w K4, na środku w K2.
4. tablica_B: 2+2 kredy zamiast 1+1.

Każdą da się naprawić opisem słownym według KP2. Wszystkie są jawne w EVAL-ach. PwN-y nie ukrywają uwag o GOAL, dowodzie, zakresie ani granicach.

## Koszty
Rejestr: 21 wpisów, suma 1,012 / 7 USD. Temat: r1 0,612 + r2 0,129 = 0,741 ≤ 0,85. Log: przebiegi 0,612 i 0,129, 15 × `obraz_gotowe`, zgodny z rejestrem. Brak kluczy; „klucz proxy-injected” to etykieta.

## Allowlista
`_K2_wejscie_UJ8-10.jpg` pasuje do wzorca `_K2_`. Jest jawną pochodną przyjętego UJ8-10 (§4 inwentarza), oznaczoną `to_nie_wariant`. PSNR 47,8 dB, bez skalowania. Dopuszczalne.

## Kontrole
DIFF RAZEM = 0; polecenie (błąd) 0.

## Zastrzeżenie (warunek pokazania właścicielowi)
Przy komplecie podać na piśmie:
- blat stoi wyłącznie na ścianie W, a K2 v2 nie jest wzorcem położenia blatu;
- K2 v2 nie może być wejściem obrazowym klatek z widocznym blatem bez słownego nadpisania;
- szerokość sali i krzesła ustala KP2 w. 166 i 222 (ok. 1,5 m od tablicy, ok. 0,5 m rozstawu);
- kredy 1+1.
