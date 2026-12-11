# RAPORT UJ11-33 retusz lokalny v1 (ECHO-316), KANDYDAT

0 USD, opencv/numpy, bez generatora. Oryginał nietknięty. Nie oceniam własnej pracy; wymagana niezależna ocena i FC.

## Pliki (E01_sc9_sc10)
- `E01_SC10_UJ11-33_start_flash_v1_lokalny_v1.png`, `_maska.png`, `.meta.json` (status KANDYDAT)
- `retusz_UJ11-33_v1.py` (uruchomienie z korzenia repo: `python3 -I ...`)

## Metoda
1. BV3 v7 dopasowany do klatki (ECC: homografia globalna, lokalna afiniczna dla skrzydła drzwi, płynne przejście w x 1880-1960). Geometria drzwi ta sama.
2. Gładka maska (wielokąt sylwetki, dylatacja, elipsy cienia Agi na podłodze), bbox x 1825-2196, y 477-1298. Bez bramki kolorów.
3. Wypełnienie z BV3 (korytarz, próg, skrzydło, podłoga) z korektą niskich częstotliwości z pierścienia wokół maski.
4. Miękka krawędź tylko wewnątrz maski. Pierwszy plan nietknięty.

## Pomiary (meta)
- SHA-256 źródła 238906dc..., wyniku b58cc6ab...
- Piksele maski 185722; poza maską 3500678; zmienione poza maską 0; ΔE76 poza maską max 0,0.
- ΔE76 wypełnienia względem dopasowanej BV3 w masce: średnio 2,39 (zmiana względem źródła 17,16 to usunięta postać).

## Oględziny (powiększenia, jasność x1,6 i x1)
Brak mglistej plamy; faktura drewna, szyba i parkiet ciągłe; sylwetki i cienia nie widać. Uwagi do oceny niezależnej: drobny, ok. 2-3 px uskok lewej krawędzi skrzydła przy górze maski (x ok. 1928, y ok. 490) oraz minimalny szew u dołu skrzydła. Uznaję je za kosmetyczne; werdykt należy do Evaluatora.

## Testy
macierz_zaleznosci check i skan_zestawu: DIFF RAZEM = 0 (sprawdzone), skan_zestawu exit 0.
