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

## UZUPEŁNIENIE 1 (po starcie Operatora): decyzje orkiestratora 2026-12-10, commit f1a8ded
Ślad korekty: zakres GOAL rozszerzono o reguły z decyzji technicznych, które przyszły w trakcie pracy Operatora.
- Paczka od wykonawcy musi zawierać plik natywny z generatora, maski i łaty retuszu, prompt i negatyw dosłownie, parametry oraz SHA-256 każdego pliku. Brak któregoś elementu daje BLOCK dowodu.
- Eksport z cyfrowego zbliżenia małego wycinka jest zabroniony, jeśli karta tego nie przewiduje.
- Próg ust K-17 według B-112: wycinek ust ma co najmniej ok. 40 px wysokości w 1920×1080. Klatka z mową poniżej progu dostaje BLOCK. Przy klatce bez mowy sprawdza się tylko, czy usta są zamknięte i nieruchome.
- K4: „ok. 0,5 m” oznacza odstęp między środkami siedzisk. To tylko wskazówka weryfikacji, brief i karty zostają bez zmian.
Ponowna ocena UJ8-14 według tego odczytu idzie w temacie GRAF-API-002 (runda 2 węzła b), nie tutaj.

## KOREKTA 2 (po FC rundy 3): skutek braku elementu paczki
Ślad korekty błędu zlecającego. W uzupełnieniu 1 i w poleceniach do Operatora (r1, r3) zlecający wpisał „brak elementu paczki = BLOCK dowodu” i przypisał to decyzji f1a8ded. W f1a8ded tego skutku nie ma. Przeczą mu też FC_P02 (NOWY-3) oraz decyzja orkiestratora 17309b6 pkt 4, według których brak pliku natywnego lub masek to WAIT procesowy.
Decyzja techniczna sesji graficznej, zgodna z 17309b6: **brak któregokolwiek elementu paczki (plik natywny, maski/łaty, prompt i negatyw, parametry, SHA-256) = WAIT procesowy (ECHO-215) do czasu uzupełnienia paczki, nie BLOCK.** Przy skali od ×1 do ×1,5 brak zapisanej skali lub pliku natywnego również daje WAIT procesowy. Skala > ×1,5 bez przewidzenia w karcie zostaje BLOCK (581464d).
