# EVAL UJ11-06 START v1 (Evaluator, r1)

**Werdykt: FAIL** (jedna usterka ciągłości, tania poprawka)

SHA-256 a61c226d... zgodne z logiem (UJ11-06_START_v1). Brak płatnych wywołań.

## Zgodne
- Aga: bob, taupe sweter, dżinsy, białe tenisówki, profil, usta zamknięte; twarz wg referencji.
- Vera: kok, czarny żakiet, kremowa bluzka, wzrok w dół, jeden biały kubek; wg referencji.
- Dokładnie dwie osoby, brak tekstu. Wieku nie podano (ECHO-223).
- Wnętrze wg K1 v2; plecak po lewej od przejścia, drzwi korytarza zamknięte; jeden garnek z chochlą, miska, łyżka, podkładka.
- Światło ciepłe, granatowe okno.

## Usterki
1. **Lodówka:** prompt i K1 mają zawiasy z lewej, drzwi otwarte w lewo. Na klatce drzwi otwarte w prawo, zawias po prawej. Sprzeczne z regułą ciągłości.
2. Pokrywki garnka nie widać na blacie.
3. Usta Agi ok. 15 px, poniżej progu K-17 (ok. 29 px, ECHO-226); Aga mówi w klipie.
4. Ręka na klamce niejednoznaczna (ma być prawa).

## Poprawka promptu
Dodać: "refrigerator door hinged on the LEFT edge, swings open toward frame-LEFT, handle on its right edge; never opens toward frame-right"; "camera one step closer, Aga's head about one tenth of frame height"; "lid lying flat on the counter". Negatyw: "fridge door hinged on the right".
