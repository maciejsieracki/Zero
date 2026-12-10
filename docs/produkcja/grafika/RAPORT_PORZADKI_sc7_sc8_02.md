# RAPORT PORZADKI-sc7-sc8-02 — runda 1 (Operator)

Temat: drzwi laboratorium sc7 (M09) w karcie P2. Kanon: nota orkiestratora w `autobot/DECYZJE.md` z 2026-12-10 (`widok_S`, wariant B).

## 1. Sprawdzenie obrazu kanonu (przed zmianą)
Obejrzałem obraz `media/referencje/miejsca/M09_UW_LABORATORIUM_TABLICA_widok_S.jpg` (2560×1440) narzędziem Read.
- Dwa duże okna z nocnym miastem są po LEWEJ stronie kadru. To ściana wschodnia, więc kamera patrzy na południe, a wschód wypada po lewej.
- Ściana tylna (południowa) zajmuje w kadrze x ≈ 1015–2050, więc jej środek leży przy x ≈ 1530.
- Drzwi zajmują x ≈ 1135–1415 (środek ≈ 1275). Są więc na lewo od środka ściany, czyli **na wschód od środka**.
- Klamka jest po prawej stronie skrzydła, zawiasy po lewej. To zgadza się z kartą.
- Wniosek: obraz potwierdza notę. Nie ma podstaw do BLOCK.
- Uwaga poza zakresem: na prawej (zachodniej) ścianie obrazu wisi tablica, a według karty tablica jest tylko na ścianie N. Tego obrazu nie zmieniam, zgłaszam tylko do wiadomości sesji graficznej (por. karta sek. 5: „druga tablica na złej ścianie”).

## 2. Szerokie przeszukanie i ocena ręczna
Wzorce: drzwi, door, zach, wsch, west, east oraz lewej/prawej przy K1/K2/K4.

| Miejsce | Treść | Kamera | Ocena |
|---|---|---|---|
| Karta P2, w. 163 | „nieco na zachód od środka (`widok_S`)” | — | **SPRZECZNE**, poprawione |
| Karta P2, w. 166 | od krzesła Very do drzwi prosto na S, między krzesłami a stolikiem przy oknie | — | zgodne (wschód) |
| Karta P2, w. 171, 173 | tło K1 i K2: ściana południowa z drzwiami | K1 SW, K2 SE | strona nie jest podana, zgodne |
| Karta P2, w. 176, 345 | tło K4: ściana S z drzwiami, z prawej blat zachodni, z lewej okna | K4 S (wschód = lewa) | zgodne, strona drzwi nie jest podana |
| Karta P2, w. 312 i tab. w. 222 | krzesło Very wschodnie | — | zgodne |
| Karta P2, w. 395–401 (UJ8-17) | drzwi „w głębi na środku”, droga między krzesłami a stolikiem przy oknie | K1 SW | zgodne. Z rogu NE drzwi leżą bliżej osi kadru, strona nie jest podana |
| Karta P2, w. 408–418 (UJ8-18) | drzwi „w głębi na środku”, klamka po prawej stronie skrzydła | K2 SE | zgodne. Z rogu NW drzwi wypadają blisko środka, strona nie jest podana |
| Karta P2, w. 537–539 | od wschodniego krzesła do drzwi; drzwi w ścianie S | — | zgodne |
| Brief sc7/sc8, w. 121–125 | drzwi w ścianie „południowej”, bez strony | — | zgodne, brief nie podaje strony |
| Brief, prompty lab (w. 268–706) | „door in the wall opposite the blackboard”, „in the background centre”, „in the centre” | K1/K2/K4 | strona nie jest podana, zgodne. Promptów nie zmieniałem |
| Brief, trafienia kuchnia/PSE | doorway, glass doors, two-door cabinet | — | nie dotyczy laboratorium |

Wynik: po poprawce karta P2 i brief nie mają ani jednego opisu strony drzwi sprzecznego z kanonem.

## 3. Zmiana (było → jest)
- `docs/produkcja/wideo/KARTY_UJEC_P2.md` w. 163: było „nieco na zachód od środka (`widok_S`)”, jest „nieco na wschód od środka (`widok_S`)”, ze śladem `[PORZADKI-sc7-sc8-02: było …]`.
- Brief, prompty, statusy klatek, obrazy i DECYZJE.md zostały bez zmian.

## 4. Testy (S-MACIERZ, S-ZESTAW)
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) 0, rc = 0.

## 5. Poza zakresem (według noty)
UJ8-11 (drzwi po prawej, za Markiem) poprawia sesja graficzna. WAIT UJ8-14 (brak pliku natywnego i masek) zostaje.
