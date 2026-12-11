# EVAL UJ13-07 START: retusz lokalny (a) i (b)

Koszt 0 USD, bez generacji. Wejście: karta UJ13-07, KONTEKST FA, zaakceptowana klatka UJ13-06 START v2, zasady oceny klatek (WYBORY_TRWALE). Obrazy oglądane w całości, w powiększeniach (dłoń, kciuk, paznokieć, łuk dłoni, lampa) i z podbitą jasnością.

## Weryfikacja własnym skryptem
- SHA-256 wejścia, obu wyjść i obu masek zgodne z .meta.json.
- Piksele poza maską: (a) 0 zmienionych, (b) 0 zmienionych. Zakres zmian (a) x 1827-1934, y 0-89; (b) x 677-1934, y 0-1199.

## (a) `_lokalny`, tylko abażur
Abażur w tle bliższy kopułce; przy powiększeniu lekka nierówność lewej krawędzi i ciemny garb, przy pełnym kadrze niewidoczne. Reszta identyczna z oryginałem, anatomia dłoni bez zmian. **PWN** (kciuk wciąż przy lewej krawędzi, gest pomijalny).

## (b) `_lokalny_v2`, kciuk przemodelowany
Potwierdzam ryzyka operatora i widzę dalsze: kciuk to długi, równy walec bez stawu, bez fałd, bez nasady w zagłębieniu dłoni; płaski okrągły paznokieć z grubym obrysem, wygląda jak drugi palec wskazujący; kontur grubszy niż u pozostałych palców; łuk dłoni nad nim ma ostrą, sztuczną linię i obcięty, ciemniejszy brzeg; gładka skóra bez ziarna i bez zmarszczek jak reszta dłoni. Dłoń wygląda na posklejaną, anatomia gorsza niż w oryginale, widoczne bez powiększenia. **FAIL** (wada anatomii wg zasad oceny).

## Zalecenie
Obowiązuje **(a)**. Oryginał też przechodzi (PASS), różnica kosmetyczna. (b) odrzucić; poprawny kciuk wymagałby nowej generacji, a gest jest pomijalny, więc bez kolejnej rundy.

## Kontekst dla właściciela
Dwa lokalne retusze zdjęcia dłoni z telefonem. Pierwszy poprawia kształt abażura lampki w tle; wyszedł dobrze i nic innego nie zmienia. Drugi przesuwa kciuk nad przycisk, ale kciuk wygląda sztucznie: gładki, bez stawu, jak doklejony palec. To pogorszyło dłoń, więc go odrzucam. Gest kciuka jest drobny i nie wymaga poprawek.
