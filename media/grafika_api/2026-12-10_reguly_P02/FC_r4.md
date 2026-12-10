# FC r4 — GRAF-API-003-reguly-P02 (Final Control)

Sprawdzany stan: HEAD = 515bfc7 (claude/grafika-api), wytwór z 0625913, baza d366f65. Oceniam 3 pliki docs, nie raporty.

## WERDYKT: **PRZYJĘTA**

## Punkty

**1. Zlecenie przed Operatorem, GOAL stały: TRUE.** Zlecenie powstało w d17e506 (13:01:33), Uzupełnienie 1 w d366f65 (13:02:59), a pierwszy commit Operatora to 29998be (13:04:53). KOREKTA 2 trafiła w 050c045 (13:17:22), przed rundą 4 (0625913, 13:18:15). `git diff d366f65 HEAD -- ZLECENIE.md`: 0 usuniętych wierszy, doszedł tylko nagłówek i dwa akapity KOREKTY 2. Linia GOAL jest bez zmian. Oba dopisy są oznaczone jako „Ślad korekty” i zmieniają skutek reguły, nie GOAL.

**2. ID i rundy: TRUE.** Wszystkie pliki mają ID GRAF-API-003-reguly-P02. Rundy idą po kolei: r1 29998be→c02639b, r2 4418fda→9970f28, r3 dc5743c/68350b4/b68653a→ecada2e→FC, r4 0625913→515bfc7. Wykorzystano 4 z 6 rund, licznik nie był zerowany. W zleceniu nadal stoi „RUNDA: 1 z 6”, czyli stan ze startu, tak jak w FC r3.

**3. Sprawdzenie wytworu**
- (a) KONIEC: TRUE.
  - Rejestr: B-239…B-242 mają w wierszach opis, klatki P02, przyczynę i FC_P02 p. 7 (NOWY-1…4).
  - §5a „Uzupełnienie 2026-12-10” (l. 222): K-47…K-50 wskazują B-239…B-242.
  - Tabela pokrycia: wiersze B-239…B-242 w l. 559–562.
  - Instrukcja §11: każdy B ma „rób / nie rób” i „sprawdź”. Przy B-242 jest to reguła oceny („OCENA — rób / nie rób”), co pasuje do błędu procesu.
- (b) Tylko dopisy: TRUE. `git diff d366f65 HEAD -- docs/ | grep -c '^-[^-]'` = 0.
- (c) Wierność decyzjom: TRUE.
  - f1a8ded: lista pięciu elementów paczki jest zgodna. Próg K-17 (≥ ok. 40 px, przy mowie BLOCK, bez mowy tylko „zamknięte/nieruchome”) jest zgodny. K4 jest zapisane jako wskazówka weryfikacji (środki siedzisk, barki to postacie). Zakaz zbliżenia daje BLOCK.
  - 581464d: > ×1,5 daje BLOCK. Przedział ×1–×1,5 jest dozwolony przy zapisanej skali i pliku natywnym. Skala = bok eksportu / bok wycinka.
  - 17309b6 pkt 4: brak elementu paczki daje „WAIT procesowy (ECHO-215) do czasu uzupełnienia” w K-49, K-52, B-241 (2×), „Zawartość paczki” i §11 (2×).
  - f1a8ded występuje już tylko jako źródło listy elementów.
- (d) Kolumny: TRUE. Mój skrypt dzieli wiersze po `(?<!\\)\|` i porównuje je z nagłówkiem tabeli w całych plikach. Wynik: rejestr 356, checklisty 458, instrukcja 23 wierszy, 0 rozbieżności.
- (e) Przyczyna odrzucenia usunięta: TRUE.
  - `grep -c 'BLOCK dowodu'` daje 0/0/0.
  - `grep natywn | grep -i block` trafia tylko w K-49, B-241 i §11 B-241, a tam BLOCK dotyczy wyłącznie skali > ×1,5 i małego wycinka. Brak pliku natywnego ma w tych miejscach skutek WAIT.

**4. Uwagi PASS-WITH-NOTES r4**
- Raport bez numeru commita r4: uwaga kosmetyczna. Commit 0625913 łatwo znaleźć w `git log`, ma jednoznaczny opis, a raport leży w tym samym commicie.
- Kolumna „Źródło” B-241 bez 581464d i 17309b6: uwaga kosmetyczna. Sprawdziłem faktyczny wiersz (rejestr l. 422). W tym samym wierszu, w kolumnie „Test / dowód”, przy progu stoi „wariant A (autobot/DECYZJE.md, commit 581464d)”, a przy WAIT, dwukrotnie, „17309b6 pkt 4 oraz KOREKTA 2”. Źródło każdej reguły jest więc podane przy niej samej. W kolumnie „Źródło” są FC_P02 i f1a8ded, czyli źródło błędu i zakazu, co jest prawdą, tylko nie jest pełne.
- „jeśli ich brak”: uwaga kosmetyczna. Oba odczyty, „obu” i „któregokolwiek”, dają ten sam skutek WAIT. Żadna reguła nie przypisuje BLOCK brakowi jednego z elementów. Brak pliku natywnego domyka osobno B-241 („Brak pliku natywnego = WAIT”) i K-52 („brak któregokolwiek”). Brak samej skali przy obecnym pliku natywnym da się odtworzyć według K-52 (rozmiar natywny ≠ eksport → rekord).

**5. Allowlista: TRUE.** Commity tematu (29998be, 4418fda, dc5743c, 68350b4, b68653a, 0625913) zmieniają tylko 3 pliki docs i katalog tematu. W tym zakresie są też zmiany w `weryfikacja_P02/`, ale pochodzą z commitów GRAF-API-002 (2031710, a22456e, 276d4cc, bddc670), które nie dotykają docs. `autobot/`, brief i karty nie są zmienione w d366f65..HEAD.

**6. Sprzeczności z istniejącymi regułami: brak.**
- B-239…B-242 są kolejnymi wolnymi numerami: 242 wiersze `| B-`, bez duplikatów.
- K-47…K-52 są wolne.
- „Razem 238” zostaje, a pod nim jest dopis +4 = 242.
- Wiersz B-112 jest bez zmian, z osobnym dopisem.
- Wcześniejsze zapisy o pliku natywnym (ECHO-215, K-31, K-36/37/39 „niedostateczne dowody = WAIT”) nie dają BLOCK za brak dowodu. Nowe WAIT jest z nimi zgodne, a także z FC_P02 NOWY-3.

**7. Najsłabszy element:** skutek WAIT opiera się częściowo na KOREKCIE 2, czyli na decyzji technicznej sesji, która rozszerza 17309b6 pkt 4 (tam: plik natywny i maski) na wszystkie elementy paczki, a w DECYZJE.md nie ma osobnej noty dla pełnej listy.

READY_FOR_DEPLOY: nie wystawiam (poza rolą FC).
DEPLOY/PUSH: NIE WYKONANO
