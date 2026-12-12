# FC: ściany kuchni sc7, etap 0C (ECHO-380/381/383)

**Werdykt: ZWROT** do operatora. Etap niekompletny. Płatna generacja wstrzymana, pliku zgody nie zakładać (limit 1,00 USD z ECHO-382 już jest, brakuje tylko odbioru etapu 0).

## Potwierdzone
- Uwagi ECHO-380 i rozstrzygnięcia ECHO-383 są w tabeli v4, na rzucie i w promptach. Błędy 0B usunięte: kuchenka opisana na skraju R1, stół poza R4.
- Dry-run: 0 zadań sieciowych, zgoda BRAK, 0,837 USD przy 3 rundach. DIFF RAZEM = 0, skan: kod 0.

## Powody zwrotu (sprawdziłem geometrię SVG sam, EVAL 0C FAIL się potwierdza)
1. Trzecie krzesło (537–573, 457–493) leży poza wachlarzami R1 i KA. Najbliższy róg jest pod kątem -30,6° (R1) i -31,2° (KA), a brzegi kadrów to -30,6° i -30,0°. Prompty W1, UJ8-24 i UJ8-28 każą pokazać trzy krzesła.
2. W R4 promień przez róg szafki (254, 302) trafia front lodówki przy x≈221. Szafka zasłania więc dół frontu na szerokości ok. 35%. Prompt W4 mówi „nothing covers it”, a ECHO-380 też tego wymaga.
3. Drobne: dywanik „striped” w W1/W4, „patterned” w W2.

Potem ponowny EVAL i FC.
