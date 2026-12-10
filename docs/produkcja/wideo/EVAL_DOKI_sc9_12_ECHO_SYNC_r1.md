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

Zmiany obejmują tylko wiersze 6 pytań w tabeli, ich nagłówki i akapity „Rozstrzygnięcie”, l. 3 i sek. 6. Każda zmiana ma ślad „było …”. Q47+ nie są zmienione. Treść pytań i wariantów jest bez zmian. Wyjątek to Q43 C: „(stan obecny)” zastąpiono opisem „stan sprzed ECHO-228 …” ze śladem. To dopuszczalne, bo stara etykieta byłaby fałszywa, a zmiana powtarza przyjęty wzór Q45 C (ECHO-230).

## 3. l. 3 i l. 5

l. 3 jest prawdziwa. Drobna niezręczność: „Stan … po ECHO-221” obok naniesionego ECHO-231. l. 5 podaje tylko otwarte pytania: Q47, Q48 i Q51.

## 4. „w BLOKADZIE Q43” (Q50, Q69, koszty l. 362, 725, 995)

Zapis jest nieaktualny, ale nie blokuje GOAL. Zlecenie zabrania zmiany innych Q. W praktyce klatki gabinetu i tak czekają na akceptację BV1–BV4, więc czytelnik nie podejmie przez to błędnej decyzji. Wystarczy osobny mały temat kosmetyczny.

## 5. Kontrole

- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: polecenie (błąd) 0.

## 6. GOAL w raporcie

Raport podaje GOAL w skrócie i pomija klauzulę o l. 3 i l. 5. Treść raportu tę klauzulę realizuje, więc sens nie jest zmieniony. Uwaga formalna: GOAL należy przepisywać ze zlecenia w całości.

## Uwagi (nieblokujące)

- N1: Q39 „do przepisania w karcie…” i Q38 „następny krok: obraz wzorcowy…” są przepisane wiernie z ECHO, ale dziennik pokazuje dalszy postęp: KARTY-sc8-D6B przyjęte przez FC (l. 999) i klatki D2 odblokowane (l. 1275). Te kroki warto opisać w temacie kosmetycznym razem z „BLOKADZIE Q43”.
- N2: Q44 „do przepisania” odpowiada ECHO-229 „przepisane”, czytanemu jako polecenie. To akceptowalne.
- N3: Nagłówek sek. 2 „Pytania — BLOKADY” zawiera teraz same rozstrzygnięte pytania. Tak samo było przy Q45, więc do tego samego tematu kosmetycznego.
- N4: GOAL w raporcie skrócony (pkt 6).
