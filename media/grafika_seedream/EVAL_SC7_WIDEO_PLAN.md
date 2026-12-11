# EVAL SC7 wideo (plan, ECHO-311)

**Werdykt: PWN** (3 poprawki opisowe, bez zmian kosztu i fabuły).

## Potwierdzone
- Fabuła i dialogi bez zmian: diff kart (tylko dopiski A0.5, K1b, SC7-WIDEO-01..06) i spec (kwestie, okna ust, montaż, długości identyczne; zmieniły się prompty i UJ8-20).
- 35 klatek z SC7_ZAMKNIECIE istnieje w repo; ścieżki START/KONIEC w planie zgodne.
- Liczby: 29 klipów, 172 s, 147,79 s przeliczone ze spec. Koszt wg budget_guard: B 39,75 i C 1,96 zgodne; A 11,61 vs 11,57 (854x480), różnica 0,4%, zachowawcza.
- Dry-run montażu: kod 0. Generator odtwarza spec bez różnic. Brak sekretów, nazw urządzeń, wieku dziecka.
- Bramka 6/35 i blokady A0.2 opisane uczciwie.

## Poprawki
1. SC7_DZWIEK_MONTAZ: "komplet, 0 brakujących" pomija UJ8-09 (P2-006): karta ma BRAK AUDIO (głos Tomka, czeka Q25/ECHO-201). Dopisać. Techniczne.
2. SC7_WIDEO_DO_DECYZJI pkt 2: "cztery ujęcia kuchni" mylące; UJ8-09 nie jest kuchnią i blokuje go nagranie, nie język. Rozdzielić: język P2-015/016 (UJ8-25..27) i głos P2-006. Wyjaśnić dorosły głos Agi (P2-015/017). Właściciel.
3. Wyrywkowo sprawdzono tylko pliki i opisy kart; wizualnej zgodności klatek z promptami nie oceniałem.

## Decyzje
Właściciel: wariant i koszt (zalecenie A), język kwestii, głos UJ8-09, plan zastępczy drzwi. Techniczne: rozszerzenie bramki z niezależną kontrolą, dźwięk z generatora.
