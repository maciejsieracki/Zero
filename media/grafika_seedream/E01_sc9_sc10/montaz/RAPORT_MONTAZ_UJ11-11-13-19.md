# Raport montażu UJ11-11 v3, UJ11-13 v2, UJ11-19 v2

Obróbka lokalna (PIL/numpy), 0 USD, bez wywołań płatnych. Oryginały nietknięte. Skrypt: `montaz_UJ11-11-13-19.py`.

| Klatka | Obróbka | Rozmiar | Uwagi |
|---|---|---|---|
| UJ11-11 v3 | kadr x600–1800, y335–1010 (16:9; 1200×720 z polecenia nie jest 16:9), skala LANCZOS, tło gaussian σ≈14 z maską: elipsa postaci + elipsa stołu, miękki spadek | 2560×1440 | Lodówka wypadła z kadru. Twarz i dłonie ostre, halo nie widać. Okno i kredens rozmyte. |
| UJ11-13 v2 | kadr x200–2440, y160–1420; to samo rozmycie | 2560×1440 | Grzejnik wypadł przycięciem. Tenisówka pod stołem nadal widoczna. Prawe tylne krzesło lekko rozmyte u góry. Postać wypełnia ok. 80% wysokości (kadr od pasa). |
| UJ11-19 v2 | kadr x400–2480, y80–1250; to samo rozmycie | 2560×1440 | Vera ok. 70% wysokości, twarz i dłonie ostre. Książki na półce zostały (rozbieżność z KA v2 niezałatwiona). Zlew i okno rozmyte, nie usunięte. |

## Ocena
Efekt akceptowalny: bez widocznego halo wokół postaci, twarze nierozmyte. Ograniczenia:
- Maska eliptyczna, nie segmentacja. Przy prawej krawędzi stołu i krzeseł przejście ostre-rozmyte jest miękkie, ale wyczuwalne.
- Obróbka nie naprawia ciągłości (ubrania, tło kredensu, firanki, książki).
- Rozmycie jest statyczne; do wideo wymagane ręczne sprawdzenie ruchu.
