# Raport: scena 13, nagranie „To było moje.” (Vera, UJ15-12)

Status: po operatorze, niezatwierdzone. Do filmu nie montowano.

## Wynik
- Plik: `media/elevenlabs_nowe/E01/E01-P4-001_v2.mp3` + `E01-P4-001_v2.meta.json`. Surowe próby 1-3: `E01-P4-001_v2_proba{1,2,3}.mp3`, log kosztów `E01-P4-001_v2_koszt_log.json`, skrypt `gen_dogranie_sc13_vera_moje.py`.
- Głos jak w zatwierdzonych nagraniach Very (G-VERA-P4, ta sama spec: model, ustawienia, kontekst zdań).
- Mowa 0,99 s (cel 1,2 s, okno ust 1,00-2,20 s): o ok. 0,2 s krótsza, w oknie się mieści. Transkrypcja STT: „To było moje.”
- Poziom -20,5 LUFS, szczyt rzeczywisty -2,0 dBTP.

## Podejścia i zużycie
| Próba | Mowa | Kredyty | Wynik |
|---|---|---|---|
| 1 | 0,81 s | 23 | za krótka |
| 2 | 0,94 s | 43 | urwany koniec |
| 3 | 1,01 s | 38 | wybrana |

Razem 104 kredyty (licznik konta 53597 → 53701; kontrola STT 0). Limit 3 prób wyczerpany.

## Uwagi
- Próba 3 kończyła się ucięciem w środku dźwięku; dodałem 80 ms wygaszenia. Nowa próba mogłaby dać dłuższe, naturalne wybrzmienie (decyzja właściciela).
- Odsłuch dykcji i szeptu przez człowieka niewykonany.
- Inwentarze `E01_inwentarz_audio.*` i `E01_czasy_realne.*` poprawione (tekst, cel 1200 ms, nowy plik); kopie w `docs/produkcja/audio/_kopie_przed_ECHO359_sc13/`. Stary plik `E01-P4-001.mp3` („Moje.”) nieaktualny, zostawiony.
- Prawdopodobnie `E01_ujecia_dopasowane_do_audio.*` nadal odwołuje się do starego pliku; nie ruszano.
