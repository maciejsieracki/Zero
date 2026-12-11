# RAPORT FALA UJ9-13 START, runda 2 (licznik 1/3 -> 2/3)

## Powód
EVAL_UJ9-13_START_r1 (PASS-WITH-NOTES): ręce skrzyżowane na brzuchu, dłonie rozluźnione (obronnie), kamera ledwo wyżej niż w UJ9-10.

## Karta vs stan wyjściowy
Karta UJ9-13 (KARTY_UJEC_scena6.md, blok 41): start "jak koniec UJ9-10: patrzy w lewo na Tomka"; 0-1,2 s ramiona minimalnie uniesione, palce zaciśnięte; kadr od piersi, z lekko wyższej pozycji, 3/4 w lewo, prawa połowa kadru. UJ9-10 kończy się rękami opuszczonymi poza kadrem.
Rozbieżność: karta nie mówi o rękach opuszczonych w UJ9-13, a plan "od piersi" nie pokazuje dłoni. Interpretacja: ręce opuszczone wzdłuż ciała (ciągłość z UJ9-10), ramiona lekko uniesione, dłonie zaciśnięte w pięści. Aby dłonie były widoczne, kadr poszerzono do "od pasa w górę" (r1 też był od pasa; EVAL uznał to za zgodne).

## Zmiana (tylko prompt UJ9-13_START)
- Gest wprost: ramiona wzdłuż boków, NIE skrzyżowane, ramiona uniesione i napięte, pięści zaciśnięte widoczne przy biodrach.
- Kamera: ok. pół metra nad poziomem oczu, patrzy w dół ok. 15 stopni.
- Avoid: dopisano arms crossed, crossed arms, hands folded on stomach, hands clasped, hands relaxed.
- Zachowano: twarz, sala wg UJ9-10, 3/4 w lewo, okno tylko drzewa i niebo, zakaz szklanych drzwi/paneli i wnęki z turkusową ramką, prawa połowa kadru.
- Refy bez zmian względem r1: pierwszy ref UJ9-10 START r1. UJ9-13_START r1 NIE dopięty (obraz ma pierwszeństwo, a r1 niesie skrzyżowane ręce).
- Prompt: 601 słów (limit 650).

## Wykonanie
- Regeneracja ZLECEN (--zapisz) oraz dry-run: błędy kompletności 0, zadania sieciowe 0.
- Płatna generacja wyłącznie UJ9-13_START, bez blokad i odmów.
- Plik: wyniki/przejecie/UJ9-13_START_5.5_r2.png; r1 nietknięty.
- SHA-256: e230374e2de04db2a1e1b195ad895ece9ab9066065289bb092d1e1e8d03a60f6 (zgodny z rejestrem).
- Koszt: 0,059 USD. Rejestr przed: 12,185 USD.
- Licznik UJ9-13_START: 2/3 (monotonicznie, bez resetu).

## Kontrole
- macierz_zależności check: DIFF RAZEM = 0.
- skan_zestawu: błędów (polecenie) 0.

Obrazu nie oceniam; ocena należy do Evaluatora.
