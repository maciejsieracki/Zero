# RAPORT FALA paczka D r1a + UJ8-07 KONIEC (Operator platny)

Seedream 5.5, selekcja `--tylko` po ID. UJ8-07_KONIEC z `--przyjeta UJ8-07_START=wyniki/przejecie/UJ8-07_START_5.5_r2_lokalny.png`. Kandydaci do EVAL, nie przyjete. Licznik nie resetowany. Bledow wywolan 0, bez obejsc. Klucz tylko Bearer proxy-injected.

| Klatka | Plik (wyniki/przejecie/) | Runda | USD | SHA-256 |
|---|---|---|---|---|
| UJ8-07 KONIEC (osobno) | UJ8-07_KONIEC_5.5_r1.png | 1/3 | 0,059 | d3ca6d9c5bf26b1508729f82537979a6fc3f5dad51a7d64ba961dad278538b07 |
| UJ9-03 START (S) | UJ9-03_START_5.5_r1.png | 1/3 | 0,059 | f0ed490b1ab055964f95ad5b2c70c8da74bca733aea48f47c623c0607d785f30 |

Suma: 0,118 USD (UJ8-07 KONIEC 0,059; paczka D 0,059). Rejestr 9,981 -> 10,099 USD, bez limitu.

## NIE wygenerowano (blokada zaleznosci, zatrzymano)
Nazwy ID jednoznaczne (UJ9-03_START itd.), ale kod zlecen odmawia (kod 2) bez `--przyjeta`:
- UJ9-04_START: czeka na przyjecie UJ9-03_KONIEC (zakazany w zleceniu).
- UJ9-05, UJ9-06, UJ9-07_START: czekaja na przyjecie UJ9-04_START (nie istnieje).
- UJ9-14_START: czeka na UJ9-03_START i UJ9-03_KONIEC (obu przyjetych brak).
Zlecenie zakladalo „klatki bez zaleznosci", ale macierz/ZLECENIA wskazuja je jako zalezne. Nie obchodzono bramki; potrzebna decyzja: wygenerowac UJ9-03_KONIEC (po przyjeciu UJ9-03_START) albo zdjac zaleznosc.

## Kontrole
- SHA-256 2 plikow = rejestr (2/2 zgodne); licznik zapisany.
- `macierz_zaleznosci.py check`: DIFF RAZEM = 0.
- `skan_zestawu.py`: blad 0.
- log_wywolan.jsonl: zlecenie go nie prowadzi (plik tylko w E01_sc9_sc10, bez zmian).
- Obrazow nie oceniano; nic nie opublikowano.
