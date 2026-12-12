# RAPORT REF OPERATOR R6/R7/R9 (ECHO-394)

Operator. Wydano 0,102 USD (2 wywołania po 0,051), razem 1,260 z 1,50 USD wg rejestru. Zero klipów. Ocena należy do Evaluatora; moja ocena wzrokowa nie jest werdyktem.

## Wzorzec
Klatka 3,67 s filmu v8 (`klatki/UJ9-01_n95_ostatnia_klatka_film_3s667.png`, SHA `c943eb47…`): mężczyzna po prawej siedzi widziany od tyłu (trzy czwarte), plecami do kamery, twarzą do ściany z telebimem, jak Marta. Rzut v2: operator rzędu 5 za Martą. Odczyt "plecami do niej" = widok od tyłu jak ona, nie z boku. Jeśli właściciel miał na myśli pozę twarzą do kamery, trzeba to rozstrzygnąć.

## Wyniki (edycja całego obrazu Seedream 5.5, oryginały bez zmian)
| Ref | Oryginał (SHA) | Nowy plik (SHA) | Efekt (podgląd) |
|---|---|---|---|
| R7 Plan ogólny, główny v6 | `d2cb714d2bd7` | `obrazy_D/R7_START_r1.png` `f4261ca6…` | operator od tyłu, ręce na biurku, biurko w rzędzie; sala, okna, telebim zachowane, drobne różnice w mapie i podłodze |
| R9 Stanowisko z pustym miejscem | `fc33ca868552` | `obrazy_D/R9_START_r1.png` `865e98b6…` | operator od tyłu; Marta ze słuchawkami i puste krzesło zachowane; sala przerysowana szerzej (kadr szerszy niż oryginał) |
| R6 Plan ogólny, popołudnie v6 | `70bbfad537c6` | NIE wygenerowany | patrz niżej |

Każdy plik ma `.meta.json` (prompt, SHA wejść, koszt), `PODGLAD_*.png`, wpis w rejestrze i w `obrazy_D/WYJATKI_KONTYNUACJI_D.jsonl`. Skrypt: `zlecenia_obrazy_D.py` (nakładka na A, bramki ECHO-263 i 388 bez zmian, max 2 rundy).

## Blokada
Wywołanie R6 (dry-run plus --generuj w jednym poleceniu) zatrzymał klasyfikator uprawnień środowiska. Nie obchodzę go. Do 1,50 USD zostaje 0,240. R6 do wykonania po zgodzie, ta sama komenda z `--id R6`.

## Dalej
Evaluator R7 i R9; kolejna runda (r2) dostępna dla obu, jeśli werdykt będzie FAIL.
