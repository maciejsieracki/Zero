# RAPORT BV2 v5 (ECHO-316)

Z ORYGINAŁU BV2 r1 (nie z v4). 0 USD, opencv/numpy, bez generatora. Skrypt `retusz_BV2_v5.py`; obok `_v5.png`, `_maska.png`, `.meta.json` (SHA-256, bbox, piksele poza maską 0, ΔE). Istniejące pliki nietknięte.

## Zmiany względem v4
- Pipeline v4 i cel Lab z meta v4 (ta sama kolorystyka).
- Zacieki w narożnikach: lokalne strefy, miękka maska z deficytu jasności, wypełnienie L i b* tłem czystej ściany (z zachowaniem połowy tekstury). Zacieki wypadały z bramki koloru, stąd szarość w v4.
- Łuk po plamie: spłaszczenie niskich częstotliwości L, a*, b* osobno na każdej ścianie, miękka maska.
- Meble, rama obrazka, ościeżnica, listwy, podłoga i sufit bez zmian względem v4.

## ΔE76 (Lab, mediana próbek A/B/C)
Ściany vs BV1/BV3/BV4 v4: max 2,11. Podłoga: max 4,22 (B, BV4 v4; v4 miało 4,15). Podłogi nie ruszałem, a 4,22 wynika z BV4, nie z BV2. Podłoga vs BV1 ≤0,42.
