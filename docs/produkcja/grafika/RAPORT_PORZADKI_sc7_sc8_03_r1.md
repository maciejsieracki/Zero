# Raport AutoBot — PORZADKI-sc7-sc8-03, runda 1 (Operator)

**STATUS:** READY_FOR_EVAL
**DOMAIN:** grafika (brief E01 sc. 7–8, blok 26)
**TEMAT:** PORZADKI-sc7-sc8-03 r1 (wyzwalacz: FC GRAF-API-006, Q1; decyzja orkiestratora: TAK)
**GOAL:** prompt bloku 26 briefu sc7–8 (UJ8-27 START i KONIEC) opisuje stan stołu zgodny z ciągłością M10, bloku 24/UJ8-24 START v2 i bloku 28, w tym talerz na podkładce ze sztućcami, chyba że karta P2 lub kadr wprost wyklucza stół z kadru.

**USTALENIA (przed zmianą):**
- Stół jest w kadrze. Karta P2 UJ8-27 podaje: KA, plan średni-ogólny na środek kuchni i przejście. W klatce końcowej wydruk leży na brzegu stołu obok przejścia. Klatka `uj8_27_r8/E01_SC07_UJ8-27_start_r8.png` (obejrzana przez Read) pokazuje stół w całości z prawej strony. Na stole są 3 kartki i kubek, talerza i podkładki brak.
- Kanoniczny stan stołu to 3 puste luźne kartki, talerz na podkładce i kubek ze sztućcami. Źródła: karta P2 sek. 3 (kartki „na stole” UJ8-23…29, wydruk od UJ8-27), K-010/K-012, `POPRAWKI_PACZKA_01` §3.8 oraz blok 28.
- `M10_mirrored.png` nie ma w repo, bo powstaje lokalnie (§0.6). Obejrzałem oryginał M10 (Read), który różni się od niego tylko odbiciem. Na okrągłym stole jest talerz na plecionej podkładce z widelcem i kubek ze sztućcami.
- `E01_SC07_UJ8-24_start_v2.png` nie ma w repo, więc stan stołu wziąłem z jego instrukcji (§3.8) i z K-012.
- Między źródłami nie ma sprzeczności, DECISION_REQUIRED nie było potrzebne. „Z widelcem” (Q1) i „ze sztućcami” (GOAL) to ten sam talerz z M10. Brzmienie wziąłem z bloku 28, żeby oba bloki były spójne.

**ZMIANY (tylko blok 26):**
1. START: zdanie o krześle i kartkach opisuje teraz cały stan stołu: 3 kartki, talerz na podkładce i kubek ze sztućcami, jak w M10_mirrored.
2. KONIEC: obok zdania o wydruku dopisany ten sam stan stołu, „unchanged from the start frame”.
3. Do obu negatywów dopisane „empty table, missing sheets, missing plate, missing mug”, tak jak w bloku 28.
4. Ślad „było → jest” jest nad tabelą bloku, poza blokiem kodu. Zawiera pełny poprzedni tekst trzech zmienionych miejsc, a w negatywie cały wiersz. Bloki promptów są czyste.
- „Dołącz” zostało bez zmian. UJ8-24 START v2 nie jest przyjęty, a allowlista wyklucza zmianę statusu.

**TESTY:**
- S-MACIERZ: `python3 -I narzedzia/macierz_zaleznosci.py check` daje DIFF RAZEM = 0.
- S-ZESTAW: `python3 -I narzedzia/skan_zestawu.py` daje polecenie (błąd) = 0.
- Wiek: blok 26 nie podaje liczby lat dziecka, jest „young child”. „29 years ago” to czas akcji.
- Nie dopisałem żadnych rekwizytów spoza źródeł.

**BLOKADY:** brak.

**UWAGI:** klatka r8 nie ma talerza i podkładki. Po tej zmianie wymaga ponownej generacji albo edycji lokalnej. Decyzja należy do orkiestratora i sesji graficznej, poza tym zakresem.

**NASTĘPNY KROK:** Evaluator r1.

**DEPLOY:** nie dotyczy.
**PUSH: NIE WYKONANO** (w chwili pisania raportu; commit i push następują po nim).
