# Ocena: POPRAWKI_PACZKA_01_sc7_sc8 (4aad3b8, 60dd253), r4

**Werdykt: FAIL (pkt 5).**

| Pkt | Wynik |
|---|---|
| 1 | TAK. 3.9 = karta UJ9-02 i blok 31: od pasa, ostatni rząd, 3/4 w lewo, okno nieostre, drzwi poza kadrem. Konsola Marty (4. rząd) za kamerą (karta l. 129, 279). Liczby operatorów karta nie podaje, plik ustala 2. Karta l. 41: zajęte biurka. Zgodne. |
| 2 | TAK. Tylko pliki przyjęte, 16/16 URL = 200. |
| 3 | TAK. Brak negacji i telefonu ściennego. |
| 4 | TAK. Mój skrypt: domknięcie D2 = 23k, 24, 26s/k, 27, 28. Tabela B i §4: różnica 0. |
| 5 | **NIE**. |
| 6 | TAK. 10 klatek, żadna nie dołącza bloku wstrzymanego. |
| 7 | TAK. Diff tylko w miejscach sc8 i 3.9. Brak sekretów. FC_KARTY_sc8_D6B: PRZYJĘTA. |

## Pkt 5: trzy zdania nadal wstrzymują sc8

1. L. 3 (PL): „klatki sc. 8 zależne od D6 (i UJ9-03) czekają na nową kartę i nowe prompty”.
2. L. 19 (L10): „every other sc7–8 frame is ON HOLD”.
3. L. 912 (§5, ECHO-225): „the held scene-8 frames get it with their new prompts”.

## Poprawka

1. L. 3 → „klatki sc. 8 według INSTRUKCJA_DLA_CZATU, tabela A (FC_KARTY_sc8_D6B); wstrzymane tylko klatki D2 sc. 7”.
2. L. 19 → „other sc8 frames: INSTRUKCJA table A; held: D2 rows of section 4”.
3. L. 912 → „the other scene-8 frames get it through their brief blocks (INSTRUKCJA table A)”.

## Uwagi

- INSTRUKCJA: krok 6 („in order”) różni się od kroku 4 („only table A”). To poza zakresem.
- Negative bloku 31 ma „handset”, a 3.9 ma słuchawkę na widełkach.
- 0.6 „UJ8-01 v3 → block 18”: bloku 18 nie ma na białej liście.
