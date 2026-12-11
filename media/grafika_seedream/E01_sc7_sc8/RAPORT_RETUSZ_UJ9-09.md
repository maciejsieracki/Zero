# RAPORT RETUSZ UJ9-09 START r1 (lokalny, 0 USD)

**Wynik:** wyniki/przejecie/UJ9-09_START_5.5_r1_lokalny.png (+ .meta.json), skrypt retusz_UJ9-09.py (powtarzalny, nie nadpisuje).
SHA-256 wejścia (r1): a23415e1ee1fd57c657f467c6bfaa2b16d23510962e3f387013f775db816f698
SHA-256 wyniku: patrz .meta.json (sha256_wynik).

## Co zrobiono
Szklana ściana z ościeżnicą (x 0-218, y 0-796) zastąpiona gładką, rozmytą ścianą w tonie sali. Dawca z UJ9-08 nie został użyty: kadr UJ9-09 jest ciaśniejszy i silnie rozmyty, a szafa z rośliną stoją już na swoim miejscu tuż na prawo od pasa (x > ok. 216), więc wiarygodne dopasowanie skali wycinka było zbędne i ryzykowne. Zastosowano wariant zapasowy z zadania: kolor i fakturę z sąsiedztwa (czysta ściana), miękki gradient (ciemniej ku lewej krawędzi), ziarno dopasowane do otoczenia, lekkie rozmycie głębi ostrości, przy brzegu maski kolor dopasowany do sąsiedniej kolumny, miękka maska (sigma 9 px po prawej). Brak nowych obiektów. Monitor w lewym dolnym rogu i kontur ramienia Tomka nietknięte.

## Weryfikacja
- Zmienionych pikseli: 162 456; bbox x 0-218, y 0-796. Poza maską (x >= 230 lub y >= 800) zmian 0, reszta identyczna z r1.
- Szkło i ościeżnica: usunięte. Jeden Tomek, jedna Marta (bez zmian).
- Szew: przy pełnym kadrze i w skali 1:1 niewidoczny. W powiększeniu 3x widać bardzo słabą, miękką pionową krawędź przy x ok. 216 (przejście do jasnego okna za rośliną, istniejącego w oryginale) - ocena: akceptowalny.
- Uwaga: za rośliną nadal jest jasny prostokąt okna (x ok. 208-262, y ok. 345-640) - element oryginału, rozmyty, nie ruszony (usunięcie wymagałoby kasowania rośliny).

## Usta Tomka
Pominięte: usta lekko rozchylone w ostrej, bliskiej twarzy; domknięcie wymagałoby dorysowania ust (ryzyko dla twarzy), a retusz nie ma dawcy zamkniętych ust w tym ujęciu. Wada drobna; naprawa tylko przez nową rundę z poprawionym promptem (decyzja orkiestratora).

## Koszt
0 USD, bez sieci.
