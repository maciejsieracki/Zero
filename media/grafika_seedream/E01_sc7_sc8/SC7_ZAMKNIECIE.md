# Scena 7 ponownie otwarta · 2026-12-13

Decyzja Macieja po przeglądzie plansz wycofuje trzy pozycje. Z poprzednich 35 pozostają 32 z dotychczasowymi zastrzeżeniami. Poniższe zamknięcie jest historyczne.

- UJ8-16 START · `UJ8-16_START_5.5_r2.png` · ODRZUCONE. Wykonać ujęcie ponownie. Przy prawej ścianie na pierwszym planie nie może być ani biurka, ani stojącego przy nim mężczyzny. Biurko znajduje się przy innej ścianie. Przed ponownym wykonaniem potwierdzić położenie biurka i postaci na rzucie laboratorium.
- Plansza 20 · UJ8-18 START · ODRZUCONE. Laboratorium, obie osoby odwracają głowy. Powodu nie podano. Decyzja nie obejmuje UJ8-17 KONIEC.
- Plansza 23 · UJ8-21 START · ODRZUCONE. Przy kuchence brakuje Marty. Piekarnik różni się od późniejszego. Przy korekcie porównać ustawienie postaci i wygląd kuchenki z UJ8-20, UJ8-22, UJ8-23 i UJ8-24.

Identyfikacja według treści podglądów. SHA-256 dotyczą plików z zestawienia Git, nie zrzutów ekranu.

- 18S `6a15495bca6bf23d7014157d5027e29f25c917cf7db9620d6d59d02c81f24a1b`
- 21S `1a5497ef021a31395430c3a33074892db872ce4064fe30afc00e8be946000313`

## Archiwum po ECHO-301


**Werdykt: scena 7 zamknięta. 35 z 35 klatek ma obowiązujący plik; brak klatek bez pliku i bez oceny.**

Podstawa: ECHO-295, ECHO-297, ECHO-298, ECHO-301. S = START, K = KONIEC.

klatka|plik|werdykt
---|---|---
01S|UJ8-01_START_5.5_r3_lokalny.png|A
02S|UJ8-02_START_5.5_r3.png|PWN
03S|UJ8-03_START_5.5_r2_lokalny.png|PWN*
04S|UJ8-04_START_5.5_r3_lokalny.png|PWN
05-06S|UJ8-05-06_START_5.5_r3.png|A
07S|UJ8-07_START_5.5_r2_lokalny_v2.png|PWN*
07K|UJ8-07_KONIEC_5.5_r2_lokalny.png|PWN*
08S|UJ8-08_START_5.5_r3.png|PWN†
09S|UJ8-09_START_5.5_r3_lokalny.png|PWN*
10S|E01_SC07_UJ8-10_start_1920x1080.png|A‡
11S|UJ8-11_START_5.5_r2.png|PWN
12S|UJ8-12_START_v6_lokalny.png|PWN*
13S|UJ8-13_START_5.5_r2_lokalny.png|A
14S|E01_SC07_UJ8-14_start.png|PWN‡
15S|UJ8-15_START_5.5_r1.png|PWN
15K|UJ8-15_KONIEC_5.5_r1.png|A
16S|UJ8-16_START_5.5_r2.png|ODRZUCONE (wcześniej PWN)
17S|UJ8-17_START_5.5_r3_lokalny.png|PASS*
17K|UJ8-17_KONIEC_5.5_r2_lokalny.png|PWN*
18S|UJ8-18_START_5.5_r3_lokalny_v2.png|ODRZUCONE (wcześniej A)
19S|UJ8-19_START_5.5_r2_lokalny.png|A
20S|E01_SC07_UJ8-20_start_v3.png|A‡
21S|UJ8-21_START_5.5_r3_lokalny.png|ODRZUCONE (wcześniej PWN*)
22S|E01_SC07_UJ8-22_start_1920x1080.png|A‡
23S|UJ8-23_START_5.5_r2.png|PWN
23K|UJ8-23_KONIEC_5.5_r2_lokalny.png|PWN*
24S|UJ8-24_START_5.5_r1.png|A
24K|UJ8-24_KONIEC_5.5_r1.png|PWN†
25S|E01_SC07_UJ8-25_start_v2.png|A‡
26S|E01_SC07_UJ8-26_start_1920x1080.png|A‡
27S|UJ8-27_START_5.5_r1_lokalny.png|PWN*
27K|UJ8-27_KONIEC_5.5_r2.png|PWN
28S|UJ8-28_START_5.5_r6_lokalny_v4.png|PWN*
29S|UJ8-29_START_5.5_r1.png|PWN†
30S|E01_SC07_UJ8-30_start_1920x1080.png|A‡

Legenda: A = zaakceptowana; PWN = przyjęta z zastrzeżeniem (kosmetyka, bez wpływu na pokój i osoby); PASS = bez uwag. Gwiazdka (*): wersja nowsza zastąpiła starą po Evaluatorze (ECHO-301). Krzyżyk (†): zostaje stara wersja, bo nowsza runda płatna odrzucona (08S r4, 24K r2, 29S r2). Dwa krzyżyki (‡): plik ze starszego potoku, folder `media/grafika_wyniki/E01_sc7_sc8/` (14S: odbiór z wyjątkiem K-52, brak pliku natywnego i masek).

Pozostałe pliki leżą w `wyniki/przejecie/`. Starsze wersje zostają w repo, nic nie nadpisano.

Koszt: 4,060 USD (70 wywołań), w tym 0,281 USD po audycie; zob. KOSZT_SC7.md.
