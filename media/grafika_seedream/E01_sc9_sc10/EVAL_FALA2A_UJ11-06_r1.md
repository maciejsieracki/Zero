# EVAL UJ11-06 START v1 (Evaluator, runda 1)

**Werdykt: FAIL** (jedna usterka ciągłości, tania poprawka)

SHA-256 pliku a61c226d... = wpis w log_wywolan.jsonl (UJ11-06_START_v1). Brak płatnych wywołań.

## Zgodne
- Aga: bob, taupe sweter, dżinsy, białe tenisówki, profil, usta zamknięte. Twarz zgodna z referencją.
- Vera: kok, czarny żakiet, kremowa bluzka, spojrzenie w dół, jeden biały kubek, usta zamknięte. Zgodna z referencją.
- Dokładnie dwie osoby, brak tekstu i pseudo-napisów.
- Pomieszczenie wg K1 v2: żyrandol, okno, kredens, szafka ze zlewem, kosz, dywaniki, trzy krzesła; Vera na tylnym krześle.
- Rekwizyty: jedna miska, łyżka, podkładka, jeden garnek z chochlą, ściereczka. Drzwi korytarza zamknięte, plecak po lewej od przejścia pod włącznikiem.
- Światło ciepłe, wieczorne, granatowe okno. Wieku nie podano (ECHO-223).

## Usterki
1. **Lodówka:** prompt i K1 mają zawiasy z lewej, klamrę z prawej (drzwi otwarte w lewo). Na klatce drzwi otwarte w prawo, zawias po prawej, klamra na zewnętrznej krawędzi. To jest sprzeczne z jawną regułą ciągłości. Korpus lodówki przesunięty względem K1.
2. Pokrywka garnka nie leży na blacie (nie widać jej).
3. Usta Agi w profilu mają ok. 15 px, poniżej progu K-17 (ok. 29 px, ECHO-226). Aga mówi w klipie, więc kadr "bliżej" jest za daleki.
4. Strona ręki na klamce niejednoznaczna (wymagana prawa).

## Poprawka promptu
Dopisać na początku CHARACTERS: "the refrigerator door is hinged on the LEFT edge and swings open toward frame-LEFT; the handle stays on the door's right edge, its inner face turned toward Aga; the door must NOT open toward frame-right". Dodać: "camera one step closer: Aga's head about one tenth of frame height". Dodać do negatywu: "fridge door hinged on the right". Pokrywka: "lid lying flat on the counter".
