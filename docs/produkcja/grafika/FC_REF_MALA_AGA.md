# FC — GRAF-sc7-REF-MALA-AGA-ECHO223

**Werdykt: ODRZUCONA** (jedna poprawka, jedno zdanie w BG-01).

Wytwór: `media/grafika_brief/REF_MALA_AGA_sc7.md` @ 486c8a9.

1. **GOAL/ID/rundy.** ID identyczne w 591d31d, 486c8a9 i obu ocenach; GOAL bez zmian (pakiet A–D, D2 ON HOLD). Rundy 2/3. OK.
2. **Werdykt r2 a artefakty (sprawdzone samodzielnie).** Jeden URL załącznika (`AGA_dzis34_glowny.jpg`, plik istnieje); B–D dołączają tylko wynik A. W 4 promptach pozytywnych zero liczby lat i zero negacji (grep: no/not/never/without/year). Sekcja 6: D2 tylko tabela, zero promptów. Linie ECHO 870/881/907/936 zgodne. OK.
3. **BG-01 — FAIL.** Właściciel w ECHO-223 powiedział tylko „Q38b – ale wieku nie podajemy”. Q38 B rozstrzyga wygląd i widoczną twarz. Zdanie „Child-image block Q-10 / RF-Z6 … **is closed by ECHO-223**” podaje zgodę na wygenerowanie jako fakt. A to jest odczyt orkiestratora. Etykieta ODCZYT ORKIESTRATORA stoi dopiero za tym zdaniem, więc pogrubione zdanie zamienia odczyt w decyzję. Cytat „D2 rozstrzygnięte” pochodzi ze „Skutku”, a nie ze słów właściciela.
   **Poprawka (zastąpić zdanie):** „Child-image block Q-10 / RF-Z6 (R01 §6.7.3; A03 RF-Z6): the owner's decision ECHO-223 (Q38 = B) fixes the look and the visible face; that it also lifts Q-10 and allows generating this reference image is the orchestrator's reading below, not an owner's decision.”
4. **Opis dziecka.** Neutralny i stosowny: proporcje, twarz, zwykłe ubranie, ręce puste, studio; nic cielesnego poza proporcjami głowy i kończyn. OK.
5. **Allowlista/sekrety.** Commity tematu: 591d31d (ten plik + 1 linia w BRIEF sek. 3), 486c8a9 (tylko ten plik). Brak sekretów i identyfikatorów modeli asystenta w wytworze. OK.

Po poprawce zdania BG-01 (r3) FC może przyjąć pakiet bez innych zmian. BG-06 pozostaje ☐.

## Runda 3 (faf6e36, ocena r3 efb0af1) — rundy 3/3

**Werdykt: ODRZUCONA.**

1. **BG-01.** Moje zdanie zastępcze jest w BG-01 dosłownie i oddziela decyzję właściciela (wygląd, twarz) od odczytu orkiestratora (zgoda na wygenerowanie). Operator dopisał jeszcze: „Generation waits for the owner's explicit confirmation”. Zmienił też wynik na ☐. Zmiany są spójne i ostrożniejsze. OK.
2. **Diff.** Jest 1 linia, tylko wiersz BG-01 w `REF_MALA_AGA_sc7.md`. OK.
3. **§4.0 „READY”: blokuje.** Tabela statusów to część wykonawcza zlecenia. Obraz A ma w niej status READY, a BG-01 ☐ (czeka na właściciela) i BG-06 ☐ stoją dopiero na końcu pliku, w §7. Generator albo osoba wysyłająca czyta §4.0 jako „można robić A”. To ten sam mechanizm co L1/B-238: status w briefie pozwolił generować mimo blokady. Dziś te same zmiany w BG-01 sprawiły, że A nie jest gotowe, więc to nie jest kosmetyka.
   **Poprawka (§4.0, wiersz A, kolumna Status):** „READY — owner checks A first” → „WAITS — BG-01 (owner's confirmation) and BG-06; then owner checks A first”.

Licznik rund jest wyczerpany (3/3), więc temat wymaga eskalacji do właściciela albo decyzji orkiestratora o rundzie dodatkowej.

## Runda 4 (dodatkowa, ECHO-235; e2e90f5, ocena r4 d9b1cb0) — rundy 3+1

**Werdykt: PRZYJĘTA.**

1. **§4.0.** Poprawka z r3 jest wprowadzona i dostosowana do zamkniętego BG-01: A ma status „WAITS — BG-06 …”, a B–D czekają na akceptację A. W pliku nie ma już słowa „READY”. Diff obejmuje tylko §4.0 i BG-01, zgodnie z ECHO-235.
2. **BG-01.** Q-10 zamyka decyzja właściciela ECHO-234 („Q90a”; skutek: „Zamyka blokadę Q-10 / RF-Z6”). Odczyt z r3 został jako historia. OK.
3. **Uwagi r4 nie stwarzają ryzyka wysłania za wcześnie.** Wysyłkę blokują BG-06 ☐ i zdanie „not sent before that”. „Check” w §4.1/L5 i „acceptance” w §4.0 to kosmetyka: oba słowa oznaczają, że B–D powstają dopiero po ocenie A przez właściciela. Koszt API to obowiązek procesu z ECHO-234/ECHO-220, a nie treść zlecenia. Warunek przed pierwszym generowaniem: podać właścicielowi koszt.
4. Licznik rund: 4 (3 + 1 za zgodą ECHO-235).

Ta FC wraz z oceną r4 wypełnia BG-06. Operator zaznacza BG-06 przed wysłaniem.
