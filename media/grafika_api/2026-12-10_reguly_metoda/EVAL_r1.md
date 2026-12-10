# EVAL r1 — GRAF-API-013-reguly-metoda-reka-kadr

Evaluator niezależny, runda 1 z 6. Zakres: `git diff 867fa72 bf59b69 -- docs/`, źródła ze zlecenia, 00a6b04 (origin/claude/friendly-franklin-mn4e88), 21ffa34. Raport Operatora przeczytany po ocenie.

## Punkty

1. **ZAKRES 1–3: TRUE.** Dopis do B-227 jest pod tabelą z B-237 jako odsyłacz, a pełny tekst w sekcji „UZUPEŁNIENIE — GRAF-API-013”. Dopis do B-185 jest pod tabelą z B-226. Wiersze B-185 (w. 285) i B-227 (w. 396) bez zmian. B-243 nie występował wcześniej (grep 867fa72: 0 trafień). K-53…K-55 to nowe numery, bez kolizji. Trzy wiersze w tabeli pokrycia (w. 574–576). W §11 instrukcji są reguły „rób / nie rób / sprawdź” dla każdej z trzech pozycji.
2. **Wierność źródłom: FALSE (jedna wada istotna).**
   - **W1 (istotna).** Zdanie „niezgodność = FAIL (BLOCK) niezależnie od wyglądu” przypisano decyzji orkiestratora 00a6b04 w trzech miejscach: B-243 kol. „Zasada” („decyzja orkiestratora 2026-12-10 (PORZADKI-sc7-sc8-04, zlecenie 00a6b04): taka wersja dostaje FAIL z powodu metody, niezależnie od wyglądu”), K-55 oraz §11 WERYFIKACJA B-243. Zlecenie PORZADKI-sc7-sc8-04 tego nie zawiera. Ma tylko (a) „UJ8-04 przechodzi na PEŁNĄ REGENERACJĘ” i (b) R5 „jako wzór kadru, pozy i położenia drzwi przy pełnej regeneracji”. Operator sam to przyznaje w raporcie („cytatu … nie ma dosłownie w plikach 00a6b04”). Zasada pochodzi z ZLECENIA GRAF-API-013 pkt 3, czyli z wiadomości orkiestratora.
   - **W2 (drobna).** „(§0.4: lokalna edycja z widocznym śladem → pełna regeneracja)” w B-243, K-55 i §11. W §0.4 paczki (friendly-franklin) jest zakaz łat tam, gdzie maska zostawiła ślad. Samo przejście z lokalnej edycji na pełną regenerację zapisano w §0.5 (EDIT SCOPE) i w punktach (c)/(g) poszczególnych klatek.
   - **W3 (drobna).** K-55 podaje: „UJ8-11 v2 łata ust zapowiedziana w przekazaniu Dot 21ffa34”. Przekazanie 21ffa34 powstało po FC v2 i zapowiada **następną** poprawkę („wyłącznie w masce ust”), a nie v2. Poprawnie ujmuje to B-243 („ta sama metoda zapowiedziana”).
   - **W4 (kosmetyka).** W dopisie do B-227 „czytelność twarzy zamiast planu ogólnego” stoi w cudzysłowie jak tekst promptu R3. To polska parafraza z EVAL_a N1, a prompt mówi „prioritize face readability rather than full-length master”. W kol. „Przyczyna” B-243 słowo „tańszą” nie ma źródła.
   - Pozostałe cytaty sprawdzone i zgodne: §3.3(c) „No masks M1/M2”, cd04f9a „mouth-only pass”, 99,96 % z R5, współrzędne 1293/687, 1267/763, 1250/747, EVAL P02-d w. 17, FC_P02 w. 27, FC D2 §2 F1 i §6, „NOT an establishing master shot… frame Vera and Aga at knees”, 21ffa34 w. 20. Dokument 21ffa34 nigdzie nie jest źródłem metody, występuje wyłącznie jako przykład naruszenia: **TRUE**.
3. **Sprawdzalność: TRUE.** Ręka: ucho → bark → wycinek ×3 ze współrzędnymi → tabela wobec karty; ciąg nieprześledzalny = WAIT. Kadr: plan, linia cięcia, obiekty w całości, prompt zdanie po zdaniu; zmiana kadru pod próg = FAIL, próg nieosiągalny = DECISION_REQUIRED. Metoda: paczka i noty wobec MANIFEST i `_produkcja.md` oraz plików (maska, baza, EDIT SCOPE, diff) przed oceną pikseli.
4. **Tylko dopisy: TRUE.** `grep '^-[^-]'` daje pusty wynik. W docs/ zmieniono tylko trzy pliki z allowlisty.
5. **Tabele: TRUE.** Skrypt liczący kolumny (bez `\|`): K-53…55 mają 5/5, wiersze pokrycia 3/3, B-243 10/10, wiersze licznika 2/2. Licznik 238+4+1=243 jest spójny.
6. **Brak sprzeczności: TRUE.** K-55 odsyła brak zapisu metody do WAIT K-52, a to jest spójne z K-52. B-242 i B-234/B-235 nie kolidują. K-54 rozwija K-27, co jest dopuszczalne, bo dochodzą ×3, współrzędne i niezależna kontrola FC. Przykład „far side from the camera” mieści się w B-185 („strona bliższa/dalsza kamery”). Pełna regeneracja z R5 jako wzorem kadru (00a6b04 b) nie narusza K-55(3), bo R5 nie jest bazą edycji.

## WERDYKT: FAIL (minimalne poprawki, tylko w dopisanych liniach)

1. W1: w B-243 („Zasada”), K-55 i §11 zastąp przypisanie „niezależnie od wyglądu” do „decyzja orkiestratora 2026-12-10 (PORZADKI-sc7-sc8-04, zlecenie 00a6b04)” zapisem „według wiadomości orkiestratora 2026-12-10 (ZLECENIE GRAF-API-013 pkt 3)”. 00a6b04 zostaje jako źródło metody UJ8-04 i UJ8-11 (pełna regeneracja, R5 tylko jako wzór kadru).
2. W2: „§0.4: lokalna edycja z widocznym śladem → pełna regeneracja” zamień na „§0.5 i punkt (c)/(g) klatki”.
3. W3: w K-55 zamiast „UJ8-11 v2 łata ust zapowiedziana w przekazaniu Dot 21ffa34” wpisz „UJ8-11 v2 (łata ust) oraz kolejna poprawka „wyłącznie w masce ust” zapowiedziana w przekazaniu Dot 21ffa34”.
4. W4 (opcjonalnie): oznacz cytat jako parafrazę EVAL_a N1 i usuń „tańszą”.

Bez commita. DEPLOY/PUSH: NIE WYKONANO.
