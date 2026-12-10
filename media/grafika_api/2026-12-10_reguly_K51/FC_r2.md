# FC r2 — GRAF-API-007-reguly-K51-miara-ust

Final Control niezależny: w tym temacie nie byłem wcześniej Operatorem, Evaluatorem ani FC. Podstawa: HEAD 09fbeaa gałęzi claude/grafika-api, nota 48eb079. Raporty przeczytałem dopiero po sprawdzeniu plików.

## 1. Zlecenie i licznik — TRUE
- ZLECENIE powstało w 08a8bf0 (14:21:28), a pierwsza praca w 0976913 (14:23:11). `git diff 08a8bf0 HEAD -- ZLECENIE.md` jest pusty, więc GOAL się nie zmienił.
- Licznik się zgadza: ZLECENIE ma „RUNDA: 1 z 6” (stan startowy), FC r1 49e8402 to „1 z 6”, RAPORT_OPERATOR_r2 8271a87 to „2 z 6”, a EVAL_r2 09fbeaa to PASS. Uwaga: pole RUNDA w ZLECENIU nie zostało podbite do 2.

## 2. KONIEC — TRUE
- Grep całych plików (REJESTR 480 l., CHECKLISTY 580 l., INSTRUKCJA 204 l.) znajduje miarę ust w 6 miejscach: REJESTR:168 i :425, CHECKLISTY:54 i :232, INSTRUKCJA:197 i :199 (§11). Każde z nich podaje szerokość od kącika do kącika w 1920×1080: ok. 40 px, a przy „usta małe” ok. 29 px (ECHO-226).
- „wysoko…” przy ustach występuje tylko w śladach „było” (REJESTR:168 i :425, CHECKLISTY:232, INSTRUKCJA:197 i :199). Pozostałe trafienia dotyczą kamery, postaci, spojrzenia, drzwi i twarzy. Wycinek 130×70 px (REJESTR:163, CHECKLISTY:112) służy do pomiaru ruchu, nie jest progiem.
- Każda z 6 zmienionych linii ma ślad „było → jest” i odnośnik 48eb079.

## 3. Przyczyny odrzucenia r1 — usunięte
- REJESTR:425: żywe „wiersz B-112 bez zmian” zniknęło z nagłówka. Fraza stoi już tylko w śladzie „było”.
- CHECKLISTY:54 (K-17): „wariant A” nie występuje. Jedynym źródłem jest „nota 48eb079 (K-17/K-51, wariant C)”. Inne trafienia „wariant A” (REJESTR:422, CHECKLISTY:230) to 581464d/K-49, czyli inny temat.

## 4. Skutki i wierność — TRUE
- Przy mowie poniżej progu zostaje BLOCK (B-112). Bez mowy sprawdza się tylko, czy usta są „zamknięte i nieruchome”. INSTRUKCJA:198 pozostała bez zmian.
- Miara i progi odpowiadają dosłownie 48eb079. Nie ma dodatków. „< ok. 40 px” zmieniono na „poniżej progu”, bo progi są teraz dwa.

## 5. Allowlista i tabele — TRUE
- W docs/ zmieniły się 3 pliki i 6 linii, wszystkie w allowliście. 9d8979f (weryfikacja_D2_eksporty) należy do innego tematu.
- Skrypt dzielący wiersze po `|` z pominięciem `\|` nie znalazł żadnego wiersza niezgodnego z nagłówkiem (REJESTR: 356 wierszy, CHECKLISTY: 458, INSTRUKCJA: 23). B-112 ma 10 kolumn, K-17 i K-51 po 5.

## 6. Najsłabszy element
Pogrubiony nagłówek dopisu B-112 (REJESTR:425) ma w sobie metaślad. Podaje on źródło f1a8ded, a dokumentuje zmianę z 48eb079, więc jest poprawny, ale trudny w odbiorze.

## WERDYKT: PRZYJĘTA (runda 2 z 6)

READY_FOR_DEPLOY: nie wystawiam. Bez commita. DEPLOY/PUSH: NIE WYKONANO.
