# SC10-DOC · kontrola przed generacją

Zakres — dokumentacja. Właściciel Maciej. Źródło 592deb52adf7bef70b8a5c220346471258c4be51. EVAL eval_plansze na 67aaef658093e754ecb922f51fb17530ae09c4ea. Operator uwzględnił ścierkę 08b, kadrowanie 23, ramkę 27–28 i elipsę 43–44. FC fc20solo na d6a6bc1ceebbfb4392e556be22a60a0c6ff7dcd4 potwierdził spójność kart, wyboru i czasów. Wszystkie 20 plików odczytano ponownie z Git i porównano z przygotowaną treścią.

| Próba | Wynik |
|---|---|
| 47 lokalnych PNG względem sum w spisie, wymiary, role | PASS · archiwum v2 z podmianą wyłącznie 20 i 25 na v3 |
| Źródła dodatkowe z Git | 54 pliki z SHA-256, w tym 24 nagrania mowy. Suma potwierdza tożsamość pliku, ocena odsłuchowa pozostaje osobna. |
| Test offline sprawdz.py bez --pliki | PASS · 45 klipów, 4828 klatek, 24 okna |
| Kontrole negatywne na kopii w pamięci | PASS · odrzucono błędny SHA 22, przypisanie pliku 017 oraz lukę osi |
| Długość promptów wc -w | maks. 143 z 650 słów |
| Płatna generacja | WAIT · zero wysłanych zleceń |

Następny etap przed wysyłką — dźwięk 017, reżyseria i kontrola przestrzeni oraz granic, potem bieżąca wycena operatora i decyzja właściciela według [procedury](README.md). Pełny test --pliki wymaga checkoutu z binariami. Wynik dokumentacji nie jest odbiorem filmu.
