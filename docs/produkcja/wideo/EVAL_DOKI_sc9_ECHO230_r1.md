# EVAL DOKI-sc9-ECHO230 — runda 1

Wytwór: commit 32b4416. Sprawdzone na `git show 32b4416` i własnym grepie, bez opierania się na raporcie Operatora.

## Werdykt: PASS-WITH-NOTES

## Kontrola
1. Allowlista: zmienione linie to analiza l. 74, 88, 118(+119), 124(+125) i decyzje l. 35, 145 (+4 linie rozstrzygnięcia), 162 (dawniej 157), 1038 (dawniej 1033) oraz nowy RAPORT_r1. Wszystkie dotyczą D-S9-1/Q45. Poza zakresem nic nie zmieniono.
2. Kryteria 1–5:
   - Grep „D-S9-1|Q45|WSTRZYM|BLOKADA”: w analizie 4 trafienia, w decyzjach 5. Żadne nie wstrzymuje UJ13-07/09 z powodu D-S9-1, poza śladami „było:” i treścią pytania zachowaną dla śladu.
   - Każdy zmieniony wpis podaje ECHO-230 i warunek akceptacji FA przed wideo.
   - Każda zmiana ma ślad „było: …”.
   - Wieku nie podano liczbą.
   - `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: polecenie (błąd) 0.
3. Warunek akceptacji FA zachowano wszędzie. Ślady „było:” są kompletne. ECHO-223 jest dotrzymane.
4. Q55, Q56, Q74 i Q75 są bez zmian. Wiersze D-S9-2…4 nie zmieniły się. LK-05 opisano jako brak danych, nie blokadę. Wyglądu ani inscenizacji nie zmieniono.
5. Usunięto 7 linii i każda ma zastępnik. Usunięte treści („decyzja otwarta…”, „alternatywa: stopklatka”) przeniesiono do śladów „było:”. Nie ma usunięć ponad GOAL.
6. GOAL w raporcie zgadza się dosłownie ze zleceniem.
7. Karta sc8 A0.3 pkt 8 jest teraz zgodna z analizą sek. 6. Analiza l. 26 („Otwarte decyzje | sek. 6”) i l. 24 („brak referencji dwóch dziewczynek”) nie przeczą stanowi, bo braku referencji nikt nie usunął.

## Uwagi
- N1. Decyzje l. 171 (Źródło w bloku Q45, w allowliście) nadal mówią: „Analiza dopisuje »alternatywa: stopklatka w montażu«”. Analiza ma to zdanie już tylko w śladzie „było:”. Przy okazji warto dopisać „(przed ECHO-230)”.
- N2. Decyzje l. 5 podają przykład odpowiedzi „Q45 C”, a Q45 jest już rozstrzygnięte. Przykład myli, ale nic nie blokuje. Linia jest poza allowlistą, więc trzeba to zostawić do osobnego tematu. Tak samo l. 3 („Stan na 2026-12-09, po ECHO-221”).
- N3. Analiza sek. 6 nosi nagłówek „Otwarte decyzje (DO DECYZJI…)”, a wiersz D-S9-1 jest w niej już rozstrzygnięty. Treść jest spójna, nagłówek nie jest. Nagłówek jest poza allowlistą, to drobiazg.
- N4. Decyzje l. 153 („Zgoda na wizerunek dzieci jest otwarta”) to treść pytania sprzed decyzji. Jest jawnie zachowana dla śladu (l. 150). Nie jest to sprzeczność.

## Errata [popr. 2026-12-10, DOKI-sc9-12-KOSMETYKA]
- Kontrola pkt 7: „Karta sc8 A0.3 pkt 8” należy czytać „Karta sc9 A0.3 pkt 8” (plik `KARTY_UJEC_scena8.md`). Literówka wskazana w FC 3eaccdd. Treść i werdykt oceny bez zmian.
