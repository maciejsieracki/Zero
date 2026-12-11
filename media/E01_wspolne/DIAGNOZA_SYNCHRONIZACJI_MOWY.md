# Diagnoza synchronizacji mowy (Operator, 0 USD, tylko pomiar)

Metoda: początek mowy ze stemu (próg -40 dBFS, ramki 10 ms), położenie stemu w filmie korelacją krzyżową; ruch ust z klatek (różnica w ramce ust i kontrola wzrokowa). Tolerancja ±0,06 s. Filmy nietknięte.

## Systemowo: brak przesunięcia
- Sc.7 v11b/v9 i sc.8 v6: lag stem-film 0 ms.
- Sklejka 7-9: sc.7 od 0,000 s, sc.8 od 147,047 s, sc.9 od 223,353 s; obraz i dźwięk w tych samych punktach. Przenikanie 0,75 s nie przesuwa.
- start_time obrazu i dźwięku 0,000 s, 24 kl./s, 48 kHz; brak różnicy 24/25.
- Edit lista: obraz 83 ms (bufor B-klatek), AAC pomija 21 ms. Odtwarzacz ignorujący edit listę pokaże dźwięk ok. 62 ms (1,5 klatki) przed obrazem: za mało na odczuwalny rozjazd.
- Sc.9 v4: bez mowy; +1,5 s dotyczy efektów.

## Kwestie (mowa minus usta; + = mowa później)
| Scena / kwestia | Czas | Przesunięcie | Przyczyna |
|---|---|---|---|
| 8 S06-004 Marta, UJ9-07 | 34,04 s | +0,62 s (ruch ust od 33,4 s bez dźwięku) | klip ma ruch ust przed mową |
| 8 S06-006 Marta | 47,2-53,3 s | mowa 1,1 s przed ustami (48,33 s); 47,2-48,1 i 49,7-50,7 s Tomek zamknięte usta | głos Marty na ujęciach Tomka |
| 7 P2-013 A Vera | 105,33 s | +0,16 s | rezyduum v7 |
| 7 P2-008 / P2-007 | 57,73 / 45,77 s | -0,15 / -0,11 s | j.w. |
| 7 P2-002, 012, 015, 016 | | ±0,05 s | OK |
| 8 S06-001, 002, 003, 005, 007, 008 | | -0,17...+0,04 s | OK |

Plany ogólne i plecy (sc.7: P2-003, 004, 009-011, 014 Vera) są niemierzalne z ust.

## Wniosek
Nie ma systemowego opóźnienia. Sc.7 mieści się w ±0,16 s (poniżej 4 klatek). Prawdziwy rozjazd: scena 8, UJ9-07 (0,62 s) i S06-006. Skarga może dotyczyć sceny 8 albo planów bez widocznych ust.

## Proponowana naprawa (lokalna, 0 USD)
1. S06-004: przyciąć 14 klatek z początku UJ9-07 i skrócić ciszę przed S06-005; przeliczyć sklejkę.
2. S06-006: audio o +1,0 s lub zamiana kolejności ujęć; odsłuch obowiązkowy.
3. Sc.7: P2-013 A o -0,15 s; P2-007, 008 o +0,1 s (opcjonalnie).
4. Zapytać właściciela o minutę rozjazdu.
