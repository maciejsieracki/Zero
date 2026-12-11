# RAPORT POPRAWA SC7 G3 (ECHO-297: UJ8-16 S, 17 S, 17 K, 21 S, 23 S)

Retusz lokalny 0 USD, bez generacji; rejestr wydatków, licznik, prompty i zlecenia nietknięte. Nowe pliki obok starych (stare bez zmian), skrypty retusz_UJ8-17.py i retusz_UJ8-21.py, każdy wynik z .meta.json (SHA-256 wejścia i wyniku), maską i liczbą pikseli z własnego skryptu. Wyniki obejrzane w powiększeniu; nie oceniam ich jako przyjęte, to zadanie niezależnego Evaluatora.

| Klatka | Decyzja | Plik, zmienione px |
|---|---|---|
| UJ8-17 START | nowy plik | r3_lokalny (SHA 8420bc91…): 5 621 px, poza maską 0 |
| UJ8-17 KONIEC | nowy plik | r2_lokalny (SHA dc0584ae…): 12 698 px (półka 6 682, nogawka 6 016), poza maską 0 |
| UJ8-21 START | nowy plik | r3_lokalny (SHA 1a5497ef…): 115 919 px (kuchenka 107 321, arkusze 8 518), poza maską 80 (miękki brzeg wagi) |
| UJ8-16 START | bez zmian | litery A, B, Q to opisy diagramu; spojrzenie i profil to pomijalna kosmetyka (ECHO-290) |
| UJ8-23 START | bez zmian | brak talerza i kubka oraz trzy kartki to drobne wyposażenie; kuchenka zgodna z bazą kuchni |

## Co zrobiono
- 17 START i KONIEC: usunięte skupisko kredy i środkowy kawałek; zostaje jedna biała i jedna żółta przy gąbce. Wypełnienie promieniami do punktu zbiegu linii półki plus ziarno; linia frontu i pasek przy tablicy zachowane.
- 17 KONIEC: jasny pas na prawej nogawce Very zastąpiony kolorem nogawki, kontur zachowany.
- 21 START: korpus kuchenki z białego na ciemnoszary (jak baza i UJ8-23/24); garnek, czajnik, spirale, drewno nietknięte. Dwa luźne arkusze na stole zastąpione blatem.

## Ryzyka dla Evaluatora
- 17: półka w miejscu skupiska gładsza niż reszta, w mocnym powiększeniu miękka plama.
- 21: kuchenka w jednolitym, lekko chłodnym odcieniu; blat w miejscu arkuszy bez wyraźnych słojów; w ręku nadal dwie kartki.

## Wady do rejestru
- UJ8-17 S/K: kreda 1+1 i pas na nogawce usunięte lokalnie; do potwierdzenia Evaluatorem.
- UJ8-21 S: biała kuchenka i luźny arkusz usunięte lokalnie.
- UJ8-16 S, UJ8-23 S: brak wady do płatnej rundy.
- Prompt tylko na wypadek odrzucenia 21 S: „old graphite-grey electric stove, never white enamel; sheets only in the man's hands, none loose on the table".

## Kontrole
macierz_zaleznosci.py check: DIFF RAZEM = 0. skan_zestawu.py: błędów polecenia 0.
