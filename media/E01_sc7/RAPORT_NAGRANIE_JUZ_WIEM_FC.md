# FC: nagranie „Już wiem.” (P2-014B, UJ8-23, Marek)

Werdykt: **Z ZASTRZEŻENIEM**. Można pokazać właścicielowi do odsłuchu.

## Sprawdzone
- Wytwór: `media/elevenlabs_nowe/E01/E01-P2-014B_v1.mp3` z wersją surową i `.meta.json`, nowe pliki, nic nie nadpisano, nie zmontowano do filmu.
- Mój pomiar: -20,9 LUFS, szczyt -6,6 dB (limit -1 dBTP), początek mowy 0,14 s. Długość mowy 829-884 ms według meta, 850-930 ms według EVAL1; cel 870 ±60 jest spełniony przy progach -35/-40 dB.
- Głos i ustawienia jak w spec. Próby 2/3, koszt 43 z 500 kredytów, licznik konta się zgadza.
- Raport ma 230 słów (limit 250), EVAL1 daje PASS. Licznik rund: 1 operator i 1 EVAL.
- Macierz zależności: DIFF RAZEM = 0. Skan zestawu: exit 0.

## Zastrzeżenia
- Nikt nie odsłuchał dykcji ani treści (nie było człowieka ani ASR). Rozstrzyga odsłuch właściciela.
- Znacznik próby 2 („slow, unhurried”) wykracza poza spec; zostało to opisane w meta.
- W repo brak logu wywołań, więc nagrania nie da się odtworzyć z logu.
- Głośność -20,9 zamiast -20,5 LUFS. Dostroić w miksie v13.
- Spec nadal ma status DRY-RUN.
