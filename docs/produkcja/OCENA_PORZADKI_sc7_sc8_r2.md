# OCENA — PORZADKI-sc7-sc8-kosmetyka, runda 2/3

Evaluator. Commity `7286586`, `b47ff8a`. **WERDYKT: PASS**

| # | Punkt | Wynik | Dowód (sprawdzone samodzielnie) |
|---|---|---|---|
| 1 | Czasy efektów | zgodne | Z `E01_SCENA07_os_v6.json` wychodzi: UJ8-20 kartka 2,38–3,08; UJ8-23 kartki 3,46–4,26, krzesło 3,90–5,26. Karta i sek. 6 mają to samo. `os_v3` (sc. 8) ma tylko UJ9. |
| 2 | Nagłówek UJ8-17 | zgodny | Plik `E01-P2-011_v3.mp3` jest w JSON v6 (ujęcie UJ8-17). Okno 1,51–3,75 = OKNA_UST w. 61 (sygnał). JSON: 1,50–3,71. |
| 3 | Inne nawiasy | kosmetyka | Krzesło UJ8-23: karta 5,30, sek. 6 5,26, różnica 0,04 s. FC sc7–8 nie zapisuje ±0,05 wprost. Oceny ECHO213 r1 i r4 przyjmowały odchyłki 0,06 i 0,1, więc 0,04 mieści się w tolerancji. Innych sprzeczności brak. |
| 4 | ZIP | czysty | Rozpakowany do nowego katalogu: 43 pliki. Bajtowo = repo. INDEKS w ZIP = INDEKS w repo. Lista ZIP = lista INDEKS. Względem starego ZIP doszedł `REF_sala_pelna_FINAL…`, a `UJ7-02_start_v6` zastąpiono przez `UJ7-01_start_v5`. Obejrzałem `popoludnie_v6`, `REF_sala_pelna` i `UJ7-01`: są tylko telefony biurkowe, telefonu ściennego nie ma. „B3” w INDEKS, w skrypcie i w nazwach ZIP: 0 trafień. |
| 5 | Usunięcie UJ7-02 | zasadne | Brief (HEAD) nie wymienia `UJ7-02` (0 trafień), za to `UJ7-01_start_v5` występuje 10 razy (ECHO-224). Atrybuty „attach to” wszystkich 24 plików odtworzyłem z briefu regexem skryptu: 0 rozbieżności. Nowe przypięcia wynikają z briefu. |
| 6 | Skrypt | tylko OPIS | `git diff`: jedna linia zmieniona i dwie dodane, wszystkie w słowniku `OPIS`. Logika bez zmian. |
| 7 | Allowlista / sekrety / rozmiar | TAK | Karta: zmiany tylko w nagłówku UJ8-17, UJ8-20 i UJ8-23. OKNA_UST: zmiany tylko w sek. 6 (w. 123–124). Usunięte linie zostawiły ślad „było → jest”. Sekretów i identyfikatorów modeli: 0. ZIP: 27 987 113 B (< 90 MB). |

## Uwagi (kosmetyka, nie blokują)
1. Sek. 6 sama nazywa 5,30 nakładaniem się dźwięków, a karta UJ8-23 nadal podaje „dźwięk krzesła 3,90–5,30”. Wpisać 5,26.
2. Nagłówek sek. 6 mówi o pomiarze „sygnał, ramki 10 ms”, a nowe liczby to położenie w osi JSON. Sygnał wg FC daje dla krzesła 3,90–5,11. Tabela miesza metody.
3. W `OPIS` został martwy wpis `UJ7-02_start_v6.jpg`. Nie trafia do ZIP.
4. W drzewie roboczym są niezatwierdzone zmiany w 4 plikach (BRIEF, `KARTY_UJEC_scena6`, POPRAWKI, INSTRUKCJA). Poza commitami operatora i tą oceną.

**Najsłabsze ogniwo:** 5,30 w karcie wobec 5,26 w sek. 6.
**BLOKADY:** brak.
