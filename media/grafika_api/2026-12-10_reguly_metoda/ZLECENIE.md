# GRAF-API-013-reguly-metoda-reka-kadr (sesja graficzna)

WYZWALACZ: polecenie orkiestratora 2026-12-10 (wiadomość po FC GRAF-API-009/-010, pkt 4): „Sprawy do tematu reguł (dopisy do B-227 i B-185 oraz nowy błąd »wykonawca zmienia metodę z paczki«) prowadź sama jako GRAF-API-0xx”. Polecenie właściciela: nowe błędy opisywać i zamieniać w reguły dla generowania i weryfikacji.
GOAL: trzy znaleziska z weryfikacji (GRAF-API-006 N1, GRAF-API-009 FC §5) są w rejestrze błędów jako dopis albo nowy wpis, a każde ma regułę generowania (rób / nie rób) i regułę weryfikacji (sprawdź) w checklistach §5a i w instrukcji §11.
ZAKRES:
1. Dopis do B-227: wykonawca zbliża albo przycina kadr wbrew karcie po to, żeby usta przekroczyły próg K-17/K-51 (źródło: GRAF-API-006 EVAL_a N1, FC D2).
2. Dopis do B-185: pomylona ręka. Ramię od strony kamery wzięte za prawą rękę (UJ9-01 r7 i v2, długopis w LEWEJ). Fałszywe TRUE V-22 w EVAL P02-d i przeoczenie w FC_P02 (źródło: GRAF-API-009 FC §5).
3. Nowy wpis (kolejny wolny B-xxx): wykonawca zmienia metodę zapisaną w paczce poprawek, np. łata maską zamiast „full regeneration, no masks” (§3.3(c), §0.4; UJ8-11 v2 „mouth-only”). Reguła weryfikacji: porównać metodę z paczki z MANIFEST/_produkcja.md, ZANIM oceni się piksele; niezgodność metody = FAIL niezależnie od wyglądu (nota orkiestratora: przekazanie Dot 21ffa34).
KONIEC: PRAWDA, gdy dla każdej z 3 pozycji istnieje wpis lub dopis w REJESTR_BLEDOW_E01.md (ze źródłem), punkt w CHECKLISTY_KONTROLI_E01.md §5a (kolejny wolny K-xx) z wierszem w tabeli pokrycia oraz reguła „rób / nie rób / sprawdź” w INSTRUKCJA_generowania_i_weryfikacji_klatek.md §11, a diff jest wyłącznie dopisem.
ALLOWLISTA: docs/produkcja/REJESTR_BLEDOW_E01.md, docs/produkcja/CHECKLISTY_KONTROLI_E01.md, docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md (wyłącznie dopisy) oraz ten katalog.
ZAKAZANE: przeredagowanie istniejących treści, brief, karty, paczki poprawek, DECYZJE, sekrety, płatne API.
ROLE: Operator → Evaluator → FC. Limit 1 + 5.
REGUŁY PRZECIW SAMOOSZUKIWANIU: reguła sprawdzalna (konkretna metoda); numery wolne (grep); nie duplikować istniejących wpisów; tylko dopisy.
RUNDA: 1 z 6. DEPLOY/PUSH: NIE WYKONANO

## Ślad korekty i licznika
- Korekta zlecającego: w pkt 3 sformułowanie „nota orkiestratora: przekazanie Dot 21ffa34” jest błędne. 21ffa34 to dokument wykonawcy (PRZEKAZANIE_DOT) i przykład naruszenia. Źródłem reguły jest wiadomość orkiestratora do sesji graficznej z 2026-12-10.
- Runda 1: EVAL FAIL (źródło reguły). Runda 2: EVAL PASS-WITH-NOTES, FC PRZYJĘTA. Licznik końcowy: 2 z 6.
