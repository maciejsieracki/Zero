# RAPORT: klatki sc. 7, etap 1B (kuchnia ZWROT + klatki startowe lab), operator

**Status: po operatorze, niezatwierdzone** (czeka na EVAL, FC, ECHO-314). Wideo nie generowano (ECHO-362).

## 1. Kuchnia (lokalnie, 0 USD)
- `KUCHNIA_W4_gen_r1_lokalny_v2.png`: płytki za blatem przy lodówce zamalowane tłem ściany (kubek i słoik zachowane), jasny pasek między kuchenką a blatem przyciemniony, front kuchenki ciepło-ciemnoszary (jak W1 r2, bez niebieskawego odcienia). Skrypt: `klatki_kuchnia_lokalny_r3.py`.
- `KUCHNIA_UJ8-28_START_gen_r1_lokalny_v2.png`: front (drzwi piekarnika) kuchenki z białego na ciemnoszary jak W4; mosiężna rączka zachowana.
- W1 r2: nie zmieniano. FC przyjął ją (PASS) i nie wskazał wyrównania frontu; widać tam jasną ramę piekarnika (do decyzji FC).

## 2. UJ8-24 START r2 (2/3)
`KUCHNIA_UJ8-24_START_gen_r2.png`, jedno wywołanie, dry-run przed nim. Referencje: Vera, W1 r2, W4 lokalny_v2, W2 r2 lokalny_v1. Aga nie jest referencją ani nie występuje w klatce (karta: pusty próg). Widać gobelin, kosz z garnkiem na lodówce, półkę z deskami. Wzrost Very: ok. 1,16 wysokości lodówki (szacunek wzrokowy; poprzednio 1,30), do pomiaru przez Evaluatora.

## 3. Klatki startowe lab (1/3 każda)
Referencje ścian: W1 = UJ8-19 r2 lokalny w wersji szarej (szare_v1, L-D3), W2 lokalny_v1, W3 lokalny_v2.
- `LAB_UJ8-12_START_gen_r1.png` (0:56): zbliżenie Very, za nią tylko tablica (prawy brzeg) i ściana, bez drzwi i biurka (ECHO-358). Światło jaśniejsze niż w oryginale.
- `LAB_UJ8-16_START_gen_r1.png` (1:14): Marek przy tablicy ze stosem kartek, Vera siedzi przy oknach (W2), drzwi W3 z pustą podłogą, bez biurka; szare biurko z lampą poza kadrem (W4 za kamerą).
Skrypt: `klatki_lab_start_gen.py`; log: `log_wywolan_klatki_lab_start.jsonl`.

## 4. Koszt rzeczywisty (wg cennika, rejestr wydatków)
| Pozycja | USD |
|---|---|
| UJ8-24 r2 (4 wejścia) | 0,067 |
| UJ8-12 r1 (2 wejścia) | 0,051 |
| UJ8-16 r1 (5 wejść) | 0,075 |
| Razem w tym etapie | 0,193 |

Kuchnia: 0,480 z 0,50 (zostaje 0,020). Lab start: 0,126 z 0,30 (zostaje 0,174). Rundy: UJ8-24 2/3, UJ8-12 1/3, UJ8-16 1/3.

## 5. Dalej
EVAL wszystkich pięciu klatek, potem FC i pokazanie właścicielowi. Rejestr i logi zgodne z plikami.
