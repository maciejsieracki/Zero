# Raport INWENTARZ-UJ8-10-SYNC, runda 1 (Operator)

**Plik:** `media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md`. **Źródła:** FC_r3 `2026-12-10_weryfikacja_UJ8-10_eksport/FC_r3.md` w. 5 („WERDYKT FC: CLEAR”), EVAL_r3 w. 5 (CLEAR), STATUS sek. A w. 25 („Eksport UJ8-10 v2: CLEAR (FC GRAF-API-014 r3)”), `media/E01_wspolne/bramka_klatek.py` w. 37–41 (wpis `('UJ8-10','start')` w `ODBIORY`).

## Grep „UJ8-10” przed edycją (cały plik, 6 wystąpień)

| W. | Treść (skrót) | Ocena | Działanie |
|---|---|---|---|
| 8 | legenda FC: `UJ8-10_eksport/FC_r2.md` | nieaktualne | → FC_r3 (CLEAR), ślad [popr.] |
| 12 | BRAMKA: 6 wpisów, w tym UJ8-10 | aktualne | bez zmian |
| 40 | wiersz UJ8-10 START: WAIT procesowy, FC_r3 niewydany, brak w BRAMKA | nieaktualne | → PRZYJĘTA, źródła FC_r3/STATUS A/bramka, ślad [popr.] |
| 92 | WAIT procesowy 3: UJ8-10, UJ8-14, UJ8-20 | nieaktualne | → 2: UJ8-14, UJ8-20, ślad [popr.] |
| 109 | uwaga 6: UJ8-10 liczona jako WAIT | nieaktualne | → liczona jako PRZYJĘTA, ślad [popr.] |
| 113 | Aktualizacja 18:15: CLEAR, PRZYJĘTA | aktualne | bez zmian |

Wszystkie wystąpienia dotyczą UJ8-10 START; brak UJ8-10 KONIEC i innych ról (procedura naprawcza nie zadziałała). Po edycji żadne wystąpienie nie podaje WAIT ani FC_r2 jako stanu bieżącego (FC_r2 i WAIT pojawiają się wyłącznie w śladach „było …”).

## Diff
Zmienione tylko wiersze 8, 40, 92, 109 (każdy zawiera UJ8-10).

## Zgłoszenie (poza zakresem, nie zmieniono)
- W. 91 tabeli „Podsumowanie liczbowe”: „PRZYJĘTA | 5” bez UJ8-10. Nie zawiera „UJ8-10”, więc kryterium (diff tylko wiersze o UJ8-10) wyklucza zmianę. Po korekcie w. 92 (3→2) tabela sumuje się do 53, a bilans aktualny (54, PRZYJĘTA 6) jest w w. 113 i 116. Do decyzji orkiestratora: osobne zlecenie na w. 91.

## Testy
- `python3 -I narzedzia/macierz_zaleznosci.py check` → DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py` → polecenie (błąd) 0.
