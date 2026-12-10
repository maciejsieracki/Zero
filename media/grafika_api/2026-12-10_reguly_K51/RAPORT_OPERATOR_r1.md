# RAPORT OPERATOR r1 — GRAF-API-007-reguly-K51-miara-ust

STATUS: WYKONANE DO OCENY (nie oceniam jako przyjęte; bez commita)
TEMAT: GRAF-API-007-reguly-K51-miara-ust
GOAL: miara ust K-17/K-51 = szerokość od kącika do kącika w eksporcie 1920×1080, ok. 40 px; ok. 29 px w ujęciach dwuosobowych z „usta małe” (ECHO-226); ślad „było → jest” z 48eb079.

## ZMIANY (nowe brzmienie we wszystkich miejscach: „szerokość ust od kącika do kącika ≥ ok. 40 px w eksporcie 1920×1080; ok. 29 px w ujęciach dwuosobowych, w których karta przewiduje „usta małe” (ECHO-226)”)
- docs/produkcja/REJESTR_BLEDOW_E01.md:168 (B-112, „JAK SPRAWDZIĆ”): było „wycinek ≥ ok. 40 px wysokości” → jest nowe brzmienie; ślad w tej samej komórce.
- REJESTR_BLEDOW_E01.md:425 (dopis do B-112): było „wycinek ust ≥ ok. 40 px wysokości w 1920×1080” → jest nowe brzmienie; ślad na końcu akapitu (z informacją o poprawie wiersza B-112).
- docs/produkcja/CHECKLISTY_KONTROLI_E01.md:232 (K-51): kol. 2 było „sprawdź wysokość wycinka ust…” → „sprawdź szerokość ust (od kącika do kącika)…”; kol. 3 było „Zmierz wysokość obszaru ust… (od górnej krawędzi wargi górnej do dolnej…)… < ok. 40 px” → nowe brzmienie, „usta poniżej progu”. Pełny stary tekst w śladzie w kol. 3.
- docs/produkcja/wideo/INSTRUKCJA_generowania_i_weryfikacji_klatek.md:197 i :199 (§11, dopis B-112/K-17): „wysokości/wysokość ust” → nowe brzmienie; „< ok. 40 px” → „poniżej progu”; ślad w każdej linii.
- KOREKTA (decyzja zlecającego, wariant A): CHECKLISTY:54 (K-17) było „(nie zasłonięte, ≥ ok. 40 px)” → jest „≥ ok. 40 px szerokości ust od kącika do kącika w eksporcie 1920×1080; ok. 29 px w ujęciach dwuosobowych z „usta małe” w karcie (ECHO-226)”; ślad + 48eb079.
- KOREKTA: REJESTR:425 nagłówek dopisu: było „wiersz B-112 bez zmian” → jest: wiersz B-112 zmieniony co do miary ust (48eb079).
Skutki bez zmian: mowa + poniżej progu = BLOCK (B-112); bez mowy tylko „zamknięte i nieruchome”.

## TESTY
- grep całych plików (wysoko|K-17|K-51|B-112|usta|ust |px przy ustach|ECHO-226): miejsca z miarą ust = 5 powyżej + K-17:54 (bez „wysokości”).
- `git diff --stat -- docs/`: 3 pliki, 6 linii; 6 dodanych linii z 48eb079.
- 48eb079: każda zmieniona linia (REJESTR 2, CHECKLISTY 1, INSTRUKCJA 2).
- Kolumny (split po `|` bez `\|`): B-112 10 = nagłówek 10; K-51 5 = 5; K-17 5 = 5.
- „wysoko” przy ustach: tylko w śladach „było” (REJESTR:394 i CHECKLISTY:210 to „Ustaw… wysokość” kamery — poza tematem).

## BLOKADY
Brak (pytanie o K-17 rozstrzygnięte: wariant A).

## NASTĘPNY KROK
Evaluator r1 (osobny subagent).

DEPLOY/PUSH: NIE WYKONANO
