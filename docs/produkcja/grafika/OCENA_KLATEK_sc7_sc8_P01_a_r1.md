# Ocena klatek sc. 7 — paczka 01, węzeł P01-a, runda 1

Etap: INDEPENDENT, nie Final Control. SHA-256 wszystkich 5 plików = SHA256SUMS.txt. Raporty `.md` wykonawcy przeczytane po werdykcie. Cropy ×2–4 w scratchpadzie.

| Klatka | px / SHA | Werdykt | Przebieg |
|---|---|---|---|
| UJ8-01 | 1920×1080 / c585a724 | **BLOCK** | 2/5 |
| UJ8-04 | 1672×941 / 16dc0b42 | **CLEAR** | 1 |
| UJ8-10 | 1671×941 / 09e097d3 | **CLEAR** | 1 |
| UJ8-11 | 1672×941 / c73b1d42 | **BLOCK** | 1 |
| UJ8-12 | 1672×941 / 7afe329a | **BLOCK** | 1 |

Dotyczy 04/10/11/12: format 16:9 (1,777), bez ramek. Eksport 1920×1080 trzeba dostarczyć przed FC. Ciągłość z niedostarczonymi poprzednikami (UJ8-03, -07, -09) ma status WAIT. CLEAR obejmuje tylko klatkę statyczną.

## UJ8-01 (K3) — BLOCK
Zarzuty K-001:
- Szara ściana: **usunięta**. RGB ściany 159/128/84 (dół) i 139/119/83 (prawa krawędź); M09 ≈140/109/69. Przy lewej krawędzi ciepła lampka.
- Uchwyty: **brak**, cropy `01tl` i `01tr`.
- Szare pasy pod kredą: **zostały** (V-03/V-04, C). Crop `01` ×4: odbarwiony pas y 961–962, x 867–948 i 978–1048 (RGB ≈154–179/117–137/100–118). Reszta półki ma pomarańczowy blask (≈205–235/133–151/83–92). Szara linia y=81 na górnej ramie, szary obrys ramy x≈1843–1847.

Pozostałe punkty TRUE: V-07, V-09 (0 osób), V-23 (1 biała i 1 żółta kreda), V-25 (stan A), V-44.

**Poprawka:** przemaluj pas pod obiema kredami blaskiem półki, a szarą linię i obrys ramy na brąz ramy. Reszta bez zmian.

## UJ8-04 (K2) — CLEAR
- V-09: 1 osoba.
- V-11–V-14 (crop `04eye`, `DABROWSKI_P2_41_glowny` / `_3_4_lewo`): twarz, wiek, włosy, ogolony, koszula z kieszenią po jego lewej stronie.
- V-17 (crop `04m`): usta zamknięte.
- V-18/V-20: patrzy w lewo, brwi ściągnięte.
- V-16/V-22: dłoń z kredą poza kadrem.
- V-35/V-64 (crop `04bg`): dwa okna z filarem jak w M09, miękko nieostre.
- V-07, V-08, V-44: TRUE.

## UJ8-10 (K2) — CLEAR
- V-09: 1 osoba.
- V-11–V-14: zgodne z referencją.
- V-17 (crop `10m`): usta zamknięte.
- V-19: siedzi, widać oparcie krzesła.
- V-20: patrzy w lewo, w górę.
- V-35 (crop `10l`): okna, stolik z lampką jak w M09.
- V-16, V-44: TRUE.

Uwaga: filar między oknami węższy niż w UJ8-04. Pomiar w UJ8-04 niejednoznaczny, bo filar częściowo zasłaniają włosy. Do FC.

## UJ8-11 (K4) — BLOCK
- **V-33/V-31 (C), B-228:** skrzydło drzwi ≈655 px (x 885–1540). Od góry do klamki ≈385 px (y 55→440), czyli szerokość ≈1,7 m. W UJ8-12 te same drzwi mają ≈0,9 m. Crop `11door`.

Pozostałe punkty TRUE: B-227 (bliska dwójka), V-21, V-30, V-32, V-35 (okno z lewej), V-17 (cropy `11v` i `11m`), V-20.

Uwaga: lekki uśmiech Very, a prompt ma w negatywie „smiling”.

**Poprawka:** tylko drzwi: pojedyncze skrzydło ≈90 cm, o połowę węższe, ta sama wysokość, klamka po prawej, zamknięte jak w UJ8-12.

## UJ8-12 (K1) — BLOCK
- **V-41/V-36 (C), B-228:** kremowobiałe szafki blatu (x 775–1490, y 600–941). W M09 szuflady są brązowe, drewniane.
- **V-23/V-25 (C):** mikroskop (x 1230–1350, y 400–615). Nie ma go w briefie §4 ani w M09.

Pozostałe punkty TRUE: V-11–V-14 (crop `12m`, `VERA_P2_35_glowny`), V-17, V-20, V-30 (drzwi ≈90 cm), V-23 (kredy na półce), V-44, brak halo (crop `12h`).

**Poprawka:** szafki brązowe, drewniane, z szufladami i jasnoszarym blatem jak w M09. Usuń mikroskop. Zostaw lampkę i jeden stos kartek. Reszta identyczna.

## Krok 8
Wykonawca nie wskazał resztek maski (UJ8-01), szerokości drzwi (UJ8-11) ani szafek i mikroskopu (UJ8-12).
