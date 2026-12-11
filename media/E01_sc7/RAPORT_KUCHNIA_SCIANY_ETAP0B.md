# Raport: ściany kuchni sc7, etap 0B (ECHO-383), 0 USD

**Status:** po operatorze, niezatwierdzone. Zero płatnych wywołań, zero zadań sieciowych; `--generuj` nie uruchamiałem w żadnej formie.

## Poprawki (punkty EVAL/FC)
1. **Referencje.** Prompty ścian dostają tylko M10, wyłącznie jako wzór kształtu pokoju i stylu; zapis „meble, miejsca i liczba tylko z tekstu”. Usunięte klatki v1 (narożny blat L, pusty W2) i „exact room, same furniture”.
2. **R2** przestawiona na (300, 655), przy W3, skośnie na róg W1/W2. Lewy brzeg wachlarza przy froncie lodówki, więc kawałek lodówki jest w kadrze; dalej krzesełko, futryna, kredens z drzwiczkami, W2.
3. **R1 i R4** poszerzone: R1 obejmuje W4 do szafki i skraj firanki W2; R4 obejmuje koniec W4 i W1 do obrazu i krzesełka. Prompty opisują tylko to, co wachlarz obejmuje (W1 bez kuchenki, W4 bez futryny).
4. **W1** opisuje prostą szafkę w pasie W4. **Odstęp lodówka-szafka = 0,6 m**, jedna wartość w rzucie i we wszystkich promptach.

## Pliki (nowe, stare nietknięte)
Rzut `pokoje/POKOJ_KUCHNIA_sc7_v3.md` i `.svg`; prompty `pokoje/klatki_kuchnia_gen_v3.py`; dry-run `pokoje/DRYRUN_KUCHNIA_V3_ECHO383.txt`; kopie v2 w `pokoje/backup_przed_ECHO383/`. Klucze klatek i temat rejestru bez zmian (seria v2, limit 1,00 USD), więc licznik rund nie jest zerowany.

## Kosztorys (cennik, kwoty szacowane)
Jedna runda pięciu klatek: 5 wywołań, 0,279 USD (było 0,319, bo ściany mają 1 referencję). Maksimum 3 rundy: 15 wywołań, 0,837 USD, w limicie 1,00 USD. Prompty 434-624 słów (limit 650). Brak pliku zgody, płatna ścieżka zablokowana.

## Kontrola
Macierz DIFF RAZEM = 0, skan zestawu: kod 0.

## Do oceny
- Ściany W2 i W4 bez klatki W1 v2 jako referencji stylu: ryzyko drobnych różnic wyglądu lodówki i kredensu; można dodać W1 v2 po jej akceptacji.
- Kąt R2 ok. 69° (szeroki kąt).
- Przerwa 0,6 m do potwierdzenia właściciela.
