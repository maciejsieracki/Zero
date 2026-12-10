# EVAL PROCES-sc-WIDEO-PRZYG, runda 1

Evaluator (niezależny). Ocena commitu Operatora 6918539 (merge 3f3aa61). Sprawdzone własnymi poleceniami, bez opierania się na raporcie.

## GOAL (dosłownie)
Bramka gotowości ma nowy punkt BG-08 z dowodem, a rejestr błędów E01 ma zapisany błąd sc7–8 (brak specyfikacji wideo i skryptu montażu) z odsyłaczem do BG-08. Dzięki temu żadna następna scena nie przejdzie bramki bez tych plików.

## Kryteria
| # | Kryterium | Wynik | Dowód |
|---|---|---|---|
| 1 | BG-08 w formacie §0 (ID, Sprawdź, Dowód, Rejestr, TAK/NIE) | PRAWDA | 5 kolumn jak BG-01…BG-07; Rejestr = B-244; pole `☐ TAK ☐ NIE` niezaznaczone. |
| 1a | Treść BG-08 pokrywa zlecenie | PRAWDA | `zbuduj_spec_scNN.py` + `spec_scNN_*.json`; dowód: liczba wpisów = liczba ujęć w karcie, suma = oś audio (≤1 klatka); `zloz_scNN.sh --dry-run` kod 0; brak żądań bez `--generuj`; README z kwotą; termin „razem z kartami i audio, przed przyjęciem paczki klatek”. Brak pliku lub dowodu = NIE. Dowody to wyniki poleceń lub ścieżki, więc są wykonalne. |
| 2 | B-244 odsyła do BG-08 i ECHO-251 | PRAWDA | Sekcja „UZUPEŁNIENIE” z tym samym nagłówkiem 10 kolumn co B-243; Punkt = BG-08, Źródło = ECHO-251 i zlecenie; stan: „BG-08 dla sc. 7–8 niezaznaczony”. |
| 3 | Tabela pokrycia B-244 → BG-08 | PRAWDA | Wiersz `B-244 … | sekcja 0: BG-08` w formacie wiersza B-243; lista „10 najczęstszych” nietknięta. |
| 4 | Tylko dodania, tylko allowlista | PRAWDA z uwagą | `git diff 6918539^ 6918539`: 46 dodań, 0 usunięć, 3 pliki (checklista, rejestr, raport). |
| 5 | Macierz DIFF 0, skan 0 | PRAWDA | `macierz_zaleznosci.py check`: `DIFF RAZEM = 0`; `skan_zestawu.py`: `polecenie (błąd)  0`. |

Reguła przeciw samooszukiwaniu: spełniona. BG-08 nie jest oznaczony jako TAK dla sc7–8.

## Uwaga: licznik w podsumowaniu rejestru
Operator dopisał 2 wiersze w „Liczba pozycji wg kategorii” (+1 kategoria, „Razem po dopisie (3) (B-244) = 244”). Nie ma ich w dosłownej allowliście. Uznaję je za wymaganą konsekwencję wpisu B-244, a nie za zmianę zakresu. Bez nich podsumowanie pokazywałoby 243 przy 244 pozycjach, czyli rejestr byłby niespójny. Wzór jest ten sam co przy B-243 („Razem po dopisie (2)”). Zmiana polega wyłącznie na dodaniu wierszy i niczego nie nadpisuje. Na przyszłość: przy dopisach do rejestru allowlista powinna jawnie obejmować licznik podsumowania.

## Werdykt
**PASS-WITH-NOTES.** Poprawka nie jest wymagana. Jedyna nota dotyczy procesu: kolejne zlecenia z nowym B-nnn powinny wpisywać do allowlisty licznik „Podsumowanie” w `REJESTR_BLEDOW_E01.md`.
