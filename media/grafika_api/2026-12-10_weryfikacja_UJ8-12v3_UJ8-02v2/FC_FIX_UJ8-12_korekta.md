# FC GRAF-API-008: korekta bloku FIX dla UJ8-12 v3

Pomiar: `…_v3_native.png` (profile RGB, wycinki, nakładka HD). HD = natywne / 0,8708 (x), / 0,8713 (y).

## Pomiar (natywnie)

- Blat biegnie skośnie. Jasna płaszczyzna kończy się na y≈598 (x 800) i y≈656 (x 1480). Pod nią jest ciemna krawędź grubości 14–20 px, do y≈603 (x 780) i y≈673 (x 1480). Blat kończy się na x≈1487.
- Pomarańczowe wyspy: x 925–1405, y 562–600, z ostrą krawędzią maski. Plamy światła lampy na blacie brak.
- Styk to linia od (1320, 587) do (1487, 598). Obszar FC 008 obejmuje tylko jej fragment.
- Szew: x≈1256, y 386–440. Obszar FC 008 (y 423–444) nie obejmuje góry szwu.
- Narożnik półki: x≈1469, y 526–548. Spód półki schodzi do y≈560.

## Zarzuty

- **(a) POTWIERDZONY, a wada jest większa, niż opisano.** Dolny bok y 610 natywnie (HD 700) odcina całą przednią krawędź blatu. Dla x > 1000 odcina też przednią część jasnej płaszczyzny, do y 656 (HD 753), a krawędź do y 673 (HD 773).
- **(b) POTWIERDZONY.** Obszar x ≤ 1485 / y ≥ 531 obejmuje narożnik półki na x 1469–1485, y 531–548. To ok. 16 px natywnie, 18 px w HD.

## FIX (zastępuje punkty 1–3 w FC 008 §6)

```text
FIX for E01_SC07_UJ8-12_start_v3.png (run 4 of 5): change ONLY these areas. Coordinates: HD 1920x1080 | native 1672x941.
1. Worktop (top surface + full front edge), polygon:
   HD (875,609)(1682,609)(1682,650)(1708,650)(1708,778)(875,705)
   native (762,531)(1465,531)(1465,566)(1487,566)(1487,678)(762,614)
   One continuous light warm-grey worktop as in M09, front edge a darker warm grey; no blue-grey tint, no mask edge.
   1a. Orange islands to remove: HD 1062-1614 / 645-689 | native 925-1405 / 562-600 (+ HD 1698-1710 / 660-675 | native 1479-1489 / 575-588).
   1b. Warm lamp-light pool on the worktop around the lamp base: HD 1125-1539 / 643-746 | native 980-1340 / 560-650.
2. Backsplash/worktop junction: HD 1504-1708 / 666-700 | native 1310-1487 / 580-610. One clean straight line; record it in a mask.
3. Wall seam: HD 1433-1562 / 448-519 | native 1248-1360 / 390-452 (seam x HD 1442 | native 1256). Smooth into the surrounding gradient.
PROTECTED (pixel-identical, excluded from every mask):
- Blackboard + shelf: HD x>=1684 where y<=650, and x>=1710 | native x>=1466 where y<=566, and x>=1489.
- Lamp shade/arm: HD 1240-1441 / 344-608 | native 1080-1255 / 300-530. Lamp base: HD 1234-1344 / 608-673 | native 1075-1170 / 530-586. Cable: HD 1303-1361 / 660-691 | native 1135-1185 / 575-602.
- Sheets: HD 1036-1217 / 640-689 | native 902-1060 / 558-600.
- Vera: everything left of HD x 875 | native x 762 at worktop height; her whole figure.
Also do NOT touch the door or framing, and do not resize the base.
Package: masks of every changed area (cumulative vs P01), parameters or script, zero definition of each mask, SHA-256.
```

Dowody: `/tmp/claude-0/s/401935945138/scratchpad/fix_12/` (`overlay_HD.png`, `g_right.png`, `g_corner.png`, `orange.png`, `g_wall.png`).
