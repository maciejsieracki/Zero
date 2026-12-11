# Raport montażu UJ11-18, -20, -12 (lokalnie, 0 USD)

Skrypt: montaz_UJ11-18-20-12.py (PIL). Oryginały bez zmian. UJ11-24 sprawdzona: szeroki, nietknięta.

| Klatka | Obróbka | Rozmiar | Uwagi |
|---|---|---|---|
| UJ11-18 v1 | Przycięcie x507–2560, y285–1440 (16:9), skala do pełnej rozdzielczości; rozmycie tła (promień 7), maska eliptyczna, miękkie przejście 70 px | 2560x1440 | Marek ok. 66% wysokości. Kosz i puszka na lodówce poza kadrem. Brak halo. |
| UJ11-20 v1 | Przycięcie x542–2560, y305–1440; to samo rozmycie | 2560x1440 | Marek ok. 70%, twarz czytelna. Mimo to widoczne stopy. |
| UJ11-12 v2 | Bez przycięcia; lekkie rozmycie tła (promień 6), elipsa wokół Very, przejście 90 px | 2560x1440 | Postać ostra, brak halo. Rozmycie subtelne. |

## Problemy

- Propozycja FC (x1280–2560, 1280x720) ucięłaby Marka: ma ok. 770 px wysokości, kadr tylko 720. Użyłem szerszego przycięcia.
- Dla UJ11-20 „od kolan” i „70% wysokości” są sprzeczne. Wybrałem 70%, więc kadr jest zbliżony do UJ11-18 (nie luźniejszy).
- Elipsa obejmuje też zlew i szafkę, więc ostre są także one. Przycięcie upscaluje ok. 1,25x (lekka miękkość).
- Maska ręczna, bez segmentacji. Efekt akceptowalny, ale to winieta, nie wycięcie postaci.
