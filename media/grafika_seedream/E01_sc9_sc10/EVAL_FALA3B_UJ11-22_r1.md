# EVAL FALA 3B — UJ11-22 START v1 (niezależny Evaluator)

**Werdykt: FAIL** (kadr i tło niezgodne z kartą i promptem; tożsamość i kostium OK).

SHA-256 pliku d81d2203…b51acd zgodny z `log_wywolan.jsonl` (wpis UJ11-22_START_v1, model 5.5, 0,067 USD).

## Zgodne
- Vera: blond z siwizną, kok, niebieskie oczy, zmarszczki, czarny żakiet, biała bluzka — zgodne z VERA_P3_49. Wzrok lekko w prawo, usta zamknięte, spokojna twarz.
- Kuchnia z K3: żółtawe ściany, czarne okno z drobnymi światłami, lampa sufitowa, stół, krzesła. Brak tekstu, pseudo-napisów i obcych osób.
- Światło nocne, ciepłe, zgodne.

## Problemy
1. Kadr: karta wymaga zbliżenia Very siedzącej. Jest plan średni do bioder, szeroki kąt, twarz ok. 15% wysokości. Za mało do kiwnięcia głową w 4 s.
2. Tło: prompt kazał „softly blurred”; tło jest ostre (stół, piec, szafa, zlew czytelne). Operator zastrzegł słusznie — to usterka, nie notatka.
3. Pozycja: nie widać krzesła ani siadania; Vera pochylona, wygląda na stojącą. Dłonie ucięte, dolny róg zasłonięty piecem.
4. Z lewej piec zajmuje ok. 20% kadru, odciąga uwagę.

## Poprawka promptu (v2)
„Tight head-and-shoulders close-up, face filling about 40% of frame height, Vera seated, shoulders square to camera, eyes slightly to frame-right. Shallow depth of field: kitchen behind her strongly out of focus, only warm blurred shapes, ceiling lamp as soft glow. No stove or hands in frame.”

Usunąć lub zmienić uwagę „kadr szeroki” z K3 na „tło tylko z koloru i światła K3”. Zostawić BLUR i NOICON.
