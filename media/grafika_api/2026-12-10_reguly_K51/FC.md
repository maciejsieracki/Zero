# FC — GRAF-API-007-reguly-K51-miara-ust (runda 1)

Final Control niezależny: nie byłem Operatorem ani Evaluatorem tego tematu. Podstawa oceny: pliki na HEAD 41234e7 gałęzi claude/grafika-api i nota 48eb079, nie raporty.

## 1. Zlecenie i licznik — TRUE
- ZLECENIE dodano w 08a8bf0 (14:21:28), a pracę Operatora w 0976913 (14:23:11). `git diff 08a8bf0 HEAD -- ZLECENIE.md` jest pusty, więc GOAL się nie zmienił. Zlecenie wskazuje „RUNDA: 1 z 6”.

## 2. Warunek KONIEC — formalnie TRUE
- Grep całych trzech plików: miara ust występuje w 6 miejscach: REJESTR:168 i :425, CHECKLISTY:54 i :232, INSTRUKCJA:197 i :199. Wszystkie mają brzmienie „szerokość od kącika do kącika, 1920×1080, ok. 40 px; ok. 29 px przy »usta małe« (ECHO-226)”.
- Słowo „wysokość” przy ustach stoi tylko w śladach „było”. Pozostałe trafienia „wysoko” dotyczą czego innego: REJESTR 69, 72, 111, 146, 152, 293, 394; CHECKLISTY 40, 52, 60, 210, 287; INSTRUKCJA 37 (kamera, drzwi, spojrzenie, twarz). Wycinek 130×70 px (REJESTR:163, CHECKLISTY:112) służy do pomiaru ruchu ust, nie jest progiem. „+40 px” w REJESTR:291 dotyczy referencji. Każda zmieniona linia ma odnośnik 48eb079.

## 3. Skutki — TRUE
- Przy mowie poniżej progu zostaje BLOCK (B-112). Bez mowy sprawdza się tylko, czy usta są „zamknięte i nieruchome” (K-51, INSTRUKCJA:199, dopis). Zamiana „< ok. 40 px” na „poniżej progu” wynika z dodania progu 29 px. Miara jest zgodna z 48eb079.
- Wyjątek od zasady „bez dodatków”: ślad K-17 (CHECKLISTY:54) powołuje się na „decyzję zlecającego GRAF-API-007, wariant A”. W repo nie ma zapisu takiej decyzji, a ZLECENIE nie zawiera KOREKTY. Do tego w 48eb079 „wariant A” oznacza wariant ODRZUCONY (wysokość wycinka nos–broda). W normatywnej checkliście stoi więc obok siebie „48eb079 … wariant C; … wariant A”, co czytelnik może odebrać jako sprzeczność.

## 4. Zakres i tabele — TRUE (z zastrzeżeniem)
- W docs/ zmieniono 3 pliki i 6 linii. Wszystkie zmiany dotyczą miary ust. Zastrzeżenie: allowlista dopuszcza K-17 tylko wtedy, gdy brzmi „wysokości”, a K-17 tak nie brzmiał. Zmiana jest merytorycznie zgodna z 48eb079 („K-17 … każe mierzyć szerokość”), ale jej podstawa procesowa nie jest zapisana.
- W zakresie 08a8bf0..HEAD jest też commit 9d8979f (GRAF-API-006, katalog weryfikacja_D2_eksporty). To inny temat, który nie narusza tej allowlisty.
- Kolumny policzyłem skryptem, dzieląc po `|` z pominięciem `\|`. Obie wersje, 08a8bf0 i HEAD, mają 0 wierszy niezgodnych z nagłówkiem tabeli. B-112 ma 10 kolumn, K-17 i K-51 po 5.

## 5. Uwagi EVAL
- **N1 — sprzeczność, nie kosmetyka.** REJESTR:425: pogrubiony nagłówek dopisu nadal stwierdza „wiersz B-112 bez zmian;”, a ślad tuż obok mówi, że wiersz zmieniono. Według zasady „było → jest” tekst „było” może stać tylko w śladzie, nie jako żywa treść. Tutaj nieaktualne zdanie zostało i podaje nieprawdę o wierszu, który właśnie poprawiono. Czytelnik, który przeczyta tylko nagłówek, uzna, że B-112 nadal brzmi „wysokości”. Raport Operatora („jest: wiersz B-112 zmieniony”) opisuje stan, którego w pliku nie ma.
- **N2 — wymaga poprawki.** Patrz pkt 3: odnośnik do niezapisanej decyzji, z kolizją nazwy wariantu.
- **N3 — można zostawić.** REJESTR:172 i :416 przypisują próg tylko f1a8ded i nie podają miary, więc nie są sprzeczne. Leżą poza allowlistą.
- **N4 — można zostawić.** „z »usta małe« w karcie” i „w których karta przewiduje »usta małe«” znaczą to samo.

## 6. Najsłabszy element
Żywe zdanie „wiersz B-112 bez zmian” w REJESTR:425 przeczy poprawce, którą ten sam akapit dokumentuje.

## WERDYKT: ODRZUCONA (runda 1 z 6)
Do Operatora wracają tylko dwie poprawki:
1. REJESTR:425: usunąć żywą frazę „wiersz B-112 bez zmian; ” z nagłówka dopisu. Ślad „było »wiersz B-112 bez zmian« → jest …” zostaje, a „jest” ma odpowiadać tekstowi.
2. CHECKLISTY:54 (K-17): usunąć ze śladu „; decyzja zlecającego GRAF-API-007, wariant A”. Wystarczy odnośnik 48eb079, który wprost obejmuje K-17. Druga możliwość: orkiestrator dopisze KOREKTĘ do ZLECENIA, a ślad wskaże ją bez etykiety „wariant A”.

Pozostałe linie należy zostawić bez zmian. Po poprawce wystarczy krótki Eval r2 tych dwóch linii.

DEPLOY/PUSH: NIE WYKONANO. READY_FOR_DEPLOY: nie wystawiam.
