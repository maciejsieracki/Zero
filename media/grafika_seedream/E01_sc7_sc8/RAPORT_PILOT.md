# RAPORT_PILOT — KLATKI-sc7-sc8-SEEDREAM-PILOT

**STATUS:** READY_FOR_EVAL (kryterium binarne: PRAWDA)
**DOMAIN:** grafika / generacja klatek (Seedream)
**TEMAT:** KLATKI-sc7-sc8-SEEDREAM-PILOT (zlecenie bfd9ff1, FC skryptu d33e9b8)

**GOAL:** wygenerować 6 obrazów pilota (UJ8-02, UJ8-16, UJ9-01 × Seedream 5.5 i 5.0 Flash) przyjętym skryptem, z SHA i wpisami w rejestrze wydatków, bez zmian w kodzie.

## ZMIANY
- `wyniki/pilot/` 6 PNG (nowe), `REJESTR_WYDATKOW_SEEDREAM.json` (6 wpisów dopisanych przez skrypt), ten raport. Kod, prompty i ID bez zmian. Bez ponowień.

## TESTY
Katalog `media/grafika_seedream/E01_sc7_sc8/`.
1. Dry-run: `python3 -I zlecenia_seedream_sc7_sc8.py --tylko UJ8-02_START,UJ8-16_START,UJ9-01_START --model {5.5|5.0-flash}`, kod 0, 0 żądań sieciowych, rejestr 0.000 USD. Szacunek pilota z README: 0.217 + 0.054 = 0.271 USD.
2. `python3 -I zlecenia_seedream_sc7_sc8.py --generuj --pilot --limit-usd 1 --tylko UJ8-02_START,UJ8-16_START,UJ9-01_START --model 5.5`: kod 0, 18:36:43–18:38:04 UTC (1 min 21 s).
3. To samo z `--model 5.0-flash`: kod 0, 18:38:08–18:39:31 UTC (1 min 23 s). Skrypt wypisał ostrzeżenie, że endpoint Flash to ZAŁOŻENIE. Wywołanie przeszło.

`sha256sum` jest zgodny z rejestrem 6/6:

| Plik | SHA-256 | MB | USD |
|---|---|---:|---:|
| UJ8-02_START_5.5_v1.png | 8946edc8784f5b4f58315e86b7e0bac61902fd3c7b332b2c18b1eeeb8bbaeabb | 4.70 | 0.075 |
| UJ8-16_START_5.5_v1.png | 08cb4c879410506db2ec2b836663aa351c4024f041988e3f3c0a4fce0b5402ab | 4.75 | 0.075 |
| UJ9-01_START_5.5_v1.png | e699322ad5875bac1476d7e042d3f46ef3c59aa3e23bcbb83660fdee75df5c83 | 5.07 | 0.067 |
| UJ8-02_START_5.0-flash_v1.png | b4b11e8cf87a49d0790c684ccf41b8084a96226d1f90492cb4f31464efd87104 | 5.37 | 0.018 |
| UJ8-16_START_5.0-flash_v1.png | f4529367c2131e3ff2349ce75adeb7848d822a26b7c302f0838a6247e24ff722 | 5.47 | 0.018 |
| UJ9-01_START_5.0-flash_v1.png | 56c9995d0504b894841e03db4d4eacc070300e739f55a68cd265a3ca71ef1ae9 | 5.80 | 0.018 |

- Suma `usd` w rejestrze to **0.271 USD**: ≤ 1 USD dla pilota i ≤ 7 USD łącznie. Każdy plik ma < 90 MB.
- Koszt to wartość ze stawek skryptu, a nie z faktury BytePlus. Faktycznego obciążenia nie sprawdzano.
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) 0.
- Jakości obrazów nie oceniano (zgodnie z regułą zlecenia).

## BLOKADY
Brak.

## NASTĘPNY KROK
Każdy z 6 obrazów trafia do osobnego Evaluatora: porównanie z FIX ze STATUS, z referencjami i z wersją GPT. Potem FC i właściciel. Dopiero po tym porównaniu zapada decyzja o domyślnym modelu (ECHO-257).

**DEPLOY/PUSH:** NIE WYKONANO (deploy). Commit i push na gałąź robocze wykonuje Operator.
