# FC — GRAF-API-003-reguly-P02 (Final Control)

Sprawdzany commit: HEAD = ecada2e (gałąź claude/grafika-api), baza d366f65. Oceniam wytwór, czyli 3 pliki docs, a nie raporty.

## WERDYKT: **ODRZUCONA** (jedna poprawka źródła reguły, w 4 miejscach)

## Punkty

**1. Zlecenie przed Operatorem: TRUE.** Zlecenie powstało w d17e506 (13:01:33). Uzupełnienie 1 dodano w d366f65 (13:02:59): to tylko dopis (+8, oznaczony „Ślad korekty”). Pierwszy commit Operatora to 29998be (13:04:53). Linia GOAL w d366f65 i w HEAD jest identyczna, a ZLECENIE.md po d366f65 nie było zmieniane.

**2. ID i rundy: TRUE.** Wszystkie raporty i EVAL mają ID „GRAF-API-003-reguly-P02”. Są pliki r1, r2 i r3, a commity 29998be→c02639b, 4418fda→9970f28 i dc5743c/68350b4/b68653a→ecada2e idą po kolei. Licznik nie był zerowany: zużyto 3 z 6 rund. W zleceniu nadal stoi „RUNDA: 1 z 6”, czyli stan z chwili startu, co jest dopuszczalne.

**3. Werdykty EVAL a artefakt.**
- (a) KONIEC: TRUE. B-239…B-242 mają w rejestrze opis, klatki P02, przyczynę i odnośnik do FC_P02 p. 7. W §5a są K-47…K-50, a K-51/K-52 pochodzą z decyzji. W tabeli pokrycia są 4 wiersze B plus wiersz B-112. §11 instrukcji ma dla każdego B „rób / nie rób” i „sprawdź”. Przy B-242 jest to reguła oceny, co pasuje do błędu procesu.
- (b) Tylko dopisy: TRUE. Polecenie `git diff d366f65 HEAD -- docs/ | grep '^-[^-]'` nic nie zwraca.
- (c) Wierność decyzjom: **FALSE w jednym zdaniu.** K4, próg ust 40 px i zakaz zbliżenia zgadzają się z f1a8ded. Próg ×1,5, przedział ×1–×1,5 i sposób liczenia skali zgadzają się z 581464d. Zdanie „brak któregokolwiek elementu paczki = BLOCK dowodu” jest w K-52, w akapicie „Zawartość paczki” w rejestrze i w §11, a podano przy nim źródło „decyzja orkiestratora (f1a8ded)”. Nota f1a8ded wylicza tylko zawartość paczki i nie podaje skutku. Skutek BLOCK pojawia się wyłącznie w streszczeniu zlecenia (uzupełnienie 1).
- (d) Kolumny: TRUE. Skrypt dzieli wiersze po `|`, pomija `\|` i porównuje wiersze dodane w diffie z nagłówkiem ich tabeli. Rejestr: 8 wierszy, 0 rozbieżności. Checklisty: 13 wierszy, 0 rozbieżności.

**4. PASS-WITH-NOTES r3.** Uwaga 1 (w raporcie brak numerów commitów) jest kosmetyczna. Uwaga 2 nie jest kosmetyczna, bo dotyczy źródła reguły. Są też zapisy sprzeczne z tym zdaniem:
- FC_P02 p. 7 NOWY-3: „Brak pliku natywnego = WAIT procesowy”;
- nota orkiestratora 17309b6 (13:10, późniejsza niż f1a8ded i uzupełnienie), pkt (4): „WAIT procesowy UJ8-14 (brak pliku natywnego i masek) zostaje”;
- FC_P02_r2_UJ8-14 (a22456e/276d4cc): werdykt WAIT z tego samego powodu.

Według nowego K-52 UJ8-14 dostałby BLOCK, a według decyzji obowiązującej w tym samym dniu ma WAIT. EVAL r3 w pkt 2 uznał zdanie za TRUE, bo opiera się ono na zleceniu, ale nie sprawdził go z 17309b6. PASS-WITH-NOTES ukrywa więc uwagę, która dotyczy źródła i granic reguły.

Wyjątek: w K-49/B-241 zdanie „×1–×1,5 bez zapisanej skali i pliku natywnego → nie dopuszczone” ma oparcie w 581464d („dozwolona, gdy…”). Do poprawki jest tylko nazwa skutku: BLOCK dowodu czy WAIT.

**5. Allowlista: TRUE.** `--stat` pokazuje 3 pliki docs z allowlisty i katalog tematu. Dwa pliki w `2026-12-10_weryfikacja_P02/` pochodzą z commitów tematu GRAF-API-002 (2031710, a22456e, 276d4cc, bddc670), a nie od tego Operatora. `autobot/`, brief i karty nie są zmienione.

**6. Spójność rejestru: TRUE poza p. 4.**
- B-239…B-242 to kolejne wolne numery: w bazie było 238 wierszy `| B-`, teraz jest 242, bez duplikatów.
- K-47…K-52 są wolne (w bazie ostatni był K-46).
- Licznik: 238 + 4 = 242. Wiersz „Razem 238” nie został ruszony.
- Wiersz B-112 jest bez zmian, a dopis ma osobny akapit.
- Nie znalazłem sprzeczności z K-36, K-37 i K-39, gdzie „niedostateczne dowody = WAIT” dotyczy geometrii i ciągłości. Jedyną sprzecznością jest sprawa WAIT/BLOCK przy braku dowodu, opisana w p. 4.

**7. Najsłabszy element:** skutek „brak elementu paczki = BLOCK dowodu” przypisano f1a8ded. W samej decyzji go nie ma, a późniejsza decyzja 17309b6 dla braku pliku natywnego i masek utrzymuje WAIT procesowy.

## Co wraca do Operatora (runda 4 z 6)

Dotyczy wyłącznie zdania o skutku braku elementu paczki. Miejsca:
- K-52;
- akapit „Zawartość paczki” w rejestrze;
- §11 „Zawartość paczki”;
- wtrącenie „BLOCK dowodu (K-52)” w K-49, B-241 i §11 B-241.

Do wyboru:
- **A:** skutek zgodny z FC_P02 i 17309b6, czyli „WAIT procesowy (klatka niezweryfikowalna, ECHO-215)”. Źródło bez zmian, a przy przedziale ×1–×1,5 zostaje „niedopuszczone bez zapisu (581464d)”.
- **B:** BLOCK zostaje tylko wtedy, gdy orkiestrator zapisze to w `autobot/DECYZJE.md` jako uchylenie 17309b6 pkt (4), a odnośnik będzie wskazywał tę notę.

Do czasu rozstrzygnięcia Operator zadaje orkiestratorowi pytanie ABC i nie zgaduje. Reszty wytworu nie zmienia.

READY_FOR_DEPLOY: nie wystawiam (poza rolą FC).
DEPLOY/PUSH: NIE WYKONANO
