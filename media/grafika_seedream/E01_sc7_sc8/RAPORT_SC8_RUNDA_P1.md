# RAPORT SC8 RUNDA P1 (ECHO-297/298/301), Operator płatny

Cztery klatki sc. 8, po jednej płatnej rundzie (Seedream 5.5, `--generuj --fix-z G --tylko <ID>`). Nowe pliki `_r3`, stare nietknięte. Obrazów nie oceniam: dalej niezależny Evaluator i FC.

## Wykonanie
| Klatka | Zastrzeżenie (FC_SC8_r2) | Zmiana w prompcie | Plik | USD | Licznik |
|---|---|---|---|---|---|
| UJ9-01 START | dwa puste biurka na 1. planie, słuchawki na cudzym biurku | zajęte oba biurka; słuchawki tylko na biurku Marty | `wyniki/przejecie/UJ9-01_START_5.5_r3.png` | 0,075 | 2→3/3 |
| UJ9-02 START | głowa bliżej profilu, rękawy, kolor bluzki | 3/4 głowy, długie rękawy, kremowa bluzka | `…/UJ9-02_START_5.5_r3.png` | 0,059 | 2→3/3 |
| UJ9-06 START | wyraźne 3/4, słuchawka, zmarszczki | twarz prawie en face, słuchawka za policzkiem, gładka skóra | `…/UJ9-06_START_5.5_r3.png` | 0,075 | 2→3/3 |
| UJ9-13 START | kamera tylko minimalnie wyżej, ramiona słabo uniesione | kamera wyraźnie wyżej, ramiona uniesione | `…/UJ9-13_START_5.5_r3.png` | 0,067 | 2→3/3 |

Koszt serii: 0,276 USD (4 wywołania). Rejestr łącznie 13,158 USD. SHA-256 plików = rejestr; każdy plik ma `.meta.json` (wejścia z SHA).

## Metoda
- Każdy prompt: obraz obowiązującej wersji (r2) jako pierwsze wejście (przez wejście zależne, `--przyjeta`), rola „zachowaj kamerę, pokój, postaci, zmień tylko wymienione”. Pozostałe referencje bez zmian (UJ9-13: UJ9-10 r1; UJ9-06: UJ9-04 r1, UJ9-05 r1).
- UJ9-01: nowy krótki opis pokoju `sala_zajete` (limit 650 słów: 649). UJ9-02: 638, UJ9-06: 580, UJ9-13: 636.
- Bramka kompletności ECHO-263 bez zmian, dry-run: błędy 0, zadania sieciowe 0. `test_zlecenia_G.sh` nie uruchamiany.
- Zmieniono tylko wpisy tych czterech klatek w `prompty_P0_sc7_sc8.py` (+ wygenerowane JSON-y i rozszerzenie słownika ROOM).

## Uwagi
- Licznik wszystkich czterech klatek: 3/3, wyczerpany (STOP wg ECHO-280). Dalsza korekta tylko lokalnie albo decyzją właściciela.
- Wg WYBORY_TRWALE (ECHO-290/291) gest, kadr, wzrok i mimika są pomijalne; runda wykonana na wyraźne polecenie.
- Kontrole: macierz_zaleznosci DIFF RAZEM = 0; skan_zestawu kod 0.
- Blokady: brak. Nic nie publikowano.
