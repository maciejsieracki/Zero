# Ocena PRZYGOTOWANIE-sc11 — runda 2 (8fcb36a)

**Werdykt: PASS-WITH-NOTES**

## Zgodne
- Diff 9e15173..8fcb36a obejmuje tylko 4 pliki. Word-diff pokazuje, że akcja i dialog się nie zmieniły.
- **U1/U2:** obejrzałem `glowny` i `widok_E`. Opis z r1 się potwierdza: w `widok_E` stół idzie W–E, a drzwi stoją na ścianie ekranów. W blokach `widok_E` dołącza tylko BZ3. Bloki 3, 8, 9 i 11 biorą wynik BZ3 i/lub `glowny`. W bloku 9 stół biegnie N–S, równolegle do szyby, zgodnie z `glowny`. Negative „door on the east wall, door next to the glass” mają BZ3, 3, 6, 8, 9, 10 i 11. BZ3 też go ma, więc błędne drzwi nie przechodzą dalej. Brak S11-D3 w blokach 3, 6, 8, 10, 11 akceptuję: ich kadry nie obejmują północnego końca ściany E.
- **U3:** sam zmierzyłem silencedetect. S07-001 daje 6,97 s przy −35 dB i 6,98 s przy −40 dB. S07-003 daje 12,40 i 12,42 s. Okna 1,50–8,41 i 1,50–13,80 są takie same w A0.3, w briefie (bloki 2 i 4) i w analizie. Klipy mają 11 i 15 s, zapas po mowie wynosi 2,59 i 1,20 s.
- **N1:** zdanie o S11-D2 ≠ P3-D1 jest w analizie. **N2:** „the door” występuje tylko w BZ1, BZ2, 1 i 5.
- Przeczenia w pozytywnych promptach: 0. Adresy URL: 39/39 = 200, w tym `widok_E`. Brak `/tmp`, `/home` i sekretów.

## Uwagi (nie blokują)
- **N3:** brief sek. 1 („WKLEJ NAJPIERW”) nadal dołącza `widok_E`, co przeczy zapisowi „wyłącznie w BZ3”. Reguła 10 łagodzi problem, ale lepiej usunąć załącznik albo zmienić ten zapis.
- **N4:** zapas 1,20 s w UJ12-04/05 to dotąd najmniejszy zapas. Karta nie ma reguły na zapas po mowie, więc warto ją dopisać.
- **N5:** początek pauzy 9,88 (karta) i 10,01 (−35 dB) różni się o 0,13 s. To więcej niż deklarowane ±0,1 s.
