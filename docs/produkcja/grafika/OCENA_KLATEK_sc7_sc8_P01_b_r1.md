# Ocena klatek sc. 7, paczka 01, węzeł P01-b, runda 1 (niezależny Evaluator)

- **Etap:** INDEPENDENT, nie Final Control. Raporty wykonawcy i manifest czytane po werdyktach.
- **Materiał:** `media/grafika_wyniki/E01_sc7_sc8/paczka_01_21_do_weryfikacji/`, commit `2c4c8d9`. SHA-256 pięciu PNG zgodne z `SHA256SUMS.txt`. Każdy ma 1672×941 RGB (16:9, bez pasów), poniżej docelowego 1920×1080 (eksport otwarty).
- **Wzorce:** instrukcja V-01…V-65, karta P2 (sek. 1, 3, 4, A0.2, A0.4), brief (bloki 19, 21–23, §3, §4.2, D3, D5), rejestr B-190, B-227…B-237, M10 w lustrze, referencje Very i Marka P2. Brak B2 w repo: kotwice KA wobec M10 i między klatkami.
- **Cropy i diffy:** w scratchpadzie (nazwy niżej).

## Wynik

| Klatka | Werdykt |
|---|---|
| UJ8-20 START | **BLOCK** |
| UJ8-22 START | **CLEAR** |
| UJ8-23 START | **CLEAR** |
| UJ8-23 KONIEC | **BLOCK** |
| UJ8-24 START | **BLOCK** |

## UJ8-20 START (KA)
**F1 V-20/V-51 (C):** karta wymaga: „Marek czyta kartki”. Na cropie `20_meyes` (x≈1245–1305, y≈395–415) głowa i oczy są skierowane w dół, w lewo kadru, na blat. Kartki są po prawej (x≈1295–1370, y≈455–540).
**Poprawka:** zmień tylko głowę i oczy Marka: patrzy na 3 kartki w swojej lewej dłoni (prawa strona kadru).
TRUE: V-09, V-57/B-229 (3 kartki, lewa dłoń; `20_marek`), V-22 (`20_vhands`), V-17, V-23, drzwi zamknięte, krzesełko puste.

## UJ8-22 START (KC) — CLEAR
Sprawdzono:
- V-11…V-14 (`22_face` wobec referencji Very);
- V-16 (`22_hands`: dwie dłonie, palce bez anomalii);
- V-22 (łyżka w prawej dłoni, bliższa lewa dłoń opuszczona);
- V-17 (usta zamknięte, wzrok na garnku);
- V-23 (1 garnek, pokrywka na blacie, czajnik);
- V-35/V-41 (kolejność lodówka–krzesełko–makatka–obraz jak w KA);
- V-09 (1 osoba);
- V-44/V-46 (brak tekstu i ukłonu).

Uwagi: zawartość garnka ciemniejsza niż w KA; ciągłość z UJ8-21 otwarta (brak klatki).

## UJ8-23 START (KA) — CLEAR
Sprawdzono:
- Marek siedzi z 3 kartkami w lewej dłoni; prawa leży na stole; wzrok jest na kartkach (`23s_marek`; wariant „obie frazy na siedząco”);
- usta zamknięte (V-17);
- Vera trzyma łyżkę w prawej dłoni i miesza w tle po lewej (`23s_vera`);
- są 3 krzesła, przejście jest puste, drzwi korytarzyka zamknięte, krzesełko puste;
- oczy Marka ciemne (RGB 71/44/32, referencja 54/34/27).

Uwaga B-227: kadr jest tylko około 1,15× ciaśniejszy niż UJ8-20 (wysokość Very 693 wobec 602 px). To granica „planu średnio-ogólnego”.

## UJ8-23 KONIEC — BLOCK
**Para:** ta sama siatka, zmiany >24 tylko w x 1084–1382, y 325–889 (`d23`); tło, światło, kamera zgodne. Marek wyszedł, przejście puste, 3 kartki na stole (`23k_sheets`), Vera bez zmian.
- **F1 V-03/V-62 (C), B-190/B-234:** pod stołem zostały ślady maski (`23k_under`, `23_under_pair`): ciemna resztka spodni (x≈1160–1205, y≈660–675), półprzezroczysta noga-duch (x≈1160–1170, y≈675–755) i rozmazana noga krzesła (x≈1300–1320, y≈650–730).
- **F2 V-25 (C):** karta i blok 22 wymagają krzesła odsuniętego ku kredensowi. Nogi tylnego krzesła stoją w tych samych miejscach co w START (x≈1205–1215 i 1305–1320).

**Poprawka:** pod stołem namaluj od nowa tylko tylne krzesło, w całości i ostro, przesunięte o około pół szerokości siedziska ku kredensowi, oraz czystą podłogę bez resztek nóg i cieni. Wszystko poza maską bez zmian.

## UJ8-24 START — BLOCK
- **F1 V-05/V-36 (C):** nad stołem widać oparcie tylnego krzesła (x≈1200–1276, y≈470–557). Pod blatem nie ma jego siedziska ani nóg, jest tylko podłoga między nogami stołu (`24_under3`, `2024_under`).
- **F2 V-25/V-58 (C):** krzesło stoi dosunięte do stołu, a nie odsunięte jak w karcie (sek. 3, kolumna UJ8-24). Nie zgadza się też z UJ8-23 KONIEC.

Siatka wspólna z UJ8-20 (`d2024`). Łyżka w prawej dłoni, 3 kartki, krzesełko puste, drzwi zamknięte.

**Poprawka:** zmień tylko tylne krzesło. Pełne (siedzisko, 4 nogi na podłodze), puste, odsunięte ku kredensowi jak w poprawionym UJ8-23 KONIEC.

## Krok 8
Wykonawca nie wskazał żadnego z F1/F2; „zero poza maską” nie dowodzi treści (V-62).
