# FC: ściany kuchni sc7, etap 0 USD (ECHO-380/381/382)

**Werdykt: ZWROT** do operatora. Płatna generacja wstrzymana.

## Potwierdzone
- Uwagi ECHO-380 są w tabeli v2, na rzucie i w promptach (W1 stół i 3 krzesła; W2 kredens z drzwiczkami, krzesełko, lodówka; W4 szafka prosta, wolna lodówka).
- Dry-run: 0 zadań sieciowych, brak pliku zgody, płatna ścieżka zablokowana. Kosztorys 0,957 USD przy 3 rundach mieści się w limicie 1,00 USD (ECHO-382), ale bez zapasu na retusze.
- Macierz DIFF RAZEM = 0, skan zestawu: kod 0.

## Powody zwrotu (potwierdzam EVAL FAIL, od tamtej pory brak poprawek)
1. W1v2, W2v2 i W4v2 dostają jako referencje M10 i klatki v1, w tym W4 z blatem L, z poleceniem „exact room, same furniture”. To powtórzy odrzucone błędy.
2. R2 stoi przy x≈225, a lodówka jest w x 195-270. Lodówki nie ma w kadrze, choć lista W2 jej wymaga.
3. Wachlarze R1 i R4 nie sięgają pasów brzegowych, które opisują prompty.
4. Prompt W1 nie opisuje szafki w pasie W4.

Po poprawkach: ponowny EVAL, potem FC i dopiero wtedy plik zgody.
