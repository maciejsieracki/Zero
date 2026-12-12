# Raport: kuchnia sc7, runda 2 ścian W1 i W4 (ECHO-382/389)

Operator. Rzut v6, W2v2 r1 (PASS) bez zmian. Obrazy obejrzane po każdym wywołaniu, dry-run przed każdym, jedno wywołanie naraz.

## Wyniki
- **W1v2 r2: kandydat PASS** (`pokoje/KUCHNIA_W1v2_gen_r2.png`). Lodówka w rogu W1/W4, szafka tylko na W4 z przerwą gołej ściany, brak płytek i wnęki, kredens z widocznymi drzwiczkami, stolik z 3 krzesłami, wysokie krzesełko, futryna, kuchenka grafitowo-szara (bez białego frontu). Uwaga dla Evaluatora: po lewej krawędzi jest uskok ściany (płaszczyzna zwrócona do kamery, szarawa), półka z deskami na niej; kuchenka jaśniejsza metalicznie niż w W4.
- **W4v2: FAIL po limicie rund (3/3)**. Poprawione: kadr skośny wzdłuż W4, lodówka w całości, drzwi ku kamerze (W3), szafka prosta, kuchenka ciemna. Nadal wada: na wąskim pasie W1 za lodówką pojawia się OKNO (r2 z firanką, r3 bez), a przy prawej krawędzi ciemna płaszczyzna pierwszego planu. W1 nie ma okna (lista NIE MA). Przyczyna prawdopodobna: okno z referencji pokoju. r3 (`KUCHNIA_W4v2_gen_r3.png`) bliższy rzutowi (przerwa szafka-lodówka większa niż 1,0 m w r2 i r3); r2 gorszy (firanka).
- Prompty: `klatki_kuchnia_gen_v7.py` (W1v2, W4v2 r2), `klatki_kuchnia_gen_v8.py` (W4v2 r3: prawy pas W1 bez okna, trzy cięcia słów, 648 słów); W1v2 645 słów.

## Koszt (limit serii v2 1,00 USD)
Wcześniej 0,129. Teraz: W1 r2 0,051, W4 r2 0,043, W4 r3 0,043 = 0,137. Razem 0,266, zostaje 0,734. Rejestr: 3 wpisy, log: 3 wpisy. Kwoty wg cennika.

## Decyzja dla FC / orkiestratora
1. W1v2 r2 do oceny Evaluatora.
2. W4v2: potrzebna decyzja właściciela: retusz lokalny okna na pasie W1 (maska, nowe zlecenie) albo zgoda na dodatkową rundę z referencją bez okna. W tym zleceniu nie generowano więcej. Klatek UJ8-24/28 nie generowano.
