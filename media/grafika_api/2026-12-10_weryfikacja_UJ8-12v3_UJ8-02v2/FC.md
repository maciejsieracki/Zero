# FC: GRAF-API-008, UJ8-12 START v3 i UJ8-02 START v2 (Final Control, runda 1)

Final Control, osobny agent (nie Evaluator, nie zlecający). Kopia @ 5a730ce (`src4`), `sha256sum -c`: 14/14 (UJ8-12 v3) i 5/5 (UJ8-02). Obie klatki obejrzałem w całości i we własnych wycinkach i pomiarach: `scratchpad/fc_008/` (`a_lamp_x3.png`, `a_worktop_1x.png`, `a_y495_contrast_x4.png`, `a_outside_x8.png`, `a_vera_edge_x4.png`, `b_pomiar.png`, `b_feet_wall.png`). Punktem odniesienia był obraz. Bez READY_FOR_DEPLOY.

| Klatka | EVAL | FC | Przebieg |
|---|---|---|---|
| UJ8-12 START v3 | a: BLOCK (FAIL §7) | **FAIL (§7) + WAIT procesowy K-52**, potwierdzony | **3 z 5** |
| UJ8-02 START v2 | b: BLOCK | **FAIL (§7)**, potwierdzony | **2 z 5** |

Słowo „BLOCK” w obu EVAL oznacza FAIL z §7. Limit nie jest wyczerpany, więc obie klatki wracają do Obrony bez pytania A/B/C do właściciela.

**Werdykt oceny: PRZYJĘTA** (z korektami w pkt 2–4). Zmienione werdykty klatek: 0.

## 1. Zlecenie i ID
ZLECENIE: 703fdf6 (14:45:39). EVAL a: 4159321 (14:50:37). EVAL b: 22e61f1 (14:50:50) i sekcja „po werdykcie” b2d8289 (14:51:30). Zlecenie powstało przed ocenami. ID GRAF-API-008 jest takie samo w trzech nagłówkach i w tytułach commitów. SHA klatek zgadzają się z SHA256SUMS. TRUE.

## 2. UJ8-12 v3
- **Łata blatu: POTWIERDZONA.** `a_worktop_1x.png` i `a_lamp_x3.png`: blat jest płaską, chłodną plamą (np. 153/138/120, 160/136/117). Ma twardą, wielokątną krawędź wokół podstawy lampy i kabla. Wokół lampy zostały pomarańczowe wyspy starego blatu (95/60/37, 88/57/35, 80/51/33). Lampa świeci, ale pod nią nie ma ciepłej plamy światła. Wzorzec M09 `glowny`: jasny blat w ciepłym świetle lampy. FALSE: V-03, V-07, V-36, V-41, V-62 (C), V-51.
- **Ślad przy y≈495: POTWIERDZONY, waga kosmetyczna.** Po autokontraście (`a_y495_contrast_x4.png`) widać poziomy pas z prostą górną krawędzią w x≈1440–1560 oraz pionowy szew przy x≈1442. Kolumna x 1450: G spada z 197 do 182 w y 488–504, a w bazie (Lanczos ×1,148) wartości są płaskie (196–199). Skok jest mniejszy niż 20 poziomów (B-190), a największy krok między wierszami wynosi 5. To uwaga V-62, która sama nie daje FAIL. Ślad pochodzi z v2 (M2).
- **169 px poza maskami: POTWIERDZONE.** Liczyłem skumulowany diff natywny v3 do P01 poza V3_M1 ∪ V3_M2 ∪ RUN5_ALLOWED ∪ prostokątami M1/M2 z §3.4. Przy progu >20 wychodzi 169 px (natywnie x 1366–1400, y 585–589, czyli HD x≈1569–1608, y≈671–676, maks. Δ = 81). Przy progu >0 wychodzi 1 029 px. Miejsce to styk listwy z blatem (`a_outside_x8.png`). Formalnie FALSE: V-63/K-44 (B-235).
- **Vera x<869:** 976 px natywnych (x 743–756, y 635–716) zmieniło się wobec v2. Leżą w tle, postać nietknięta (`a_vera_edge_x4.png`). Naruszenie tylko literalne.
- **Licznik: 3 z 5.** Według §7 instrukcji („every new version is the next run”; braki, częściowe wyniki i awarie się nie liczą) oraz SKILL pkt 5 („wynik częściowy … nie podnosi licznika”) liczą się wersje ocenione. P01 to przebieg 1, v2 to przebieg 2 (POPRAWKI §3.4: „pass 2 of 5”), v3 to przebieg 3. „run5” w manifeście to wewnętrzna numeracja prób wykonawcy (RUN4, RUN5 nie były oceniane). Następna wersja będzie przebiegiem 4 z 5. Pytanie EVAL a do orkiestratora jest zamknięte.

## 3. UJ8-02 v2
- **Odległość Very: POTWIERDZONA, metoda poprawna.** Ściana tylna ma poziomą listwę, a pionowe linie są pionowe, więc perspektywa jest jednopunktowa, a kamera nie ma przechyłu. Każdy wiersz obrazu na podłodze leży więc na jednej głębokości, a odcinek w wierszu jest prostopadły do ściany z tablicą. Wiersz y=1040: od środka stóp Very (x≈1155) do styku podłogi ze ścianą tablicy (x≈1715) jest 560 px, od czubka buta (x≈1205) 510 px. Skalę wyznaczyłem dwiema niezależnymi drogami:
  - (a) wzrost Very 870 px przy 1,72 m daje 506 px/m: 1,01–1,11 m;
  - (b) horyzont y≈262 przechodzi przez oczy, więc wysokość kamery ok. 1,6 m odpowiada 778 px (486 px/m): 1,05–1,15 m.
  Wynik to ok. 1,0–1,1 m od ściany, wobec ok. 0,5 m w karcie i bloku 2. Z tego miejsca znak kredą w 1,5–3,0 s wymaga kroku, którego karta nie przewiduje. FALSE: K-48/B-240, V-19, V-51. Marek stoi ok. 0,6 m od ściany: TRUE.
- **Drzwi i blat zamienione: POTWIERDZONE po własnej rekonstrukcji.** Karta §1: tablica N, okna E, blat W, drzwi S na wschód od środka (17309b6). K1 stoi w narożniku przy oknach, przy prawym końcu tablicy, czyli w NE, i patrzy na SW. W kadrze z tablicą przy prawej krawędzi ściana, która styka się z tablicą w dalekim narożniku, musi być W, a ściana równoległa do tablicy musi być S. Na obrazie (`b_pomiar.png`) ściana z drzwiami jest frontalna (pozioma listwa) i styka się narożnikiem x≈1475 ze ścianą tablicy, więc to W. Ściana z blatem zbiega do tego samego punktu co tablica, więc jest do niej równoległa, czyli to S. Drzwi stoją na W, a blat na S, odwrotnie niż w kanonie. Układ powtarza `widok_S` (drzwi na wprost, wyłącznik obok, tablica z prawej): kompozycję skopiowano z widoku patrzącego na S, a z K1 tablica jest przy prawej krawędzi. Kontrola krzyżowa w tej samej K1: w UJ8-12 v3 blat stoi na ścianie stykającej się z tablicą, a drzwi na lewej, osobnej ścianie, zgodnie z kanonem. FALSE: V-29, V-35, V-49, V-56/K-37, B-228.

## 4. Ukryte uwagi i WAIT
- UJ8-12: brak liczbowych parametrów retuszu (oś, promień, waga mieszania) dla M1/M2 i ostatniego kroku, brak skryptu, brak definicji zera w `PROTECTED_LOCK` (odwrócona paleta, K-44). Według 695da97 brak parametrów daje **WAIT procesowy K-52** obok FAIL. Rozstrzygam pytanie, które EVAL a zostawił FC.
- Uczciwe WAIT bez wpływu na werdykt: K-47 (UJ8-01 bez przyjęcia FC, w obu klatkach) i V-50 (brak przyjętych sąsiadów).
- UJ8-02: K-52 TRUE (generator wbudowany, seed niedostępny, podano powód, retuszu nie było).
- Korekty EVAL b:
  - brak numeru przebiegu (powinno być 2 z 5);
  - w commicie „po werdykcie” usunięto bez śladu uwagę V-38 („krzesła 1,8–1,9 m”, karta ok. 1,5 m). Uwaga zostaje jako kosmetyczna w tolerancji, bez zmiany werdyktu.
- Żaden FAIL nie ukrywa uwagi o akcji ani o geografii. B-242 nie zachodzi.

## 5. Nowe błędy po scaleniu z rejestrem
- N-a1 (maska omija obiekty, brak światła lampy na przemalowanej płaszczyźnie) to **duplikat B-234** („na granicy maski pozostaje fragment”, „oparcie tylko zmienia kolor”) i **B-190** (odcień i R−G blatu). Proponowany dopis do B-234: „przemalowanie płaszczyzny sięga do konturu stojących obiektów i odtwarza światło źródła na niej”.
- N-a2 (skumulowany diff do bazy poza maskami) to **duplikat B-235/K-44**. Proponowany dopis: „liczyć diff do zamrożonej bazy wobec sumy masek wszystkich wersji”.
- UJ8-02, odległość: **B-240** (prompt podał „0.5 m in front of the blackboard”, czyli odległość bez kotwicy obiektu akcji).
- UJ8-02, zamiana ścian: **B-228** („skopiowano roboczą bazę jako kanon”, tu `widok_S`).
- **Nowe błędy: 0.**

## 6. FIX
```text
FIX for E01_SC07_UJ8-12_start_v3.png (run 4 of 5): change ONLY the following, keep everything else identical:
1. Worktop top surface x 872-1705, y 610-700, including around the lamp base, cable and sheets and the strip under the backsplash: one continuous light warm-grey worktop as in M09, with a warm pool of lamp light around the lamp base; no blue-grey tint, no orange islands, no mask edge.
2. Backsplash/worktop junction x 1565-1610, y 668-680: clean straight edge; record this area in a mask.
3. Wall x 1440-1560, y 485-510 and seam x≈1442: smooth to the surrounding gradient.
Do NOT: touch Vera, lamp, sheets, door, blackboard, framing; do not resize the base again.
Input images: E01_SC07_UJ8-12_start_v3_native.png + M09_UW_LABORATORIUM_TABLICA_glowny.jpg.
Package: masks of every changed area (cumulative vs P01), numeric parameters or script, zero definition of each mask, SHA-256.
```
```text
FIX for E01_SC07_UJ8-02_start_v2.png (run 3 of 5): change ONLY the following, keep people, faces, clothes, chalk, board state A, light and style identical:
1. Vera frame-LEFT within arm's reach of the board: about 0.5 m from its surface, opposite the gap between the two central rectangles, chalk hand able to touch the board; chairs stay behind her.
2. Camera K1 from the window corner at the RIGHT end of the board looks DIAGONALLY back (two vanishing points). The long bench with drawers runs along the far wall that meets the board wall in the far corner. The single closed wooden door is in the frame-LEFT wall opposite the board, nearer the camera than its midpoint; lever handle right, hinges left.
Do NOT: put the door on the wall that touches the board; put the bench opposite the board; copy the widok_S layout; add a second door.
Input images: E01_SC07_UJ8-02_start_v2.png + M09_UW_LABORATORIUM_TABLICA_glowny.jpg + E01_SC07_UJ8-12_start_v3.png (wall layout only) + M09…widok_S (door leaf only).
```

## 7. Najsłabszy węzeł
**b**: nie podał numeru przebiegu i w commicie po werdykcie usunął uwagę V-38 bez śladu; zarzuty obrazowe ma poprawne.

DEPLOY/PUSH: NIE WYKONANO
