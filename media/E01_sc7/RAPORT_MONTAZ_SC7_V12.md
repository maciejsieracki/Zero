# Raport montażu sceny 7 v12

Operator, 0 USD. **Status: po operatorze, niezatwierdzone.** Film `montaz/E01_SCENA07_v12_zastepcze_UJ8-09.mp4` (17,4 MB, 146,500 s, 3516 kl., SHA-256 05ddbd72…). v11b bez zmian. Podgląd przed/po: `podglad_v12/`.

## Przeskok i cięcie
Skok różnicy między klatkami: kl. 2086 (86,917 s) = styk UJ8-17 → UJ8-18 (5,6 przy tle 0,5): ten sam kadr z Verą, ale inny render (podłoga, ściana, twarz Marka). Następne ujęcie na Marka zaczyna kl. 2117 (88,208 s; różnica 49).
**Wycięte: kl. 2086–2116 v11b** (31 kl. = 1,2917 s, kl. 0–30 UJ8-18). Samo wycięcie szwu nie usuwa przeskoku, bo oba fragmenty to dwa rendery kadru; reszta UJ8-18 (89 kl.) zostaje. Vera wychodzi za kadrem, słychać drzwi.

## Dźwięk
Ten sam odcinek (62000 próbek) wycięty z każdej ścieżki składowej, w ciszy dialogowej (mowa kończy się 83,94 s, wraca 100,62 s), więc żadne słowo nie jest przecięte. Tło i muzyka: przenikanie 100 ms; efekty: cięcie proste (z drzwi wypada tylko cisza wstępna, −69 dBFS; klik klamki i zatrzask zostają). Mowa nie zmieniła położenia względem ust; przesunięcie −1,2917 s równe w obrazie i dźwięku. Nowa tabela czasów: `montaz/czasy_v12.csv`.

| Zdarzenie | v11b | v12 |
|---|---|---|
| UJ8-19 | 91,917 | 90,625 |
| P2-012 | 100,697 | 99,405 |
| P2-013 | 105,333 | 104,041 |
| P2-016 | 124,092 | 122,800 |
| P2-018 | 135,622 | 134,330 |
| koniec | 147,792 | 146,500 |

## Pomiary
−21,7 LUFS (cel −20,5; wyjątek jak v11b, +1,2 dB daje TP −0,7), TP −1,9 dBTP. Obraz i dźwięk 146,500 s.
Części wspólne: PCM s16 z AAC, 0–86,73 s, hash 18186f48… = v11b; po cięciu źródło FLAC (e4a2d872…) bit w bit z v8, AAC SNR 39 dB (inne ramki). Klatki od kl. 2117 v11b = kl. 2086 v12 (różnica 0).

## Pliki
`montaz/zloz_sc7_v12.py`, `czasy_v12.py`, `dzwiek_v12_parametry.json`. Macierz: DIFF RAZEM=0; skan zestawu: kod 0.
