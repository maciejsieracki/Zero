# EVAL: skill zero-weryfikacja-zdjec

**Werdykt: PWN** (3 poprawki obowiązkowe, reszta kosmetyka).

Kolejność: źródła (rejestry, wytyczne, DECYZJE), skill; raportu operatora nie czytano.

## Poprawki
1. Brak ECHO-314: skill sam wymaga pełnej ścieżki Operator, Evaluator, FC (inny agent), dopiero włączenie; do zatwierdzenia ma status "po operatorze, niezatwierdzone". Dodać w p. 1 lub 3 i zaznaczyć, że FC jest obowiązkowy także dla EVAL.
2. Odsyłacz "ECHO-250…313" powinien kończyć się na 314.
3. P. 4 nie wspomina ECHO-297: polecenie właściciela poprawiania klatek "z zastrzeżeniem" (sc. 7) ma pierwszeństwo przed pomijalnością; ECHO-298 (scena po scenie). Dodać zdanie, inaczej Evaluator może uznać takie wady za pomijalne.
4. Kosmetyka: dodać limity operatora (prompt 650, raport 400 słów) jako wskazówkę dla oceny bramki; p. 6 wspomnieć wyjątek ECHO-285/297 (jawne dodatkowe rundy).

## Sprawdzone, zgodne ze źródłami
- Kolejność karta, obraz, hash, raport (BG-520); limity 250 słów i wc -w (BG-522); BG-521, 525, 528.
- ECHO-290/291 pomijalne; ECHO-309 retusz lokalny najpierw; limit 3 rund (ECHO-280, BG-017, 527); ECHO-306/307; ECHO-308/310; BG-016 maks. 2 RL.
- Zakazy: klucze, Artifact, obejścia, urządzenia, identyfikatory modeli, wiek dziecka. Brak sekretów i identyfikatora modelu w treści.
- Frontmatter poprawny, opis z wyzwalaczami. Użyteczny dla nowego agenta; długość ok. 990 słów akceptowalna.
- Odnośniki istnieją (rejestry, lista, wytyczne, audyt, retusz_UJ13-03.py, meta, EVAL_UJ13-*, RAPORT_BV1-4, EVAL_UJ8-*).
