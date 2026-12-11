# Raport: sklejenie scen 7, 8, 9

Status: niezatwierdzony do czasu Evaluatora i FC; zlecone pokazanie właścicielowi na jego polecenie (ECHO-348). Koszt 0 USD, praca lokalna.

| Scena | Wersja źródłowa | Początek w filmie | Status | SHA-256 wejścia |
|---|---|---|---|---|
| 7 | v7 (zastępcze UJ8-09) | 0:00 | niezatwierdzony | dd8bea50b811 |
| 8 | v6 z dźwiękiem | 2:27 | niezatwierdzony | c672479501f7 |
| 9 | v3 z dźwiękiem | 3:43 | niezatwierdzony | 74cb93be2708 |

Wyjście (pełna wersja, kopia do testów identyczna): SHA-256 cbcd0679d73e. Skróty to pierwsze 12 znaków.

## Wykonanie
- Przejścia: przenikanie obrazu i dźwięku 0,75 s (równa moc), bez klików; szwy w ciszy tła.
- Poziomy: scena 8 podniesiona o 2 dB (szczyt sceny 7 to już -1,1 dBFS, więcej nie dało się dać bez limitera). Scena 7 i 9 bez zmian; scena 9 bez mowy, tła nie podbijano.
- Wynik: 854x480, 24 kl./s, 280,3 s, 33,6 MB. Szczyt -1,2 dBFS (spełnia ≤ -1). Głośność całości -23,2 LUFS.

## Odstępstwo
Mowa nie jest równo -20,5 LUFS: całość scen 7 i 8 mierzona integralnie to -21,7 i -24,2 (po korekcie ok. -22,2). Pełne wyrównanie wymagałoby limitera na mowie. Do decyzji Evaluatora.

Znane punkty: media/E01_ADAM_do_testow/E01_SCENY_07_08_09_znane_punkty.md
