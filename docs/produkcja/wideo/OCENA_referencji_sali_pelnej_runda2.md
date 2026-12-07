# Ocena Evaluatora — ZERO-E01-REF-001-sala-pse-pelna, runda 2 (wersje _v3)

Zasady jak w rundzie 1: oceniane tylko obrazy, w pełnej rozdzielczości, z powiększeniami i mapami różnic. Nie czytałem
raportów Operatora, plików `.meta.json`, logów kosztów ani skryptów. Uwzględniam ECHO-175:
- warianty zero_day są wyłączone z oceny;
- miejsce Marty to prawe krzesło przy przednim centralnym biurku w kamerze glowny;
- w widokach N/E/S/W ma być 0 wolnych krzeseł;
- kamera glowny ma jeden zestaw statystów, według wzoru `PL_mapa_czerwona_v2`.

Wycinki: `/tmp/claude-0/-home-user-Zero/3337db06-529b-5b00-81d6-a0a7013a451d/scratchpad/ewaluator_ref/r2/`.

## Pomiary

- **Kamera glowny, 6 obrazów:** górna część kadru (sufit, telebim, okna, drzwi) jest pikselowo identyczna z oryginałem
  (przesunięcie 0/0, 0% zmian w górnych 4/8 kadru). Telebim się nie zmienił.
- **Zestaw statystów:** we wszystkich 6 obrazach ten sam co we wzorze `PL_mapa_czerwona_v2`.
- **Widoki N/E/S/W:** `_v3` to `_v2` z jedną lokalną łatą (ramki zmian, które zmierzyłem: N ok. x 1665–2238,
  E ok. x 777–1197, S ok. x 1478–1875, W ok. x 1575–1934). Uwagi z rundy 1 do reszty kadru pozostają ważne
  (W bez PL: kadr −6 px; E bez PL: dodana roślina; S: sufit przerysowany).
- **Przeniesiony refleks od czerwonej mapy:** narożnik blatu przedniego centralnego biurka (ok. x 785–860, y 995–1035)
  ma przesunięcie R−G o +11 do +15 w każdym wariancie z inną mapą lub innym światłem. Na powiększeniu widać różowy
  połysk na krawędzi blatu, a w PL_popoludnie także różową smugę na podłodze przy cokole (ok. y 1230). Oryginały
  tego nie mają; to refleks z wariantu czerwonego.
- **Kolor i skala wklejonych postaci:** poza tym zgodne. Nie znalazłem sobowtórów Marty ani Tomka (kobieta z kokiem
  z PL_glowny_v2 zniknęła). Nikt nie stoi ani nie chodzi.

## Kamera glowny — wspólna wada miejsca Marty

We wszystkich 6 obrazach i we wzorze krzesło Marty (ok. x 1570–1780, y 990–1290) jest **półprzezroczyste**: przez
oparcie i podstawę widać szuflady i linie biurka. Jest też **w ok. połowie zasłonięte** głową i plecami siwego
mężczyzny na pierwszym planie. Na pełnym kadrze puste krzesło ledwo się czyta, a ECHO-175 wymaga, żeby było
wyraźnie wolne i widoczne. Do tego dochodzi różowy refleks na narożniku blatu.

**Jedna poprawka (dla wszystkich 6 obrazów):**
1. Wkleić krzesło Marty z oryginału z pełnym kryciem, z maską siwego mężczyzny bez półprzezroczystej otoczki.
2. Przesunąć mężczyznę w prawo, na jego oryginalne duże krzesło, tak żeby oparcie krzesła Marty było odsłonięte.
3. Narożnik blatu przywrócić z oryginału danego wariantu.

## Werdykty

| # | Obraz _v3 | Werdykt | Uzasadnienie |
|---|---|---|---|
| 1 | PL_glowny | NIEUDANA | krzesło Marty półprzezroczyste i w połowie zasłonięte; różowy refleks |
| 2 | PL_popoludnie | NIEUDANA | jw. + różowa smuga na podłodze |
| 3 | PL_mapa_pomaranczowa | NIEUDANA | jw. |
| 4 | PL_mapa_czerwona_v1_mapa_pomaranczowa | NIEUDANA | jw. (biurko z rundy 1 naprawione) |
| 5 | glowny | NIEUDANA | jw. (lewitująca kartka i cokół z rundy 1 usunięte) |
| 6 | wariant_swiatla | NIEUDANA | jw. |
| 7 | PL_widok_N | OK | przednie krzesło zajęte, łata czysta |
| 8 | widok_N | OK | jw. |
| 9 | PL_widok_E | OK-Z-UWAGĄ | łata czysta; osoby w lewym rzędzie w głębi nadal „wiszą” przed oparciami |
| 10 | widok_E | OK-Z-UWAGĄ | łata czysta; dodana roślina z v2 |
| 11 | PL_widok_S | OK-Z-UWAGĄ | biurko przy drzwiach zajęte; 3 oparcia w środkowym rzędzie nierozstrzygalne (opis niżej) |
| 12 | widok_S | OK-Z-UWAGĄ | jw.; jedno oparcie nierozstrzygalne (ok. x 1186–1258, y 794–825) |
| 13 | PL_widok_W | NIEUDANA | duch starego krzesła: półprzezroczyste oparcie, podłokietnik i kółko na prawo od blondynki (ok. x 1895–1980, y 975–1440) |
| 14 | widok_W | NIEUDANA | duch starego krzesła na prawo od mężczyzny w zielonej koszuli (ok. x 1885–1965, y 975–1440) |

**Krzesła nierozstrzygalne w widoku S:**
- PL_widok_S: ok. x 1117–1180, x 1185–1255 i x 1410–1495, y 777–827.
- widok_S: ok. x 1186–1258, y 794–825.

Te puste z wyglądu oparcia stoją każde na lewo od osoby zwróconej w prawo, do monitora. Najpewniej to jej krzesła,
ale nie da się tego rozstrzygnąć i nie liczę tego na korzyść.

**Poprawka dla 13–14:** przed wklejeniem postaci zamalować stare krzesło tłem (blat, szafka, podłoga) albo posadzić
postać dokładnie w oryginalnym krześle.

## Czy GOAL jest spełniony

**Nie.**
- Kamera glowny ma jeden zestaw statystów i dokładnie jedno wolne miejsce, ale miejsce Marty nie jest wyraźnie
  widoczne (półprzezroczyste i zasłonięte), a wszystkie warianty z inną mapą mają przeniesiony różowy refleks.
- Widoki N i E spełniają ECHO-175 (0 wolnych). S spełnia z zastrzeżeniem nierozstrzygalnych oparć. W ma artefakt
  ducha krzesła.

Wynik: 2 OK, 4 OK-Z-UWAGĄ, 8 NIEUDANYCH.
