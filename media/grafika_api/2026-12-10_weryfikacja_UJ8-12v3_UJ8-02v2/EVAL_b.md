# EVAL b — GRAF-API-008, węzeł b: E01_SC07_UJ8-02_start_v2.png (UJ8-02 START, K1, brief blok 2)

**Werdykt: BLOCK** (FAIL obrazu w dwóch punktach krytycznych; przebieg ten sam licznik co v1, wartość prowadzi wykonawca).
Źródło: kopia @ 5a730ce (`S/media/grafika_wyniki/E01_sc7_sc8/poprawki_paczka_02/`). Pomiary i wycinki: `/tmp/claude-0/s/401935945138/scratchpad/eval_02v2/` (`pomiar_rzut.png`, `siatka_podloga.png`, `tablica_srodek_x4.png`, `vera_rece_x2.png`, `marek_tors_x2.png`, `twarze_vs_wzorce.png`, `sasiedzi_K1.png`).
Werdykt zapisany na obrazie, przed lekturą plików .md wykonawcy.

## Dowód techniczny
- SHA-256 PNG `9c85ecf3…8f2632`, natywny `f6409342…e1c5`: `sha256sum -c` OK dla 5/5 plików.
- 1920×1080, 16:9, bez pasów. Natywny 1672×941 → eksport ×1,148 / ×1,148 (≤ ×1,5, 581464d), bez wycinka. Lanczos z pliku natywnego odtwarza eksport bit w bit (średnia różnica 0,000, maks. 0). Test K-49 „×1,5 i wróć”: 1,105 (obraz natywny). K-49: TRUE.

## Kontrola zarzutów FC_P02
| Zarzut v1 | v2 | Wynik |
|---|---|---|
| Krzesła między Verą a tablicą | Krzesła stoją po lewej (x 630–965), za Verą względem tablicy; siedziska zwrócone do tablicy | **usunięty** |
| Vera ≥2 m od tablicy (karta: ok. 0,5 m) | **ok. 1,05 m** (pomiar niżej) | **częściowo; nadal FALSE** |
| Drzwi i blat na jednej ścianie | Blat na lewej ścianie, drzwi na ścianie czołowej, narożnik x≈630 | literalnie usunięty, ale **nowy błąd rzutu** (niżej) |

## Pomiar odległości (skala sceny)
Punkt zbiegu ściany z tablicą: przecięcie listwy (1470,700)→(1745,1080) i półki tablicy (1490,520)→(1920,860) = (1164, 262); horyzont y≈262 przechodzi przez oczy obu postaci (kamera na wysokości oczu, zgodnie z kartą). Ściana tylna ma poziomą listwę (y≈700), więc linie poprzeczne do ściany z tablicą są w kadrze poziome.
- Vera: stopy (1095–1238, 1015–1052), środek (1170, 1035). Listwa ściany z tablicą na y=1035: x≈1704. Odstęp 534 px. Wysokość Very 870 px (182→1052), czyli 1,118 × wysokość kamery. Przy Verze 1,70–1,75 m: **1,04–1,07 m od ściany z tablicą**.
- Marek: stopy środek (1370, 935); ściana x≈1634; 264 px → **ok. 0,6 m**. TRUE.
- Krzesła: ok. 1,8–1,9 m od tablicy; rozstaw środków ok. 0,5 m (f1a8ded). TRUE w tolerancji „ok. 1,5 m”.
- Odstęp między dwoma środkowymi prostokątami (miejsce strzałki i znaku Very, x≈1715) leży na ścianie na głębokości Very (listwa x=1715 ↔ y≈1050). Vera ma do niego ok. 1,05 m prostopadle; ramię ok. 0,7 m. W 1,5–3,0 s karta każe jej tylko „unieść prawą rękę i postawić znak”, bez kroku. **Z tego miejsca akcja jest niewykonalna (K-48, B-240: ręka nie sięga powierzchni = FAIL)**. Karta i blok 2: „both stand about 0.5 m in front of the blackboard”. 1,05 m to dwukrotność.

## Geografia K1 (FAIL)
- Ściana z drzwiami styka się narożnikiem (x≈1475, pion od sufitu do listwy) ze ścianą z tablicą (`pomiar_rzut.png`, linia pomarańczowa), więc jest do niej **prostopadła**. Ściana z blatem (lewa) jest **równoległa** do ściany z tablicą, czyli leży naprzeciw niej.
- Kanon: tablica N, blat ciągły na W, drzwi na S, czyli „ONE plain smooth wooden door in the wall opposite the blackboard” (brief blok 2, §4.1, karta §1; nota 17309b6/kanon `widok_S`: S, na wschód od środka). W v2 drzwi stoją na ścianie W, a blat na S. **Drzwi i blat zamieniły się ścianami.** V-29/G-02, V-35/G-08, V-56/K-37, B-228: FALSE.
- Z K1 (narożnik NE, przy prawym końcu tablicy) drzwi na S „na wschód od środka” muszą wypaść na lewej ścianie, bliżej kamery niż jej środek. Nie mogą stać na ścianie czołowej przy narożniku z tablicą.
- Kadr jest osiowy (jeden punkt zbiegu, ściana tylna na wprost), a K1 ma patrzeć „diagonally back into the room” (V-49): FALSE (to ten sam błąd).
- Układ powtarza zakazany, niespójny `M09…widok_S` (drzwi na wprost, wyłącznik obok, tablica z prawej; V-40).
- Przyjętej klatki K1 brak (sąsiedzi z P02 mają BLOCK, `sasiedzi_K1.png`); rozstrzyga tekst karty, jak w FC_P02.

## Checklista §3 (skrót; TRUE, jeśli nie zaznaczono inaczej)
- **A:** V-01 TRUE; V-02 TRUE; V-03/V-04 n/d (pełna regeneracja, nie łata; brak masek, bo nie było retuszu, do potwierdzenia w paczce); V-05 TRUE (krzesło ok. wysokości kolana, skrzydło drzwi ok. 0,9 m).
- **B:** V-06, V-07 (jedna ciepła lampka, bez świetlówek), V-08 TRUE.
- **C:** V-09: 2 osoby, każda raz. V-10 TRUE. V-11–V-14 TRUE (`twarze_vs_wzorce.png`: Vera blond upięta, granatowa bluzka, grafitowe spodnie, czarne płaskie buty; Marek szarooliwkowa koszula z kieszenią, rękawy podwinięte, ciemnoszare buty). V-16: 5 palców przy widocznych dłoniach. V-17: usta zamknięte, szerokość (48eb079) Vera ok. 15 px, Marek ok. 17 px; ujęcie bez mowy, więc sprawdzam tylko „zamknięte” (K-51): TRUE. V-18 TRUE. **V-19: FALSE** (dystans Very). V-20 TRUE (oboje patrzą na tablicę). V-21 TRUE. V-22 TRUE: Vera żółta kreda w dłoni od bliższego barku (prawa, x≈1150, y≈680), Marek biała kreda w prawej, ramię przez pierś (`marek_tors_x2.png`).
- **D:** V-23: 1 biała i 1 żółta kreda, półka pusta (`polka.png`), 2 krzesła, 1 stos kartek, 1 tablica. V-24, V-25: krzesła puste, za nimi TRUE. V-27 TRUE.
- **E:** V-28 mapa z karty §1. V-29: FALSE (ściana). V-30–V-33 TRUE (klamka-dźwignia po prawej, zawiasy po lewej, zamknięte). **V-35, V-36, V-39/V-40, V-55/V-56: FALSE** (rzut). V-37 TRUE.
- **F:** V-44/V-45 TRUE: tablica bez liter i cyfr, kartki nieczytelne.
- **G:** V-46/V-47 TRUE.
- **H:** **V-49 FALSE** (oś kamery). V-50 n/d (brak przyjętych sąsiadów K1).
- **I:** V-51: „about 0.5 m in front of the blackboard” FALSE; „wall opposite the blackboard” FALSE; reszta zdań TRUE. V-52 TRUE (blok spójny z kartą).
- **J:** V-53 TRUE (blok 2 nie jest wstrzymany); V-54 n/d (START).
- **K-47 / B-239 (stan tablicy):** stan A TRUE, czyli między dwoma środkowymi prostokątami brak białej strzałki i żółtego znaku (`tablica_srodek_x4.png`). Układ: 7 prostokątów i kółko, zgodny z `UJ8-01_start_v3`, ale UJ8-01 nie ma przyjęcia FC, więc ten element ma status **WAIT** (reguła K-47). Na werdykt nie wpływa.
- **K-48 / B-240: FALSE** (Vera ok. 1,05 m; akcja z karty niewykonalna).
- **K-49 / B-241: TRUE.**

## Powód BLOCK
1. K-48/B-240, V-19, V-51: Vera ok. 1,05 m od tablicy zamiast ok. 0,5 m, więc znaku kredą nie postawi bez kroku, którego karta nie przewiduje.
2. B-228/K-37, G-02/G-08, V-49: drzwi na ścianie przyległej do tablicy (W), blat na ścianie naprzeciw (S). Kanon to drzwi na S (naprzeciw tablicy, na wschód od środka) i blat na W.

## Minimalna poprawka (do wklejenia)
```text
FIX for E01_SC07_UJ8-02_start_v2.png: change ONLY the following and keep everything else identical (people, faces, clothes, chalk, board state A, light, style):
1. Vera stands frame-LEFT within arm's reach of the board: about 0.5 m from the board surface, directly opposite the gap between the two central rectangles, left of and slightly nearer than Marek; chairs stay behind her.
2. Room layout for camera K1 (corner by the windows at the RIGHT end of the board, looking diagonally back into the room): the long laboratory bench runs along the wall that meets the board wall at the far corner (background, behind Marek); the single closed wooden door is in the wall OPPOSITE the board, i.e. on the frame-LEFT wall, east of its centre (nearer the camera than its midpoint); lever handle on the right of the leaf, hinges left.
Do NOT: put the door on the far wall next to the board; put the bench opposite the board; add a second door; move the camera axis parallel to the board.
Input images: E01_SC07_UJ8-02_start_v2.png + M09_UW_LABORATORIUM_TABLICA_glowny.jpg + M09…widok_S (door only).
```

## Po werdykcie: pliki wykonawcy (`_v2.md`, `_produkcja.md`)
- K-52: plik natywny, skala, SHA, prompt i negatyw dosłownie są w paczce. Parametry podane jako „seed, sampler, steps niedostępne” (generator wbudowany), maski: brak retuszu. TRUE, z uwagą formalną bez numeru rejestru.
- Wykonawca opisuje lewą ścianę jako W, a ścianę czołową jako S („southern door on a separate perpendicular plane”). Geometria obrazu temu przeczy: ściana czołowa styka się w narożniku ze ścianą z tablicą (N), więc jest ścianą W, a nie S. Prompt („different angled SOUTH return wall”) zmusił generator do pokazania narożnika, ale przy osiowym kadrze ten narożnik wypadł na złej ścianie. Werdykt bez zmian.
- Prompt miał „within ~0.5 m of board”. Wynik to ok. 1,05 m, czyli B-240 powtarza się mimo kotwicy w tekście. Wskazówka dla Obrony: dodać kotwicę obiektu akcji („opposite the gap between the two central rectangles, chalk hand can touch the board”).

DEPLOY/PUSH: NIE WYKONANO
