# Raport: klatki referencyjne ścian laboratorium, scena 7 (ECHO-366, 367 P18 = A)

**Status: po operatorze, niezatwierdzone.** Evaluator niezależny. Nic nie wysłano właścicielowi.

## Koszt rzeczywisty (wg cennika, zapis w rejestrze wydatków)
Cztery wywołania, **0,180 USD** z limitu 0,36 USD:
- W4 r1: 0,043 (1 referencja)
- W2 r1: 0,043 (1 referencja)
- W3 r1: 0,051 (2 referencje), r2: 0,043 (1 referencja)

Jedna ściana naraz, najpierw dry-run. Skrypt: `pokoje/klatki_scian_LAB_gen.py`, log `pokoje/log_wywolan_klatki_scian.jsonl`. Zużyte rundy: W4 1/3, W2 1/3, W3 2/3.

## Klatki (`media/E01_sc7/pokoje/`, kopie w `pokoje/podglad/`)
- **LAB_W4_gen_r1.png**: szary ciągły blat z lampą i kartkami, szare szafki, bez drzwi, tablicy i postaci; po bokach paski sąsiednich ścian. Uwaga dla Evaluatora: w blacie widać uskok i wnękę na nogi (ciągłość L-D1), a narożniki wyglądają jak wnęki.
- **LAB_W2_gen_r1.png**: dwa okna, drewniany stolik z lampą; z lewej brzeg W1 (tablica, krzesła), z prawej brzeg W3 (drzwi). Bez postaci.
- **LAB_W3_gen_r1.png**: NIEUDANA (powtórzyła W1: tablica, bez drzwi). Zostawiona jako ślad, nie używać.
- **LAB_W3_gen_r2.png**: drzwi z klamką po lewej od środka kadru, okno W2 z lewej, brzeg blatu z lampą z prawej, pusta podłoga, bez postaci. Uwaga: brzeg W4 po prawej wygląda na drewniany, nie szary.

## Dane wejściowe
Istniejące W2 (wycinek, niska rozdzielczość, czarne pasy) i W3 (z postaciami) nie spełniały wymogu, więc wygenerowane. Referencje: UJ8-19 (r2, lokalny) dla W4 i W2, UJ8-11 (r2) dla W3 r2. Prompt zawiera rzut tekstem, numer ściany i listy JEST/NIE MA z `POKOJ_LAB_sc7.md`.

## Do oceny
Zgodność z rzutem, szarość szafek, ciągłość blatu W4, kolor brzegu W4 w W3.
