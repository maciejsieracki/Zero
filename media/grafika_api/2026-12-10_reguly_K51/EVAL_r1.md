# EVAL r1 — GRAF-API-007-reguly-K51-miara-ust

Evaluator niezależny (nie Operator). Zakres: `git diff 08a8bf0 0976913`, pliki w wersji 0976913, nota 48eb079. RAPORT_OPERATOR_r1 przeczytany po ocenie.

## Punkty

1. **TRUE.** Grep całych trzech plików (wysoko, 40 px, K-17, K-51, B-112, usta, ust, lip, mouth, szeroko, 29 px). Miara ust występuje w 6 miejscach: REJESTR:168 (B-112), REJESTR:425 (dopis), CHECKLISTY:54 (K-17), CHECKLISTY:232 (K-51), INSTRUKCJA:197 i :199. Wszystkie mają brzmienie: szerokość od kącika do kącika, 1920×1080, ok. 40 px, ok. 29 px przy „usta małe” w ujęciach dwuosobowych (ECHO-226). „wysoko” przy ustach pojawia się tylko w śladach „było”. Inne trafienia „wysokość” (REJESTR:394, CHECKLISTY:15/210: kamera, geometria) dotyczą czego innego. Wycinek 130×70 px (REJESTR:163, CHECKLISTY:112) dotyczy pomiaru ruchu ust, nie progu. B-191 „+40 px” dotyczy referencji. W docs/ brak innych „40 px wysokości”. Treść miary nie wykracza poza 48eb079.
2. **TRUE.** Przy mowie poniżej progu zostaje BLOCK (B-112): K-51, INSTRUKCJA:199, dopis. Bez mowy sprawdza się tylko, czy usta są „zamknięte i nieruchome”: K-51, INSTRUKCJA:199, dopis. Zmiana „< ok. 40 px” na „poniżej progu” wynika z dodania progu 29 px. To nie jest zmiana skutku.
3. **TRUE.** Każda z 6 linii ma ślad „było → jest” i odnośnik 48eb079. Dopis B-112 ma ślad przy frazie „wiersz B-112 bez zmian” (uwaga N1).
4. **TRUE.** `--stat`: 3 pliki docs po 1 linii (2 w INSTRUKCJI i REJESTRZE, 2 w CHECKLISTACH), do tego RAPORT w katalogu tematu. Wszystko jest w allowliście. Diff dotyczy wyłącznie miary ust. K-17 nie zawierał słowa „wysokości”, ale zawierał niejednoznaczne „≥ ok. 40 px”. Jego zmiana opiera się na decyzji zlecającego (wariant A) i jest zgodna z 48eb079 (K-17 = szerokość).
5. **TRUE.** Skrypt dzielił wiersze po `|` z pominięciem `\|`. Wyniki: B-112 ma 10 kolumn (nagłówek 10), K-17 ma 5 (nagłówek 5), K-51 ma 5 (nagłówek 5). Przed zmianą liczby były takie same.
6. **TRUE (z uwagami).** Nie znalazłem sprzeczności merytorycznej co do miary ani progów. Rejestr indeksu w CHECKLISTACH (431, 563) i REJESTR:172 nie podają miary, więc są zgodne.

## Uwagi (kosmetyka)

- **N1.** REJESTR:425: w nagłówku dopisu zostało żywe „wiersz B-112 bez zmian;”. Zaraz po nim jest ślad „było »wiersz B-112 bez zmian« → jest: wiersz B-112 zmieniony”. Nagłówek mówi więc jednocześnie „bez zmian” i „zmieniony”. Kryterium 3 dopuszcza ślad, ale czytelniej będzie usunąć „wiersz B-112 bez zmian; ” przed „ślad:” i zostawić sam ślad. Raport Operatora („jest: wiersz B-112 zmieniony”) sugeruje, że fraza została usunięta, a tak nie jest.
- **N2.** CHECKLISTY:54 (K-17): ślad dodaje „decyzja zlecającego GRAF-API-007, wariant A”. To odnośnik procesowy, nie zmiana treści. Można go zostawić.
- **N3.** REJESTR:416 przypisuje „próg ust K-17” tylko f1a8ded. Nie ma tu sprzeczności, bo próg pochodzi z f1a8ded, a miarę doprecyzowano w 48eb079. Opcjonalnie można dopisać „(miara: 48eb079)”. Ta linia jest jednak poza wąską allowlistą, więc nie jest wymagana.
- **N4.** K-17 ma brzmienie „z »usta małe« w karcie”, a pozostałe miejsca „w których karta przewiduje »usta małe«”. Znaczenie jest równoważne.

## WERDYKT: PASS-WITH-NOTES

Warunek KONIEC jest spełniony. Zalecana poprawka kosmetyczna: N1, czyli usunięcie jednej frazy. Bez commita.
