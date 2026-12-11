# Stan zdjęć E01 per scena (2026-12-11)

Liczone z plików, logu (86 wpisów, SHA zgodne z PNG) i FC; nie z podsumowań.

| Scena | Wymag. | FC OK | Z zastrz. | Odrzucone | Zablok. (Q) | Niewygen. |
|---|---|---|---|---|---|---|
| sc. 7 (UJ8) | 35 | 6 | 1 | 19 (grafik, X/5) | 3 (zależności) | 6 |
| sc. 8 (UJ9) | 19 | 2 | 0 | 9 (grafik) | 0 | 8 |
| T−7 (UJ10) | 7 | 2 | 5 | 0 | 0 | 0 |
| sc. 9 (UJ13) | 13 | 0 | 4 | 0 | 9: Q106 (7), FA (2) | 0 |
| sc. 10 (UJ11) | 47 | 7 | 17 | 2 | 21: BV (20), Q105 (1) | 0 |
| **Razem** | 121 | 17 | 27 | 30 | 33 | 14 |

Sc. 7–8: klatki robi grafik (ECHO-272, Q104=A), nasza generacja 0 USD; 6 pilotów Seedream FAIL. Zablokowane BV i Q105 nie mają jeszcze obrazów.

**Bazy (13):** K1 v2, K3 v2: FC OK. BT1–BT3: PASS Evaluatora, bez osobnego FC. K2: 3/3 odrzucona (Q105). B1: 3/3 odrzucona (Q106). B2: tylko v1 FAIL. FA, BV1–BV4: niewygenerowane (akceptacja właściciela).

**Obróbka „z zastrzeżeniem” (27):**
- T−7: UJ10-04 przyciąć do x≈2510; UJ10-07 kadr na prawy kciuk, upscale; UJ10-03 retusz plamy; UJ10-05/-06 sprawdzić w montażu.
- sc. 9: UJ13-11 zmiękczyć odbicie ekranu; UJ13-02 przyciąć kropki; UJ13-04 przyciąć stos.
- sc. 10: UJ11-11, -13, -19, -20 przycięcie 16:9 i rozmycie tła; UJ11-18 plan średni; UJ11-15 przycięcie nad płytki; UJ11-02 retusz kartki; UJ11-10 odbicie lustrzane; UJ11-24 szeroki; UJ11-12 lekko rozmyć; UJ11-14 usunąć roślinę. Pozostałe z notą.
- UJ11-23 (3/3): przycięcie x700–1900, y330–1005.

**Wydatek:** 5,896 USD z 7 (log 4,884, pilot 0,271, referencje 0,741); zostaje 1,104.

## Co blokuje
1. Q106 (pas przy B1): 7 klatek sc. 9 i B2.
2. FA (ECHO-230): UJ13-07, -09.
3. BV1–BV4 (ECHO-228): 20 klatek gabinetu.
4. Q105 (kadr KC): UJ11-08a.
5. Q107: UJ11-06. Q108: wiek Very w UJ11-14.
6. Kolejka grafika: 19+9 odrzuconych, 14 bez obrazu.

## Rozbieżności źródeł
- INWENTARZ sc. 9–10 ma stany sprzed FC (22 „GOTOWA”, reszta „KANDYDAT”); GOTOWE sc. 9 zależą od B1/B2, więc są zablokowane.
- INWENTARZ sc. 7–8 (media/grafika_api) pokazuje UJ8-20 jako WAIT i UJ9-17 jako FAIL; bramka i STATUS: PRZYJĘTE (8 odbiorów).
- Rejestr tematów: „B2 nie powstał”; log i plik: B2 v1 istnieje.
