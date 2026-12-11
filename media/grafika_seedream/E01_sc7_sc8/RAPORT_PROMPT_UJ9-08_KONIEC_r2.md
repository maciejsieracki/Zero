# RAPORT PROMPT UJ9-08 KONIEC r2

Zakres: tylko prompt UJ9-08_KONIEC w prompty_P0_sc7_sc8.py. Bez generowania, sieci i wydatków; rejestr wydatków, licznik rund i zlecenia_seedream_G.py nietknięte.

## Przyczyna r1 FAIL
Ref START (obraz 3) ustawia Tomka daleko, przy szafie. Obraz dominował nad opisem słownym, więc Tomek został na miejscu, a Marta się przesunęła.

## Zmiana promptu
- Wprost określona rola refu START: tylko kamera i sala; Tomek ma teraz stać przy lewej krawędzi biurka Marty, ok. 1 m od niej, duży w kadrze.
- Marta: miejsce ze START (przy telefonie, stopy bez zmian); obraca się tylko głowa i tułów w lewo; ręce opuszczone.
- Tomek: w przejściu przy lewej krawędzi jej biurka, na wysokości jej ramienia, większy niż w starcie, twarzą w prawo, do niej.
- Zachowany operator przy lewym biurku.
- Avoid dopisane: Tomek by the cabinet, Tomek far from Marta, Tomek at the left edge of the frame, Marta moved to the right, glass door, door frame, missing operator, changed monitors.
- Słowa promptu: 641 (limit 650). Bez identyfikatorów, nazw urządzeń i wieku.

## Refy
Bez zmian: TOMEK, UJ915 oraz UJ9-08_START (przyjęty r3_lokalny_v2). Liczba wejść 3.

## Kontrole (z korzenia repo)
- prompty_P0_sc7_sc8.py: OK; ZLECENIA_P0 odświeżone przez --zapisz.
- Dry-run --tylko UJ9-08_KONIEC: gotowa do płatnej generacji, błędy kompletności 0, zadania sieciowe 0, szacunek 0,059 USD (nie wykonano).
- macierz_zaleznosci check: DIFF RAZEM = 0.
- skan_zestawu: błąd 0.
- test_zlecenia_G.sh nie uruchamiany.
