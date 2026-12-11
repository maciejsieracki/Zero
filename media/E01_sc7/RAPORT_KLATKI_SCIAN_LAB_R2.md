# Raport R2: poprawki klatek ścian LAB po EVAL, scena 7 (ECHO-366)

**Status: po operatorze, niezatwierdzone.** Evaluator niezależny. Nic nie wysłano właścicielowi.

## Koszt
Jedno wywołanie płatne (W3 r3): **0,051 USD** (limit 0,10; dry-run przed wywołaniem). Razem 0,231 z 0,36 USD. Poprawki lokalne: 0 USD. Skrypty: `pokoje/klatki_scian_LAB_lokalny.py`, `pokoje/klatki_scian_LAB_W3_r3_gen.py` (wzór: `klatki_scian_LAB_gen.py`, bez zmian). Rejestr i log uzupełnione.

## Wyniki (`pokoje/`, kopie w `pokoje/podglad/`)
1. **LAB_W4_gen_r1_lokalny_v1.png**: lamperia na brzegach W3 i W1 zamieniona na beż (maska gładka); blat rozciągnięty do lewego narożnika; po prawej koniec blatu przy czytelnym filarze (nie dosunięty). Drobne ślady: jasna plama przy lewym grzbiecie blatu, cienka ciemna kreska przy prawym filarze.
2. **LAB_W2_gen_r1_lokalny_v1.png**: klamka na brzegu W3 usunięta, dodane dwa zawiasy od strony narożnika (klamka od zachodu, jak W3 r2). Tablica na brzegu W1 pusta: schemat dołoży się w montażu.
3. **LAB_W3_gen_r3.png** (3/3, ostatnia): drzwi, klamka i zawiasy zgodne, okno W2 z lewej, brzeg W4 beżowy do podłogi, brązowego biurka przy drzwiach brak. **Wada:** szary segment blatu stoi przy ścianie W3, kilkadziesiąt pikseli od narożnika, a nie przy W4: czyta się jako mebel przy drzwiach (ECHO-342/358). Moja ocena: FAIL w tym punkcie; werdykt należy do Evaluatora. Rundy wyczerpane: potrzebna decyzja A/B/C właściciela (kolejna runda ponad limit albo retusz lokalny: usunąć segment, narożnik W3/W4 bez blatu). Próbny retusz ma widoczny szew jasności, więc go nie zapisałem.

## Niezgodność „brązowe szafki”
Mierzone próbki: w UJ8-19 blat jasny (217,180,124), korpusy szafek brązowe (46,34,30); w UJ8-11 blat (221,186,133), front i bok brązowe (47,33,24). Blaty prawie identyczne, brązowe są **tylko korpusy** (szuflady, drzwiczki, boki). To ten sam blat W4 pod innym światłem (ta sama pozycja przy lampie, szafka z wnęką na nogi), nie osobny mebel. Szary w W4 r1 to efekt generacji wg L-D3. W1 i UJ8-11 wymagają retuszu koloru korpusów (decyzja właściciela); nie ruszałem.
