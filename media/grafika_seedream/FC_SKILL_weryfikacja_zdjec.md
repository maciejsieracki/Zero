# FC: skill zero-weryfikacja-zdjec (po rundzie 2, commit 8198acf)

**Werdykt: ZAAKCEPTOWANA.** Brak wad. Jedna uwaga kosmetyczna (poniżej), bez wpływu na użycie.

Kolejność: skill, źródła, dopiero potem EVAL r1 i r2.

## 1. GOAL
Symulacja nowego Evaluatora: kolejność pracy (p. 1), werdykty i granica PWN (p. 2), format EVAL i limity (p. 3), co pomijalne (p. 4), retusz lokalny z meta (p. 5), limit rund (p. 6), błędy generatora w kolejności sprawdzania (p. 7), błędy procesu (p. 8), prezentacja właścicielowi (p. 9), zakazy (p. 10). Kroki są wykonalne bez zgadywania; wzorce i odsyłacze istnieją. GOAL spełniony.

## 2. Podstawa werdyktu Evaluatora (4 próbki ze źródeł)
- ECHO-290/291 w WYBORY_TRWALE: pomijalne i powód rundy zgodne z p. 4.
- BG-510 w rejestrze sc9/10: "walec bez stawu", retusz anatomii pogarsza; zgodne.
- BG-520/522/525: kolejność, `wc -w`, PWN nie spłaszcza karty; zgodne.
- ECHO-314 w DECYZJE i WYBORY_TRWALE: ścieżka i status "niezatwierdzony"; zgodne.
Dodatkowo WYTYCZNE: 650/400 słów zgodne. EVAL opiera się na artefaktach.

## 3. Zakres
PASS nie ukrywa uwag. ECHO-306/307/309: zasady są w WYBORY_TRWALE (306, 309) i WYTYCZNE; DECYZJE ma tylko odwołania. Nie wada skilla: odsyłacze wskazują WYBORY_TRWALE. Sugestia opcjonalna: dopisać tam numery przy p. 5 i 9.

## 4. Licznik rund
2 (PWN, PASS). Zgodny.

## 5. Spójność ze skillami
Skille scenariuszy i filmów odsyłają do tego skilla; limit 3 rund, retusz przed rundą (ECHO-309), kolejność karta-obraz-raport, EVAL do 250 słów: zgodne, bez sprzeczności.

## 6. Higiena
Brak sekretów i identyfikatorów modeli. 1082 słów skilla.
