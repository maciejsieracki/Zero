# FC: scena 13, nagranie „To było moje.” (Vera, UJ15-12)

Werdykt: **ZWROT**.

## Sprawdzone
- Rundy: 2 (R1 `_v2`: EVAL1 PWN; R2 `_v3`: EVAL2 FAIL).
- Własny pomiar `_v3`: -20,5 LUFS, szczyt -2,4 dBTP (ECHO-199 OK). Ostatnie 0,13 s: -29,4 dB (`_v2`: -26,4 dB). Raport R2 i meta podają ok. -45 dB, a to się nie zgadza z pomiarem. Potwierdzam EVAL2.
- Głos i spec zgodne, pliki `_vN` z meta, inwentarze wskazują `_v3`, kopie są, montażu brak. Macierz: DIFF RAZEM = 0; skan: exit 0.
- Koszt: 104 kredyty, czyli nieco ponad „kilkadziesiąt”. Limit 3 prób wyczerpany, nowe zużycie 0.

## Powód zwrotu
Uwaga o urwanym końcu nie jest naprawiona. Raport i meta podają nieprawdziwy pomiar. W tym stanie nie pokazywać właścicielowi jako wyniku.

## Do zrobienia
1. Wygaszenie po normalizacji albo wcześniej. Zmierzyć, wpisać prawdziwy wynik (`_v4`, inwentarze z kopią).
2. Poprawić meta i raport.
3. Nową próbę ElevenLabs robić tylko za zgodą właściciela.
4. `E01_ujecia_dopasowane_do_audio.json` wskazuje stary plik. Zgłosić osobno.
