# Raport montaż UJ13-01 i UJ13-06 (lokalnie, 0 USD)

Przeczytano: karty UJ13-01/-06 (KARTY_UJEC_scena8.md), EVAL_UJ13-01_v1, EVAL_UJ13-06_v1. Skrypt: `montaz_UJ13-01_06.py` (PIL, `python3 -I`, Lanczos). Oryginały nietknięte. Bez wywołań płatnych, bez zapisu do REJESTR_WYDATKOW i log_wywolan.jsonl.

## Cięcia (źródło 2560x1440, współrzędne x0,y0,x1,y1)
| Klatka | Wycinek | Rozmiar | Skala do 2560x1440 |
|---|---|---|---|
| UJ13-01 | 540,500,1940,1287 | 1400x787 | 1,83x |
| UJ13-06 | 300,300,1800,1144 | 1500x844 | 1,71x |

Obie skale poniżej 2x.

## Wynik
- UJ13-01: plan średni, Vera od pasa w górę, laptop, lampka, obie dłonie, drzwi z klamką po prawej. Lewa dłoń przy laptopie widoczna. Regał z lewej wycięty.
- UJ13-06: ciaśniejszy kadr na Verę, lampkę, stosy, telefon i część laptopa. Ciemna rama regału wycięta (kadr przesunięty w lewo, by zachować telefon i laptop).

## Ryzyka
- Laptop w UJ13-06 częściowo ucięty (ok. połowa ekranu); okno bez wieży po lewej.
- Powiększenie 1,7-1,8x mięknie detal (linie włosów, tekstura papieru); sprawdzić na wideo.
- UJ13-01: prawa dłoń na luźnych kartkach, nie przy touchpadzie (uwaga EVAL nr 2 niepoprawiona przez kadrowanie).
- Wzrok UJ13-06 NIE jest poprawiony: nadal poziomo ku oknu/lampce, nie na ekran laptopa. Wymaga regeneracji, jeśli karta tego wymaga.
- Kadr UJ13-06 to ok. pierś-w-górę z blatem; nie jest to portret.
