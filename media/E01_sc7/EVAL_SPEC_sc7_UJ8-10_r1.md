# EVAL SPEC-sc7-UJ8-10-ODSWIEZ, runda 1 (Evaluator)

**Werdykt: PASS-WITH-NOTES**

Oceniany commit: 2bc0f2e. Pliki oceniane są w HEAD bez zmian od tego commita.

| # | Kontrola | Wynik |
|---|---|---|
| 1 | Allowlista | OK. Commit zmienia 4 pliki: spec, skrypt (w. 35), INWENTARZ (w. 12) i raport. Żaden plik nie został usunięty. Bramka i zlecenie są nietknięte. |
| 2 | JSON | OK. Porównałem pola przed (`2bc0f2e~1`) i po. Zmieniło się tylko `clips[8]` (UJ8-10): START.status, plik, zrodlo_statusu; doszły sha_odbioru i zrodlo_sha; zniknął placeholder; zmieniły się first_frame, bramka_powody i gotowy_do_generacji. Pola top-level (`kontrola`, `zrodla` itd.) i 28 pozostałych klipów są bez zmian. Przebudowałem spec bez `--generuj` w kopii (`git archive 2bc0f2e`) w scratchpadzie: wynik jest bajtowo identyczny (`cmp`). Płatnych wywołań nie było. |
| 3 | first_frame | OK. Plik jest śledzony, sha256 = eed8e95e…b474 i zgadza się z `ODBIORY[('UJ8-10','start')]`. Moje wywołania: `odbior('UJ8-10','start')` zwraca (True, …), `bramka(klip, KARTY_UJEC_P2.md, 'UJ8')` zwraca []. |
| 4 | gotowy_do_generacji | OK. W KARTY_UJEC_P2 A0.2 blokady dotyczą UJ8-09 i UJ8-25…27, UJ8-10 tam nie ma. Kwestii E01-P2-007 nie ma na liście uciętych końcówek. `generate_audio` = false. „WSTRZYMANE” w BRIEF bloku 9 zakazuje regeneracji klatki, nie wideo. Gotowe do generacji przed zmianą: UJ8-22 i UJ8-30. Po zmianie: UJ8-10, UJ8-22 i UJ8-30, czyli 3/29, zgodnie ze skryptem. |
| 5 | INWENTARZ i komentarz | OK. W. 12 podaje 6 wpisów, zgodnie z `len(ODBIORY)` = 6. Komentarz w. 35 nie zawiera już „OCZEKUJE”. |
| 6 | Kontrole | Macierz: DIFF RAZEM = 0. Skan: polecenie (błąd) 0. |
| 7 | GOAL | Raport podaje GOAL zgodny ze zleceniem. |

## Uwagi (nie blokują)
- **N1.** W INWENTARZU w. 8 nadal stoi `FC_r2`, a w. 40, 92 i 109 opisują UJ8-10 jako WAIT procesowy i „bramka nie przepuszcza”. Te zapisy sprzeczne z w. 113 i z bramką. GOAL obejmuje tylko w. 12, a allowlista nie pozwala Operatorowi poprawić tych wierszy. To osobny temat porządkowy: INWENTARZ-UJ8-10-SYNC. Nie blokuje GOAL.
- **N2.** Pole `placeholder` usunięto. To skutek przebudowy dla statusu PRZYJĘTA, nie zmiana ręczna, i dotyczy tylko UJ8-10. Raport tego nie wymienia.
- **N3.** A0.2 karty dotyczy całej sceny: odsłuch głosu Dąbrowskiego ze sceną 5, tempo montażu 09→10 i muzyka. Te ryzyka wchodzą przy montażu, nie przy generacji wideo bez audio. Nie wstrzymują UJ8-10.
