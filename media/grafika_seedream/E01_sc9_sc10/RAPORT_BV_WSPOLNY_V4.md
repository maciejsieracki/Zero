# RAPORT BV_WSPOLNY_V4 (ECHO-316, runda 4)

Z oryginałów (BV1 r2, BV2 r1, BV3 r2, BV4 r2; BV2 i BV4 z zamalowanym trzecim prostokątem: zostają dwa jaśniejsze prostokąty i jedna ramka). 0 USD, opencv/numpy, bez API. Skrypt: `retusz_BV_wspolny_v4.py` (geometria i maski z v3). Wyniki: `..._lokalny_v4.png`, `_maska.png`, `.meta.json` (SHA-256 wejścia i wyniku, bbox, piksele). Istniejące pliki nietknięte.

## Zmiany względem v3
- Plama ciepłego światła: miękka maska automatyczna (nadwyżka jasności i b* nad medianą powierzchni, rozmycie 45 + 25 px), osłabienie L o 70% nadwyżki, b* o 85%. Tylko ściany i podłoga, bez ostrych krawędzi.
- Wyrównanie niskich częstotliwości jasności (siła 0,85), z domknięciem luk po ciemnych zaciekach, by nie powstały szare łaty.
- Ściany: cel b* 8,2 (v3: ok. 10-11), a* 1, L jak v3 (ok. 73). Podłoga: a* 5, b* 11,5, bez fioletu.
- Osobna kalibracja BV3: własne maski, własne próbki, przesunięcie Lab liczone z jego kadru (podłoga BV3 miała najniższe L).

## ΔE76, maksimum z par BV1-BV4
Pomiar na stałych prostokątach czystej powierzchni (po 2-3 na kadr, zestawy A, B, C; kalibracja z mediany całej powierzchni, A i B; C niezależny).

| Powierzchnia | A | B | C (weryf.) | Lab BV1 / BV3 (A) |
|---|---|---|---|---|
| Ściany | 2,45 | 1,91 | 1,83 | 73,8/1,1/8,2 / 71,4/1,0/7,6 |
| Podłoga | 2,83 | 4,15 | 2,86 | 56,2/5,0/12,2 / 54,4/5,2/11,6 |

BV3 względem reszty: ściany ≤ 2,45, podłoga ≤ 2,8 (v3: 4,3 i 8,0 wg Evaluatora).

## Zastrzeżenia (jawnie)
- Podłoga, zestaw B: BV4 vs BV1/BV2 = 4,1 (> 3). Przyczyna: różnice naturalnego cienia i światła w kadrach; dalsze spłaszczanie zatarłoby cień biurka i smugę od drzwi.
- Wynik zależy od miejsca próbkowania; średnie na maskach nie są niezależne od gradingu.
- Mniej ostra smuga światła zostaje (słaby łuk na ścianie tylnej): świadomie, by nie powstał „mglisty prostokąt".
- Maska: 255 = powierzchnie i obszar zamalowania; 128 = reszta kadru z lekkim tonem; bbox = cały kadr. Pikseli poza maską (0): 0; zmienionych poza maską: 0 w każdym obrazie.
