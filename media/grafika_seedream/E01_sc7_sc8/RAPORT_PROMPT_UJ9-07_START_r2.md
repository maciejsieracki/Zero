# RAPORT poprawki promptu UJ9-07 START pod rundę 2 (0 USD)

**Zakres:** tylko prompt UJ9-07_START w prompty_P0_sc7_sc8.py. Bez generowania, bez sieci, bez wydatków.

## Podstawa
- FC paczki D i E, r1: ZWROT. Lewa ściana ma szklaną przegrodę z drugą zieloną mapą, czytelną jako drugi telebim; w UJ9-04 jest to ściana panelowa.
- EVAL UJ9-07 r1: PASS-WITH-NOTES, uwaga 1 dotyczy tej samej przegrody. EVAL UJ9-04 r1: układ zgodny z bazą, jeden telebim.
- Obejrzane: UJ9-04, UJ9-05 i UJ9-07 5.5 r1 oraz ref UJ701_ST. Przegroda jest w UJ9-07 r1 po lewej, w UJ9-04 i UJ9-05 jej nie ma.

## Zmiana promptu
- Dopisano opis tła zgodnego z ostatnim załączonym obrazem. Jeden telebim z zieloną mapą i głośnik po każdej stronie. Cała lewa ściana pełna, lita, panelowa, z szafą i rośliną, bez szkła, okna i otworu, bez mapy czy obrazu. Okna tylko z prawej. Operatorzy siedzą, mali i miękcy.
- Dodano zdanie o jednej głównej postaci na pierwszym planie (SC, jak w UJ9-04).
- Do listy zakazów dopisano: glass partition, glass wall, second green map, second screen, second wall screen, reflection of a map.
- Zachowano elementy r1: Marta w prawej połowie, 3/4 w lewo, czarna słuchawka w prawej ręce przy prawym uchu, spiralny przewód do aparatu, puste widełki, ciągłość z UJ9-04 (załącznik).

## Słowa promptu
633 (limit 650). Bez identyfikatorów wewnętrznych, nazw urządzeń, identyfikatorów modeli i wieku dziecka.

## Refy
Bez zmian: MARTA, UJ915, UJ701_ST; załącznik UJ9-04_START.
- ref UJ701_ST (wycinek UJ7-01, same biurka) nie zawiera przegrody. Źródłem błędu jest bazowy widok sali, którego kamera r1 zahaczyła o lewą ścianę.
- Wycinki w ref_pochodne: SALA_POP_BD jest tylko bez drzwi, nie bez przegrody. Żaden gotowy wycinek nie jest wariantem bez przegrody.
- Nowego refu nie dodawałem, bo wymagałby kolejnej pochodnej poza zakresem tego zadania.

## Kontrole (z korzenia repo)
- python3 prompty_P0_sc7_sc8.py: JSON zapisany. Zmienił się tylko wpis UJ9-07_START.
- zlecenia_seedream_G.py --zapisz: ZLECENIA_P0_sc7_sc8.json odświeżony bez edycji ręcznej.
- Dry-run: błędy kompletności 0, zadania sieciowe 0. UJ9-07_START: 4 wejścia, 633 słów, 0,067 USD, czeka na przyjęcie UJ9-04_START.
- macierz_zaleznosci.py check: DIFF RAZEM = 0.
- skan_zestawu.py: polecenie (błąd) 0.

## Nietknięte
zlecenia_seedream_G.py, REJESTR_WYDATKOW_SEEDREAM.json, LICZNIK_RUND_P0.json, inne prompty.
