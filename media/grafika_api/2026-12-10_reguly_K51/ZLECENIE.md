# GRAF-API-007-reguly-K51-miara-ust (sesja graficzna)

WYZWALACZ: decyzja techniczna orkiestratora 2026-12-10, nota 48eb079 (K-17/K-51, wariant C) z poleceniem: „popraw brzmienie B-112 (dopis) i K-51 w swoich rejestrach, ze śladem »było → jest«”. Źródło pytania: GRAF-API-006, EVAL_a, N2.
GOAL: w rejestrze błędów, checklistach i instrukcji miara ust K-17/K-51 brzmi jednoznacznie: szerokość ust od kącika do kącika w eksporcie 1920×1080, próg ok. 40 px, a ok. 29 px w ujęciach dwuosobowych z „usta małe” w karcie (ECHO-226). Każda zmiana ma ślad „było → jest” z odnośnikiem do 48eb079.
KONIEC: PRAWDA, gdy grep „wysokości” w kontekście ust/K-17/K-51/B-112 w trzech plikach zwraca wyłącznie wystąpienia w śladach „było → jest”, a każda zmieniona linia ma ślad i odnośnik 48eb079.
ALLOWLISTA (baza: claude/friendly-franklin-mn4e88, identyczna z claude/grafika-api dla tych plików):
- docs/produkcja/REJESTR_BLEDOW_E01.md: wiersz B-112, dopis do B-112, wpis B-241 i sekcja uzupełnienia tylko tam, gdzie mowa o mierze ust;
- docs/produkcja/CHECKLISTY_KONTROLI_E01.md: K-51 i ewentualne inne miejsca z miarą ust (K-17), jeśli brzmią „wysokości”;
- docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md: §11 w części o ustach;
- media/grafika_api/2026-12-10_reguly_K51/.
ZAKAZANE: zmiany poza miarą ust, DECYZJE, brief, karty, sekrety, płatne API.
ROLE: Operator → Evaluator → FC (osobni subagenci). Limit 1 + 5.
REGUŁY PRZECIW SAMOOSZUKIWANIU: zmiana tylko brzmienia miary, bez zmiany innych progów ani skutków (BLOCK przy mowie, „zamknięte i nieruchome” bez mowy zostają); ślad „było → jest” przy każdej zmianie; grep całych plików, nie tylko znanych miejsc.
RUNDA: 1 z 6
DEPLOY/PUSH: NIE WYKONANO

## Ślad licznika
Runda 1: FC ODRZUCONA (FC.md). Runda 2: EVAL PASS (EVAL_r2.md), FC PRZYJĘTA (FC_r2.md). Końcowy stan licznika: 2 z 6.
