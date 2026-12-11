# RAPORT POPRAWA SC8 G2 (ECHO-297/298/301/302)

Obrazów nie oceniam: dalej niezależny Evaluator i FC. Nic nie publikowano. `test_zlecenia_G.sh` nie uruchamiany. Klucz: tylko nagłówek Bearer wstrzykiwany przez proxy.

| Klatka | Zastrzeżenie (FC_SC8_r2, RAPORT_G1) | Działanie | Plik | Koszt | Licznik |
|---|---|---|---|---|---|
| UJ9-09 START | pionowy szew lewej ściany (x ok. 205), cyjanowy pas (y 618-658) po dwóch retuszach | Retusz lokalny v3 na bazie v2: wyrównany skok koloru na szwie (rampa po lewej, lekkie rozmycie poziome), pas odmieszany do tonu ściany z zachowaniem konturu koszuli. Skrypt `retusz_UJ9-09_v3.py`, maska prostokątna x120-261, y330-661. Pikseli zmienionych: 23 907, poza maską: 0. Nic nie nadpisano. | `wyniki/przejecie/UJ9-09_START_5.5_r1_lokalny_v3.png` (+ `.meta.json` z SHA-256 wejścia, wyniku i maski, `_maska.png`) | 0 USD | bez zmian (1/3) |
| UJ9-04 START | dłoń przed słuchawką zamiast nad nią; drugi aparat z lampką za pierwszym | Retusz lokalny pominięty: przestawienie dłoni to anatomia, zniekształcenie. Jedna runda płatna Seedream 5.5 (`--generuj --fix-z G --tylko UJ9-04_START`): pierwszy obraz referencyjny to obowiązująca r1, drugi UJ9-03 KONIEC r2; prompt zmienia tylko dwie cechy (dłoń nad słuchawką, brak drugiego aparatu), reszta jak w r1. Bramka ECHO-263 bez zmian (dry-run: błędy 0). | `wyniki/przejecie/UJ9-04_START_5.5_r2.png` (SHA-256 w rejestrze: 39d2824f…8f53) | 0,067 USD | 1/3 -> 2/3 |

Rejestr wydatków: 13,158 -> 13,225 USD. Zmiany w kodzie: tylko wpis UJ9-04 START w `prompty_P0_sc7_sc8.py` (+ wygenerowane JSON-y).

## Uwagi dla Evaluatora
- UJ9-04 r2 zastępuje r1 tylko po PASS EVAL i FC. Klatki zależne (UJ9-05, 06, 10) korzystają z r1 jako referencji; do sprawdzenia ciągłość sali i Marty.
- UJ9-09 v3: w powiększeniu zostaje szeroka, łagodna poziomość pasów ściany po lewej (efekt wcześniejszego retuszu); usta bez zmian względem v2.
- Do UJ9-04 r2 nie powstał `.meta.json` (generator go nie zapisał), dane w rejestrze i `LICZNIK_RUND_P0.json`.

## Kontrole
macierz_zaleznosci check: DIFF RAZEM = 0; skan_zestawu: kod 0.
