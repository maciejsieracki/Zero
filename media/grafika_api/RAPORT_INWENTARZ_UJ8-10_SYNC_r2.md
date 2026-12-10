# RAPORT INWENTARZ-UJ8-10-SYNC, runda 2

**GOAL:** media/grafika_api/INWENTARZ_KLATEK_sc7_sc8.md nie opisuje już UJ8-10 START jako WAIT ani nie odsyła do FC_r2 jako ostatniego stanu; tabela podsumowania i przekrój zgodne z w. 12 i 113 (PRZYJĘTA 6, suma 54).

**Podstawa:** zlecenie, sekcja „Runda 2”; EVAL_INWENTARZ_UJ8-10_SYNC_r1.md (FAIL, poprawka r2). Zmiany r1 zostają.

## Zmiany (tylko 2 wiersze, każdy ze śladem „[popr. INWENTARZ-UJ8-10-SYNC r2 …]”)
1. Wiersz „| PRZYJĘTA | 5 |” → „| PRZYJĘTA | 6 | … UJ8-10 …”. Źródła: FC_r3 w. 5 (CLEAR), `bramka_klatek.py` w. 37 (wpis `('UJ8-10','start')` w `ODBIORY`).
2. Wiersz „Gotowe do wideo według bramki: 5.” → 6. Źródło: w. 12 (BRAMKA ma 6 wpisów), bramka w. 37.

**Uwaga o numeracji:** zlecenie i EVAL podają w. 91 dla wiersza PRZYJĘTA; w pliku (HEAD 2fff320) ten wiersz to w. 90 (w. 91 to FAIL 20). Zmieniłem wiersz wskazany treścią („PRZYJĘTA | 5”), nie wiersz FAIL. W. 101 zgodny z numerem.

## Przeliczenie skryptem (python3 -I, po edycji)
| Tabela bilansowa | PRZ | FAIL | WAIT | WSTRZ | DAWNIEJ | BRAK | Suma | Deklarowane |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tabela główna (54 wiersze, kolumna Stan) | 6 | 20 | 2 | 3 | 9 | 14 | 54 | 54 |
| Podsumowanie liczbowe (w. 90–95) | 6 | 20 | 2 | 3 | 9 | 14 | 54 | „Razem 54” (w. 96) |
| Aktualizacja w. 113 | 6 | 20 | 2 | 3 | 9 | 14 | 54 | 54 |
| Aktualizacja w. 116 | 6 | 20 | 2 | 3 | 9 | 14 | 54 | 54 |

Gotowe do wideo = 6 = PRZYJĘTA = wpisy BRAMKA. Wystąpień „UJ8-10”: 8, żadne nie podaje WAIT ani FC_r2 jako stanu bieżącego.

## Testy
- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) 0.
- Diff r2: tylko 2 wiersze inwentarza + ten raport.
