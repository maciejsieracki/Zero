# Raport: ściany kuchni sc7, etap 0D (po EVAL i FC 0C), 0 USD

**Status:** po operatorze, do ponownego EVAL i FC. Zero płatnych wywołań i zadań sieciowych; `--generuj` nie uruchamiałem, pliku zgody nie ma.

## Poprawki
1. **Trzecie krzesło** stoi przed stołem, najbliżej kamery (458-494, 470-506). W R1, R2 i KA jest w całości (margines 4 px), w R4 poza kadrem. Prompty W1, W2, opis kadru UJ8-24/28 i tabela W1 zsynchronizowane.
2. **R4 a szafka.** Przy stole i krzesłach poza kadrem R4 zostało cofnięcie szafki: 45 x 43 cm, przerwa do lodówki 1,0 m (było 0,6 m). Kuchenka bez zmian. Front i bok lodówki liczone co 1 px: zasłonięte 0 w R4, R1 i KA, odstęp od krawędzi szafki 2,5, 1,7 i 1,8 st. Prompt W4: cały front od podłogi. Na rzucie v4 kontrola widzi zasłonięcie także w R1 i KA.
3. **Kontrola** `pokoje/kontrola_wachlarzy_v5.py`: każdy element rzutu i każde krzesło osobno (gęsto co 2 px) z deklaracją w prompcie i tabeli, zasłanianie lodówki, dywanik, limit słów. Na v4 wykrywa 21 niezgodności. **Wynik v5: 0 niezgodności** (`GEOMETRIA_KUCHNIA_V5_ETAP0D.txt`). Cofnięta szafka wypadła z KA, więc usunąłem półkę z opisu kadru UJ8-24/28.
4. **Dywanik:** „striped” w pięciu promptach (W2 miał „patterned”).

## Pliki (nowe)
`pokoje/POKOJ_KUCHNIA_sc7_v5.md` i `.svg`, `klatki_kuchnia_gen_v5.py`, `kontrola_wachlarzy_v5.py`, `DRYRUN_KUCHNIA_V5_ETAP0D.txt`, backup v4 w `backup_przed_etap0D_v5/`.

## Kosztorys (cennik, szacunek)
Dry-run: 0 zadań sieciowych. Runda pięciu klatek 0,279 USD (5 wywołań); maks. 3 rundy 0,837 USD (15 wywołań, limit 1,00). Prompty 465-641 słów (W1: 641).

## Kontrola
Macierz DIFF RAZEM = 0, skan zestawu: kod 0.

## Do oceny
- Przerwa 1,0 m i szafka 45 cm to decyzja operatora.
- `KARTY_UJEC_P2.md` (linia 216) mówi jeszcze o 0,6 m.
- Kuchenka w KA widoczna w ok. 4%.
