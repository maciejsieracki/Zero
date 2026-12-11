# Raport montażu sceny 7 v11

Operator, 0 USD. **Status: po operatorze, niezatwierdzone**. Film `montaz/E01_SCENA07_v11_zastepcze_UJ8-09.mp4` (17,6 MB, 147,792 s, 3547 kl., SHA-256 e2eced8f…). v7-v10 nietknięte. Podglądy: `podglad_v11/`.

## Dźwięk
PCM zdekodowany z AAC: hash 20dcdf8f… = v9 i v10, synchronizacja bez zmian. Całość −21,7 LUFS (cel −20,5; odchylenie 1,2 LU, zgłoszone), szczyt −1,9 dBFS. **Jawny wyjątek (punkt 6):** pomiar próbny +1,2 dB na całości daje −20,5 LUFS, lecz szczyt −0,7 dBFS (ponad −1) i zmienia PCM; plik próbny nie powstał. Wzmocnienie samej mowy wymaga ścieżek składowych.

## Punkty
| ID | Status | Co zrobiono |
|---|---|---|
| 1 S7-09 | wykonane | UJ8-21: przybliżenie kończy się na kl. 2456; kl. 2457 bez skali, jeden skok zamiast dwóch |
| 2 S7-02 | wykonane, do oceny wzrokowej | UJ8-08: płyta ściany, drzwi i listwy z UJ8-07 przez homografię; podłoga z gradientem i fakturą; lampka zasypana ścianą (wypełnienie harmoniczne plus faktura); brzeg Marek/krzesło bez schodków; linia podłogi 338→ok. 282 |
| 3 S7-01 | wykonane | UJ8-07: faktura ściany i ostra listwa, rozmyty pas usunięty |
| 4 S7-12 | wykonane | UJ8-26: pętla klatek UJ8-25 w tempie 1x plus mikroruch; ruch 0,22→0,68 (Vera 0,66) |
| 5 S7-03 | częściowo | UJ8-08, 09, 13 ze schematem UJ8-07. UJ8-12 pominięte (widać lewy koniec tablicy, niewidoczny w UJ8-07; treść zgodna z W1). UJ8-16 pominięte: zostaje do płatnego klipu |
| 6 LUFS | wyjątek | patrz wyżej |
| 7 W3 r3 | wykonane | `LAB_W3_gen_r3_lokalny_v1.png`: szary segment blatu usunięty, ściana, listwa, podłoga, pilaster; Poisson, bez szwu jasności |
| 8 P23=A | wykonane (klatki) | `_szare_v1`: LAB_W4 lokalny_v1, UJ8-19 r2_lokalny (W1), UJ8-11 r2; chroma ×0,22 w wielokącie mebla |
| 8 film | niewykonane | przemalowanie szafek W4 w ujęciach wideo: brak wiarygodnej maski dla ruchomych postaci przy blacie |
| S7-05 | niewykonane (płatne) | UJ8-12 drzwi i biurko za Verą; czeka na zgodę i klatki (ECHO-362) |
| S7-08 | niewykonane (płatne) | UJ8-16; czeka na zgodę i klatki (ECHO-362) |

## Ograniczenia
- S7-02: dolne narożniki drzwi oszacowane z proporcji; prawy pas ściany (x>774) przedłużony syntetycznie; słaby szew jasności dolnej części drzwi; jasny pas podłogi przy krześle.
- S7-03 UJ8-13: homografia przybliżona (góra tablicy poza kadrem).
- Zmieniony obraz: 34,9-44,8, 60,1-65,0, 102,4 i 123,7-127,8 s.

## Pliki
Klipy `wideo/*_v11*.mp4` z `.meta.json`; skrypty `montaz/retusz_S7-*_v11.py`, `zloz_sc7_v11.py`, `mapowanie_klipow_lokalnych_v11.json`; klatki `pokoje/` i `wyniki/przejecie/`. Macierz zależności: DIFF RAZEM=0; skan zestawu: kod 0.
