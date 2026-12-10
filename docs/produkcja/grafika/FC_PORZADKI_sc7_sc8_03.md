# FC PORZADKI-sc7-sc8-03 — rundy 1–2 (Final Control)

Zakres oceny:
- zlecenie `autobot/zlecenia/PORZADKI-sc7-sc8-03.md` (df28fdb);
- commity Operatora: r1 05801bc i 0465ab0, r2 0c2bac5;
- oceny Evaluatora: r1 a736e2e (PASS-WITH-NOTES), r2 3123b19 (PASS);
- przekazanie orkiestratora 0c381e1.

Punktem odniesienia jest wytwór (`git diff df28fdb HEAD`, `git show`), nie raporty. Przed pracą `git pull` przeszedł czysto, a `.git/MERGE_HEAD` nie było.

**WERDYKT: PRZYJĘTA.**

## 1. Proces
- **Zlecenie przed startem, niezmienny GOAL.** Zlecenie ma jeden commit (df28fdb, 15:04:25). Powstało przed r1 (05801bc, 15:05:49), a później go nie zmieniano.
- **ID i rundy.** Wszystkie commity mają jedno ID. Kolejność: r1 → Eval r1 (15:07:40) → r2 (15:08:36) → Eval r2 (15:09:17). Runda 2 naprawiała tylko N1 w tym samym bloku 26, więc nie poszerzała zakresu i nie wymagała noty.
- **Allowlista.** Mój skrypt potwierdza, że tekst briefu poza blokiem 26 jest identyczny z df28fdb. Operator zmienił tylko brief (blok 26) i raporty.
- **Werdykty Evaluatora opierają się na artefaktach:** skrypty, porównanie z 894e35f i a736e2e, M10 obejrzany narzędziem Read. Moje pomiary się z nimi zgadzają.
- **PASS-WITH-NOTES r1 nie ukrył nic istotnego:**
  - N1 (prompt przypisywał kartki do M10) naprawiono w r2;
  - N2 (baza M10_mirrored bez pliku i SHA-256 w repo) trafiła do kolejki orkiestratora (PRZEKAZANIE 0c381e1);
  - N3 to kosmetyka raportu;
  - N4 (klatka r8 bez talerza) jest pokryta: UJ8-27 R4 ma BLOCK w GRAF-API-006, a poprawki UJ8-27 przejęła sesja graficzna (ECHO-247).

## 2. Wytwór — własne sprawdzenie
**Źródła stanu stołu w UJ8-27:**
- **Karta P2.** UJ8-27 to KA, plan średni-ogólny na środek kuchni i przejście; w ostatniej klatce wydruk leży na stole, więc stół jest w kadrze. Tabela w sek. 3:
  - kartki Marka „na stole” od UJ8-23 do UJ8-29–30;
  - krzesło Marka odsunięte;
  - wydruk wnoszony w UJ8-27 i kładziony na stole w 2,0–2,8 s, czyli na starcie go nie ma.
- **K-012.** Na stole mają być 3 kartki, talerz na podkładce i kubek ze sztućcami, „jak w UJ8-24”.
- **Paczka 01 §3.8 i §3.7.** TRUE: „3 sheets, plate on placemat, mug with cutlery”.
- **Blok 28.** To samo brzmienie co w bloku 26: fraza „THREE loose blank sheets of paper, a plate on a placemat and a mug with cutlery” występuje 5 razy w briefie.
- **M10.** Obejrzałem narzędziem Read oryginał odbity w poziomie, czyli tak jak M10_mirrored. Okrągły stół stoi po prawej. Jest na nim talerz na plecionej podkładce z widelcem i kubek z przyborami. Kartek nie ma.

Źródła nie są ze sobą sprzeczne.

**Blok 26:**
- **START:** krzesło odsunięte; „a plate on a placemat and a mug with cutlery, as in the attached M10_mirrored image, plus exactly THREE loose blank sheets”. Wydruku nie ma, zgodnie z kartą.
- **KONIEC:** wydruk na brzegu stołu przy przejściu, a do tego te same 3 kartki, talerz i kubek „unchanged from the start frame”.
- Nie dopisano rekwizytów spoza źródeł.
- **Negatywy (START i KONIEC):** dopisano tylko „empty table, missing sheets, missing plate, missing mug”. Nic nie usunięto (sprawdziłem porównaniem opkodów).

**Ślady:**
- Oba ślady (r1 i r2) stoją nad tabelą bloku, poza blokami kodu.
- Cytaty „było” są dosłowne i pełne. Zdanie START i fragment KONIEC sprawdziłem z df28fdb, zdanie r1 z 05801bc, a oba negatywy są przytoczone w całości.
- Żaden z 4 bloków ```text nie zawiera „było/ECHO/PORZADKI/→/[”.

**Pozostałe sprawdzenia:**
- **Wiek:** w dodanych liniach nie ma liczby lat dziecka. Dziecko jest opisane jako „young child”. Liczby lat dotyczą tylko dorosłych (Vera, Marek) oraz zdania „about 29 years ago”, które dotyczy epoki.
- **Macierz:** `macierz_zaleznosci.py check` daje DIFF RAZEM = 0.
- **Skan:** `skan_zestawu.py` daje polecenie (błąd) 0.

## 3. Rejestr tematów — rozbieżność (nie poprawiałem)
W. 145 nadal podaje „w toku, runda 1” i werdykt „—”. Stan faktyczny jest inny: rundy 1–2 są zakończone, Eval r1 to PASS-WITH-NOTES (a736e2e), Eval r2 to PASS (3123b19), a teraz to FC. Rejestr był zmieniany w 857edb6, ale tego wiersza nie zaktualizowano.

## 4. Najsłabszy element
Widelec na talerzu, który widać na M10, trafia do klatki tylko przez dołączony obraz. Prompt mówi o sztućcach przy kubku („mug with cutlery”), więc w ocenie klatki leżący przy talerzu widelec może zostać różnie odczytany. Ujednolicić to można tylko w blokach 26 i 28 jednocześnie.
