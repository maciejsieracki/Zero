# RAPORT retusz UJ8-12 START v5 (lokalny, 0 USD)

Baza: `wyniki/przejecie/UJ8-12_START_v4_lokalny.png` (SHA-256 7d4afd40..., nie nadpisany). Wynik: `UJ8-12_START_v5_lokalny.png` (+ `_HD.png`, jeden eksport Lanczos 1920x1080, `_maska.png`, `.meta.json`). Skrypt: `retusz_UJ8-12_v5.py`. Bez sieci, bez generatora, bez wpisów do rejestru i licznika.

## Zmiany względem v4
- Zmienionych pikseli: 4843, bbox x 1014-1487, y 408-613.
- Styk ściana/blat (x 1200-1487): linia dopasowana odpornie do prostej, miękkie przejście ok. 1,6 px, ząbkowana pomarańczowa smuga zniknęła. Z tego 1075 px leży poza maską v4 (v4 nie dotykał x<1310, a smuga tam była); to odstępstwo od "w obrębie maski v4".
- Szew x≈1256: prawa strona dopasowana do chronionej lewej i lekko wygładzona (y 412-456, x 1256-1300). Profile kolumn gładkie.
- Poświata kabla i kartek: zastąpiono kolorem blatu tylko piksele tła o nadmiarze chromy względem blatu, poza stosem, kablem i lampą: 256 px.

## Chronione (0 zmian względem v4)
Vera x<762: 0. Tablica z półką, klosz, ramię lampy, stos kartek, ciemne pasma kabla, podstawa lampy: 0 (zmian w chronionych = 0, w meta).

## Szwy i pozostałości (uczciwie)
1. Kabel nadal ma poszarpany, pomarańczowy brzeg przy 4-5x. Ciała kabla (średnie tony, lum>=118) nie ruszałem, więc obrys tylko lekko zredukowany. Wymaga decyzji Evaluatora: czy dopuścić ruszanie krawędzi kabla.
2. Dolna krawędź kartek: pomarańczowe kreski na styku z przednią krawędzią blatu (x 895-960, y 590-598) zostają, bo leżą na pasie ciemnej krawędzi.
3. Ślad szwu przy lampie (y 380-400, x≈1256) jest w strefie chronionej i został.
4. Dziedzictwo v4: postrzępiony lewy brzeg podstawy lampy, ciemniejszy pas blatu x 760-900.

Samooceny nie wystawiam; werdykt należy do niezależnego Evaluatora.
