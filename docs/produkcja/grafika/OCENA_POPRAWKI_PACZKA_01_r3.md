# Ocena: POPRAWKI_PACZKA_01_sc7_sc8 (8e5604b), r3

**Werdykt: FAIL (pkt 1, UJ9-02).**

| Pkt | Wynik |
|---|---|
| 1 | 9 klatek TAK. UJ8-24 START: karta „puste przejście, Vera miesza”; prompt 3.8 bez dziecka. UJ9-16: zależy tylko od „biurko Marty w prawej połowie sali”, co D6B zostawia. **UJ9-02 NIE**. |
| 2 | TAK. Własny skrypt po polach „Dołącz” bloków 1–45 (HEAD): domknięcie 23k, 24, 26, 27, 28, 30, 32–43, 45. Wobec sekcji 4: różnica 0. INSTRUKCJA, krok 4: te same krawędzie. |
| 3 | TAK. Biała lista wpuszcza 31 i 44 tylko przez 3.9/3.10. UJ9-15/-17 wstrzymane w §0, §1, sekcji 4. |
| 4 | TAK. M10_mirrored: jedna reguła (0.6). STYL kompletne. Sekcja 4 nie ma promptów. Maska 650–1150 obejmuje filar 689–1130 (+39/20 px). |
| 5 | TAK. 10 promptów: 0 negacji, wiek dziecka nigdzie nie jest liczbą, brak telefonu ściennego. URL: 59 z 60 unikalnych zwraca 200; 404 daje sam prefiks reguły. |
| 6 | TAK. Usunięcia tylko w GOAL. Brak odwołań do „section 5/6/7”, sekretów i ID modeli. |

## Pkt 1: UJ9-02 zależy od rzędu Marty

Prompt 3.9: kamera „in front of the last row”, a w lewej połowie kadru „the last row and the row in front of it, exactly SIX seated operators … every chair … carries its seated operator”. Kamera patrzy na tylną ścianę, więc lewa strona kadru to prawa połowa sali, czyli strona Marty. Według `UJ7-01_start_v5` (OCENA_KARTY_sc8_D6B_r1) i przeróbki D6B r2 Marta siedzi w 4. rzędzie z 5. Rząd przed ostatnim to więc jej konsola z pustym stanowiskiem i telefonem (ECHO-224). Prompt każe go pokazać pełnym i bez Marty. Jeśli jest za kamerą (r2), prompt przeczy sam sobie.

## Poprawka

1. W 3.9 (d) zastąpić „along the rest of the last row and the row in front of it” tekstem: „along the rest of the last row only (her own row by the back wall); all other rows, including Marta's console, lie behind the camera”.
2. Liczbę „SIX” w (d) i w (g) dopasować do ostatniego rzędu z karty D6B.
3. Alternatywa: przenieść UJ9-02 do sekcji 4 („czeka na nową instrukcję sc8”) i zostawić 9 klatek na białej liście.

## Uwagi (niewiążące)

- W 0.6 „UJ8-01 v3 → block 18 (UJ8-19)”: bloku 18 nie ma na białej liście. Usunąć.
- W sekcji 5, wiersz ECHO-224, brakuje UJ9-01 i bloków dziedziczących.
- Nagłówek PL mówi „Wersja r2”.
- Odnośnik `#L494-L502` się przesunie.
