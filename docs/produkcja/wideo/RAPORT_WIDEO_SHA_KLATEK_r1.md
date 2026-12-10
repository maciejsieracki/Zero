# RAPORT — WIDEO-SHA-KLATEK, runda 1

STATUS: DONE
DOMAIN: wideo (sc7 = UJ8, sc8 = UJ9)
TEMAT: WIDEO-SHA-KLATEK

## GOAL (dosłownie)

Skrypty `media/E01_sc7/zbuduj_spec_sc7.py` i `media/E01_sc8/zbuduj_spec_sc8.py`, wraz z ich trybem `--generuj`, odmawiają płatnego wywołania dla każdego klipu, który spełnia którykolwiek z warunków: klatka nie ma odbioru w STATUS albo FC; SHA-256 pliku klatki różni się od SHA zapisanego w odbiorze; ujęcie jest zablokowane w karcie (UJ8-25…27 do decyzji właściciela, UJ8-09 do Q25), także z `--audio-echo218`. Pole `gotowy_do_generacji` odzwierciedla te same warunki.

## ZMIANY

- `media/E01_wspolne/bramka_klatek.py` (nowy):
  - `ODBIORY` to jedyna lista odbiorów: ścieżka, SHA w postaci z EVAL/FC, plik źródłowy.
  - `odbior()` sprawdza:
    - czy ID stoi w STATUS sek. A;
    - czy fragment SHA występuje w pliku EVAL/FC;
    - czy plik istnieje;
    - czy SHA-256 pliku jest zgodne.
  - `blokady_karty()` czyta sekcję A0.2 karty (`nie generować …`) i zwraca numer wiersza.
  - MANIFEST nie jest używany.
- Oba skrypty budujące:
  - `PRZYJETE` i `klatka()` korzystają z modułu;
  - `gotowy_do_generacji = not bramka_powody`;
  - `generuj()` liczy bramkę od nowa i przy odmowie kończy się kodem 2 z powodami, zanim zaimportuje moduły sieciowe;
  - przed POST wypisuje `BRAMKA OK`.
- Specy przebudowane: 29 i 16 klipów. ID, długości, montaż i prompty są identyczne jak w HEAD; doszło pole `bramka_powody`.
- README obu scen opisują bramkę i blokady.

## TESTY (`unshare -rn`, sieć odcięta, zero płatnych wywołań)

| Przypadek | Wynik |
|---|---|
| UJ8-25, UJ8-26, UJ8-27, UJ8-09 | kod 2. Powód: blokada karty, `KARTY_UJEC_P2.md` w. 41 lub w. 39 |
| UJ8-25 z `--audio-echo218` | kod 2 |
| UJ8-10, UJ8-02, UJ9-01 (bez odbioru) | kod 2: „klatka bez odbioru w STATUS/FC” |
| Niezgodne SHA: kopia UJ8-22 z dopisanym bajtem, w tymczasowym worktree, usuniętym po teście | kod 2: „SHA pliku 7ebe… != SHA w odbiorze a6eba878…1470” |
| UJ8-22, UJ9-15 | `BRAMKA OK -> zadanie POST`, potem `Network is unreachable` (oczekiwane) |

Pozostałe sprawdzenia:
- `gotowy_do_generacji` = false dla wszystkich klipów z kryterium 1. Gotowe: UJ8-22, UJ8-30, UJ9-15.
- `--dry-run` montażu sc7 i sc8: kod 0.
- Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) = 0.

## BLOKADY

- UJ8-25…27 czekają na decyzję właściciela (głos i język małej Agi). UJ8-09 czeka na Q25.
- UJ8-10: eksport v2 ma BLOCK w STATUS (plik ucięty), więc nie ma odbioru.
- Karta sceny 6 (sc8) nie blokuje ujęć: A0.2 dotyczy tylko obrazów.
- Słabość: dla UJ8-25 v2 odbiór (`EVAL_a.md`) zapisuje tylko 8-znakowy prefiks SHA (`18ef01cd…`). Bramka porównuje ten prefiks; pełne SHA należy dopisać w FC przy następnej sesji weryfikacyjnej.

## NASTĘPNY KROK

Ewaluacja. Po decyzjach właściciela (UJ8-25…27, Q25) i nowych odbiorach trzeba dopisać `ODBIORY` i przebudować specy.

DEPLOY: NIE DOTYCZY
PUSH: wykonany (gałąź robocza)
