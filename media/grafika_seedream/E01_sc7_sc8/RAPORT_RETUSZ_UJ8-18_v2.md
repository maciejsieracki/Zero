# RAPORT retusz UJ8-18 START r3 lokalny v2 (0 USD)

**Baza:** `wyniki/przejecie/UJ8-18_START_5.5_r3_lokalny.png` (v1, SHA-256 dd95b3e5...), niezmieniona. **Wynik:** `UJ8-18_START_5.5_r3_lokalny_v2.png` (SHA-256 w .meta.json). Skrypt: `retusz_UJ8-18_v2.py` (PIL/numpy/cv2/scipy, bez API).

## Zmiany względem v1
Zmienionych pikseli: **2684** (z 3 686 400). Wspólny bbox [x1513, y374, x1779, y957]. Poza trzema obszarami poniżej: 0 zmian.

| Obszar | Piksele | bbox |
|---|---|---|
| Oko bliskie Marka | 21 | [1553,374,1559,376] |
| Półka, ślad po pręciku | 430 | [1752,657,1779,678] |
| Lewa nogawka, pasek | 2233 | [1513,612,1539,957] |

## Co zrobiono
1. **Oko:** tęczówka przesunięta o 2 px ku lewemu kącikowi, zwolnione miejsce wypełnione bielą oka z tego samego wiersza; powieki i brew bez zmian. Oko ma tylko ok. 9 px szerokości, więc większego przesunięcia fizycznie nie ma gdzie zrobić.
2. **Oko dalsze** (po stronie profilu, sliwer 6 px szerokości, przy konturze twarzy) i **obrót głowy**: nie ruszane. Przy tej skali każda próba dawała artefakty na konturze, a obrót wymagałby przerysowania włosów i szyi.
3. **Półka:** ciemna plama wypełniona inpaintingiem z otoczenia półki z zachowaniem faktury. Pierwsza próba (kopiowanie tekstury) przeniosła kolor tablicy lub płaską szarość, więc odrzucona. Wynik: plama wyraźnie jaśniejsza, ślad bardzo słaby (lekko gładsza faktura).
4. **Nogawka:** pasek rim dociemniony wiersz po wierszu od wygładzonego konturu; na wysokości ok. y612-680 resztka paska jest jeszcze delikatnie jaśniejsza.

## Czytelność wzroku
W 1:1 (kadr ok. 600x500 px wokół Marka) kierunek jest **czytelny, ale subtelny**: jasna biel po prawej stronie ciemnej tęczówki daje wrażenie spojrzenia w lewo, w stronę Very. W powiększeniu 4x spojrzenie wyraźnie ku lewej, nie w obiektyw. Ograniczenie: głowa nadal w układzie 3/4; biel jest jaśniejsza niż otoczenie, w 1:1 może dawać lekko "boczne" spojrzenie. Ostateczna ocena należy do Evaluatora.

## Kontrole
DIFF RAZEM = 0 (macierz_zaleznosci check), skan_zestawu: błąd 0.
