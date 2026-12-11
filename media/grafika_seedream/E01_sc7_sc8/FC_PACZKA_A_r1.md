# FC paczka A (przejęcie sc. 7-8), r1

Obejrzałem wszystkie pięć plików (r3, r3_lokalny, UJ8-02 r3, UJ8-03 r2, UJ8-05-06 r3) przed lekturą EVAL-i i raportów.

## Kontrole
- **SHA-256:** wszystkie klatki paczki zgodne z rejestrem; r3_lokalny zgodny z meta.
- **Licznik rund:** zgodny z liczbą wpisów rejestru (01=3, 02=3, 03=2, 05-06=3, 09=2, 17=3). UJ8-02 _r3: pilot (v1) liczy się jako r1, więc brak cichego resetu.
- **Koszt rund 1-3 (rejestr, bez pilota):** r1 0,287; r2 0,362; r3 0,252; razem 0,901 USD (z UJ8-09 i UJ8-17). Uwaga: suma całego rejestru 8,954 USD przy zapisanym limicie 7,0, do decyzji właściciela.
- **UJ8-17:** rejestr 0,067 USD (r1-r3); RAPORT_FALA r1 podaje 0,059 (to cena KONIEC). Rozjazd 0,008 USD; wiążący rejestr.
- **EVAL-e:** opisy zgodne z obrazami (drzwi, krzesła, kredy, osoby).
- **PASS-WITH-NOTES:** UJ8-03 EVAL zbyt łagodnie ocenia odstępstwa od karty (patrz niżej), reszta uwag jawna.
- **Retusz UJ8-01:** różnica tylko w oknie 33x12 px na półce (usunięty szary ogryzek), reszta obrazu identyczna, brak szwów. Czysty.

## Werdykty
- **UJ8-01 (używać r3_lokalny):** ZAAKCEPTOWANA. Dwa krzesła, układ K3, bez postaci i tekstu.
- **UJ8-02 r3:** ZAAKCEPTOWANA Z ZASTRZEŻENIEM. Przednie krzesło stoi przed Markiem i zasłania mu nogi, a karta mówi "za nimi"; oboje w profilu, słaba różnica głębi. Runda 3 wyczerpana, korekta w kadrowaniu.
- **UJ8-03 r2:** ZAAKCEPTOWANA Z ZASTRZEŻENIEM (najsłabsza). Vera w profilu zamiast 3/4, ręka z kredą dotyka tablicy (karta: start bez pisania), otwarta szuflada z kredą, której nie ma w bazie K1, Vera zasłania tablicę. Pozostała 1 runda, jeśli animacja wymaga innej pozy.
- **UJ8-05-06 r3:** ZAAKCEPTOWANA. Dwa krzesła, jedne drzwi, kredy poprawne; drobne: krzesła na środku podłogi, schemat lekko inny niż wzorzec B.

## Poza paczką (STOP, bez werdyktu)
- **UJ8-09:** EVAL r2 i r2_lokalny: FAIL (kompozycja); licznik 2, przygotowany prompt r3 bez krzeseł, nie generowano.
- **UJ8-17:** EVAL r2 FAIL, r3 FAIL (kreda na półce); licznik 3, retusz lokalny nie wyszedł czysto, brak pliku wynikowego.

## Najsłabsza klatka
UJ8-03 r2.
