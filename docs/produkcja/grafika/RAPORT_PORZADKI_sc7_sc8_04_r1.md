# RAPORT — PORZADKI-sc7-sc8-04, runda 1 (Operator)

**GOAL:** paczka poprawek 01 każe zrobić UJ8-04 START pełną regenerację, bez maski, z jawnym celem proporcji filar/okno 0,27–0,36, a UJ8-11 START dopuszcza R5 w (f) wyłącznie jako wzór kadru, pozy i drzwi.

**STATUS:** DONE (do oceny Evaluatora).

## Co zmieniono (ślady „was/było” z pełnym tekstem, poza blokami kodu)
`media/grafika_brief/POPRAWKI_PACZKA_01_sc7_sc8.md`
- §3.2(b): E1 opisuje teraz stan docelowy. Pomiar jak w FC GRAF-API-010 i K-004: plik natywny, y=20; filar = ściana między wewnętrznymi ościeżami; okno = od ramy zewnętrznej do ościeża; 0,27–0,36 dla KAŻDEGO okna osobno, nie średnia. Akapit o masce „windows unchanged” zastąpiono opisem okien (jeden słupek środkowy, równe kolumny, bez obwódki i ducha). K2-001: „local edit” → „full regeneration”.
- §3.2(c): metoda = pełna regeneracja, bez maski, łaty i kompozytu. v2 nie jest dołączany. Opis maski przeniesiono do śladu.
- §3.2(d): usunięto zdanie EDIT SCOPE. Dodano wzór kadru z P01 oraz proporcję 0,27–0,36 dla każdego okna. M09 nie jest już wzorem proporcji (ma ≈0,4–0,6, a wiąże K-004).
- §3.2(e): dopisano negatywy śladów z FC-010.
- §3.2(f): P01 tylko jako wzór kadru i pozy, nie baza. UJ8-10 jako wzór proporcji i układu ściany.
- §3.2(g): lista kontrolna dla pełnej regeneracji.
- §3.3(f): dopisano R5 = `poprawki_paczka_01/uj8_11_v2/DOWOD_UJ8-11_R5_native.png` (SHA `d0b189ec…029c`, zgodny z MANIFEST). Obejrzany przez Read: drzwi w lewej połowie (x≈410–810 z 1672). Cel: kadr, pozy, strona drzwi. Zakaz: wzór ust i warg, baza. Dokładne współrzędne drzwi biorą się z (b)/(g), nie z R5 (FC-009 §2d: +45 px).
- Tabele: L6, whitelist w. 2 i 3, §1 w. 2. Tabela §6 nie opisuje metody, więc jej nie ruszano.

`media/grafika_brief/REJESTR_UWAG_WIDEO_DO_KLATEK.md`: dopis K2-001, „Stan” K-004 i K-005 (R5).

## Kontrole
- Grep w §3.2 (mask, M1, local edit, 4–6, EDIT SCOPE): zostały tylko ślady, zakazy w negatywie i uzasadnienie metody. Nie zostało żadne polecenie maskowania.
- Bloki kodu bez śladów: 0 trafień. Brak liczby lat dziecka.
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0. `skan_zestawu.py`: polecenie (błąd) 0.
- ZIP/INDEKS powstają z briefu, a brief się nie zmienił, więc nie przebudowywano ich.

## Uwagi dla orkiestratora (bez zmian, poza zakresem)
1. Nagłówki §3.2/§3.3 nadal mają „pass 2 of 5”, a (h) nazwę `_v2`, choć STATUS mówi o przebiegu 3/5. Grozi to nadpisaniem v2 (§0.2).
2. „Warunek zaliczenia” K-004 brzmi „okna, parapet i Marek bez zmian”, co przy pełnej regeneracji nie da się dosłownie spełnić.

**Pliki:** 2 powyższe + ten raport. **Allowlista:** zachowana.
**PUSH:** wykonany (commit w odpowiedzi Operatora).
