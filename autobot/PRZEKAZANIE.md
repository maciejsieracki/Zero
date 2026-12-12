# ZERO — przekazanie (zastępowane w całości)

Stan na 2026-12-10. Zasada (ECHO-241): ten plik aktualizuję i wypycham na Git po każdym istotnym kroku, nie tylko przed kompresją. Wszystko, co powstaje w sesji, idzie na Git od razu.

## Gdzie jesteśmy

- Odcinek E01 „ADAM”, fokus: sceny 7–8.
- Komplet dla agenta graficznego wydany właścicielowi:
  - INSTRUKCJA_DLA_CZATU.md (FC 5b522b7);
  - POPRAWKI_PACZKA_01_sc7_sc8.md (FC 34945d0);
  - ZIP E01_sc7_sc8_referencje.zip (28 MB).
- Nie używać starego `media/grafika_brief/INSTRUKCJA_DLA_CZATU_sc7_sc8_poprawki.md` (zastąpiony).
- Właściciel 2026-12-10 rano zmienił kolejność pracy agenta graficznego na niezależne ścieżki (5361a86, 4a22ccb, 1f0197d) i dodał skill `.agents/skills/zero-weryfikacja`.
- Tematy zamknięte ostatnio (FC PRZYJĘTA): PORZADKI-sc7-sc8-01 (09ad2b3), GRAF-POPRAWKI-PACZKA01-sc7-sc8, INSTRUKCJA-sc8-SPOJNOSC (r7), GRAF-sc10-KUCHNIA-ECHO229 (r4).

## Na co czekamy

- Mała Aga, obraz A (`AGA_P2_mala_glowny.png`, 3:4, 1728×2304): robi go agent graficzny w czacie według `media/grafika_brief/REF_MALA_AGA_sc7.md` (FC b778714). Po wyniku: Evaluator → FC → akceptacja właściciela (ECHO) → obrazy B–D → klatki D2 (UJ8-24 KONIEC, -25, -27, -28, -29) i przepisanie bloków 23–28 briefu.
- Nowe klatki sc7–8 od agenta graficznego: po każdej dostawie Evaluator → FC.

## Reguły stałe (skrót; pełny tekst w DECYZJE)
- **REGUŁA KONTYNUACJI (ECHO-385/387/388) — bez tego nie generuj:** scena i widok bez zmian = pierwszą klatką nowego klipu jest ostatnia dobra klatka poprzedniego ujęcia (bez przetwarzania, z SHA); z samych referencji/opisu tylko przy zmianie sceny/widoku, z uzasadnieniem w raporcie; wada tej klatki do raportu i właściciela, bez cichej podmiany; Evaluator/FC: SHA pierwszej klatki ≠ SHA ostatniej klatki poprzedniego ujęcia = FAIL (chyba że opisany wyjątek). Pełny blok: `autobot/BLOK_REGULA_KONTYNUACJI.md`.

- Generowanie obrazów przez API od 2026-12-10 (ECHO-237). Przed pierwszym użyciem podaję koszt; klucz wyłącznie przez request_credential.
- Rundy naprawcze aż do skutku, bez pytania (ECHO-240). Licznik rund jawny, nota w DECYZJE przed każdą rundą powyżej 3. Powtórzony błąd = zmiana podejścia.
- Każda paczka dla agenta graficznego: obowiązkowy skan całego zestawu (`narzedzia/skan_zestawu.py`) u Evaluatora i FC. Macierz zależności: `python3 -I narzedzia/macierz_zaleznosci.py check` = DIFF 0.
- Wiek małej Agi i dziewczynek ze zdjęć nigdy liczbą (ECHO-223), bez kokard (ECHO-190), −20.5 LUFS (ECHO-199).
- Wszystko, co tworzę, od razu na Git (ECHO-241).
- Ponowne użycie referencji (ECHO-260): pomieszczenie lub postać, które już wystąpiły i mają przyjęty obraz, bierzemy z istniejącego obrazu. Nową referencję generujemy tylko dla rzeczy, które pojawiają się po raz pierwszy, albo dla brakującego widoku. Taki nowy obraz robimy z istniejącego jako wejścia.
- Kolejność (ECHO-259): najpierw komplet przyjętych referencji postaci i pomieszczeń, potem klatki. Pierwsza generacja w Seedream 5.5, kolejne z referencjami (ECHO-257).
- Każdą pracę zleca się subagentom (polecenie właściciela, 2026-12-10).
- Praca nie czeka na pytania (ECHO-262): po zadaniu pytania biorę kolejne niezablokowane tematy. Otwarte pytania do właściciela: Q98–Q102 (mapowanie w DECYZJE, zamknięcie REF-INWENTARZ).

- **Format pytań do właściciela (ECHO-347):** numer pytania P<n>, numer sceny filmowej i czas m:ss z wersją filmu; wiele pytań = lista numerowana; odpowiedź „P<n> = <litera>”.

- **Modele wg ról (ECHO-355):** Evaluator i Final Control = model wyższej klasy (parametr modelu w zleceniu, nazwę podał właściciel w czacie); Operator i obrona = standardowy. Nie zapisuj identyfikatorów modeli w repo. Effort = medium dla wszystkich ról (ECHO-356). Obowiązuje od nowych zleceń.

- **Pokoje (ECHO-360):** każdy pokój = rzut z góry + numerowane klatki ścian (W1…Wn); generator dostaje schemat i numer ściany, nie opis z pamięci.

- **Workflow (ECHO-368):** wszystkie prace AutoBot idą jako workflow (Operator→Evaluator→Obrona→Evaluator→FC); wcześniej załadować skill workflow-authoring.

## Twardy bit

- Co 30 min (minuty 13 i 43): git pull, szukanie nowych zdjęć, poprawek i raportów agentów; jeśli coś nowego — Evaluator → FC i krótki meldunek dla właściciela.
- Zadanie jest sesyjne: ginie przy restarcie kontenera lub sesji. Po starcie sesji sprawdzić CronList i odtworzyć, jeśli go nie ma.

## Kolejka po sc7–8

1. Porządki: zrobione (PORZADKI-sc7-sc8-01, FC 09ad2b3). Zostało: KARTY_UJEC_P2 w. 192 (kadr KA szerszy niż baza; możliwe pytanie treściowe) i reguła dziedziczenia PRZYJĘTY w macierzy (bez skutku dziś).
2. sc10: decyzje Q47, Q49, Q50, Q58, Q62, Q64, Q68, Q69, Q83 (zadać jako Q95+), drobiazgi FC r4.
3. sc9: drobiazgi.
4. Ciągłość „drugi rząd” w innych kartach; luka 11,46 s w sc8.
5. Test natywnego audio Seedance (ECHO-218) — za zgodą, z kosztem.

## Liczniki

Następne Q = Q95. Następne ECHO = ECHO-247.

## Sesja graficzna (ECHO-242)

- Sesja „ZERO — grafiki (API GPT)”, id session_01Eq7NKG7t26qq4pskQ9t77W, gałąź claude/grafika-api. Karta: autobot/SESJA_GRAFICZNA.md.
- Klucz OpenAI jest już w środowisku. Koszty API GPT pomijalne, bez pytania (ECHO-244). Kontrola i do 5 poprawek w całości w sesji graficznej (ECHO-243/244); do mnie trafiają tylko gotowe grafiki albo raport niepowodzenia.
- Zadanie startowe (bez płatnych operacji): test API, lista modeli, cennik ze źródłem. Raport w media/grafika_api/2026-12-10_start/RAPORT.md na tej gałęzi.
- Twardy bit sprawdza też gałąź claude/grafika-api (`git fetch origin claude/grafika-api`).
- 2026-12-10: GRAF-API-001 (obraz A małej Agi) ZABLOKOWANY — konto OpenAI bez środków (429 insufficient_quota). Czeka na doładowanie przez właściciela; potem sygnał do sesji graficznej. Negatyw promptu doklejany po znaczniku „NEGATIVE PROMPT (do not include any of these): ” (decyzja techniczna orkiestratora).
- (nieaktualne: 9:30 — sprostowane na 21:30)
- Godzina potwierdzona przez właściciela: API OpenAI dostępne po 21:30 (2026-12-10). Sesja graficzna wznawia GRAF-API-001 o 21:35; orkiestrator sprawdza o 22:05.
- ECHO-246: wzorce małej Agi A–D zatwierdzone przez właściciela (341bb68). GRAF-API-001 zamknięty bez generowania. Następny krok: przepisać bloki briefu 23–28 (D2) z załącznikami A–D i bez liczby lat, potem klatki D2.
- GRAF-API-003 scalony (reguły B-239…B-242, K-47…K-52, INSTRUKCJA §11).
- GRAF-API-004: od 21:00 sesja graficzna generuje brakujące klatki sc7–8 przez API wg kolejności w autobot/zlecenia/GRAF-API-004-sc7-sc8-generowanie.md. Agent graficzny w czacie nie dubluje tych klatek.


## Stan 2026-12-10 (po FC PORZADKI-02)
- PORZADKI-sc7-sc8-02 ZAMKNIĘTY (FC 0b84b59, 5 rund). UJ8-11 zwolnione dla sesji graficznej.
- GRAF-sc7-D2-BRIEF: Operator r1 uruchomiony (zapis 5c361d8). Po nim Evaluator → FC → sygnał D2 do sesji graficznej.
- Sesja graficzna: GRAF-API-004 od 21:00; ostatni jej commit na gałęzi głównej 80814d6 (poprawka UJ8-12 do ponownej weryfikacji).
- 80814d6 (UJ8-12 v2) wrzucił właściciel albo jego czat, nie sesja graficzna. Sesja weryfikuje to jako GRAF-API-005 (a1aa6a7). Brak pliku natywnego i masek, więc spodziewany WAIT procesowy.
- Otwarte pytanie do właściciela: czy jego czat wrzuca poprawki klatek równolegle z sesją graficzną od 21:00? Zasada robocza do odpowiedzi: przed każdą klatką sesja robi pull; jeśli klatka od właściciela już jest, sesja jej nie generuje, tylko ją weryfikuje.
- GRAF-API-005 (UJ8-12 v2 od właściciela): FAIL, RUN 2/5, plus WAIT procesowy (FC 47bd9e0 na claude/grafika-api). Powody: ślady łaty (B-234, B-190), 3 891 px zmienionych poza obszarem poprawki, brak pliku natywnego, masek, promptu i parametrów. Decyzja techniczna: bez nowszej wersji od właściciela do 21:00 klatkę przejmuje sesja graficzna i kontynuuje licznik od 2/5.
- GRAF-sc7-D2-BRIEF r1: Operator skończył (23e2356, cca429f), Evaluator w toku.
- GRAF-sc7-D2-BRIEF ZAMKNIĘTY (FC 50419d9). Sygnał D2 wysłany do sesji graficznej: UJ8-25, -27, -28. UJ8-24 KONIEC i UJ8-29 czekają na przyjęcie UJ8-24 START v2.
- 15:11: czat właściciela wrzucił 5 obrazów (bad0bba UJ8-25 v2, 26b97c5 UJ8-27 START R4, 8a9fcf2 eksporty UJ8-22/-26/-30). Sesja graficzna weryfikuje je jako GRAF-API-006 (d0ebe68), węzły a i b, potem FC. Z tego wynika, że właściciel generuje równolegle. Zgodnie z zasadą roboczą sesja nie dubluje tych pozycji o 21:00; eksport UJ8-10 zostaje u niej.
- GRAF-API-006 FC (9d8979f grafika-api): UJ8-25 START v2 PRZYJĘTY. Eksporty UJ8-22/-26/-30 czekają na wartość skali w manifeście. UJ8-27 R4 BLOCK; jeśli do 21:00 nie przyjdzie nowsza wersja, przejmuje ją sesja graficzna. Do zrobienia: zbiorczy temat statusów PRZYJĘTY w dokumentach i scalenie grafika-api po FC GRAF-API-007.
- Scalono claude/grafika-api 0c8aef4 (merge 97641d5): GRAF-API-007 (szerokość ust w B-112, K-17, K-51, INSTRUKCJA §11; FC r2) oraz zapisy weryfikacji GRAF-API-002, -005 i -006. Otwarte do najbliższego tematu reguł: N1 z GRAF-API-006 (zmiana kadru w celu osiągnięcia progu ust), dopis do B-227.
- ECHO-247: poprawki grafik robi sesja graficzna (właściciel zlecił jej to bezpośrednio). Przejmuje UJ8-12, UJ8-27, manifest eksportów, UJ8-24 START v2 i resztę paczki 01 i tabeli A. Następne ECHO = ECHO-248.
- SPROSTOWANIE ECHO-247: „druga sesja” to osobna sesja właściciela, która robi poprawki (commity „ZERO: corrected …”). Sesja graficzna weryfikuje, a generuje tylko to, czego tamta nie ruszyła, i dopiero od 21:00.
- 16:05: właściciel polecił sesji graficznej samodzielne poprawki przez API. Sprawdzenie API: /v1/models zwraca 200, ale generowanie zwraca 429 credit_balance_exhausted. Sesja sprawdza API co godzinę i o 21:00. Gdy środki będą, zaczyna od nietkniętych klatek P02 (UJ8-03, -05, -06, -08, -09, -13, -15, -16, -17, -18, -21, UJ9-03, -15, -17), przed każdą klatką robi pull i nie dubluje pracy drugiej sesji. PORZADKI-sc7-sc8-03 (talerz w bloku 26): Operator r1 w toku.
- PORZADKI-sc7-sc8-03: Eval r1 PASS-WITH-NOTES (a736e2e), r2 tylko N1 (prompt przypisuje kartki do M10). Kolejka: N2 — kanoniczna baza kuchni M10_mirrored nie ma w repo ani pliku, ani wzorcowego SHA-256 (każda sesja odbija lokalnie). Proponowany temat: zapisać plik lub SHA w media/referencje/miejsca/.
- ECHO-248: generowanie przez API wyłączone (kredyty 0, abonament nie działa z API). Grafiki generuje tylko druga sesja właściciela; sesja graficzna wyłącznie weryfikuje. Pozycje GRAF-API-004 trzeba przekazać drugiej sesji: są na liście STATUS_WERYFIKACJI. Następne ECHO = ECHO-249.
- Sesja graficzna zgłosiła przeoczenie: 4 commity drugiej sesji z 14:34–14:44 (39dd4dc, fe58e79, 9cc295d, ab355d7) nie zostały zweryfikowane. Weryfikuje je teraz jako GRAF-API-012 (1b7fb36). Heartbeat sprawdza już każdy commit z obrazami od de4b822, a nie tylko te od ostatniego commita. PORZADKI-sc7-sc8-04: Operator r1 w toku.
- ECHO-249: komunikacja z agentem generującym tylko przez media/grafika_wyniki/E01_sc7_sc8/OD_ORKIESTRATORA_DLA_GRAFIKI.md. Do właściciela nie piszemy o sprawach grafiki. Następne ECHO = ECHO-250.
