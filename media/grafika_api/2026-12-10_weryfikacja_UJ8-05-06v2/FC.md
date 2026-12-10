# FC: GRAF-API-011, E01_SC07_UJ8-05-06_start_v2.png (Final Control, runda 1)

Final Control to osobny agent, który nie był ani Evaluatorem, ani zlecającym. Pracowałem na kopii @ 857edb6 (`src7`), `sha256sum -c` dał 5/5 OK, eksport ma 1920×1080. Klatkę obejrzałem w całości i na własnych wycinkach: `scratchpad/fc_011/` (`corner_x2`, `bg_left_1x`, `floor_chairs`, `chair_x2`, `board_floor_x3`, `vera_mouth_x8`, `marek_mouth_x8`, `board_x2`, `board_center_x4`). Dla porównania obejrzałem UJ8-12 v3, UJ8-09 i UJ8-17 (P02). Punktem odniesienia był obraz. Nie wystawiam READY_FOR_DEPLOY.

| Klatka | EVAL | FC | Przebieg |
|---|---|---|---|
| UJ8-05-06 START v2 | BLOCK (= FAIL §7) | **FAIL (§7), potwierdzony**, z korektami w pkt 2–3 | **2 z 5** (następna wersja: 3 z 5) |

**Werdykt oceny: PRZYJĘTA z korektami.** Werdykt klatki się nie zmienia. Limit nie jest wyczerpany, więc klatka wraca do Obrony.

## 1. Zlecenie i ID
ZLECENIE powstało w cca5297 (15:08:46), EVAL w b704c52 (15:12:50). Zlecenie jest więc wcześniejsze. ID GRAF-API-011 zgadza się w obu nagłówkach i w obu commitach. Uwaga formalna: EVAL i GRAF-API-012 weszły w jednym commicie, więc kolejności „werdykt przed `.md` wykonawcy” nie da się sprawdzić w git. TRUE.

## 2. Zarzuty
**a) Zamiana drzwi i blatu: POTWIERDZONA.** Geometrię odtworzyłem sam z karty §1 po 17309b6: tablica stoi na N, okna na E, blat na W, a drzwi na S, na wschód od środka. K1 stoi w NE i patrzy na SW. Z tego wynika, że ściana stykająca się z tablicą w dalekim narożniku to W (blat), a lewa ściana, równoległa do tablicy, to S z drzwiami bliżej kamery. Na obrazie:
- tylna ściana jest prawie frontalna, bo nadproże drzwi leży na y 177–178 przy x 300–420, a linia sufitu opada z y 59 do y 24 (x 300→1100), czyli o ok. 2,5°;
- ta ściana styka się z tablicą w narożniku x≈1175 (`corner_x2`), więc jest to W, a stoją na niej drzwi;
- ściana z blatem ucieka w głąb tak jak tablica (rama tablicy zbiega się w ≈(887,422)), więc jest do niej równoległa, czyli to S.

Kanon jest więc odwrócony. FALSE: V-29, V-35, V-49, V-56/K-37, B-228. Kontrola krzyżowa: UJ8-12 v3 i UJ8-09 pokazują blat na ścianie przy tablicy, a drzwi na osobnej ścianie.

**b) Krzesła: kierunek POTWIERDZONY, wielkość OBALONA.** W wierszu y=1030 tylna noga bliższego krzesła stoi w x≈395, a styk podłogi ze ścianą tablicy w x≈1244, co daje 849 px. Siedzisko ma 0,45 m i ≈175 px, czyli skala wynosi ≈389 px/m. Wychodzi **ok. 2,2 m od nogi i ok. 2,4 m od środka siedziska**, a nie ok. 3 m. Sprawdziłem to drugim wierszem (y≈1077: 900 px przy 411 px/m daje 2,2 m). Karta podaje ok. 1,5 m, więc to FALSE: V-36/V-38, G-09 (B-022/B-044). EVAL źle przypisał punkt K-09, bo ten dotyczy postawy, a nie odległości. Głębokość krzeseł wykonawca wziął wprost z UJ8-02 v2 („board-to-chair depth”).

**c) Usta: OBALAM FALSE.** Własny pomiar: Vera x 679–716, czyli ≈37 px, Marek x 1036–1075, czyli ≈39 px. Oboje mają usta zamknięte. START to t=0, a okna mowy w karcie to 1,50–3,21 i 3,30–5,25, więc START nie ma okna mowy. Według dopisu B-112 i K-51 liczy się wtedy tylko, czy usta są zamknięte i nieruchome: TRUE. Punkt 3 FIX z EVAL („mouths wider”) usuwam. Zostaje ryzyko K-17 dla klipu: szerokość ust w oknie mowy trzeba sprawdzić na wideo.

**d) Tablica w stanie B: WAIT POTWIERDZONY, uczciwy.** Na `board_center_x4` jest krótka biała strzałka między środkowymi prostokątami i żółty ✓ obok niej, bez znaków przypominających tekst. Nie ma jednak UJ8-01 przyjętej przez FC, a wejściem 2 była nieprzyjęta UJ8-01 v3 (K-47). Układ różni się od UJ8-09, gdzie ✓ jest w prostokącie, ale obie klatki są BLOCK, więc żadna nie jest wzorcem.

**Licznik:** P02 to przebieg 1, v2 to przebieg 2 z 5. „R4/R5” w `_produkcja.md` to wewnętrzne próby wykonawcy, nie oceniane przebiegi.

## 3. Ukryte uwagi i WAIT
- BLOCK nie ukrywa uwagi z numerem rejestru. V-13 (pasma włosów) jest kosmetyczna i bez numeru. K-52 TRUE.
- WAIT uczciwe: K-47 (brak przyjętej UJ8-01) i V-50 (brak przyjętych sąsiadów K1).
- Żadna pozycja FALSE nie powinna być WAIT, bo geometria i krzesła są rozstrzygalne na obrazie. Jedyna korekta kierunku dotyczy ust: FALSE zmieniam na TRUE.
- Uwaga procesowa: ZLECENIE i FIX z EVAL wskazują UJ8-12 v3 jako wzorzec układu ścian, a ta klatka ma FAIL (GRAF-API-008, łata blatu). Wcześniej FC_P02 wskazał jako wzór UJ8-09 i UJ8-17, które też są BLOCK. Układ ścian jest tam poprawny, ale załączenie obrazu przenosi jego wady. Dlatego w FIX podaję układ słowami.

## 4. Nowe błędy po scaleniu
- Zamiana ścian to B-228.
- Krzesła to B-022/B-044 (G-09).
- Wejście z zablokowanej klatki (UJ8-02 v2 jako „released … geometry anchor”) to **duplikat**. Uwaga do zlecenia: „K-011” to WIDEO-E01-K-011, wpis tylko dla UJ8-25 („odrzuconej klatki nie dołączać”). „L5” nie należy do B-238, tylko do tabeli REF_MALA_AGA_sc7, gdzie odsyła do POPRAWKI_PACZKA_01 L4/§0.6 („wynik dziedziczy status wejścia”). W rejestrze ogólną regułę pokrywa tylko przyczyna B-228 („skopiowano roboczą bazę jako kanon”), a K-47 obejmuje wyłącznie tablicę. Proponowany dopis do B-228 (bez nowego numeru): „Wejściem ani wzorcem geometrii nie jest klatka z FAIL/BLOCK, nawet z dopiskiem «tylko geometria»; wynik dziedziczy status wejścia (POPRAWKI 01 L4); sprawdź SHA wejść w `_produkcja.md` wobec listy przyjętych”.
- **Nowe błędy: 0.**

## 5. FIX (przebieg 3 z 5)
```text
FIX for E01_SC07_UJ8-05-06_start_v2.png (run 3 of 5): change ONLY the following; keep Vera, Marek, faces, clothes, poses, closed mouths, chalk in right hands, board state B, light and style identical:
1. Room layout from camera K1 (window corner at the RIGHT end of the board, looking DIAGONALLY back): the long bench with drawers, lamp and sheets is on the far wall that MEETS the board wall in the far corner; the single closed wooden door (lever right, hinges left) is in the frame-LEFT wall, parallel to the board, nearer the camera than that wall's midpoint.
2. The two empty wooden chairs stand about 1.5 m in front of the board, seats facing it, behind the two people.
Do NOT: put the door on the wall touching the board; put the bench on the wall parallel to the board; copy the UJ8-02 v2 layout.
Input images: E01_SC07_UJ8-05-06_start_v2.png (people and board only) + M09_UW_LABORATORIUM_TABLICA_glowny.jpg. Do not attach UJ8-02 v2 or any frame with FAIL/BLOCK.
```

DEPLOY/PUSH: NIE WYKONANO
