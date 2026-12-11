# Raport: lokalna poprawka UJ8-25_r2 i mapowanie v3 (0 USD)

Operator. Tylko ffmpeg, bez API. Status: niezatwierdzone (ECHO-314), werdykt należy do Evaluatora.

## Granica cięcia
Różnica klatek: czyste 0-122 maks. 3,5; skok 122 do 123 równy 54,6; detekcja scen: jedno cięcie, pts 5,125 s. Ostatnia czysta jest klatka 122 (raport regeneracji podawał ją jako pierwszą złą, przesunięcie o klatkę). Klatki 119-124 obejrzane: do 122 ta sama kuchnia, od 123 inna.

## Wynik
`wideo/UJ8-25_r2_lokalny_v1.mp4` plus `.meta.json` (SHA źródła i wyniku): 854x480, 24 kl./s, bez audio, 124 kl. (5,1667 s). Żywe klatki 0-122 (123 kl.), zamrożona klatka 122 x 1; margines zbędny.
Przytrzymanie to 1 klatka (0,04 s), nie 0,7 s: cięcie wypada tuż przed końcem okna mowy (5,15 s).
Kontrola: wynik bez cięć, maks. różnica 3,4; klatki 0-123 obejrzane wyrywkowo. W żywej części brak śladu cięcia, deformacji i zmiany pokoju; usta zamknięte w klatce 122.

## UJ8-04_r2
10,04 s, bez cięcia (maks. różnica 2,1). Oś bierze klatki 0-210 (8,7917 s), okno mowy 2,0-8,41 s mieści się. Dodano `UJ8-04_r2.meta.json` (SHA), plik bez zmian.

## Pliki
`montaz/lokalne_poprawki_sc7_v4.py`, `mapowanie_klipow_lokalnych_v3.json`, `zloz_sc7_v3.py` (nie uruchamiany). W `zloz_sc7.sh` tylko opcjonalna zmienna MAPOWANIE. Pliki v2 nietknięte.

## Testy
`zloz_sc7.sh --dry-run` OK, także z mapowaniem v3. `test_bramka_klatek.py`: 34 testy OK. Macierz: DIFF RAZEM = 0. Skan: exit 0.
Uwaga: offsety audio UJ8-04 i UJ8-25 (0) wymagają ponownego pomiaru ust dla r2.
