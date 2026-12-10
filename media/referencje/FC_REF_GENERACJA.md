# FC REF-sc7-sc8-GENERACJA (po r2/3)

**Werdykt: PRZYJĘTA Z ZASTRZEŻENIEM.** Komplet TYMCZASOWY (ECHO-261): K1 r2 v1, K2 v2, K4 v3, tablica_B v3, 5 klatek sc. 2. **Najsłabszy węzeł: P2 (K2 v2).**

## Proces
- Zlecenie 05e44ac (20:30) powstało przed r1 24cad66 (20:38), sekcja „Runda 2” c8cbf55 (20:42) przed r2 60eb126 (20:46). GOAL bez zmian, diff tylko dopisuje. Limit 0,70 → 0,85 USD podniósł orkiestrator jawnie w zleceniu.
- Rejestr tematów: runda 2/3, tylko P1. 60eb126 dodaje wyłącznie K1 r2, meta, raport, wpisy rejestru i logu. Węzłów PwN nie regenerowano.
- Oba commity tylko dodają pliki; rejestr i log bez usuniętych linii. Nic nie nadpisano.

## Dowód (własny)
SHA-256 zgodne z meta: K1 r2 v1 `55dd88a7…`, K2 v2 `8981b7b6…`, K4 v3 `7bc14ee7…`, tablica_B v3 `207465d6…`, klatka I `4676eb3a…`, `_K2_wejscie` `c01abe43…` (źródło `eed8e95e…`). Obejrzałem 4 obrazy kompletu i klatkę I; opisy EVAL zgodne z obrazami.

## Spójność pokoju
Plan wspólny: tablica N, drzwi S, blat W, okna E. K1 i K4 zgodne. Rozbieżności:
1. K2: blat przy ścianie S z drzwiami; w K1 ten odcinek jest pusty.
2. K1: sala węższa niż w K4 (ok. 3 m wobec 5 m).
3. Krzesła w każdym kadrze inaczej (K1 ok. 0,5 m od tablicy, K4 przy ścianie S).
4. tablica_B: kredy 2+2 zamiast 1+1.

Każdą naprawia opis słowny według KP2; wszystkie są jawne w EVAL-ach. PwN-y nie ukrywają uwag o GOAL, dowodzie, zakresie ani granicach.

## Koszty
Rejestr: 21 wpisów, suma 1,012 / 7 USD. Temat: 0,612 + 0,129 = 0,741 ≤ 0,85. Log: przebiegi 0,612 i 0,129, 15 wyników, zgodny z rejestrem. Kluczy brak („proxy-injected” to etykieta).

## Allowlista
`_K2_wejscie_UJ8-10.jpg` pasuje do wzorca `_K2_`. To jawna pochodna przyjętego UJ8-10 (§4), oznaczona `to_nie_wariant`, PSNR 47,8 dB, bez skalowania. Dopuszczalne.

## Kontrole
DIFF RAZEM = 0; polecenie (błąd) 0.

## Zastrzeżenie (warunek pokazania właścicielowi)
Dołączyć na piśmie:
- blat tylko na ścianie W; K2 v2 nie jest wzorcem blatu ani wejściem obrazowym klatek z widocznym blatem bez słownego nadpisania;
- szerokość sali i krzesła według KP2 w. 166 i 222;
- kredy 1+1.
