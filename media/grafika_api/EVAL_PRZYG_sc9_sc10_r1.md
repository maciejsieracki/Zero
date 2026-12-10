# EVAL PRZYG-sc9-sc10-ZDJECIA, runda 1

STATUS: PASS-WITH-NOTES

TEMAT: pakiet pod zdjęcia sc. 9, T−7, sc. 10 (commit 24d5fa5, merge d2c3568); Evaluator niezależny, własne skrypty.

GOAL: zgodny ze zleceniem (lista klatek, wejścia, tryb ECHO-257, zależności, reuse ECHO-259/260, koszt); w raporcie skrócony, bez „wstawki T−7” w nazwie, bez wpływu.

ZMIANY: tylko 3 nowe pliki z allowlisty, bez usunięć, bez sekretów, bez ID urządzeń, bez wieku liczbowego dziecka. Płatnych wywołań 0.

TESTY (własne):
- Klatki: karty dają 12 + 7 + 45 = 64 START (UJ11-08a/b liczone osobno); KONIEC 3 (UJ13-10, UJ11-08b, UJ11-35; analiza sc. 10: 2); 67 i 13 baz zgodne.
- 67 bloków: każdy ma kadr, wejścia, tryb, zależność, stan; 66 w Flash, 1 Flash z kadru filmu, 13 baz w 5.5. Edit-mode nie występuje.
- Ścieżki w briefie i inwentarzu (86): braków 0.
- Liczby pytań przeliczone z tabel: Q47 30, Q49 38, Q50 20+4 bazy itd. zgodne z arkuszem (Q47: 28+2). Q55/Q56: arkusz 6 i 5, brief 10 i 10 po dziedziczeniu przez B1/B2; uzasadnione i zapisane. Q48 słusznie nie wstrzymuje (ECHO-229).
- Koszt przeliczony: bazy 0,62, klatki 1,21, razem 1,83; fala 0 ok. 0,27. Zapas 7 − 1,012 − 1,7 = 4,29 USD (mój 4,30) uwzględnia rezerwę sc. 7; rejestr: 1,012 USD. Uczciwe.
- macierz_zaleznosci: DIFF RAZEM = 0; skan_zestawu: błąd 0 (te narzędzia obejmują zestaw sc. 7–8, nie te pliki).

ZARZUTY:
1. Referencje postaci i miejsc (VERA_dzis64, VERA_P3_49, AGA_P3_19, AGA_dzis34, DABROWSKI_P3_55, DOKTORANTKA_P3_27, KAROLINA_19, M03, M08, M11, M12, M16, M17) mają stan „ISTNIEJE”, ale w DECYZJE i inwentarzu referencji brak śladu przyjęcia; plan traktuje je jak przyjęte. Brief to ujawnia, lecz ECHO-259 wymaga stanu przyjęta/nieprzyjęta.
2. UJ13-02 i UJ13-12 są GOTOWE, choć wejściem jest M17_glowny (wada: drzwi uchylone, wieża), a brief sam zapisuje ryzyko Q56 w UJ13-12.
3. Arkusz definiuje „tylko poprawki przy zmianie” jako generację od razu w wariancie A; pakiet wstrzymuje 64 klatki. Zgodne ze zleceniem i ECHO-262, ale fala 0 to tylko 7 pozycji.
4. Przyjęcie klatki sc. 5 (gabinet K1) nie zweryfikowane w DECYZJE.

BLOKADY: brak dla wygenerowania fali 0 po poprawce zarzutów 1–2; reszta czeka na odpowiedzi Q47–Q69.

NASTĘPNY KROK: runda 2 (drobna): oznaczyć stan referencji jako „nieprzyjęta” i zdjąć GOTOWA z UJ13-02/-12 albo zmienić wejście; potem FC.

DEPLOY/PUSH: NIE WYKONANO
