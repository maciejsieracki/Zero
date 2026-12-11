# EVAL UJ9-09 START r1_lokalny_v2

**Werdykt: PASS-WITH-NOTES**
**Zalecenie: przyjąć v2 jako START UJ9-09** (zamiast r1_lokalny).

Kolejność lektury: karta UJ9-09, prompt i refy, klatki UJ9-03 KONIEC, UJ9-08 KONIEC, referencja twarzy Tomka, baza i v2 (1:1, powiększenia 2–6x), dopiero potem RAPORT v2 i EVAL r1_lokalny.

## Zgodne
- SHA-256 wejścia (cba0e567…) = wynik r1_lokalny w jego meta.json; SHA wyniku (30604d41…) = meta v2.
- Różnica względem bazy: 12 096 px; poza dwoma prostokątami (panel x195–268 y332–562, usta x800–848 y536–555) 0 zmian. Marta nietknięta.
- Brak nowych obiektów i tekstu.
- Panel: nie czyta się już jako jasny prostokąt/szyba, tylko jako rozmyta ściana z rośliną; została ledwo widoczna jaśniejsza pionowa smuga.
- Usta: w 1:1 naturalnie zamknięte, spójne z profilem referencji; brak zębów, brak śladu uszkodzenia twarzy.

## Uwagi
1. Pas cyjanowy (y625–660, x205–250) nietknięty, ma twardą pionową krawędź; przy 4x widoczny, w 1:1 jako rozmyta plama. Niska waga.
2. Usta w 6x: linia cieńsza niż inne kontury, mała ciemna plamka przy prawym końcu, dolna warga bez obrysu. W 1:1 niewidoczne; ryzyko tylko przy mocnym kadrowaniu.
3. Mikroruch ust w wideo niesprawdzony; w prompcie wideo zachować „mouth closed" do 1,47 s.

r1_lokalny ma otwarte usta z zębami (wprost sprzeczne z kartą) i jasny panel; v2 usuwa oba defekty bez regresji.
