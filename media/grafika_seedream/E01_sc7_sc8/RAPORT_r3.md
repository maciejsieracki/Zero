# RAPORT KLATKI-sc7-sc8-SEEDREAM-PRZYG r3

**STATUS:** READY_FOR_REVIEW
**DOMAIN:** grafika / przygotowanie zleceń Seedream
**TEMAT:** KLATKI-sc7-sc8-SEEDREAM-PRZYG (ECHO-253), runda 3 z 3, po EVAL_r2 (PASS-WITH-NOTES, N4/N5)

**GOAL (dosłownie):** Dla każdej klatki sc7–sc8, która ma obraz na Git i nie jest PRZYJĘTA, istnieje gotowe zlecenie Seedream 5.5. Zlecenie zawiera wadliwy obraz, zaakceptowane referencje pokoju i postaci, prompt z poprawkami wziętymi wyłącznie z FIX sesji weryfikacyjnej oraz negatyw. Dry-run pokazuje, że każde zlecenie jest kompletne i nie wysyła nic do sieci.

## ZMIANY (tylko `media/grafika_seedream/E01_sc7_sc8/`)
1. **N4, przekłady:**
   - UJ8-21: „Recommendation (for the clip with speech)”.
   - UJ8-03: Marek ma kredę w UJ8-05/06, a w tym kadrze nie dorysowywać mu kredy.
   - UJ8-27: dodane „after pose correction 4.8-5.0”.
   - UJ9-04: usunięte „logos”.
2. **N5, D6:**
   - Pole `blokada` dla UJ9-04, -05, -06, -07 i -10 z przypisem `FC_KLATEK_sc7_sc8_P01_d.md` w. 31/36/40/44/53. `--generuj` odmawia z kodem 2, dopóki brak wpisu w `BLOKADY_ZDJETE`.
   - UJ9-07: „After D6”. UJ9-10: „wait for D6”.
3. **N1:** `--fix-z F` bez sekcji F daje czytelną odmowę z kodem 2, bez tracebacku.
4. **Flash:**
   - Blokada zdjęta. Identyfikator ma przypis do DECYZJE w. 1662–1664 i cennika model-pricing (2026-12-10).
   - Endpoint 5.5 jest oznaczony jako ZAŁOŻENIE i wypisywany przed wywołaniem.
   - Pierwszy błąd przerywa partię kodem 5, bez ponawiania.
5. **N6:** przypis „wejścia bez opłaty” wskazuje cennik model-pricing (2026-12-10) i ECHO-257 (DECYZJE w. 1661).
6. **Dodatek, pilot** `--generuj --pilot`:
   - FIX z C/D, najwyżej 3 klatki, wymagany przekład EN, bez blokady D6.
   - Rejestr 7 USD, model 5.5 lub 5.0-flash.
   - Wyniki trafiają do `wyniki/pilot/<klatka>_<model>_v1.png` bez nadpisywania (odmowa i zapis `xb`), potem SHA i wpis w rejestrze.
   - Bez `--pilot` nadal wymagana jest sekcja F. Generacji nie uruchamiano.

Zleceń: 28. Koszt 5.5: 2,156 USD za 1 podejście i 6,468 USD za 3. Flash: 0,504 i 1,512 USD.

## TESTY (pod `unshare -rn`)
- Dry-run 5.5 i Flash: 0 błędów kompletności, 0 żądań sieciowych.
- `--generuj` bez limitu, z Flash bez limitu, `--fix-z F`: kod 2. Moduły sieciowe nie są ładowane.
- Atrapa modułu, wszystkie przypadki z kodem 2 i bez urllib:
  - pilot z 4 klatkami;
  - pilot bez przekładu;
  - pilot z D6 (5.5 i Flash);
  - pilot przy rejestrze 6,99 USD;
  - bez pilota i bez F;
  - F z D6.
- DIFF RAZEM = 0, polecenie (błąd) 0.

## BLOKADY
1. Sekcji F i jej FC jeszcze nie ma (dotyczy generacji bez pilota).
2. Endpoint Flash to założenie.
3. D6 nierozstrzygnięte.
4. Zlecenia z Martą nie mają jej referencji (N8).

## NASTĘPNY KROK
Evaluator r3. Potem zgoda Q96 na pilot.

## DEPLOY
Brak.

PUSH: NIE WYKONANO
