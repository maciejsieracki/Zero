# Raport regeneracji UJ8-04 i UJ8-25 (scena 7)

Status: niezatwierdzony (ECHO-314), do niezależnej oceny. Po jednym wywołaniu na klip, bez kolejnych rund.

## Koszt
Flash 480p, bez audio, 0,0675 USD/s: UJ8-04 10 s = 0,675 USD (limit 0,80), UJ8-25 7 s = 0,4725 USD (limit 0,60). Razem 1,1475 USD. Wpisu do rejestru wydatków nie dopisywałem (poza zakresem zlecenia).

## Zmiana kodu (minimalna)
Bramka klatek zezwalała na ponowną generację (28 gotowych, SHA bez zmian), ale generator nadpisałby oryginał. W `zbuduj_spec_sc7.py` dodano opcję `--sufiks _rN`: wynik trafia do `wideo/<ID>_rN.mp4` i `.task.json`, istniejący plik oznacza odmowę przed siecią, zły sufiks odmowę. Bramka, SHA, odbiory klatek i ECHO-263 bez zmian. Cztery nowe testy bez sieci w `test_bramka_klatek.py`: 34 testy, OK.

## Zmiana promptu
Do promptów UJ8-04 i UJ8-25, tylko z `--sufiks`, dopisano akapit: pojedyncze ciągłe ujęcie bez cięcia i bez zmiany pokoju oraz ciągły ruch ust przez całe okno mowy. Reszta karty bez zmian.

## Wyniki
Oba: 854x480, 24 kl./s, jeden strumień wideo, brak audio.
- UJ8-04_r2: 10,04 s (241 kl.). Arkusz co 0,8 s i pomiar różnicy klatek: brak cięcia, ten sam pokój i postać. Ruch ust w oknach ok. 2,1-4,3, 5,6-6,7 i 7,5-8,5 s (poprzednio 2,5 s z 6,4 s). Przerwy w ruchu ok. 4,4-5,5 s i 6,9-7,4 s. Do oceny Evaluatora.
- UJ8-25_r2: 7,04 s (169 kl.). WADA NADAL: twarde cięcie przy ok. 5,08 s (kl. 122) do szerokiego ujęcia innej kuchni, stan jak w oryginale (4,71 s). Usta Agi ruszają się ok. 0,2-4,4 s. Pierwsze ok. 5,0 s czyste, więc wada pozostaje przy końcu okna mowy (do 5,15 s). Dopisek nie usunął cięcia; kolejna runda tylko po ocenie.

## Pliki
`wideo/UJ8-04_r2.mp4`, `wideo/UJ8-25_r2.mp4` (`*.task.json` nie w commicie). Sprawdziłem tylko własną pracę techniczną, werdykt należy do Evaluatora.
