# Gabinet Very: plan generowania 20 klatek (bez generowania, 0 USD)

Status: po operatorze, niezatwierdzone (ECHO-314: Evaluator, potem FC).

## Zakres
UJ11-26…44 START (19) oraz UJ11-35 KONIEC. Żadna nie ma jeszcze pliku. Skrypt `media/grafika_seedream/E01_sc9_sc10/gabinet_Very_klatki.py`, test bez sieci `test_gabinet_Very_klatki.py` (7 testów OK).

## Metoda (ECHO-300, 259, 260)
- Pierwsza próba na Flash (pilot, nie liczy się do rund); poprawka na 5.5, maks. 3 rundy (ECHO-280).
- Referencje: baza BV1, BV2, BV3 albo BV4 (wg macierzy), jej wycinek robiony w pamięci, twarze Very i Agi z paczek P3. Do 6 obrazów.
- Prompty 380–574 słów (limit 650). Bez tekstu w obrazie, usta zamknięte, liczby osób i rekwizytów wprost. Vera mówi po polsku (ECHO-319), więc w klatkach nie ma napisów.
- Bramka kompletności ECHO-263 (laboratorium) pozostaje globalna, bez zmian.

## Tryb bezpieczny
Domyślnie dry-run. Generowanie: `--generuj --tylko ID --limit-usd N` (jedna klatka, N do 0,50). Klucz stały `Bearer proxy-injected`. KONIEC tylko z `--przyjeta` (przyjęty START).

## Kosztorys
| Wariant | USD |
|---|---|
| 20 × Flash, jedna próba | 0,36 |
| 20 × Flash, 3 próby | 1,08 |
| 20 × 5.5, jedna runda | 1,38 |
| Maksimum: pilot Flash plus 3 rundy 5.5 na każdej | 4,50 |

## Weryfikacja każdej klatki (skill)
1. Operator: dry-run, SHA baz równe FC.
2. Evaluator (inny agent): karta, obraz, SHA, jasność x3, dopiero potem raport. Sprawdza układ pokoju, stan ramek (3 w BV1, 1 w BV2/BV4), pudło A, B, walizkę, drzwi, krzesło, strój, anatomię dłoni, liczbę osób.
3. Pomijalne wg ECHO-290/291: skala, kadr, gest, spojrzenie.
4. Wada lokalna: najpierw retusz (ECHO-309), potem runda.
5. FC sprawdza EVAL.

## Blokady
- Brak zlecenia płatnego od właściciela: nic nie generuję.
- UJ11-35 KONIEC czeka na przyjęty START.
- Układ pokoju nie jest nigdy zmieniany (nowy kanon pyta właściciela).
