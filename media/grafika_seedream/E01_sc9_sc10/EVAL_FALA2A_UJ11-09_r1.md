# EVAL FALA2A UJ11-09 START v1 (r1)

**Werdykt: FAIL**

SHA-256 pliku (531e3c00...9334) zgodny z wpisem w log_wywolan.jsonl. Brak tekstu i pseudo-napisów.

## Zgodne
- Aga: bob z przedziałkiem, taupe sweter, jeansy, usta zamknięte, spojrzenie w prawo.
- Pot z jedną chochlą, jedna ścierka, pokrywka na blacie (ECHO-258 / wymóg karty).
- Stół jak w K1: kubek, talerz z widelcem, trzy krzesła.
- Okno, szafa, framuga, światło wieczorne ciepłe: zgodne z K1.
- Nie ma wieku w obrazie (ECHO-223).

## Wady
1. **Obce stopy:** dwa białe tenisówki pod stołem (środek dołu) nie należą do Agi, której nogi są po lewej. Wygląda na drugą osobę lub duplikat; łamie zasadę „dokładnie jedna osoba”.
2. **Kadr:** prompt żąda zbliżenia od piersi, tło rozmyte. Jest plan średni (do bioder), cała kuchnia ostra.
3. **Ciągłość z K1:** zniknęły czerwony wiszący dekor i szuflady lady; lodówka przesłonięta, uchwytu nie widać. Kamera przesunięta względem karty (nie „od KA, lekko z prawej Agi”).
4. **Krzesło:** Aga siedzi na krześle przy kuchence, nie na „lewym krześle od strony przejścia”.

OCENA_FALA2_KLATKI_A_r1 przepuszcza ją jako „kandydata z uwagami”; pominięto stopy i kadr.

## Poprawka promptu
Dodaj: „Camera tight: head and chest fill the frame, background (including table) strongly blurred; NO feet, shoes or legs of anyone visible, nothing under the table; Aga seated on the left table chair; the red round wall hanging stays on the back wall”. Do AVOID: „white sneakers under table, second pair of legs, feet”. Ponów 1 próbę (5.5).
