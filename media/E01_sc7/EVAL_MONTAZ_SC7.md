# EVAL montaż sceny 7 v1 bez UJ8-09: FAIL jako film (technika PASS)

Kolejność: oglądałem klatki (co 1 s, przy cięciach, usta co 0,25 s) i mierzyłem, dopiero potem czytałem RAPORT_MONTAZ_SC7. Odsłuchu ani rozpoznania języka nie wykonałem (brak narzędzi ASR); polski wynika z tekstów osi.

## Pomiary (własne)
- Obraz 147,792 s (3547 kl., 854x480, 24 kl./s, H.264); audio 147,792 s (podgląd 147,797 s); AAC 48 kHz stereo. Rozmiar 16,7 MB (podgląd 9,4 MB) ≤ 90 MB.
- Całość -21,8 LUFS (podgląd -21,9), mowa w oknach -20,3 LUFS (cel -20,5 ±1: OK), kwestie osobno -18,4...-21,7. TP -1,3 dBFS, brak przesterów, flat factor 0.
- Audio = miks v6, lag 0 ms. Początek i koniec 18 kwestii zgodne z oknami osi (±0,03 s), kolejność P2-001..018 zgodna z planem, UJ8-09 czarny 43,667-44,833 s (1,167 s) jedyny.
- Ciche luki: tło ciągłe; poniżej -50 dB tylko 0,34 s na starcie i krótko ok. 65 s i 89 s. Cięcia: 28 prostych, skoki tylko na szwach.
- Napisy: tylko "WARSAW. 29 YEARS AGO" 0,5-4,5 s, czytelny.

## Usterki
1. UJ8-04 (22,1-28,5 s): usta ruszają się ok. 2,5 s z 6,4 s kwestii, 23,4-25,1 s zamknięte w trakcie mowy, od ok. 26,9 s obraz martwy z otwartymi ustami do 28,9 s. Najgorszy moment filmu.
2. Rozjazd ust (szacunek wizualny, krok 0,25 s): UJ8-10 start ust ok. +0,65 s, UJ8-12 ok. +0,7 s, UJ8-25 ok. +0,5 s, UJ8-13 ok. -0,4 s; limit karty 0,15-0,2 s. Raport operatora zakłada, że poza 04 i 25 jest dobrze, a ust nie mierzył.
3. UJ8-09: czarny 1,17 s z głosem Very "Co?" wygląda jak błąd, nie rytm; brak łagodzenia (fade, przytrzymanie klatki UJ8-08).
4. UJ8-26: od ok. 126,3 s gwałtowny dryf kamery pod koniec kwestii.
5. Zamrożenia: UJ8-01 i UJ8-19 całe (po 4 s), końcówki UJ8-04 i UJ8-05/06 (ok. 1 s).

## Ocena całości
Ciągłość pokoi i postaci dobra (laboratorium, kuchnia, krzesła, strój). Rytm poprawny: 3 pauzy bez mowy (UJ8-11, 14, 19) oddychają. UJ8-01 i UJ8-19 jako martwe wstawki tablicy działają (symetryczna klamra, tło audio trwa). Psują odbiór UJ8-04, czerń i rozjazdy ust, bo mowa idzie na nieruchomej lub niemej twarzy.

## Werdykt
FAIL jako scena gotowa do FC (rozjazdy ust ponad tolerancję w 4 z 18 kwestii plus UJ8-04). Jako podgląd roboczy do decyzji właściciela (Q25, regeneracja 04, 10, 12) użyteczny, z opisem tych wad. Technika (poziomy, długości, rozmiar, ffprobe) PASS.
