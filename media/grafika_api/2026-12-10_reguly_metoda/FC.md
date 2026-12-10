# FC — GRAF-API-013-reguly-metoda-reka-kadr (po rundzie 2 z 6)

Final Control niezależny (nie byłem Operatorem ani Evaluatorem). Podstawa: HEAD `claude/grafika-api` (b860c31), `git diff 867fa72 HEAD -- docs/`, źródła z friendly-franklin (paczka 01, PRZEKAZANIE 21ffa34), 00a6b04, FC/EVAL GRAF-API-002/006/009.

## 1. Zlecenie, GOAL, rundy: TRUE
- ZLECENIE.md ma jeden commit, 867fa72 (15:12:32). Pierwsza praca Operatora jest w 1bb694c (15:15:46). GOAL jest bez zmian.
- Rundy: EVAL r1 (c97cf89) FAIL → Operator r2 (d7152ac) → EVAL r2 (b860c31) PASS-WITH-NOTES. 2 z 6, limit 1+5, zgodnie.
- Uwaga: ZLECENIE pkt 3 nadal nazywa 21ffa34 „notą orkiestratora”. Korektę wprowadzono tylko w raporcie r1, nie w pliku. GOAL to nie zmienia.

## 2. KONIEC sprawdzony na wytworze: TRUE
- B-227: dopis z odsyłaczem pod w. 396 i pełna treść ze źródłem (566bfe0, 9d8979f). K-53, pokrycie w. 574, §11 rób/nie rób/sprawdź.
- B-185: dopis z odsyłaczem pod tabelą z B-226 i pełna treść ze źródłem (4fc22ab §3a, §5). K-54, pokrycie w. 575, §11.
- B-243: nowy wiersz, wcześniej 0 trafień w 867fa72. K-55, pokrycie w. 576, §11.
- Diff: 50 linii dodanych, `^-[^-]` = 0, zmienione tylko 3 pliki z allowlisty.

## 3. Wierność źródłom: TRUE
Sprawdzone w źródłach:
- §3.3(c) „No masks M1/M2” (paczka w. 376);
- §0.5 „switch to a full regeneration, delete the EDIT SCOPE”;
- cd04f9a „mouth-only pass”;
- 99,96 % i współrzędne 1293/687, 1267/763, 1250/747 (FC 009 §2c, §3a);
- EVAL P02-d w. 17 „długopis w PRAWEJ”;
- FC D2 §2 F1 i §6 N1, w tym „NOT an establishing master shot… at knees” i „wide view… nobody close to the camera”;
- EVAL_a w. 80 (parafraza oznaczona);
- PRZEKAZANIE w. 20 „wyłącznie w masce ust”.

21ffa34 występuje w 6 miejscach, wyłącznie jako przykład naruszenia. „FAIL za metodę” przypisano „wiadomości orkiestratora (zlecenie GRAF-API-013 pkt 3)”, a ZLECENIE pkt 3 to zawiera. 00a6b04 jest podany tylko jako źródło metody.

## 4. Uwagi r2: kosmetyka
- N1. 00a6b04 (a) powołuje się na §0.4 („discard the edit and do a full regeneration”). Wyjątek „§0.5 i (c)/(g)” opisuje to samo jedyne dozwolone przejście (lokalna edycja → pełna regeneracja). Przypis jest niepełny, ale nie fałszywy i treść reguły się nie zmienia. §0.4 jest wymieniony w nagłówkach źródeł i w K-55(1). „(g)” jest słabe, (c) ma oparcie (np. §3.1(c)).
- N2. „R5 tylko jako wzór kadru” zawęża 00a6b04 (b) („kadru, pozy i położenia drzwi”). Zapis stoi tylko w liście źródeł, poza treścią sprawdzianu, i nie zmienia żadnej reguły.
- N3. Powtórzone źródło to redakcja.
Żadna z tych uwag nie przypisuje treści niewłaściwemu źródłu.

## 5. Sprawdzalność i brak sprzeczności: TRUE
- K-53: plan, linia cięcia, obiekty w całości, prompt zdanie po zdaniu; ścieżka DECISION_REQUIRED.
- K-54: ciąg ucho → bark → ×3 ze współrzędnymi → tabela; ciąg nieprześledzalny = WAIT. Kierunek „widoczne ucho = bark od strony kamery” zgadza się z geometrią FC 009 §3a.
- K-55: pliki (maska, łata, baza, EDIT SCOPE, diff) przed pikselami.
- K-52: K-55 tylko odsyła do jego WAIT.
- B-235: K-55(3) dla edycji lokalnej wymaga bazy, maski i diffu, zgodnie z B-235.
- B-242: FAIL za niezgodność metody nie łagodzi wagi uwag.
- K-53 „próg nie obowiązuje na START/END bez mowy” zgadza się z dopisem B-112 (w. 429), bo kontrola zamknięcia ust zostaje w K-51.

## 6. Kolumny i licznik: TRUE
Sprawdzone skryptem z pominięciem `\|`:
- B-243: 10/10;
- K-53…K-55: 5/5;
- wiersze pokrycia: 3/3.

W rejestrze są 243 unikalne `| B-`, a najwyższy numer to B-243. Licznik 238 → 242 → 243 jest spójny.

## 7. Najsłabszy element
Kontrola K-55(3) wykrywa łatę maską tylko przez porównanie z „poprzednim przebiegiem tej klatki”. Gdy wykonawca łata przebieg pośredni, którego nie ma w repo, zostają tylko jego deklaracje i K-52.

## WERDYKT: PRZYJĘTA

Bez READY_FOR_DEPLOY. Bez commita. DEPLOY/PUSH: NIE WYKONANO.
