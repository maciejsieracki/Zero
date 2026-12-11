# FC SC7 wideo (plan, ECHO-311)

**Werdykt: Z ZASTRZEZENIEM**

## Sprawdzone niezaleznie
1. GOAL ECHO-311: podzial na 29 klipow, plan dzwieku, karty i wytyczne, kosztorys, 0 USD, bez generacji. Spelniony technicznie. Niespelniony w czesci "do zgody wlasciciela": patrz zastrzezenia.
2. Szesc ujec (UJ8-03, 12, 16, 17, 23, 28): wszystkie 35 plikow klatek z PLAN istnieje w repo. Obejrzano 17 KONIEC i 28 START: zgodne z karta (Vera plecami przed zamknietymi drzwiami; Marek z Aga, kuchnia). Okna ust i montaz w spec = karta.
3. Fabula i dialogi: diff vs kopia to 10 linii opisowych (kadry, A0.2 UJ8-09); kwestie bez zmian.
4. Koszty wlasnym rachunkiem: A 11,57 (11,61 wg stawki 0,0675), B 39,75, C 1,96. Zgodne.
5. Dry-run montazu: kod 0, 29 z 29 klipow bez wideo (OCZEKUJE). Dzwiek 29/29.
6. Rundy: trzy EVAL (r1-r3), bez ukrytych uwag.
7. "Bramka zna 6 z 35": opisane uczciwie jako blokada generowania. Nic nie generowano.

## Zastrzezenia
- **DO_DECYZJI nie nadaje sie do wyslania.** Pkt 2 i 4 zawieraja zargon ("Q25", "bramka klatek", "A0.2/A0.4", "stopklatki") i nie podaja wariantow. Wlasciciel nie wie, o co decyduje. Przepisac z opcjami i zaleceniem (zadanie orkiestratora).
- **Spec w repo jest nieaktualny.** Uruchomienie generatora zmienia `bramka_powody` UJ8-09 (spec nadal cytuje "BRAK AUDIO"; karta juz nie). Przebudowac i zacommitowac spec, potem dry-run. Zmiany cofnieto, nic nie edytowano.

## Decyzje
Wlasciciel: wariant (zalecenie A), jezyk UJ8-25/26, nagrania 9 kwestii, drzwi UJ8-18. Techniczne: rozszerzenie bramki, dzwiek z generatora.
