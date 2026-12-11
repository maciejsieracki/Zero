# EVAL klipy sceny 8, część 1 (UJ9-01 do UJ9-08)

Kolejność: karta i prompt (spec_sc8_flash480.json, FC_SC8_START, plan), klatki START/KONIEC z karty, klatki klipu (start, 25/50/75%, koniec; spore wady co 0,2-0,5 s, zbliżenia ust), dopiero potem RAPORT_GEN_SC8.md. SHA-256 (16 znaków): 01 53554d6a53cfa4d5, 02 65bc190016fa71c1, 03 97098dc992d0050b, 04 6efbd7afe613351b, 05 f14bc1cfa84322e1, 06 9c6c441b9d6b3e35, 07 fc6f8a7ab0f94c2e, 08 798a3c23dc49a428. Wszystkie: 854x480, 24 kl./s, tylko wideo (brak audio), czas = spec +0,04 s. Skala, kadr, gest, spojrzenie i drobna mimika pomijalne (ECHO-290/291).

## UJ9-01: PASS
Szeroki kadr jak START: zielona mapa Polski, szafa zamknięta, okna z prawej, drzwi szklane zamknięte, puste biurko obok Marty. Tomek wskazuje mapę (1,2-2,2 s) i opuszcza rękę; Marta patrzy na ścianę i wraca do monitora. Usta zamknięte, brak cięć i dopisów, anatomia w normie, lekkie dozwolone najechanie.

## UJ9-02: PWN
Dyżurna sama, kucyk, kremowa bluzka, jedna osoba, kamera stała, tło bez drzwi. Ręka w górę ok. 1,4 s, opada po ok. 5,3 s, wzrok w lewo. Uwaga (wymóg karty, ruch ust): usta ruszają się 1,6-2,2 s i 2,8-3,8 s, pauza 3,9 s zgodna, ale okno do 5,03 s nie ma ruchu ust od ok. 3,9 s (brakuje ok. 0,65 s końcówki kwestii). Pozostałe usta zamknięte. Nie wymaga regeneracji; FC rozstrzyga, czy końcówka wchodzi w tolerancję.

## UJ9-03: PASS
START i KONIEC zgodne: Marta odwraca głowę, długopis na biurko, wstaje, krzesło odjeżdża i zostaje, dwa kroki w lewo za oparciem pustego krzesła, ręka nad słuchawką. Kamera nieruchoma, pokój i tło stałe, tło nikt nie wstaje, drzwi zamknięte. Brak deformacji i przenikania mebli.

## UJ9-04: FAIL
Pokój, kostium i telefon zgodne ze STARTEM, anatomia dłoni dobra. Wada: ruch ust jest przesunięty o ok. +1,5 s. Słuchawka dochodzi do ucha ok. 2,0 s (karta 1,2 s), a mówi Marta dopiero ok. 3,0-4,4 s zamiast 1,49-2,72 s; w oknie usta zamknięte, a w czasie "słuchania" (3,0-5,0 s) mówi bez głosu. Rozjazd z nagraniem rzędu 1,5 s (norma ok. 0,2 s).
Naprawa: lokalnie tylko przez przesunięcie głosu o ok. +1,5 s w montażu (zmiana osi i rytmu, decyzja orkiestratora; przycięcie początku zrywa ciągłość z UJ9-03). Inaczej regeneracja ok. 0,34 USD.

## UJ9-05: FAIL
Zbliżenie Marty, jedna osoba, słuchawka przy prawym uchu, tło nieostre, ciągłość OK. Wada: karta każe mieć usta zamknięte przez cały klip, a Marta od ok. 4,7 do 7,4 s wyraźnie porusza ustami (otwarte, widać zęby) w ciszy. Czysto zamknięte: 0-4,6 s i od 7,6 s do końca.
Naprawa: lokalnie 0-4,6 s plus 7,6-9,04 s (ok. 6 s; twarz prawie nieruchoma, cięcie ledwo widoczne), kosztem 3 s krótszego ujęcia (decyzja, czy oś to znosi). Inaczej regeneracja ok. 0,61 USD.

## UJ9-06: PWN
Ekstremalne zbliżenie twarzy, słuchawka, jasne okno, kamera stała, jedna osoba, brak artefaktów, mrugnięcie w środku. Uwaga (wymóg karty): w oknie 1,51-1,94 s ("jedno ciche słowo") usta pozostają zamknięte (0,43 s), reszta klipu zamknięta zgodnie z kartą. Mała wada, bez regeneracji.

## UJ9-07: PWN
Zbliżenie z boku, telefon u dołu po lewej, Marta po prawej, jedna osoba. Słuchawka odłożona (od ok. 3,7 s w ręku, ok. 5,0 s na widełkach, widocznie), ręka zostaje na niej. Uwaga (wymóg karty): usta ruszają się w 1,4-2,2 s, a w drugiej części okna (2,6-3,48 s) są zamknięte (brak ok. 0,9 s ruchu). Poza oknem zamknięte. Do oceny FC.

## UJ9-08: PASS
Dwójka: Tomek idzie środkowym przejściem w stronę kamery (cztery kroki, anatomia i chód naturalne), zatrzymuje się ok. 1 m na lewo od Marty, Marta odwraca głowę. Ostatnia klatka zgodna z KONIEC. Pokój, okna, szafa, mapa zielona; nikt w tle nie wstaje. Dłoń Marty spoczywa na telefonie do ok. 3 s (gest, pomijalne).

## Zestawienie
| ID | werdykt | uwaga |
|---|---|---|
| UJ9-01 | PASS | zgodne z kartą |
| UJ9-02 | PWN | brak ruchu ust w końcówce okna |
| UJ9-03 | PASS | START/KONIEC zgodne |
| UJ9-04 | FAIL | usta o ok. 1,5 s za późno; lokalnie przesunięcie głosu lub regen ok. 0,34 USD |
| UJ9-05 | FAIL | ruch ust 4,7-7,4 s w klipie bez mowy; lokalnie cięcie do ok. 6 s lub regen ok. 0,61 USD |
| UJ9-06 | PWN | usta nie ruszają się w oknie słowa |
| UJ9-07 | PWN | druga część okna bez ruchu ust |
| UJ9-08 | PASS | zgodne ze START/KONIEC |
