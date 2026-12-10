# EVAL UJ10-04 START v1 (Evaluator, niezależnie od Operatora)

**Werdykt: FAIL** (klatka ma odrzucenie na poziomie reguł promptu; miejsce i światło dobre)

**SHA-256:** c439d799...b238 zgodny z log_wywolan.jsonl (wiersz 24); 1 ref (M11 widok_N), zgodna z fala2_klatki_a.py.

**Zgodne:** fasada, daszek, jeden słup, poręcz po prawej, schody, drzwi ZAMKNIĘTE, dwie puste kartki, pusty plac, światło chłodne jak w referencji; styl anime spójny; brak tekstu, krzyża, napisów, masek; brak wieku dziecka (ECHO-223); brak osób na schodach i blisko kamery; skala ok. 1/5 wysokości.

**Odstępstwa:**
1. Zielone/oliwkowe kurtki: osoba 6 (oliwkowa bluza z kapturem) i 10 (zielona kurtka). Prompt i negative zakazują oliwkowej kurtki (barwa zarezerwowana dla Karoliny), więc ryzyko pomylenia postaci.
2. Telefony mają osoby 4 i 7, a nie 4 i 9; 9. (siwy mężczyzna) bez telefonu. Wymóg: telefon w prawej ręce, ekran ciemny.
3. Osoby 6, 8, 9 zwrócone twarzą w stronę kamery i rozpoznawalne (wymóg: bokiem/tyłem, twarze małe).
4. Widocznych 11 osób, nie 13; ostatnia ucięta (kolejka „wychodzi” z kadru, więc tolerowalne, ale licznik rozjeżdża się z kartą).
5. Ciemny cokół fasady po prawej (jest w referencji) zastąpiony jasną ścianą; drobna zmiana tła.

**Poprawka promptu (tylko to):** w SHOT dopisz: „Every person is in profile or seen from behind, head turned toward frame-LEFT; no one looks at the camera. Clothing only grey, navy, black, beige, brown; NO green, olive or khaki anywhere. Phones: exactly the 4th and 9th person, in the RIGHT hand.” Negative: dodaj „green jacket, khaki, face toward camera”. Ponów generację (5.5, 1 ref).
