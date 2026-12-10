# EVAL — DOKI-sc9-12-ECHO-SYNC, runda 1

**Oceniany commit:** 5b348a8. **Werdykt: PASS-WITH-NOTES.**

## 1. Zgodność z `autobot/DECYZJE.md` (własny grep)

| Q | ECHO | linia | litera | cytat w arkuszu |
|---|---|---|---|---|
| Q38 | 223 | 907 | B | zgodny; ODCZYT ORKIESTRATORA przepisany dosłownie, litera ta sama |
| Q39 | 224 | 917 | B | zgodny |
| Q40 | 225 | 923 | A | zgodny |
| Q43 | 228 | 959 | B | zgodny; warunek BV1–BV4 przed klatkami 27–45 zachowany |
| Q44 | 229 | 965 | B | zgodny |
| Q46 | 231 | 977 | A | zgodny |

Arkusz nie upraszcza ODCZYTU ani warunków do innej treści.

## 2. Zakres diffu

Zmienione tylko: 6 pytań (wiersz, nagłówek, „Rozstrzygnięcie”), l. 3, sek. 6; każda zmiana ze śladem „było …”. Q47+ i treść wariantów bez zmian. Q43 C: „(stan obecny)” → „stan sprzed ECHO-228 …” ze śladem — dopuszczalne (stara etykieta byłaby fałszywa; wzór Q45 C).

## 3. l. 3 i l. 5

l. 3 prawdziwa (niezręczne: „po ECHO-221” obok ECHO-231). l. 5: tylko otwarte Q47, Q48, Q51.

## 4. „w BLOKADZIE Q43” (Q50, Q69, koszty l. 362, 725, 995)

Nieaktualne, ale nie blokuje GOAL (zakaz zmiany innych Q); klatki gabinetu i tak czekają na akceptację BV1–BV4, więc nie prowadzi do błędnej decyzji. Wystarczy osobny temat kosmetyczny.

## 5. Kontrole

- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.

## 6. GOAL w raporcie

Skrócony (bez klauzuli o l. 3 i l. 5), ale treść raportu ją realizuje; sens niezmieniony. Formalnie GOAL przepisuje się w całości.

## Uwagi (nieblokujące)

- N1: Q39 „do przepisania…” i Q38 „następny krok…” wiernie z ECHO, ale dziennik ma dalszy postęp (KARTY-sc8-D6B przyjęte, l. 999; klatki D2 odblokowane, l. 1275) — do tematu kosmetycznego.
- N2: nagłówek sek. 2 „Pytania — BLOKADY” zawiera już same rozstrzygnięte (jak przy Q45) — do tego samego tematu.
- N3: GOAL w raporcie skrócony (pkt 6).
