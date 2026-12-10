# EVAL: GRAF-API-011, E01_SC07_UJ8-05-06_start_v2.png (Evaluator, runda 1)

Evaluator niezależny, osobny od zlecającego i od FC. Kopia @ 857edb6 (`src7`), tylko odczyt. Wycinki i pomiary: `/tmp/claude-0/s/401935945138/scratchpad/eval_0506v2/` (`vp_overlay.png`, `bg_left.png`, `corner_right.png`, `ceiling_line.png`, `k1_compare.png`, `vera_mouth_x8.png`, `marek_mouth_x8.png`, `refs_compare.png`). Werdykt zapisany na obrazie, ZANIM przeczytałem `.md` wykonawcy.

## WERDYKT: **BLOCK** (= FAIL §7; przebieg **2 z 5**, limit niewyczerpany → Obrona)

Powód główny: **drzwi i blat zamienione ścianami (B-228, V-29, V-35/V-56, K-37)**. Zarzut FC_P02 („jedna ciągła ściana”) usunięto tylko literalnie: są teraz dwie ściany z narożnikiem, ale w odwrotnym układzie niż kanon. Klatka powtarza układ UJ8-02 v2, który FC GRAF-API-008 już zablokował z tego samego powodu.

## 1. Technika i paczka
- SHA-256 PNG i natywnego zgodne z `SHA256SUMS.txt` i `MANIFEST.json` (`9fa4943c…2f31`, `95252c99…a6c8`). TRUE.
- Natywny 1672×941 → 1920×1080, Lanczos, bez kadrowania, skala ×1,148 ≤ ×1,5 (581464d, K-49). TRUE. 16:9, bez pasów (V-01). TRUE.
- K-52 (695da97): w paczce brak plików masek. Kompletność promptu, negatywu i parametrów sprawdzam po werdykcie (sekcja 6).

## 2. Geografia K1, rekonstrukcja własna z karty
Karta §1: tablica N, okna E, blat W, drzwi S (na wschód od środka). K1 = róg przy oknach, przy prawym końcu tablicy (NE), patrzy na SW. Wniosek: tablica przy prawej krawędzi; ściana, która styka się z tablicą w dalekim narożniku, to **W (blat)**; ściana równoległa do tablicy, po lewej, to **S (drzwi)**. Brief blok 5 też: drzwi „in the wall opposite the blackboard”.

Obraz (`vp_overlay.png`):
- listwa/rama tablicy (1190,660)→(1700,1080) i górna krawędź (1205,140) zbiegają się w punkcie ≈(876,400);
- przednia krawędź blatu (0,690)→(300,580), styk blatu ze ścianą (0,615)→(215,545) i linia sufitu lewej ściany biegną do tego samego punktu ±40 px → **ściana z blatem jest równoległa do tablicy = S**;
- ściana tylna jest prawie frontalna (sufit y≈58 przy x 260 → y≈34 przy x 1150, `ceiling_line.png`) i styka się ze ścianą tablicy w narożniku x≈1175 → **to W, a stoją na niej drzwi (x≈285–460)**. Narożnik lewa/tylna ściana: x≈225.

Wynik: drzwi na W, blat na S, odwrotnie niż w kanonie. FALSE: V-29 (drzwi nie na ścianie naprzeciw tablicy), V-35, V-41, V-56/K-37, B-228. V-49 FALSE: perspektywa prawie jednopunktowa wzdłuż tablicy, a nie diagonalne spojrzenie z rogu na SW.

Kontrola krzyżowa (`k1_compare.png`): UJ8-12 v3 i UJ8-09 (K1) mają blat na ścianie stykającej się z tablicą i drzwi na osobnej ścianie, zgodnie z kanonem. UJ8-02 v2 (BLOCK) ma ten sam błędny układ co v2. Liście drzwi: zawiasy z lewej, klamka-dźwignia z prawej, zamknięte (V-30, V-31, V-32 TRUE dla samego skrzydła).

## 3. Postacie, usta, rekwizyty
| Punkt | Wynik | Dowód |
|---|---|---|
| V-09/V-10 dokładnie 2 osoby, nikt przy obiektywie | TRUE | — |
| V-11/V-12 twarze vs `_3_4_prawo` | TRUE (bez zastrzeżeń krytycznych) | `refs_compare.png` |
| V-13 włosy Very | UWAGA kosmetyczna | pasma luźniejsze i dłuższe niż na wzorcu, upięcie z tyłu jest |
| V-14 stroje | TRUE | granatowa bluzka, oliwkowa koszula z kieszenią, rękawy podwinięte; butów nie widać |
| V-17 usta zamknięte | TRUE | oboje |
| **K-51/B-112 szerokość ust** (mowa w obu oknach, karta nie przewiduje „usta małe”) | **FALSE graniczne** | profil kolumn: Vera x 679–715 = **≈37 px**, Marek x 1036–1074 = **≈39 px**, próg ok. 40 px (`*_mouth_x8.png`). Marek mieści się w „ok.”, Vera o ok. 7% poniżej. Do rozstrzygnięcia przez FC; werdyktu nie zmienia |
| V-20/V-21 wzrok na tablicę, Vera L bliżej, Marek P dalej, ramię w ramię, 3/4 | TRUE | — |
| V-22 kreda: żółta w prawej Very, biała w prawej Marka | TRUE | ramię bliższe kamery = prawe przy zwrocie w prawo kadru |
| V-16 dłonie | TRUE | po 5 palców, bez dodatkowych dłoni |
| V-23 liczby: 1 tablica, 2 kredy, 2 krzesła, 1 stos kartek | TRUE | — |
| **V-36/V-38/K-09 krzesła ok. 1,5 m przed tablicą** | **FALSE** | krzesła x 180–400 stoją przy lewej ścianie. W wierszu y≈1030 od nogi krzesła do styku podłogi z tablicą jest ok. 1240 px; przy wysokości siedziska ok. 0,45 m ≈ 160–170 px wychodzi **ok. 3 m (±0,5 m)**, czyli około dwa razy więcej niż w karcie i §4.1 |
| V-44 brak tekstu | TRUE | sam schemat z prostokątów i strzałek |
| **K-47/B-239 stan B** | **WAIT (element)** | jest krótka biała strzałka między środkowymi prostokątami (x≈1440–1500, y≈410) i żółty ✓ obok (x≈1465, y≈375). Wzorzec UJ8-01 nie ma przyjęcia FC, więc K-47 wymaga WAIT. Uwaga: układ różni się od UJ8-09 (tam ✓ w prostokącie), a jest zgodny z UJ8-02 v2 (BLOCK, nie jest wzorcem) |
| V-07/V-08 światło i epoka | TRUE | ciepła lampka na blacie, bez świetlówek; okna poza kadrem, zgodnie z K1 |

## 4. Uwagi z rejestru (B-242)
Uwagi z numerem: B-228/K-37 (FAIL), K-09 (krzesła, FAIL), B-112/K-51 (graniczne), B-239/K-47 (WAIT). Żadna z nich nie może współistnieć z CLEAR.

## 5. FIX (przebieg 3 z 5)
```text
FIX for E01_SC07_UJ8-05-06_start_v2.png (run 3 of 5): change ONLY the following, keep Vera, Marek, faces, clothes, chalk in right hands, blackboard schematic, light and style identical:
1. Camera K1 from the window corner at the RIGHT end of the blackboard looks DIAGONALLY back into the room (two vanishing points). The long laboratory bench with drawers, lamp and sheets runs along the far wall that MEETS the blackboard wall in the far corner. The single closed plain wooden door (lever handle right, hinges left) is in the frame-LEFT wall OPPOSITE and PARALLEL to the blackboard.
2. The two wooden chairs stand about 1.5 m in front of the blackboard, seats facing it, behind the two people.
3. Both mouths slightly wider (lips closed), at least about 40 px corner to corner at 1920x1080.
Do NOT: put the door on the wall that touches the blackboard; put the bench on the wall parallel to the blackboard; copy widok_S or UJ8-02 v2 layout.
Input images: E01_SC07_UJ8-05-06_start_v2.png + E01_SC07_UJ8-12_start_v3.png (wall layout only) + M09_UW_LABORATORIUM_TABLICA_glowny.jpg.
```

## 6. Po werdykcie: raport wykonawcy
Dopisane po zapisaniu werdyktu. Werdykt bez zmian.
- **Przyczyna B-228 znaleziona.** `_produkcja.md`: wejście 1 to `E01_SC07_UJ8-02_start_v2_native.png` jako „fixed lab K1 geometry … preserve wall/perspective/door”. Tę klatkę FC GRAF-API-008 zablokował za zamianę drzwi i blatu, więc błąd przeszedł z niej wprost. Prompt sam utrwala błąd: „west bench on left … wall … separate southern … door wall”. Z K1 lewa ściana to S, a nie W. To również błąd B-228 („skopiowano roboczą bazę jako kanon”) i naruszenie zasady „wzorcem nie jest żadna klatka z BLOCK”.
- Wejście 2: UJ8-01 v3 jako wzorzec stanu A bez przyjęcia FC. Potwierdza WAIT elementu K-47.
- `.md` wykonawcy: „zachodni blat i zamknięte południowe drzwi stoją na różnych płaszczyznach”. To prawda tylko co do liczby płaszczyzn. Kierunki są zamienione. Wcześniejszy „Final Control” wykonawcy nie jest dowodem (ORKIESTRACJA §4).
- K-52: natywny plik, prompt i negatyw dosłownie, parametry (generator wbudowany, seed niedostępny, podano powód), SHA. Retuszu nie było, więc masek nie wymaga się. TRUE.
- „R5” to wewnętrzna numeracja prób wykonawcy. Oceniane przebiegi: v1 (P02) = 1, v2 = **2 z 5**.
- Wniosek do FIX: wejście 1 zastąpić UJ8-12 v3 (układ ścian), nie UJ8-02 v2.

DEPLOY/PUSH: NIE WYKONANO
