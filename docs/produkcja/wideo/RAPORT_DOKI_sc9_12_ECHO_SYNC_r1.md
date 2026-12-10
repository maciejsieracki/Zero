# Raport — DOKI-sc9-12-ECHO-SYNC, runda 1 (Operator)

**STATUS:** wykonane, do oceny Evaluatora.

**GOAL:** w `docs/produkcja/DECYZJE_DO_WLASCICIELA_sc9-12.md` nanieść Q38, Q39, Q40, Q43, Q44, Q46 tak jak Q45 (ECHO-230).

## Zmiany (tylko arkusz i ten raport)

Litery i treść przepisane z `autobot/DECYZJE.md`:

| Q | ECHO | linia DECYZJE.md | litera |
|---|---|---|---|
| Q38 | ECHO-223 | l. 907 | B |
| Q39 | ECHO-224 | l. 917 | B |
| Q40 | ECHO-225 | l. 923 | A |
| Q43 | ECHO-228 | l. 959 | B |
| Q44 | ECHO-229 | l. 965 | B |
| Q46 | ECHO-231 | l. 977 | A |

Dla każdego Q, jak przy Q45:
- wiersz tabeli skrótowej, kolumny „wariant domyślny” i „blokuje?”: „rozstrzygnięte ECHO-xxx: litera” plus warunek lub następny krok wzięty ze skutku ECHO; poprzednia wartość zapisana w nawiasie;
- nagłówek sekcji zmieniony na „ROZSTRZYGNIĘTE ECHO-xxx (Qnn X)”, akapit „Rozstrzygnięcie” z cytatem tytułu ECHO, numerem linii i słowami właściciela, notka śladu; treść pytania bez zmian;
- sek. 6: przy nr Q dopisane „— rozstrzygnięte ECHO-xxx (litera)”;
- Q43, wariant C: „(stan obecny)” zmienione na „(stan sprzed ECHO-228 …)”, jak przy Q45 C.

Przy Q38 ODCZYT ORKIESTRATORA przepisany dosłownie. Litery nie zmieniałem.

**l. 3 (stan)** przestała być prawdziwa i jest zaktualizowana; poprzednie brzmienie zostało w nawiasie. **l. 5** jest dalej prawdziwa (Q47, Q48 i Q51 są otwarte), więc jej nie ruszałem.

## Testy

- `python3 -I narzedzia/macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `python3 -I narzedzia/skan_zestawu.py`: polecenie (błąd) 0.
- `git diff`: zmienione są tylko wiersze sześciu Q, l. 3 oraz sek. 6.

## Blokady i uwagi (nie ruszane, zakaz zmiany innych Q)

- Q50, Q69 i koszty innych Q nadal piszą „w BLOKADZIE Q43”. Po ECHO-228 te zapisy są nieaktualne, ale należą do innych pytań. Kandydat do osobnego tematu.
- Rekomendacja Operatora przy Q39 (A) różni się od decyzji (B). Treść pytania zostawiłem dla śladu.
- Brak rozbieżności liter, więc nie było DECISION_REQUIRED.

## Następny krok

Ocena Evaluatora, potem Final Control.

DEPLOY/PUSH: deploy nie wykonano; push na gałąź projektu.
