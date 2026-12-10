# EVAL r2 — GRAF-API-013-reguly-metoda-reka-kadr

Evaluator niezależny, runda 2 z 6. Sprawdzono `git diff c97cf89 d7152ac -- docs/` i `git diff 867fa72 d7152ac -- docs/`. Źródła: 00a6b04, paczka 01 §0.4/§0.5/§3.3, `PRZEKAZANIE_DOT_SC7_SC8.md` (friendly-franklin), cd04f9a i EVAL_a D2. Raport Operatora r2 przeczytałem dopiero po ocenie.

## Punkty

1. **W1–W4 wprowadzone: TRUE.**
   - W1: zasada „niezależnie od wyglądu” jest przypisana do wiadomości orkiestratora (ZLECENIE GRAF-API-013 pkt 3) w B-243 („Zasada” i „Źródło”), K-55 i §11. Występuje w trzech nagłówkach źródeł. 00a6b04 występuje już tylko jako źródło metody.
   - W2: w B-243, K-55 i §11 jest teraz „§0.5 i punkty (c)/(g) klatki”. Do źródeł dodano §0.5.
   - W3: K-55 brzmi „UJ8-11 v2 (łata ust, cd04f9a) oraz kolejna poprawka … zapowiedziana w … 21ffa34”. W §11 jest tak samo.
   - W4: w B-227 jest „w parafrazie EVAL_a N1”, bez cudzysłowu. Słowa „tańszą” nie ma w dopisach. Jedyne trafienie „tańsz” to istniejący wcześniej B-169.
2. **Cytaty mają źródła: TRUE.**
   - „No masks M1/M2” jest w paczce w w. 376, §3.3(c).
   - „Dot sprawdza poprawkę wyłącznie w masce ust” jest w PRZEKAZANIE w. 20.
   - „mouth-only pass” jest w temacie commita cd04f9a.
   - „czytelność twarzy…” jest w EVAL_a w. 80.
   - Dla 00a6b04 punkt (a) to pełna regeneracja UJ8-04, a punkt (b) to R5 jako wzór kadru.
   - §0.5 zawiera zdanie „switch to a full regeneration, delete the EDIT SCOPE”.
   - Reszta cytatów jest bez zmian od r1 i r1 je potwierdził.
3. **Brak regresji: TRUE.** Dopisy B-227, B-185 i B-243, punkty K-53…K-55 oraz trzy bloki §11 są kompletne. Mają „rób / nie rób / sprawdź”, źródło i punkt kontrolny. Drugie wiersze pokrycia w w. 574–575 mają postać „B-xxx (dopis 2026-12-10, GRAF-API-013) | kategoria: dopisek | K-…”. To ten sam wzór co B-112 w w. 573. Pierwotne wiersze w w. 514 i 557 są nienaruszone.
4. **Tylko dopisy, allowlista, tabele i licznik: TRUE.**
   - `grep '^-[^-]'` daje pusty wynik.
   - W docs/ zmieniły się tylko trzy pliki z allowlisty. Pozostałe pliki w media/ pochodzą z innych tematów.
   - Skrypt dzieli wiersze po `|`, pomijając `\|`. Wyniki: B-243 10/10, K-53…55 5/5, pokrycie 3/3, licznik 2/2.
   - W rejestrze jest 243 unikalne `| B-` i maksimum B-243. Sumy 238 → 242 → 243 się zgadzają.

## Uwagi (kosmetyka, bez wpływu na werdykt)

- N1: Sam §0.4 też przewiduje przejście („discard the edit and do a full regeneration”), a 00a6b04 (a) powołuje się właśnie na §0.4. Zapis „§0.5 i (c)/(g)” jest poprawny, ale niepełny. „(g)” ma słabe oparcie, bo punkty (g) zawierają tylko kontrolę „Full regeneration”.
- N2: „R5 UJ8-11 tylko jako wzór kadru” skraca 00a6b04 (b), który mówi o wzorze „kadru, pozy i położenia drzwi”.
- N3: W kolumnie „Źródło” B-243 „ZLECENIE GRAF-API-013 pkt 3” występuje dwa razy.

## WERDYKT: PASS-WITH-NOTES

Bez commita. DEPLOY/PUSH: NIE WYKONANO.
