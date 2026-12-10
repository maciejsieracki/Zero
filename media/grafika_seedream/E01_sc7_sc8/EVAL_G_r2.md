# EVAL r2 — KLATKI-sc7-sc8-SEEDREAM-G (5e2b37c, decyzja d9d16dd)

**STATUS: FAIL** (dwie blokujące w promptach pilota, reszta zamknięta)

## Sprawdzone od zera (`unshare -rn`, 0 płatnych wywołań)
- **U1:** kolejność MODE → REQUIRED → IMAGES → DESCRIPTION → Avoid. 500 słów daje kod 2 (UJ8-04, -17, -21). Pilot ma 497/439/449 słów. Zablokowanych jest 14 klatek.
- **U2:** `UJ7-05_start_v4` należy do 15 przyjętych plików sc. 6 (OS6 w. 39, DEC w. 510 Q23=A). SHA nie pokrywa się z żadnym GPT UJ9-02…-07, korelacja ≤0,43. Na pikselach: grafitowa kurtka, czarny telefon, słuchawka z LEWEJ. Brak `MARTA_SC2` daje kod 2.
- **U3:** krotka `PILOT`, a klatka spoza niej dostaje kod 2.
- **U4 (atrapa na kopii):** awaria daje kod 5 i wpis `blad`. Ponowienie bez `--ponow` daje kod 2, z `--ponow` przechodzi. Udany wpis daje kod 2 nawet po usunięciu pliku. Istniejący plik daje kod 2. Nagłówek to wyłącznie `Bearer proxy-injected`, 0 odczytów env.
- **U5–U7, S3:** zamknięte. UJ9-07 jest zgodny z pikselami UJ7-05.
- **ECHO-259:** w repo kod 2, także z `--ponow` i fałszywą flagą.
- **Zakres:** zmiany tylko w katalogu, bez usunięć. DIFF RAZEM = 0, polecenie (błąd) 0.

## Uwagi
- **B1 (blokująca, UJ8-02):** zdanie CAMERA K1 usunięto z powodem „podaje G w. 305”. Wiersz G nie mówi jednak, że „the blackboard runs along the RIGHT frame edge”, ani że drzwi są w tle. To warunki z briefu (w. 292), a geometria K1 to dokładnie błąd 712f243. Trzeba je przywrócić i zmieścić się w 500 słowach (zapas wynosi 3 słowa).
- **B2 (blokująca, UJ8-16):** drzwi straciły ścianę („in the wall opposite the blackboard”, brief 624). Poprawka G w. 316 podaje tylko zawiasy i klamkę.
- **N1 (blokująca dla UJ8-21, poza pilotem):** `M10_glowny` ma przypis DEC w. 1723, który orkiestrator skorygował w 2224a20: przyjęty jest `M10_mirrored`, w orientacji klatek kuchni. G w. 320 każe użyć glowny i opisać orientację słowami. Sprzeczność rozstrzyga orkiestrator, a przypis trzeba zmienić.
- **N2 (kosm.):** „All mouths CLOSED” zostało tylko jako „open mouth” w Avoid (UJ8-02). Role postaci straciły „not pose or background”, chroni to tylko MODE.
- **N3 (kosm.):** rysy twarzy i „shoulder-length / almost black long-sleeve” zostały usunięte na rzecz referencji. Zgodne ze zleceniem, ale ryzykowne.
- Poza tym prompty pilota są wierne. Niczego nie dopisano, „reaches the board” pochodzi z G w. 305, a UJ9-16 jest bez strat.

**Następny krok:** runda 3 Operatora (B1, B2), potem ponowny EVAL. N1 decyduje orkiestrator.
