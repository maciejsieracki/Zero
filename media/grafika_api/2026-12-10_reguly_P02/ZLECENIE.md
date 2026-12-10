# GRAF-API-003-reguly-P02 (sesja graficzna)

WYZWALACZ: polecenie właściciela 2026-12-10: „Jeżeli znajdziesz nowe błędy, to trzeba je opisać i prowadzić do reguł zarówno do generowania co robić, czego nie robić, jak i też na co zwrócić uwagę przy weryfikacji. Trzeba zaktualizować potem pliki.” Źródło błędów: FC_P02.md (GRAF-API-002, commit f566db1), punkt 7: 4 nowe błędy.
GOAL: każdy z 4 nowych błędów z FC_P02 jest wpisany do rejestru błędów E01 i ma regułę generowania (rób / nie rób) oraz regułę weryfikacji (jak wykryć) w checklistach i w instrukcji generowania i weryfikacji klatek.
KONIEC: PRAWDA, gdy dla każdego z 4 błędów: (1) w REJESTR_BLEDOW_E01.md jest nowy wpis z kolejnym wolnym numerem B-xxx, opisem, klatkami P02, przyczyną i odnośnikiem do FC_P02; (2) w CHECKLISTY_KONTROLI_E01.md §5a (oraz w tabeli pokrycia, jeśli ją prowadzi) jest punkt weryfikacji wskazujący ten B-xxx; (3) w INSTRUKCJA_generowania_i_weryfikacji_klatek.md jest reguła „rób / nie rób” przy generowaniu i „sprawdź” przy weryfikacji wskazująca ten B-xxx; (4) żadna istniejąca treść nie została usunięta ani przeredagowana (tylko dopisy).

ALLOWLISTA (wersje bazowe z claude/friendly-franklin-mn4e88 w chwili startu):
- docs/produkcja/REJESTR_BLEDOW_E01.md — tylko dopisy nowych wpisów
- docs/produkcja/CHECKLISTY_KONTROLI_E01.md — tylko dopisy w §5a i w tabeli pokrycia
- docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md — tylko dopisy
- media/grafika_api/2026-12-10_reguly_P02/ (zlecenie, EVAL, FC, raport)
ZAKAZANE: usuwanie/przeredagowanie istniejących reguł, autobot/DECYZJE.md, karty ujęć i brief (pytania o rozstaw krzeseł i próg ust K-17 to decyzje właściciela, nie reguły), sekrety, płatne API.
BAZA: claude/friendly-franklin-mn4e88 (pliki pobrane na claude/grafika-api); scala orkiestrator.

ROLE: Operator (subagent) → Evaluator (osobny subagent) → Final Control (osobny subagent). Limit: 1 + 5 rund.
REGUŁY PRZECIW SAMOOSZUKIWANIU: reguła musi dać się sprawdzić na obrazie (konkretny sposób: kadr, porównanie z sąsiednim ujęciem, pomiar), nie ogólnik typu „uważaj na…”; numer B-xxx sprawdzony jako wolny w aktualnym rejestrze; żaden z 4 błędów nie może być w rejestrze już opisany (jeśli jest — dopis do istniejącego wpisu zamiast nowego numeru, z uzasadnieniem).
RUNDA: 1 z 6
DEPLOY/PUSH: NIE WYKONANO
